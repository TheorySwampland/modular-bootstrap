# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3,<2"]
# ///
"""Check exact coefficients and diagnose the analytically proved moving-spin tail."""

import json

import mpmath as mp

mp.mp.dps = 80


def poisson_seed(r, J):
    c = mp.cos(2 * mp.pi * J)
    return (1 - c) ** 2 * (1 - r**2) / (1 - 2 * r * c + r**2)


def poisson_transform_scaled(r, t, N, J):
    sigma = -mp.log(r)
    E = sigma * N**3 / (4 * mp.pi * t)
    c0 = (1 - r) * (3 - r) / 2
    c1 = -(1 - r) * (r**2 - 3 * r + 4) / 2
    Cr = (1 - r) ** 4 / (2 * r**2)
    scale = Cr * mp.sqrt(2 * mp.pi / (3 * sigma * N)) * mp.exp(-3 * sigma * N / 2)
    cutoff = int(mp.ceil(max(8 * N, N + 30 * mp.sqrt(N / sigma))))
    value = c0 / t * mp.exp(-2 * mp.pi * E / t)
    value += c1 / mp.sqrt(t**2 + 1) * mp.exp(-2 * mp.pi * t * E / (t**2 + 1)) * mp.cos(2 * mp.pi * J / (t**2 + 1))
    value += Cr * mp.fsum(
        mp.exp(-sigma * n - 2 * mp.pi * t * E / (t**2 + n**2))
        / mp.sqrt(t**2 + n**2)
        * mp.cos(2 * mp.pi * n * J / (t**2 + n**2))
        for n in range(2, cutoff + 1)
    )
    # Absolute bound: drop the Gaussian and use 1/sqrt(t^2+n^2) <= 1/n.
    tail = Cr * r ** (cutoff + 1) / ((cutoff + 1) * (1 - r))
    return E, value / scale, tail / scale


coefficient_error = mp.mpf(0)
for r in map(mp.mpf, ["0.2", "0.5", "0.8"]):
    c0 = (1 - r) * (3 - r) / 2
    c1 = -(1 - r) * (r**2 - 3 * r + 4) / 2
    Cr = (1 - r) ** 4 / (2 * r**2)
    for J in map(mp.mpf, ["0", "0.13", "0.5", "1"]):
        theta = 2 * mp.pi * J
        tail = mp.re((r * mp.exp(1j * theta)) ** 2 / (1 - r * mp.exp(1j * theta)))
        value = c0 + c1 * mp.cos(theta) + Cr * tail
        coefficient_error = max(coefficient_error, abs(value - poisson_seed(r, J)))
assert coefficient_error < mp.mpf("1e-70")


def I(A, z):
    return (mp.exp(2 * mp.pi * A / z) - mp.exp(2 * mp.pi * (A - 1) / z)) / mp.sqrt(z)


A, t = mp.mpf("2"), mp.mpf("0.7")
W = lambda p: mp.cosh(2 * mp.pi * mp.sqrt(2 * A) * p) - mp.cosh(2 * mp.pi * mp.sqrt(2 * (A - 1)) * p)
z = t - 1j
integral = mp.quad(
    lambda p: W(p) * mp.exp(-mp.pi * z * p**2),
    [-mp.inf, -16, -12, -8, -4, 0, 4, 8, 12, 16, mp.inf],
)
continuum_error = abs(integral - I(A, z)) / max(1, abs(I(A, z)))
assert continuum_error < mp.mpf("1e-60")
positive_vacuum = (I(A, t) ** 2 - abs(I(A, z)) ** 2) / 2
assert positive_vacuum > 0

diagnostic = []
for r, t in [(mp.mpf("0.2"), mp.mpf("0.4")), (mp.mpf("0.5"), mp.mpf(1)), (mp.mpf("0.8"), mp.mpf(2))]:
    for N in [30, 60, 120]:
        E, fixed, err1 = poisson_transform_scaled(r, t, mp.mpf(N), 0)
        _, moving, err2 = poisson_transform_scaled(r, t, mp.mpf(N), N // 2)
        assert E > N / 2
        assert fixed - err1 > 0
        assert moving + err2 < 0
        diagnostic.append({
            "r": str(r), "t": str(t), "N": N, "E": mp.nstr(E, 12),
            "moving_spin": N // 2,
            "fixed_spin_action_over_asymptotic": mp.nstr(fixed, 12),
            "moving_spin_action_over_positive_asymptotic": mp.nstr(moving, 12),
            "absolute_series_tail_over_asymptotic": mp.nstr(max(err1, err2), 5),
        })

heat_diagnostic = []
for A, t, sigma in [
    (mp.mpf(1), mp.mpf(1), mp.mpf(20)),
    (mp.mpf(2), mp.mpf("0.7"), mp.mpf(40)),
    (mp.mpf(5), mp.mpf(2), mp.mpf(40)),
]:
    assert sigma * t > 4 * mp.pi * A
    b = lambda n: mp.exp(-sigma * n**2)
    c0 = mp.mpf("1.5") - 2 * b(1) + b(2) / 2
    cn = lambda n: 3 * b(n) - 2 * (b(n - 1) + b(n + 1)) + (b(n - 2) + b(n + 2)) / 2
    for N in [10, 20, 40]:
        E = sigma * N**4 / (2 * mp.pi * t)
        J = N // 2
        cutoff = 4 * N
        weight = lambda n: cn(n) / mp.sqrt(t**2 + n**2) * mp.exp(-2 * mp.pi * t * E / (t**2 + n**2))
        weights = [(n, weight(n)) for n in range(2, cutoff + 1)]
        assert all(w > 0 for _, w in weights)
        total = mp.fsum(w for _, w in weights)
        finite = lambda j: c0 / t * mp.exp(-2 * mp.pi * E / t) + weight(1) * mp.cos(2 * mp.pi * j / (t**2 + 1))
        fixed = (total + finite(0)) / total
        moving = (mp.fsum(w * mp.cos(2 * mp.pi * n * J / (t**2 + n**2)) for n, w in weights) + finite(J)) / total
        tail = 8 * mp.exp(-sigma * (cutoff - 1) ** 2) / ((cutoff + 1) * (1 - mp.exp(-sigma * (2 * cutoff - 1))))
        assert fixed - tail / total > 0
        assert moving + tail / total < 0
        assert E > J
        heat_diagnostic.append({
            "A": str(A), "t": str(t), "sigma": str(sigma), "N": N,
            "swapping_margin_sigma_t_minus_4piA": mp.nstr(sigma * t - 4 * mp.pi * A, 12),
            "moving_spin": J, "E": mp.nstr(E, 12),
            "fixed_spin_action_over_positive_tail": mp.nstr(fixed, 12),
            "moving_spin_action_over_positive_tail": mp.nstr(moving, 12),
            "absolute_series_tail_over_positive_tail": mp.nstr(tail / total, 5),
        })

result = {
    "status": "PASS",
    "precision_decimal_digits": mp.mp.dps,
    "poisson_coefficient_identity_error_max": mp.nstr(coefficient_error, 8),
    "continuum_gaussian_integral_relative_error": mp.nstr(continuum_error, 8),
    "positive_sine_square_vacuum": mp.nstr(positive_vacuum, 12),
    "poisson_diagnostic": diagnostic,
    "heat_diagnostic": heat_diagnostic,
    "scope": "Coefficient and normalization checks plus tail-controlled finite numerical diagnostics. The global negative-tail conclusions rely on the analytic proofs in REPORT.md and heat-seed.md; no modular spectrum or new gap certificate is constructed.",
}
print(json.dumps(result, indent=2))
