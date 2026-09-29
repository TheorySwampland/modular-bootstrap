# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Replay constants and normalization in repair-cost.md.

The analytic proof establishes the uniform inequalities and all-real-A limits.
Quadrature below checks their normalization, not a spectral positivity scan.
"""

import json
from fractions import Fraction

import mpmath as mp


def main():
    mp.mp.dps = 70
    margin = Fraction(9, 32) - Fraction(6, 2**9) - Fraction(6, 2**36) - Fraction(1, 4)
    assert margin > 0
    T, s, kappa = mp.mpf(100), mp.mpf(1), mp.mpf("0.4")
    assert s < T / 32
    rho = mp.pi**2

    def density(theta):
        return (theta**4 / 16 - theta**2 / 4 + mp.mpf(3) / 4) * mp.exp(-theta**2 / 4) / mp.sqrt(4 * mp.pi)

    def integral(f):
        return 2 * mp.quad(lambda theta: density(theta) * f(theta), [0, 1, 2, 4, 8, mp.inf])

    mass = integral(lambda _: mp.mpf(1))
    null = integral(mp.cos)
    assert abs(mass - 1) < mp.mpf("1e-60")
    assert abs(null) < mp.mpf("1e-60")

    vacuum_limit = -2 * mp.pi / T * mp.exp(2 * rho / T)
    primary_limit = -mp.pi / T * (mp.exp(-8 * rho * kappa / T) + mp.exp(-2 * rho * kappa / T) / 2)
    records = []
    for A in map(mp.mpf, (10, 100, 1000)):
        temp = A * T
        energy = 2 * kappa * A

        def vacuum(theta):
            z = temp + 1j * theta
            r = mp.pi / abs(z)
            R = mp.re(rho / z)
            ordinary = mp.exp(8 * A * R) * abs(1 - mp.exp(-4 * rho / z))**2
            cusp = mp.exp(2 * A * R) * abs(1 + mp.exp(-rho / z))**2 / 2
            return r * (ordinary - cusp)

        def crossed(theta, q):
            denominator = temp**2 + theta**2
            return mp.pi / mp.sqrt(denominator) * mp.exp(-q * temp * energy / denominator) * mp.cos(q * theta / denominator)

        value = integral(vacuum)
        primary = -integral(lambda theta: crossed(theta, 4 * rho)) - integral(lambda theta: crossed(theta, rho)) / 2
        assert value < 0 and primary < 0
        records.append({
            "A": str(A),
            "A_times_vacuum": mp.nstr(A * value, 24),
            "vacuum_ratio_to_limit": mp.nstr(A * value / vacuum_limit, 24),
            "A_times_gap_spin_one": mp.nstr(A * primary, 24),
            "primary_ratio_to_limit": mp.nstr(A * primary / primary_limit, 24),
        })
    assert abs(A * value / vacuum_limit - 1) < mp.mpf("0.001")
    assert abs(A * primary / primary_limit - 1) < mp.mpf("0.001")
    print(json.dumps({
        "status": "PASS",
        "precision_decimal_digits": mp.mp.dps,
        "exact_uniform_vacuum_margin": str(margin),
        "parameters": {"T": str(T), "s": str(s), "kappa": str(kappa)},
        "absolute_swapping_inequality": "1 < 100/32",
        "density_mass_error": mp.nstr(abs(mass - 1), 8),
        "null_spin_one_error": mp.nstr(abs(null), 8),
        "vacuum_limit": mp.nstr(vacuum_limit, 24),
        "gap_spin_one_limit": mp.nstr(primary_limit, 24),
        "sample": records,
        "scope": "Exact rational bound and numerical normalization diagnostics; the report proves the global statements.",
    }, indent=2))


if __name__ == "__main__":
    main()
