"""Degree-six annulus candidate at fixed a=8, with exact affine projection.

Derived from the fixed cubic adaptive model; independent richer representation.
This discovery producer is not an interval certificate of the kernel or density.
Run with uv run --with numpy --with scipy --with python-flint python <this-file>.
Only this one charge is optimized. BLAS and OpenMP pools are restricted to one.
"""
from pathlib import Path
import os
for _key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[_key]='1'
import math, json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.interpolate import BarycentricInterpolator

OUTPUT = Path(__file__).with_suffix('')
a=8.0; D=.15*a; C=.36*a; n=32; M=1200
jmax=int(2*C)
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
cache=Path('/tmp/neutral-rich-arith.npz')
keys=[(j,J) for j in range(jmax+1) for J in range(-jmax,jmax+1)]
if cache.exists():
    saved=np.load(cache); arith={key:saved[f'{key[0]}_{key[1]}'] for key in keys}
else:
    values=np.empty((jmax+1,2*jmax+1,M))
    jj=np.arange(jmax+1)[:,None,None]
    JJ=np.arange(-jmax,jmax+1)[None,:,None]
    for m in range(1,M+1):
        if m==1: values[:,:,m-1]=1; continue
        units=np.array([r for r in range(1,m) if math.gcd(r,m)==1],int)
        inverse=np.array([pow(int(r),-1,m) for r in units],int)
        phase=jj*units[None,None,:]+JJ*inverse[None,None,:]
        values[:,:,m-1]=np.cos(2*np.pi*phase/m).sum(axis=2)
    arith={(j,J):values[j,J+jmax] for j,J in keys}
    np.savez(cache,**{f'{j}_{J}':value for (j,J),value in arith.items()})
print(json.dumps({'stage':'arithmetic_ready','annulus_degree':6}),flush=True)

def cos_root(x):
    return np.where(x>=0,np.cos(np.sqrt(np.abs(x))),np.cosh(np.sqrt(np.abs(x))))
# Direct small denominators plus a Taylor tail, still cut off at M=1200.
# This is a floating diagnostic, not an interval kernel enclosure.
tail_arith={key:[float(np.sum(val[31:]/np.arange(32,M+1,dtype=float)**(2*k+1))) for k in range(1,15)] for key,val in arith.items()}
def kernel(e,j,ep,J):
    e=np.asarray(e);ep=np.asarray(ep)
    xx=(e[:,None]+j)*(ep[None,:]+J)*(2*np.pi)**2
    yy=(e[:,None]-j)*(ep[None,:]-J)*(2*np.pi)**2
    ans=np.zeros_like(xx)
    for m,s in enumerate(arith[j,J][:31],1):
        ans+=2*s/m*(cos_root(xx/m**2)*cos_root(yy/m**2)-1)
    px=[np.ones_like(xx)];py=[np.ones_like(yy)]
    for k in range(1,15):
        px.append(-px[-1]*xx/((2*k)*(2*k-1)))
        py.append(-py[-1]*yy/((2*k)*(2*k-1)))
        ans+=2*tail_arith[j,J][k-1]*sum(px[r]*py[k-r] for r in range(k+1))
    return ans
def vacuum(e,j):
    return kernel(e,j,[-a],0)[:,0]+kernel(e,j,[2-a],0)[:,0]-kernel(e,j,[1-a],1)[:,0]-kernel(e,j,[1-a],-1)[:,0]
def leading(e,j):
    u=np.maximum(e+j,0);v=np.maximum(e-j,0)
    d=lambda x: np.cosh(2*np.pi*np.sqrt(a*x))-np.cosh(2*np.pi*np.sqrt((a-2)*x))
    return 2*d(u)*d(v)
def tau(b,j):return b+j*j/(4*b)

