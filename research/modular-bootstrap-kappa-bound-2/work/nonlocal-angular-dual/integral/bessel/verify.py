# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Verify the exact Bessel transform and its filtered tail normalization."""

import json

import mpmath as mp


mp.mp.dps = 70
rho = mp.pi**2
alpha = mp.mpf(10)
beta = mp.mpf(100)
nu = mp.mpf("0.3")
coefficient = {0: mp.mpf(-1), 1: mp.mpf(1)}


def integral(order, p, q):
    return 2 * (q / p) ** (order / 2) * mp.besselk(order, 2 * mp.sqrt(p * q))


def moment(order, p, q):
    return sum(value * integral(order + degree, p, q) for degree, value in coefficient.items())


def crossed(k, energy, spin):
    q = beta + k * energy
    return (
        k**2 * spin**2 * moment(nu - 5, alpha, q)
        + moment(nu - 3, alpha, q)
        - 2 * k * energy * moment(nu - 4, alpha, q)
        - moment(nu - 1, alpha, q)
    )


def filtered(energy, spin):
    direct = (spin**2 - 1) * (spin % 2) * moment(nu, alpha + energy, beta)
    return direct - mp.pi * crossed(4 * rho, energy, spin) + mp.pi / 2 * (-1) ** spin * crossed(rho, energy, spin)


def weight(t):
    return t ** (nu - 1) * mp.exp(-alpha * t - beta / t) * (t - 1)


def multiplier(k, energy, spin, t):
    return k**2 * spin**2 / t**4 + 1 / t**2 - 2 * k * energy / t**3 - 1


def point_kernel(energy, spin, t):
    direct = (spin**2 - 1) * (spin % 2) * mp.exp(-t * energy)
    return direct - mp.pi / t * mp.exp(-4 * rho * energy / t) * multiplier(4 * rho, energy, spin, t) + mp.pi / (2 * t) * (-1) ** spin * mp.exp(-rho * energy / t) * multiplier(rho, energy, spin, t)


quadrature = []
for energy, spin in [(mp.mpf(7), 0), (mp.mpf(7), 1), (mp.mpf(7), 3)]:
    exact = filtered(energy, spin)
    numeric = mp.quad(lambda t: weight(t) * point_kernel(energy, spin, t), [0, 1, 2, 4, 8, mp.inf])
    relative_error = abs(numeric / exact - 1)
    assert relative_error < mp.mpf("1e-35")
    quadrature.append({"E": str(energy), "J": spin, "relative_error": mp.nstr(relative_error, 8)})

tail = []
for energy in [mp.mpf(10_000), mp.mpf(1_000_000), mp.mpf(100_000_000)]:
    scale = mp.pi / 2 * integral(nu, alpha, beta + rho * energy)
    scalar_ratio = filtered(energy, 0) / (-scale)
    spin_one_ratio = filtered(energy, 1) / scale
    assert scalar_ratio > 0 and spin_one_ratio > 0
    tail.append({"E": str(energy), "scalar_ratio": mp.nstr(scalar_ratio, 16), "spin_one_ratio": mp.nstr(spin_one_ratio, 16)})

# The ordinary-S identity uses Q_{4J}(4E), including the spin rescaling.
for energy, spin in [(mp.mpf(3), 0), (mp.mpf(9), 1), (mp.mpf(5), 3)]:
    left = crossed(4 * rho, energy, spin)
    right = crossed(rho, 4 * energy, 4 * spin)
    assert mp.almosteq(left, right)

assert abs(mp.mpf(tail[-1]["scalar_ratio"]) - 1) < mp.mpf("0.01")
assert abs(mp.mpf(tail[-1]["spin_one_ratio"]) - 1) < mp.mpf("0.01")
print(json.dumps({"passed": True, "precision": mp.mp.dps, "quadrature": quadrature, "tail": tail, "crossed_spin_rescaling": True}, indent=2))
