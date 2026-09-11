#!/usr/bin/env python3
"""Finite sampled full-S polynomial diagnostic; never a certificate."""
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"
import argparse
import json
import math
import resource
import sys
import time
import warnings
from decimal import Decimal, localcontext
from pathlib import Path
import numpy as np
import scipy
from scipy.linalg import svd
from scipy.optimize import linprog, minimize_scalar

PI = "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647"


def decimal_diagnostic(c, degree, pair, coefficient, locations):
    """Independent real-polynomial evaluation of rounded coefficients."""
    with localcontext() as ctx:
        ctx.prec = 100
        pi = Decimal(PI)
        half = Decimal("0.5")
        lag = [[Decimal(1)], [half,-2*pi]]
        for n in range(1,degree):
            value = []
            for k in range(n+2):
                current = lag[n][k] if k <= n else Decimal(0)
                previous = lag[n-1][k] if k < n else Decimal(0)
                shifted = lag[n][k-1] if k else Decimal(0)
                value.append(((2*n+half)*current-2*pi*shifted-(n-half)*previous)/(n+1))
            lag.append(value)
        weights = [Decimal(str(w)) for w in coefficient]
        def row(energy,spin):
            e,j = Decimal(str(energy)),Decimal(str(spin))
            powers = [Decimal(1)]
            for _ in range(degree):
                powers.append(powers[-1]*j*j)
            traces = [Decimal(2),2*e]
            for _ in range(1,degree):
                traces.append(2*e*traces[-1]-j*j*traces[-2])
            return [sum(lag[p][i]*lag[q][k]*powers[min(i,k)]*traces[abs(i-k)]/2
                        for i in range(p+1) for k in range(q+1)) for p,q in pair]
        a = (Decimal(str(c))-1)/12
        q = (-2*pi).exp()
        vacuum_rows = [row(-a,0),row(1-a,1),row(2-a,0)]
        vacuum = [vacuum_rows[0][i]-2*q*vacuum_rows[1][i]+q*q*vacuum_rows[2][i] for i in range(len(pair))]
        terms = [v*w for v,w in zip(vacuum,weights)]
        out = {"precision":100,"method":"Real polynomial recurrence using z+ + z− = 2E and z+ z− = J²; rounded stored coefficients, not interval arithmetic.",
               "vacuum_action":str(sum(terms)),"vacuum_cancellation_ratio":str(sum(terms)/max(sum(abs(t) for t in terms),Decimal("1e-300"))),
               "point":[]}
        for energy,spin in locations:
            terms = [v*w for v,w in zip(row(energy,spin),weights)]
            out["point"].append({"energy":str(energy),"spin":int(spin),"action":str(sum(terms)),
                                 "cancellation_ratio":str(sum(terms)/max(sum(abs(t) for t in terms),Decimal("1e-300")))})
        return out


