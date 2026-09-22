#!/usr/bin/env python3
"""Exact arithmetic checks for the no-Theta / half-open portability argument.

This does not verify canonical continuation, Gram positivity, the inherited
operator estimates, or the prescribed-count quadrature theorem. It checks
only the new coefficient accounting and the fixed-tuple scalar inequalities.
Python standard library only.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal, localcontext
from pathlib import Path
import json

BITS = 256
SCALE = 1 << BITS

@dataclass(frozen=True)
class I:
    lo: F
    hi: F
    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError('Reversed interval')
    @staticmethod
    def point(x):
        v = F(x)
        return I(v,v)
    def __add__(self, other):
        o = other if isinstance(other,I) else I.point(other)
        return I(self.lo+o.lo,self.hi+o.hi)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self, other):
        return self+(-(other if isinstance(other,I) else I.point(other)))
    def __rsub__(self, other):
        return I.point(other)+(-self)
    def __mul__(self,other):
        o = other if isinstance(other,I) else I.point(other)
        v = [self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi]
        return I(min(v),max(v))
    __rmul__ = __mul__

def sqrtq(x:F) -> I:
    if x < 0:
        raise ValueError('Negative radicand')
    n = isqrt((x.numerator << (2*BITS))//x.denominator)
    lo=F(n,SCALE)
    return I(lo,lo if lo*lo==x else F(n+1,SCALE))

def atan_reciprocal(q:int, terms:int=240) -> I:
    s=sum((F((-1)**n,(2*n+1)*q**(2*n+1)) for n in range(terms)), F(0))
    r=F((-1)**terms,(2*terms+1)*q**(2*terms+1))
    return I(min(s,s+r),max(s,s+r))

def dyadic(x:I)->I:
    lo=(x.lo.numerator*SCALE)//x.lo.denominator
    hi=-((-x.hi.numerator*SCALE)//x.hi.denominator)
    return I(F(lo,SCALE),F(hi,SCALE))

def display(x:F)->str:
    with localcontext() as c:
        c.prec=42
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def serial(x:I)->dict:
    return {'lo_exact':str(x.lo),'hi_exact':str(x.hi),
            'lo_display':display(x.lo),'hi_display':display(x.hi)}

pi=dyadic(16*atan_reciprocal(5)-4*atan_reciprocal(239))
kap=F('0.090169943749')
beta=F('0.2360679775')
q=F('12.56637061438')
a=F(10**16)
b=kap*a
B=beta*a
source=4*pi*sqrtq(kap)+q*sqrtq(beta*(beta-kap))
phi=source-4*pi*sqrtq(beta)
atom_rate=q*sqrtq(beta*(beta-kap))-4*pi*sqrtq(beta)
anchor_rate=q*beta-4*pi*sqrtq(beta)
checks=[]

def positive(name:str, x:I):
    passed=x.lo>0
    checks.append({'name':name,'passed':passed,'positive_margin':serial(x)})

def eq(name:str, x:F, y:F):
    checks.append({'name':name,'passed':x==y,'left':str(x),'right':str(y)})

positive('q is strictly above 4 pi',q-4*pi)
positive('protecting parameter beta exceeds kappa',I.point(beta-kap))
positive('scalar source action increases through b',16*pi*pi*(beta-kap)-q*q*beta*kap)
positive('spin-resolved source maximum is scalar',16*pi*pi*beta*(beta-kap)-q*q*kap**3)
positive('vacuum source rate dominates the six anchors',source-q*beta)
positive('vacuum source rate dominates the prescribed boundary unit',4*pi*sqrtq(kap))
positive('original fixed-tuple gap rate is strictly negative',-phi)
positive('six-anchor standalone rate is negative',-anchor_rate)
positive('boundary-unit standalone rate is negative',-atom_rate)
positive('seven added units fit the inherited coefficient slack',I.point(a*b*b-7))
positive('slack also follows throughout a>=100, b>=2',I.point(F(100)*4-7))
eq('inward-selector reserve loss is exactly 1/16',F(4,64),F(1,16))
positive('remaining inward-selector reserve exceeds one half',I.point(F(15,16)-F(1,2)))
lo=F('0.0901699437494742410229341718')
hi=F('0.0901699437494742410229341719')
positive('golden polynomial is negative at lower endpoint',I.point(-(lo*lo+11*lo-1)))
positive('golden polynomial is positive at upper endpoint',I.point(hi*hi+11*hi-1))

result={'status':'passed' if all(c['passed'] for c in checks) else 'FAILED',
        'scope':'Algebraic portability and scalar-rate comparisons only; not operator verification.',
        'checks':checks,'check_count':len(checks),
        'tuple':{'kappa':str(kap),'a':str(a),'b':str(b),'beta':str(beta),'B':str(B),'q':str(q)},
        'rates':{'vacuum':serial(phi),'boundary_atom':serial(atom_rate),'six_anchors':serial(anchor_rate)}}
out=Path(__file__).with_name('portability_checks.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'checks':len(checks),
                  'failed':[c['name'] for c in checks if not c['passed']],
                  'rate_displays':{k:v['hi_display'] for k,v in result['rates'].items()}},indent=2))
if result['status']!='passed':
    raise SystemExit(1)
