# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3", "sympy>=1.13"]
# ///
"""Normalization diagnostics for the uniform growing-degree vacuum theorem."""

import json
import mpmath as mp
import sympy as sp


mp.mp.dps = 160
pi = mp.pi
rho = pi**2


def coefficient(n, L):
    b = L / (2 * n)
    c = mp.cos(b)
    result = {0: mp.mpf(1)}
    for _ in range(2 * n):
        nxt = {}
        for k, value in result.items():
            for shift, weight in [(-1, mp.mpf("0.5")), (0, -c), (1, mp.mpf("0.5"))]:
                nxt[k + shift] = nxt.get(k + shift, mp.mpf(0)) + weight * value
        result = nxt
    return b, result


def vacuum_from_atoms(A, t, n, L):
    b, weight = coefficient(n, L)
    def atom(k):
        theta = k * b
        z = t + 1j * theta
        real_rate = rho * t / (t**2 + theta**2)
        pref = pi / mp.sqrt(t**2 + theta**2)
        return pref * (mp.exp(8 * A * real_rate) * abs(1 - mp.exp(-4 * rho / z)) ** 2 - mp.exp(2 * A * real_rate) * abs(1 + mp.exp(-rho / z)) ** 2 / 2)
    return mp.fsum(w * atom(k) for k, w in weight.items())


def conditional_ratio(A, t, j):
    D = lambda x: mp.cosh(4 * pi * mp.sqrt(A * x)) - mp.cosh(4 * pi * mp.sqrt((A - 1) * x))
    C = lambda x: mp.cosh(2 * pi * mp.sqrt(A * x)) + mp.cosh(2 * pi * mp.sqrt((A - 1) * x))
    common = lambda z: mp.exp(-t * (j + 2 * z**2)) / mp.sqrt(z**2 + j)
    ss = mp.quad(lambda z: 2 * common(z) * D(z**2 + j) * D(z**2), [0, 1, mp.inf])
    cc = mp.quad(lambda z: common(z) * C(z**2 + j) * C(z**2), [0, 1, mp.inf])
    return ss / cc


def main():
    c = sp.symbols("c", real=True)
    assert sp.expand(c - (2 * c**2 - 1) - (1 - c) * (1 + 2 * c)) == 0
    assert 2**15 > 4096
    # The Gamma-integral comparison in the conditional-density lemma.
    assert sp.simplify(sp.gamma(sp.Rational(3, 2)) / (2 * sp.gamma(sp.Rational(1, 2)))) == sp.Rational(1, 4)

    ratio_sample = []
    for A, t, j in [(1, 100, mp.mpf("0.01")), (1, 100, 1), (1, 20, mp.mpf("0.1")), (2, 10, 3)]:
        got = conditional_ratio(mp.mpf(A), mp.mpf(t), mp.mpf(j))
        bound = 8 * pi**4 * j / t
        assert got >= bound
        ratio_sample.append({"A": A, "t": t, "j": str(j), "ratio": mp.nstr(got, 18), "proved_lower_bound": mp.nstr(bound, 18)})

    vacuum_sample = []
    for A, L, n in [(1, pi / 2, 1), (1, pi / 2, 2), (1, pi / 2, 8), (1, pi / 2, 32), (2, 3 * pi / 4, 8), (2, 3 * pi / 4, 32)]:
        t = mp.sqrt(pi * L - L**2)
        b, weight = coefficient(n, L)
        p0 = (1 - mp.cos(b)) ** (2 * n)
        for J in [0, 1, mp.mpf("2.25"), 3]:
            represented = mp.fsum(w * mp.cos(k * b * J) for k, w in weight.items())
            target = (mp.cos(b * J) - mp.cos(b)) ** (2 * n)
            assert abs(represented - target) < mp.mpf("1e-100")
        exact = vacuum_from_atoms(A, t, n, L)
        R, x0 = rho * A / t, rho * A / t**2
        lower = p0 * (mp.exp(6 * R - 6 * t) / (128 * (x0 + 4)) - 2 * pi / t * mp.exp(2 * R))
        assert exact >= lower > 0
        vacuum_sample.append({"A": A, "L_over_pi": mp.nstr(L / pi, 5), "degree_parameter_n": n, "vacuum": mp.nstr(exact, 18), "analytic_lower_bound": mp.nstr(lower, 18), "log10_vacuum_over_bound": mp.nstr(mp.log10(exact / lower), 12)})

    print(json.dumps({"status": "PASS", "precision_decimal_digits": mp.mp.dps, "conditional_ratio_sample": ratio_sample, "growing_degree_vacuum_sample": vacuum_sample, "scope": "Analytic proof covers every degree and all stated real parameters; these finite diagnostics check density and Fourier normalization."}, indent=2))


if __name__ == "__main__":
    main()
