#!/usr/bin/env python3
"""Standard-library exact-rational verification of a scalar full-space Rayleigh witness.

No eigenvalue lower bound, all-spin coercivity improvement or new kappa is certified.
The witness is a genuine scalar test function; only its Rayleigh quotient is enclosed.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import factorial, comb
from functools import lru_cache
from pathlib import Path
import json, argparse, hashlib
import rational_intervals as ri

ROOT=Path(__file__).resolve().parent
WORK_BITS=384

def compact(x):
    """Outward dyadic rounding prevents denominator explosion; comparisons remain exact."""
    den=1<<WORK_BITS
    l=(x.lo.numerator*den)//x.lo.denominator
    u=-((-x.hi.numerator*den)//x.hi.denominator)
    return ri.I(F(l,den),F(u,den))

def power(x,n):
    y=ri.I.p(1)
    for _ in range(n): y=compact(y*x)
    return y

@lru_cache(None)
def bernoullis(n):
    b=[F(1)]
    for m in range(1,n+1):
        b.append(-sum(F(comb(m+1,k))*b[k] for k in range(m))/F(m+1))
    return tuple(b)

@lru_cache(None)
def zeta_integer(s:int,N:int=64,p:int=40):
    """Euler--Maclaurin with a periodic-Bernoulli absolute remainder bound.

    Include correction terms k=1,...,p, then bound the remaining periodic
    B_(2p) integral. This can overbound by the magnitude of the last included
    term; it never assumes an alternating asymptotic expansion.
    """
    if s<2: raise ValueError('integer s must be at least 2')
    bb=bernoullis(2*p)
    z=sum((F(1,n**s) for n in range(1,N)),F(0))
    z+=F(1,(s-1)*N**(s-1))+F(1,2*N**s)
    for k in range(1,p+1):
        rising=F(factorial(s+2*k-2),factorial(s-1))
        z+=bb[2*k]*rising/F(factorial(2*k)*N**(s+2*k-1))
    # |periodic B_(2p)| <= |B_(2p)| via its absolutely convergent Fourier series.
    rising=F(factorial(s+2*p-2),factorial(s-1))
    err=abs(bb[2*p])*rising/F(factorial(2*p)*N**(s+2*p-1))
    return compact(ri.I(z-err,z+err))

def monomial_moment(l:int,i:int)->F:
    # integral_0^1 x^l P_i^(0,1)(2x-1) dx, l integer >=1.
    if i>=l: return F(0)
    return F(factorial(l-1)*factorial(l), factorial(l-i-1)*factorial(l+i+1))

def record(i:ri.I):
    return {'lower':str(i.lo),'upper':str(i.hi),
            'lower_decimal_display':format(float(i.lo),'.17g'),
            'upper_decimal_display':format(float(i.hi),'.17g')}

def verify(precision=128):
    global WORK_BITS
    WORK_BITS=max(384,precision+256)
    ri.BITS=precision
    # Set pi precision explicitly; original default pi was fixed at import time.
    pi=16*ri.atan_alternating(F(1,5),max(70,precision//2))-4*ri.atan_alternating(F(1,239),max(25,precision//6))
    tests=[]
    def check(name,cond,details=None):
        tests.append({'name':name,'passed':bool(cond),'details':details})
        if not cond: raise AssertionError(name)
    check('Bernoulli B2',bernoullis(8)[2]==F(1,6))
    check('Bernoulli B4',bernoullis(8)[4]==F(-1,30))
    check('Bernoulli B6',bernoullis(8)[6]==F(1,42))
    check('Bernoulli B8',bernoullis(8)[8]==F(-1,30))
    z2=zeta_integer(2)
    p2=pi*pi/F(6)
    check('Euler--Maclaurin zeta(2) encloses pi^2/6 consistently',not(z2.hi<p2.lo or p2.hi<z2.lo))
    z4=zeta_integer(4)
    p4=power(pi,4)/F(90)
    check('Euler--Maclaurin zeta(4) encloses pi^4/90 consistently',not(z4.hi<p4.lo or p4.hi<z4.lo))
    data=json.loads((ROOT/'scalar_witness.json').read_text())
    c=[F(v) for v in data['coefficients']];B=F(data['B']);deg=len(c)-1;N=100
    check('positive exact cutoff',B==2)
    check('nonzero trial vector',any(c))
    norm=sum((v*v/F(i+1) for i,v in enumerate(c)),F(0))
    check('positive exact trial norm',norm>0)
    poly=[F(0)]*(deg+1)
    for i,v in enumerate(c):
        for r in range(i+1):
            poly[r]+=v*((-1)**(i-r))*comb(i,r)*comb(i+r+1,i)
    # f(x)=x*sum poly[r] x^r. Direct integral norm verifies the Jacobi formula.
    norm_direct=sum((2*poly[i]*poly[j]/F(i+j+2)
                     for i in range(deg+1) for j in range(deg+1)),F(0))
    check('Jacobi norm agrees with full polynomial integral',norm_direct==norm)
    tv=sum((2*abs(poly[r])/F(r+1) for r in range(deg+1)),F(0))
    check('finite ordinary total-variation bound',tv>0)
    quadratic=ri.I.p(norm+12*B*c[0]*c[0])
    X=compact(4*pi*B);X2=compact(X*X);powx=ri.I.p(1)
    for n in range(1,N+1):
        l=2*n
        mom=2*sum((v*monomial_moment(l,i) for i,v in enumerate(c)),F(0))
        if n<=3:
            direct=2*sum((v/F(l+r+1) for r,v in enumerate(poly)),F(0))
            check(f'exact moment identity degree {l}',mom==direct)
        powx=compact(powx*X2)
        zn=compact(zeta_integer(l)/zeta_integer(l+1))
        check(f'positive totient Dirichlet coefficient {n}',zn.lo>0 and zn.hi<2)
        quadratic=compact(quadratic+((-1)**n)*powx*zn*(mom*mom)/F(factorial(l)))
    # The pointwise Taylor remainder is bounded without assuming alternating terms decrease.
    tail=(powx*X2)*F(2,factorial(2*N+2))*(tv*tv)
    quadratic=ri.I(quadratic.lo-tail.hi,quadratic.hi+tail.hi)
    quotient=quadratic/norm
    check('Taylor remainder small',tail.hi<F(1,10**60),record(tail))
    check('Rayleigh quotient positive',quotient.lo>0)
    check('full-space trial Rayleigh quotient less than 1.684e-11',quotient.hi<F(1684,10**14),record(quotient))
    check('Rayleigh enclosure width less than 1e-45',quotient.hi-quotient.lo<F(1,10**45))
    # One-sided implication only: ||inverse|| >= 1/R(f), assuming invertibility.
    inv=1/quotient
    check('one-sided inverse norm lower bound exceeds 5.938e10',inv.lo>F(5938*10**7))
    kap=(5*ri.sq(5)-11)/2
    check('unchanged golden endpoint bracket',kap.lo>F('0.0901699437494742410') and kap.hi<F('0.0901699437494742411'))
    return {'status':'passed','precision_bits':precision,'checks':tests,'number_passed':len(tests),
            'claim':'exact full-space scalar Rayleigh witness; NOT a lower coercivity bound',
            'kappa_improved':False,'new_kappa':None,'rayleigh_quotient':record(quotient),
            'reciprocal_rayleigh':record(inv),'norm_squared_exact':str(norm),'taylor_remainder':record(tail),
            'witness_sha256':hashlib.sha256((ROOT/'scalar_witness.json').read_bytes()).hexdigest()}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--precision',type=int,default=128)
    ap.add_argument('--output',default='verification.json');ap.add_argument('--verify',action='store_true')
    args=ap.parse_args(); result=verify(args.precision)
    target=ROOT/args.output
    text=json.dumps(result,indent=2)+'\n'
    if args.verify:
        if not target.exists() or target.read_text()!=text: raise SystemExit('certificate mismatch')
    else:target.write_text(text)
    print('Passed',result['number_passed'],'exact comparisons.')
    print('Rayleigh interval:',result['rayleigh_quotient']['lower_decimal_display'],result['rayleigh_quotient']['upper_decimal_display'])
    print('No new kappa or all-spin inverse upper bound claimed.')
if __name__=='__main__':main()
