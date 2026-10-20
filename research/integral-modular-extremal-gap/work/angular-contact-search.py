"""Bounded contact-guided primal experiment; floating diagnostics only.

The dictionary is built in the conformal zero coordinate a=j(t*z), using
the degree-24 dual pricing contacts, plus the previously frozen 26 atoms.
No old certificate is executed. All primary, vacuum, and negative-vacuum
constraints remain in the LP.
"""
from __future__ import annotations
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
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
from scipy.optimize import linprog, minimize

BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("contact_helper", BASE / "upper-relaxed-search.py")
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
s, m = h.s, h.m


def build_dictionary(t):
    old = json.loads((BASE / "upper-relaxed-candidate-26.json").read_text())
    baseline = np.array([[x["J"], x["B"]] for x in old["shape"]])
    rho = np.array([.65, .8, .9, .95, .98, .99, .995, .999, 1.001, 1.005, 1.02, 1.08])
    phi = np.array([.001, .003, .01, .03, .06, .1, .245, .493, .741, .992])
    z = np.array([r * np.exp(-1j * p) for r in rho for p in phi])
    basis = s.basis_at(t * z)
    a = basis[:, 0] / basis[:, 1]
    shape = m.unique_row(np.vstack([baseline, np.column_stack([a.real, abs(a.imag)])]))
    return shape, rho, phi, old


def challenge(shape, weight, rlo, rhi, nr, oldpoints):
    rr = np.unique(np.r_[np.linspace(rlo, rhi, nr), oldpoints[:, 0]])
    rr = rr[(rr >= rlo) & (rr <= rhi)]
    theta = np.unique(np.r_[0, np.geomspace(1e-6, .2, 70), np.linspace(.2, np.pi / 2, 40)])
    points = m.angular_grid(rr, theta)
    values = (s.robust_damping(h.angular_matrix(points, shape)) @ weight).reshape(len(rr), len(theta))
    near = (values == maximum_filter(values, 3)) & (values > 1.5)
    seeds = sorted([(values[i, j], rr[i], theta[j]) for i, j in zip(*np.where(near))], reverse=True)[:16]
    if not seeds:
        i, j = np.unravel_index(np.argmax(values), values.shape)
        seeds = [(values[i, j], rr[i], theta[j])]
    peaks = []
    for _, r, th in seeds:
        fit = minimize(
            lambda p: -(s.robust_damping(h.angular_matrix([[p[0] * rhi, np.cos(p[1])]], shape)) @ weight)[0],
            [r / rhi, th], method="Nelder-Mead",
            bounds=[(rlo / rhi, 1), (0, np.pi / 2)],
            options={"maxiter": 240, "xatol": 2e-10, "fatol": 1e-8})
        peaks.append({"value": float(-fit.fun), "point": [float(fit.x[0] * rhi), float(np.cos(fit.x[1]))]})
    return sorted(peaks, key=lambda p: -p["value"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", type=float, default=.8965)
    parser.add_argument("--rounds", type=int, default=4)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--output", type=Path, default=BASE / "angular-contact-search.json")
    args = parser.parse_args()
    started = time.monotonic()
    R = s.nome(1 - args.target) * 1.00001
    shape, rho, phi, old = build_dictionary(R * R)
    theta = np.unique(np.r_[0, np.geomspace(1e-6, .2, 60), np.linspace(.2, np.pi / 2, 36), phi / 2])
    rr = np.unique(np.r_[np.geomspace(1e-6, .003, 9), np.linspace(.003, R, 36), R * np.sqrt(rho[rho < 1])])
    oldpoints = np.array([x["point"] for x in old["primary_maximum_list"]])
    oldpoints = oldpoints[oldpoints[:, 0] <= R]
    pp = m.unique_row(np.vstack([m.angular_grid(rr, theta), oldpoints]))
    rv = s.nome(args.target)
    vband = [rv - .0001, rv + .0001]
    vp = m.angular_grid(np.linspace(*vband, 5), theta)
    AV = s.robust_damping(h.angular_matrix(vp, shape))
    E0, EC, cells = h.envelope_row(args.target, shape, 350)
    m0, mc = s.saddle_row(args.target, shape)
    records = []
    if args.resume:
        previous = json.loads(args.output.read_text())
        if previous["record"][0]["target"] != args.target:
            raise ValueError("Resume target must agree with the stored target")
        records = previous["record"]
        for record in records:
            pp = m.unique_row(np.vstack([pp, np.array([p["point"] for p in record["primary_peak"]])]))
    for iteration in range(args.rounds):
        AP = s.robust_damping(h.angular_matrix(pp, shape))
        A = np.vstack([AP, AV, EC, np.ones((1, len(shape)))]) * 1e-4
        b = np.r_[np.full(len(pp) + len(vp), 1.985), -.005 - E0,
                  min(.01, h.scalar_mass_bound(args.target))]
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            opt = linprog(-mc, A_ub=A, b_ub=b, bounds=(0, None), method="highs",
                          options={"threads": 1, "dual_feasibility_tolerance": 1e-8, "primal_feasibility_tolerance": 1e-8})
        if not opt.success:
            raise RuntimeError(opt.message)
        weights = opt.x * 1e-4
        active = weights > 1e-11
        active_shape, active_weight = shape[active], weights[active]
        peak = challenge(active_shape, active_weight, 1e-5, R, 95, oldpoints)
        vac = challenge(active_shape, active_weight, *vband, 15, np.empty((0, 2)))
        report = h.root_report(active_shape, active_weight, args.target)
        record = {"iteration": len(records), "target": args.target,
                  "M_target": float(m0 + mc @ weights), "primary_peak": peak,
                  "vacuum_peak": vac, "report": report,
                  "support_count": int(sum(active)), "row_count": len(pp),
                  "elapsed": time.monotonic() - started}
        records.append(record)
        print(json.dumps({k: v for k, v in record.items() if k not in ["report", "primary_peak", "vacuum_peak"]})
              + " peak=" + str(peak[0]["value"]) + " root=" + str(report["root"]), flush=True)
        pp = m.unique_row(np.vstack([pp, np.array([p["point"] for p in peak])]))
        if peak[0]["value"] < 1.99 and vac[0]["value"] < 1.99:
            break
    args.output.write_text(json.dumps({
        "status": "NUMERICAL_CONTACT_GUIDED_DIAGNOSTIC_ONLY",
        "dictionary_size": len(shape), "rho": rho.tolist(), "phi": phi.tolist(),
        "primary_upper": R, "vacuum_window": vband,
        "damping_budget": 1.985, "negative_vacuum_gap_budget": .005,
        "record": records, "seconds": time.monotonic() - started}, indent=2) + "\n")


if __name__ == "__main__":
    main()
