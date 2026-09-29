# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Bounded, noncertifying finite-spin design search with exact Fourier atoms.

Run with uv; the script prints JSON and does not mutate other artifacts.
"""

import argparse
from fractions import Fraction
from functools import lru_cache
import json
import math

import mpmath as mp
import numpy as np
from scipy.optimize import linprog

mp.mp.dps = 100


def rational_mp(q):
    return mp.mpf(q.numerator) / q.denominator


@lru_cache(maxsize=None)
def cospi(q):
    q %= 2
    if q in (Fraction(1, 2), Fraction(3, 2)):
        return mp.mpf(0)
    return mp.cospi(rational_mp(q))


class Filter:
    def __init__(self, degree, r, charge):
        self.m, self.r, self.A = degree, Fraction(str(r)), mp.mpf(str(charge))
        self.l = 1 / (1 + self.r**2)
        self.t = mp.pi * rational_mp(self.r * self.l)
        self.b = self.l / (2 * degree)
        self.period = (2 / self.b).numerator
        weights = {0: mp.mpf(1)}
        for k in range(degree):
            c = cospi(self.b * (2*k + 1))
            factor = {-2: mp.mpf('.25'), -1: -c, 0: c*c + mp.mpf('.5'), 1: -c, 2: mp.mpf('.25')}
            nxt = {}
            for i, w in weights.items():
                for j, v in factor.items():
                    nxt[i+j] = nxt.get(i+j, mp.mpf(0)) + w*v
            weights = nxt
        self.atoms = []
        for k, w in weights.items():
            theta = k * self.b
            denominator = (self.r*self.l)**2 + theta**2
            alpha = mp.pi * rational_mp(self.r*self.l / denominator)
            phase = theta / denominator
            pref = 1 / mp.sqrt(rational_mp(denominator))
            self.atoms.append((w, pref, alpha, phase))
        vacuum = []
        for w, pref, alpha, phase in self.atoms:
            c1, c4 = cospi(phase), cospi(4*phase)
            ordinary = mp.exp(8*self.A*alpha) * (1-2*mp.exp(-4*alpha)*c4+mp.exp(-8*alpha))
            cusp = mp.exp(2*self.A*alpha)/2 * (1+2*mp.exp(-alpha)*c1+mp.exp(-2*alpha))
            vacuum.append(w*pref*(ordinary-cusp))
        self.vacuum = mp.fsum(vacuum)
        assert self.vacuum > 0
        self.logvac = mp.log(self.vacuum)

    @property
    def label(self):
        return f'm={self.m},r={float(self.r):g}'

    def is_null(self, spin):
        return any((self.b*(spin-root)/2).denominator == 1 or (self.b*(spin+root)/2).denominator == 1 for root in range(1, 2*self.m, 2))

    @lru_cache(maxsize=None)
    def multiplier(self, spin):
        if self.is_null(spin):
            return mp.mpf(0)
        c = cospi(self.b*spin)
        return mp.fprod((c-cospi(self.b*root))**2 for root in range(1, 2*self.m, 2))

    def coefficient_mp(self, energy, spin):
        energy = mp.mpf(str(energy))
        direct = self.multiplier(spin)*mp.exp(-self.t*energy) if spin % 2 else 0
        crossed = []
        for q, sign in ((4, -1), (1, mp.mpf('.5')*(-1)**spin)):
            crossed.extend(sign*w*pref*mp.exp(-q*alpha*energy)*cospi(q*phase*spin) for w, pref, alpha, phase in self.atoms)
        return (direct + mp.fsum(crossed)) / self.vacuum

    def signed_log_column(self, points):
        """Stable float log-sum, with exact rational spin nulls and phases."""
        energy = np.array([p[0] for p in points])
        spin = np.array([p[1] for p in points], dtype=int)
        term_logs, term_signs = [], []
        mult = [self.multiplier(int(j)) if j % 2 else 0 for j in spin]
        term_logs.append(np.array([float(mp.log(x)) if x else -np.inf for x in mult])-float(self.t)*energy-float(self.logvac))
        term_signs.append(np.ones(len(points)))
        for q, overall in ((4, -1), (1, .5)):
            parity = (-1.0)**spin if q == 1 else np.ones(len(points))
            for w, pref, alpha, phase in self.atoms:
                cosine = np.array([float(cospi(q*phase*int(j))) for j in spin])
                amplitude = float(mp.sign(w))*overall*parity*cosine
                with np.errstate(divide='ignore'):
                    term_logs.append(float(mp.log(abs(w)*pref))-q*float(alpha)*energy-float(self.logvac)+np.log(abs(amplitude)))
                term_signs.append(np.sign(amplitude))
        logs, signs = np.array(term_logs), np.array(term_signs)
        maximum = np.max(logs, axis=0)
        total = np.sum(signs*np.exp(logs-maximum), axis=0)
        with np.errstate(divide='ignore'):
            return np.sign(total), maximum+np.log(abs(total))


def samples(A, gap, filters, heldout=False):
    points = set()
    offsets = [0, .01, .1, .5, 1, 2, 4, 8, 16]
    if heldout:
        offsets = [.003, .03, .3, .7, 1.5, 3, 6, 12]
    for offset in offsets:
        energy = gap+offset
        points.update((energy, j) for j in range(math.floor(energy)+1))
    levels = [1, 1.2, 1.5, 2, 3, 5, 8, 12, 20, 35, 50, 75, 100]
    fractions = [.01, .1, .25, .5, .75, .9, .99, 1]
    if heldout:
        levels = [1.1, 1.3, 1.7, 2.5, 4, 6.5, 10, 16, 27, 42, 63, 87, 125, 200]
        fractions = [.005, .05, .175, .375, .625, .825, .95, .995, 1]
    for level in levels:
        energy = level*A
        if energy <= gap+16:
            continue
        js = set(range(13))
        for fraction in fractions:
            js.update(math.floor(fraction*energy)+delta for delta in [-1, 0, 1])
        for f in filters:
            for root in range(1, 2*f.m, 2):
                for signed_root in [root, -root]:
                    near = signed_root + f.period*math.floor((energy-signed_root)/f.period)
                    js.update([near-2, near-1, near, near+1, near+2])
        points.update((energy, j) for j in js if 0 <= j <= energy)
    return sorted(points)


def matrix(filters, points):
    signed_logs = [f.signed_log_column(points) for f in filters]
    signs = np.array([x[0] for x in signed_logs]).T
    logs = np.array([x[1] for x in signed_logs]).T
    maximum = np.max(logs, axis=1)
    return signs*np.exp(logs-maximum[:, None]), maximum


def mp_recheck(filters, points, coefficient, selected):
    records = []
    for idx in selected:
        energy, spin = points[int(idx)]
        values = [f.coefficient_mp(energy, spin) for f in filters]
        norm = max(abs(v) for v in values)
        score = mp.fsum(mp.mpf(str(b))*v for b, v in zip(coefficient, values))/norm
        records.append({'E': energy, 'J': spin, 'normalized_score': mp.nstr(score, 25)})
    return records


def solve(filters, A, gap, bound):
    points = samples(A, gap, filters)
    mat, _ = matrix(filters, points)
    n = len(filters)
    result = linprog(np.r_[np.zeros(n), -1.0], A_ub=np.column_stack([-mat, np.ones(len(points))]), b_ub=np.zeros(len(points)), A_eq=np.array([np.r_[np.ones(n), 0.0]]), b_eq=[-1.0], bounds=[(-bound, bound)]*n+[(None, None)], method='highs', options={'primal_feasibility_tolerance': 1e-9, 'dual_feasibility_tolerance': 1e-9})
    out = {'basis': [f.label for f in filters], 'coefficient_bound': bound, 'sample_count': len(points), 'solver_success': bool(result.success), 'solver_message': result.message, 'matrix_zero_entry_count': int(np.sum(mat == 0))}
    if not result.success:
        return out
    coefficient, margin = result.x[:-1], result.x[-1]
    score = mat@coefficient
    dual = -result.ineqlin.marginals
    support = np.flatnonzero(dual > 1e-12)
    dual_rows = [{'E': points[int(i)][0], 'J': points[int(i)][1], 'weight': float(dual[i]), 'normalizer_column': int(np.argmax(abs(mat[i])))} for i in support]
    out.update({'max_min_margin': float(margin), 'vacuum_sum': float(sum(coefficient)), 'vacuum_normalized_coefficient': list(map(float, coefficient)), 'minimum_float_score': float(min(score)), 'active_row_mp_check': mp_recheck(filters, points, coefficient, np.argsort(score)[:8]), 'dual_row': dual_rows})
    heldout = samples(A, gap, filters, heldout=True)
    hmat, _ = matrix(filters, heldout)
    hscore = hmat@coefficient
    out.update({'heldout_count': len(heldout), 'heldout_minimum_float_score': float(min(hscore)), 'heldout_worst_mp_check': mp_recheck(filters, heldout, coefficient, np.argsort(hscore)[:8])})
    # Recompute rows where omitted columns could hide a negative exact value.
    out['finite_sample_claim'] = 'No rigorous feasibility or infeasibility certificate; double LP with selected 100-digit row checks.'
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--grid', choices=['broad', 'near'], default='near')
    parser.add_argument('--degree', type=int, nargs='+', default=[2, 3, 5])
    parser.add_argument('--mixed', action='store_true')
    parser.add_argument('--bound', type=float, default=10)
    args = parser.parse_args()
    A, gap = 100, 80.38
    rgrid = ['.1', '.15', '.2', '.3', '.4', '.6', '.8', '1'] if args.grid == 'broad' else ['.97', '.975', '.98', '.985', '.99', '.995', '1']
    runs = []
    degrees = [args.degree] if args.mixed else [[m] for m in args.degree]
    for group in degrees:
        filters = [Filter(m, r, A) for m in group for r in rgrid]
        runs.append(solve(filters, A, gap, args.bound))
    print(json.dumps({'A': A, 'gap': gap, 'kappa': gap/(2*A), 'precision_digits': mp.mp.dps, 'grid': args.grid, 'r_grid': rgrid, 'method': 'Maximize normalized primary margin with sum(a_i K_i)=-1 and bounded vacuum-normalized signed coefficients.', 'scope': 'Bounded numerical design only; no global positivity, HMR threshold claim, or improved kappa bound.', 'run': runs}, indent=2))


if __name__ == '__main__':
    main()
