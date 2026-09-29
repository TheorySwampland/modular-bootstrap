"""Independent selective checks of the visible Pro round 17 report.

Checks the corrected vacuum-domain inequality, exact real-phase Bernstein
certificates, new parameter/rate intervals, and the neighboring-family overlap
expansion. Does not execute Pro attachments or certify the full new 0.11756
gap theorem, the complex-contour certificates, or the Barnes remainder proof.
"""

import importlib.util
import json
from fractions import Fraction as F
from math import comb
from pathlib import Path

import mpmath as mp
import sympy as sp


spec = importlib.util.spec_from_file_location('round16', Path(__file__).with_name('round-16-checks.py'))
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
original_agm = prior.agm_interval
prior.agm_interval = lambda z: original_agm(z, steps=22)
iv, outward = prior.iv, prior.outward
phase_iv, stationary_iv = prior.phase_iv, prior.stationary_iv


def bernstein_coefficients(expr, variable, lower=F(0), upper=F(1)):
    x = sp.Symbol('x')
    polynomial = sp.Poly(sp.expand(expr.subs(variable, lower+(upper-lower)*x)), x)
    degree = polynomial.degree()
    powers = [F(polynomial.nth(k)) for k in range(degree+1)]
    return [sum((powers[j]*F(comb(k, j), comb(degree, j)) for j in range(k+1)), F(0))
            for k in range(degree+1)]


def split_half(coefficients):
    rows = [coefficients]
    while len(rows[-1]) > 1:
        rows.append([(left+right)/2 for left, right in zip(rows[-1], rows[-1][1:])])
    return [row[0] for row in rows], [row[-1] for row in reversed(rows)]


def certify_polynomial(expr, variable, lower=F(0), upper=F(1),
                       minimum=F(1, 100), maximum=None):
    queue = [(lower, upper, bernstein_coefficients(expr, variable, lower, upper), 0)]
    leaves = []
    while queue:
        a, b, coefficients, depth = queue.pop()
        lo, hi = min(coefficients), max(coefficients)
        if lo > minimum and (maximum is None or hi < maximum):
            leaves.append({'interval': [str(a), str(b)],
                           'minimum_Bernstein_coefficient': str(lo),
                           'maximum_Bernstein_coefficient': str(hi)})
        else:
            assert depth < 20, 'Uncertified interval; do not silently skip a failed subdivision.'
            left, right = split_half(coefficients)
            middle = (a+b)/2
            queue.extend([(a, middle, left, depth+1), (middle, b, right, depth+1)])
    return {'number_of_leaves': len(leaves), 'leaves': leaves,
            'minimum_coefficient_over_leaves': str(min(F(leaf['minimum_Bernstein_coefficient']) for leaf in leaves)),
            'maximum_coefficient_over_leaves': str(max(F(leaf['maximum_Bernstein_coefficient']) for leaf in leaves))}


def real_phase_certificates():
    s, z, nu = sp.symbols('s z nu')
    h = ((1-s)**6-sp.Rational(75000, 256)*s**2*(1-s)**3
         +sp.Rational(1506250000, 256**2)*s**4)
    h_certificate = certify_polynomial(h, s, F(0), F(1, 4), maximum=F(92))
    sz = z*(1-z)
    polynomial = ((1-72*nu)*h-12*nu*(1-z)*(1-2*z)*sp.diff(h, s)).subs(s, sz)
    endpoint_certificates = [
        {'nu': str(value), 'certificate': certify_polynomial(polynomial.subs(nu, value), z)}
        for value in [F(0), F(1, 9900)]]
    # P is affine in nu, so its endpoint certificates cover the full nu interval.
    bracket = (1-2*z)*(1+72*nu)-12*nu*sz*(1-2*z)*sp.diff(h, s).subs(s, sz)/h.subs(s, sz)
    plus_bracket = bracket+(3+72*nu)*z
    expected = 1+72*nu+z*polynomial/h.subs(s, sz)
    assert sp.cancel(plus_bracket-expected) == 0
    # K >= pi/2 and H < 92 now give M+ >= r + z/(24*100*92).
    assert 24*100*92 == 220800
    return {'H_bounds': '1/100 < H(s) < 92 on [0,1/4]',
            'H_certificate': h_certificate,
            'real_phase_polynomial_certificates_at_nu_endpoints': endpoint_certificates,
            'all_intermediate_nu_covered_by_affinity': True,
            'M_plus_margin_denominator': 220800,
            'M_minus_bound': 'Follows by z -> 1-z reflection of the positive plus bracket.'}


