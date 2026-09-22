#!/usr/bin/env python3
"""Exact arithmetic checks for the heat-cycle proof; no contour certification.

Run: uv run --no-project python -B <path-to-this-file>
All decimal inputs are exact fractions. Elementary function enclosures use
Taylor series with explicit remainder bounds. The JSON is written beside this
script unless --output <path> is supplied. No third-party dependency is needed.
"""

import argparse
from fractions import Fraction as F
import json
from math import factorial
from pathlib import Path


def exp_bounds(x, n=18):
    """Positive Taylor sum; dominate its omitted tail by a geometric series."""
    assert 0 <= x < n + 2
    lower = sum((x**k / factorial(k) for k in range(n + 1)), F(0))
    first = x ** (n + 1) / factorial(n + 1)
    upper = lower + first / (1 - x / (n + 2))
    return lower, upper


def hyperbolic_bounds(x):
    lo, hi = exp_bounds(x)
    return ((lo - 1 / lo) / 2, (hi - 1 / hi) / 2), (
        (lo + 1 / hi) / 2, (hi + 1 / lo) / 2
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    checks = []

    def check(name, left, relation, right):
        left, right = F(left), F(right)
        passed = {'<': left < right, '>': left > right, '==': left == right}[relation]
        checks.append({
            'name': name, 'left': str(left), 'relation': relation,
            'right': str(right), 'passed': passed,
            'left_display': float(left), 'right_display': float(right),
        })

    # Coarse box: bounds on square roots are certified by squared rationals.
    check('p_coarse_bound', F(1, 24), '<', F('.042'))
    check('v_coarse_bound_squared', F(1, 600), '<', F('.041')**2)
    check('q_coarse_bound_squared', F(1, 24), '<', F('.205')**2)
    check('c_lower_bound_squared', F(23, 24), '>', F('.978')**2)
    check('alpha_coarse_bound_squared', F(1, 92), '<', F('.105')**2)
    check('sine_at_base_saddle_squared', 1-F('.105')**2, '>', F('.9944')**2)
    check('conjugate_saddle_separation', 2*F('.978')*F('.9944'), '>', F('1.944'))

    # Elementary estimates, with exact Taylor enclosures.
    exp_half = exp_bounds(F('.5'))
    exp_tenth = exp_bounds(F('.1'))
    check('exp_minus_half', 1/exp_half[1], '>', F('.6065'))
    check('base_contour_minimum_radius', F('.978')*F('.6065'), '>', F('.593'))
    check('exp_minus_tenth', 1/exp_tenth[1], '>', F('.9048'))
    check('exp_tenth', exp_tenth[1], '<', F('1.1052'))
    sh, ch = hyperbolic_bounds(F('.1'))
    check('sinh_tenth', sh[1], '<', F('.101'))
    check('cosh_tenth', ch[1], '<', F('1.006'))
    _, ch_large = hyperbolic_bounds(F('1.105')/2)
    check('cosh_global_delta_half', ch_large[1], '<', F('1.16'))
    check('base_phase_relative_correction', F('.105')*F('1.105')*F('1.16')/24, '<', F('.01'))
    check('local_contour_minimum_radius', F('.978')*F('.9048'), '>', F('.8848'))
    check('first_path_derivative_squared', F('1.1052')**2*F(5,4), '<', F('1.236')**2)
    check('second_path_derivative', F('1.1052')*(F(5,4)+F('.305')/2), '<', F('1.551'))
    # Alternating Taylor inequalities: sin x >= x-x^3/6 and 1-cos x <= x^2/2.
    angle = F('.2')
    angular_gap = F('.9944')*(angle-angle**3/6)-F('.105')*angle**2/2
    check('angular_exclusion', angular_gap, '>', F('.195'))

    p, v, q = F('.042'), F('.041'), F('.205')
    global_h = p*v/(F('.593')*F('.552'))+q*v/F('.552')
    check('global_perturbation', global_h, '<', F('.021'))
    check('rouche_base_derivative', F('.01')*F('1.934')/F('1.01')**2, '>', F('.0189'))
    saddle_h1 = 2*p*v/F('.927')**3+q*v/(F('.968')*F('.927'))
    check('rouche_perturbation', saddle_h1, '<', F('.014'))
    check('rouche_strict_separation', F('.014'), '<', F('.0189'))
    z = v/F('.968')
    critical_loss = p*v/(F('.968')*F('.927'))+q*(z+z*z/(2*(1-z)))
    critical_loss += F('.01')**2/2*(2/F('.968')**3+q/F('.968')**2)
    check('critical_value_loss', critical_loss, '<', F('.010916'))
    check('critical_value_coarse_loss', F('.010916'), '<', F('.011'))

    r, s, wp, wpp = F('.8748'), F('.8338'), F('1.236'), F('1.551')
    a1 = 2*p*v/s**3+q*v/(r*s)
    a2 = 6*p*v/s**4+2*q*v/s**3
    b2 = 2/r**3+q/r**2
    b3 = 6/r**4+2*q/r**3
    curvature_error = (a2+F('.01')*b3)*wp**2+(a1+F('.01')*b2)*wpp
    base_curvature = -2*F('.978')*(1-F('.305')*F('.101')/4)*(1-F('.305')**2)
    base_curvature += 2*(F('.101')+F('.305')*F('1.006')/2+F('.105')/2)*F('.305')
    check('curvature_perturbation', curvature_error, '<', F('.320406'))
    check('base_curvature', base_curvature, '<', F('-1.5731626'))
    check('combined_curvature_display_bound', base_curvature+curvature_error, '<', F('-1.25275'))
    check('combined_curvature_required_bound', base_curvature+curvature_error, '<', -F(5,4))
    taper = F('.01')*((2/F('.8848')**3+q/F('.8848')**2)*wp*F('.2')+a1+F('.01')*b2)
    check('taper_loss', taper, '<', F('.008285'))
    check('taper_phase_gap', F(5,8)*F('.15')**2-taper, '>', F('.0057'))
    global_gap = F('.99')*F('.978')*F('.195')**2-F('.021')-F('.011')
    check('global_phase_gap', global_gap, '>', F('.004'))
    check('homotopy_minimum_radius', F('.593')-F('.01'), '>', F('.58'))
    check('homotopy_excludes_second_pole', F('.58'), '>', v)

    # Tail note: action variation and the final strict rate separation.
    check('critical_action_derivative', p/F('.927')**2+q/F('.927'), '<', F(1,2))
    check('log_two_less_than_one', sum((F(1)/factorial(k) for k in range(3)), F(0)), '>', 2)
    check('plus_weighted_rate_at_boundary', 2+2*5-5**2, '==', -13)
    check('log_five_less_than_17_over_10', sum((F(17,10)**k/factorial(k) for k in range(5)), F(0)), '>', 5)

    result = {
        'scope': 'Finite exact arithmetic and elementary Taylor bounds for heat-cycle-lemma and heat-tail-lower. This does not verify contour homology, saddle expansions, source hypotheses, L1 averaging, or a spectrum construction.',
        'arithmetic': 'fractions.Fraction; all decimal inputs exact; displays are non-certifying floats',
        'elementary_method': 'Positive exponential Taylor sum through degree 18 with geometric remainder; reciprocals bound exp(-x); hyperbolic functions use these bounds; angular exclusion uses alternating Taylor bounds.',
        'passed': all(item['passed'] for item in checks),
        'check_count': len(checks), 'checks': checks,
    }
    output = args.output or Path(__file__).with_name('heat-cycle-certificate.json')
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'passed': result['passed'], 'check_count': len(checks), 'output': str(output)}))
    assert result['passed']


if __name__ == '__main__':
    main()
