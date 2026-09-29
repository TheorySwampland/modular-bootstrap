# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3", "sympy>=1.13"]
# ///
"""Check the finite positive filtered-mixture radial obstruction.

The symbolic identity is exact. Numerical asymptotics test implementation;
the all-temperature conclusion is proved in REPORT.md.
"""

import json
from fractions import Fraction

import mpmath as mp
import sympy as sp


def symbolic_check():
    u, v, rho, T, j = sp.symbols("u v rho T j", positive=True)
    x, y = T + j, T
    g = (u * v) ** -sp.Rational(1, 2) * sp.exp(-rho * (x / u + y / v))
    derivative = sp.diff(g, u, 2) - 2 * sp.diff(g, u, v) + sp.diff(g, v, 2) - g
    d = rho * (u**-2 - v**-2)
    b = rho * j / u**2 - 1 / (2 * u) + 1 / (2 * v)
    polynomial = (
        d**2 * T**2
        + (2 * d * b - 2 * rho * (u**-3 + v**-3)) * T
        + b**2 + (u**-2 + v**-2) / 2 - 2 * rho * j / u**3 - 1
    )
    assert sp.simplify(derivative / g - polynomial) == 0
    symmetric_scalar = -4 * rho * T / u**3 + u**-2 - 1
    assert sp.simplify(polynomial.subs({v: u, j: 0}) - symmetric_scalar) == 0
    for spin in (0, 1):
        assert (spin**2 - 1) * (spin % 2) == 0
    # Independently differentiate log(g) before setting u=v, then use the
    # complete-Bell recurrence to verify the diagonal polynomial extension.
    log_derivative = -sp.log(u * v) / 2 - rho * (x / u + y / v)
    cumulant = [sp.Integer(0)]
    for order in range(1, 9):
        log_derivative = sp.diff(log_derivative, u) - sp.diff(log_derivative, v)
        expected = (
            sp.factorial(order - 1) / u**order
            - rho * sp.factorial(order) * (2 * T + j) / u ** (order + 1)
            if order % 2 == 0
            else rho * sp.factorial(order) * j / u ** (order + 1)
        )
        assert sp.simplify(log_derivative.subs(v, u) - expected) == 0
        cumulant.append(expected)
    bell = [sp.Integer(1)]
    checked = []
    for order in range(1, 9):
        value = sp.expand(sum(sp.binomial(order - 1, k - 1) * cumulant[k] * bell[order - k] for k in range(1, order + 1)))
        bell.append(value)
        polynomial = sp.Poly(value, T)
        assert polynomial.degree() <= order // 2
        if order % 2 == 0:
            k = order // 2
            expected = (-1) ** k * sp.factorial2(2 * k - 1) * (4 * rho / u**3) ** k
            assert sp.simplify(polynomial.coeff_monomial(T**k) - expected) == 0
            checked.append(order)
    return {"radial_polynomial_from_derivative": True, "symmetric_scalar_formula": True, "physical_null_spin": [0, 1], "diagonal_bell_even_degree_checked": checked}


def number(value):
    return mp.mpf(value.numerator) / value.denominator


def H(rho, x, y, u, v):
    first = -1 / (2 * u) + 1 / (2 * v) + rho * x / u**2 - rho * y / v**2
    second = 1 / (2 * u**2) + 1 / (2 * v**2) - 2 * rho * x / u**3 - 2 * rho * y / v**3
    return first**2 + second - 1


def check_case(name, raw_pair):
    # Temperature pairs are rational multiples of pi, so rate ties and the
    # set of minimizers are decided exactly before floating arithmetic.
    pair = [(Fraction(w), Fraction(a), Fraction(b)) for w, a, b in raw_pair]
    rate = [1 / a + 1 / b for _, a, b in pair]
    minimum = min(rate)
    minimizing = [i for i, value in enumerate(rate) if value == minimum]
    asymmetric = any(pair[i][1] != pair[i][2] for i in minimizing)
    spin, degree = (1, 2) if asymmetric else (0, 1)
    rho, m = mp.pi**2, mp.pi * number(minimum)
    leading = mp.mpf(0)
    for i in minimizing:
        weight, a, b = pair[i]
        w, u, v = number(weight), mp.pi * number(a), mp.pi * number(b)
        r = mp.pi / mp.sqrt(u * v)
        if asymmetric:
            d = rho * (u**-2 - v**-2)
            leading -= w * r * mp.exp(-rho / u) * d**2 / 2
        else:
            leading -= 2 * rho * w * r / u**3
    assert leading < 0
    sample = []
    for T in (10, 100, 1000):
        total = mp.mpf(0)
        x, y = T + spin, T
        for weight, a, b in pair:
            w, u, v = number(weight), mp.pi * number(a), mp.pi * number(b)
            r = mp.pi / mp.sqrt(u * v)
            # Scale by exp(m*T) first; no huge/small exponential is stored.
            cusp = mp.exp(m * T - rho * (x / u + y / v)) * H(rho, x, y, u, v)
            zero = mp.exp(m * T - 4 * rho * (x / u + y / v)) * H(4 * rho, x, y, u, v)
            total += w * r * (((-1) ** spin) * cusp / 2 - zero)
        ratio = total / (leading * T**degree)
        sample.append({"T": T, "ratio_to_negative_leading": mp.nstr(ratio, 20), "negative": bool(total < 0)})
    assert sample[-1]["negative"]
    assert abs(ratio - 1) < mp.mpf("0.05")
    return {"name": name, "pair_in_pi_units": [[str(x) for x in row] for row in pair], "spin": spin, "degree": degree, "sample": sample}


if __name__ == "__main__":
    mp.mp.dps = 80
    case = [
        ("single_asymmetric", [(1, 1, 2)]),
        ("single_symmetric", [(1, 2, 2)]),
        ("asymmetric_and_symmetric_rate_tie", [(1, 1, 2), (7, "4/3", "4/3")]),
        ("symmetric_minimizer", [(1, 1, 2), (3, 3, 3)]),
        ("hot_with_cold_symmetric_repair", [(1, 1, 2), (100, "1/4", "1/4")]),
    ]
    print(json.dumps({"symbolic": symbolic_check(), "asymptotic": [check_case(name, pair) for name, pair in case]}, indent=2))