blocks=[]
for j in range(jmax+1):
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
high=[]
for bi,b in enumerate(blocks):
    jj=b['j'];left=float(jj) if b['label']=='I' or jj>=2*D else tau(D,jj)
    right=tau(D,jj) if b['label']=='I' else tau(C,jj)
    zz,ww=leggauss(128);lo,hi=np.sqrt(left-jj),np.sqrt(right-jj)
    uu=lo+(hi-lo)*(zz+1)/2;ee=jj+uu*uu
    wf=ww*(hi-lo)/(uu if jj==0 else np.sqrt(2*jj+uu*uu))
    factor=ee if jj==0 else np.sqrt(ee+jj)
    nodefactor=b['e'] if jj==0 else np.sqrt(b['e']+jj)
    ip=BarycentricInterpolator(np.sqrt(b['e']-jj),np.eye(n),rng=0)
    pp=ip(uu)*factor[:,None]/nodefactor[None,:]
    high.append(dict(j=jj,label=b['label'],e=ee,w=wf,u=uu,P=pp,ix=np.arange(bi*n,(bi+1)*n)))
def response(e,j):
    ans=np.zeros((len(e),N))
    for b in high:
        inp=b['j'];kk=kernel(e,j,b['e'],inp)
        if inp:kk+=kernel(e,j,b['e'],-inp)
        ans[:,b['ix']]=(kk*b['w'])@b['P']
    return ans
# Quadrature moment rows use the same interpolated source functions.
wm=[np.zeros(N) for _ in range(3)];whalf=np.zeros(N)
for b in high:
    for k in range(3):wm[k][b['ix']]=(b['w']*b['e']**k)@b['P']
    if b['j']==0:whalf[b['ix']]=(b['w']*np.sqrt(b['e']))@b['P']
scale=max(1,leading(np.array([D]),0)[0]); eq=[];rhs=[]
for j in range(jmax+1):
    ix=np.where(inside&(J==j))[0]
    rr=response(E[ix],j);rr[np.arange(len(ix)),ix]+=1
    eq.extend(rr);rhs.extend(-(vacuum(E[ix],j)+kernel(E[ix],j,[D],0)[:,0])/scale)
for j,target in [(0,-3),(1,1)]+[(j,0) for j in range(2,jmax+1)]:
    row=np.where(J==j,wm[0],0);eq.append(row);rhs.append(target/scale)
eq.append(np.where(J==0,whalf,0));rhs.append(-np.sqrt(D)/scale)
for j,target in [(0,2*a-2-D),(1,1-a)]+[(j,0) for j in range(2,jmax+1)]:
    eq.append(np.where(J==j,wm[1],0));rhs.append(target/scale)
for j,target in [(0,-a*a-(a-2)**2-D**2),(1,(a-1)**2)]+[(j,0) for j in range(2,jmax+1)]:
    eq.append(np.where(J==j,wm[2],0));rhs.append(target/scale)
eq=np.array(eq);rhs=np.array(rhs)
pieces=[];off=0
for block in blocks:
    if block['label']=='I': bb=np.eye(n)
    else:
        ee=block['e'];jj=block['j'];uu=np.sqrt(ee-jj)
        left=tau(D,jj) if jj<2*D else jj;right=tau(C,jj)
        lo=np.sqrt(left-jj);hi=np.sqrt(right-jj);tt=2*(uu-lo)/(hi-lo)-1
        fact=ee if jj==0 else np.sqrt(ee+jj)
        bb=fact[:,None]*np.polynomial.chebyshev.chebvander(tt,6)
    piece=np.zeros((N,bb.shape[1]));piece[off:off+n]=bb;pieces.append(piece);off+=n
B=np.column_stack(pieces);nv=B.shape[1]
from scipy.linalg import qr
from flint import arb,arb_mat,ctx
from types import SimpleNamespace
ctx.prec=512
core=eq@B
_,_,pivot=qr(core,mode='economic',pivoting=True)
nd=core.shape[0];dep=pivot[:nd];free=pivot[nd:]
def arbf(x):
    num,den=float(x).as_integer_ratio();return arb(num)/den
mm=arb_mat([[arbf(core[i,j]) for j in dep] for i in range(nd)])
bb=arb_mat([[arbf(rhs[i])]+[-arbf(core[i,j]) for j in free] for i in range(nd)])
ss=mm.solve(bb)
y0=np.zeros(nv);TT=np.zeros((nv,len(free)))
for r,j in enumerate(dep):
    y0[j]=float(ss[r,0]);TT[j]=[float(ss[r,k+1]) for k in range(len(free))]
