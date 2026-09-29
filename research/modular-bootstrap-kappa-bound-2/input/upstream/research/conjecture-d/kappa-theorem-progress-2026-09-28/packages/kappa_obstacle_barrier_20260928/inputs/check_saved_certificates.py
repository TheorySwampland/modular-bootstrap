#!/usr/bin/env python3
"""Independent rational-algebra check of the new Fourier certificate.

No import from verify.py, interval_arithmetic.py, or polynomial_tools.py.
The circle Fourier algebra is recomputed with exact-Fraction coefficients. Source boxes are re-evaluated
with Fraction arithmetic rounded outwards at 100 rather than 80 decimal places.
Radical/logarithm enclosures and the analytic/foundational proofs are not redone.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse,json
S=10**100

def down(x):return F((x.numerator*S)//x.denominator,S)
def up(x):return F(-((-x.numerator*S)//x.denominator),S)
class R:
 def __init__(self,x=0,y=None):
  if isinstance(x,R):self.lo,self.hi=x.lo,x.hi
  elif isinstance(x,dict):self.lo,self.hi=F(x['lower']),F(x['upper'])
  else:self.lo,self.hi=F(x),F(x if y is None else y)
  assert self.lo<=self.hi
 def __add__(self,y):
  y=R(y);return R(down(self.lo+y.lo),up(self.hi+y.hi))
 __radd__=__add__
 def __neg__(self):return R(-self.hi,-self.lo)
 def __sub__(self,y):return self+-R(y)
 def __rsub__(self,y):return R(y)+-self
 def __mul__(self,y):
  y=R(y);v=[a*b for a in (self.lo,self.hi) for b in (y.lo,y.hi)]
  return R(down(min(v)),up(max(v)))
 __rmul__=__mul__
 def __truediv__(self,y):
  y=R(y);assert not y.lo<=0<=y.hi
  v=[a/b for a in (self.lo,self.hi) for b in (y.lo,y.hi)]
  return R(down(min(v)),up(max(v)))
 def __rtruediv__(self,y):return R(y)/self
 def __pow__(self,n):
  if n<0:return R(1)/(self**(-n))
  ans=R(1)
  for _ in range(n):ans=ans*self
  return ans

def inside(saved,calc):
 s=R(saved);assert s.lo<=calc.lo<=calc.hi<=s.hi, (s.lo,calc.lo,calc.hi,s.hi)
def phorner(p,x):
 out=R(0)
 for a in reversed(p):out=out*x+a
 return out

def cheb_powers(N):
 p=[[F(1)],[F(0),F(1)]]
 for n in range(2,N+1):
  t=[F(0)]*(n+1)
  for j,a in enumerate(p[-1]):t[j+1]+=2*a
  for j,a in enumerate(p[-2]):t[j]-=a
  p.append(t)
 return p[:N+1]

def interval_cheb_bern_matrix(N,L,U):
 """Exact symbolic recurrence -> affine monomials -> Bernstein of degree N."""
 out=[]
 for p in cheb_powers(N):
  power=[sum((p[j]*comb(j,k)*L**(j-k)*(U-L)**k for j in range(k,len(p))),F(0))
   for k in range(len(p))]
  out.append([sum((power[j]*F(comb(k,j),comb(N,j)) for j in range(min(k,len(power)-1)+1)),F(0))
    for k in range(N+1)])
 return out

def cover(rows,L,U):
 assert rows and F(rows[0]['left'])==L and F(rows[-1]['right'])==U
 for i,row in enumerate(rows):
  assert F(row['left'])<F(row['right'])
  if i:assert F(rows[i-1]['right'])==F(row['left'])

def check(path):
 c=json.loads(Path(path).read_text());p=c['parameters'];vs=[R(x) for x in c['zero_potential_chebyshev_coefficients']]
 bg=[R(x) for x in c['background_chebyshev_coefficients']];pt=[R(x) for x in c['gauge_target_chebyshev_coefficients']]
 for j,v in enumerate(vs):inside(c['zero_potential_chebyshev_coefficients'][j],bg[j]-(pt[j] if j<len(pt) else 0))
 op=c['operator_proof_constants']
 nu=F(op['new_proof_n0']);MM=F(op['M']);DD=F(op['root_ratio_cap']);qd=R(op['qD'])
 exact_qd_square=4*nu*nu/(MM-1-DD)
 assert qd.lo*qd.lo<=exact_qd_square<=qd.hi*qd.hi
 assert F(op['q_gauge'])>qd.hi
 rem=nu*R(op['log_high_ellipse_parameter'])-F(op['G0'])-F(op['normalization_log_cost'])-F(op['analytic_zeta_log_cost'])
 inside(op['normalized_relative_remainder'],rem)
 assert rem.lo>F(1,4) and nu<F(op['old_proof_n0'])
 assert F(op['q_deep_and_extra_anchors'])>F(op['q_gauge'])
 assert not op['actual_inverse_and_anchor_changed']
 mass=F(p['zero_mass']);weighted=sum((j*max(abs(vs[j].lo),abs(vs[j].hi)) for j in range(1,len(vs))),F(0))
 assert weighted<mass
 # Validate polynomial part of the actual source B expression.
 bp=[R(x) for x in c['source_B_polynomial_part']]
 assert bp[0].lo<=F(p['d'])<=bp[0].hi
 for j in range(1,len(bp)):inside(c['source_B_polynomial_part'][j],j*(-1)**j*vs[j])
 om=R(c['omega']);pp=[F(x) for x in c['analytic_gauge_power_coefficients']]
 pd=[j*pp[j] for j in range(1,len(pp))]
 src=c['source_intervals'];cover(src,F(p['ell']),F(p['K']))
 for row in src:
  rbox=R(row['r_box']);assert rbox.lo>0
  assert rbox.lo==R(row['r_left']).lo and rbox.hi==R(row['r_right']).hi
  xi=-om*(rbox+1/rbox)/2
  B=phorner(bp,rbox)+phorner(pd,xi)*om*(1/rbox-rbox)/2
  inside(row['B_on_entire_r_box'],B)
  lower=R(row['mE_right'])-R(row['E_right'])*R(max(F(0),B.lo),max(F(0),B.hi))
  saved=R(row['whole_interval_derivative_lower']);assert saved.lo<=lower.lo
  assert saved.lo>F(p['source_derivative_floor'])
 # Independently recompute the finite positive-coefficient Laurent algebra.
 rho=R(F(p['rho']));d=R(F(p['d']));tau=om/rho
 M=int(F(p['contour_order']));series=[R(0) for _ in range(M+1)]
 for k in range((M-1)//2+1):
  series[2*k+1]=R(F(comb(2*k,k),2*(k+1)*4**k))*tau**(2*k+1)
 def mul(a,b):
  out=[R(0) for _ in range(min(len(a)+len(b)-1,M+1))]
  for j,x in enumerate(a):
   if x.lo==x.hi==0:continue
   for k in range(min(len(b),M-j+1)):
    if b[k].lo==b[k].hi==0:continue
    out[j+k]=out[j+k]+x*b[k]
  return out
 fc=[R(0) for _ in range(M+1)]
 fc[0]=-d*R(c['circle_log_constant'])
 for k in range(1,M//2+1):fc[2*k]=d*F(comb(2*k,k),2*k*4**k)*tau**(2*k)
 pw=[R(1)]
 for j in range(1,min(M+1,len(vs))):
  pw=mul(pw,series)
  for k,a in enumerate(pw):fc[k]=fc[k]+vs[j]*a
 for j in range(1,len(pp)):fc[j]=fc[j]+pp[j]*rho**j
 for j,a in enumerate(fc):inside(c['circle_Fourier_chebyshev_coefficients'][j],a)
 # Recompute target-gauge Chebyshev coefficients using an explicit monomial identity.
 ptcheck=[R(0) for _ in pp]
 ptcheck[0]=R(pp[0])
 for n in range(1,len(pp)):
  term=R(pp[n])*om**n
  for j in range((n-1)//2+1):ptcheck[n-2*j]=ptcheck[n-2*j]+term*F(comb(n,j),2**(n-1))
  if n%2==0:ptcheck[0]=ptcheck[0]+term*F(comb(n,n//2),2**n)
 for j,a in enumerate(ptcheck):inside(c['gauge_target_chebyshev_coefficients'][j],a)
 # The l1 bound controls all angles; no Bernstein cover or sampled maxima are used.
 stored=[R(x) for x in c['circle_Fourier_chebyshev_coefficients']]
 l1=sum((max(abs(a.lo),abs(a.hi)) for a in stored[1:]),F(0))
 total=l1+R(c['circle_total_series_error']).hi
 assert total<=R(c['circle_oscillation_upper']).hi
 nr=R(c['source_constant']).hi+stored[0].hi+total-R(c['output_action']).lo
 assert nr < -F(p['initial_decay'])
 return {'passed':True,'method':'Independent Fraction finite-Laurent algebra and 100-place source inclusion arithmetic.',
  'zero_potential_coefficients_rechecked':len(vs),'gauge_target_coefficients_rechecked':len(ptcheck),
  'source_B_coefficients_rechecked':len(bp),'finite_circle_Fourier_coefficients_recomputed':len(fc),
  'positive_density':True,'proof_only_truncation_arithmetic_rechecked':True,'separate_legacy_costs_preserved':True,'source_whole_intervals':len(src),'circle_all_angles_l1_check':True,
  'circle_bound_strictly_negative':True,
  'scope':'Finite coefficient relations, density norm, source-box algebra, finite Laurent algebra and the all-angle coefficient l1 bound. Transcendental and infinite-tail enclosures are inherited from the main certificate; no foundational re-proof.'}

def main():
 pa=argparse.ArgumentParser();pa.add_argument('certificate',nargs='?',default='certificate.json');pa.add_argument('--output',default='certificate_recheck.json')
 a=pa.parse_args();r=check(a.certificate);Path(a.output).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
if __name__=='__main__':main()
