"""Directed scalar certificate for the matched ideal angular problem.

This is an ideal conformal primary problem, not a spectral bound and not a
full-modular certificate. The primal/dual identities are in arc-variation.md.
"""
from __future__ import annotations
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
from flint import arb, acb, ctx

ctx.prec = 256
started = time.monotonic()
BASE = Path(__file__).resolve().parent


def a(q):
    if isinstance(q, Q):
        return arb(q.numerator)/q.denominator
    return arb(q)


def KE(m):
    z = acb(m)
    k, e = z.elliptic_k(), z.elliptic_e()
    assert k.imag.is_zero() and e.imag.is_zero()
    return k.real, e.real


def parameter(v):
    Kv = KE(v)[0]
    Kw = KE(1-v)[0]
    r = (-arb.pi()*Kv/Kw).exp()
    return (4*(2*v-1)*Kw**2/arb.pi()**2,
            a(1)/24-arb.pi()**2/(48*(2*v-1)*Kv**2),
            r/(arb.pi()*(1+r)**2),
            (1+(Kw/Kv)**2)/12)


def dual(m):
    K, E = KE(m)
    return 1/m.sqrt()-1, (E-(1-m)*K)/m.sqrt(), K, E


def solve_m(v, width=Q(1,10**48)):
    kappa, b, L, mu = parameter(v)
    lo, hi = Q(31,100), Q(313,1000)
    for edge, sign in [(lo, -1), (hi, 1)]:
        M, c, _, _ = dual(a(edge))
        assert sign*(kappa-M-48*L*c) > 0
    while hi-lo > width:
        mid = (lo+hi)/2
        M, c, _, _ = dual(a(mid))
        value = kappa-M-48*L*c
        if value > 0:
            hi = mid
        elif value < 0:
            lo = mid
        else:
            raise ArithmeticError("Increase scalar precision")
    m = a(lo).union(a(hi))
    M, c, K, E = dual(m)
    return {"m": m, "m_bracket": [lo,hi], "residual": kappa*b-2*L*c,
            "kappa": kappa, "b": b, "L": L, "mu": mu,
            "M": M, "c": c, "K": K, "E": E}


vlo, vhi = Q(897,1000), Q(8973,10000)
assert solve_m(a(vlo))["residual"] < 0
assert solve_m(a(vhi))["residual"] > 0
while vhi-vlo > Q(1,10**35):
    mid = (vlo+vhi)/2
    value = solve_m(a(mid))["residual"]
    if value > 0:
        vhi = mid
    elif value < 0:
        vlo = mid
    else:
        raise ArithmeticError("Increase mass-root precision")

left, right = solve_m(a(vlo)), solve_m(a(vhi))
assert left["residual"] < 0 < right["residual"]
v = a(vlo).union(a(vhi))
# m(v) is decreasing, by the monotonicity proved in the note.
m = right["m"].union(left["m"])
kappa,b,L,mu = parameter(v)
M,c,K,E = dual(m)
q_m_numerator = 1-48*L*(K-E)
assert q_m_numerator > 0
assert 0 < m < 1 and 0 < c and 0 < M
n = (K-E)/arb.pi()
A = arb.pi()*L
budget_denominator = 1-48*A*n
assert budget_denominator > 0
Qscale = 2*A/budget_denominator
N = Qscale*n
central = Qscale*m.sqrt()*K/arb.pi()
primal_reward = central-(kappa+1)*N
primal_net = Qscale/A-48*N
assert (primal_net-2).contains(0)
assert (primal_reward-kappa*b).contains(0)
assert mu > a(Q(11631462,10**8))
assert mu < a(Q(11631463,10**8))
result = {
    "status": "PASS_IDEAL_MODEL_ONLY",
    "scope": __doc__.strip(),
    "vacuum_parameter_bracket": list(map(str,[vlo,vhi])),
    "m_bracket": [str(right["m_bracket"][0]), str(left["m_bracket"][1])],
    "v": str(v), "m": str(m), "reflected_coefficient": str(mu),
    "coefficient_decimal_bracket": ["0.11631462","0.11631463"],
    "residual_at_v_lower": str(left["residual"]),
    "residual_at_v_upper": str(right["residual"]),
    "dual_cap": str(M), "dual_cost": str(c),
    "kappa": str(kappa), "b": str(b), "L": str(L),
    "mass_equation_derivative_numerator": str(q_m_numerator),
    "primal_external_scale": str(Qscale), "primal_mass": str(N),
    "primal_net_cost": str(primal_net), "primal_reward": str(primal_reward),
    "full_modular_correction_included": False,
    "spectral_bound_claimed": False,
    "precision_bits": ctx.prec,
    "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "seconds": time.monotonic()-started,
}
(BASE/"arc-variation-scalar.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k not in ["scope"]},indent=2))
