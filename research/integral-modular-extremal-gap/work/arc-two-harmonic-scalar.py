"""Directed scalar certificate for the positive two-harmonic arc measure.

The analytic construction and its global inequalities are in arc-two-harmonic.md.
This new instance uses exact positive-series majorants and AGM bounds, without
shape quadrature, an angular grid, or execution of any earlier certificate.
"""
from __future__ import annotations

from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time

from flint import arb, ctx

ctx.prec = 256
started = time.monotonic()
BASE = Path(__file__).resolve().parent


def a(x):
    if isinstance(x, Q):
        return arb(x.numerator) / x.denominator
    return arb(x)


def agm(z):
    arithmetic, geometric = a(1), (1-z).sqrt()
    for _ in range(24):
        arithmetic, geometric = (
            (arithmetic+geometric)/2, (arithmetic*geometric).sqrt())
    return arithmetic.union(geometric)


def series_sum(x, degree):
    if degree == 0:
        return x/(1-x)
    if degree == 1:
        return x/(1-x)**2
    if degree == 2:
        return x*(1+x)/(1-x)**3
    if degree == 3:
        return x*(1+4*x+x*x)/(1-x)**4
    raise ValueError(degree)


# Positive coefficients of j(q)=q^-1+744+sum c_n q^n.
C = {1: 196884, 2: 21493760, 3: 864299970, 4: 20245856256}
circle = Q(1, 100)
E4_bound = 1+240*circle*(1+4*circle+circle**2)/(1-circle)**5
Dprod_lower = 1-24*circle/(1-circle)
assert E4_bound < 4 and Dprod_lower > Q(7, 10)
assert E4_bound**3/Dprod_lower < 100
# Cauchy therefore bounds every omitted c_n by 100*100^(n+1).


def B_bound(radius, pole, degree):
    assert 0 < pole < radius < circle
    finite = sum(C[n]*pole*radius*sum(
        Q(k+1)**degree*radius**k*pole**(n-1-k) for k in range(n))
        for n in C)
    x = 100*radius
    tail = 10000*pole/(1-pole/radius)*(
        series_sum(x, degree)-sum(Q(n)**degree*x**n for n in C))
    return finite+tail


def diagonal_bound(t, degree):
    x = 100*t
    finite = sum(Q(n)**degree*C[n]*t**(n+1) for n in C)
    tail = 100*x*(series_sum(x, degree) -
                  sum(Q(n)**degree*x**n for n in C))
    return finite+tail


T, S, R = Q(1, 20000), Q(1, 16384), Q(1, 400)
primary_B = [B_bound(S, T, degree) for degree in range(3)]
assert all(bound < Q(1, 1000) for bound in primary_B)
primary_log_second = (primary_B[2]/(1-primary_B[0]) +
                      primary_B[1]**2/(1-primary_B[0])**2)
assert primary_log_second < Q(1, 990)
assert series_sum(S, 3) < Q(1, 16000)
assert (1+Q(1, 128))**2/Q(1, 128) < 131
primary_modular_correction = 192*Q(131, 16000)+8*Q(131, 990)
assert primary_modular_correction < 3
diagonal_b = diagonal_bound(T, 1)
diagonal_H_error = (
    diagonal_bound(T, 2)+diagonal_bound(T, 1))/(1-diagonal_b)
assert diagonal_b < Q(1, 1000) and diagonal_H_error < 22*T
vacuum_B = [B_bound(R, T, degree) for degree in range(3)]
assert vacuum_B[0] < Q(1, 25)
assert vacuum_B[1] < Q(1, 20)
assert vacuum_B[2] < Q(9, 100)
L1, L2 = Q(5, 96), Q(889, 9216)

v, c, h = Q(8971, 10000), Q(779, 2500), Q(143, 625)
rho, epsilon = Q(999, 1000), Q(1, 10**8)
delta, N_bound = Q(6, 5)*epsilon, Q(303, 250000)
h0 = 1-h+h*c
n = c*(1-h+Q(3, 2)*h*c)
assert 0 < c < Q(1, 2) and Q(1, 5) < h < 1
assert h0 > 0 and n > 0
# This proves that the positive angular density decreases on its whole support.
assert 4*h*c < h0*(1+c)
density_max = 2*a(h0)*a(c).sqrt()/(arb.pi()*a(n))
assert density_max < a(Q(6, 5))

