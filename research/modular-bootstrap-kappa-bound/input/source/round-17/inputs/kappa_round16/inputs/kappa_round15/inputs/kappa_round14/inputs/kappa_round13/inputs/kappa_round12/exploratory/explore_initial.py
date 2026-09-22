import numpy as np
from scipy.optimize import differential_evolution
pi=np.pi

def cost(vals,kap):
    # U=v*a, B=beta*a, k=alpha*a, xi-integration fraction t
    R,Q,t,lrho=vals
    v=R*kap; beta=Q*v; rho=np.exp(lrho)
    chi=2*np.arctanh(np.sqrt(t+(1-t)/np.sqrt(R)))
    pos=2*pi*(t*np.sqrt(v-kap)+np.sqrt(2*kap+t*t*(v-kap)))
    neg=max(4*pi*np.sqrt(kap),2*pi*np.sqrt(v))
    al=max(0,(pos-neg)/chi)
    y2=v*(rho-1/rho)**2/16
    phi=4*pi*np.sqrt(v)-al*lrho+4*pi*np.sqrt(beta*(beta+y2))-4*pi*np.sqrt(beta)
    return phi
if __name__=='__main__':
    for kap in [.09,.1,.12,.15]:
        res=differential_evolution(lambda x:cost(x,kap),[(1.01,20),(1,10),(.01,.999),(.01,3)],tol=1e-8,maxiter=300,popsize=15,seed=5)
        print(kap,res.fun,res.x)