def vacuum_domain_certificate():
    numax = iv(F(1, 9900))
    coefficient = iv(F(1, 12))+6*numax
    positive_constant = numax*(mp.iv.log(92)+16*mp.iv.log(2))
    small_upper = -coefficient*mp.iv.log(1-iv(F(1, 50)))+positive_constant
    assert small_upper.b < iv(F(1, 20)).a
    a, b = F(1, 50), F(111, 125)
    uppers = []
    for index in range(100):
        left, right = a+(b-a)*F(index, 100), a+(b-a)*F(index+1, 100)
        z_left = iv(left)
        t_left = prior.agm_interval(z_left)/prior.agm_interval(1-z_left)
        g_left = mp.iv.log(16/z_left)-mp.iv.pi*t_left
        upper = -coefficient*mp.iv.log(1-iv(right))-g_left/6+positive_constant
        assert upper.b < iv(F(1, 20)).a
        uppers.append(upper)
    worst = max(uppers, key=lambda value: mp.mpf(value.b))
    z_bad, nu_bad = iv(F(19, 20)), iv(F(1, 10000))
    unrestricted_counterexample = phase_iv(z_bad, iv(0), nu_bad)+(iv(F(1, 4))+6*nu_bad)*mp.iv.log(z_bad)
    assert unrestricted_counterexample.a > iv(F(1, 20)).b
    return {'domain_z': '(0,111/125]', 'nu_domain_checked': '[1/20000,1/9900]',
            'small_z_interval': '(0,1/50]', 'small_z_upper_bound': outward(small_upper),
            'remaining_rational_subintervals': 100, 'maximum_subinterval_upper_enclosure': outward(worst),
            'unrestricted_inequality_counterexample': {
                'z': '19/20', 'nu': '1/10000', 'value_enclosure': outward(unrestricted_counterexample)},
            'analytic_inputs': 'g(0)=0, g increasing from K(z)<=pi/(2sqrt(1-z)); certified H<92.'}


def enclose_root(nu, target, guesses, radius='2e-19'):
    found = mp.findroot(lambda z: prior.stationary_mp(z, mp.mpf(nu.a))-mp.mpf(target.a), guesses)
    lower, upper = [mp.nstr(found+sign*mp.mpf(radius), 80) for sign in [-1, 1]]
    low_res, high_res = stationary_iv(iv(lower), nu)-target, stationary_iv(iv(upper), nu)-target
    assert low_res.a > 0 and high_res.b < 0
    return iv([lower, upper]), {'root_bracket': [lower, upper],
                                'lower_residual': outward(low_res, 28),
                                'upper_residual': outward(high_res, 28)}