vv = a(v)
av, aw = agm(vv), agm(1-vv)
Kv, Kw = arb.pi()/(2*av), arb.pi()/(2*aw)
y = av/aw
mu = (1+y*y)/12
t = (-2*arb.pi()/y).exp()
p = a(rho)*t
r0 = p.sqrt()
A0 = r0/(1+r0)**2
kappa = 4*(2*vv-1)*Kw**2/arb.pi()**2
b = a(1)/24-arb.pi()**2/(48*(2*vv-1)*Kv**2)
e = 1-a(rho)
Jrho = ((1+a(rho))/(2*a(rho)) *
        ((a(h0)-a(h)*e*e/(2*a(rho))) *
         ((e*e+4*a(rho)*a(c)).sqrt()-e) + a(h*c)*e))
poisson_reward = Jrho/a(n)-1
denominator_lower = poisson_reward-kappa-22*t-2000*a(delta)
assert b > 0 and denominator_lower > 0
N_prefactor_upper = kappa*b/denominator_lower
assert 0 < N_prefactor_upper < a(N_bound)
assert kappa > a(Q(4, 5))
assert a(Q(1, 22000)) < p < t < a(T)
assert a(Q(629, 1000)) < y < a(Q(16, 25))
assert mu < a(Q(11632638, 10**8))

xmax = (-1+(1+3/a(h)).sqrt())/3
assert 0 < xmax < 1
M = (1+xmax)*(1-a(h)*xmax*xmax)
primary_net_upper = a(N_bound)*(
    2*M/(a(n)*A0)-45*(1-a(delta)))
assert primary_net_upper < a(Q(1996, 1000))

# Support and real-vacuum conditions use the entire retained arc.
theta_max = 2*a(c).sqrt().asin()
j_regular_upper = diagonal_bound(T, 0)/T
shape_real_lower = theta_max.cos()/p+744-a(j_regular_upper)
shape_modulus_upper = 1/p+744+a(j_regular_upper)
shape_distance_lower = (1-a(rho))/p*(1-a(diagonal_b))
assert theta_max < arb.pi()/2
assert shape_real_lower > 0
assert shape_modulus_upper < 22800
assert shape_distance_lower > 20
H_quarter_upper = Q(27, 64)**2+Q(22800, 4096)**2
assert H_quarter_upper < 32

# Vacuum inequality drops the nonpositive second-harmonic contribution.
y0, y1, pi_upper = Q(629, 1000), Q(16, 25), Q(22, 7)
assert arb.pi() < a(pi_upper)
assert (-2*arb.pi()*a(y1)/(a(y1)**2+a(Q(1, 4)))).exp() < a(R)
assert 2+2*(arb.pi()*a(y1)).cosh() < 10
lambda1_upper = N_bound/n
vacuum_terms = {
    "cusp_radial": 4*pi_upper*N_bound/y0**3,
    "cusp_angle": lambda1_upper*(
        2*pi_upper/y0**3+2*pi_upper**2/y0**4),
    "discriminant": 24*N_bound*(2*pi_upper/y0**2)**2*series_sum(R, 3),
    "root_map": 2*N_bound*(
        2*pi_upper/y0**3*L1+2*pi_upper**2/y0**4*L2),
    "central_cut": 2*N_bound*delta*(
        2*pi_upper/y0**3*rho/(1-rho) +
        2*pi_upper**2/y0**4*rho/(1-rho)**2),
}
vacuum_raw_upper = Q(5, 2)*sum(vacuum_terms.values(), Q(0))
assert vacuum_raw_upper < Q(197, 100)
negative_mass_coefficient = (
    2*a(20).log()-2*vv.log()+4*(1-vv).log() -
    16*a(2).log()-a(32).log())
