#!/usr/bin/env python3
"""Enclose endpoints of explicit SUFFICIENT inequalities (not optimal spectra).

Uses the exact rational interval routines in certify_kappa.py. It encloses
roots by monotonic bisection; Lambert W is only a convenient formula in the
accompanying research note. Standard-library only.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from certify_kappa import I, pi_interval, sqrt_q, log_i, log_q, floor_q, ceil_q

def positive_root(eta, D, C):
    # h(t)=log(eta/t)-D-C*t is strictly decreasing for C>0.
    eta, D, C = [v if isinstance(v,I) else I.point(v) for v in (eta,D,C)]
    def h(t):
        return log_i(eta/t)-D-C*t
    lo, hi = F(1,10**10), F(1,100)
    assert h(lo).lo>0 and h(hi).hi<0
    for _ in range(76):
        mid=(lo+hi)/2
        val=h(mid)
        if val.lo>0:
            lo=mid
        elif val.hi<0:
            hi=mid
        else:
            # All parameter uncertainty is contained in this narrow interval;
            # stop rather than using an ambiguous sign.
            break
    return I(lo,hi)

def square(v):
    assert v.lo>=0
    return I(v.lo*v.lo,v.hi*v.hi)

def decimal_q(q, places=26, upper=False):
    scale=10**places
    n=ceil_q(q*scale) if upper else floor_q(q*scale)
    sign='-' if n<0 else ''
    n=abs(n)
    return f'{sign}{n//scale}.{n%scale:0{places}d}'

def show(v,places=26):
    return {'lower':decimal_q(v.lo,places),'upper':decimal_q(v.hi,places,True)}

def main():
    pi=pi_interval();rt2=sqrt_q(F(2)); eta=F(1,8)
    Rmin=square(31/(4-log_q(F(6))))
    D1=4*pi-(7-pi/4)*rt2
    D2=4*pi+pi/4*rt2-14
    records={}
    for label,R in [('R1024',I.point(1024)),('R200',I.point(200)),('R_limit',Rmin)]:
        C1=460460+372000/R
        C2=742232+372000/R
        t1=positive_root(eta,D1,C1)
        t2=positive_root(eta,D2,C2)
        k1=square(t1)/R
        k2=square(t2)/R
        assert k1.hi<k2.lo
        records[label]={'R':show(R,20),'induced_anchor_root':show(k1,29),
                        'direct_anchor_root':show(k2,29),
                        'active_constraint':'induced_anchor'}
    oldC=746000+F(372000,1024)
    old=square(positive_root(eta,13,oldC))/1024
    result={
        'scope':'Endpoints of the explicitly stated sufficient exponential estimates, with fixed k=floor(sqrt(aU)), eta=1/8, H=exp(7sqrt(aE)), R0=5, CN=31. Not a necessary bound on the construction.',
        'conditional_on_repository_analytic_lemmas':True,
        'root_method':'Exact rational interval bisection, with pi/sqrt/log interval enclosures.',
        'R_min_from_moment_inequality':show(Rmin,20),
        'old_coarse_bracket_root_R1024':show(old,33),
        'new_roots':records,
        'supremum_not_endpoint_admissibility':'R must be strictly greater than R_min; the limiting value is not certified as attainable.',
    }
    out=Path(__file__).with_name('thresholds.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
