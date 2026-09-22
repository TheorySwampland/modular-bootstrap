#!/usr/bin/env python3
"""Exact finite constants in physical-cost-gram.md; standard library only.

Run: uv run --no-project python -B <path/to/verify-physical-cost-gram.py>
This checks arithmetic, not Gram entries, Bessel functions or operator energy.
"""
from fractions import Fraction as Q
from pathlib import Path
import json


def main():
    checks = []

    def check(name, left, relation, right):
        left, right = Q(left), Q(right)
        passed = {"<": left < right, "<=": left <= right,
                  "==": left == right, ">": left > right}[relation]
        if not passed:
            raise AssertionError(name)
        checks.append({"name": name, "left": str(left), "relation": relation,
                       "right": str(right), "passed": passed})

    check("source_sqrt_lower", Q(79, 250)**2, "<", Q(1, 10))
    check("all_spin_remainder_constant", 512*3*Q(1, 10)**2, "==", Q(384, 25))
    check("dual_remainder_constant", 5000*Q(384, 25), "==", 76800)
    check("cardinal_log_derivative_minimum_degree",
          Q(75, 16)*66+Q(135, 8), "<=", 5*66)
    check("quarter_slope_remainder_rate",
          Q(9, 4)-Q(3, 5)-2*Q(157, 50)*Q(79, 250), "<", -Q(1, 3))
    check("six_twenty_fifths_remainder_rate",
          2*Q(6, 25)*Q(9, 2)-Q(3, 5)-2*Q(157, 50)*Q(79, 250), "<", -Q(2, 5))
    check("weight_log_derivative_rational_part",
          10/(5-Q(1, 5))+1/(1-Q(1, 5)), "==", Q(10, 3))
    check("peak_interval_fits_shell",
          6*(66+1)*(5*66+100+4)*(1+66**2), ">", 2/Q(1, 25))
    result = {
        "format_version": 1,
        "arithmetic": "Python standard-library fractions.Fraction",
        "scope": "Finite rational constants only; the analytic interpolation, Gram norm and source remainder proofs are separate premises",
        "inherited_strict_bounds": ["pi > 157/50", "log(82) < 9/2", "w_min > 3/5"],
        "check_count": len(checks), "all_passed": all(c["passed"] for c in checks),
        "checks": checks
    }
    target = Path(__file__).with_name("physical-cost-gram-certificate.json")
    target.write_text(json.dumps(result, indent=2)+"\n")
    print(f"{len(checks)} exact rational checks passed; wrote {target.name}")


if __name__ == "__main__":
    main()
