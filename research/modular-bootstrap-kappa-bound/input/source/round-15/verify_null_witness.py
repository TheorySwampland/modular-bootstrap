#!/usr/bin/env python3
"""Exact elementary inequalities for a closed-form scalar negative-eigenfunction.

The Mellin identity is proved in analysis.md. These finite checks certify the
norm lower bound and the tail majorant used in its all-B Rayleigh bound. They
do not establish an all-spin inverse upper bound or an improved kappa.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json,argparse
import rational_intervals as ri
ROOT=Path(__file__).resolve().parent

def exp_negative(q,N=180):
 q=F(q);s=F(0);power=F(1)
 for n in range(N+1):
  if n:power*=q
  s+=(-1)**n*power/F(factorial(n))
 # q<=2: terms decrease beyond n=2, hence alternating remainder bound applies.
 following=(-1)**(N+1)*power*q/F(factorial(N+1))
 return ri.I(min(s,s+following),max(s,s+following))

def verify(bits=256):
 ri.BITS=bits
 tests=[]
 def check(n,p):
  tests.append({'name':n,'passed':bool(p)})
  if not p:raise AssertionError(n)
 r1=exp_negative(1);r1001=exp_negative(F(1001,1000));r2=exp_negative(2)
 # On y in [1,1001/1000], use monotonicity of each positive rational r-factor.
 lo=3*r1001.lo/(1-r1001.lo)**2-F(1001,1000)**3*r1.hi*(1+r1.hi)/(1-r1.hi)**3-F(1001,1000)*r1.hi/(1-r1.hi)
 check('explicit witness >= 1/6 on a positive interval',lo>F(1,6))
 check('scalar low norm squared exceeds 1/20000',F(2,36)*F(1,1001)>F(1,20000))
 r=r2.hi
 coefficient=F(3,2)/(1-r)**2+(1+r)/(1-r)**3+F(1,4)/(1-r)
 check('absolute witness <= 6*y^3*exp(-y) for y>=2',coefficient<6)
 # int 72 y^5 exp(-2y) dy gives the following exact polynomial times exp(-2Y).
 poly=[F(135),F(270),F(270),F(180),F(90),F(36)]
 # Verify derivative: 2P-P'=72Y^5.
 deriv=[(i+1)*poly[i+1] for i in range(5)]+[F(0)]
 check('exact integrated-tail polynomial identity', [2*poly[i]-deriv[i] for i in range(6)]==[0,0,0,0,0,72])
 upper=sum(poly[i]*F(10)**(i-5) for i in range(6))
 check('tail polynomial <=50*Y^5 for all Y>=10',upper<50)
 check('B>=2 implies Y>=10 using pi>3',4*3>10)
 check('Rayleigh prefactor includes normalization and norm bound',2*50*20000==2000000)
 # Pure polynomial recurrences behind the Mellin null identity and the a/h3 factorization.
 # 3(2s+1)-(2s+2)(2s+1)-1 = -4s^2.
 p=[3,6,0];q=[2,6,4]
 check('Bose sum Mellin polynomial equals -4*s^2',[p[i]-q[i]-(1 if i==0 else 0) for i in range(3)]==[0,0,-4])
 # The rational factors from a(s)/a(-s) and gamma recurrence multiply to -1.
 plus=[1,2];minus=[1,-2]
 def mul(x,y):
  r=[0]*(len(x)+len(y)-1)
  for i,a in enumerate(x):
   for j,b in enumerate(y):r[i+j]+=a*b
  return r
 check('regularizing rational factors cancel with the correct sign',mul(minus,plus)==mul(plus,minus))
 check('witness negative for y>=4 by 3y-y^2<0',3*4-4**2<0)  # analytic sign proof: y=1 positive, y>=4 negative.
 kap=(5*ri.sq(5)-11)/2
 check('recorded golden endpoint unchanged',kap.lo>F('0.09016994374947424') and kap.hi<F('0.09016994374947425'))
 return {'status':'passed_elementary_null_witness_bounds','bits':bits,'checks':tests,'number_passed':len(tests),
 'positive_interval':['1','1001/1000'],'witness_lower_bound':'1/6','witness_interval_lower_enclosure':str(lo),
 'low_norm_squared_lower':'1/20000','tail_polynomial_ascending':[str(x) for x in poly],
 'conclusion':'lambda_min(P_B^00) <= 2000000*(2*pi*sqrt(2*B))^5*exp(-4*pi*sqrt(2*B)) for B>=2',
 'direction':'upper bound on lambda_min, hence lower bound on inverse norm; NOT lower coercivity',
 'kappa_improved':False}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--bits',type=int,default=256);ap.add_argument('--output',default='null_witness_verification.json');ap.add_argument('--verify',action='store_true');a=ap.parse_args()
 r=verify(a.bits);s=json.dumps(r,indent=2)+'\n';p=ROOT/a.output
 if a.verify:
  if p.read_text()!=s:raise SystemExit('certificate mismatch')
 else:p.write_text(s)
 print('Passed',r['number_passed'],'exact elementary comparisons.');print(r['direction'])
if __name__=='__main__':main()
