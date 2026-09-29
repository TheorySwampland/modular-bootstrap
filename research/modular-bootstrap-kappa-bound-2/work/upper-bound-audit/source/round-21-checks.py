"""Independent selective checks of Pro round 21.

Reconstructs the new scaled geometry, cycle rates, real-vacuum bound, and
normalization arithmetic. Supplies exact identities and conservative uniform
product estimates for the new half-turn obstruction, plus separate numerical
examples. Does not rerun Pro attachments or the inherited joint complex cover,
and does not independently verify the full 0.116837 gap theorem.
"""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

import mpmath as mp
import sympy as sp

spec = importlib.util.spec_from_file_location('round20', Path(__file__).with_name('round-20-checks.py'))
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
iv, outward, agm = old.iv, old.outward, old.agm
SHAPES, N0 = old.SHAPES, old.N0
SCALES = [F(5349, 5000), F(10699, 10000), F(107, 100)]


def geometry():
    boxes = [[mp.iv.mpf([iv(L*n).a, (iv(L*n)+iv(F(1, 10**24))).b])
              for _, _, n in SHAPES] for L in SCALES]
    for L, row in zip(SCALES, boxes):
        for strength, (_, _, n) in zip(row, SHAPES):
            u = strength/iv(L)
            assert u.a > iv(F(999, 1000)*n).b
            assert u.b < iv(F(1001, 1000)*n).a
    totals = [sum(row, iv(0)) for row in boxes]
    thresholds = [iv(F(1, 8))+3*n for n in totals]
    zb, gamma = iv(F(21334703, 200000000)), iv(F(113703, 10**7))
    G0 = lambda z: z*(1-z)/(4*(z*(1-z)+2))
    families = []
    for i, row in enumerate(boxes):
        zv, proof = old.root_bracket(row, iv(0), (mp.mpf('.893'), mp.mpf('.894')))
        mb = old.stationary(zb, row)
        pg, vg = gamma-G0(zb), G0(zv)-gamma
        vp = old.phase(zv, iv(0), row)
        assert mb.b < iv('.116837').a
        assert min(pg.a, vg.a) > iv(F(1, 5000000)).b
        assert vp.a > iv('.082').b
        nomes = [mp.iv.exp(-mp.iv.pi*agm(z)/agm(1-z)) for z in [zb, zv]]
        assert nomes[0].b < iv(F(1, 128)).a
        assert nomes[1].a > iv('.1355').b and nomes[1].b < iv('.137').a
        families.append({'family': i+1, 'vacuum_root': proof,
            'M_at_primary_endpoint': outward(mb), 'primary_sign_margin': outward(pg),
            'vacuum_sign_margin': outward(vg), 'vacuum_phase': outward(vp),
            'primary_nome': outward(nomes[0]), 'vacuum_nome': outward(nomes[1])})
    edges = [(0, 1), (1, 2), (2, 0)]
    E = lambda n: -(1+8*n)*mp.iv.log(2)
    weights = [iv(F(601425843, 50000000000000)), iv(F(601425843, 10**14)), iv(0)]
    gains, probes = [], []
    for i, j in edges:
        plus = j < i
        guess = 6*abs(mp.mpf(totals[j].a)-mp.mpf(totals[i].a))/mp.mpf(thresholds[j].a)
        z, proof = old.root_bracket(boxes[j], thresholds[i], (guess*mp.mpf('.9'), guess*mp.mpf('1.1')), plus)
        if plus:
            z = iv(proof['fixed_rational_probe'])
        gain = old.phase(z, thresholds[i], boxes[j])-E(totals[i])
        if plus:
            gain += (iv(F(1, 4))+6*totals[j])*mp.iv.log(1-z)
        gains.append(gain)
        probes.append({'edge': f'{i+1}->{j+1}', 'root': proof, 'fixed_probe': plus, 'gain': outward(gain)})
    margins = [weights[j]+gain-weights[i] for (i, j), gain in zip(edges, gains)]
    assert all(x.a > iv('1.8e-7').b for x in margins)
    return {'families': families, 'cycle': probes,
            'cycle_sum': outward(sum(gains, iv(0))), 'cycle_margins': [outward(x) for x in margins]}


