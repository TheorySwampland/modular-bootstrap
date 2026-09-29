"""Preserve the frozen24 integers and add one exact full-S observation."""
from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time
sys.dont_write_bytecode=True

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from flint import arb,arb_mat,ctx

OUT=Path(__file__).resolve().parent
PREVIOUS=OUT.parent/'prefix-numerics'
sys.path.insert(0,str(PREVIOUS))
import primal
from primal import build,check,digest,maximum,nodes,q,vacuum

PREFIX_HASH='562257e31058b1d913cfe99a70c7c5e57f639b8dbb2291aeb8d90b589899b3cf'
SAMPLE_HASH='657620e0e78c35042953f30e18bd5c361c15a63a2b0e984dffbf92407079d9ef'
NEW_POINT=('95/768','679/768')


def inputs():
    assert digest(PREVIOUS/'frozen24-prefix.csv')==PREFIX_HASH
    assert digest(PREVIOUS/'pin20-sample.json')==SAMPLE_HASH
    with (PREVIOUS/'frozen24-prefix.csv').open() as stream:
        prefix=[(Fraction(r['energy']),int(r['abs_spin']),int(r['integer_multiplicity_each_sign'])) for r in csv.DictReader(stream)]
    assert len(prefix)==9 and prefix[0]==(Fraction(6),0,1)
    assert all(e<=24 and e>=max(6,abs(j)) and j>=0 and n>0 for e,j,n in prefix)
    samples=[tuple(p) for p in json.loads((PREVIOUS/'pin20-sample.json').read_text())]
    assert len(samples)==146 and NEW_POINT not in samples
    samples.append(NEW_POINT)
    return prefix,samples


def minimum(values):
    ans=values[0]
    for x in values[1:]:ans=ans.min(x)
    return ans


