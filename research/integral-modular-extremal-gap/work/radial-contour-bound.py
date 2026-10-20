"""Bound the new macroscopic-window contour exponent with Arb intervals.

Run with:
    uv run --with python-flint python work/radial-contour-bound.py

The theta sum is an upper Darboux sum for a decreasing integrand.
The y intervals cover [0, 20]; the analytic tail starts at 20.
"""

import json
from pathlib import Path

from flint import acb, arb, ctx


ctx.prec = 96
THETA_COUNT = 512
Y_COUNT = 4000
Y_END = 20


def rat(numerator, denominator=1):
    return arb(numerator) / denominator


def upper_max(*values):
    bound = values[0]
    for value in values[1:]:
        bound = (bound + value + abs(bound - value)) / 2
    return bound.upper()


def closed_interval(left, right):
    return arb((left + right) / 2, (right - left) / 2)


pi = arb.pi()
p0 = rat(21, 5)
beta = rat(9, 25)
gamma = rat(1503, 5000)
kappa = rat(3, 20)
degree_rate = rat(227, 1000)
turning_rate = rat(1, 10000)
projection_rate = degree_rate + 2 * turning_rate
g_kappa = p0.acosh()
raw_rate = 4 * pi * (kappa.sqrt() + (beta * (beta - kappa)).sqrt())

# These are the limiting upper-reference roots, in decreasing order.
reference_roots = [
    rat(26, 5) / (pi * j / (2 * THETA_COUNT)).sin() ** 2 - 1
    for j in range(1, THETA_COUNT)
]


def exponent_upper(y):
    z = acb(rat(7, 2) - y * y / 5, y)
    x = rat(51, 200) + z / 40
    endpoint_ratio = abs(p0 - z) / (2 * p0)
    endpoint_log = endpoint_ratio.log()
    potential_sum = upper_max(arb(0), endpoint_log)
    for root in reference_roots:
        root_log = (abs(root - z) / (root + p0)).log()
        potential_sum += upper_max(endpoint_log, root_log)
    potential_upper = potential_sum / THETA_COUNT
    action = 4 * pi * (
        (gamma * (gamma - x)).sqrt().real
        - (beta * (beta - x)).sqrt().real
    )
    return (
        raw_rate
        + action
        + projection_rate * (g_kappa - z.acosh().real)
        + degree_rate * potential_upper
        + turning_rate * endpoint_log
    ).upper()


maximum = arb(-100)
maximizer = None
claimed_bound = rat(942, 125)
for index in range(Y_COUNT):
    left = rat(index * Y_END, Y_COUNT)
    right = rat((index + 1) * Y_END, Y_COUNT)
    bound = exponent_upper(closed_interval(left, right))
    assert bound < claimed_bound, (index, bound)
    if float(bound) > float(maximum):
        maximum = bound
        maximizer = [float(left), float(right)]

# For y >= 20, |z| >= y^2/5 - 7/2 >= 153/2.
# Re sqrt(beta(beta-x)) - Re sqrt(gamma(gamma-x))
# >= (sqrt(beta)-sqrt(gamma)) sqrt(y^2/200 + gamma - 137/400).
minimum_modulus = rat(153, 2)
tail_action_loss = (
    4 * pi * (beta.sqrt() - gamma.sqrt())
    * (
        rat(1, 200)
        - (rat(137, 400) - gamma) / (Y_END * Y_END)
    ).sqrt()
)
tail_rational = (
    projection_rate * g_kappa
    + (degree_rate + turning_rate)
    * ((1 + p0 / minimum_modulus) / (2 * p0)).log()
    - turning_rate * minimum_modulus.log()
)
tail_bound = (raw_rate + tail_rational - tail_action_loss * Y_END).upper()
cap = 4 * pi * beta.sqrt()
assert maximum < claimed_bound, (maximum, maximizer)
assert tail_bound < claimed_bound, tail_bound
assert claimed_bound < cap, cap

result = {
    "precision_bits": ctx.prec,
    "theta_upper_darboux_intervals": THETA_COUNT,
    "y_intervals": Y_COUNT,
    "y_range": [0, Y_END],
    "compact_upper": str(maximum),
    "maximizing_y_interval": maximizer,
    "tail_upper": str(tail_bound),
    "gamma_upper": "1503/5000",
    "claimed_rate_upper": "7.536",
    "cap_lower": str(cap.lower()),
    "passed": True,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
