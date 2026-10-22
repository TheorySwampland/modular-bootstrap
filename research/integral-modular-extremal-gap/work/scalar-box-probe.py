"""Reproduce one exploratory a=16 scalar physical-box diagnostic.

Run with:
    uv run --with mpmath --with numpy --with scipy python work/scalar-box-probe.py

All three stages retain their executed arithmetic. Generated matrices stay in
one temporary directory. This is not an interval certificate or an asymptotic
claim; see scalar-box-probe.md for the exact tested subspace and limitations.
"""

from pathlib import Path
from tempfile import TemporaryDirectory

MATRIX_STAGE = r'''
import json
import time
from pathlib import Path
import mpmath as mp

mp.mp.dps=160
a=mp.mpf(16)
B=mp.mpf('0.36')*a
polynomial_dimension=96
dimension=polynomial_dimension+1
degree=220
start=time.monotonic()

def power_moments(n):
    r=1/(n+1)
    out=[mp.sqrt(2)*B**n*r]
    for k in range(1,polynomial_dimension):
        r *= (n-k)/(n+k+1)
        out.append(mp.sqrt(2*k+2)*B**n*r)
    return out

b=[v/mp.sqrt(B) for v in power_moments(mp.mpf('.5'))]
s=mp.sqrt(1-mp.fsum(v*v for v in b))
g=mp.matrix([mp.sqrt(B)*v for v in b]+[mp.sqrt(B)*s])
P=mp.eye(dimension)+12*g*g.T
moments=[]
coeff=[]
for n in range(1,degree+1):
    row=power_moments(mp.mpf(n))
    row.append((B**n/(n+mp.mpf('.5'))-mp.fsum(b[k]*row[k] for k in range(polynomial_dimension)))/s)
    ck=(-1)**n*(4*mp.pi)**(2*n)/mp.factorial(2*n)*mp.zeta(2*n)/mp.zeta(2*n+1)
    moments.append(row)
    coeff.append(ck)
    for i in range(dimension):
        for j in range(i+1):
            P[i,j]+=ck*row[i]*row[j]
for i in range(dimension):
    for j in range(i):P[j,i]=P[i,j]
print('matrix_ready',round(time.monotonic()-start,1),'g_residual',mp.nstr(s,12),flush=True)
vals,vecs=mp.eigsy(P)
print('eigenvalue_log_rates',[mp.nstr(mp.log(vals[i])/a,18) if vals[i]>0 else str(vals[i]) for i in range(min(14,dimension))],flush=True)
print('dangerous_count',sum(v<=mp.exp(-a) for v in vals),flush=True)
out={'a':str(a),'B':str(B),'dimension':dimension,'polynomial_dimension':polynomial_dimension,'degree':degree,'digits':mp.mp.dps,
'eigenvalues':[str(v) for v in vals], 'eigenvectors':[[str(vecs[i,j]) for j in range(dimension)] for i in range(dimension)],
'moments':[[str(v) for v in row] for row in moments], 'coef':[str(v) for v in coeff],
'matrix':[[str(P[i,j]) for j in range(dimension)] for i in range(dimension)],
'g':[str(v) for v in g], 'b':[str(v) for v in b],'s':str(s),'seconds':time.monotonic()-start}
Path(__file__).with_name('jacobi-matrix-96.json').write_text(json.dumps(out))
print('saved',out['seconds'],flush=True)
'''

