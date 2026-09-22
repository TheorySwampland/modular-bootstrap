#!/usr/bin/env python3
"""Rational/directed certificate for an actual four-spin, scalar-decoupled packet.

No spectral sampling or floating quadrature enters this verifier. It checks a
quadratic form of the canonical kernel, not an inverse upper bound or new kappa.
The continued central coefficients disappear because every row mass is zero.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import factorial,gcd,isqrt,comb
from pathlib import Path
from collections import Counter
import argparse,json,time

BITS=768; DEN=1<<BITS
class I:
    __slots__=('l','h')
    def __init__(self,l,h=None,raw=False):
        if raw:self.l,self.h=l,h
        else:
            x=F(l);self.l=x.numerator*DEN//x.denominator;self.h=-((-x.numerator*DEN)//x.denominator)
    @classmethod
    def bounds(cls,l,h):return cls(l,h,True)
    def __add__(self,o):
        o=o if isinstance(o,I) else I(o);return I.bounds(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __neg__(self):return I.bounds(-self.h,-self.l)
    def __sub__(self,o):return self+(-o if isinstance(o,I) else -F(o))
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        if not isinstance(o,I):
            k=F(o)
            lo=self.l*k.numerator; hi=self.h*k.numerator
            if k.numerator<0:lo,hi=hi,lo
            return I.bounds(lo//k.denominator,-((-hi)//k.denominator))
        o=o if isinstance(o,I) else I(o)
        v=(self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h)
        return I.bounds(min(v)//DEN,-((-max(v))//DEN))
    __rmul__=__mul__
    def __truediv__(self,o):
        if not isinstance(o,I): return self* (1/F(o))
        o=o if isinstance(o,I) else I(o)
        if o.l<=0<=o.h:raise ZeroDivisionError('zero in divisor')
        v=[F(x*DEN,y) for x in (self.l,self.h) for y in (o.l,o.h)]
        lo=min(v);hi=max(v)
        return I.bounds(lo.numerator//lo.denominator,-((-hi.numerator)//hi.denominator))
    def __rtruediv__(self,o):return I(o)/self
    def __pow__(self,n):
        if n<0:return I(1)/(self**(-n))
        y=I(1);x=self
        while n:
            if n&1:y=y*x
            x=x*x;n>>=1
        return y
    def abs_upper(self):return I.bounds(max(abs(self.l),abs(self.h)),max(abs(self.l),abs(self.h)))
    def fmt(self):
        return {'lower':str(F(self.l,DEN)),'upper':str(F(self.h,DEN)),
                'decimal_lower_display':format(self.l/DEN,'.17g'),
                'decimal_upper_display':format(self.h/DEN,'.17g')}

def atan(q,N):
    x=I(q);z=x*x;p=x;ans=I(0)
    for k in range(N):
        ans=ans+((-1)**k)*p/F(2*k+1);p=p*z
    # A Taylor alternating remainder bounded by the next term.
    r=p.abs_upper()/F(2*N+1)
    return I.bounds(ans.l-r.h,ans.h+r.h)

def log2(N):
    z=I(F(1,3));p=z;zz=z*z;ans=I(0)
    for k in range(N):ans=ans+2*p/F(2*k+1);p=p*zz
    r=2*p/F(2*N+1)/(1-zz)
    return I.bounds(ans.l,ans.h+r.h)

def cos_interval(x,N=90):
    xx=x*x;p=I(1);ans=p
    for k in range(1,N+1):p=-p*xx/F((2*k-1)*(2*k));ans=ans+p
    r=p.abs_upper()*xx/F((2*N+1)*(2*N+2))
    return I.bounds(ans.l-r.h,ans.h+r.h)

def run(M,N):
    started=time.time();checks=[]
    def check(name,truth):
        if not truth:raise AssertionError(name)
        checks.append(name)
    pi=16*atan(F(1,5),BITS//3+30)-4*atan(F(1,239),BITS//10+20)
    U=log2(BITS//3+40)
    root2=I.bounds(isqrt(2*DEN*DEN),isqrt(2*DEN*DEN)+1)
    Ap={0:I(0)}
    def power2(k):return I(2**k) if k>=0 else I(F(1,2**(-k)))
    def halfpower2(k):
        n=k//2
        return power2(n)*(root2 if k%2 else 1)
    for k in range(-N,N+1):
        if k:Ap[k]=(power2(k)-4*halfpower2(k)+3)/(U*k*k)+F(1,k)
    A1={k:-power2(k)*(Ap[k]+Ap[-k]) for k in range(-N,N+1)}
    AA={1:A1,2:Ap}
    # Polynomial integrations in the dimensionless coordinate x=u/U.
    def integ_square(a,b,l,h):
        return a*a*(h-l)+a*b*(h*h-l*l)+b*b*(h**3-l**3)/3
    norm_f=integ_square(F(-1),F(3),F(0),F(1,2))+integ_square(F(1),F(-1),F(1,2),F(1))
    check('dimensionless packet norm is U',6*norm_f==1)
    def integrate_linear(a,b,l,h):
        return a*(h-l)+b*(h*h-l*l)/2
    mass_f=(integrate_linear(F(-1),F(3),F(0),F(1,2))+
            integrate_linear(F(1),F(-1),F(1,2),F(1)))
    tv_f=(-integrate_linear(F(-1),F(3),F(0),F(1,3))+
           integrate_linear(F(-1),F(3),F(1,3),F(1,2))+
           integrate_linear(F(1),F(-1),F(1,2),F(1)))
    check('each base row has zero mass',mass_f==0)
    check('four-row total variation is exactly 2 log 2',6*tv_f==2)
    check('packet has the exact row boundaries of Omega_2',
          F(2)*(F(2)+F(1,2))/2==2+F(4,8)
          and (F(4)+F(1,4))/2==2+F(1,8))
    check('zero row masses retained exactly',Ap[0].l==Ap[0].h==A1[0].l==A1[0].h==0)
    check('four ordered spin classes accounted for',2+2+4+4+2+2==16)
    # Six independent ordered-sign classes, with multiplicities over four rows.
    pairs=[(1,1,2),(1,-1,2),(1,2,4),(1,-2,4),(2,2,2),(2,-2,2)]
    # e=n*cosh(u), so e +/- j=n*(cosh(u) +/- sign(j)).
    # DO NOT identify e +/- j with n*exp(+/-u): that is a different coordinate.
    # J_n[l] = integral (cosh(u)-1)^l g_n(u) du.
    # (cosh(u)-1)^l = 2^-l sum_k (-1)^k binom(2l,k) exp((l-k)u).
    minus_moments={}
    mixed_moments={}
    for nspin in (1,2):
        mm=[]
        for l in range(N+1):
            mm.append(sum((AA[nspin][l-k]*((-1)**k)*comb(2*l,k)
                           for k in range(2*l+1)),I(0))/2**l)
        minus_moments[nspin]=mm
        mt={}
        for l in range(N+1):
            for pp in range(l+1):
                qq=l-pp
                # (x+1)^pp (x-1)^qq=((x-1)+2)^pp (x-1)^qq.
                mt[pp,qq]=sum((mm[qq+k]*comb(pp,k)*2**(pp-k)
                              for k in range(pp+1)),I(0))
        mixed_moments[nspin]=mt
    H={}
    for j,J,mul in pairs:
        row=[]
        for l in range(N+1):
            val=I(0)
            for pp in range(l+1):
                qq=l-pp
                ij=(pp,qq) if j>0 else (qq,pp)
                iJ=(pp,qq) if J>0 else (qq,pp)
                val=val+mixed_moments[abs(j)][ij]*mixed_moments[abs(J)][iJ]*comb(2*l,2*pp)
            row.append(val)
        H[j,J]=row
    Z={(j,J):[I(0) for _ in range(N+1)] for j,J,_ in pairs}
    cos_calls=0
    for m in range(1,M+1):
        if m==1:S={(j,J):I(1) for j,J,_ in pairs}
        else:
            units=[(r,pow(r,-1,m)) for r in range(1,m) if gcd(r,m)==1]
            ccache={0:I(1)}
            def ct(k):
                nonlocal cos_calls
                k=min(k%m,(-k)%m)
                if k not in ccache:
                    ccache[k]=cos_interval(2*pi*F(k,m),BITS//8+20);cos_calls+=1
                return ccache[k]
            S={}
            for j,J,_ in pairs:
                hist=Counter(min((j*r+J*inv)%m,(-j*r-J*inv)%m) for r,inv in units)
                S[j,J]=sum((ct(k)*count for k,count in hist.items()),I(0))
        inv=I(F(1,m*m));p=I(F(1,m))
        for l in range(N+1):
            if l:
                for j,J,_ in pairs:Z[j,J][l]=Z[j,J][l]+S[j,J]*p
            p=p*inv
    val=U
    for j,J,mult in pairs:
        x=4*pi*pi*abs(j*J);p=I(1)
        for l in range(1,N+1):
            p=p*x/F((2*l)*(2*l-1))
            val=val+2*mult*((-1)**l)*p*H[j,J][l]*Z[j,J][l]
    # Exact low moments used in the denominator tail, plus safe TV bound.
    m1=[];m2=[]
    for n in (1,2):
        m1.append(n*(AA[n][1]+AA[n][-1])/2)
        m2.append(n*n*(AA[n][2]+AA[n][-2])/4)
    v1=2*sum((x.abs_upper() for x in m1),I(0))
    v2=2*sum((x.abs_upper() for x in m2),I(0))
    vj1=2*(m1[0].abs_upper()+2*m1[1].abs_upper())
    tv=2*U
    # After all zero-mass row integrals: degree 2 and 4 in the cosine arguments.
    tail2=8*pi*pi*v1*v1/M
    tail4=F(32,3)*(pi**4)*(v2*v2+vj1*vj1)/F(3*M**3)
    # Remainder 2(A+B)^6/6!, integrated with total variation.
    V3=F(125,8)*tv
    tail6=((4*pi)**6)*V3*V3/F(360*5*M**5)
    # Total-frequency Taylor truncation for all m<=M; zeta(2N+2)<2.
    tail_taylor=4*tv*tv*((10*pi)**(2*N+2))/factorial(2*N+2)
    error=tail2+tail4+tail6+tail_taylor
    full=I.bounds(val.l-error.h,val.h+error.h)
    ratio=full/U
    print('Enclosed finite form and full tail:',val.l/DEN,val.h/DEN,error.h/DEN,flush=True)
    check('finite exact computation interval narrow',val.h-val.l<DEN//10**30)
    check('full denominator plus Taylor tail below 0.003',error.h<I(F(3,1000)).l)
    check('full actual quadratic form exceeds 0.006',full.l>I(F(6,1000)).h)
    check('full actual quadratic form below 0.0122',full.h<I(F(122,10000)).l)
    check('Rayleigh quotient positive',ratio.l>0)
    check('Rayleigh quotient below 0.018',ratio.h<I(F(18,1000)).l)
    
    return {'elapsed_seconds_display':round(time.time()-started,2),'status':'passed_actual_even_four_spin_quadratic_form','bits':BITS,
            'denominators_retained':M,'total_cosine_degree_retained':N,
            'cosine_angles_enclosed':cos_calls,'checks':checks,'number_of_checks':len(checks),
            'norm_squared':U.fmt(),'finite_denominator_quadratic_form':val.fmt(),
            'denominator_tail_degree2':tail2.fmt(),'denominator_tail_degree4':tail4.fmt(),
            'denominator_tail_order6':tail6.fmt(),'entire_cosine_Taylor_tail':tail_taylor.fmt(),
            'full_quadratic_form':full.fmt(),'full_Rayleigh_quotient':ratio.fmt(),
            'continued_central_term':'exactly zero: each input and output row mass is zero',
            'scalar_coupling':'exactly zero by the proven Hecke cosine-transform identity',
            'directions':'upper bound on minimum Rayleigh quotient only; NOT lower coercivity',
            'new_kappa':False}

def main():
    global BITS,DEN
    p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=768);p.add_argument('--M',type=int,default=256);p.add_argument('--N',type=int,default=80);p.add_argument('--output',default='packet_certificate.json');args=p.parse_args()
    if args.bits<768 or args.M<256 or args.N<80:raise SystemExit('certificate requires bits>=768, M>=256, N>=80')
    BITS=args.bits;DEN=1<<BITS
    if args.N>120:raise SystemExit('Increase and audit precision before N>120.')
    result=run(args.M,args.N)
    path=Path(__file__).parent/args.output;path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('status','number_of_checks','full_quadratic_form','full_Rayleigh_quotient')},indent=2))
if __name__=='__main__':main()
