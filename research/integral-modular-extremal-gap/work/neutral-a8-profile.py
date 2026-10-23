"""Continuous a=8 affine-neutral profile certificate, for degree3 or degree6 annuli.

Run with uv run --with numpy --with python-flint python <this-file>.
The seed consists of literal binary rational coefficients followed by the exact
rowwise affine projection defined below. No finite LP status is used as proof.
"""
import argparse, hashlib, json, math, time
from pathlib import Path
import numpy as np
from flint import arb, arb_mat, ctx
ap=argparse.ArgumentParser()
ap.add_argument('--seed',type=Path,default=Path(__file__).with_name('affine-neutral-seed-a8-adaptive.npz'))
ap.add_argument('--annulus-degree',type=int,default=3)
ap.add_argument('--degree',type=int,default=100)
ap.add_argument('--cutoff',type=int,default=1200)
ap.add_argument('--bits',type=int,default=4096)
ap.add_argument('--arithmetic-cache',type=Path,default=Path('/tmp/neutral-a8-arithmetic.json'))
ap.add_argument('--output',type=Path,default=Path(__file__).with_name('affine-neutral-seed-a8-profile.json'))
args=ap.parse_args();ctx.prec=args.bits
K=args.degree;M=args.cutoff;N=32;A=arb(8);D=arb(6)/5;C=arb(72)/25;pi=arb.pi();theta=arb(1)/20
raw=np.load(args.seed);scale_num,scale_den=float(raw['scale']).as_integer_ratio();scale=arb(scale_num)/scale_den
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
        for k in range(2,args.annulus_degree+1):basis.append(add([2*v for v in mul([cc,dd],basis[-1])],[-v for v in basis[-2]]))
        p=[arb(0)]
        for b,c in zip(basis,raw['y'][iy:iy+args.annulus_degree+1]):p=add(p,[scale*exact(c)*v for v in b])
        iy+=args.annulus_degree+1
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
tv=arb(0);s3=arb(0);m1=arb(0)
for b in block:
    j,lo,hi=b['j'],b['lo'],b['hi'];cells=bern_cells(b['p'],lo,hi)
    for k,co in enumerate(cells):
        l=lo+(hi-lo)*k/len(cells);h=lo+(hi-lo)*(k+1)/len(cells);bound=certified_abs_bound(co)
        mass=(h*h-l*l)*bound if j==0 else 2*(h-l)*bound
        if j:mass*=2
        tv+=mass;s3+=(j+h*h)**3*mass;m1+=(j+h*h)*mass
tv+=1;m1+=D;s3+=D**3+A**3+(A-2)**3+2*(A-1)**3
report('source_bound',positive_source_tv=tv.str(18),third_absolute_moment=s3.str(18))



# Source moments include the full vacuum quartet and the protected scalar atom.
mom={};vmom={}
for j in range(6):
    mom[j]=[];vmom[j]=[]
    for n in range(K+1):
        vac=(-A)**n+(2-A)**n if j==0 else -(1-A)**n if j==1 else arb(0)
        value=row_moment(j,n)+vac+(D**n if j==0 else 0)
        if n<=2:
            assert value.contains(0)
            value=arb(0)
        mom[j].append(value);vmom[j].append(vac)
assert (scalar_half()+D.sqrt()).contains(0)
report('source_moment')

# Arithmetic terms with a zero index are exact Ramanujan Dirichlet series.
Z={}
for J in range(6):
    vals=[arb(0)]*(K+1)
    for n in range(3,K+1):
        vals[n]=arb(2*n).zeta()/arb(2*n+1).zeta() if J==0 else sum((arb(1)/d**(2*n) for d in range(1,J+1) if J%d==0),arb(0))/arb(2*n+1).zeta()
    Z[0,J,1]=vals;Z[0,J,-1]=vals
pairs=[(j,J) for j in range(1,6) for J in range(j,6)]
if args.arithmetic_cache.exists():
    cached=json.loads(args.arithmetic_cache.read_text())
    assert cached['degree']==K and cached['cutoff']==M and cached['bits']>=args.bits
    for j,J in pairs:
        for sign in [1,-1]:Z[j,J,sign]=[arb(x) for x in cached['Z'][f'{j},{J},{sign}']]
    report('arithmetic_cache_loaded')