for k,j in enumerate(free):TT[j,k]=1
def exact_profile(z,y):
    ctx.prec=4096
    raw={'E':E,'z':z,'y':y,'scale':globals()['scale']}
    scale_num,scale_den=float(globals()['scale']).as_integer_ratio()
    scale=arb(scale_num)/scale_den
    A=arb(8);D=arb(6)/5;C=arb(72)/25;N=32
    def exact(x):
        p,q=float(x).as_integer_ratio();return arb(p)/q
    scale=exact(raw['scale'])
    def add(x,y):
        z=[arb(0) for _ in range(max(len(x),len(y)))]
        for i,t in enumerate(x):z[i]+=t
        for i,t in enumerate(y):z[i]+=t
        return z
    def mul(x,y):
        z=[arb(0) for _ in range(len(x)+len(y)-1)]
        for i,s in enumerate(x):
            for j,t in enumerate(y):z[i+j]+=s*t
        return z
    def integral(p,r,lo,hi):return sum((c*(hi**(i+r+1)-lo**(i+r+1))/(i+r+1) for i,c in enumerate(p)),arb(0))
    def tau(b,j):return b+arb(j*j)/(4*b)
    block=[];ix=0;iy=0
    for j,label in [(j,label) for j in range(6) for label in ('I','X') if label=='X' or j<2*float(D)]:
        left=arb(j) if label=='I' or j>=2*float(D) else tau(D,j)
        right=tau(D,j) if label=='I' else tau(C,j)
        lo=(left-j).sqrt();hi=(right-j).sqrt()
        if label=='I':
            ee=[exact(t) for t in raw['E'][ix:ix+N]];xx=[(e-j).sqrt() for e in ee]
            yy=[scale*exact(t)/(e if j==0 else (e+j).sqrt()) for t,e in zip(raw['z'][ix:ix+N],ee)]
            V=arb_mat([[x**k for k in range(N)] for x in xx]);sol=V.solve(arb_mat([[v] for v in yy]));p=[sol[k,0] for k in range(N)];iy+=N
        else:
            cc=-(lo+hi)/(hi-lo);dd=2/(hi-lo)
            basis=[[arb(1)],[cc,dd]]
            for _degree in range(2,7):
                twice=[2*x for x in mul([cc,dd],basis[-1])]
                basis.append(add(twice,[-x for x in basis[-2]]))
            p=[arb(0)]
            for b,c in zip(basis,raw['y'][iy:iy+7]):p=add(p,[scale*exact(c)*v for v in b])
            iy+=7
        block.append(dict(j=j,label=label,lo=lo,hi=hi,p=p));ix+=N

    def row_moment(j,s):
        total=arb(0)
        for b in block:
            if b['j']!=j:continue
            p,lo,hi=b['p'],b['lo'],b['hi']
            if j==0:total+=2*integral(p,2*s+1,lo,hi)
            else:total+=2*sum((arb(math.comb(s,k))*j**(s-k)*integral(p,2*k,lo,hi) for k in range(s+1)),arb(0))
        return total
    def scalar_half():return sum((2*integral(b['p'],2,b['lo'],b['hi']) for b in block if b['j']==0),arb(0))
    for j in range(6):
        b=next(b for b in block if b['j']==j and b['label']=='X');lo,hi=b['lo'],b['hi']
        if j==0:
            old=[row_moment(0,0),scalar_half(),row_moment(0,1),row_moment(0,2)]
            target=[arb(-3),-D.sqrt(),2*A-2-D,-A*A-(A-2)**2-D*D]
            powers=[0,1,2,3];mat=arb_mat([[2*integral([arb(0)]*p+[arb(1)],r,lo,hi) for p in powers] for r in [1,2,3,5]])
        else:
            old=[row_moment(j,s) for s in range(3)]
            target=[arb(1),1-A,(A-1)**2] if j==1 else [arb(0)]*3
            powers=[0,1,2];mat=arb_mat([[2*sum((arb(math.comb(s,k))*j**(s-k)*integral([arb(0)]*p+[arb(1)],2*k,lo,hi) for k in range(s+1)),arb(0)) for p in powers] for s in range(3)])
        delta=mat.solve(arb_mat([[t-v] for t,v in zip(target,old)]))
        for k,p in enumerate(powers):b['p'][p]+=delta[k,0]


    def bernstein(p,lo,hi):
        n=len(p)-1
        power=[sum((p[i]*math.comb(i,k)*lo**(i-k)*(hi-lo)**k for i in range(k,n+1)),arb(0)) for k in range(n+1)]
        return [sum((power[k]*arb(math.comb(j,k))/math.comb(n,k) for k in range(j+1)),arb(0)) for j in range(n+1)]
    def split_half(b):
        left=[b[0]];right=[b[-1]]
        for _ in range(len(b)-1):
            b=[(x+y)/2 for x,y in zip(b,b[1:])];left.append(b[0]);right.append(b[-1])
        return left,list(reversed(right))
    def bern_cells(p,lo,hi,depth=6):
        cells=[bernstein(p,lo,hi)]
        for _ in range(depth):cells=[v for b in cells for v in split_half(b)]
        return cells
    def certified_abs_bound(values):
        bound=arb(str(max(float(c.abs_upper()) for c in values)*1.000001+1e-60))
        assert all(c.abs_upper()<bound for c in values)
        return bound
    tv=arb(0);s3=arb(0);m1=arb(0)
    for b in block:
        j,lo,hi=b['j'],b['lo'],b['hi'];cells=bern_cells(b['p'],lo,hi)
        for k,co in enumerate(cells):
            l=lo+(hi-lo)*k/len(cells);h=lo+(hi-lo)*(k+1)/len(cells);bound=certified_abs_bound(co)
            mass=(h*h-l*l)*bound if j==0 else 2*(h-l)*bound
            if j:mass*=2
            tv+=mass;s3+=(j+h*h)**3*mass;m1+=(j+h*h)*mass
    tv+=1;m1+=D;s3+=D**3+A**3+(A-2)**3+2*(A-1)**3



    return block,tv,m1

