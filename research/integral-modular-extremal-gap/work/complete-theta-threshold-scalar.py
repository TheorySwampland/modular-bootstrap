"""One fixed-center certificate for the complete shape-mixture scalar threshold.

The analytic monotonicity and continuation proof determines what is certified.
The producer encloses the primal and adjoint at one prescribed center, uses
an analytic capacity-loss bound and a fixed derivative cover, and brackets the
unique scalar threshold. No parameter scan or older producer is executed.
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


# Prescribed once, before this producer's sole execution. The rectangle is a
# derivative cover, not a search range. Only this center has a Fredholm solve.
v_center, m = Q(89719, 10**5), Q(778, 2500)
v_cover_lo, v_cover_hi = Q(89718, 10**5), Q(89721, 10**5)
assert v_cover_lo < v_center < v_cover_hi
assert Q(61, 200) < m < Q(63, 200)
U, V, T = Q(1, 2), Q(3, 4), Q(1, 20000)
background_degree, odd_degree, neumann_degree = 80, 9, 8
den_U = 1-m/U


def scalar(value):
    kv, ev = KE(value)
    kw, ew = KE(1-value)
    y = kw/kv
    t = (-2*arb.pi()/y).exp()
    kap = 4*(2*value-1)*kw**2/arb.pi()**2
    b = a(1)/24-arb.pi()**2/(48*(2*value-1)*kv**2)
    kp_v = ev/(2*value*(1-value))-kv/(2*value)
    kp_w = ew/(2*(1-value)*value)-kw/(2*(1-value))
    yp = -(kp_w*kv+kw*kp_v)/kv**2
    kapp = kap*(2/(2*value-1)-2*kp_w/kw)
    return {
        "y": y, "t": t, "r": t.sqrt(), "kappa": kap, "b": b,
        "mu": (1+y*y)/12, "y_prime": yp, "kappa_prime": kapp,
        "minus_log_t_prime": -2*arb.pi()*yp/(y*y),
        "reward_prime": kapp/24-y*yp/6,
    }


sv = scalar(a(v_center))
t, r, kap, b = sv["t"], sv["r"], sv["kappa"], sv["b"]
mm = a(m)
A = r/(1+r)**2

# Complete positive root logarithm, retaining total degree <= 8.
root_A = {(k, l): Q(C[k+l-1])
          for k in range(1, rank) for l in range(1, rank) if k+l <= rank}
root_log, power = {}, {(0, 0): Q(1)}
for degree in range(1, rank//2+1):
    power = bi_mul(power, root_A, rank)
    for pair, value in power.items():
        root_log[pair] = root_log.get(pair, Q(0))+value/degree


def Aij(q, w, i, j):
    """Coefficientwise full Cauchy majorant with c_1,...,c_7 restored exactly."""
    bound = 100*moment(100*q, i)*moment(100*w, j)
    for (k, l), exact in root_A.items():
        bound -= k**i*l**j*(100*100**(k+l)-exact)*q**k*w**l
    return bound


def log_bounds(q, w):
    z = {(i, j): Aij(q, w, i, j) for i in range(3) for j in range(3)}
    d = 1-z[0, 0]
    assert 0 < z[0, 0] < 1
    l00 = sum(z[0, 0]**j/Q(j) for j in range(1, 9))
    l00 += z[0, 0]**9/(9*d)
    return {
        (0, 0): l00,
        (1, 0): z[1, 0]/d,
        (0, 1): z[0, 1]/d,
        (2, 0): z[2, 0]/d+z[1, 0]**2/d**2,
        (0, 2): z[0, 2]/d+z[0, 1]**2/d**2,
        (1, 2): z[1, 2]/d
        +(z[0, 2]*z[1, 0]+2*z[1, 1]*z[0, 1])/d**2
        +2*z[1, 0]*z[0, 1]**2/d**3,
    }


def known(q, w, i, j):
    return sum(k**i*l**j*bkl*q**k*w**l for (k, l), bkl in root_log.items())


LP = log_bounds(4*T, T)
LA = log_bounds(T, 6*T)
LD = log_bounds(T, T)
alpha_p = 2*m/den_U*Q(3, 11)*LP[2, 0]
tail_p = 2*m/den_U*Q(3, 11)*(LP[2, 0]-known(4*T, T, 2, 0))
alpha_a = 4*m/(1-m)*Q(5, 29)*LA[0, 2]
tail_a = 4*m/(1-m)*Q(5, 29)*(LA[0, 2]-known(T, 6*T, 0, 2))
e0_bound = Q(34, 3)/(1-m)*Q(5, 29)*LA[1, 2]
e0_tail = Q(34, 3)/(1-m)*Q(5, 29)*(LA[1, 2]-known(T, 6*T, 1, 2))
assert 0 < tail_p < alpha_p < Q(1, 180)
assert 0 < tail_a < alpha_a < Q(1, 140)
assert 0 < e0_tail < e0_bound < Q(1, 16)

# Complete actual-angle theta background. All u and odd-index tails are bounded.
half = [Q(0)]+[Q(comb(2*j, j), 4**j*(2*j-1))
                  for j in range(1, background_degree+1)]
sqrt_coeff = [Q(1)]+[-c for c in half[1:]]
Podd = {1: [Q(1)], 3: [Q(1), Q(-4)]}
for j in range(5, odd_degree+1, 2):
    nxt = [Q(0)]*(len(Podd[j-2])+1)
    for k, value in enumerate(Podd[j-2]):
        nxt[k] += 2*value
        nxt[k+1] -= 4*value
    for k, value in enumerate(Podd[j-4]):
        nxt[k] -= value
    Podd[j] = nxt
field = [a(0)]*(background_degree+1)
field_norm_V = a(0)
for odd in range(1, odd_degree+1, 2):
    polynomial = Podd[odd]
    cj = [Q(0)]+[-sum(polynomial[k]*sqrt_coeff[n-k]
                         for k in range(min(n, len(polynomial)-1)+1))
                  for n in range(1, background_degree+1)]
    aj = r**odd/(1+r**odd)**2
    dj = [a(0)]*(background_degree+1)
    for n in range(1, background_degree+1):
        dj[n] = aj*a(cj[n])+2*aj/n*sum(
            (n-i)*a(cj[i])*dj[n-i] for i in range(1, n))
        field[n] += dj[n]
    if odd == 1:
        field_norm_V += -(1-2*A*(1-(1-a(V)).sqrt())).log()/2
    else:
        c_norm = a(Q(5, 2)*Q(9, 4)**odd)
        assert 2*aj*c_norm < 1
        field_norm_V += aj*c_norm/(1-2*aj*c_norm)
central = [Q(comb(2*j, j), 4**j) for j in range(background_degree+rank)]


def equilibrium(poly):
    out = [a(0)]*(len(poly)-1)
    for j in range(1, len(poly)):
        for l in range(j):
            out[j-1-l] += 2*j*poly[j]*a(central[l]*m**l)
    return out


f_background = equilibrium(field)
tail_u = a(2*81/(U*den_U)*(U/V)**81)*field_norm_V
z = a(Q(9, 4))*r
tail_odd = a(20/den_U)*z**11/((1-z*z)*(1-5*z**11))
background_norm = a(Q(121, 30))*A

cos_poly = [[Q(1)], [Q(1), Q(-2)]]
for k in range(2, rank):
    nxt = [Q(0)]*(k+1)
    for j, value in enumerate(cos_poly[-1]):
        nxt[j] += 2*value
        nxt[j+1] -= 4*value
    for j, value in enumerate(cos_poly[-2]):
        nxt[j] -= value
    cos_poly.append(nxt)
Dpoly, ED = {}, {}
for k in range(1, rank):
    pol = [-value for value in cos_poly[k]]
    pol[0] += 1
    Dpoly[k] = pol
    ED[k] = equilibrium(list(map(a, pol)))
beta = [m**(j+1)*Q(comb(2*j, j), (j+1)*4**(j+1))
        for j in range(background_degree+rank)]


def mass(f):
    return sum(value*a(beta[j]) for j, value in enumerate(f))


def cosine_moment(f, l):
    return sum(value*a(sum(c*beta[j+k] for k, c in enumerate(cos_poly[l])))
               for j, value in enumerate(f))


def primal_apply(f):
    moments = {l: cosine_moment(f, l) for l in range(1, rank)}
    out = [a(0)]*(rank-1)
    for (k, l), bkl in root_log.items():
        coefficient = 2*a(bkl)*t**(k+l)*moments[l]
        for j, value in enumerate(ED[k]):
            out[j] += coefficient*value
    return out


f_app, term = f_background[:], f_background[:]
for degree in range(1, neumann_degree+1):
    term = primal_apply(term)
    for j, value in enumerate(term):
        f_app[j] += (-1)**degree*value
f_error = (tail_u+tail_odd+a(alpha_p**9)*background_norm
           +a(tail_p/(1-alpha_p))*background_norm)/a(1-alpha_p)
n_app, n_error = mass(f_app), a(m/4)*f_error
n_lo, n_hi = n_app-n_error, n_app+n_error

# The ideal Fourier coefficients and conductor moments are exact finite
# polynomials at the finitely many indices needed by the adjoint truncation.
M_ideal = 1/mm.sqrt()-1
F_ideal, arcsine = {}, {}
for k in range(1, rank):
    Jk = mm.sqrt()/2*sum(a(coef*central[j-1]*m**(j-1))
                        for j, coef in enumerate(Dpoly[k]) if j)
    F_ideal[k] = 2-2*Jk/k
    arcsine[k] = sum(coef*central[j]*m**j
                      for j, coef in enumerate(cos_poly[k]))


def response_coeff(e):
    ne = mass(e)
    return {k: 4*(cosine_moment(e, k)-ne*a(arcsine[k]))/k
            for k in range(1, rank)}


def adjoint_apply(e):
    df = response_coeff(e)
    out = [a(0)]*(rank-1)
    for (k, l), bkl in root_log.items():
        coefficient = a(bkl)*k*t**(k+l)*df[k]/2
        for j, value in enumerate(ED[l]):
            out[j] += coefficient*value
    return out


e0 = [a(0)]*(rank-1)
for (k, l), bkl in root_log.items():
    coefficient = a(bkl)*k*t**(k+l)*(4-F_ideal[k])/2
    for j, value in enumerate(ED[l]):
        e0[j] += coefficient*value
e_app, term = e0[:], e0[:]
for degree in range(1, neumann_degree+1):
    term = adjoint_apply(term)
    for j, value in enumerate(term):
        e_app[j] += (-1)**degree*value
e_error = a((e0_tail+e0_bound*alpha_a**9
             +e0_bound*tail_a/(1-alpha_a))/(1-alpha_a))
e_norm_bound = e0_bound/(1-alpha_a)
df_app = response_coeff(e_app)
M_app = M_ideal-sum(
    a(k*bkl*arcsine[l])*t**(k+l)*(4-F_ideal[k]-df_app[k])
    for (k, l), bkl in root_log.items())
L00_tail = LD[0, 0]-known(T, T, 0, 0)
L10_tail = LD[1, 0]-known(T, T, 1, 0)
assert L00_tail > 0 and L10_tail > 0
M_error = (
    a(Q(17, 3)*L10_tail+2*m*e_norm_bound*L00_tail)
    +a(2*m*LD[0, 0])*e_error
)
M_lo, M_hi = M_app-M_error, M_app+M_error

H_app = 2*sum(k*a(bkl)*t**(k+l)*cosine_moment(f_app, l)
              for (k, l), bkl in root_log.items())
H_error = 2*n_hi*a(L10_tail)+2*n_error*a(LD[1, 0])
H_lo, H_hi = H_app-H_error, H_app+H_error
J_lo = mm.sqrt()/2*(f_app[0]-f_error)
J_hi = mm.sqrt()/2*(f_app[0]+f_error)
R_lo, R_hi = J_lo-(1+kap)*n_hi-H_hi, J_hi-(1+kap)*n_lo-H_lo
c_lo, c_hi = J_lo-(1+M_hi)*n_hi-H_hi, J_hi-(1+M_lo)*n_lo-H_lo
q_lo, q_hi = kap-M_hi-48*c_hi, kap-M_lo-48*c_lo
q_abs_upper = max(abs(q_lo).upper(), abs(q_hi).upper())
m_distance = a(q_abs_upper)/a(Q(21, 10))
capacity_lo = 2*R_lo/(1-48*n_lo)
capacity_hi = 2*R_hi/(1-48*n_hi)
capacity_loss = a(Q(9, 2))*A*m_distance**2
F_center_lo = kap*b-capacity_hi-capacity_loss
F_center_hi = kap*b-capacity_lo

# A fixed full interval covers all derivatives needed for the one-center
# mean-value enclosure. This interval is never searched or refined.
vb = arb("0.897195 +/- 0.000015")
cover = scalar(vb)
rb, tb = cover["r"], cover["t"]
Ab = rb/(1+rb)**2
c_cover_lo = a(Q(6, 25))*Ab*a(Q(61, 200)).sqrt()
c_cover_hi = (
    a(Q(26, 25))*rb/(1-rb)**2
    *(1+6*tb+tb*tb)/(1-tb)**3*a(Q(63, 200)).sqrt()
    *a(Q(1, 4)+Q(63, 200)/(32*(1-Q(63, 200))))
)
W_cover_lo = a(Q(271, 700))*c_cover_lo
W_cover_hi = a(Q(109, 175))*c_cover_hi
n_cover_hi = Q(1, 1500)
slope_lo = cover["reward_prime"]+2*W_cover_lo*cover["minus_log_t_prime"]
slope_hi = cover["reward_prime"]+2*(
    a(n_cover_hi)*cover["kappa_prime"]
    +W_cover_hi*cover["minus_log_t_prime"]
)/a(1-48*n_cover_hi)
assert slope_lo > 0 and slope_hi > 0
offset = [numerator/denominator
          for numerator in (F_center_lo, F_center_hi)
          for denominator in (slope_lo, slope_hi)]
v_root_lo = (a(v_center)-a(max(value.upper() for value in offset))).lower()
v_root_hi = (a(v_center)-a(min(value.lower() for value in offset))).upper()
mu_root_lo = scalar(a(v_root_hi))["mu"].lower()
mu_root_hi = scalar(a(v_root_lo))["mu"].upper()

# Uniform physical approach to the threshold: purely rational box checks.
r_max, m_min, m_max = Q(69, 10000), Q(61, 200), Q(63, 200)
contact_mass_bound = r_max/(1+r_max)**2*m_max*(Q(13, 160)+Q(375, 1654))
density_bound = (Q(23, 40)+Q(500, 827))/(
    2*Q(157, 50)*Q(69, 125)*(Q(37, 160)+3*m_min/32))
vacuum_bound = Q(5, 2)*(Q(597, 1000)+Q(8, 7)*(
    Q(8, 125)+Q(1, 800)+Q(1, 50)+Q(17, 500)+Q(1, 250)))
negative_vacuum_bound = Q(51, 2000)-Q(17, 1400)
negative_primary_bound = (1+Q(629, 1000)**2)/12-(Q(1, 8)+Q(3, 700))*Q(103, 1000)
theta_slope_upper = ((1+Q(1, 140))**2/(2*(1-Q(1, 140))**2)
                     *(moment(Q(1, 140), 3)-8*moment(Q(1, 140)**2, 3))/Q(1, 140))

condition = {
    "center_and_cover_domain": bool(
        a(Q(67, 10000)) < rb < a(Q(69, 10000))
        and a(Q(419, 500)) < cover["kappa"] < a(Q(839, 1000))
        and 0 < tb < a(T)
        and a(Q(629, 1000)) < cover["y"] < a(Q(16, 25))
        and cover["b"] > 0
    ),
    "primal_and_adjoint_contraction": bool(
        alpha_p < Q(1, 180) and alpha_a < Q(1, 140)
        and tail_p > 0 and tail_a > 0 and e0_tail > 0
    ),
    "positive_mass_reward_cost": bool(
        n_lo > 0 and R_lo > 0 and c_lo > 0 and M_lo > 0
        and 48*n_hi < a(Q(1, 8))
    ),
    "calibrated_arc_distance": bool(
        a(m)-m_distance > a(Q(3, 10))
        and a(m)+m_distance < a(Q(8, 25))
    ),
    "positive_derivative_cover": bool(
        cover["kappa_prime"] > 0 and cover["minus_log_t_prime"] > 0
        and cover["reward_prime"] > 0 and slope_lo > 0
        and theta_slope_upper < Q(13, 25)
    ),
    "root_inside_fixed_cover": bool(
        a(v_cover_lo) < a(v_root_lo) < a(v_root_hi) < a(v_cover_hi)
    ),
    "uniform_physical_contact_box": bool(
        contact_mass_bound < Q(1, 1500) and density_bound < Q(4, 3)
        and Q(2)/(1-48*Q(1, 1500)) < Q(21, 10)
        and Q(21, 10)*Q(1, 1500) < Q(1, 700)
    ),
    "uniform_physical_vacuum_and_real": bool(
        vacuum_bound == Q(1033, 560) and vacuum_bound < Q(37, 20)
        and negative_vacuum_bound > Q(1, 80)
        and negative_primary_bound > Q(1, 10)
    ),
    "threshold_coefficient_enclosed": bool(
        0 < a(mu_root_lo) < a(mu_root_hi) < a(Q(11631457, 10**8))
    ),
}
result = {
    "status": "PASS" if all(condition.values()) else "FAIL_FIXED_THRESHOLD_CERTIFICATE",
    "scope": __doc__.strip(), "condition": condition,
    "parameter": {
        "v_center": str(v_center), "m_center": str(m),
        "derivative_cover": [str(v_cover_lo), str(v_cover_hi)],
        "background_degree": background_degree, "retained_odd_factor": [1, 3, 5, 7, 9],
        "root_log_total_degree": rank, "primal_Neumann_degree": neumann_degree,
        "adjoint_Neumann_degree": neumann_degree,
    },
    "center": {
        **{key: str(value) for key, value in sv.items()},
        "contact_mass_lower": str(n_lo.lower()), "contact_mass_upper": str(n_hi.upper()),
        "cap_lower": str(M_lo.lower()), "cap_upper": str(M_hi.upper()),
        "cost_lower": str(c_lo.lower()), "cost_upper": str(c_hi.upper()),
        "calibration_residual_lower": str(q_lo.lower()),
        "calibration_residual_upper": str(q_hi.upper()),
        "calibrated_m_distance_upper": str(m_distance.upper()),
        "contact_capacity_lower": str(capacity_lo.lower()),
        "contact_capacity_upper": str(capacity_hi.upper()),
        "optimal_capacity_loss_upper": str(capacity_loss.upper()),
        "calibrated_excess_lower": str(F_center_lo.lower()),
        "calibrated_excess_upper": str(F_center_hi.upper()),
    },
    "threshold": {
        "v_lower": str(v_root_lo), "v_upper": str(v_root_hi),
        "coefficient_lower": str(mu_root_lo), "coefficient_upper": str(mu_root_hi),
        "derivative_lower": str(slope_lo.lower()), "derivative_upper": str(slope_hi.upper()),
    },
    "enclosure": {
        "primal_contraction_exact": str(alpha_p), "primal_tail_exact": str(tail_p),
        "adjoint_contraction_exact": str(alpha_a), "adjoint_tail_exact": str(tail_a),
        "adjoint_forcing_bound_exact": str(e0_bound), "adjoint_forcing_tail_exact": str(e0_tail),
        "primal_density_error_upper": str(f_error.upper()),
        "adjoint_density_error_upper": str(e_error.upper()),
        "cap_error_upper": str(M_error.upper()), "stationary_H_error_upper": str(H_error.upper()),
        "background_u_tail_upper": str(tail_u.upper()),
        "background_odd_tail_upper": str(tail_odd.upper()),
        "full_log_derivative_upper": {
            label: {f"{i},{j}": str(value) for (i, j), value in bounds.items()}
            for label, bounds in (("primal", LP), ("adjoint", LA), ("diagonal", LD))
        },
    },
    "physical_uniform_bound": {
        "contact_mass": str(contact_mass_bound), "normalized_density": str(density_bound),
        "vacuum_raw": str(vacuum_bound), "negative_vacuum_gap": str(negative_vacuum_bound),
        "negative_primary_margin": str(negative_primary_bound),
        "theta_logarithmic_derivative_ratio": str(theta_slope_upper),
    },
    "physical_parameter_cover": {key: str(value) for key, value in cover.items()},
    "precision_bits": ctx.prec,
    "old_certificate_executed": False, "parameter_scan_used": False,
    "angular_grid_used": False, "shape_quadrature_used": False,
    "center_Fredholm_solve_count": 1,
    "input_encoding_error_record": "complete-theta-threshold-input-error.json",
    "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "seconds": time.monotonic()-started,
}
(BASE/"complete-theta-threshold-scalar.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"status": result["status"], "threshold": result["threshold"],
                  "center": result["center"], "condition": condition}, indent=2))
if result["status"] != "PASS":
    raise SystemExit(1)


