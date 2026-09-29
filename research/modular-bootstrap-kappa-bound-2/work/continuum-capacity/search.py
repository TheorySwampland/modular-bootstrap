"""Bounded capacity discovery; exact proof is separate from floating LP."""
from argparse import ArgumentParser
import csv,json,sys,time
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import csc_matrix
from flint import arb,arb_mat

OUT=Path(__file__).resolve().parent
SEQ=OUT.parent/'prefix-sequence'
RES=OUT.parent/'prefix-rescue'
sys.path.insert(0,str(SEQ))
import sequence as s


def mesh():
 energies=sorted({Fraction(28)+Fraction(k,64) for k in range(1,9)}|{Fraction(k,8) for k in range(225,512,2)}|{Fraction(k,4) for k in range(113,161)}|{Fraction(k) for k in range(65,129)})
 return {(e,j) for e in energies for j in range(min(int(e),70)+1)}


def primal_lp(D,g,limit,scale):
 import highspy as hs
 n,m=D.shape;free=126
 matrix=csc_matrix(np.c_[np.eye(n),D,-D[:,:free]]*scale)
 cost=np.r_[np.zeros(n),-g/abs(g).max(),g[:free]/abs(g).max()]
 lp=hs.HighsLp();lp.num_col_=len(cost);lp.num_row_=n
 lp.col_cost_=cost;lp.col_lower_=np.zeros(len(cost));lp.col_upper_=np.r_[np.full(n,hs.kHighsInf),np.full(m,limit),np.ones(free)]
 lp.row_lower_=lp.row_upper_=np.ones(n)*scale
 lp.a_matrix_.format_=hs.MatrixFormat.kColwise;lp.a_matrix_.start_=matrix.indptr;lp.a_matrix_.index_=matrix.indices;lp.a_matrix_.value_=matrix.data
 h=hs.Highs()
 for key,val in [('solver','simplex'),('simplex_strategy',4),('presolve','off'),('small_matrix_value',1e-12),('primal_feasibility_tolerance',1e-9),('dual_feasibility_tolerance',1e-9),('time_limit',60.)]:h.setOptionValue(key,val)
 assert h.passModel(lp)!=hs.HighsStatus.kError
 basis=hs.HighsBasis();basis.col_status=[hs.HighsBasisStatus.kBasic]*n+[hs.HighsBasisStatus.kLower]*(m+free);basis.row_status=[hs.HighsBasisStatus.kLower]*n
 assert h.setBasis(basis)==hs.HighsStatus.kOk
 h.run();status=h.getModelStatus();solution=h.getSolution();z=np.array(solution.col_value)
 x=z[n:n+m].copy();x[:free]-=z[n+m:]
 return SimpleNamespace(success=status==hs.HighsModelStatus.kOptimal,status=int(status),message=h.modelStatusToString(status),x=x,dependent=z[:n],ineqlin=SimpleNamespace(marginals=np.array(solution.row_dual)),upper=SimpleNamespace(marginals=np.array(solution.col_dual)[n:n+m]))


