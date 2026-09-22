#!/usr/bin/env python3
"""Exact rational certificate for a sufficient Conjecture-D parameter domain.

This verifies arithmetic implications of the cited repository inequalities.
It does NOT verify the canonical kernel, finite-band inverse, anchor, modular
repair, quadrature, or convergence theorems themselves. No spectrum is computed.
Standard-library only; no floating-point arithmetic is used in the certificate.

Run: python certify_kappa.py --output certificate.json
"""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import json
from pathlib import Path

@dataclass(frozen=True)
class I:
    lo: F
    hi: F
    def __post_init__(self):
        object.__setattr__(self, 'lo', F(self.lo))
        object.__setattr__(self, 'hi', F(self.hi))
        if self.lo > self.hi:
            raise ValueError('Inverted interval')
    @staticmethod
    def point(x):
        return I(F(x), F(x))
    def __add__(self, other):
        other = as_i(other)
        return I(self.lo + other.lo, self.hi + other.hi)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi, -self.lo)
    def __sub__(self, other):
        return self + -as_i(other)
    def __rsub__(self, other):
        return as_i(other) + -self
    def __mul__(self, other):
        other = as_i(other)
        v = [self.lo*other.lo, self.lo*other.hi,
             self.hi*other.lo, self.hi*other.hi]
        return I(min(v), max(v))
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = as_i(other)
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError('Interval includes zero')
        return self * I(1/other.hi, 1/other.lo)
    def __rtruediv__(self, other):
        return as_i(other) / self

def as_i(x):
    return x if isinstance(x, I) else I.point(x)

DIGITS = 24
TERMS = 32

