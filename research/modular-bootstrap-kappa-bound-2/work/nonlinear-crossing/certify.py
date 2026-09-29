"""Prove an exact finite full-S root by an interval Newton contraction.

The energies are real unknowns; spins and positive integer multiplicities stay
fixed. No exact infinite-spectrum or kappa-bound conclusion follows.
"""
from __future__ import annotations

from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import time

from flint import arb, arb_mat, ctx

OUT=Path(__file__).resolve().parent
INPUT=OUT.parent/'adaptive-crossing'
CSV=INPUT/'adaptivepc121-integer.csv'
MANIFEST=INPUT/'adaptivepc121-sample.json'
EXPECTED_CSV='27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f'
EXPECTED_MANIFEST='7111093982326cf4e709514bae59766b0265f7710bf7d8155ba8036ed7e4f99b'


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def q(value):
    if isinstance(value,arb):return value
    value=Fraction(str(value))
    return arb(value.numerator)/value.denominator


def maximum(values):
    answer=arb(0)
    for value in values:answer=answer.max(value)
    return answer


def coordinates(p):
    x,y=map(Fraction,p);den=x*x+y*y
    return x,y,-x/den,y/den


def fixed_vacuum(x,y):
    pi=arb.pi();x=q(x);y=q(y)
    decay=(-2*pi*y).exp()
    return y.sqrt()*(2*pi*30*y).exp()*(1-2*decay*(2*pi*x).cos()+decay*decay)


def value(x,y,states,displacement=None):
    pi=arb.pi();x=q(x);y=q(y)
    total=fixed_vacuum(x,y)
    for index,(energy,spin,number) in enumerate(states):
        en=q(energy)
        if index and displacement is not None:en+=displacement
        total+=y.sqrt()*(-2*pi*y*en).exp()*(2*pi*x*spin).cos()*number*(2 if spin else 1)
    return total


def form_system(samples,states):
    pi=arb.pi();matrix=[];residual=[];geometry=[]
    for index,p in enumerate(samples):
        x,y,sx,sy=coordinates(p)
        scale=( -2*pi*30/q(min(y,sy)) ).exp()
        f=(value(x,y,states)-value(sx,sy,states))*scale
        row=[]
        for energy,spin,number in states[1:]:
            factor=number*(2 if spin else 1)*scale
            one=q(y).sqrt()*(-2*pi*q(y)*q(energy)).exp()*(2*pi*q(x)*spin).cos()
            two=q(sy).sqrt()*(-2*pi*q(sy)*q(energy)).exp()*(2*pi*q(sx)*spin).cos()
            row.append(factor*2*pi*(-q(y)*one+q(sy)*two))
        matrix.append(row);residual.append([f]);geometry.append((y,sy,scale))
        if index%30==0:print('system row',index+1,'/',len(samples),flush=True)
    return arb_mat(matrix),arb_mat(residual),geometry


def hessian_row_majorant(states,geometry,radius):
    pi=arb.pi();result=[]
    for y,sy,scale in geometry:
        y=q(y);sy=q(sy);bound=arb(0)
        for energy,spin,number in states[1:]:
            lower=q(energy)-radius
            factor=number*(2 if spin else 1)*scale*(2*pi)**2
            bound+=factor*(y**2*y.sqrt()*(-2*pi*y*lower).exp()+sy**2*sy.sqrt()*(-2*pi*sy*lower).exp())
        result.append(bound.abs_upper())
    return result


def box_check(p,states,radius):
    x,y,sx,sy=coordinates(p)
    displacement=arb(0,radius)
    residual=value(x,y,states,displacement)-value(sx,sy,states,displacement)
    denominator=fixed_vacuum(x,y).max(fixed_vacuum(sx,sy))
    return dict(x=str(x),y=str(y),all_energy_box_residual_interval=residual.str(50),
                vacuum_relative_interval=(residual/denominator).str(50),
                excludes_zero=not residual.contains(0))


