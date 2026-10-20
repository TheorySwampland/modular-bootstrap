"""Exact rational checks for the Padé error/box exponent interface."""

from fractions import Fraction as F
from math import isqrt


def point(x):
    return (F(x), F(x))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def mul(x, y):
    products = [u * v for u in x for v in y]
    return (min(products), max(products))


def scale(x, c):
    return mul(x, point(c))


def sqrt_interval(x):
    assert x >= 0
    denominator = 10**30
    lower = F(isqrt(x.numerator * denominator**2 // x.denominator), denominator)
    return (lower, lower + F(1, denominator))


def atan_interval(x, terms=100):
    value = sum(((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
    next_term = (-1) ** terms * x ** (2 * terms + 1) / (2 * terms + 1)
    return (min(value, value + next_term), max(value, value + next_term))


def twice_atanh_interval(x, terms=200):
    assert 0 <= x < 1
    value = 2 * sum((x ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
    tail = 2 * x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    return (value, value + tail)


def log_interval(x):
    assert x[0] >= 1
    lower = twice_atanh_interval((x[0] - 1) / (x[0] + 1))[0]
    upper = twice_atanh_interval((x[1] - 1) / (x[1] + 1))[1]
    return (lower, upper)


def green_interval(x):
    root = sqrt_interval((P0 - x) / (2 * P0))
    return (twice_atanh_interval(root[0])[0], twice_atanh_interval(root[1])[1])


P0 = F(21, 5)
KAPPA = F(3, 20)
BETA = F(9, 25)
LEFT = F(23, 100)
RIGHT = F(7, 25)
DEGREE = F(227, 1000)
PI = sub(scale(atan_interval(F(1, 5)), 16), scale(atan_interval(F(1, 239)), 4))

mean = F(5, 37)
second = F(22429, 50653)
node = -F(487, 1369)
weight = F(37, 58)
assert weight * node + 1 - weight == mean
assert weight * node * node + 1 - weight == second

g_star = add(scale(green_interval(node), weight), scale(green_interval(F(1)), 1 - weight))
g_minus = scale(log_interval(scale(add(point(1), sqrt_interval(F(21, 13))), F(1, 2))), 2)
g_kappa = log_interval(add(point(P0), sqrt_interval(P0 * P0 - 1)))

source_sum = add(sqrt_interval(KAPPA), sqrt_interval(BETA * (BETA - KAPPA)))
target_sum = add(sqrt_interval(LEFT), sqrt_interval(BETA * (BETA - LEFT)))
box_budget = scale(mul(PI, sub(target_sum, source_sum)), 4)
column = scale(mul(PI, source_sum), 4)
cap = scale(PI, F(12, 5))
box_margin = sub(box_budget, scale(sub(g_kappa, g_minus), DEGREE))
derivative_upper = sub(column, scale(g_star, 2 * DEGREE))

assert g_star[0] > F(431, 250)
assert g_minus[0] > F(2541, 10000)
assert g_kappa[1] < F(1057, 500)
assert box_budget[0] > F(423, 1000)
assert column[1] < F(41611, 5000)
assert cap[0] > F(37699, 5000)
assert box_margin[0] > F(8, 10000)
assert derivative_upper[1] < cap[0] - F(6, 10000)

# Full-source endpoint monotonicity for all degrees at most .24.
assert F(7, 3) * PI[0] > F(6)

print("PASS: exact Jacobi moments, Green rate, box margin, and actual derivative-pairing gap.")
