"""Exploratory full-kernel finite spin test, with exact zero-mass cancellation."""
import math,sys,json,time
from pathlib import Path
import numpy as np
import mpmath as mp
mp.mp.dps=85
ROOT=Path('/mnt/data/round15_inputs/kappa_round14')
cs=list(map(mp.mpf,json.loads((ROOT/'scalar_witness.json').read_text())['coefficients']))
B=mp.mpf(2);a=mp.acosh(2);mu=mp.sqrt(3)/a
norm=a/2+mp.sqrt(3)-3/a
# exact even-row kernel on the +/-1 symmetric test. Each source row g/sqrt2.
Nq=50;r,w=mp.gauss_quadrature(Nq,'legendre');
us=[a*(1+r[i])/2 for i in range(Nq)]; ws=[a*w[i]/2 for i in range(Nq)]; es=[mp.cosh(x) for x in us];
weights=[float(ws[i]*(es[i]-mu)/mp.sqrt(norm)) for i in range(Nq)]
plus=np.sqrt(np.outer(np.array(list(map(float,es)))+1,np.array(list(map(float,es)))+1))
minus=np.sqrt(np.outer(np.array(list(map(float,es)))-1,np.array(list(map(float,es)))-1))
cross=np.sqrt(np.outer(np.array(list(map(float,es)))+1,np.array(list(map(float,es)))-1))
wt=np.outer(weights,weights)
Ms=int(sys.argv[1]) if len(sys.argv)>1 else 1200
t0=time.time();s=0.
for m in range(1,Ms+1):
 if m==1:sp=sm=1.
 else:
  rr=np.array([x for x in range(1,m) if math.gcd(x,m)==1]);iv=np.array([pow(int(x),-1,m) for x in rr]);
  sp=np.cos(2*np.pi*(rr+iv)/m).sum();sm=np.cos(2*np.pi*(rr-iv)/m).sum()
 p=2*np.pi/m
 vp=np.sum(wt*(np.cos(p*plus)*np.cos(p*minus)-1))
 vm=np.sum(wt*(np.cos(p*cross)*np.cos(p*cross.T)-1))
 s+=2*(sp*vp+sm*vm)/m
# rigorous simple tail |S|<=m and |coscos-1| <= (args square sum)/2.
# each term <= 8 pi^2 E e/m^2; E,e<=2 ->32 pi^2 /m^2, parity sum <=64 pi^2 TV(g)^2 /Ms.
# zero-mass tailor n=1 exact smaller: each n=1 integral = -8pi^2 [int E g]^2 /m², both ->16pi² P1²/Ms.
# Full denominator tail remainder from n>=2 controlled by exp(8pi/m) and O(m^-4), integrate TV.
# This is exploration. No exact arithmetic verification here.
def mom(k):
 return 2*B**k*mp.fsum(c*mp.mpf(math.factorial(2*k-1))*math.factorial(2*k)/(mp.mpf(math.factorial(2*k-i-1))*math.factorial(2*k+i+1)) for i,c in enumerate(cs) if i<2*k)
integ=[a]+[mp.sinh(n*a)/n for n in range(1,102)]
coeff=[mp.mpf(0)]+[2*(-1)**k*(8*mp.pi**2)**k*mom(k)/(mp.factorial(2*k)*mp.zeta(2*k+1)) for k in range(1,101)]
c=mp.fsum(coeff[k]*((integ[k+1]+integ[abs(k-1)])/2-mu*integ[k]) for k in range(1,101))/mp.sqrt(norm)
q=mp.mpf('1.683531817438463426746150114278832e-11')
C=mp.sqrt(2)*c;D=1+s
print(json.dumps({'status':'exploratory_only','norm_g_squared':str(norm),'cross_single':str(c),'cross_parity':str(C),'nonzero_even_diagonal_approx':D,'fractional_reduction_estimate':str(C*C/(D*q)), 'scalar_trial_energy':str(q),'denominator_cutoff':Ms,'seconds':time.time()-t0},indent=2))
