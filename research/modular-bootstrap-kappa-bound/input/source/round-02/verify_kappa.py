#!/usr/bin/env python3
"""Exact-rational checks for an enlarged Conjecture-D parameter domain.

These checks verify numerical inequalities, NOT the underlying canonical
kernel, inverse, anchor, or signed-quadrature theorems, and do NOT compute a
spectrum. The analytic premises and improved inequalities are documented in
kappa_analysis.md. Python standard library only.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
from pathlib import Path

BITS = 128
LOG_TERMS = 42

@lru_cache(None)
def log_point(q: Q) -> tuple[Q, Q]:
    """Enclose log(q) by its atanh series after exact power-of-two reduction."""
    if q <= 0:
        raise ValueError("log argument must be positive")
    m = q.numerator.bit_length() - q.denominator.bit_length()
    scale = Q(2**m) if m >= 0 else Q(1, 2**(-m))
    u = q / scale
    while u < 1:
        u *= 2
        m -= 1
    while u >= 2:
        u /= 2
        m += 1
    def series(v: Q) -> tuple[Q, Q]:
        z = (v - 1)/(v + 1)
        z2 = z*z
        term = z
        s = Q(0)
        for n in range(LOG_TERMS):
            s += 2*term/(2*n + 1)
            term *= z2
        tail = 2*term/((2*LOG_TERMS + 1)*(1-z2))
        return s, s + tail
    l, h = series(u)
    l2, h2 = series(Q(2))
    if m >= 0:
        return l + m*l2, h + m*h2
    return l + m*h2, h + m*l2

def sqrt_point(q: Q) -> tuple[Q, Q]:
    if q < 0:
        raise ValueError("negative square root")
    den = 1 << BITS
    n = isqrt((q.numerator*den*den)//q.denominator)
    lo = Q(n, den)
    if lo*lo == q:
        return lo, lo
    return lo, Q(n+1, den)

@dataclass(frozen=True)
class I:
    lo: Q
    hi: Q
    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("invalid interval")
    @staticmethod
    def p(x) -> 'I':
        x = Q(x)
        return I(x, x)
    def __add__(self, other):
        o = other if isinstance(other, I) else I.p(other)
        return I(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi, -self.lo)
    def __sub__(self, other):
        return self + (-other if isinstance(other, I) else -Q(other))
    def __rsub__(self, other):
        return (-self) + other
    def __mul__(self, other):
        o = other if isinstance(other, I) else I.p(other)
        vv = [self.lo*o.lo, self.lo*o.hi, self.hi*o.lo, self.hi*o.hi]
        return I(min(vv), max(vv))
    __rmul__ = __mul__
    def __truediv__(self, other):
        o = other if isinstance(other, I) else I.p(other)
        if o.lo <= 0 <= o.hi:
            raise ZeroDivisionError("interval contains zero")
        return self * I(1/o.hi, 1/o.lo)
    def __rtruediv__(self, other):
        return I.p(other)/self
    def sqrt(self):
        return I(sqrt_point(self.lo)[0], sqrt_point(self.hi)[1])
    def log(self):
        return I(log_point(self.lo)[0], log_point(self.hi)[1])

def sq(x):
    return I.p(x).sqrt()

def lg(x):
    return I.p(x).log()

def atan_alternating(q: Q, n: int) -> I:
    if not 0 <= q < 1:
        raise ValueError("argument outside alternating-series domain")
    s = Q(0)
    power = q
    for j in range(n):
        s += (-1 if j % 2 else 1)*power/(2*j+1)
        power *= q*q
    next_term = (-1 if n % 2 else 1)*power/(2*n+1)
    return I(min(s, s+next_term), max(s, s+next_term))

# Machin's identity, with exact alternating-series remainders.
pi = 16*atan_alternating(Q(1,5), 42) - 4*atan_alternating(Q(1,239), 14)
eta = Q(1,8)
kappa = Q(1,500000000000)  # 2e-12
K = 620000000000
a = Q(100*K,31)
b = kappa*a
R0, R, CN = Q(4), Q(64), Q(14)
T, U = R0*b, R*b
W, B = U+1, 2*U+4
x = sq(a*U)
k = isqrt((a*U).numerator//(a*U).denominator)
assert Q(k*k) <= a*U < Q((k+1)**2)

delta = sq(R*kappa)
lambda_ = (I.p(eta)/delta).log()
gamma = pi/4
h = 7-gamma
A_induced = 4*pi-h*sq(2)
A_direct = 4*pi-14+gamma*sq(2)
pref_log = lg(6608)+lg(a)+2*lg(W)+(lg(a)+lg(B))/2
rho = I.p(eta)*sq(a/W)
source_log = 4*pi*sq(a*W)+372000*b-k*rho.log()

checks: dict[str, bool] = {}
interval_results: dict[str, dict] = {}
def record_positive(name: str, value: I, threshold: Q = Q(0)):
    checks[name] = value.lo > threshold
    interval_results[name] = {
        # Decimal values are for reading only; pass/fail uses Fractions.
        'lower_decimal': float(value.lo), 'upper_decimal': float(value.hi),
        'strict_lower_comparison': str(threshold),
        'passed_exact_rational_comparison': checks[name],
    }

envelope = Q(9,4*10**12)  # (1.5e-6)^2 = 2.25e-12
checks.update({
    'a_identity': a == 2000000000000,
    'b_identity': b == 4,
    'kappa_in_preselected_envelope': 0 < kappa <= envelope,
    'a_at_least_100': a >= 100,
    'b_at_least_2': b >= 2,
    'T_at_least_10': T >= 10,
    'R0_greater_than_3': R0 > 3,
    'R_at_least_16_R0': R >= 16*R0,
    'b_less_than_a_over_100': b < a/100,
    'ellipse_small_energy': W <= a/64,
    'rho_at_least_two': rho.lo >= 2,
    'U_less_than_a': U < a,
})
record_positive('uniform_reference_margin_above_one_half',
                7*sq(R0)-4*pi-372000*sq(envelope), Q(1,2))
record_positive('negative_mass_exponent_vacuum', I.p(CN)-2*pi*sq(R0+Q(1,2)))
record_positive('negative_mass_exponent_repair', I.p(CN)-4*pi-372000*sq(envelope))
record_positive('moment_exponent_margin', 4-lg(6)-I.p(CN)/sq(R))
record_positive('reference_vacuum_finite', Q(5,7)*sq(a*T)-lg(2048*a*T))
record_positive('reference_repair_finite', sq(a*b)/2-(lg(4*a)+lg(T)/2))
# k <= x, k+1 <= x+1 give floor-independent lower bounds for scaling.
record_positive('initial_selector_reserve', (4-lg(6))*x-lg(12288)-5*(x+1).log())
record_positive('initial_negative_mass_reserve',
                (4-lg(6))*x-CN*sq(a*b)-lg(12288*3304)-lg(a)
                -2*lg(T+1)-3*(x+1).log())
A_tail = Q(3000002)
record_positive('uniform_tail_positivity',
                sq(a*T)/2-lg(600000)-6*lg(A_tail*(a+T)))
record_positive('uniform_tail_selector_reserve',
                8*sq(a*T)-lg(6400000)-lg(T+1)-11*lg(A_tail*(a+T)))

# Keep the four exterior terms separate. The direct anchor is supported
# at e >= 2B, unlike the other three terms. Each gets a 1/32 budget.
log_error_bounds = {}
for name, coefficient, exponent, extra in [
    ('raw', Q(0), A_induced, lg(128)),
    ('inverse', Q(51118), A_induced, I.p(0)),
    ('induced_anchor', Q(230230), A_induced, I.p(0)),
    ('direct_anchor', Q(371116), A_direct, lg(2)/2),
]:
    cost = 2*coefficient + Q(372000)/R
    margin = lambda_-exponent-cost*delta
    uniform_log = (-x*margin+4*coefficient+7/delta+lambda_+pref_log+extra)
    decay = -h*sq(a*B) if name != 'direct_anchor' else gamma*sq(a*B)-7*sq(2*a*B)
    direct_log = pref_log+source_log+coefficient*B+decay+extra
    record_positive(name+'_asymptotic_margin', margin)
    record_positive(name+'_finite_budget_direct', -lg(32)-direct_log)
    record_positive(name+'_finite_budget_uniform', -lg(32)-uniform_log)
    record_positive(name+'_scaling_coefficient', margin*x, Q(4))
    log_error_bounds[name] = {
        'direct_upper_decimal': float(direct_log.hi),
        'uniform_upper_decimal': float(uniform_log.hi),
    }
# Growth coefficients ensure persistence for a -> r*a, r >= 1.
record_positive('reference_vacuum_scaling_coefficient', Q(5,7)*sq(a*T), Q(2))
record_positive('reference_repair_scaling_coefficient', sq(a*b)/2, Q(3,2))
record_positive('initial_reserve_scaling_coefficient', (4-lg(6))*x, Q(5))
record_positive('negative_reserve_scaling_coefficient', (4-lg(6))*x-CN*sq(a*b), Q(6))
record_positive('tail_positivity_scaling_coefficient', sq(a*T)/2, Q(6))
record_positive('tail_reserve_scaling_coefficient', 8*sq(a*T), Q(12))

# On the entire preselected envelope, the direct-anchor asymptotic test
# is easier than the induced-anchor test. Raw/inverse are also easier.
record_positive('direct_anchor_dominance_on_envelope',
                14-7*sq(2)-281772*sq(R*envelope))
# A rational inner point near the analytic Lambert-W endpoint.
cap = Q(216,10**14)  # 2.16e-12
cap_delta = sq(R*cap)
C_induced = Q(460460)+Q(372000)/R
record_positive('certified_rational_range_endpoint_2_16e_minus_12',
                (I.p(eta)/cap_delta).log()-A_induced-C_induced*cap_delta)
checks['rational_range_endpoint_inside_envelope'] = cap <= envelope

report = {
    'status': 'all_parameter_inequalities_verified' if all(checks.values()) else 'failed',
    'scope': 'Numerical inequalities under the cited analytic premises; not a spectrum or a formal proof of the underlying analytic theorems.',
    'parameters': {key: str(value) for key,value in {
        'kappa': kappa, 'K': K, 'a': a, 'b': b, 'R0': R0, 'R': R, 'C_N': CN,
        'eta': eta, 'tau0': Q(1,64), 'K_star': 1500000, 'c_budget': Q(1,64),
        'T': T, 'U': U, 'W': W, 'B0': B, 'k_initial': k,
        'preselected_kappa_envelope': envelope,
        'certified_rational_range_inner_endpoint': cap,
    }.items()},
    'check_count': len(checks), 'checks': checks, 'interval_results': interval_results,
    'log_error_bounds': log_error_bounds,
    'underlying_analytic_theorems_formally_verified': False,
    'spectrum_computed': False,
}
out = Path(__file__).with_name('verification.json')
out.write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps({
    'status': report['status'], 'check_count': len(checks),
    'failed_checks': [key for key,value in checks.items() if not value],
    'log_error_bounds': log_error_bounds, 'output': str(out),
}, indent=2))
if not all(checks.values()):
    raise SystemExit(1)
