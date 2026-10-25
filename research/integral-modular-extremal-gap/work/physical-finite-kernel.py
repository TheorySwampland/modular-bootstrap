#!/usr/bin/env -S uv run --with python-flint
"""Compile certified all-even Niebur data into one complete physical model.

The fixed case is a=17/5, D=B=51/100, C=153/125.  The producer uses
normalized polynomial energy coordinates, the full scalar rank term,
the complete MWK polar source, and explicit omitted-order bounds.
It never substitutes a bare continued constant for a full kernel.
"""

from __future__ import annotations

import argparse
import json
import time
from math import factorial, gcd
from pathlib import Path

from flint import arb, arb_mat, ctx


def absolute(x: arb) -> arb:
    return x.abs_upper()


def display(x: arb, digits: int = 55) -> str:
    return x.str(digits)


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def even_tail(z: arb, order: int) -> arb:
    ratio = z * z / ((2 * order + 3) * (2 * order + 4))
    if not ratio < 1:
        raise ArithmeticError("The even-power tail ratio is not below one")
    return (z ** (2 * order + 2) / factorial(2 * order + 2) / (1 - ratio)).upper()


def bessel_tail(z: arb, order: int) -> arb:
    """sum_{k>order} zeta(2k) I_{2k}(z), without the kernel prefactor."""
    first = 2 * order + 2
    ratio = z * z / (4 * (first + 1) * (first + 2))
    if not ratio < 1:
        raise ArithmeticError("The Bessel-order tail ratio is not below one")
    return (arb(first).zeta() * z.bessel_i(first) / (1 - ratio)).upper()


def chebyshev_values(x: arb, order: int) -> list[arb]:
    values = [arb(1)]
    if order:
        values.append(x)
    for k in range(1, order):
        values.append(2 * x * values[-1] - values[-2])
    return values


def chebyshev_polynomial(order: int, width_over_spin: arb) -> list[arb]:
    """Coefficients of T_order(1 + width_over_spin*w), w in [0,1]."""
    if order == 0:
        return [arb(1)]
    return [arb(1)] + [
        arb(order * factorial(order + r - 1) * 2**r)
        / (factorial(order - r) * factorial(2 * r)) * width_over_spin**r
        for r in range(1, order + 1)
    ]


def matrix_midpoint(matrix: arb_mat) -> arb_mat:
    return arb_mat([[matrix[i, j].mid() for j in range(matrix.ncols())]
                    for i in range(matrix.nrows())])


def vector_norm(vector: arb_mat, gram: arb_mat) -> arb:
    value = (vector.transpose() * gram * vector)[0, 0]
    if not value >= 0:
        raise ArithmeticError("A Gram norm was not enclosed as nonnegative")
    return value.sqrt().upper()


def positive_pivots(matrix: arb_mat) -> list[arb]:
    """Interval LDL test of the exact finite positive form."""
    dimension = matrix.nrows()
    lower = [[arb(0) for _ in range(dimension)] for _ in range(dimension)]
    pivots = []
    for i in range(dimension):
        pivot = matrix[i, i] - sum((lower[i][k] ** 2 * pivots[k]
                                    for k in range(i)), arb(0))
        if not pivot > 0:
            raise ArithmeticError(f"Positive-form certificate failed at pivot {i}: {pivot}")
        pivots.append(pivot)
        lower[i][i] = arb(1)
        for j in range(i + 1, dimension):
            lower[j][i] = (matrix[j, i] - sum((lower[j][k] * lower[i][k] * pivots[k]
                                              for k in range(i)), arb(0))) / pivot
    return pivots


class CoefficientData:
    def __init__(self, path: Path, order: int):
        raw = json.loads(path.read_text())
        records = raw.get("coefficient", raw.get("coefficients", raw.get("result", [])))
        self.value: dict[tuple[int, int], arb] = {}
        for record in records:
            n = int(record.get("input_index", record.get("input", record.get("n", 0))))
            nested = record.get("order")
            if isinstance(nested, list):
                rows = nested
            else:
                rows = [record]
            for row in rows:
                k = int(row.get("bessel_order", row.get("order")))
                parity = row.get("parity", "even")
                if parity != "even":
                    raise ValueError("A physical kernel requires EVERY order to have even parity")
                enclosure = row.get("enclosure", row.get("coefficient_enclosure"))
                if enclosure is not None:
                    value = arb(enclosure)
                else:
                    center = arb(row.get("coefficient_center", row.get("center", row.get("coefficient"))))
                    error = arb(row.get("certified_error", row.get("coefficient_error"))).abs_upper()
                    value = center + arb(0, error)
                if not value.is_finite():
                    raise ValueError(f"Nonfinite coefficient ({n},{k})")
                self.value[n, k] = value
        missing = [(n, k) for n in (1, 2, 4) for k in range(order + 1)
                   if (n, k) not in self.value]
        if missing:
            raise ValueError(f"Missing all-even coefficients: {missing[:8]}")
        self.path = str(path)

    def __call__(self, n: int, order: int) -> arb:
        return self.value[n, order]


