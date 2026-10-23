"""Continuous profile checks for the literal a=4 affine-neutral seed."""
import json, math, time, argparse, hashlib
from pathlib import Path
import numpy as np
from flint import arb, arb_mat, ctx

root=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--kernel',type=Path,required=True);ap.add_argument('--seed',type=Path,default=root/'affine-neutral-seed-pilot.npz');ap.add_argument('--inverse',type=Path,default=root/'neutral-seed-inverse.json');ap.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));args=ap.parse_args()
ctx.prec=4096
raw=np.load(args.seed)
data=json.loads(args.kernel.read_text())
inverse=json.loads(args.inverse.read_text())
assert inverse['status']=='PASS' and arb(inverse['annulus_gain_upper'])<50001
assert inverse['degree']==data['degree']==40 and inverse['cutoff']==data['cutoff']==1200
assert data['parity_measure']==[1,2,2]
K=data['degree']; M=data['cutoff']; N=32
A=arb(4); D=arb(3)/5; C=arb(36)/25; pi=arb.pi(); theta=arb(1)/20
start=time.monotonic()
def report(stage,**kw):print(json.dumps(dict(stage=stage,elapsed=time.monotonic()-start,**kw)),flush=True)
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
for j,label in [(0,'I'),(0,'X'),(1,'I'),(1,'X'),(2,'X')]:
    left=arb(j) if label=='I' or j>=2*float(D) else tau(D,j)
    right=tau(D,j) if label=='I' else tau(C,j)
    lo=(left-j).sqrt();hi=(right-j).sqrt()
    if label=='I':
        ee=[exact(t) for t in raw['E'][ix:ix+N]];xx=[(e-j).sqrt() for e in ee]
        yy=[scale*exact(t)/(e if j==0 else (e+j).sqrt()) for t,e in zip(raw['z'][ix:ix+N],ee)]
        V=arb_mat([[x**k for k in range(N)] for x in xx]);sol=V.solve(arb_mat([[v] for v in yy]));p=[sol[k,0] for k in range(N)];iy+=N
    else:
        cc=-(lo+hi)/(hi-lo);dd=2/(hi-lo)
        basis=[[arb(1)],[cc,dd],[2*cc**2-1,4*cc*dd,2*dd**2],[4*cc**3-3*cc,12*cc**2*dd-3*dd,12*cc*dd**2,4*dd**3]]
        p=[arb(0)]
        for b,c in zip(basis,raw['y'][iy:iy+4]):p=add(p,[scale*exact(c)*v for v in b])
        iy+=4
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
for j in range(3):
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
report('exact_projection')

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
tv=arb(0);s3=arb(0)
for b in block:
    j,lo,hi=b['j'],b['lo'],b['hi'];cells=bern_cells(b['p'],lo,hi)
    for k,co in enumerate(cells):
        l=lo+(hi-lo)*k/len(cells);h=lo+(hi-lo)*(k+1)/len(cells);bound=certified_abs_bound(co)
        mass=(h*h-l*l)*bound if j==0 else 2*(h-l)*bound
        if j:mass*=2
        tv+=mass;s3+=(j+h*h)**3*mass
tv+=1;s3+=D**3+A**3+(A-2)**3+2*(A-1)**3
report('source_bound',positive_source_tv=tv.str(18),third_absolute_moment=s3.str(18))

mom=[]
for j,n in data['poly']:
    value=row_moment(j,n)
    if j==0:value+=(-A)**n+(2-A)**n+D**n
    elif j==1:value-= (1-A)**n
    if j:value*=2
    if n<=2:
        assert value.contains(0)
        value=arb(0)
    mom.append([value])
Mat=arb_mat([[arb(v) for v in row] for row in data['matrix']]);field=Mat*arb_mat(mom)
fieldE={j:[field[j*(K+1)+r,0] for r in range(K+1)] for j in range(3)}
assert fieldE[0][0].contains(0);fieldE[0][0]=arb(0)

def substitute_E(p,j):
    out=[arb(0)]*(2*(len(p)-1)+1)
    for n,c in enumerate(p):
        for k in range(n+1):out[2*k]+=c*math.comb(n,k)*j**(n-k)
    return out
def cos_tail(z,k):return z**(2*k+2)/math.factorial(2*k+2)/(1-z*z/((2*k+3)*(2*k+4)))
def field_error(E):
    zp=4*pi*(A*E).sqrt();zs=4*pi*(tau(C,2)*E).sqrt()
    tay=2*arb(2*K+2).zeta()*(4*cos_tail(zp,K)+tv*cos_tail(zs,K))
    ar=(4*pi)**6*E**3*s3/(1800*M**5)*(zp/(M+1)).cosh()
    return tay+ar