def main(args):
    start=time.monotonic();ctx.prec=args.precision
    assert digest(CSV)==EXPECTED_CSV and digest(MANIFEST)==EXPECTED_MANIFEST
    with CSV.open() as f:rows=list(csv.DictReader(f))
    states=[(Fraction(row['energy']),int(row['abs_spin']),int(row['integer_multiplicity_each_sign'])) for row in rows]
    samples=json.loads(MANIFEST.read_text())
    assert len(samples)==len(states)-1==121
    assert states[0]==(Fraction(6),0,1)
    assert all(number>0 and spin>=0 and energy>=6 and energy>=abs(spin)
               for energy,spin,number in states)
    assert ('0','2') in map(tuple,samples)
    margin=min(energy-max(Fraction(6),abs(spin)) for energy,spin,number in states[1:])
    jacobian,f0,geometry=form_system(samples,states)
    print('Invert exact-center Jacobian enclosure',flush=True)
    inverse=jacobian.inv()
    step=jacobian.solve(-f0)
    assert all(inverse[i,j].is_finite() for i in range(121) for j in range(121))
    assert all(step[i,0].is_finite() for i in range(121))
    eta=maximum(step[i,0].abs_upper() for i in range(121))
    exponent=math.ceil(float(eta.log()/arb(10).log())+1)
    radius_fraction=Fraction(10)**exponent
    radius=q(radius_fraction)
    assert eta<radius/2 and radius<q(margin)
    print('Newton step upper',eta.str(15),'radius 10^',exponent,flush=True)
    hessian=hessian_row_majorant(states,geometry,radius)
    lipschitz=maximum(sum(inverse[i,k].abs_upper()*hessian[k] for k in range(121)) for i in range(121))
    contraction=radius*lipschitz
    image_radius=eta+contraction*radius
    assert contraction<1 and image_radius<radius
    print('Contraction bound',contraction.str(15),'image/radius',(image_radius/radius).str(15),flush=True)
    # Directly certify cap membership throughout the energy cube as well.
    pi=arb.pi();displacement=arb(0,radius)
    thermal=arb(0)
    for index,(energy,spin,number) in enumerate(states):
        en=q(energy)+(displacement if index else 0)
        thermal+=number*(2 if spin else 1)*(-pi*en).exp()
    qgap=2*(-18*pi).exp()
    cap=q(2).sqrt()*(fixed_vacuum(0,2)-fixed_vacuum(0,Fraction(1,2)))/(1-qgap)
    assert thermal<cap
    holdout=box_check(('63/512','1831/2048'),states,radius)
    assert holdout['excludes_zero']
    result=dict(a='30',kappa='1/5',exact_gap='6',precision_bits=ctx.prec,
        script_sha256=digest(Path(__file__).resolve()),
        source_integer_csv_sha256=digest(CSV),source_sample_manifest_sha256=digest(MANIFEST),
        equation_count=121,variable_count=121,integer_multiplicities_and_spins_unchanged=True,
        center='The 121 bulk rational energies of adaptivepc121-integer.csv, in CSV order.',
        energy_radius=str(radius_fraction),energy_radius_power_of_ten=exponent,
        center_purity_and_gap_margin=str(margin),
        jacobian_nonsingular_certified=True,proof_map='T(E)=E-J(E0)^(-1) f(E)',
        newton_step_inf_norm_upper_enclosure=eta.str(50),
        inverse_hessian_norm_upper_enclosure=lipschitz.str(50),
        contraction_factor_upper_enclosure=contraction.str(50),
        image_radius_upper_enclosure=image_radius.str(50),
        image_radius_divided_by_radius_upper_enclosure=(image_radius/radius).str(50),
        contraction_strictly_below_one=True,image_strictly_inside_energy_cube=True,
        unique_exact_real_energy_root_in_cube=True,purity_and_exact_gap_preserved=True,
        exact_121_full_S_equations=True,exact_T_invariance=True,parity_restricted=True,
        thermal_cap=dict(s='1/2',t='2',eta='0',entire_cube_strictly_below_cap=True,
            primary_thermal_sum_interval=thermal.str(50),cap_interval=cap.str(50),strict_margin_interval=(cap-thermal).str(50)),
        certified_nonzero_holdout_for_entire_cube=holdout,
        first_newton_step_interval=[step[i,0].str(50) for i in range(121)],
        elapsed_seconds=time.monotonic()-start,
        scope='Unique exact solution of these 121 sampled full-S equations with fixed positive integer multiplicities and real energies; not full modularity, an all-stage sequence, or a kappa bound.')
    (OUT/'certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Exact finite root certified; elapsed',result['elapsed_seconds'],flush=True)
    return result


if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--precision',type=int,default=8192)
    main(parser.parse_args())