def pairs(degree):
    return [(p, total-p) for total in range(1, degree+1, 2) for p in range((total+1)//2)]


def basis(locations, degree, pair):
    energy, spin = np.asarray(locations, dtype=float).T
    root = np.sqrt((energy*energy-spin*spin).astype(complex))
    plus, minus = 2*math.pi*(energy+root), 2*math.pi*(energy-root)
    def table(z):
        value = [np.ones(len(z), dtype=complex), 0.5-z]
        for n in range(1, degree):
            value.append(((2*n+0.5-z)*value[-1]-(n-0.5)*value[-2])/(n+1))
        return np.asarray(value)
    lp, lm = table(plus), table(minus)
    first = np.asarray([lp[p]*lm[q] for p,q in pair]).T
    second = np.asarray([lp[q]*lm[p] for p,q in pair]).T
    value = (first+second)/2
    if np.max(np.abs(value.imag)/(1+np.abs(first)+np.abs(second))) > 1e-10:
        raise ArithmeticError("Symmetric basis lost reality")
    return value.real


def grid(c, e0, cutoff, count, fresh=False):
    a = (c-1)/12
    out = []
    phase = 0.37 if fresh else 0.0
    for spin in range(math.floor(cutoff+a)+1):
        low = max(e0, spin-a+1e-7)
        if low > cutoff:
            continue
        x = (np.arange(count)+phase)/(count-1+2*phase)
        x = np.clip(x, 0, 1)
        weights = (1-np.cos(math.pi*x))/2
        out.extend((float(low+(cutoff-low)*w), spin) for w in weights)
        if not fresh:
            out.extend([(low,spin), (min(cutoff,low+1e-3),spin)])
    for energy in np.geomspace(cutoff, (40 if fresh else 10)*cutoff, 18):
        maximum = math.ceil(energy+a)-1
        fractions = np.linspace(0,1,43 if fresh else 25)
        out.extend((float(energy),int(round(w*maximum))) for w in fractions)
        out.extend((float(energy),max(0,maximum-j)) for j in range(4))
    return np.unique(np.asarray(out,dtype=float),axis=0)


def main(args):
    begin = time.monotonic()
    c, degree = args.c, args.degree
    if c <= 1 or not 1 <= degree <= 25 or args.epsilon <= 0:
        raise ValueError("Require c>1, 1<=degree<=25, and epsilon>0 for this bounded diagnostic.")
    a = (c-1)/12
    e0 = args.epsilon*c+1/12
    cutoff = max(6*a, 3*degree)
    if e0 > cutoff:
        raise ValueError("The gap exceeds the bounded training cutoff; reduce epsilon or raise degree within the permitted range.")
    pair = pairs(degree)
    train = grid(c,e0,cutoff,29)
    if len(train)*len(pair) > 500000:
        raise ValueError("This bounded diagnostic permits at most 500000 training entries.")
    raw = basis(train,degree,pair)
    q = math.exp(-2*math.pi)
    vacparts = basis([(-a,0),(1-a,1),(2-a,0)],degree,pair)
    vacuum = vacparts[0]-2*q*vacparts[1]+q*q*vacparts[2]
    rownorm = np.linalg.norm(raw,axis=1)
    unit = raw/rownorm[:,None]
    vacnorm = np.linalg.norm(vacuum)
    vacunit = vacuum/vacnorm
    scale = np.maximum(np.max(np.abs(unit),axis=0),np.abs(vacunit))
    scale = np.maximum(scale,1e-100)
    matrix = unit/scale
    objective = vacunit/scale
    augmented = np.vstack((matrix/math.sqrt(len(train)),objective))
    u,s,vh = svd(augmented,full_matrices=False,check_finite=False,lapack_driver="gesdd")
    keep = s > args.rank_tolerance*s[0]
    transform = vh[keep].T/s[keep]
    stable = matrix@transform
    stablevac = objective@transform
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore",message="Unrecognized options detected")
        result = linprog(-stablevac,A_ub=-stable,b_ub=np.zeros(len(train)),
                         bounds=[(-1,1)]*int(np.sum(keep)),method="highs",
                         options={"threads":1,"time_limit":args.seconds,
                                  "primal_feasibility_tolerance":1e-9,
                                  "dual_feasibility_tolerance":1e-9,
                                  "small_matrix_value":1e-12})
    out = {"warning":"Sampled floating-point full-S polynomial diagnostic, not a positivity certificate or infeasibility proof.",
           "parameter":vars(args)|{"output":str(args.output)},
           "environment":{"numpy":np.__version__,"scipy":scipy.__version__},
           "basis_pair":pair,"basis_count":len(pair),"rank":int(np.sum(keep)),
           "singular_value":s.tolist(),"original_condition":float(s[0]/s[-1]),
           "energy_gap":e0,"dimension_gap":a+e0,"training_point_count":len(train),
           "training_cutoff":cutoff,"training_tail_maximum":10*cutoff,
           "solver_status":int(result.status),"solver_message":result.message}
    if result.success:
        coefficient = transform@result.x/scale
        trainpoly = raw@coefficient
        stablepoly = stable@result.x
        trainratio = trainpoly/np.maximum(np.sum(np.abs(raw*coefficient),axis=1),1e-300)
        def diagnostic(points):
            b = basis(points,degree,pair)
            action = b@coefficient
            total = np.maximum(np.sum(np.abs(b*coefficient),axis=1),1e-300)
            return action/total, action, total
        fresh = grid(c,e0,cutoff,47,True)
        ratio,action,total = diagnostic(fresh)
        worst = np.argsort(ratio)[:12]
        local = []
        for i in worst[:8]:
            energy,spin = fresh[i]
            low = max(e0,spin-a+1e-7,energy-0.07*(1+energy))
            high = energy+0.07*(1+energy)
            opt = minimize_scalar(lambda e:diagnostic([(e,spin)])[0][0],bounds=(low,high),method="bounded",
                                  options={"xatol":1e-10,"maxiter":80})
            local.append({"energy":float(opt.x),"spin":int(spin),"ratio":float(opt.fun)})
        vacaction = float(vacuum@coefficient)
        out.update(coefficient=coefficient.tolist(),
                   stable_vacuum_action=float(stablevac@result.x),
                   reconstructed_normalized_vacuum_action=vacaction/vacnorm,
                   nonzero_solution=bool(np.any(coefficient)),
                   vacuum_cancellation_ratio=vacaction/max(float(np.sum(np.abs(vacuum*coefficient))),1e-300),
                   minimum_training_stable=float(np.min(stablepoly)),
                   minimum_training_reconstructed=float(np.min(trainpoly/rownorm)),
                   minimum_training_cancellation_ratio=float(np.min(trainratio)),
                   training_reconstruction_error=float(np.max(np.abs(trainpoly/rownorm-stablepoly))),
                   validation_point_count=len(fresh),
                   validation_tail_maximum=40*cutoff,
                   worst_validation=[{"energy":float(fresh[i,0]),"spin":int(fresh[i,1]),"ratio":float(ratio[i]),"action":float(action[i])} for i in worst],
                   local_validation=local)
        if np.any(coefficient):
            check_locations = [(local[0]["energy"],local[0]["spin"])]
            check_locations.extend((item["energy"],item["spin"]) for item in local[1:] if item["spin"] != local[0]["spin"])
            check_locations = check_locations[:3]
            out["decimal_check"] = decimal_diagnostic(c,degree,pair,coefficient,check_locations)
    out["elapsed_seconds"] = time.monotonic()-begin
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    out["peak_rss_bytes"] = peak if sys.platform == "darwin" else peak*1024
    print(json.dumps({k:out[k] for k in ("parameter","basis_count","rank","original_condition","training_point_count","solver_status","solver_message","elapsed_seconds","peak_rss_bytes")}))
    if result.success:
        print(json.dumps({k:out[k] for k in ("stable_vacuum_action","nonzero_solution","vacuum_cancellation_ratio","minimum_training_reconstructed","training_reconstruction_error")}
                         | {"worst_local_ratio":min(item["ratio"] for item in local)}))
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--c",type=float,default=48)
    parser.add_argument("--degree",type=int,default=15)
    parser.add_argument("--epsilon",type=float,default=.01)
    parser.add_argument("--rank-tolerance",type=float,default=1e-12)
    parser.add_argument("--seconds",type=float,default=12)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--suite",action="store_true")
    args = parser.parse_args()
    if args.suite:
        cases = []
        for c,degree,epsilon in ((48,3,.1),(48,15,.01),(48,25,.01),(96,15,.01),(96,25,.01)):
            case = argparse.Namespace(**vars(args))
            case.c,case.degree,case.epsilon = c,degree,epsilon
            cases.append(main(case))
        output = {"warning":"Sampled floating-point diagnostics only; no global positivity or infeasibility conclusion.","case":cases}
    else:
        output = main(args)
    args.output.write_text(json.dumps(output,indent=2)+"\n")
