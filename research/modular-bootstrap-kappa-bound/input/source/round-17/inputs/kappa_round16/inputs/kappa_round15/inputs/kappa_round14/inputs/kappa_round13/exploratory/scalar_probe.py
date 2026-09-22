import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import roots_legendre
import mpmath as mp
mp.mp.dps=65

def phi_sieve(N):
 p=np.arange(N+1,dtype=np.int64)
 for j in range(2,N+1):
  if p[j]==j:p[j::j]-=p[j::j]//j
 p[1]=1
 return p

def mat(B,n=128):
 r,w=roots_legendre(n);x=(r+1)*np.sqrt(B)/2;w=w*np.sqrt(B)/2
 T=4*np.pi*x[:,None]*x[None,:];Y=x[:,None]*x[None,:]
 N=max(24,int(16*B))
 phi=phi_sieve(N)
 Q=np.zeros_like(T)
 for j in range(1,N+1):Q-=2*float(phi[j])/j*np.sin(T/(2*j))**2
 for k in range(1,15):
  s=mp.zeta(2*k)/mp.zeta(2*k+1)-mp.fsum(mp.mpf(int(phi[j]))/mp.mpf(j)**(2*k+1) for j in range(1,N+1))
  Q+=float((-1)**k*s/mp.factorial(2*k))*T**(2*k)
 R=Q+12*Y
 sw=np.sqrt(2*w/x)
 K=R*sw[:,None]*sw[None,:]
 return np.eye(n)+K
if __name__=='__main__':
 for B in [.1,.3,.5,1,2,3,5,8,12]:
  e=eigvalsh(mat(B))
  print(B, e[:4], 'max',e[-1],flush=True)
