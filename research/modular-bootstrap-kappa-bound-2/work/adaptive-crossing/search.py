"""Adaptive full-S finite primal search; no exact-modularity inference.

Run with uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0.
"""
from __future__ import annotations

import argparse
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import linprog
from flint import arb, arb_mat, ctx

OUT = Path(__file__).resolve().parent
A = 30
GAP = 6


def point(x, y):
    return (str(Fraction(str(x))), str(Fraction(str(y))))


BASE = [point(0, y) for y in ('1.08', '1.2', '1.45', '1.8', '2.3', '3', '4.2', '6')]
BASE += [point(x, y) for y in ('1.2', '1.8', '2.5', '3.5') for x in ('.125', '.25')]
BASE += [point('.375', '2.5'), point('.5', '3.5')]
OLD_HOLDOUT = [point(0, y) for y in ('1.12', '1.32', '1.6', '2', '2.6', '3.5', '5', '7')]
OLD_HOLDOUT += [point(x, y) for x, y in (('.1875', '1.4'), ('.3', '2.2'), ('.375', '3'), ('.5', '1.2'), ('.2', '4'))]


def nodes(max_energy, max_spin):
    en = np.unique(np.r_[np.arange(6., 40.0001, .25), np.arange(41., 100.0001),
                         np.arange(102., 500.0001, 2), np.arange(504., max_energy + .0001, 4)])
    en = en[en <= max_energy]
    pairs = np.array([(e, j) for e in en for j in range(min(int(e), max_spin) + 1)])
    return pairs[:, 0], pairs[:, 1]


def log_reference(energy, spin, mode):
    if mode == 'spin':
        return 2 * np.pi * np.sqrt(A) * (np.sqrt(energy + spin) + np.sqrt(energy - spin))
    return 4 * np.pi * np.sqrt(A * energy)


def float_row(p, energy, spin, logs):
    x, y = map(lambda z: float(Fraction(z)), p)
    z = complex(x, y)
    sz = -1 / z
    scale = 2 * np.pi * A / min(y, sz.imag)
    def phi(w):
        return np.sqrt(w.imag) * np.exp(logs - 2 * np.pi * w.imag * energy - scale) * np.cos(2 * np.pi * w.real * spin)
    def vac(w):
        return np.sqrt(w.imag) * np.exp(2 * np.pi * A * w.imag - scale) * abs(1 - np.exp(2j * np.pi * w))**2
    def pin(w):
        return np.sqrt(w.imag) * np.exp(-2 * np.pi * w.imag * GAP - scale)
    return phi(z) - phi(sz), -vac(z) + vac(sz) - pin(z) + pin(sz), scale


def q(x):
    f = Fraction(str(x))
    return arb(f.numerator) / f.denominator


def arb_row(p, energy, spin, mode):
    x, y = map(Fraction, p)
    den = x*x + y*y
    sx, sy = -x/den, y/den
    pi = arb.pi()
    scale = 2*pi*A/q(min(y, sy))
    def phi(xx, yy, e, j):
        return q(yy).sqrt() * (-2*pi*q(yy)*q(e)).exp() * (2*pi*q(xx)*j).cos()
    def vac(xx, yy):
        decay = (-2*pi*q(yy)).exp()
        return q(yy).sqrt() * (2*pi*A*q(yy)).exp() * (1 - 2*decay*(2*pi*q(xx)).cos() + decay*decay)
    refs = [2*pi*q(A).sqrt()*((q(e)+j).sqrt()+(q(e)-j).sqrt()) if mode == 'spin' else 4*pi*(q(A)*q(e)).sqrt() for e, j in zip(energy, spin)]
    row = [(ref-scale).exp() * (phi(x,y,e,j)-phi(sx,sy,e,j)) for ref,e,j in zip(refs,energy,spin)]
    rhs = -(vac(x,y)-vac(sx,sy)+phi(x,y,GAP,0)-phi(sx,sy,GAP,0)) * (-scale).exp()
    return row, rhs, refs


