"""Exact finite-prefix extension by a positive reserve above a second frozen layer.

Discovery chooses only rational support. Certification reconstructs every real
weight with Arb; no floating-point LP solution is used as an exact weight.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction
import json
from pathlib import Path
import time
import sys
import importlib
sys.dont_write_bytecode=True

import numpy as np
from scipy.linalg import qr
from flint import arb, arb_mat, ctx
continuation=importlib.import_module('continue')
from primal import build,check,digest,maximum,nodes,q,vacuum
OUT=Path(__file__).resolve().parent
PREVIOUS=OUT.parent/'prefix-numerics'
inputs=continuation.inputs
PREFIX_HASH=continuation.PREFIX_HASH

EPSILON=Fraction(1,10**40)
H=Fraction(25)


def support(path):
    with path.open() as stream:
        rows=list(csv.DictReader(stream))
    return [Fraction(row['energy']) for row in rows],[int(row['abs_spin']) for row in rows]


def write_support(path,energy,spin):
    with path.open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['energy','abs_spin'])
        writer.writerows((str(e),j) for e,j in zip(energy,spin))


def discover():
    prefix,samples=inputs()
    energy,spin=nodes(float(H))
    matrix,rhs,_=build(samples,energy,spin,prefix,512)
    floats=np.array([[float(v) for v in row] for row in matrix])
    target=np.array([float(v) for v in rhs]);equil=np.maximum(abs(target),1e-4)
    _,_,pivots=qr(floats/equil[:,None],mode='economic',pivoting=True)
    pivots=pivots[:len(samples)]
    write_support(OUT/'layer25-reserve-support.csv',[Fraction(str(energy[i])) for i in pivots],[int(spin[i]) for i in pivots])
    print('Saved',len(pivots),'reserve support columns.',flush=True)


def report(ball):return ball.str(45)


def minimum(values):
    answer=values[0]
    for value in values[1:]:answer=answer.min(value)
    return answer


def certify(precision,output_dir=OUT):
    start=time.monotonic();prefix,samples=inputs();n=len(samples)
    assert precision>=1536 and n==147
    assert json.loads((OUT/'stage147-sample.json').read_text())==[list(p) for p in samples]
    output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
    old_energy,old_spin=support(OUT/'stage147-active.csv')
    new_energy,new_spin=support(OUT/'layer25-reserve-support.csv')
    assert len(old_energy)==len(new_energy)==n
    assert len(set(zip(new_energy,new_spin)))==n
    assert all(j>=0 and e>=abs(j) and e>24 for e,j in zip(old_energy,old_spin))
    assert all(j>=0 and e>=abs(j) and e>H for e,j in zip(new_energy,new_spin))
    aa,rhs,rr=build(samples,old_energy,old_spin,prefix,precision)
    bb,rhs2,ss=build(samples,new_energy,new_spin,prefix,precision)
    A,B=arb_mat(aa),arb_mat(bb);b=arb_mat([[v] for v in rhs])
    u0=A.solve(b,algorithm='precond')
    ones=arb_mat([[q(EPSILON)] for _ in range(n)])
    injected=B*ones
    correction=A.solve(injected,algorithm='precond')
    u=u0-correction
    assert all(u[i,0]>0 for i in range(n))
    ratio=maximum((correction[i,0]/u0[i,0]).abs_upper() for i in range(n))
    print('Old weight correction relative upper:',report(ratio),flush=True)
    old_ref=[r.exp() for r in rr];new_ref=[s.exp() for s in ss]
    low=[i for i,e in enumerate(old_energy) if e<=H]
    high=[i for i,e in enumerate(old_energy) if e>H]
    assert low and high
    frozen=list(prefix);removed=[];round_rhs=[arb(0) for _ in range(n)]
    # Individual downward rounding is sufficient for this one finite layer.
    # Both signs get the same integer, with error <1 per sign.
    for j in low:
        count=2 if old_spin[j] else 1
        per_sign=u[j,0]*old_ref[j]/count
        floor=per_sign.floor().unique_fmpz()
        assert floor is not None and floor>0
        integer=int(floor);delta=per_sign-integer
        assert delta>0 and delta<1
        frozen.append((old_energy[j],old_spin[j],integer))
        scaled_delta=(per_sign-integer)*count/old_ref[j]
        removed.append((j,scaled_delta,delta))
        for i in range(n):round_rhs[i]+=aa[i][j]*scaled_delta
    vdelta=B.solve(arb_mat([[z] for z in round_rhs]),algorithm='precond')
    v=ones+vdelta
    assert all(v[i,0]>0 for i in range(n))
    rounding_ratio=maximum((vdelta[i,0]/q(EPSILON)).abs_upper() for i in range(n))
    print('Reserve relative rounding correction:',report(rounding_ratio),flush=True)
    # Combine equal support coordinates only for reporting and direct sums.
    weights={}
    for i in high:weights[(old_energy[i],old_spin[i])]=u[i,0]*old_ref[i]
    for i in range(n):
        key=(new_energy[i],new_spin[i]);weights[key]=weights.get(key,arb(0))+v[i,0]*new_ref[i]
    pairs=sorted(weights);energy=[p[0] for p in pairs];spin=[p[1] for p in pairs];weight=[weights[p] for p in pairs]
    assert all(e>H and j>=0 and e>=abs(j) and w>0 for e,j,w in zip(energy,spin,weight))
    assert frozen[0]==(Fraction(6),0,1)
    assert frozen[:len(prefix)]==prefix
    assert [row for row in frozen if row[0]<=24]==prefix
    assert all(e<=H and e>=max(6,abs(j)) and j>=0 and m>0 for e,j,m in frozen)
    pi=arb.pi()
    thermal_prefix=sum(m*(2 if j else 1)*(-pi*q(e)).exp() for e,j,m in frozen)
    thermal_tail=sum(w*(-pi*q(e)).exp() for e,w in zip(energy,weight))
    cap=q(2).sqrt()*(vacuum(0,2)-vacuum(0,Fraction(1,2)))/(1-2*(-18*pi).exp())
    slack=cap-thermal_prefix-thermal_tail
    assert slack>0
    # A quantitative right inverse for crossing plus the normalized thermal cap.
    # Variables are the 147 reserve Cardy weights and unused cap / cap.
    # Matrix: [B 0; thermal_reserve/cap 1]. Its full rank follows from B.
    identity=arb_mat([[int(i==j) for j in range(n)] for i in range(n)])
    inverse=B.solve(identity,algorithm='precond')
    rownorm=[sum(inverse[i,j].abs_upper() for j in range(n)) for i in range(n)]
    thermal=[new_ref[i]*(-pi*q(new_energy[i])).exp()/cap for i in range(n)]
    bottom=[sum(thermal[i]*inverse[i,j] for i in range(n)) for j in range(n)]
    bottom_norm=1+sum(z.abs_upper() for z in bottom)
    positive_radius=minimum([v[i,0]/rownorm[i] for i in range(n)])
    cap_radius=(slack/cap)/bottom_norm
    radius=positive_radius.min(cap_radius)/2
    assert radius>0
    # Bound a potential repetition of the whole layer-rounding error with the
    # same reserve: the concrete correction leaves essentially all margin.
    absolute_budget=maximum(z.abs_upper() for z in round_rhs)
    removed_thermal=sum(delta*(2 if old_spin[i] else 1)*(-pi*q(old_energy[i])).exp() for i,_,delta in removed)
    augmented_round_budget=absolute_budget.max(removed_thermal/cap)
    budget_ratio=augmented_round_budget/radius
    assert budget_ratio<1
    checks=[check(p,frozen,energy,spin,weight) for p in samples]
    assert all(arb(c['residual_interval']).contains(0) for c in checks)
    # A fixed rational point outside the fitted sample set checks nonmodularity.
    representative=check(('31/256','359/384'),frozen,energy,spin,weight)
    assert ('31/256','359/384') not in samples
    assert not arb(representative['residual_interval']).contains(0)
    with (output_dir/'frozen25-prefix.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['energy','abs_spin','integer_multiplicity_each_sign']);writer.writerows(frozen)
    with (output_dir/'frozen25-tail.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['energy','abs_spin','exact_total_weight_enclosure'])
        writer.writerows((str(e),j,w.str(80)) for e,j,w in zip(energy,spin,weight))
    result=dict(a='30',gap='6',cutoff='25',unchanged_prefix_sha256=PREFIX_HASH,second_integer_layer_rows=len(low),precision_bits=ctx.prec,epsilon=str(EPSILON),exact_full_S_sample_count=n,
        fixed_integer_prefix_rows=len(frozen),fixed_integer_prefix_signed_support=sum(2 if j else 1 for _,j,_ in frozen),
        tail_parity_column_count=len(energy),tail_signed_support=sum(2 if j else 1 for j in spin),
        tail_minimum_energy=str(min(energy)),tail_maximum_energy=str(max(energy)),tail_maximum_abs_spin=max(spin),
        positive_full_rank_reserve_count=n,augmented_crossing_cap_rank=n+1,
        original_weight_relative_correction_upper=report(ratio),
        reserve_relative_rounding_correction_upper=report(rounding_ratio),
        minimum_reserve_scaled_weight_lower=report(minimum([v[i,0] for i in range(n)]).lower()),
        minimum_remaining_original_scaled_weight_lower=report(minimum([u[i,0] for i in high]).lower()),
        thermal_prefix=report(thermal_prefix),thermal_tail=report(thermal_tail),thermal_cap=report(cap),
        thermal_cap_strict_slack=report(slack),normalized_unused_cap=report(slack/cap),
        total_real_tail_mass=report(sum(weight)),
        normalized_rhs_positivity_radius_lower=report(positive_radius.lower()),
        normalized_augmented_cap_radius_lower=report(cap_radius.lower()),
        certified_augmented_neighborhood_radius_lower=report(radius.lower()),
        crossing_rounding_error_norm_upper=report(absolute_budget),
        normalized_thermal_rounding_error_upper=report(removed_thermal/cap),
        rounding_budget_over_neighborhood_radius_upper=report(budget_ratio),
        fitted_residual_enclosure_max=report(maximum(arb(c['residual_interval']).abs_upper() for c in checks)),
        sample=checks,representative_unfitted_failure=representative,
        definition='A*u0=b; u=u0-epsilon*A^-1*B*1. Freeze the per-sign floors at 24<E<=25. Above 25 original weights remain u; reserve weights are epsilon*1+B^-1*sum_low A_j*(u_j-rounded_total_j/exp(reference_j)). Exact analytic solution, enclosed with Arb.',
        neighborhood='Every simultaneous change of the normalized 147 crossing right-hand sides and of the cap divided by M, of infinity norm at most the certified radius, is absorbed by the 147 reserve Cardy weights and normalized unused cap, leaving at least half their margins. Other tail atoms and integer prefix remain fixed.',
        scope='A second finite integer-prefix layer after adding the 147th observation with a positive real reserve. No full modularity, all-stage extension, or kappa bound.',
        elapsed_seconds=time.monotonic()-start,
        hash={**{f:digest(OUT/f) for f in ['continue.py','layer.py','stage147-active.csv','stage147-sample.json','layer25-reserve-support.csv']},
              'primal.py':digest(PREVIOUS/'primal.py'),**{f:digest(output_dir/f) for f in ['frozen25-prefix.csv','frozen25-tail.csv']}})
    (output_dir/'frozen25-certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print('CERTIFIED frozen prefix rows:',len(frozen),'tail columns:',len(energy),'radius:',report(radius),'elapsed:',time.monotonic()-start,flush=True)
    return result


if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--discover',action='store_true');parser.add_argument('--precision',type=int,default=2048);parser.add_argument('--output-dir',type=Path,default=OUT)
    args=parser.parse_args()
    if args.discover:discover()
    certify(args.precision,args.output_dir)
