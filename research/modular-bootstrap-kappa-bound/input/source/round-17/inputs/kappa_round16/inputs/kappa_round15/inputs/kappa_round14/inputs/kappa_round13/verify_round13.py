#!/usr/bin/env python3
"""Exact inequalities for round 13, conditional on the analytic source premises.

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

    M=10**40; H=10**20; rho=Q(1000001,1000000); A0=Q(H+1,H-1)
    n0=628318530718197486117; nbar=900000000000000000000; G0=628318216558929
    Ga=54; Gf=28; qnorm=Q(63,5) # I >= exp(-25.2 B), rechecked with new geometry
    cw=Q("12.56637061438")
    center=Q(M+1,2); axis=Q(M-1,4)*(rho+1/rho); zmax=center+axis
    pos('ellipse_left_endpoint_regime',axis-center-H)
    pos('ellipse_modulus',2*M-zmax)
    pos('complex_action_rate',G0-2*pi*sq(M-1)*(sq(rho)-1/sq(rho)))
    flag('ellipse_minus_one_identity',axis-center+1==Q(M-1,4)*(rho-1)**2/rho)
    pos('all_spin_endpoint_kernel_prefactor',10**44-16*pi*pi*(zmax+1)*Q(5,3)-8*CZ)
    flag('shape_column_measure_prefactor',72*10**44<10**46)
    pos('threshold_analytic_absorption',(Ga-CM)*Bs-lg(2*10**46)-4*lg(Bs))
    pos('threshold_analytic_all_B',(Ga-CM)*Bs-4)
    flag('energy_analytic_prefactor',5*10**44<10**45)
    pos('energy_analytic_absorption',(Gf-CH/2)*Bs-lg(10**45)-3*lg(Bs))
    pos('energy_analytic_all_B',(Gf-CH/2)*Bs-3)
    pos('row_degree_rounding',nbar-sq(2)*n0-2/Bs)
    pos('target_remainder_constant',2000002-2*iv(A0)/(rho-A0))
    flag('reconstruction_signal_constant',H+2<2*10**20)
    flag('reconstruction_tail_constant',4*10**36+2000002<5*10**36)
    pos('geometric_weight_below_selected',cw-2*n0/sq(M-1))
    pos('geometric_weight_above_four_pi',2*n0/sq(M-1)-4*pi)
    slack=n0*lg(rho/A0)-G0
    pos('scalar_normalization_reconstruction_tail_rate',slack-Ga-100)
    pos('scalar_normalization_tail_finite',(slack-Ga)*Bs-lg(2*5*10**36*nbar**4)-4*lg(Bs))
    pos('scalar_normalization_tail_all_B',(slack-Ga)*Bs-4)
    # Reprove normalization for the new anchor; the old inverse is still the same compression.
    norm_rate=2*n0*lg(A0)
    normpref=lg(H*(4*10**20)**2)+8*lg(nbar*Bs)+2*lg(A0)
    pos('normalization_lower_bound',(2*qnorm-norm_rate)*Bs-normpref)
    pos('normalization_lower_bound_all_B',(2*qnorm-norm_rate)*Bs-8)
    ng=slack-Ga-qnorm; eg=slack-Gf
    pos('normalized_threshold_tail_rate',ng-100)
    pos('normalized_threshold_tail_finite',ng*Bs-lg(5*10**36*nbar**4)-4*lg(Bs))
    pos('normalized_threshold_tail_all_B',ng*Bs-4)
    pos('energy_evaluation_tail_rate',eg-140)
    pos('energy_evaluation_tail_finite',eg*Bs-lg(5*10**36*nbar**4)-4*lg(Bs))
    pos('energy_evaluation_tail_all_B',eg*Bs-4)
    flag('normalized_threshold_signal',2*10**30*nbar**4*A0+1<10**120)
    flag('energy_observation',(2*10**75)**2>=H*L0*(2*M)**3)
    flag('energy_evaluation_signal',2*10**20*nbar**4*(2*10**75)*A0+1<10**185)
    pos('direct_same_interval_tail',n0*lg(rho)-G0-Ga-qnorm)
    flag('direct_numerator_sup',nbar*10**10+1<10**32)

    # New anchor: rows |J|<=2B, M=10^40, supports [tau_J, M tau_J], total energy <=2MB.
    pos('strip_mass_bound',100-lg(2*M))
    flag('anchor_TV_coefficient',23**2>=500)
    flag('anchor_c_norm_coefficient',140>=23*6)
    pos('log_high_energy_prefactor',sq(Bs)-1-lg(2*M*Bs))
    pos('log_high_energy_prefactor_all_B',sq(Bs)/2-1)
    pos('anchor_low_column_constant',10**40-2000*D0*sq(2*M))
    pos('anchor_column_absorption',Bs/100-lg(10**40)-4*lg(Bs))
    pos('anchor_column_all_B',Bs/100-4)
    pos('anchor_norm_sum_absorption',Bs/100-lg(280*Bs))
    pos('anchor_norm_sum_all_B',Bs/100-1)
    pos('anchor_halfmoment_absorption',Bs/100-lg(2*M*Bs)/2)
    pos('anchor_halfmoment_all_B',Bs/100-Q(1,2))
    pos('anchor_kernel_prefactor_absorption',Bs/100-lg(D0)-lg(Bs)/2)
    pos('anchor_kernel_prefactor_all_B',Bs/100-Q(1,2))
    Gloc=1800000000000000000; Nloc=3000000000000000000
    pos('anchor_local_complex_rate',Gloc-Q(5084,100)-4*pi*sq(Q(2*M)/Bs))
    pos('anchor_local_remainder_rate',Nloc*lg(2)-Gloc-1)
    pos('anchor_local_remainder_finite',(Nloc*lg(2)-Gloc)*Bs-lg(10*(Nloc+2)*Bs))
    flag('anchor_pointwise_constant',(Nloc+1)*(1+L0*(2*M)**3)+10*(Nloc+2)<10**150)
    flag('local_energy_L2_constant',200000**2>8*L0)
    pos('low_energy_local_complex',(27-CH/2)*Bs-4*pi*sq(2*Bs)-lg(10**11)-2*lg(Bs))
    pos('low_energy_local_complex_all_B',(27-CH/2)*Bs-2*pi*sq(2*Bs)-2)
    pos('low_energy_local_tail',100*lg(2)-27-1)
    flag('low_energy_exterior_constant',102*200000+500<10**8)
    flag('weighted_inverse_constant',10**8*10**185+10**11<10**195)
    flag('full_weighted_repair_constant',10**195+10**270+10**152<10**280)
    pos('uniform_exp13_absorption',(13-cw)*Bs-280*lg(10)-10*lg(Bs))
    pos('uniform_exp13_all_B',(13-cw)*Bs-10)


    # Exact critical-action vacuum estimate. These algebraic constants support
    # the derivation in analysis.md, not sampled pointwise positivity.
    pos('vacuum_denominator_cross_term',7-2*pi)
    pos('vacuum_denominator_linear_t',87-2*pi-8*pi*pi)
    flag('vacuum_denominator_envelope',100>=87 and 100>=7 and 100>=1)
    pos('vacuum_D_lower_coefficient',4*pi*pi/100-Q(1,4))
    flag('vacuum_q1_lower_coefficient',2*Q(1,4)**2==Q(1,8))
    eps=Q(1,2**20*66**6)
    # Association: Cov_sigma(x^2,w)>=0 for every positive sigma=p dx
    # when x>=0 and w increases. This is proved, not numerically tested.
    flag('weighted_edge_positive_coefficient',Q(3,2**19*66**6)==6*eps)
    flag('weighted_moment_net_coefficient',6*eps-2*eps==4*eps)
    flag('variation_reserve_coefficient',Q(4,32)==Q(1,8))
    flag('degree_linear_envelope',64+2<=66)
    flag('nonzero_spin_central_prefactor',4*CZ<100*2**40)
    pos('nonzero_spin_central_exponent',pi*sq(200)-40)
    flag('vacuum_full_prefactor',Q(3200,3)+1<1100)
    flag('vacuum_remainder_prefactor',Q(1280,3)+1<512)

    kap=Q('0.090169943749'); beta=Q('0.2360679775')
    a=Q(10**16); K0=3100000000000000
    b=kap*a; B=beta*a; S=a+b+1
    rate=4*pi*sq(kap)+cw*sq(beta*(beta-kap))-4*pi*sq(beta)
    pref=lg(Q(3301,1)/eps)+280*lg(10)+lg(a)+2*lg(b)+10*lg(B)+2*lg(2*B+2)+10*lg(a+2*B+1)
    gap=a*rate+pref
    flag('a_K_identity',a==Q(100*K0,31))
    flag('a_large_domain',a>=Bs)
    flag('gap_source_band_domain',b>=Bs)
    flag('gap_protection_band_domain',B>=Bs)
    pos('source_protection',B-b)
    pos('source_energy_monotonicity',16*pi*pi*(beta-kap)-cw*cw*beta*kap)
    pos('source_spin_monotonicity',16*pi*pi*beta*(beta-kap)-cw*cw*kap**3)
    flag('theta_source_polynomial',108*b<=a*b*b)
    pos('gap_negative_rate',-rate)
    pos('finite_gap_bound',-21000-gap)
    pos('gap_quarter_budget',-lg(4)-gap)
    pos('gap_all_larger_a',-a*rate-25)
    pos('gap_outer_monotonicity',4*pi*sq(a*B)-24)

    base_exp=2*pi*sq(2*a*b)
    vac_margin=pi*sq(2*a*b)
    pos('vacuum_remainder_budget',vac_margin-lg(Q(2048,1)*a*b/eps)-10*lg(S))
    pos('vacuum_remainder_all_larger_a',vac_margin-12)
    pos('vacuum_remainder_all_energies',vac_margin-22)
    pos('pointwise_endpoint_q1_over_H',lg(b)+6*lg(S)-lg(16*eps))
    pos('endpoint_half_interval_mass',base_exp+lg(b)/2-lg(32)-4*lg(S))
    pos('endpoint_mass_all_larger_a',base_exp-Q(7,2))
    pos('endpoint_mass_all_energies',base_exp/2-4)
    # beta_res >= eps exp(2pi sqrt(a)S_action)/(8*66^4(L+1)(a+L+1)^14).
    pos('all_cell_integer_reserve',base_exp-lg(Q(8*66**5,1)/eps)-lg(b+1)-15*lg(S))
    pos('reserve_all_larger_a',base_exp-16)
    pos('reserve_all_later_L',base_exp/2-16)
    # No ell>h or huge lower energy from a difference of actions is used.

    # Complete moment-cancelled tail, with the critical polynomial factor.
    pos('tail_raw_monotonicity',(2*pi*sq(2*a)-5)*sq(Bs)-21)
    pos('tail_repair_monotonicity',2*pi*sq(2*a*Bs)-24)
    pos('tail_mu_growth_cancelled',2*pi*sq(a)-5)
    pos('tail_polynomial_absorption',Bs/10-lg(1536)-2*lg(Bs)-2*lg(Bs+2)+lg(Bs)/2)
    pos('tail_polynomial_all_B',Bs/10-Q(7,2))
    pos('tail_sum_absorption',Q(9,10)*Bs-lg(129))
    Sstar=2*Bs
    pos('critical_weight_tail_absorption',Sstar+lg(eps)-10*lg(2*Sstar))
    pos('critical_weight_tail_absorption_all_S',Sstar-10)
    pos('tail_degree_margin',64*lg(2)-44-Q(4,25))
    pos('tail_power_budget',Q(3,25)*Bs-4*lg(Bs+2))
    pos('tail_power_budget_all_L',Q(3,25)-4/(Bs+2))
    pos('tail_constant_budget',Bs/25-lg(64))
    pos('closed_invariant',1-Q(1,2)-Q(9,128))
    flag('tail_cutoff_bigger_than_endpoints',b+2>b+1)
    flag('tail_cutoff_linear_bound',b+2<=2*(a+b))

    def phi(k):return 4*pi*sq(k)+cw*sq(beta*(beta-k))-4*pi*sq(beta)
    left=Q('0.0901699437491');right=Q('0.0901699437493')
    for _ in range(70):
        mid=(left+right)/2; val=phi(mid)
        if val.hi<0:left=mid
        elif val.lo>0:right=mid
        else:break
    pos('fixed_endpoint_lower_sign',-phi(left))
    pos('fixed_endpoint_upper_sign',phi(right))
    pos('fixed_endpoint_monotonicity',16*pi*pi*(beta-right)-cw*cw*beta*right)
    pos('explicit_value_inside_fixed_endpoint',left-kap)
    lim=(5*sq(5)-11)/2
    pos('no_new_asymptotic_endpoint_claim',lim-right)
    pos('explicit_finite_improvement',kap-Q('0.0901699'))
    flag('a_reduction_factor',Q(2*10**20)/a==20000)

    failed=[k for k,v in checks.items() if not v]
    result={'status':'conditional_numerical_inequalities_passed' if not failed else 'failed',
      'scope':'Exact numerical inequalities for the written conditional proof. No formal operator verification or computed spectrum.',
      'precision_bits':args.precision,'check_count':len(checks),'failed':failed,
      'geometry':{'M':M,'H':H,'rho':str(rho),'n0':n0,'nbar':nbar,'G0':G0,
                  'local_rate':Gloc,'local_degree':Nloc,'weight_rate':str(cw),'Bstar':str(Bs)},
      'parameters':{'kappa':str(kap),'beta':str(beta),'a0':str(a),'K0':K0,'b':str(b),'B_gap':str(B),
                    'majorant':'epsilon*(a+e+1)^(-10)*exp(2*pi*sqrt(a)*S(e,j))','epsilon':str(eps),
                    'first_degree':str(64*(a+b)),'initial_front_count':str(2*b+1)},
      'results':{'gap_log_bound':pack(gap),'rate':pack(rate),'gap_log_prefactor':pack(pref),
                 'fixed_endpoint_lo':str(left),'fixed_endpoint_hi':str(right),'fixed_endpoint_display':float((left+right)/2),
                 'unchanged_open_endpoint':pack(lim),'distance_to_open_endpoint':pack(lim-kap)},
      'checks':checks,'margins':margins}
    out=root/args.output
    if args.verify:
        stored=json.loads(out.read_text())
        if stored!=result:raise SystemExit('Saved certificate does not match recomputation')
    else:out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'checks':len(checks),'failed':failed,
                      'gap_log_upper_display':result['results']['gap_log_bound']['hi_display'],
                      'fixed_endpoint_display':result['results']['fixed_endpoint_display']},indent=2))
    if failed:raise SystemExit(1)
    if args.replay_prior:
        subprocess.run([sys.executable,'-B','verify_round12.py','--verify','--replay-prior'],
                        cwd=root/'inputs/kappa_round12',check=True)

if __name__=='__main__':main()
