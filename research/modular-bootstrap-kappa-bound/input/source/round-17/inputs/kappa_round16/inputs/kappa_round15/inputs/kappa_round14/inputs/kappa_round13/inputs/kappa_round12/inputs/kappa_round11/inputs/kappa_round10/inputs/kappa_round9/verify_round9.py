#!/usr/bin/env python3
"""Exact numerical checks for the conditional round-9 construction.

This checks numerical inequalities, not the primitive modular/Gram theorems
or actual spectrum data. Python's standard library is sufficient.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path
import rational_intervals as ar


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--precision', type=int, choices=(128, 256), default=128)
    parser.add_argument('--output', default='verification.json')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--replay-prior', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    ar.BITS = args.precision
    ar.LOG_TERMS = 42 if args.precision == 128 else 84
    ar.log_point.cache_clear()
    I, sq, lg = ar.I, ar.sq, ar.lg
    pi = 16*ar.atan_alternating(Q(1, 5), ar.LOG_TERMS) - 4*ar.atan_alternating(Q(1, 239), 14 if args.precision == 128 else 28)
    checks: dict[str, bool] = {}
    margins: dict[str, dict] = {}
    def iv(x):
        return x if isinstance(x, I) else I.p(x)
    def pack(x):
        x = iv(x)
        den = 1 << args.precision
        lo = Q(x.lo.numerator*den//x.lo.denominator, den)
        hi = Q(-((-x.hi.numerator*den)//x.hi.denominator), den)
        return {'lo': str(lo), 'hi': str(hi), 'lo_display': float(lo), 'hi_display': float(hi)}
    def pos(key, x):
        if key in checks:
            raise ValueError('Duplicate check: ' + key)
        x = iv(x)
        checks[key] = x.lo > 0
        margins[key] = pack(x)
    def flag(key, x):
        if key in checks:
            raise ValueError('Duplicate check: ' + key)
        checks[key] = bool(x)

    # Restore the polynomial factors in the inherited normalized-functional bound.
    Bstar = Q(10**6)
    A = Q(10001, 9999)
    lam = 64000*lg(A)
    C = Q(1281, 100)                # 12.81, a convenient rational cost.
    g = 64000*lg(Q(21, 20)/A)-3094-Q(51, 4)
    pos('normalized_functional_tail_rate', g-3)
    pos('normalized_functional_tail_le_one_at_Bstar', g*Bstar-lg(10**9)-7*lg(64001*Bstar))
    pos('normalized_functional_tail_decreases_all_B', g*Bstar-7)
    flag('normalized_functional_polynomial_coefficient', 10**7*64001**7*A+1 < 10**42)
    pos('exact_rate_dominates_low_inverse_exterior', lam-Q(253, 20))
    flag('complete_repair_polynomial_coefficient', 10**18+10**79+10**49 < 10**80)
    pos('rational_cost_dominates_exact_rate', C-lam)
    pos('polynomial_absorption_at_Bstar', (C-lam)*Bstar-lg(10**80)-11*lg(Bstar))
    pos('polynomial_absorption_all_B', (C-lam)*Bstar-11)
    pos('new_cost_below_inherited_13', 13-C)

    # Stronger vacuum lower bound; no new special-function theorem is used.
    sigma = Q(99999, 100000)
    sinh_den = 10**6
    lead = Q(17771, 2000)           # 8.8855
    h = Q(1777, 200)                # 8.885
    c0 = Q(32*81, sinh_den**2)
    pos('sinh_small_argument_coefficient', sinh_den-3)
    pos('sinh_large_argument_coefficient', sinh_den*(1-sigma)-Q(3, 2))
    pos('vacuum_exponential_coefficient', sigma*pi*(1+sq(1-2/Bstar))*sq(2)-lead)
    pos('positive_background_above_majorant', lead-h)
    pos('majorant_above_old_majorant', h-Q(44, 5))
    pos('majorant_below_vacuum_mass_upper_exponent', 4*pi-h)
    pos('vacuum_remainder_margin', h-2*pi)
    pos('pi_above_three', pi-3)
    flag('vacuum_lower_prefactor', c0 == Q(81, 31250000000))

    # Reprove the short-cell moment bound with the new small spectral margin.
    Lstar = Q(20000)
    eps = Q(1, 4000)
    Atail = Q(66)
    degree_coeff = 64
    moment_den = 10**13
    reserve_den = 64*moment_den
    pos('xi_positive_density_prefactor', 2*c0-Q(1, 200000000))
    pos('moment_integral_prefactor', Q(3, 200000000*131072)-Q(1, moment_den))
    pos('short_cell_exponential_margin_at_Lstar', lead-h-h/(2*Lstar)-eps)
    pos('short_cell_exponential_margin_increases', lead-h-eps)
    pos('tail_positivity_derivative_all_a', eps*Bstar-6)
    pos('tail_reserve_derivative_at_domain', lead*sq(Bstar*Lstar)/2-12)
    flag('tail_degree_ceiling_bound', Atail >= degree_coeff+2)
    pos('log2_rational_lower', lg(2)-Q(69, 100))
    pos('tail_degree_surplus', degree_coeff*Q(69, 100)-43-1)
    pos('tail_power_budget_at_Bstar', Bstar-4*lg(Bstar+2))
    pos('tail_power_budget_derivative', 1-4/(Bstar+2))
    pos('tail_constant_budget_at_Bstar', Bstar-lg(64))
    pos('shell_sum_bound', Q(1, 8)-Q(9, 128))
    pos('closed_invariant_margin', 1-Q(1, 2)-Q(9, 128))

    # Closed-form, fixed-estimate endpoints and the limiting open family.
    old_cap = (I.p(121)/(325*pi*sq(Q(49, 20))))
    old_cap = old_cap*old_cap
    basic_cap = I.p(121)/(325*pi)
    basic_cap = basic_cap*basic_cap
    fixed_cap = I.p(h*h)/(16*pi*C)
    fixed_cap = fixed_cap*fixed_cap
    limiting_cap = pi*pi/(4*lam*lam)
    fixed_lo = Q('0.0150311344117389592223596396')
    fixed_hi = Q('0.0150311344117389592223596398')
    limit_lo = Q('0.0150598210682556089463929298')
    limit_hi = Q('0.0150598210682556089463929300')
    pos('fixed_endpoint_lower_sign', h*h-16*pi*C*sq(fixed_lo))
    pos('fixed_endpoint_upper_sign', 16*pi*C*sq(fixed_hi)-h*h)
    pos('limiting_endpoint_lower_sign', pi*pi-4*lam*lam*limit_lo)
    pos('limiting_endpoint_upper_sign', 4*lam*lam*limit_hi-pi*pi)
    pos('fixed_endpoint_below_limiting_family', limiting_cap-fixed_cap)
    pos('basic_gain_factor_check', basic_cap-Q(2449, 1000)*old_cap)
    pos('limiting_family_below_protection_domain', Q(1, 8)-limiting_cap)

    # A fully finite member; b > a/100 is intentional, not an unchecked old gate.
    kap = Q(1503, 100000)
    a = Q(10**10)
    K0 = 3100000000
    b = kap*a
    u = h/(2*C)
    B = u*u*a+4
    S = a+b
    rootab = sq(a*b)
    rate = 4*pi*sq(kap)-h*h/(4*C)
    pref = lg(3301*a*b*b*(B+2)**2)
    finite_log = a*rate+4*C+pref
    direct_log = 4*pi*rootab+C*B-h*sq(a*B)+pref
    vacuum_margin = (h-2*pi)*rootab-lg(2048*a*b)
    positive_margin = eps*rootab-lg(6*moment_den)-6*lg(Atail*S)
    reserve_margin = lead*rootab-lg(reserve_den)-lg(b+1)-11*lg(Atail*S)
    first_degree = (degree_coeff*S.numerator+S.denominator-1)//S.denominator
    flag('physical_a_K_identity', a == Q(100*K0, 31))
    flag('selected_kappa_exact', kap == Q('0.01503'))
    flag('b_exceeds_old_one_percent_gate_intentionally', b > a/100)
    flag('a_in_vacuum_domain', a >= Bstar)
    flag('all_short_cells_in_operator_domain', b >= Bstar)
    flag('all_short_cells_in_moment_domain', b >= Lstar)
    flag('gap_cutoff_in_operator_domain', B >= Bstar)
    pos('gap_support_strictly_below_repair_cutoff', B-b)
    pos('asymptotic_gap_cutoff_protection', u*u-kap)
    flag('cutoff_optimum_identity', 2*C*u == h)
    flag('cutoff_value_identity', h*u-C*u*u == h*h/(4*C))
    pos('gap_error_rate_strict', -rate)
    pos('finite_gap_error_below_exp_minus_580000', -580000-finite_log)
    pos('direct_gap_error_below_exp_minus_580000', -580000-direct_log)
    pos('gap_error_below_quarter_budget', -lg(4)-finite_log)
    pos('gap_error_persistence_all_larger_a', -a*rate-5)
    pos('gap_output_majorant_decreasing', h*sq(a*B)-4)
    pos('vacuum_remainder_quarter_budget', vacuum_margin)
    pos('vacuum_remainder_persistence_all_larger_a', (h-2*pi)*rootab-2)
    pos('vacuum_remainder_decreases_all_energy', (h-2*pi)*rootab-2)
    pos('short_cell_positive_moments_at_b', positive_margin)
    pos('short_cell_positive_moments_all_larger_a', eps*rootab-6)
    pos('short_cell_positive_moments_all_energy', eps*a-6)
    pos('short_cell_integer_reserve_at_b', reserve_margin)
    pos('short_cell_integer_reserve_all_larger_a', lead*rootab-12)
    pos('short_cell_integer_reserve_all_energy', lead*rootab/2-12)
    pos('movable_endpoint_positive_density', lg(c0*b)+(lead-h)*rootab-lg(2))
    pos('movable_half_interval_mass_exceeds_one', lg(c0/4)+lg(b)/2+lead*rootab)
    pos('tail_degree_budget_at_first_cell', degree_coeff*lg(2)*S-43*S-lg(64)-4*lg(b+2))
    pos('tail_cutoff_upper_for_budget', 2*(a+b)-(b+2))
    flag('first_degree_value', first_degree == 649619200000)
    pos('selected_value_below_fixed_endpoint', fixed_cap-kap)
    pos('fixed_family_cutoff_always_protects', u*u-fixed_cap)
    # The last geometric comparison also makes the original 1% cutoff obsolete.

    failed = [k for k, v in checks.items() if not v]
    result = {
        'status': 'conditional_numerical_inequalities_passed' if not failed else 'failed',
        'scope': 'Numerical inequalities only, conditional on the explicitly inherited analytic lemmas. No actual spectrum or node calculation.',
        'precision_bits': args.precision,
        'check_count': len(checks),
        'failed': failed,
        'new_bounds': {
            'polynomial_repair': '10^80 B^11 (e+2)^2 exp(lambda B) ||nu||TV',
            'lambda': '64000 log(10001/9999)',
            'lambda_interval': pack(lam),
            'rational_repair_exponent': str(C),
            'majorant_exponent': str(h),
            'positive_vacuum_exponent': str(lead),
            'tail_degree_coefficient': degree_coeff,
            'large_band_domain': str(Bstar),
        },
        'endpoints': {
            'delayed_gap_original_constants': pack(basic_cap),
            'fixed_rational_constants': pack(fixed_cap),
            'fixed_rational_bracket': [str(fixed_lo), str(fixed_hi)],
            'limiting_open_family': pack(limiting_cap),
            'limiting_formula': 'pi^2 / (4 [64000 log(10001/9999)]^2)',
            'limiting_bracket': [str(limit_lo), str(limit_hi)],
            'endpoints_attained': False,
        },
        'example': {
            'kappa': str(kap), 'a0': str(a), 'K0': K0, 'b0': str(b),
            'u': str(u), 'B_gap': str(B), 'first_short_cell_cutoff': str(b+2),
            'first_short_cell_degree': first_degree,
            'initial_equal_front_row_count': int(2*b+1),
            'special_long_cell_initialization': False,
            'all_K_ge_K0': True,
            'gap_error_upper': 'exp(-580000)',
            'finite_gap_log_upper_interval': pack(finite_log),
            'direct_gap_log_upper_interval': pack(direct_log),
            'rate_interval': pack(rate),
            'slope': str((1+kap)/12),
            'increase_over_round8_explicit': str(kap/Q(573,100000)),
            'first_gap_squeeze': 'a+b <= Delta1 <= a+b+1',
        },
        'checks': checks, 'margins': margins,
    }
    out = root/args.output
    if args.verify:
        if not out.exists() or json.loads(out.read_text()) != result:
            raise SystemExit('Stored certificate missing or different: ' + str(out))
    else:
        out.write_text(json.dumps(result, indent=2)+'\n')
    if args.replay_prior:
        prior = root/'inputs/kappa_round8'
        before = {str(p.relative_to(prior)): hashlib.sha256(p.read_bytes()).hexdigest() for p in prior.rglob('*') if p.is_file()}
        proc = subprocess.run([sys.executable, '-B', str(prior/'verify_round8.py'), '--verify', '--replay-prior'], capture_output=True, text=True, timeout=120)
        after = {str(p.relative_to(prior)): hashlib.sha256(p.read_bytes()).hexdigest() for p in prior.rglob('*') if p.is_file()}
        record = {'returncode': proc.returncode, 'dependencies_unchanged': before == after, 'stdout': proc.stdout, 'stderr': proc.stderr}
        (root/'prior-replay.json').write_text(json.dumps(record, indent=2)+'\n')
        if proc.returncode or before != after:
            raise SystemExit('Prior replay or preservation check failed.')
    print(json.dumps({k: result[k] for k in ['status','check_count','failed','new_bounds','endpoints','example']}, indent=2))
    if failed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
