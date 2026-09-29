#!/usr/bin/env python3
"""Exact full-domain certificate for the round-20 mixed real inequality.

Uses only Python integer/rational arithmetic; no floating-point sign decisions.
Run: uv run --no-project work/upper-bound-audit/real/certify_mixed_real.py
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from math import comb, lcm
from pathlib import Path
import time


SHAPE = [(21000, 6000, 11692), (21000, 16000, 231413),
         (23000, 2500, 121173), (23000, 6000, 46115),
         (23000, 10000, 197463), (25000, 2500, 57864)]
DEGREE = 72
WEIGHT = [row[2] for row in SHAPE]


def add(a, b):
    out = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return out


def scale(a, c):
    return [c * x for x in a]


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def power(a, n):
    out = [1]
    for _ in range(n):
        out = mul(out, a)
    return out


def compose(a, b):
    out = [0]
    for x in reversed(a):
        out = add(mul(out, b), [x])
    while len(out) > 1 and not out[-1]:
        out.pop()
    return out


def derivative(a):
    return [i * x for i, x in enumerate(a)][1:]


def power_polynomial():
    """Return D(z), followed by the six weighted directions w_l T_l(z)."""
    h_s = []
    for j, b, _ in SHAPE:
        h = add(scale(power([1, -1], 6), 65536),
                scale(mul(power([1, -1], 3), [0, 0, 1]), -512 * j))
        h = add(h, [0, 0, 0, 0, j * j + b * b])
        h_s.append(h)
    s_z = [0, 1, -1]
    h_z = [compose(h, s_z) for h in h_s]
    d = [1]
    for h in h_z:
        d = mul(d, h)
    assert len(d) == DEGREE + 1
    out = [d]
    for ell, weight in enumerate(WEIGHT):
        other = [1]
        for k, h in enumerate(h_z):
            if k != ell:
                other = mul(other, h)
        term = mul([1, -3, 2], mul(compose(derivative(h_s[ell]), s_z), other))
        term = add(scale(d, -72), scale(term, -12))
        out.append(scale(term, weight))
    return out


def to_integer_bernstein(a):
    """L times degree-72 Bernstein coefficients on [0,1], exact."""
    denominator = lcm(*(comb(DEGREE, k) for k in range(DEGREE + 1)))
    return [sum(a[k] * comb(i, k) * (denominator // comb(DEGREE, k))
                for k in range(min(i + 1, len(a))))
            for i in range(DEGREE + 1)]


def split_one(a):
    """Dyadic de Casteljau split, scaled by 2**DEGREE on each child."""
    row = list(a)
    left = [row[0] << DEGREE]
    right = [row[-1] << DEGREE]
    for level in range(1, DEGREE + 1):
        row = [row[i] + row[i + 1] for i in range(len(row) - 1)]
        left.append(row[0] << (DEGREE - level))
        right.append(row[-1] << (DEGREE - level))
    return left, right[::-1]


def assess(data):
    lower = []
    for i, di in enumerate(data[0]):
        direction = [a[i] for a in data[1:]]
        center = 685900000000 * di + 1000 * sum(direction)
        lower.append(center - sum(abs(x) for x in direction))
    minimum = min(lower)
    if minimum <= 0:
        return None
    # D>0 analytically. The Bernstein convex-hull upper bound is positive.
    upper_d = max(data[0])
    assert upper_d > 0
    return Fraction(minimum, 10**12 * upper_d)


def fraction_text(x):
    return f"{x.numerator}/{x.denominator}"


def floor_decimal(x, digits=24):
    n = x.numerator * 10**digits // x.denominator
    sign = "-" if n < 0 else ""
    n = abs(n)
    return f"{sign}{n // 10**digits}.{n % 10**digits:0{digits}d}"


def verify_cover(leaf):
    intervals = sorted((Fraction(k, 2**depth), Fraction(k + 1, 2**depth))
                       for k, depth, _ in leaf)
    assert intervals[0][0] == 0 and intervals[-1][1] == 1
    assert all(intervals[i][1] == intervals[i + 1][0]
               for i in range(len(intervals) - 1))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--max-depth", type=int, default=24)
    args = parser.parse_args()
    started = time.monotonic()
    initial = [to_integer_bernstein(a) for a in power_polynomial()]
    stack = [(0, 0, initial)]
    leaf = []
    visited = 0
    while stack:
        k, depth, data = stack.pop()
        visited += 1
        margin = assess(data)
        if margin is not None:
            leaf.append((k, depth, margin))
            continue
        assert depth < args.max_depth, f"Uncertified cell {k}/2^{depth}"
        split = [split_one(a) for a in data]
        stack.append((2 * k + 1, depth + 1, [a[1] for a in split]))
        stack.append((2 * k, depth + 1, [a[0] for a in split]))
    verify_cover(leaf)
    minimum = min(margin for _, _, margin in leaf)
    assert minimum > 0
    # Exact scaling, with P_u>3141/10000 and 1<=L<=107/100.
    scaled_lower = 1 + Fraction(107, 100) * (Fraction(3141, 10000) - 1)
    assert scaled_lower == Fraction(266087, 1000000) > Fraction(1, 4)
    payload = {
        "status": "PASS",
        "method": "exact integer Bernstein subdivision with independent affine coefficient box",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "shape": SHAPE,
        "strength_box": "u_l in [(999/1000)*w_l/10^9, (1001/1000)*w_l/10^9] independently",
        "domain": "all real z in [0,1]",
        "threshold": "3141/10000",
        "degree": DEGREE,
        "visited_cell_count": visited,
        "leaf_count": len(leaf),
        "maximum_depth": max(depth for _, depth, _ in leaf),
        "positive_uniform_margin_above_threshold": fraction_text(minimum),
        "margin_decimal_floor": floor_decimal(minimum),
        "scaled_threshold": fraction_text(scaled_lower),
        "scaled_threshold_minus_quarter": fraction_text(scaled_lower - Fraction(1, 4)),
        "elapsed_seconds_informational": time.monotonic() - started,
        "leaf": [{"left_numerator": k, "dyadic_depth": depth,
                  "positive_margin_lower_bound": fraction_text(margin)}
                 for k, depth, margin in leaf],
    }
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    summary = {k: v for k, v in payload.items() if k != "leaf"}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
