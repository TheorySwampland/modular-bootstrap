"""Exact finite constant check for the weighted window transport.

Run with: uv run python research/integral-modular-extremal-gap/work/window-transport-check.py
The proof is in window-transport.md. Floating output is descriptive only.
"""

from fractions import Fraction as F
from math import acosh, factorial, isqrt, pi, sqrt


def atan_interval(reciprocal: int, terms: int) -> tuple[F, F]:
    total = sum(
        (F((-1) ** n, (2 * n + 1) * reciprocal ** (2 * n + 1))
         for n in range(terms)),
        F(0),
    )
    following = F((-1) ** terms,
                  (2 * terms + 1) * reciprocal ** (2 * terms + 1))
    return min(total, total + following), max(total, total + following)


def sqrt_interval(value: F, scale: int = 10**9) -> tuple[F, F]:
    lower_integer = isqrt(value.numerator * scale * scale // value.denominator)
    lower, upper = F(lower_integer, scale), F(lower_integer + 1, scale)
    assert lower * lower <= value < upper * upper
    return lower, upper


a5, b5 = atan_interval(5, 25)
a239, b239 = atan_interval(239, 8)
pi_lower, pi_upper = 16 * a5 - 4 * b239, 16 * b5 - 4 * a239
assert F(31415926, 10**7) < pi_lower < pi_upper < F(31415927, 10**7)

beta, kappa, start, stop = F(9, 25), F(3, 20), F(13, 50), F(27, 100)
degree_rate = F(1, 10)


def phase_interval(x: F) -> tuple[F, F]:
    a, b = sqrt_interval(x)
    c, d = sqrt_interval(beta * (beta - x))
    assert a + c - beta > 0
    return 4 * pi_lower * (a + c - beta), 4 * pi_upper * (b + d - beta)


source_lower, source_upper = phase_interval(kappa)
start_lower, start_upper = phase_interval(start)
stop_lower, stop_upper = phase_interval(stop)
assert source_upper < F(3799, 1000)
assert min(start_lower, stop_lower) > F(4267, 1000)

# cosh is strictly increasing on the positive line. Its positive Taylor
# coefficients make every truncated sum a rigorous lower bound.
g_upper = F(3829, 1000)
cosh_lower = sum((g_upper ** (2 * n) / factorial(2 * n)
                  for n in range(13)), F(0))
assert (start + stop - 2 * kappa) / (stop - start) == 23
assert cosh_lower > 23

margin_lower = min(start_lower, stop_lower) - source_upper - degree_rate * g_upper
assert margin_lower > F(851, 10000)

# The source phase plus degree-rate times g increases up to kappa.
# Each negative term in its derivative has largest magnitude at kappa.
assert kappa < F(2, 5) ** 2
assert beta - kappa > F(9, 20) ** 2
assert (start - kappa) * (stop - kappa) > F(11, 100) ** 2
assert F(7, 3) * pi_lower - F(10, 11) > 0

phase = lambda x: 4 * pi * (sqrt(x) + sqrt(float(beta) * (float(beta) - x)) - float(beta))
gap = min(phase(float(start)), phase(float(stop))) - phase(float(kappa)) - .1 * acosh(23)
print("PASS: exact box margin > 0.0851 and source derivative > 0")
print(f"Descriptive sharp exponent margin: {gap:.12f}")
