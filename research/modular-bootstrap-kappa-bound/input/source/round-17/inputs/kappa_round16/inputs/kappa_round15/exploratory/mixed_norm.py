"""Exploratory selection only; no all-spin inverse or kappa certificate."""
import sys, json, math
from pathlib import Path
import mpmath as mp
mp.mp.dps=100
root=Path('/mnt/data/round15_inputs/kappa_round14')
data=json.loads((root/'scalar_witness.json').read_text());cs=list(map(mp.mpf,data['coefficients']));B=mp.mpf(2)
def mom(r):
 return 2*B**r*sum(c*mp.mpf(math.factorial(2*r-1))*math.factorial(2*r)/(mp.mpf(math.factorial(2*r-i-1))*math.factorial(2*r+i+1)) for i,c in enumerate(cs) if i<2*r)
N=100
co=[mp.mpf(0)]+[2*(-1)**r*(8*mp.pi**2)**r*mom(r)/(mp.factorial(2*r)*mp.zeta(2*r+1)) for r in range(1,N+1)]
A=mp.acosh(2)
integ=[A]+[mp.sinh(n*A)/n for n in range(1,2*N+1)]
norm=mp.fsum(co[r]*co[s]*(integ[r+s]+integ[abs(r-s)])/2 for r in range(N+1) for s in range(N+1))
trial_norm=mp.fsum(c*c/(i+1) for i,c in enumerate(cs));q=mp.mpf('1.683531817438463426746150114278832e-11')*trial_norm
out={'status':'exploratory_not_a_certificate','squared_spin1_profile_norm':mp.nstr(norm,80),'plus_minus_pair_squared_norm':mp.nstr(2*norm,80),'scalar_quadratic':mp.nstr(q,50),'ratio_pair_to_quadratic':mp.nstr(2*norm/q,50),'point_values':{str(e):mp.nstr(mp.fsum(co[r]*mp.chebyt(r,e) for r in range(N+1)),50) for e in map(mp.mpf,['1','1.1','1.5','2'])}}
# Check proposed exact gamma/zeta factorization numerically on representative points.
c=4*mp.pi*mp.sqrt(2)
def mult(s):return 2**(-2*s)*mp.zeta(-2*s)/mp.zeta(2*s)
def a(s):return 2*s/(1+2*s)*mp.zeta(1+2*s) if s else mp.mpf(1)
def h(s):return (8*mp.pi**2)**(-2*s)*mp.gamma(2+2*s)/mp.gamma(2-2*s)
out['hankel_factorization_residuals']={str(t):mp.nstr(abs(mult(1j*t)-a(1j*t)*h(1j*t)/a(-1j*t)),20) for t in map(mp.mpf,['0.1','1','7','50'])}
p=Path('/mnt/data/kappa_round15/exploratory/mixed_norm.json');p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
