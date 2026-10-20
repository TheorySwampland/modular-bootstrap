"""Exact constants for window-saddle.md; no operator or phase discretization.

Run with: uv run python research/integral-modular-extremal-gap/work/window-saddle-check.py
"""

from fractions import Fraction as F
from math import factorial, isqrt


def atan_interval(reciprocal, terms):
    total = sum(
        (F((-1) ** n, (2 * n + 1) * reciprocal ** (2 * n + 1))
         for n in range(terms)), F(0)
    )
    following = F((-1) ** terms,
                  (2 * terms + 1) * reciprocal ** (2 * terms + 1))
    return min(total, total + following), max(total, total + following)


def sqrt_interval(value, scale=10**12):
    integer = isqrt(value.numerator * scale**2 // value.denominator)
    lower, upper = F(integer, scale), F(integer + 1, scale)
    assert lower**2 <= value < upper**2
    return lower, upper


a5, b5 = atan_interval(5, 25)
a239, b239 = atan_interval(239, 8)
pi_lower, pi_upper = 16 * a5 - 4 * b239, 16 * b5 - 4 * a239
beta, kappa = F(9, 25), F(3, 20)
root_k = sqrt_interval(kappa)
cap_lower, cap_upper = 4 * pi_lower * F(3, 5), 4 * pi_upper * F(3, 5)


def energy_interval(parameter):
    lower, upper = sqrt_interval(parameter * (parameter - kappa))
    return (4 * pi_lower * (root_k[0] + lower),
            4 * pi_upper * (root_k[1] + upper))


g_lower, g_upper = F(30053, 100000), F(30054, 100000)
assert energy_interval(g_lower)[1] < cap_lower
assert energy_interval(g_upper)[0] > cap_upper

old_start = F(13, 50)
root_old_start = sqrt_interval(old_start)
root_g_s = sqrt_interval(g_lower * (g_lower - old_start))
root_g_k = sqrt_interval(g_lower * (g_lower - kappa))
surplus_bracket = (
    root_old_start[0] - root_k[1] + root_g_s[0] - root_g_k[1]
)
assert surplus_bracket > 0
assert 4 * pi_lower * surplus_bracket > F(254, 1000)

start, stop, degree_rate = F(23, 100), F(7, 25), F(9, 50)
assert kappa < start < stop < beta
assert start < F(3, 13) < F(9, 34) < stop
assert (start - kappa) * (stop - kappa) > F(1, 100)
assert 7 * pi_lower / 3 - F(9, 5) > 0


def phi_interval(x):
    rx = sqrt_interval(x)
    rb = sqrt_interval(beta * (beta - x))
    lower, upper = rx[0] + rb[0] - beta, rx[1] + rb[1] - beta
    assert lower > 0
    return 4 * pi_lower * lower, 4 * pi_upper * upper


phi_k = phi_interval(kappa)
phi_s = phi_interval(start)
phi_z = phi_interval(stop)
g_bound = F(1057, 500)  # 2.114
cosh_partial = sum(
    (g_bound ** (2 * n) / factorial(2 * n) for n in range(13)), F(0)
)
assert (start + stop - 2 * kappa) / (stop - start) == F(21, 5)
assert cosh_partial > F(21, 5)
box_margin_lower = min(phi_s[0], phi_z[0]) - phi_k[1] - degree_rate * g_bound
assert box_margin_lower > F(17, 400)  # 0.0425

print("PASS: source threshold requires 0.30053 < G0 < 0.30054")
print("PASS: supporting-line branch has target surplus >0.254")
print("PASS: wider target contains every cap-relevant single-window entropy maximum")
print("PASS: weighted source phase is increasing")
print("PASS: degree 0.18 a on [0.23 a,0.28 a] has box margin >0.0425 a")