def evaluate_profile(b,uu):
    out=[]
    for u in uu:
        num,den=float(u).as_integer_ratio();x=arb(num)/den
        value=arb(0)
        for c in reversed(b['p']):value=value*x+c
        factor=x*x if b['j']==0 else (2*b['j']+x*x).sqrt()
        out.append(float(value*factor)/scale)
    return np.array(out)

ineq=[];irhs=[];sample_points=[]
def add_constraints(j,uu):
    ee=j+uu*uu;rr=response(ee,j)
    ix=np.where((~inside)&(J==j))[0]
    factor=ee if j==0 else np.sqrt(ee+j)
    nodefactor=E[ix] if j==0 else np.sqrt(E[ix]+j)
    ip=BarycentricInterpolator(np.sqrt(E[ix]-j),np.eye(n),rng=0)
    rr[:,ix]+=ip(uu)*factor[:,None]/nodefactor[None,:]
    vb=vacuum(ee,j)+kernel(ee,j,[D],0)[:,0]
    ineq.extend(-rr@B);irhs.extend((vb-.05*leading(ee,j))/scale-.01)
    sample_points.extend((j,float(x)) for x in uu)
for j in range(jmax+1):
    left=tau(D,j) if j<2*D else j;right=tau(C,j)
    add_constraints(j,np.linspace(np.sqrt(left-j),np.sqrt(right-j),65))