def new_parameter_checks():
    central = [F(23, 250000), F(49, 500000)]
    boxes = [mp.iv.mpf([iv(v).a, (iv(v)+iv(F(1, 10**22))).b]) for v in central]
    nu1, nu2 = boxes
    r1, r2 = iv(F(1, 8))+3*nu1, iv(F(1, 8))+3*nu2
    z_l, root_record = enclose_root(nu2, r1, (mp.mpf('.00028'), mp.mpf('.00030')))
    z_h = iv('0.00028728424355747245437440171')
    endpoint = lambda nu: -(1+8*nu)*mp.iv.log(2)
    left = phase_iv(z_l, r1, nu2)-endpoint(nu1)
    right = endpoint(nu2)-(phase_iv(z_h, r2, nu1)+(iv(F(1, 4))+6*nu1)*mp.iv.log(1-z_h))
    sigma = iv(F(396115847, 10**12))
    first_margin, second_margin = left-sigma, sigma-right
    assert first_margin.a > iv('9e-12').b
    assert second_margin.a > iv('9e-12').b
    def gamma_boundary(z):
        s = z*(1-z)
        return s/(4*(s+2))
    parameters = []
    for index, nu, gamma, zbound, mapbound in [
            (1, nu1, F(1185230, 10**8), '0.11210072', '0.117559999707'),
            (2, nu2, F(1184861, 10**8), '0.11203767', '0.117559999388')]:
        zvac, proof = enclose_root(nu, iv(0), (mp.mpf('.887'), mp.mpf('.889')))
        zb = iv(zbound)
        value = stationary_iv(zb, nu)
        assert value.b < iv(mapbound).a
        primary_margin, vacuum_margin = iv(gamma)-gamma_boundary(zb), gamma_boundary(zvac)-iv(gamma)
        assert primary_margin.a > 0 and vacuum_margin.a > 0
        vacuum_phase = phase_iv(zvac, iv(0), nu)
        assert vacuum_phase.a > iv(F(3, 50)).b
        temperatures = [prior.agm_interval(z)/prior.agm_interval(1-z) for z in [zb, zvac]]
        nomes = [mp.iv.exp(-mp.iv.pi*t) for t in temperatures]
        assert nomes[0].b < iv(F(1, 128)).a
        assert nomes[1].a > iv('.133').b and nomes[1].b < iv('.135').a
        parameters.append({'family': index, 'vacuum_root': proof, 'primary_boundary_z': zbound,
                           'map_at_primary_boundary': outward(value),
                           'primary_gamma_margin': outward(primary_margin),
                           'vacuum_gamma_margin': outward(vacuum_margin),
                           'vacuum_stationary_phase': outward(vacuum_phase),
                           'primary_nome_at_boundary': outward(nomes[0]), 'vacuum_nome': outward(nomes[1])})
    return {'nu_boxes': [[str(value), str(value+F(1, 10**22))] for value in central],
            'low_saddle': root_record, 'high_probe_exact_rational': '0.00028728424355747245437440171',
            'sigma': '0.000396115847',
            'L2_minus_E1': outward(left), 'E2_minus_H1': outward(right),
            'first_exponential_margin': outward(first_margin), 'second_exponential_margin': outward(second_margin),
            'parameters': parameters,
            'scope': 'Finite interval expressions and selected signs; not a full functional-sign certificate.'}


