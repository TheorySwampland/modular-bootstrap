"""Independent selective reconstruction of the public Pro round 20 report.

Verifies the bounded-center argument's identities and numerical constants,
selected mixed-shape stationary brackets and cycle gains, real-domain bounds,
and normalization arithmetic. Does not reconstruct the 126,269 joint complex
certificate rectangles, prove the uniform Barnes lemma, or verify the full
0.11688 gap theorem. Pro's attachments are not used or executed.
"""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

import mpmath as mp
import sympy as sp


spec = importlib.util.spec_from_file_location('round19', Path(__file__).with_name('round-19-checks.py'))
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
iv, outward, agm = old.iv, old.outward, old.agm
SHAPES = [(21000, 6000, F(11692, 10**9)),
          (21000, 16000, F(231413, 10**9)),
          (23000, 2500, F(121173, 10**9)),
          (23000, 6000, F(46115, 10**9)),
          (23000, 10000, F(197463, 10**9)),
          (25000, 2500, F(57864, 10**9))]
N0 = sum((row[2] for row in SHAPES), F(0))
SCALES = [F(1), F(10001, 10000), F(5001, 5000)]


def j_value(z):
    s = z*(1-z)
    return 256*(1-s)**3/s**2


def stationary(z, strengths, plus=False, point=False):
    s, ds = z*(1-z), 1-2*z
    j = j_value(z)
    dj = 256*(-2/s**3+3/s**2-1)*ds
    df = sum((n*(2*(j-J)*dj/((j-J)**2+B**2)-2*ds/s)
              for (J, B, _), n in zip(SHAPES, strengths)), 0)
    inv24agm2 = mp.ellipk(z)**2/(6*mp.pi**2) if point else 1/(24*agm(z)**2)
    one12 = mp.mpf(1)/12 if point else iv(F(1, 12))
    value = one12+(ds-12*s*df)*inv24agm2
    if plus:
        one4 = mp.mpf(1)/4 if point else iv(F(1, 4))
        value += 12*(one4+6*sum(strengths))*z*inv24agm2
    return value


def phase(z, mu, strengths):
    s, j = z*(1-z), j_value(z)
    t = agm(z)/agm(1-z)
    deformation = sum((n*(mp.iv.log((j-J)**2+B**2)-2*mp.iv.log(s))
                       for (J, B, _), n in zip(SHAPES, strengths)), iv(0))
    return -mp.iv.log(256*s)/12-2*mp.iv.pi*(mu-iv(F(1, 12)))*t+deformation


def root_bracket(strengths, target, guesses, plus=False):
    centers = [mp.mpf(n.a) for n in strengths]
    located = mp.findroot(lambda z: stationary(z, centers, plus, point=True)-mp.mpf(target.a), guesses)
    lower, upper = [mp.nstr(located+sign*mp.mpf('2e-21'), 85) for sign in [-1, 1]]
    residuals = [stationary(iv(z), strengths, plus)-target for z in [lower, upper]]
    if plus:
        assert residuals[0].b < 0 and residuals[1].a > 0
    else:
        assert residuals[0].a > 0 and residuals[1].b < 0
    return iv([lower, upper]), {'bracket': [lower, upper],
                               'fixed_rational_probe': mp.nstr(located, 85),
                               'lower_residual': outward(residuals[0]),
                               'upper_residual': outward(residuals[1])}


