# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Rigorous Arb positive dual for the seven near-one endpoint nodes at A=100."""

from fractions import Fraction
import json

from flint import arb, arb_mat, ctx

ctx.prec = 512
pi = arb.pi()
A = arb(100)


def ball(x):
    x = Fraction(x)
    return arb(x.numerator) / x.denominator


def cospi(x):
    x %= 2
    if x == 0:
        return arb(1)
    if x == 1:
        return arb(-1)
    if x in (Fraction(1, 2), Fraction(3, 2)):
        return arb(0)
    return (pi * ball(x)).cos()


def kernel(r_string, energy, spin):
    r_frac = Fraction(r_string)
    r = ball(r_frac)
    angle = 1 / (1 + r_frac**2)
    phase = (1 + r_frac**2) / (2 * (r_frac**2 + Fraction(1, 4)))
    c = cospi(angle / 2)
    w = arb(1) / 2 + c**2
    q = pi * (r + 1 / r)
    m = pi * r * (1 + r**2) / (r**2 + arb(1) / 4)
    d = pi * r
    t = d / (1 + r**2)
    R0 = (1 + r**2) / r
    Rb = (1 + r**2) / (r**2 + arb(1) / 4).sqrt()
    RL = (1 + r**2).sqrt()

    def vacuum_part(rate, phase_frac):
        ordinary = (8 * A * (rate - q)).exp() * (
            1 - 2 * (-4 * rate).exp() * cospi(4 * phase_frac) + (-8 * rate).exp())
        cusp = (2 * A * rate - 8 * A * q).exp() / 2 * (
            1 + 2 * (-rate).exp() * cospi(phase_frac) + (-2 * rate).exp())
        return ordinary - cusp

    Kscaled = w * R0 * vacuum_part(q, Fraction(0)) - 2 * c * Rb * vacuum_part(m, phase)
    Kscaled += RL / 2 * vacuum_part(d, Fraction(1))
    assert Kscaled > 0
    is_null = any((angle.numerator * (spin + sign)) % (4 * angle.denominator) == 0 for sign in (-1, 1))
    direct = arb(0) if spin % 2 == 0 or is_null else (cospi(angle * spin / 2) - c)**2
    rate = d if spin % 2 == 0 or is_null else t
    parity = (-1)**spin

    def crossed(k):
        return w * R0 * (-(k * q - rate) * energy).exp() - 2 * c * Rb * (
            -(k * m - rate) * energy).exp() * cospi(k * phase * spin) + RL / 2 * (
            -(k * d - rate) * energy).exp() * (parity if k == 1 else 1)

    scaled = direct - crossed(4) + parity * crossed(1) / 2
    assert scaled > 0
    return scaled / Kscaled * (-rate * energy - 8 * A * q).exp()


grid = [".97", ".975", ".98", ".985", ".99", ".995", "1"]
points = [(1200, 901), (2000, 19), (2000, 1997), (3500, 5), (3500, 3149), (5000, 1251), (7500, 7493)]
rows = []
for e, j in points:
    raw = [kernel(r, e, j) for r in grid]
    rows.append([x / raw[0] for x in raw])
matrix = arb_mat(rows).transpose()
dual = matrix.solve(arb_mat([[1] for _ in grid]))
assert all(dual[k, 0] > 0 for k in range(len(points)))
residual = matrix * dual - arb_mat([[1] for _ in grid])
assert all(residual[k, 0].contains(0) for k in range(len(grid)))
print(json.dumps({
    "passed": True, "precision_bit": ctx.prec, "A": 100, "grid": grid,
    "physical_support": [{"E": e, "J": j, "positive_dual_weight_enclosure": str(dual[k, 0])} for k, (e, j) in enumerate(points)],
    "normalization": "Each A_r(E,J)/K_r row is divided by its positive value at r=.97.",
    "certified_equation": "The exact normalized matrix has a unique solution to M^T lambda=1, enclosed by Arb; every component is strictly positive.",
    "consequence": "No real signed coefficient vector on these seven exact nodes has negative complete vacuum and nonnegative primary values at every displayed physical point, without any coefficient norm bound.",
    "scope": "Only this finite node set at A=100. This is an obstruction to this functional grid, not a spectrum or a kappa bound."
}, indent=2))
