"""Optimistic scalar design diagnostic; no feasibility or canonical bound claimed."""
import numpy as np
from scipy.optimize import differential_evolution
pi=np.pi
ang=np.linspace(0,2*pi,129)
for kap in [.09,.1,.12,.2]:
 def objective(xx):
  R,Q,logrho,t=xx
  U=R*kap; B=Q*U
  r=np.exp(logrho); X=np.sqrt(U)
  ell=X/2+X/4*(r+1/r)*np.cos(ang)+1j*X/4*(r-1/r)*np.sin(ang)
  cost=4*pi*np.sqrt(B)*np.max(np.sqrt(B-ell**2+0j).real)
  # generous Gauss-Laguerre-inspired degree ceiling, unproved for original data
  d=2*pi*(np.sqrt(U)-np.sqrt(kap))
  return 4*pi*np.sqrt(U)-d*logrho+cost-4*pi*np.sqrt(B)
 res=differential_evolution(objective,[(1.0001,20),(1.0001,10),(0,4),(.01,.99)],seed=7,maxiter=180,popsize=12,tol=1e-8)
 print(kap,res.fun,res.x,flush=True)
