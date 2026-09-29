"""Rigorous scalar-functional diagnostic for the frozen I28 continuation.

Run with uv run --with python-flint==0.9.0 python <this-file> --functional <csv>.
The default run supplies lower witnesses, not a global supremum. A global
Taylor/Bernstein attempt requires --upper or --try-exclusion and is budgeted.
"""
from __future__ import annotations

from argparse import ArgumentParser
from collections import defaultdict
import csv
from fractions import Fraction
import hashlib
import json
from math import comb
from pathlib import Path
import time

from flint import arb, arb_mat, ctx

OUT = Path(__file__).resolve().parent
WORK = OUT.parent
SEQUENCE = WORK / 'prefix-sequence'
MANIFEST = SEQUENCE / 'stage04-sample.json'
PREFIX = SEQUENCE / 'stage03-prefix.csv'
OLD_TAIL = SEQUENCE / 'stage03-tail.csv'
DEFAULT_FUNCTIONAL = WORK / 'prefix-rescue/pricing-functional-generation3.csv'
INPUT_HASH = {
    'stage04-sample.json': '93fad5488ee45e72cfe2e48cdd9d66dc833ba6830720b75ed692507c84104e77',
    'stage03-prefix.csv': '735a45eb3b63632dfc694d64877c066027825b846e1079705df1a786d1a58fec',
    'stage03-tail.csv': '2d485c971343fd104bd35e3715a034d6365597330b7b88916e7595956734a56d',
}
H = Fraction(28)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def q(value):
    if isinstance(value, arb):
        return value
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def show(value):
    return value.str(65)


def maximum_upper(values):
    values = iter(values)
    result = next(values).upper()
    for value in values:
        upper = value.upper()
        if upper > result:
            result = upper
    return result


def minimum_lower(values):
    values = iter(values)
    result = next(values).lower()
    for value in values:
        lower = value.lower()
        if lower < result:
            result = lower
    return result


def cosine_phase(value):
    value %= 1
    return min(value, 1 - value)


