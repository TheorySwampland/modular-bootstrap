"""One new directed instance of the compensated half-angle equilibrium.

The density and its exact first-harmonic cancellation are proved in
half-angle-compensation.md. This self-contained producer executes no older
certificate, performs no angular grid or shape quadrature, and scans no
parameter. The full modular primary, vacuum, and real-phase terms remain.
"""
from __future__ import annotations

from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time

from flint import acb, arb, ctx

ctx.prec = 256
started = time.monotonic()
BASE = Path(__file__).resolve().parent


def a(value):
    return arb(value.numerator) / value.denominator if isinstance(value, Q) else arb(value)


def KE(value):
    z = acb(value)
    k, e = z.elliptic_k(), z.elliptic_e()
    assert k.imag.is_zero() and e.imag.is_zero()
    return k.real, e.real


def moment(x, degree):
    return [
        x / (1 - x),
        x / (1 - x)**2,
        x * (1 + x) / (1 - x)**3,
        x * (1 + 4 * x + x * x) / (1 - x)**4,
    ][degree]


C = {1: 196884, 2: 21493760, 3: 864299970, 4: 20245856256}
circle = Q(1, 100)
E4_upper = 1 + 240 * circle * (1 + 4 * circle + circle**2) / (1 - circle)**5
D_over_q_lower = 1 - 24 * circle / (1 - circle)
assert E4_upper < 4 and D_over_q_lower > Q(7, 10)
assert E4_upper**3 / D_over_q_lower < 100


def B_bound(radius, pole, degree):
    assert 0 < pole < radius < circle
    finite = sum(
        C[n] * pole * radius * sum(
            Q(k + 1)**degree * radius**k * pole**(n - 1 - k)
            for k in range(n)
        )
        for n in C
    )
    x = 100 * radius
    tail = 10000 * pole / (1 - pole / radius) * (
        moment(x, degree) - sum(Q(n)**degree * x**n for n in C)
    )
    return finite + tail


def diagonal_bound(radius, degree):
    x = 100 * radius
    finite = sum(Q(n)**degree * C[n] * radius**(n + 1) for n in C)
    tail = 100 * x * (moment(x, degree) - sum(Q(n)**degree * x**n for n in C))
    return finite + tail


# All parameters are fixed before this sole new instance is evaluated.
v, m, h = Q(89717, 100000), Q(7789, 25000), Q(11, 40000)
rho, epsilon = Q(999999, 1000000), Q(1, 10**20)
delta = Q(6, 5) * epsilon
P, T, radial_upper, vacuum_q_upper = Q(23, 500000), Q(1, 20000), Q(1, 128), Q(1, 400)
S = radial_upper**2

primary_B = [B_bound(S, P, k) for k in range(3)]
ell2_primary = primary_B[2] / (1 - primary_B[0]) + primary_B[1]**2 / (1 - primary_B[0])**2
first_four = sum(C[n] * P**n for n in C)
tail_second = ell2_primary - S * first_four
assert 0 < tail_second < ell2_primary
radial_normalization = (1 + radial_upper)**2 / radial_upper
primary_remainder = (
    192 * radial_normalization * (moment(S, 3) - S)
    + 8 * radial_normalization * tail_second
)
assert 0 < primary_remainder < 1
regular_j_upper = diagonal_bound(P, 0) / P
diagonal_b = diagonal_bound(T, 1)
diagonal_H_error = (
    diagonal_bound(T, 2) + diagonal_bound(T, 1)
) / (1 - diagonal_b)
assert diagonal_b < Q(1, 1000) and diagonal_H_error < 22 * T

vacuum_B = [B_bound(vacuum_q_upper, T, k) for k in range(3)]
assert vacuum_B[0] < Q(1, 25)
assert vacuum_B[1] < Q(1, 20)
assert vacuum_B[2] < Q(9, 100)
ell1, ell2 = Q(5, 96), Q(889, 9216)

vv, mm, hh, rr = map(a, (v, m, h, rho))
Kv, _ = KE(vv)
Kw, _ = KE(1 - vv)
Km, Em = KE(mm)
y = Kw / Kv
mu = (1 + y * y) / 12
t = (-2 * arb.pi() / y).exp()
p = rr * t
r0 = p.sqrt()
A0 = r0 / (1 + r0)**2
kappa = 4 * (2 * vv - 1) * Kw**2 / arb.pi()**2
b = a(1) / 24 - arb.pi()**2 / (48 * (2 * vv - 1) * Kv**2)
n_half = (Km - Em) / arb.pi()
n = n_half - hh * mm
d = (1 - rr) / (2 * rr.sqrt())
Pi = acb.elliptic_pi(acb(-mm / d**2), acb(mm))
assert Pi.imag.is_zero()
J_half = (
    (1 + rr) / (2 * arb.pi() * rr.sqrt())
    * (d * d + mm).sqrt() * (Km - Pi.real)
)
J_cosine = (1 + rr) / rr.sqrt() * ((d * d + mm).sqrt() - d)
J = J_half - hh * J_cosine
density_max = mm.sqrt() * (Km - 2 * arb.pi() * hh) / (arb.pi()**2 * n)

