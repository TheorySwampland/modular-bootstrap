"""One-dimensional equilibrium diagnostic for the exact angular external field.

No certificate or old producer is executed. The external field is
Q*(1-sqrt(1-x*x)), x=sin(theta/2), with support x*x<=m.
"""
from __future__ import annotations
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.special import ellipk, ellipe, elliprf, elliprj

BASE = Path(__file__).resolve().parent
started = time.monotonic()


def parameter(v):
    Kv, Kw = ellipk(v), ellipk(1-v)
    r = np.exp(-np.pi*Kv/Kw)
    return {"v": v, "mu": (1+(Kw/Kv)**2)/12, "r": r, "t": r*r,
            "kappa": 4*(2*v-1)*Kw*Kw/np.pi**2,
            "b": 1/24-np.pi**2/(48*(2*v-1)*Kv*Kv)}


def ratio(m, v, rho=1.0, modular=False):
    p = parameter(v)
    K, E = ellipk(m), ellipe(m)
    n = (K-E)/np.pi
    if rho == 1:
        poisson = np.sqrt(m)*K/np.pi
    else:
        d = (1-rho)/(2*np.sqrt(rho))
        nn = -m/(d*d)
        Pi = elliprf(0, 1-m, 1) + nn*elliprj(0, 1-m, 1, 1-nn)/3
        poisson = ((1+rho)/(2*np.pi*np.sqrt(rho)) *
                   np.sqrt(d*d+m)*(K-Pi))
    # The positive correction and central-cut allowance are exploratory here.
    error = 22*p["t"]*n+2000e-8 if modular else 0
    reward = poisson-(1+p["kappa"])*n-error
    if reward <= 0:
        return 1e6
    Q = p["kappa"]*p["b"]/reward
    r0 = p["r"]*np.sqrt(rho)
    A0 = r0/(1+r0)**2
    cost = Q*(1/A0-(45 if modular else 48)*n+(45e-8 if modular else 0))
    return float(cost)


def optimum(v, rho=1.0, modular=False):
    result = minimize_scalar(lambda m: ratio(m,v,rho,modular),
                             bounds=(.1,.6), method="bounded",
                             options={"xatol": 2e-13})
    return {"m": float(result.x), "cost": float(result.fun), **parameter(v)}


records = []
for name, rho, modular in [("ideal",1.0,False), ("rho_0999_full_correction",.999,True)]:
    root = brentq(lambda v: optimum(v,rho,modular)["cost"]-2, .8965,.8975,xtol=1e-13)
    records.append({"mode": name, "rho": rho, "modular_majorant_included": modular,
                    "critical": optimum(root,rho,modular),
                    "probe": [optimum(v,rho,modular) for v in [.897,.8971,.89715]]})

result = {"status": "NUMERICAL_ONE_PARAMETER_EQUILIBRIUM_DIAGNOSTIC_ONLY",
          "external_field": "Q*(1-cos(theta/2))", "record": records,
          "seconds": time.monotonic()-started}
(BASE/"arc-variation-search.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