class ScalarFunctional:
    """Exact input contract, with Arb enclosures for every transcendental value."""

    def __init__(self, functional=DEFAULT_FUNCTIONAL, precision=1024):
        assert precision >= 512
        ctx.prec = precision
        self.precision = precision
        self.path = Path(functional).resolve()
        for name, expected in INPUT_HASH.items():
            assert digest(SEQUENCE / name) == expected, name
        self.points = [tuple(map(Fraction, point)) for point in json.loads(MANIFEST.read_text())]
        assert len(self.points) == 151 and self.points[-1] == (Fraction(5, 64), Fraction(1))
        with self.path.open() as stream:
            rows = list(csv.DictReader(stream))
        coefficients = {
            int(row['sample_index']): Fraction(row['exact_normalized_row_coefficient'])
            for row in rows
        }
        assert len(rows) == len(coefficients) == len(self.points)
        assert set(coefficients) == set(range(len(self.points)))
        self.ell = [q(coefficients[i]) for i in range(len(self.points))]
        with PREFIX.open() as stream:
            self.prefix = [
                (Fraction(row['energy']), int(row['abs_spin']),
                 int(row['integer_multiplicity_each_sign']) * (2 if int(row['abs_spin']) else 1))
                for row in csv.DictReader(stream)
            ]
        assert self.prefix[0] == (Fraction(6), 0, 1)
        assert all(6 <= e <= H and 0 <= j <= e and weight > 0 for e, j, weight in self.prefix)
        self.pi = arb.pi()
        self.anchor = self.points.index((Fraction(0), Fraction(2)))
        self.A = q(2).sqrt() * (self.vacuum(0, 2) - self.vacuum(0, Fraction(1, 2)))
        self.A -= self.prefix_thermal(Fraction(1, 2)) - 2 * self.prefix_thermal(2)
        assert self.A > 0
        self.scale = []
        self.beta = []
        grouped = defaultdict(dict)
        for i, (x, y) in enumerate(self.points):
            sx, sy = self.image(x, y)
            scale = (-60 * self.pi / q(min(y, sy))).exp()
            self.scale.append(scale)
            fixed = self.vacuum(x, y) - self.vacuum(sx, sy)
            fixed += sum(weight * self.kernel(i, e, j) for e, j, weight in self.prefix)
            self.beta.append(-scale * fixed)
            if i == self.anchor:
                continue
            assert min(y, sy) >= Fraction(7, 8) and max(y, sy) <= Fraction(8, 7)
            if coefficients[i] == 0:
                continue
            for height, phase, sign in ((y, x, 1), (sy, sx, -1)):
                phase = cosine_phase(phase)
                coefficient = sign * self.A * self.ell[i] * scale * q(height).sqrt()
                grouped[height][phase] = grouped[height].get(phase, arb(0)) + coefficient
        self.height = sorted(grouped)
        self.phase_terms = [sorted(grouped[height].items()) for height in self.height]
        self.rate = [2 * self.pi * (q(height) - q(Fraction(1, 2))) for height in self.height]
        self.phase_envelope = [sum(coefficient.abs_upper() for _, coefficient in terms)
                               for terms in self.phase_terms]
        self.anchor_constant = -self.A * self.ell[self.anchor] * self.scale[self.anchor] / q(2).sqrt()
        self.source = sum(coefficient * target for coefficient, target in zip(self.ell, self.beta))
        self.shift = (self.rate[0] + self.rate[-1]) / 2 if self.rate else arb(0)
        if self.rate:
            assert self.shift > 0
        self.coefficient_cache = {}
        self.bernstein_cache = {}
        self.delta = self.old_increment()
        assert self.delta > 0

    @staticmethod
    def image(x, y):
        denominator = x*x + y*y
        return -x / denominator, y / denominator

    def vacuum(self, x, y):
        x, y = q(x), q(y)
        decay = (-2 * self.pi * y).exp()
        return y.sqrt() * (60 * self.pi * y).exp() * (1 - 2*decay*(2*self.pi*x).cos() + decay*decay)

    def prefix_thermal(self, t):
        return sum(weight * (-2*self.pi*q(t)*q(e)).exp() for e, _, weight in self.prefix)

    def kernel(self, index, energy, spin):
        x, y = self.points[index]
        sx, sy = self.image(x, y)
        return (q(y).sqrt() * (-2*self.pi*q(y)*q(energy)).exp() * (2*self.pi*q(x)*spin).cos()
                - q(sy).sqrt() * (-2*self.pi*q(sy)*q(energy)).exp() * (2*self.pi*q(sx)*spin).cos())

    def denominator(self, energy):
        return 1 - 2 * (-3*self.pi*q(energy)).exp()

    def old_increment(self):
        with OLD_TAIL.open() as stream:
            tail = [(Fraction(row['energy']), int(row['abs_spin']), arb(row['exact_total_weight_enclosure']))
                    for row in csv.DictReader(stream)]
        value = self.scale[-1] * sum(weight*self.kernel(150, energy, spin) for energy, spin, weight in tail)
        return self.beta[-1] - value

    def coefficients(self, spin):
        assert isinstance(spin, int) and spin >= 0
        if spin not in self.coefficient_cache:
            self.coefficient_cache[spin] = [
                sum(coefficient * (2*self.pi*q(phase)*spin).cos() for phase, coefficient in terms)
                for terms in self.phase_terms
            ]
        return self.coefficient_cache[spin]

    def value(self, energy, spin, derivative=False):
        energy = Fraction(energy)
        assert energy >= H and 0 <= spin <= energy
        terms = [coefficient * (-rate*q(energy)).exp()
                 for coefficient, rate in zip(self.coefficients(spin), self.rate)]
        numerator = sum(terms, arb(0))
        denominator = self.denominator(energy)
        value = self.anchor_constant + numerator / denominator
        if not derivative:
            return value
        first = -sum(rate*term for rate, term in zip(self.rate, terms))
        d_first = 6*self.pi*(-3*self.pi*q(energy)).exp()
        return value, (first*denominator - numerator*d_first) / denominator**2

    def physical_value(self, energy, spin):
        """Independent ungrouped formula for an anchor-exact one-atom tail."""
        mass = self.A / ((-self.pi*q(energy)).exp() * self.denominator(energy))
        return mass * sum(coefficient*scale*self.kernel(i, energy, spin)
                          for i, (coefficient, scale) in enumerate(zip(self.ell, self.scale)))

    def exterior_upper(self, cutoff):
        """All real energies >= cutoff and every integer spin, without truncation."""
        cutoff = Fraction(cutoff)
        assert cutoff >= H
        remainder = sum(bound*(-rate*q(cutoff)).exp()
                        for bound, rate in zip(self.phase_envelope, self.rate))
        return (self.anchor_constant + remainder/self.denominator(cutoff)).upper()

    def _polynomial_enclosure(self, terms, step, degree):
        """Taylor/Bernstein range; step may have either sign."""
        polynomial = []
        for k in range(degree+1):
            polynomial.append(sum(terms, arb(0)))
            terms = [term*factor/(k+1) for term, factor in zip(terms, step)]
        remainder = sum(term.abs_upper()*factor.max(arb(0)).exp()
                        for term, factor in zip(terms, step)).upper()
        if degree not in self.bernstein_cache:
            self.bernstein_cache[degree] = [
                [q(Fraction(comb(j, k), comb(degree, k))) for k in range(j+1)]
                for j in range(degree+1)
            ]
        bernstein = [sum(polynomial[k]*factor for k, factor in enumerate(row))
                     for row in self.bernstein_cache[degree]]
        return ((minimum_lower(bernstein)-remainder).lower(),
                (maximum_upper(bernstein)+remainder).upper(), remainder)

    def cell_bound(self, spin, left, right, degree=64, reference=None):
        """Rigorous scalar range from shifted Taylor coefficients and Bernstein form.

        For E=l+w*t, factor exp(-shift*w*t) from the exponential sum.
        Remainder uses exp(max(0,-beta*w))*abs(beta*w)^(n+1)/(n+1)!.
        Signed endpoints are multiplied/divided in the safe directions.
        """
        left, right = Fraction(left), Fraction(right)
        assert degree >= 1 and H <= left <= right and 0 <= spin <= left
        if left == right or not self.rate:
            value = self.value(left, spin)
            return dict(lower=value.lower(), upper=value.upper(), remainder=arb(0), degree=degree)
        width = q(right-left)
        beta = [rate-self.shift for rate in self.rate]
        step = [-rate*width for rate in beta]
        terms = [coefficient*(-rate*q(left)).exp()
                 for coefficient, rate in zip(self.coefficients(spin), self.rate)]
        m_lower, m_upper, remainder = self._polynomial_enclosure(terms, step, degree)
        common_minimum = (-self.shift*width).exp().lower()
        n_lower = (m_lower*common_minimum).lower() if m_lower >= 0 else m_lower
        n_upper = (m_upper*common_minimum).upper() if m_upper < 0 else m_upper
        d_left = self.denominator(left).lower()
        d_right = self.denominator(right).upper()
        assert d_left > 0
        lower = n_lower/d_right if n_lower >= 0 else n_lower/d_left
        upper = n_upper/d_right if n_upper < 0 else n_upper/d_left
        result = dict(lower=(self.anchor_constant+lower).lower(),
                      upper=(self.anchor_constant+upper).upper(), remainder=remainder, degree=degree)
        if reference is not None:
            # Keep the common exponential and target correlated near a maximum:
            # Phi-reference = [N-(reference-c)*(1-2exp(-3piE))]/d(E).
            reference = q(reference)
            offset = reference-self.anchor_constant
            margin_terms = terms + [-offset, 2*offset*(-3*self.pi*q(left)).exp()]
            margin_steps = [-rate*width for rate in self.rate] + [arb(0), -3*self.pi*width]
            p_lower, p_upper, p_remainder = self._polynomial_enclosure(margin_terms, margin_steps, degree)
            plain_lower = (reference+p_lower/(d_left if p_lower < 0 else d_right)).lower()
            plain_upper = (reference+p_upper/(d_right if p_upper < 0 else d_left)).upper()
            result['lower'] = result['lower'].max(plain_lower)
            result['upper'] = result['upper'].min(plain_upper)
            result['reference_margin_remainder'] = p_remainder
        return result

    def witness(self, energy, spin, kind):
        value = self.value(energy, spin)
        direct = self.physical_value(energy, spin)
        assert value.overlaps(direct)
        return dict(energy=str(energy), abs_spin=spin, kind=kind,
                    functional_enclosure=show(value), strict_tail=energy > H,
                    source_difference=show(value-self.source))

    def scan(self, energy_max=Fraction(64), spin_max=12, step=Fraction(1, 8), critical_limit=12):
        """Finite rigorous lower witnesses. This is never a continuum upper bound."""
        energy_max, step = Fraction(energy_max), Fraction(step)
        assert energy_max > H and step > 0 and spin_max >= 0 and critical_limit >= 0
        energies = {H+Fraction(1, 64), H+Fraction(1, 32), H+Fraction(1, 16)}
        energies.update(H+k*step for k in range(1, int((energy_max-H)/step)+1))
        energies.add(energy_max)
        energies = sorted(e for e in energies if e <= energy_max)
        spins = list(range(min(spin_max, int(energy_max))+1))
        if self.rate:
            coefficients = arb_mat([self.coefficients(spin) for spin in spins])
            decay = arb_mat([[(-rate*q(e)).exp() for e in energies] for rate in self.rate])
            first_decay = arb_mat([[-rate*decay[i, j] for j in range(len(energies))]
                                   for i, rate in enumerate(self.rate)])
            numerator, first = coefficients*decay, coefficients*first_decay
        else:
            numerator = arb_mat([[0]*len(energies) for _ in spins])
            first = arb_mat([[0]*len(energies) for _ in spins])
        best = None
        brackets = []
        count = 0
        for row, spin in enumerate(spins):
            previous = None
            for column, energy in enumerate(energies):
                if spin > energy:
                    continue
                denominator = self.denominator(energy)
                value = self.anchor_constant+numerator[row, column]/denominator
                derivative = (first[row, column]*denominator
                              -numerator[row, column]*6*self.pi*(-3*self.pi*q(energy)).exp())/denominator**2
                count += 1
                if best is None or value.lower() > best[0].lower():
                    best = (value, energy, spin, 'coarse_strict_atom')
                if previous is not None and previous[2] > 0 and derivative < 0:
                    score = maximum_upper([previous[3], value])
                    brackets.append((score, spin, previous[0], energy))
                previous = (energy, column, derivative, value)
        brackets.sort(key=lambda item: float(item[0]), reverse=True)
        refined = 0
        for _, spin, left, right in brackets[:critical_limit]:
            for _ in range(36):
                middle = (left+right)/2
                _, derivative = self.value(middle, spin, derivative=True)
                if derivative > 0:
                    left = middle
                elif derivative < 0:
                    right = middle
                else:
                    break
            middle = (left+right)/2
            value = self.value(middle, spin)
            refined += 1
            if value.lower() > best[0].lower():
                best = (value, middle, spin, 'rational_near_stationary_point')
        assert best is not None
        return dict(point_count=count, stationary_bracket_count=len(brackets),
                    refined_bracket_count=refined, witness=self.witness(best[1], best[2], best[3]),
                    lower=best[0].lower(), direction_disproved=bool(best[0].lower() > self.source.upper()))

    def certify_upper(self, upper, cutoff=Fraction(128), degree=64, max_cells=2000, max_depth=24):
        """Budgeted global upper bound; success requires every allowed cell and tail."""
        upper, cutoff = Fraction(upper), Fraction(cutoff)
        assert cutoff >= H and max_cells > 0
        target = q(upper)
        exterior = self.exterior_upper(cutoff)
        result = dict(proposed_upper=str(upper), energy_cutoff=str(cutoff),
                      exterior_upper=show(exterior), degree=degree, max_cells=max_cells)
        if not exterior <= target:
            return dict(result, proved=False, reason='exterior bound exceeds proposed upper')
        stack = [(spin, max(H, Fraction(spin)), cutoff, 0) for spin in range(int(cutoff)+1)
                 if max(H, Fraction(spin)) < cutoff]
        checked = 0
        coarse_pruned = 0
        largest_upper = exterior
        while stack and checked < max_cells:
            spin, left, right, depth = stack.pop()
            quick = self.exterior_upper(left)
            if quick <= target:
                coarse_pruned += 1
                largest_upper = largest_upper.max(quick)
                continue
            bound = self.cell_bound(spin, left, right, degree, reference=target)
            checked += 1
            if bound['upper'] <= target:
                largest_upper = largest_upper.max(bound['upper'])
                continue
            middle = (left+right)/2
            if self.value(middle, spin).lower() > target:
                return dict(result, proved=False, reason='strict atom exceeds proposed upper',
                            checked_cells=checked, witness=self.witness(middle, spin, 'failed_upper_atom'))
            if depth >= max_depth:
                return dict(result, proved=False, reason='cell depth budget exhausted', checked_cells=checked,
                            unresolved_cell=dict(energy_left=str(left), energy_right=str(right), abs_spin=spin,
                                                 cell_upper=show(bound['upper'])))
            stack.append((spin, middle, right, depth+1))
            stack.append((spin, left, middle, depth+1))
        result.update(checked_cells=checked, coarse_pruned_intervals=coarse_pruned, remaining_cells=len(stack))
        if stack:
            return dict(result, proved=False, reason='cell count budget exhausted')
        result.update(proved=True, global_upper=show(largest_upper.upper()))
        if self.ell[-1] > 0:
            capacity = 1+(largest_upper-self.source)/(self.ell[-1]*self.delta)
            result['conditional_capacity_upper'] = show(capacity.upper())
            result['continuation_excluded'] = bool(largest_upper < self.source)
        return result


