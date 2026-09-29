"""Independent selective checks of the visible Pro round 19 report.

Checks real certificates, new three-family rates/signs, explicit Cauchy-tail
bounds, and the mixed-shape reflection/affinity identities. A failed stronger
shape is checked numerically. Does not run Pro attachments, reconstruct the
full bivariate Bernstein certificate, or certify the claimed 0.11714 theorem.
"""

import importlib.util
import json
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path

import mpmath as mp
import sympy as sp


spec = importlib.util.spec_from_file_location('round18', Path(__file__).with_name('round-18-checks.py'))
r18 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r18)
iv, outward, agm = r18.iv, r18.outward, r18.agm
phase, stationary, root_bracket = r18.phase, r18.stationary, r18.root_bracket
certify = r18.old.certify_polynomial


def real_certificates():
    s, z, nu = sp.symbols('s z nu')
    h = ((1-s)**6-sp.Rational(46000, 256)*s**2*(1-s)**3
         +sp.Rational(545000000, 256**2)*s**4)
    hz = h.subs(s, z*(1-z))
    p = ((1-72*nu)*h-12*nu*(1-z)*(1-2*z)*sp.diff(h, s)).subs(s, z*(1-z))
    certificates = []
    for n in [F(0), F(1, 5400)]:
        pn = p.subs(nu, n)
        # The plus bracket is 1+72nu+zP/H. This numerator proves its local increase.
        derivative_numerator = sp.expand((pn+z*sp.diff(pn, z))*hz-z*pn*sp.diff(hz, z))
        certificates.append({'nu': str(n),
            'P_above_one_hundredth': certify(pn, z),
            'P_above_seven_tenths_H': certify(pn-sp.Rational(7, 10)*hz, z, minimum=F(0)),
            'plus_bracket_derivative_on_small_interval': certify(derivative_numerator, z, F(0), F(1, 100000), minimum=F(0))})
    return {'H_certificate': certify(h, s, F(0), F(1, 4), maximum=F(34)),
            'nu_endpoint_certificates': certificates,
            'all_intermediate_nu_covered_by_affinity': True,
            'M_plus_bounds': ['M_plus >= r + z/81600', 'M_plus > r + 7*z/240 for z>0'],
            'high_real_global_maximum_argument':
                'M_plus strictly increases on [0,1e-5]; for z>=1e-5 it exceeds r+7e-5/240, above every receiver threshold used here. Together with the certified crossing bracket this gives a unique global high-real maximum.'}


def vacuum_domain():
    nu, begin, end = iv(F(1, 5400)), F(1, 50), F(223, 250)
    alpha = iv(F(1, 12))+6*nu
    constant = nu*(mp.iv.log(34)+16*mp.iv.log(2))
    small = -alpha*mp.iv.log(1-iv(begin))+constant
    assert small.b < iv('.05').a
    bounds = []
    for n in range(200):
        left, right = begin+(end-begin)*F(n, 200), begin+(end-begin)*F(n+1, 200)
        zl = iv(left)
        g = mp.iv.log(16/zl)-mp.iv.pi*agm(zl)/agm(1-zl)
        upper = -alpha*mp.iv.log(1-iv(right))-g/6+constant
        assert upper.b < iv('.05').a
        bounds.append(upper)
    return {'z_domain': '(0,0.892]', 'nu_domain': '[0,1/5400]',
            'small_z_upper': outward(small), 'rational_cells_after_small_interval': 200,
            'maximum_upper_enclosure': outward(max(bounds, key=lambda x: mp.mpf(x.b)))}


