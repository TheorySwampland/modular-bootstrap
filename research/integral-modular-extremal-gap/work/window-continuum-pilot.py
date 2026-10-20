"""Exploratory true-Bessel dual; no rigorous quadrature or asymptotic certificate.

Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
uv run --with numpy --with mpmath python <this-file> --output <result.json>
"""

import argparse
import json
import math
import time
from pathlib import Path

import mpmath as mp
import numpy as np


def describe(x):
    return mp.nstr(x, 35)


class Window:
    def __init__(self, a, gamma, nu=32):
        self.a = mp.mpf(a)
        self.gamma = mp.mpf(gamma)
        self.B = self.a * self.gamma
        self.nu = nu
        self.Lam = 4 * mp.pi * self.B
        i0 = mp.besseli(nu, self.Lam)
        i1 = mp.besseli(nu + 1, self.Lam)
        i2 = i0 - 2 * (nu + 1) * i1 / self.Lam
        self.d0, self.d1 = i0 - i1, i1 - i2
        self.vk = self.value(mp.mpf("0.15") * self.a)

    def value(self, E):
        if not E:
            return mp.mpf(0)
        t = mp.sqrt(1 - E / self.B)
        z = self.Lam * t
        i0 = mp.besseli(self.nu, z)
        i1 = mp.besseli(self.nu + 1, z)
        i2 = i0 - 2 * (self.nu + 1) * i1 / z
        first = (t**self.nu * i0 - t**(-self.nu - 1) * i1) / self.d0
        second = (t**(self.nu + 1) * i1 - t**(-self.nu - 2) * i2) / self.d1
        return first - second

    def normalized(self, E):
        return self.value(E) / self.vk


def quadrature(lo, hi, order):
    """Split at spin edges, with E=left+u^2 on each segment."""
    cut = [mp.mpf(lo)]
    cut += [mp.mpf(n) for n in range(math.floor(float(lo)) + 1,
                                    math.ceil(float(hi)))
            if lo < n < hi]
    cut.append(mp.mpf(hi))
    nodes, weights = np.polynomial.legendre.leggauss(order)
    result = []
    for left, right in zip(cut, cut[1:]):
        width = mp.sqrt(right - left)
        for node, weight in zip(nodes, weights):
            u = width * (1 + mp.mpf(repr(float(node)))) / 2
            du = width * mp.mpf(repr(float(weight))) / 2
            result.append((left + u*u, 2*u*du))
    return result


def source_weight(a, E):
    result = mp.mpf(0)

    def D(u):
        if not u:
            return mp.mpf(0)
        x = 2 * mp.pi * mp.sqrt(a*u)
        y = 2 * mp.pi * mp.sqrt((a-2)*u)
        return 2 * mp.sinh((x+y)/2) * mp.sinh((x-y)/2)

    for J in range(math.floor(float(E)) + 1):
        multiplicity = 1 if J == 0 else 2
        result += multiplicity * 2 * D(E+J) * D(E-J) / mp.sqrt(E*E-J*J)
    return result


def box_weight(a, E):
    """Enlarged box exp(entropy), with every physical spin row."""
    return mp.fsum(
        (1 if J == 0 else 2)
        * mp.exp(2 * mp.pi * mp.sqrt(a) * (mp.sqrt(E+J)+mp.sqrt(E-J)))
        / mp.sqrt(E*E-J*J)
        for J in range(math.floor(float(E)) + 1)
    )


