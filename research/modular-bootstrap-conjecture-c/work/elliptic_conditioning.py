#!/usr/bin/env python3
"""Bounded SVD conditioning experiment for the existing elliptic LP.

The resulting sampled LP and floating-point coefficients are not certificates.
"""

import os

for variable in (
    "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS",
):
    os.environ[variable] = "1"

import argparse
from decimal import Decimal, localcontext
import importlib.util
import json
import math
from pathlib import Path
import resource
import sys
import time
import warnings

import numpy as np
import scipy
from scipy.linalg import svd
from scipy.optimize import linprog
from scipy.special import eval_genlaguerre


ROOT = Path(__file__).parent
SPEC = importlib.util.spec_from_file_location("elliptic_search", ROOT / "elliptic-search.py")
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
PI = (
    "3.141592653589793238462643383279502884197169399375105820974944592307"
    "816406286208998628034825342117067982148086513282306647"
)


def experiment(args):
    started = time.monotonic()
    c, degree, gap = args.central_charge, args.degree, args.gap
    height = 1 / math.sqrt(3)
    a, y0 = (c - 1) / 12, math.sqrt(3) / 2
    beta = 2 * math.pi * y0
    kappa = 2 * math.pi * (y0 - height)
    inverse_difference = 2 * math.pi * (1 / height - height)
    cutoff = max(gap + 8, a + (2.5 * degree + 12) / kappa)
    pairs = BASE.basis_pair(degree)
    training_count = args.training_count or max(20, degree + 8)
    points = BASE.sample_point(gap, cutoff, training_count)
    if args.dense_training:
        points = np.unique(
            np.vstack((points, BASE.sample_point(gap, cutoff, 2 * degree + 53, True))),
            axis=0,
        )
    m, n = len(points), len(pairs)
    estimated = 9 * m * n * 8 + 32 * n * n + 16 * (degree + 1) * (m + 1)
    if estimated > 210 * 1024**2:
        raise ValueError("Matrix estimate exceeds this bounded experiment's preflight allowance.")

    left_vacuum = np.array([
        eval_genlaguerre(j, -0.5, -beta * a)
        + math.exp(-beta) * eval_genlaguerre(j, -0.5, beta * (2 - a))
        for j in range(degree + 1)
    ])
    vacuum = np.array([left_vacuum[p] * left_vacuum[q] for p, q in pairs])
    vacuum_threshold = (
        (height * y0) ** -0.5
        * math.exp(2 * math.pi * a * (1 / height - y0))
        * (-math.expm1(-2 * math.pi / height)) ** 2
        - math.sqrt(height / y0)
        * math.exp(2 * math.pi * a * (height - y0))
        * (-math.expm1(-2 * math.pi * height)) ** 2
    )

    def row(location):
        dimension, spin = location.T
        energy = dimension - a
        left = np.array([
            eval_genlaguerre(j, -0.5, beta * (energy + spin))
            for j in range(degree + 1)
        ])
        right = np.array([
            eval_genlaguerre(j, -0.5, beta * (energy - spin))
            for j in range(degree + 1)
        ])
        envelope = (
            math.sqrt(y0 / height) * np.exp(-kappa * energy)
            * (1 - 2 * (spin.astype(int) % 2))
        )
        matrix = np.array([
            (left[p] * right[q] + left[q] * right[p]) / 2 for p, q in pairs
        ]).T
        matrix *= envelope[:, None]
        return matrix, 1 - np.exp(-inverse_difference * energy) / height

    matrix, thermal = row(points)
    scale = np.maximum(np.max(np.abs(matrix), axis=0), np.abs(vacuum / vacuum_threshold))
    scale = np.maximum(scale, 1e-100)
    matrix /= scale
    objective = vacuum / vacuum_threshold / scale
    objective_norm = np.linalg.norm(objective)
    augmented = np.vstack((matrix / math.sqrt(m), objective / objective_norm))
    u, singular, vt = svd(
        augmented, full_matrices=False, overwrite_a=True, check_finite=False,
        lapack_driver="gesdd",
    )
    del augmented
    keep = singular > args.rank_tolerance * singular[0]
    if args.maximum_rank:
        keep[args.maximum_rank:] = False
    if not np.any(keep):
        raise ArithmeticError("No singular vector survives.")
    transform = vt[keep].T / singular[keep]
    stable_matrix = u[:-1, keep] * math.sqrt(m)
    stable_objective = u[-1, keep] * objective_norm
    del u, vt
    reconstruction_error = np.max(np.abs(matrix @ transform - stable_matrix))
    objective_reconstruction_error = np.max(
        np.abs(objective @ transform - stable_objective)
    )
    objective_factor = 1 / np.max(np.abs(stable_objective))
    solver_started = time.monotonic()
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unrecognized options detected")
        solution = linprog(
            -stable_objective * objective_factor,
            A_ub=-stable_matrix,
            b_ub=thermal,
            bounds=[(None, None)] * int(np.sum(keep)),
            method="highs",
            options={
                "threads": 1,
                "time_limit": args.solver_seconds,
                "small_matrix_value": 1e-12,
                "primal_feasibility_tolerance": 1e-9,
                "dual_feasibility_tolerance": 1e-9,
            },
        )
    result = {
        "status": "Exploratory conditioned sampled LP, not a positivity certificate.",
        "parameter": vars(args) | {"output": str(args.output)},
        "environment": {"numpy": np.__version__, "scipy": scipy.__version__},
        "training_point_count": m,
        "basis_count": n,
        "estimated_matrix_bytes": estimated,
        "sample_cutoff": cutoff,
        "rank": int(np.sum(keep)),
        "rank_tolerance": args.rank_tolerance,
        "singular_value": singular.tolist(),
        "condition_number_before": float(singular[0] / singular[-1]),
        "ideal_whitened_augmented_condition_number": 1.0,
        "full_column_space_retained_mathematically": bool(np.sum(keep) == n),
        "transform_max_entrywise_reconstruction_error": float(reconstruction_error),
        "objective_transform_max_entrywise_error": float(objective_reconstruction_error),
        "objective_relative_nonzero_min_before": float(
            np.min(np.abs(objective[objective != 0])) / np.max(np.abs(objective))
        ),
        "objective_relative_nonzero_min_after": float(
            np.min(np.abs(stable_objective[stable_objective != 0]))
            / np.max(np.abs(stable_objective))
        ),
        "solver_status": int(solution.status),
        "solver_message": solution.message,
        "solver_seconds": time.monotonic() - solver_started,
        "limitation": (
            "SVD whitening identities are exact algebraically. Floating-point "
            "U-row solving can differ from the original polynomial LP. A rank "
            "cut is a candidate subspace restriction, so failure supplies no "
            "upper bound on the full sampled LP optimum. Validation is finite."
        ),
    }
    if solution.success:
        scaled_coefficient = transform @ solution.x
        coefficient = scaled_coefficient / scale
        stable_residual = thermal + stable_matrix @ solution.x
        original_residual = thermal + matrix @ scaled_coefficient
        result.update(
            stable_vacuum_lift=float(stable_objective @ solution.x),
            reconstructed_vacuum_lift=float(vacuum @ coefficient / vacuum_threshold),
            minimum_stable_training_residual=float(np.min(stable_residual)),
            minimum_original_training_residual=float(np.min(original_residual)),
            maximum_solution_reconstruction_discrepancy=float(
                np.max(np.abs(original_residual - stable_residual))
            ),
            maximum_rotated_coefficient=float(np.max(np.abs(solution.x))),
            coefficient=coefficient.tolist(),
            pair=pairs,
        )
        training_worst = int(np.argmin(original_residual))
        training_location = (
            float(original_residual[training_worst]),
            float(points[training_worst, 0]),
            int(points[training_worst, 1]),
        )
        result["worst_original_training_point"] = training_location
        result["decimal_training_check"] = decimal_check(
            c, degree, pairs, coefficient, [training_location]
        )
        locations = BASE.sample_point(gap, cutoff, 3 * degree + 67, True)
        worst = []
        for start in range(0, len(locations), 256):
            batch = locations[start:start + 256]
            check, right_hand_side = row(batch)
            residual = right_hand_side + check @ coefficient
            worst.extend(
                (float(residual[i]), float(batch[i, 0]), int(batch[i, 1]))
                for i in np.argsort(residual)[:3]
            )
        worst.sort()
        result["validation_point_count"] = len(locations)
        result["worst_validation_point"] = worst[:5]
        result["decimal_check"] = decimal_check(c, degree, pairs, coefficient, worst[:3])
    result["elapsed_seconds"] = time.monotonic() - started
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["process_peak_rss_bytes"] = int(peak if sys.platform == "darwin" else peak * 1024)
    return result


