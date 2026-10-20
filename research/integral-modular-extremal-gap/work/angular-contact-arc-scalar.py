"""Exact scalar and positive-series certificate for the equilibrium-arc measure.

The analytic measure, angular comparison, truncation argument, and passage to
finite rational atoms are proved in angular-contact-geometry.md.  This program
checks their explicit rational hypotheses, elliptic quantities, full q-series
majorants, and strict numerical margins.  It uses no shape quadrature or angular
grid, and executes no earlier certificate.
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
    arithmetic, geometric = a(1), (1 - z).sqrt()
    for _ in range(24):
        arithmetic, geometric = ((arithmetic + geometric) / 2,
                                 (arithmetic * geometric).sqrt())
    return arithmetic.union(geometric)


def S(x, d):
    if d == 0:
        return x / (1 - x)
    if d == 1:
        return x / (1 - x)**2
    if d == 2:
        return x * (1 + x) / (1 - x)**3
    if d == 3:
        return x * (1 + 4*x + x*x) / (1 - x)**4
    raise ValueError(d)


# j=q^-1+744+sum c_n q^n.  Its omitted coefficients are bounded on
# |q|=.01 using q*j=E4^3/prod(1-q^n)^24, a series with positive coefficients.
C = {1: 196884, 2: 21493760, 3: 864299970, 4: 20245856256}
circle = Q(1, 100)
E4_bound = 1 + 240 * circle * (1 + 4*circle + circle**2) / (1 - circle)**5
Dprod_lower = 1 - 24 * circle / (1 - circle)
assert E4_bound < 4 and Dprod_lower > Q(7, 10)
assert E4_bound**3 / Dprod_lower < 100
# Consequently c_n < 100*100^(n+1), including every omitted n>=5.


def B_bound(radius, pole, d):
    """Upper sum of (q*d/dq)^d B(q,p), valid |q|<=radius, |p|<=pole."""
    assert 0 < pole < radius < circle
    finite = sum(C[n] * pole * radius *
                 sum(Q(k+1)**d * radius**k * pole**(n-1-k) for k in range(n))
                 for n in C)
    x = 100 * radius
    tail = (10000 * pole / (1 - pole/radius) *
            (S(x, d) - sum(Q(n)**d * x**n for n in C)))
    return finite + tail


def diagonal_bound(t, d):
    """Upper sum of n^d c_n t^(n+1), with all omitted coefficients."""
    x = 100 * t
    finite = sum(Q(n)**d * C[n] * t**(n+1) for n in C)
    tail = 100 * x * (S(x, d) - sum(Q(n)**d * x**n for n in C))
    return finite + tail


T, primary_q_upper = Q(1, 20000), Q(1, 16384)
primary_B = [B_bound(primary_q_upper, T, d) for d in range(3)]
assert all(x < Q(1, 1000) for x in primary_B)
primary_log_second = (primary_B[2] / (1-primary_B[0]) +
                      primary_B[1]**2 / (1-primary_B[0])**2)
assert primary_log_second < Q(1, 990)
sigma_majorant = S(primary_q_upper, 3)
assert sigma_majorant < Q(1, 16000)
assert (1 + Q(1, 128))**2 / Q(1, 128) < 131
primary_correction_per_mass = 192 * Q(131, 16000) + 8 * Q(131, 990)
assert primary_correction_per_mass < 3

diagonal_b = diagonal_bound(T, 1)
diagonal_numerator = diagonal_bound(T, 2) + diagonal_bound(T, 1)
assert diagonal_b < Q(1, 1000)
assert diagonal_numerator / (1-diagonal_b) < 22*T

vacuum_Q_upper = Q(1, 400)
vacuum_B = [B_bound(vacuum_Q_upper, T, d) for d in range(3)]
assert vacuum_B[0] < Q(1, 25)
assert vacuum_B[1] < Q(1, 20)
assert vacuum_B[2] < Q(9, 100)
L1 = Q(5, 96)
L2 = Q(9, 96) + L1**2

v, aa, rho, epsilon = Q(8967, 10000), Q(321, 100), Q(999, 1000), Q(1, 10**8)
delta = Q(6, 5) * epsilon
N_bound = Q(1063, 10**6)
vv = a(v)
av, aw = agm(vv), agm(1-vv)
Kv, Kw = arb.pi()/(2*av), arb.pi()/(2*aw)
y = av / aw
mu = (1 + y**2) / 12
t = (-2*arb.pi()/y).exp()
q0 = a(rho) * t
r0 = q0.sqrt()
A0 = r0/(1+r0)**2
kappa = 4*(2*vv-1)*Kw**2 / arb.pi()**2
b = a(1)/24 - arb.pi()**2/(48*(2*vv-1)*Kv**2)
ip = (a(aa)*(1+a(rho))/(2*a(rho)) *
      (((1-a(rho))**2 + 4*a(rho)/a(aa)).sqrt() - (1-a(rho))) - 1)
stationary_denominator = ip-kappa-22*t-2000*a(delta)
assert stationary_denominator > 0
N_prefactor_upper = kappa*b/stationary_denominator
assert 0 < N_prefactor_upper < a(N_bound)
assert a(Q(1, 22000)) < q0 < t < a(T)
assert kappa > a(Q(4, 5))
assert a(Q(31, 50)) < y < a(Q(16, 25))
assert mu < a(Q(11638061, 10**8))
assert a(Q(1, 2)) < y < 1
assert (2*a(aa).sqrt()/arb.pi()) < a(Q(6, 5))

# The comparison is uniform for the full primary radius 0<r<=1/128.
primary_net_upper = a(N_bound) * (4*a(aa)/A0 - 45*(1-a(delta)))
assert primary_net_upper < a(Q(199, 100))

# The root arc is compact after the epsilon cut, lies in J>0, and is bounded.
theta_max = 2*(1/a(aa).sqrt()).asin()
j_regular_upper = diagonal_bound(T, 0) / T
shape_modulus_upper = 1/q0 + 744 + a(j_regular_upper)
shape_real_lower = theta_max.cos()/q0 + 744 - a(j_regular_upper)
shape_distance_lower = (1-a(rho))/q0 * (1-a(diagonal_b))
assert 0 < theta_max < arb.pi()/2
assert shape_real_lower > 0
assert shape_modulus_upper < 22800
assert shape_distance_lower > 20
# H_a(s) is quasiconvex on [0,1/4] for J>=0.  Its endpoint bound follows
# directly from |a|<=22800 and the exact formula at s=1/4.
H_quarter_upper = Q(27, 64)**2 + Q(22800, 4096)**2
assert H_quarter_upper < 32

# Global vacuum angular majorant.  The analytic proof restricts a neighborhood
# of the root so that q0<t_y, which is strict at the root since rho<1.
y0, y1, pi_upper = Q(31, 50), Q(16, 25), Q(22, 7)
assert arb.pi() < a(pi_upper)
assert (-2*arb.pi()*a(y1)/(a(y1)**2+a(Q(1,4)))).exp() < a(vacuum_Q_upper)
assert 2+2*(arb.pi()*a(y1)).cosh() < 10
lam = aa*N_bound
vacuum_terms = {
    "cusp_radial": 4*pi_upper*N_bound/y0**3,
    "cusp_angle": lam*(2*pi_upper/y0**3 + 2*pi_upper**2/y0**4),
    "discriminant": (24*N_bound*(2*pi_upper/y0**2)**2*vacuum_Q_upper*
                     (1+4*vacuum_Q_upper+vacuum_Q_upper**2)/(1-vacuum_Q_upper)**4),
    "root_map": 2*N_bound*((2*pi_upper/y0**3)*L1 + (2*pi_upper**2/y0**4)*L2),
    "central_cut": 2*N_bound*delta*((2*pi_upper/y0**3)*rho/(1-rho) +
                                    (2*pi_upper**2/y0**4)*rho/(1-rho)**2),
}
vacuum_raw_upper = Q(5, 2)*sum(vacuum_terms.values(), Q(0))
assert vacuum_raw_upper < Q(167, 100)

# Entire negative vacuum ray; no discretization of the real variable.
s = vv*(1-vv)
negative_mass_coefficient = (2*a(20).log()-2*vv.log()+4*(1-vv).log() -
                             16*a(2).log()-a(32).log())
assert negative_mass_coefficient < 0
negative_vacuum_gap = -vv.log()/4 + a(N_bound)*negative_mass_coefficient
assert negative_vacuum_gap > a(Q(8, 1000))

mixing = vv*(1-vv)/(4*(vv*(1-vv)+2))
H_reflect = 1-vv/aw**2
scalar_primary_margin = mu-(a(Q(1,8))+3*a(N_bound))*H_reflect
assert mixing < a(Q(1,85))
assert scalar_primary_margin > a(Q(1,10))

result = {
    "status": "PASS",
    "scope": __doc__.strip(),
    "parameter": {"v": str(v), "a": str(aa), "rho": str(rho), "epsilon": str(epsilon),
                  "removed_probability_upper": str(delta), "N_prefactor_upper_rational": str(N_bound)},
    "scalar": {"reflected_coefficient": str(mu), "rational_upper": "11638061/100000000",
               "vacuum_height": str(y), "t": str(t), "q0": str(q0), "kappa": str(kappa),
               "b": str(b), "poisson_reward_per_mass": str(ip),
               "stationary_denominator_lower": str(stationary_denominator.lower()),
               "N_prefactor_upper": str(N_prefactor_upper.upper()),
               "primary_net_upper": str(primary_net_upper.upper()),
               "vacuum_raw_upper": str(vacuum_raw_upper),
               "vacuum_raw_upper_decimal": str(a(vacuum_raw_upper)),
               "negative_vacuum_gap_lower": str(negative_vacuum_gap.lower()),
               "scalar_primary_margin_lower": str(scalar_primary_margin.lower()),
               "mixing": str(mixing)},
    "support": {"theta_endpoint": str(theta_max), "J_lower": str(shape_real_lower.lower()),
                "modulus_upper": str(shape_modulus_upper.upper()),
                "distance_to_jv_lower": str(shape_distance_lower.lower()),
                "H_at_quarter_upper": str(H_quarter_upper)},
    "full_series": {"coefficient_cauchy_radius": str(circle),
                    "E4_upper": str(E4_bound), "D_over_q_lower": str(Dprod_lower),
                    "c_n_upper_for_n_ge_5": "100*100^(n+1)",
                    "j_positive_coefficient": C,
                    "primary_q_upper": str(primary_q_upper), "primary_B": list(map(str, primary_B)),
                    "primary_log_second_upper": str(primary_log_second),
                    "primary_sigma_upper": str(sigma_majorant),
                    "primary_correction_per_mass_upper": str(primary_correction_per_mass),
                    "diagonal_b_upper": str(diagonal_b),
                    "diagonal_H_error_upper": str(diagonal_numerator/(1-diagonal_b)),
                    "vacuum_q_upper": str(vacuum_Q_upper), "vacuum_B": list(map(str, vacuum_B)),
                    "vacuum_log_derivative_upper": [str(L1), str(L2)]},
    "vacuum_term": {k: str(v) for k, v in vacuum_terms.items()},
    "global_domains": {"primary_radius": "(0,1/128]", "vacuum": "a neighborhood of the root with q0<t_y",
                       "negative_vacuum": "[0,v]", "shape": "the full truncated continuum arc"},
    "proof_dependency": "angular-contact-geometry.md; real-phase-relaxation.md; upper-relaxed-interface.md",
    "shape_quadrature_used": False,
    "angular_grid_used": False,
    "whole_real_P_condition_used": False,
    "precision_bits": ctx.prec,
    "AGM_steps": 24,
    "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "seconds": time.monotonic()-started,
}
(BASE / "angular-contact-arc-scalar.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"status": result["status"], **result["scalar"],
                  "seconds": result["seconds"]}, indent=2))
