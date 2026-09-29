"""Independent selective checks of the visible Pro round 16 report.

Reconstructs algebra, AGM interval enclosures for the cross-family rates and
selected stationary signs, and numerical checks of the exact nome product.
Does not retrieve or execute Pro's attachments, certify the global Bernstein
inequalities, reconstruct the Barnes remainder proof, or certify the new gap
theorem. In particular, selected stationary signs are not continuum signs.
"""

import json
from fractions import Fraction as F
from pathlib import Path

import mpmath as mp
import sympy as sp


def iv(value):
    if isinstance(value, F):
        return mp.iv.mpf(value.numerator)/value.denominator
    return mp.iv.mpf(value)


def agm_interval(z, steps=18):
    """AGM(1,sqrt(1-z)); the geometric/arithmetic iterates bound its limit.

    Directed rounding propagates input uncertainty. No assertion that the
    last iterate equals the limiting AGM is needed.
    """
    a, b = iv(1), mp.iv.sqrt(1-z)
    for _ in range(steps):
        a, b = (a+b)/2, mp.iv.sqrt(a*b)
    return mp.iv.mpf([b.a, a.b])


def phase_iv(z, mu, nu):
    s = z*(1-z)
    j = 256*(1-s)**3/s**2
    t = agm_interval(z)/agm_interval(1-z)
    addition = mp.iv.log((j-37500)**2+10000**2)-2*mp.iv.log(s)
    return -mp.iv.log(256*s)/12-2*mp.iv.pi*(mu-iv(F(1, 12)))*t+nu*addition


def stationary_iv(z, nu):
    s, ds = z*(1-z), 1-2*z
    j = 256*(1-s)**3/s**2
    dj = 256*(-2/s**3+3/s**2-1)*ds
    df = 2*(j-37500)*dj/((j-37500)**2+10000**2)-2*ds/s
    return iv(F(1, 12))+(ds-12*nu*s*df)/(24*agm_interval(z)**2)


def stationary_mp(z, nu):
    s, ds = z*(1-z), 1-2*z
    j = 256*(1-s)**3/s**2
    dj = 256*(-2/s**3+3/s**2-1)*ds
    df = 2*(j-37500)*dj/((j-37500)**2+10000**2)-2*ds/s
    return mp.mpf(1)/12+mp.ellipk(z)**2/(6*mp.pi**2)*(ds-12*nu*s*df)


def outward(value, digits=22):
    """Render interval endpoints with outward decimal rounding."""
    scale = 10**digits
    left = int(mp.floor(mp.mpf(value.a)*scale))
    right = int(mp.ceil(mp.mpf(value.b)*scale))

    def decimal(n):
        sign = '-' if n < 0 else ''
        n = abs(n)
        return f'{sign}{n//scale}.{n%scale:0{digits}d}'

    return [decimal(left), decimal(right)]


def root_enclosure(nu, target, guesses):
    """Existence in a rational bracket, uniformly for the displayed boxes.

    The floating calculation locates a candidate only; signs of the endpoint
    residuals are checked with directed interval arithmetic. This does not
    assert global uniqueness or global monotonicity of the stationary map.
    """
    nu_mid = mp.mpf(nu.a)
    target_mid = mp.mpf(target.a)
    located = mp.findroot(lambda z: stationary_mp(z, nu_mid)-target_mid, guesses)
    radius = mp.mpf('1e-12')
    lower = mp.nstr(located-radius, 65)
    upper = mp.nstr(located+radius, 65)
    lo_res = stationary_iv(iv(lower), nu)-target
    hi_res = stationary_iv(iv(upper), nu)-target
    assert lo_res.a > 0 and hi_res.b < 0
    return iv([lower, upper]), {'bracket': [lower, upper],
                               'lower_residual': outward(lo_res),
                               'upper_residual': outward(hi_res)}