def arb_check(p, states):
    x, y = map(Fraction, p)
    den = x*x + y*y
    sx, sy = -x/den, y/den
    pi = arb.pi()
    def value(xx, yy):
        xx, yy = q(xx), q(yy)
        decay = (-2*pi*yy).exp()
        vac = yy.sqrt()*(2*pi*A*yy).exp()*(1-2*decay*(2*pi*xx).cos()+decay*decay)
        total = vac
        for e,j,n in states:
            total += yy.sqrt()*(-2*pi*yy*q(e)).exp()*(2*pi*xx*j).cos()*n*(2 if j else 1)
        return total, vac
    one, v1 = value(x, y)
    two, v2 = value(sx, sy)
    residual = one-two
    assert v1 > 0 and v2 > 0
    relative = residual / v1.max(v2)
    def logarithm(v):
        return float(v.abs_upper().log()/arb(10).log())
    return dict(x=str(x), y=str(y), residual_interval=residual.str(30),
                vacuum_relative_interval=relative.str(30),
                absolute_log10_upper=logarithm(residual), vacuum_relative_log10_upper=logarithm(relative))


def refine(prefix, samples, energy, spin, mode, precision=8192):
    ctx.prec = precision
    rows = [arb_row(p, energy, spin, mode) for p in samples]
    matrix = arb_mat([r[0] for r in rows])
    rhs = arb_mat([[r[1]] for r in rows])
    print(prefix, 'Arb solve', len(samples), 'rows', flush=True)
    refined = matrix.solve(rhs)
    positive = all(refined[i,0] > 0 for i in range(len(energy)))
    result = dict(precision_bits=precision, all_refined_weights_certifiably_positive=positive)
    if not positive:
        result['negative_or_uncertain_index'] = [i for i in range(len(energy)) if not refined[i,0] > 0]
        (OUT/(prefix+'-refinement.json')).write_text(json.dumps(result, indent=2)+'\n')
        return result
    states = [(Fraction(GAP),0,1)]
    for i, (e,j,ref) in enumerate(zip(energy,spin,rows[0][2])):
        weight = refined[i,0] * ref.exp() / (2 if j else 1)
        integer = (weight + arb('.5')).floor().unique_fmpz()
        if integer is None:
            raise ArithmeticError('Insufficient precision to uniquely round multiplicity')
        assert integer > 0
        states.append((Fraction(str(e)),int(j),int(integer)))
    path = OUT/(prefix+'-integer.csv')
    with path.open('w', newline='') as f:
        w=csv.writer(f)
        w.writerow(['energy','abs_spin','integer_multiplicity_each_sign'])
        w.writerows(states)
    checks = [arb_check(p,states) for p in samples]
    result.update(integer_csv_sha256=hashlib.sha256(path.read_bytes()).hexdigest(), sample=checks,
                  fitted_absolute_log10_max=max(c['absolute_log10_upper'] for c in checks),
                  support_size=sum(2 if j else 1 for e,j,n in states),
                  multiplicity_digits_max=max(len(str(n)) for e,j,n in states))
    (OUT/(prefix+'-refinement.json')).write_text(json.dumps(result,indent=2)+'\n')
    return result


