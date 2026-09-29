# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy", "mpmath"]
# ///
"""Design only: radial Fourier-odd Laguerre Gaussian with a tail cone."""

import argparse
import json

import mpmath as mp
import numpy as np
from scipy.optimize import linprog
from scipy.special import eval_genlaguerre, eval_laguerre


def design(charge, kappa, degree):
    mp.mp.dps = 100
    orders = np.arange(1, degree + 1, 2)
    A = mp.mpf(str(charge))
    vacuum = []
    for n in orders:
        vacuum.append(
            sum(
                mp.mpf(c) * mp.exp(-2 * mp.pi * shift)
                * mp.laguerre(int(n), 0, 4 * mp.pi * (shift - 2 * A))
                for shift, c in [(0, 1), (1, -2), (2, 1)]
            )
        )
    scale = np.array([float(v) for v in vacuum])
    t0 = 8 * np.pi * charge * kappa
    endpoint = max(t0 + 40, 8 * degree)
    sample = np.unique(np.concatenate([
        np.linspace(t0, min(endpoint, t0 + 100), 401),
        np.linspace(t0, endpoint, 801),
    ]))

    def row_at(points):
        matrix = np.array([eval_laguerre(orders, t) / scale for t in points])
        normal = np.max(np.abs(matrix), axis=1)
        return matrix / normal[:, None]

    tail = []
    for k in range(degree + 1):
        row = np.array([
            ((-1.0) ** k) * eval_genlaguerre(int(n-k), k, endpoint) / scale[i]
            if n >= k else 0.0 for i, n in enumerate(orders)
        ])
        tail.append(row / max(abs(row)))
    tail = np.array(tail)
    result = None
    for iteration in range(6):
        rows = np.vstack([row_at(sample), tail])
        result = linprog(
            np.zeros(len(orders)), A_ub=-rows, b_ub=np.zeros(len(rows)),
            A_eq=np.ones((1, len(orders))), b_eq=[1.0],
            bounds=[(None, None)] * len(orders), method="highs",
            options={"dual_feasibility_tolerance": 1e-9, "primal_feasibility_tolerance": 1e-9},
        )
        if not result.success:
            return {"A": charge, "kappa": kappa, "degree": degree,
                    "success": False, "message": result.message}
        check = np.linspace(t0, endpoint, 10001)
        values = row_at(check) @ result.x
        bad = check[values < -1e-8]
        if len(bad) == 0:
            break
        sample = np.unique(np.concatenate([sample, bad]))
    coefficients = [mp.mpf(float(x)) / v for x, v in zip(result.x, vacuum)]
    return {"A": charge, "kappa": kappa, "degree": degree,
            "success": bool(min(values) >= -1e-8), "linear_program_success": True,
            "design_only": True, "iterations": iteration+1,
            "t0": t0, "tail_endpoint": endpoint, "sample_count": len(sample),
            "minimum_normalized_dense_value": float(min(values)),
            "maximum_scaled_coefficient": float(max(abs(result.x))),
            "laguerre_coefficient": {str(int(n)): mp.nstr(a, 70) for n, a in zip(orders, coefficients)}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--charge", type=float, default=10)
    parser.add_argument("--kappa", type=float, default=0.4)
    parser.add_argument("--degree", type=int, default=49)
    args = parser.parse_args()
    print(json.dumps(design(args.charge, args.kappa, args.degree), indent=2))