assert negative_mass_coefficient < 0
negative_vacuum_gap = -vv.log()/4+a(N_bound)*negative_mass_coefficient
assert negative_vacuum_gap > a(Q(6, 1000))
mixing = vv*(1-vv)/(4*(vv*(1-vv)+2))
H_reflect = 1-vv/aw**2
scalar_primary_margin = mu-(a(Q(1, 8))+3*a(N_bound))*H_reflect
assert mixing < a(Q(1, 85))
assert scalar_primary_margin > a(Q(1, 10))

result = {
    "status": "PASS",
    "scope": __doc__.strip(),
    "parameter": {
        "v": str(v), "c": str(c), "h": str(h), "rho": str(rho),
        "epsilon": str(epsilon), "n": str(n), "h0": str(h0),
        "removed_probability_upper": str(delta),
        "N_prefactor_upper_rational": str(N_bound),
    },
    "scalar": {
        "reflected_coefficient": str(mu),
        "rational_upper": "11632638/100000000",
        "vacuum_height": str(y), "t": str(t), "p": str(p),
        "kappa": str(kappa), "b": str(b),
        "poisson_reward_per_mass": str(poisson_reward),
        "stationary_denominator_lower": str(denominator_lower.lower()),
        "N_prefactor_upper": str(N_prefactor_upper.upper()),
        "primary_angular_maximizer": str(xmax),
        "primary_shape_budget": str(M),
        "primary_net_upper": str(primary_net_upper.upper()),
        "vacuum_raw_upper": str(vacuum_raw_upper),
        "vacuum_raw_upper_decimal": str(a(vacuum_raw_upper)),
        "negative_vacuum_gap_lower": str(negative_vacuum_gap.lower()),
        "scalar_primary_margin_lower": str(scalar_primary_margin.lower()),
        "mixing": str(mixing),
    },
    "support": {
        "theta_endpoint": str(theta_max),
        "normalized_density_max": str(density_max.upper()),
        "density_decreasing_rational_margin": str(h0*(1+c)-4*h*c),
        "J_lower": str(shape_real_lower.lower()),
        "modulus_upper": str(shape_modulus_upper.upper()),
        "distance_to_jv_lower": str(shape_distance_lower.lower()),
        "H_at_quarter_upper": str(H_quarter_upper),
    },
    "full_series": {
        "coefficient_cauchy_radius": str(circle),
        "E4_upper": str(E4_bound), "D_over_q_lower": str(Dprod_lower),
        "c_n_upper_for_n_ge_5": "100*100^(n+1)",
        "j_positive_coefficient": C,
        "primary_q_upper": str(S),
        "primary_B": list(map(str, primary_B)),
        "primary_log_second_upper": str(primary_log_second),
        "primary_correction_per_mass_upper": str(primary_modular_correction),
        "diagonal_b_upper": str(diagonal_b),
        "diagonal_H_error_upper": str(diagonal_H_error),
        "vacuum_q_upper": str(R),
        "vacuum_B": list(map(str, vacuum_B)),
        "vacuum_log_derivative_upper": [str(L1), str(L2)],
    },
    "vacuum_term": {key: str(value) for key, value in vacuum_terms.items()},
    "global_domains": {
        "primary_radius": "(0,1/128]",
        "vacuum": "a neighborhood of the root preserving p<t_y",
        "negative_vacuum": "[0,v]",
        "shape": "the full truncated two-harmonic arc",
    },
    "proof_dependency": (
        "arc-two-harmonic.md; angular-contact-geometry.md; "
        "real-phase-relaxation.md; upper-relaxed-interface.md"),
    "shape_quadrature_used": False,
    "angular_grid_used": False,
    "whole_real_P_condition_used": False,
    "precision_bits": ctx.prec,
    "AGM_steps": 24,
    "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "seconds": time.monotonic()-started,
}
(BASE/"arc-two-harmonic-scalar.json").write_text(
    json.dumps(result, indent=2)+"\n")
print(json.dumps({"status": result["status"], **result["scalar"],
                  "seconds": result["seconds"]}, indent=2))
