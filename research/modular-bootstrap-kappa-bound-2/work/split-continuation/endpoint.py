"""Certify the finite split at s=1/5 preserves the old121 and strictly improves the extra residual."""
from fractions import Fraction
import csv
import json
import math
from flint import arb,arb_mat,ctx
from model import OUT,EXTRA,CSV_HASH,SAMPLE_HASH,load,q,System,maximum,digest


def main():
    ctx.prec=2048
    original,samples=load();index=85
    branch=OUT/'branch-85.json'
    history=json.loads(branch.read_text())['history']
    record=next(r for r in history if r['separation']=='0.2' and r['status']=='converged')
    common=[Fraction(x) for x in record['common_energy_rational']]
    e,j,n=original[index+1];parent_spin=j;n1=n//2;n2=n-n1
    assert n1>0 and n2>0 and n1+n2==n
    separation=Fraction(1,5);alpha=Fraction(n1,n);beta=Fraction(n2,n)
    states=original.copy();states[index+1]=(e,j,n1);states.append((e,j,n2))
    energy=[q(e) for e in common];energy[index]+=q(beta*separation)
    energy.append(q(common[index]-alpha*separation))
    system=System(states,samples+[EXTRA]);f,jac=system.evaluate(energy)
    common_jac=arb_mat([[jac[i,k]+(jac[i,121] if k==index else 0) for k in range(121)] for i in range(121)])
    identity=arb_mat([[1 if i==k else 0 for k in range(121)] for i in range(121)])
    inverse=common_jac.solve(identity,algorithm='precond')
    step=common_jac.solve(arb_mat([[-f[i,0]] for i in range(121)]),algorithm='precond')
    assert all(inverse[i,k].is_finite() for i in range(121) for k in range(121))
    eta=maximum(step[i,0].abs_upper() for i in range(121))
    exponent=math.ceil(float(eta.log()/arb(10).log())+1)
    radius=Fraction(10)**exponent;r=q(radius)
    hessian=system.hessian_row_sum(energy,r)
    lipschitz=maximum(sum(inverse[i,k].abs_upper()*hessian[k] for k in range(121)) for i in range(121))
    contraction=r*lipschitz
    assert eta+contraction*r<r and contraction<1
    boxed=[en+arb(0,r) for en in energy]
    box_f,_=system.evaluate(boxed)
    relative=system.relative(box_f[121,0],121)
    source=json.loads((OUT/'curvature.json').read_text())
    old_relative=arb(source['positive_extra_residual_relative_interval'])
    assert 0<relative<old_relative
    purity=min((en-q(max(6,j))).lower() for en,(_,j,n) in zip(boxed,states[1:]))
    assert purity>0
    centers=common.copy();centers[index]+=beta*separation;centers.append(common[index]-alpha*separation)
    csvpath=OUT/'split-center.csv'
    with csvpath.open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['energy_center','abs_spin','integer_multiplicity_each_sign','common_energy_coordinate'])
        writer.writerow([6,0,1,'fixed'])
        for k,(center,(_,j,n)) in enumerate(zip(centers,states[1:])):
            writer.writerow([str(center),j,n,index if k==121 else k])
    result=dict(precision_bits=ctx.prec,script_sha256=digest(OUT/'endpoint.py'),model_sha256=digest(OUT/'model.py'),
        source_integer_csv_sha256=CSV_HASH,source_sample_manifest_sha256=SAMPLE_HASH,
        branch_sha256=digest(branch),curvature_sha256=digest(OUT/'curvature.json'),split_center_csv_sha256=digest(csvpath),
        split_bulk_index=index,split_parent_energy=str(e),split_spin=parent_spin,
        original_per_sign_multiplicity=str(original[index+1][2]),
        split_per_sign_multiplicity=[str(n1),str(n2)],fixed_energy_separation=str(separation),
        common_energy_radius=str(radius),common_energy_radius_power_of_ten=exponent,
        newton_step_inf_norm_upper_enclosure=eta.str(40),
        contraction_factor_upper_enclosure=contraction.str(40),image_to_radius_upper_enclosure=((eta+contraction*r)/r).str(40),
        exact_old_121_equation_solution_in_cube=True,unique_common_energy_root_in_cube=True,
        positive_integer_multiplicity_purity_and_exact_gap_preserved=True,minimum_purity_margin_lower_enclosure=purity.str(40),
        exact_thermal_anchor_and_strict_cap=True,
        extra_relative_residual_interval=relative.str(40),old_extra_relative_residual_interval=old_relative.str(40),
        strict_extra_residual_decrease=True,extra_residual_still_positive=True,
        relative_fractional_improvement_interval=((old_relative-relative)/old_relative).str(40),
        maximum_energy_displacement_from_original_rational_center_upper_enclosure=maximum((en-q(original[(k if k<121 else index)+1][0])).abs_upper() for k,en in enumerate(boxed)).str(40),
        scope='A genuine nonzero integer split with exact old121 equations and strict small reduction of the extra residual; it does not solve the122nd equation.')
    (OUT/'endpoint.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Certified fixed split s=1/5, radius10^',exponent,'new extra relative',relative.str(20),flush=True)
    print('Contraction',contraction.str(20),'fractionalimprovement',result['relative_fractional_improvement_interval'],flush=True)
    return result


if __name__=='__main__':main()
