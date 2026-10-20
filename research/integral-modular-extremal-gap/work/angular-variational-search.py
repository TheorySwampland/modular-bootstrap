"""Exploratory LP for positive angular kernels and harmonic pricing.

Only angular polynomials are discretized. This output is not a certificate.
The associated theorem prices all shape variables analytically.
"""

import argparse
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import linprog


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, default=12)
    parser.add_argument("--v-base", default="0.896")
    parser.add_argument("--mass-margin", type=float, default=0.001)
    parser.add_argument("--grid", type=int, default=2001)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    mp.mp.dps = 50
    v = mp.mpf(args.v_base)
    kv, kw = mp.ellipk(v), mp.ellipk(1-v)
    r = mp.exp(-mp.pi*kv/kw)
    kappa = float(4*(2*v-1)*kw**2/mp.pi**2)
    L = float(r/(mp.pi*(1+r)**2))
    degree = args.degree
    n = np.arange(1, degree+1)
    theta = np.linspace(0, np.pi, args.grid)
    x = np.cos(theta)
    cosine = np.cos(theta[:, None]*n[None, :])
    cost = 2*(-1.0)**n/(4*n*n-1)
    # Proven rational beta upper is below 0.000501599 for t<=1/20000.
    beta = 0.000501599
    sigma1 = np.array([sum(d for d in range(1, k+1) if k%d == 0) for k in n])
    epsilon = beta/(1-beta)+24*sigma1*(1/20000)**n/n
    # Variable order: alpha_n, M, abs(alpha_n).
    size = 2*degree+1
    objective = np.zeros(size)
    objective[:degree] = cost
    positivity = np.zeros((args.grid, size))
    positivity[:, :degree] = -(1-x[:, None])*cosine
    pricing = np.zeros((args.grid, size))
    pricing[:, :degree] = cosine/n
    pricing[:, degree] = -1
    mass = np.zeros((1, size))
    mass[0, :degree] = 48*L*cost
    mass[0, degree] = 1
    mass[0, degree+1:] = epsilon
    absolute_positive = np.zeros((degree, size))
    absolute_negative = np.zeros((degree, size))
    absolute_positive[:, :degree] = np.eye(degree)
    absolute_negative[:, :degree] = -np.eye(degree)
    absolute_positive[:, degree+1:] = -np.eye(degree)
    absolute_negative[:, degree+1:] = -np.eye(degree)
    matrix = np.vstack([positivity, pricing, mass, absolute_positive, absolute_negative])
    bounds = np.r_[
        np.ones(args.grid), np.zeros(args.grid),
        kappa-48*L-args.mass_margin,
        np.zeros(2*degree),
    ]
    result = linprog(
        objective, A_ub=matrix, b_ub=bounds,
        bounds=[(None, None)]*degree+[(0, None)]*(degree+1),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(result.message)
    alpha = result.x[:degree]
    M = result.x[degree]
    f = 1+float(cost@alpha)
    def root_function(vv):
        k, kc = mp.ellipk(vv), mp.ellipk(1-vv)
        rr = mp.exp(-mp.pi*k/kc)
        kk = 4*(2*vv-1)*kc**2/mp.pi**2
        bb = mp.mpf(1)/24-mp.pi**2/(48*(2*vv-1)*k**2)
        LL = rr/(mp.pi*(1+rr)**2)
        return kk*bb-2*mp.mpf(f)*LL
    root = mp.findroot(root_function, (v, mp.mpf("0.91")))
    mu = (1+(mp.ellipk(1-root)/mp.ellipk(root))**2)/12
    potential = cosine@(alpha/n)
    numerator = 1+(1-x)*(cosine@alpha)
    record = {
        "status": "EXPLORATORY_ONLY",
        "scope": __doc__.strip(),
        "degree": degree, "v_base": args.v_base, "grid_points": args.grid,
        "mass_margin_requested": args.mass_margin,
        "alpha": alpha.tolist(), "M": float(M), "cost_ratio": f,
        "modular_error_bound": float(epsilon@np.abs(alpha)),
        "mass_coefficient_at_base": kappa-f*48*L-M-float(epsilon@np.abs(alpha)),
        "sampled_positive_numerator_min": float(numerator.min()),
        "sampled_potential_max": float(potential.max()),
        "sampled_potential_min": float(potential.min()),
        "kernel_zero_theta": theta[numerator < 1e-6].tolist(),
        "pricing_contact_theta": theta[M-potential < 1e-6].tolist(),
        "zero_mass_root": str(root), "zero_mass_mu": str(mu),
    }
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({key: record[key] for key in [
        "degree", "v_base", "alpha", "M", "cost_ratio",
        "modular_error_bound", "mass_coefficient_at_base",
        "zero_mass_root", "zero_mass_mu",
    ]}, indent=2))


if __name__ == "__main__":
    main()
