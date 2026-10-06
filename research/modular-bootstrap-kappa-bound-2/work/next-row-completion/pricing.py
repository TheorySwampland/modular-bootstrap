"""Rigorous fixed-basis one-column insertion from the certified 442-node tail.

Run with uv run --with numpy --with scipy --with python-flint==0.9.0
python <this-file>. Only six prescribed atoms are considered by default.
"""
from __future__ import annotations
from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time
sys.dont_write_bytecode = True

import numpy as np
from scipy.linalg import qr
from flint import arb, arb_mat, ctx

OUT = Path(__file__).resolve().parent
WORK = OUT.parent
BASE = WORK / 'continuum-capacity'
SEQUENCE = WORK / 'prefix-sequence'
INPUT = {
    'partial-certificate.json': 'd731aba48c6ad1a59e5a36cd5f10c67b5bb5741f00ab597fbece077d3cbfa312',
    'precise-active.csv': '6e070cd2d4478d1713c9e4a58b3289ea39e201e119ac69441ddb93719c3f70ce',
    'functional.csv': 'cde0ac522ae84b167a7dbde6148beefc6c7e35ee9834086ff12990544466d472',
}
OTHER = {
    'stage03-prefix.csv': '735a45eb3b63632dfc694d64877c066027825b846e1079705df1a786d1a58fec',
    'stage03-tail.csv': '2d485c971343fd104bd35e3715a034d6365597330b7b88916e7595956734a56d',
    'stage04-sample.json': '93fad5488ee45e72cfe2e48cdd9d66dc833ba6830720b75ed692507c84104e77',
}
DEFAULT_ATOM = [
    (Fraction(32387181728157, 1099511627776), 0),
    (Fraction(1793, 64), 22),
    (Fraction(225, 8), 0),
    (Fraction(147, 4), 19),
    (Fraction(273, 8), 2),
    (Fraction(121), 0),
]


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def q(value):
    if isinstance(value, arb):
        return value
    value = Fraction(value)
    return arb(value.numerator)/value.denominator


def show(value):
    return value.str(60)


def maximum(values):
    iterator = iter(values)
    result = next(iterator)
    for value in iterator:
        result = result.max(value)
    return result


def minimum(values):
    iterator = iter(values)
    result = next(iterator)
    for value in iterator:
        result = result.min(value)
    return result


