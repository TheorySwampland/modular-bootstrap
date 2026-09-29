"""Bounded positive real-tail extension of a fixed integer prefix.

LP discovers finite support; Arb certifies a positive exact real solution of all
sample equations. A finite-grid LP failure is not continuum infeasibility.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from flint import arb,arb_mat,ctx

OUT=Path(__file__).resolve().parent
SOURCE=OUT.parent/'adaptive-crossing'
CSV_HASH='27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f'
SAMPLE_HASH='7111093982326cf4e709514bae59766b0265f7710bf7d8155ba8036ed7e4f99b'
EXTRA=('63/512','1831/2048')


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def q(value):
    if isinstance(value,arb):return value
    f=Fraction(str(value));return arb(f.numerator)/f.denominator


def maximum(values):
    answer=arb(0)
    for v in values:answer=answer.max(v)
    return answer


def inputs(prefix,H):
    path=SOURCE/'adaptivepc121-integer.csv';manifest=SOURCE/'adaptivepc121-sample.json'
    assert digest(path)==CSV_HASH and digest(manifest)==SAMPLE_HASH
    with path.open() as f:data=list(csv.DictReader(f))
    old=[(Fraction(r['energy']),int(r['abs_spin']),int(r['integer_multiplicity_each_sign'])) for r in data]
    states=[old[0]] if prefix=='pin' else [s for s in old if s[0]<=H]
    assert states[0]==(Fraction(6),0,1)
    assert all(n>0 and j>=0 and e>=max(6,j) and e<=H for e,j,n in states)
    samples=[tuple(p) for p in json.loads(manifest.read_text())]+[EXTRA]
    samples+=[(str(Fraction(2*i+1,96)),str(Fraction(7,8)+Fraction(2*k+1,32))) for k in range(4) for i in range(6)]
    samples=list(dict.fromkeys(samples))
    assert len(samples)==146
    return states,samples


def nodes(H):
    energy=np.r_[np.arange(6.,40.0001,.25),np.arange(41.,100.0001),np.arange(102.,400.0001,2)]
    pairs=np.array([(e,j) for e in energy if e>H for j in range(min(int(e),70)+1)])
    return pairs[:,0],pairs[:,1].astype(int)


def reference(energy,spin):
    return 2*np.pi*np.sqrt(30)*(np.sqrt(energy+spin)+np.sqrt(energy-spin))


def build(samples,energy,spin,prefix,precision):
    ctx.prec=precision;pi=arb.pi()
    unique_energy=sorted(set(map(str,energy)));unique_spin=sorted(set(map(int,spin)))
    refs=[2*pi*q(30).sqrt()*((q(e)+int(j)).sqrt()+(q(e)-int(j)).sqrt()) for e,j in zip(energy,spin)]
    expref=[v.exp() for v in refs];matrix=[];rhs=[]
    for index,p in enumerate(samples):
        x,y=map(Fraction,p);den=x*x+y*y;sx,sy=-x/den,y/den
        scale=2*pi*30/q(min(y,sy))
        def side(xx,yy):
            decay={e:q(yy).sqrt()*(-2*pi*q(yy)*q(e)-scale).exp() for e in unique_energy}
            phase={j:(2*pi*q(xx)*j).cos() for j in unique_spin}
            return decay,phase
        dec1,phase1=side(x,y);dec2,phase2=side(sx,sy)
        matrix.append([ref*(dec1[str(e)]*phase1[int(j)]-dec2[str(e)]*phase2[int(j)]) for e,j,ref in zip(energy,spin,expref)])
        def fixed(xx,yy):
            xx,yy=q(xx),q(yy);decay=(-2*pi*yy).exp()
            ans=yy.sqrt()*(2*pi*30*yy-scale).exp()*(1-2*decay*(2*pi*xx).cos()+decay*decay)
            for e,j,n in prefix:
                ans+=yy.sqrt()*(-2*pi*yy*q(e)-scale).exp()*(2*pi*xx*j).cos()*n*(2 if j else 1)
            return ans
        rhs.append(-fixed(x,y)+fixed(sx,sy))
        if len(energy)>500 and index%40==0:print('matrix row',index+1,'/',len(samples),flush=True)
    return matrix,rhs,refs


def vacuum(x,y):
    pi=arb.pi();x,y=q(x),q(y);dec=(-2*pi*y).exp()
    return y.sqrt()*(2*pi*30*y).exp()*(1-2*dec*(2*pi*x).cos()+dec*dec)


def value(x,y,prefix,energy,spin,weight):
    pi=arb.pi();x,y=q(x),q(y);ans=vacuum(x,y)
    for e,j,n in prefix:ans+=y.sqrt()*(-2*pi*y*q(e)).exp()*(2*pi*x*j).cos()*n*(2 if j else 1)
    for e,j,w in zip(energy,spin,weight):ans+=y.sqrt()*(-2*pi*y*q(e)).exp()*(2*pi*x*int(j)).cos()*w
    return ans


def check(p,prefix,energy,spin,weight):
    x,y=map(Fraction,p);den=x*x+y*y;sx,sy=-x/den,y/den
    r=value(x,y,prefix,energy,spin,weight)-value(sx,sy,prefix,energy,spin,weight)
    relative=r/vacuum(x,y).max(vacuum(sx,sy))
    return dict(x=str(x),y=str(y),residual_interval=r.str(40),relative_interval=relative.str(40),
                relative_absolute_log10_upper=float(relative.abs_upper().log()/arb(10).log()))


def certify(name,prefix,samples,energy,spin,H):
    matrix,rhs,refs=build(samples,energy,spin,prefix,2048)
    mat=arb_mat(matrix);vector=arb_mat([[r] for r in rhs]);u=mat.solve(vector,algorithm='precond')
    assert all(u[i,0]>0 for i in range(len(energy)))
    weight=[u[i,0]*ref.exp() for i,ref in enumerate(refs)]
    assert all(w>0 for w in weight)
    checks=[check(p,prefix,energy,spin,weight) for p in samples]
    assert all(arb(c['residual_interval']).contains(0) for c in checks)
    thermal_prefix=sum(n*(2 if j else 1)*(-arb.pi()*q(e)).exp() for e,j,n in prefix)
    thermal_tail=sum(w*(-arb.pi()*q(e)).exp() for e,w in zip(energy,weight))
    cap=q(2).sqrt()*(vacuum(0,2)-vacuum(0,Fraction(1,2)))/(1-2*(-18*arb.pi()).exp())
    slack=cap-thermal_prefix-thermal_tail
    assert slack>0
    tail_mass=sum(weight)
    identity=arb_mat([[1 if i==j else 0 for j in range(len(samples))] for i in range(len(samples))])
    inverse=mat.solve(identity,algorithm='precond')
    radii=[u[i,0]/sum(inverse[i,j].abs_upper() for j in range(len(samples))) for i in range(len(energy))]
    robust=radii[0]
    for r in radii[1:]:robust=robust.min(r)
    assert robust>0
    with (OUT/(name+'-tail.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['energy','abs_spin','exact_total_weight_enclosure'])
        w.writerows((str(Fraction(str(e))),int(j),v.str(80)) for e,j,v in zip(energy,spin,weight))
    # A separate fixed rational grid, disjoint from every sample, evaluates the
    # exact real-weight solution via its enclosing balls.
    grid=[(str(Fraction(2*i+1,768)),str(Fraction(2701+15*k,3072))) for k in range(50) for i in range(48)]
    assert all(p not in samples for p in grid)
    holdout=[check(p,prefix,energy,spin,weight) for p in grid]
    holdout.sort(key=lambda v:v['relative_absolute_log10_upper'],reverse=True)
    (OUT/(name+'-holdout.json')).write_text(json.dumps(holdout,indent=2)+'\n')
    result=dict(a='30',gap='6',tail_cutoff=str(H),strict_tail_support=True,
        exact_sample_count=len(samples),exact_positive_real_tail_exists=True,tail_atom_count=len(energy),
        real_tail_signed_support_size=sum(2 if j else 1 for j in spin),precision_bits=ctx.prec,
        source_integer_csv_sha256=CSV_HASH,source_sample_manifest_sha256=SAMPLE_HASH,
        script_sha256=digest(Path(__file__)),prefix_csv_sha256=digest(OUT/(name+'-prefix.csv')),
        sample_manifest_sha256=digest(OUT/(name+'-sample.json')),tail_csv_sha256=digest(OUT/(name+'-tail.csv')),
        weight_definition='Unique solution of all saved scaled crossing equations on saved rational tail support; CSV balls enclose the exact total pair weights.',
        minimum_scaled_weight_lower_enclosure=min(u[i,0].lower() for i in range(len(energy))).str(40),
        normalized_rhs_robustness_radius_lower_enclosure=robust.lower().str(40),
        thermal_prefix_interval=thermal_prefix.str(40),thermal_tail_interval=thermal_tail.str(40),
        thermal_cap_interval=cap.str(40),thermal_cap_strict_slack_interval=slack.str(40),
        total_real_tail_mass_interval=tail_mass.str(40),
        fitted_residual_enclosure_max=maximum(arb(c['residual_interval']).abs_upper() for c in checks).str(40),sample=checks,
        holdout_count=len(holdout),holdout_worst=holdout[0],
        scope='Finite positive-real tail satisfying146 full-S samples with an integer prefix and thermal cap. Not a full modular completion or all-stage prefix extension.')
    (OUT/(name+'-certificate.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(name,'CERTIFIED',len(energy),'tail atoms, cutoff',H,'holdout log10',holdout[0]['relative_absolute_log10_upper'],flush=True)
    return result


def run(args):
    start=time.monotonic();H=Fraction(args.cutoff);prefix,samples=inputs(args.prefix,H);name=args.name
    with (OUT/(name+'-prefix.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['energy','abs_spin','integer_multiplicity_each_sign']);w.writerows(prefix)
    (OUT/(name+'-sample.json')).write_text(json.dumps(samples,indent=2)+'\n')
    energy,spin=nodes(float(H));matrix,rhs,refs=build(samples,energy,spin,prefix,512)
    floats=np.array([[float(v) for v in row] for row in matrix]);target=np.array([float(v) for v in rhs])
    equil=np.maximum(abs(target),1e-4)
    _,diag,pivots=qr(floats/equil[:,None],mode='economic',pivoting=True)
    pivots=pivots[:len(samples)]
    basis=arb_mat([[row[j] for j in pivots] for row in matrix])
    transformed=basis.solve(arb_mat([row+[b] for row,b in zip(matrix,rhs)]),algorithm='precond')
    eq=np.array([[float(transformed[i,j]) for j in range(len(energy))] for i in range(len(samples))])
    target=np.array([float(transformed[i,len(energy)]) for i in range(len(samples))])
    print(name,'precondition max',abs(eq).max(),'elapsed',time.monotonic()-start,flush=True)
    fit=linprog(np.ones(len(energy)),A_eq=eq,b_eq=target,bounds=(0,None),method='highs-ds',
        options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9,'time_limit':60})
    result=dict(success=bool(fit.success),message=fit.message,tail_cutoff=str(H),prefix_kind=args.prefix,
        prefix_row_count=len(prefix),sample_count=len(samples),column_count=len(energy),
        precondition_coefficient_max=float(abs(eq).max()),elapsed_seconds=time.monotonic()-start)
    print(name,result,flush=True)
    if fit.success:
        active=fit.x>0;ae,aj,au=energy[active],spin[active],fit.x[active]
        result['active_count']=len(ae)
        with (OUT/(name+'-active.csv')).open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['energy','abs_spin','scaled_weight']);w.writerows(zip(ae,aj,au))
        if len(ae)==len(samples):
            try:
                certificate=certify(name,prefix,samples,ae,aj,H)
                result['positive_real_tail_certified']=True
                result['certificate_sha256']=digest(OUT/(name+'-certificate.json'))
            except (AssertionError,ZeroDivisionError) as error:
                result['certification_failure']=repr(error)
                print('Certificate failed:',repr(error),flush=True)
    (OUT/(name+'-summary.json')).write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--name',required=True)
    parser.add_argument('--prefix',choices=['pin','old-low'],default='pin');parser.add_argument('--cutoff',default='20')
    run(parser.parse_args())
