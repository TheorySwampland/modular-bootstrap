#!/usr/bin/env python3
"""Exact constants for spin-shell-cost.md; no source integration."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import factorial
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("spin-shell-cost-certificate.json"))
    args = parser.parse_args()
    checks: list[dict[str, str | bool]] = []

    def check(name: str, lhs: F, relation: str, rhs: F) -> None:
        passed = {"<": lhs < rhs, ">": lhs > rhs, "=": lhs == rhs}[relation]
        if not passed:
            raise AssertionError(f"{name}: {lhs} {relation} {rhs}")
        checks.append({"name": name, "lhs": str(lhs), "relation": relation,
                       "rhs": str(rhs), "passed": passed})

    kappa, beta, gamma = F(1, 10), F(1, 5), F(1, 4)
    eps, slope = F(1, 10000), F(7, 10)
    alpha0, v0 = beta+eps, gamma-eps
    tmax = kappa**2
    alpha_slope, v_slope = 1/(4*beta), 1/(4*gamma)
    width0 = v0-alpha0
    widthmin = width0+(v_slope-alpha_slope)*tmax
    vmax = v0+v_slope*tmax
    pi_lower = F(314159, 100000)
    atan_lower = sum((F((-1)**j, (2*j+1)*5**(2*j+1)) for j in range(8)), F(0))
    check("Machin pi lower bound", 16*atan_lower-F(4, 239), ">", pi_lower)
    check("pi lower exceeds three", pi_lower, ">", F(3))
    check("denominator one and remainder constant", 32*100*kappa+512, "=", F(832))
    check("actual source coefficient below 1100", F(832), "<", F(1100))
    check("scalar remainder below common constant", F(1280, 3), "<", F(512))
    check("zero spin lower endpoint", alpha0, "=", F(2001, 10000))
    check("zero spin upper endpoint", v0, "=", F(2499, 10000))
    check("lower endpoint slope", alpha_slope, "=", F(5, 4))
    check("upper endpoint slope", v_slope, "=", F(1))
    check("zero spin width", width0, "=", F(249, 5000))
    check("minimum width", widthmin, "=", F(473, 10000))
    check("minimum width positive", widthmin, ">", F(0))
    check("maximum upper endpoint", vmax, "=", F(2599, 10000))
    check("density factor below six", vmax/widthmin, "<", F(6))
    check("reserve denominator below 1.27", 1+vmax+F(1, 100), "<", F(127, 100))
    check("source rows below inner shaped turning point", kappa, "<", 2*beta)
    check("source rows below refined action turning point", kappa, "<", 2*alpha0)
    check("shell stays above source spin openings", alpha0-kappa, ">", F(0))
    check("refined constant action slope", alpha_slope, ">", 1/(4*alpha0))
    check("common numerator factor", 1100*kappa*6, "=", F(660))

    product = (alpha0-kappa)*(v0-kappa)
    check("source phase endpoint product", product, "=", F(1500499, 10**8))
    check("source phase square root exceeds .12", product, ">", F(3, 25)**2)
    check("sqrt kappa below one third", kappa, "<", F(1, 3)**2)
    check("energy phase derivative lower", F(18)-slope*F(25, 3), "=", F(73, 6))
    check("energy phase derivative positive", F(73, 6), ">", F(0))

    w_num0 = alpha0+v0-2*kappa
    w_numslope = alpha_slope+v_slope
    width_slope = v_slope-alpha_slope
    check("extrapolation numerator constant", w_num0, "=", F(1, 4))
    check("extrapolation numerator slope", w_numslope, "=", F(9, 4))
    check("width derivative", width_slope, "=", F(-1, 4))
    wprime_num = w_numslope*width0-w_num0*width_slope
    check("w derivative numerator", wprime_num, "=", F(3491, 20000))
    check("w derivative below eighty", wprime_num/widthmin**2, "<", F(80))
    w0 = w_num0/width0
    check("zero spin extrapolation coordinate", w0, "=", F(1250, 249))
    check("w exceeds five", w0, ">", F(5))
    check("sqrt w squared minus one exceeds four", F(5)**2-1, ">", F(4)**2)
    check("log rho derivative bound", F(80, 4), "=", F(20))
    check("source spin decay constant", F(3)/(2*kappa*F(1, 3)), "=", F(45))
    check("joint spin derivative upper", -F(45)+slope*20, "=", F(-31))
    check("joint spin derivative negative", F(-31), "<", F(0))

    sqrt_alpha_lower, sqrt_kappa_upper = F(4473, 10000), F(31623, 100000)
    check("sqrt alpha lower for gap", sqrt_alpha_lower**2, "<", alpha0)
    check("sqrt kappa upper for gap", sqrt_kappa_upper**2, ">", kappa)
    check("reserve gap lower", 4*pi_lower*(sqrt_alpha_lower-sqrt_kappa_upper), ">", F(1647, 1000))
    check("extrapolation radical numerator", F(1250)**2-F(249)**2, "=", F(1500499))
    rho_upper, log_upper = F(825, 83), F(2297, 1000)
    check("rho upper exceeds one", rho_upper, ">", F(1))
    check("rho upper via hyperbolic coordinate", w0, "<", (rho_upper+1/rho_upper)/2)
    exp_lower = sum((log_upper**j/factorial(j) for j in range(13)), F(0))
    check("positive exponential partial sum", exp_lower, ">", rho_upper)
    margin = F(1647, 1000)-slope*log_upper
    check("strict rate margin", margin, "=", F(391, 10000))
    check("strict rate margin positive", margin, ">", F(0))
    check("ordinary moment count leading coefficient", 2*kappa*slope, "=", F(7, 50))

    theorem = Path(__file__).with_name("spin-shell-cost.md")
    result = {
        "description": "Exact constants for the spin dependent degree-7a/10 ordinary moment construction",
        "verifier_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "theorem_sha256": sha256(theorem.read_bytes()).hexdigest(),
        "arithmetic": "Python standard-library Fraction; no floating-point check",
        "parameters": {"kappa": str(kappa), "beta": str(beta), "gamma": str(gamma),
                       "epsilon": str(eps), "degree_slope": str(slope), "minimum_a": 100},
        "scope": "Finite arithmetic only; actual-source identity, continuum phase monotonicity, and reproduction remain analytic.",
        "new_source_integral_count": 0,
        "exp_positive_sum_degree": 12,
        "strict_rate_margin": str(margin),
        "check_count": len(checks), "checks": checks, "all_passed": True,
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
    print(f"Passed {len(checks)} exact comparisons; wrote {args.output}")


if __name__ == "__main__":
    main()
