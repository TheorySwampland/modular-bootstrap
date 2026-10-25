#!/usr/bin/env -S uv run --with python-flint
"""Recover even continued Kloosterman constants with Arb residual certificates.

The default reproduces the successful n=1 certificate. The attempted
48-mode n=1..4 configuration is not certified: intermediate K_0 scale
balls can contain zero in python-flint 0.9.0 at 120 decimal digits.

Run with uv run --with python-flint <this file> [--output <file.json>].
This computes b_n = Z_{n,1}(1/2) + Z_{n,-1}(1/2), not a physical inverse.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from flint import arb, arb_mat, ctx


def upper(x: arb) -> arb:
    return x.abs_upper()


def k_table(z: arb, maximum: int) -> list[arb]:
    values = [z.bessel_k(0), z.bessel_k(1)]
    for order in range(1, maximum):
        values.append(values[-2] + 2 * order / z * values[-1])
    return values


def i_table(z: arb, maximum: int) -> list[arb]:
    # Forward recurrence is enclosed, including any cancellation loss.
    values = [z.bessel_i(0), z.bessel_i(1)]
    for order in range(1, maximum):
        values.append(values[-2] - 2 * order / z * values[-1])
    return values


def derivative(values: list[arb], order: int) -> arb:
    return values[1] if order == 0 else (values[order - 1] + values[order + 1]) / 2


def scalar_term(n: int, order: int, pi: arb) -> arb:
    divisors = [d for d in range(1, n + 1) if n % d == 0]
    if order == 0:
        return arb(2 * len(divisors))
    sigma = sum((arb(d) ** (-2 * order) for d in divisors), arb(0))
    s = arb(order) + arb(1) / 2
    return pi**s * n**order * sigma / (order * s.gamma() * arb(2 * order + 1).zeta())


class ArcTable:
    def __init__(self, count: int, modes: int, maximum_order: int, inputs: list[int]):
        self.count = count
        self.pi = arb.pi()
        self.x = [(1 + ((2 * r + 1) * self.pi / (2 * count)).cos()) / 4 for r in range(count)]
        self.y = [(1 - x * x).sqrt() for x in self.x]
        self.root_y = [y.sqrt() for y in self.y]
        self.cos = [[(2 * self.pi * j * x).cos() for j in range(1, modes + 1)] for x in self.x]
        self.sin = [[(2 * self.pi * j * x).sin() for j in range(1, modes + 1)] for x in self.x]
        self.k = [[k_table(2 * self.pi * j * y, maximum_order + 1) for j in range(1, modes + 1)] for y in self.y]
        self.i = {n: [i_table(2 * self.pi * n * y, maximum_order + 1) for y in self.y] for n in inputs}

    def source(self, n: int, order: int) -> list[arb]:
        odd = order % 2 == 1
        scalar = arb(0) if odd else scalar_term(n, order, self.pi)
        output = []
        for r in range(self.count):
            x, y, root = self.x[r], self.y[r], self.root_y[r]
            it = self.i[n][r]
            angle = 2 * self.pi * n * x
            if odd:
                output.append(root * it[order] * angle.sin())
            else:
                direct = root * ((it[order] / 2 + 2 * self.pi * n * y * derivative(it, order)) * angle.cos()
                                 - 2 * self.pi * n * x * it[order] * angle.sin())
                output.append(direct + (arb(1) / 2 - order) * scalar * y ** (arb(1) / 2 - order))
        return output

    def basis(self, row: int, j: int, order: int) -> arb:
        """Value (odd) or radial derivative (even) of 2 sqrt(y) K cos/sin."""
        root, y, x = self.root_y[row], self.y[row], self.x[row]
        kt = self.k[row][j - 1]
        if order % 2:
            return 2 * root * kt[order] * self.sin[row][j - 1]
        return 2 * root * ((kt[order] / 2 - 2 * self.pi * j * y * derivative(kt, order)) * self.cos[row][j - 1]
                           - 2 * self.pi * j * x * kt[order] * self.sin[row][j - 1])


class EllipseBound:
    """Bernstein ellipse of parameter 2 for x=(1+t)/4."""

    def __init__(self, modes: int, maximum_order: int, inputs: list[int]):
        self.pi = arb.pi()
        self.x_abs = arb(90).sqrt() / 16
        self.x_imag = arb(3) / 16
        self.y_min = arb(175).sqrt() / 16
        self.y_max = arb(346).sqrt() / 16
        self.root_max = self.y_max.sqrt()
        self.k = [k_table(2 * self.pi * j * self.y_min, maximum_order + 1) for j in range(1, modes + 1)]
        self.i = {n: i_table(2 * self.pi * n * self.y_max, maximum_order + 1) for n in inputs}
        self.exp = [(2 * self.pi * j * self.x_imag).exp() for j in range(1, max(modes, max(inputs)) + 1)]

    def bound(self, n: int, order: int, coefficients: list[arb]) -> arb:
        odd = order % 2 == 1
        it = self.i[n]
        if odd:
            total = self.root_max * upper(it[order]) * self.exp[n - 1]
        else:
            total = self.root_max * ((arb(1) / 2 + 2 * self.pi * n * self.x_abs) * upper(it[order])
                                    + 2 * self.pi * n * self.y_max * upper(derivative(it, order))) * self.exp[n - 1]
            scalar = scalar_term(n, order, self.pi)
            scalar_power = self.root_max if order == 0 else self.y_min ** (arb(1) / 2 - order)
            total += abs(arb(1) / 2 - order) * upper(scalar) * scalar_power
        for j, coefficient in enumerate(coefficients, 1):
            kt = self.k[j - 1]
            if odd:
                one = kt[order]
            else:
                one = (arb(1) / 2 + 2 * self.pi * j * self.x_abs) * kt[order]
                one += 2 * self.pi * j * self.y_max * derivative(kt, order)
            total += 2 * self.root_max * upper(coefficient) * upper(one) * self.exp[j - 1]
        return total.upper()


def chebyshev_matrix(count: int) -> arb_mat:
    pi = arb.pi()
    return arb_mat([[arb(1) / count if degree == 0 else 2 * (degree * (2 * r + 1) * pi / (2 * count)).cos() / count
                     for r in range(count)] for degree in range(count)])


def residual_bound(source: list[arb], table: ArcTable, order: int, coefficients: list[arb],
                   dct: arb_mat, ellipse: EllipseBound, n: int) -> tuple[arb, arb, arb]:
    values = []
    for r in range(table.count):
        values.append([source[r] + sum((coefficient * table.basis(r, j, order)
                                       for j, coefficient in enumerate(coefficients, 1)), arb(0))])
    cheb = dct * arb_mat(values)
    polynomial = sum((upper(cheb[j, 0]) for j in range(table.count)), arb(0)).upper()
    remainder = (4 * ellipse.bound(n, order, coefficients) * arb(2) ** (-(table.count - 1))).upper()
    return (polynomial + remainder).upper(), polynomial, remainder


def order_tail(n: int, last_order: int, pi: arb) -> arb:
    """4 sum_{k>K} zeta(2k) I_{2k}(4pi sqrt(n)), with a geometric majorant."""
    first = 2 * (last_order + 1)
    z = 4 * pi * arb(n).sqrt()
    ratio = z * z / (4 * (first + 1) * (first + 2))
    if not ratio < 1:
        raise ValueError("Increase --order until the rigorous Bessel tail ratio is below 1")
    return (4 * arb(first).zeta() * z.bessel_i(first) / (1 - ratio)).upper()


def serialize(x: arb, digits: int = 45) -> str:
    return x.str(digits)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=int, nargs="+", default=[1])
    parser.add_argument("--mode", type=int, default=24)
    parser.add_argument("--order", type=int, default=20)
    parser.add_argument("--sample", type=int, default=80)
    parser.add_argument("--digits", type=int, default=120)
    parser.add_argument("--fit", choices=["collocation", "oversampled"], default="collocation",
                        help="oversampled is experimental and did not certify the attempted 48-mode block")
    parser.add_argument("--midpoint-system", action="store_true",
                        help="experimental: replace the candidate system by its exact midpoints")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if any(n < 1 for n in args.input):
        parser.error("Inputs must be positive")
    if args.sample <= args.mode:
        parser.error("Use more certification samples than trial modes")
    ctx.dps = args.digits
    start = time.monotonic()
    pi = arb.pi()
    a0 = arb(3).sqrt() / 2
    alpha = (2 * arb(3).sqrt() - 1) / 3
    trace_constant = (8 / arb(3).sqrt()).sqrt()
    arc_length = pi / 3
    print(json.dumps({"stage": "table", "input": args.input, "mode": args.mode, "order": args.order,
                      "sample": args.sample, "digits": args.digits}), flush=True)
    if args.fit == "collocation":
        fit = ArcTable(args.mode, args.mode, args.order, args.input)
        certificate = ArcTable(args.sample, args.mode, args.order, args.input)
    else:
        certificate = ArcTable(args.sample, args.mode, args.order, args.input)
        fit = certificate
    ellipse = EllipseBound(args.mode, args.order, args.input)
    dct = chebyshev_matrix(args.sample)
    scales = [k_table(2 * pi * j * a0, args.order + 1) for j in range(1, args.mode + 1)]
    extraction = k_table(2 * pi, args.order + 1)
    records = {n: {"estimate": arb(0), "error": arb(0), "order": []} for n in args.input}
    print(json.dumps({"stage": "table_ready", "elapsed_seconds": time.monotonic() - start}), flush=True)
    for order in range(args.order + 1):
        bad_scale = [j for j in range(1, args.mode + 1)
                     if not scales[j - 1][order].is_finite() or scales[j - 1][order].contains(0)]
        if bad_scale:
            raise RuntimeError(f"Unusable K_{order} scale ball at modes {bad_scale}; no certificate was produced")
        matrix = arb_mat([[fit.basis(r, j, order) / scales[j - 1][order]
                           for j in range(1, args.mode + 1)] for r in range(fit.count)])
        sources = {n: fit.source(n, order) for n in args.input}
        rhs = arb_mat([[-sources[n][r] for n in args.input] for r in range(fit.count)])
        # The fit only proposes exact midpoint coefficients; the independent
        # boundary residual, not this solve, certifies the final result.
        if args.fit == "oversampled":
            transpose = matrix.transpose()
            system_ball = transpose * matrix
            rhs_ball = transpose * rhs
        else:
            system_ball, rhs_ball = matrix, rhs
        if args.midpoint_system:
            system = arb_mat([[system_ball[r, j].mid() for j in range(args.mode)] for r in range(args.mode)])
            solve_rhs = arb_mat([[rhs_ball[r, j].mid() for j in range(len(args.input))] for r in range(args.mode)])
        else:
            system, solve_rhs = system_ball, rhs_ball
        try:
            solution = system.solve(solve_rhs, algorithm="approx")
        except ZeroDivisionError:
            print(json.dumps({"stage": "candidate_solve_failure", "order": order,
                              "finite_system": all(system_ball[r, j].is_finite() for r in range(args.mode) for j in range(args.mode)),
                              "minimum_system_accuracy_bits": min(system_ball[r, j].rel_accuracy_bits() for r in range(args.mode) for j in range(args.mode)),
                              "minimum_diagonal_accuracy_bits": min(system_ball[j, j].rel_accuracy_bits() for j in range(args.mode)),
                              "finite_rhs": all(rhs_ball[r, j].is_finite() for r in range(args.mode) for j in range(len(args.input)))}), flush=True)
            raise
        for column, n in enumerate(args.input):
            coefficients = [(solution[j - 1, column] / scales[j - 1][order]).mid()
                            for j in range(1, args.mode + 1)]
            epsilon, sampled, interpolation = residual_bound(certificate.source(n, order), certificate, order,
                                                              coefficients, dct, ellipse, n)
            if order % 2:
                error = 2 * epsilon / (pi * extraction[order])
                method = "Dirichlet maximum principle"
            else:
                lower = alpha if order == 0 else arb(1)
                error = trace_constant * arc_length.sqrt() * epsilon / (lower * extraction[order])
                method = "Neumann energy and trace"
            weight = 1 if order == 0 else 2
            records[n]["estimate"] += weight * coefficients[0]
            records[n]["error"] += weight * error
            record = {"order": order, "parity": "odd" if order % 2 else "even", "coefficient": serialize(coefficients[0]),
                      "residual_bound": serialize(epsilon), "sampled_polynomial_bound": serialize(sampled),
                      "interpolation_bound": serialize(interpolation), "coefficient_error": serialize(error.upper()),
                      "method": method}
            records[n]["order"].append(record)
            print(json.dumps({"stage": "coefficient", "input": n, **record}), flush=True)
    result = {"method": "Niebur Bessel-order identity with Arb Chebyshev residual enclosure",
              "parameter": {"input": args.input, "mode": args.mode, "order": args.order,
                            "sample": args.sample, "digits": args.digits, "fit": args.fit,
                            "midpoint_system": args.midpoint_system}, "result": []}
    for n in args.input:
        tail = order_tail(n, args.order, pi)
        error = (records[n]["error"] + tail).upper()
        estimate = records[n]["estimate"]
        enclosure = estimate + arb(0, error)
        result["result"].append({"input": n, "estimate": serialize(estimate), "error": serialize(error),
                                 "bessel_order_tail": serialize(tail), "enclosure": serialize(enclosure),
                                 "lower": serialize(enclosure.lower()), "upper": serialize(enclosure.upper()),
                                 "order": records[n]["order"]})
    result["elapsed_seconds"] = time.monotonic() - start
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"stage": "result", "elapsed_seconds": result["elapsed_seconds"],
                      "result": [{k: v for k, v in item.items() if k != "order"} for item in result["result"]]}), flush=True)


if __name__ == "__main__":
    main()
