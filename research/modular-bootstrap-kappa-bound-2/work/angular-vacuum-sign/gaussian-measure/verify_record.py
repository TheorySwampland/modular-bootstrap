# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy", "python-flint"]
# ///
"""Independently verify the recorded rational Gaussian certificate."""

import argparse
import json
from pathlib import Path

from flint import arb, ctx
import sympy as sp


parser = argparse.ArgumentParser()
parser.add_argument("record", nargs="?", default="certificate.json")
args = parser.parse_args()
record = json.loads(Path(__file__).with_name(args.record).read_text())
coefficient = {int(n): sp.Rational(a) for n, a in record["coefficient"].items()}
assert all(n % 2 == 1 for n in coefficient)
t = sp.Symbol("t")
polynomial = sp.Poly(sum(a * sp.laguerre(n, t) for n, a in coefficient.items()), t)
threshold = sp.Rational(record["root_upper_threshold"])
assert polynomial.LC() > 0
assert polynomial.eval(threshold) > 0
assert polynomial.count_roots(threshold, sp.oo) == 0
ctx.prec = 384


def ball(value):
    return arb(str(sp.numer(value))) / arb(str(sp.denom(value)))


def value(argument):
    result = arb(0)
    for a in polynomial.all_coeffs():
        result = result * argument + ball(a)
    return result


charge = arb(str(record["A"]))
pi = arb.pi()
vacuum = sum(
    multiplicity * (-2 * pi * shift).exp() * value(4 * pi * (shift - 2 * charge))
    for shift, multiplicity in [(0, 1), (1, -2), (2, 1)]
)
assert vacuum > 0
print(json.dumps({
    "passed": True,
    "A": record["A"],
    "degree": polynomial.degree(),
    "rational_polynomial_positive_on_entire_half_line": True,
    "normalized_complete_vacuum": str(vacuum),
    "scope": "Only this finite charge; no asymptotic kappa improvement."
}, indent=2))
