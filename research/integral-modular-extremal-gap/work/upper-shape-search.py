"""Numerical dictionary LP exploration of new multiplier shapes; not a certificate."""
from __future__ import annotations

import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('OMP_NUM_THREADS', '1')
import argparse
import json
import math
from pathlib import Path
import time
import numpy as np
from scipy.optimize import linprog
from scipy.special import ellipk

N = 64

def mul(p, q):
    out = [0] * (N + 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q[:N + 1 - i]):
            out[i + j] += x * y
    return out

def power(p, n):
    out = [1] + [0] * N
    for _ in range(n):
        out = mul(out, p)
    return out

def basis_coefficient():
    e = [1] + [240 * sum(d**3 for d in range(1, n + 1) if n % d == 0)
               for n in range(1, N + 1)]
    delta = [0, 1] + [0] * (N - 1)
    for k in range(1, N + 1):
        factor = [0] * (N + 1)
        for j in range(min(24, N // k) + 1):
            factor[k * j] = (-1)**j * math.comb(24, j)
        delta = mul(delta, factor)
    e3 = power(e, 3)
    return np.array([mul(e3, e3), mul(e3, delta), mul(delta, delta)], dtype=float)

BASIS = basis_coefficient()

def shape_amp(shape):
    shape = np.asarray(shape, dtype=float)
    J, B = shape[:, 0], shape[:, 1]
    return np.array([np.ones(len(J)), -2 * J, J * J + B * B])

def basis_at(q, moment=0):
    return np.polynomial.polynomial.polyval(q, (BASIS * np.arange(N + 1)**moment).T).T

def angular_matrix(points, shape):
    """One row per (r,v), one column per (J,B); floating q-polynomial only."""
    points = np.asarray(points, dtype=float)
    r, v = points[:, 0], points[:, 1]
    amp = shape_amp(shape)
    q = r * r
    real = basis_at(q) @ amp
    theta = np.arccos(np.clip(v, -1, 1))
    comp = basis_at(q * np.exp(2j * theta)) @ amp
    with np.errstate(divide='ignore', invalid='ignore'):
        out = ((1 + r)**2 / (r * (1 - v)))[:, None] * np.log(np.abs(comp) / real)
    endpoint = np.abs(1 - v) < 1e-13
    if np.any(endpoint):
        qe, re, we = q[endpoint], r[endpoint], real[endpoint]
        s1, s2 = basis_at(qe, 1) @ amp, basis_at(qe, 2) @ amp
        out[endpoint] = (-4 * (1 + re)**2 / re)[:, None] * (s2 / we - (s1 / we)**2)
    return out

def real_matrix(z, shape):
    """P_n(z)=1+real_matrix(z,shape) @ n."""
    z = np.atleast_1d(z).astype(float)
    shape = np.asarray(shape, dtype=float)
    J, B = shape[:, 0][None, :], shape[:, 1][None, :]
    s = (z * (1 - z))[:, None]
    h = (1 - s)**3 - J * s * s / 256
    hp = -3 * (1 - s)**2 - J * s / 128
    H = h * h + B * B * s**4 / 65536
    Hp = 2 * h * hp + B * B * s**3 / 16384
    return -72 - 12 * ((1 - z) * (1 - 2 * z))[:, None] * Hp / H

def saddle_row(z, shape):
    """M_n(z)=base + coefficient @ n, using exact analytic scalar formula."""
    shape = np.asarray(shape, dtype=float)
    J, B = shape[:, 0], shape[:, 1]
    s = z * (1 - z)
    j = 256 * (1 - s)**3 / s**2
    js = j * (-3 / (1 - s) - 2 / s)
    K2 = ellipk(z)**2
    base = 1 / 12 + K2 * (1 - 2 * z) / (6 * np.pi**2)
    coeff = -2 * s * K2 / np.pi**2 * (1 - 2 * z) * (
        2 * (j - J) * js / ((j - J)**2 + B**2) - 2 / s)
    return base, coeff

def reflected_mu(v):
    return (1 + (ellipk(1 - v) / ellipk(v))**2) / 12

def nome(v):
    return float(np.exp(-np.pi * ellipk(1 - v) / ellipk(v)))

def grid_point(r, v):
    rr, vv = np.meshgrid(r, v, indexing='ij')
    return np.column_stack([rr.ravel(), vv.ravel()])

def robust_damping(G):
    cost = G - 48
    return cost + .001 * np.abs(cost)

def robust_real(P):
    return P - .001 * np.abs(P)

def make_dictionary():
    Js = np.arange(12000, 40001, 1000)
    Bs = [500, 1000, 1500, 2500, 4000, 6000, 9000, 13000, 18000, 20000]
    return np.array([(J, B) for J in Js for B in Bs], dtype=float)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    parser.add_argument('--target', type=float)
    args = parser.parse_args()
    started = time.monotonic()
    shape = make_dictionary()
    r = np.unique(np.r_[np.geomspace(.000001, .003, 10), np.linspace(.003, 1 / 128, 65)])
    v = np.unique(np.r_[np.linspace(0, 1, 41), np.linspace(.94, 1, 31), np.linspace(.99, 1, 21)])
    pp = grid_point(r, v)
    z = np.unique(np.r_[np.linspace(0, 1, 501), np.linspace(.075, .15, 301), np.linspace(.85, .925, 151)])
    AP = robust_damping(angular_matrix(pp, shape))
    PR = robust_real(real_matrix(z, shape))
    fixedA = np.vstack([AP, -PR, np.ones((1, len(shape)))]) * 1e-4
    fixedb = np.r_[np.full(len(pp), 1.99), np.full(len(z), .98), .01]
    trial = []
    best = None
    def solve(vac):
        nonlocal best
        rv = nome(vac)
        vp = grid_point(np.linspace(rv - .0005, rv + .0005, 7), v)
        AV = robust_damping(angular_matrix(vp, shape))
        A = np.vstack([fixedA, AV * 1e-4])
        b = np.r_[fixedb, np.full(len(vp), 1.99)]
        m0, mc = saddle_row(vac, shape)
        opt = linprog(np.ones(len(shape)), A_ub=A, b_ub=b,
                      A_eq=mc[None, :] * .1, b_eq=[-m0 * 1000],
                      bounds=(0, None), method='highs', options={'threads': 1})
        rec = {'v': vac, 'mu_reflect': float(reflected_mu(vac)),
               'vacuum_nome': rv, 'feasible': bool(opt.success), 'message': opt.message}
        if opt.success:
            weights = opt.x * 1e-4
            active = weights > 1e-12
            rec.update({'shape': [[int(J), int(B), float(n)] for (J, B), n in zip(shape[active], weights[active])],
                        'total_strength': float(sum(weights)),
                        'primary_maximum_sampled': float(np.max(AP @ weights)),
                        'vacuum_maximum_sampled': float(np.max(AV @ weights)),
                        'real_minimum_sampled': float(1 + np.min(PR @ weights)),
                        'saddle_residual': float(m0 + mc @ weights)})
            best = rec
        trial.append(rec)
        print(json.dumps(rec), flush=True)
        return opt.success
    if args.target:
        solve(args.target)
    else:
        lo, hi = .89398, .92
        assert solve(lo)
        if solve(hi):
            lo, hi = hi, .95
        for _ in range(14):
            mid = (lo + hi) / 2
            if solve(mid):
                lo = mid
            else:
                hi = mid
    result = {'status': 'NUMERICAL_SAMPLED_LP_ONLY', 'q_series_degree': N,
              'shape_dictionary': shape.astype(int).tolist(),
              'primary_grid': {'r': r.tolist(), 'v': v.tolist()},
              'vacuum_grid': {'radial_offsets': np.linspace(-.0005, .0005, 7).tolist(), 'v': v.tolist()},
              'real_grid': z.tolist(), 'independent_strength_perturbation': .001,
              'damping_bound_sampled': 1.99, 'real_lower_bound_sampled': .02,
              'total_strength_bound': .01, 'best': best, 'trial': trial,
              'seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(result, indent=2) + '\n')

if __name__ == '__main__':
    main()