records=[];last_z=None;last_y=None
for iteration in range(8):
    ctx.prec=512
    Au=np.pad(np.array(ineq),((0,0),(0,1)))
    boundrows=np.vstack([np.column_stack([B,-np.ones(N)]),np.column_stack([-B,-np.ones(N)])])
    Au=np.vstack([Au,boundrows]);bu=np.r_[irhs,np.zeros(2*N)]
    AA=np.column_stack([Au[:,:nv]@TT,Au[:,-1]])
    bb2=bu-Au[:,:nv]@y0
    rr=np.maximum(1,np.maximum(abs(bb2),np.max(abs(AA),axis=1)))
    AA/=rr[:,None];bb2/=rr
    answer=linprog(np.r_[np.zeros(len(free)),1.],A_ub=AA,b_ub=bb2,bounds=[(None,None)]*len(free)+[(0,None)],method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    rec={'iteration':iteration,'annulus_constraint_count':len(ineq),'finite_lp_success':bool(answer.success),'message':answer.message}
    if not answer.success:
        AAf=np.array(ineq)@TT;bbf=np.array(irhs)-np.array(ineq)@y0
        rs=np.maximum(1,np.maximum(abs(bbf),np.max(abs(AAf),axis=1)));AAf/=rs[:,None];bbf/=rs
        dual=linprog(bbf,A_eq=np.vstack([AAf.T,np.ones(len(bbf))]),b_eq=np.r_[np.zeros(len(free)),1.],bounds=[(0,None)]*len(bbf),method='highs')
        if dual.success:
            active=np.where(dual.x>1e-9)[0]
            rec['floating_farkas']={'objective':float(dual.fun),'active_constraint':active.tolist(),'lambda':dual.x[active].tolist(),'rows':AAf[active].tolist(),'rhs':bbf[active].tolist(),'source_point':[sample_points[i] for i in active]}
        np.savez(OUTPUT.with_name(OUTPUT.name+'-finite-system.npz'),ineq=np.array(ineq),irhs=np.array(irhs),TT=TT,y0=y0)
        records.append(rec);print(json.dumps(rec),flush=True);break
    yy=y0+TT@answer.x[:-1];zz=B@yy
    last_z=zz;last_y=yy
    projected,tv,m1=exact_profile(zz,yy)
    source=[evaluate_profile(b,h['u']) for b,h in zip(projected,high)]
    def field(ee,j):
        result=vacuum(ee,j)/scale+kernel(ee,j,[D],0)[:,0]/scale
        for h,f in zip(high,source):
            jj=h['j'];kk=kernel(ee,j,h['e'],jj)
            if jj:kk+=kernel(ee,j,h['e'],-jj)
            result+=kk@(h['w']*f)
        return result
    scan=[];new=[]
    for b in projected:
        j=b['j'];lo=float(b['lo']);hi=float(b['hi']);uu=np.linspace(lo,hi,241)
        if j==0 and lo==0:uu=uu[1:]
        ee=j+uu*uu;val=evaluate_profile(b,uu)+field(ee,j)
        if b['label']=='I':
            scan.append({'j':j,'block':'I','max_abs_total_scaled':float(np.max(abs(val)))})
            continue
        slack=val-.05*leading(ee,j)/scale;k=int(np.argmin(slack));minimum=float(slack[k])
        scan.append({'j':j,'block':'X','min_floor_slack_scaled':minimum,'min_u':float(uu[k]),'min_E':float(ee[k])})
        if minimum<.005:
            du=(hi-lo)/960
            for point in [uu[k]-du,uu[k],uu[k]+du]:
                if lo<=point<=hi:new.append((j,float(point)))
    rec.update(max_scaled_seed=float(answer.x[-1]),collocation_residual=float(np.max(abs(eq@zz-rhs))),source_tv_upper=tv.str(25),source_first_moment_upper=m1.str(25),log_tv_over_a_upper=(tv.log()/8).str(25),scan=scan,new_constraint_count=len(new))
    records.append(rec);print(json.dumps(rec),flush=True)
    if not new:break
    for j in range(jmax+1):
        pts=np.array([u for jj,u in new if jj==j])
        if len(pts):add_constraints(j,pts)
info={'a':a,'D':D,'C':C,'quadrature_per_block':n,'source_quadrature_per_block':128,'denominator_cutoff':M,'seed_row_max':jmax,'equality_rows':nd,'coefficient_count':nv,'annulus_degree':6,'free_dimension':len(free),'equality_condition_display':float(np.linalg.cond(core)),'source_scale':float(scale),'iteration':records,'scope':'Finite adaptive LP and finer floating diagnostic after exact affine projection; no continuous positivity certificate.'}
if last_z is not None:np.savez(OUTPUT.with_suffix('.npz'),E=E,W=W,J=J,inside=inside,z=last_z,scale=scale,B=B,y=last_y,annulus_degree=6)
OUTPUT.with_suffix('.json').write_text(json.dumps(info,indent=2)+'\n')