def solve_case(a_value, degree, gamma_lo, order, dps, grid):
    mp.mp.dps = dps
    a = mp.mpf(a_value)
    start = time.time()
    n = degree + 1
    gamma_lo = mp.mpf(gamma_lo)
    beta, kappa, s, z = map(mp.mpf, ("0.36", "0.15", "0.26", "0.27"))
    if grid == "chebyshev":
        gammas = [gamma_lo + (beta-gamma_lo)*(1-mp.cos(mp.pi*i/(n-1)))/2
                  for i in range(n)]
    else:
        gammas = [gamma_lo + (beta-gamma_lo)*i/(n-1) for i in range(n)]
    windows = [Window(a, gamma) for gamma in gammas]
    target_zero = [
        a * ((s+z)/2 + (z-s)*mp.cos(mp.pi*(2*i+1)/(2*degree))/2)
        for i in range(degree)
    ]
    matrix = mp.matrix(n, n)
    for j in range(n):
        matrix[0, j] = 1
        for i, E in enumerate(target_zero, 1):
            matrix[i, j] = windows[j].normalized(E)
    rhs = mp.matrix([1] + [0] * degree)
    coeff = mp.lu_solve(matrix, rhs)
    residual = max(abs(x) for x in matrix*coeff-rhs)
    source_constraint_residual = abs(mp.fsum(coeff)-1)
    coefficient_l1 = mp.fsum(abs(x) for x in coeff)
    cancellation_digits = max(mp.mpf(0), mp.log10(coefficient_l1))
    weighted_node_residual = max(
        abs(mp.fsum(coeff[j]*matrix[i+1, j] for j in range(n)))
        * mp.exp(4*mp.pi*mp.sqrt(a)*(mp.sqrt(E)-mp.sqrt(kappa*a)))
        for i, E in enumerate(target_zero)
    )
    tail_cost = mp.fsum(
        abs(coeff[i]) * mp.exp(-4*mp.pi*gammas[i]*a) / abs(windows[i].vk)
        for i in range(n)
    )

    def combination(E):
        return mp.fsum(coeff[i] * windows[i].normalized(E) for i in range(n))

    source = mp.fsum(weight * source_weight(a, E) * combination(E)
                     for E, weight in quadrature(0, kappa*a, order))
    box = mp.fsum(weight * box_weight(a, E) * abs(combination(E))
                  for E, weight in quadrature(s*a, z*a, max(2*order, 4*degree)))
    surplus = abs(source) - box
    return {
        "a": str(a_value),
        "degree": degree,
        "gamma_lo": str(gamma_lo),
        "gamma_grid": grid,
        "precision_digits": dps,
        "source_quadrature_order_per_segment": order,
        "target_quadrature_order_per_segment": max(2*order, 4*degree),
        "matrix_residual": describe(residual),
        "source_point_constraint_residual": describe(source_constraint_residual),
        "weighted_target_node_residual_relative_to_source_point":
            describe(weighted_node_residual),
        "source_point_cancellation_digits": describe(cancellation_digits),
        "nominal_digits_after_source_point_cancellation":
            describe(dps-cancellation_digits),
        "log_abs_source_over_a": describe(mp.log(abs(source))/a),
        "log_box_over_a": describe(mp.log(box)/a),
        "log_tail_cost_over_a": describe(mp.log(tail_cost)/a),
        "log_source_over_tail_over_a": describe(mp.log(abs(source)/tail_cost)/a),
        "log_box_over_source_over_a": describe(mp.log(box/abs(source))/a),
        "positive_surplus": bool(surplus > 0),
        "log_positive_surplus_over_tail_over_a":
            describe(mp.log(surplus/tail_cost)/a) if surplus > 0 else None,
        "max_log_abs_coefficient_over_a":
            describe(mp.log(max(abs(x) for x in coeff))/a),
        "source_sign": int(mp.sign(source)),
        "elapsed_seconds": round(time.time()-start, 3),
        "gamma": [mp.nstr(x, dps) for x in gammas],
        "normalized_coefficient": [mp.nstr(x, dps) for x in coeff],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", default="40,80")
    parser.add_argument("--ratio", default="0.08,0.12,0.16")
    parser.add_argument("--gamma-lo", default="0.3")
    parser.add_argument("--order", type=int, default=20)
    parser.add_argument("--dps", type=int, default=100)
    parser.add_argument("--grid", choices=["linear", "chebyshev"], default="linear")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    payload = {
        "scope": "Exploratory true fixed-order Bessel interpolation with target zeros; "
                 "leading all-spin MWK source and enlarged entropy-only full-spin box. "
                 "Floating Gauss nodes and finite quadrature: no rigorous certificate. "
                 "The weighted coefficient cost is included; actual q/source corrections "
                 "are not evaluated numerically.",
        "case": [],
    }
    for a in args.a.split(","):
        for ratio in args.ratio.split(","):
            degree = max(1, round(float(a)*float(ratio)))
            case = solve_case(a, degree, args.gamma_lo, args.order, args.dps, args.grid)
            payload["case"].append(case)
            args.output.write_text(json.dumps(payload, indent=2) + "\n")
            brief = {k: v for k, v in case.items()
                     if k not in ("gamma", "normalized_coefficient")}
            print(json.dumps(brief), flush=True)


if __name__ == "__main__":
    main()
