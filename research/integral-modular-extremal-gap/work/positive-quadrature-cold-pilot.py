"""Uncertified scalar canonical Gaussian-error diagnostic for the full cold window."""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
import mpmath as mp
import numpy as np
from scipy.linalg import eigh_tridiagonal

parser = argparse.ArgumentParser()
parser.add_argument('--charge', type=int, required=True)
parser.add_argument('--resolution', type=int, default=96)
parser.add_argument('--dps', type=int, default=150)
parser.add_argument('--output', type=Path)
args = parser.parse_args()
if args.charge <= 2 or args.resolution <= 0 or args.dps < 50:
    parser.error('charge must exceed two, resolution must be positive, and dps must be at least 50')
mp.mp.dps = args.dps
a = mp.mpf(args.charge)
beta = mp.mpf(9)/25
L = mp.mpf(3)/5
n = int(33*args.charge//50)
order = 32
t0 = time.monotonic()
A = mp.pi*a*(1+mp.sqrt(1-2/a))
B = mp.pi*a*(1-mp.sqrt(1-2/a))
scale = 4*mp.pi*a*L

def density(u):
    if u == 0:
        return mp.mpf(0)
    return (mp.exp(4*mp.pi*a*(u-L))
            *mp.expm1(-2*A*u)**2*mp.expm1(-2*B*u)**2/u)

nodes, weights = [], []
h = mp.mpf(1)/args.resolution
cut = mp.power(10, -(args.dps-20))
k = 0
while True:
    t = k*h
    z = mp.pi/2*mp.sinh(t)
    v = mp.tanh(z)
    jac = L*mp.pi/4*mp.cosh(t)/mp.cosh(z)**2*h
    if 1-v < cut:
        break
    signs = [1] if k == 0 else [-1,1]
    for sign in signs:
        u = L*(1+sign*v)/2
        nodes.append(u)
        weights.append(jac*density(u))
    k += 1
total = mp.fsum(weights)
weights = [w/total for w in weights]
print(f'charge={a} n={n} integration_nodes={len(nodes)}', flush=True)

# Positive Stieltjes recursion for the normalized exact canonical scalar weight.
previous = [mp.mpf(0)]*len(nodes)
current = [mp.mpf(1)]*len(nodes)
alpha, off = [], []
previous_beta = mp.mpf(0)
for degree in range(n):
    center = mp.fsum(w*u*p*p for w,u,p in zip(weights,nodes,current))
    alpha.append(center)
    if degree == n-1:
        break
    residual = [(u-center)*p-previous_beta*q
                for u,p,q in zip(nodes,current,previous)]
    norm = mp.sqrt(mp.fsum(w*r*r for w,r in zip(weights,residual)))
    off.append(norm)
    previous, current = current, [r/norm for r in residual]
    previous_beta = norm

def eval_poly(x):
    # p_k are orthonormal for the probability measure, p_0=1.
    p0 = mp.mpf(1); q0 = mp.mpf(0)
    p1 = x-alpha[0]; q1 = mp.mpf(1)
    values = [p0]
    if n == 1:
        return p1, q1, values
    p1 /= off[0]; q1 /= off[0]
    values.append(p1)
    for j in range(1,n):
        pn = (x-alpha[j])*p1-off[j-1]*p0
        qn = p1+(x-alpha[j])*q1-off[j-1]*q0
        if j<n-1:
            pn /= off[j]; qn /= off[j]
            values.append(pn)
        p0,p1 = p1,pn
        q0,q1 = q1,qn
    return p1,q1,values

initial = eigh_tridiagonal(np.array([float(v) for v in alpha]),
                          np.array([float(v) for v in off]),eigvals_only=True)
gnodes, gweights = [], []
for guess in initial:
    x = mp.mpf(float(guess))
    for iteration in range(12):
        value, derivative, _ = eval_poly(x)
        step = value/derivative
        x -= step
        if abs(step)<mp.power(10,-args.dps+15):
            break
    _,_,values = eval_poly(x)
    weight = 1/mp.fsum(v*v for v in values)
    gnodes.append(x);gweights.append(weight)
print('smallest_node='+mp.nstr(gnodes[0],20)+
      ' gauss_mass_error='+mp.nstr(mp.fsum(gweights)-1,5),flush=True)

C = beta*a
Lambda = 4*mp.pi*C
normalizer = mp.besseli(order,Lambda)-mp.besseli(order+1,Lambda)
def window_parts(u):
    s = 1-u*u/beta
    if s <= 0:
        hankel = (2*mp.pi*C)**(order+1)/mp.factorial(order+1)
        compact = mp.mpf(0)
    else:
        z = Lambda*mp.sqrt(s)
        hankel = s**(-mp.mpf(order+1)/2)*mp.besseli(order+1,z)
        compact = s**(mp.mpf(order)/2)*mp.besseli(order,z)
    return hankel/normalizer, compact/normalizer

ih = mp.mpf(0); iff = mp.mpf(0)
for u,w in zip(nodes,weights):
    hv,fv=window_parts(u)
    ih+=w*hv;iff+=w*fv
qh = mp.mpf(0);qf = mp.mpf(0)
for u,w in zip(gnodes,gweights):
    hv,fv=window_parts(u)
    qh+=w*hv;qf+=w*fv
eh,ef=ih-qh,iff-qf
actual=eh-ef
log_mass=scale+mp.log(total)

def rate(v):
    return (log_mass+mp.log(abs(v)))/a+4*mp.pi*beta

result={
    'charge':args.charge,'n':n,'n_over_a':str(mp.mpf(n)/a),
    'order':order,'resolution':args.resolution,'dps':args.dps,
    'integration_nodes':len(nodes),'smallest_node':str(gnodes[0]),
    'gauss_mass_error':str(mp.fsum(gweights)-1),
    'log_canonical_mass':str(log_mass),
    'hankel_error_sign':int(mp.sign(eh)),'compact_error_sign':int(mp.sign(ef)),
    'actual_error_sign':int(mp.sign(actual)),
    'hankel_error_energy_rate':str(rate(eh)),
    'compact_error_energy_rate':str(rate(ef)),
    'actual_error_energy_rate':str(rate(actual)),
    'compact_over_hankel_error':str(ef/eh),
    'actual_relative_error':str(actual/(ih-iff)),
    'hankel_integral_probability':str(ih),'compact_integral_probability':str(iff),
    'hankel_error_probability':str(eh),'compact_error_probability':str(ef),
    'actual_error_probability':str(actual),
    'gauss_nodes':[str(x) for x in gnodes],
    'gauss_probability_weights':[str(w) for w in gweights],
    'elapsed_seconds':time.monotonic()-t0,
    'scope':'Highprecision numerical diagnostic, not an interval or asymptotic certificate.'
}
out=args.output or Path(f'/tmp/canonical_cold_gauss_a{args.charge}_r{args.resolution}_p{args.dps}.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items()
                  if k not in ['gauss_nodes','gauss_probability_weights']},indent=2),flush=True)
