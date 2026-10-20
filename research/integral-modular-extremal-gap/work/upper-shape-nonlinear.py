"""Reproduce the challenged five-shape nonlinear candidate; numerical only.

Run with uv run --with numpy --with scipy python <this file>.
The candidate came from a six-shape SLSQP search moving J, B, strength, and
vacuum root simultaneously. One strength vanished. Rounding J and B to
integers and reducing the remaining strengths by five percent provided the
candidate below. This program reproduces its floating-point challenge, not
the optimizer history or a continuous-domain certificate.
"""

import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq, differential_evolution, minimize

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('shape_helper', HERE / 'upper-shape-search.py')
generic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generic)

SHAPE = np.array([[23904, 6935, 263952], [17958, 17189, 225789],
                  [23705, 2835, 150458], [21795, 12059, 267097],
                  [22798, 674, 33849]], dtype=int)
DENOMINATOR = 10**9
E4 = np.array([1] + [240 * sum(d**3 for d in range(1, k + 1) if k % d == 0)
                     for k in range(1, 73)], dtype=float)


def ed(q):
    e = np.polynomial.polynomial.polyval(q, E4)
    d = q * np.exp(24 * sum(np.log1p(-q**k) for k in range(1, 30)))
    return e**3, d


def grid_data(radius, angle):
    rr, tt = np.meshgrid(radius, angle, indexing='ij')
    rr, tt = rr.ravel(), tt.ravel()
    a, b = ed(rr**2 * np.exp(2j * tt))
    a0, b0 = ed(rr**2)
    return rr, tt, a, b, a0, b0


def direct_matrix(data, shape):
    r, t, a, b, a0, b0 = data
    J, B = shape[:, 0], shape[:, 1]
    w = (a[:, None] - b[:, None] * J)**2 + (b[:, None] * B)**2
    w0 = (a0[:, None] - b0[:, None] * J)**2 + (b0[:, None] * B)**2
    return np.log(np.abs(w) / w0) * (1 + r[:, None])**2 / (
        r[:, None] * (1 - np.cos(t[:, None])))


def main():
    shape, weight = SHAPE[:, :2], SHAPE[:, 2] / DENOMINATOR
    def stationary(v):
        base, row = generic.saddle_row(v, shape)
        return base + row @ weight
    vacuum = brentq(stationary, .89, .9, xtol=1e-14)
    rv = generic.nome(vacuum)
    def cost(point):
        return float((generic.robust_damping(
            generic.angular_matrix(np.array([point]), shape)) @ weight)[0])

    angle = np.unique(np.r_[np.geomspace(.0005, .02, 60),
                            np.linspace(.02, .4, 800),
                            np.linspace(.4, np.pi / 2, 500)])
    radius = np.unique(np.r_[np.geomspace(.00001, .004, 50),
                             np.linspace(.004, 1 / 128, 1300)])
    top = []
    for start in range(0, len(radius), 10):
        data = grid_data(radius[start:start + 10], angle)
        coefficient = direct_matrix(data, shape) - 48
        value = (coefficient + .001 * np.abs(coefficient)) @ weight
        indices = np.argpartition(value, -min(4, len(value)))[-4:]
        top.extend((float(value[i]), float(data[0][i]), float(np.cos(data[1][i])))
                   for i in indices)
    top.sort(reverse=True)

    local = []
    for _, r, v in top[:30]:
        result = minimize(lambda p: -cost(p), [r, v], method='Nelder-Mead',
                          bounds=[(.000001, 1 / 128), (0, 1)],
                          options={'xatol': 1e-13, 'fatol': 1e-11, 'maxiter': 700})
        local.append((float(-result.fun), result.x.tolist()))
    for seed in range(5):
        result = differential_evolution(lambda p: -cost(p),
                    [(.00001, 1 / 128), (0, 1)], tol=1e-10, popsize=25,
                    maxiter=300, seed=seed, polish=True)
        local.append((float(-result.fun), result.x.tolist()))
    primary = max(local, key=lambda row: row[0])
    vacuum_maximum = differential_evolution(lambda p: -cost(p),
                    [(rv - .0001, rv + .0001), (0, 1)], tol=1e-10,
                    popsize=25, maxiter=200, seed=99, polish=True)
    real = differential_evolution(
        lambda z: float((generic.robust_real(generic.real_matrix(z, shape)) @ weight)[0]) + 1,
        [(.000001, .999999)], tol=1e-11, popsize=30, maxiter=250, seed=11, polish=True)
    result = {
        'status': 'NUMERICAL_ONLY', 'shape': SHAPE.tolist(), 'denominator': DENOMINATOR,
        'v': vacuum, 'mu_reflected': generic.reflected_mu(vacuum), 'vacuum_nome': rv,
        'primary_robust_max': primary,
        'vacuum_robust_max': [-vacuum_maximum.fun, vacuum_maximum.x.tolist()],
        'real_P_robust_min': [real.fun, real.x.tolist()],
        'sample_count': len(radius) * len(angle), 'top_grid': top[:5],
        'total_strength': float(sum(weight)),
        'scope': 'Floating-point challenge with independent +/-0.1 percent strength variation. '
                 'Primary and vacuum maxima are for sum(n*(G-48+0.001*abs(G-48))). '
                 'No interval arithmetic, tail certificate, or global optimality is claimed.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
