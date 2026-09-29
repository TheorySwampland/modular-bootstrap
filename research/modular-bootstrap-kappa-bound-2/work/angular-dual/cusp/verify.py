# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3", "sympy>=1.13"]
# ///
"""Check third-cusp algebra and diagnostics of the proved asymptotic formulas."""

import json
import math

import mpmath as mp
import sympy as sp


def algebra():
    u = sp.symbols("u", positive=True)
    tau = sp.Rational(1, 3) + sp.I * u / (2 * sp.pi)
    assert sp.simplify(-tau / (3 * tau - 1) + sp.Rational(1, 3) - 2 * sp.pi * sp.I / (9 * u)) == 0
    reflected = -sp.Rational(1, 3) + sp.I * u / (2 * sp.pi)
    assert sp.simplify(reflected / (3 * reflected + 1) - sp.Rational(1, 3) - 2 * sp.pi * sp.I / (9 * u)) == 0
    f = sp.symbols("f0:3", real=True)
    mu = sum(f) / 3
    omega = -sp.Rational(1, 2) + sp.I * sp.sqrt(3) / 2
    for spin in range(3):
        # Finite Fourier projection, with the rational cusp swapping + and -.
        dual = sum(
            sum(f[r] * omega ** (-k * r) for r in range(3)) / 3
            * omega ** (-k * spin)
            for k in (1, 2)
        )
        assert sp.simplify(sp.expand_complex(dual) - (f[(-spin) % 3] - mu)) == 0
    table = sp.Matrix([[(-1) ** n, sp.cos(2 * sp.pi * n / 3)] for n in range(6)])
    assert table.rank() == 2
    assert list(sum((table.row(n) for n in range(6)), sp.zeros(1, 2))) == [0, 0]
    return {"cusp_matrix": True, "reflected_residue_projection": True, "tail_table_rank": 2, "tail_table_column_mean": [0, 0]}


def H(rho, x, y, u, v):
    ell1 = -1 / (2 * u) + 1 / (2 * v) + rho * x / u**2 - rho * y / v**2
    ell2 = 1 / (2 * u**2) + 1 / (2 * v**2) - 2 * rho * x / u**3 - 2 * rho * y / v**3
    return ell1**2 + ell2 - 1


def vacuum_filtered(A, u, v):
    rho0, rho3 = 4 * mp.pi**2, 4 * mp.pi**2 / 9
    r0 = 2 * mp.pi / mp.sqrt(u * v)
    thermal = mp.mpf("0")
    cusp = mp.mpf("0")
    for n in (0, 1):
        for m in (0, 1):
            x, y = -A + n, -A + m
            thermal += (-1) ** (n + m) * mp.exp(-rho0 * (x / u + y / v)) * H(rho0, x, y, u, v)
            coefficient = mp.mpf(1) if n == m else mp.mpf("0.5")
            cusp += coefficient * mp.exp(-rho3 * (x / u + y / v)) * H(rho3, x, y, u, v)
    return mp.mpf(2) / 3 * r0 * (thermal - cusp / 3)


def vacuum_check():
    rows = []
    for u_string in ("0.08", "0.04", "0.02"):
        digits = math.ceil(4 * math.pi**2 / float(u_string) / math.log(10)) + 100
        with mp.workdps(digits):
            u, A = mp.mpf(u_string), mp.mpf(1)
            lam, rho3 = 4 * mp.pi**2, 4 * mp.pi**2 / 9
            v = mp.exp(lam / u)
            leading = -(2 * mp.pi / 3) * (A * rho3) ** 2 * u ** mp.mpf("-4.5") * mp.exp((A * rho3 - lam / 2) / u)
            actual = vacuum_filtered(A, u, v)
            assert actual < 0
            rows.append({"u": u_string, "A": "1", "lambda": "4*pi^2", "actual_over_negative_leading": mp.nstr(actual / leading, 18), "decimal_precision": digits})
    return rows


def tail_check():
    rows = []
    with mp.workdps(80):
        u, v, eps = mp.pi, 2 * mp.pi, mp.mpf("0.1")
        rho0, rho3 = 4 * mp.pi**2, 4 * mp.pi**2 / 9
        r0, c3 = 2 * mp.pi / mp.sqrt(u * v), mp.mpf(2) / 3
        for N in (101, 1001, 10001):
            x, y = eps, eps + N
            phase = -mp.mpf("0.5")
            coefficient = (N**2 - 1) * mp.exp(-u * x - v * y)
            coefficient -= c3 * r0 * H(rho0, x, y, u, v) * mp.exp(-rho0 * (x / u + y / v))
            coefficient += c3 * r0 / 3 * phase * H(rho3, x, y, u, v) * mp.exp(-rho3 * (x / u + y / v))
            leading = c3 * r0 / 3 * phase * rho3**2 / v**4 * N**2 * mp.exp(-rho3 * (x / u + y / v))
            assert coefficient < 0
            rows.append({"N": N, "epsilon": "0.1", "actual_over_negative_leading": mp.nstr(coefficient / leading, 18)})
    return rows


if __name__ == "__main__":
    print(json.dumps({"algebra": algebra(), "vacuum_asymptotic": vacuum_check(), "negative_tail": tail_check()}, indent=2))
