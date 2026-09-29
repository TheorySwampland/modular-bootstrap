# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3,<2"]
# ///
"""Numerical normalization checks; the swapping proof is in fourier-cone.md."""

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 80


def gaussian(z, w, p, q):
    return mp.exp(-mp.pi * (z * p**2 + w * q**2))


def transformed(z, w, p, q):
    return gaussian(1 / z, 1 / w, p, q) / (mp.sqrt(z) * mp.sqrt(w))


def crossing(z, w, p, q):
    return gaussian(z, w, p, q) - transformed(z, w, p, q)


def vacuum(A, z, w):
    return mp.exp(2 * mp.pi * A * (z + w)) * (
        1 - mp.exp(-2 * mp.pi * z)
    ) * (1 - mp.exp(-2 * mp.pi * w))


def relative_error(got, expected):
    return abs(got - expected) / max(mp.mpf(1), abs(got), abs(expected))


z = mp.mpc("0.7", "0.4")
w = mp.mpc("1.4", "-0.2")
p, q = mp.mpf("0.35"), mp.mpf("0.65")

fourier_integral = mp.quad(
    lambda t: mp.exp(-mp.pi * z * t**2 - 2 * mp.pi * 1j * p * t),
    [-mp.inf, 0, mp.inf],
) * mp.quad(
    lambda t: mp.exp(-mp.pi * w * t**2 - 2 * mp.pi * 1j * q * t),
    [-mp.inf, 0, mp.inf],
)
fourier_error = relative_error(fourier_integral, transformed(z, w, p, q))
assert fourier_error < mp.mpf("1e-60")

vacuum_error = mp.mpf(0)
for A in map(mp.mpf, ["0.2", "1", "20.5"]):
    xi = [mp.sqrt(-2 * A), mp.sqrt(2 * (1 - A))]
    evaluated = sum(
        (-1) ** (i + j) * crossing(z, w, xi[i], xi[j])
        for i in range(2)
        for j in range(2)
    )
    direct = vacuum(A, z, w) - vacuum(A, 1 / z, 1 / w) / (
        mp.sqrt(z) * mp.sqrt(w)
    )
    vacuum_error = max(vacuum_error, relative_error(evaluated, direct))
assert vacuum_error < mp.mpf("1e-60")

for x, y in [(mp.mpf("0.1"), mp.mpf("3.1")), (mp.mpf(2), mp.mpf(0))]:
    p0, q0 = mp.sqrt(2 * x), mp.sqrt(2 * y)
    assert abs((p0**2 - q0**2) / 2 - (x - y)) < mp.mpf("1e-75")
    assert abs((p0**2 + q0**2) / 2 - (x + y)) < mp.mpf("1e-75")

result = {
    "status": "PASS",
    "precision_decimal_digits": mp.mp.dps,
    "fourier_integral_relative_error": mp.nstr(fourier_error, 8),
    "vacuum_four_point_relative_error_max": mp.nstr(vacuum_error, 8),
    "checks": [
        "two-dimensional Gaussian Fourier normalization at complex temperatures",
        "four-term Virasoro vacuum including A below, at and above one",
        "shifted energy and integer spin momentum map",
    ],
    "scope": "Normalization only; no positivity or new gap certificate is asserted.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
