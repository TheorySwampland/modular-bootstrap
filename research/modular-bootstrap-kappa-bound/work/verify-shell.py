#!/usr/bin/env python3
"""Exact rate margins for the proposed shell-control test; no feasibility claim.

Run from this research unit: uv run --no-project python -B work/verify-shell.py
The interval primitives are from output/verify-rate.py; no third-party dependency.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
Interval = runpy.run_path(str(ROOT/'output/verify-rate.py'))['Interval']


def atan(q, terms=80):
    value = sum(((-1)**n)*q**(2*n+1)/Q(2*n+1) for n in range(terms))
    remainder = q**(2*terms+1)/Q(2*terms+1)
    return Interval(value, value+remainder) if terms % 2 == 0 else Interval(value-remainder, value)


def main():
    pi = 16*atan(Q(1,5))-4*atan(Q(1,239))
    k, b, g = Q(1,10), Q(1,5), Q(1,4)
    sq = lambda x: Interval.point(x).sqrt()
    mb = sq(k)+sq(b*(b-k))
    mg = sq(k)+sq(g*(g-k))
    tail = 4*pi*(sq(g)-mb)
    cleared = 4*pi*(sq(g)-mg)
    # Needed scalar-shell numerator exponent /4pi to match the gamma-window
    # source overlap using a fixed-width bump near E=beta*a.
    bump = mg-sq(g*(g-b))
    bump_margin = 4*pi*(sq(b)-bump)
    delta = Q(1,10000)
    strip_margin = 4*pi*(mg-sq(g)-sq(g*delta))
    variation = 4*pi*(sq(g*(1+g))-mg)
    precision = 4*pi*(mg-mb)
    checks = {
        'parameter_order': 0 < k < b < g < 1,
        'beta_source_endpoint_branch': k < b/(1+b),
        'gamma_source_endpoint_branch': k < g/(1+g),
        'base_cost_below_tail_budget': tail.lo > 0,
        'zero_shell_output_exceeds_tail_budget': cleared.hi < 0,
        'single_mode_bump_within_shell_budget': bump_margin.lo > 0,
        'upper_strip_pairing_is_exponentially_smaller': strip_margin.lo > 0,
        'shell_variation_maximum_at_lower_boundary': b == g/(1+g),
        'required_moment_precision_exponent_exceeds_variation_exponent': precision.lo > variation.hi,
    }
    print(json.dumps({
        'scope': 'Exact scalar rate comparisons for a proposed shell-control route. Neither joint mode cancellation nor a new kappa construction is verified.',
        'parameters': {'kappa':str(k), 'beta':str(b), 'gamma':str(g), 'delta':str(delta)},
        'passed':all(checks.values()), 'checks':checks,
        'base_source_M':mb.display(), 'enlarged_source_M':mg.display(),
        'base_energy_tail_margin':tail.display(),
        'zero_shell_energy_tail_margin':cleared.display(),
        'single_window_required_bump_action_over_4pi':bump.display(),
        'single_window_relative_bump_margin':bump_margin.display(),
        'upper_strip_pairing_margin':strip_margin.display(),
        'available_signed_variation_exponent':variation.display(),
        'required_relative_moment_precision_exponent':precision.display(),
        'moment_comparison_caveat':'The two moment exponents alone do not prove feasibility or impossibility for signed profiles.',
    }, indent=2))
    assert all(checks.values())


if __name__ == '__main__':
    main()
