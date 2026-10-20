"""Exact constants for the logarithmically growing genuine-window Gram.

Run with: uv run python research/integral-modular-extremal-gap/work/window-energy-check.py
The operator and asymptotic arguments are in window-energy.md.
"""

from fractions import Fraction as F
from math import isqrt


def atan_interval(reciprocal: int, terms: int) -> tuple[F, F]:
    total = sum((F((-1) ** n, (2 * n + 1) * reciprocal ** (2 * n + 1))
                 for n in range(terms)), F(0))
    following = F((-1) ** terms,
                  (2 * terms + 1) * reciprocal ** (2 * terms + 1))
    return min(total, total + following), max(total, total + following)


def sqrt_interval(value: F, scale: int = 10**9) -> tuple[F, F]:
    integer = isqrt(value.numerator * scale**2 // value.denominator)
    lower, upper = F(integer, scale), F(integer + 1, scale)
    assert lower**2 <= value < upper**2
    return lower, upper


def exp_interval(value: F, terms: int = 100) -> tuple[F, F]:
    assert value >= 0 and value < terms + 2
    term = F(1)
    total = term
    for n in range(1, terms + 1):
        term *= value / n
        total += term
    following = term * value / (terms + 1)
    tail_bound = following / (1 - value / (terms + 2))
    return total, total + tail_bound


a5, b5 = atan_interval(5, 25)
a239, b239 = atan_interval(239, 8)
pi_lower, pi_upper = 16 * a5 - 4 * b239, 16 * b5 - 4 * a239

beta, start, stop = F(9, 25), F(13, 50), F(27, 100)
root_lower, root_upper = sqrt_interval(beta * (beta - start))
p_start_upper = 2 * pi_upper * ((2 * beta - start) / root_lower - 2)
assert p_start_upper < F(27, 10)
assert exp_interval(F(27, 10))[1] < 15
assert exp_interval(pi_lower)[0] > 22
assert exp_interval(pi_upper)[1] < 24

# p'(x) increases on the target, with p'(z) = 50 pi / 3.
assert F(50, 3) * pi_upper < 53
assert 24 * 53 < 1300

# The shifted Legendre coefficient recurrence admits the bound 17^n.
assert F(39, 7) < 17
assert F(78, 7 * 17) + F(1, 17**2) < 1

gram_growth_base = 17**2 * 24**2
assert gram_growth_base == 166464
assert gram_growth_base < exp_interval(F(13))[0]
assert F(13, 100) < 1

print("PASS: target exponential coordinate contains [15,22] and is <24")
print("PASS: dx/dy > 1/1300 and shifted Legendre coefficient bound 17^n")
print("PASS: log(166464) < 13; M=floor(log(a)/100) gives vanishing Gram loss")
