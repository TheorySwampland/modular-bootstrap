# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3", "sympy>=1.13"]
# ///
"""Verify the parity Laplace calculation; run with `uv run verify.py`.

Symbolic checks establish the derivative identities. Numerical checks are
diagnostics of the proved asymptotics, not substitutes for global sign proofs.
"""

import json
import math

import mpmath as mp
import sympy as sp


def symbolic_check():
    u, v, x, y, rho, A = sp.symbols("u v x y rho A", positive=True)

    def D(expr):
        return sp.diff(expr, u) - sp.diff(expr, v)

    g = (u * v) ** sp.Rational(-1, 2) * sp.exp(-rho * (x / u + y / v))
    ell1 = -1 / (2 * u) + 1 / (2 * v) + rho * x / u**2 - rho * y / v**2
    ell2 = 1 / (2 * u**2) + 1 / (2 * v**2) - 2 * rho * x / u**3 - 2 * rho * y / v**3
    H = ell1**2 + ell2 - 1
    assert sp.simplify(D(g) / g - ell1) == 0
    assert sp.simplify(D(ell1) - ell2) == 0
    assert sp.simplify((D(D(g)) - g) / g - H) == 0
    B = sp.exp(A * (u + v)) * (sp.exp(-u) + sp.exp(-v))
    assert sp.simplify(D(D(B)) - B) == 0

    N, eps = sp.symbols("N eps", positive=True)
    Hm = sp.Integer(1)
    leading = []
    for degree in range(5):
        poly = sp.Poly(sp.expand(Hm.subs({x: eps, y: N + eps})), N)
        assert sp.simplify(poly.coeff_monomial(N**degree) - (-rho / v**2) ** degree) == 0
        leading.append(degree)
        Hm = sp.expand(D(Hm) + ell1 * Hm)
    return {"derivative_kernel": True, "vacuum_correction_annihilated": True, "polynomial_tail_degree_checked": leading}


def H(rho, x, y, u, v):
    ell1 = -1 / (2 * u) + 1 / (2 * v) + rho * x / u**2 - rho * y / v**2
    ell2 = 1 / (2 * u**2) + 1 / (2 * v**2) - 2 * rho * x / u**3 - 2 * rho * y / v**3
    return ell1**2 + ell2 - 1


def vacuum_filtered(A, u, v):
    rho = mp.pi**2
    r = mp.pi / mp.sqrt(u * v)
    S = mp.mpf("0")
    C = mp.mpf("0")
    for n in (0, 1):
        for m in (0, 1):
            x, y = -A + n, -A + m
            S += (-1) ** (n + m) * mp.exp(-4 * rho * (x / u + y / v)) * H(4 * rho, x, y, u, v)
            C += mp.exp(-rho * (x / u + y / v)) * H(rho, x, y, u, v)
    return r * (S - C / 2)


def asymptotic_check():
    result = []
    for u_string in ("0.08", "0.04", "0.02"):
        # Direct expansion of S cancels its two tiny-V terms. Retain enough
        # precision to resolve that cancellation before comparing to K2.
        digits = math.ceil(4 * math.pi**2 / float(u_string) / math.log(10)) + 100
        with mp.workdps(digits):
            A, u = mp.mpf(1), mp.mpf(u_string)
            lam = 4 * mp.pi**2
            v = mp.exp(lam / u)
            value = vacuum_filtered(A, u, v)
            N = mp.pi * (A * mp.pi**2) ** 2 * u ** mp.mpf("-4.5") * mp.exp((A * mp.pi**2 - lam / 2) / u)
            ratio = value / (-N)
            assert value < 0
            result.append({"A": "1", "u": u_string, "lambda": "4*pi^2", "K2_over_negative_leading": mp.nstr(ratio, 18), "precision_decimal": digits})
    return result


def tail_check():
    result = []
    with mp.workdps(80):
        u, v, eps = mp.pi, 2 * mp.pi, mp.mpf("0.1")
        rho, r = mp.pi**2, mp.pi / mp.sqrt(u * v)
        for N in (101, 1001, 10001):
            x, y = eps, N + eps
            physical = (N**2 - 1) * mp.exp(-u * x - v * y)
            dual = r * (mp.exp(-4 * rho * (x / u + y / v)) * H(4 * rho, x, y, u, v) + mp.exp(-rho * (x / u + y / v)) * H(rho, x, y, u, v) / 2)
            coefficient = physical - dual
            leading = -r / 2 * rho**2 / v**4 * N**2 * mp.exp(-rho * (x / u + y / v))
            assert coefficient < 0
            result.append({"N": N, "epsilon": "0.1", "u": "pi", "v": "2*pi", "coefficient_over_negative_leading": mp.nstr(coefficient / leading, 18)})
    return result


if __name__ == "__main__":
    print(json.dumps({"symbolic": symbolic_check(), "vacuum_asymptotic": asymptotic_check(), "negative_tail": tail_check()}, indent=2))
