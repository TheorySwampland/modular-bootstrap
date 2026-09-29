"""Finite positive-real-weight FULL-S diagnostic, not a spectrum construction.
Run: uv run --with numpy --with scipy --with mpmath python <this-file>
"""
from __future__ import annotations
import csv
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import mpmath as mp

OUT = Path(__file__).resolve().parent
KAPPA = .2
THERMAL = [1.08, 1.2, 1.45, 1.8, 2.3, 3., 4.2, 6.]
OFFAXIS = [(x, y) for y in (1.2, 1.8, 2.5, 3.5) for x in (.125, .25)]
OFFAXIS += [(.375, 2.5), (.5, 3.5)]
SAMPLE = [complex(0., y) for y in THERMAL] + [complex(x, y) for x, y in OFFAXIS]
HOLDOUT = [complex(0., y) for y in (1.12, 1.32, 1.6, 2., 2.6, 3.5, 5., 7.)]
HOLDOUT += [complex(x, y) for x, y in ((.1875, 1.4), (.3, 2.2), (.375, 3.), (.5, 1.2), (.2, 4.))]

def nodes(a):
    g = KAPPA * a
    energy = np.unique(np.r_[g, np.arange(np.ceil(g*4)/4, 40.0001, .25), np.arange(41., 100.0001, 1.), np.arange(102., 500.0001, 2.), np.arange(504., 1600.0001, 4.)])
    pairs = [(e, j) for e in energy for j in range(min(int(np.floor(e+1e-10)), 100)+1)]
    arr = np.array(pairs, dtype=float)
    return arr[:, 0], arr[:, 1]

def vacuum_scaled(a, z, row_log):
    return np.sqrt(z.imag) * np.exp(2*np.pi*a*z.imag-row_log) * abs(1-np.exp(2j*np.pi*z))**2

def row(a, z, energy, spin):
    sz = -1/z
    row_log = 2*np.pi*a/min(z.imag, sz.imag)
    col_log = 4*np.pi*np.sqrt(a*energy)
    one = np.sqrt(z.imag) * np.exp(col_log-2*np.pi*z.imag*energy-row_log) * np.cos(2*np.pi*z.real*spin)
    two = np.sqrt(sz.imag) * np.exp(col_log-2*np.pi*sz.imag*energy-row_log) * np.cos(2*np.pi*sz.real*spin)
    g = KAPPA*a
    pin = np.sqrt(z.imag)*np.exp(-2*np.pi*z.imag*g-row_log)-np.sqrt(sz.imag)*np.exp(-2*np.pi*sz.imag*g-row_log)
    vacuum = vacuum_scaled(a,z,row_log)-vacuum_scaled(a,sz,row_log)
    return one-two, -vacuum-pin, row_log, pin, vacuum

def mp_check(a, z, energy, spin, weight, digits=100):
    # Reconstruct the actual float optimizer exactly enough to expose cancellation;
    # include the unit scalar pin even if double precision underflowed in the LP.
    mp.mp.dps = digits
    am = mp.mpf(str(a)); g = mp.mpf(str(KAPPA))*am
    zm = mp.mpc(str(z.real), str(z.imag)); sz = -1/zm
    rowlog = 2*mp.pi*am/min(zm.imag, sz.imag)
    def phi(w,e,j):
        return mp.sqrt(w.imag)*mp.exp(-2*mp.pi*w.imag*e)*mp.cos(2*mp.pi*w.real*j)
    def vac(w):
        return mp.sqrt(w.imag)*mp.exp(2*mp.pi*am*w.imag)*abs(1-mp.exp(2j*mp.pi*w))**2
    v1=vac(zm); v2=vac(sz)
    difference=v1-v2+phi(zm,g,0)-phi(sz,g,0)
    for e,j,u in zip(energy,spin,weight):
        em=mp.mpf(float(e)); um=mp.mpf(float(u))
        d=um*mp.exp(4*mp.pi*mp.sqrt(am*em))
        difference += d*(phi(zm,em,int(j))-phi(sz,em,int(j)))
    norm=max(abs(v1),abs(v2))
    def log10(x):
        return float(mp.log10(abs(x))) if x else None
    return dict(x=z.real,y=z.imag, scaled_residual_log10=log10(difference*mp.exp(-rowlog)), vacuum_relative_residual_log10=log10(difference/norm), unit_pin_scaled_log10=log10((phi(zm,g,0)-phi(sz,g,0))*mp.exp(-rowlog)), vacuum_scaled_log10=log10(norm*mp.exp(-rowlog)))

def run(a):
    energy, spin = nodes(a)
    rows=[row(a,z,energy,spin) for z in SAMPLE]
    mat=np.array([r[0] for r in rows]); rhs=np.array([r[1] for r in rows])
    # Second equilibration gives every sampled vacuum meaningful error weight.
    # Chosen sample points keep amplification below ~10^6.
    equil=np.maximum(abs(rhs),1e-12)
    eq=mat/equil[:,None]; target=rhs/equil
    fit=linprog(np.zeros(len(energy)), A_eq=eq, b_eq=target, bounds=(0,None), method='highs', options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9, 'ipm_optimality_tolerance':1e-10})
    prefix=f'a-{str(a).replace(".","_")}'
    summary=dict(a=a,kappa=KAPPA,gap=KAPPA*a,success=fit.success,status=int(fit.status),message=fit.message,candidate_count=len(energy),constraint_count=len(SAMPLE),energy_max=float(energy.max()),spin_max=int(spin.max()),thermal_max=max(THERMAL),parity_restricted=True,basis='J>0 column is total weight split equally over +J and -J; J=0 column is scalar weight',row_equilibration_max=float((1/equil).max()))
    if fit.success:
        active=fit.x>0
        ae,aj,au=energy[active],spin[active],fit.x[active]
        logs=np.log10(au)+4*np.pi*np.sqrt(a*ae)/np.log(10)
        summary.update(active_count=int(active.sum()),active_energy_min=float(ae.min()),active_energy_max=float(ae.max()),active_spin_max=int(aj.max()),weight_log10_min=float(logs.min()),weight_log10_max=float(logs.max()),equilibrated_residual_max=float(np.max(abs(eq@fit.x-target))),scaled_residual_max=float(np.max(abs(mat@fit.x-rhs))),min_scaled_weight=float(au.min()),max_scaled_weight=float(au.max()))
        with (OUT/f'{prefix}-active.csv').open('w',newline='') as f:
            writer=csv.writer(f);writer.writerow(['energy','abs_spin','scaled_total_weight','log10_actual_total_weight','log10_weight_each_sign'])
            for e,j,u,ld in zip(ae,aj,au,logs): writer.writerow([repr(float(e)),int(j),repr(float(u)),repr(float(ld)),repr(float(ld-(np.log10(2) if j else 0)))])
        summary['sample_check']=[mp_check(a,z,ae,aj,au) for z in SAMPLE]
        summary['holdout_check']=[mp_check(a,z,ae,aj,au) for z in HOLDOUT]
    (OUT/f'{prefix}-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k not in ('sample_check','holdout_check')},indent=2),flush=True)
    return summary

if __name__=='__main__':
    for a in (30.,30.125):run(a)