class FrozenTail:
    def __init__(self, precision=2048):
        assert precision >= 1536
        ctx.prec = precision
        self.precision = precision
        for name, expected in INPUT.items():
            assert digest(BASE/name) == expected, name
        for name, expected in OTHER.items():
            assert digest(SEQUENCE/name) == expected, name
        self.certificate = json.loads((BASE/'partial-certificate.json').read_text())
        for name, expected in self.certificate['hash'].items():
            assert digest(BASE/name) == expected, name
        assert self.certificate['tail_parity_columns'] == 442
        assert self.certificate['sample_count'] == 150
        self.points = [tuple(map(Fraction, point))
                       for point in json.loads((SEQUENCE/'stage04-sample.json').read_text())]
        assert len(self.points) == 151 and self.points[-1] == (Fraction(5, 64), Fraction(1))
        self.anchor = self.points.index((Fraction(0), Fraction(2)))
        with (SEQUENCE/'stage03-prefix.csv').open() as stream:
            self.prefix = [(Fraction(row['energy']), int(row['abs_spin']),
                            int(row['integer_multiplicity_each_sign'])*(2 if int(row['abs_spin']) else 1))
                           for row in csv.DictReader(stream)]
        assert self.prefix[0] == (Fraction(6), 0, 1)
        assert all(6 <= e <= 28 and 0 <= j <= e and w > 0 for e, j, w in self.prefix)
        with (BASE/'precise-active.csv').open() as stream:
            active = list(csv.DictReader(stream))
        self.energy = [Fraction(row['energy']) for row in active]
        self.spin = [int(row['abs_spin']) for row in active]
        self.guess = [Fraction(row['scaled_weight_guess']) for row in active]
        assert len(active) == 442 and len(set(zip(self.energy, self.spin))) == 442
        assert all(e > 28 and 0 <= j <= e and u > 0
                   for e, j, u in zip(self.energy, self.spin, self.guess))
        with (BASE/'functional.csv').open() as stream:
            functional = {int(row['sample_index']): Fraction(row['exact_normalized_row_coefficient'])
                          for row in csv.DictReader(stream)}
        assert set(functional) == set(range(151))
        self.ell = [q(functional[i]) for i in range(151)]
        self.pi = arb.pi()
        self.scale = []
        self.reference = [2*self.pi*q(30).sqrt()*((q(e)+j).sqrt()+(q(e)-j).sqrt())
                          for e, j in zip(self.energy, self.spin)]
        self.column_scale = [reference.exp() for reference in self.reference]
        self.matrix = []
        self.rhs = []
        energies = sorted(set(self.energy) | {e for e, _, _ in self.prefix})
        spins = sorted(set(self.spin) | {j for _, j, _ in self.prefix})
        for x, y in self.points:
            sx, sy = self.image(x, y)
            scale = (-60*self.pi/q(min(y, sy))).exp()
            self.scale.append(scale)
            first = {e: q(y).sqrt()*(-2*self.pi*q(y)*q(e)).exp() for e in energies}
            second = {e: q(sy).sqrt()*(-2*self.pi*q(sy)*q(e)).exp() for e in energies}
            first_phase = {j: (2*self.pi*q(x)*j).cos() for j in spins}
            second_phase = {j: (2*self.pi*q(sx)*j).cos() for j in spins}
            def kernel(e, j):
                return first[e]*first_phase[j]-second[e]*second_phase[j]
            self.matrix.append([scale*column*kernel(e, j)
                                for e, j, column in zip(self.energy, self.spin, self.column_scale)])
            fixed = self.vacuum(x, y)-self.vacuum(sx, sy)
            fixed += sum(weight*kernel(e, j) for e, j, weight in self.prefix)
            self.rhs.append(-scale*fixed)
        original_basis = self.certificate['basis_indices']
        assert len(original_basis) == len(set(original_basis)) == 150
        fixed = [j for j in range(442) if j not in original_basis]
        reconstruction = arb_mat([[row[j] for j in original_basis] for row in self.matrix[:150]])
        target = arb_mat([[rhs-sum(row[j]*q(self.guess[j]) for j in fixed)]
                          for row, rhs in zip(self.matrix[:150], self.rhs[:150])])
        solved = reconstruction.solve(target, algorithm='precond')
        self.u = [q(value) for value in self.guess]
        for i, j in enumerate(original_basis):
            self.u[j] = solved[i, 0]
        assert all(value > 0 for value in self.u)
        self.weight = [u*column for u, column in zip(self.u, self.column_scale)]
        for row, rhs in zip(self.matrix[:150], self.rhs[:150]):
            assert (sum(a*u for a, u in zip(row, self.u))-rhs).contains(0)
        self.A = q(2).sqrt()*(self.vacuum(0, 2)-self.vacuum(0, Fraction(1, 2)))
        self.A -= self.prefix_thermal(Fraction(1, 2))-2*self.prefix_thermal(2)
        assert self.A > 0
        self.probability = [self.anchor_kernel(e)*weight/self.A
                            for e, weight in zip(self.energy, self.weight)]
        assert (sum(self.probability)-1).contains(0)
        self.deficit = self.rhs[-1]-sum(a*u for a, u in zip(self.matrix[-1], self.u))
        assert self.deficit > 0
        with (SEQUENCE/'stage03-tail.csv').open() as stream:
            old = [(Fraction(row['energy']), int(row['abs_spin']), arb(row['exact_total_weight_enclosure']))
                   for row in csv.DictReader(stream)]
        old_value = self.scale[-1]*sum(weight*self.kernel(150, e, j) for e, j, weight in old)
        self.original_deficit = self.rhs[-1]-old_value
        assert self.original_deficit > 0
        self.capacity = 1-self.deficit/self.original_deficit
        assert self.capacity.overlaps(arb(self.certificate['certified_correction_capacity']))
        # QR is support discovery only; the resulting relative matrix is solved
        # and all positivity statements are checked with Arb below.
        weighted = [[a*u for a, u in zip(row, self.u)] for row in self.matrix[:150]]
        floats = np.array([[float(value) for value in row] for row in weighted])
        equil = np.maximum(np.max(abs(floats), axis=1), 1e-100)
        _, _, pivot = qr(floats/equil[:, None], mode='economic', pivoting=True)
        self.basis = list(map(int, pivot[:150]))
        self.relative_matrix = arb_mat([[row[j] for j in self.basis] for row in weighted])
        self.new_basis_row = [self.matrix[-1][j]*self.u[j] for j in self.basis]
        self.basis_probability = sum(self.probability[j] for j in self.basis)
        assert self.basis_probability > 0 and self.basis_probability < 1

    @staticmethod
    def image(x, y):
        denominator = x*x+y*y
        return -x/denominator, y/denominator

    def vacuum(self, x, y):
        x, y = q(x), q(y)
        return y.sqrt()*((60*self.pi*y).exp()-2*(2*self.pi*x).cos()*(58*self.pi*y).exp()
                          +(56*self.pi*y).exp())

    def prefix_thermal(self, t):
        return sum(weight*(-2*self.pi*q(t)*q(e)).exp() for e, _, weight in self.prefix)

    def anchor_kernel(self, energy):
        return (-self.pi*q(energy)).exp()*(1-2*(-3*self.pi*q(energy)).exp())

    def kernel(self, index, energy, spin):
        x, y = self.points[index]
        sx, sy = self.image(x, y)
        return (q(y).sqrt()*(-2*self.pi*q(y)*q(energy)).exp()*(2*self.pi*q(x)*spin).cos()
                -q(sy).sqrt()*(-2*self.pi*q(sy)*q(energy)).exp()*(2*self.pi*q(sx)*spin).cos())

    def evaluate(self, atoms, eta=Fraction(99, 100)):
        eta = Fraction(eta)
        assert 0 < eta < 1
        assert all(e > 28 and isinstance(j, int) and 0 <= j <= e for e, j in atoms)
        physical_mass = [self.A/self.anchor_kernel(e) for e, _ in atoms]
        columns = [[mass*scale*self.kernel(i, energy, spin)
                    for (energy, spin), mass in zip(atoms, physical_mass)]
                   for i, scale in enumerate(self.scale)]
        response = self.relative_matrix.solve(arb_mat(columns[:150]), algorithm='precond')
        result = []
        for column, ((energy, spin), mass) in enumerate(zip(atoms, physical_mass)):
            h = [response[i, column] for i in range(150)]
            assert (sum(self.probability[j]*value for j, value in zip(self.basis, h))-1).contains(0)
            largest = maximum(h).max(1/self.basis_probability)
            assert largest > 0
            limit = 1/largest
            # The endpoint of an Arb ball is an exact dyadic rational.
            upper_rational = Fraction(str(largest.upper().fmpq()))
            safe = eta/upper_rational
            factors = [1-q(safe)*value for value in h]
            assert all(factor > 0 for factor in factors)
            # Exact arithmetic gives factors >= 1-eta. At the leaving node the
            # two interval enclosures can meet, so verify strict positivity.
            schur = columns[-1][column]-sum(a*value for a, value in zip(self.new_basis_row, h))
            safe_gain = q(safe)*schur
            endpoint_gain = limit*schur
            # The old-row repair is analytic; this verifies its interval reconstruction.
            for i in range(150):
                defect = q(safe)*(columns[i][column]-sum(self.relative_matrix[i, j]*h[j] for j in range(150)))
                assert defect.contains(0)
            possible = [i for i, value in enumerate(h) if value.upper() >= maximum(h).lower()]
            definite = None
            if len(possible) == 1:
                i = possible[0]
                assert h[i] > 0 and all(h[i].lower() > h[j].upper() for j in range(150) if j != i)
                j = self.basis[i]
                definite = dict(basis_position=i, support_index=j, energy=str(self.energy[j]),
                                abs_spin=self.spin[j], response=show(h[i]))
            membership = [j for j, pair in enumerate(zip(self.energy, self.spin)) if pair == (energy, spin)]
            completion = False
            if schur > 0:
                required = self.deficit/schur
                completion = all(1-required*value > 0 for value in h)
            else:
                required = None
            result.append(dict(
                energy=str(energy), abs_spin=spin, existing_support_index=membership,
                existing_basis_atom=bool(membership and membership[0] in self.basis),
                committed_functional_value=show(sum(coefficient*row[column] for coefficient, row in zip(self.ell, columns))),
                signed_schur_response=show(schur), maximum_response=show(largest),
                maximal_probability_step=show(limit), maximal_physical_pair_weight=show(limit*mass),
                endpoint_gain=show(endpoint_gain), endpoint_fraction_of_remaining_deficit=show(endpoint_gain/self.deficit),
                positive_forward_gain_certified=bool(schur > 0),
                safe_probability_step=str(safe), safe_probability_step_enclosure=show(q(safe)),
                safe_physical_pair_weight=show(q(safe)*mass), minimum_remaining_basis_fraction=show(minimum(factors)),
                safe_gain=show(safe_gain), safe_fraction_of_remaining_deficit=show(safe_gain/self.deficit),
                resulting_total_capacity=show(self.capacity+safe_gain/self.original_deficit),
                definite_leaving_atom=definite, possible_leaving_count=len(possible),
                strict_completion_on_this_ray=bool(completion),
                required_probability_for_completion=show(required) if required is not None else None,
            ))
        return result