def rate_and_sign_checks():
    eps_box = iv(F(1, 10**15))
    nu1 = mp.iv.mpf([iv(F(1, 20000)).a, (iv(F(1, 20000))+eps_box).b])
    nu2 = mp.iv.mpf([iv(F(1, 10000)).a, (iv(F(1, 10000))+eps_box).b])
    r1, r2 = iv(F(1, 8))+3*nu1, iv(F(1, 8))+3*nu2
    z_l, root_proof = root_enclosure(nu2, r1, (mp.mpf('.0023'), mp.mpf('.0025')))
    z_h = iv('0.0023925802544308')  # A fixed exact rational probe.
    endpoint = lambda nu: -(1+8*nu)*mp.iv.log(2)
    low_rate = phase_iv(z_l, r1, nu2)
    high_rate = phase_iv(z_h, r2, nu1)+(iv(F(1, 4))+6*nu1)*mp.iv.log(1-z_h)
    upper_sigma = low_rate-endpoint(nu1)
    lower_sigma = endpoint(nu2)-high_rate
    sigma = iv(F(26647, 10**7))
    low_margin, high_margin = upper_sigma-sigma, sigma-lower_sigma
    assert low_margin.a > iv('2.9e-8').b
    assert high_margin.a > iv('2.9e-8').b
    selected = []
    for family, nu, gamma in [(1, nu1, F(1185054, 10**8)),
                              (2, nu2, F(1182025, 10**8))]:
        for name, target, guesses in [
                ('complete-vacuum stationary location', iv(0), (mp.mpf('.887'), mp.mpf('.889'))),
                ('primary at proposed threshold', iv('0.11759'), (mp.mpf('.10'), mp.mpf('.12')))]:
            z, proof = root_enclosure(nu, target, guesses)
            s = z*(1-z)
            profile = (2*z-1)*(s-4*iv(gamma)*(s+2))/(s*s*mp.iv.sqrt(s))
            assert profile.a > 0
            selected.append({'family': family, 'location': name,
                             'root_existence_check': proof,
                             'leading_kernel_sign_enclosure': outward(profile)})
    return {'parameter_box_width': '1e-15', 'AGM_steps': 18,
            'family_2_saddle_at_family_1_endpoint': root_proof,
            'fixed_high_energy_probe': '0.0023925802544308',
            'upper_allowed_sigma_L2_minus_E1': outward(upper_sigma),
            'lower_allowed_sigma_E2_minus_H1': outward(lower_sigma),
            'sigma': '0.0026647', 'low_layer_exponential_margin': outward(low_margin),
            'high_layer_exponential_margin': outward(high_margin),
            'selected_stationary_signs': selected,
            'scope': 'Uniform interval checks for these finite expressions; '
                     'not full-contour asymptotics or positivity of the functional.'}


def algebra_checks():
    z, u = sp.symbols('z u', positive=True)
    s = z*(1-z)
    tz = z/(z-1)
    j = 256*(1-s)**3/s**2
    assert sp.cancel(s.subs(z, tz)+s/(1-z)**3) == 0
    assert sp.cancel(j.subs(z, tz)-j) == 0
    p = (j-37500)**2+10000**2
    base = s**-2*p
    assert sp.cancel(base.subs(z, tz)/base-(1-z)**6) == 0
    for channel in [0, 1]:
        h = (256*s)**(-channel)
        assert sp.simplify(h.subs(z, tz)/h-(-1)**channel*(1-z)**(3*channel)) == 0
    # The transformation exponent 6m+3k exactly cancels the auxiliary shift
    # 2(d_i,k-c/8). Thus covariance has the extra sign (-1)^k.
    m, kappa, charge = sp.symbols('m kappa c')
    auxiliary_d = charge/8+3*m+3*kappa/2
    assert sp.expand(2*auxiliary_d-2-6*m-3*kappa-(charge/4-2)) == 0

    g = (sp.log((1+u**2/4)/(1+u**2))-u*sp.atan(u/2)
         +2*u*sp.atan(u)-sp.pi*u/2)
    g_prime = -sp.atan(u/2)+2*sp.atan(u)-sp.pi/2
    assert sp.simplify(sp.diff(g, u)-g_prime) == 0
    assert sp.simplify(sp.diff(g, u, 2)-6/((1+u**2)*(4+u**2))) == 0
    assert sp.limit(g_prime, u, sp.oo) == 0
    # At u=1 the pi terms cancel: G(1)=log(5/8)-atan(1/2).
    # Consecutive alternating partial sums give rational atan enclosures.
    partials = [sum((F((-1)**n, (2*n+1)*2**(2*n+1))
                     for n in range(count)), F(0)) for count in [80, 81]]
    atan = mp.iv.mpf([iv(min(partials)).a, iv(max(partials)).b])
    g1 = mp.iv.log(iv(F(5, 8)))-atan
    assert g1.b < iv('-0.9').a
    # G''>0 and G'(infinity)=0 imply G'<0. Convexity gives G(u)<=u G(1)
    # on [0,1], and monotonicity gives G(u)<=G(1) for u>=1.
    norm_decay = iv('0.06')-32*iv(F(1, 9900))*mp.iv.log(10)
    assert norm_decay.a > iv(F(1, 20)).b
    return {'multiplier_and_complementary_channel_covariance': 'passed',
            'complementary_phase_lower_bound':
                '(1+v)I0+(1-v)I1 >= 2 min(I0,I1), for -1<=v<=1 and I0,I1>0',
            'Barnes_rate_G_second_derivative': '6/((1+u^2)(4+u^2))',
            'G_at_one_enclosure': outward(g1),
            'G_le_minus_point9_min_u_one': 'verified analytically from convexity and monotonicity',
            'scope_of_G_check': 'Does not prove the claimed Barnes integrand bound or its uniform remainder.',
            'norm_exponent_margin_from_reported_component_bounds': outward(norm_decay)}