class FiniteBand:
    """One compressed kernel in a basis normalized separately on this band."""

    def __init__(self, coefficients: CoefficientData, cutoff: arb, order: int):
        self.cutoff, self.order = cutoff, order
        self.a, self.D = arb(17) / 5, arb(51) / 100
        self.pi = arb.pi()
        self.polar = (arb(12) + arb(119).sqrt()) / 10
        self.maximum_spin = int(float(2 * cutoff))
        while self.maximum_spin and not arb(self.maximum_spin) < 2 * cutoff:
            self.maximum_spin -= 1
        if not arb(self.maximum_spin + 1) >= 2 * cutoff:
            raise ArithmeticError("The complete active-spin range was not certified")
        self.rows = list(range(self.maximum_spin + 1))
        self.dimension = (order + 1) * len(self.rows)
        self.index = {(j, p): j * (order + 1) + p
                      for j in self.rows for p in range(order + 1)}
        self.threshold = {0: arb(-1), **{j: arb(2 * len(divisors(j)))
                                        for j in self.rows if j}}
        self.row_mass = {j: 2 * (2 * cutoff / j).log() for j in self.rows if j}
        self.gram = arb_mat(self.dimension, self.dimension)
        self.q = arb_mat(self.dimension, 1)
        self.polynomial: dict[tuple[int, int], list[arb]] = {}
        for j in self.rows:
            if j == 0:
                powers = [arb(1) / 2] + [arb(p) for p in range(1, order + 1)]
                for p in range(order + 1):
                    self.q[p, 0] = -1 / powers[p]
                    for r in range(order + 1):
                        self.gram[p, r] = 1 / (powers[p] + powers[r])
            else:
                width = (cutoff - arb(j) / 2) ** 2 / cutoff
                ratio = width / (2 * j)
                moments = []
                for ell in range(2 * order + 1):
                    b = arb(ell) + arb(1) / 2
                    moments.append(2 * ratio.sqrt() / b
                                   * (-ratio).hypgeom_2f1(arb(1) / 2, b, b + 1))
                moments[0] = self.row_mass[j]
                for p in range(order + 1):
                    ip = self.index[j, p]
                    self.q[ip, 0] = self.threshold[j] * moments[p]
                    for r in range(order + 1):
                        self.gram[ip, self.index[j, r]] = moments[p + r]
                    self.polynomial[j, p] = chebyshev_polynomial(p, width / j)

        self.matrix_ball = arb_mat(self.dimension, self.dimension)
        self.source_ball = arb_mat(self.dimension, 1)
        self.matrix_ball[0, 0] = 12 * cutoff
        self.source_ball[0, 0] = 12 * (self.D * cutoff).sqrt()
        polar_polynomial = chebyshev_values(1 - self.a, order)
        for k in range(1, order + 1):
            denominator = factorial(2 * k) * arb(2 * k + 1).zeta()
            scalar = (-1) ** k * (16 * self.pi**2) ** k * arb(2 * k).zeta() / denominator
            self.matrix_ball[k, k] = scalar * cutoff ** (2 * k)
            scalar_polar = 4 * (-1) ** k * (8 * self.pi**2) ** k / denominator
            self.source_ball[k, 0] = cutoff**k * (
                scalar * ((-self.a) ** k + (2 - self.a) ** k + self.D**k)
                - scalar_polar * polar_polynomial[k])
            for j in self.rows[1:]:
                sigma = sum((arb(d) ** (-2 * k) for d in divisors(j)), arb(0))
                cross = 2 * (-1) ** k * (8 * self.pi**2 * j) ** k * sigma / denominator
                source = cross * ((-self.a) ** k + (2 - self.a) ** k + self.D**k)
                source -= 4 * (-1) ** k * coefficients(j, k) * polar_polynomial[k]
                for p, polynomial_coefficient in enumerate(self.polynomial[j, k]):
                    ip = self.index[j, p]
                    self.matrix_ball[ip, k] += cross * cutoff**k * polynomial_coefficient
                    self.matrix_ball[k, ip] = self.matrix_ball[ip, k]
                    self.source_ball[ip, 0] += source * polynomial_coefficient
        for j in self.rows[1:]:
            self.source_ball[self.index[j, 0], 0] -= 2 * coefficients(j, 0)
            for J in self.rows[1:]:
                for k in range(order + 1):
                    arithmetic = sum((coefficients(j * J // (d * d), k)
                                      for d in divisors(gcd(j, J))), arb(0))
                    multiplier = arithmetic if k == 0 else 2 * (-1) ** k * arithmetic
                    for p, left in enumerate(self.polynomial[j, k]):
                        for r, right in enumerate(self.polynomial[J, k]):
                            self.matrix_ball[self.index[j, p], self.index[J, r]] += multiplier * left * right

        for i in range(self.dimension):
            for j in range(i):
                symmetric = (self.matrix_ball[i, j] + self.matrix_ball[j, i]) / 2
                self.matrix_ball[i, j] = self.matrix_ball[j, i] = symmetric
        self.matrix = matrix_midpoint(self.matrix_ball)
        self.source = matrix_midpoint(self.source_ball)
        self.matrix_radius = [[absolute(self.matrix_ball[i, j] - self.matrix[i, j])
                               for j in range(self.dimension)] for i in range(self.dimension)]
        self.source_radius = [absolute(self.source_ball[i, 0] - self.source[i, 0])
                              for i in range(self.dimension)]
        self.feature_norm = [self.gram[i, i].sqrt().upper() for i in range(self.dimension)]
        self.q_abs = [absolute(self.q[i, 0]) for i in range(self.dimension)]
        self._tail()
        self._error()

    def _tail(self) -> None:
        U, K, pi = self.cutoff, self.order, self.pi
        tail = even_tail(4 * pi * U, K)
        self.tail_kernel = [[arb(0) for _ in self.rows] for _ in self.rows]
        self.tail_kernel[0][0] = arb(2 * K + 2).zeta() * tail
        for j in self.rows[1:]:
            self.tail_kernel[0][j] = self.tail_kernel[j][0] = 2 * len(divisors(j)) * tail
            for J in self.rows[1:]:
                self.tail_kernel[j][J] = 4 * sum((bessel_tail(8 * pi * U / d, K)
                                                  for d in divisors(gcd(j, J))), arb(0))
        vacuum_tail = sum((even_tail(4 * pi * (U * x).sqrt(), K)
                           for x in (self.a, self.a - 2, self.D)), arb(0))
        self.tail_source = {0: arb(2 * K + 2).zeta() * vacuum_tail
                           + 4 * even_tail(4 * pi * (U * self.polar).sqrt(), K)}
        for j in self.rows[1:]:
            self.tail_source[j] = 2 * len(divisors(j)) * vacuum_tail
            self.tail_source[j] += 8 * bessel_tail(8 * pi * (U * self.polar).sqrt(), K)
        self.factor_norm_squared = {0: arb(1) / 2, **self.row_mass}
        self.threshold_factor = {0: arb(1), **{j: absolute(self.threshold[j]) * self.row_mass[j]
                                              for j in self.rows[1:]}}

    def _error(self) -> None:
        N = self.dimension
        finite_operator = sum((self.matrix_radius[i][j] * self.feature_norm[i] * self.feature_norm[j]
                               for i in range(N) for j in range(N)), arb(0))
        tail_operator_squared = sum((self.tail_kernel[i][j] ** 2
                                     * self.factor_norm_squared[i] * self.factor_norm_squared[j]
                                     for i in self.rows for j in self.rows), arb(0))
        self.operator_error = (finite_operator + tail_operator_squared.sqrt()).upper()
        self.g_radius_coefficient = [sum((self.matrix_radius[i][j] * self.q_abs[j]
                                         for j in range(N)), arb(0)) for i in range(N)]
        finite_g = sum((self.g_radius_coefficient[i] * self.feature_norm[i] for i in range(N)), arb(0))
        self.tail_g = {i: sum((self.tail_kernel[i][j] * self.threshold_factor[j]
                              for j in self.rows), arb(0)) for i in self.rows}
        self.g_error = (finite_g + sum((self.factor_norm_squared[i] * self.tail_g[i] ** 2
                                       for i in self.rows), arb(0)).sqrt()).upper()
        self.kappa_error = (sum((self.matrix_radius[i][j] * self.q_abs[i] * self.q_abs[j]
                                for i in range(N) for j in range(N)), arb(0))
                            + sum((self.tail_kernel[i][j] * self.threshold_factor[i] * self.threshold_factor[j]
                                   for i in self.rows for j in self.rows), arb(0))).upper()
        self.source_error = (sum((self.source_radius[i] * self.feature_norm[i] for i in range(N)), arb(0))
                             + sum((self.factor_norm_squared[j] * self.tail_source[j] ** 2
                                    for j in self.rows), arb(0)).sqrt()).upper()
        self.source_threshold_error = (sum((self.source_radius[i] * self.q_abs[i] for i in range(N)), arb(0))
                                       + sum((self.threshold_factor[j] * self.tail_source[j]
                                              for j in self.rows), arb(0))).upper()

    def inverse(self, mu: arb) -> dict:
        if not (mu > 0 and mu <= 1):
            raise ValueError("The finite coercivity must lie in (0,1]")
        positive = (1 - mu) * self.gram + self.gram * self.matrix * self.gram
        pivots = positive_pivots(positive)
        actual_mu = mu - self.operator_error
        if not actual_mu > 0:
            raise ArithmeticError("Kernel error consumes the finite coercivity margin")
        system = arb_mat(self.dimension, self.dimension)
        for i in range(self.dimension):
            system[i, i] = 1
        system += self.matrix * self.gram
        g_coefficient = self.matrix * self.q
        rhs = arb_mat([[self.source[i, 0], g_coefficient[i, 0]]
                       for i in range(self.dimension)])
        solution = system.solve(rhs)
        self.u = arb_mat([[solution[i, 0]] for i in range(self.dimension)])
        self.v = arb_mat([[solution[i, 1]] for i in range(self.dimension)])
        self.u_norm, self.v_norm = vector_norm(self.u, self.gram), vector_norm(self.v, self.gram)
        self.u_error = (self.source_error + self.operator_error * self.u_norm) / actual_mu
        self.v_error = (self.g_error + self.operator_error * self.v_norm) / actual_mu
        self.capacity_term = (self.q.transpose() * self.v)[0, 0]
        self.capacity_error = self.kappa_error + 2 * self.g_error * self.v_norm
        self.capacity_error += self.operator_error * self.v_norm**2
        self.capacity_error += (self.g_error + self.operator_error * self.v_norm) ** 2 / actual_mu
        self.threshold_u = (self.q.transpose() * self.u)[0, 0]
        self.threshold_u_error = self.source_threshold_error + self.g_error * self.u_norm
        self.threshold_u_error += self.source_error * self.v_norm + self.operator_error * self.u_norm * self.v_norm
        self.threshold_u_error += ((self.g_error + self.operator_error * self.v_norm)
                                   * (self.source_error + self.operator_error * self.u_norm) / actual_mu)
        return {"cutoff": display(self.cutoff), "dimension": self.dimension,
                "finite_coercivity": display(mu), "actual_coercivity_lower": display(actual_mu),
                "positive_pivot_count": len(pivots), "operator_error": display(self.operator_error),
                "source_error": display(self.source_error), "g_error": display(self.g_error),
                "u_norm": display(self.u_norm), "v_norm": display(self.v_norm),
                "u_error": display(self.u_error), "v_error": display(self.v_error),
                "capacity_term": display(self.capacity_term), "capacity_term_error": display(self.capacity_error),
                "threshold_u": display(self.threshold_u), "threshold_u_error": display(self.threshold_u_error)}

    def boundary(self, spin: int) -> tuple[arb, arb, dict]:
        indices = [self.index[spin, p] for p in range(self.order + 1)]
        xi = arb_mat([[int(i in indices)] for i in range(self.dimension)])
        row_coefficient = self.matrix * xi
        row_norm = vector_norm(row_coefficient, self.gram)
        row_error = sum((sum((self.matrix_radius[i][j] for i in indices), arb(0)) * self.feature_norm[j]
                         for j in range(self.dimension)), arb(0))
        row_error += sum((self.tail_kernel[spin][j] ** 2 * self.factor_norm_squared[j]
                          for j in self.rows), arb(0)).sqrt()
        f_error = sum((self.source_radius[i] for i in indices), arb(0)) + self.tail_source[spin]
        g_error = sum((self.g_radius_coefficient[i] for i in indices), arb(0)) + self.tail_g[spin]
        u_point = (xi.transpose() * self.u)[0, 0]
        v_point = (xi.transpose() * self.v)[0, 0]
        u_point_error = f_error + row_error * self.u_norm + (row_norm + row_error) * self.u_error
        v_point_error = g_error + row_error * self.v_norm + (row_norm + row_error) * self.v_error
        u_enclosure = u_point + arb(0, u_point_error.abs_upper())
        price_enclosure = self.threshold[spin] - v_point + arb(0, v_point_error.abs_upper())
        return u_enclosure, price_enclosure, {
            "spin": spin, "energy": display(self.cutoff + arb(spin * spin) / (4 * self.cutoff)),
            "u_point": display(u_enclosure), "threshold_price": display(price_enclosure),
            "row_error": display(row_error), "u_point_error": display(u_point_error),
            "price_point_error": display(v_point_error)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coefficient", type=Path, required=True)
    parser.add_argument("--order", type=int, default=50)
    parser.add_argument("--digits", type=int, default=300)
    parser.add_argument("--coercivity", default="1e-10")
    parser.add_argument("--kernel-only", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    ctx.dps = args.digits
    started = time.monotonic()
    coefficients = CoefficientData(args.coefficient, args.order)
    bands = {}
    result = {"case": {"a": "17/5", "D": "51/100", "B": "51/100", "C": "153/125"},
              "coefficient_file": str(args.coefficient), "order": args.order, "digits": args.digits,
              "status": "COMPLETE_PHYSICAL_KERNEL_AND_SOURCE", "band": []}
    for name, cutoff in (("B", arb(51) / 100), ("C", arb(153) / 125)):
        print(json.dumps({"stage": "build", "band": name, "elapsed": time.monotonic() - started}), flush=True)
        band = FiniteBand(coefficients, cutoff, args.order)
        bands[name] = band
        record = {"name": name, "cutoff": display(cutoff), "dimension": band.dimension,
                  "operator_error": display(band.operator_error), "source_error": display(band.source_error),
                  "threshold_source_error": display(band.source_threshold_error),
                  "g_error": display(band.g_error), "kappa_error": display(band.kappa_error),
                  "row_source_tail": {str(j): display(band.tail_source[j]) for j in band.rows},
                  "row_kernel_tail": [[display(value) for value in row] for row in band.tail_kernel]}
        if not args.kernel_only:
            print(json.dumps({"stage": "inverse", "band": name, "elapsed": time.monotonic() - started}), flush=True)
            record.update(band.inverse(arb(args.coercivity)))
        result["band"].append(record)
        print(json.dumps({"stage": "band_complete", **record}), flush=True)
    if not args.kernel_only:
        B, C = bands["B"], bands["C"]
        shell = 9 * (C.cutoff / B.cutoff).log() + 32 * C.cutoff.log()
        capacity = shell + B.capacity_term - C.capacity_term
        capacity += arb(0, absolute(B.capacity_error + C.capacity_error))
        if not capacity > 0:
            raise ArithmeticError("The full compact capacity difference was not enclosed as positive")
        tau = 7 + B.threshold_u + arb(0, absolute(B.threshold_u_error))
        multiplier = tau / capacity
        result["compact_capacity"] = display(capacity)
        result["threshold_numerator"] = display(tau)
        result["anchor_multiplier"] = display(multiplier)
        result["boundary"] = []
        for spin in B.rows:
            u, price, row = B.boundary(spin)
            density = u + multiplier * price
            row["density"] = display(density)
            row["sign"] = "positive" if density > 0 else "negative" if density < 0 else "unresolved"
            result["boundary"].append(row)
        trace = {row["spin"]: arb(row["density"]) for row in result["boundary"]}
        if trace[0] > 0 and trace[1] < 0 and B.rows == [0, 1]:
            positivity_flux = 2 * trace[1] ** 2 / B.cutoff
            clearing_flux = (trace[0] ** 2 + 2 * trace[1] ** 2) / B.cutoff
            result["initial_right_flux"] = {
                "positivity_only_energy_derivative": display(positivity_flux),
                "full_clearing_energy_derivative": display(clearing_flux),
                "positivity_to_clearing_ratio": display(positivity_flux / clearing_flux),
                "scope": "At B=D, using the same exterior regular trace intervals; both signed spin-one rows are retained."
            }
        result["status"] = "FULL_FINITE_CHARGE_BOUNDARY_ENCLOSURE"
    result["elapsed_seconds"] = time.monotonic() - started
    result["limitation"] = "One finite charge and cutoff; no uniform large-charge or gamma_Z conclusion."
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"stage": "result", "status": result["status"],
                      "elapsed_seconds": result["elapsed_seconds"],
                      "boundary": result.get("boundary", [])}), flush=True)


if __name__ == "__main__":
    main()