def sqrt_q(q: F) -> I:
    q = F(q)
    if q < 0:
        raise ValueError('Negative square-root argument')
    scale = 10**DIGITS
    n = isqrt((q.numerator * scale**2)//q.denominator)
    low = F(n, scale)
    return I(low, low if low*low == q else F(n+1, scale))

def sqrt_i(v) -> I:
    v = as_i(v)
    return I(sqrt_q(v.lo).lo, sqrt_q(v.hi).hi)

@lru_cache(maxsize=512)
def log_unit(q: F) -> I:
    """Enclose log(q), 1 <= q <= 2, with its positive atanh series."""
    if not 1 <= q <= 2:
        raise ValueError('Unscaled logarithm argument')
    z = (q-1)/(q+1)
    z2 = z*z
    term = z
    total = F(0)
    for n in range(TERMS):
        total += 2*term/(2*n+1)
        term *= z2
    # First omitted term has exponent 2*TERMS+1. Denominators only grow.
    remainder = 2*term/((2*TERMS+1)*(1-z2))
    return I(total, total+remainder)

@lru_cache(maxsize=1024)
def log_q(q: F) -> I:
    q = F(q)
    if q <= 0:
        raise ValueError('Nonpositive logarithm argument')
    n = q.numerator.bit_length() - q.denominator.bit_length()
    scale = F(2**n) if n >= 0 else F(1, 2**(-n))
    v = q/scale
    if v < 1:
        n -= 1
        v *= 2
    elif v >= 2:
        n += 1
        v /= 2
    return log_unit(v) + n*log_unit(F(2))

def log_i(v) -> I:
    v = as_i(v)
    return I(log_q(v.lo).lo, log_q(v.hi).hi)

def atan_inverse(q: int) -> I:
    """Alternating-series enclosure for arctan(1/q)."""
    z = F(1, q)
    term = z
    total = F(0)
    for n in range(TERMS):
        total += (-1 if n % 2 else 1)*term/(2*n+1)
        term *= z*z
    next_term = (-1 if TERMS % 2 else 1)*term/(2*TERMS+1)
    return I(min(total, total+next_term), max(total, total+next_term))

def pi_interval() -> I:
    # Machin's identity; both arctangent arguments are positive and < 1.
    return 16*atan_inverse(5) - 4*atan_inverse(239)

def floor_q(q: F) -> int:
    return q.numerator//q.denominator

def ceil_q(q: F) -> int:
    return -((-q.numerator)//q.denominator)

def exact_floor_sqrt(q: F) -> int:
    v = isqrt(q.numerator//q.denominator)
    assert F(v*v) <= q < F((v+1)**2)
    return v

def describe(v: I):
    """Outward-rounded integer enclosure; no decimal conversion is needed."""
    return {'lower_integer': floor_q(v.lo), 'upper_integer': ceil_q(v.hi)}

def certify():
    kappa = F(1, 2_000_000_000_000)
    a = F(4_000_000_000_000)
    K = 1_240_000_000_000
    b = kappa*a
    R0, R, CN = F(5), F(200), F(31)
    eta, tau0 = F(1,8), F(1,64)
    T, U = R0*b, R*b
    W, B = U+1, 2*U+4
    x = sqrt_q(a*U)
    k = exact_floor_sqrt(a*U)
    pi = pi_interval()
    gamma = pi/4
    sqrt2 = sqrt_q(F(2))
    rho = eta*sqrt_q(a/W)
    lrho = log_i(rho)
    A = 3_000_002
    checks = []

    def truth(name, condition, detail=None):
        result = {'name': name, 'passed': bool(condition)}
        if detail is not None:
            result['detail'] = detail
        checks.append(result)
        if not condition:
            raise AssertionError(name)

    def positive(name, margin, stronger_than=0):
        margin = as_i(margin)
        truth(name, margin.lo > F(stronger_than),
              {'margin': describe(margin), 'required_lower_bound': str(stronger_than)})

    truth('parameter relation a=100K/31', a == F(100*K,31))
    truth('gap energy b=2', b == 2)
    truth('fixed auxiliary envelope 0<kappa<=2^-40', 0 < kappa <= F(1,2**40))
    truth('a>=100 and b>=2', a >= 100 and b >= 2)
    truth('R>=16R0, the geometric condition', R >= 16*R0)
    truth('R0>3 and T>=10', R0>3 and T>=10)
    truth('initial low-energy ellipse regime W<=tau0*a', W <= tau0*a)
    truth('rho_star>=2', rho.lo >= 2)
    truth('U<=a', U <= a)
    truth('initial degree is exactly 40000000', k == 40_000_000 and x.lo == k == x.hi)
    truth('pointwise majorants gamma<1 and 2gamma<7', gamma.hi < 1 and 2*gamma.hi < 7)
    truth('4pi<13', 4*pi.hi < 13)
    positive('reference exponent margin uniformly on envelope exceeds 1/2',
             7*sqrt_q(R0)-13-F(372000,2**20), F(1,2))
    truth('CN dominates upper reference exponent throughout envelope',
          CN > 13+F(372000,2**20))
    truth('CN^2>169*(R0+1/2)', CN*CN > 169*(R0+F(1,2)))

    # These conditions replace the unnecessary conservative R>=CN^2 rule.
    moment1 = 4*x-log_q(F(12288))-5*log_q(F(k+1))-k*log_q(F(6))
    moment2 = (4*x-k*log_q(F(6))-CN*sqrt_q(a*b)
               -log_q(F(12288*3304))-log_q(a)-2*log_q(T+1)-3*log_q(F(k+1)))
    ref1 = F(5,7)*sqrt_q(a*T)-log_q(2048*a*T)
    ref2 = sqrt_q(a*b)/2-log_i(4*a*sqrt_q(T))
    tail1 = sqrt_q(a*T)/2-log_q(F(600000))-6*log_q(A*(a+T))
    tail2 = 8*sqrt_q(a*T)-log_q(F(6400000))-log_q(T+1)-11*log_q(A*(a+T))
    for name, margin, scaling_log_power in [
        ('A5 reference vacuum remainder', ref1, 2),
        ('A5 reference repair', ref2, F(3,2)),
        ('A11 initial design reserve', moment1, 5),
        ('A11 initial signed-moment positivity', moment2, 6),
        ('A12 all-tail moment positivity', tail1, 6),
        ('A13 all-tail design reserve', tail2, 12),
    ]:
        positive(name, margin)
        # At a=r*a0 all positive leading terms scale by r, while the log
        # losses grow at most by q*log(r); log(r)<=r-1 proves persistence.
        positive(name+' persists for every a>=a0', margin, scaling_log_power)

    positive('asymptotic signed moment margin (4-log6)*sqrt(R)-CN',
             (4-log_q(F(6)))*sqrt_q(R)-CN)
    positive('strict Conjecture-D gap violation at a0',
             a-(2+kappa)/(12*kappa))
    truth('tail degree lower bound K_star=1500000 and upper A',
          1_500_000 == (A-2)//2)
    positive('tail error exponential reserve using log2>1/2', log_q(F(2))-F(1,2))
    truth('tail completion exponent reserve', 1_500_000//2-746015 == 3985)
    truth('combined invariant budget is below one', F(1,2)+F(1,8)+F(1,64) == F(41,64)<1)

    # Full total source bound CG29; absolute variation is summed over rows.
    logpref = log_i(6608*a*W*W*sqrt_q(a*B))
    src = 4*pi*sqrt_q(a*W)+372000*b-k*lrho
    ab = sqrt_q(a*B)
    ab_min_scaling = sqrt_q(a*2*U)
    terms = [
        ('raw',0,7-gamma,log_q(F(128))),
        ('low_solve',51118,7-gamma,I.point(0)),
        ('induced_anchor',230230,7-gamma,I.point(0)),
        # The direct remote anchor starts at e=2B, not at B.
        ('direct_anchor',371116,7*sqrt2-gamma,log_q(F(2))/2),
    ]
    errors = []
    for name, C, decay, extra in terms:
        ell = logpref+src+C*B-decay*ab+extra
        truth(name+' contributes less than 1/32 at a0', (ell+log_q(F(32))).hi < 0)
        errors.append({'term':name, 'log_upper_bound_interval':describe(ell)})
        # At a=r*a0: positive exponential costs <= r times their a0 values;
        # decay >= r*sqrt(a0*2U0); k(r)>=r*k0-1; rho(r)>=rho(a0).
        # Total polynomial prefactor grows at most as r^4.
        # Thus log term <= r*S + logpref+extra+logrho0+4log(r).
        # Bounding log(r)<=r and the positive constants by r times themselves
        # gives a strict sufficient all-r condition below.
        S = src+C*B-decay*ab_min_scaling
        family = S+logpref+extra+lrho+4+log_q(F(32))
        truth(name+' contributes less than 1/32 for every a>=a0', family.hi<0,
              {'negative_rate_certificate':describe(family)})
    total_hi = max(e['log_upper_bound_interval']['upper_integer'] for e in errors)
    total = I.point(total_hi)+log_q(F(4))
    truth('complete initial error < exp(-40000000)', total.hi < -40_000_000,
          {'log_total_upper_bound':describe(total)})

    return {
        'status':'passed',
        'scope':{
            'conditional_on_repository_analytic_lemmas':True,
            'arithmetic':'exact rational interval arithmetic; no floating-point checks',
            'spectrum_computed':False,
            'foundational_analytic_proofs_formally_verified':False,
            'sharp_optimality_proved':False,
            'repository_modified':False,
            'statement':'For this fixed kappa and every K>=K0, the cited sufficient inequalities hold with R=200. This is an extension of a sufficient parameter domain, not the existing adopted fixed spectrum.'
        },
        'parameters':{
            'kappa':str(kappa),'a0':str(a),'K0':K,'c0':str(12*a+1),
            'b_at_a0':str(b),'R0':str(R0),'R_initial':str(R),'C_N':str(CN),
            'eta':str(eta),'tau0':str(tau0),'T_at_a0':str(T),
            'U_at_a0':str(U),'W_at_a0':str(W),'B0_at_a0':str(B),
            'k_initial_at_a0':k,'K_star':1_500_000,'tail_budget':'1/64',
            'unused_conservative_constraint':'R>=C_N^2 is replaced by the actual signed-moment inequalities A11.'
        },
        'source_provenance':{
            'repository':'chimingchang/modular-bootstrap',
            'read_commit':'38226da2eb69d3c3b0037e48f0e45699ab3107cf',
            'source_hashes_are_retrieved_metadata_not_recomputed_in_this_script':True,
            'inputs':[
                {'path':'research/conjecture-d/exact-levels/2026-09-15-parameter-selection/theory/auxiliary-bounds.md',
                 'git_blob_sha':'6f07eb4a753545e5fac1e134ccacc08a42bc7117','equations':'A1-A7, A11-A13'},
                {'path':'research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/completion-global-constants.md',
                 'git_blob_sha':'111577955fcf268a7d854c50058894b93e9a5ee7','equations':'CG15-CG19, CG23-CG29'},
                {'path':'research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md',
                 'git_blob_sha':'9e9a032f643b18b2c855ce2e6b0264484a99ee10','equations':'I1-I6, T1-T7'},
            ]
        },
        'interval_method':{'sqrt_decimal_digits':DIGITS,'log_atanh_terms':TERMS,
                           'pi_method':'Machin identity and alternating arctangent enclosures',
                           'display_intervals':'rounded outwards to integers'},
        'checks_passed':len(checks),'checks':checks,'initial_error_terms':errors,
    }

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('certificate.json'))
    args=parser.parse_args()
    result=certify()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(f"PASS: {result['checks_passed']} exact rational checks")
    print('Conditional on the cited analytical lemmas; no spectrum computed.')
    print(f'Wrote {args.output}')

if __name__=='__main__':
    main()
