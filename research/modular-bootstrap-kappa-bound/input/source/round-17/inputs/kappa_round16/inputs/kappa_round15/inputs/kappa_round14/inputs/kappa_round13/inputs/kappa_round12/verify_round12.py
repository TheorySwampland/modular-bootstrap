#!/usr/bin/env python3
"""Exact inequalities for round 12, conditional on the analytic source premises.

No numerical spectrum, operator discretization, or formal proof verification.
All pass/fail decisions use rational intervals; floats are displays only.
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
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--precision',type=int,choices=(128,256),default=128)
    ap.add_argument('--output',default='verification.json')
    ap.add_argument('--verify',action='store_true')
    ap.add_argument('--replay-prior',action='store_true')
    args=ap.parse_args(); root=Path(__file__).resolve().parent
    ar.BITS=args.precision; ar.LOG_TERMS=42 if args.precision==128 else 84
    ar.log_point.cache_clear()
    I,sq,lg=ar.I,ar.sq,ar.lg
    pi=16*ar.atan_alternating(Q(1,5),ar.LOG_TERMS)-4*ar.atan_alternating(Q(1,239),14 if args.precision==128 else 28)
    checks={}; margins={}
    def iv(x):return x if isinstance(x,I) else I.p(x)
    def pack(x):
        x=iv(x); d=1<<args.precision
        lo=Q(x.lo.numerator*d//x.lo.denominator,d)
        hi=Q(-((-x.hi.numerator*d)//x.hi.denominator),d)
        return {'lo':str(lo),'hi':str(hi),'lo_display':float(lo),'hi_display':float(hi)}
    def pos(name,x):
        if name in checks:raise ValueError(name)
        x=iv(x); checks[name]=x.lo>0; margins[name]=pack(x)
    def flag(name,v):
        if name in checks:raise ValueError(name)
        checks[name]=bool(v)

    # Omega_B is a compression of the rectangular energy band 2B.
    Bs=Q(10**6); D0=345895983; CZ=172947960; L0=2*10**9
    CH=Q(253,5)     # 50.6 in B, inherited by compression from the 2B band
    CM=Q(254,5)     # 50.8 after the ordinary-measure transfer
    pos('measure_transfer_absorption',(CM-CH)*Bs-lg(64*D0**2)-Q(15,2)*lg(2*Bs))
    pos('measure_transfer_all_B',(CM-CH)*Bs-Q(15,2))
    flag('shape_row_bound_constant',4+1<=5)
    flag('shape_S1_bound',3*2**2==12)
    flag('shape_S2_bound',3*2**3==24)
    pos('threshold_weight_bound',6-4*sq(2))

    M=10**24; H=10**12; rho=Q(1001,1000); A0=Q(H+1,H-1)
    n0=6283185800000; nbar=9000000000000; G0=6280046069
    Ga=54; Gf=28; qnorm=Q(63,5) # I >= exp(-25.2 B), rechecked with new geometry
    cw=Q(125663717,10000000) # 12.5663717
    center=Q(M+1,2); axis=Q(M-1,4)*(rho+1/rho); zmax=center+axis
    pos('ellipse_left_endpoint_regime',axis-center-H)
    pos('ellipse_modulus',2*M-zmax)
    pos('complex_action_rate',G0-2*pi*sq(M-1)*(sq(rho)-1/sq(rho)))
    flag('ellipse_minus_one_identity',axis-center+1==Q(M-1,4)*(rho-1)**2/rho)
    pos('all_spin_endpoint_kernel_prefactor',10**28-16*pi*pi*(zmax+1)*Q(5,3)-8*CZ)
    flag('shape_column_measure_prefactor',72*10**28<10**30)
    pos('threshold_analytic_absorption',(Ga-CM)*Bs-lg(2*10**30)-4*lg(Bs))
    pos('threshold_analytic_all_B',(Ga-CM)*Bs-4)
    flag('energy_analytic_prefactor',5*10**28<10**29)
    pos('energy_analytic_absorption',(Gf-CH/2)*Bs-lg(10**29)-3*lg(Bs))
    pos('energy_analytic_all_B',(Gf-CH/2)*Bs-3)
    pos('row_degree_rounding',nbar-sq(2)*n0-2/Bs)
    pos('target_remainder_constant',2002-2*iv(A0)/(rho-A0))
    flag('reconstruction_signal_constant',H+2<2*10**12)
    flag('reconstruction_tail_constant',4*10**21+2002<5*10**21)
    pos('geometric_weight_below_selected',cw-2*n0/sq(M-1))
    pos('geometric_weight_above_four_pi',2*n0/sq(M-1)-4*pi)
    slack=n0*lg(rho/A0)-G0
    pos('scalar_normalization_reconstruction_tail_rate',slack-Ga-100)
    pos('scalar_normalization_tail_finite',(slack-Ga)*Bs-lg(2*5*10**21*nbar**4)-4*lg(Bs))
    pos('scalar_normalization_tail_all_B',(slack-Ga)*Bs-4)
    # Reprove normalization for the new anchor; the old inverse is still the same compression.
    norm_rate=2*n0*lg(A0)
    normpref=lg(H*(4*10**12)**2)+8*lg(nbar*Bs)+2*lg(A0)
    pos('normalization_lower_bound',(2*qnorm-norm_rate)*Bs-normpref)
    pos('normalization_lower_bound_all_B',(2*qnorm-norm_rate)*Bs-8)
    ng=slack-Ga-qnorm; eg=slack-Gf
    pos('normalized_threshold_tail_rate',ng-100)
    pos('normalized_threshold_tail_finite',ng*Bs-lg(5*10**21*nbar**4)-4*lg(Bs))
    pos('normalized_threshold_tail_all_B',ng*Bs-4)
    pos('energy_evaluation_tail_rate',eg-140)
    pos('energy_evaluation_tail_finite',eg*Bs-lg(5*10**21*nbar**4)-4*lg(Bs))
    pos('energy_evaluation_tail_all_B',eg*Bs-4)
    flag('normalized_threshold_signal',2*10**18*nbar**4*A0+1<10**71)
    flag('energy_observation',(2*10**47)**2>=H*L0*(2*M)**3)
    flag('energy_evaluation_signal',2*10**12*nbar**4*(2*10**47)*A0+1<10**113)
    pos('direct_same_interval_tail',n0*lg(rho)-G0-Ga-qnorm)
    flag('direct_numerator_sup',nbar*10**6+1<10**19)

    # New anchor: rows |J|<=2B, M=10^24, supports [tau_J, M tau_J], total energy <=2MB.
    pos('strip_mass_bound',60-lg(2*M))
    flag('anchor_TV_coefficient',18**2>=300)
    flag('anchor_c_norm_coefficient',110>=18*6)
    pos('log_high_energy_prefactor',sq(Bs)-1-lg(2*M*Bs))
    pos('log_high_energy_prefactor_all_B',sq(Bs)/2-1)
    pos('anchor_low_column_constant',10**26-1296*D0*sq(2*M))
    pos('anchor_column_absorption',Bs/100-lg(10**26)-4*lg(Bs))
    pos('anchor_column_all_B',Bs/100-4)
    pos('anchor_norm_sum_absorption',Bs/100-lg(220*Bs))
    pos('anchor_norm_sum_all_B',Bs/100-1)
    pos('anchor_halfmoment_absorption',Bs/100-lg(2*M*Bs)/2)
    pos('anchor_halfmoment_all_B',Bs/100-Q(1,2))
    pos('anchor_kernel_prefactor_absorption',Bs/100-lg(D0)-lg(Bs)/2)
    pos('anchor_kernel_prefactor_all_B',Bs/100-Q(1,2))
    Gloc=17800000000; Nloc=30000000000
    pos('anchor_local_complex_rate',Gloc-Q(5084,100)-4*pi*sq(Q(2*M)/Bs))
    pos('anchor_local_remainder_rate',Nloc*lg(2)-Gloc-1)
    pos('anchor_local_remainder_finite',(Nloc*lg(2)-Gloc)*Bs-lg(10*(Nloc+2)*Bs))
    flag('anchor_pointwise_constant',(Nloc+1)*(1+L0*(2*M)**3)+10*(Nloc+2)<10**94)
    flag('local_energy_L2_constant',200000**2>8*L0)
    pos('low_energy_local_complex',(27-CH/2)*Bs-4*pi*sq(2*Bs)-lg(10**11)-2*lg(Bs))
    pos('low_energy_local_complex_all_B',(27-CH/2)*Bs-2*pi*sq(2*Bs)-2)
    pos('low_energy_local_tail',100*lg(2)-27-1)
    flag('low_energy_exterior_constant',102*200000+500<10**8)
    flag('weighted_inverse_constant',10**8*10**113+10**11<10**122)
    flag('full_weighted_repair_constant',10**122+10**165+10**90<10**180)
    pos('uniform_exp13_absorption',(13-cw)*Bs-180*lg(10)-10*lg(Bs))
    pos('uniform_exp13_all_B',(13-cw)*Bs-10)

    # Spin-resolved vacuum constants and source maximization.
    sigma=1-Q(1,10**11); den=10**12; a_positive=Q(10**12)
    h=Q(62831853,10**7) # 6.2831853 multiplying sqrt(a) S(e,j)
    ell=Q(6283185305,10**9) # 6.283185305 > h
    c0=Q(2592,10**24)
    pos('positive_vacuum_action',sigma*pi*(1+sq(1-2/a_positive))-ell)
    pos('majorant_below_positive_background',ell-h)
    pos('sinh_global_inequality',den*(1-sigma)-Q(3,2))
    pos('vacuum_coefficient',32*pi*pi*pi*pi/den**2-c0)
    pos('spin_resolved_central_exponent',pi*sq(200)-40)
    flag('spin_resolved_central_absorption',4*CZ<100*2**40)
    flag('vacuum_remainder_coefficient',Q(1280,3)+1<512)
    flag('vacuum_source_coefficient',Q(3200,3)+1<1100)

    kap=Q(901699,10**7); beta=Q(11803397,50000000); a=Q(2*10**20); K0=62000000000000000000
    b=kap*a; B=beta*a; sab=sq(a*b); Slo=sq(2*a*b)
    rate=4*pi*sq(kap)+cw*sq(beta*(beta-kap))-2*h*sq(beta)
    pref=lg(3301*10**180*a*b*b*B**10*(2*B+2)**2)
    gap=a*rate+pref
    flag('a_K_identity',a==Q(100*K0,31))
    flag('positive_vacuum_domain',a>=a_positive)
    flag('gap_source_domain',b>=Bs)
    flag('gap_protection_domain',B>=Bs)
    pos('source_protection',B-b)
    pos('source_energy_monotonicity',16*pi*pi*(beta-kap)-cw*cw*beta*kap)
    pos('source_spin_monotonicity',16*pi*pi*beta*(beta-kap)-cw*cw*kap**3)
    flag('theta_source_bound',108*b<=a*b*b)
    pos('gap_negative_rate',-rate)
    pos('finite_gap_bound',-70000000000000-gap)
    pos('gap_quarter_budget',-lg(4)-gap)
    pos('gap_all_larger_a',-a*rate-15)
    pos('gap_outer_monotonicity',2*h*sq(a*B)-4)
    pos('vacuum_remainder_budget',(h-pi)*Slo-lg(2048*a*b))
    pos('vacuum_remainder_all_larger_a',(h-pi)*Slo-2)
    pos('vacuum_remainder_all_energies',(h-pi)*Slo/2-1)

    # New spin-resolved short-cell positivity, not the old scalar-majorant lemma.
    Lt=Q(13*10**18); eta=Q(3,10**9); Atail=66
    pos('short_cell_action_increment_margin',(ell-h)*sq(2*Lt)/2-2*h)
    pos('short_cell_rational_margin',(ell-h)/sq(2)-eta)
    flag('initial_front_above_tail_domain',b>=Lt)
    pos('tail_density_coefficient',2*c0-Q(1,2*10**20))
    pos('tail_integral_prefactor',Q(3,2*10**20*131072)-Q(1,10**25))
    pos('tail_positive_moments',eta*sab-lg(6*10**25)-6*lg(Atail*(a+b)))
    pos('tail_positive_moments_all_a',eta*sab-6)
    pos('tail_positive_moments_all_L',eta*a-6)
    pos('tail_integer_reserve',ell*Slo-lg(64*10**25)-lg(b+1)-11*lg(Atail*(a+b)))
    pos('tail_integer_reserve_all_a',ell*Slo-12)
    pos('tail_integer_reserve_all_L',ell*Slo/2-12)
    pos('endpoint_pointwise_positivity',lg(c0*b)+(ell-h)*Slo-lg(2))
    pos('endpoint_half_interval_mass',lg(c0/4)+lg(b)/2+ell*Slo)
    pos('H_minimum_above_old_error_majorant',h*sq(2)-Q(44,5))
    pos('H_maximum_below_source_upper',2*pi-h)
    pos('tail_raw_low_solve_growth',h*sq(a)-5)
    pos('tail_polynomial_absorption',Bs/10-lg(1536)-2*lg(Bs)-2*lg(Bs+2)+lg(Bs)/2)
    pos('tail_polynomial_all_B',Bs/10-Q(7,2))
    pos('tail_combined_coefficient',Q(9,10)*Bs-lg(129))
    pos('tail_cell_cutoff',2*(a+b)-(b+2))
    pos('tail_degree_margin',64*lg(2)-43-Q(29,25))
    pos('tail_power_budget',b-4*lg(b+2))
    pos('tail_power_budget_all_L',1-4/(b+2))
    pos('tail_constant_budget',a-lg(64))
    pos('closed_invariant',1-Q(1,2)-Q(9,128))
    flag('first_degree_exact',64*(a+b)==13954174720000000000000)
    flag('initial_front_row_count',2*b+1==36067960000000000001)

    # Fixed-beta endpoint, no floating-point root-finder decides these signs.
    # Bracket by exact interval bisection on the monotone branch; recorded rationals.
    left=Q('0.0901699'); right=Q('0.09016994')
    def phi(k):return 4*pi*sq(k)+cw*sq(beta*(beta-k))-2*h*sq(beta)
    for _ in range(85):
        mid=(left+right)/2; val=phi(mid)
        if val.hi<0:left=mid
        elif val.lo>0:right=mid
        else:break
    lo,hi=left,right
    pos('fixed_endpoint_lower_sign',-phi(lo))
    pos('fixed_endpoint_upper_sign',phi(hi))
    pos('fixed_endpoint_monotonicity',16*pi*pi*(beta-hi)-cw*cw*beta*hi)
    pos('explicit_kappa_inside_endpoint',lo-kap)
    golden=(sq(5)-1)/2
    lim=(5*sq(5)-11)/2
    lmlo=Q('0.0901699437494742410229341718')
    lmhi=Q('0.0901699437494742410229341719')
    def quad(k):return k*k+11*k-1
    pos('limiting_root_lower_sign',-quad(lmlo))
    pos('limiting_root_upper_sign',quad(lmhi))
    pos('limiting_root_formula_lower',lim-lmlo)
    pos('limiting_root_formula_upper',lmhi-lim)
    pos('golden_stationary_domain',1-golden)
    pos('limiting_protection',sq(5)-2-lim)
    pos('limiting_source_monotonicity',(sq(5)-2)-lim-(sq(5)-2)*lim)
    pos('finite_value_improvement',kap-Q('0.09'))
    pos('no_claim_of_beyond_endpoint',lim-kap)
    pos('fixed_endpoint_below_unchanged_supremum',lmlo-hi)

    failed=[k for k,v in checks.items() if not v]
    result={'status':'conditional_numerical_inequalities_passed' if not failed else 'failed',
            'scope':'Rational inequality checks for the written conditional analytic argument, not formal operator-proof verification and not a computed spectrum.',
            'precision_bits':args.precision,'check_count':len(checks),'failed':failed,
            'geometry':{'domain':'sqrt(E+J)+sqrt(E-J)<=2 sqrt(B)',
                        'M':M,'rho':str(rho),'n0':n0,'Bstar':str(Bs),
                        'analytic_G0':G0,'degree_upper':nbar,'local_G':Gloc,'local_degree':Nloc,'shape_Hilbert_inverse_rate':str(CH),'shape_measure_inverse_rate':str(CM),
                        'normalization_rate':str(2*qnorm),'weight_rate':str(cw),
                        'geometric_weight_rate':pack(2*n0/sq(M-1))},
            'weighted_repair':{'prefactor':'10^180 B^10 (e+2)^2',
                              'weight':'exp(q sqrt(B^2-B E+J^2/4))'},
            'finite_parameters':{'kappa':str(kap),'K0':K0,'a0':str(a),'b':str(b),'beta':str(beta),'B_gap':str(B),
                                 'h':str(h),'ell':str(ell),'c0':str(c0),'gap_log_upper':pack(gap),'leading_rate':pack(rate),'a_positive_domain':str(a_positive),'tail_L_domain':str(Lt),'tail_eta':str(eta),
                                 'first_degree':str(64*(a+b)),'initial_front_count':str(2*b+1),
                                 'anchor_support_upper':str(2*M*B),'slope':str((1+kap)/12)},
            'endpoints':{'fixed_beta_bracket':[str(lo),str(hi)],'fixed_beta_interval':pack(I(lo,hi)),
                         'limiting_polynomial':'kappa^2+11 kappa-1',
                         'limiting_exact':'(5 sqrt(5)-11)/2','limiting_endpoint_unchanged':True,'limiting_bracket':[str(lmlo),str(lmhi)]},
            'checks':checks,'margins':margins}
    dest=root/args.output
    if args.verify:
        if json.loads(dest.read_text())!=result:raise SystemExit('Certificate differs from saved result')
    else:dest.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'checks':len(checks),'failed':failed,'precision':args.precision,
                      'gap_log_upper':pack(gap),'fixed_endpoint':pack(I(lo,hi))},indent=2))
    if failed:raise SystemExit(1)
    if args.replay_prior:
        subprocess.run([sys.executable,'-B','verify_round11.py','--verify','--replay-prior'],
                       cwd=root/'inputs/kappa_round11',check=True)

if __name__=='__main__':main()
