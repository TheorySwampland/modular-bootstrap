"""Reproduce the single interval calculation in weighted-box-capacity.md.

Run with: uv run --with mpmath python work/weighted-box-capacity-check.py
from the research-unit directory. This preserved source has not been rerun.
"""

from fractions import Fraction as F
from math import comb

import mpmath as mp

mp.iv.dps = 65
iv = mp.iv


def rat(value):
    value = F(value)
    return iv.mpf(value.numerator) / value.denominator


def atan_interval(inverse, terms):
    argument = F(1, inverse)
    partial = sum(
        ((-1) ** k * argument ** (2 * k + 1) / F(2 * k + 1)
         for k in range(terms)),
        F(0),
    )
    adjacent = partial + (-1) ** terms * argument ** (2 * terms + 1) / F(2 * terms + 1)
    lower, upper = sorted((partial, adjacent))
    return iv.mpf([rat(lower).a, rat(upper).b])


pi = 16 * atan_interval(5, 48) - 4 * atan_interval(239, 16)
beta = rat(F(9, 25))
kappa = rat(F(3, 20))
left = rat(F(23, 100))
center = rat(F(51, 200))
half_width = rat(F(1, 40))

outside = (center - kappa) / half_width
green = iv.log(outside + iv.sqrt(outside * outside - 1))
radius = -(outside - iv.sqrt(outside * outside - 1))
ratio_one = half_width / center
ratio_two = half_width / (beta - center)

cutoff = 24
coefficient = F(1)
series_one = iv.mpf(0)
series_two = iv.mpf(0)
for degree in range(cutoff + 1):
    if degree:
        coefficient *= F(3 - 2 * degree, 2 * degree)
    moment = sum(
        (comb(degree, index) * radius ** abs(degree - 2 * index)
         for index in range(degree + 1)),
        iv.mpf(0),
    ) / 2 ** degree
    series_one += rat(coefficient) * ratio_one ** degree * moment
    series_two += rat(coefficient) * (-ratio_two) ** degree * moment

harmonic_partial = 4 * pi * (
    iv.sqrt(center) * series_one
    + iv.sqrt(beta * (beta - center)) * series_two
    - beta
)
tail = 4 * pi * (
    iv.sqrt(center) * ratio_one ** (cutoff + 1) / (1 - ratio_one)
    + iv.sqrt(beta * (beta - center)) * ratio_two ** (cutoff + 1) / (1 - ratio_two)
)
harmonic = harmonic_partial + iv.mpf([-tail.b, tail.b])


def phase(energy):
    return 4 * pi * (iv.sqrt(energy) + iv.sqrt(beta * (beta - energy)) - beta)


critical = (harmonic - phase(kappa)) / green
linear_coefficient = 2 * pi * half_width * (
    1 / iv.sqrt(center) - iv.sqrt(beta / (beta - center))
)
density_bound = abs(linear_coefficient) + 2 * pi * (
    iv.sqrt(center) * ratio_one * (1 / iv.sqrt(1 - ratio_one) - 1)
    + iv.sqrt(beta * (beta - center)) * ratio_two * (1 / iv.sqrt(1 - ratio_two) - 1)
)
maximum_phase = 4 * pi * (iv.sqrt(beta * (1 + beta)) - beta)
oscillation = maximum_phase - phase(left)
source_slope = 2 * pi * (1 / iv.sqrt(kappa) - iv.sqrt(beta / (beta - kappa)))

print("Tail bound:", tail)
print("Poisson extension:", harmonic)
print("Critical degree:", critical)
print("Density Fourier bound:", density_bound)
print("Oscillation:", oscillation)
print("Source phase derivative:", source_slope)

checks = [
    critical.a > iv.mpf(".213700864123925"),
    critical.b < iv.mpf(".213700864123927"),
    density_bound.b < iv.mpf(".08"),
    oscillation.b < iv.mpf(".05"),
    source_slope.a > iv.mpf("7.9"),
]
assert all(checks), checks
print("All displayed interval bounds passed.")
