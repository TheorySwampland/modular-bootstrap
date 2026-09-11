#!/usr/bin/env python3
"""Fixed-SVD-subspace cutting-plane screening, never a positivity certificate."""

import importlib.util
import json
import math
from pathlib import Path
import resource
import sys
import time
import warnings
import argparse

ROOT = Path(__file__).parent
SPEC = importlib.util.spec_from_file_location("conditioning", ROOT / "elliptic_conditioning.py")
CONDITIONING = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CONDITIONING)  # Sets numerical thread limits before imports.
np = CONDITIONING.np
from scipy.linalg import svd
from scipy.optimize import linprog, minimize_scalar
from scipy.special import eval_genlaguerre


class FixedSubspace:
    def __init__(self, degree, gap):
        self.degree, self.gap = degree, gap
        self.c = 26.0
        self.a = (self.c - 1) / 12
        self.y0, self.height = math.sqrt(3) / 2, 1 / math.sqrt(3)
        self.beta = 2 * math.pi * self.y0
        self.kappa = 2 * math.pi * (self.y0 - self.height)
        self.k = 2 * math.pi * (1 / self.height - self.height)
        self.pairs = CONDITIONING.BASE.basis_pair(degree)
        self.cutoff = max(gap + 8, self.a + (2.5 * degree + 12) / self.kappa)
        if degree == 24:
            points = CONDITIONING.BASE.sample_point(gap, self.cutoff, 32)
            points = np.unique(np.vstack((
                points, CONDITIONING.BASE.sample_point(gap, self.cutoff, 101, True)
            )), axis=0)
            rank_limit, rank_tolerance = len(self.pairs), 0.0
            self.initial_grid = "Union: count=32 unstaggered and count=101 staggered."
        elif degree == 48:
            points = CONDITIONING.BASE.sample_point(gap, self.cutoff, 12)
            rank_limit, rank_tolerance = 128, 1e-8
            self.initial_grid = "count=12 unstaggered; same initial grid as the earlier rank-128 run."
        else:
            raise ValueError("This bounded experiment supports only degrees 24 and 48.")
        self.points = points
        self.initial_point_count = len(points)
        left_vacuum = np.array([
            eval_genlaguerre(j, -0.5, -self.beta * self.a)
            + math.exp(-self.beta)
            * eval_genlaguerre(j, -0.5, self.beta * (2 - self.a))
            for j in range(degree + 1)
        ])
        self.vacuum = np.array([left_vacuum[p] * left_vacuum[q] for p, q in self.pairs])
        self.vacuum_threshold = (
            (self.height * self.y0) ** -0.5
            * math.exp(2 * math.pi * self.a * (1 / self.height - self.y0))
            * (-math.expm1(-2 * math.pi / self.height)) ** 2
            - math.sqrt(self.height / self.y0)
            * math.exp(2 * math.pi * self.a * (self.height - self.y0))
            * (-math.expm1(-2 * math.pi * self.height)) ** 2
        )
        matrix, thermal = self.row(points)
        self.scale = np.maximum(
            np.max(np.abs(matrix), axis=0), np.abs(self.vacuum / self.vacuum_threshold)
        )
        self.scale = np.maximum(self.scale, 1e-100)
        matrix /= self.scale
        objective = self.vacuum / self.vacuum_threshold / self.scale
        objective_norm = np.linalg.norm(objective)
        augmented = np.vstack((matrix / math.sqrt(len(points)), objective / objective_norm))
        u, singular, vt = svd(
            augmented, full_matrices=False, overwrite_a=True,
            check_finite=False, lapack_driver="gesdd",
        )
        del augmented
        rank = min(rank_limit, int(np.sum(singular > rank_tolerance * singular[0])))
        self.transform = vt[:rank].T / singular[:rank]
        stable = u[:-1, :rank] * math.sqrt(len(points))
        self.objective = u[-1, :rank] * objective_norm
        self.initial_reconstruction_error = float(
            np.max(np.abs(matrix @ self.transform - stable))
        )
        self.singular = singular
        self.rank = rank
        del matrix, u, vt
        self.row_scale = np.maximum(1.0, np.max(np.abs(stable), axis=1))
        self.matrix = stable / self.row_scale[:, None]
        self.thermal = thermal
        self.rhs = thermal / self.row_scale
        self.known = {(float(d).hex(), int(j)) for d, j in points}

    def row(self, points):
        dimension, spin = points.T
        energy = dimension - self.a
        left = np.array([
            eval_genlaguerre(j, -0.5, self.beta * (energy + spin))
            for j in range(self.degree + 1)
        ])
        right = np.array([
            eval_genlaguerre(j, -0.5, self.beta * (energy - spin))
            for j in range(self.degree + 1)
        ])
        matrix = np.array([
            (left[p] * right[q] + left[q] * right[p]) / 2 for p, q in self.pairs
        ]).T
        matrix *= (
            math.sqrt(self.y0 / self.height) * np.exp(-self.kappa * energy)
            * (1 - 2 * (spin.astype(int) % 2))
        )[:, None]
        return matrix, 1 - np.exp(-self.k * energy) / self.height

    def residual(self, points, coefficient):
        answer = []
        for start in range(0, len(points), 256):
            matrix, thermal = self.row(points[start:start + 256])
            answer.extend(thermal + matrix @ coefficient)
        return np.asarray(answer)

    def append(self, points):
        original, thermal = self.row(points)
        stable = (original / self.scale) @ self.transform
        row_scale = np.maximum(1.0, np.max(np.abs(stable), axis=1))
        self.matrix = np.vstack((self.matrix, stable / row_scale[:, None]))
        self.rhs = np.concatenate((self.rhs, thermal / row_scale))
        self.thermal = np.concatenate((self.thermal, thermal))
        self.row_scale = np.concatenate((self.row_scale, row_scale))
        self.points = np.vstack((self.points, points))
        self.known.update((float(d).hex(), int(j)) for d, j in points)


