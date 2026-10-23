"""Interval finite-rank coercivity for the parity-even, moment-neutral a=8 map."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
os.environ["VECLIB_MAXIMUM_THREADS"]="1"
import time,json,math,argparse,hashlib
from pathlib import Path
from flint import arb,arb_mat,ctx
ap=argparse.ArgumentParser();ap.add_argument('--degree',type=int,default=88);ap.add_argument('--cutoff',type=int,default=1200);ap.add_argument('--bits',type=int,default=8896);ap.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));ap.add_argument('--export-kernel',type=Path);ap.add_argument('--arithmetic-cache',type=Path,default=Path('/tmp/neutral-a8-arithmetic.json'));ap.add_argument('--coercivity-only',action='store_true');args=ap.parse_args()
ctx.prec=args.bits;ctx.threads=1;K=args.degree;M=args.cutoff;D=arb('1.2');C=arb('2.88');pi=arb.pi();start=time.monotonic()
def report(stage,**kw):print(json.dumps(dict(stage=stage,**dict(elapsed=time.monotonic()-start,**kw))),flush=True)
def show(x):return x.str(25)
# Full parity measure: eta_j dE/sqrt(E^2-j^2), eta=(1,2,2,2,2,2).
# Scalar weight w=E^-1/2; scalar basis E^(i/2), i=1,...,2K+1.
basisC=[(0,i) for i in range(1,2*K+2)]+[(j,2*i) for j in range(1,6) for i in range(K+1)]
basisI=[b for b in basisC if b[0]<3];NC=len(basisC);NI=len(basisI);indexC={b:i for i,b in enumerate(basisC)};indexI={b:i for i,b in enumerate(basisI)}
poly=[(j,n) for j in range(6) for n in range(K+1)];NP=len(poly);indexP={b:i for i,b in enumerate(poly)}

def moments(j,band,maxn):
 if j==0:return {n: band**(arb(n-1)/2)/(arb(n-1)/2) for n in range(2,maxn+1)}
 top=band+arb(j*j)/(4*band);u=(2*band/j).log();s=(top*top-j*j).sqrt();out={0:2*u,1:2*s}
 for n in range(2,maxn+1):out[n]=2*top**(n-1)*s/n+arb((n-1)*j*j)/n*out[n-2]
 return out
mC={j:moments(j,C,4*K+2) for j in range(6)};mI={j:moments(j,D,4*K+2) for j in range(3)}
def gram(basis,ms):
 return arb_mat([[ms[j][p+q] if j==0 and j==k else ms[j][(p+q)//2] if j==k else 0 for k,q in basis] for j,p in basis])
GC=gram(basisC,mC);GI=gram(basisI,mI)
# The physical scalar constant does not occur after n>=3 truncation. Its zero
# embedding is harmless; the row moment projection kills all n<=2 terms.
U=arb_mat(NI,NP);VI=arb_mat(NI,NP);VC=arb_mat(NC,NP)
for z,(j,n) in enumerate(poly):
 if j==0:
  if n>=1:U[indexI[(0,2*n)],z]=1
  VI[indexI[(0,2*n+1)],z]=1;VC[indexC[(0,2*n+1)],z]=1
 else:
  if j<3:U[indexI[(j,2*n)],z]=1;VI[indexI[(j,2*n)],z]=1
  VC[indexC[(j,2*n)],z]=1
constraints=[(j,n) for j in range(6) for n in [0,1,2]]+[(0,'half')]
L=arb_mat(NC,len(constraints));LI=arb_mat(NI,len(constraints))
for z,(j,n) in enumerate(constraints):
 power=2 if n=='half' else 2*n+(1 if j==0 else 0)
 L[indexC[(j,power)],z]=1
 if j<3:LI[indexI[(j,power)],z]=1
Gcon=L.transpose()*GC*L
report('gram',domain_dimension=NC,interior_dimension=NI)
# Arithmetic intervals are shared with the seed-profile certificate. Freeze
# their exact binary midpoints; the explicit coefficient error below pays
# the discarded cache radii. This prevents interval-width propagation through
# the very ill-conditioned monomial basis from dominating the inverse test.
cache_text=args.arithmetic_cache.read_text()
cache_sha256=hashlib.sha256(cache_text.encode()).hexdigest()
cache=json.loads(cache_text)
assert cache['cutoff']==M and cache['degree']>=K
coefficient_radius=arb('1e-100')
Z={}
for j in range(6):
 for J in range(j,6):
  for sign in [1,-1]:
   if j==0:
    values=[arb(0)]*3
    for n in range(3,K+1):
     val=arb(2*n).zeta()/arb(2*n+1).zeta() if J==0 else sum((arb(d)**(-2*n) for d in range(1,J+1) if J%d==0),arb(0))/arb(2*n+1).zeta()
     assert val.rad()<coefficient_radius;values.append(val.mid())
   else:
    values=[]
    for raw in cache['Z'][f'{j},{J},{sign}'][:K+1]:
     val=arb(raw);assert val.rad()<coefficient_radius;values.append(val.mid())
   Z[j,J,sign]=values
report('arithmetic_cache_loaded')
Mat=arb_mat(NP,NP)
for j in range(6):
 for J in range(j,6):
  qprev={(0,0):1};qcur={(1,1):2,(0,0):2*j*J}
  qcur={key:value for key,value in qcur.items() if value}
  for n in range(2,K+1):
   qnext={}
   def add(key,value):
    if value:qnext[key]=qnext.get(key,0)+value
   for (r,ss),v in qcur.items():
    add((r+1,ss+1),4*v);add((r,ss),4*j*J*v)
   for (r,ss),v in qprev.items():
    add((r+2,ss),-4*J*J*v);add((r+1,ss+1),-8*j*J*v);add((r,ss+2),-4*j*j*v)
   qprev,qcur=qcur,{key:value for key,value in qnext.items() if value}
   if n<3:continue
   pref=2*(-1)**n*(2*pi)**(2*n)/math.factorial(2*n)
   for (r,ss),integer in qcur.items():
    arith=Z[j,J,1][n] if J==0 else (Z[j,J,1][n]+(-1)**(n-ss)*Z[j,J,-1][n])/2
    value=pref*integer*arith;row=indexP[j,r];col=indexP[J,ss]
    Mat[row,col]+=value
    if j!=J:Mat[col,row]+=value
  report('coefficient_block',j=j,J=J)
if args.export_kernel:
 args.export_kernel.write_text(json.dumps(dict(degree=K,cutoff=M,bits=args.bits,parity_measure=[1,2,2,2,2,2],poly=poly,matrix=[[Mat[i,j].str(math.ceil(args.bits*math.log10(2))+10) for j in range(NP)] for i in range(NP)]))+'\n')
 report('kernel_export',path=str(args.export_kernel))
T=GI*U*Mat
cross=T*VI.transpose()*GI
Zmat=GI*LI+T*VC.transpose()*GC*L
F=GI+cross+cross.transpose()+T*(VC.transpose()*GC*VC)*T.transpose()-Zmat*Gcon.solve(Zmat.transpose())
mu_lower=arb('3e-15')
form=F-mu_lower*GI
lower=[[arb(0) for _ in range(NI)] for _ in range(NI)];pivots=[]
for i in range(NI):
 pivot=form[i,i]-sum((lower[i][k]**2*pivots[k] for k in range(i)),arb(0))
 if not pivot>0:
  report('FAIL',pivot_index=i,pivot=show(pivot));raise SystemExit(1)
 pivots.append(pivot);lower[i][i]=arb(1)
 for j in range(i+1,NI):lower[j][i]=(form[j,i]-sum((lower[j][k]*lower[i][k]*pivots[k] for k in range(i)),arb(0)))/pivot
report('finite_coercivity_PASS',mu=show(mu_lower),pivots=len(pivots))
if args.coercivity_only:raise SystemExit(0)
# Certify the finite inverse response uniformly on every annulus row.
UC=arb_mat(NC,NP)
for z,(j,n) in enumerate(poly):
 if j==0:
  if n>=1:UC[indexC[(0,2*n)],z]=1
 else:UC[indexC[(j,2*n)],z]=1
Qmap=VC*Mat*U.transpose()*GI-L*Gcon.solve(Zmat.transpose())
Nmap=Qmap+UC*Mat*(VI.transpose()*GI+VC.transpose()*GC*Qmap)
report('gain_solve_start')
Y=F.solve(Nmap.transpose())
report('gain_solve_done')
finite_gain=arb('1e8');gain_scan=[]
for j in range(6):
 ix=[i for i,(jj,p) in enumerate(basisC) if jj==j]
 Yj=arb_mat([[Y[row,col] for col in ix] for row in range(NI)])
 gainform=Yj.transpose()*GI*Yj
 degs=[basisC[i][1] if j==0 else basisC[i][1]//2 for i in ix]
 degree=2*max(degs);coef=[arb(0) for _ in range(degree+1)]
 for ii,i in enumerate(ix):
  for kk,k in enumerate(ix):coef[degs[ii]+degs[kk]]+=gainform[ii,kk]
 left=D if j==0 else D+arb(j*j)/(4*D) if j<2*D else arb(j)
 right=C+arb(j*j)/(4*C)
 if j==0:left=left.sqrt();right=right.sqrt()
 upper=0.
 for cell in range(64):
  lo=left+(right-left)*cell/64;h=(right-left)/64
  powers=[h**k*sum((coef[d]*math.comb(d,k)*lo**(d-k) for d in range(k,degree+1)),arb(0)) for k in range(degree+1)]
  for ell in range(degree+1):
   b=sum((powers[k]*arb(math.comb(ell,k))/math.comb(degree,k) for k in range(ell+1)),arb(0))
   if not b<finite_gain**2:report('GAIN_FAIL',row=j,cell=cell,coefficient=ell,value=show(b));raise SystemExit(1)
   upper=max(upper,float(b.upper()))
 gain_scan.append(dict(j=j,bernstein_squared_upper_display=upper))
 report('annulus_gain_PASS',j=j,upper=upper)

# Conservative cos-series tail and denominator tail after row moments through 2.
def tail(z,k):return z**(2*k+2)/math.factorial(2*k+2)/(1-z*z/((2*k+3)*(2*k+4)))
def power_norm(band,order,inverse=False):
 # ∫ E^(2order) w^(±1) eta dω, w0=E^-1/2.
 val=band**(2*order+(arb('.5') if inverse else arb('-.5')))/(2*order+(arb('.5') if inverse else arb('-.5')))
 for j in range(1,6):
  if j<2*band:val+=moments(j,band,2*order)[2*order]
 return val.sqrt()
max_interior_energy=D+1/D
max_outer_energy=C+arb(25)/(4*C)
z=4*pi*(max_interior_energy*max_outer_energy).sqrt();t=tail(z,K)
# |Taylor remainder| <= 2*zeta(2K+2)*t * (EE'/(4DC))^3,
# because every omitted homogeneous term has degree >=3 in each energy and
# |j|<=E, |J|<=E'. The factor4 is from E<=2D, E'<=2C.
taylor=2*arb(2*K+2).zeta()*t*power_norm(D,3)*power_norm(C,3,True)/(max_interior_energy*max_outer_energy)**3
# After subtracting input degrees0,1,2, Taylor derivative bound yields
# |m-tail kernel| <= (8*pi)^6/(6!*5*M^5) cosh(z/(M+1)) E^3 E'^3.
arithmetic=2*(4*pi)**6/(math.factorial(6)*5*M**5)*(z/(M+1)).cosh()*power_norm(D,3)*power_norm(C,3,True)
coefficient_error=2*coefficient_radius*(4*pi)**6/math.factorial(6)*z.cosh()*power_norm(D,3)*power_norm(C,3,True)
delta=taylor+arithmetic+coefficient_error;alpha=mu_lower.sqrt()-delta
maxenergy=C+arb(25)/(4*C)
zall=4*pi*maxenergy
taupoint=(2*arb(2*K+2).zeta()*tail(zall,K)/maxenergy**3+2*(4*pi)**6/(math.factorial(6)*5*M**5)*(zall/(M+1)).cosh()*maxenergy**3)*power_norm(C,3,True)
taupoint+=2*coefficient_radius*(4*pi)**6/math.factorial(6)*zall.cosh()*maxenergy**3*power_norm(C,3,True)
full_gain=(finite_gain+taupoint/mu_lower.sqrt())/(1-delta/mu_lower.sqrt())
record=dict(arithmetic_cache_sha256=cache_sha256,a=8,D='1.2',C='2.88',coefficient_midpoint_error=show(coefficient_error),annulus_gain_upper=show(full_gain),finite_annulus_gain=show(finite_gain),finite_gain_scan=gain_scan,annulus_kernel_tail=show(taupoint),status='PASS' if alpha>0 else 'FINITE_ONLY',degree=K,cutoff=M,bits=args.bits,mu=show(mu_lower),taylor_error=show(taylor),arithmetic_error=show(arithmetic),singular_lower=show(alpha),inverse_upper=show(1/alpha),elapsed=time.monotonic()-start)
profile_path=Path(__file__).with_name('neutral-rich-annulus-profile.json')
if profile_path.exists():
 profile_text=profile_path.read_text();profile=json.loads(profile_text)
 assert profile['status']=='PROFILE_PASS' and profile['a']==8
 residual=arb(profile['residual_norm_upper'])
 correction_norm=residual/alpha
 correction_tv=power_norm(C,0,True)*correction_norm
 floor=arb(profile['annulus_margin_lower'])-full_gain*residual
 assert floor>0
 record['source_application']=dict(status='EXACT_INTERIOR_AND_ANNULUS_PASS',profile_file=profile_path.name,profile_sha256=hashlib.sha256(profile_text.encode()).hexdigest(),seed_sha256=profile['seed_sha256'],residual_norm_upper=show(residual),correction_norm_upper=show(correction_norm),correction_tv_upper=show(correction_tv),corrected_source_tv_upper=show(arb(profile['source_tv_upper'])+correction_tv),annulus_floor_excess_lower=show(floor),canonical_floor_fraction='0.05')
args.output.write_text(json.dumps(record,indent=2)+'\n');report('done',result=record)