else:
    for j,J in pairs:
        for sign in [1,-1]:Z[j,J,sign]=[arb(0) for _ in range(K+1)]
    for m in range(1,M+1):
        if m==1:sums={(j,J,sign):arb(1) for j,J in pairs for sign in [1,-1]}
        else:
            counts={(j,J,sign):{} for j,J in pairs for sign in [1,-1]}
            for r in range(1,m):
                if math.gcd(r,m)!=1:continue
                inv=pow(r,-1,m)
                for j,J in pairs:
                    for sign in [1,-1]:
                        t=(j*r+sign*J*inv)%m;t=min(t,m-t)
                        bucket=counts[j,J,sign];bucket[t]=bucket.get(t,0)+1
            cos={t:(2*pi*t/m).cos() for t in set().union(*(set(v) for v in counts.values()))}
            sums={key:sum((count*cos[t] for t,count in bucket.items()),arb(0)) for key,bucket in counts.items()}
        power=arb(1)/m**7;step=arb(1)/(m*m)
        powers=[]
        for n in range(3,K+1):powers.append(power);power*=step
        for key,total in sums.items():
            for n,power in enumerate(powers,3):Z[key][n]+=total*power
        if m%200==0:report('arithmetic',m=m)
    digits=math.ceil(args.bits*math.log10(2))+12
    args.arithmetic_cache.write_text(json.dumps(dict(degree=K,cutoff=M,bits=args.bits,Z={','.join(map(str,key)):[x.str(digits) for x in val] for key,val in Z.items() if key[0]>0}))+'\n')
    report('arithmetic_cache_saved',path=str(args.arithmetic_cache))

# Q_n(x,y) is the even binomial cosine product polynomial. Its recurrence
# avoids building an entire kernel matrix. Reciprocity gives the reverse block.
field={j:[arb(0) for _ in range(K+1)] for j in range(6)}
leading={j:[arb(0) for _ in range(K+1)] for j in range(6)}
arith_error={j:[arb(0) for _ in range(K+1)] for j in range(6)}
pre=[2*(-1)**n*(2*pi)**(2*n)/math.factorial(2*n) for n in range(K+1)]
tail=[arb(0)]+[arb(1)/((2*n-1)*M**(2*n-1)) for n in range(1,K+1)]
def accumulate(j,J,n,r,s,q,za,zb):
    weight=pre[n]*q
    parity=(-1)**(n-s)
    if n>=3 and s>=3:
        arithmetic=za if J==0 else za+parity*zb
        field[j][r]+=weight*arithmetic*mom[J][s]
        if j and J:
            arith_error[j][r]+=abs(weight)*tail[n]*2*abs(mom[J][s])
    if n>=2 and J<=1:
        leading[j][r]+=weight*(1 if J==0 else 1+parity)*vmom[J][s]
for j in range(6):
    for J in range(j,6):
        previous={(0,0):1};current={(1,1):2}
        if j*J:current[0,0]=2*j*J
        for n in range(2,K+1):
            following={}
            def shift(src,dr,ds,factor):
                if not factor:return
                for (r,s),value in src.items():
                    key=(r+dr,s+ds);following[key]=following.get(key,0)+factor*value
            shift(current,1,1,4);shift(current,0,0,4*j*J)
            shift(previous,2,0,-4*J*J);shift(previous,1,1,-8*j*J);shift(previous,0,2,-4*j*j)
            following={key:value for key,value in following.items() if value}
            previous,current=current,following
            za=Z[j,J,1][n] if n>=3 else arb(0)
            zb=Z[j,J,-1][n] if n>=3 else arb(0)
            for (r,s),q in current.items():
                accumulate(j,J,n,r,s,q,za,zb)
                if j!=J:accumulate(J,j,n,s,r,q,za,zb)
        report('coefficient_block',j=j,J=J)
assert all(field[0][r].contains(0) for r in range(3))
for r in range(3):field[0][r]=arb(0)
report('field_polynomial')

def substitute(p,j):
    out=[arb(0)]*(2*(len(p)-1)+1)
    for n,c in enumerate(p):
        for k in range(n+1):out[2*k]+=c*math.comb(n,k)*j**(n-k)
    return out
def value(p,x):
    ans=arb(0)
    for c in reversed(p):ans=ans*x+c
    return ans
def cos_tail(z,k):
    ratio=z*z/((2*k+3)*(2*k+4));assert ratio<1
    return z**(2*k+2)/math.factorial(2*k+2)/(1-ratio)
source_top=tau(C,5)
def field_error(E,j):
    zp=4*pi*(A*E).sqrt();zs=4*pi*(source_top*E).sqrt()
    tay=2*arb(2*K+2).zeta()*(4*cos_tail(zp,K)+tv*cos_tail(zs,K))
    return tay+value(arith_error[j],E)
