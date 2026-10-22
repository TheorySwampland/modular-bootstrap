"""One directed orbit evaluation for the prescribed inverse shape A=744+i.

No contact solver, earlier producer, parameter scan, or shape retuning is run.
The positive numerator enters only through its proved support and mass bounds.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from flint import acb, acb_poly, arb, ctx

ctx.prec = 256
BASE = Path(__file__).resolve().parent
I = acb(0, 1)
PI = arb.pi()
A = acb(744, 1)
NMAX = arb(1) / 700
LROOT = arb(7380)
UROOT = arb(23300)
YLOW, YHIGH = arb(629) / 1000, arb(16) / 25
VLOW, VHIGH = arb(89718)/100000, arb(4486)/5000
YVAC_LOW = (1-acb(VHIGH)).elliptic_k().real/acb(VHIGH).elliptic_k().real
YVAC_HIGH = (1-acb(VLOW)).elliptic_k().real/acb(VLOW).elliptic_k().real


def enc(x):
    if isinstance(x, acb):
        return {"real": str(x.real), "imag": str(x.imag)}
    return str(x)


def jfun(z):
    s = z * (1 - z)
    return 256 * (1 - s) ** 3 / s**2


def jprime(z):
    s = z * (1 - z)
    return jfun(z) * (-3 / (1 - s) - 2 / s) * (1 - 2*z)


def tau(z):
    return I * (1 - z).elliptic_k() / z.elliptic_k()


def interval_endpoints(values):
    return {
        "lower": str(min(x.lower() for x in values)),
        "upper": str(max(x.upper() for x in values)),
    }


def action_difference(row, other, mu, mass):
    return (-(arb(1)/12 + 2*mass) * (row["log_s"] - other["log_s"])
            - 2*PI*(mu-arb(1)/12)*(row["tau"].imag-other["tau"].imag))


# Every root of j(z)=A is obtained from the exact cubic in s=z(1-z).
cubic = acb_poly([-1, 3, A/256-3, 1])
sroots = cubic.roots(tol=arb(2)**-180, maxprec=512)
zroots = []
for s in sroots:
    root = (1-4*s).sqrt()
    zroots.extend([(1+root)/2, (1-root)/2])
assert len(zroots) == 6
assert all((jfun(z)-A).contains(0) for z in zroots)
upper = []
for z in zroots:
    if z.imag > 0:
        upper.append((z, "A"))
    elif z.imag < 0:
        upper.append((z.conjugate(), "Abar"))
    else:
        raise AssertionError("A root met the real boundary")
assert len(upper) == 6
upper.sort(key=lambda pair: float(pair[0].real.mid()))

rows = []
for index, (z, target) in enumerate(upper):
    s = z*(1-z)
    th = tau(z)
    assert th.imag > 0
    assert th.real > 0 and th.real < 1
    assert not (z.real-arb(1)/2).contains(0)
    # The vacuum deformation cycle winds about a pole exactly when the
    # original vertical boundary and the new horizontal boundary separate it.
    # Store both tests explicitly; their signed difference is the winding.
    left = bool(z.real < arb(1)/2)
    below_all_vacuum = bool(th.imag < YVAC_LOW)
    above_all_vacuum = bool(th.imag > YVAC_HIGH)
    winding_vacuum = (int(left) - int(above_all_vacuum)
                      if below_all_vacuum or above_all_vacuum else None)
    d0 = -(1-2*z)/(12*s) + PI**2/(48*s*z.elliptic_k()**2)
    d1 = -2*(1-2*z)/s + 3*PI**2/(2*s*z.elliptic_k()**2)
    derivative_lower = abs(d0) - NMAX*(abs(d1)+2*abs(jprime(z))/LROOT)
    barnes_bracket_lower = 1 - arb(4)/85*abs(s+2)/abs(s)
    channel_factor_lower = 1 - 1/(256*abs(s))
    gap_values = []
    row_log = abs(s).log()
    for n in [arb(0), NMAX]:
        gap_values.append(
            arb(1)/3*arb(2).log() - row_log/12 - PI*th.imag/12
            + n*(8*arb(2).log()-2*row_log+2*LROOT.log()-6*PI*th.imag)
        )
    # A uniform upper bound on the original positive-base vacuum saddle.
    sv = (arb(449)/500)*(arb(51)/500)
    jv_upper = 256*(1-sv)**3/sv**2
    vacuum_gaps = []
    for n in [arb(0), NMAX]:
        pole_lower = (-(arb(1)/12+2*n)*abs(s).log()
                      -arb(2)/3*arb(2).log()+2*n*LROOT.log()+PI*th.imag/6)
        vacuum_upper = (-(arb(1)/12+2*n)*sv.log()
                        -arb(2)/3*arb(2).log()
                        +2*n*(jv_upper+UROOT).log()+PI*YHIGH/6)
        vacuum_gaps.append(pole_lower-vacuum_upper)
    rows.append({
        "index": index, "z": z, "s": s, "j_value": target,
        "tau": th, "nome": (2*PI*I*th).exp(),
        "log_s": abs(s).log(), "left": left,
        "vacuum_winding": winding_vacuum,
        "endpoint_gap": gap_values, "vacuum_gap": vacuum_gaps,
        "derivative_lower": derivative_lower,
        "barnes_bracket_lower": barnes_bracket_lower,
        "channel_factor_lower": channel_factor_lower,
    })

left_rows = [row for row in rows if row["left"]]
assert len(left_rows) == 3
nmid = NMAX/2
winner = max(left_rows, key=lambda row: float(
    (-(arb(1)/12+2*nmid)*row["log_s"]
     -2*PI*(arb(1)/24+3*nmid)*row["tau"].imag).mid()))
pair_comparisons = []
for other in left_rows:
    if other is winner:
        continue
    values = [action_difference(winner, other, arb(1)/8+3*n, n)
              for n in [arb(0), NMAX]]
    pair_comparisons.append({
        "other_index": other["index"], "endpoint_difference": values,
    })

conditions = {
    "six_isolated_upper_poles": len(rows) == 6,
    "three_primary_windings": len(left_rows) == 3,
    "unique_endpoint_winner": all(
        all(v > 0 for v in comparison["endpoint_difference"])
        for comparison in pair_comparisons),
    "winner_above_cusp": all(v > 0 for v in winner["endpoint_gap"]),
    "winner_stationary_derivative_nonzero": bool(winner["derivative_lower"] > 0),
    "winner_barnes_bracket_nonzero": bool(winner["barnes_bracket_lower"] > 0),
    "winner_complementary_factor_nonzero": bool(winner["channel_factor_lower"] > 0),
    "all_poles_separated_from_actual_vacuum_height_box": all(
        row["vacuum_winding"] is not None for row in rows),
}

output_rows = []
for row in rows:
    output_rows.append({
        "index": row["index"], "j_value": row["j_value"],
        "z": enc(row["z"]), "s": enc(row["s"]),
        "tau": enc(row["tau"]), "nome": enc(row["nome"]),
        "primary_winding": int(row["left"]),
        "vacuum_winding": row["vacuum_winding"],
        "endpoint_gap_uniform": interval_endpoints(row["endpoint_gap"]),
        "vacuum_gap_uniform": interval_endpoints(row["vacuum_gap"]),
        "stationary_derivative_abs_lower": str(row["derivative_lower"].lower()),
        "barnes_bracket_abs_lower": str(row["barnes_bracket_lower"].lower()),
        "complementary_factor_abs_lower": str(row["channel_factor_lower"].lower()),
    })

record = {
    "status": "PASS" if all(conditions.values()) else "INCOMPLETE",
    "precision_bits": ctx.prec, "shape": {"real": 744, "imag": 1},
    "mass_upper": "1/700", "positive_root_real_lower": 8124,
    "positive_root_modulus_upper": 23300,
    "vacuum_height_box": ["629/1000", "16/25"],
    "actual_vacuum_parameter_box": ["89718/100000", "4486/5000"],
    "actual_vacuum_height_box": [str(YVAC_LOW.lower()), str(YVAC_HIGH.upper())],
    "coarse_vacuum_box_avoids_poles": all(
        row["tau"].imag < YLOW or row["tau"].imag > YHIGH for row in rows),
    "conditions": conditions,
    "winner_index": winner["index"],
    "winner_comparison": [
        {"other_index": item["other_index"],
         "endpoint_difference_uniform": interval_endpoints(item["endpoint_difference"])}
        for item in pair_comparisons
    ],
    "pole": output_rows,
    "scope": "One prescribed pole orbit and uniform phase bounds; no old producer or contact solver executed.",
    "execution_note": "Initial execution stopped at a coarse [.629,.64] height-separation assertion. The same fixed-A evaluator was completed with the actual v-box and records the failed coarse condition explicitly; no pole or center was changed.",
    "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(BASE/"compact-pole-residue.json").write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps(record, indent=2))