def local_overlap_expansion():
    z, s, nu, j0, b0, e = sp.symbols('z s nu J0 B0 e', real=True)
    r = sp.Rational(1, 8)+3*nu
    # Derive g and the endpoint coefficients from the elliptic and multiplier series.
    elliptic_s = 1+z/4+sp.Rational(9, 64)*z**2+sp.Rational(25, 256)*z**3
    gp = sp.series((1/((1-z)*elliptic_s**2)-1)/z, z, 0, 3).removeO()
    g = sp.integrate(gp, z)
    assert sp.expand(g-(z/2+sp.Rational(13, 64)*z**2+sp.Rational(23, 192)*z**3)) == 0
    h = (1-s)**6-j0*s**2*(1-s)**3/128+(j0**2+b0**2)*s**4/256**2
    log_h = sp.series(sp.log(h.subs(s, z*(1-z))), z, 0, 4).removeO()
    fseries = sp.series(-(sp.Rational(1, 12)+6*nu)*sp.log(1-z)
                        +(sp.Rational(1, 12)+6*nu)*g+nu*log_h, z, 0, 4).removeO().expand()
    u = sp.Rational(15, 256)+(924-j0)*nu/128
    v = sp.Rational(29, 768)+(860-j0)*nu/128
    assert sp.expand(fseries-(r*z+u*z**2+v*z**3)) == 0
    # Rescale z=e*y, e=3*delta. Nonzero leading derivatives justify analytic
    # stationary branches by the implicit function theorem. Only the next
    # stationary correction is needed for the cubic stationary-value term.
    a0 = 2/r
    a_l = -2*u*a0**2/r
    a_h = 2*(u-r)*a0**2/r+a0/r
    zl, zh = a0*e+a_l*e**2, a0*e+a_h*e**2
    low_derivative = -2*e/z+sp.diff(fseries.subs(nu, nu+e/3), z)-2*e*sp.diff(g, z)
    high_derivative = 2*e/z+sp.diff(fseries, z)+2*e*sp.diff(g, z)-2*r/(1-z)
    for derivative, point in [(low_derivative, zl), (high_derivative, zh)]:
        residual = sp.series(derivative.subs(z, point), e, 0, 2).removeO()
        assert sp.simplify(residual) == 0
    # Expand each part separately to avoid carrying a large rational expression.
    terms = [fseries.subs({nu: nu+e/3, z: zl}), -2*e*g.subs(z, zl),
             fseries.subs(z, zh), 2*e*g.subs(z, zh), 2*r*sp.log(1-zh),
             2*e*sp.log((a0+a_h*e)/(a0+a_l*e))]
    width_series = sum(sp.series(term, e, 0, 4).removeO() for term in terms).expand()
    c2 = 18/r**2*(sp.Rational(7, 64)-(j0-828)*nu/32)
    assert sp.simplify(width_series.coeff(e, 0)) == 0
    assert sp.simplify(width_series.coeff(e, 1)) == 0
    assert sp.simplify(9*width_series.coeff(e, 2)-c2) == 0
    assert sp.simplify(27*width_series.coeff(e, 3)-sp.diff(c2, nu)/2) == 0
    critical = F(7, 73344)
    assert sp.simplify(c2.subs({j0: 37500, nu: critical})) == 0
    cubic_critical = sp.factor(sp.diff(c2, nu).subs({j0: 37500, nu: critical})/2)
    assert cubic_critical < 0
    zvac, root_record = enclose_root(iv(critical), iv(0), (mp.mpf('.887'), mp.mpf('.889')))
    reflected = stationary_iv(1-zvac, iv(critical))
    assert reflected.a > iv('0.11755787065').b and reflected.b < iv('0.11755787067').a
    return {'endpoint_g_series': str(g), 'F_nu_coefficients_independently_derived': [str(r), str(u), str(v)],
            'C2': '18/(1/8+3*nu)^2 * (7/64-(J0-828)*nu/32)',
            'cubic_coefficient': 'C2_prime(nu)/2', 'quadratic_and_cubic_overlap_identity': 'passed',
            'B0_absent_through_cubic_order': True, 'critical_nu': str(critical),
            'critical_nu_decimal': outward(iv(critical)), 'critical_cubic_coefficient': str(cubic_critical),
            'critical_vacuum_root': root_record, 'reflected_coefficient_diagnostic': outward(reflected),
            'scope': 'Local two-rate comparison, not an optimum or no-go theorem for all functionals.'}


def main():
    mp.mp.dps = 170
    mp.iv.dps = 140
    results = {'scope': __doc__.strip(), 'AGM_steps': 22,
               'real_phase_certificates': real_phase_certificates(),
               'corrected_vacuum_domain': vacuum_domain_certificate(),
               'new_parameters': new_parameter_checks(),
               'local_overlap': local_overlap_expansion(),
               'all_executed_local_checks_passed': True,
               'full_0_11756_gap_theorem_independently_verified': False}
    Path(__file__).with_suffix('.json').write_text(json.dumps(results, indent=2)+'\n')
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
