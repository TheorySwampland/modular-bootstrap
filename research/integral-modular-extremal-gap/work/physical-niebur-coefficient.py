#!/usr/bin/env -S uv run --with python-flint
"""Certify all-even Niebur coefficients for the physical and polar kernels.

The old bare-arithmetic producer is not modified or used.  Every order here
uses the even Neumann problem, including odd Bessel orders.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from flint import arb, arb_mat, ctx


def abs_upper(value: arb) -> arb:
    return value.abs_upper()


def stable_k_pair(z: arb) -> tuple[arb, arb]:
    """Enclose K_0,K_1 on a positive real ball by exact endpoint evaluations.

    Point values use DLMF 10.39.6 and the positive-real U representation.
    The builtin K evaluator can lose accuracy even on exact input endpoints.
    """
    if not z > 0:
        raise ValueError("K enclosure requires a strictly positive argument")
    base = ctx.prec
    extra = 32
    for _ in range(3):
        with ctx.extraprec(extra):
            left, right = z.lower(), z.upper()
            endpoint_values = []
            for point in (left, right):
                twice = 2 * point
                factor = arb.pi().sqrt() * (-point).exp()
                endpoint_values.append((factor * twice.hypgeom_u(arb(1) / 2, 1),
                                        factor * twice * twice.hypgeom_u(arb(3) / 2, 3)))
            values = tuple(endpoint_values[0][order].union(endpoint_values[1][order]) for order in (0, 1))
        # Round back to the outer precision, retaining the enclosure.
        values = tuple(value + arb(0) for value in values)
        if all(value.is_finite() and value > 0 and value.rel_accuracy_bits() >= base - 32 for value in values):
            return values
        extra *= 2
    raise ArithmeticError(f"Stable K enclosure did not reach the requested accuracy at {z}")


def k_table(z: arb, maximum: int) -> list[arb]:
    values = list(stable_k_pair(z))
    for order in range(1, maximum):
        values.append(values[-2] + 2 * order / z * values[-1])
    return values


def i_table(z: arb, maximum: int) -> list[arb]:
    values = [z.bessel_i(0), z.bessel_i(1)]
    for order in range(1, maximum):
        values.append(values[-2] - 2 * order / z * values[-1])
    return values


def adjacent_derivative(values: list[arb], order: int) -> arb:
    return values[1] if order == 0 else (values[order - 1] + values[order + 1]) / 2


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def scalar_coefficient(n: int, order: int, pi: arb) -> arb:
    if order == 0:
        return arb(2 * len(divisors(n)))
    s = arb(order) + arb(1) / 2
    sigma = sum((arb(d) ** (-2 * order) for d in divisors(n)), arb(0))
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
        self.k = []
        table_start = time.monotonic()
        for row, y in enumerate(self.y):
            self.k.append([k_table(2 * self.pi * j * y, maximum_order + 1) for j in range(1, modes + 1)])
            if (row + 1) % 24 == 0:
                print(json.dumps({"stage": "K_table", "completed_row": row + 1, "total_row": count,
                                  "elapsed_seconds": time.monotonic() - table_start}), flush=True)
        self.i = {n: [i_table(2 * self.pi * n * y, maximum_order + 1) for y in self.y] for n in inputs}

    def source(self, n: int, order: int) -> list[arb]:
        scalar = scalar_coefficient(n, order, self.pi)
        result = []
        for r in range(self.count):
            x, y, root = self.x[r], self.y[r], self.root_y[r]
            it = self.i[n][r]
            angle = 2 * self.pi * n * x
            direct = root * ((it[order] / 2 + 2 * self.pi * n * y * adjacent_derivative(it, order)) * angle.cos()
                             - 2 * self.pi * n * x * it[order] * angle.sin())
            result.append(direct + (arb(1) / 2 - order) * scalar * y ** (arb(1) / 2 - order))
        return result

    def basis(self, row: int, j: int, order: int) -> arb:
        root, y, x = self.root_y[row], self.y[row], self.x[row]
        kt = self.k[row][j - 1]
        return 2 * root * ((kt[order] / 2 - 2 * self.pi * j * y * adjacent_derivative(kt, order)) * self.cos[row][j - 1]
                           - 2 * self.pi * j * x * kt[order] * self.sin[row][j - 1])


class EllipseBound:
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
        it = self.i[n]
        total = self.root_max * ((arb(1) / 2 + 2 * self.pi * n * self.x_abs) * abs_upper(it[order])
                                + 2 * self.pi * n * self.y_max * abs_upper(adjacent_derivative(it, order))) * self.exp[n - 1]
        scalar = scalar_coefficient(n, order, self.pi)
        scalar_power = self.root_max if order == 0 else self.y_min ** (arb(1) / 2 - order)
        total += abs(arb(1) / 2 - order) * abs_upper(scalar) * scalar_power
        for j, coefficient in enumerate(coefficients, 1):
            kt = self.k[j - 1]
            one = (arb(1) / 2 + 2 * self.pi * j * self.x_abs) * kt[order]
            one += 2 * self.pi * j * self.y_max * adjacent_derivative(kt, order)
            total += 2 * self.root_max * abs_upper(coefficient) * abs_upper(one) * self.exp[j - 1]
        return total.upper()


def chebyshev_matrix(count: int) -> arb_mat:
    pi = arb.pi()
    return arb_mat([[arb(1) / count if degree == 0 else 2 * (degree * (2 * r + 1) * pi / (2 * count)).cos() / count
                     for r in range(count)] for degree in range(count)])


def residual_bound(source: list[arb], table: ArcTable, order: int, coefficients: list[arb],
                   dct: arb_mat, ellipse: EllipseBound, n: int) -> tuple[arb, arb, arb]:
    values = [[source[r] + sum((coefficient * table.basis(r, j, order)
                                for j, coefficient in enumerate(coefficients, 1)), arb(0))]
              for r in range(table.count)]
    cheb = dct * arb_mat(values)
    polynomial = sum((abs_upper(cheb[j, 0]) for j in range(table.count)), arb(0)).upper()
    remainder = (4 * ellipse.bound(n, order, coefficients) * arb(2) ** (-(table.count - 1))).upper()
    bound = (polynomial + remainder).upper()
    if not bound.is_finite():
        raise ArithmeticError("Nonfinite boundary residual enclosure")
    return bound, polynomial, remainder


def serialize(value: arb, digits: int = 110) -> str:
    return value.str(digits)


def serialize_coefficient(center: arb, error: arb) -> tuple[dict, arb]:
    center_text = center.str(110, radius=False)
    parsed_center = arb(center_text)
    enlarged = (error + abs_upper(center - parsed_center)).upper()
    enclosure_text = serialize(parsed_center + arb(0, enlarged))
    parsed_enclosure = arb(enclosure_text)
    # Include output serialization in the error used for KN-9 propagation.
    final_error = abs_upper(parsed_enclosure - parsed_center)
    return {"coefficient_center": center_text, "certified_error": serialize(final_error),
            "coefficient_enclosure": enclosure_text}, final_error


def write_json(path: Path, data: dict) -> None:
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n")
    temporary.replace(path)


def stability_probe() -> list[dict]:
    pi, a0 = arb.pi(), arb(3).sqrt() / 2
    output = []
    for j in range(25, 37):
        z = 2 * pi * j * a0
        raw = z.bessel_k(0)
        stable = stable_k_pair(z)[0]
        output.append({"mode": j, "raw_accuracy_bits": raw.rel_accuracy_bits(), "raw_contains_zero": raw.contains(0),
                       "stable_accuracy_bits": stable.rel_accuracy_bits(), "stable_positive": bool(stable > 0)})
    return output


def chebyshev_max(order: int, band: arb, spin: int) -> arb:
    ratio = 2 * band / spin
    if not ratio >= 1:
        raise ValueError("Spin does not occur in the shaped band")
    return (ratio**order + ratio ** (-order)) / 2


def kernel_error(j: int, input_spin: int, output_band: arb, input_band: arb,
                 errors: dict[tuple[int, int], arb], maximum_order: int, pi: arb) -> dict:
    common = [d for d in divisors(j) if input_spin % d == 0]
    coefficient_error = 2 * sum((errors[(j * input_spin // (d * d), 0)] for d in common), arb(0))
    for order in range(1, maximum_order + 1):
        factor = 4 * chebyshev_max(order, output_band, j) * chebyshev_max(order, input_band, input_spin)
        coefficient_error += factor * sum((errors[(j * input_spin // (d * d), order)] for d in common), arb(0))
    nu = 2 * maximum_order + 2
    tail = arb(0)
    for d in common:
        z = 8 * pi * (output_band * input_band).sqrt() / d
        ratio = z * z / (4 * (nu + 1) * (nu + 2))
        if not ratio < 1:
            raise ValueError("Bessel-order tail ratio is not below one")
        tail += 8 * arb(nu).zeta() * z.bessel_i(nu) / (1 - ratio)
    return {"output_spin": j, "input_spin": input_spin,
            "output_band": serialize(output_band), "input_band_or_polar_parameter": serialize(input_band),
            "coefficient_error_bound": serialize(coefficient_error.upper()),
            "order_tail_bound": serialize(tail.upper()), "total_error_bound": serialize((coefficient_error + tail).upper())}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=int, nargs="+", default=[1, 2, 4])
    parser.add_argument("--mode", type=int, default=64)
    parser.add_argument("--order", type=int, default=50)
    parser.add_argument("--sample", type=int, default=192)
    parser.add_argument("--digits", type=int, default=140)
    parser.add_argument("--probe-only", action="store_true")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    ctx.dps = args.digits
    ctx.threads = 1
    start = time.monotonic()
    probe = stability_probe()
    if args.probe_only:
        print(json.dumps({"digits": args.digits, "stability_probe": probe}, indent=2))
        return
    if args.sample <= args.mode:
        parser.error("Certification samples must exceed trial modes")
    pi = arb.pi()
    a0 = arb(3).sqrt() / 2
    alpha = (2 * arb(3).sqrt() - 1) / 3
    trace_constant = (8 / arb(3).sqrt()).sqrt()
    arc_length = pi / 3
    result = {"status": "running", "method": "all-even Niebur Neumann reconstruction",
              "normalization": "H=2sqrt(y) sum_j a_k_plus(j,n) K_k(2pi*j*y) cos(2pi*j*x); stored harmonic j=1",
              "parameter": {"input": args.input, "mode": args.mode, "order": args.order, "sample": args.sample,
                            "digits": args.digits, "fit": "oversampled exact-midpoint normal system", "threads": 1},
              "physical_parameter": {"a": "17/5", "B": "51/100", "C": "153/125", "polar_input_energy": "-12/5"},
              "stability_probe": probe, "coefficient": []}
    write_json(args.output, result)
    print(json.dumps({"stage": "table", **result["parameter"]}), flush=True)
    table = ArcTable(args.sample, args.mode, args.order, args.input)
    ellipse = EllipseBound(args.mode, args.order, args.input)
    dct = chebyshev_matrix(args.sample)
    scales = [[value.mid() for value in k_table(2 * pi * j * a0, args.order + 1)] for j in range(1, args.mode + 1)]
    extraction = k_table(2 * pi, args.order + 1)
    errors = {}
    print(json.dumps({"stage": "table_ready", "elapsed_seconds": time.monotonic() - start}), flush=True)
    for order in range(args.order + 1):
        matrix = arb_mat([[table.basis(r, j, order) / scales[j - 1][order]
                           for j in range(1, args.mode + 1)] for r in range(table.count)])
        sources = {n: table.source(n, order) for n in args.input}
        rhs = arb_mat([[-sources[n][r] for n in args.input] for r in range(table.count)])
        transpose = matrix.transpose()
        gram_ball, rhs_ball = transpose * matrix, transpose * rhs
        gram = arb_mat([[gram_ball[r, j].mid() for j in range(args.mode)] for r in range(args.mode)])
        center_rhs = arb_mat([[rhs_ball[r, j].mid() for j in range(len(args.input))] for r in range(args.mode)])
        solution = gram.solve(center_rhs, algorithm="approx")
        for column, n in enumerate(args.input):
            coefficients = [(solution[j - 1, column] / scales[j - 1][order]).mid() for j in range(1, args.mode + 1)]
            epsilon, sampled, interpolation = residual_bound(sources[n], table, order, coefficients, dct, ellipse, n)
            coercivity = alpha if order == 0 else arb(1)
            error = (trace_constant * arc_length.sqrt() * epsilon / (coercivity * extraction[order])).upper()
            serialized, final_error = serialize_coefficient(coefficients[0], error)
            errors[(n, order)] = final_error
            record = {"input_index": n, "bessel_order": order, "parity": "even", "output_harmonic": 1,
                      **serialized, "residual_sup_bound": serialize(epsilon),
                      "sampled_polynomial_bound": serialize(sampled), "interpolation_bound": serialize(interpolation),
                      "certificate": "Neumann energy, arc trace, Fourier extraction at y=1"}
            result["coefficient"].append(record)
            print(json.dumps({"stage": "coefficient", "input": n, "order": order,
                              "center": coefficients[0].str(20, radius=False), "error": final_error.str(8)}), flush=True)
        result["completed_order"] = order
        result["elapsed_seconds"] = time.monotonic() - start
        write_json(args.output, result)
    if {1, 2, 4}.issubset(args.input):
        band_b, band_c = arb("51/100"), arb("153/125")
        polar_band = (12 + arb(119).sqrt()) / 10
        result["kernel_error"] = {
            "physical_outer": [kernel_error(j, J, band_c, band_c, errors, args.order, pi) for j in (1, 2) for J in (1, 2)],
            "physical_inner": [kernel_error(j, 1, band_c, band_b, errors, args.order, pi) for j in (1, 2)],
            "polar_source_outer": [kernel_error(j, 1, band_c, polar_band, errors, args.order, pi) for j in (1, 2)],
            "polar_source_inner": [kernel_error(1, 1, band_b, polar_band, errors, args.order, pi)],
        }
    result["status"] = "certified"
    result["elapsed_seconds"] = time.monotonic() - start
    write_json(args.output, result)
    print(json.dumps({"stage": "complete", "elapsed_seconds": result["elapsed_seconds"],
                      "coefficient_count": len(result["coefficient"]), "kernel_error": result.get("kernel_error")}), flush=True)


if __name__ == "__main__":
    main()
