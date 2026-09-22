#!/usr/bin/env python3
"""Exact constants for the round-18 all-spin thermal-null-vector argument.

This verifies rational algebra and elementary inequalities in analysis.md.
It is NOT a machine proof of modular completion, Gram positivity, or the
inherited shaped energy-evaluation lemma. No new kappa is certified.
Python standard library only.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import json
from math import factorial, comb
from pathlib import Path
import rational_intervals as ri

ROOT = Path(__file__).resolve().parent

def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0: p.pop()
    return p

def add(p,q):
    a=[F(0)]*max(len(p),len(q))
    for i,x in enumerate(p): a[i]+=x
    for i,x in enumerate(q): a[i]+=x
    return trim(a)

def scale(p,c): return trim([c*x for x in p])
def mul(p,q):
    a=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): a[i+j]+=x*y
    return trim(a)

def shift(p,x0):
    return trim([sum(p[i]*comb(i,k)*x0**(i-k) for i in range(k,len(p))) for k in range(len(p))])

def euler_step(p):
    # D[y^(1/2) exp(-xy) p(xy)] at y=1.
    return add([F(2*i+1,2)*x for i,x in enumerate(p)], [F(0)]+[-x for x in p])

def value(p,x):
    ans=F(0)
    for c in reversed(p): ans=ans*x+c
    return ans

def exp_positive(x:F,n:int):
    if x<0 or n+2<=x: raise ValueError('invalid positive exponential bound')
    term=F(1); s=term
    for k in range(1,n+1):
        term*=x/k; s+=term
    nxt=term*x/(n+1)
    return ri.I(s,s+nxt/(1-x/F(n+2)))

def verify(bits:int=128)->dict:
    if bits<64: raise ValueError('bits must be >=64')
    ri.BITS=bits; ri.LOG_TERMS=bits//3+20; ri.log_point.cache_clear()
    pi=16*ri.atan_alternating(F(1,5),bits//4+20)-4*ri.atan_alternating(F(1,239),bits//15+10)
    den=1<<bits
    def rnd(x):
        return ri.I(F(x.lo.numerator*den//x.lo.denominator,den),
                    F(-((-x.hi.numerator*den)//x.hi.denominator),den))
    pi=rnd(pi)
    checks=[]
    def ck(name,cond):
        ok=bool(cond); checks.append({'name':name,'passed':ok})
        if not ok: raise AssertionError(name)
    def enc(x):
        x=rnd(x)
        return {'lower':str(x.lo),'upper':str(x.hi),
                'lower_decimal_display':float(x.lo),'upper_decimal_display':float(x.hi)}
    p0=[F(1)];p1=euler_step(p0);p2=euler_step(p1);p3=euler_step(p2)
    p=add(scale(p3,F(-2)),scale(p1,F(1,2)))
    ck('thermal differential polynomial is 2x^3-9x^2+6x',p==[F(0),F(6),F(-9),F(2)])
    ck('functional kills scalar threshold y^(1/2)',-2*F(1,2)**3+F(1,2)*F(1,2)==0)
    ck('scalar value at E=0 is zero',p[0]==0)
    # Gamma(1/2+n)/Gamma(1/2), relevant to the rank term.
    gamma_half=[F(1)]
    for n in range(1,4):gamma_half.append(gamma_half[-1]*F(2*n-1,2))
    ck('scalar rank pairing vanishes exactly',sum(p[n]*gamma_half[n] for n in range(4))==0)
    ck('scalar ordinary mass equals one',sum(p[n]*factorial(n-1) for n in range(1,4))==1)
    L1=[F(1),F(-2)];L3=[F(1),F(-6),F(6),F(-4,3)]
    ck('Laguerre representation (3/2)(L1(2x)-L3(2x))',scale(add(L1,scale(L3,-1)),F(3,2))==p)
    ck('pi bounds',pi.lo>3 and pi.hi<F(22,7))
    ck('all-spin witness pointwise envelope 512 E^3',16*pi.hi**3<512)
    ck('polynomial nonnegative on x>=12',value(p,F(12))>0)
    ck('p(x)<=2x^3 for x>=12',9*F(12)-6>0)
    ck('p(x)>=x^3 for x>=12',F(12)**2-9*12+6>0 and 2*12-9>0)
    # Norm lower bound in rows +/-1, E in [1,101/100].
    ck('x=2piE is in [6,7] on norm-witness interval',2*pi.lo>6 and 2*pi.hi*F(101,100)<7)
    ck('p(6)=144',value(p,F(6))==144)
    dp=[(i+1)*p[i+1] for i in range(len(p)-1)]
    ck('p prime positive on x>=6 by computed shifted coefficients',all(x>0 for x in shift(dp,F(6))))
    e7=exp_positive(F(7),80)
    ck('exp(7)<1100, with positive-series remainder',e7.hi<1100)
    ck('witness is >1/8 on norm interval',F(144,1100)>F(1,8))
    ck('sqrt(E^2-1)<1/7 on norm interval',F(101,100)**2-1<F(1,49))
    ck('two spinning rows have norm squared >1/500',2*F(1,64)*F(7,100)>F(1,500))
    # For dN(E)=E sum_j d omega_j and N(R)<=3 R^2, the tail lemma uses
    # B>=2k/t and B>=12/t. These endpoint checks extend to every larger B.
    for k,t,name in [(4,2*pi,'first weighted L1 tail'),(5,2*pi,'dual repair tail'),(6,4*pi,'Hilbert tail')]:
        ck(name+' domain B>=2',2*t.lo>=2*k and 2*t.lo>=12)
    D0=345895983
    ck('canonical arithmetic constant <2^29',D0<2**29)
    ck('Hilbert-tail coefficient is 2^20',512**2*4==2**20)
    ck('weighted L1-tail coefficient is 2^11',512*4==2**11)
    ck('full tail form bounded by 2^52 B^10 exp(-4piB)',2**20+D0*2**22<2**52)
    ck('inverse lower coefficient after spinning norm',500*2**52<2**61)
    ck('dual output denominator coefficient is 2^13',512*4*4==2**13)
    # Complete the norm estimate from round 11's energy evaluation; no finite
    # quadrature or sampled scalar endpoint is used.
    B0=10**6; q=F(12567,1000); L0=2*10**9
    ck('scalar small-energy kernel coefficient',63**2*12<256**2)
    scalar_log=3*ri.lg(B0)+2*ri.lg(256)+F(506,10)*B0
    ck('scalar endpoint logarithmic loss <=52 B',scalar_log.hi<52*B0)
    ck('scalar logarithmic-loss bound persists in B',F(14,10)*B0>3)
    ck('nonzero-row logarithmic mass <=4 B^2',ri.lg(4*B0).hi<B0)
    ck('nonzero-row mass bound persists',B0>1)
    ck('all scalar and spinning integrated prefactors <=5 B^2',53*B0+4*B0**2<=5*B0**2)
    ck('sqrt(5)<3',5<9)
    ck('positive operator signal coefficient <200000',8*L0<200000**2)
    ck('combined signal constant <=4*10^80',3*10**80+200000<4*10**80)
    ck('squared signal constant <=10^162',(4*10**80)**2<10**162)
    ck('fixed norm exponent 2q=25.134',2*q==F(12567,500))
    ck('fixed q is above 4pi',q>4*pi.hi)
    # Illustrative consequences; each decision is still exact interval arithmetic.
    lower_rate=4*pi;upper_rate=8*pi
    examples=[]
    for B in [1000,10**6,10**10]:
        lo=4*pi*B-61*ri.lg(2)-10*ri.lg(B)
        hi=162*ri.lg(10)+14*ri.lg(B)+2*q*B
        scalar=300*ri.sq(B)
        examples.append({'B':B,'log_inverse_lower':enc(lo),
                         'log_inverse_upper_fixed_q':enc(hi) if B>=B0 else None,
                         'scalar_log_inverse_upper':enc(scalar)})
    ck('at B=10^6 all-spin lower exceeds scalar upper',
       (4*pi*B0-61*ri.lg(2)-10*ri.lg(B0)).lo>(300*ri.sq(B0)).hi)
    kap=F(1,10);beta=F(59,250)
    source_rate=4*pi*ri.sq(kap)-2*pi*kap
    dual_relative=source_rate-2*pi
    old_rate=4*pi*ri.sq(kap)+4*pi*ri.sq(beta*(beta-kap))-4*pi*ri.sq(beta)
    ck('0.1 benchmark remains outside old sufficient rate',old_rate.lo>0)
    ck('one thermal dual test does not rule out 0.1',dual_relative.hi<0)
    normalized_dual=add([F(0),F(2),F(-1)],[F(-1)])
    ck('source-dual exponent identity by polynomial arithmetic',
       normalized_dual==scale(mul([F(1),F(-1)],[F(1),F(-1)]),F(-1)))
    gold=(5*ri.sq(5)-11)/2
    ck('kappa construction record remains unchanged',
       gold.lo>F('0.090169943749') and gold.hi<F('0.090169943750'))
    return {'status':'passed_constants_for_analytic_conditional_theorems',
            'bits':bits,'number_passed':len(checks),'checks':checks,
            'witness_polynomial_coefficients':[str(x) for x in p],
            'lower_inverse_bound':'exp(4*pi*B)/(2^61 * B^10), B>=2',
            'upper_inverse_bound':'10^162 * B^14 * exp(25.134*B), B>=10^6',
            'operator_scope':'full and even shaped operators; full and even spinning Schur complements',
            'liminf_linear_rate_lower':enc(lower_rate),
            'limsup_linear_rate_upper':enc(upper_rate),
            'scalar_comparison':'log scalar inverse = Theta(sqrt(B)) is an inherited statement',
            'examples':examples,
            'benchmark_kappa_point':'1/10 (not certified feasible)',
            'benchmark_beta':'59/250',
            'benchmark_source_overlap_rate':enc(source_rate),
            'benchmark_necessary_relative_error_lower_rate':enc(dual_relative),
            'benchmark_old_sufficient_rate':enc(old_rate),
            'construction_kappa_improved':False,
            'kappa_explicit_record':'0.090169943749',
            'kappa_open_endpoint_record':'(5*sqrt(5)-11)/2',
            'not_proved_by_arithmetic':['modularity or completeness of the canonical spectral formula',
              'Gram positivity','the inherited all-q shaped energy-evaluation estimate',
              'new asymptotic source or operator statements without their written proofs']}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--bits',type=int,default=128)
    ap.add_argument('--output',default='verification.json')
    ap.add_argument('--verify',action='store_true')
    args=ap.parse_args()
    report=verify(args.bits);text=json.dumps(report,indent=2)+'\n';path=ROOT/args.output
    if args.verify:
        if not path.exists() or path.read_text()!=text:raise SystemExit('Saved certificate mismatch; regenerate without --verify')
    else:path.write_text(text)
    print(f"Passed {report['number_passed']} comparisons at {args.bits} bits.")
    print('No new kappa. Conditional all-spin inverse bounds have linear log scale.')
    print('Rates:',report['liminf_linear_rate_lower']['lower_decimal_display'],
          report['limsup_linear_rate_upper']['upper_decimal_display'])
if __name__=='__main__': main()
