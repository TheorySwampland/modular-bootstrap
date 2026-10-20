"""Certify the new Bernstein--Szego target-zero source rate.

Run with:
    uv run --with python-flint python work/pade-szego-bound.py

The analytic note proves |f''(theta)| <= 4 for the averaged integrand.
The only numerical integration below is a composite midpoint rule with
its explicit second-derivative remainder and Arb ball arithmetic.
"""

import json

from flint import arb, ctx


ctx.prec = 96
COUNT = 4096


def rat(numerator, denominator=1):
    return arb(numerator) / denominator


pi = arb.pi()
p0 = rat(21, 5)
root = (2 * p0).sqrt()
poisson_numerator = (p0 * p0 - 1).sqrt()
midpoint_sum = arb(0)

for index in range(COUNT):
    theta = pi * rat(2 * index + 1, 2 * COUNT)
    x = theta.cos()
    other_root = (p0 - x).sqrt()
    green = ((root + other_root) / (root - other_root)).log()
    poisson = poisson_numerator / (p0 - x)
    midpoint_sum += green * (rat(3, 4) + poisson / 4)

midpoint = midpoint_sum / COUNT
remainder = pi * pi / (6 * COUNT * COUNT)
gain = arb(midpoint, remainder.upper())
beta = rat(9, 25)
kappa = rat(3, 20)
raw_rate = 4 * pi * (kappa.sqrt() + (beta * (beta - kappa)).sqrt())
rate = raw_rate - rat(227, 500) * gain
cap = 4 * pi * beta.sqrt()
margin = cap - rate

assert gain > rat(17627562, 10000000)
assert gain < rat(17627566, 10000000)
assert rate < rat(7521824, 1000000)
assert margin > rat(1799, 100000)

print(
    json.dumps(
        {
            "precision_bits": ctx.prec,
            "midpoint_count": COUNT,
            "second_derivative_bound": 4,
            "gain": str(gain),
            "raw_rate": str(raw_rate),
            "source_rate": str(rate),
            "cap": str(cap),
            "margin": str(margin),
            "certified_source_rate_upper": "7.521824",
            "certified_margin_lower": "0.01799",
        },
        indent=2,
    )
)