def run(limit=1e10,primal=False,reuse=False):
 start=time.monotonic();prefix,previous,(oe,oj,ow),_=s.state(3)
 samples=[tuple(x) for x in json.loads((SEQ/'stage04-sample.json').read_text())]
 assert samples[:-1]==previous and samples[-1]==('5/64','1')
 oldpairs=list(zip(oe,oj));added=sorted(mesh()-set(oldpairs));pairs=oldpairs+added
 energy=[p[0] for p in pairs];spin=[p[1] for p in pairs]
 aa,b,refs=s.build(samples,oe,oj,prefix,1024);n=len(previous);nold=len(oe)
 cref=[r.exp() for r in refs];old_u=[w/c for w,c in zip(ow,cref)]
 relative=arb_mat([[aa[i][j]*old_u[j] for j in range(nold)] for i in range(n+1)])
 oldfloat=np.array([[float(relative[i,j]) for j in range(nold)] for i in range(n)])
 scales=np.maximum(abs(oldfloat).max(axis=1),1e-100)
 _,_,piv=qr(oldfloat/scales[:,None],pivoting=True,mode='economic');dep=list(map(int,piv[:n]));free=[j for j in range(nold) if j not in dep]
 Q=arb_mat([[relative[i,j] for j in dep] for i in range(n)])
 cols=free+list(range(nold,len(pairs)))
 target=b[n]-sum(aa[n][j]*old_u[j] for j in range(nold))
 if reuse:
  cache=np.load(OUT/'reduction.npz',allow_pickle=False);D=cache['D'];g=cache['g'];variable_scale=[arb(str(x)) for x in cache['variable_scale']]
  assert D.shape==(n,len(cols)) and list(cache['dependent'])==dep
 else:
  allaa,_,_=s.build(samples,energy,spin,prefix,1024)
  remaining=arb_mat([[relative[i,j] if j<nold else allaa[i][j] for j in cols] for i in range(n)])
  influence=Q.solve(remaining,algorithm='precond')
  variable_scale=[arb(1) if j<nold else 1/max(arb(1),s.maximum(influence[i,k].abs_upper() for i in range(n))) for k,j in enumerate(cols)]
  D=np.array([[float(influence[i,k]*variable_scale[k]) for k in range(len(cols))] for i in range(n)])
  projected=arb_mat([[relative[n,j] for j in dep]])*influence
  schur=[((relative[n,j] if j<nold else allaa[n][j])-projected[0,k])*variable_scale[k] for k,j in enumerate(cols)]
  g=np.array([float(x/target) for x in schur])
  np.savez_compressed(OUT/'reduction.npz',D=D,g=g,variable_scale=np.array([v.str(120) for v in variable_scale]),dependent=np.array(dep))
 objective_scale=float(abs(g).max());matrix_scale=1e8
 print('CAPACITY MATRIX',dict(pool=len(pairs),target=s.rep(target),response_max=objective_scale,elapsed=time.monotonic()-start),flush=True)
 options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10,'small_matrix_value':1e-12,'time_limit':60}
 bounds=[(-1,limit) for _ in free]+[(0,limit) for _ in added]
 fit=primal_lp(D,g,limit,matrix_scale) if primal else linprog(-g/objective_scale,A_ub=D*matrix_scale,b_ub=np.ones(n)*matrix_scale,bounds=bounds,method='highs-ds',options=options)
 report=dict(primal_basis=primal,pool_columns=len(pairs),variable_limit=limit,success=bool(fit.success),status=int(fit.status),message=fit.message,elapsed_seconds=time.monotonic()-start)
 if fit.success:
  theta=float(g@fit.x);report.update(floating_capacity=theta,full_inequality_violation=float(max(D@fit.x-1)),upper_bound_hits=[dict(point=[str(v) for v in pairs[cols[k]]],multiplier=float(fit.upper.marginals[k])) for k,x in enumerate(fit.x) if x>.9999*limit])
  # Preserve a strict fraction of the old support; above1, target exactly1.
  fraction=1/theta if theta>1 else .99
  candidate=fit.x*fraction;delta=(fit.dependent-1)*fraction if primal else -D@candidate;guess=[arb(0) for _ in pairs]
  for i,j in enumerate(dep):guess[j]=old_u[j]*s.q(str(1+delta[i]))
  for k,j in enumerate(cols):guess[j]=old_u[j]*(1+s.q(str(candidate[k]))) if j<nold else variable_scale[k]*s.q(str(candidate[k]))
  active=[j for j,u in enumerate(guess) if u>0]
  with (OUT/'active.csv').open('w',newline='') as stream:
   writer=csv.writer(stream);writer.writerow(['energy','abs_spin','scaled_weight_guess']);writer.writerows((str(energy[j]),spin[j],guess[j].mid().str(90,radius=False,more=True)) for j in active)
  report.update(candidate_fraction=fraction,candidate_positive_columns=len(active),minimum_old_relative_weight=float(min(1+delta.min(),1+candidate[:len(free)].min())))
  alpha=[s.q(str(-x*matrix_scale)) for x in fit.ineqlin.marginals]
  invrow=Q.transpose().solve(arb_mat([[relative[n,dep[i]]/(target*s.q(str(objective_scale)))+alpha[i]] for i in range(n)]),algorithm='precond')
  ell=[-invrow[i,0] for i in range(n)]+[1/(target*s.q(str(objective_scale)))]
  with (OUT/'functional.csv').open('w',newline='') as stream:
   writer=csv.writer(stream);writer.writerow(['sample_index','exact_normalized_row_coefficient']);writer.writerows((i,x.mid().str(90,radius=False,more=True)) for i,x in enumerate(ell))
  report['raw_source_functional']=s.rep(sum(x*y for x,y in zip(ell,b)))
 report['hash']={'search.py':s.digest(OUT/'search.py'),'../prefix-sequence/stage03-prefix.csv':s.digest(SEQ/'stage03-prefix.csv'),'../prefix-sequence/stage03-tail.csv':s.digest(SEQ/'stage03-tail.csv'),'../prefix-sequence/stage04-sample.json':s.digest(SEQ/'stage04-sample.json')}
 (OUT/'search.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--variable-limit',type=float,default=1e10)
 parser.add_argument('--primal',action='store_true');parser.add_argument('--reuse',action='store_true')
 args=parser.parse_args();run(args.variable_limit,args.primal,args.reuse)
