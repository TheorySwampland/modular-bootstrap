"""Numerical positive-measure LP with angular constraint and shape-column exchange.

Every result is exploratory: continuous maximization uses finite grids and local
optimization, and the q series is truncated in floating point. No certificate
or optimality claim is made.
"""
from __future__ import annotations
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
import sys
sys.dont_write_bytecode = True
import argparse
import importlib.util
import json
import time
import warnings
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.ndimage import maximum_filter
from scipy.optimize import brentq, linprog, minimize, minimize_scalar
from scipy.special import ellipk

BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('measure_shape_helper', BASE / 'upper-shape-search.py')
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)


def angular_grid(r, theta):
    return s.grid_point(r, np.cos(theta))


def unique_row(points):
    return np.unique(np.asarray(points, dtype=float), axis=0)


def phase(z, shape, weight):
    z = np.atleast_1d(z)
    q = z * (1 - z)
    j = 256 * (1 - q)**3 / q**2
    J, B = shape[:, 0], shape[:, 1]
    shape_log = np.log((j[:, None] - J)**2 + B**2) - 2 * np.log(q[:, None])
    return (-np.log(256 * q) / 12 + np.pi / 6 * ellipk(1 - z) / ellipk(z)
            + shape_log @ weight)


def candidate_report(shape, weight):
    def M(z):
        b, c = s.saddle_row(z, shape)
        return b + c @ weight
    zz = np.linspace(.885, .925, 401)
    mm = np.array([M(z) for z in zz])
    roots = [brentq(M, a, b, xtol=1e-14) for a, b, ma, mb in zip(zz[:-1], zz[1:], mm[:-1], mm[1:]) if ma * mb < 0]
    if not roots:
        return {'root': None, 'M_0896': float(M(.896))}
    root = min(roots, key=lambda z: abs(z - .896))
    z = np.unique(np.r_[np.geomspace(1e-8, .01, 160), np.linspace(.01, root, 1000)])
    alpha = .25 + 6 * sum(weight)
    real = phase(z, shape, weight) + alpha * np.log(z)
    i = int(np.argmax(real))
    opt = minimize_scalar(lambda t: -(phase([t], shape, weight)[0] + alpha * np.log(t)),
                          bounds=(z[max(0, i - 2)], z[min(len(z) - 1, i + 2)]),
                          method='bounded', options={'xatol': 1e-13})
    realmax = max(float(-opt.fun), float(16 * sum(weight) * np.log(2)))
    vacphase = float(phase([root], shape, weight)[0])
    return {'root': float(root), 'mu_reflect': float(s.reflected_mu(root)),
            'vacuum_nome': float(s.nome(root)), 'total_strength': float(sum(weight)),
            'vacuum_phase': vacphase, 'negative_real_phase_maximum_estimate': realmax,
            'negative_real_phase_gap_estimate': vacphase - realmax,
            'other_vacuum_roots_sampled': roots,
            'shape': [{'J': float(J), 'B': float(B), 'n': float(n)}
                      for (J, B), n in zip(shape, weight)]}