def geometry_and_rates():
    boxes = [[mp.iv.mpf([iv(L*n).a, (iv(L*n)+iv(F(1, 10**24))).b])
              for _, _, n in SHAPES] for L in SCALES]
    for strengths in boxes:
        for strength, (_, _, n) in zip(strengths, SHAPES):
            assert strength.a > iv(F(999, 1000)*n).b
            assert strength.b < iv(F(1001, 1000)*n).a
    totals = [sum(row, iv(0)) for row in boxes]
    thresholds = [iv(F(1, 8))+3*n for n in totals]
    families = []
    zb, gamma = iv(F(1069921, 10**7)), iv(F(113989, 10**7))
    G0 = lambda z: z*(1-z)/(4*(z*(1-z)+2))
    for i, strengths in enumerate(boxes):
        zv, proof = root_bracket(strengths, iv(0), (mp.mpf('.892'), mp.mpf('.894')))
        m_boundary = stationary(zb, strengths)
        assert m_boundary.b < iv(F(1461, 12500)).a
        primary_margin, vacuum_margin = gamma-G0(zb), G0(zv)-gamma
        assert min(primary_margin.a, vacuum_margin.a) > iv(F(1, 4000000)).b
        vp = phase(zv, iv(0), strengths)
        assert vp.a > iv('.08').b
        nomes = [mp.iv.exp(-mp.iv.pi*agm(z)/agm(1-z)) for z in [zb, zv]]
        assert nomes[0].b < iv(F(1, 128)).a
        assert nomes[1].a > iv('.1355').b and nomes[1].b < iv('.137').a
        families.append({'family': i+1, 'vacuum_root': proof,
                         'M_at_primary_endpoint': outward(m_boundary),
                         'primary_sign_margin': outward(primary_margin),
                         'vacuum_sign_margin': outward(vacuum_margin),
                         'vacuum_phase': outward(vp),
                         'primary_nome': outward(nomes[0]), 'vacuum_nome': outward(nomes[1])})
    E = lambda n: -(1+8*n)*mp.iv.log(2)
    edges = [(0, 1), (1, 2), (2, 0)]
    gains, probes = [], []
    weights = [iv(F(300691, 25000000000)), iv(F(300691, 50000000000)), iv(0)]
    for i, j in edges:
        plus = j < i
        guess = 6*abs(mp.mpf(totals[j].a)-mp.mpf(totals[i].a))/mp.mpf(thresholds[j].a)
        z, proof = root_bracket(boxes[j], thresholds[i], (guess*mp.mpf('.9'), guess*mp.mpf('1.1')), plus)
        if plus:
            z = iv(proof['fixed_rational_probe'])
        value = phase(z, thresholds[i], boxes[j])-E(totals[i])
        if plus:
            value += (iv(F(1, 4))+6*totals[j])*mp.iv.log(1-z)
        gains.append(value)
        probes.append({'edge': f'{i+1}->{j+1}', 'bracket': proof,
                       'uses_fixed_probe': plus, 'gain': outward(value)})
    margins = [weights[j]+gain-weights[i] for (i, j), gain in zip(edges, gains)]
    assert all(x.a > iv('1.84e-7').b for x in margins)
    assert sum(gains, iv(0)).a > iv('5.5e-7').b
    return {'N0_exact': str(N0), 'families': families, 'cycle': probes,
            'cycle_sum': outward(sum(gains, iv(0))),
            'cycle_margins': [outward(x) for x in margins],
            'scope': 'Uniform finite parameter-box brackets and selected rates; no classification of all stationary branches or independent full-contour sign proof.'}


def real_domain_checks():
    s = sp.symbols('s')
    certificates = []
    for J, B, _ in SHAPES:
        h = ((1-s)**3-sp.Rational(J, 256)*s**2)**2+sp.Rational(B**2, 65536)*s**4
        certificates.append({'J': J, 'B': B,
            'H_certificate': old.certify(h, s, F(0), F(1, 4), minimum=F(0), maximum=F(128))})
    nmax = iv(F(1001, 1000)*N0)
    start, end = F(1, 50), F(447, 500)
    constant = nmax*(mp.iv.log(128)+16*mp.iv.log(2))
    alpha = iv(F(1, 12))+6*nmax
    small = -alpha*mp.iv.log(1-iv(start))+constant
    assert small.b < iv('.06').a
    upper_values = []
    for i in range(300):
        left, right = [start+(end-start)*F(i+k, 300) for k in [0, 1]]
        zl = iv(left)
        g = mp.iv.log(16/zl)-mp.iv.pi*agm(zl)/agm(1-zl)
        upper = -alpha*mp.iv.log(1-iv(right))-g/6+constant
        assert upper.b < iv('.06').a
        upper_values.append(upper)
    return {'H_certificates': certificates,
            'vacuum_real_domain': '(0,0.894]', 'rational_cells': 300,
            'small_z_upper': outward(small),
            'maximum_upper': outward(max(upper_values, key=lambda x: mp.mpf(x.b))),
            'analytic_input': 'g(z)>=0 and increasing, as in the earlier real-vacuum argument.',
            'mixed_real_derivative_inequality_19_independently_verified': False}