def scaled_estimates():
    Lmax, umin, umax = F(107, 100), F(999, 1000)*N0, F(1001, 1000)*N0
    primary = 2+48*Lmax*umin-F(19, 10)*Lmax
    assert primary == F(180810597, 156250000000) and primary > F(1, 1000)
    real = 1+Lmax*(F(3141, 10000)-1)
    assert real == F(266087, 1000000) and real > F(1, 4)
    r = F(271, 2000)
    assert r/(1+r)**2 > F(1, 10) and F(93, 1000) > F(1, 12)
    norm = 25*mp.iv.log(10)*iv(Lmax*umax)-iv('.082')
    assert norm.b < -iv(F(1, 25)).b
    nmax = iv(Lmax*umax)
    start, end = F(1, 50), F(447, 500)
    constant = nmax*(mp.iv.log(128)+16*mp.iv.log(2))
    alpha = iv(F(1, 12))+6*nmax
    small = -alpha*mp.iv.log(1-iv(start))+constant
    assert small.b < iv('.061').a
    uppers = []
    for i in range(300):
        left, right = [start+(end-start)*F(i+k, 300) for k in [0, 1]]
        zl = iv(left)
        g = mp.iv.log(16/zl)-mp.iv.pi*agm(zl)/agm(1-zl)
        upper = -alpha*mp.iv.log(1-iv(right))-g/6+constant
        assert upper.b < iv('.061').a
        uppers.append(upper)
    return {'primary_damping_exact': str(primary), 'primary_damping': outward(iv(primary)),
            'mixed_real_lower_bound_from_inherited_0_3141': str(real),
            'normalization_exponent': outward(norm),
            'vacuum_real_maximum_upper': outward(max(uppers, key=lambda x: mp.mpf(x.b))),
            'vacuum_real_domain': '(0,0.894]', 'vacuum_real_cells': 300,
            'inherited_joint_complex_covers_independently_reconstructed': False,
            'inherited_mixed_real_0_3141_bound_independently_reconstructed': False}


def halfturn_identities_and_uniform_bounds():
    t, v, K, N, Asum = sp.symbols('t v K N Asum', real=True)
    s = v*(1-v)
    A = (2+s)/(1-s)
    b = sp.Rational(1, 24)-sp.pi**2/(48*(2*v-1)*K**2)
    M0 = sp.Rational(1, 12)-(2*v-1)*K**2/(6*sp.pi**2)
    fprime = 2*(2*v-1)/s*(N-A*Asum)
    residual = (M0-2*s*K**2/sp.pi**2*fprime).subs(Asum, (N+b)/A)
    assert sp.cancel(residual) == 0
    tau = t*t/2+sp.I*t
    transformed = -1/(2*(1+t*t/4))+sp.I/(t*(1+t*t/4))
    assert sp.cancel(-1/tau-transformed) == 0
    # DLMF 20.5 products and |log(1+w)| <= |w|/(1-|w|).
    x = F(1, 1000)
    s_log_coefficient = 8*x/(1-x*x)**2+24/((1-x)*(1-x*x))
    assert s_log_coefficient < 32
    q = x*x
    e_coefficient = 240*(1+4*q+q*q)/(1-q)**5
    e = q*e_coefficient
    j_log_coefficient = 3*e_coefficient/(1-e)+24/(1-q)**2
    assert e < 1 and j_log_coefficient < 2000
    tmax = F(1, 20)
    # d/dt log(|w_*|/t)>0 follows from pi>t(1+t^2/4)^2.
    assert tmax*(1+tmax*tmax/4)**2 < 3
    nome_ratio = mp.iv.exp(-mp.iv.pi/(iv(tmax)*(1+iv(tmax)**2/4)))/iv(tmax)
    assert nome_ratio.b < iv('1e-20').a
    wmax = mp.iv.exp(-mp.iv.pi/iv(tmax))
    lambda_small_upper = 16*wmax*mp.iv.exp(8*wmax*wmax/(1-wmax*wmax)**2)
    assert lambda_small_upper.b < iv(F(1, 20)).a
    # v>=19/20; K(v)=K(1-v)/t >= pi/(2t).
    bv_lower = F(1, 24)-tmax*tmax/(12*F(9, 10))
    As_upper = (2+F(19, 400))/(1-F(19, 400))
    assert bv_lower > F(1, 25) and As_upper < F(5, 2)
    s_error_coefficient = mp.iv.pi/4+iv(F(64, 10**20))
    j_log_error_coefficient = mp.iv.pi/2+iv(F(200, 10**40))
    j_error_coefficient = j_log_error_coefficient*mp.iv.exp(j_log_error_coefficient*iv(tmax))
    assert s_error_coefficient.b < 1 and j_error_coefficient.b < 2
    # Each distance from -j0 to a root is >=j0 when J>=0.
    # Two log distances lose no more than -2 log(1-2t) <= 4t/(1-2t) < 5t.
    assert 4/(1-2*tmax) < 5
    uniform_gain = (iv(F(2, 5))*mp.iv.log(5)-iv(F(7, 20)))/25
    assert uniform_gain.a > iv(F(29, 2500)).b
    return {'stationary_derivative_budget': 'exact symbolic residual zero',
            'halfturn_modular_image': 'exact symbolic residual zero',
            's_small_nome_log_coefficient': outward(iv(s_log_coefficient)),
            'j_small_nome_log_coefficient': outward(iv(j_log_coefficient)),
            'max_abs_wstar_over_t': outward(nome_ratio, 40),
            'lambda_i_over_t_upper': outward(lambda_small_upper, 40),
            'b_v_uniform_lower': str(bv_lower), 'A_s_uniform_upper': str(As_upper),
            's_modulus_error_over_t_bound': outward(s_error_coefficient),
            'relative_j_error_over_t_bound': outward(j_error_coefficient),
            'gain_if_delta_at_least_half': outward(uniform_gain),
            'scope': 'Uniform analytic product bounds and checked constants on 0<t<=1/20, with the scalar logarithmic inequality reviewed in the research note.'}


