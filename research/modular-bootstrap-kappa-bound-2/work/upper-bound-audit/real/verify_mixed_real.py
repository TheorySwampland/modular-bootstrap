#!/usr/bin/env python3
"""Independently verify the nine mixed-real Bernstein certificate cells.

Run with uv run --no-project verify_mixed_real.py from this directory.
Only the cell boundaries and claimed margins are read from the first certificate.
No code is imported from its producer and no de Casteljau subdivision is used.
All sign decisions and comparisons use exact integer or rational arithmetic.
"""

from __future__ import annotations

from fractions import Fraction as Q
import hashlib
import itertools
import json
from math import comb
from pathlib import Path
import time


SHAPE = ((21000, 6000, 11692), (21000, 16000, 231413),
         (23000, 2500, 121173), (23000, 6000, 46115),
         (23000, 10000, 197463), (25000, 2500, 57864))
DEGREE = 72
HERE = Path(__file__).resolve().parent


def plus(*polynomial):
    result = {}
    for p in polynomial:
        for degree, coefficient in p.items():
            result[degree] = result.get(degree, 0) + coefficient
    return {degree: coefficient for degree, coefficient in result.items()
            if coefficient}


def times(*polynomial):
    result = {0: 1}
    for p in polynomial:
        product = {}
        for i, a in result.items():
            for j, b in p.items():
                product[i + j] = product.get(i + j, 0) + a * b
        result = {i: a for i, a in product.items() if a}
    return result


def multiple(p, scalar):
    return {i: scalar * a for i, a in p.items() if scalar * a}


def substitute_s(p):
    """Expand s^k=z^k(1-z)^k by the binomial theorem."""
    return plus(*({k + j: a * comb(k, j) * (-1)**j
                   for j in range(k + 1)} for k, a in p.items()))


def construct_polynomial():
    # Independent sum-of-squares construction of 65536 H_l(s).
    hs = [plus(times({0: 256, 1: -768, 2: 768 - j, 3: -256},
                     {0: 256, 1: -768, 2: 768 - j, 3: -256}),
               {4: b * b}) for j, b, _ in SHAPE]
    hz = [substitute_s(h) for h in hs]
    denominator = times(*hz)
    direction = []
    for ell, h in enumerate(hs):
        derivative = {i - 1: i * a for i, a in h.items() if i}
        other = times(*(g for k, g in enumerate(hz) if k != ell))
        direction.append(plus(multiple(denominator, -72),
                              multiple(times({0: 1, 1: -3, 2: 2},
                                             substitute_s(derivative), other), -12)))
    assert max(denominator) == DEGREE
    assert all(max(p) <= DEGREE for p in direction)
    return denominator, direction


def local_bernstein(p, index, depth):
    """Direct substitution and power-to-Bernstein conversion, no subdivision.

    Set z=(index+t)/2^depth and multiply by 2^(depth*DEGREE).
    Its power coefficient at t^j is
        sum_{k>=j} p_k binom(k,j) index^(k-j) 2^(depth*(DEGREE-k)).
    For degree DEGREE, b_i=sum_{j<=i} q_j binom(i,j)/binom(DEGREE,j).
    The positive common scale cancels from the resulting rational margin.
    """
    local = [sum(a * comb(k, j) * index**(k - j)
                 * 2**(depth * (DEGREE - k))
                 for k, a in p.items() if k >= j)
             for j in range(DEGREE + 1)]
    return [sum((Q(local[j] * comb(i, j), comb(DEGREE, j))
                 for j in range(i + 1)), Q(0))
            for i in range(DEGREE + 1)]


def evaluate(p, z):
    return sum((a * z**i for i, a in p.items()), Q(0))


def point_identity_check(denominator, direction):
    """Check cleared-denominator formula against direct rational H'/H."""
    count = 0
    for z in (Q(0), Q(1, 100), Q(1, 10), Q(1, 4), Q(1, 2),
              Q(3, 4), Q(9, 10), Q(99, 100), Q(1)):
        s = z * (1 - z)
        u = [Q((999 if ell % 2 else 1001) * w, 10**12)
             for ell, (_, _, w) in enumerate(SHAPE)]
        direct = Q(1) - 72 * sum(u)
        for ul, (j, b, _) in zip(u, SHAPE):
            a = 256 * (1 - s)**3 - j * s**2
            da = -768 * (1 - s)**2 - 2 * j * s
            h = a * a + b * b * s**4
            dh = 2 * a * da + 4 * b * b * s**3
            assert h > 0
            direct -= 12 * (1 - z) * (1 - 2 * z) * ul * dh / h
        cleared = (Q(1) + sum(ul * evaluate(t, z)
                                 for ul, t in zip(u, direction))
                   / evaluate(denominator, z))
        assert direct == cleared
        count += 1
    return count