SOURCE_STAGE = r'''
import json
import math
import time
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.optimize import lsq_linear

mp.mp.dps=140
start=time.monotonic()
path=Path(__file__).with_name('jacobi-matrix-96.json')
data=json.loads(path.read_text())
a=mp.mpf(data['a']);B=mp.mpf(data['B'])
g=mp.mpf('.15')*a; lower=mp.mpf('.23')*a; upper=mp.mpf('.28')*a
degree=data['degree']; basis_dimension=data['dimension']; modes=12
vals=[mp.mpf(v) for v in data['eigenvalues']]
eig=mp.matrix([[mp.mpf(v) for v in row[:modes]] for row in data['eigenvectors']])
U=eig*mp.diag([1/mp.sqrt(v) for v in vals[:modes]])
mom=mp.matrix([[mp.mpf(v) for v in row] for row in data['moments']])
T=mom*U
growth=mp.matrix([[mp.mpf(v) for v in data['g']]])*U
zeta={}
for J in range(3):
    zeta[J]=[mp.zeta(2*n)/mp.zeta(2*n+1) if J==0 else
        mp.fsum(mp.mpf(d)**(-2*n) for d in range(1,J+1) if J%d==0)/mp.zeta(2*n+1)
        for n in range(1,degree+1)]
factor=[(-1)**n*(2*mp.pi)**(2*n)/mp.factorial(2*n) for n in range(1,degree+1)]

def col_coeff(E,J):
    S0=mp.mpf(2); S1=4*E
    out=[]
    for n in range(1,degree+1):
        S=S1 if n==1 else 4*E*S1-4*J*J*S0
        if n>1:S0,S1=S1,S
        out.append(factor[n-1]*zeta[J][n-1]*S)
    return out

constraints=mp.matrix(2,modes)
for J in (1,2):
    edge=mp.acosh(g/J)
    c=[factor[n-1]*zeta[J][n-1]*2*(2*J)**n*mp.sinh(n*edge)/n for n in range(1,degree+1)]
    constraints[J-1,:]=mp.matrix([c])*T
# The complete continued MWK row constant is annihilated by these exact
# convergent-series constraints. The unused series tail is recorded below.
_,sing,V=mp.svd_r(constraints,full_matrices=True)
Z=V[2:,:].T
T=T*Z; growth=growth*Z
reduced=modes-2
print('constraints_ready',round(time.monotonic()-start,1),
      'singular_values',[mp.nstr(v,8) for v in sing],flush=True)

def response(E,J):
    ans=mp.matrix([col_coeff(E,J)])*T
    if J==0:ans+=12*mp.sqrt(E)*growth
    return ans.T

moduli=12
arith={}
for J in range(3):
    arith[J]=[]
    for m in range(1,moduli+1):
        units=[r for r in range(m) if math.gcd(r,m)==1]
        if m==1:units=[0]
        c=mp.fsum(mp.cos(2*mp.pi*J*r/m) for r in units)
        sp=mp.fsum(mp.cos(2*mp.pi*(J*r+(pow(r,-1,m) if m>1 else 0))/m) for r in units)
        sm=mp.fsum(mp.cos(2*mp.pi*(J*r-(pow(r,-1,m) if m>1 else 0))/m) for r in units)
        arith[J].append((c,sp,sm))

def mwk_numerator(E,J):
    total=mp.mpf(0)
    for m,(c,sp,sm) in enumerate(arith[J],1):
        t=2*mp.pi/m
        ap=mp.cosh(t*mp.sqrt(a*(E+J))); am=mp.cosh(t*mp.sqrt(a*(E-J)))
        bp=mp.cosh(t*mp.sqrt((a-2)*(E+J))); bm=mp.cosh(t*mp.sqrt((a-2)*(E-J)))
        total+=2/mp.mpf(m)*(c*(ap*am+bp*bm-2)-sp*(bp*am-1)-sm*(ap*bm-1))
    return total

order=64
nodes,weights=mp.gauss_quadrature(order,'legendre')
bvec=mp.matrix(reduced,1)
source_var=mp.mpf(0)
tail_bound=mp.mpf(0)
for J in range(3):
    for node,weight in zip(nodes,weights):
        t=(node+1)/2; weight=weight/2
        if J==0:
            E=g*t*t; measure=2*weight/t
        else:
            edge=mp.acosh(g/J); E=J*mp.cosh(edge*t); measure=edge*weight*2
        q=response(E,J)
        rho=mwk_numerator(E,J)
        bvec-=measure*rho*q
        source_var+=measure*abs(rho)
        # Each vacuum term |cosh u cosh v-1| <= (u+v)^2 exp(u+v)/2.
        # Sum all four seed weights and |S|/m<=1, then sum m^-2.
        raw_tail=4*(4*mp.pi*mp.sqrt(a*E))**2*mp.exp(4*mp.pi*mp.sqrt(a*E)/(moduli+1))/moduli
        tail_bound+=measure*raw_tail*mp.sqrt(mp.fsum(x*x for x in q))
    print('source_row',J,'seconds',round(time.monotonic()-start,1),flush=True)

qgap=response(g,0)
Mmax=mp.exp(4*mp.pi*mp.sqrt(mp.mpf('.15'))*a)
columns=[Mmax*qgap]
for J in range(3):
    for node,weight in zip(nodes,weights):
        E=(lower+upper)/2+(upper-lower)*node/2
        measure=(upper-lower)*weight/2/mp.sqrt(E*E-J*J)*(1 if J==0 else 2)
        H=mp.exp(2*mp.pi*(mp.sqrt(a*(E+J))+mp.sqrt(a*(E-J))))/(a+E+1)**10
        columns.append(measure*H*response(E,J))
    print('target_row',J,'seconds',round(time.monotonic()-start,1),flush=True)

scale=max(abs(v) for v in bvec)
A=np.array([[float(c[i]/scale) for c in columns] for i in range(reduced)])
bnp=np.array([float(v/scale) for v in bvec])
lo=np.r_[float(1/Mmax),-np.ones(len(columns)-1)]
hi=np.ones(len(columns))
fit=lsq_linear(A,-bnp,bounds=(lo,hi),tol=1e-13,max_iter=1000,lsq_solver='exact',verbose=0)
res=bnp+A@fit.x
dual=res/np.linalg.norm(res)
support=np.sum(np.abs(dual@A[:,1:]))
atom=min(float(dual@A[:,0])*float(1/Mmax),float(dual@A[:,0]))
dual_value=float(dual@bnp)+atom-support
print('source_root_log_rate',mp.nstr(mp.log(mp.sqrt(mp.fsum(v*v for v in bvec)))/a,16),flush=True)
print('source_tail_bound_log_rate',mp.nstr(mp.log(tail_bound)/a,16),flush=True)
print('finite_target_quadrature_optimum_log_rate',mp.nstr((mp.log(scale)+mp.log(np.linalg.norm(res)))/a,16),flush=True)
print('finite_target_dual_log_rate',mp.nstr((mp.log(scale)+mp.log(dual_value))/a,16) if dual_value>0 else 'nonpositive',flush=True)
print('multiplicity_scaled',fit.x[0],'saturated_fraction',np.mean(np.abs(fit.x[1:])>1-1e-7),'optimality',fit.optimality,'status',fit.status,flush=True)
out={'a':str(a),'B':str(B),'basis_dimension':basis_dimension,'modes':modes,'degree':degree,'digits':mp.mp.dps,'quadrature_order':order,'moduli':moduli,
  'scale':str(scale),'source':[str(v) for v in bvec],'source_tail_bound':str(tail_bound),'source_variation':[str(source_var)],
  'matrix_scaled':A.tolist(),'source_scaled':bnp.tolist(),'fit':fit.x.tolist(),'residual':res.tolist(),'dual':dual.tolist(),'dual_value_scaled':dual_value,
  'seconds':time.monotonic()-start,'whitened_moments':[[str(T[i,j]) for j in range(reduced)] for i in range(degree)],
  'whitened_g':[str(growth[0,j]) for j in range(reduced)]}
Path(__file__).with_name('source-box-probe.json').write_text(json.dumps(out))
print('saved',out['seconds'],flush=True)
'''

