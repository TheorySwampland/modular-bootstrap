"""Replay exact CSV data using Arb, independently of optimization/refinement."""
from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import json
from flint import arb, ctx
from search import OUT, BASE, OLD_HOLDOUT, point, q, arb_check


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(name, local, threshold):
    csvpath=OUT/(name+'-integer.csv');manifest=OUT/(name+'-sample.json')
    samples=[tuple(p) for p in json.loads(manifest.read_text())]
    with csvpath.open() as f:rows=list(csv.DictReader(f))
    states=[(Fraction(r['energy']),int(r['abs_spin']),int(r['integer_multiplicity_each_sign'])) for r in rows]
    assert len({(e,j) for e,j,n in states})==len(states)
    assert all(n>0 and e>=6 and e>=j>=0 for e,j,n in states)
    assert states[0]==(Fraction(6),0,1)
    assert len(samples)==len(set(samples))
    # Zero crossing on the unit circle under parity cannot count as information.
    assert all(Fraction(x)**2+Fraction(y)**2!=1 for x,y in samples)
    if local:
        assert point(0,2) in samples
        assert all((Fraction(0)<=Fraction(x)<=Fraction(1,8) and Fraction(7,8)<=Fraction(y)<=Fraction(9,8)) or (x,y)==point(0,2) for x,y in samples)
    else:
        assert all(p in samples for p in BASE+OLD_HOLDOUT)
    ctx.prec=8192
    sample=[arb_check(p,states) for p in samples]
    # Check ball magnitude directly: rounded float logs are report fields only.
    for item in sample:
        assert arb(item['residual_interval']).abs_upper()<arb(threshold)
    result=dict(a='30',kappa='1/5',exact_gap='6',sample_count=len(samples),
        sample_manifest_sha256=digest(manifest),integer_csv_sha256=digest(csvpath),
        all_multiplicities_positive_integer=True,pure_support=True,distinct_parity_pairs=True,
        parity_restricted=True,unit_scalar_pin=True,certificate_precision_bits=ctx.prec,
        threshold=threshold,all_sample_absolute_residual_below_threshold=True,
        largest_sample_absolute_log10_upper=max(v['absolute_log10_upper'] for v in sample),sample=sample)
    if local:
        pi=arb.pi()
        thermal=sum(n*(2 if j else 1)*(-pi*q(e)).exp() for e,j,n in states)
        def thermal_vacuum(y):
            y=q(y)
            return y.sqrt()*(2*pi*30*y).exp()*(1-(-2*pi*y).exp())**2
        qgap=2*(-2*pi*(q(2)-q('1/2'))*6).exp()
        cap=q(2).sqrt()*(thermal_vacuum(2)-thermal_vacuum('1/2'))/(1-qgap)
        assert 0<qgap<1 and thermal<cap
        result['thermal_cap']=dict(s='1/2',t='2',eta='0',formula='M=sqrt(t)*(V(it)-V(i/t))/(1-t*exp(-2*pi*(t-1/t)*gap))',
            primary_thermal_sum_interval=thermal.str(40),cap_interval=cap.str(40),
            ratio_interval=(thermal/cap).str(40),strict_margin_interval=(cap-thermal).str(40),
            certified_primary_thermal_sum_below_cap=True)
    if local:
        grid=[point(Fraction(2*i+1,512),Fraction(1801+10*k,2048)) for k in range(50) for i in range(32)]
    else:
        grid=[point(Fraction(2*i+1,80),Fraction(219+20*k,200)) for k in range(49) for i in range(20)]
    assert all(p not in samples for p in grid)
    ctx.prec=512
    holdout=[arb_check(p,states) for p in grid]
    holdout.sort(key=lambda v:v['vacuum_relative_log10_upper'],reverse=True)
    maximum_relative=arb(0)
    for item in holdout:
        maximum_relative=maximum_relative.max(arb(item['vacuum_relative_interval']).abs_upper())
    largest_absolute=max(holdout,key=lambda v:v['absolute_log10_upper'])
    assert arb(largest_absolute['residual_interval']).abs_lower()>0
    result.update(holdout_precision_bits=ctx.prec,independent_holdout_count=len(holdout),
        independent_holdout_worst_relative=holdout[0],
        independent_holdout_max_relative_upper_enclosure=maximum_relative.str(40),
        independent_holdout_largest_absolute_log10_upper=max(v['absolute_log10_upper'] for v in holdout),
        certified_nonzero_holdout=largest_absolute,
        scope='Finite sample certificate. Independent grid is diagnostic, not uniform control. No modular spectrum or kappa bound follows.')
    (OUT/(name+'-independent-holdout.json')).write_text(json.dumps(holdout,indent=2)+'\n')
    (OUT/(name+'-certificate.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(name,'certified',len(samples),'sample absolute log10',result['largest_sample_absolute_log10_upper'],
          'independent worst relative log10',holdout[0]['vacuum_relative_log10_upper'],flush=True)
    return result


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('name');p.add_argument('--local',action='store_true')
    p.add_argument('--threshold',default='1e-30');args=p.parse_args()
    verify(args.name,args.local,args.threshold)