class Exchange:
    def __init__(self, args):
        self.args = args
        baseline = json.loads((BASE / 'upper-shape-candidate.json').read_text())['shape']
        oldshape = np.array([[x['J'], x['B']] for x in baseline], dtype=float)
        self.shape = unique_row(np.vstack([s.make_dictionary(), oldshape]))
        th = np.unique(np.r_[0, np.geomspace(.0001, .2, 60), np.linspace(.2, np.pi / 2, 40)])
        rr = np.unique(np.r_[np.geomspace(.000001, .003, 12), np.linspace(.003, 1 / 128, 95)])
        self.pp = unique_row(np.vstack([angular_grid(rr, th),
                                       [[.0068213953, .9994507792], [.0068044678, .99926512365]]]))
        self.vp = angular_grid(np.linspace(.1355, .143, 17), th)
        self.rz = np.unique(np.r_[np.linspace(0, 1, 401), np.linspace(.075, .15, 401),
                                  np.linspace(.85, .925, 201)])
        self.AP = s.robust_damping(s.angular_matrix(self.pp, self.shape))
        self.AV = s.robust_damping(s.angular_matrix(self.vp, self.shape))
        self.PR = s.robust_real(s.real_matrix(self.rz, self.shape))
        self.log = []
        self.best = None
        self.started = time.monotonic()

    def solve(self):
        A = np.vstack([self.AP, self.AV, -self.PR, np.ones((1, len(self.shape)))]) * 1e-4
        b = np.r_[np.full(len(self.pp) + len(self.vp), self.args.damping),
                  np.full(len(self.rz), 1 - self.args.real_floor), self.args.total_bound]
        m0, mc = s.saddle_row(self.args.target, self.shape)
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            opt = linprog(-mc, A_ub=A, b_ub=b, bounds=(0, None), method='highs',
                          options={'threads': 1, 'dual_feasibility_tolerance': 1e-8,
                                   'primal_feasibility_tolerance': 1e-8})
        if not opt.success:
            raise RuntimeError(opt.message)
        weights = opt.x * 1e-4
        active = weights > 1e-11
        return opt, self.shape[active], weights[active], m0 + mc @ weights

    def challenge_angle(self, shape, weight, vacuum=False):
        rr = np.linspace(.1355, .143, 81) if vacuum else np.unique(np.r_[np.geomspace(.00001, .003, 20), np.linspace(.003, 1 / 128, 351)])
        theta = np.unique(np.r_[0, np.geomspace(.00001, .3, 151), np.linspace(.3, np.pi / 2, 71)])
        values = np.empty((len(rr), len(theta)))
        for start in range(0, len(rr), 20):
            pts = angular_grid(rr[start:start + 20], theta)
            values[start:start + 20] = (s.robust_damping(s.angular_matrix(pts, shape)) @ weight).reshape(-1, len(theta))
        where = (values == maximum_filter(values, size=3, mode='nearest')) & (values > (1 if vacuum else 1.6))
        seeds = sorted([(values[i, j], rr[i], theta[j]) for i, j in zip(*np.where(where))], reverse=True)
        if not seeds:
            i, j = np.unravel_index(np.argmax(values), values.shape)
            seeds = [(values[i, j], rr[i], theta[j])]
        out = []
        rscale = 100 if vacuum else 128
        lo, hi = (rr[0] * rscale, rr[-1] * rscale)
        for val, r, th in seeds[:70]:
            def fun(p):
                return -(s.robust_damping(s.angular_matrix([[p[0] / rscale, np.cos(p[1])]], shape)) @ weight)[0]
            opt = minimize(fun, [r * rscale, th], method='Nelder-Mead',
                           bounds=[(lo, hi), (0, np.pi / 2)],
                           options={'xatol': 2e-11, 'fatol': 2e-10, 'maxiter': 700})
            point = np.array([opt.x[0] / rscale, np.cos(opt.x[1])])
            if not any(np.linalg.norm((point - item['point']) * [128, 1]) < 1e-7 for item in out):
                out.append({'value': float(-opt.fun), 'point': point})
        out.sort(key=lambda t: -t['value'])
        return out

    def challenge_real(self, shape, weight):
        z = np.unique(np.r_[np.linspace(0, 1, 10001), np.linspace(.075, .15, 10001)])
        p = 1 + s.robust_real(s.real_matrix(z, shape)) @ weight
        ind = np.r_[0, np.flatnonzero((p[1:-1] < p[:-2]) & (p[1:-1] < p[2:])) + 1, len(z) - 1]
        out = []
        for i in ind:
            if i == 0 or i == len(z) - 1:
                out.append({'value': float(p[i]), 'point': float(z[i])})
                continue
            opt = minimize_scalar(lambda zz: (1 + s.robust_real(s.real_matrix([zz], shape)) @ weight)[0],
                                  bounds=(z[i - 1], z[i + 1]), method='bounded', options={'xatol': 1e-14})
            out.append({'value': float(opt.fun), 'point': float(opt.x)})
        out.sort(key=lambda t: t['value'])
        return out

    def add_cut(self, primary, vacuum, real):
        pp = unique_row([x['point'] for x in primary if x['value'] > self.args.damping - .003])
        vp = unique_row([x['point'] for x in vacuum if x['value'] > self.args.damping - .003])
        rz = np.array([x['point'] for x in real if x['value'] < self.args.real_floor + .003])
        if pp.size:
            self.pp = np.vstack([self.pp, pp])
            self.AP = np.vstack([self.AP, s.robust_damping(s.angular_matrix(pp, self.shape))])
        if vp.size:
            self.vp = np.vstack([self.vp, vp])
            self.AV = np.vstack([self.AV, s.robust_damping(s.angular_matrix(vp, self.shape))])
        if rz.size:
            self.rz = np.r_[self.rz, rz]
            self.PR = np.vstack([self.PR, s.robust_real(s.real_matrix(rz, self.shape))])
        return len(pp), len(vp), len(rz)

    def price(self, opt):
        dual = opt.ineqlin.marginals
        i = len(self.pp)
        yp = dual[:i]
        yv = dual[i:i + len(self.vp)]
        yr = dual[i + len(self.vp):-1]
        masks = [np.abs(y) > 1e-8 for y in [yp, yv, yr]]
        pp, vp, rz = self.pp[masks[0]], self.vp[masks[1]], self.rz[masks[2]]
        yp, yv, yr = yp[masks[0]], yv[masks[1]], yr[masks[2]]
        def cost(shape):
            _, mc = s.saddle_row(self.args.target, shape)
            out = -mc.copy() - dual[-1] * 1e-4
            if len(pp): out -= (yp @ s.robust_damping(s.angular_matrix(pp, shape))) * 1e-4
            if len(vp): out -= (yv @ s.robust_damping(s.angular_matrix(vp, shape))) * 1e-4
            if len(rz): out += (yr @ s.robust_real(s.real_matrix(rz, shape))) * 1e-4
            return out
        Js = np.linspace(11000, 45000, 137)
        Bs = np.geomspace(200, 25000, 51)
        dictionary = np.array([(J, B) for J in Js for B in Bs])
        pricing = cost(dictionary)
        seeds = np.argsort(pricing)[:30]
        result = []
        for k in seeds:
            J, B = dictionary[k]
            fun = lambda p: cost([[p[0] * 25000, np.exp(p[1])]])[0]
            fit = minimize(fun, [J / 25000, np.log(B)], method='Nelder-Mead',
                           bounds=[(11000 / 25000, 45000 / 25000), (np.log(200), np.log(25000))],
                           options={'xatol': 1e-9, 'fatol': 1e-8, 'maxiter': 500})
            new = np.array([fit.x[0] * 25000, np.exp(fit.x[1])])
            if any(np.linalg.norm((new - x[1]) / [25000, 10000]) < .003 for x in result):
                continue
            if np.min(np.linalg.norm((self.shape - new) / [25000, 10000], axis=1)) < 1e-6:
                continue
            result.append((float(fit.fun), new))
        result.sort(key=lambda t: t[0])
        improved = [item for item in result[:8] if item[0] < -self.args.price_tolerance]
        if improved:
            shape = np.array([p for _, p in improved])
            self.shape = np.vstack([self.shape, shape])
            self.AP = np.column_stack([self.AP, s.robust_damping(s.angular_matrix(self.pp, shape))])
            self.AV = np.column_stack([self.AV, s.robust_damping(s.angular_matrix(self.vp, shape))])
            self.PR = np.column_stack([self.PR, s.robust_real(s.real_matrix(self.rz, shape))])
        return [{'reduced_cost': c, 'J': float(p[0]), 'B': float(p[1])} for c, p in improved]

    def write(self):
        self.args.output.write_text(json.dumps({
            'status': 'NUMERICAL_CONSTRAINT_AND_COLUMN_EXCHANGE_ONLY',
            'target_v': self.args.target, 'damping_bound': self.args.damping,
            'real_floor': self.args.real_floor, 'independent_strength_perturbation': .001,
            'primary_domain': [0, 1 / 128], 'vacuum_radial_domain': [.1355, .143],
            'price_domain': {'J': [11000, 45000], 'B': [200, 25000]},
            'best': self.best, 'iteration': self.log,
            'column_count': len(self.shape), 'constraint_count': [len(self.pp), len(self.vp), len(self.rz)],
            'seconds': time.monotonic() - self.started,
            'limitation': 'Finite q polynomial and finite-grid/local challenges; neither continuous feasibility nor measure optimality is certified.'
        }, indent=2) + '\n')

    def run(self):
        for iteration in range(self.args.iterations):
            opt, shape, weight, targetM = self.solve()
            primary = self.challenge_angle(shape, weight)
            vacuum = self.challenge_angle(shape, weight, True)
            real = self.challenge_real(shape, weight)
            stable = (primary[0]['value'] < self.args.damping + self.args.cut_tolerance and
                      vacuum[0]['value'] < self.args.damping + self.args.cut_tolerance and
                      real[0]['value'] > self.args.real_floor - self.args.cut_tolerance)
            report = candidate_report(shape, weight)
            row = {'iteration': iteration, 'support': len(shape), 'dictionary': len(self.shape),
                   'target_M': float(targetM), 'primary_challenge': {'value': primary[0]['value'], 'point': primary[0]['point'].tolist()},
                   'vacuum_challenge': {'value': vacuum[0]['value'], 'point': vacuum[0]['point'].tolist()},
                   'real_challenge': real[0], 'challenge_stable': bool(stable), **report}
            if stable and report.get('root') and (self.best is None or report['root'] > self.best['root']):
                self.best = row.copy()
            # Pricing uses the duals before newly challenged rows are appended.
            new_columns = self.price(opt) if stable or iteration % 5 == 4 else []
            row['new_column'] = new_columns
            row['new_cut_count'] = self.add_cut(primary, vacuum, real)
            self.log.append(row)
            self.write()
            print(json.dumps(row), flush=True)
            if stable and not new_columns:
                break


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    parser.add_argument('--target', type=float, default=.896)
    parser.add_argument('--damping', type=float, default=1.97)
    parser.add_argument('--real-floor', type=float, default=.03)
    parser.add_argument('--total-bound', type=float, default=.01)
    parser.add_argument('--iterations', type=int, default=35)
    parser.add_argument('--cut-tolerance', type=float, default=2e-5)
    parser.add_argument('--price-tolerance', type=float, default=1e-4)
    args = parser.parse_args()
    Exchange(args).run()

if __name__ == '__main__':
    main()
