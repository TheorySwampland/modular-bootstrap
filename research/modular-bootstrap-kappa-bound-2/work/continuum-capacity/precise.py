"""Budgeted high-precision primal simplex discovery, with a known feasible basis.

All simplex arithmetic is discovery arithmetic. An independent analytic
reconstruction must prove any positive sampled-spectrum claim.
"""
from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
import csv,json,sys,time
sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import qr
from flint import arb,arb_mat,ctx
import search as base
s=base.s;OUT=base.OUT


def column(A,j):return arb_mat([[A[i,j]] for i in range(A.nrows())])


def run(iterations=300,seconds=180,resume=False,pricing='dantzig'):
 start=time.monotonic();prefix,previous,_,_=s.state(3)
 oldcert=json.loads((base.RES/'capacity-generation3-certificate.json').read_text())
 for f,h in oldcert['hash'].items():assert s.digest(base.RES/f)==h
 oe,oj,ow=s.read_tail(base.RES/'capacity-generation3-tail.csv')
 samples=[tuple(x) for x in json.loads((base.SEQ/'stage04-sample.json').read_text())]
 oldpairs=list(zip(oe,oj));added=sorted(base.mesh()-set(oldpairs));pairs=oldpairs+added
 energy=[p[0] for p in pairs];spin=[p[1] for p in pairs];n=len(previous);nold=len(oe)
 aa,b,refs=s.build(samples,energy,spin,prefix,1024)
 old_u=[w/r.exp() for w,r in zip(ow,refs)]
 relative=arb_mat([[aa[i][j]*old_u[j] for j in range(nold)] for i in range(n+1)])
 oldfloat=np.array([[float(relative[i,j]) for j in range(nold)] for i in range(n)])
 equil=np.maximum(abs(oldfloat).max(axis=1),1e-100)
 _,_,pv=qr(oldfloat/equil[:,None],pivoting=True,mode='economic');dep=list(map(int,pv[:n]));free=[j for j in range(nold) if j not in dep];nf=len(free)
 Q=arb_mat([[relative[i,j] for j in dep] for i in range(n)])
 cols=free+list(range(nold,len(pairs)));m=len(cols)
 influence=Q.solve(arb_mat([[relative[i,j] if j<nold else aa[i][j] for j in cols] for i in range(n)]),algorithm='precond')
 scales=[arb(1) if j<nold else 1/max(arb(1),s.maximum(influence[i,k].abs_upper() for i in range(n))) for k,j in enumerate(cols)]
 D=arb_mat([[influence[i,k]*scales[k] for k in range(m)] for i in range(n)])
 projected=arb_mat([[relative[n,j] for j in dep]])*influence
 target=b[n]-sum(aa[n][j]*old_u[j] for j in range(nold))
 g=[(((relative[n,j] if j<nold else aa[n][j])-projected[0,k])*scales[k]/target).mid() for k,j in enumerate(cols)]
 A=arb_mat([[arb(int(i==j)) for j in range(n)]+[D[i,j].mid() for j in range(m)]+[-D[i,j].mid() for j in range(nf)] for i in range(n)])
 cost=arb_mat([[arb(0)]*n+g+[-g[j] for j in range(nf)]])
 del aa,influence,D,projected
 nv=A.ncols();basis=list(range(n));status=np.zeros(nv,dtype=int);status[:n]=-1
 upper={n+m+j:arb(1) for j in range(nf)}
 inv=arb_mat([[int(i==j) for j in range(n)] for i in range(n)]);rhs=arb_mat([[1] for _ in range(n)]);x=rhs
 if resume:
  if (OUT/'checkpoint.json').exists():
   checkpoint=json.loads((OUT/'checkpoint.json').read_text());basis=checkpoint['basis'];status=np.array(checkpoint['status'],dtype=int)
  else:
   previous_result=json.loads((OUT/'precise.json').read_text())
   assert arb(previous_result['capacity_from_partial_baseline'])<1
   fraction=s.q('99/100')
   with (OUT/'precise-active.csv').open() as stream:oldrows=list(csv.DictReader(stream))
   oldguess={(Fraction(r['energy']),int(r['abs_spin'])):s.q(r['scaled_weight_guess']) for r in oldrows}
   reconstructed=[arb(0) for _ in range(nv)]
   for i,j in enumerate(dep):reconstructed[i]=1+(oldguess[oldpairs[j]]/old_u[j]-1)/fraction
   for k,j in enumerate(cols):
    if j<nold:
     change=(oldguess[oldpairs[j]]/old_u[j]-1)/fraction
     if change>s.q('1e-60'):reconstructed[n+k]=change
     elif change<-s.q('1e-60'):reconstructed[n+m+k]=-change
    elif pairs[j] in oldguess:reconstructed[n+k]=oldguess[pairs[j]]/(fraction*scales[k])
   status=np.zeros(nv,dtype=int);basis=[]
   for j,value in enumerate(reconstructed):
    if j in upper and abs(value-upper[j])<s.q('1e-60'):status[j]=1
    elif value>s.q('1e-60'):basis.append(j);status[j]=-1
   assert len(basis)==n,len(basis)
  print('RESUMED BASIS',len(basis),flush=True)
 theta=arb(0);history=[];stop='pivot budget';tolerance=s.q('1e-70');devex=np.ones(nv)
 print('PREPARED',dict(columns=len(pairs),variables=nv,baseline_target=s.rep(target),max_response=max(abs(float(x)) for x in g),elapsed=time.monotonic()-start),flush=True)
 (OUT/'checkpoint.json').write_text(json.dumps(dict(basis=basis,status=status.tolist()))+'\n')
 for step in range(iterations):
  if time.monotonic()-start>seconds:stop='time budget';break
  if step%16==0:
   B=arb_mat([[A[i,j] for j in basis] for i in range(n)])
   inv=B.solve(arb_mat([[int(i==j) for j in range(n)] for i in range(n)]),algorithm='precond')
   rhs=arb_mat([[arb(1)-sum(A[i,j]*upper[j] for j in upper if status[j]==1)] for i in range(n)])
   x=inv*rhs
  cb=arb_mat([[cost[0,j] for j in basis]])
  dual=cb*inv;rc=cost-dual*A
  candidates=[]
  for j in range(nv):
   if status[j]!=-1:
    profit=rc[0,j] if status[j]==0 else -rc[0,j]
    if profit>tolerance:candidates.append((float(profit)/(np.sqrt(devex[j]) if pricing=='devex' else 1),j))
  if not candidates:stop='no improving reduced cost';break
  # Pricing weights are a heuristic only; ratio decisions use high precision.
  _,enter=max(candidates);direction=1 if status[enter]==0 else -1
  v=inv*column(A,enter);d=[v[i,0]*direction for i in range(n)]
  ratios=[]
  for i,j in enumerate(basis):
   xi=x[i,0].mid()
   if xi < -s.q('1e-50'):stop='lost primal feasibility';break
   if d[i]>tolerance:ratios.append((max(arb(0),xi/d[i]).mid(),i,0))
   elif d[i]<-tolerance and j in upper:ratios.append((max(arb(0),(upper[j]-xi)/(-d[i])).mid(),i,1))
  if stop=='lost primal feasibility':break
  if enter in upper:ratios.append((upper[enter],-1,1-status[enter]))
  if not ratios:stop='unbounded direction in discovery';break
  amount,row,leaving_status=min(ratios,key=lambda r:r[0])
  x=x-arb_mat([[d[i]*amount] for i in range(n)])
  if row==-1:status[enter]=1-status[enter]
  else:
   leave=basis[row];old_enter=upper[enter] if status[enter]==1 else arb(0)
   pivot=v[row,0];oldrow=arb_mat([[inv[row,k] for k in range(n)]])
   if pricing=='devex':
    transformed=oldrow*A
    edge=np.array([float(transformed[0,j]/pivot) for j in range(nv)])
    devex=np.maximum(devex,devex[enter]*edge**2)
    assert np.isfinite(devex).all()
   u=arb_mat([[(v[i,0]-int(i==row))/pivot] for i in range(n)])
   inv=inv-u*oldrow
   basis[row]=enter;status[enter]=-1;status[leave]=leaving_status;x[row,0]=old_enter+direction*amount
  if step%10==0 or step==iterations-1:
   theta=sum(cost[0,j]*x[i,0] for i,j in enumerate(basis))+sum(cost[0,j]*upper[j] for j in upper if status[j]==1)
   record=dict(pivot=step+1,capacity=float(theta),min_basic=float(min(x[i,0].mid() for i in range(n))),elapsed_seconds=time.monotonic()-start)
   history.append(record);print('PIVOT',record,flush=True)
   if theta>s.q('101/100'):stop='strict target overshoot';break
 # Reconstruct the chosen binary discovery system at the final basis.
 B=arb_mat([[A[i,j] for j in basis] for i in range(n)])
 rhs=arb_mat([[arb(1)-sum(A[i,j]*upper[j] for j in upper if status[j]==1)] for i in range(n)])
 x=B.solve(rhs,algorithm='precond');z=[arb(0) for _ in range(nv)]
 for j in upper:
  if status[j]==1:z[j]=upper[j]
 for i,j in enumerate(basis):z[j]=x[i,0]
 theta=sum(cost[0,j]*z[j] for j in range(nv));fraction=(1/theta if theta>1 else s.q('99/100'))
 final_inverse=B.solve(arb_mat([[int(i==j) for j in range(n)] for i in range(n)]),algorithm='precond')
 final_dual=arb_mat([[cost[0,j] for j in basis]])*final_inverse
 original_dual=Q.transpose().solve(arb_mat([[relative[n,dep[i]]/target+final_dual[0,i]] for i in range(n)]),algorithm='precond')
 ell=[-original_dual[i,0] for i in range(n)]+[1/target]
 with (OUT/'functional.csv').open('w',newline='') as stream:
  writer=csv.writer(stream);writer.writerow(['sample_index','exact_normalized_row_coefficient']);writer.writerows((i,v.mid().str(100,radius=False,more=True)) for i,v in enumerate(ell))
 guess=[arb(0) for _ in pairs]
 for i,j in enumerate(dep):guess[j]=old_u[j]*(1+fraction*(z[i]-1))
 for k,j in enumerate(cols):
  change=z[n+k]-(z[n+m+k] if k<nf else 0)
  guess[j]=old_u[j]*(1+fraction*change) if j<nold else scales[k]*fraction*change
 active=[j for j,u in enumerate(guess) if u>0]
 with (OUT/'precise-active.csv').open('w',newline='') as stream:
  writer=csv.writer(stream);writer.writerow(['energy','abs_spin','scaled_weight_guess']);writer.writerows((str(energy[j]),spin[j],guess[j].mid().str(100,radius=False,more=True)) for j in active)
 report=dict(stop=stop,pricing=pricing,capacity_from_partial_baseline=s.rep(theta),mixing_fraction=s.rep(fraction),active_columns=len(active),pivot_history=history,elapsed_seconds=time.monotonic()-start,
  scope='High-precision discovery only; midpoint matrix and pivots are not a rigorous LP optimum. A separate analytic reconstruction must certify feasibility.',
  hash={'precise.py':s.digest(OUT/'precise.py'),'precise-active.csv':s.digest(OUT/'precise-active.csv'),'../prefix-rescue/capacity-generation3-certificate.json':s.digest(base.RES/'capacity-generation3-certificate.json')})
 (OUT/'precise.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='pivot_history'},indent=2),flush=True)
 (OUT/'checkpoint.json').write_text(json.dumps(dict(basis=basis,status=status.tolist()))+'\n')


if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--iterations',type=int,default=300);parser.add_argument('--seconds',type=int,default=180)
 parser.add_argument('--resume',action='store_true')
 parser.add_argument('--pricing',choices=['dantzig','devex'],default='dantzig')
 args=parser.parse_args();run(args.iterations,args.seconds,args.resume,args.pricing)
