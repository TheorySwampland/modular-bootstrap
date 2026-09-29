"""Invertible high-precision full-row preconditioning before LP support search."""
from argparse import ArgumentParser
import csv
from fractions import Fraction
import json
import time

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from flint import arb, arb_mat, ctx
from search import A, GAP, OUT, q, nodes, log_reference, float_row, refine, dense_check


def build(samples, energy, spin, precision):
    ctx.prec=precision
    pi=arb.pi()
    unique_energy=sorted(set(map(str,energy)))
    unique_spin=sorted(set(map(int,spin)))
    ref=[(2*pi*q(A).sqrt()*((q(e)+int(j)).sqrt()+(q(e)-int(j)).sqrt())).exp() for e,j in zip(energy,spin)]
    data=[];right=[]
    for k,p in enumerate(samples):
        x,y=map(Fraction,p);den=x*x+y*y;sx,sy=-x/den,y/den
        scale=2*pi*A/q(min(y,sy))
        def side(xx,yy):
            dec={e:(-2*pi*q(yy)*q(e)-scale).exp()*q(yy).sqrt() for e in unique_energy}
            phase={j:(2*pi*q(xx)*j).cos() for j in unique_spin}
            return dec,phase
        d1,c1=side(x,y);d2,c2=side(sx,sy)
        data.append([refi*(d1[str(e)]*c1[int(j)]-d2[str(e)]*c2[int(j)]) for e,j,refi in zip(energy,spin,ref)])
        def fixed(xx,yy):
            dec=(-2*pi*q(yy)).exp()
            vac=q(yy).sqrt()*(2*pi*A*q(yy)-scale).exp()*(1-2*dec*(2*pi*q(xx)).cos()+dec*dec)
            return vac+q(yy).sqrt()*(-2*pi*q(yy)*GAP-scale).exp()
        right.append(-fixed(x,y)+fixed(sx,sy))
        if k%10==0:print('Arb matrix row',k+1,'/',len(samples),flush=True)
    return data,right


def main(args):
    start=time.monotonic()
    samples=json.loads((OUT/(args.source+'-sample.json')).read_text())
    name=args.name
    (OUT/(name+'-sample.json')).write_text(json.dumps(samples,indent=2)+'\n')
    energy,spin=nodes(args.energy,args.spin)
    spin=spin.astype(int)
    logs=log_reference(energy,spin,'spin')
    rows=[float_row(p,energy,spin,logs) for p in samples]
    matrix=np.array([r[0] for r in rows])
    equil=np.maximum(abs(np.array([r[1] for r in rows])),1e-4)
    # Pivoted QR chooses a candidate square basis. No small direction is removed.
    _,diag,pivot=qr(matrix/equil[:,None],mode='economic',pivoting=True)
    pivot=pivot[:len(samples)]
    print('Selected basis, float smallest QR diagonal',float(abs(np.diag(diag)).min()),flush=True)
    data,rhs=build(samples,energy,spin,args.precision)
    basis=arb_mat([[row[j] for j in pivot] for row in data])
    augmented=arb_mat([row+[b] for row,b in zip(data,rhs)])
    print('Arb complete row precondition',len(samples),len(energy),flush=True)
    transformed=basis.solve(augmented)
    eq=np.array([[float(transformed[i,j]) for j in range(len(energy))] for i in range(len(samples))])
    target=np.array([float(transformed[i,len(energy)]) for i in range(len(samples))])
    if getattr(args,'save_matrix',False):
        np.savez_compressed(OUT/(name+'-preconditioned.npz'),matrix=eq,rhs=target,energy=energy,spin=spin,pivot=pivot)
    print('Precondition max',abs(eq).max(),'rhs max',abs(target).max(),'elapsed',time.monotonic()-start,flush=True)
    fit=linprog(np.ones(len(energy)),A_eq=eq,b_eq=target,bounds=(0,None),method='highs-ds',
                options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9,'time_limit':120})
    result=dict(success=bool(fit.success),message=fit.message,row_count=len(samples),column_count=len(energy),
        precision_bits=args.precision,basis_column_index=pivot.tolist(),largest_transformed_coefficient=float(abs(eq).max()),
        precondition_source=args.source,elapsed_seconds=time.monotonic()-start)
    print(name,result['success'],fit.message,flush=True)
    if fit.success:
        active=fit.x>0
        ae,aj,au=energy[active],spin[active],fit.x[active]
        with (OUT/(name+'-active.csv')).open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['energy','abs_spin','scaled_weight']);w.writerows(zip(ae,aj,au))
        result['active_count']=len(ae)
        result['dense_holdout_worst']=dense_check(name,ae,aj,logs[active],au,samples,True)[0]
        print('active',len(ae),'worst',result['dense_holdout_worst'],flush=True)
        if len(ae)==len(samples):result['refinement']=refine(name,samples,ae,aj,'spin')
    (OUT/(name+'-summary.json')).write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--source',required=True);parser.add_argument('--name',required=True)
    parser.add_argument('--energy',type=int,default=400);parser.add_argument('--spin',type=int,default=70)
    parser.add_argument('--precision',type=int,default=512)
    parser.add_argument('--save-matrix',action='store_true')
    main(parser.parse_args())
