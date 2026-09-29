# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy", "mpmath", "sympy", "python-flint"]
# ///
"""Exact root isolation and Arb vacuum audit of one finite-charge design."""

import argparse
import json
import math
import sys
from pathlib import Path

from flint import arb, ctx
import sympy as sp

sys.dont_write_bytecode = True
from design import design


parser = argparse.ArgumentParser()
parser.add_argument("--charge", type=float, default=10)
parser.add_argument("--kappa", type=float, default=0.9)
parser.add_argument("--degree", type=int, default=19)
parser.add_argument("--output", default="certificate.json")
args = parser.parse_args()
result = design(args.charge, args.kappa, args.degree)
assert result.get("linear_program_success")
t = sp.Symbol("t")
coefficient = {int(n): sp.Rational(v) for n, v in result["laguerre_coefficient"].items()}
polynomial = sp.Poly(sum(a * sp.laguerre(n, t) for n, a in coefficient.items()), t)
assert polynomial.LC() > 0
interval = polynomial.intervals(eps=sp.Rational(1, 10**20))
largest_upper = max(bound[1] for bound, multiplicity in interval)
original_root_upper = largest_upper
threshold = sp.Rational(math.ceil(result["t0"] * 10**9) + 1, 10**9)
original_polynomial = polynomial
repair = None
for power in range(-40, 1):
    epsilon = sp.Rational(10) ** power
    trial = original_polynomial + sp.Poly(epsilon * (t - 1), t)
    if trial.count_roots(threshold, sp.oo) == 0 and trial.eval(threshold) > 0:
        polynomial = trial
        coefficient[1] -= epsilon
        repair = epsilon
        break
assert repair is not None
assert polynomial.count_roots(threshold, sp.oo) == 0
assert polynomial.eval(threshold) > 0

ctx.prec = 384


def ball(q):
    return arb(str(sp.numer(q))) / arb(str(sp.denom(q)))


def evaluate(argument):
    value = arb(0)
    for q in polynomial.all_coeffs():
        value = value * argument + ball(q)
    return value


pi = arb.pi()
vacuum = sum(
    multiplicity * (-2 * pi * shift).exp() * evaluate(4 * pi * (shift - 2 * arb(str(args.charge))))
    for shift, multiplicity in [(0, 1), (1, -2), (2, 1)]
)
assert vacuum > 0
gap = ball(threshold) / (4 * pi)
record = {
    "A": args.charge,
    "degree": polynomial.degree(),
    "coefficient": {str(n): str(a) for n, a in coefficient.items()},
    "repair_coefficient_of_minus_L1": str(repair),
    "original_candidate_largest_real_root_upper": str(original_root_upper),
    "root_upper_threshold": str(threshold),
    "shifted_gap": str(gap),
    "kappa_at_this_charge": str(gap / (2 * arb(str(args.charge)))),
    "normalized_complete_vacuum": str(vacuum),
    "vacuum_normalization": "The omitted common factor exp(4*pi*A) is strictly positive.",
    "real_root_count_above_threshold": 0,
    "exact_primary_sign": "Strictly positive for every real t at or above the rational threshold.",
    "scope": "Only the displayed finite charge; weaker than the established universal bound; no new kappa bound.",
}
destination = Path(__file__).with_name(args.output)
destination.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({key: value for key, value in record.items() if key != "coefficient"}, indent=2))
