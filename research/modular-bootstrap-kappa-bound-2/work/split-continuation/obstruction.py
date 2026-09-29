"""Certified extra-crossing obstruction in a bounded mass-preserving transport box."""
from fractions import Fraction
import json
import math
from flint import arb,arb_mat,ctx
from model import OUT,EXTRA,CSV_HASH,SAMPLE_HASH,load,q,System,digest


def main():
    ctx.prec=1024
    degree=48
    states,samples=load();energy=[q(e) for e,j,n in states[1:]]
    system=System(states,samples+[EXTRA]);f,jac=system.evaluate(energy)
    old_jac=arb_mat([[jac[i,j] for j in range(121)] for i in range(121)])
    identity=arb_mat([[1 if i==j else 0 for j in range(121)] for i in range(121)])
    inverse=old_jac.solve(identity,algorithm='precond')
    assert all(inverse[i,j].is_finite() for i in range(121) for j in range(121))
    weights=(arb_mat([[jac[121,j] for j in range(121)]])*inverse)
    w=[weights[0,i] for i in range(121)]
    v=system.geometry[121][-2]*system.geometry[121][-1]
    assert v>0
    center=(f[121,0]-sum(w[i]*f[i,0] for i in range(121)))/v
    assert center>0
    # Per-atom Taylor coefficients include that atom's original full parity mass.
    first=[];second=[];mass_first=[];mass_second=[]
    for b,d,c,aa,bb,scale,norm in system.geometry:
        one=[a*(-b*e).exp() for a,e in zip(aa,energy)]
        two=[a*(-d*e).exp() for a,e in zip(bb,energy)]
        first.append(one);second.append(two)
        mass_first.append(sum(x.abs_upper() for x in one))
        mass_second.append(sum(x.abs_upper() for x in two))
    coefficient_sum=[]
    for k in range(1,degree+1):
        for i,(b,d,*_) in enumerate(system.geometry):
            first[i]=[-b*x/k for x in first[i]]
            second[i]=[-d*x/k for x in second[i]]
        coefficients=[(first[121][j]-second[121][j]-sum(w[i]*(first[i][j]-second[i][j]) for i in range(121)))/v for j in range(121)]
        if k==1:
            # The exact coefficient is zero by the definition of w; the interval
            # check verifies numerical consistency of the implementation.
            assert all(c.contains(0) for c in coefficients)
        else:
            coefficient_sum.append(sum(c.abs_upper() for c in coefficients))
    def bound(radius):
        polynomial=sum(coefficient_sum[k-2]*radius**k for k in range(2,degree+1))
        tail=arb(0)
        for i,(b,d,*_) in enumerate(system.geometry):
            weight=arb(1) if i==121 else w[i].abs_upper()
            tail+=weight*(mass_first[i]*(b*radius).exp()*(b*radius)**(degree+1)
                         +mass_second[i]*(d*radius).exp()*(d*radius)**(degree+1))
        tail/=q(math.factorial(degree+1))*v
        return polynomial,tail
    trials=[]
    for radius in ['1/100','1/20','1/10','1/5','1/4','1/3','1/2','3/4','1']:
        polynomial,tail=bound(q(radius));total=polynomial+tail
        passed=bool(total<center)
        trials.append(dict(radius=radius,taylor_part_upper_enclosure=polynomial.str(40),
            remainder_upper_enclosure=tail.str(40),total_variation_upper_enclosure=total.str(40),
            projected_residual_lower_enclosure=(center-total).str(40),certified_no_122_equation_root=passed))
        print(radius,passed,'variation',total.str(12),'center',center.str(12),flush=True)
    passed=[t for t in trials if t['certified_no_122_equation_root']]
    assert passed
    result=dict(precision_bits=ctx.prec,taylor_degree=degree,
        source_integer_csv_sha256=CSV_HASH,source_sample_manifest_sha256=SAMPLE_HASH,
        script_sha256=digest(OUT/'obstruction.py'),model_sha256=digest(OUT/'model.py'),
        extra_point=EXTRA,projected_center_residual_interval=center.str(50),
        zero_first_derivative_identity=True,
        coefficient_sum_upper_enclosure=[c.str(40) for c in coefficient_sum],trial=trials,
        strongest_tested_certified_radius=passed[-1]['radius'],
        scope='No simultaneous solution of the old121 and the specified extra full-S equation when each original bulk mass is redistributed at the same spin into arbitrary positive descendants within the stated radius of its original energy, conserving each original mass. The fixed pin and vacuum are unchanged. No global infeasibility claim.')
    (OUT/'obstruction.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':main()