# Analytic positivity, monotonicity, cancellation, and outer-radius hypotheses.
assert 0 < h < (1 - m) / (4 * (1 + m))
assert n > 0 and density_max < a(Q(6, 5))
assert 0 < m < Q(1, 2)
assert b > 0 and kappa > a(Q(4, 5))
assert a(Q(1, 22000)) < p < a(P) < a(T)
assert r0 < a(radial_upper)
assert a(Q(629, 1000)) < y < a(Q(16, 25))
cancellation_requirement = a(P * (48 + 2 * regular_j_upper)) * n
cancellation_margin = hh - cancellation_requirement
assert cancellation_margin > 0
outer_radial_ratio = 4 * hh * (1 + a(radial_upper))**2 * (
    a(radial_upper) / r0 + r0 / a(radial_upper)
)
assert outer_radial_ratio < 1
assert 1 + kappa - 22 * t > 0

poisson_max = (1 + rho) / (1 - rho)
denominator = J - (1 + kappa + 22 * t + a(poisson_max * delta)) * n
assert denominator > 0
Q_upper = kappa * b / denominator
N_upper = Q_upper * n
primary_net = Q_upper * (
    1 / A0 - (48 - a(primary_remainder)) * n * (1 - a(delta))
)
assert Q_upper < a(Q(7, 500)) and N_upper < a(Q(1, 800))

# Same root arc and positive central cut; the altered density stays positive.
theta_max = 2 * mm.sqrt().asin()
shape_real_lower = theta_max.cos() / p + 744 - a(diagonal_bound(T, 0) / T)
shape_modulus_upper = 1 / p + 744 + a(diagonal_bound(T, 0) / T)
shape_width_lower = a(epsilon).sin() / p * (1 - a(diagonal_b))
shape_distance_lower = (1 - rr) / p * (1 - a(diagonal_b))
assert theta_max < arb.pi() / 2
assert shape_real_lower > 0 and shape_modulus_upper < 22800
assert shape_width_lower > 0 and shape_distance_lower > 0
assert Q(27, 64)**2 + Q(22800, 4096)**2 < 32

# The normalized density bound controls the entire real interval after cutting.
chord_average = a(Q(6, 5)) * arb.pi() / 2 * (rr.log() / 2 - 1)
assert chord_average > -2
negative_coefficient = (
    -2 * p.log() + 2 * (1 - a(diagonal_b)).log()
    - 2 * vv.log() + 4 * (1 - vv).log()
    - 16 * a(2).log() - a(32).log()
)
assert negative_coefficient < 0
negative_vacuum = -vv.log() / 4 + N_upper * (negative_coefficient - 4)

# The compensation adds -Q*h*(rho-s*cos(psi)) <= 0 to the full vacuum estimate.
y0, y1, pi_upper = Q(629, 1000), Q(16, 25), Q(22, 7)
assert arb.pi() < a(pi_upper)
assert (-2 * arb.pi() * a(y1) / (a(y1)**2 + a(Q(1, 4)))).exp() < a(vacuum_q_upper)
assert 2 + 2 * (arb.pi() * a(y1)).cosh() < 10
vacuum_terms = {
    "exterior_radial": N_upper * a(4 * pi_upper / y0**3),
    "half_angle_field": Q_upper * a(2 / y0**3 + pi_upper**2 / (2 * y0**4)),
    "discriminant": N_upper * a(
        24 * (2 * pi_upper / y0**2)**2 * moment(vacuum_q_upper, 3)
    ),
    "root_map": 2 * N_upper * a(
        2 * pi_upper / y0**3 * ell1 + 2 * pi_upper**2 / y0**4 * ell2
    ),
    "central_cut": 2 * N_upper * a(delta * (
        2 * pi_upper / y0**3 * rho / (1 - rho)
        + 2 * pi_upper**2 / y0**4 * rho / (1 - rho)**2
    )),
}
vacuum_raw = a(Q(5, 2)) * sum(vacuum_terms.values(), a(0))
mixing = vv * (1 - vv) / (4 * (vv * (1 - vv) + 2))
negative_primary = mu - (a(Q(1, 8)) + 3 * N_upper) * (
    1 - 4 * vv * Kw**2 / arb.pi()**2
)

