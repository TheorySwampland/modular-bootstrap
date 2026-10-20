import mpmath as mp
mp.mp.dps=200
A=20*mp.pi; d=2*mp.pi; N=20

def mul(p,q):
 o=[mp.mpf(0)]*(len(p)+len(q)-1)
 for i,x in enumerate(p):
  for j,y in enumerate(q):o[i+j]+=x*y
 return o

def lag(n,x):return mp.fsum(mp.binomial(n,j)*(-x)**j/mp.factorial(j) for j in range(n+1))
C=[mp.mpf(1)]
for j in range(3):C=mul(C,[A-j*d,1])
C2=mul(C,C)
m=[mp.factorial(k)*(lag(k,-A)-2*mp.exp(-d)*lag(k,d-A)+mp.exp(-2*d)*lag(k,2*d-A)) for k in range(2*N+8)]
# x=u/A scales coefficient basis
v=[mp.fsum(C2[j]*m[k+j] for j in range(7))/A**k for k in range(2*N+2)]
H=mp.matrix(N+1); H1=mp.matrix(N+1)
for i in range(N+1):
 for j in range(N+1):H[i,j]=v[i+j];H1[i,j]=v[i+j+1]
scale=H[0,0]; H/=scale;H1/=scale
L=mp.cholesky(H);Li=L**-1;K=Li*H1*Li.T
vals,vecs=mp.eigsy(K)
import numpy as np
import cvxpy as cp
b=mp.mpf('.4')*A
rs=Li.T*vecs
qs=[mul(C,[rs[i,ell]/A**i for i in range(N+1)]) for ell in range(N+1)]
polys={}
for i in range(N+1):
 for j in range(i,N+1):
  Q=mul([b,-1],mul(qs[i],qs[j]))
  T=[(-1)**r/mp.factorial(r)*mp.fsum(Q[k]*mp.factorial(k)*mp.binomial(k,r) for k in range(r,len(Q))) for r in range(len(Q))]
  polys[i,j]=[(T[r]-Q[r])*A**r for r in range(len(Q))]
print('polynomial matrix ready',flush=True)
grid=list(np.linspace(.4,3,131))+list(np.geomspace(3,50,30))
rows=[]
for s in grid:
 mm=mp.matrix(N+1);ss=mp.mpf(str(s))
 for (i,j),p in polys.items():mm[i,j]=mm[j,i]=mp.polyval(list(reversed(p)),ss)
 norm=max(abs(mm[i,j]) for i in range(N+1) for j in range(N+1))
 rows.append(np.array([[float(mm[i,j]/norm) for j in range(N+1)] for i in range(N+1)]))
print('grid matrix ready',flush=True)
R=cp.Variable((N+1,N+1),symmetric=True)
vac=np.array([float(mp.mpf('.4')-vals[j]) for j in range(N+1)])
cons=[R>>0,cp.sum(cp.multiply(vac,cp.diag(R)))==1]
cons += [cp.trace(mm@R)>=0 for mm in rows]
prob=cp.Problem(cp.Minimize(cp.trace(R)),cons)
prob.solve(solver='CLARABEL',max_iter=250,tol_gap_abs=1e-9,tol_gap_rel=1e-9,tol_feas=1e-9)
print('status',prob.status,'trace',prob.value,flush=True)
if R.value is not None:
 print('least eigenvalue',np.linalg.eigvalsh(R.value)[0],'minimum grid margin',min(np.trace(mm@R.value) for mm in rows),flush=True)
 np.savez('/tmp/upper-null-fullgram-prototype.npz',R=R.value,grid=grid,vac=vac)
