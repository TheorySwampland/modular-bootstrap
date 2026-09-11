#!/usr/bin/env python3
"""Explore full-spin elliptic polynomial certificates with one thermal pair.

This floating-point search is not a rigorous certificate. It retains the exact
elliptic derivative subspace, checks a separate dimension/spin grid, and reports
a conservative analytic tail envelope evaluated numerically.
"""

import argparse
import json
import math
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog
from scipy.special import eval_genlaguerre, logsumexp


def basis_pair(order):
    return [
        (p, q)
        for total in range(1, order + 1)
        for q in range((total + 1) // 2)
        if (p := total - q) > q and (p - q) % 3
    ]


def sample_point(gap, cutoff, count, stagger=False):
    points = []
    # Including Delta=J is a necessary limiting condition from Delta>J.
    for spin in range(math.floor(cutoff) + 1):
        lower = max(gap, float(spin))
        if lower > cutoff:
            continue
        if stagger:
            parameter = (np.arange(count) + 0.5) / count
        else:
            parameter = np.linspace(0, 1, count)
        dimension = lower + (cutoff - lower) * (
            1 - np.cos(np.pi * parameter)
        ) / 2
        dimension = np.concatenate(
            (dimension, lower + np.array([0, 0.001, 0.01, 0.1, 0.3, 1]))
        )
        dimension = np.unique(dimension[dimension <= cutoff])
        points.extend((float(value), spin) for value in dimension)
    return np.array(points)


def experiment(central_charge, gap, order, height, max_round):
    a = (central_charge - 1) / 12
    y0 = math.sqrt(3) / 2
    beta = 2 * math.pi * y0
    kappa = 2 * math.pi * (y0 - height)
    inverse_difference = 2 * math.pi * (1 / height - height)
    if not (central_charge > 1 and gap > a and 0 < height < y0):
        raise ValueError("Require c>1, gap>a, and 0<height<sqrt(3)/2.")
    pairs = basis_pair(order)
    if not pairs:
        raise ValueError("The derivative order must be positive.")
    cutoff = max(gap + 8, a + (2.5 * order + 12) / kappa)
    approximate_spin_count = math.floor(cutoff) + 1
    estimated_bytes = 8 * len(pairs) * (
        4 * approximate_spin_count * (max(20, order + 8) + 6)
        + 2 * approximate_spin_count * (2 * order + 59)
        + 4 * max_round * 300
    )
    if estimated_bytes > 256 * 1024**2:
        raise ValueError(
            f"Estimated matrix working set {estimated_bytes / 1024**2:.1f} MiB "
            "exceeds the 256 MiB preflight limit for this shared-resource run."
        )
    left_vacuum = np.array(
        [
            eval_genlaguerre(n, -0.5, -beta * a)
            + math.exp(-beta) * eval_genlaguerre(n, -0.5, beta * (2 - a))
            for n in range(order + 1)
        ]
    )
    vacuum = np.array([left_vacuum[p] * left_vacuum[q] for p, q in pairs])
    if not np.all(np.isfinite(vacuum)):
        raise FloatingPointError("Nonfinite vacuum basis; higher precision is required.")
    vacuum_threshold = (
        (height * y0) ** -0.5
        * math.exp(2 * math.pi * a * (1 / height - y0))
        * (-math.expm1(-2 * math.pi / height)) ** 2
        - math.sqrt(height / y0)
        * math.exp(2 * math.pi * a * (height - y0))
        * (-math.expm1(-2 * math.pi * height)) ** 2
    )
    if vacuum_threshold <= 0:
        raise ValueError("This experiment assumes a negative thermal vacuum.")

    def row(points):
        dimension, spin = points.T
        energy = dimension - a
        left = np.array(
            [eval_genlaguerre(n, -0.5, beta * (energy + spin))
             for n in range(order + 1)]
        )
        right = np.array(
            [eval_genlaguerre(n, -0.5, beta * (energy - spin))
             for n in range(order + 1)]
        )
        sign = 1 - 2 * (spin.astype(int) % 2)
        envelope = math.sqrt(y0 / height) * np.exp(-kappa * energy) * sign
        matrix = np.array(
            [(left[p] * right[q] + left[q] * right[p]) / 2
             for p, q in pairs]
        ).T * envelope[:, None]
        thermal = 1 - np.exp(-inverse_difference * energy) / height
        if not np.all(np.isfinite(matrix)) or not np.all(np.isfinite(thermal)):
            raise FloatingPointError("Nonfinite sampled kernel; use scaled arithmetic.")
        return matrix, thermal

    points = sample_point(gap, cutoff, max(20, order + 8))
    history = []
    coefficient = None
    coefficient_iteration = None
    for iteration in range(max_round):
        matrix, thermal = row(points)
        scale = np.maximum(np.max(np.abs(matrix), axis=0),
                           np.abs(vacuum / vacuum_threshold))
        scale = np.maximum(scale, 1e-100)
        objective = vacuum / vacuum_threshold / scale
        objective_factor = 1 / np.max(np.abs(objective))
        solution = linprog(
            -objective * objective_factor,
            A_ub=-matrix / scale,
            b_ub=thermal,
            bounds=[(None, None)] * len(pairs),
            method="highs",
            options={
                "dual_feasibility_tolerance": 1e-9,
                "primal_feasibility_tolerance": 1e-9,
                "time_limit": 45,
                # SciPy forwards these documented options to HiGHS.
                "small_matrix_value": 1e-12,
                "threads": 1,
            },
        )
        record = {
            "iteration": iteration,
            "training_point_count": len(points),
            "solver_status": int(solution.status),
            "solver_message": solution.message,
            "objective_nonzero_absolute_min": float(
                np.min(np.abs(objective[objective != 0]))
            ),
            "objective_absolute_max": float(np.max(np.abs(objective))),
            "objective_factor": float(objective_factor),
            "small_matrix_value": 1e-12,
        }
        history.append(record)
        if not solution.success:
            break
        coefficient = solution.x / scale
        coefficient_iteration = iteration
        if not np.all(np.isfinite(coefficient)):
            raise FloatingPointError("The solver returned nonfinite coefficients.")
        validation = sample_point(gap, cutoff, 2 * order + 53, stagger=True)
        check_matrix, check_thermal = row(validation)
        residual = check_thermal + check_matrix @ coefficient
        minimum = int(np.argmin(residual))
        record.update(
            vacuum_lift_ratio=float(vacuum @ coefficient / vacuum_threshold),
            minimum_training_residual=float(np.min(thermal + matrix @ coefficient)),
            minimum_validation_residual=float(residual[minimum]),
            worst_validation_point=validation[minimum].tolist(),
            validation_point_count=len(validation),
            maximum_scaled_coefficient=float(np.max(np.abs(solution.x))),
        )
        violations = np.flatnonzero(residual < -1e-7)
        if not len(violations):
            break
        # Keep the most negative new points; this is a diagnostic, not convergence.
        violations = violations[np.argsort(residual[violations])[:300]]
        extended = np.unique(np.vstack((points, validation[violations])), axis=0)
        if len(extended) == len(points):
            record["stop_reason"] = (
                "Validation failures already occur on the training grid; "
                "solver precision or matrix dropping must be resolved."
            )
            break
        points = extended

    tail = None
    if coefficient is not None:
        tail_radius = max(cutoff, order / kappa, a + 1)
        for _ in range(30):
            argument = beta * (2 * tail_radius + a)
            bound = np.array(
                [eval_genlaguerre(n, -0.5, -argument)
                 for n in range(order + 1)]
            )
            if not np.all(np.isfinite(bound)):
                tail = {
                    "radius": tail_radius,
                    "status": "Floating-point overflow in tail bound; inconclusive.",
                }
                break
            terms = [
                math.log(abs(value)) + math.log(bound[p]) + math.log(bound[q])
                for value, (p, q) in zip(coefficient, pairs)
                if value
            ]
            log_tail = (
                0.5 * math.log(y0 / height)
                - kappa * (tail_radius - a)
                + float(logsumexp(terms))
            )
            lower_thermal = 1 - math.exp(
                -inverse_difference * (tail_radius - a)
            ) / height
            if log_tail < math.log(lower_thermal) - 2:
                tail = {
                    "radius": tail_radius,
                    "log_absolute_elliptic_bound": log_tail,
                    "thermal_lower_bound": lower_thermal,
                    "unvalidated_interval": [cutoff, tail_radius],
                    "status": "Analytic envelope, numerically evaluated; not interval certified.",
                }
                break
            tail_radius *= 1.35

    return {
        "status": "Exploratory floating-point LP; not an exclusion certificate.",
        "environment": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
        },
        "parameter": {
            "central_charge_each": central_charge,
            "gap": gap,
            "gap_over_c": gap / central_charge,
            "degree": order,
            "degree_over_c": order / central_charge,
            "thermal_height": height,
            "sample_cutoff": cutoff,
            "estimated_matrix_working_set_bytes": estimated_bytes,
        },
        "basis": {
            "alpha": -0.5,
            "pair": pairs,
            "count": len(pairs),
            "definition": "(L_p(beta*(E+J))*L_q(beta*(E-J)) + exchanged)/2",
            "coefficient": None if coefficient is None else coefficient.tolist(),
            "coefficient_from_iteration": coefficient_iteration,
        },
        "normalized_vacuum_threshold": vacuum_threshold,
        "history": history,
        "tail": tail,
        "limitation": (
            "Finite grids and double-precision LP do not prove global positivity. "
            "Any unvalidated interval, coefficient conditioning, finite-grid dual "
            "bound, and transcendental rounding must be resolved before exclusion."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--central-charge", type=float, default=13)
    parser.add_argument("--gap", type=float, required=True)
    parser.add_argument("--degree", type=int, default=12)
    parser.add_argument("--height", type=float, default=1 / math.sqrt(3))
    parser.add_argument("--round", type=int, default=4)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = experiment(args.central_charge, args.gap, args.degree,
                        args.height, args.round)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps({
        "parameter": result["parameter"],
        "history": result["history"],
        "tail": result["tail"],
    }, indent=2))


if __name__ == "__main__":
    main()