def certify(energy,spin,precision=2048,output_dir=OUT):
    output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
    prefix,samples=inputs();n=len(samples);assert len(energy)==len(spin)==n
    assert precision>=1536 and n==147
    assert len(set(zip(energy,spin)))==n
    assert json.loads((OUT/'stage147-sample.json').read_text())==[list(p) for p in samples]
    assert all(e>24 and j>=0 and e>=abs(j) for e,j in zip(energy,spin))
    matrix,rhs,refs=build(samples,energy,spin,prefix,precision)
    A=arb_mat(matrix);u=A.solve(arb_mat([[b] for b in rhs]),algorithm='precond')
    assert all(u[i,0]>0 for i in range(n))
    weight=[u[i,0]*refs[i].exp() for i in range(n)]
    thermal_prefix=sum(m*(2 if j else 1)*(-arb.pi()*q(e)).exp() for e,j,m in prefix)
    thermal_tail=sum(w*(-arb.pi()*q(e)).exp() for e,w in zip(energy,weight))
    cap=q(2).sqrt()*(vacuum(0,2)-vacuum(0,Fraction(1,2)))/(1-2*(-18*arb.pi()).exp())
    slack=cap-thermal_prefix-thermal_tail;assert slack>0
    inverse=A.solve(arb_mat([[int(i==j) for j in range(n)] for i in range(n)]),algorithm='precond')
    rownorm=[sum(inverse[i,j].abs_upper() for j in range(n)) for i in range(n)]
    t=[refs[i].exp()*(-arb.pi()*q(energy[i])).exp()/cap for i in range(n)]
    bottom=[sum(t[i]*inverse[i,j] for i in range(n)) for j in range(n)]
    radius=minimum([u[i,0]/rownorm[i] for i in range(n)]+[(slack/cap)/(1+sum(x.abs_upper() for x in bottom))])/2
    assert radius>0
    checks=[check(p,prefix,energy,spin,weight) for p in samples]
    assert all(arb(v['residual_interval']).contains(0) for v in checks)
    with (output_dir/'stage147-tail.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['energy','abs_spin','exact_total_weight_enclosure'])
        writer.writerows((str(Fraction(str(e))),int(j),w.str(80)) for e,j,w in zip(energy,spin,weight))
    result=dict(a='30',gap='6',unchanged_prefix_sha256=PREFIX_HASH,old_sample_sha256=SAMPLE_HASH,new_point=NEW_POINT,
        exact_sample_count=n,prefix_row_count=len(prefix),tail_cutoff='24',strict_tail_support=True,
        tail_parity_column_count=n,tail_minimum_energy=str(min(energy)),tail_maximum_energy=str(max(energy)),
        tail_maximum_abs_spin=int(max(spin)),precision_bits=precision,
        minimum_scaled_weight_lower=minimum([u[i,0] for i in range(n)]).lower().str(45),
        thermal_prefix=thermal_prefix.str(45),thermal_tail=thermal_tail.str(45),thermal_cap=cap.str(45),
        thermal_cap_strict_slack=slack.str(45),total_real_tail_mass=sum(weight).str(45),
        augmented_rank=n+1,augmented_normalized_rhs_neighborhood_radius_lower=radius.lower().str(45),
        exact_weight_definition='Unique real solution u=A^-1*b of all 147 scaled crossing equations; physical total pair weights are u_j*exp(reference_j).',
        fitted_residual_enclosure_max=maximum(arb(c['residual_interval']).abs_upper() for c in checks).str(45),sample=checks,
        hash={**{f:digest(OUT/f) for f in ['continue.py','stage147-active.csv','stage147-sample.json']},'primal.py':digest(PREVIOUS/'primal.py'),'stage147-tail.csv':digest(output_dir/'stage147-tail.csv')},
        scope='Finite extension of the exact frozen24 integer prefix to 147 observations with positive real tail. No all-stage or full modularity claim.')
    (output_dir/'stage147-certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print('CERTIFIED147: min u',result['minimum_scaled_weight_lower'],'radius',result['augmented_normalized_rhs_neighborhood_radius_lower'],flush=True)
    return result


def support(path):
    with path.open() as stream:rows=list(csv.DictReader(stream))
    return [Fraction(r['energy']) for r in rows],[int(r['abs_spin']) for r in rows]


def discover(method):
    start=time.monotonic();prefix,samples=inputs();n=len(samples)
    (OUT/'stage147-sample.json').write_text(json.dumps(samples,indent=2)+'\n')
    energy,spin=nodes(24);matrix,rhs,_=build(samples,energy,spin,prefix,640)
    floats=np.array([[float(v) for v in row] for row in matrix]);target=np.array([float(x) for x in rhs])
    _,_,pivots=qr(floats/np.maximum(abs(target),1e-4)[:,None],mode='economic',pivoting=True)
    pivots=pivots[:n];basis=arb_mat([[row[j] for j in pivots] for row in matrix])
    transformed=basis.solve(arb_mat([row+[b] for row,b in zip(matrix,rhs)]),algorithm='precond')
    eq=np.array([[float(transformed[i,j]) for j in range(len(energy))] for i in range(n)])
    target=np.array([float(transformed[i,len(energy)]) for i in range(n)])
    print('Preconditioned:',n,'rows',len(energy),'columns; max coefficient',abs(eq).max(),'max rhs',abs(target).max(),flush=True)
    trials=[]
    for current in ([method] if method!='both' else ['highs-ds','highs-ipm']):
        fit=linprog(np.ones(len(energy)),A_eq=eq,b_eq=target,bounds=(0,None),method=current,
                    options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9,'time_limit':60})
        trial=dict(method=current,success=bool(fit.success),status=int(fit.status),message=fit.message,elapsed_seconds=time.monotonic()-start)
        trials.append(trial);print(trial,flush=True)
        if fit.success:
            active=fit.x>0;ae=energy[active];aj=spin[active];au=fit.x[active];trial['active_count']=len(ae)
            with (OUT/'stage147-active.csv').open('w',newline='') as stream:
                writer=csv.writer(stream);writer.writerow(['energy','abs_spin','scaled_weight']);writer.writerows(zip(ae,aj,au))
            if len(ae)==n:
                try:certify(*support(OUT/'stage147-active.csv'));trial['certificate_passed']=True
                except (AssertionError,ZeroDivisionError) as error:trial['certificate_error']=repr(error);print('Certificate failed:',repr(error),flush=True)
            break
    result=dict(prefix_sha256=PREFIX_HASH,strict_tail_cutoff='24',sample_count=n,column_count=len(energy),precondition_coefficient_max=float(abs(eq).max()),trials=trials,
                scope='Finite-grid solver failure is not continuum infeasibility.')
    (OUT/'search-summary.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--discover',action='store_true');parser.add_argument('--method',default='both',choices=['highs-ds','highs-ipm','both']);parser.add_argument('--precision',type=int,default=2048);parser.add_argument('--output-dir',type=Path,default=OUT)
    args=parser.parse_args()
    if args.discover:discover(args.method)
    else:certify(*support(OUT/'stage147-active.csv'),args.precision,args.output_dir)
