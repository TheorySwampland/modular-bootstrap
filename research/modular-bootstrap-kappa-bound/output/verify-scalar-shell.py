#!/usr/bin/env python3
"""Exact auxiliary checks for the scalar-output energy obstruction.

This checks the differential-operator algebra and benchmark inequalities.
Modular closure, tail bounds and the source saddle require the analytic proof.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt
import json
from pathlib import Path


def add(*terms):
    out = {}
    for scale, operator in terms:
        for key, value in operator.items():
            out[key] = out.get(key, F(0))+scale*value
    return {key: value for key, value in out.items() if value}


def compose(left, right):
    # Keys represent E**e * J**j * d_E**r, with derivatives on the right.
    out = {}
    for (e, j, r), a in left.items():
        for (f, k, s), b in right.items():
            for h in range(min(r, f)+1):
                key = e+f-h, j+k, r+s-h
                falling = factorial(f)//factorial(f-h)
                coefficient = a*b*comb(r, h)*falling
                out[key] = out.get(key, F(0))+coefficient
    return {key: value for key, value in out.items() if value}


def square_root_interval(x):
    scale = 10**40
    floor = isqrt(x.numerator*scale**2//x.denominator)
    return F(floor, scale), F(floor+1, scale)


def main():
    B = {(1, 0, 1): F(1), (0, 0, 0): F(1, 2)}
    D = {(0, 0, 0): F(1, 4), (1, 0, 1): F(-1),
         (2, 0, 2): F(-1), (0, 2, 2): F(1)}
    B2 = compose(B, B)
    B4 = compose(B2, B2)
    result = add((1, compose(D, D)), (2, compose(D, B2)), (1, B4), (-1, B2))
    expected = {(0, 4, 4): F(1), (1, 2, 3): F(6), (0, 2, 2): F(9)}
    assert result == expected, result
    assert all(j >= 2 for e, j, r in result)
    kappa, gamma = F(1, 10), F(1, 4)
    assert kappa < gamma/(1+gamma)
    first = square_root_interval(kappa)
    second = square_root_interval(gamma*(gamma-kappa))
    lower, upper = first[0]+second[0], first[1]+second[1]
    assert lower > F(1, 2)
    # pi > 3 gives a coarse exact strict separation of the root-energy rates.
    assert 12*(lower-F(1, 2)) > F(1, 10)
    record = {
        "scope": "Exact Weyl-algebra identity and finite benchmark inequalities; analytic closure, source asymptotic and tail energy are separate premises",
        "checks_passed": 5,
        "operator": [{"E_power": e, "J_power": j, "derivative_order": r,
                      "coefficient": str(value)}
                     for (e, j, r), value in sorted(result.items())],
        "kappa": str(kappa), "gamma": str(gamma),
        "endpoint_regime_ceiling": str(gamma/(1+gamma)),
        "M_interval": [str(lower), str(upper)],
        "root_energy_rate_gap_lower_using_pi_gt_3": str(12*(lower-F(1, 2)))
    }
    path = Path(__file__).with_name("scalar-shell-certificate.json")
    path.write_text(json.dumps(record, indent=2)+"\n")
    print("5 exact checks passed; wrote", path.name)


if __name__ == "__main__":
    main()
