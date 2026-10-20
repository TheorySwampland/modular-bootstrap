"""Exact finite constants in window-family-obstruction.md.

Run with: uv run python research/integral-modular-extremal-gap/work/window-family-obstruction-check.py
No operator discretization or inverse calculation is used.
"""

from fractions import Fraction as F
from math import isqrt


def atan_interval(reciprocal: int, terms: int) -> tuple[F, F]:
    total = sum((F((-1) ** n, (2 * n + 1) * reciprocal ** (2 * n + 1))
                 for n in range(terms)), F(0))
    following = F((-1) ** terms,
                  (2 * terms + 1) * reciprocal ** (2 * terms + 1))
    return min(total, total + following), max(total, total + following)


def sqrt_interval(value: F, scale: int = 10**12) -> tuple[F, F]:
    integer = isqrt(value.numerator * scale**2 // value.denominator)
    lower, upper = F(integer, scale), F(integer + 1, scale)
    assert lower**2 <= value < upper**2
    return lower, upper


a5, b5 = atan_interval(5, 25)
a239, b239 = atan_interval(239, 8)
pi_lower, pi_upper = 16 * a5 - 4 * b239, 16 * b5 - 4 * a239

beta, gamma = F(9, 25), F(7, 20)
kappa, start, stop = F(3, 20), F(13, 50), F(27, 100)
assert kappa < start < stop < gamma < beta
assert kappa < stop / (1 + stop)


def f_interval(parameter: F, x: F) -> tuple[F, F]:
    lower, upper = sqrt_interval(parameter * (parameter - x))
    # The bracket is negative; multiplying reverses the pi endpoint.
    assert upper - parameter < 0
    return (4 * pi_upper * (lower - parameter),
            4 * pi_lower * (upper - parameter))


f_old_k = f_interval(beta, kappa)
f_new_k = f_interval(gamma, kappa)
f_old_s = f_interval(beta, start)
f_new_s = f_interval(gamma, start)
source_gap_lower = f_new_k[0] - f_old_k[1] - f_new_s[1] + f_old_s[0]
assert source_gap_lower > F(235, 10000)

root_k = sqrt_interval(kappa)
root_new_k = sqrt_interval(gamma * (gamma - kappa))
root_old_k = sqrt_interval(beta * (beta - kappa))
source_rate_lower = 4 * pi_lower * root_k[0] + f_new_k[0]
transport_rate_upper = (
    4 * pi_upper * root_k[1] + f_old_k[1] + f_new_s[1] - f_old_s[0]
)
assert source_rate_lower > F(37934, 10000)
assert transport_rate_upper < F(377, 100)

concrete_energy_lower = 4 * pi_lower * (root_k[0] + root_new_k[0])
limit_energy_lower = 4 * pi_lower * (root_k[0] + root_old_k[0])
cap_upper = 4 * pi_upper * F(3, 5)
assert concrete_energy_lower > F(81916, 10000)
assert limit_energy_lower > F(83221, 10000)
assert cap_upper < F(7540, 1000)
assert concrete_energy_lower - cap_upper > F(6518, 10000)
assert limit_energy_lower - cap_upper > F(7822, 10000)

gamma_base = F(3, 10)
root_base_k = sqrt_interval(gamma_base * (gamma_base - kappa))
base_energy_upper = 4 * pi_upper * (root_k[1] + root_base_k[1])
cap_lower = 4 * pi_lower * F(3, 5)
assert base_energy_upper < cap_lower  # Hence gamma_E > 3/10.
root_s = sqrt_interval(start)
base_surplus_lower = (
    4 * pi_lower * (root_s[0] - root_k[1])
    + f_interval(gamma_base, start)[0]
    - f_interval(gamma_base, kappa)[1]
)
assert base_surplus_lower > F(1, 4)

root_old_z = sqrt_interval(beta * (beta - stop))
uniform_complement_lower = 8 * pi_lower * root_old_z[0]
tv_rate_lower = 4 * pi_lower * (root_k[0] + root_old_k[0] - root_old_z[1])
proposed_complement_upper = 2 * (cap_upper - tv_rate_lower)
assert uniform_complement_lower > F(4523, 1000)
assert proposed_complement_upper < F(2960, 1000)
assert uniform_complement_lower > proposed_complement_upper

print("PASS: actual low-source overlap exceeds transport by >0.0235 a")
print("PASS: concrete root-energy rate >8.1916; fixed cap <7.540")
print("PASS: limiting root-energy rate >8.3221; excess >0.7822")
print("PASS: every individually cap-violating window has full-box surplus >0.25")
print("PASS: complementary inverse rate >4.523; proposed rate <2.960")
