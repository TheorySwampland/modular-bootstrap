"""Independent selective checks of the visible Pro round 18 report.

Reconstructs real polynomial and vacuum-domain certificates, selected stationary
brackets, three-family exponential gains, the elementary cycle mechanism, and a
numerical off-axis failure diagnostic. Does not run Pro attachments or certify
the global complex-contour inequalities, Barnes remainders, or full gap theorem.
"""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

import mpmath as mp
import sympy as sp


spec = importlib.util.spec_from_file_location('round17', Path(__file__).with_name('round-17-checks.py'))
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
iv, outward = old.iv, old.outward
agm = lambda z: old.original_agm(z, steps=24)
J0, B0 = 23000, 4000


def phase(z, mu, nu):
    s = z*(1-z)
    j = 256*(1-s)**3/s**2
    t = agm(z)/agm(1-z)
    return (-mp.iv.log(256*s)/12-2*mp.iv.pi*(mu-iv(F(1, 12)))*t
            +nu*(mp.iv.log((j-J0)**2+B0**2)-2*mp.iv.log(s)))


def stationary(z, nu, plus=False):
    s, ds = z*(1-z), 1-2*z
    j = 256*(1-s)**3/s**2
    dj = 256*(-2/s**3+3/s**2-1)*ds
    df = 2*(j-J0)*dj/((j-J0)**2+B0**2)-2*ds/s
    value = iv(F(1, 12))+(ds-12*nu*s*df)/(24*agm(z)**2)
    if plus:
        value += (iv(F(1, 4))+6*nu)*z/(2*agm(z)**2)
    return value


def stationary_point(z, nu, plus=False):
    s, ds = z*(1-z), 1-2*z
    j = 256*(1-s)**3/s**2
    dj = 256*(-2/s**3+3/s**2-1)*ds
    df = 2*(j-J0)*dj/((j-J0)**2+B0**2)-2*ds/s
    k2 = mp.ellipk(z)**2/mp.pi**2
    value = mp.mpf(1)/12+k2*(ds-12*nu*s*df)/6
    return value+2*(mp.mpf(1)/4+6*nu)*z*k2 if plus else value


def root_bracket(nu, target, guesses, plus=False):
    located = mp.findroot(lambda z: stationary_point(z, mp.mpf(nu.a), plus)-mp.mpf(target.a), guesses)
    radius = mp.mpf('2e-21')
    lower, upper = [mp.nstr(located+sign*radius, 85) for sign in [-1, 1]]
    residuals = [stationary(iv(z), nu, plus)-target for z in [lower, upper]]
    if plus:
        assert residuals[0].b < 0 and residuals[1].a > 0
    else:
        assert residuals[0].a > 0 and residuals[1].b < 0
    return iv([lower, upper]), {'bracket': [lower, upper],
                               'fixed_rational_probe': mp.nstr(located, 85),
                               'lower_residual': outward(residuals[0], 28),
                               'upper_residual': outward(residuals[1], 28)}


def real_certificates():
    s, z, nu = sp.symbols('s z nu')
    h = ((1-s)**6-sp.Rational(46000, 256)*s**2*(1-s)**3
         +sp.Rational(545000000, 256**2)*s**4)
    hcert = old.certify_polynomial(h, s, F(0), F(1, 4), maximum=F(34))
    p = ((1-72*nu)*h-12*nu*(1-z)*(1-2*z)*sp.diff(h, s)).subs(s, z*(1-z))
    pcerts = [{'nu': str(n), 'certificate': old.certify_polynomial(p.subs(nu, n), z)}
              for n in [F(0), F(1, 6000)]]
    assert 24*100*34 == 81600
    return {'H_certificate': hcert, 'H_bounds': '1/100 < H < 34 on [0,1/4]',
            'P_endpoint_certificates': pcerts, 'affinity_covers_all_nu': True,
            'M_plus_margin_denominator': 81600,
            'M_minus': 'Reflection of the positive plus bracket gives M_minus < 1/12.'}


