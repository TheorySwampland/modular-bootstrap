import numpy as np, math
from scipy.special import roots_legendre
U=math.log(2)
def f(u):
 x=np.abs(np.asarray(u))/U
 return np.maximum(1-x,0)-2*np.maximum(1-2*x,0)
def nodes(n, spin):
 cuts=[0,U/2,U] if abs(spin)==2 else [0,U/2,U,1.5*U,2*U]
 z,w=roots_legendre(n)
 us=[]; ws=[]
 for l,h in zip(cuts,cuts[1:]):
  us.extend((l+h)/2+(h-l)*z/2); ws.extend((h-l)*w/2)
 us=np.array(us); ws=np.array(ws)
 vals=f(us) if abs(spin)==2 else -f(us-U)
 return abs(spin)*np.cosh(us), ws*vals, float(np.dot(ws, vals**2))
def klos(m, j, J):
 if m==1:return 1.
 rs=np.array([r for r in range(1,m) if math.gcd(r,m)==1])
 inv=np.array([pow(int(r),-1,m) for r in rs])
 return float(np.cos(2*np.pi*((j*rs+J*inv)%m)/m).sum())
def run(M=128,n=20):
 spins=[1,2,-1,-2]; dat=[nodes(n,j) for j in spins]
 norm=sum(d[2] for d in dat)
 q=norm
 by=[]
 for m in range(1,M+1):
  dm=0.
  for ai,j in enumerate(spins):
   e,we,_=dat[ai]
   for bi,J in enumerate(spins):
    E,wE,_=dat[bi]
    a=2*np.pi/m*np.sqrt((e[:,None]+j)*(E[None,:]+J))
    b=2*np.pi/m*np.sqrt((e[:,None]-j)*(E[None,:]-J))
    # cancellation-friendly bracket
    bracket=-2*np.sin(a/2)**2-2*np.sin(b/2)**2+4*np.sin(a/2)**2*np.sin(b/2)**2
    dm+=2*klos(m,j,J)/m*np.einsum('i,ij,j->',we,bracket,wE)
  q+=dm; by.append(dm)
 print(M,n,norm,q,q/norm,'last',by[-1])
 return q,by
if __name__=='__main__':
 import sys
 run(int(sys.argv[1]) if len(sys.argv)>1 else 128,int(sys.argv[2]) if len(sys.argv)>2 else 20)
