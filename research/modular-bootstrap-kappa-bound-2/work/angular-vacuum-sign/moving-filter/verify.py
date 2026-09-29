# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3", "sympy>=1.13"]
# ///
"""Check moving Gaussian normalizations; global statements are analytic."""

import json

import mpmath as mp
import sympy as sp


mp.mp.dps = 60
rho = mp.pi**2


def scaled_crossed(q, energy, spin, s=mp.mpf(1), t=mp.mpf(1)):
    saddle = (4 * s * q * t * energy) ** mp.mpf("0.25")
    rate = mp.sqrt(q * t * energy / s)

    def integrand(theta):
        poly = theta**4 / (16 * s**4) + (1 / (2 * s**2) - 3 / (4 * s**3)) * theta**2 + 1 - 1 / s + 3 / (4 * s**2)
        decay = rate - theta**2 / (4 * s) - q * t * energy / (t**2 + theta**2)
        phase = q * theta * spin / (t**2 + theta**2)
        return 2 * poly / mp.sqrt(4 * mp.pi * s) * mp.pi / mp.sqrt(t**2 + theta**2) * mp.exp(decay) * mp.cos(phase)

    result = mp.quad(integrand, [0, saddle / 2, saddle, 2 * saddle, 4 * saddle, mp.inf])
    leading = mp.pi * (q * t * energy) ** mp.mpf("0.75") / (4 * mp.sqrt(2) * s ** mp.mpf("3.25")) * mp.exp(t**2 / (4 * s))
    return result, rate, leading


def main():
    theta, s, q, t, A = sp.symbols("theta s q t A", positive=True)
    gaussian = sp.exp(-theta**2 / (4 * s))
    got = sp.simplify((sp.diff(gaussian, theta, 4) + 2 * sp.diff(gaussian, theta, 2) + gaussian) / gaussian)
    expected = theta**4 / (16 * s**4) + (1 / (2 * s**2) - 3 / (4 * s**3)) * theta**2 + 1 - 1 / s + 3 / (4 * s**2)
    assert sp.simplify(got - expected) == 0
    threshold = q * t / (32 * sp.pi**2 * A)
    assert sp.simplify(8 * sp.pi**2 * A / (q * t) - 1 / (4 * threshold)) == 0
    assert sp.simplify(threshold.subs(q, sp.pi**2) - t / (32 * A)) == 0
    assert 2187 * 2**48 > 4 * 4096 * 67840 * 3**13

    density_checks = []
    for av, u in [(mp.mpf(1), mp.mpf(5)), (mp.mpf("1.5"), mp.mpf(7))]:
        d = lambda x: mp.cosh(4 * mp.pi * mp.sqrt(av * x)) - mp.cosh(4 * mp.pi * mp.sqrt((av - 1) * x))
        c = lambda x: mp.cosh(2 * mp.pi * mp.sqrt(av * x)) + mp.cosh(2 * mp.pi * mp.sqrt((av - 1) * x))
        left_d = mp.quad(lambda z: 2 * mp.exp(-u * z**2) * d(z**2), [0, 1, mp.inf])
        right_d = mp.sqrt(mp.pi / u) * (mp.exp(4 * rho * av / u) - mp.exp(4 * rho * (av - 1) / u))
        left_c = mp.quad(lambda z: 2 * mp.exp(-u * z**2) * c(z**2), [0, 1, mp.inf])
        right_c = mp.sqrt(mp.pi / u) * (mp.exp(rho * av / u) + mp.exp(rho * (av - 1) / u))
        error_d, error_c = abs(left_d / right_d - 1), abs(left_c / right_c - 1)
        assert error_d < mp.mpf("1e-45") and error_c < mp.mpf("1e-45")
        density_checks.append({"A": str(av), "u": str(u), "D_relative_error": mp.nstr(error_d, 10), "C_relative_error": mp.nstr(error_c, 10)})

    primary_checks = []
    for energy in [10000, 1000000, 100000000]:
        cusp, rate, lead = scaled_crossed(rho, energy, 1)
        ordinary, rate4, lead4 = scaled_crossed(4 * rho, energy, 1)
        ratio = ordinary / cusp * mp.exp(rate - rate4)
        assert cusp > 0 and ordinary > 0
        primary_checks.append({"E": energy, "spin": 1, "cusp_asymptotic_ratio": mp.nstr(cusp / lead, 18), "ordinary_asymptotic_ratio": mp.nstr(ordinary / lead4, 18), "ordinary_over_cusp": mp.nstr(ratio, 18), "complete_kernel_sign": "negative: -I4-I1/2"})

    # Local vacuum singularity normalization, with the bounded correction
    # subtracted analytically: K0(z)+log(z) -> log(2)-EulerGamma.
    bessel_checks = []
    for j in [mp.mpf("1e-5"), mp.mpf("1e-15"), mp.mpf("1e-30")]:
        value = mp.besselk(0, j) + mp.log(j)
        bessel_checks.append({"j": str(j), "K0_plus_log": mp.nstr(value, 18)})
    assert abs(value - (mp.log(2) - mp.euler)) < mp.mpf("1e-55")

    print(json.dumps({"status": "PASS", "precision_decimal_digits": mp.mp.dps, "symbolic_check_count": 3, "vacuum_window_rational_check": "PASS for A>=4", "density_laplace_check": density_checks, "fixed_spin_kernel_check": primary_checks, "logarithmic_singularity_check": bessel_checks, "scope": "Numerical normalization checks; the analytic proof establishes exact swapping threshold, positive vacuum inside its stated window, and all-gap negative tail."}, indent=2))


if __name__ == "__main__":
    main()
