"""Interval finite-rank coercivity for the parity-even, moment-neutral a=4 map."""
import time,json,math,argparse
from pathlib import Path
from flint import arb,arb_mat,ctx
ap=argparse.ArgumentParser();ap.add_argument('--degree',type=int,default=40);ap.add_argument('--cutoff',type=int,default=1200);ap.add_argument('--bits',type=int,default=4096);ap.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));ap.add_argument('--export-kernel',type=Path);args=ap.parse_args()
ctx.prec=args.bits;K=args.degree;M=args.cutoff;D=arb('0.6');C=arb('1.44');pi=arb.pi();start=time.monotonic()
def report(stage,**kw):print(json.dumps(dict(stage=stage,**dict(elapsed=time.monotonic()-start,**kw))),flush=True)
def show(x):return x.str(25)
# Full parity measure: eta_j dE/sqrt(E^2-j^2), eta=(1,2,2).
# Scalar weight w=E^-1/2; scalar basis E^(i/2), i=1,...,2K+1.
basisC=[(0,i) for i in range(1,2*K+2)]+[(j,2*i) for j in [1,2] for i in range(K+1)]
basisI=[b for b in basisC if b[0]<2];NC=len(basisC);NI=len(basisI);indexC={b:i for i,b in enumerate(basisC)};indexI={b:i for i,b in enumerate(basisI)}
poly=[(j,n) for j in [0,1,2] for n in range(K+1)];NP=len(poly);indexP={b:i for i,b in enumerate(poly)}

def moments(j,band,maxn):
 if j==0:return {n: band**(arb(n-1)/2)/(arb(n-1)/2) for n in range(2,maxn+1)}
 top=band+arb(j*j)/(4*band);u=(2*band/j).log();s=(top*top-j*j).sqrt();out={0:2*u,1:2*s}
 for n in range(2,maxn+1):out[n]=2*top**(n-1)*s/n+arb((n-1)*j*j)/n*out[n-2]
 return out
mC={j:moments(j,C,4*K+2) for j in [0,1,2]};mI={j:moments(j,D,4*K+2) for j in [0,1]}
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
  if j==1:U[indexI[(j,2*n)],z]=1;VI[indexI[(j,2*n)],z]=1
  VC[indexC[(j,2*n)],z]=1
constraints=[(j,n) for j in [0,1,2] for n in [0,1,2]]+[(0,'half')]
L=arb_mat(NC,len(constraints));LI=arb_mat(NI,len(constraints))
for z,(j,n) in enumerate(constraints):
 power=2 if n=='half' else 2*n+(1 if j==0 else 0)
 L[indexC[(j,power)],z]=1
 if j<2:LI[indexI[(j,power)],z]=1
Gcon=L.transpose()*GC*L
report('gram',domain_dimension=NC,interior_dimension=NI)
# Exact arithmetic Ramanujan coefficients and interval Kloosterman sums.
mu=[1]*(M+1);phi=list(range(M+1));isprime=[True]*(M+1);mu[0]=0
for p in range(2,M+1):
 if isprime[p]:
  for z in range(p,M+1,p):phi[z]-=phi[z]//p;mu[z]*=-1
  for z in range(p*p,M+1,p*p):mu[z]=0
  for z in range(2*p,M+1,p):isprime[z]=False
