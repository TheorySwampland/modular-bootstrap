#!/usr/bin/env python3
"""Exact finite checks for the analytic tower note; no energy assertion."""
from fractions import Fraction
from math import comb, factorial


for order in range(13):
    m = order + 1
    coefficients = {
        j: Fraction((-1 if j % 2 else 1) * comb(2*m, m+j), 4**m)
        for j in range(-m, m+1)
    }
    assert sum(map(abs, coefficients.values())) == 1
    assert all(coefficients[-j] == coefficients[j] for j in coefficients)
    for power in range(2*m):
        assert sum(c*j**power for j, c in coefficients.items()) == 0
    assert sum(c*j**(2*m) for j, c in coefficients.items()) == Fraction(
        (-1)**m * factorial(2*m), 4**m)
print('13 exact finite-difference families passed; no energy bound tested')