condition = {
    "primary": bool(primary_net < 2),
    "vacuum": bool(vacuum_raw < 2),
    "negative_vacuum": bool(negative_vacuum > 0),
    "negative_primary": bool(negative_primary > 0),
    "mixing": bool(mixing < a(Q(1, 85))),
    "improves_previous_coefficient": bool(mu < a(Q(11631756, 10**8))),
}
result = {
    "status": "PASS" if all(condition.values()) else "FAIL_NEW_INSTANCE",
    "scope": __doc__.strip(),
    "condition": condition,
    "parameter": {
        "v": str(v), "m": str(m), "h": str(h), "rho": str(rho),
        "epsilon": str(epsilon), "removed_probability_upper": str(delta),
        "root_nome_upper": str(P),
    },
    "scalar": {
        "reflected_coefficient": str(mu), "vacuum_height": str(y),
        "t": str(t), "p": str(p), "kappa": str(kappa), "b": str(b),
        "half_angle_mass_per_Q": str(n_half), "compensated_mass_per_Q": str(n),
        "half_angle_Poisson_per_Q": str(J_half), "cosine_Poisson_per_unit": str(J_cosine),
        "compensated_Poisson_per_Q": str(J),
        "stationary_denominator_lower": str(denominator.lower()),
        "Q_upper": str(Q_upper.upper()), "N_upper": str(N_upper.upper()),
        "primary_net_upper": str(primary_net.upper()),
        "vacuum_raw_upper": str(vacuum_raw.upper()),
        "negative_vacuum_gap_lower": str(negative_vacuum.lower()),
        "negative_primary_margin_lower": str(negative_primary.lower()),
        "mixing": str(mixing),
    },
    "compensation": {
        "condition": "h >= P*(n(m)-h*m)*(48+2*sum(c_n*P^n))",
        "required_h_upper": str(cancellation_requirement.upper()),
        "cancellation_margin_lower": str(cancellation_margin.lower()),
        "outer_radial_ratio_upper": str(outer_radial_ratio.upper()),
        "primary_remainder_per_mass_exact": str(primary_remainder),
        "primary_remainder_per_mass_decimal": str(a(primary_remainder)),
        "normalized_density_max": str(density_max.upper()),
    },
    "support": {
        "theta_endpoint": str(theta_max), "J_lower": str(shape_real_lower.lower()),
        "modulus_upper": str(shape_modulus_upper.upper()),
        "B_lower": str(shape_width_lower.lower()),
        "distance_to_jv_lower": str(shape_distance_lower.lower()),
        "chord_log_average_lower": str(chord_average.lower()),
    },
    "full_series": {
        "coefficient_cauchy_radius": str(circle),
        "E4_upper": str(E4_upper), "D_over_q_lower": str(D_over_q_lower),
        "c_n_upper_for_n_ge_5": "100*100^(n+1)",
        "j_positive_coefficient": C,
        "primary_q_upper": str(S), "primary_B": list(map(str, primary_B)),
        "primary_log_second_upper": str(ell2_primary),
        "primary_first_four_coefficient_sum": str(first_four),
        "primary_remaining_log_second_upper": str(tail_second),
        "regular_j_upper_at_P": str(regular_j_upper),
        "diagonal_b_upper": str(diagonal_b), "diagonal_H_error_upper": str(diagonal_H_error),
        "vacuum_q_upper": str(vacuum_q_upper), "vacuum_B": list(map(str, vacuum_B)),
        "vacuum_log_derivative_upper": [str(ell1), str(ell2)],
    },
    "vacuum_term": {key: str(value.upper()) for key, value in vacuum_terms.items()},
    "global_domains": {
        "primary_radius": "(0,1/128]",
        "vacuum": "a neighborhood of the exact root preserving p<t_y",
        "negative_vacuum": "[0,v]",
        "shape": "the full truncated compensated half-angle arc",
    },
    "full_modular_correction_included": True,
    "old_certificate_executed": False, "parameter_scan_used": False,
    "shape_quadrature_used": False, "angular_grid_used": False,
    "whole_real_P_condition_used": False,
    "precision_bits": ctx.prec,
    "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "seconds": time.monotonic() - started,
}
(BASE / "half-angle-compensation-scalar.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], **result["scalar"], "condition": condition}, indent=2))
assert result["status"] == "PASS"
