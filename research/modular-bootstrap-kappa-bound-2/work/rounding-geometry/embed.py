"""Embed the eight-row bad energy predictor in a positive vacuum fiber.

This is finite thermal crossing only. A positive real background is frozen
while the appended unit blocks are used as the restricted correction reserve.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time
sys.dont_write_bytecode = True

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from flint import arb, arb_mat, ctx

HERE=Path(__file__).resolve().parent


def q(x):
    if isinstance(x,arb):return x
    f=Fraction(str(x));return arb(f.numerator)/f.denominator


def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def vacuum(t):
    return t.sqrt()*(60*arb.pi()*t).exp()*(1-(-2*arb.pi()*t).exp())**2


def kernel(t,e):
    return t.sqrt()*(-2*arb.pi()*t*e).exp()-(-2*arb.pi()*e/t).exp()/t.sqrt()


def derivative(t,e):
    return -2*arb.pi()*t**q('3/2')*(-2*arb.pi()*t*e).exp() \
        +2*arb.pi()*t**q('-3/2')*(-2*arb.pi()*e/t).exp()


def prepare(precision):
    ctx.prec=precision
    m=8;delta=arb(1)/2;step=arb(2).log()/(2*arb.pi());H=80
    nodes=[q('49/80')+((2*i+1)*arb.pi()/(2*m)).cos()/80 for i in range(m)]
    temperatures=[-arb(2).log()/z.log() for z in nodes]
    probe=[H+j*step for j in range(m)]
    return m,delta,temperatures,probe


def matrix(temperatures,energy):
    cols=[];rhs=[];refs=[(4*arb.pi()*(30*q(e)).sqrt()).exp() for e in energy]
    for t in temperatures:
        scale=(-60*arb.pi()*t).exp()
        cols.append([-kernel(t,q(e))*c*scale for e,c in zip(energy,refs)])
        rhs.append((vacuum(t)-vacuum(1/t)+kernel(t,q(6)))*scale)
    return arb_mat(cols),arb_mat([[x] for x in rhs]),refs


def run(precision,output,discover):
    start=time.monotonic()
    m,delta,temperatures,probe=prepare(precision)
    if discover:
        grid=[Fraction(k,2) for k in range(13,301) if k!=160]
        A,b,refs=matrix(temperatures,grid)
        floats=np.array([[float(A[i,j]) for j in range(len(grid))] for i in range(m)])
        _,_,piv=qr(floats,mode='economic',pivoting=True)
        basis=arb_mat([[A[i,int(j)] for j in piv[:m]] for i in range(m)])
        transformed=basis.solve(arb_mat([[A[i,j] for j in range(len(grid))]+[b[i,0]]
                                         for i in range(m)]),algorithm='precond')
        eq=np.array([[float(transformed[i,j]) for j in range(len(grid))] for i in range(m)])
        target=np.array([float(transformed[i,len(grid)]) for i in range(m)])
        cap=arb(2).sqrt()*(vacuum(q(2))-vacuum(q('1/2')))/(1-2*(-18*arb.pi()).exp())
        cost=np.array([float(c*(-arb.pi()*q(e)).exp()/cap) for e,c in zip(grid,refs)])
        fit=linprog(cost,A_eq=eq,b_eq=target,bounds=(0,None),method='highs-ds',
                    options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        assert fit.success,fit.message
        active=[grid[j] for j,v in enumerate(fit.x) if v>0]
        assert len(active)==m,len(active)
        output.mkdir(parents=True,exist_ok=True)
        with (output/'embedding-support.csv').open('w',newline='') as stream:
            writer=csv.writer(stream);writer.writerow(['energy']);writer.writerows((str(e),) for e in active)
    else:
        with (HERE/'embedding-support.csv').open() as stream:
            active=[Fraction(row['energy']) for row in csv.DictReader(stream)]
    assert len(active)==m and all(6<e<80 for e in active)
    A,b,refs=matrix(temperatures,active)
    # Add the real probe weights (3/2,1,...,1) and compensate the background.
    right=[]
    for i,t in enumerate(temperatures):
        scale=(-60*arb.pi()*t).exp()
        addition=sum(kernel(t,e)*(1+delta if j==0 else 1) for j,e in enumerate(probe))
        right.append([b[i,0]+addition*scale])
    u=A.solve(arb_mat(right),algorithm='precond')
    assert all(u[i,0]>0 for i in range(m))
    weights=[u[i,0]*refs[i] for i in range(m)]
    # Independent direct evaluation checks the finite vacuum equations.
    residual=[]
    for t in temperatures:
        val=vacuum(t)-vacuum(1/t)+kernel(t,q(6))
        val+=sum(w*kernel(t,q(e)) for e,w in zip(active,weights))
        val+=sum(kernel(t,e)*(1+delta if j==0 else 1) for j,e in enumerate(probe))
        assert val.contains(0)
        residual.append(val.str(50))
    # Row normalization is exact and nonzero; all corrector masses are one.
    J=arb_mat([[derivative(t,e)/( (-2*arb.pi()*probe[0]/t).exp()/t.sqrt())
                for e in probe] for t in temperatures])
    target=arb_mat([[delta*kernel(t,probe[0])/( (-2*arb.pi()*probe[0]/t).exp()/t.sqrt())]
                    for t in temperatures])
    h=J.solve(target,algorithm='precond')
    assert probe[-1]+h[m-1,0] < 0
    thermal=(-6*arb.pi()).exp()+sum(w*(-arb.pi()*q(e)).exp() for e,w in zip(active,weights))
    thermal+=sum((1+delta if j==0 else 1)*(-arb.pi()*e).exp() for j,e in enumerate(probe))
    cap=arb(2).sqrt()*(vacuum(q(2))-vacuum(q('1/2')))/(1-2*(-18*arb.pi()).exp())
    assert thermal<cap
    output.mkdir(parents=True,exist_ok=True)
    if not discover:
        (output/'embedding-support.csv').write_bytes((HERE/'embedding-support.csv').read_bytes())
    with (output/'embedding-background.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['energy','positive_real_weight_enclosure'])
        writer.writerows((str(e),w.str(80)) for e,w in zip(active,weights))
    result=dict(a='30',gap='6',precision_bits=precision,sample_count=m,
        temperature_definition='q_i=49/80+cos((2i+1)*pi/16)/80; t_i=-log(2)/log(q_i), i=0,...,7',
        probe_definition='E_j=80+j*log(2)/(2*pi), j=0,...,7; weights 3/2,1,...,1; spin zero',
        frozen_background_definition='Unique positive solution of all 8 physical thermal crossing equations after adding the unit gap atom and specified real probe.',
        protected_pin='(E,J,multiplicity)=(6,0,1)',all_primary_spins=0,
        positive_real_background_weights=[w.str(60) for w in weights],
        fitted_residual_enclosures=residual,
        energy_predictor=[h[i,0].str(60) for i in range(m)],
        last_predicted_energy=(probe[-1]+h[m-1,0]).str(60),
        thermal_cap=cap.str(60),thermal_sum=thermal.str(60),thermal_slack=(cap-thermal).str(60),
        thermal_cap_ratio=(thermal/cap).str(60),
        scope='Actual finite vacuum fiber with 8 exact thermal observations and a unit gap pin. After flooring one probe weight, the unique linear correction restricted to 8 unit probe blocks leaves the physical domain. Background remains positive real and frozen. No nonlinear nonexistence or full modularity claim.',
        hash={'embed.py':digest(Path(__file__)),'embedding-support.csv':digest(output/'embedding-support.csv'),
              'embedding-background.csv':digest(output/'embedding-background.csv')},
        elapsed_seconds=time.monotonic()-start)
    (output/'embedding-certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print('support',list(map(str,active)),flush=True)
    print('last predictor',h[m-1,0].str(30),'last predicted energy',result['last_predicted_energy'],flush=True)
    print('thermal/cap',(thermal/cap).str(30),'elapsed',result['elapsed_seconds'],flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--precision',type=int,default=1024)
    p.add_argument('--output-dir',type=Path,default=HERE);p.add_argument('--discover',action='store_true')
    a=p.parse_args();run(a.precision,a.output_dir,a.discover)