def nome_product_checks():
    """Compare the displayed product with theta/eta definitions at sample points.

    Numerical only. Does not certify the global modulus inequalities or a
    bound on a full spectral sum. Integral charges avoid branch ambiguity.
    """
    output = []
    for charge, strength, delta, tau in [
            (24, 1, mp.mpf('3.1'), mp.mpf('2.1')*1j),
            (48, 2, mp.mpf('6.3'), mp.mpf('.2')+mp.mpf('1.7')*1j),
            (120, 1, mp.mpf('14.2'), mp.mpf('.4')+mp.mpf('.65')*1j)]:
        q = mp.exp(2j*mp.pi*tau)
        half_nome = mp.exp(1j*mp.pi*tau)
        theta2, theta3, theta4 = [mp.jtheta(n, 0, half_nome) for n in [2, 3, 4]]
        lam = (theta2/theta3)**4
        s = lam*(1-lam)
        eta = mp.exp(1j*mp.pi*tau/12)*mp.qp(q, q)
        e4 = (theta2**8+theta3**8+theta4**8)/2
        discr = eta**24
        w = e4**6-75000*e4**3*discr+1506250000*discr**2
        j = 256*(1-s)**3/s**2
        b = s**(-2*strength)*((j-37500)**2+10000**2)**strength
        primary = (256*s)**(-charge//12)*mp.exp(
            2j*mp.pi*tau*(delta-mp.mpf(charge-1)/12))/eta**2
        lhs = b*primary
        rhs = (mp.mpf(2)**(-charge-8*strength)*mp.exp(
            2j*mp.pi*tau*(delta-mp.mpf(charge)/8-3*strength))*w**strength
            *mp.qp(-half_nome, q)**(2*charge+48*strength)
            *mp.qp(q, q)**(-48*strength-2))
        relative_error = abs(lhs/rhs-1)
        assert relative_error < mp.mpf('1e-90')
        output.append({'c': charge, 'm': strength, 'Delta': str(delta),
                       'tau': str(tau), 'relative_error': mp.nstr(relative_error, 10)})
    return {'samples': output, 'numerical_only': True,
            'complete_vacuum_factor': 'Multiplication by (1-q)^2 removes two n=1 inverse factors.'}


def main():
    mp.mp.dps = 130
    mp.iv.dps = 110
    results = {'scope': __doc__.strip(), 'algebra': algebra_checks(),
               'interval_rates_and_selected_signs': rate_and_sign_checks(),
               'nome_product': nome_product_checks(),
               'all_executed_local_checks_passed': True,
               'full_new_gap_theorem_independently_verified': False}
    Path(__file__).with_suffix('.json').write_text(json.dumps(results, indent=2)+'\n')
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
