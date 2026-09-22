#!/usr/bin/env python3
"""Numerical constants for the round-16 scalar inverse upper bound.

All decisions use rational enclosures. This script verifies the constants in
analysis.md, not its functional-analytic theorems, and does not improve kappa
or compute a spectrum. External zeta input: Leong, arXiv:2405.04869v5,
Corollary 4, |1/zeta(1+it)| <= 29.388 log(t), t >= 2.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import rational_intervals as ri

ROOT = Path(__file__).resolve().parent

def verify(bits: int = 128) -> dict:
    if bits < 64:
        raise ValueError('bits must be >= 64')
    ri.BITS = bits
    ri.LOG_TERMS = bits // 3 + 20
    ri.log_point.cache_clear()
    pi = 16*ri.atan_alternating(F(1,5), bits//4+20) - 4*ri.atan_alternating(F(1,239), bits//15+10)
    den_internal = 1 << bits
    def round_interval(x: ri.I) -> ri.I:
        return ri.I(F((x.lo.numerator*den_internal)//x.lo.denominator, den_internal),
                    F(-((-x.hi.numerator*den_internal)//x.hi.denominator), den_internal))
    pi = round_interval(pi)
    tests = []
    def check(name: str, assertion: bool) -> None:
        passed = bool(assertion)
        tests.append({'name': name, 'passed': passed})
        if not passed:
            raise AssertionError(name)
    def enc(x: ri.I) -> dict:
        # Store outward dyadic enclosures; pass/fail uses the original rationals.
        den = 1 << bits
        lo = F((x.lo.numerator*den)//x.lo.denominator, den)
        hi = F(-((-x.hi.numerator*den)//x.hi.denominator), den)
        return {'lower': str(lo), 'upper': str(hi),
                'lower_decimal_display': float(lo), 'upper_decimal_display': float(hi)}

    # Exact Euler--Maclaurin small-frequency control of d(s).
    check('EM product bound for |Im z|<=2', 5*8*13*20 < 102**2)
    check('EM fourth remainder equals 17/480 majorant', F(102,2880) == F(17,480))
    check('real part of d(it) exceeds one half on |t|<=1', F(3,5)-F(17,480)>F(1,2))
    check('cubic numerator upper bound', 4*8*13 < 22**2)
    check('small-frequency d modulus is below 5/4', 1+F(1,6)+F(11,360)+F(17,480)<F(5,4))
    check('inverse d on small frequencies below two', F(480,271)<2)
    # For t>=1, reciprocal zeta plus the rational factor.
    check('rational factor bound sqrt(5)/2 <9/8', F(5,4)<F(81,64))
    check('Leong reciprocal constant rounds to 34', F('29.388')*F(9,8)<34)
    check('elementary zeta upper bound log(tau)+4 suffices', 4 < 33*ri.lg(2).lo)
    check('Euler-summation additive bound below four', F(21,8)+ri.lg(F(3,2)).hi<4)
    # log(2t)/t^(1/64) has maximum (64/e)*2^(1/64).
    check('elementary lower bound e>8/3', 1+1+F(1,2)+F(1,6)+F(1,24)>F(8,3))
    check('2^(1/64)<17/16 by binomial lower bound', 1+64*F(1,16)>2)
    check('global Sobolev multiplier constant 1000', 34*64*F(3,8)*F(17,16)<1000)
    delta=F(1,64); r=F(1,4); theta=delta/r
    check('interpolation fraction is 1/16',theta==F(1,16))

    # Eigenvector regularity of the actual canonical scalar kernel.
    check('pi bounds used in kernel derivative', pi.hi*pi.hi<10 and pi.lo>3)
    check('raw plus rank scalar kernel bound below 63 sqrt(x)', 12+8*pi.hi<63)
    check('quadratic derivative coefficient below 134',8*10*F(5,3)<134)
    check('boundary plus derivative variation <=700 B^2',126+24+4*134<700)
    check('quarter root of two below 6/5', F(6,5)**4>2)
    check('Mellin Sobolev norm bounded by 2000 B^2',2+4*F(6,5)*700**2<2000**2)

    # Full Hankel-space proof, not a finite matrix.
    A=3+2*ri.sq(2); rho=F(16); v=F(41,10)
    logA=A.log(); logratio=(rho/A).log()
    check('target Chebyshev factor below six',A.hi<6)
    check('ellipse height below four',F(255,64)<4)
    check('observation Chebyshev tail coefficient below one',F(2,15)<1)
    check('target Chebyshev tail coefficient below two',(2*A/(rho-A)).hi<2)
    check('combined reconstruction tail coefficient valid', F(3,1)**2 < 4*8)
    check('degree ceiling bound n<=5 omega on omega>=500',v*500+2<5*500)
    hankel_tail_rate=v*logratio-4
    check('Hankel tail rate exceeds 7/50',hankel_tail_rate.lo>F(7,50))
    tail_log=ri.lg(10)+5*ri.lg(500)-F(7,50)*500
    check('entire Hankel remainder below 1/2 at omega=500',tail_log.hi < -ri.lg(2).hi)
    check('Hankel remainder decreases for every omega>=500',F(7,50)*500>5)
    hankel_signal_margin=15-2*v*logA
    check('Hankel signal absorbs prefactor into exp(15 omega)',(500*hankel_signal_margin-2*ri.lg(120*500)).lo>0)
    check('Hankel signal absorption persists',500*hankel_signal_margin.lo>2)
    check('B>=1000 implies omega>=500',(4*pi*ri.sq(2000)).lo>500)

    # Algebra in the interpolation/transfer inequality.
    raise_power=1/(1-theta)
    check('Hankel exponent becomes 16 omega',15*raise_power==16)
    check('arithmetic multiplier exponent',4*raise_power==F(64,15))
    check('Sobolev bound exponent',2*(1+theta)*raise_power==F(34,15))
    check('factor of two exponent',theta*raise_power==F(1,15))
    check('power of B in full inverse bound',2*F(34,15)==F(68,15))
    log_pref=ri.lg(2)/15+F(64,5)*ri.lg(10)+F(34,15)*ri.lg(2000)
    exponential_coeff=64*pi*ri.sq(2)
    simplified_margin=(300-exponential_coeff)*ri.sq(1000)-log_pref-F(68,15)*ri.lg(1000)
    check('explicit full scalar inverse upper bound exp(300 sqrt B)',simplified_margin.lo>0)
    check('absorption derivative positive for every B>=1000',((300-exponential_coeff)*ri.sq(1000)/2).lo>F(68,15))
    check('large minimum eigenvalue case is harmless',300*ri.sq(1000).lo>ri.lg(2).hi)

    # Mobius/Dirichlet inverse identity, finite algebra check only.
    def mobius(n: int) -> int:
        ans=1; p=2
        while p*p<=n:
            if n%p==0:
                n//=p;ans=-ans
                if n%p==0:return 0
                while n%p==0:n//=p
            p+=1
        if n>1:ans=-ans
        return ans
    check('Mobius Dirichlet inverse coefficients through 128',all(sum(mobius(d) for d in range(1,n+1) if n%d==0)==(1 if n==1 else 0) for n in range(1,129)))
    check('Mellin integral inverse rational factors',all((1+1/(2*s))*(2*s/(1+2*s))==1 for s in [F(1,8),F(1,2),F(1),F(3,2)]))
    # The actual coupled theorem does not assert a residual spectral gap.
    check('shaped spinning norm gives coefficient 16 L0 B^3',2*(2**3)==16)
    gold=(5*ri.sq(5)-11)/2
    check('golden kappa endpoint is unchanged',gold.lo>F('0.09016994374947424') and gold.hi<F('0.09016994374947425'))
    examples=[]
    for B in [1000,10**6,10**10]:
        omega=4*pi*ri.sq(2*B)
        log_upper=16*omega+log_pref+F(68,15)*ri.lg(B)
        Y=2*pi*ri.sq(2*B)
        log_lower=omega-ri.lg(2000000)-5*Y.log()
        examples.append({'B':B,'log_inverse_lower_bound':enc(log_lower),
                         'log_inverse_upper_bound':enc(log_upper),
                         'simplified_log_upper':enc(300*ri.sq(B))})
    return {
        'status':'passed_constants_for_analytic_scalar_upper_bound',
        'bits':bits,'number_passed':len(tests),'checks':tests,
        'analytic_conclusion':'||(P_B^00)^-1|| <= exp(300 sqrt(B)) for B>=1000, under the scalar Mellin realization and the listed unconditional zeta bound',
        'not_a_machine_proof_of':'Mellin realization, support theorem, Hankel transform, functional interpolation, or full-spin coercivity',
        'kappa_improved':False,'all_spin_inverse_bound_improved':False,
        'hankel_remainder_rate':enc(hankel_tail_rate),
        'hankel_remainder_log_upper_at_500':enc(tail_log),
        'scalar_log_prefactor_constant':enc(log_pref),
        'scalar_sqrt_B_coefficient_before_final_rounding':enc(exponential_coeff),
        'final_absorption_margin_at_B1000':enc(simplified_margin),
        'examples':examples,
        'external_input':{'source':'Nicol Leong, arXiv:2405.04869v5, Corollary 4','bound':'|1/zeta(1+it)|<=29.388 log(t), t>=2','conditional_on_RH':False}}

def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--bits',type=int,default=128)
    ap.add_argument('--output',default='verification.json')
    ap.add_argument('--verify',action='store_true')
    args=ap.parse_args()
    report=verify(args.bits)
    text=json.dumps(report,indent=2)+'\n'
    path=ROOT/args.output
    if args.verify:
        if not path.exists() or path.read_text()!=text:
            raise SystemExit('Certificate missing or mismatch; regenerate without --verify.')
    else:
        path.write_text(text)
    print(f"Passed {report['number_passed']} exact constant comparisons at {args.bits} bits.")
    print('New scalar inverse UPPER bound; no new kappa or all-spin coercivity claimed.')
    print('sqrt(B) coefficient before rounding:',report['scalar_sqrt_B_coefficient_before_final_rounding']['upper_decimal_display'])
if __name__=='__main__':
    main()