def decimal_check(c, degree, pairs, coefficient, locations):
    """Re-evaluate rounded coefficients in the original basis at 80 digits."""
    with localcontext() as context:
        context.prec = 80
        pi = Decimal(PI)
        y0 = Decimal(3).sqrt() / 2
        exact_height = 1 / Decimal(3).sqrt()
        beta = 2 * pi * y0
        a = (Decimal(str(c)) - 1) / 12
        kappa = 2 * pi * (y0 - exact_height)
        inverse_difference = 2 * pi * (1 / exact_height - exact_height)
        values = [Decimal(str(value)) for value in coefficient]

        def laguerre(argument):
            half = Decimal("0.5")
            table = [Decimal(1), half - argument]
            for j in range(1, degree):
                table.append(
                    ((2 * j + half - argument) * table[-1]
                     - (j - half) * table[-2]) / (j + 1)
                )
            return table

        checked = []
        for double_residual, dimension, spin in locations:
            energy = Decimal(str(dimension)) - a
            left, right = laguerre(beta * (energy + spin)), laguerre(beta * (energy - spin))
            terms = [
                value * (left[p] * right[q] + left[q] * right[p]) / 2
                for value, (p, q) in zip(values, pairs)
            ]
            envelope = (y0 / exact_height).sqrt() * (-kappa * energy).exp()
            if spin % 2:
                envelope = -envelope
            thermal = 1 - (-inverse_difference * energy).exp() / exact_height
            residual = thermal + envelope * sum(terms)
            checked.append({
                "dimension": str(dimension), "spin": spin,
                "double_residual": double_residual,
                "decimal_residual": str(residual),
                "absolute_sum_of_elliptic_terms": str(abs(envelope) * sum(map(abs, terms))),
            })
        left0, left2 = laguerre(-beta * a), laguerre(beta * (2 - a))
        vacuum_vector = [first + (-beta).exp() * second for first, second in zip(left0, left2)]
        vacuum_action = sum(
            value * vacuum_vector[p] * vacuum_vector[q]
            for value, (p, q) in zip(values, pairs)
        )
        threshold = (
            (exact_height * y0).sqrt() ** -1
            * (2 * pi * a * (1 / exact_height - y0)).exp()
            * (1 - (-2 * pi / exact_height).exp()) ** 2
            - (exact_height / y0).sqrt()
            * (2 * pi * a * (exact_height - y0)).exp()
            * (1 - (-2 * pi * exact_height).exp()) ** 2
        )
        return {
            "precision_decimal_digits": 80,
            "coefficient_input": "Decimal(str(double coefficient)); no coefficient repair.",
            "height": "1/sqrt(3), independently recomputed",
            "vacuum_lift": str(vacuum_action / threshold),
            "point": checked,
            "limitation": "High-precision re-evaluation is not interval certification.",
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--central-charge", type=float, default=26)
    parser.add_argument("--degree", type=int, default=24)
    parser.add_argument("--gap", type=float, default=3.2)
    parser.add_argument("--rank-tolerance", type=float, default=0)
    parser.add_argument("--maximum-rank", type=int, default=0)
    parser.add_argument("--training-count", type=int, default=0)
    parser.add_argument("--solver-seconds", type=float, default=20)
    parser.add_argument("--dense-training", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = experiment(args)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps({
        key: result[key] for key in result
        if key not in {"coefficient", "pair", "singular_value"}
    }, indent=2))


if __name__ == "__main__":
    main()