def structural_checks():
    z, J, B = sp.symbols('z J B', real=True)
    s = z*(1-z)
    j = 256*(1-s)**3/s**2
    ds = 1-2*z
    direct = 2*(j-J)*sp.diff(j, z)/((j-J)**2+B**2)-2*ds/s
    claimed = 2*(-ds/s)*(1+(2+s)*j*(j-J)/((1-s)*((j-J)**2+B**2)))
    assert sp.cancel(direct-claimed) == 0
    x, b, jj, ss = sp.symbols('x b jj ss')
    bracket = 1-(2+ss)*jj*x/((1-ss)*(x**2+b**2))
    assert sp.cancel(bracket*(x**2+b**2)-(x**2+b**2-(2+ss)/(1-ss)*jj*x)) == 0
    reflected_checks = old.mixed_shape_identities()
    # Numerical location is used only to propose a rational interval.
    located = mp.findroot(lambda zz: j_value(zz)-25000, (mp.mpf('.9'), mp.mpf('.91')))
    lower, upper = [mp.nstr(located+sign*mp.mpf('1e-65'), 100) for sign in [-1, 1]]
    residuals = [j_value(iv(zz))-25000 for zz in [lower, upper]]
    assert residuals[0].b < 0 and residuals[1].a > 0
    vb = iv([lower, upper])
    t = agm(vb)/agm(1-vb)
    coefficient = (1+t*t)/12
    assert coefficient.a > iv('.1156088102551578631').b
    growth = mp.iv.pi/(mp.iv.sqrt(3*iv('0.0001'))*mp.iv.log(10))
    assert growth.a > iv('78.77').b
    # The polynomial identity underlying the divided-difference formula.
    u = sp.symbols('u')
    for d in range(1, 49):
        assert sp.expand(sp.chebyshevt(2*d, u)-1+2*(1-u*u)*sp.chebyshevu(d-1, u)**2) == 0
    return {'shape_derivative_identity_33': 'exact symbolic residual zero',
            'negative_derivative_condition_32': 'exact symbolic residual zero',
            'reflection_identity': reflected_checks['reflection_identity'],
            'j_equals_25000_root_bracket': [lower, upper],
            'j_root_endpoint_residuals': [outward(x, 100) for x in residuals],
            'reflected_coefficient_at_j_25000': outward(coefficient),
            'necessary_log10_Jmax_at_epsilon_1e_minus_4': outward(growth),
            'Chebyshev_divided_difference_identity': 'exact for all separations 1 through 48',
            'scope': 'Necessary condition for finite nonnegative quadratic mixtures and their reflected vacuum saddle; not an obstruction to all functionals or spectra.'}


def arithmetic_checks():
    assert N0 == F(16643, 25000000)
    norm_exponent = 25*mp.iv.log(10)*iv(F(1001, 1000)*N0)-iv('.08')
    assert norm_exponent.b < -iv(F(1, 25)).b
    # Conditional consequences of the report's global joint G bounds.
    nmin = iv(F(999, 1000)*N0)
    primary = 2+48*nmin-iv(F(19, 10))
    r = iv('.1355')
    vacuum = (2+48*nmin-1)*r/(1+r)**2
    assert primary.a > iv('.1').b and vacuum.a > iv('.1').b
    cauchy_checks = []
    for R in [F(1, 1000), F(1, 20)]:
        # |D(q)| <= R exp(24R/(1-R)) < 4R on |q|=R.
        factor = mp.iv.exp(24*iv(R)/(1-iv(R)))
        assert factor.b < 4
        cauchy_checks.append({'R': str(R), 'D_over_R_upper': outward(factor)})
    return {'normalization_exponent': outward(norm_exponent),
            'primary_damping_coefficient_if_joint_certificate_holds': outward(primary),
            'vacuum_damping_coefficient_if_joint_certificate_holds': outward(vacuum),
            'Cauchy_discriminant_bounds': cauchy_checks,
            'joint_complex_contour_certificates_independently_verified': False}


def main():
    mp.mp.dps, mp.iv.dps = 180, 150
    result = {'scope': __doc__.strip(), 'interval_decimal_precision': 150, 'AGM_steps': 24,
              'geometry_and_rates': geometry_and_rates(), 'real_domains': real_domain_checks(),
              'structural': structural_checks(), 'arithmetic': arithmetic_checks(),
              'all_executed_local_checks_passed': True,
              'full_0_11688_gap_theorem_independently_verified': False}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    compact = {'all_executed_local_checks_passed': True,
               'full_0_11688_gap_theorem_independently_verified': False,
               'cycle_sum': result['geometry_and_rates']['cycle_sum'],
               'cycle_margins': result['geometry_and_rates']['cycle_margins'],
               'vacuum_real_upper': result['real_domains']['maximum_upper'],
               'structural': result['structural'], 'arithmetic': result['arithmetic']}
    print(json.dumps(compact, indent=2))


if __name__ == '__main__':
    main()