def vacuum_domain():
    nu = iv(F(1, 6000))
    positive = nu*(mp.iv.log(34)+16*mp.iv.log(2))
    alpha = iv(F(1, 12))+6*nu
    start, end = F(1, 50), F(891, 1000)
    small = -alpha*mp.iv.log(1-iv(start))+positive
    assert small.b < iv(F(1, 20)).a
    bounds = []
    for i in range(200):
        left = start+(end-start)*F(i, 200)
        right = start+(end-start)*F(i+1, 200)
        zl = iv(left)
        g = mp.iv.log(16/zl)-mp.iv.pi*agm(zl)/agm(1-zl)
        upper = -alpha*mp.iv.log(1-iv(right))-g/6+positive
        assert upper.b < iv(F(1, 20)).a
        bounds.append(upper)
    maximum = max(bounds, key=lambda b: mp.mpf(b.b))
    return {'z_domain': '(0,0.891]', 'nu_domain': '[0,1/6000]',
            'small_z_upper': outward(small), 'remaining_rational_cells': 200,
            'maximum_cell_upper_enclosure': outward(maximum),
            'analytic_input': 'g(0)=0 and g increasing; H<34 from the exact certificate.'}


def rate_checks():
    centers = [F(33, 200000), F(331, 2000000), F(83, 500000)]
    boxes = [mp.iv.mpf([iv(n).a, (iv(n)+iv(F(1, 10**24))).b]) for n in centers]
    r = [iv(F(1, 8))+3*n for n in boxes]
    endpoint = lambda nu: -(1+8*nu)*mp.iv.log(2)
    gains, probes, brackets = {}, {}, {}
    for receiver in range(3):
        for donor in range(3):
            if receiver == donor:
                continue
            plus = donor < receiver
            estimate = 6*abs(mp.mpf(boxes[donor].a)-mp.mpf(boxes[receiver].a))/mp.mpf(r[donor].a)
            zb, proof = root_bracket(boxes[donor], r[receiver], (estimate*mp.mpf('.9'), estimate*mp.mpf('1.1')), plus)
            value = phase(zb, r[receiver], boxes[donor])-endpoint(boxes[receiver])
            if plus:
                value += (iv(F(1, 4))+6*boxes[donor])*mp.iv.log(1-zb)
                fixed = iv(proof['fixed_rational_probe'])
                probes[(receiver, donor)] = (phase(fixed, r[receiver], boxes[donor])
                    +(iv(F(1, 4))+6*boxes[donor])*mp.iv.log(1-fixed)-endpoint(boxes[receiver]))
            gains[(receiver, donor)] = value
            brackets[f'{receiver+1}->{donor+1}'] = proof
    cycle = [(0, 1), (1, 2), (2, 0)]
    # Use a fixed rational high-energy probe for the actual sufficient comparison.
    cycle_gains = [gains[cycle[0]], gains[cycle[1]], probes[cycle[2]]]
    weights = [iv(F(39083, 500000000)), iv(F(39083, 1000000000)), iv(0)]
    margins = [weights[j]+gain-weights[i] for (i, j), gain in zip(cycle, cycle_gains)]
    assert all(margin.a > iv('0.000001385').b for margin in margins)
    cycle_sum = sum(cycle_gains, iv(0))
    assert cycle_sum.a > iv('0.000004').b
    pair_sums = {f'{i+1}<->{j+1}': gains[(i, j)]+gains[(j, i)]
                 for i, j in [(0, 1), (1, 2), (0, 2)]}
    assert all(value.b < 0 for value in pair_sums.values())
    families = []
    for i, gamma, boundary in [(0, '0.0116039312', '0.109281548315'),
                               (1, '0.0116024236', '0.109256700780'),
                               (2, '0.0116009216', '0.109231973756')]:
        zv, proof = root_bracket(boxes[i], iv(0), (mp.mpf('.890'), mp.mpf('.892')))
        z = iv(boundary)
        G = lambda zz: zz*(1-zz)/(4*(zz*(1-zz)+2))
        primary = stationary(z, boxes[i])
        assert primary.b < iv('0.11719').a
        primary_margin = iv(gamma)-G(z)
        vacuum_margin = G(zv)-iv(gamma)
        assert primary_margin.a > iv('1e-6').b and vacuum_margin.a > iv('1e-6').b
        vphase = phase(zv, iv(0), boxes[i])
        assert vphase.a > iv('.06').b
        nomes = [mp.iv.exp(-mp.iv.pi*agm(zz)/agm(1-zz)) for zz in [z, zv]]
        assert nomes[0].b < iv(F(1, 128)).a
        assert nomes[1].a > iv('.134').b and nomes[1].b < iv('.136').a
        families.append({'family': i+1, 'vacuum_root': proof, 'primary_boundary_z': boundary,
                         'M_at_primary_boundary': outward(primary),
                         'primary_gamma_margin': outward(primary_margin),
                         'vacuum_gamma_margin': outward(vacuum_margin),
                         'vacuum_phase': outward(vphase),
                         'primary_nome': outward(nomes[0]), 'vacuum_nome': outward(nomes[1])})
    return {'parameter_boxes': [[str(n), str(n+F(1, 10**24))] for n in centers],
            'stationary_brackets': brackets,
            'cycle_gains': {f'{i+1}->{j+1}': outward(g) for (i, j), g in zip(cycle, cycle_gains)},
            'cycle_sum': outward(cycle_sum), 'weights': ['0.000078166', '0.000039083', '0'],
            'strict_cycle_margins': [outward(m) for m in margins],
            'pair_sums_at_stationary_branches': {k: outward(v) for k, v in pair_sums.items()},
            'pair_sum_scope': 'High-real stationary values enclosed; their global optimality is not independently certified here.',
            'selected_family_signs': families,
            'scope': 'Finite rates and selected signs; not the full uniform functional-positivity theorem.'}


