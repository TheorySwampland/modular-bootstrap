"""Certify that the saved finite spectra cannot be extended by positive atoms.

Run with uv run --with python-flint==0.9.0 <this-file>.
Only files beside this script are written.
"""

import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from flint import arb, ctx


ROOT = Path(__file__).resolve().parent
INPUT = ROOT.parent / "direct-primal-numerics"
ctx.prec = 4096


def ball(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def certify(a_text):
    a = Fraction(a_text)
    gap = a / 5
    csv_path = INPUT / ("a-" + a_text.replace(".", "_") + "-integer.csv")
    with csv_path.open() as source:
        states = [
            (Fraction(row["energy"]), int(row["abs_spin"]), int(row["integer_multiplicity_each_sign"]))
            for row in csv.DictReader(source)
        ]
    assert all(n > 0 and e >= gap and e >= j >= 0 for e, j, n in states)
    pi = arb.pi()

    def primary(y):
        y = ball(y)
        return sum(
            ((-2 * pi * y * ball(e)).exp() * n * (2 if j else 1) for e, j, n in states),
            arb(0),
        )

    def value(y):
        temperature = ball(y)
        root = temperature.sqrt()
        vacuum = root * (2 * pi * ball(a) * temperature).exp() * (1 - (-2 * pi * temperature).exp()) ** 2
        return vacuum + root * primary(y)

    checks = []
    for t in (3, 5):
        residual = value(t) - value(Fraction(1, t))
        q_gap = t * (-2 * pi * ball(gap) * ball(Fraction(t) - Fraction(1, t))).exp()
        assert q_gap < 1
        assert residual < 0, (a, t, residual)
        # If a signed adjustment lambda_plus-lambda_minus completes crossing,
        # B_t(lambda_minus) >= -R(it), while B_t(lambda_minus) <= P_minus(1/t)/sqrt(t).
        removed_thermal_lower = -residual * arb(t).sqrt()
        removed_fraction_lower = removed_thermal_lower / primary(Fraction(1, t))
        if t == 5:
            assert removed_fraction_lower > arb("0.9999999")
        checks.append({
            "thermal_height": t,
            "residual_interval": residual.str(60),
            "q_gap_interval": q_gap.str(30),
            "strictly_negative_residual": True,
            "q_gap_lt_one": True,
            "required_removed_P_one_over_t_lower_interval": removed_thermal_lower.str(60),
            "required_removed_fraction_of_current_P_one_over_t_lower_interval": removed_fraction_lower.str(60),
        })
    return {
        "a": str(a),
        "gap": str(gap),
        "precision_bits": ctx.prec,
        "integer_csv_sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest(),
        "no_positive_extension_with_support_E_ge_gap": True,
        "check": checks,
    }


if __name__ == "__main__":
    result = [certify(a) for a in ("30.0", "30.125")]
    (ROOT / "tail-completion-certificate.json").write_text(json.dumps(result, indent=2) + "\n")
    for item in result:
        for check in item["check"]:
            print(item["a"], check["thermal_height"], check["residual_interval"])