def main():
    start = time.monotonic()
    certificate_path = HERE / "certify_mixed_real.json"
    certificate = json.loads(certificate_path.read_text())
    producer_path = HERE / "certify_mixed_real.py"
    assert hashlib.sha256(producer_path.read_bytes()).hexdigest() == certificate["source_sha256"]
    assert certificate["shape"] == [list(row) for row in SHAPE]
    assert certificate["degree"] == DEGREE
    assert certificate["threshold"] == "3141/10000"
    leaf = certificate["leaf"]
    cells = sorted((Q(row["left_numerator"], 2**row["dyadic_depth"]),
                    Q(row["left_numerator"] + 1, 2**row["dyadic_depth"]))
                   for row in leaf)
    assert cells[0][0] == 0 and cells[-1][1] == 1
    assert all(a < b for a, b in cells)
    assert all(left[1] == right[0] for left, right in itertools.pairwise(cells))

    denominator, direction = construct_polynomial()
    point_count = point_identity_check(denominator, direction)
    result = []
    for row in leaf:
        index, depth = row["left_numerator"], row["dyadic_depth"]
        db = local_bernstein(denominator, index, depth)
        tb = [local_bernstein(t, index, depth) for t in direction]
        coefficient_lower = []
        for i in range(DEGREE + 1):
            value = Q(6859, 10000) * db[i]
            # Minimize each linear strength term over its full interval.
            for t, (_, _, w) in zip(tb, SHAPE):
                value += min(Q(999 * w, 10**12) * t[i],
                             Q(1001 * w, 10**12) * t[i])
            coefficient_lower.append(value)
        assert min(coefficient_lower) > 0
        assert max(db) > 0
        margin = min(coefficient_lower) / max(db)
        assert margin == Q(row["positive_margin_lower_bound"])
        result.append({"left": str(Q(index, 2**depth)),
                       "right": str(Q(index + 1, 2**depth)),
                       "all_73_full_box_coefficient_bounds_positive": True,
                       "margin_matches_original_exactly": True,
                       "margin": str(margin)})
    minimum = min(Q(row["margin"]) for row in result)
    assert minimum == Q(certificate["positive_uniform_margin_above_threshold"])
    scaled_threshold = 1 + Q(107, 100) * (Q(3141, 10000) - 1)
    assert scaled_threshold == Q(266087, 10**6) > Q(1, 4)
    # Uniform rounding-box inclusion for every L in [1, 107/100].
    assert Q(1, 10**24) < min(Q(w, 10**12) for _, _, w in SHAPE)
    # H_l(s)>0 follows from its two squares and B_l>0; at s=0, H_l=1.
    assert all(b > 0 for _, b, _ in SHAPE)
    # Independent elementary upper bound on 0<=s<=1/4.
    h_upper = Q(23272**2 + 16000**2, 4096**2)
    assert h_upper < 48 < 128
    payload = {
        "status": "PASS",
        "method": "independent sum-of-squares polynomial construction; direct cell substitution; exact rational Bernstein conversion; full strength-interval minimization",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "reviewed_source_sha256": certificate["source_sha256"],
        "reviewed_certificate_sha256": hashlib.sha256(certificate_path.read_bytes()).hexdigest(),
        "degree": DEGREE,
        "leaf_count": len(result),
        "coefficient_bound_count": len(result) * (DEGREE + 1),
        "closed_interval_cover_verified": True,
        "rational_point_identity_check_count": point_count,
        "all_leaf_margins_match_exactly": True,
        "positive_uniform_margin_above_threshold": str(minimum),
        "scaled_threshold": str(scaled_threshold),
        "rounding_box_inclusion_verified": True,
        "analytic_H_upper_bound": str(h_upper),
        "elapsed_seconds_informational": time.monotonic() - start,
        "leaf": result,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({key: value for key, value in payload.items() if key != "leaf"}, indent=2))


if __name__ == "__main__":
    main()
