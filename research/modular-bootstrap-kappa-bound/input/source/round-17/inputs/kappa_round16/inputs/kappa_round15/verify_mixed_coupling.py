#!/usr/bin/env python3
"""Exact-rational certificate for actual mixed-spin output of a scalar witness.

The central coefficient is absent in Q_(+/-1,0). Both infinite cosine-series
remainders and the full e in [1,2] norm are bounded analytically. No finite-grid
norm or eigenvalue is used. This is not a full-spin inverse upper bound.
"""
from fractions import Fraction as F
from math import factorial,comb
from functools import lru_cache
from pathlib import Path
import argparse,json,hashlib
import rational_intervals as ri
ROOT=Path(__file__).resolve().parent
BITS=512
N=100

def compact(x):
 d=1<<BITS
 return ri.I(F((x.lo.numerator*d)//x.lo.denominator,d),F(-((-x.hi.numerator*d)//x.hi.denominator),d))

def log_point_fast(q):
 q=F(q)
 if q<=0:raise ValueError('log argument')
 m=q.numerator.bit_length()-q.denominator.bit_length()
 scale=F(2**m) if m>=0 else F(1,2**(-m));u=q/scale
 while u<1:u*=2;m-=1
 while u>=2:u/=2;m+=1
 def ser(v):
  z=compact(ri.I.p((v-1)/(v+1)));z2=compact(z*z);term=z;acc=ri.I.p(0)
  nterms=max(100,BITS//2)
  for k in range(nterms):
   acc=compact(acc+term*F(2,2*k+1));term=compact(term*z2)
  tail=2*term.hi/F(2*nterms+1)/(1-z2.hi)
  return ri.I(acc.lo,acc.hi+tail)
 return compact(ser(u)+m*ser(F(2)))

def logarithm(x):
 return ri.I(log_point_fast(x.lo).lo,log_point_fast(x.hi).hi)

def power(x,n):
 y=ri.I.p(1)
 for _ in range(n):y=compact(y*x)
 return y

@lru_cache(None)
def bernoullis(n):
 b=[F(1)]
 for m in range(1,n+1):b.append(-sum(F(comb(m+1,k))*b[k] for k in range(m))/F(m+1))
 return tuple(b)

@lru_cache(None)
def zeta_integer(s):
 # Euler--Maclaurin with a periodic-Bernoulli absolute remainder.
 # Large N_EM provides extra headroom beyond the inherited scalar certificate.
 N_EM=96;p=60;bb=bernoullis(2*p)
 z=sum((F(1,n**s) for n in range(1,N_EM)),F(0))+F(1,(s-1)*N_EM**(s-1))+F(1,2*N_EM**s)
 for k in range(1,p+1):
  rising=F(factorial(s+2*k-2),factorial(s-1))
  z+=bb[2*k]*rising/F(factorial(2*k)*N_EM**(s+2*k-1))
 rising=F(factorial(s+2*p-2),factorial(s-1))
 err=abs(bb[2*p])*rising/F(factorial(2*p)*N_EM**(s+2*p-1))
 return compact(ri.I(z-err,z+err))

def moment(l,i):
 return F(0) if i>=l else F(factorial(l-1)*factorial(l),factorial(l-i-1)*factorial(l+i+1))

def fmt(x):
 return {'lower':str(x.lo),'upper':str(x.hi),'lower_decimal_display':format(float(x.lo),'.17g'),'upper_decimal_display':format(float(x.hi),'.17g')}

def verify(bits=512):
 global BITS
 BITS=bits;ri.BITS=bits;ri.LOG_TERMS=max(100,bits//2);ri.log_point.cache_clear();zeta_integer.cache_clear()
 pi=compact(16*ri.atan_alternating(F(1,5),max(130,bits//2))-4*ri.atan_alternating(F(1,239),max(40,bits//6)))
 data=json.loads((ROOT/'scalar_witness.json').read_text());cs=[F(c) for c in data['coefficients']];B=F(data['B']);deg=len(cs)-1
 checks=[]
 def check(name,value):
  checks.append({'name':name,'passed':bool(value)})
  if not value:raise AssertionError(name)
 check('cutoff two',B==2)
 norm=sum((c*c/F(i+1) for i,c in enumerate(cs)),F(0))
 check('nonzero scalar witness',norm>0)
 poly=[F(0)]*(deg+1)
 for i,c in enumerate(cs):
  for j in range(i+1):poly[j]+=c*(-1)**(i-j)*comb(i,j)*comb(i+j+1,i)
 tv=sum((2*abs(c)/F(i+1) for i,c in enumerate(poly)),F(0))
 check('finite scalar ordinary variation bound',tv>0)
 # mu_r = integral E^r f(E) dE/E, exact.
 moments=[2*B**r*sum((c*moment(2*r,i) for i,c in enumerate(cs)),F(0)) for r in range(1,N+1)]
 X2=compact(8*pi*pi);P=ri.I.p(1);co=[]
 for r in range(1,N+1):
  P=compact(P*X2)
  co.append(compact(F(2*(-1)**r,factorial(2*r))*P*moments[r-1]/zeta_integer(2*r+1)))
 # Exact Gram integrals: int_0^acosh(2) cosh(nu) du = sqrt(3) U_(n-1)(2)/n.
 sqrt3=ri.sq(3);A=compact(logarithm(2+sqrt3)); ints=[A]
 u0,u1=1,4
 for n in range(1,2*N+1):
  un=u0 if n==1 else u1
  ints.append(compact(sqrt3*F(un,n)))
  if n>=2:u0,u1=u1,4*u1-u0
 check('hyperbolic moment n1',ints[1].lo<=sqrt3.lo and ints[1].hi>=sqrt3.hi)
 check('hyperbolic moment n2',ints[2].lo<=2*sqrt3.lo and ints[2].hi>=2*sqrt3.hi)
 norm_trunc=ri.I.p(0)
 for r in range(1,N+1):
  for s in range(1,r+1):
   gram=compact((ints[r+s]+ints[abs(r-s)])/2)
   val=compact(co[r-1]*co[s-1]*gram)
   norm_trunc=compact(norm_trunc+(1 if r==s else 2)*val)
 check('positive integrated truncated output norm',norm_trunc.lo>0)
 # Pointwise Lagrange remainders of the two cosines, then sum |mu(m)|/m^(2N+3)<2.
 # e,E<=2 gives both arguments <=8pi. The bound is global on the output interval.
 rem=compact(F(4,factorial(2*N+2))*power(8*pi,2*N+2)*tv)
 rL2=compact(A.sqrt()*rem)
 err=compact(2*norm_trunc.sqrt()*rL2+rL2*rL2)
 norm_full=ri.I(norm_trunc.lo-err.hi,norm_trunc.hi+err.hi)
 check('all omitted mixed-kernel terms controlled',rem.hi<F(1,10**70))
 check('full norm positive',norm_full.lo>0)
 check('full integral narrow',norm_full.hi-norm_full.lo<F(1,10**50))
 check('spin one norm lower',norm_full.lo>F('3.29592331524395002639e-12'))
 check('spin one norm upper',norm_full.hi<F('3.29592331524395002641e-12'))
 # Independently reconstruct scalar quadratic at same precision.
 quadratic=ri.I.p(norm+12*B*cs[0]*cs[0]); scalarP=ri.I.p(1); scalarX2=compact((4*pi*B)*(4*pi*B))
 for r in range(1,N+1):
  scalarP=compact(scalarP*scalarX2)
  smom=2*sum((c*moment(2*r,i) for i,c in enumerate(cs)),F(0))
  quadratic=compact(quadratic+F((-1)**r,factorial(2*r))*scalarP*(smom*smom)*zeta_integer(2*r)/zeta_integer(2*r+1))
 scalar_rem=compact(F(2,factorial(2*N+2))*scalarP*scalarX2*(tv*tv))
 quadratic=ri.I(quadratic.lo-scalar_rem.hi,quadratic.hi+scalar_rem.hi)
 check('scalar quadratic positive',quadratic.lo>0)
 check('scalar Rayleigh agrees with inherited interval',(quadratic/norm).lo>F('1.68353181743e-11') and (quadratic/norm).hi<F('1.68353181744e-11'))
 ratio=compact(2*norm_full/quadratic)
 check('mixed pair energy ratio lower',ratio.lo>F('0.39154868130247533583'))
 check('mixed pair energy ratio upper',ratio.hi<F('0.39154868130247533585'))
 # Fixed simple unit-vector bound follows from homogeneous relation.
 check('pair coupling not negligible relative to scalar energy',ratio.lo>F(39,100))
 check('does not confuse this norm with Schur complement',ratio.hi<1)
 return {'status':'passed_actual_mixed_spin_profile_certificate','bits':bits,'Taylor_terms':N,'checks':checks,'number_passed':len(checks),
 'domain':'scalar input 0<E<=2; output J=+1 and -1, 1<e<=2; Hilbert weight de/sqrt(e^2-1)',
 'scalar_witness_norm_squared':str(norm),'one_spin_profile_norm_squared':fmt(norm_full),'pair_profile_norm_squared':fmt(2*norm_full),
 'scalar_quadratic':fmt(quadratic),'ratio_pair_to_scalar_quadratic':fmt(ratio),'uniform_mixed_Taylor_remainder':fmt(rem),'norm_squared_remainder':fmt(err),
 'kappa_improved':False,'full_spin_inverse_upper_bound':False,'Schur_complement_evaluated':False,
 'witness_sha256':hashlib.sha256((ROOT/'scalar_witness.json').read_bytes()).hexdigest()}

def main():
 p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=512);p.add_argument('--verify',action='store_true');p.add_argument('--output',default='mixed_coupling_verification.json');a=p.parse_args()
 r=verify(a.bits);s=json.dumps(r,indent=2)+'\n';f=ROOT/a.output
 if a.verify:
  if f.read_text()!=s:raise SystemExit('Certificate mismatch')
 else:f.write_text(s)
 print('Passed',r['number_passed'],'exact comparisons.');print('Pair-to-scalar-energy ratio:',r['ratio_pair_to_scalar_quadratic']['lower_decimal_display'],r['ratio_pair_to_scalar_quadratic']['upper_decimal_display']);print('No improved kappa or full-spin inverse upper bound.')
if __name__=='__main__':main()
