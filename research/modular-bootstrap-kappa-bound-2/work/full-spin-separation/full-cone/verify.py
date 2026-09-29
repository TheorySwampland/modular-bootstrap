# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "mpmath", "sympy"]
# ///
"""Check exact moment constants and the discrete asymptotic diagnostic."""

import json

import mpmath as mp
import numpy as np
import sympy as sp


A = sp.symbols("A", positive=True)
b = 4 * sp.pi * sp.sqrt(2 * A)
gamma4 = 3 / (4 * sp.pi**2 * A)
C0 = sp.sqrt(2 * sp.pi / b)
assert sp.simplify(C0 * sp.sqrt(2 * sp.pi * b) - 2 * sp.pi) == 0
assert sp.simplify(gamma4 * (8 * sp.pi**2 * A)**3 - 384 * sp.pi**4 * A**2) == 0
assert sp.simplify(64 * 12 * sp.pi * A**2 * sp.pi**4 - 768 * sp.pi**5 * A**2) == 0

mp.mp.dps = 80


def exact_scaled_vacuum(r):
    r = mp.mpf(str(r))
    angle = mp.pi / (1 + r**2)
    cosine = mp.cos(angle / 2)
    q = mp.pi * (r + 1 / r)
    m = mp.pi * r * (1 + r**2) / (r**2 + mp.mpf("0.25"))
    d = mp.pi * r
    phase = mp.pi * (1 + r**2) / (2 * (r**2 + mp.mpf("0.25")))

    def term(rate, theta):
        return (
            mp.exp(8 * (rate - q)) * (1 - 2 * mp.exp(-4 * rate) * mp.cos(4 * theta) + mp.exp(-8 * rate))
            - mp.exp(2 * rate - 8 * q) / 2 * (1 + 2 * mp.exp(-rate) * mp.cos(theta) + mp.exp(-2 * rate))
        )

    return float(
        (mp.mpf("0.5") + cosine**2) * (1 + r**2) / r * term(q, 0)
        - 2 * cosine * (1 + r**2) / mp.sqrt(r**2 + mp.mpf("0.25")) * term(m, phase)
        + mp.sqrt(1 + r**2) / 2 * term(d, mp.pi)
    )


def model(r, energy, spin, log_weight):
    pi = np.pi
    angle = pi / (1 + r*r)
    cosine = np.cos(angle / 2)
    w = 0.5 + cosine*cosine
    t = pi*r / (1 + r*r)
    q = pi*(r + 1/r)
    m = pi*r*(1 + r*r)/(r*r + 0.25)
    d = pi*r
    phase = pi*(1 + r*r)/(2*(r*r + 0.25))
    r0 = (1 + r*r)/r
    rb = (1 + r*r)/np.sqrt(r*r + 0.25)
    rl = np.sqrt(1 + r*r)
    scale = 8*q

    def trace(rate, theta):
        return np.sum(np.exp(log_weight - rate*energy - scale)*np.cos(theta*spin))

    direct = np.sum((np.cos(angle*spin/2) - cosine)**2 * np.exp(log_weight - t*energy - scale))

    def crossed(k):
        return w*r0*trace(k*q, 0) - 2*cosine*rb*trace(k*m, k*phase) + rl/2*trace(k*d, k*pi)

    # All high-energy diagnostic atoms have odd spin. The finite scalar pin
    # is omitted from this asymptotic check and is exponentially negligible.
    complete = direct - crossed(4) - crossed(1)/2
    trace_scaled = np.sum(np.exp(log_weight - t*energy - scale))
    fourth_scaled = np.sum((spin*spin - 1)**2 * np.exp(log_weight - t*energy - scale))
    return {
        "r": r,
        "trace_ratio": float(t*trace_scaled/(2*pi)),
        "fourth_moment_ratio": float(t**7*fourth_scaled/(768*pi**5)),
        "complete_endpoint_ratio": float(complete/exact_scaled_vacuum(r)),
    }


record = []
b_value = 4*np.pi*np.sqrt(2)
C_value = np.sqrt(2*np.pi/b_value)
gamma = (3/(4*np.pi**2))**0.25
for outer in [40, 80, 160]:
    temperature = np.pi*outer/(1 + outer*outer)
    saddle = 8*np.pi**2/temperature**2
    energy = np.arange(100, int(np.ceil(4*saddle)) + 1, dtype=float)
    spin = 2*np.rint((gamma*energy**0.75 - 1)/2) + 1
    assert np.all(spin > 1) and np.all(spin < energy)
    log_weight = np.log(C_value) - 0.25*np.log(energy) + b_value*np.sqrt(energy)
    record.append({
        "large_endpoint": model(float(outer), energy, spin, log_weight),
        "small_endpoint": model(1/outer, energy, spin, log_weight),
    })

for side in ["large_endpoint", "small_endpoint"]:
    assert abs(record[-1][side]["complete_endpoint_ratio"] - 1) < abs(record[0][side]["complete_endpoint_ratio"] - 1)
assert abs(record[-1]["large_endpoint"]["trace_ratio"] - 1) < 0.01
assert abs(record[-1]["large_endpoint"]["fourth_moment_ratio"] - 1) < 0.02
print(json.dumps({
    "passed": True,
    "exact_constant_checks": True,
    "A": 1,
    "diagnostic": record,
    "scope": "Unrounded asymptotic weights; integer rounding is bounded analytically in the report. No exact representing measure is claimed."
}, indent=2))
