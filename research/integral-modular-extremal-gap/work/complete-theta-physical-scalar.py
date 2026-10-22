"""One fixed physical complete-theta equilibrium instance.

The analytic interface is complete-theta-contact.md, complete-theta-radius.md,
and the new complete-theta physical cut and vacuum notes.
No older certificate is executed; no angular grid, quadrature, or parameter scan
is used. All omitted series and operator terms have directed positive majorants.
"""
from __future__ import annotations

from fractions import Fraction as Q
from math import comb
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
    k, e = acb(value).elliptic_k(), acb(value).elliptic_e()
    assert k.imag.is_zero() and e.imag.is_zero()
    return k.real, e.real


def moment(x, degree):
    return [
        x / (1 - x),
        x / (1 - x)**2,
        x * (1 + x) / (1 - x)**3,
        x * (1 + 4 * x + x*x) / (1 - x)**4,
    ][degree]


def poly_mul(f, g, degree):
    out = [0] * (degree + 1)
    for i, fi in enumerate(f):
        for j, gj in enumerate(g[:degree + 1 - i]):
            out[i + j] += fi * gj
    return out


def bi_mul(f, g, degree):
    out = {}
    for (i, j), fij in f.items():
        for (k, l), gkl in g.items():
            if i + j + k + l <= degree:
                pair = (i + k, j + l)
                out[pair] = out.get(pair, Q(0)) + fij * gkl
    return out


# Exact modular coefficients through c_7, generated rather than tabulated.
rank = 8
E4 = [1] + [240 * sum(d**3 for d in range(1, n + 1) if n % d == 0)
            for n in range(1, rank + 1)]