PROFILE_STAGE = r'''
import json
from pathlib import Path
import mpmath as mp

mp.mp.dps=120
path=Path(__file__).with_name('source-box-probe.json')
d=json.loads(path.read_text())
a=mp.mpf(d['a']);B=mp.mpf(d['B']);g=mp.mpf('.15')*a
lower=mp.mpf('.23')*a;upper=mp.mpf('.28')*a
degree=d['degree'];dimension=len(d['source'])
T=mp.matrix([[mp.mpf(v) for v in row] for row in d['whitened_moments']])
growth=mp.matrix([[mp.mpf(v) for v in d['whitened_g']]])
factor=[(-1)**n*(2*mp.pi)**(2*n)/mp.factorial(2*n) for n in range(1,degree+1)]
zeta={J:[mp.zeta(2*n)/mp.zeta(2*n+1) if J==0 else mp.fsum(mp.mpf(k)**(-2*n) for k in range(1,J+1) if J%k==0)/mp.zeta(2*n+1) for n in range(1,degree+1)] for J in range(3)}
def response(E,J):
    S0=mp.mpf(2);S1=4*E;coeff=[]
    for n in range(1,degree+1):
        S=S1 if n==1 else 4*E*S1-4*J*J*S0
        if n>1:S0,S1=S1,S
        coeff.append(factor[n-1]*zeta[J][n-1]*S)
    q=mp.matrix([coeff])*T
    if J==0:q+=12*mp.sqrt(E)*growth
    return q.T
def H(E,J):return mp.exp(2*mp.pi*(mp.sqrt(a*(E+J))+mp.sqrt(a*(E-J))))/(a+E+1)**10

nodes,_=mp.gauss_quadrature(d['quadrature_order'],'legendre')
locations=[(lower+upper)/2+(upper-lower)*x/2 for x in nodes]
cells=[lower]+[(x+y)/2 for x,y in zip(locations[:-1],locations[1:])]+[upper]
profiles={}
for J in range(3):
    signs=[1 if x>0 else -1 for x in d['fit'][1+64*J:1+64*(J+1)]]
    breaks=[lower];values=[]
    for i in range(1,len(signs)):
        if signs[i]!=signs[i-1]:
            breaks.append(cells[i]);values.append(signs[i-1])
    breaks.append(upper);values.append(signs[-1])
    profiles[J]=(breaks,values)

Mmax=mp.exp(4*mp.pi*mp.sqrt(mp.mpf('.15'))*a)
M=mp.nint(mp.mpf(repr(d['fit'][0]))*Mmax)
res=mp.matrix([mp.mpf(x) for x in d['source']])+M*response(g,0)
nodes,weights=mp.gauss_quadrature(48,'legendre')
for J,(breaks,values) in profiles.items():
    for left,right,value in zip(breaks[:-1],breaks[1:],values):
        for node,weight in zip(nodes,weights):
            E=(left+right)/2+(right-left)*node/2
            measure=(right-left)*weight/2/mp.sqrt(E*E-J*J)*(1 if J==0 else 2)
            res+=measure*value*H(E,J)*response(E,J)
print('actual_step_profile_projected_root_rate',mp.nstr(mp.log(mp.sqrt(mp.fsum(v*v for v in res)))/a,20))
print('integer_M',str(M))
print('profile', {J:([mp.nstr(x,18) for x in br],vs) for J,(br,vs) in profiles.items()})
out={'integer_M':str(M),'root_rate':str(mp.log(mp.sqrt(mp.fsum(v*v for v in res)))/a),
'profile':{J:{'breaks':[str(x) for x in br],'values':vs} for J,(br,vs) in profiles.items()},
'projected_residual':[str(v) for v in res]}
Path(__file__).with_name('continuum-profile.json').write_text(json.dumps(out))
'''

def main():
    with TemporaryDirectory(prefix="integral-modular-scalar-box-") as directory:
        directory = Path(directory)
        for label, source in (
            ("matrix", MATRIX_STAGE),
            ("source", SOURCE_STAGE),
            ("profile", PROFILE_STAGE),
        ):
            print(f"stage: {label}", flush=True)
            exec(compile(source, label, "exec"), {
                "__name__": "__main__",
                "__file__": str(directory / f"{label}.py"),
            })


if __name__ == "__main__":
    main()
