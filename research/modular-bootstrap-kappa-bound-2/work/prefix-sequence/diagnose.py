"""Bounded scaling and phase-I diagnosis of the failed fourth stage."""
import json,sys,time
from argparse import ArgumentParser
from pathlib import Path
sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,eye
from flint import arb,arb_mat,ctx
import sequence as s


def certify_support(energy,spin,prefix,samples,name):
 aa,rhs,refs=s.build(samples,energy,spin,prefix,2048);A=arb_mat(aa)
 if len(energy)!=len(samples):return dict(certified=False,reason='nonsquare support',columns=len(energy))
 u=A.solve(arb_mat([[x] for x in rhs]),algorithm='precond');negative=[i for i in range(len(energy)) if u[i,0]<0]
 positive=all(u[i,0]>0 for i in range(len(energy)))
 out=dict(certified=False,positive=positive,negative_count=len(negative),minimum_scaled_weight=s.rep(s.minimum([u[i,0] for i in range(len(energy))])))
 if positive:
  weights=[u[i,0]*r.exp() for i,r in enumerate(refs)]
  cap=s.q(2).sqrt()*(s.vacuum(0,2)-s.vacuum(0,s.Fraction(1,2)))/(1-2*(-18*arb.pi()).exp())
  mass=sum(m*(2 if j else 1)*(-arb.pi()*s.q(e)).exp() for e,j,m in prefix)+sum(w*(-arb.pi()*s.q(e)).exp() for e,w in zip(energy,weights))
  assert cap>mass
  out.update(certified=True,thermal_slack=s.rep(cap-mass))
 return out


def run(output_dir=s.OUT):
 output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
 start=time.monotonic();prefix,_,_,_=s.state(3)
 samples=[tuple(p) for p in json.loads((s.OUT/'stage04-sample.json').read_text())];n=len(samples)
 energy,spin=s.grid(28);aa,rhs,refs=s.build(samples,energy,spin,prefix,640)
 floats=np.array([[float(v) for v in row] for row in aa]);target=np.array([float(v) for v in rhs]);equil=np.maximum(abs(target),1e-4)
 _,_,pivots=qr(floats/equil[:,None],mode='economic',pivoting=True);pivots=pivots[:n]
 basis=arb_mat([[row[j] for j in pivots] for row in aa]);tr=basis.solve(arb_mat([row+[b] for row,b in zip(aa,rhs)]),algorithm='precond')
 eq=np.array([[float(tr[i,j]) for j in range(len(energy))] for i in range(n)]);b=np.array([float(tr[i,len(energy)]) for i in range(n)])
 import csv
 with (s.OUT/'stage04-active.csv').open() as stream:old=list(csv.DictReader(stream))
 support_index={(s.Fraction(str(e)),int(j)):i for i,(e,j) in enumerate(zip(energy,spin))}
 oldvector=np.zeros(len(energy))
 for row in old:oldvector[support_index[(s.Fraction(row['energy']),int(row['abs_spin']))]]=float(row['discovery_scaled_weight'])
 residual=eq@oldvector-b
 clipped=eq.copy();clipped[abs(clipped)<=1e-9]=0
 dropped_residual=clipped@oldvector-b
 cap=s.q(2).sqrt()*(s.vacuum(0,2)-s.vacuum(0,s.Fraction(1,2)))/(1-2*(-18*arb.pi()).exp())
 thermal=np.array([float((r-arb.pi()*s.q(e)).exp()/cap) for e,r in zip(energy,refs)])
 result=dict(original_full_preconditioned_residual_max=float(abs(residual).max()),original_residual_after_clipping_1e_9=float(abs(dropped_residual).max()),original_tail_thermal_over_cap=float(thermal@oldvector),coefficient_count_below_1e_9=int(np.sum((abs(eq)<=1e-9)&(eq!=0))),grid_columns=len(energy),trials=[])
 print('ORIGINAL NUMERICAL AUDIT',result,flush=True)
 column=np.maximum(abs(eq).max(axis=0),thermal);assert np.all(column>0)
 normalized=eq/column;cthermal=thermal/column
 options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10,'small_matrix_value':1e-12,'time_limit':60,'disp':True}
 fit=linprog(np.ones(len(energy)),A_eq=normalized,b_eq=b,A_ub=cthermal[None,:],b_ub=[1.],bounds=(0,None),method='highs-ds',options=options)
 trial=dict(kind='column-normalized-plus-cap',success=bool(fit.success),status=int(fit.status),message=fit.message)
 if fit.success:
  active=fit.x>0;ae=[s.Fraction(str(e)) for e in energy[active]];aj=list(map(int,spin[active]));u=fit.x[active]/column[active]
  s.write_support(output_dir/'stage04-refined-active.csv',ae,aj,u)
  trial['exact_audit']=certify_support(ae,aj,prefix,samples,'refined')
 result['trials'].append(trial);print('REFINED',trial,flush=True)
 # Phase I is a diagnostic, never itself a continuum exclusion.
 phase_eq=hstack([csr_matrix(normalized),eye(n),-eye(n)],format='csr')
 phase_cap=np.r_[cthermal,np.zeros(2*n)][None,:]
 phase=linprog(np.r_[np.zeros(len(energy)),np.ones(2*n)],A_eq=phase_eq,b_eq=b,A_ub=phase_cap,b_ub=[1.],bounds=(0,None),method='highs-ds',options=options)
 trial=dict(kind='phase-I',success=bool(phase.success),status=int(phase.status),message=phase.message)
 if phase.success:
  trial['objective']=float(phase.fun);trial['equality_dual']=phase.eqlin.marginals.tolist();trial['cap_dual']=phase.ineqlin.marginals.tolist()
  # The exact analytic original-row functional represented by this floating
  # dual can subsequently be certified; do not call it a certificate here.
  lam=arb_mat([[s.q(str(x))] for x in phase.eqlin.marginals]);original=basis.transpose().solve(lam,algorithm='precond')
  trial['original_normalized_row_dual_enclosures']=[s.rep(original[i,0]) for i in range(n)]
 result['trials'].append(trial);result['elapsed_seconds']=time.monotonic()-start
 result['scope']='Diagnostics only, except any explicitly successful Arb square-support positivity audit. Floating LP and dual outputs do not establish continuum infeasibility.'
 result['hash']={**{f:s.digest(s.OUT/f) for f in ['diagnose.py','sequence.py','stage04-active.csv','stage04-sample.json','stage03-prefix.csv','stage03-tail.csv','stage03-certificate.json']},'primal.py':s.digest(s.CORE/'primal.py')}
 (output_dir/'stage04-diagnostic.json').write_text(json.dumps(result,indent=2)+'\n')
 print('PHASE-I', {k:v for k,v in trial.items() if 'dual' not in k},flush=True)

if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--output-dir',type=Path,default=s.OUT)
 args=parser.parse_args();run(args.output_dir)
