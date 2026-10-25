#!/usr/bin/env -S uv run --with python-flint
"""Export the screened physical obstacle model on Omega_C minus Omega_D.

The all-even coefficient file and the accepted finite-kernel coercivity result
are read-only inputs.  No LDL or prior boundary certificate is rerun here.
Export balls describe the exact chosen finite kernel; actual-model uncertainty
is kept separately in uniform row envelopes.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import time
from math import comb
from pathlib import Path

from flint import arb, arb_mat, ctx


DIRECTORY = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("physical_finite_kernel", DIRECTORY / "physical-finite-kernel.py")
KERNEL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(KERNEL)


def upper(value: arb) -> arb:
    return value.abs_upper()


def identity(size: int) -> arb_mat:
    out = arb_mat(size, size)
    for i in range(size):
        out[i, i] = 1
    return out


def column(matrix: arb_mat, index: int) -> arb_mat:
    return arb_mat([[matrix[i, index]] for i in range(matrix.nrows())])


def lift_vector(vector: arb_mat) -> arb_mat:
    return arb_mat([[arb(0)]] + [[vector[i, 0]] for i in range(vector.nrows())])


def lift_matrix(matrix: arb_mat) -> arb_mat:
    size = matrix.nrows()
    out = arb_mat(size + 1, size + 1)
    for i in range(size):
        for j in range(size):
            out[i + 1, j + 1] = matrix[i, j]
    return out


def symmetric(matrix: arb_mat) -> arb_mat:
    return (matrix + matrix.transpose()) / 2


def row_indices(spin: int, order: int, lifted: bool = False) -> list[int]:
    result = list(range(spin * (order + 1), (spin + 1) * (order + 1)))
    if lifted:
        result = [i + 1 for i in result]
        if spin == 0:
            result.insert(0, 0)
    return result


def row_powers(spin: int, order: int, lifted: bool = False) -> list[int]:
    result = [1] + [2 * k for k in range(1, order + 1)] if spin == 0 else list(range(order + 1))
    if spin == 0 and lifted:
        result.insert(0, 0)
    return result


def bernstein_coefficients(power: list[arb], left: arb, right: arb) -> list[arb]:
    """Exact interval conversion from powers to Bernstein on [left,right]."""
    degree = len(power) - 1
    left_power = [left**k for k in range(degree + 1)]
    width_power = [(right - left)**k for k in range(degree + 1)]
    shifted = [width_power[j] * sum((power[k] * comb(k, j) * left_power[k - j]
                                   for k in range(j, degree + 1)), arb(0))
               for j in range(degree + 1)]
    return [sum((shifted[j] * arb(comb(i, j)) / comb(degree, j)
                 for j in range(i + 1)), arb(0)) for i in range(degree + 1)]


def split_bernstein(coefficients: list[arb]) -> tuple[list[arb], list[arb]]:
    work = coefficients[:]
    left, right = [work[0]], [work[-1]]
    while len(work) > 1:
        work = [(a + b) / 2 for a, b in zip(work, work[1:])]
        left.append(work[0])
        right.append(work[-1])
    return left, list(reversed(right))


def polynomial_supremum(power: list[arb], left: arb, depth: int = 4) -> arb:
    cells = [bernstein_coefficients(power, left, arb(1))]
    for _ in range(depth):
        cells = [part for cell in cells for part in split_bernstein(cell)]
    return max(upper(value) for cell in cells for value in cell).upper()


def vector_row_supremum(vector: arb_mat, spin: int, order: int, left: arb,
                        lifted: bool = True) -> arb:
    powers = row_powers(spin, order, lifted)
    indices = row_indices(spin, order, lifted)
    polynomial = [arb(0) for _ in range(max(powers) + 1)]
    for i, p in zip(indices, powers):
        polynomial[p] += vector[i, 0]
    return polynomial_supremum(polynomial, left)


def norm_row_supremum(matrix: arb_mat, spin: int, order: int, left: arb) -> arb:
    powers = row_powers(spin, order)
    indices = row_indices(spin, order)
    polynomial = [arb(0) for _ in range(2 * max(powers) + 1)]
    for i, p in zip(indices, powers):
        for j, q in zip(indices, powers):
            polynomial[p + q] += matrix[i, j]
    return polynomial_supremum(polynomial, left).sqrt().upper()


def scalar_product(left: arb_mat, gram: arb_mat, right: arb_mat) -> arb:
    return (left.transpose() * gram * right)[0, 0]


def print_stage(name: str, started: float, **extra) -> None:
    print(json.dumps({"stage": name, "elapsed_seconds": time.monotonic() - started, **extra}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coefficient", type=Path, default=DIRECTORY / "physical-niebur-coefficient.json")
    parser.add_argument("--accepted", type=Path, default=DIRECTORY / "physical-finite-kernel.json")
    parser.add_argument("--output", type=Path, default=DIRECTORY / "physical-obstacle-model.json")
    parser.add_argument("--digits", type=int, default=300)
    parser.add_argument("--export-digits", type=int, default=180)
    args = parser.parse_args()
    ctx.dps = args.digits
    started = time.monotonic()
    order = 50
    cutoff_D, cutoff_C = arb(51) / 100, arb(153) / 125
    coefficient = KERNEL.CoefficientData(args.coefficient, order)
    accepted = json.loads(args.accepted.read_text())
    assert accepted["status"] == "FULL_FINITE_CHARGE_BOUNDARY_ENCLOSURE"
    assert accepted["order"] == order
    assert accepted["case"] == {"a": "17/5", "D": "51/100", "B": "51/100", "C": "153/125"}
    d = KERNEL.FiniteBand(coefficient, cutoff_D, order)
    c = KERNEL.FiniteBand(coefficient, cutoff_C, order)
    nd, nc = d.dimension, c.dimension
    print_stage("finite_kernel_built", started, dimension_D=nd, dimension_C=nc)

    restriction = arb_mat(nc, nd)
    ratio_D = {}
    for spin in d.rows:
        if spin == 0:
            for p in range(order + 1):
                exponent = arb(1) / 2 if p == 0 else arb(p)
                restriction[d.index[spin, p], d.index[spin, p]] = (cutoff_D / cutoff_C)**exponent
        else:
            width_D = (cutoff_D - arb(spin) / 2)**2 / cutoff_D
            width_C = (cutoff_C - arb(spin) / 2)**2 / cutoff_C
            ratio_D[spin] = width_D / width_C
            for p in range(order + 1):
                restriction[c.index[spin, p], d.index[spin, p]] = ratio_D[spin]**p
    gram_D_global = restriction * d.gram * restriction.transpose()
    q_D_global = restriction * d.q
    cross = c.matrix * restriction
    matrix_D = restriction.transpose() * cross
    source_D = restriction.transpose() * c.source
    system_D = identity(nd) + matrix_D * d.gram
    g_D = matrix_D * d.q
    rhs = arb_mat([[source_D[i, 0], g_D[i, 0]] + [cross[j, i] for j in range(nc)]
                   for i in range(nd)])
    solution_D = system_D.solve(rhs)
    u_D, v_D = column(solution_D, 0), column(solution_D, 1)
    inverse_column = arb_mat([[solution_D[i, j + 2] for j in range(nc)] for i in range(nd)])
    screened = symmetric(c.matrix - cross * d.gram * inverse_column)
    source_screened = c.source - cross * d.gram * u_D
    price_D_correction = cross * d.q - cross * d.gram * v_D
    system_C = identity(nc) + c.matrix * c.gram
    price_C_correction = system_C.solve(c.matrix * c.q)
    shell = 9 * (cutoff_C / cutoff_D).log() + 32 * cutoff_C.log()
    capacity = shell + (d.q.transpose() * v_D)[0, 0] - (c.q.transpose() * price_C_correction)[0, 0]
    threshold = 7 + (d.q.transpose() * u_D)[0, 0]
    assert capacity > 0
    multiplier = threshold / capacity
    threshold_vector = arb_mat(nc + 1, 1)
    threshold_vector[0, 0] = -1
    threshold_vector[order + 2, 0] = 2
    threshold_vector[2 * order + 3, 0] = 4
    price_D = threshold_vector - lift_vector(price_D_correction)
    price_C = threshold_vector - lift_vector(price_C_correction)
    source_f = lift_vector(source_screened) + multiplier * price_D
    matrix_S = lift_matrix(screened)
    matrix_H = matrix_S - price_D * price_D.transpose() / capacity
    gram_X = lift_matrix(c.gram - gram_D_global)
    gram_X[0, 0] = (cutoff_C / cutoff_D).log()
    gram_X[0, 1] = gram_X[1, 0] = 2 * (1 - (cutoff_D / cutoff_C).sqrt())
    for p in range(1, order + 1):
        gram_X[0, p + 1] = gram_X[p + 1, 0] = (1 - (cutoff_D / cutoff_C)**p) / p
    beta = scalar_product(price_C, gram_X, source_f)
    print_stage("screened_solve_complete", started, capacity=capacity.str(30),
                threshold=threshold.str(30), beta=beta.str(30))

    # Reuse the accepted coercivity, allowing for the tiny change from the
    # separately normalized D midpoint to the restriction of the C midpoint.
    difference_M = matrix_D - d.matrix
    difference_b = source_D - d.source
    delta_M = sum((upper(difference_M[i, j]) * d.feature_norm[i] * d.feature_norm[j]
                   for i in range(nd) for j in range(nd)), arb(0))
    delta_b = sum((upper(difference_b[i, 0]) * d.feature_norm[i] for i in range(nd)), arb(0))
    difference_g = difference_M * d.q
    delta_g = sum((upper(difference_g[i, 0]) * d.feature_norm[i] for i in range(nd)), arb(0))
    error_D = d.operator_error + delta_M
    source_error_D = d.source_error + delta_b
    g_error_D = d.g_error + delta_g
    mu_D = arb(accepted["band"][0]["finite_coercivity"]) - d.operator_error
    mu_C = arb(accepted["band"][1]["finite_coercivity"]) - c.operator_error
    assert mu_D > 0 and mu_C > 0
    u_norm_D = KERNEL.vector_norm(u_D, d.gram)
    v_norm_D = KERNEL.vector_norm(v_D, d.gram)
    v_norm_C = KERNEL.vector_norm(price_C_correction, c.gram)
    u_error_D = (source_error_D + error_D * u_norm_D) / mu_D
    v_error_D = (g_error_D + error_D * v_norm_D) / mu_D
    v_error_C = (c.g_error + c.operator_error * v_norm_C) / mu_C
    capacity_actual = arb(accepted["compact_capacity"])
    threshold_actual = arb(accepted["threshold_numerator"])
    capacity_error = upper(capacity_actual - capacity)
    threshold_error = upper(threshold_actual - threshold)
    capacity_lower = (capacity - capacity_error).lower()
    assert capacity_lower > 0
    multiplier_error = (threshold_error + upper(multiplier) * capacity_error) / capacity_lower

    left = [(cutoff_D / cutoff_C).sqrt(), ratio_D[1], arb(0)]
    row_mass = [(cutoff_C / cutoff_D).log(), 2 * (cutoff_C / cutoff_D).log(), 2 * cutoff_C.log()]
    point_norm_D_matrix = cross * d.gram * cross.transpose()
    inverse_norm_D_matrix = inverse_column.transpose() * d.gram * inverse_column
    point_norm_C_matrix = c.matrix * c.gram * c.matrix
    bound_price_D, bound_R_D, bound_inverse_D, bound_R_C = [], [], [], []
    for spin in c.rows:
        bound_price_D.append(vector_row_supremum(price_D, spin, order, left[spin]))
        bound_R_D.append(norm_row_supremum(point_norm_D_matrix, spin, order, left[spin]))
        bound_inverse_D.append(norm_row_supremum(inverse_norm_D_matrix, spin, order, left[spin]))
        bound_R_C.append(norm_row_supremum(point_norm_C_matrix, spin, order, left[spin]))
        print_stage("bernstein_row_bound", started, spin=spin,
                    price_D=bound_price_D[-1].str(20), inverse_column_norm=bound_inverse_D[-1].str(20))

    feature_D = [gram_D_global[i, i].sqrt().upper() for i in range(nc)]
    feature_C = c.feature_norm
    tail_square_D = [(cutoff_D / cutoff_C)**2 / 2, d.row_mass[1], arb(0)]
    tail_square_C = [arb(1) / 2, c.row_mass[1], c.row_mass[2]]
    tail_moment_D = [cutoff_D / cutoff_C, 2 * d.row_mass[1], arb(0)]
    tail_moment_C = [arb(1), 2 * c.row_mass[1], 4 * c.row_mass[2]]
    row_R_error_D, row_R_error_C = [], []
    row_g_error_D, row_g_error_C, row_source_error = [], [], []
    raw_kernel_error = [[arb(0) for _ in c.rows] for _ in c.rows]
    for spin in c.rows:
        indices = row_indices(spin, order)
        coefficient_row_error = [sum((c.matrix_radius[i][j] for i in indices), arb(0)) for j in range(nc)]
        row_R_error_D.append(sum((coefficient_row_error[j] * feature_D[j] for j in range(nc)), arb(0))
                             + sum((c.tail_kernel[spin][j]**2 * tail_square_D[j] for j in c.rows), arb(0)).sqrt())
        row_R_error_C.append(sum((coefficient_row_error[j] * feature_C[j] for j in range(nc)), arb(0))
                             + sum((c.tail_kernel[spin][j]**2 * tail_square_C[j] for j in c.rows), arb(0)).sqrt())
        row_g_error_D.append(sum((coefficient_row_error[j] * upper(q_D_global[j, 0]) for j in range(nc)), arb(0))
                             + sum((c.tail_kernel[spin][j] * tail_moment_D[j] for j in c.rows), arb(0)))
        row_g_error_C.append(sum((coefficient_row_error[j] * c.q_abs[j] for j in range(nc)), arb(0))
                             + sum((c.tail_kernel[spin][j] * tail_moment_C[j] for j in c.rows), arb(0)))
        row_source_error.append(sum((c.source_radius[i] for i in indices), arb(0)) + c.tail_source[spin])
        for other in c.rows:
            raw_kernel_error[spin][other] = c.tail_kernel[spin][other] + sum(
                (c.matrix_radius[i][j] for i in indices for j in row_indices(other, order)), arb(0))
    price_D_error, price_C_error, screened_source_error, f_error = [], [], [], []
    for spin in c.rows:
        screened_source_error.append(row_source_error[spin] + row_R_error_D[spin] * u_norm_D
                                     + (bound_R_D[spin] + row_R_error_D[spin]) * u_error_D)
        price_D_error.append(row_g_error_D[spin] + row_R_error_D[spin] * v_norm_D
                             + (bound_R_D[spin] + row_R_error_D[spin]) * v_error_D)
        price_C_error.append(row_g_error_C[spin] + row_R_error_C[spin] * v_norm_C
                             + (bound_R_C[spin] + row_R_error_C[spin]) * v_error_C)
        f_error.append(screened_source_error[spin] + upper(multiplier) * price_D_error[spin]
                       + (bound_price_D[spin] + price_D_error[spin]) * multiplier_error)
    screened_error, full_error = [], []
    for i in c.rows:
        screened_row, full_row = [], []
        for j in c.rows:
            ei, ej = row_R_error_D[i], row_R_error_D[j]
            wi, wj = bound_inverse_D[i], bound_inverse_D[j]
            error = raw_kernel_error[i][j] + ei * wj + wi * ej + error_D * wi * wj
            error += (ei + error_D * wi) * (ej + error_D * wj) / mu_D
            screened_row.append(error.upper())
            ti, tj = bound_price_D[i], bound_price_D[j]
            zi, zj = price_D_error[i], price_D_error[j]
            error += (zi * tj + ti * zj + zi * zj) / capacity_lower
            error += ti * tj * capacity_error / (capacity * capacity_lower)
            full_row.append(error.upper())
        screened_error.append(screened_row)
        full_error.append(full_row)
    error_h_L2 = sum((row_mass[j] * price_C_error[j]**2 for j in c.rows), arb(0)).sqrt()
    error_f_L2 = sum((row_mass[j] * f_error[j]**2 for j in c.rows), arb(0)).sqrt()
    norm_h = KERNEL.vector_norm(price_C, gram_X)
    norm_f = KERNEL.vector_norm(source_f, gram_X)
    beta_error = error_h_L2 * norm_f + norm_h * error_f_L2 + error_h_L2 * error_f_L2

    fmt = lambda value: value.str(args.export_digits)
    vec = lambda value: [fmt(value[i, 0]) for i in range(value.nrows())]
    mat = lambda value: [[fmt(value[i, j]) for j in range(value.ncols())] for i in range(value.nrows())]
    small_vec = lambda value: [fmt(x.upper()) for x in value]
    small_mat = lambda value: [small_vec(row) for row in value]
    result = {
        "status": "SCREENED_PHYSICAL_OBSTACLE_MODEL_WITH_UNIFORM_ERROR",
        "case": accepted["case"], "order": order, "digits": args.digits,
        "export_digits": args.export_digits, "dimension": nc + 1,
        "input": {"coefficient": str(args.coefficient), "accepted_kernel": str(args.accepted)},
        "finite_model_semantics": "Exact symmetric midpoint of the C-normalized order-50 complete physical kernel, with exact finite screened solve. Export balls contain numerical operations only; actual-model errors are in actual_error.",
        "basis": {"scalar": "[1,sqrt(E/C),(E/C)^1,...,(E/C)^50]", "spin": "w_j^p, p=0,...,50; w_j=(E-j)/((C-j/2)^2/C)",
                  "row_offset": [0, 52, 103], "row_size": [52, 51, 51],
                  "scalar_coordinate": "sqrt(E/C)", "spin_coordinate": "w_j",
                  "coordinate_left": [fmt(x) for x in left], "coordinate_right": ["1", "1", "1"],
                  "measure": ["dE/E", "2 dE/sqrt(E^2-1)", "2 dE/sqrt(E^2-4)"],
                  "row_mass": [fmt(x) for x in row_mass]},
        "matrix_H": mat(matrix_H), "matrix_S_correction": mat(matrix_S),
        "source_f": vec(source_f), "source_screened": vec(lift_vector(source_screened)),
        "price_D": vec(price_D), "price_C": vec(price_C), "gram_X": mat(gram_X),
        "capacity_Gamma": fmt(capacity), "threshold_tau": fmt(threshold),
        "multiplier_lambda": fmt(multiplier), "beta_h_f": fmt(beta),
        "actual_error": {
            "source_row": small_vec(f_error), "kernel_row": small_mat(full_error),
            "screened_kernel_row": small_mat(screened_error),
            "screened_source_row": small_vec(screened_source_error),
            "price_D_row": small_vec(price_D_error), "price_C_row": small_vec(price_C_error),
            "capacity_Gamma": fmt(capacity_actual), "capacity_error": fmt(capacity_error),
            "threshold_tau": fmt(threshold_actual), "threshold_error": fmt(threshold_error),
            "multiplier_error": fmt(multiplier_error), "beta_error": fmt(beta_error),
            "beta_h_f": fmt(beta + arb(0, upper(beta_error))),
            "source_L2": fmt(error_f_L2), "price_C_L2": fmt(error_h_L2),
            "scope": "Uniform on all of X row by row, including row endpoints; export-ball midpoint errors must be added separately by a consumer."},
        "bound": {"method": "Power-to-Bernstein enclosure, four dyadic subdivisions per complete row; no sampled sign certificate.",
                  "price_D_row": small_vec(bound_price_D), "raw_D_column_norm_row": small_vec(bound_R_D),
                  "inverse_D_column_norm_row": small_vec(bound_inverse_D), "raw_C_column_norm_row": small_vec(bound_R_C),
                  "operator_error_D": fmt(error_D), "source_error_D": fmt(source_error_D),
                  "g_error_D": fmt(g_error_D), "coercivity_actual_D": fmt(mu_D), "coercivity_actual_C": fmt(mu_C),
                  "u_D_norm": fmt(u_norm_D), "v_D_norm": fmt(v_norm_D), "v_C_norm": fmt(v_norm_C),
                  "u_D_error": fmt(u_error_D), "v_D_error": fmt(v_error_D), "v_C_error": fmt(v_error_C),
                  "price_C_norm_X": fmt(norm_h), "source_f_norm_X": fmt(norm_f)},
        "elapsed_seconds": time.monotonic() - started,
        "limitation": "This exports one actual finite-charge model for a continuous obstacle certificate. It does not by itself certify a contact set, KKT residual, large-charge result, or gamma_Z."
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print_stage("export_complete", started, output=str(args.output),
                source_error=small_vec(f_error), kernel_error=small_mat(full_error),
                beta_actual=result["actual_error"]["beta_h_f"])


if __name__ == "__main__":
    main()