def rate_checks():
    centers = [F(4628, 25000000), F(9257, 50000000), F(4629, 25000000)]
    boxes = [mp.iv.mpf([iv(n).a, (iv(n)+iv(F(1, 10**24))).b]) for n in centers]
    thresholds = [iv(F(1, 8))+3*n for n in boxes]
    assert max(mp.mpf(x.b) for x in boxes) < mp.mpf(1)/5400
    # This validates the exterior step in the global maximum argument above.
    assert (thresholds[2]-thresholds[0]).b < (iv(F(7, 240))*iv('1e-5')).a
    E = lambda n: -(1+8*n)*mp.iv.log(2)
    gains, fixed_gains, roots = {}, {}, {}
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            plus = j < i
            guess = 6*abs(mp.mpf(boxes[j].a)-mp.mpf(boxes[i].a))/mp.mpf(thresholds[j].a)
            z, proof = root_bracket(boxes[j], thresholds[i], (guess*mp.mpf('.9'), guess*mp.mpf('1.1')), plus)
            value = phase(z, thresholds[i], boxes[j])-E(boxes[i])
            if plus:
                assert z.b < iv('1e-5').a
                value += (iv(F(1, 4))+6*boxes[j])*mp.iv.log(1-z)
                probe = iv(proof['fixed_rational_probe'])
                fixed_gains[(i, j)] = (phase(probe, thresholds[i], boxes[j])
                    +(iv(F(1, 4))+6*boxes[j])*mp.iv.log(1-probe)-E(boxes[i]))
            gains[(i, j)] = value
            roots[f'{i+1}->{j+1}'] = proof
    cycle = [(0, 1), (1, 2), (2, 0)]
    chosen = [gains[(0, 1)], gains[(1, 2)], fixed_gains[(2, 0)]]
    weights = [iv(F(389929451, 10**14)), iv(F(24370591, 12500000000000)), iv(0)]
    margins = [weights[j]+a-weights[i] for (i, j), a in zip(cycle, chosen)]
    assert all(x.a > iv('55e-9').b for x in margins)
    cycle_sum = sum(chosen, iv(0))
    assert cycle_sum.a > iv('1.6e-7').b
    pair_sums = {f'{i+1}<->{j+1}': gains[(i, j)]+gains[(j, i)] for i, j in [(0, 1), (1, 2), (0, 2)]}
    assert all(x.b < 0 for x in pair_sums.values())
    signs = []
    for i, gamma, boundary in [
            (0, F(1157312430079, 10**14), '0.108948215681'),
            (1, F(1157306785386, 10**14), '0.108947297214'),
            (2, F(1157301141622, 10**14), '0.108946378945')]:
        zv, proof = root_bracket(boxes[i], iv(0), (mp.mpf('.890'), mp.mpf('.892')))
        zb = iv(boundary)
        G = lambda z: z*(1-z)/(4*(z*(1-z)+2))
        value = stationary(zb, boxes[i])
        assert value.b < iv('.11714').a
        pg, vg = iv(gamma)-G(zb), G(zv)-iv(gamma)
        assert pg.a > iv('5.9e-8').b and vg.a > iv('5.9e-8').b
        vp = phase(zv, iv(0), boxes[i])
        assert vp.a > iv('.065').b
        nomes = [mp.iv.exp(-mp.iv.pi*agm(z)/agm(1-z)) for z in [zb, zv]]
        assert nomes[0].b < iv(F(1, 128)).a
        assert nomes[1].a > iv('.134').b and nomes[1].b < iv('.136').a
        signs.append({'family': i+1, 'vacuum_root': proof, 'primary_boundary_z': boundary,
                      'M_at_primary_boundary': outward(value), 'primary_gamma_margin': outward(pg),
                      'vacuum_gamma_margin': outward(vg), 'vacuum_phase': outward(vp),
                      'primary_nome': outward(nomes[0]), 'vacuum_nome': outward(nomes[1])})
    return {'parameter_boxes': [[str(n), str(n+F(1, 10**24))] for n in centers],
            'stationary_brackets': roots, 'cycle_gains': {f'{i+1}->{j+1}': outward(v) for (i, j), v in zip(cycle, chosen)},
            'cycle_sum': outward(cycle_sum), 'cycle_margins': [outward(x) for x in margins],
            'pair_sums': {k: outward(v) for k, v in pair_sums.items()},
            'pair_scope': 'High-real donor maxima are globally certified here; low-real stationary branches are enclosed, without an independent classification of all low-real stationary points.',
            'selected_signs': signs}


def convolve(a, b, n):
    result = [0]*(n+1)
    for i, left in enumerate(a[:n+1]):
        for j, right in enumerate(b[:n+1-i]):
            result[i+j] += left*right
    return result