def structural_checks():
    delta, r, a = sp.symbols('delta r a', positive=True)
    # A(nu+delta)=A(nu)+O(delta); multiplied by delta, that difference is O(delta^2).
    up = -6*delta*sp.log(delta)+a*delta
    down_double = 12*delta*sp.log(2*delta)-2*a*delta
    coefficient = sp.expand_log(2*up+down_double, force=True).expand()
    assert sp.simplify(coefficient-12*delta*sp.log(2)) == 0
    critical = F(7, 2*(J0-828))
    assert critical < F(33, 200000)
    norm_margin = iv('.06')-25*mp.iv.log(10)/6000
    assert norm_margin.a > iv(F(1, 20)).b
    return {'three_cycle_leading_gain': str(coefficient),
            'remainder_scope': 'O_nu(delta^2) from fixed-nu rescaled analytic stationary branches; no joint c/delta limit.',
            'two_family_critical_strength_for_changed_J0': str(critical),
            'all_selected_strengths_above_local_pair_threshold': True,
            'cycle_criterion': 'For a finite complete directed comparison graph: positive cycle iff every vertex can have a strict donor. Checked by the donor-cycle and extension arguments.',
            'coefficient_norm_decay_from_reported_component_bounds': outward(norm_margin)}


def failed_shape_diagnostic():
    values = []
    for digits in [100, 160]:
        with mp.workdps(digits):
            j0, b0, nu = 22500, 3000, mp.mpf(161)/10**6
            radius, theta = mp.mpf(67)/10000, mp.mpf(3)/20
            qreal, qangle = radius**2, radius**2*mp.exp(2j*theta)
            def W(q):
                e4 = 1+240*sum(n**3*q**n/(1-q**n) for n in range(1, 101))
                discr = q*mp.qp(q, q)**24
                return e4**6-2*j0*e4**3*discr+(j0*j0+b0*b0)*discr**2
            gain = nu*mp.log(abs(W(qangle))/W(qreal))
            for n in range(1, 101):
                odd, even = radius**(2*n-1), radius**(2*n)
                gain += (2+48*nu)*mp.log(abs(1+odd*mp.exp((2*n-1)*1j*theta))/(1+odd))
                gain -= 48*nu*mp.log(abs(1-even*mp.exp(2*n*1j*theta))/(1-even))
            assert gain > mp.mpf(1)/20000
            values.append({'decimal_precision': digits, 'gain': mp.nstr(gain, 85)})
    assert abs(mp.mpf(values[0]['gain'])-mp.mpf(values[1]['gain'])) < mp.mpf('1e-80')
    return {'shape': {'J0': 22500, 'B0': 3000, 'nu': '161/1000000', 'r': '67/10000', 'theta': '3/20'},
            'numerical_values': values,
            'scope': 'Numerical leading-phase diagnostic with 100 series terms; no independently certified infinite-tail bound here.'}


def main():
    mp.mp.dps, mp.iv.dps = 180, 150
    results = {'scope': __doc__.strip(), 'AGM_steps': 24,
               'real_certificates': real_certificates(), 'vacuum_domain': vacuum_domain(),
               'rates_and_signs': rate_checks(), 'structure': structural_checks(),
               'failed_shape': failed_shape_diagnostic(),
               'all_executed_local_checks_passed': True,
               'full_0_11719_gap_theorem_independently_verified': False}
    Path(__file__).with_suffix('.json').write_text(json.dumps(results, indent=2)+'\n')
    print(json.dumps({key: value for key, value in results.items()
                      if key not in ['real_certificates', 'rates_and_signs']}, indent=2))
    print(json.dumps({key: value for key, value in results['rates_and_signs'].items()
                      if key not in ['stationary_brackets', 'selected_family_signs']}, indent=2))


if __name__ == '__main__':
    main()