def parse_atom(value):
    energy, spin = value.split(',')
    return Fraction(energy), int(spin)


def main():
    parser = ArgumentParser()
    parser.add_argument('--precision', type=int, default=2048)
    parser.add_argument('--atom', type=parse_atom, action='append')
    parser.add_argument('--eta', type=Fraction, default=Fraction(99, 100))
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    baseline = FrozenTail(args.precision)
    atom = args.atom if args.atom is not None else DEFAULT_ATOM
    result = dict(precision_bits=args.precision, baseline_input_hash=INPUT, other_input_hash=OTHER,
                  source_sha256=digest(Path(__file__)), old_sample_count=150, baseline_column_count=442,
                  reconstructed_capacity=show(baseline.capacity), remaining_new_row_deficit=show(baseline.deficit),
                  original_new_row_deficit=show(baseline.original_deficit), chosen_qr_basis=baseline.basis,
                  chosen_basis_probability=show(baseline.basis_probability), safety_fraction=str(args.eta),
                  atom=baseline.evaluate(atom, args.eta), elapsed_seconds=time.monotonic()-start,
                  scope='Exact fixed-basis positive-insertion directions only. Signed endpoint gains are not a continuum or finite-pool optimum; no negative insertion/removal directions are optimized.')
    payload = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(payload)
    print(payload, end='', flush=True)


if __name__ == '__main__':
    main()