def w_coefficients(n):
    e4 = [1]+[240*sum(d**3 for d in range(1, k+1) if k%d == 0) for k in range(1, n+1)]
    prod = [1]+[0]*n
    for k in range(1, n+1):
        factor = [0]*(n+1)
        for j in range(min(24, n//k)+1):
            factor[j*k] = (-1)**j*comb(24, j)
        prod = convolve(prod, factor, n)
    discr = [0]+prod[:n]
    e3 = convolve(convolve(e4, e4, n), e4, n)
    e6, e3d, d2 = convolve(e3, e3, n), convolve(e3, discr, n), convolve(discr, discr, n)
    return [a-46000*b+545000000*c for a, b, c in zip(e6, e3d, d2)]


def cauchy_tail_checks():
    r, R = F(1, 128), F(1, 1000)
    ER = 1+480*R*(1+4*R+R**2)/(1-R)**4
    DR = R/(1-24*R/(1-R))
    MR = ER**6+46000*ER**3*DR+545000000*DR**2
    zeta = r*r/R
    output = []
    for n in [16, 24]:
        w = w_coefficients(n)
        T0 = MR*zeta**(n+1)/(1-zeta)
        T1 = MR*(n+1)*zeta**(n+1)/(1-zeta)**2
        T2 = MR*(n+1)**2*zeta**(n+1)*(1+zeta)/(1-zeta)**3
        P = [sum((F(abs(wi))*r**(2*i)*i**j for i, wi in enumerate(w)), F(0)) for j in range(3)]
        exponential = sum((F(21600**j*2**(j-1), factorial(j))*r**(j-1) for j in range(1, 11)), F(0))
        error = ((2*P[0]*T0+T0*T0)*exponential
                 +8/r*(P[0]*T2+P[2]*T0+2*P[1]*T1+T0*T2))
        if n == 24:
            assert error < F(135, 10**8)
        else:
            assert error > 6000
        output.append({'cutoff': n, 'W_coefficients': [str(x) for x in w], 'error_enclosure': outward(iv(error))})
    primary_margin = iv(2)-(10800-48)*iv(F(1, 5400))
    vacuum_margin = 2*iv('.134')/(1+iv('.136'))**2-iv(F(1000, 5400))
    norm_decay = iv('.065')-25*mp.iv.log(10)/5400
    assert primary_margin.a > iv(F(1, 120)).b
    assert vacuum_margin.a > iv(F(1, 50)).b
    assert norm_decay.a > iv(F(1, 20)).b
    return {'tail_checks': output, 'Cauchy_bound_M_R': outward(iv(MR)),
            'primary_damping_margin': outward(primary_margin), 'vacuum_damping_margin': outward(vacuum_margin),
            'coefficient_norm_decay_from_reported_component_bounds': outward(norm_decay),
            'scope': 'Exact omitted-series bound and damping arithmetic. The bivariate Bernstein lower margin itself is not independently certified.'}


def mixed_shape_identities():
    k, kr, pi, bracket = sp.symbols('k kr pi bracket', nonzero=True)
    reflected = sp.Rational(1, 12)-kr**2*bracket/(6*pi**2)
    solved = reflected.subs(bracket, -pi**2/(2*k**2))
    assert sp.simplify(solved-(1+(kr/k)**2)/12) == 0
    O, E, E1, c = sp.symbols('O E E1 c', nonzero=True)
    nus = sp.symbols('nu0:3')
    ws = sp.symbols('W0:3')
    direct = sum(n*w for n, w in zip(nus, ws))+(2+48*sum(nus))*O-(48*sum(nus)+2/c)*E
    affine = 2*O+sum(n*(w+48*O-48*E) for n, w in zip(nus, ws))-2*E/c
    assert sp.expand(direct-affine) == 0
    assert sp.expand(direct+2*E1/c-(affine+2*E1/c)) == 0
    v = iv(F(893, 1000))
    t = agm(v)/agm(1-v)
    diagnostic = (1+t*t)/12
    return {'reflection_identity': '(1+t(v)^2)/12',
            'affine_modulus_identity': 'passed',
            'physical_subleading_term': '-2 E/c <= 0',
            'complete_vacuum_subleading_term': '-2 (E-E1)/c <= 0',
            'coefficient_at_exact_v_0_893': outward(diagnostic),
            'scope': 'Exact identities and a stationary diagnostic. No certification of the mixed-shape numerical candidate.'}


def stronger_shape_failure():
    values = []
    for digits in [100, 160]:
        with mp.workdps(digits):
            nu, r, theta = mp.mpf(1)/5000, mp.mpf(33)/5000, mp.mpf(19)/100
            qr, qa = r*r, r*r*mp.exp(2j*theta)
            def W(q):
                e4 = 1+240*sum(n**3*q**n/(1-q**n) for n in range(1, 101))
                d = q*mp.qp(q, q)**24
                return e4**6-46000*e4**3*d+545000000*d*d
            gain = nu*mp.log(abs(W(qa))/W(qr))
            for n in range(1, 101):
                ro, re = r**(2*n-1), r**(2*n)
                gain += (2+48*nu)*mp.log(abs(1+ro*mp.exp((2*n-1)*1j*theta))/(1+ro))
                gain -= 48*nu*mp.log(abs(1-re*mp.exp(2*n*1j*theta))/(1-re))
            assert gain > mp.mpf('1e-5')
            values.append({'decimal_precision': digits, 'gain': mp.nstr(gain, 90)})
    assert abs(mp.mpf(values[0]['gain'])-mp.mpf(values[1]['gain'])) < mp.mpf('1e-85')
    return {'parameters': {'J': 23000, 'B': 4000, 'nu': '1/5000', 'r': '33/5000', 'theta': '19/100'},
            'numerical_values': values, 'scope': 'Numerical diagnostic; no independently certified complex infinite-tail enclosure here.'}


def main():
    mp.mp.dps, mp.iv.dps = 180, 150
    result = {'scope': __doc__.strip(), 'AGM_steps': 24, 'real_certificates': real_certificates(),
              'vacuum_domain': vacuum_domain(), 'rates': rate_checks(), 'cauchy_tails': cauchy_tail_checks(),
              'mixed_shapes': mixed_shape_identities(), 'stronger_shape_failure': stronger_shape_failure(),
              'all_executed_local_checks_passed': True, 'full_0_11714_gap_theorem_independently_verified': False}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    compact = {k: v for k, v in result.items() if k not in ['real_certificates', 'rates', 'cauchy_tails']}
    compact['rates'] = {k: v for k, v in result['rates'].items() if k not in ['stationary_brackets', 'selected_signs']}
    compact['cauchy_tails'] = {k: v for k, v in result['cauchy_tails'].items() if k != 'tail_checks'}
    compact['cauchy_tails']['errors'] = [{k: v for k, v in row.items() if k != 'W_coefficients'} for row in result['cauchy_tails']['tail_checks']]
    print(json.dumps(compact, indent=2))


if __name__ == '__main__':
    main()
