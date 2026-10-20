"""Positive quadrature of the cosine-equilibrium arc; diagnostics, not proof."""
from __future__ import annotations
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import sys
sys.dont_write_bytecode = True
import importlib.util
import json
import time
from pathlib import Path
import numpy as np
from scipy.special import ellipk

BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("arc_helper", BASE / "angular-contact-search.py")
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
h, s, m = c.h, c.s, c.m


def quadrature(v, a, rho, epsilon=1e-5, order=28):
    r = s.nome(1 - v)
    q0 = r * r * rho
    end = 2 * np.arcsin(1 / np.sqrt(a))
    cut = [epsilon, (1 - rho) / 4, 1 - rho, 4 * (1 - rho), .1, .4, end]
    xx, ww = np.polynomial.legendre.leggauss(order)
    theta, mass = [], []
    for lo, hi in zip(cut[:-1], cut[1:]):
        th = (lo + hi) / 2 + (hi - lo) * xx / 2
        density = 2 * a / np.pi * np.cos(th / 2) * np.sqrt(1 / a - np.sin(th / 2)**2)
        theta.extend(th)
        mass.extend(density * ww * (hi - lo) / 2)
    theta, mass = np.array(theta), np.array(mass)
    p = q0 * np.exp(-1j * theta)
    basis = s.basis_at(p)
    aa = basis[:, 0] / basis[:, 1]
    shape = np.column_stack([aa.real, abs(aa.imag)])
    m0, mc = s.saddle_row(v, shape)
    N = -m0 / (mc @ mass)
    weight = N * mass
    return shape, weight, {"v": v, "a": a, "rho": rho, "epsilon": epsilon,
                          "order": order, "density_parameter_N": N,
                          "pair_mass": float(sum(weight)), "unit_quadrature_mass": float(sum(mass)),
                          "theta_endpoint": float(end), "theta_cut": cut, "q0": q0}


def main():
    started = time.monotonic()
    shape, weight, parameter = quadrature(.8965, 3.21, .995)
    report = h.root_report(shape, weight, parameter["v"])
    R = s.nome(1 - parameter["v"]) * 1.00001
    rv = s.nome(parameter["v"])
    vband = [rv - .0001, rv + .0001]
    vacuum = c.challenge(shape, weight, *vband, 17, np.empty((0, 2)))
    # This tests only the finite quadrature, not the analytic continuum bound.
    primary = c.challenge(shape, weight, 1e-5, R, 85,
                          np.array([[np.sqrt(parameter["q0"]), 1.0]]))
    result = {"status": "NUMERICAL_ARC_QUADRATURE_DIAGNOSTIC_ONLY",
              "parameter": parameter, "support_count": len(shape),
              "vacuum_window": vband, "primary_upper": R,
              "vacuum_peak": vacuum, "primary_quadrature_peak": primary,
              "report": report, "seconds": time.monotonic() - started}
    (BASE / "angular-contact-continuum.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"parameter": parameter, "primary_peak": primary[0],
                      "vacuum_peak": vacuum[0], "negative_vacuum_cell_gap": report["negative_vacuum_cell_gap"],
                      "seconds": result["seconds"]}), flush=True)


if __name__ == "__main__":
    main()