def sqrt_poly(j,hi,L=60):
    out=[arb(0)]*(2*L+1);out[0]=(2*j)**arb('.5');b=arb(1)
    for k in range(1,L+1):b*= (arb('.5')-(k-1))/k;out[2*k]=(2*j)**arb('.5')*b/(2*j)**k
    b*= (arb('.5')-L)/(L+1)
    err=(2*j)**arb('.5')*abs(b)*(hi*hi/(2*j))**(L+1)
    return out,err
report('field_polynomial')

res2=arb(0);residual=[]
for b in block:
    if b['label']!='I':continue
    j,lo,hi=b['j'],b['lo'],b['hi'];r=substitute_E(fieldE[j],j)
    if j==0:
        r=add(r,[arb(0),arb(0)]+b['p']);assert r[0].contains(0) and r[1].contains(0)
        r=r[2:];sup=certified_abs_bound([c for cell in bern_cells(r,lo,hi) for c in cell])
        # The field tail has a factor E^3; divide by E and maximize at D.
        err=field_error(D)/D
        upper=sup+err;res2+=2*hi**3/3*upper**2
    else:
        sq,err=sqrt_poly(j,hi);r=add(r,mul(sq,b['p']))
        pbound=certified_abs_bound([c for cell in bern_cells(b['p'],lo,hi) for c in cell]);sup=certified_abs_bound([c for cell in bern_cells(r,lo,hi) for c in cell])
        upper=sup+err*pbound+field_error(tau(D,j));res2+=2*(2*D/j).log()*upper**2
    residual.append(dict(j=j,polynomial_bound=sup.str(18),full_bound=upper.str(18)))
res=res2.sqrt();report('residual',norm_upper=res.str(25),row=residual)

# Positive denominator-one vacuum polynomial, retaining all null factors.
def power_shift(j,n):return [arb(math.comb(n,k))*j**(n-k) for k in range(n+1)]
gamma=[arb(0)]+[(2*pi)**(2*n)*(A**n-(A-2)**n)/math.factorial(2*n) for n in range(1,K+1)]
leadingE={}
for j in range(3):
    p=[arb(0)]*(K+1)
    for n in range(2,K+1):
        for r in range(1,n):
            term=mul(power_shift(j,r),power_shift(-j,n-r));fac=2*gamma[r]*gamma[n-r]
            for k,c in enumerate(term):p[k]+=fac*c
    leadingE[j]=p
annulus=[];lower_all=None
for b in block:
    if b['label']!='X':continue
    j,lo,hi=b['j'],b['lo'],b['hi'];E=j+hi*hi
    pE=[x-theta*y for x,y in zip(fieldE[j],leadingE[j])];p=substitute_E(pE,j)
    if j==0:p=add(p,[arb(0),arb(0)]+b['p']);sqrt_err=arb(0)
    else:
        sq,err=sqrt_poly(j,hi);p=add(p,mul(sq,b['p']));pbound=certified_abs_bound([c for cell in bern_cells(b['p'],lo,hi) for c in cell]);sqrt_err=err*pbound
    cells=bern_cells(p,lo,hi);coeff=[c for cell in cells for c in cell]
    raw_lower=arb(str(min(float(c.lower()) for c in coeff)*.999999))
    assert all(c>raw_lower for c in coeff)
    error=field_error(E)+theta*8*cos_tail(4*pi*(A*E).sqrt(),K)+sqrt_err
    lower=raw_lower-error
    assert lower>0
    if lower_all is None or float(lower.lower())<float(lower_all.lower()):lower_all=lower
    annulus.append(dict(j=j,polynomial_lower=raw_lower.str(20),full_error=error.str(20),margin_lower=lower.str(20)))
    report('annulus_row',result=annulus[-1])
remaining=lower_all-50001*res
record=dict(status='PASS' if remaining>0 else 'PROFILE_ONLY',bits=ctx.prec,degree=K,cutoff=M,source_tv_upper=tv.str(25),source_third_moment_upper=s3.str(25),residual_norm_upper=res.str(25),residual_row=residual,annulus=annulus,annulus_correction_gain=50001,final_margin_lower=remaining.str(25),elapsed=time.monotonic()-start)
record['seed_sha256']=hashlib.sha256(args.seed.read_bytes()).hexdigest();record['inverse_sha256']=hashlib.sha256(args.inverse.read_bytes()).hexdigest();record['kernel_sha256']=hashlib.sha256(args.kernel.read_bytes()).hexdigest()
args.output.write_text(json.dumps(record,indent=2)+'\n');report('done',result=record)
