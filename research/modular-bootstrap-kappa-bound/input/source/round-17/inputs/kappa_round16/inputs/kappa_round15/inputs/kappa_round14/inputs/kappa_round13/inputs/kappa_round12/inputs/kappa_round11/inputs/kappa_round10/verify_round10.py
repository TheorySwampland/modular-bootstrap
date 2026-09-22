#!/usr/bin/env python3
"""Numerical inequality checks for the conditional round-10 analysis.

This does not verify the primitive modular/Gram identities, or compute a spectrum.
All decisions use exact rational intervals. Displayed decimals are not certificates.
"""
from __future__ import annotations
import argparse
import json
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path
import rational_intervals as ar


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--precision', type=int, choices=(128, 256), default=128)
    ap.add_argument('--output', default='verification.json')
    ap.add_argument('--verify', action='store_true')
    ap.add_argument('--replay-prior', action='store_true')
    args = ap.parse_args()
    root = Path(__file__).resolve().parent
    ar.BITS = args.precision
    ar.LOG_TERMS = 42 if args.precision == 128 else 84
    ar.log_point.cache_clear()
    I, sq, lg = ar.I, ar.sq, ar.lg
    pi = 16*ar.atan_alternating(Q(1,5), ar.LOG_TERMS)-4*ar.atan_alternating(Q(1,239),14 if args.precision==128 else 28)
    checks: dict[str, bool] = {}
    margins: dict[str, dict[str, object]] = {}
    def iv(x):
        return x if isinstance(x,I) else I.p(x)
    def pack(x):
        x=iv(x); den=1<<args.precision
        lo=Q(x.lo.numerator*den//x.lo.denominator,den)
        hi=Q(-((-x.hi.numerator*den)//x.hi.denominator),den)
        return {'lo':str(lo),'hi':str(hi),'lo_display':float(lo),'hi_display':float(hi)}
    def pos(name,x):
        if name in checks: raise ValueError('Duplicate check '+name)
        x=iv(x); checks[name]=x.lo>0; margins[name]=pack(x)
    def flag(name,x):
        if name in checks: raise ValueError('Duplicate check '+name)
        checks[name]=bool(x)

    # Fixed geometry; common ENERGY strips, not |J|+B strips.
    M=10**16; H=10**8; rho=Q(101,100); Bs=Q(10**6)
    A0=Q(H+1,H-1)
    n0=628330000; nbar=630000000
    G0=6252004; G=6252032; Gf=6252018
    q=Q(12567,1000)
    CH=Q(253,10); CM=Q(127,5); qnorm=Q(51,4)
    center=Q(M+1,2); axis=Q(M-1,4)*(rho+1/rho)
    zmax=center+axis
    # The worst z-r has r=1. Its imaginary square root maximum is at the left end.
    pos('ellipse_left_endpoint_regime_all_spins',axis-center-H)
    flag('ellipse_shifted_square_identity',axis-center+1==Q(M-1,4)*(rho-1)**2/rho)
    pos('complex_kernel_exponent',G0-2*pi*sq(M-1)*(sq(rho)-1/sq(rho)))
    pos('complex_modulus_bound',2*M-zmax)
    pos('higher_kernel_sqrt_prefactor',10**10-8*sq(2)*pi*sq(zmax+1))
    pos('higher_column_endpoint_prefactor',10**19-8*pi*pi*(zmax+1)*Q(5,3))
    flag('continued_central_in_full_column',10**19+4*172947960<2*10**19)
    flag('threshold_column_measure_coefficient',12*2*10**19<3*10**20)
    pos('threshold_analytic_absorption', (G-G0-CM)*Bs-lg(2*3*10**20)-4*lg(Bs))
    pos('threshold_analytic_absorption_all_B',(G-G0-CM)*Bs-4)
    flag('analytic_output_Hilbert_prefactor', 2*10**10+8*172947960<10**12)
    pos('energy_normalized_analytic_absorption',(Gf-G0-CH/2)*Bs-lg(10**12)-3*lg(Bs))
    pos('energy_normalized_analytic_absorption_all_B',(Gf-G0-CH/2)*Bs-3)
    flag('degree_rounding',nbar>=n0+1)
    flag('polynomial_sup_bound_on_s_interval',H-1>=4)
    flag('polynomial_cubic_derivative_bound',H-1>=16)
    pos('target_Chebyshev_remainder_constant',202-2*iv(A0)/(rho-A0))
    flag('observation_L2_remainder_coefficient',200*10000==2*10**6)
    flag('reconstruction_signal_coefficient',H+2<2*10**8)
    flag('reconstruction_tail_coefficient',4*10**14+202<5*10**14)

    g=n0*lg(rho/A0)-G-qnorm
    gf=n0*lg(rho/A0)-Gf
    pos('normalized_threshold_tail_rate',g-30)
    pos('normalized_threshold_tail_at_Bstar',g*Bs-lg(5*10**14*nbar**4)-4*lg(Bs))
    pos('normalized_threshold_tail_all_B',g*Bs-4)
    pos('energy_evaluation_tail_rate',gf-50)
    pos('energy_evaluation_tail_at_Bstar',gf*Bs-lg(5*10**14*nbar**4)-4*lg(Bs))
    pos('energy_evaluation_tail_all_B',gf*Bs-4)
    flag('normalized_threshold_signal_coefficient',2*10**12*nbar**4*A0+1<10**50)
    flag('energy_observation_coefficient',(5*10**32)**2>=H*(2*10**9)*M**3)
    flag('energy_point_evaluation_coefficient',2*10**8*nbar**4*5*10**32*A0+1<10**78)
    qgeom=2*n0/sq(M-1)
    pos('rational_weight_exponent',q-qgeom)
    pos('weight_exponent_above_4pi',qgeom-4*pi)

    # High-strip weights. Scalar normalization from round 7 is a subintegral.
    flag('inherited_scalar_strip_contained',M>=10**8)
    pos('reference_weight_of_each_common_strip',40-lg(2*M))
    flag('all_spin_TV_bound',120*16<44**2)
    pos('high_strip_direct_remainder',n0*lg(rho)-G-qnorm)
    flag('direct_numerator_sup_coefficient',nbar*10000+1<10**14)

    # Schur-to-pointwise bound for the NEW anchor, with its larger support.
    # 1+log(MB)<=sqrt(B) at Bstar; difference then increases for B>=4.
    pos('high_cutoff_log_prefactor',sq(Bs)-1-lg(M*Bs))
    pos('high_cutoff_log_prefactor_derivative',sq(Bs)/2-1)
    pos('high_column_c_norm_prefactor',10**20-12*345895983*sq(120*M))
    pos('high_column_polynomial_absorption',Bs/100-lg(10**20)-4*lg(Bs))
    pos('high_column_absorption_all_B',Bs/100-4)
    pos('anchor_TV_sum_absorption',Bs/100-lg(2*44*Bs))
    pos('anchor_TV_sum_absorption_all_B',Bs/100-1)
    pos('anchor_halfmoment_absorption',Bs/100-lg(M*Bs)/2)
    pos('anchor_halfmoment_absorption_all_B',Bs/100-Q(1,2))
    pos('local_kernel_prefactor_absorption',Bs/100-lg(345895983)-sq(Bs).log())
    pos('local_kernel_prefactor_all_B',Bs/100-Q(1,2))
    Gloc=1260000; Nloc=2000000
    pos('anchor_local_complex_rate',Gloc-Q(2544,100)-4*pi*sq(Q(M)/Bs))
    pos('anchor_local_remainder_rate',Nloc*lg(2)-Gloc-1)
    pos('anchor_local_remainder_small', (Nloc*lg(2)-Gloc)*Bs-lg(10*(Nloc+2)*Bs))
    flag('anchor_pointwise_prefactor',(Nloc+1)*(1+(2*10**9)*M**3)+10*(Nloc+2)<10**65)

    # Exterior of an arbitrary Hilbert vector, measured in its P-energy.
    flag('local_energy_L2_prefactor',(50000)**2>2*10**9)
    pos('low_Hilbert_local_analytic_bound',(13-CH/2)*Bs-4*pi*sq(Bs)-lg(10**10)-2*lg(Bs))
    pos('low_Hilbert_local_analytic_all_B',(13-CH/2)*Bs-2*pi*sq(Bs)-2)
    pos('low_Hilbert_local_remainder',100*lg(2)-13-1)
    flag('low_Hilbert_exterior_prefactor',102*50000+500<10**8)
    flag('low_solve_weighted_output_prefactor',10**8*10**78+10**10<10**87)
    flag('complete_weighted_repair_prefactor',10**87+10**115+10**64<10**120)
    pos('new_operator_still_has_uniform_exp13_bound',(13-q)*Bs-lg(10**120)-8*lg(Bs))
    pos('uniform_exp13_bound_all_B',(13-q)*Bs-8)

    # A finite member using the unchanged delayed-gap, all-short-cell schedule.
    kap=Q(361,20000); a=Q(10**10); K0=3100000000
    beta=Q(621,5000); B=beta*a; b=kap*a
    h=Q(1777,200); ell=Q(17771,2000)
    c0=Q(81,31250000000); eps=Q(1,4000); A_tail=66
    rate=4*pi*sq(kap)+q*sq(beta*(beta-kap))-h*sq(beta)
    pref=lg(3301*10**120*a*b*b*B**8*(B+2)**2)
    finite=a*rate+pref
    direct=4*pi*sq(a*b)+q*sq(B*(B-b))-h*sq(a*B)+pref
    rootab=sq(a*b)
    flag('a_K_identity',a==Q(100*K0,31))
    flag('selected_kappa',kap==Q('0.01805'))
    flag('gap_source_in_operator_domain',b>=Bs)
    flag('gap_cutoff_in_operator_domain',B>=Bs)
    pos('gap_cutoff_protects_source',beta-kap)
    pos('weighted_source_action_increases_to_b',16*pi*pi*(beta-kap)-q*q*beta*kap)
    flag('source_theta_atoms_polynomial_bound',108*b<=a*b*b)
    pos('weighted_gap_error_rate',-rate)
    pos('finite_gap_error_below_exp_minus_41000',-41000-finite)
    pos('direct_finite_gap_error_below_exp_minus_41000',-41000-direct)
    pos('gap_quarter_budget',-lg(4)-finite)
    pos('gap_error_all_larger_a',-a*rate-13)
    pos('gap_exterior_output_ratio_decreases',h*sq(a*B)-4)
    pos('vacuum_remainder_quarter_budget',(h-2*pi)*rootab-lg(2048*a*b))
    pos('vacuum_remainder_all_larger_a',(h-2*pi)*rootab-2)
    pos('vacuum_remainder_all_output_energies',(h-2*pi)*rootab-2)

    # These tail lemmas are inherited from round 9, with their domains rechecked.
    sigma=Q(99999,100000)
    pos('vacuum_positive_exponent',sigma*pi*(1+sq(1-2/Bs))*sq(2)-ell)
    pos('background_majorant_strict_margin',ell-h)
    pos('tail_margin_at_domain',ell-h-h/(2*20000)-eps)
    pos('tail_moment_prefactor',Q(3,200000000*131072)-Q(1,10**13))
    pos('tail_first_cell_positive_moments',eps*rootab-lg(6*10**13)-6*lg(A_tail*(a+b)))
    pos('tail_moments_all_larger_a',eps*rootab-6)
    pos('tail_moments_all_energies',eps*a-6)
    pos('tail_first_cell_integer_reserve',ell*rootab-lg(640000000000000)-lg(b+1)-11*lg(A_tail*(a+b)))
    pos('tail_reserve_all_larger_a',ell*rootab-12)
    pos('tail_reserve_all_energies',ell*rootab/2-12)
    pos('movable_half_interval_positive_density',lg(c0*b)+(ell-h)*rootab-lg(2))
    pos('movable_half_interval_mass',lg(c0/4)+lg(b)/2+ell*rootab)
    pos('tail_short_cutoff_bound',2*(a+b)-(b+2))
    pos('tail_degree_surplus',64*lg(2)-43-1)
    pos('tail_power_budget_first_cell',b-4*lg(b+2))
    pos('tail_power_budget_all_energies',1-4/(b+2))
    pos('tail_constant_budget',a-lg(64))
    pos('tail_full_budget',64*lg(2)*(a+b)-43*(a+b)-lg(64)-4*lg(b+2))
    pos('closed_invariant',1-Q(1,2)-Q(9,128))
    first_degree=64*(a+b)
    flag('first_degree_exact',first_degree==651552000000)
    flag('initial_front_row_count',2*b+1==361000001)

    # Fixed-beta sufficient endpoint, enclosed by exact monotone signs.
    klo=Q('0.0180501060811348042195642021')
    khi=Q('0.0180501060811348042195642022')
    def phi(k): return 4*pi*sq(k)+q*sq(beta*(beta-k))-h*sq(beta)
    pos('fixed_endpoint_lower_sign',-phi(klo))
    pos('fixed_endpoint_upper_sign',phi(khi))
    pos('fixed_endpoint_rate_is_increasing',16*pi*pi*(beta-khi)-q*q*beta*khi)
    pos('selected_kappa_below_fixed_endpoint',klo-kap)

    # Joint limiting cost-model optimum: positive root of 8k^3+76k^2+54k-1.
    limlo=Q('0.0180586686532565140179455211')
    limhi=Q('0.0180586686532565140179455212')
    def cubic(k): return 8*k**3+76*k**2+54*k-1
    pos('limiting_cubic_lower_sign',-cubic(limlo))
    pos('limiting_cubic_upper_sign',cubic(limhi))
    flag('limiting_cubic_strictly_increasing_nonnegative',8>0 and 76>0 and 54>0)
    tlo=Q('0.3812641083049105743418991174')
    thi=Q('0.3812641083049105743418991175')
    def tc(t):return t**3-2*t+1/sq(2)
    pos('limiting_stationary_t_lower_sign',tc(tlo))
    pos('limiting_stationary_t_upper_sign',-tc(thi))
    pos('limiting_stationary_t_in_domain',1/sq(2)-thi)
    # Coefficient arithmetic checks the elimination identity, not samples.
    def pmul(p1,p2):
        out=[Q(0)]*(len(p1)+len(p2)-1)
        for i,v in enumerate(p1):
            for j,w in enumerate(p2): out[i+j]+=v*w
        return out
    def padd(*terms):
        out=[Q(0)]*max(len(x) for x in terms)
        for term in terms:
            for i,v in enumerate(term): out[i]+=v
        return out
    kz=[0,0,1,-1]  # kappa=z^2(1-z)
    kz2=pmul(kz,kz); kz3=pmul(kz2,kz)
    composed=padd([8*x for x in kz3],[76*x for x in kz2],
                  [54*x for x in kz],[-1])
    factored=pmul([-1,8,-8,2],[1,8,2,8,-12,-4,-4])
    flag('algebraic_elimination_coefficient_identity',composed==factored)
    # The mathematical proof uses t^3-2t+1/sqrt(2)=0 and z=t^2; the exact
    # cubic root signs suffice for the numerical enclosure and monotonicity.
    pos('limiting_improvement_over_round9',limlo-Q('0.0150598210682556089463929300'))
    pos('limiting_endpoint_below_one_over_8',Q(1,8)-limhi)

    failed=[name for name,ok in checks.items() if not ok]
    result={
        'status':'conditional_numerical_inequalities_passed' if not failed else 'failed',
        'scope':'Exact numerical comparisons supporting the stated conditional analytic proof. No spectrum calculation or formal operator-proof verification.',
        'precision_bits':args.precision,'check_count':len(checks),'failed':failed,
        'geometry':{'M':M,'H':H,'rho':str(rho),'degree_per_B':n0,'Bstar':str(Bs),
                    'complex_kernel_rate':G0,'normalized_threshold_analytic_rate':G,
                    'energy_normalized_analytic_rate':Gf,'geometric_weight_rate':pack(qgeom),
                    'rational_weight_rate':str(q),'threshold_tail_rate':pack(g)},
        'weighted_repair':{'prefactor':'10^120 B^8 (e+2)^2',
                           'weight':'exp(q sqrt(B(B-E)))',
                           'input_norm':'weighted ordinary total variation'},
        'finite_parameters':{'kappa':str(kap),'K0':K0,'a0':str(a),'b':str(b),'beta':str(beta),
                             'B_gap':str(B),'h':str(h),'ell':str(ell),
                             'first_degree':str(first_degree),'gap_log_upper':pack(finite),
                             'direct_gap_log_upper':pack(direct),'leading_rate':pack(rate),
                             'slope':str((1+kap)/12),'anchor_support_upper':str(M*B)},
        'endpoints':{'fixed_beta_bracket':[str(klo),str(khi)],
                     'limiting_cost_model_polynomial':'8 kappa^3+76 kappa^2+54 kappa-1',
                     'limiting_open_family_bracket':[str(limlo),str(limhi)],
                     'limiting_stationary_t_bracket':[str(tlo),str(thi)]},
        'checks':checks,'margins':margins,
    }
    dest=root/args.output
    if args.verify:
        old=json.loads(dest.read_text())
        if result!=old:raise SystemExit('Certificate differs from saved result')
    else:
        dest.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'check_count':len(checks),'failed':failed,'precision':args.precision,
                      'gap_log_upper':pack(finite),'weighted_rate':pack(qgeom)},indent=2))
    if failed:raise SystemExit(1)
    if args.replay_prior:
        prior=root/'inputs/kappa_round9'
        subprocess.run([sys.executable,'-B','verify_round9.py','--verify','--replay-prior'],cwd=prior,check=True)

if __name__=='__main__':
    main()