def dense_check(prefix, energy, spin, logs, weight, samples, local=False):
    # Deliberately shifted grid: none of these y coordinates belongs to BASE.
    if local:
        grid = [point(Fraction(2*i+1,320), Fraction(1401+10*k,1600)) for k in range(40) for i in range(20)]
    else:
        grid = [point(Fraction(i,40), Fraction(217+20*k,200)) for k in range(50) for i in range(21)]
    grid = [p for p in grid if p not in samples]
    residual=[]
    for p in grid:
        row,b,scale=float_row(p,energy,spin,logs)
        r=float(row@weight-b)
        # Vacuum normalization uses logs, so very small off-axis targets stay visible.
        x,y=map(lambda z:float(Fraction(z)),p)
        def vl(xx,yy):
            return .5*np.log(yy)+2*np.pi*A*yy+2*np.log(abs(1-np.exp(2j*np.pi*complex(xx,yy))))
        den=x*x+y*y
        normlog=max(vl(x,y),vl(-x/den,y/den))
        rlog=np.log10(abs(r))+ (scale-normlog)/np.log(10) if r else -np.inf
        residual.append(dict(x=p[0],y=p[1],vacuum_relative_log10=float(rlog)))
    residual.sort(key=lambda p:p['vacuum_relative_log10'],reverse=True)
    (OUT/(prefix+'-holdout.json')).write_text(json.dumps(residual,indent=2)+'\n')
    return residual


def run(args):
    if args.manifest:
        samples=[tuple(p) for p in json.loads(Path(args.manifest).read_text())]
    else:
        samples=BASE + OLD_HOLDOUT
    assert len(samples)==len(set(samples))
    prefix=args.name
    (OUT/(prefix+'-sample.json')).write_text(json.dumps(samples,indent=2)+'\n')
    energy,spin=nodes(args.energy,args.spin)
    logs=log_reference(energy,spin,args.reference)
    rows=[float_row(p,energy,spin,logs) for p in samples]
    mat=np.array([r[0] for r in rows]);rhs=np.array([r[1] for r in rows])
    # Every row is retained. A floor limits matrix dynamic range; tiny RHS rows
    # are repaired at high precision on the final active basis, never certified by LP.
    equil=np.maximum(abs(rhs),args.floor)
    eq=mat/equil[:,None];target=rhs/equil
    start=time.monotonic()
    objective=np.ones(len(energy)) if args.objective=='mass' else np.zeros(len(energy))
    fit=linprog(objective,A_eq=eq,b_eq=target,bounds=(0,None),method='highs-ds',
                options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9,
                         'time_limit':args.timeout})
    result=dict(a=A,kappa='1/5',gap=GAP,success=bool(fit.success),message=fit.message,
                row_count=len(samples),column_count=len(energy),reference=args.reference,
                objective=args.objective,equilibration_floor=args.floor,elapsed_seconds=time.monotonic()-start)
    print(prefix,json.dumps(result),flush=True)
    if fit.success:
        active=fit.x>0
        ae,aj,au=energy[active],spin[active].astype(int),fit.x[active]
        al=logs[active]
        with (OUT/(prefix+'-active.csv')).open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['energy','abs_spin','scaled_weight'])
            w.writerows(zip(ae,aj,au))
        result.update(active_count=int(active.sum()),active_energy_min=float(ae.min()),
                      active_energy_max=float(ae.max()),active_spin_max=int(aj.max()),
                      equilibrated_residual_max=float(np.max(abs(eq@fit.x-target))))
        holdout=dense_check(prefix,ae,aj,al,au,samples,args.local)
        result['dense_holdout_worst']=holdout[0]
        result['dense_holdout_count']=len(holdout)
        print('active',len(ae),'holdout worst',holdout[0],flush=True)
        if args.refine and len(ae)==len(samples):
            result['refinement']=refine(prefix,samples,ae,aj,args.reference)
            print('refined',result['refinement'].get('fitted_absolute_log10_max'),flush=True)
    (OUT/(prefix+'-summary.json')).write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--name',required=True)
    parser.add_argument('--manifest')
    parser.add_argument('--energy',type=int,default=2000)
    parser.add_argument('--spin',type=int,default=140)
    parser.add_argument('--reference',choices=['spin','scalar'],default='spin')
    parser.add_argument('--objective',choices=['mass','zero'],default='mass')
    parser.add_argument('--floor',type=float,default=1e-4)
    parser.add_argument('--timeout',type=float,default=120)
    parser.add_argument('--refine',action='store_true')
    parser.add_argument('--local',action='store_true')
    run(parser.parse_args())
