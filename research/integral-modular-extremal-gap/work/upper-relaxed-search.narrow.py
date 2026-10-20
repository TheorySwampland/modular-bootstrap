"""Numerical search in the enlarged real-phase class, without any P constraint.

LP rows retain robust primary/vacuum angular damping, the affine whole-cell
negative-vacuum envelope, and the scalar negative-primary mass condition.
All output remains numerical: no interval or global optimality claim is made.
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
from pathlib import Path
import numpy as np
from scipy.ndimage import maximum_filter
from scipy.optimize import brentq, linprog, minimize, minimize_scalar
from scipy.special import ellipk

BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('old_measure_search', BASE / 'upper-measure-search.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
s = m.s
old_angular_matrix = s.angular_matrix


def angular_matrix(points, shape):
    """Stable divided modulus difference near the removable angular endpoint."""
    points = np.asarray(points, dtype=float)
    out = old_angular_matrix(points, shape)
    theta = np.arccos(np.clip(points[:, 1], -1, 1))
    small = (theta > 0) & (theta < .001)
    if not np.any(small):
        return out
    r, th = points[small, 0], theta[small]
    q = r * r
    delta = np.zeros((len(q), 3), dtype=complex)
    power = np.ones(len(q))
    for k in range(1, s.N + 1):
        power *= q
        delta += (power * np.expm1(2j * k * th))[:, None] * s.BASIS[:, k]
    amp = s.shape_amp(shape)
    real = s.basis_at(q) @ amp
    ratio = (delta @ amp) / real
    difference = 2 * ratio.real + abs(ratio)**2
    y = 2 * np.sin(th / 2)**2
    with np.errstate(divide='ignore', invalid='ignore'):
        stable = ((1 + r)**2 / (2 * r * y))[:, None] * np.log1p(difference)
    # Away from a zero this is stable. Very close to an actual complex zero,
    # retain the direct complex modulus to avoid rounding 1+diff to zero.
    use = (difference > -.9) & np.isfinite(stable)
    old = out[small]
    old[use] = stable[use]
    out[small] = old
    return out


def H_shape(ss, shape):
    ss = np.atleast_1d(ss)[:, None]
    J, B = shape[:, 0], shape[:, 1]
    return ((1 - ss)**3 - J * ss**2 / 256)**2 + B**2 * ss**4 / 65536


def base_phase(z):
    z = np.atleast_1d(z)
    ss = z * (1 - z)
    return -np.log(256 * ss) / 12 + np.pi * ellipk(1 - z) / (6 * ellipk(z))


def shape_phase(v, shape):
    ss = v * (1 - v)
    j = 256 * (1 - ss)**3 / ss**2
    return np.log((j - shape[:, 0])**2 + shape[:, 1]**2) - 2 * np.log(ss)


def envelope_row(v, shape, count=600):
    """U_cell-Psi(v)=base+coefficient@n, using endpoint maxima of H(s)."""
    z = np.unique(np.r_[0, np.geomspace(1e-7, .01, 70), np.linspace(.01, v, count + 1)])
    lo, hi = z[:-1], z[1:]
    slo, shi = lo * (1 - lo), hi * (1 - hi)
    smin, smax = np.minimum(slo, shi), np.maximum(slo, shi)
    smax[(lo <= .5) & (hi >= .5)] = .25
    hmax = np.maximum(H_shape(smin, shape), H_shape(smax, shape))
    g = np.zeros(len(lo))
    positive = lo > 0
    g[positive] = np.log(16 / lo[positive]) - np.pi * ellipk(1 - lo[positive]) / ellipk(lo[positive])
    base = -np.log1p(-hi) / 12 - g / 6 - base_phase([v])[0]
    coef = 16 * np.log(2) - 6 * np.log1p(-hi[:, None]) + np.log(hmax) - shape_phase(v, shape)
    return base, coef + .001 * abs(coef), np.column_stack([lo, hi])


def scalar_mass_bound(v):
    w = 1 - v
    H = 1 - 4 * (1 - w) * ellipk(w)**2 / np.pi**2
    mu = float(s.reflected_mu(v))
    return (mu / H - .125) / (3 * 1.001)


def root_report(shape, weight, target):
    def M(z):
        b, c = s.saddle_row(z, shape)
        return b + c @ weight
    zz = np.unique(np.r_[np.linspace(.80, .974, 600), np.linspace(max(.80, target - .02), min(.974, target + .02), 500)])
    mm = np.array([M(z) for z in zz])
    roots = [brentq(M, a, b, xtol=1e-14) for a, b, ma, mb in zip(zz[:-1], zz[1:], mm[:-1], mm[1:]) if ma * mb < 0]
    if not roots:
        return {'root': None, 'M_target': float(M(target))}
    v = min(roots, key=lambda z: abs(z - target))
    N = float(sum(weight)); w = 1 - v
    H = 1 - 4 * (1 - w) * ellipk(w)**2 / np.pi**2
    mu = float(s.reflected_mu(v))
    mix = v * (1 - v) / (4 * (v * (1 - v) + 2))
    b, C, cell = envelope_row(v, shape, 1400)
    env = b + C @ weight
    j = int(np.argmax(env))
    z = np.unique(np.r_[np.geomspace(1e-8, .01, 200), np.linspace(.01, v, 2000)])
    real = m.phase(z, shape, weight) + (.25 + 6 * N) * np.log(z)
    i = int(np.argmax(real))
    opt = minimize_scalar(lambda z: -(m.phase([z], shape, weight)[0] + (.25 + 6 * N) * np.log(z)),
                          bounds=(z[max(0, i - 2)], z[min(len(z) - 1, i + 2)]), method='bounded', options={'xatol': 1e-13})
    realmax = max(float(-opt.fun), 16 * N * np.log(2))
    vacphase = float(m.phase([v], shape, weight)[0])
    # P is a diagnostic only. It is never a constraint or acceptance gate.
    zp = np.unique(np.r_[np.linspace(0, 1, 4001), np.linspace(.06, .16, 8001)])
    P = 1 + s.robust_real(s.real_matrix(zp, shape)) @ weight
    k = int(np.argmin(P))
    return {'root': float(v), 'mu_reflect': mu, 'vacuum_nome': float(s.nome(v)),
            'total_strength': N, 'negative_vacuum_cell_gap': float(-max(env)),
            'negative_vacuum_worst_cell': cell[j].tolist(),
            'negative_real_phase_gap_estimate': vacphase - realmax,
            'vacuum_phase': vacphase, 'negative_real_phase_maximum_estimate': realmax,
            'scalar_primary_margin': float(mu - (.125 + 3 * 1.001 * N) * H),
            'mixing_margin': float(1 / 85 - mix), 'vacuum_height': float(-np.log(s.nome(v)) / np.pi),
            'primary_reflected_nome': float(s.nome(w)),
            'removed_P_diagnostic': {'minimum_sampled': float(P[k]), 'z': float(zp[k])},
            'vacuum_roots_sampled': roots,
            'shape': [{'J': float(J), 'B': float(B), 'n': float(n)} for (J, B), n in zip(shape, weight)]}


class Relaxed:
    def __init__(self, args):
        self.args = args
        self.target = args.target
        if args.adaptive_primary:
            self.args.primary_upper = min(1 / 128, args.adaptive_primary * s.nome(1 - self.target))
        old = json.loads((BASE / 'upper-measure-search.best.json').read_text())['shape']
        baseline = np.array([[x['J'], x['B']] for x in old], dtype=float)
        large = np.array([(J, B) for J in range(30000, 90001, 3000) for B in [200, 500, 1500, 4000, 9000, 18000, 30000, 45000]], dtype=float)
        self.shape = m.unique_row(np.vstack([s.make_dictionary(), baseline, large]))
        self.seed_peak = []
        if args.low_j:
            low = np.array([(J, B) for J in range(0, 11001, 1000) for B in [200, 500, 1500, 4000, 9000, 18000, 30000, 45000]], dtype=float)
            self.shape = m.unique_row(np.vstack([self.shape, low]))
        if args.min_width < 200:
            narrow = np.array([(J, B) for J in range(21000, 23501, 125)
                               for B in np.unique([args.min_width, 100, 200])], dtype=float)
            self.shape = m.unique_row(np.vstack([self.shape, narrow]))
        if args.seed_record:
            record = json.loads(args.seed_record.read_text())
            seed = np.array([[x['J'], x['B']] for t in record['iteration'] for x in t['shape']])
            self.shape = m.unique_row(np.vstack([self.shape, seed]))
            self.seed_peak = [t['primary_challenge']['point'] for t in record['iteration']]
        self.theta = np.unique(np.r_[0, np.geomspace(.000001, .2, 100), np.linspace(.2, np.pi / 2, 40)])
        rr = np.unique(np.r_[np.geomspace(.000001, .003, 12), np.linspace(.003, args.primary_upper, 100)])
        oldpeak = json.loads((BASE / 'upper-measure-search.best.json').read_text())['primary_maximum_list']
        self.pc = np.array([x['point'] for x in oldpeak])
        if self.seed_peak:
            self.pc = np.vstack([self.pc, self.seed_peak])
        self.pp = m.unique_row(np.vstack([m.angular_grid(rr, self.theta), [x['point'] for x in oldpeak]]))
        self.AP = s.robust_damping(angular_matrix(self.pp, self.shape))
        self.refresh_target(self.target)
        self.log = []; self.best = None; self.started = time.monotonic()

    def refresh_target(self, target):
        self.target = float(target)
        if self.args.adaptive_primary:
            self.args.primary_upper = min(1 / 128, self.args.adaptive_primary * s.nome(1 - self.target))
            rr = np.unique(np.r_[np.geomspace(.000001, .003, 12), np.linspace(.003, self.args.primary_upper, 100)])
            active = self.pc[self.pc[:, 0] <= self.args.primary_upper]
            self.pp = m.unique_row(np.vstack([m.angular_grid(rr, self.theta), active]))
            self.AP = s.robust_damping(angular_matrix(self.pp, self.shape))
        rv = s.nome(self.target)
        self.vrange = [rv - self.args.vacuum_band, rv + self.args.vacuum_band]
        self.vp = m.angular_grid(np.linspace(*self.vrange, 17), self.theta)
        self.AV = s.robust_damping(angular_matrix(self.vp, self.shape))
        self.E0, self.EC, self.ecell = envelope_row(self.target, self.shape, self.args.envelope_cells)

    def solve(self):
        A = np.vstack([self.AP, self.AV, self.EC, np.ones((1, len(self.shape)))]) * 1e-4
        b = np.r_[np.full(len(self.pp) + len(self.vp), self.args.damping),
                  -self.args.envelope_gap - self.E0, min(.01, scalar_mass_bound(self.target))]
        _, mc = s.saddle_row(self.target, self.shape)
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            opt = linprog(-mc, A_ub=A, b_ub=b, bounds=(0, None), method='highs',
                          options={'threads': 1, 'dual_feasibility_tolerance': 1e-8, 'primal_feasibility_tolerance': 1e-8})
        if not opt.success:
            raise RuntimeError(opt.message)
        weight = opt.x * 1e-4
        active = weight > 1e-11
        return opt, self.shape[active], weight[active]

    def challenge_angle(self, shape, weight, vacuum_range=None):
        rr = np.linspace(*vacuum_range, 81) if vacuum_range is not None else np.unique(np.r_[np.geomspace(.00001, .003, 20), np.linspace(.003, self.args.primary_upper, 401)])
        theta = np.unique(np.r_[0, np.geomspace(.000001, .3, 221), np.linspace(.3, np.pi / 2, 71)])
        values = np.empty((len(rr), len(theta)))
        for start in range(0, len(rr), 20):
            values[start:start + 20] = (s.robust_damping(angular_matrix(m.angular_grid(rr[start:start + 20], theta), shape)) @ weight).reshape(-1, len(theta))
        where = (values == maximum_filter(values, size=3, mode='nearest')) & (values > (1 if vacuum_range is not None else 1.6))
        seeds = sorted([(values[i, j], rr[i], theta[j]) for i, j in zip(*np.where(where))], reverse=True)
        if not seeds:
            i, j = np.unravel_index(np.argmax(values), values.shape); seeds = [(values[i, j], rr[i], theta[j])]
        out = []; scale = 100 if vacuum_range is not None else 128
        for val, r, th in seeds[:80]:
            fun = lambda p: -(s.robust_damping(angular_matrix([[p[0] / scale, np.cos(p[1])]], shape)) @ weight)[0]
            fit = minimize(fun, [r * scale, th], method='Nelder-Mead',
                           bounds=[(rr[0] * scale, rr[-1] * scale), (0, np.pi / 2)],
                           options={'xatol': 2e-11, 'fatol': 2e-10, 'maxiter': 700})
            point = np.array([fit.x[0] / scale, np.cos(fit.x[1])])
            if not any(np.linalg.norm((point - t['point']) * [128, 1]) < 1e-7 for t in out):
                out.append({'value': float(-fit.fun), 'point': point})
        out.sort(key=lambda t: -t['value'])
        return out

    def add_cut(self, primary):
        pp = m.unique_row([x['point'] for x in primary if x['value'] > self.args.damping - .004])
        if pp.size:
            self.pc = np.vstack([self.pc, pp])
            self.pp = np.vstack([self.pp, pp])
            self.AP = np.vstack([self.AP, s.robust_damping(angular_matrix(pp, self.shape))])
        return len(pp)

    def price(self, opt):
        dual = opt.ineqlin.marginals
        a, b = len(self.pp), len(self.pp) + len(self.vp)
        yp, yv, ye = dual[:a], dual[a:b], dual[b:-1]
        ip, iv, ie = abs(yp) > 1e-8, abs(yv) > 1e-8, abs(ye) > 1e-8
        pp, vp = self.pp[ip], self.vp[iv]
        yp, yv, ye = yp[ip], yv[iv], ye[ie]
        def cost(shape):
            shape = np.asarray(shape, dtype=float)
            _, mc = s.saddle_row(self.target, shape)
            out = -mc.copy() - dual[-1] * 1e-4
            if len(pp): out -= (yp @ s.robust_damping(angular_matrix(pp, shape))) * 1e-4
            if len(vp): out -= (yv @ s.robust_damping(angular_matrix(vp, shape))) * 1e-4
            if len(ye): out -= (ye @ envelope_row(self.target, shape, self.args.envelope_cells)[1][ie]) * 1e-4
            return out
        lower_j = 0 if self.args.low_j else 11000
        Js = np.linspace(lower_j, 120000, 181); Bs = np.geomspace(self.args.min_width, 60000, 60)
        dictionary = np.array([(J, B) for J in Js for B in Bs])
        price = cost(dictionary); seeds = np.argsort(price)[:24]
        found = []
        for k in seeds:
            J, B = dictionary[k]
            fit = minimize(lambda p: cost([[p[0] * 30000, np.exp(p[1])]])[0], [J / 30000, np.log(B)],
                           method='Nelder-Mead', bounds=[(lower_j / 30000, 4), (np.log(self.args.min_width), np.log(60000))],
                           options={'xatol': 1e-9, 'fatol': 1e-8, 'maxiter': 500})
            point = np.array([fit.x[0] * 30000, np.exp(fit.x[1])])
            if any(np.linalg.norm((point - x[1]) / [30000, 10000]) < .003 for x in found): continue
            if np.min(np.linalg.norm((self.shape - point) / [30000, 10000], axis=1)) < 1e-6: continue
            found.append((float(fit.fun), point))
        found.sort(key=lambda t: t[0]); found = [x for x in found[:6] if x[0] < -1e-4]
        if found:
            shape = np.array([x[1] for x in found]); self.shape = np.vstack([self.shape, shape])
            self.AP = np.column_stack([self.AP, s.robust_damping(angular_matrix(self.pp, shape))])
            self.AV = np.column_stack([self.AV, s.robust_damping(angular_matrix(self.vp, shape))])
            self.EC = np.column_stack([self.EC, envelope_row(self.target, shape, self.args.envelope_cells)[1]])
        return [{'reduced_cost': c, 'J': float(p[0]), 'B': float(p[1])} for c, p in found]

    def write(self):
        self.args.output.write_text(json.dumps({'status': 'NUMERICAL_RELAXED_CLASS_SEARCH_ONLY',
            'removed_constraints': ['ALL P positivity', 'ALL global M-plus bounds'],
            'angular_damping_budget': self.args.damping, 'negative_vacuum_gap_budget': self.args.envelope_gap,
            'primary_radial_domain': [0, self.args.primary_upper], 'vacuum_window_rule': 'actual root nome plus/minus vacuum_band',
            'adaptive_primary_factor': self.args.adaptive_primary,
            'low_J_expansion': self.args.low_j,
            'minimum_priced_width': self.args.min_width,
            'seed_record': str(self.args.seed_record) if self.args.seed_record else None,
            'established_fallback': {'candidate': 'upper-measure-search.best.json', 'certified_slope': .11648080},
            'vacuum_band': self.args.vacuum_band, 'independent_strength_perturbation': .001,
            'best': self.best, 'iteration': self.log, 'seconds': time.monotonic() - self.started,
            'limitation': 'Finite q polynomial, floating affine cell rows, finite angular grids and local optimization. No interval feasibility or dual optimality claim.'}, indent=2) + '\n')

    def run(self):
        for iteration in range(self.args.iterations):
            opt, shape, weight = self.solve()
            report = root_report(shape, weight, self.target)
            if report['root'] is None: raise RuntimeError('No vacuum root found in allowed exploratory range')
            vr = [report['vacuum_nome'] - self.args.vacuum_band, report['vacuum_nome'] + self.args.vacuum_band]
            primary = self.challenge_angle(shape, weight)
            vacuum = self.challenge_angle(shape, weight, vr)
            viable = (primary[0]['value'] < 1.98 and vacuum[0]['value'] < 1.98 and
                      report['negative_vacuum_cell_gap'] > .002 and report['scalar_primary_margin'] > 0 and
                      report['mixing_margin'] > 0 and .5 < -np.log(vr[1]) / np.pi < -np.log(vr[0]) / np.pi < 1 and
                      report['primary_reflected_nome'] < self.args.primary_upper)
            row = {'iteration': iteration, 'LP_target': self.target, 'support': len(shape), 'dictionary': len(self.shape),
                   'primary_radial_upper': self.args.primary_upper,
                   'primary_challenge': {'value': primary[0]['value'], 'point': primary[0]['point'].tolist()},
                   'vacuum_challenge': {'value': vacuum[0]['value'], 'point': vacuum[0]['point'].tolist()},
                   'vacuum_challenged_range': vr, 'numerically_viable': bool(viable), **report}
            if viable and (self.best is None or report['root'] > self.best['root']): self.best = row.copy()
            newcol = self.price(opt) if iteration % 5 == 4 else []
            row['new_column'] = newcol; row['new_primary_cut_count'] = self.add_cut(primary)
            self.log.append(row); self.write(); print(json.dumps(row), flush=True)
            # Root-dependent envelope and vacuum constraints follow the current root.
            # Primary cuts are retained; former P rows are never introduced.
            self.refresh_target(report['root'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--target', type=float, default=.90)
    parser.add_argument('--damping', type=float, default=1.97)
    parser.add_argument('--envelope-gap', type=float, default=.005)
    parser.add_argument('--envelope-cells', type=int, default=600)
    parser.add_argument('--vacuum-band', type=float, default=.0005)
    parser.add_argument('--primary-upper', type=float, default=1 / 128)
    parser.add_argument('--adaptive-primary', type=float, default=0,
                        help='When positive, set R=min(1/128,factor*nome(1-current_target)).')
    parser.add_argument('--low-j', action='store_true')
    parser.add_argument('--min-width', type=float, default=200)
    parser.add_argument('--seed-record', type=Path)
    parser.add_argument('--iterations', type=int, default=15)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    args = parser.parse_args()
    Relaxed(args).run()

if __name__ == '__main__':
    main()
