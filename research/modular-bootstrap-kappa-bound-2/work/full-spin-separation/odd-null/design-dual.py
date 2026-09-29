# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint>=0.8"]
# ///
"""Rigorous ball-arithmetic replay of finite-node dual witnesses.

The exact rational node and sample values are reconstructed from design JSON.
If an exact square-system solution is positive, no coefficient bound is needed.
"""

import argparse
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path
import re

from flint import arb, arb_mat, ctx

ctx.prec = 512


def rat(q):
    q = Fraction(q)
    return arb(q.numerator) / arb(q.denominator)


@lru_cache(maxsize=None)
def cosine(q):
    q %= 2
    if q in (Fraction(1, 2), Fraction(3, 2)):
        return arb(0)
    return rat(q).cos_pi()


class ExactFilter:
    def __init__(self, degree, r, A):
        self.degree, self.r, self.A = degree, Fraction(r), arb(A)
        self.L = 1 / (1+self.r**2)
        self.t = arb.pi()*rat(self.r*self.L)
        self.b = self.L / (2*degree)
        weights = {0: arb(1)}
        for root in range(1, 2*degree, 2):
            c = cosine(self.b*root)
            factor = {-2: rat(Fraction(1, 4)), -1: -c, 0: c*c+rat(Fraction(1, 2)), 1: -c, 2: rat(Fraction(1, 4))}
            nxt = {}
            for i, w in weights.items():
                for j, z in factor.items():
                    nxt[i+j] = nxt.get(i+j, arb(0)) + w*z
            weights = nxt
        self.atoms = []
        self.vacuum = arb(0)
        for k, w in weights.items():
            theta = k*self.b
            denominator = (self.r*self.L)**2+theta**2
            alpha = arb.pi()*rat(self.r*self.L/denominator)
            phase = theta/denominator
            prefactor = 1/rat(denominator).sqrt()
            self.atoms.append((w, prefactor, alpha, phase))
            ordinary = (8*self.A*alpha).exp()*(1-2*(-4*alpha).exp()*cosine(4*phase)+(-8*alpha).exp())
            cusp = (2*self.A*alpha).exp()/2*(1+2*(-alpha).exp()*cosine(phase)+(-2*alpha).exp())
            self.vacuum += w*prefactor*(ordinary-cusp)
        assert self.vacuum > 0

    def coefficient(self, energy, spin):
        energy = rat(Fraction(str(energy)))
        null = any((self.b*(spin-root)/2).denominator == 1 or (self.b*(spin+root)/2).denominator == 1 for root in range(1, 2*self.degree, 2))
        direct = arb(0)
        if spin % 2 and not null:
            multiplier = arb(1)
            for root in range(1, 2*self.degree, 2):
                multiplier *= (cosine(self.b*spin)-cosine(self.b*root))**2
            direct = multiplier*(-self.t*energy).exp()
        total = direct
        for q, sign in [(4, arb(-1)), (1, arb((-1)**spin)/2)]:
            for w, prefactor, alpha, phase in self.atoms:
                total += sign*w*prefactor*(-q*alpha*energy).exp()*cosine(q*phase*spin)
        return total/self.vacuum


def check(run, charge):
    basis = []
    for label in run['basis']:
        match = re.fullmatch(r'm=(\d+),r=([\d.]+)', label)
        assert match
        basis.append(ExactFilter(int(match[1]), match[2], charge))
    if run['max_min_margin'] >= 0:
        coefficient = [rat(Fraction(str(x))) for x in run['vacuum_normalized_coefficient']]
        failures = []
        for energy, spin in [(20000, 0), (20000, 20000)]:
            values = [f.coefficient(energy, spin) for f in basis]
            selected = 0
            for i in range(1, len(values)):
                if abs(values[i]) > abs(values[selected]):
                    selected = i
            normalizer = abs(values[selected])
            assert normalizer > 0
            score = sum((b*v for b, v in zip(coefficient, values)), arb(0))/normalizer
            failures.append({'E': energy, 'J': spin, 'normalizer_column': selected, 'normalized_score_ball': str(score), 'strictly_negative': bool(score < 0)})
        return {'basis': run['basis'], 'candidate_vacuum_sum_ball': str(sum(coefficient, arb(0))), 'candidate_rejection': failures, 'scope': 'Rejects this fitted candidate only, not the whole broad grid.'}
    rows = run['dual_row']
    matrix, positive_normalizer = [], True
    for row in rows:
        values = [f.coefficient(row['E'], row['J']) for f in basis]
        normalizer = abs(values[row['normalizer_column']])
        positive_normalizer &= bool(normalizer > 0)
        matrix.append([v/normalizer for v in values])
    assert positive_normalizer
    raw = [Fraction(str(row['weight'])) for row in rows]
    total = sum(raw)
    assert all(w > 0 for w in raw)
    weights = [rat(w/total) for w in raw]
    q = [sum((w*row[i] for w, row in zip(weights, matrix)), arb(0)) for i in range(len(basis))]
    v = sum(q, arb(0))/len(q)
    residual = sum((abs(x-v) for x in q), arb(0))
    bound = rat(Fraction(str(run['coefficient_bound'])))
    upper = -v+bound*residual
    bounded_pass = bool(upper < 0)
    square_result = {'attempted': len(rows) == len(basis)}
    if len(rows) == len(basis):
        try:
            solution = arb_mat(matrix).transpose().solve(arb_mat([[1] for _ in basis]))
            values = [solution[i, 0] for i in range(len(rows))]
            square_result.update({'all_weights_strictly_positive': all(w > 0 for w in values), 'exact_dual_weight_ball': [str(w) for w in values]})
        except (ValueError, ZeroDivisionError) as exc:
            square_result.update({'all_weights_strictly_positive': False, 'error': str(exc)})
    return {'basis': run['basis'], 'dual_row_count': len(rows), 'positive_normalizers': positive_normalizer, 'bounded_coefficient_limit': run['coefficient_bound'], 'bounded_upper_margin_ball': str(upper), 'bounded_certificate_pass': bounded_pass, 'residual_l1_ball': str(residual), 'unbounded_coefficient_certificate': square_result}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('source', nargs='+', type=Path)
    args = parser.parse_args()
    records = []
    for path in args.source:
        data = json.loads(path.read_text())
        records.append({'source': path.name, 'A': data['A'], 'gap': data['gap'], 'run': [check(run, data['A']) for run in data['run']]})
    print(json.dumps({'arithmetic': 'Arb real ball arithmetic', 'precision_bits': ctx.prec, 'scope': 'Positive exact duals certify infeasibility for the listed finite angular bases on selected physical support. Candidate-rejection records exclude only their stored coefficient vectors. No assertion for other nodes, degrees, or charges.', 'result': records}, indent=2))


if __name__ == '__main__':
    main()
