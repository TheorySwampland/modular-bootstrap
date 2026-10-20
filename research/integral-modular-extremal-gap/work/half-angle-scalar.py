"""Directed full-modular certificate for a positive half-angle equilibrium.

The exact density, its monotone central cut, the whole-radius primary bound,
the vacuum bound, and the averaged real-vacuum estimate are proved in
half-angle.md and half-angle-vacuum.md. This producer runs no older certificate.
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
    if isinstance(value, Q):
        return arb(value.numerator)/value.denominator
    return arb(value)


def KE(value):
    z = acb(value)
    k, e = z.elliptic_k(), z.elliptic_e()
    assert k.imag.is_zero() and e.imag.is_zero()
    return k.real, e.real


def geometric_moment(x, degree):
    if degree == 0:
        return x/(1-x)
    if degree == 1:
        return x/(1-x)**2
    if degree == 2:
        return x*(1+x)/(1-x)**3
    if degree == 3:
        return x*(1+4*x+x*x)/(1-x)**4
    raise ValueError(degree)


# An infinite positive-series majorant, checked here for this new construction.
C = {1: 196884, 2: 21493760, 3: 864299970, 4: 20245856256}
circle = Q(1, 100)
E4_bound = 1+240*circle*(1+4*circle+circle**2)/(1-circle)**5
Dprod_lower = 1-24*circle/(1-circle)
assert E4_bound < 4 and Dprod_lower > Q(7, 10)
assert E4_bound**3/Dprod_lower < 100


def B_bound(radius, pole, degree):
    assert 0 < pole < radius < circle
    finite = sum(C[n]*pole*radius*sum(
        Q(k+1)**degree*radius**k*pole**(n-1-k) for k in range(n))
        for n in C)
    x = 100*radius
    tail = 10000*pole/(1-pole/radius)*(
        geometric_moment(x, degree) -
        sum(Q(n)**degree*x**n for n in C))
    return finite+tail


def diagonal_bound(t, degree):
    x = 100*t
    finite = sum(Q(n)**degree*C[n]*t**(n+1) for n in C)
    tail = 100*x*(geometric_moment(x, degree) -
                  sum(Q(n)**degree*x**n for n in C))
    return finite+tail


T, S, R = Q(1, 20000), Q(1, 16384), Q(1, 400)
primary_B = [B_bound(S, T, k) for k in range(3)]
assert primary_B[0] < Q(1, 1000)
primary_log_second = (
    primary_B[2]/(1-primary_B[0]) +
    primary_B[1]**2/(1-primary_B[0])**2)
primary_normalization = (1+Q(1, 128))**2/Q(1, 128)
# Every underlying radial series has positive powers, so the normalized
# correction is increasing up to r=1/128; see the analytic proof.
primary_correction = (
    192*primary_normalization*geometric_moment(S, 3) +
    8*primary_normalization*primary_log_second)
assert primary_correction < 3
diagonal_b = diagonal_bound(T, 1)
diagonal_H_error = (
    diagonal_bound(T, 2)+diagonal_bound(T, 1))/(1-diagonal_b)
assert diagonal_b < Q(1, 1000) and diagonal_H_error < 22*T
vacuum_B = [B_bound(R, T, k) for k in range(3)]
assert vacuum_B[0] < Q(1, 25)
assert vacuum_B[1] < Q(1, 20)
assert vacuum_B[2] < Q(9, 100)
ell1, ell2 = Q(5, 96), Q(889, 9216)

v, m = Q(179433, 200000), Q(7789, 25000)
rho, epsilon = Q(999999, 1000000), Q(1, 10**20)
delta = Q(6, 5)*epsilon
vv, mm, rr = a(v), a(m), a(rho)
Kv, _ = KE(vv)
Kw, _ = KE(1-vv)
Km, Em = KE(mm)
y = Kw/Kv
mu = (1+y*y)/12
t = (-2*arb.pi()/y).exp()
p = rr*t
r0 = p.sqrt()
A0 = r0/(1+r0)**2
kappa = 4*(2*vv-1)*Kw**2/arb.pi()**2
b = a(1)/24-arb.pi()**2/(48*(2*vv-1)*Kv**2)
n = (Km-Em)/arb.pi()
d = (1-rr)/(2*rr.sqrt())
Pi = acb.elliptic_pi(acb(-mm/d**2), acb(mm))
assert Pi.imag.is_zero()
Jrho = ((1+rr)/(2*arb.pi()*rr.sqrt()) *
        (d*d+mm).sqrt()*(Km-Pi.real))
density_max = mm.sqrt()*Km/(arb.pi()**2*n)
assert density_max < a(Q(6, 5))
assert 0 < m < Q(1, 2)
assert b > 0 and kappa > a(Q(4, 5))
assert a(Q(1, 22000)) < p < t < a(T)
assert a(Q(629, 1000)) < y < a(Q(16, 25))

# The density is decreasing analytically for every 0<m<1. The cut has
# probability at most delta and its stationary reward is below Poisson_max.
poisson_max = (1+rho)/(1-rho)
denominator_Q = Jrho-(1+kappa)*n-22*t*n-a(poisson_max*delta)*n
assert denominator_Q > 0
Q_upper = kappa*b/denominator_Q
N_upper = Q_upper*n
assert Q_upper < a(Q(7, 500))
assert N_upper < a(Q(1, 800))
primary_net_upper = Q_upper*(
    1/A0-(48-a(primary_correction))*n*(1-a(delta)))

# Support bounds and a positive width hold on the entire retained root arc.
theta_max = 2*mm.sqrt().asin()
j_regular_upper = diagonal_bound(T, 0)/T
shape_real_lower = theta_max.cos()/p+744-a(j_regular_upper)
shape_modulus_upper = 1/p+744+a(j_regular_upper)
shape_width_lower = a(epsilon).sin()/p*(1-a(diagonal_b))
shape_distance_lower = (1-rr)/p*(1-a(diagonal_b))
assert theta_max < arb.pi()/2
assert shape_real_lower > 0 and shape_modulus_upper < 22800
assert shape_width_lower > 0 and shape_distance_lower > 0
H_quarter_upper = Q(27, 64)**2+Q(22800, 4096)**2
assert H_quarter_upper < 32

# Entire negative real-vacuum estimate using the mean logarithmic root
# distance. The angular density <=6/5 gives integral log|1-rho e^i theta|
# >=-2 N_*; it avoids a minimum-distance penalty as rho approaches one.
assert rho > Q(99, 100)
chord_log_integral_lower = (
    a(Q(6, 5))*arb.pi()/2*(rr.log()/2-1))
assert chord_log_integral_lower > -2
negative_mass_coefficient = (
    -2*p.log()+2*(1-a(diagonal_b)).log() -
    2*vv.log()+4*(1-vv).log()-16*a(2).log()-a(32).log())
assert negative_mass_coefficient < 0
negative_vacuum_gap = -vv.log()/4+N_upper*(negative_mass_coefficient-4)

# The half-angle field admits P_s C(psi)-P_rho C(0)
# <=L/pi+psi^2/8 for s=rho exp(-L). Retain all modular and cut terms.
y0, y1, pi_upper = Q(629, 1000), Q(16, 25), Q(22, 7)
assert arb.pi() < a(pi_upper)
assert (-2*arb.pi()*a(y1)/(a(y1)**2+a(Q(1, 4)))).exp() < a(R)
assert 2+2*(arb.pi()*a(y1)).cosh() < 10
vacuum_terms = {
    "cusp_radial": 4*a(pi_upper)*N_upper/a(y0**3),
    "half_angle_field": Q_upper*a(
        2/y0**3+pi_upper**2/(2*y0**4)),
    "discriminant": N_upper*a(
        24*(2*pi_upper/y0**2)**2*geometric_moment(R, 3)),
    "root_map": 2*N_upper*a(
        2*pi_upper/y0**3*ell1+2*pi_upper**2/y0**4*ell2),
    "central_cut": 2*N_upper*a(delta*(
        2*pi_upper/y0**3*rho/(1-rho) +
        2*pi_upper**2/y0**4*rho/(1-rho)**2)),
}
vacuum_raw_upper = a(Q(5, 2))*sum(vacuum_terms.values(), a(0))
mixing = vv*(1-vv)/(4*(vv*(1-vv)+2))
H_reflect = 1-4*vv*Kw**2/arb.pi()**2
scalar_primary_margin = mu-(a(Q(1, 8))+3*N_upper)*H_reflect

conditions = {
    "primary": bool(primary_net_upper < 2),
    "vacuum": bool(vacuum_raw_upper < 2),
    "negative_vacuum": bool(negative_vacuum_gap > 0),
    "negative_primary": bool(scalar_primary_margin > 0),
    "mixing": bool(mixing < a(Q(1, 85))),
}
result = {
    "status": "PASS" if all(conditions.values()) else "FAIL_NEW_INSTANCE",
    "scope": __doc__.strip(),
    "condition": conditions,
    "parameter": {
        "v": str(v), "m": str(m), "rho": str(rho),
        "epsilon": str(epsilon), "removed_probability_upper": str(delta),
    },
    "scalar": {
        "reflected_coefficient": str(mu),
        "vacuum_height": str(y), "t": str(t), "p": str(p),
        "kappa": str(kappa), "b": str(b), "n": str(n),
        "finite_rho_poisson_per_Q": str(Jrho),
        "stationary_denominator_per_Q_lower": str(denominator_Q.lower()),
        "Q_prefactor_upper": str(Q_upper.upper()),
        "N_prefactor_upper": str(N_upper.upper()),
        "primary_net_upper": str(primary_net_upper.upper()),
        "vacuum_raw_upper": str(vacuum_raw_upper.upper()),
        "negative_vacuum_gap_lower": str(negative_vacuum_gap.lower()),
        "negative_primary_margin_lower": str(scalar_primary_margin.lower()),
        "mixing": str(mixing),
    },
    "support": {
        "theta_endpoint": str(theta_max),
        "normalized_density_max": str(density_max.upper()),
        "J_lower": str(shape_real_lower.lower()),
        "modulus_upper": str(shape_modulus_upper.upper()),
        "B_lower": str(shape_width_lower.lower()),
        "distance_to_jv_lower": str(shape_distance_lower.lower()),
        "chord_log_average_lower_per_prefactor": str(chord_log_integral_lower),
    },
    "full_series": {
        "coefficient_cauchy_radius": str(circle),
        "E4_upper": str(E4_bound), "D_over_q_lower": str(Dprod_lower),
        "c_n_upper_for_n_ge_5": "100*100^(n+1)",
        "j_positive_coefficient": C,
        "primary_q_upper": str(S),
        "primary_B": list(map(str, primary_B)),
        "primary_log_second_upper": str(primary_log_second),
        "primary_correction_per_mass_upper": str(primary_correction),
        "primary_correction_per_mass_decimal": str(a(primary_correction)),
        "diagonal_b_upper": str(diagonal_b),
        "diagonal_H_error_upper": str(diagonal_H_error),
        "vacuum_q_upper": str(R), "vacuum_B": list(map(str, vacuum_B)),
        "vacuum_log_derivative_upper": [str(ell1), str(ell2)],
    },
    "vacuum_term": {key: str(value.upper()) for key, value in vacuum_terms.items()},
    "global_domains": {
        "primary_radius": "(0,1/128]",
        "vacuum": "a neighborhood of the root preserving p<t_y",
        "negative_vacuum": "[0,v]",
        "shape": "the full truncated positive half-angle arc",
    },
    "full_modular_correction_included": True,
    "shape_quadrature_used": False,
    "angular_grid_used": False,
    "whole_real_P_condition_used": False,
    "precision_bits": ctx.prec,
    "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "seconds": time.monotonic()-started,
}
(BASE/"half-angle-scalar.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"status": result["status"], **result["scalar"],
                  "condition": conditions, "seconds": result["seconds"]}, indent=2))
assert result["status"] == "PASS"
