"""Bounded feasible-gain simplex discovery. Exact analytic proof is separate."""
from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
import csv,json,sys,time
sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import qr
from flint import arb,arb_mat

OUT=Path(__file__).resolve().parent
OLD=OUT.parent/'continuum-capacity'
sys.path.insert(0,str(OLD))
import search as base
s=base.s


def mid_matrix(a):
 return arb_mat([[a[i,j].mid() for j in range(a.ncols())] for i in range(a.nrows())])


def float_matrix(a):
 return np.array([[float(a[i,j]) for j in range(a.ncols())] for i in range(a.nrows())])


def run(iterations=300,seconds=180,precision=768):
 start=time.monotonic();prefix,previous,_,_=s.state(3)
 cert=json.loads((OLD/'partial-certificate.json').read_text())
 for f,h in cert['hash'].items():assert s.digest(OLD/f)==h
 with (OLD/'precise-active.csv').open() as stream:rows=list(csv.DictReader(stream))
 oldpairs=[(Fraction(r['energy']),int(r['abs_spin'])) for r in rows]
 guesses=[Fraction(r['scaled_weight_guess']) for r in rows]
 special=(Fraction(32387181728157,1099511627776),0)
 pairs=oldpairs+sorted((base.mesh()|{special})-set(oldpairs))
 energy,spin=map(list,zip(*pairs));n=len(previous);nold=len(oldpairs)
 samples=[tuple(p) for p in json.loads((base.SEQ/'stage04-sample.json').read_text())]
 assert samples[:-1]==previous and samples[-1]==('5/64','1')
 aa,b,refs=s.build(samples,energy,spin,prefix,precision)
 baseline_basis=cert['basis_indices'];fixed=[j for j in range(nold) if j not in baseline_basis]
 bm=arb_mat([[aa[i][j] for j in baseline_basis] for i in range(n)])
 bu=bm.solve(arb_mat([[b[i]-sum(aa[i][j]*s.q(guesses[j]) for j in fixed)] for i in range(n)]),algorithm='precond')
 old_u=[s.q(v) for v in guesses]
 for i,j in enumerate(baseline_basis):old_u[j]=bu[i,0]
 assert all(v>0 for v in old_u)
 relative=arb_mat([[aa[i][j]*old_u[j] for j in range(nold)] for i in range(n+1)])
 ff=float_matrix(relative);equil=np.maximum(abs(ff[:n]).max(axis=1),1e-100)
 _,_,pv=qr(ff[:n]/equil[:,None],pivoting=True,mode='economic')
 dep=list(map(int,pv[:n]));free=[j for j in range(nold) if j not in dep];nf=len(free)
 Q=arb_mat([[relative[i,j] for j in dep] for i in range(n)])
 cols=free+list(range(nold,len(pairs)));m=len(cols)
 influence=Q.solve(arb_mat([[relative[i,j] if j<nold else aa[i][j] for j in cols] for i in range(n)]),algorithm='precond')
 scales=[arb(1) if j<nold else 1/max(arb(1),s.maximum(influence[i,k].abs_upper() for i in range(n))) for k,j in enumerate(cols)]
 projected=arb_mat([[relative[n,j] for j in dep]])*influence
 target=b[n]-sum(aa[n][j]*old_u[j] for j in range(nold));assert target>0
 g=[(((relative[n,j] if j<nold else aa[n][j])-projected[0,k])*scales[k]/target).mid() for k,j in enumerate(cols)]
 A=arb_mat([[arb(int(i==j)) for j in range(n)]+[(influence[i,j]*scales[j]).mid() for j in range(m)]+[-influence[i,j].mid() for j in range(nf)] for i in range(n)])
 cost=arb_mat([[arb(0)]*n+g+[-g[j] for j in range(nf)]])
 del aa,influence,projected,ff
 nv=A.ncols();basis=list(range(n));status=np.zeros(nv,dtype=int);status[:n]=-1
 upper={n+m+j:arb(1) for j in range(nf)}
 x=arb_mat([[1] for _ in range(n)]);T=A;Tf=float_matrix(T)
 history=[];stop='pivot budget';theta=arb(0);seen=set()
 print('PREPARED',dict(columns=len(pairs),variables=nv,remaining_deficit=s.rep(target),precision=precision,elapsed_seconds=time.monotonic()-start),flush=True)
 for step in range(iterations):
  if time.monotonic()-start>seconds:stop='time budget';break
  key=tuple(basis)+tuple(j for j in upper if status[j]==1)
  if key in seen:stop='basis cycle';break
  seen.add(key)
  if step%16==0:
   B=arb_mat([[A[i,j] for j in basis] for i in range(n)])
   rhs=arb_mat([[arb(1)-sum(A[i,j] for j in upper if status[j]==1)] for i in range(n)])
   x=mid_matrix(B.solve(rhs,algorithm='precond'))
   T=mid_matrix(B.solve(A,algorithm='precond'));Tf=float_matrix(T)
  assert all(x[i,0]>=0 for i in range(n)),('lost feasibility',step)
  cb=arb_mat([[cost[0,j] for j in basis]]);rc=cost-cb*T
  direction=np.where(status==1,-1.,1.)
  profits=np.array([float(rc[0,j])*direction[j] if status[j]!=-1 else 0. for j in range(nv)])
  limits=np.full(nv,np.inf)
  for i,j in enumerate(basis):
   d=Tf[i]*direction
   pos=d>0;limits[pos]=np.minimum(limits[pos],float(x[i,0])/d[pos])
   if j in upper:
    neg=d<0;limits[neg]=np.minimum(limits[neg],float(1-x[i,0])/(-d[neg]))
  for j in upper:
   if status[j]!=-1:limits[j]=min(limits[j],1.)
  estimates=np.where(profits>0,profits*np.maximum(limits,0),-np.inf)
  ranked=np.argsort(estimates)[-32:][::-1]
  choices=[]
  for enter in ranked:
   if status[enter]==-1:continue
   sign=1 if status[enter]==0 else -1;profit=(rc[0,int(enter)]*sign).mid()
   if not profit>0:continue
   ratios=[]
   for i,j in enumerate(basis):
    d=(T[i,int(enter)]*sign).mid()
    if d>0:ratios.append(((x[i,0]/d).mid(),i,0))
    elif d<0 and j in upper:ratios.append((((1-x[i,0])/(-d)).mid(),i,1))
   if enter in upper:ratios.append((arb(1),-1,1-status[enter]))
   if not ratios:raise RuntimeError('Apparent positive ray: anchor requires bounded objective.')
   amount,row,leaving_status=min(ratios,key=lambda r:r[0])
   choices.append((profit*amount,int(enter),amount,row,leaving_status,profit))
  if not choices:stop='no priced positive direction';break
  gain,enter,amount,row,leaving_status,profit=max(choices,key=lambda r:r[0].mid())
  sign=1 if status[enter]==0 else -1
  v=[T[i,enter].mid() for i in range(n)]
  x=x-arb_mat([[v[i]*sign*amount] for i in range(n)])
  if row==-1:status[enter]=1-status[enter]
  else:
   leave=basis[row];old_enter=arb(1) if status[enter]==1 else arb(0)
   pivot=v[row];oldrow=arb_mat([[T[row,j] for j in range(nv)]])
   u=arb_mat([[(v[i]-int(i==row))/pivot] for i in range(n)])
   T=T-u*oldrow
   uf=np.array([float(u[i,0]) for i in range(n)])
   rf=np.array([float(oldrow[0,j]) for j in range(nv)])
   Tf-=uf[:,None]*rf[None,:]
   basis[row]=enter;status[enter]=-1;status[leave]=leaving_status
   x[row,0]=old_enter+sign*amount
  theta=sum(cost[0,j]*x[i,0] for i,j in enumerate(basis))+sum(cost[0,j] for j in upper if status[j]==1)
  if step%5==0 or theta>s.q('101/100'):
   record=dict(pivot=step+1,remaining_deficit_fraction=float(theta),edge_gain=float(gain),reduced_cost=float(profit),feasible_step=float(amount),elapsed_seconds=time.monotonic()-start)
   history.append(record);print('PIVOT',record,flush=True)
  if theta>s.q('101/100'):stop='strict target overshoot';break
 B=arb_mat([[A[i,j] for j in basis] for i in range(n)])
 rhs=arb_mat([[arb(1)-sum(A[i,j] for j in upper if status[j]==1)] for i in range(n)])
 x=B.solve(rhs,algorithm='precond');assert all(x[i,0]>-s.q('1e-60') for i in range(n))
 z=[arb(0) for _ in range(nv)]
 for j in upper:
  if status[j]==1:z[j]=arb(1)
 for i,j in enumerate(basis):z[j]=x[i,0]
 theta=sum(cost[0,j]*z[j] for j in range(nv))
 fraction=1/theta if theta>1 else s.q('99/100')
 guess=[arb(0) for _ in pairs]
 for i,j in enumerate(dep):guess[j]=old_u[j]*(1+fraction*(z[i]-1))
 for k,j in enumerate(cols):
  change=z[n+k]-(z[n+m+k] if k<nf else 0)
  guess[j]=old_u[j]*(1+fraction*change) if j<nold else scales[k]*fraction*change
 active=[j for j,u in enumerate(guess) if u>0]
 with (OUT/'active.csv').open('w',newline='') as stream:
  writer=csv.writer(stream);writer.writerow(['energy','abs_spin','scaled_weight_guess'])
  writer.writerows((str(energy[j]),spin[j],guess[j].mid().str(110,radius=False,more=True)) for j in active)
 report=dict(stop=stop,precision_bits=precision,capacity_from_6007_baseline=s.rep(theta),mixing_fraction=s.rep(fraction),active_columns=len(active),pivot_history=history,elapsed_seconds=time.monotonic()-start,
  scope='Discovery only. Midpoint tableau and heuristic pricing do not certify LP optimality or exact feasibility.',
  hash={'gain.py':s.digest(OUT/'gain.py'),'active.csv':s.digest(OUT/'active.csv'),'../continuum-capacity/partial-certificate.json':s.digest(OLD/'partial-certificate.json')})
 (OUT/'discovery.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:v for k,v in report.items() if k!='pivot_history'},indent=2),flush=True)


if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--iterations',type=int,default=300)
 parser.add_argument('--seconds',type=float,default=180);parser.add_argument('--precision',type=int,default=768)
 args=parser.parse_args();run(args.iterations,args.seconds,args.precision)
