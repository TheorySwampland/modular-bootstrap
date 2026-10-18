import numpy as np
from scipy.optimize import differential_evolution
p=np.pi
# ideal moment positivity and weighted Taylor quadrature bounds, exploratory only
for kap in [.09,.1,.15,.2]:
 def f(x):
  R,Q,s=x;v=R*kap;beta=Q*v
  alpha=2*p*(np.sqrt(v)-np.sqrt(kap))*s
  z=(alpha/(4*p))**2
  u=2*z/(z/beta+np.sqrt((z/beta)**2+4*z)) if z>0 else 0
  prop=(alpha/2*np.log(u) if u>0 else 0)+4*p*np.sqrt(beta*(beta-u))
  return 4*p*np.sqrt(v)+prop-4*p*np.sqrt(beta)
 res=differential_evolution(f,[(1.0001,20),(1,10),(.1,.99999)],seed=2,maxiter=300)
 print(kap,res.fun,res.x)
