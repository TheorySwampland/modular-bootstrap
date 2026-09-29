# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath", "sympy"]
# ///
"""Check the opposite-endpoint vacuum coefficient and exact kernel formulas."""

import json

import mpmath as mp
import sympy as sp


h, A = sp.symbols("h A", positive=True)
c = sp.cos(sp.pi * h**2 / (2 * (1 + h**2)))
w = sp.Rational(1, 2) + c**2
normalized = (
    w * (1 + h**2) * sp.exp(8 * sp.pi * A * h)
    - 2 * c * (1 + h**2) / sp.sqrt(1 + h**2 / 4)
    * sp.exp(24 * sp.pi * A * h / (4 + h**2))
    + sp.sqrt(1 + h**2) / 2
)
series = sp.series(normalized, h, 0, 3).removeO().expand()
assert sp.simplify(series - 12 * sp.pi**2 * A**2 * h**2) == 0

mp.mp.dps = 80
pi = mp.pi


def parameter(r):
    angle = pi / (1 + r**2)
    cosine = mp.cos(angle / 2)
    return (
        mp.mpf("0.5") + cosine**2,
        cosine,
        pi * (r + 1 / r),
        pi * r * (1 + r**2) / (r**2 + mp.mpf("0.25")),
        pi * r,
        (1 + r**2) / r,
        (1 + r**2) / mp.sqrt(r**2 + mp.mpf("0.25")),
        mp.sqrt(1 + r**2),
        pi * (1 + r**2) / (2 * (r**2 + mp.mpf("0.25"))),
    )


def scaled_vacuum(r, charge):
    w, c, q, m, d, r0, rb, rl, phase = parameter(r)

    def term(rate, angle):
        ordinary = mp.exp(8 * charge * (rate - pi * r)) * (
            1 - 2 * mp.exp(-4 * rate) * mp.cos(4 * angle) + mp.exp(-8 * rate)
        )
        cusp = mp.exp(2 * charge * rate - 8 * pi * charge * r) / 2 * (
            1 + 2 * mp.exp(-rate) * mp.cos(angle) + mp.exp(-2 * rate)
        )
        return ordinary - cusp

    return w * r0 * term(q, 0) - 2 * c * rb * term(m, phase) + rl / 2 * term(d, pi)


def kernel(r, energy, spin):
    assert spin % 2 == 0 or abs(spin) == 1
    w, c, q, m, d, r0, rb, rl, phase = parameter(r)

    def crossed(k):
        return (
            w * r0 * mp.exp(-k * q * energy)
            - 2 * c * rb * mp.exp(-k * m * energy) * mp.cos(k * phase * spin)
            + rl / 2 * mp.exp(-k * d * energy) * mp.cos(k * pi * spin)
        )

    return -crossed(4) + (-1) ** spin * crossed(1) / 2


vacuum_check = []
for charge in [mp.mpf(1), mp.mpf("1.7"), mp.mpf(3)]:
    ratios = []
    for r in [mp.mpf(100), mp.mpf(1000), mp.mpf(10000)]:
        ratio = scaled_vacuum(r, charge) / (12 * pi**2 * charge**2 / r)
        assert ratio > 0
        ratios.append({"r": str(r), "ratio": mp.nstr(ratio, 20)})
    assert abs(ratio - 1) < mp.mpf("0.01")
    vacuum_check.append({"A": str(charge), "asymptotic_ratio": ratios})

tail_check = []
for r in [mp.mpf("0.1"), mp.mpf("0.4"), mp.mpf(1)]:
    energy = mp.mpf(500)
    leading = mp.sqrt(1 + r**2) / 4 * mp.exp(-pi * r * energy)
    for spin in [0, 1, -1, 2, 200, 500]:
        ratio = kernel(r, energy, spin) / leading
        assert abs(ratio - 1) < mp.mpf("1e-30")
    tail_check.append({"r": str(r), "E": str(energy), "checked_spin": [0, 1, -1, 2, 200, 500]})

print(json.dumps({
    "passed": True,
    "precision": mp.mp.dps,
    "symbolic_vacuum_leading_coefficient": str(series.coeff(h, 2)),
    "vacuum": vacuum_check,
    "uniform_tail_examples": tail_check,
    "scope": "Formula and asymptotic checks; the report proves the representation and compactness statements."
}, indent=2))
