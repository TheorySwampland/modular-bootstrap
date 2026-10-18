"""Select a trial polynomial numerically. Selection is NOT the certificate."""
from pathlib import Path
import mpmath as mp, math, json
mp.mp.dps=100
B=mp.mpf(2); degree=24; N=100
# f(x)= x sum c_i P_i^(0,1)(2x-1), 0<x<1, E=B*x*x
# Norm of the i-th basis is 1/(i+1).
def moment(l,i):
 if i>=l:return mp.mpf(0)
 return mp.mpf(math.factorial(l-1))*math.factorial(l)/(mp.mpf(math.factorial(l-i-1))*math.factorial(l+i+1))
A=mp.eye(degree+1)
A[0,0]+=12*B
for k in range(1,N+1):
 fac=(-1)**k*(4*mp.pi*B)**(2*k)*mp.zeta(2*k)/mp.zeta(2*k+1)/mp.factorial(2*k)
 vs=[2*mp.sqrt(i+1)*moment(2*k,i) for i in range(degree+1)]
 for i in range(degree+1):
  for j in range(i+1):
   val=fac*vs[i]*vs[j]; A[i,j]+=val
   if i!=j:A[j,i]+=val
D,V=mp.eigsy(A)
c=[mp.nstr(V[i,0]*mp.sqrt(i+1),60) for i in range(degree+1)]
result={'status':'rational_trial_vector_not_a_computed_spectrum','B':'2','variable':'x=sqrt(E/B)','basis':'f(x)=x*sum_i c_i P_i^(0,1)(2x-1)','coefficients':c,'trial_generation_eigenvalue':mp.nstr(D[0],60),'generation_degree':degree}
out=Path(__file__).resolve().parents[1]/'scalar_witness.json';out.write_text(json.dumps(result,indent=2)+'\n')
print(result['trial_generation_eigenvalue']);print(out)