def halfturn_numerical_examples():
    results = []
    for precision in [220, 300]:
        with mp.workdps(precision):
            t = mp.mpf(1)/20
            w0 = mp.exp(-mp.pi/t)
            tau = t*t/2+1j*t
            wstar = mp.exp(mp.pi*1j*(-1/tau))
            lam = lambda w: (mp.jtheta(2, 0, w)/mp.jtheta(3, 0, w))**4
            zsmall, zstar = lam(w0), lam(wstar)
            v, s0, sstar = 1-zsmall, zsmall*(1-zsmall), zstar*(1-zstar)
            j0, jstar = 256*(1-s0)**3/s0**2, 256*(1-sstar)**3/sstar**2
            J, B = mp.mpf('1.5')*j0, mp.mpf('.5')*j0
            A = (2+s0)/(1-s0)
            K = mp.ellipk(zsmall)/t
            bv = mp.mpf(1)/24-mp.pi**2/(48*(2*v-1)*K*K)
            a = j0*(J-j0)/((J-j0)**2+B*B)
            nu = bv/(A*a-1)
            delta = mp.sqrt((J-j0)**2+B*B)/j0
            C = 2*delta*mp.log(1+2/delta)
            log_s_ratio = mp.log(abs(sstar)/s0)
            gain = -(mp.mpf(1)/12+2*nu)*log_s_ratio+nu*mp.log(abs((jstar-J)**2+B*B)/((j0-J)**2+B*B))
            theorem_lower = (mp.mpf(2)/5*C-7*t)*(nu+bv)
            assert nu > 0 and gain > theorem_lower > mp.mpf(29)/2500
            assert abs(log_s_ratio) < t and abs(jstar/j0+1) < 2*t
            results.append({'precision': precision, 'delta': mp.nstr(delta, 80),
                            'strength': mp.nstr(nu, 80), 'gain': mp.nstr(gain, 80),
                            'theorem_lower': mp.nstr(theorem_lower, 80)})
    assert abs(mp.mpf(results[0]['gain'])-mp.mpf(results[1]['gain'])) < mp.mpf('1e-75')
    return {'values': results, 'scope': 'Numerical examples, not the proof of uniformity.'}


def main():
    mp.mp.dps, mp.iv.dps = 180, 150
    result = {'scope': __doc__.strip(), 'AGM_steps': 24, 'interval_decimal_precision': 150,
              'geometry': geometry(), 'scaled_estimates': scaled_estimates(),
              'halfturn_uniform_checks': halfturn_identities_and_uniform_bounds(),
              'halfturn_numerical_examples': halfturn_numerical_examples(),
              'all_executed_local_checks_passed': True,
              'full_0_116837_gap_theorem_independently_verified': False}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'cycle_sum': result['geometry']['cycle_sum'],
                     'cycle_margins': result['geometry']['cycle_margins'],
                     'scaled_estimates': result['scaled_estimates'],
                     'halfturn_uniform_checks': result['halfturn_uniform_checks'],
                     'halfturn_numerical_examples': result['halfturn_numerical_examples'],
                     'all_executed_local_checks_passed': True,
                     'full_0_116837_gap_theorem_independently_verified': False}, indent=2))


if __name__ == '__main__':
    main()
