#!/usr/bin/env python3
"""Directed rational benchmark checks for growing-compact-window.md.

Run: uv run --no-project python -B <path/to/verify-growing-compact.py>
The asymptotic source and energy theorems are separate analytic premises.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json


def atan_bounds(x, n=64):
    value = sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n)), F(0))
    next_term = x**(2*n+1)/F(2*n+1)
    return (value, value+next_term) if n % 2 == 0 else (value-next_term, value)


def sqrt_bounds(value, digits=40):
    scale = 10**digits
    lower = isqrt(value.numerator*scale*scale // value.denominator)
    return F(lower, scale), F(lower+1, scale)


def log_unit_bounds(value, n=128):
    assert 1 <= value <= 2
    t = (value-1)/(value+1)
    partial = 2*sum((t**(2*k+1)/F(2*k+1) for k in range(n)), F(0))
    tail = 2*t**(2*n+1)/(F(2*n+1)*(1-t*t))
    return partial, partial+tail


def log_bounds(value):
    assert value >= 1
    exponent = 0
    while value > 2:
        value /= 2
        exponent += 1
    lower, upper = log_unit_bounds(value)
    log2_lower, log2_upper = log_unit_bounds(F(2))
    return lower+exponent*log2_lower, upper+exponent*log2_upper


def decimal_integer(value, places):
    sign = "-" if value < 0 else ""
    integer, remainder = divmod(abs(value), 10**places)
    return f"{sign}{integer}.{remainder:0{places}d}"


def directed(lower, upper, places=18):
    scale = 10**places
    lower_integer = lower.numerator*scale // lower.denominator
    upper_integer = -((-upper.numerator*scale) // upper.denominator)
    return [decimal_integer(lower_integer, places),
            decimal_integer(upper_integer, places)]


def main():
    atan5_lower, atan5_upper = atan_bounds(F(1, 5))
    atan239_lower, atan239_upper = atan_bounds(F(1, 239))
    pi_lower = 16*atan5_lower-4*atan239_upper
    pi_upper = 16*atan5_upper-4*atan239_lower
    sqrt2_lower, sqrt2_upper = sqrt_bounds(F(2))
    base_lower = F(2, 5)*pi_lower*sqrt2_lower
    base_upper = F(2, 5)*pi_upper*sqrt2_upper
    sqrt10_lower, sqrt10_upper = sqrt_bounds(F(10))
    remote_lower = pi_lower*(2-4/sqrt10_lower)
    remote_upper = pi_upper*(2-4/sqrt10_upper)

    def margin(theta, target):
        r_lower, _ = sqrt_bounds(theta*theta+F(3, 5)*pi_lower*pi_lower)
        _, r_upper = sqrt_bounds(theta*theta+F(3, 5)*pi_upper*pi_upper)
        argument_lower = (r_lower+theta)/(2*theta)
        argument_upper = (r_upper+theta)/(2*theta)
        log_lower, _ = log_bounds(argument_lower)
        _, log_upper = log_bounds(argument_upper)
        return (r_lower-theta-theta*log_upper-target[1],
                r_upper-theta-theta*log_lower-target[0])

    base = (base_lower, base_upper)
    remote = (remote_lower, remote_upper)
    cases = [
        ("order_23_over_100", F(23, 100), base, "positive"),
        ("order_6_over_25", F(6, 25), base, "positive"),
        ("critical_root_lower", F(248736120771, 10**12), base, "positive"),
        ("critical_root_upper", F(248736120772, 10**12), base, "negative"),
        ("remote_root_lower", F(25479311543, 10**12), remote, "positive"),
        ("remote_root_upper", F(25479311544, 10**12), remote, "negative"),
        ("remote_order_1_over_24", F(1, 24), remote, "negative"),
        ("remote_order_1_over_16", F(1, 16), remote, "negative"),
    ]
    checks = []
    for name, theta, target, sign in cases:
        lower, upper = margin(theta, target)
        passed = upper < 0 if sign == "negative" else lower > 0
        if not passed:
            raise AssertionError(name)
        checks.append({"name": name, "theta": str(theta),
                       "margin_outward_decimal": directed(lower, upper),
                       "required_sign": sign, "passed": passed})
    for theta, bound in [(F(1, 24), -F(1, 20)), (F(1, 16), -F(1, 10))]:
        passed = margin(theta, remote)[1] < bound
        if not passed:
            raise AssertionError(f"strict remote margin at {theta}")
        checks.append({"name": "strict_remote_margin", "theta": str(theta),
                       "margin_upper_strictly_below": str(bound), "passed": passed})

    result = {
        "format_version": 1,
        "arithmetic": "fractions.Fraction, math.isqrt; all interval endpoints rational",
        "parameters": {"kappa": "1/10", "beta": "1/5", "gamma": "1/4",
                       "atan_terms": 64, "sqrt_decimal_places": 40,
                       "log_terms": 128, "display_decimal_places": 18},
        "scope": "Directed benchmark margins for the base cap and the sufficient remote-tail estimate; analytic source/tail rates, energy bound, monotonicity and residual-source condition are not computed",
        "base_root_interval": ["0.248736120771", "0.248736120772"],
        "remote_root_interval": ["0.025479311543", "0.025479311544"],
        "check_count": len(checks),
        "all_passed": all(item["passed"] for item in checks),
        "checks": checks
    }
    target = Path(__file__).with_name("growing-compact-certificate.json")
    target.write_text(json.dumps(result, indent=2)+"\n")
    print(f"{len(checks)} directed rational checks passed; wrote {target.name}")


if __name__ == "__main__":
    main()
