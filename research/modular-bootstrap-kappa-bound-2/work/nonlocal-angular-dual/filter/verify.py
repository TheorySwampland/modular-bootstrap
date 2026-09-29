# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3", "sympy>=1.13"]
# ///
"""Recheck the compact-filter identity and uniform analytic certificate."""

import json
from fractions import Fraction

import mpmath as mp
import sympy as sp


mp.mp.dps = 65
pi = mp.pi
b = pi / 8
t = pi / 2
rho = pi**2
c0 = mp.cos(b)


def triangle(theta):
    return max(mp.mpf(0), 2 * b - abs(theta)) / (4 * b**2)


def density(theta):
    return (
        (mp.mpf("0.5") + c0**2) * triangle(theta)
        - c0 * (triangle(theta - b) + triangle(theta + b))
        + (triangle(theta - 2 * b) + triangle(theta + 2 * b)) / 4
    )


def multiplier(spin):
    sinc = mp.sin(b * spin) / (b * spin) if spin else mp.mpf(1)
    return (mp.cos(b * spin) - c0) ** 2 * sinc**2


def alpha(theta):
    return rho * t / (t**2 + theta**2)


def beta(theta):
    return rho * theta / (t**2 + theta**2)


def prefactor(theta):
    return pi / mp.sqrt(t**2 + theta**2)


def scaled_half_cusp(energy, spin):
    def integrand(delta):
        theta = t - delta
        return (
            energy**2
            * density(theta)
            * prefactor(theta)
            * mp.exp(-energy * (alpha(theta) - pi))
            * mp.cos(spin * (beta(theta) - pi))
        )

    split = sorted({mp.mpf(0), 1 / mp.mpf(energy), 10 / mp.mpf(energy), b, 2 * b, 3 * b, t})
    return mp.quad(integrand, split)


def scaled_vacuum(A):
    def integrand(theta):
        z = t + 1j * theta
        av = alpha(theta)
        ordinary = mp.exp(A * (8 * av - 16 * pi)) * abs(1 - mp.exp(-4 * rho / z)) ** 2
        cusp = mp.exp(A * (2 * av - 16 * pi)) * abs(1 + mp.exp(-rho / z)) ** 2 / 2
        return 2 * mp.sqrt(A) * density(theta) * prefactor(theta) * (ordinary - cusp)

    return mp.quad(integrand, [0, b, 2 * b, 3 * b, t])


def main():
    z, d = sp.symbols("z d", positive=True)
    den = z**2 + (z - d) ** 2
    delta_alpha = 4 * z**3 / den - 2 * z
    assert sp.simplify(delta_alpha - 2 * d - 2 * d**2 * (z - d) / den) == 0
    assert sp.simplify(4 * d - delta_alpha - 2 * d * (2 * (d - 3 * z / 4) ** 2 + 7 * z**2 / 8) / den) == 0
    delta_beta = 2 * z - 4 * z**2 * (z - d) / den
    assert sp.simplify(delta_beta - 2 * z * d**2 / den) == 0

    # Rational bounds used in the all-energy proof, independent of quadrature.
    tail_upper = Fraction(75, 2**20)
    assert tail_upper < Fraction(1, 10000)
    assert Fraction(1, 810) - Fraction(1, 10000) > Fraction(1, 1000)
    assert Fraction(400, 3 * 160) < 1
    assert Fraction(10, 160) < Fraction(3, 8)
    assert 16000 * 160**2 < 2**1440
    assert Fraction(1, 3) - Fraction(1, 24) - Fraction(1, 400) - Fraction(6, 20**6) > Fraction(1, 4)
    assert sum(Fraction(3**n, sp.factorial(n)) for n in range(9)) > 20
    assert sum(Fraction(3, 5) ** n / int(sp.factorial(n)) for n in range(3)) > Fraction(8, 5)

    fourier = []
    breaks = [j * b for j in range(-4, 5)]
    for spin in [0, 1, -1, 2, 3, 8, 17, mp.mpf("1.3")]:
        got = mp.quad(lambda theta: density(theta) * mp.cos(spin * theta), breaks)
        expected = multiplier(spin)
        error = abs(got - expected)
        assert error < mp.mpf("1e-55")
        fourier.append({"spin": str(spin), "absolute_error": mp.nstr(error, 8)})

    normalization = mp.sqrt(2) / pi**2
    tail = []
    for energy in [160, 640, 2560]:
        for spin in [0, 1, energy // 2, energy - 1, energy]:
            scaled = scaled_half_cusp(energy, spin)
            assert scaled > mp.mpf(1) / 1000
            tail.append({"energy": energy, "spin": spin, "scaled_half_cusp": mp.nstr(scaled, 18), "asymptotic_ratio": mp.nstr(scaled / normalization, 18)})

    vacuum_limit = (mp.mpf("0.5") + c0**2 - c0) * (1 - mp.exp(-8 * pi)) ** 2
    vacuum = []
    for A in [10, 100, 1000]:
        scaled = scaled_vacuum(A)
        assert scaled > 0
        vacuum.append({"A": A, "scaled_vacuum": mp.nstr(scaled, 18), "asymptotic_ratio": mp.nstr(scaled / vacuum_limit, 18)})

    atom_check = []
    atoms = [(mp.mpf(0), mp.mpf(1)), (pi / 4, -1 / mp.sqrt(2)), (-pi / 4, -1 / mp.sqrt(2)), (pi / 2, mp.mpf("0.25")), (-pi / 2, mp.mpf("0.25"))]
    for energy, spin in [(2, 0), (2, 1), (2, 2), (10, 9), (10, 10)]:
        direct = sum(weight * prefactor(theta) * mp.exp(-energy * alpha(theta)) * mp.cos(spin * beta(theta)) for theta, weight in atoms)
        formula = 2 * mp.exp(-2 * pi * energy) - 4 * mp.sqrt(mp.mpf(2) / 5) * mp.exp(-8 * pi * energy / 5) * mp.cos(4 * pi * spin / 5) + mp.sqrt(2) / 2 * (-1)**spin * mp.exp(-pi * energy)
        assert abs(direct - formula) < mp.mpf("1e-55")
        ordinary = sum(weight * prefactor(theta) * mp.exp(-4 * energy * alpha(theta)) * mp.cos(4 * spin * beta(theta)) for theta, weight in atoms)
        crossed_scaled = ((-1)**spin * direct / 2 - ordinary) * mp.exp(pi * energy)
        assert crossed_scaled > mp.mpf("0.25")
        atom_check.append({"energy": energy, "spin": spin, "scaled_crossed_kernel": mp.nstr(crossed_scaled, 18)})

    result = {
        "status": "PASS",
        "precision_decimal_digits": mp.mp.dps,
        "symbolic_identity_checks": 3,
        "rational_certificate_checks": 8,
        "analytic_threshold": 160,
        "analytic_primary_lower_bound": "exp(-pi*E)/(2000*E**2), plus the nonnegative direct term",
        "fourier_check": fourier,
        "uniform_tail_sample": tail,
        "vacuum_sample": vacuum,
        "five_atom_sample": atom_check,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
