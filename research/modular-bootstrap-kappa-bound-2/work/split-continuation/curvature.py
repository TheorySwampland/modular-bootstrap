"""Rigorous split-curvature scan over the exact 121-equation root cube."""
import json
from flint import arb,arb_mat,ctx
from model import OUT,EXTRA,CSV_HASH,SAMPLE_HASH,load,q,System,maximum,digest


def main():
    ctx.prec=1024
    states,samples=load()
    root_certificate=OUT.parent/'nonlinear-crossing'/'certificate.json'
    source=json.loads(root_certificate.read_text())
    assert source['unique_exact_real_energy_root_in_cube']
    assert source['source_integer_csv_sha256']==CSV_HASH
    assert source['source_sample_manifest_sha256']==SAMPLE_HASH
    assert source['equation_count']==source['variable_count']==121
    radius=q(source['energy_radius'])
    energies=[q(e)+arb(0,radius) for e,j,n in states[1:]]
    system=System(states,samples+[EXTRA])
    f,jac,hes=system.evaluate(energies,True)
    old_jac=arb_mat([[jac[i,j] for j in range(121)] for i in range(121)])
    old_hes=arb_mat([[hes[i,j] for j in range(121)] for i in range(121)])
    identity=arb_mat([[1 if i==j else 0 for j in range(121)] for i in range(121)])
    inverse=old_jac.solve(identity,algorithm='precond')
    assert all(inverse[i,j].is_finite() for i in range(121) for j in range(121))
    response=inverse*old_hes
    projected=arb_mat([[jac[121,j] for j in range(121)]])*response
    holdout=system.relative(f[121,0],121)
    assert holdout>0
    result=[]
    for j,(e,spin,n) in enumerate(states[1:]):
        n1=n//2;n2=n-n1
        assert n1>0 and n2>0
        factor=q(n1)*q(n2)/(2*q(n)**2)
        beta=system.relative(factor*(hes[121,j]-projected[0,j]),121)
        descent=bool(beta<0)
        record=dict(bulk_index=j,csv_row_index=j+1,energy=str(e),abs_spin=spin,
                    beta_interval=beta.str(40),certified_descent=descent)
        if descent:
            predicted=(holdout/(-beta)).sqrt()
            correction=maximum((factor*response[k,j]*predicted**2).abs_upper() for k in range(121))
            record.update(quadratic_predicted_split_interval=predicted.str(30),
                          predicted_common_energy_correction_inf_upper=correction.str(30),
                          predicted_split=float(predicted),predicted_correction=float(correction))
        result.append(record)
    negative=sorted([r for r in result if r['certified_descent']],key=lambda r:r['predicted_correction']+r['predicted_split'])
    output=dict(precision_bits=ctx.prec,script_sha256=digest(OUT/'curvature.py'),
        source_integer_csv_sha256=CSV_HASH,source_sample_manifest_sha256=SAMPLE_HASH,
        model_sha256=digest(OUT/'model.py'),source_root_certificate_sha256=digest(root_certificate),
        extra_point=EXTRA,root_radius=source['energy_radius'],
        positive_extra_residual_relative_interval=holdout.str(40),
        certified_descent_count=len(negative),ranked_descent=negative,all_atom=result,
        scope='Certified second-order signs at the exact old root, not existence of a finite-amplitude split satisfying the extra equation.')
    (OUT/'curvature.json').write_text(json.dumps(output,indent=2)+'\n')
    print('Certified negative split curvatures',len(negative),flush=True)
    print(json.dumps(negative[:5],indent=2),flush=True)


if __name__=='__main__':main()
