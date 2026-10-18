"""Exploratory scalar Nystrom eigenvalues only, not full-space certificates."""
import mpmath as mp, time, json, sys
mp.mp.dps=180
n=int(sys.argv[1]) if len(sys.argv)>1 else 48
Bs=[mp.mpf(x) for x in sys.argv[2:]] or [mp.mpf(1),mp.mpf(2)]
t0=time.time();r,w=mp.gauss_quadrature(n,'legendre')
c=[mp.mpf(0)]
for k in range(1, int(2*4*mp.pi*max(Bs))+80):
 c.append((-1)**k*(4*mp.pi)**(2*k)*mp.zeta(2*k)/mp.zeta(2*k+1)/mp.factorial(2*k))
outs=[]
for B in Bs:
 x=[(1+r[i])*mp.sqrt(B)/2 for i in range(n)]
 sw=[mp.sqrt(mp.sqrt(B)*w[i]/x[i]) for i in range(n)]
 A=mp.eye(n)
 for i in range(n):
  for j in range(i+1):
   xy=x[i]*x[j]
   v=(12*xy+mp.polyval(list(reversed(c)),xy**2))*sw[i]*sw[j]
   A[i,j]+=v
   if i!=j:A[j,i]+=v
 eig=mp.eigsy(A,eigvals_only=True)
 rec={'B':str(B),'n':n,'dps':mp.mp.dps,'min_eigenvalues':[mp.nstr(eig[i],48) for i in range(4)],'max_eigenvalue':mp.nstr(eig[n-1],48), 'minus_log_min_over_B':mp.nstr(-mp.log(eig[0])/B,40),'seconds':time.time()-t0}
 outs.append(rec);print(json.dumps(rec),flush=True)
print(json.dumps({'status':'exploratory_not_a_certificate','results':outs},indent=2),flush=True)
