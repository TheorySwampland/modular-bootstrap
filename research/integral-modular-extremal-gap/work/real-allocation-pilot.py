"""Bounded root-density LP pilot; no finite-charge inverse is discretized."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


P0 = 4.2
C0 = 125.0 / 18.0
KAPPA = 0.15
BETA = 0.36
S = 0.23
Z = 0.28
G = np.arccosh(P0)
CAP = 4 * np.pi * np.sqrt(BETA)
COLUMN = 4 * np.pi * (np.sqrt(KAPPA) + np.sqrt(BETA * (BETA - KAPPA)))


def phi(x: float) -> float:
    return 4 * np.pi * (np.sqrt(x) + np.sqrt(BETA * (BETA - x)) - BETA)


def positive_primitive(u: np.ndarray, offset: float) -> np.ndarray:
    scale = np.sqrt(offset / C0)
    return (
        u * np.log(offset + C0 * u * u)
        - 2 * u
        + 2 * scale * np.arctan(u / scale)
    )


def absolute_primitive(u: np.ndarray, r: float) -> np.ndarray:
    if r == 0:
        out = np.zeros_like(u)
        mask = u > 0
        out[mask] = u[mask] * (np.log(C0) + 2 * np.log(u[mask]) - 2)
        return out
    out = np.empty_like(u)
    near = np.abs(u - r) < 1e-11 * max(1.0, r)
    out[near] = r * np.log(C0) + 2 * r * np.log(2 * r) - 2 * r
    v = u[~near]
    out[~near] = (
        v * np.log(C0)
        + (v - r) * np.log(np.abs(v - r))
        + (v + r) * np.log(v + r)
        - 2 * v
    )
    return out


def cell_data(edge: np.ndarray, r_probe: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    width = np.diff(edge)
    source = np.diff(positive_primitive(edge, 2 * P0))
    target = np.diff(positive_primitive(edge, P0 + 1))
    budget = G + (target - source) / width
    rows = []
    for r in r_probe:
        if np.isinf(r):
            rows.append(G - np.log(2) - source / width)
        else:
            p = P0 + C0 * r * r
            numerator = np.diff(absolute_primitive(edge, float(r)))
            rows.append(G - np.arccosh(p) + (numerator - source) / width)
    return np.asarray(rows), budget


def prefix_data(mu: float, probe: np.ndarray) -> tuple[np.ndarray, float]:
    if mu == 0:
        return np.zeros(len(probe)), 0.0
    kernel, budget = cell_data(np.asarray([0.0, mu]), probe)
    return kernel[:, 0] * mu, float(budget[0] * mu)


def solve(mu: float) -> dict:
    edge = np.geomspace(mu, 50.0, 151)
    probe = np.unique(
        np.r_[np.linspace(mu, 2, 220), np.geomspace(2, 100, 120), np.inf]
    )
    kernel, budget = cell_data(edge, probe)
    base, base_budget = prefix_data(mu, probe)
    width = np.diff(edge)
    reserve = 0.005
    available = phi(S) - phi(KAPPA) - reserve - base_budget
    matrix = np.vstack(
        [np.c_[kernel, -np.ones(len(probe))], np.r_[budget, 0.0]]
    )
    rhs = np.r_[-base, available]
    objective = np.r_[np.zeros(len(width)), 1.0]
    result = linprog(
        objective,
        A_ub=matrix,
        b_ub=rhs,
        bounds=[(0, float(v)) for v in width] + [(None, None)],
        method="highs",
        options={"dual_feasibility_tolerance": 1e-9, "primal_feasibility_tolerance": 1e-9},
    )
    if not result.success:
        return {"prefix": mu, "success": False, "message": result.message}
    mass = result.x[:-1]
    challenge = np.unique(
        np.r_[np.linspace(mu, 2, 2001), np.geomspace(2, 1000, 1001), np.inf]
    )
    test_kernel, _ = cell_data(edge, challenge)
    test_base, _ = prefix_data(mu, challenge)
    rates = COLUMN + test_base + test_kernel @ mass
    active = np.flatnonzero(mass > 1e-8)
    return {
        "prefix": mu,
        "success": True,
        "message": result.message,
        "degree_coefficient": float(mu + mass.sum()),
        "nominal_box_margin": float(phi(S) - phi(KAPPA) - base_budget - budget @ mass),
        "lp_envelope_rate": float(COLUMN + result.x[-1]),
        "far_tail_rate": float(rates[-1]),
        "challenge_envelope_rate": float(rates.max()),
        "challenge_worst_root_index": (
            float(challenge[rates.argmax()]) if np.isfinite(challenge[rates.argmax()]) else "infinity"
        ),
        "cap": float(CAP),
        "cells": [
            {
                "left": float(edge[i]),
                "right": float(edge[i + 1]),
                "mass": float(mass[i]),
                "fraction": float(mass[i] / width[i]),
            }
            for i in active
        ],
        "scope": "Floating root-potential LP and sampled challenge only; not a certificate or inverse-energy calculation.",
    }


if __name__ == "__main__":
    output = Path(__file__).with_suffix(".json")
    data = {
        "parameters": {
            "kappa": KAPPA,
            "beta": BETA,
            "s": S,
            "z": Z,
            "root_cells": 150,
            "root_index_max": 50,
            "box_margin": 0.005,
        },
        "cases": [solve(mu) for mu in (0.12, 0.18, 0.23, 0.25)],
    }
    output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps([{k: v for k, v in row.items() if k != "cells"} for row in data["cases"]], indent=2))