Z={(j,J,sign):[arb(0) for _ in range(K+1)] for j,J in [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)] for sign in [1,-1]}
for m in range(1,M+1):
 sums={(0,0,1):arb(phi[m]),(0,0,-1):arb(phi[m])}
 for J in [1,2]:
  r=sum(d*mu[m//d] for d in range(1,J+1) if J%d==0 and m%d==0)
  sums[0,J,1]=sums[0,J,-1]=arb(r)
 if m==1:
  for jj,JJ in [(1,1),(1,2),(2,2)]:sums[jj,JJ,1]=sums[jj,JJ,-1]=arb(1)
 else:
  counts={(jj,JJ,sg):{} for jj,JJ in [(1,1),(1,2),(2,2)] for sg in [1,-1]}
  for r in range(1,m):
   if math.gcd(r,m)!=1:continue
   inv=pow(r,-1,m)
   for jj,JJ in [(1,1),(1,2),(2,2)]:
    for sg in [1,-1]:
     t=(jj*r+sg*JJ*inv)%m;t=min(t,m-t);cnt=counts[jj,JJ,sg];cnt[t]=cnt.get(t,0)+1
  cos={t:(2*pi*t/m).cos() for t in set().union(*(set(v) for v in counts.values()))}
  for jj,JJ in [(1,1),(1,2),(2,2)]:
   for sg in [1,-1]:sums[jj,JJ,sg]=sum((num*cos[t] for t,num in counts[jj,JJ,sg].items()),arb(0))
 for key,total in sums.items():
  power=arb(1)/m**7;step=arb(1)/(m*m)
  for n in range(3,K+1):Z[key][n]+=total*power;power*=step
 if m%200==0:report('arithmetic',m=m)
report('arithmetic_done')

def polynomial(j,p,q):
 a=[math.comb(p,r)*j**(p-r) for r in range(p+1)]
 b=[math.comb(q,r)*(-j)**(q-r) for r in range(q+1)]
 out=[0]*(p+q+1)
 for r,aa in enumerate(a):
  for s,bb in enumerate(b):out[r+s]+=aa*bb
 return out
Mat=arb_mat(NP,NP)
for j,J in [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]:
 for n in range(3,K+1):
  Q=[[0]*(n+1) for _ in range(n+1)]
  for p in range(n+1):
   left=polynomial(j,p,n-p);right=polynomial(J,p,n-p);bino=math.comb(2*n,2*p)
   for r,aa in enumerate(left):
    if not aa:continue
    for s,bb in enumerate(right):
     if bb:Q[r][s]+=bino*aa*bb
  pref=2*(-1)**n*(2*pi)**(2*n)/math.factorial(2*n)
  for r in range(n+1):
   for s in range(n+1):
    if not Q[r][s]:continue
    arith=Z[j,J,1][n] if J==0 else (Z[j,J,1][n]+(-1)**(n-s)*Z[j,J,-1][n])/2
    value=pref*Q[r][s]*arith
    row=indexP[j,r];col=indexP[J,s];Mat[row,col]+=value
    if j!=J:Mat[col,row]+=value
 report('coefficient_block',j=j,J=J)
if args.export_kernel:
 args.export_kernel.write_text(json.dumps(dict(degree=K,cutoff=M,bits=args.bits,parity_measure=[1,2,2],poly=poly,matrix=[[Mat[i,j].str(math.ceil(args.bits*math.log10(2))+10) for j in range(NP)] for i in range(NP)]))+'\n')
 report('kernel_export',path=str(args.export_kernel))
T=GI*U*Mat
cross=T*VI.transpose()*GI
Zmat=GI*LI+T*VC.transpose()*GC*L
F=GI+cross+cross.transpose()+T*(VC.transpose()*GC*VC)*T.transpose()-Zmat*Gcon.solve(Zmat.transpose())
mu_lower=arb('0.000000008')
form=F-mu_lower*GI
lower=[[arb(0) for _ in range(NI)] for _ in range(NI)];pivots=[]
for i in range(NI):
 pivot=form[i,i]-sum((lower[i][k]**2*pivots[k] for k in range(i)),arb(0))
 if not pivot>0:
  report('FAIL',pivot_index=i,pivot=show(pivot));raise SystemExit(1)
 pivots.append(pivot);lower[i][i]=arb(1)
 for j in range(i+1,NI):lower[j][i]=(form[j,i]-sum((lower[j][k]*lower[i][k]*pivots[k] for k in range(i)),arb(0)))/pivot
report('finite_coercivity_PASS',mu=show(mu_lower),pivots=len(pivots))
# Certify the finite inverse response uniformly on every annulus row.
UC=arb_mat(NC,NP)
for z,(j,n) in enumerate(poly):
 if j==0:
  if n>=1:UC[indexC[(0,2*n)],z]=1
 else:UC[indexC[(j,2*n)],z]=1
Qmap=VC*Mat*U.transpose()*GI-L*Gcon.solve(Zmat.transpose())
Nmap=Qmap+UC*Mat*(VI.transpose()*GI+VC.transpose()*GC*Qmap)
Y=F.solve(Nmap.transpose());gainform=Y.transpose()*GI*Y
finite_gain=arb(50000);gain_scan=[]
for j in [0,1,2]:
 ix=[i for i,(jj,p) in enumerate(basisC) if jj==j]
 degs=[basisC[i][1] if j==0 else basisC[i][1]//2 for i in ix]
 degree=2*max(degs);coef=[arb(0) for _ in range(degree+1)]
 for ii,i in enumerate(ix):
  for kk,k in enumerate(ix):coef[degs[ii]+degs[kk]]+=gainform[i,k]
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
 for j in [1,2]:
  if j<2*band:val+=moments(j,band,2*order)[2*order]
 return val.sqrt()
z=8*pi*(D*C).sqrt();t=tail(z,K)
# |Taylor remainder| <= 2*zeta(2K+2)*t * (EE'/(4DC))^3,
# because every omitted homogeneous term has degree >=3 in each energy and
# |j|<=E, |J|<=E'. The factor4 is from E<=2D, E'<=2C.
taylor=2*arb(2*K+2).zeta()*t*power_norm(D,3)*power_norm(C,3,True)/(4*D*C)**3
# After subtracting input degrees0,1,2, Taylor derivative bound yields
# |m-tail kernel| <= (8*pi)^6/(6!*5*M^5) cosh(z/(M+1)) E^3 E'^3.
arithmetic=(8*pi)**6/(math.factorial(6)*5*M**5)*(z/(M+1)).cosh()*power_norm(D,3)*power_norm(C,3,True)
delta=taylor+arithmetic;alpha=mu_lower.sqrt()-delta
maxenergy=C+1/C
zall=4*pi*maxenergy
taupoint=(2*arb(2*K+2).zeta()*tail(zall,K)/maxenergy**3+(8*pi)**6/(math.factorial(6)*5*M**5)*(zall/(M+1)).cosh()*maxenergy**3)*power_norm(C,3,True)
full_gain=(finite_gain+taupoint/mu_lower.sqrt())/(1-delta/mu_lower.sqrt())
record=dict(annulus_gain_upper=show(full_gain),finite_annulus_gain=show(finite_gain),finite_gain_scan=gain_scan,annulus_kernel_tail=show(taupoint),status='PASS' if alpha>0 else 'FINITE_ONLY',degree=K,cutoff=M,bits=args.bits,mu=show(mu_lower),taylor_error=show(taylor),arithmetic_error=show(arithmetic),singular_lower=show(alpha),inverse_upper=show(1/alpha),elapsed=time.monotonic()-start)
args.output.write_text(json.dumps(record,indent=2)+'\n');report('done',result=record)
