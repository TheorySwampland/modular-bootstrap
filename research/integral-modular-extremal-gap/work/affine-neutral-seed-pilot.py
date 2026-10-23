"""Fixed a=4 affine-neutral seed pilot; this is not an interval certificate.

Run with: uv run --with numpy --with scipy --with mpmath python <this-file>
The output records literal floating coefficients and an exact moment-projection
recipe evaluated at 100 decimal digits. All continued Z(1/2) terms cancel
algebraically after that projection. Continuous correction is a separate step.
"""
from pathlib import Path
import math, json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.interpolate import BarycentricInterpolator

OUTPUT = Path(__file__).with_suffix('')
a=4.0; D=.15*a; C=.36*a; n=32; M=1200
mu=np.ones(M+1,dtype=int); phi=np.arange(M+1,dtype=int); prime=np.ones(M+1,dtype=bool)
mu[0]=0; prime[:2]=False
for p in range(2,M+1):
    if prime[p]:
        phi[p::p]-=phi[p::p]//p
        mu[p::p]*=-1
        mu[p*p::p*p]=0
        prime[2*p::p]=False
def ram(j):
    if j==0:return phi[1:].astype(float)
    return np.array([sum(d*mu[m//d] for d in range(1,abs(j)+1) if j%d==0 and m%d==0) for m in range(1,M+1)],float)
arith={}
for j in range(3):
    for J in [0,1,-1,2,-2]:
        if J==0: arith[j,J]=ram(j);continue
        if j==0: arith[j,J]=ram(J);continue
        out=[]
        for m in range(1,M+1):
            if m==1:out.append(1.0);continue
            r=np.array([r for r in range(1,m) if math.gcd(r,m)==1],int)
            inv=np.array([pow(int(r0),-1,m) for r0 in r],int)
            out.append(np.cos(2*np.pi*(j*r+J*inv)/m).sum())
        arith[j,J]=np.array(out)

def cos_root(x):
    return np.where(x>=0,np.cos(np.sqrt(np.abs(x))),np.cosh(np.sqrt(np.abs(x))))
def kernel(e,j,ep,J):
    e=np.asarray(e);ep=np.asarray(ep)
    xx=(e[:,None]+j)*(ep[None,:]+J)*(2*np.pi)**2
    yy=(e[:,None]-j)*(ep[None,:]-J)*(2*np.pi)**2
    ans=np.zeros_like(xx)
    for m,s in enumerate(arith[j,J],1):
        ans+=2*s/m*(cos_root(xx/m**2)*cos_root(yy/m**2)-1)
    return ans
def vacuum(e,j):
    return kernel(e,j,[-a],0)[:,0]+kernel(e,j,[2-a],0)[:,0]-kernel(e,j,[1-a],1)[:,0]-kernel(e,j,[1-a],-1)[:,0]
def leading(e,j):
    u=np.maximum(e+j,0);v=np.maximum(e-j,0)
    d=lambda x: np.cosh(2*np.pi*np.sqrt(a*x))-np.cosh(2*np.pi*np.sqrt((a-2)*x))
    return 2*d(u)*d(v)
def tau(b,j):return b+j*j/(4*b)

blocks=[]
for j in [0,1,2]:
    low=float(j)
    mid=tau(D,j) if j<2*D else low
    top=tau(C,j)
    for label,left,right in [('I',low,mid),('X',mid,top)]:
        if right<=left:continue
        z,w=leggauss(n)
        if j==0:
            lo,hi=np.sqrt(left),np.sqrt(right)
            u=lo+(hi-lo)*(z+1)/2; e=u*u
            ww=w*(hi-lo)/u
        else:
            lo,hi=np.sqrt(left-j),np.sqrt(right-j)
            u=lo+(hi-lo)*(z+1)/2;e=j+u*u
            ww=w*(hi-lo)/np.sqrt(2*j+u*u)
        blocks.append(dict(j=j,label=label,e=e,w=ww))
E=np.concatenate([b['e'] for b in blocks]); W=np.concatenate([b['w'] for b in blocks]); J=np.concatenate([np.full(n,b['j']) for b in blocks])
inside=np.concatenate([np.full(n,b['label']=='I') for b in blocks]); N=len(E)
def response(e,j):
    ans=np.zeros((len(e),N))
    for inp in [0,1,2]:
        ix=np.where(J==inp)[0]
        kk=kernel(e,j,E[ix],inp)
        if inp:kk+=kernel(e,j,E[ix],-inp)
        ans[:,ix]=kk*W[ix]
    return ans

scale=max(1,leading(np.array([D]),0)[0]); eq=[];rhs=[]
for j in [0,1,2]:
    ix=np.where(inside&(J==j))[0]
    rr=response(E[ix],j);rr[np.arange(len(ix)),ix]+=1
    eq.extend(rr);rhs.extend(-(vacuum(E[ix],j)+kernel(E[ix],j,[D],0)[:,0])/scale)
for j,target in [(0,-3),(1,1),(2,0)]:
    row=np.where(J==j,W,0);eq.append(row);rhs.append(target/scale)
eq.append(np.where(J==0,W*np.sqrt(E),0));rhs.append(-np.sqrt(D)/scale)
for j,target in [(0,2*a-2-D),(1,1-a),(2,0)]:
    eq.append(np.where(J==j,W*E,0));rhs.append(target/scale)
for j,target in [(0,-a*a-(a-2)**2-D**2),(1,(a-1)**2),(2,0)]:
    eq.append(np.where(J==j,W*E**2,0));rhs.append(target/scale)
eq=np.array(eq);rhs=np.array(rhs)
ineq=[];irhs=[]
for j in [0,1,2]:
    if j>2*C:continue
    left=tau(D,j) if j<2*D else j
    right=tau(C,j)
    ix=np.where((~inside)&(J==j))[0]
    uu=np.linspace(np.sqrt(left-j),np.sqrt(right-j),2*n+1)
    ee=j+uu*uu
    rr=response(ee,j)
    factor=ee if j==0 else np.sqrt(ee+j)
    nodefactor=E[ix] if j==0 else np.sqrt(E[ix]+j)
    interp=BarycentricInterpolator(np.sqrt(E[ix]-j),np.eye(n),rng=0)
    rr[:,ix]+=interp(uu)*factor[:,None]/nodefactor[None,:]
    vb=vacuum(ee,j)+kernel(ee,j,[D],0)[:,0]
    ineq.extend(-rr);irhs.extend((vb-.05*leading(ee,j))/scale-.01)
# Minimize a uniform coefficient magnitude; all sources are actual full cosines.
pieces=[];off=0
for block in blocks:
    if block['label']=='I': bb=np.eye(n)
    else:
        ee=block['e'];jj=block['j'];uu=np.sqrt(ee-jj)
        left=tau(D,jj) if jj<2*D else jj;right=tau(C,jj)
        lo=np.sqrt(left-jj);hi=np.sqrt(right-jj);tt=2*(uu-lo)/(hi-lo)-1
        fact=ee if jj==0 else np.sqrt(ee+jj)
        bb=fact[:,None]*np.polynomial.chebyshev.chebvander(tt,3)
    piece=np.zeros((N,bb.shape[1]));piece[off:off+n]=bb;pieces.append(piece);off+=n
B=np.column_stack(pieces);nv=B.shape[1]
Aeq=np.pad(eq@B,((0,0),(0,1)));Aub=np.pad(np.array(ineq)@B,((0,0),(0,1)))
boundrows=np.vstack([np.column_stack([B,-np.ones(N)]),np.column_stack([-B,-np.ones(N)])])
Aub=np.vstack([Aub,boundrows]);bub=np.concatenate([irhs,np.zeros(2*N)])
result=linprog(np.r_[np.zeros(nv),1.],A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=rhs,bounds=[(None,None)]*nv+[(0,None)],method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
info={'a':a,'D':D,'C':C,'quadrature_per_block':n,'denominator_cutoff':M,'success':bool(result.success),'message':result.message,'source_scale':float(scale)}
if result.success:
    z=B@result.x[:nv]
    info.update(max_scaled_seed=float(result.x[-1]),collocation_residual=float(np.max(np.abs(eq@z-rhs))),mass_scalar=float(W[J==0]@z[J==0]*scale+1),mass_each_spin_one=float(W[J==1]@z[J==1]*scale),scalar_sqrt=float((W[J==0]*np.sqrt(E[J==0]))@z[J==0]*scale+np.sqrt(D)),min_constraint_slack=float(np.min(np.array(irhs)-np.array(ineq)@z)))
    np.savez(OUTPUT.with_suffix('.npz'),E=E,W=W,J=J,inside=inside,z=z,scale=scale,B=B,y=result.x[:nv])
    checkE=[];checkW=[];checkJ=[];checkF=[];profiles=[]
    start=0
    for b in blocks:
        jj=b['j']; ee=b['e'];ff=z[start:start+n]*scale;start+=n
        u=np.sqrt(ee-jj)
        factor=ee if jj==0 else np.sqrt(ee+jj)
        ip=BarycentricInterpolator(u,ff/factor,rng=0)
        left=float(jj) if b['label']=='I' or jj>=2*D else tau(D,jj)
        right=tau(D,jj) if b['label']=='I' else tau(C,jj)
        zz,ww=leggauss(4*n)
        lo,hi=np.sqrt(left-jj),np.sqrt(right-jj)
        uu=lo+(hi-lo)*(zz+1)/2;eee=jj+uu*uu
        www=ww*(hi-lo)/(uu if jj==0 else np.sqrt(2*jj+uu*uu))
        fff=(eee if jj==0 else np.sqrt(eee+jj))*ip(uu)
        checkE.extend(eee);checkW.extend(www);checkJ.extend(np.full(len(eee),jj));checkF.extend(fff)
        profiles.append((jj,b['label'],left,right,ip))
    ce=np.array(checkE);cw=np.array(checkW);cj=np.array(checkJ);cf=np.array(checkF)
    def check_response(e,j):
        ans=np.zeros(len(e))
        for inp in [0,1,2]:
            ix=np.where(cj==inp)[0]
            kk=kernel(e,j,ce[ix],inp)
            if inp:kk+=kernel(e,j,ce[ix],-inp)
            ans+=kk@(cw[ix]*cf[ix])
        return ans
    interp_report=[]
    for jj,label,left,right,ip in profiles:
        uu=np.linspace(np.sqrt(left-jj),np.sqrt(right-jj),121)
        if jj==0 and left==0:uu=uu[1:]
        ee=jj+uu*uu;ff=(ee if jj==0 else np.sqrt(ee+jj))*ip(uu)
        total=ff+vacuum(ee,jj)+kernel(ee,jj,[D],0)[:,0]+check_response(ee,jj)
        rec={'j':jj,'block':label,'max_abs_total_scaled':float(np.max(abs(total))/scale)}
        if label=='X':rec.update(min_floor_slack_scaled=float(np.min(total-.05*leading(ee,jj))/scale))
        interp_report.append(rec)
    info['off_grid']=interp_report
    info['high_order_mass']={'scalar_with_atom':float((cw*cf)[cj==0].sum()+1),'spin_one':float((cw*cf)[cj==1].sum()),'sqrt_with_atom':float((cw*cf*np.sqrt(ce))[cj==0].sum()+np.sqrt(D))}


def project_seed(seed_path):
    import json
    import numpy as np
    import mpmath as mp

    mp.mp.dps=100
    v=np.load(seed_path)
    a=mp.mpf(4); D=mp.mpf(3)/5; C=mp.mpf(36)/25
    n=32; scale=mp.mpf(float(v['scale']))
    def poly_add(x,y):
        z=[mp.mpf(0)]*max(len(x),len(y))
        for i,t in enumerate(x):z[i]+=t
        for i,t in enumerate(y):z[i]+=t
        return z
    def poly_mul(x,y):
        z=[mp.mpf(0)]*(len(x)+len(y)-1)
        for i,s in enumerate(x):
            for j,t in enumerate(y):z[i+j]+=s*t
        return z
    def interp(x,y):
        b=list(y)
        for k in range(1,len(x)):
            for j in range(len(x)-1,k-1,-1):b[j]=(b[j]-b[j-1])/(x[j]-x[j-k])
        out=[mp.mpf(0)];basis=[mp.mpf(1)]
        for k,c in enumerate(b):
            out=poly_add(out,[c*t for t in basis])
            basis=poly_mul(basis,[-x[k],1])
        return out
    def integral(p,r,l,h):return sum(c*(h**(k+r+1)-l**(k+r+1))/(k+r+1) for k,c in enumerate(p))
    def tau(b,j):return b+mp.mpf(j*j)/(4*b)
    block=[]; ix=0;iy=0
    for j,label in [(0,'I'),(0,'X'),(1,'I'),(1,'X'),(2,'X')]:
        left=mp.mpf(j) if label=='I' or j>=2*D else tau(D,j)
        right=tau(D,j) if label=='I' else tau(C,j)
        lo=mp.sqrt(left-j);hi=mp.sqrt(right-j)
        if label=='I':
            ee=[mp.mpf(float(t)) for t in v['E'][ix:ix+n]]
            xx=[mp.sqrt(e-j) for e in ee]
            yy=[scale*mp.mpf(float(t))/(e if j==0 else mp.sqrt(e+j)) for t,e in zip(v['z'][ix:ix+n],ee)]
            p=interp(xx,yy);iy+=n
        else:
            cc=-(lo+hi)/(hi-lo);dd=2/(hi-lo)
            basis=[[mp.mpf(1)],[cc,dd],[2*cc*cc-1,4*cc*dd,2*dd*dd],[4*cc**3-3*cc,12*cc*cc*dd-3*dd,12*cc*dd*dd,4*dd**3]]
            p=[mp.mpf(0)]
            for b,c in zip(basis,v['y'][iy:iy+4]):p=poly_add(p,[scale*mp.mpf(float(c))*t for t in b])
            iy+=4
        block.append(dict(j=j,label=label,lo=lo,hi=hi,p=p));ix+=n
    def moments(j):
        out=[mp.mpf(0)]*(4 if j==0 else 3)
        for b in block:
            if b['j']!=j:continue
            p,l,h=b['p'],b['lo'],b['hi']
            if j==0: vals=[2*integral(p,r,l,h) for r in [1,2,3,5]]
            else:vals=[2*integral(p,0,l,h),2*j*integral(p,0,l,h)+2*integral(p,2,l,h),2*j*j*integral(p,0,l,h)+4*j*integral(p,2,l,h)+2*integral(p,4,l,h)]
            out=[x+y for x,y in zip(out,vals)]
        return out
    report=[]
    for j in range(3):
        before=moments(j)
        target=[mp.mpf(-3),-mp.sqrt(D),2*a-2-D,-a*a-(a-2)**2-D**2] if j==0 else [mp.mpf(1),1-a,(a-1)**2] if j==1 else [mp.mpf(0)]*3
        b=next(b for b in block if b['j']==j and b['label']=='X');lo,hi=b['lo'],b['hi']
        powers=[0,1,2,3] if j==0 else [0,1,2]
        columns=[]
        for power in powers:
            p=[mp.mpf(0)]*power+[mp.mpf(1)]
            if j==0:columns.append([2*integral(p,r,lo,hi) for r in [1,2,3,5]])
            else:columns.append([2*integral(p,0,lo,hi),2*j*integral(p,0,lo,hi)+2*integral(p,2,lo,hi),2*j*j*integral(p,0,lo,hi)+4*j*integral(p,2,lo,hi)+2*integral(p,4,lo,hi)])
        mat=mp.matrix([[columns[k][r] for k in range(len(powers))] for r in range(len(powers))])
        delta=mp.lu_solve(mat,mp.matrix([t-s for t,s in zip(target,before)]))
        for power,d in zip(powers,delta):b['p'][power]+=d
        envelope=(hi**2 if j==0 else mp.sqrt(2*j+hi**2))*sum(abs(d)*hi**power for power,d in zip(powers,delta))
        report.append(dict(j=j,raw_error=[mp.nstr(s-t,30) for s,t in zip(before,target)],powers=powers,correction=[mp.nstr(d,100) for d in delta],density_correction_bound=mp.nstr(envelope,30),projected_error=[mp.nstr(s-t,20) for s,t in zip(moments(j),target)]))
    out={'precision_digits':100,'projection':report,'block':[dict(j=b['j'],label=b['label'],lo=mp.nstr(b['lo'],100),hi=mp.nstr(b['hi'],100),power_coefficients=[mp.nstr(t,100) for t in b['p']]) for b in block]}

    return out

if result.success:
    info['moment_projection'] = project_seed(OUTPUT.with_suffix('.npz'))
    q=W*z*scale
    m3tv=float(np.sum(np.abs(q[J==0])*E[J==0]**3)+2*np.sum(np.abs(q[J!=0])*E[J!=0]**3)+a**3+(a-2)**3+2*(a-1)**3+D**3)
    info['approximate_third_absolute_source_moment']=m3tv
    info['conditional_arithmetic_tail']={}
    for name,ee in [('interior',61/60),('annulus',1921/900)]:
        info['conditional_arithmetic_tail'][name]=float((4*np.pi)**6*ee**3*m3tv/(1800*M**5)*np.cosh(4*np.pi*np.sqrt(a*ee)/(M+1)))
OUTPUT.with_suffix('.json').write_text(json.dumps(info,indent=2)+'\n')
print(json.dumps({k:v for k,v in info.items() if k!='moment_projection'},indent=2))