def sqrt_poly(j,lo,hi,L=40):
    center=(lo*lo+hi*hi)/2;base=2*j+center
    ratio=(hi*hi-lo*lo)/(2*base);assert ratio<1
    out=[arb(0)]*(2*L+1);b=arb(1)
    for k in range(L+1):
        if k:b*= (arb('.5')-(k-1))/k
        for r in range(k+1):out[2*r]+=base.sqrt()*b/base**k*math.comb(k,r)*(-center)**(k-r)
    b*= (arb('.5')-L)/(L+1)
    return out,base.sqrt()*abs(b)*ratio**(L+1)/(1-ratio)

res2=arb(0);residual=[]
for b in block:
    if b['label']!='I':continue
    j,lo,hi=b['j'],b['lo'],b['hi'];p=substitute(field[j],j)
    if j==0:
        p=add(p,[arb(0),arb(0)]+b['p'])
        assert p[0].contains(0) and p[1].contains(0)
        p=p[2:];bound=certified_abs_bound([c for cell in bern_cells(p,lo,hi) for c in cell])
        err=field_error(D,j)/D;upper=bound+err
        norm_poly=(2*integral(mul(p,p),2,lo,hi)).sqrt()
        norm_total=norm_poly+err*(2*hi**3/3).sqrt()
    else:
        sq,err=sqrt_poly(j,lo,hi);p=add(p,mul(sq,b['p']))
        pbound=certified_abs_bound([c for cell in bern_cells(b['p'],lo,hi) for c in cell])
        bound=certified_abs_bound([c for cell in bern_cells(p,lo,hi) for c in cell])
        error=err*pbound+field_error(tau(D,j),j);upper=bound+error
        norm_poly=(4/(arb(2*j).sqrt())*integral(mul(p,p),0,lo,hi)).sqrt()
        norm_total=norm_poly+error*(2*(2*D/j).log()).sqrt()
    res2+=norm_total**2
    residual.append(dict(j=j,polynomial_bound=bound.str(25),full_bound=upper.str(25),polynomial_l2_upper=norm_poly.str(25),full_l2_upper=norm_total.str(25)))
    report('residual_row',row=residual[-1])
res=res2.sqrt();report('residual',norm_upper=res.str(25))

annulus=[];lower_all=None;passed=True
for b in block:
    if b['label']!='X':continue
    j,lo,hi=b['j'],b['lo'],b['hi'];E=j+hi*hi
    p=substitute([x-theta*y for x,y in zip(field[j],leading[j])],j)
    if j==0:p=add(p,[arb(0),arb(0)]+b['p']);sqrt_err=arb(0)
    else:
        sq,err=sqrt_poly(j,lo,hi);p=add(p,mul(sq,b['p']))
        pbound=certified_abs_bound([c for cell in bern_cells(b['p'],lo,hi) for c in cell]);sqrt_err=err*pbound
    error=field_error(E,j)+theta*8*cos_tail(4*pi*(A*E).sqrt(),K)+sqrt_err
    for depth in [6,7,8]:
        coeff=[c for cell in bern_cells(p,lo,hi,depth=depth) for c in cell]
        minimum=min(float(c.lower()) for c in coeff)
        raw_lower=arb(str(minimum*(.999999 if minimum>=0 else 1.000001)-1e-50))
        assert all(c>raw_lower for c in coeff)
        lower=raw_lower-error
        if lower>0:break
    passed=passed and bool(lower>0)
    if lower_all is None or float(lower.lower())<float(lower_all.lower()):lower_all=lower
    annulus.append(dict(j=j,bernstein_depth=depth,polynomial_lower=raw_lower.str(25),full_error=error.str(25),margin_lower=lower.str(25)))
    report('annulus_row',row=annulus[-1])
record=dict(status='PROFILE_PASS' if passed else 'PROFILE_FAIL',scope='Continuous annulus floor and interior residual only; no exact interior correction.',a=8,D='6/5',C='72/25',bits=ctx.prec,degree=K,cutoff=M,annulus_degree=args.annulus_degree,source_tv_upper=tv.str(25),source_first_moment_upper=m1.str(25),source_third_moment_upper=s3.str(25),log_tv_over_a_upper=(tv.log()/8).str(25),residual_norm_upper=res.str(25),residual_row=residual,annulus=annulus,annulus_margin_lower=lower_all.str(25),seed_sha256=hashlib.sha256(args.seed.read_bytes()).hexdigest(),arithmetic_cache_sha256=hashlib.sha256(args.arithmetic_cache.read_bytes()).hexdigest(),elapsed=time.monotonic()-start)
args.output.write_text(json.dumps(record,indent=2)+'\n');report('done',result=record)
