"""Bounded nullspace LP rescue; only certify.py establishes feasibility."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction
import csv,json,time
from argparse import ArgumentParser
from types import SimpleNamespace
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from flint import arb,arb_mat

OUT=Path(__file__).resolve().parent
OLD=OUT.parent/'prefix-sequence'
sys.path.insert(0,str(OLD))
import sequence as s


def exact_lp(c,A,b,g,bounds):
 import swiglpk as glp
 p=glp.glp_create_prob();glp.glp_set_obj_dir(p,glp.GLP_MIN)
 m,n=A.shape;glp.glp_add_rows(p,m+1);glp.glp_add_cols(p,n)
 for i in range(m):glp.glp_set_row_bnds(p,i+1,glp.GLP_UP,0,float(b[i]))
 # Normalize the last row without scaling all old-coordinate inequalities.
 gs=max(abs(g));glp.glp_set_row_bnds(p,m+1,glp.GLP_FX,1/gs,1/gs)
 for j,((lo,hi),cost) in enumerate(zip(bounds,c)):
  kind=glp.GLP_FR if lo is None and hi is None else glp.GLP_LO if hi is None else glp.GLP_DB
  glp.glp_set_col_bnds(p,j+1,kind,lo or 0,hi or 0);glp.glp_set_obj_coef(p,j+1,float(cost))
 matrix=np.r_[A,g[None,:]/gs];ii,jj=np.nonzero(matrix);ia=glp.intArray(len(ii)+1);ja=glp.intArray(len(ii)+1);ar=glp.doubleArray(len(ii)+1)
 for k,(i,j) in enumerate(zip(ii,jj),1):ia[k]=int(i)+1;ja[k]=int(j)+1;ar[k]=float(matrix[i,j])
 glp.glp_load_matrix(p,len(ii),ia,ja,ar)
 options=glp.glp_smcp();glp.glp_init_smcp(options);options.tm_lim=60000;options.tol_bnd=1e-9;options.tol_dj=1e-9;options.tol_piv=1e-12
 glp.glp_adv_basis(p,0);simplex_status=glp.glp_simplex(p,options)
 print('GLPK FLOAT',simplex_status,glp.glp_get_status(p),flush=True)
 exact_status=glp.glp_exact(p,options);status=glp.glp_get_status(p)
 x=np.array([glp.glp_get_col_prim(p,j+1) for j in range(n)])
 glp.glp_delete_prob(p)
 return SimpleNamespace(success=status in (glp.GLP_OPT,glp.GLP_FEAS),status=status,message='GLPK rationalized LP: exact return %s; floating return %s'%(exact_status,simplex_status),x=x)


def run(matrix_scale=1.,solver='highs',mode='margin',generation=0,variable_limit=1e10,thermal_budget=None):
 start=time.monotonic();prefix,previous,(oe,oj,ow),_=s.state(3)
 samples=[tuple(x) for x in json.loads((OLD/'stage04-sample.json').read_text())]
 assert samples[:-1]==previous
 be,bj=s.read_support(OLD/'stage04-active.csv')
 oldpairs=list(zip(oe,oj));oldset=set(oldpairs)
 newset=set(zip(be,bj))|{(Fraction(e,8),j) for e in [225,227,229,231] for j in range(29)}
 for step in range(generation):
  pe,pj=s.read_support(OUT/('priced-%d.csv'%step));newset.update(zip(pe,pj))
 added=sorted(newset-oldset)
 pairs=oldpairs+added;energy=[p[0] for p in pairs];spin=[p[1] for p in pairs]
 aa,b,refs=s.build(samples,energy,spin,prefix,1536)
 original=arb_mat(aa);cref=[r.exp() for r in refs]
 old_u=[w/c for w,c in zip(ow,cref)];nold=len(oe);n=len(previous)
 # Relative changes of previous weights, with arbitrary positive new columns.
 relative=arb_mat([[aa[i][j]*old_u[j] for j in range(nold)] for i in range(n+1)])
 oldfloat=np.array([[float(relative[i,j]) for j in range(nold)] for i in range(n)])
 scales=np.maximum(abs(oldfloat).max(axis=1),1e-100)
 _,_,piv=qr(oldfloat/scales[:,None],pivoting=True,mode='economic');dep=list(map(int,piv[:n]));free=[j for j in range(nold) if j not in dep]
 Q=arb_mat([[relative[i,j] for j in dep] for i in range(n)])
 cols=free+list(range(nold,len(pairs)))
 remaining=arb_mat([[relative[i,j] if j<nold else aa[i][j] for j in cols] for i in range(n)])
 influence=Q.solve(remaining,algorithm='precond')
 # Rescale new variables to bound every old-coordinate influence by one.
 variable_scale=[arb(1) if j<nold else 1/max(arb(1),s.maximum(influence[i,k].abs_upper() for i in range(n))) for k,j in enumerate(cols)]
 D=np.array([[float(influence[i,k]*variable_scale[k]) for k in range(len(cols))] for i in range(n)])
 schur=[]
 for k,j in enumerate(cols):
  value=relative[n,j] if j<nold else aa[n][j]
  value-=sum(relative[n,dep[i]]*influence[i,k] for i in range(n))
  schur.append(value*variable_scale[k])
 target=b[n]-sum(aa[n][j]*old_u[j] for j in range(nold))
 g=np.array([float(x/target) for x in schur])
 print('REDUCED',dict(columns=len(pairs),dependent=n,free=len(cols),target=s.rep(target),gmax=float(abs(g).max()),Dmax=float(abs(D).max())),flush=True)
 # Existing dependent weights satisfy 1-D*x >= rho; independent old weights
 # satisfy 1+x >= rho. The new columns are nonnegative.
 Aub=np.c_[D,np.ones(n)]
 extra=np.zeros((len(free),len(cols)+1))
 for k in range(len(free)):extra[k,k]=-1;extra[k,-1]=1
 Aub=np.r_[Aub,extra];bub=np.ones(n+len(free))
 bounds=[(None,None) for _ in free]+[(0,None) for _ in added]+[(0,1)]
 objective=np.zeros(len(cols)+1);objective[-1]=-1
 options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10,'small_matrix_value':1e-12,'time_limit':60}
 if mode=='capacity':
  if thermal_budget is None:
   fit=linprog(-g/abs(g).max(),A_ub=D*matrix_scale,b_ub=np.ones(n)*matrix_scale,bounds=[(-1,variable_limit) for _ in free]+[(0,variable_limit) for _ in added],method='highs-ds',options=options)
  else:
   cap=s.q(2).sqrt()*(s.vacuum(0,2)-s.vacuum(0,Fraction(1,2)))/(1-2*(-18*arb.pi()).exp())
   heat=np.array([float(w*(-arb.pi()*s.q(e)).exp()/cap) for e,w in zip(oe,ow)])
   added_heat=np.array([0 if j<nold else float(cref[j]*variable_scale[k]*(-arb.pi()*s.q(energy[j])).exp()/cap) for k,j in enumerate(cols)])
   old_map=np.r_[-D,np.c_[np.eye(len(free)),np.zeros((len(free),len(added)))]]
   absolute=np.r_[np.c_[old_map,-np.eye(nold)],np.c_[-old_map,-np.eye(nold)]]
   thermal_row=np.r_[added_heat,heat[dep+free]]/thermal_budget
   transport_matrix=np.r_[np.c_[D,np.zeros((n,nold))]*matrix_scale,absolute*matrix_scale,thermal_row[None,:]]
   transport_rhs=np.r_[np.ones(n)*matrix_scale,np.zeros(2*nold),1.]
   fit=linprog(np.r_[-g/abs(g).max(),np.zeros(nold)],A_ub=transport_matrix,b_ub=transport_rhs,bounds=[(-1,variable_limit) for _ in free]+[(0,variable_limit) for _ in added]+[(0,None) for _ in range(nold)],method='highs-ds',options=options)
   if fit.success:fit.x=fit.x[:len(cols)]
 else:
  fit=exact_lp(objective,Aub,bub,np.r_[g,0],bounds) if solver=='glpk' else linprog(objective,A_ub=Aub*matrix_scale,b_ub=bub*matrix_scale,A_eq=np.r_[g,0][None,:]*matrix_scale,b_eq=[matrix_scale],bounds=bounds,method='highs-ds',options=options)
 label='generation%d'%generation+('' if thermal_budget is None else '-budget%g'%thermal_budget)
 report=dict(mode=mode,generation=generation,variable_limit=variable_limit,thermal_budget=thermal_budget,solver=solver,matrix_scale=matrix_scale,success=bool(fit.success),status=int(fit.status),message=fit.message,columns=len(pairs),dependent=n,free=len(cols),target=s.rep(target),gmax=float(abs(g).max()),Dmax=float(abs(D).max()))
 if fit.success:
  if mode=='capacity':
   theta=float(g@fit.x);report.update(capacity_ratio=theta,capacity_full_inequality_violation=float(max(D@fit.x-1)),maximum_variable=float(max(fit.x)),upper_bound_hit_count=int(sum(fit.x>0.9999*variable_limit)))
   if theta>1:
    candidate=fit.x/theta;rho=min(1-float(max(D@candidate)),1+min(candidate[:len(free)]));fit.x=np.r_[candidate,rho]
   else:
    report['extension_candidate']=False
    capacity_guess=[arb(0) for _ in pairs];capacity_delta=-D@fit.x
    for i,j in enumerate(dep):capacity_guess[j]=old_u[j]*(1+s.q('99/100')*s.q(str(capacity_delta[i])))
    for k,j in enumerate(cols):capacity_guess[j]=old_u[j]*(1+s.q('99/100')*s.q(str(fit.x[k]))) if j<nold else s.q('99/100')*variable_scale[k]*s.q(str(fit.x[k]))
    with (OUT/('capacity-active-%s.csv'%label)).open('w',newline='') as stream:
     writer=csv.writer(stream);writer.writerow(['energy','abs_spin','scaled_weight_guess']);writer.writerows((str(energy[j]),spin[j],u.mid().str(80,radius=False,more=True)) for j,u in enumerate(capacity_guess) if u>0)
    if thermal_budget is not None:
     report['elapsed_seconds']=time.monotonic()-start
     (OUT/('search-%s-%s-%g-%s.json'%(mode,solver,matrix_scale,label))).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True);return
    # Price a bounded continuum mesh against this finite-pool capacity dual.
    # This is support discovery, never a global dual certificate.
    alpha=[s.q(str(-x*matrix_scale)) for x in fit.ineqlin.marginals]
    inverse_row=Q.transpose().solve(arb_mat([[relative[n,dep[i]]/(target*s.q(str(abs(g).max())))+alpha[i]] for i in range(n)]),algorithm='precond')
    ell=[-inverse_row[i,0] for i in range(n)]+[1/(target*s.q(str(abs(g).max())))]
    with (OUT/('pricing-functional-generation%d.csv'%generation)).open('w',newline='') as stream:
     writer=csv.writer(stream);writer.writerow(['sample_index','exact_normalized_row_coefficient']);writer.writerows((i,x.mid().str(80,radius=False,more=True)) for i,x in enumerate(ell))
    mesh_energy=sorted({Fraction(28)+Fraction(k,64) for k in range(1,9)}|{Fraction(k,8) for k in range(225,512,2)}|{Fraction(k,4) for k in range(113,161)}|{Fraction(k) for k in range(65,129)})
    probe=sorted({(e,j) for e in mesh_energy for j in range(min(int(e),70)+1)}-set(pairs))
    pa,pb,pr=s.build(samples,[p[0] for p in probe],[p[1] for p in probe],prefix,768)
    violation=[sum(ell[i]*pa[i][j] for i in range(n+1)) for j in range(len(probe))]
    positive=[j for j,v in enumerate(violation) if v>0]
    shortlist=sorted(positive,key=lambda j:float(violation[j]),reverse=True)[:128]
    shortlist=sorted(set(shortlist)|{j for j in positive if probe[j][0]<Fraction(225,8)})
    influences=Q.solve(arb_mat([[pa[i][j] for j in shortlist] for i in range(n)]),algorithm='precond')
    scores=[violation[j]/max(arb(1),s.maximum(influences[i,k].abs_upper() for i in range(n))) for k,j in enumerate(shortlist)]
    best=sorted(range(len(shortlist)),key=lambda k:float(scores[k]),reverse=True)[:24]
    with (OUT/('priced-%d.csv'%generation)).open('w',newline='') as stream:
     writer=csv.writer(stream);writer.writerow(['energy','abs_spin','pricing_enclosure']);writer.writerows((str(probe[shortlist[k]][0]),probe[shortlist[k]][1],s.rep(scores[k])) for k in best)
    report.update(pricing_mesh_columns=len(probe),pricing_positive_count=len(positive),priced_count=len(best),best_priced_point=[str(x) for x in probe[shortlist[best[0]]]],best_priced_response=s.rep(scores[best[0]]),elapsed_seconds=time.monotonic()-start)
    (OUT/('search-%s-%s-%g-%s.json'%(mode,solver,matrix_scale,label))).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True);return
  report.update(rho=float(fit.x[-1]),full_inequality_violation=float(np.max(Aub@fit.x-bub)),full_equality_error=float(abs(g@fit.x[:-1]-1)))
  delta=-D@fit.x[:-1]
  guess=[arb(0) for _ in pairs]
  for i,j in enumerate(dep):guess[j]=old_u[j]*s.q(str(1+delta[i]))
  for k,j in enumerate(cols):
   guess[j]=old_u[j]*(1+s.q(str(fit.x[k]))) if j<nold else variable_scale[k]*s.q(str(fit.x[k]))
  active=[j for j,x in enumerate(guess) if x>0]
  with (OUT/'rescue-active.csv').open('w',newline='') as stream:
   writer=csv.writer(stream);writer.writerow(['energy','abs_spin','scaled_weight_guess']);writer.writerows((str(energy[j]),spin[j],guess[j].mid().str(80,radius=False,more=True)) for j in active)
  report['active_columns']=len(active)
 report['elapsed_seconds']=time.monotonic()-start
 report['hash']={f:s.digest(OUT/f) for f in ['discover.py']}
 (OUT/('search-%s-%s-%g-%s.json'%(mode,solver,matrix_scale,label))).write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--matrix-scale',type=float,default=1.);parser.add_argument('--solver',choices=['highs','glpk'],default='highs')
 parser.add_argument('--mode',choices=['margin','capacity'],default='margin')
 parser.add_argument('--generation',type=int,default=0)
 parser.add_argument('--variable-limit',type=float,default=1e10)
 parser.add_argument('--thermal-budget',type=float)
 args=parser.parse_args();run(args.matrix_scale,args.solver,args.mode,args.generation,args.variable_limit,args.thermal_budget)