def main():
    parser = ArgumentParser()
    parser.add_argument('--functional', type=Path, default=DEFAULT_FUNCTIONAL)
    parser.add_argument('--precision', type=int, default=1024)
    parser.add_argument('--scan-energy', type=Fraction, default=Fraction(64))
    parser.add_argument('--scan-spin', type=int, default=12)
    parser.add_argument('--scan-step', type=Fraction, default=Fraction(1, 8))
    parser.add_argument('--critical-limit', type=int, default=12)
    parser.add_argument('--upper', type=Fraction)
    parser.add_argument('--try-exclusion', action='store_true')
    parser.add_argument('--cutoff', type=Fraction, default=Fraction(128))
    parser.add_argument('--degree', type=int, default=64)
    parser.add_argument('--max-cells', type=int, default=2000)
    parser.add_argument('--max-depth', type=int, default=24)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    functional = ScalarFunctional(args.functional, args.precision)
    scan = functional.scan(args.scan_energy, args.scan_spin, args.scan_step, args.critical_limit)
    lower = scan.pop('lower')
    exterior = functional.exterior_upper(args.cutoff)
    result = dict(precision_bits=args.precision, functional_sha256=digest(args.functional),
                  source_sha256=digest(Path(__file__)), input_sha256=INPUT_HASH,
                  sample_count=len(functional.points), grouped_exponential_count=len(functional.rate),
                  functional_source=show(functional.source), anchor_constant=show(functional.anchor_constant),
                  new_row_coefficient=show(functional.ell[-1]), required_new_increment=show(functional.delta),
                  scan=scan, exterior_cutoff=str(args.cutoff), exterior_upper=show(exterior),
                  old_tail_dependency='Capacity conversion uses the hashed, previously certified exact old-tail enclosure; this program does not reconstruct its feasibility proof.',
                  scope='Rigorous finite lower witnesses and all-spin exterior bound; no global upper unless global.proved is true.')
    proposed = args.upper
    if args.try_exclusion and proposed is None and not scan['direction_disproved']:
        bottom = lower.max(exterior)
        if bottom < functional.source:
            midpoint = (bottom+functional.source.lower())/2
            proposed = Fraction(midpoint.mid().str(int(args.precision*0.302)+12, radius=False, more=True))
    if proposed is not None:
        if lower > q(proposed):
            result['global'] = dict(proved=False, reason='coarse or critical witness exceeds proposed upper', proposed_upper=str(proposed))
        elif scan['direction_disproved'] and args.upper is None:
            result['global'] = dict(proved=False, reason='functional already disproved by strict atom')
        else:
            result['global'] = functional.certify_upper(proposed, args.cutoff, args.degree, args.max_cells, args.max_depth)
    elif args.try_exclusion:
        result['global'] = dict(proved=False, reason=('strict atom already disproves this functional' if scan['direction_disproved']
                                                    else 'no strict margin between diagnostic lower/exterior bounds and source'))
    result['elapsed_seconds'] = time.monotonic()-start
    payload = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(payload)
    print(payload, end='', flush=True)


if __name__ == '__main__':
    main()
