#!/usr/bin/env -S uv run --with python-flint
"""Continuous contact geometry for the finite physical obstacle model.

This module does not solve the obstacle or certify the screened kernel. It
isolates switching roots and integrates the resulting physical intervals.

The global feature order is
    scalar: 1, sqrt(E/C), (E/C)^k, k=1,...,K;
    spin 1, then spin 2: ((E-j)/delta_j(C))^k, k=0,...,K.
Positive-spin measures include both signed rows: dmu_j=2 dE/sqrt(E^2-j^2).

Certified contacts refer to the exact dyadic midpoint coefficient model.
Call ``freeze`` once and reuse its result for evaluating the contact density.
Root endpoint balls are retained by ``moments``. Diagnostic contacts do not
prove that the root list is complete. The caller owns ``flint.ctx.dps``;
temporary root precision is restored even when root isolation raises.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Iterable, Mapping, Sequence

from flint import arb, arb_mat, ctx, fmpq, fmpq_poly


class ContactCertificationError(RuntimeError):
    """The requested continuous root or sign classification is ambiguous."""


Interval = tuple[arb, arb]
IntervalMap = dict[int, list[Interval]]


def _arb(value) -> arb:
    if isinstance(value, arb):
        return value
    if isinstance(value, Fraction):
        return arb(fmpq(value.numerator, value.denominator))
    if isinstance(value, str):
        try:
            rational = Fraction(value)
            return arb(fmpq(rational.numerator, rational.denominator))
        except ValueError:
            return arb(value)
    try:
        return arb(value)
    except TypeError:
        return arb(str(value))


def _rational(value) -> fmpq:
    if isinstance(value, fmpq):
        return value
    if isinstance(value, arb):
        return value.fmpq()
    if isinstance(value, Fraction):
        return fmpq(value.numerator, value.denominator)
    if isinstance(value, float):
        value = str(value)
    if isinstance(value, str):
        rational = Fraction(value)
        return fmpq(rational.numerator, rational.denominator)
    return fmpq(value)


def _horner(coefficients: Sequence[arb], value: arb) -> arb:
    answer = arb(0)
    for coefficient in reversed(coefficients):
        answer = answer * value + coefficient
    return answer


def _point_sign(polynomial: fmpq_poly, coefficients: Sequence[arb], point: arb) -> int:
    """Sign at the exact dyadic midpoint, with an exact fallback."""
    point = point.mid()
    value = _horner(coefficients, point)
    if value > 0:
        return 1
    if value < 0:
        return -1
    exact = polynomial(point.fmpq())
    return 1 if exact > 0 else -1 if exact < 0 else 0


class ContactGeometry:
    def __init__(
        self,
        K: int = 50,
        C=fmpq(153, 125),
        D=fmpq(51, 100),
        *,
        root_dps: int = 150,
        diagnostic_samples: int = 256,
        diagnostic_bits: int = 320,
    ):
        if K < 0:
            raise ValueError("K must be nonnegative")
        self.K = int(K)
        self.C_exact = _rational(C)
        self.D_exact = _rational(D)
        if not 0 < self.D_exact < self.C_exact:
            raise ValueError("Require 0 < D < C")
        if not 1 < self.C_exact < fmpq(3, 2):
            raise ValueError("This three-row module requires 1 < C < 3/2")
        self.root_dps = int(root_dps)
        self.diagnostic_samples = max(16, int(diagnostic_samples))
        self.diagnostic_bits = max(16, int(diagnostic_bits))
        self.size = 3 * self.K + 4
        self.scalar_powers = [0, 1] + [2 * k for k in range(1, self.K + 1)]
        self.offset = {0: 0, 1: self.K + 2, 2: 2 * self.K + 3}
        self.width = {0: self.K + 2, 1: self.K + 1, 2: self.K + 1}
        self._delta_exact = {
            j: self.C_exact + fmpq(j * j, 4) / self.C_exact - j
            for j in (1, 2)
        }

    @property
    def C(self) -> arb:
        return arb(self.C_exact)

    @property
    def D(self) -> arb:
        return arb(self.D_exact)

    def delta(self, spin: int) -> arb:
        return arb(self._delta_exact[spin])

    def _check_coefficients(self, coefficients: Sequence) -> None:
        if len(coefficients) != self.size:
            raise ValueError(f"Expected {self.size} coefficients, received {len(coefficients)}")

    def freeze(self, coefficients: Sequence) -> tuple[arb, ...]:
        """Choose the exact dyadic midpoint model at the caller's precision."""
        self._check_coefficients(coefficients)
        result = tuple(_arb(value).mid() for value in coefficients)
        if any(not value.is_finite() for value in result):
            raise ValueError("Coefficients must be finite")
        return result

    def _row_coefficients(self, coefficients: Sequence, spin: int) -> list[arb]:
        self._check_coefficients(coefficients)
        if spin not in self.offset:
            raise ValueError("spin must be 0, 1, or 2")
        start = self.offset[spin]
        if spin:
            return [_arb(value) for value in coefficients[start:start + self.width[spin]]]
        result = [arb(0) for _ in range(max(2, 2 * self.K + 1))]
        for exponent, value in zip(self.scalar_powers, coefficients[:self.width[0]]):
            result[exponent] = _arb(value)
        return result

    def row_polynomial(self, coefficients: Sequence, spin: int) -> fmpq_poly:
        """Exact polynomial of the dyadic midpoint model in t or w_C."""
        frozen = self.freeze(coefficients)
        return fmpq_poly([value.fmpq() for value in self._row_coefficients(frozen, spin)])

    def coordinate(self, E, spin: int) -> arb:
        energy = _arb(E)
        if spin == 0:
            return (energy / self.C).sqrt()
        if spin not in (1, 2):
            raise ValueError("spin must be 0, 1, or 2")
        return (energy - spin) / self.delta(spin)

    def energy(self, coordinate, spin: int) -> arb:
        value = _arb(coordinate)
        return self.C * value * value if spin == 0 else spin + self.delta(spin) * value

    def evaluate(self, coefficients: Sequence, E, spin: int) -> arb:
        """Evaluate a row polynomial; supplied coefficient balls are retained."""
        return _horner(self._row_coefficients(coefficients, spin), self.coordinate(E, spin))

    def domain(self, B) -> IntervalMap:
        """Energy intervals of A=Omega_B minus Omega_D, including both spins."""
        try:
            exact_B = _rational(B)
        except (TypeError, ValueError):
            exact_B = None
        cutoff = arb(exact_B) if exact_B is not None else _arb(B)
        if exact_B is not None:
            if not self.D_exact <= exact_B <= self.C_exact:
                raise ValueError("Require D <= B <= C")
            empty = exact_B == self.D_exact
        else:
            if not cutoff.is_finite() or not cutoff >= self.D or not cutoff <= self.C:
                raise ValueError("An interval-valued B must be proved to lie in [D,C]")
            empty = cutoff == self.D
        answer: IntervalMap = {0: [], 1: [], 2: []}
        if empty:
            return answer
        answer[0] = [(self.D, cutoff)]
        for spin in (1, 2):
            if exact_B is not None:
                active = 2 * exact_B > spin
            elif cutoff > arb(spin) / 2:
                active = True
            elif cutoff <= arb(spin) / 2:
                active = False
            else:
                raise ContactCertificationError("B overlaps a spin-row birth")
            if not active:
                continue
            lower = (
                arb(self.D_exact + fmpq(spin * spin, 4) / self.D_exact)
                if 2 * self.D_exact > spin else arb(spin)
            )
            upper = (
                arb(exact_B + fmpq(spin * spin, 4) / exact_B)
                if exact_B is not None else cutoff + arb(spin * spin) / (4 * cutoff)
            )
            if not lower < upper:
                raise ContactCertificationError("The row endpoints are not separated")
            answer[spin] = [(lower, upper)]
        return answer

    def _all_real_roots(self, polynomial: fmpq_poly) -> list[arb]:
        if polynomial.degree() <= 0:
            return []
        # Freeze coefficients before this precision change, not inside it.
        with ctx.workdps(min(ctx.dps, self.root_dps)):
            roots = polynomial.complex_roots()
        if sum(multiplicity for _, multiplicity in roots) != polynomial.degree():
            raise ContactCertificationError("Complex root isolation did not account for the full degree")
        real = []
        for root, _ in roots:
            if root.imag.is_zero():
                real.append(root.real)
            elif root.imag.contains(0):
                raise ContactCertificationError(
                    "A complex root ball has ambiguous imaginary part; increase root_dps"
                )
        real.sort(key=lambda value: value.mid().fmpq())
        for left, right in zip(real, real[1:]):
            if not left < right:
                raise ContactCertificationError("Distinct real-root balls overlap; increase root_dps")
        return real

    @staticmethod
    def _exact_endpoint_root(polynomial: fmpq_poly, root: arb, endpoint: arb) -> bool:
        try:
            point = endpoint.fmpq()
        except ValueError:
            return False
        return polynomial(point) == 0 and root.contains(endpoint)

    def _interior_roots(
        self, polynomial: fmpq_poly, roots: Sequence[arb], lower: arb, upper: arb,
    ) -> list[arb]:
        selected = []
        for root in roots:
            if root < lower or root > upper:
                continue
            if root > lower and root < upper:
                selected.append(root)
                continue
            if self._exact_endpoint_root(polynomial, root, lower):
                continue
            if self._exact_endpoint_root(polynomial, root, upper):
                continue
            raise ContactCertificationError(
                "A real-root ball overlaps a domain endpoint without exact equality"
            )
        return selected

    @staticmethod
    def _negative_intervals(
        polynomial: fmpq_poly, endpoints: Sequence[arb], physical_endpoints: Sequence[arb],
    ) -> list[Interval]:
        answer: list[Interval] = []
        previous_negative = False
        for index, (left, right) in enumerate(zip(endpoints, endpoints[1:])):
            if not left < right:
                raise ContactCertificationError("Switching-root endpoint balls are not separated")
            sample = (left.upper().fmpq() + right.lower().fmpq()) / 2
            sign = polynomial(sample)
            if sign == 0:
                raise ContactCertificationError("A sign interval contains an unaccounted exact root")
            negative = sign < 0
            if negative:
                if previous_negative:
                    answer[-1] = (answer[-1][0], physical_endpoints[index + 1])
                else:
                    answer.append((physical_endpoints[index], physical_endpoints[index + 1]))
            previous_negative = negative
        return answer

    def _bisect(self, polynomial: fmpq_poly, coefficients: Sequence[arb], left: arb, right: arb) -> arb:
        left, right = left.mid(), right.mid()
        left_sign = _point_sign(polynomial, coefficients, left)
        right_sign = _point_sign(polynomial, coefficients, right)
        if left_sign == 0:
            return left
        if right_sign == 0:
            return right
        if left_sign == right_sign:
            raise ValueError("Diagnostic bisection requires opposite endpoint signs")
        for _ in range(min(self.diagnostic_bits, max(16, ctx.prec - 16))):
            middle = ((left + right) / 2).mid()
            if middle == left or middle == right:
                break
            middle_sign = _point_sign(polynomial, coefficients, middle)
            if middle_sign == 0:
                return middle
            if middle_sign == left_sign:
                left = middle
            else:
                right = middle
        return left.union(right)

    def _diagnostic_roots(
        self, polynomial: fmpq_poly, coefficients: Sequence[arb], spin: int,
        energy_lower: arb, energy_upper: arb,
    ) -> list[arb]:
        if polynomial.degree() <= 0:
            return []
        count = self.diagnostic_samples
        if spin:
            lower = (energy_lower / spin).acosh()
            upper = (energy_upper / spin).acosh()
            grid = [
                self.coordinate(spin * (lower + (upper - lower) * r / count).cosh(), spin).mid()
                for r in range(count + 1)
            ]
        else:
            lower, upper = energy_lower.log(), energy_upper.log()
            grid = [
                self.coordinate((lower + (upper - lower) * r / count).exp(), spin).mid()
                for r in range(count + 1)
            ]
        roots = []
        signs = [_point_sign(polynomial, coefficients, point) for point in grid]
        for r in range(count):
            if signs[r] == 0:
                roots.append(grid[r])
            if signs[r] * signs[r + 1] < 0:
                roots.append(self._bisect(polynomial, coefficients, grid[r], grid[r + 1]))
        if signs[-1] == 0:
            roots.append(grid[-1])
        # Endpoint roots do not split the open integration interval.
        lower_coordinate = self.coordinate(energy_lower, spin)
        upper_coordinate = self.coordinate(energy_upper, spin)
        return [root for root in roots if root > lower_coordinate and root < upper_coordinate]

    def contacts(self, coefficients: Sequence, B, certify: bool = False) -> IntervalMap:
        """Negative switching intervals; certified mode proves root completeness.

        Returned endpoints are physical-energy Arb balls. In certified mode,
        exact dyadic midpoint polynomials are factored/root-isolated by FLINT;
        all nonreal roots must be excluded from the real line and all real
        root balls must be separated from each other and from the domain ends.
        Diagnostic mode samples uniformly in log(E) or acosh(E/j) and can miss
        narrow sign components. Neither mode claims a physical-kernel error
        certificate.
        """
        frozen = self.freeze(coefficients)
        bands = self.domain(B)
        answer: IntervalMap = {0: [], 1: [], 2: []}
        for spin, intervals in bands.items():
            if not intervals:
                continue
            row = self._row_coefficients(frozen, spin)
            polynomial = fmpq_poly([value.fmpq() for value in row])
            if polynomial.is_zero():
                continue
            real_roots = self._all_real_roots(polynomial) if certify else None
            for energy_lower, energy_upper in intervals:
                lower = self.coordinate(energy_lower, spin)
                upper = self.coordinate(energy_upper, spin)
                roots = (
                    self._interior_roots(polynomial, real_roots, lower, upper)
                    if certify else self._diagnostic_roots(
                        polynomial, row, spin, energy_lower, energy_upper
                    )
                )
                endpoints = [lower, *roots, upper]
                energies = [energy_lower, *(self.energy(root, spin) for root in roots), energy_upper]
                answer[spin].extend(self._negative_intervals(polynomial, endpoints, energies))
        return answer

    def _positive_row_primitive(self, power: int, endpoint: arb, spin: int) -> arb:
        """Monotone primitive, keeping uncertain roots at the physical edge legal."""
        coordinate = self.coordinate(endpoint, spin)
        if coordinate.upper() < 0:
            raise ValueError("A positive-spin endpoint lies below its physical edge")
        low = max(arb(0), coordinate.lower())
        high = max(arb(0), coordinate.upper())
        alpha = arb(self._delta_exact[spin] / (2 * spin))
        exponent = arb(power) + arb(1) / 2

        def at(point: arb) -> arb:
            if point.is_zero():
                return arb(0)
            if power == 0:
                return 4 * (alpha * point).sqrt().asinh()
            return (
                2 * alpha.sqrt() * point**exponent / exponent
                * (-alpha * point).hypgeom_2f1(arb(1) / 2, exponent, exponent + 1)
            )

        lower_value, upper_value = at(low), at(high)
        return lower_value.union(upper_value)

    def moments(self, intervals: Mapping[int, Iterable[Interval]]) -> tuple[arb_mat, arb_mat]:
        """Return (G, ell) with G=integral Psi Psi^T and ell=integral Psi.

        Root endpoint uncertainty is enclosed by Arb arithmetic. Intervals
        must be ordered physical subintervals; overlapping physical intervals
        are integrated with multiplicity, so callers should pass disjoint
        intervals as returned by ``contacts`` or ``domain``.
        """
        gram = arb_mat(self.size, self.size)
        linear = arb_mat(self.size, 1)
        for spin, row_intervals in intervals.items():
            if spin not in self.offset:
                raise ValueError("spin must be 0, 1, or 2")
            row_intervals = [(_arb(lo), _arb(hi)) for lo, hi in row_intervals]
            if not row_intervals:
                continue
            for lower, upper in row_intervals:
                if not lower < upper:
                    raise ContactCertificationError("Moment interval endpoints are not separated")
                if spin == 0 and not lower > 0:
                    raise ValueError("Scalar intervals must stay strictly above zero")
            powers = self.scalar_powers if spin == 0 else list(range(self.K + 1))
            needed = sorted(set(powers) | {i + j for i in powers for j in powers})
            integral = {power: arb(0) for power in needed}
            for lower, upper in row_intervals:
                if spin == 0:
                    t_lower, t_upper = self.coordinate(lower, 0), self.coordinate(upper, 0)
                    for power in needed:
                        value = (
                            2 * (t_upper / t_lower).log() if power == 0
                            else 2 * (t_upper**power - t_lower**power) / power
                        )
                        integral[power] += value
                else:
                    for power in needed:
                        integral[power] += (
                            self._positive_row_primitive(power, upper, spin)
                            - self._positive_row_primitive(power, lower, spin)
                        )
            start = self.offset[spin]
            for i, left_power in enumerate(powers):
                linear[start + i, 0] = integral[left_power]
                for j, right_power in enumerate(powers):
                    gram[start + i, start + j] = integral[left_power + right_power]
        return gram, linear

    def range_bounds(
        self, coefficients: Sequence, intervals: Mapping[int, Iterable[Interval]],
    ) -> dict[int, tuple[arb, arb]]:
        """Certified rowwise ranges from all derivative roots and endpoints.

        Empty rows are omitted. A critical-root ball overlapping an interval
        endpoint is included conservatively. Coefficients use the same exact
        dyadic midpoint convention as certified ``contacts``.
        """
        frozen = self.freeze(coefficients)
        answer = {}
        for spin, row_intervals in intervals.items():
            row_intervals = [(_arb(lo), _arb(hi)) for lo, hi in row_intervals]
            if not row_intervals:
                continue
            row = self._row_coefficients(frozen, spin)
            polynomial = fmpq_poly([value.fmpq() for value in row])
            critical = self._all_real_roots(polynomial.derivative())
            values = []
            for energy_lower, energy_upper in row_intervals:
                if not energy_lower < energy_upper:
                    raise ContactCertificationError("Range interval endpoints are not separated")
                lower = self.coordinate(energy_lower, spin)
                upper = self.coordinate(energy_upper, spin)
                values.extend((_horner(row, lower), _horner(row, upper)))
                for root in critical:
                    if not root < lower and not root > upper:
                        values.append(_horner(row, root))
            answer[spin] = (
                min(value.lower() for value in values),
                max(value.upper() for value in values),
            )
        return answer