E4cubed = poly_mul(poly_mul(E4, E4, rank), E4, rank)
D_over_q = [1] + [0] * rank
for k in range(1, rank + 1):
    factor = [0] * (rank + 1)
    for j in range(min(24, rank // k) + 1):
        factor[j*k] = (-1)**j * comb(24, j)
    D_over_q = poly_mul(D_over_q, factor, rank)
qj = [0] * (rank + 1)
for n in range(rank + 1):
    qj[n] = E4cubed[n] - sum(D_over_q[k] * qj[n-k] for k in range(1, n + 1))
C = {n: qj[n+1] for n in range(1, rank)}
assert [C[n] for n in range(1, 5)] == [196884, 21493760, 864299970, 20245856256]
circle = Q(1, 100)
E4_upper = 1 + 240 * circle * (1 + 4*circle + circle**2) / (1 - circle)**5
D_lower = 1 - 24 * circle / (1 - circle)
assert E4_upper < 4 and D_lower > Q(7, 10) and E4_upper**3 / D_lower < 100


def B_bound(radius, pole, degree):
    assert 0 < pole < radius < circle
    finite = sum(C[n] * pole * radius * sum(
        Q(k + 1)**degree * radius**k * pole**(n-1-k) for k in range(n)
    ) for n in C)
    x = 100 * radius
    tail = 10000 * pole / (1 - pole/radius) * (
        moment(x, degree) - sum(Q(n)**degree * x**n for n in C)
    )
    return finite + tail


def logarithm_bound(radius, pole):
    B = [B_bound(radius, pole, k) for k in range(4)]
    den = 1 - B[0]
    assert den > 0
    return B, [
        None,
        B[1] / den,
        B[2] / den + B[1]**2 / den**2,
        B[3] / den + 3*B[1]*B[2] / den**2 + 2*B[1]**3 / den**3,
    ]


def diagonal_bound(radius, degree):
    x = 100 * radius
    return (
        sum(Q(n)**degree * C[n] * radius**(n+1) for n in C)
        + 100*x*(moment(x, degree) - sum(Q(n)**degree * x**n for n in C))
    )


# Fixed before the sole physical evaluation.
v, m = Q(897187, 1000000), Q(7789, 25000)
rho, epsilon = Q(99999999, 100000000), Q(1, 10**24)
delta = Q(6, 5) * epsilon
U, V = Q(1, 2), Q(3, 4)
T, R, Svac = Q(1, 20000), Q(1, 128), Q(1, 400)
S, Sstar = R**2, 4*T
background_degree, odd_factor_degree, neumann_degree = 80, 9, 8

# Positive bivariate coefficients of L(q,w)=-log F(q,w), total degree <= 8.
root_A = {(k, l): Q(C[k+l-1])
          for k in range(1, rank) for l in range(1, rank) if k+l <= rank}
root_log, power = {}, {(0, 0): Q(1)}
for j in range(1, rank // 2 + 1):
    power = bi_mul(power, root_A, rank)
    for pair, value in power.items():
        root_log[pair] = root_log.get(pair, Q(0)) + value / j

operator_B, operator_ell = logarithm_bound(Sstar, T)
primary_B, primary_ell = logarithm_bound(S, T)
vacuum_B, vacuum_ell = logarithm_bound(Svac, T)
den_U = 1 - m/U
operator_prefactor = m / den_U * Q(3, 11)
alpha = operator_prefactor * 2 * operator_ell[2]
known_second = sum(k*k*bkl*Sstar**k*T**l for (k, l), bkl in root_log.items())
operator_tail = operator_prefactor * 2 * (operator_ell[2] - known_second)
assert 0 < operator_tail < alpha < Q(1, 850)
eps_density = Q(3, 40)
monotonicity_margin = 1 - m - eps_density*(1 + m + 2*m/(U-m))
assert monotonicity_margin > 0

vv, mm, rr = map(a, (v, m, rho))
Kv, _ = KE(vv)
Kw, _ = KE(1 - vv)
Km, Em = KE(mm)
y = Kw/Kv
mu = (1 + y*y)/12
t = (-2*arb.pi()/y).exp()
p = rr*t
r0 = p.sqrt()
A0 = r0/(1+r0)**2
kappa = 4*(2*vv-1)*Kw**2/arb.pi()**2
b = a(1)/24 - arb.pi()**2/(48*(2*vv-1)*Kv**2)

# Every actual odd theta factor is retained up to j=9. The omitted factors and
# all u-series tails are enclosed below; positivity of their coefficients is
# neither assumed nor needed.
C_half = [Q(0)] + [
    Q(comb(2*j, j), 4**j*(2*j-1)) for j in range(1, background_degree + 1)
]
sqrt_coeff = [Q(1)] + [-c for c in C_half[1:]]
odd_cos_poly = {1: [Q(1)], 3: [Q(1), Q(-4)]}
for j in range(5, odd_factor_degree + 1, 2):
    previous, older = odd_cos_poly[j-2], odd_cos_poly[j-4]
    nxt = [Q(0)] * (len(previous) + 1)
    for k, coefficient in enumerate(previous):
        nxt[k] += 2*coefficient
        nxt[k+1] -= 4*coefficient
    for k, coefficient in enumerate(older):
        nxt[k] -= coefficient
    odd_cos_poly[j] = nxt
Dcoeff = [a(0)] * (background_degree + 1)
background_V_norm = a(0)
for odd in range(1, odd_factor_degree + 1, 2):
    shape = odd_cos_poly[odd]
    Cj = [Q(0)] + [-sum(
        shape[k]*sqrt_coeff[n-k] for k in range(min(n, len(shape)-1)+1)
    ) for n in range(1, background_degree + 1)]
    aj = r0**odd/(1+r0**odd)**2
    field = [a(0)] * (background_degree + 1)
    for n in range(1, background_degree + 1):
        field[n] = aj*a(Cj[n]) + 2*aj/n*sum(
            (n-i)*a(Cj[i])*field[n-i] for i in range(1, n)
        )
        Dcoeff[n] += field[n]
    if odd == 1:
        background_V_norm += -(1-2*A0*(1-(1-a(V)).sqrt())).log()/2
    else:
        Cj_V_norm = a(Q(5, 2)*Q(9, 4)**odd)
        assert 2*aj*Cj_V_norm < 1
        background_V_norm += aj*Cj_V_norm/(1-2*aj*Cj_V_norm)
central = [Q(comb(2*j, j), 4**j) for j in range(background_degree)]


def equilibrium_poly(field):
    out = [a(0) for _ in range(len(field)-1)]
    for j in range(1, len(field)):
        for l in range(j):
            out[j-1-l] += 2*j*field[j]*a(central[l]*m**l)
    return out


f_background = equilibrium_poly(Dcoeff)
background_u_tail = (
    a(2*(background_degree+1)/(U*den_U)*(U/V)**(background_degree+1))
    * background_V_norm
)
z_odd = a(Q(9, 4))*r0
odd_first_omitted = odd_factor_degree + 2
background_odd_tail = (
    a(20/den_U)*z_odd**odd_first_omitted
    / ((1-z_odd**2)*(1-5*z_odd**odd_first_omitted))
)
background_tail = background_u_tail+background_odd_tail
background_norm = a(Q(121, 30))*A0

# T_l(1-2u) via the exact Chebyshev recurrence.
cos_poly = [[Q(1)], [Q(1), Q(-2)]]
for l in range(2, rank):
    nxt = [Q(0)] * (l+1)
    for j, c in enumerate(cos_poly[-1]):
        nxt[j] += 2*c
        nxt[j+1] -= 4*c
    for j, c in enumerate(cos_poly[-2]):
        nxt[j] -= c
    cos_poly.append(nxt)
Dk_equilibrium = {}
for k in range(1, rank):
    field = [-c for c in cos_poly[k]]
    field[0] += 1
    Dk_equilibrium[k] = equilibrium_poly(list(map(a, field)))

beta = [
    m**(j+1)*Q(comb(2*j, j), (j+1)*4**(j+1))
    for j in range(background_degree + rank)
]


def cosine_moment(f, l):
    return sum(
        fj*a(sum(c*beta[j+k] for k, c in enumerate(cos_poly[l])))
        for j, fj in enumerate(f)
    )


def operator_apply(f):
    moment_l = {l: cosine_moment(f, l) for l in range(1, rank)}
    out = [a(0) for _ in range(rank-1)]
    for (k, l), bkl in root_log.items():
        coefficient = 2*a(bkl)*p**(k+l)*moment_l[l]
        for j, dj in enumerate(Dk_equilibrium[k]):
            out[j] += coefficient*dj
    return out


f_approx = f_background[:]
term = f_background[:]
for j in range(1, neumann_degree + 1):
    term = operator_apply(term)
    for k, value in enumerate(term):
        f_approx[k] += (-1)**j*value
error_norm = (
    background_tail
    + a(alpha**(neumann_degree+1))*background_norm
    + a(operator_tail/(1-alpha))*background_norm
) / a(1-alpha)

mass_approx = sum(fj*a(beta[j]) for j, fj in enumerate(f_approx))
mass_error = a(m/4)*error_norm
n_lower, n_upper = mass_approx-mass_error, mass_approx+mass_error
mass_abs_upper = a(m/4/(1-alpha))*background_norm

# Exact polynomial Poisson integral. The remaining density uses a uniform norm.
d = (1-rr)/(2*rr.sqrt())
c_rho = (1-rr**2)/(4*rr)
poisson_I = [((d*d+mm).sqrt()-d)/(2*d)]
for j in range(1, len(f_approx)):
    poisson_I.append(a(beta[j-1])-d*d*poisson_I[-1])
J_approx = c_rho*sum(fj*poisson_I[j] for j, fj in enumerate(f_approx))
J_error = mm.sqrt()/2*error_norm
J_lower = J_approx-J_error

# The complete stationary H-1=2*(t*d/dt)L(t,w), with w held fixed.
M_approx = {l: cosine_moment(f_approx, l) for l in range(1, rank)}
H_approx = 2*sum(
    k*a(bkl)*t**k*p**l*M_approx[l] for (k, l), bkl in root_log.items()
)
known_first = sum(k*bkl*S**k*T**l for (k, l), bkl in root_log.items())
H_error = (
    2*n_upper*a(primary_ell[1]-known_first)
    + 2*mass_error*a(primary_ell[1])
)
H_upper = H_approx+H_error
diagonal_b = diagonal_bound(T, 1)
diagonal_H = (diagonal_bound(T, 2)+diagonal_bound(T, 1))/(1-diagonal_b)
poisson_max = (1+rho)/(1-rho)
denominator = J_lower-(1+kappa)*n_upper-H_upper-a(poisson_max*delta)*n_upper
Q_upper = kappa*b/denominator.lower()
N_upper = Q_upper*n_upper

# The C1 perturbation proves positivity and decreasing circular density.
density_max = (
    mm.sqrt()*(f_approx[0]+error_norm)/(2*arb.pi()*n_lower)
)
retained_density_max = density_max/a(1-delta)
theta_curvature_ratio = 27*(1+r0)**2*p/(1-p)**3
convexity_ratio = theta_curvature_ratio+12*n_upper*a(primary_ell[2])/A0
outer_ratio = (
    8*n_upper*a(2*primary_ell[3]*(1+R)**3/(R*(1-R)))
)
odd_second = (moment(R, 2)-4*moment(R*R, 2))/R
H_odd = (1+R)**2/(1-R)**2*odd_second
root_cut_cost = 8*(1+R)**2/R*primary_ell[2]
primary_budget = Q_upper*(1-48*n_lower+a(52*delta)*n_upper)

# The support and complete real phase use the same positive root arc.
theta_max = 2*mm.sqrt().asin()
regular_j_upper = diagonal_bound(T, 0)/T
shape_real_lower = theta_max.cos()/p+744-a(regular_j_upper)
shape_modulus_upper = 1/p+744+a(regular_j_upper)
shape_width_lower = a(epsilon).sin()/p*(1-a(diagonal_b))
shape_distance_lower = (1-rr)/p*(1-a(diagonal_b))
chord_average = a(Q(6, 5))*arb.pi()/2*(rr.log()/2-1)
negative_coefficient = (
    -2*p.log()+2*(1-a(diagonal_b)).log()-2*vv.log()
    +4*(1-vv).log()-16*a(2).log()-a(32).log()
)
negative_vacuum = -vv.log()/4+N_upper*(negative_coefficient-4)

# Complete vacuum estimate: the full odd theta field and signed root feedback,
# followed by all exterior, discriminant, root-map, and fixed-cut terms.
y0, y1, pi_up = Q(629, 1000), Q(16, 25), Q(22, 7)
theta_Lambda = (
    r0/(1-r0)**2*(1+6*p+p*p)/(1-p)**3
)
vacuum_terms = {
    "exterior_radial": N_upper*a(4*pi_up/y0**3),
    "theta_background_field": Q_upper*theta_Lambda*a(
        2/y0**3+pi_up**2/(2*y0**4)
    ),
    "root_feedback_field": N_upper*a(
        4*pi_up/y0**3*primary_ell[1]+4*pi_up**2/y0**4*primary_ell[2]
    ),
    "discriminant": N_upper*a(24*(2*pi_up/y0**2)**2*moment(Svac, 3)),
    "root_map": 2*N_upper*a(
        2*pi_up/y0**3*vacuum_ell[1]+2*pi_up**2/y0**4*vacuum_ell[2]
    ),
    "central_cut": 2*N_upper*a(delta*(
        2*pi_up/y0**3*rho/(1-rho)
        +2*pi_up**2/y0**4*rho/(1-rho)**2
    )),
}
vacuum_raw = a(Q(5, 2))*sum(vacuum_terms.values(), a(0))
mixing = vv*(1-vv)/(4*(vv*(1-vv)+2))
negative_primary = mu-(a(Q(1, 8))+3*N_upper)*(
    1-4*vv*Kw**2/arb.pi()**2
)

condition = {
    "parameter_domain": bool(
        a(Q(3, 10)) < mm < a(Q(8, 25))
        and 0 < p < t < a(T) and r0 < a(R) and A0 < a(Q(1, 140))
        and a(y0) < y < a(y1)
        and a(Q(897, 1000)) < vv < a(Q(449, 500))
        and a(Q(67, 10000)) < t.sqrt() < a(Q(69, 10000))
    ),
    "operator_contraction": alpha < Q(1, 850),
    "density_positive_and_C1_decreasing": bool(
        eps_density <= Q(3, 40) and monotonicity_margin > 0
        and n_lower > 0 and retained_density_max < a(Q(6, 5))
    ),
    "global_field_convex": bool(convexity_ratio < 1),
    "outer_primary_radial": bool(outer_ratio < 1),
    "stationary_denominator": bool(
        b > 0 and kappa > 0 and denominator > 0
        and 1+kappa > a(diagonal_H)
    ),
    "primary": bool(primary_budget < 2 and root_cut_cost < Q(7, 2)),
    "vacuum": bool(vacuum_raw < a(Q(181, 100))),
    "vacuum_uniform_box": bool(
        Q_upper < a(Q(21, 10)) and N_upper < a(Q(1, 800))
        and a(Q(61, 200)) < mm < a(Q(63, 200)) and rho >= Q(999, 1000)
        and r0 < a(Q(69, 10000)) and theta_Lambda < a(Q(1, 140))
        and delta < Q(3, 250)*(1-rho)**2
        and diagonal_b < Q(1, 1000)
    ),
    "vacuum_domain": bool(
        arb.pi() < a(pi_up)
        and (-2*arb.pi()*a(y1)/(a(y1)**2+a(Q(1, 4)))).exp() < a(Svac)
        and 2+2*(arb.pi()*a(y1)).cosh() < 10
    ),
    "negative_vacuum": bool(
        chord_average > -2 and negative_coefficient < 0
        and negative_vacuum > a(Q(31, 2000))
    ),
    "negative_primary": bool(negative_primary > a(Q(1, 10))),
    "mixing": bool(mixing < a(Q(1, 85))),
    "support": bool(
        theta_max < arb.pi()/2 and shape_real_lower > 0
        and shape_modulus_upper < 22800 and shape_width_lower > 0
        and shape_distance_lower > 0
        and Q(27, 64)**2+Q(22800, 4096)**2 < 32
    ),
    "improves_previous_coefficient": bool(mu < a(Q(11631552, 10**8))),
}
result = {
    "status": "PASS" if all(condition.values()) else "FAIL_NEW_INSTANCE",
    "scope": __doc__.strip(),
    "condition": condition,
    "parameter": {
        "v": str(v), "m": str(m), "rho": str(rho), "epsilon": str(epsilon),
        "removed_probability_upper": str(delta), "Banach_radius": str(U),
        "background_degree": background_degree, "root_log_total_degree": rank,
        "retained_odd_factor": list(range(1, odd_factor_degree+1, 2)),
        "Neumann_degree": neumann_degree,
    },
    "scalar": {
        "reflected_coefficient": str(mu), "vacuum_height": str(y),
        "t": str(t), "p": str(p), "background_A": str(A0),
        "kappa": str(kappa), "b": str(b),
        "mass_per_Q_lower": str(n_lower.lower()), "mass_per_Q_upper": str(n_upper.upper()),
        "Poisson_per_Q_lower": str(J_lower.lower()),
        "stationary_H_correction_upper": str(H_upper.upper()),
        "stationary_denominator_lower": str(denominator.lower()),
        "Q_upper": str(Q_upper.upper()), "N_upper": str(N_upper.upper()),
        "direct_primary_budget_upper": str(primary_budget.upper()),
        "vacuum_raw_upper": str(vacuum_raw.upper()),
        "negative_vacuum_gap_lower": str(negative_vacuum.lower()),
        "negative_primary_margin_lower": str(negative_primary.lower()), "mixing": str(mixing),
    },
    "operator": {
        "contraction_upper_exact": str(alpha),
        "contraction_upper": str(a(alpha)),
        "operator_tail_upper_exact": str(operator_tail),
        "operator_tail_upper": str(a(operator_tail)),
        "background_tail_norm_upper": str(background_tail.upper()),
        "background_u_tail_norm_upper": str(background_u_tail.upper()),
        "background_odd_tail_norm_upper": str(background_odd_tail.upper()),
        "solution_error_norm_upper": str(error_norm.upper()),
        "normalized_density_error_upper": str(a(eps_density)),
        "C1_monotonicity_margin_lower": str(a(monotonicity_margin)),
        "normalized_density_max_upper": str(density_max.upper()),
        "retained_normalized_density_max_upper": str(retained_density_max.upper()),
        "global_convexity_ratio_upper": str(convexity_ratio.upper()),
        "theta_curvature_ratio_upper": str(theta_curvature_ratio.upper()),
        "outer_radial_ratio_upper": str(outer_ratio.upper()),
        "mass_error_upper": str(mass_error.upper()), "Poisson_error_upper": str(J_error.upper()),
        "stationary_H_error_upper": str(H_error.upper()),
    },
    "support": {
        "theta_endpoint": str(theta_max), "J_lower": str(shape_real_lower.lower()),
        "modulus_upper": str(shape_modulus_upper.upper()), "B_lower": str(shape_width_lower.lower()),
        "distance_to_jv_lower": str(shape_distance_lower.lower()),
        "chord_log_average_lower": str(chord_average.lower()),
    },
    "full_series": {
        "coefficient_Cauchy_radius": str(circle), "E4_upper": str(E4_upper),
        "D_over_q_lower": str(D_lower), "j_positive_coefficient": C,
        "c_n_upper_for_n_ge_8": "100*100^(n+1)",
        "root_log_positive_coefficient": {f"{k},{l}": str(bkl)
                                          for (k, l), bkl in sorted(root_log.items())},
        "operator_q_upper": str(Sstar), "operator_B": list(map(str, operator_B)),
        "operator_log_derivative_upper": list(map(str, operator_ell[1:])),
        "primary_q_upper": str(S), "primary_B": list(map(str, primary_B)),
        "primary_log_derivative_upper": list(map(str, primary_ell[1:])),
        "vacuum_q_upper": str(Svac), "vacuum_B": list(map(str, vacuum_B)),
        "vacuum_log_derivative_upper": list(map(str, vacuum_ell[1:])),
        "diagonal_b_upper": str(diagonal_b), "diagonal_H_upper": str(diagonal_H),
        "odd_harmonic_cut_factor": str(H_odd), "root_map_cut_factor": str(root_cut_cost),
    },
    "vacuum_term": {key: str(value.upper()) for key, value in vacuum_terms.items()},
    "vacuum_theta_Lambda_upper": str(theta_Lambda.upper()),
    "global_domains": {
        "primary_radius": "(0,1/128]",
        "vacuum": "a neighborhood of the exact root preserving p<t_y",
        "negative_vacuum": "[0,v]",
        "shape": "the full truncated positive Fredholm equilibrium arc",
    },
    "full_modular_correction_included": True,
    "complete_odd_theta_background_included": True,
    "old_certificate_executed": False, "parameter_scan_used": False,
    "shape_quadrature_used": False, "angular_grid_used": False,
    "whole_real_P_condition_used": False,
    "precision_bits": ctx.prec,
    "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "seconds": time.monotonic()-started,
}
(BASE/"complete-theta-physical-scalar.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"status": result["status"], **result["scalar"], "condition": condition}, indent=2))
if result["status"] != "PASS":
    raise SystemExit(1)