def experiment(degree, gap, iterations, solver_seconds):
    started = time.monotonic()
    problem = FixedSubspace(degree, gap)
    history = []
    for iteration in range(iterations):
        solve_started = time.monotonic()
        objective_factor = 1 / np.max(np.abs(problem.objective))
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore", message="Unrecognized options detected")
            solution = linprog(
                -problem.objective * objective_factor,
                A_ub=-problem.matrix, b_ub=problem.rhs,
                bounds=[(None, None)] * problem.rank, method="highs",
                options={
                    "threads": 1, "time_limit": solver_seconds,
                    "small_matrix_value": 1e-12,
                    "primal_feasibility_tolerance": 1e-9,
                    "dual_feasibility_tolerance": 1e-9,
                },
            )
        record = {
            "iteration": iteration,
            "training_point_count": len(problem.points),
            "solver_status": int(solution.status),
            "solver_message": solution.message,
            "solver_seconds": time.monotonic() - solve_started,
        }
        history.append(record)
        if not solution.success:
            record["stop_reason"] = "No successful optimum; not interpreted as exact infeasibility."
            break
        coefficient = (problem.transform @ solution.x) / problem.scale
        original_training = problem.residual(problem.points, coefficient)
        stable_training = (problem.rhs + problem.matrix @ solution.x) * problem.row_scale
        record.update(
            stable_vacuum_lift=float(problem.objective @ solution.x),
            original_vacuum_lift=float(problem.vacuum @ coefficient / problem.vacuum_threshold),
            minimum_stable_training_residual=float(np.min(stable_training)),
            minimum_original_training_residual=float(np.min(original_training)),
            maximum_training_action_discrepancy=float(
                np.max(np.abs(original_training - stable_training))
            ),
            maximum_positive_row_scale=float(np.max(problem.row_scale)),
            coefficient=coefficient.tolist(),
        )
        # Changing count changes the deterministic interior grid on every solve.
        count = 3 * degree + 67 + 19 * iteration
        validation = CONDITIONING.BASE.sample_point(gap, problem.cutoff, count, True)
        values = problem.residual(validation, coefficient)
        minima = []
        for spin in range(math.floor(problem.cutoff) + 1):
            indices = np.flatnonzero(validation[:, 1] == spin)
            for offset in range(1, len(indices) - 1):
                i = indices[offset]
                if values[i] < -1e-7 and values[i] < values[indices[offset - 1]] and values[i] < values[indices[offset + 1]]:
                    minima.append((
                        float(values[i]), spin,
                        float(validation[indices[offset - 1], 0]),
                        float(validation[indices[offset + 1], 0]),
                    ))
        minima.sort()
        polished = []
        for _, spin, lower, upper in minima[:24]:
            def function(dimension):
                return float(problem.residual(np.array([[dimension, spin]]), coefficient)[0])
            optimum = minimize_scalar(
                function, bounds=(lower, upper), method="bounded",
                options={"xatol": 1e-10, "maxiter": 60},
            )
            if optimum.success:
                polished.append((float(optimum.fun), float(optimum.x), spin))
        polished.sort()
        grid_worst_indices = np.argsort(values)
        grid_worst = [
            (float(values[i]), float(validation[i, 0]), int(validation[i, 1]))
            for i in grid_worst_indices[:5]
        ]
        all_worst = sorted(grid_worst + polished)
        record.update(
            validation_grid_count_parameter=count,
            validation_point_count=len(validation),
            validation_points_absent_from_training=sum(
                (float(d).hex(), int(j)) not in problem.known for d, j in validation
            ),
            minimum_grid_validation_residual=float(np.min(values)),
            worst_grid_point=grid_worst[0],
            polished_minimum_count=len(polished),
            worst_polished_point=polished[0] if polished else None,
            decimal_check=CONDITIONING.decimal_check(
                problem.c, degree, problem.pairs, coefficient, all_worst[:2]
            ),
        )
        # Every successful solve receives a fresh grid, including the last one.
        if iteration + 1 == iterations:
            record["stop_reason"] = "Reached prescribed iteration cap after fresh validation."
            break
        # Preserve coverage of distinct polished basins before filling from
        # the most negative grid points. This is not a global residual sort.
        candidates = [point for point in polished if point[0] < -1e-7] + [
            (float(values[i]), float(validation[i, 0]), int(validation[i, 1]))
            for i in grid_worst_indices
            if values[i] < -1e-7
        ]
        selected, keys = [], set(problem.known)
        for residual, dimension, spin in candidates:
            key = (dimension.hex(), spin)
            if key not in keys:
                selected.append((dimension, spin))
                keys.add(key)
            if len(selected) == 80:
                break
        record["added_cut_point"] = selected
        if not selected:
            record["stop_reason"] = "No new sampled violation below tolerance; global positivity remains unproved."
            break
        added_residual = problem.residual(np.asarray(selected), coefficient)
        record["minimum_added_cut_residual"] = float(np.min(added_residual))
        record["maximum_added_cut_residual"] = float(np.max(added_residual))
        problem.append(np.asarray(selected, dtype=float))
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return {
        "status": "Fixed-subspace cutting-plane screening; not an exclusion certificate.",
        "parameter": {
            "central_charge_each": problem.c, "gap": gap, "degree": degree,
            "height": problem.height, "cutoff": problem.cutoff,
            "iteration_cap": iterations, "solver_seconds_cap": solver_seconds,
            "rank": problem.rank, "basis_count": len(problem.pairs),
            "threads": 1, "maximum_added_points_per_iteration": 80,
            "maximum_local_minimizations_per_iteration": 24,
        },
        "environment": {
            "numpy": np.__version__, "scipy": CONDITIONING.scipy.__version__,
        },
        "initial_grid": problem.initial_grid,
        "initial_training_point_count": problem.initial_point_count,
        "initial_singular_value": problem.singular.tolist(),
        "initial_transform_reconstruction_error": problem.initial_reconstruction_error,
        "transform_policy": (
            "One initial augmented SVD; transform and column scale are fixed throughout. "
            "Initial rows use U; added rows use the original kernel times the same transform. "
            "All inequality rows and their thermal offsets receive the same positive row scaling."
        ),
        "pair": problem.pairs,
        "history": history,
        "elapsed_seconds": time.monotonic() - started,
        "process_peak_rss_bytes": int(peak if sys.platform == "darwin" else peak * 1024),
        "limitation": (
            "The degree-48 run remains in its fixed rank-128 candidate subspace. "
            "Grid testing and bounded local minimization do not establish global "
            "positivity or control omitted spins/tails. Numerical LP status is "
            "not an exact feasibility theorem. Decimal checks re-evaluate rounded "
            "coefficients and are not interval certificates."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, choices=(24, 48), required=True)
    parser.add_argument("--gap", type=float, required=True)
    parser.add_argument("--iterations", type=int, default=5)
    parser.add_argument("--solver-seconds", type=float, default=20)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 1 <= args.iterations <= 5 or not 0 < args.solver_seconds <= 20:
        parser.error("Require one through five iterations and a solver cap at most 20 seconds.")
    result = experiment(args.degree, args.gap, args.iterations, args.solver_seconds)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps({
        "parameter": result["parameter"],
        "history": [
            {key: value for key, value in record.items() if key not in ("coefficient", "added_cut_point", "decimal_check")}
            for record in result["history"]
        ],
        "elapsed_seconds": result["elapsed_seconds"],
        "process_peak_rss_bytes": result["process_peak_rss_bytes"],
    }, indent=2))


if __name__ == "__main__":
    main()
