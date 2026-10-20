"""Certify a positive-integral bound for the actual coupled Padé limit.

Run with:
    uv run --with python-flint python work/pade-coupled-bound.py

The outer u quadrature is a lower Darboux sum of an increasing function.
The theta midpoint remainders use the analytic second-derivative bounds
1 for G(cos(theta)) and 3 for G((p*cos(theta)+1)/(p+cos(theta))).
"""

import json

from flint import arb, ctx


ctx.prec = 96
U_COUNT = 256
THETA_COUNT = 512


def rat(numerator, denominator=1):
    return arb(numerator) / denominator


pi = arb.pi()
p0 = rat(21, 5)
root = (2 * p0).sqrt()


def green(x):
    other = (p0 - x).sqrt()
    return ((root + other) / (root - other)).log()


cosines = [
    (pi * rat(2 * j + 1, 2 * THETA_COUNT)).cos()
    for j in range(THETA_COUNT)
]
arc_midpoint = sum((green(c) for c in cosines), arb(0)) / THETA_COUNT
arc_error = pi * pi / (24 * THETA_COUNT * THETA_COUNT)
poisson_error = pi * pi / (8 * THETA_COUNT * THETA_COUNT)

lower_sum_midpoint = arb(0)
for j in range(U_COUNT):
    u = pi * rat(j, 2 * U_COUNT)
    p = p0 + (p0 - 1) * u.tan() ** 2
    harmonic_midpoint = sum(
        (green((p * c + 1) / (p + c)) for c in cosines), arb(0)
    ) / THETA_COUNT
    lower_sum_midpoint += harmonic_midpoint
lower_sum_midpoint /= U_COUNT

gain_lower = (
    rat(3, 4) * (arc_midpoint - arc_error)
    + rat(1, 4) * (lower_sum_midpoint - poisson_error)
)
gain_upper = arc_midpoint + arc_error
beta = rat(9, 25)
kappa = rat(3, 20)
raw_rate = 4 * pi * (kappa.sqrt() + (beta * (beta - kappa)).sqrt())
rate_upper = raw_rate - rat(227, 500) * gain_lower
rate_lower = raw_rate - rat(227, 500) * gain_upper
cap = 4 * pi * beta.sqrt()

assert gain_lower > rat(1767539, 1000000)
assert rate_upper < rat(7519653, 1000000)
assert rate_lower > rat(751716, 100000)
assert cap - rate_upper > rat(2016, 100000)

print(
    json.dumps(
        {
            "precision_bits": ctx.prec,
            "u_lower_darboux_count": U_COUNT,
            "theta_midpoint_count": THETA_COUNT,
            "gain_lower": str(gain_lower),
            "gain_upper": str(gain_upper),
            "source_rate_upper": str(rate_upper),
            "source_rate_lower": str(rate_lower),
            "cap": str(cap),
            "certified_source_rate_interval": ["7.51716", "7.519653"],
            "certified_margin_lower": "0.02016",
        },
        indent=2,
    )
)
