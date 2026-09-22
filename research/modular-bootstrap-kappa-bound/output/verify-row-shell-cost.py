#!/usr/bin/env python3
"""Exact finite constants for row-shell-cost.md; no source integration."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import factorial
from pathlib import Path


checks: list[dict[str, str | bool]] = []


def check(name: str, lhs: F, relation: str, rhs: F) -> None:
    passed = {"<": lhs < rhs, ">": lhs > rhs, "=": lhs == rhs}[relation]
    if not passed:
        raise AssertionError(f"{name}: {lhs} {relation} {rhs}")
    checks.append({"name": name, "lhs": str(lhs), "relation": relation,
                   "rhs": str(rhs), "passed": passed})


def exp_lower(x: F) -> F:
    return sum((x**j / factorial(j) for j in range(13)), F(0))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("row-shell-cost-certificate.json"))
    args = parser.parse_args()
    k, al, v, slope = F(1, 10), F(427, 2000), F(499, 2000), F(3, 5)
    pi_lo = F(314159, 100000)
    atan_lo = sum((F((-1)**j, (2*j+1)*5**(2*j+1)) for j in range(8)), F(0))
    check("Machin lower bound", 16*atan_lo-F(4, 239), ">", pi_lo)
    check("pi exceeds three", pi_lo, ">", F(3))
    check("inner shell margin", al-F(17, 80), "=", F(1, 1000))
    check("outer shell margin", F(1, 4)-v, "=", F(1, 2000))
    check("shell width", v-al, "=", F(9, 250))
    check("denominator factor", 1+v+F(1, 100), "<", F(63, 50))
    check("density factor", v/(v-al), "=", F(499, 72))
    check("density factor upper", v/(v-al), "<", F(7))
    check("common numerator constant", 1100*k*7, "=", F(770))

    check("sqrt source below one third", k, "<", F(1, 3)**2)
    product = (al-k)*(v-k)
    check("ordinary product", product, "=", F(67873, 4000000))
    check("ordinary product lower", product, ">", F(1, 64))
    check("ordinary phase derivative bound", F(18)-8*slope, "=", F(66, 5))
    check("sqrt alpha lower for phase", al, ">", F(23, 50)**2)
    check("sqrt upper lower for phase", v, ">", F(49, 100)**2)
    check("sqrt source upper for phase", k, "<", F(8, 25)**2)
    phase_product = (F(23, 50)-F(8, 25))*(F(49, 100)-F(8, 25))
    check("scalar phase product", phase_product, "=", F(119, 5000))
    check("scalar phase product lower", phase_product, ">", F(1, 49))
    check("scalar phase derivative bound", F(12)-7*slope, "=", F(39, 5))

    ep, em, ku = F(559910, 10**6), F(336897, 10**6), F(316228, 10**6)
    check("sqrt alpha plus source lower", ep**2, "<", al+k)
    check("sqrt alpha minus source lower", em**2, "<", al-k)
    check("sqrt source upper for ordinary gap", ku**2, ">", k)
    check("ordinary reserve gap lower", 2*pi_lo*(ep+em-2*ku), ">", F(16609, 10000))
    we = (al+v-2*k)/(v-al)
    check("ordinary extrapolation coordinate", we, "=", F(263, 36))
    re = F(291, 20)
    check("ordinary rho comparison", we, "<", (re+1/re)/2)
    check("ordinary logarithm bound", exp_lower(F(1339, 500)), ">", re)
    check("ordinary final margin", F(16609, 10000)-slope*F(1339, 500), "=", F(541, 10000))
    check("ordinary margin above .054", F(541, 10000), ">", F(27, 500))

    alo, kfine = F(4620606, 10**7), F(3162278, 10**7)
    check("sqrt alpha lower for scalar gap", alo**2, "<", al)
    check("sqrt source upper for scalar gap", kfine**2, ">", k)
    check("scalar reserve gap lower", 4*pi_lo*(alo-kfine), ">", F(733, 400))
    au, vl, kl = F(462061, 10**6), F(499499, 10**6), F(316227, 10**6)
    check("sqrt alpha upper for rho", au**2, ">", al)
    check("sqrt upper lower for rho", vl**2, "<", v)
    check("sqrt source lower for rho", kl**2, "<", k)
    check("rational interval positive", vl, ">", au)
    ws = (au+vl-2*kl)/(vl-au)
    check("scalar extrapolation rational coordinate", ws, "=", F(329106, 37438))
    rs = F(1753, 100)
    check("scalar rho comparison", ws, "<", (rs+1/rs)/2)
    check("scalar logarithm bound", exp_lower(F(358, 125)), ">", rs)
    check("scalar final margin", F(733, 400)-slope*F(358, 125), "=", F(1141, 10000))
    check("scalar margin above .114", F(1141, 10000), ">", F(57, 500))
    check("scalar margin exceeds ordinary", F(1141, 10000), ">", F(541, 10000))

    result = {
        "description": "Exact constants for the wider-shell degree-3a/5 construction",
        "verifier_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "Python standard-library Fraction; no floating-point check",
        "parameters": {"alpha": str(al), "v": str(v), "degree_slope": str(slope)},
        "scope": "Finite arithmetic only; actual-source, phase, and reproduction proofs remain analytic.",
        "new_source_integral_count": 0,
        "exp_positive_sum_degree": 12,
        "strict_row_margin": str(F(541, 10000)),
        "strict_scalar_margin": str(F(1141, 10000)),
        "check_count": len(checks), "checks": checks, "all_passed": True,
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
    print(f"Passed {len(checks)} exact comparisons; wrote {args.output}")


if __name__ == "__main__":
    main()
