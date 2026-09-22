#!/usr/bin/env python3
"""Directed rational checks for a boundary-localized short-cell repair.

This verifies constants in analysis.md, not canonical/Gram identities, not
an infinite-dimensional theorem by sampling, and not actual spectral nodes.
Python standard library only. All comparisons use outward intervals.
"""
from __future__ import annotations
import argparse
import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import rational_intervals as ar


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--bits', type=int, choices=(128,256), default=128)
    ap.add_argument('--output', default='verification.json')
    ap.add_argument('--verify', action='store_true')
    args = ap.parse_args()
    ar.BITS=args.bits; ar.LOG_TERMS=48 if args.bits==128 else 96
    ar.log_point.cache_clear()
    I=ar.I; one=I.p(1); scale=1<<args.bits
    def iv(x): return x if isinstance(x,I) else I.p(x)
    def dy(x):
        x=iv(x)
        l=x.lo.numerator*scale//x.lo.denominator
        h=-((-x.hi.numerator*scale)//x.hi.denominator)
        return I(Q(l,scale),Q(h,scale))
    def lg(x): return dy(iv(x)).log()
    def sq(x): return iv(x).sqrt()
    def pack(x):
        x=dy(x)
        return {'lower':str(x.lo),'upper':str(x.hi),
                'lower_display':float(x.lo),'upper_display':float(x.hi)}
    pi=dy(16*ar.atan_alternating(Q(1,5),ar.LOG_TERMS)
          -4*ar.atan_alternating(Q(1,239),20 if args.bits==128 else 40))
    checks=[]
    def pos(name,x):
        x=iv(x)
        checks.append({'name':name,'passed':x.lo>0,'margin':pack(x)})
    def flag(name,b): checks.append({'name':name,'passed':bool(b)})

    bstar=Q(10**6); astar=bstar
    H=10**8; M=H**2; rho=Q(101,100); A0=Q(H+1,H-1)
    n0=628330000; nbar=630000000
    G=6252032; Gf=6252018; qhalf=Q(51,4)
    eps=Q(1,2**20*66**6)
    Cpoly=10**140; power=12

    # Exact short-cell geometry on the parameter-2 xi ellipse.
    flag('xi_real_semiaxis',Q(2,1)+Q(1,2)==Q(5,2))
    flag('xi_imag_semiaxis',Q(2,1)-Q(1,2)==Q(3,2))
    flag('input_displacement_coefficient',Q(9,8)**2==Q(81,64))
    pos('complex_input_within_four_of_cutoff',4-(2+Q(81,64)))
    pos('scalar_sqrt_stays_in_right_half_plane',1-4/bstar-Q(1,2))
    pos('poisson_argument_small',Q(1,100)-4/(bstar*(M-1)))
    pos('arcsinh_lipschitz_three_halves',Q(3,2)-1/sq(1-Q(1,100)))
    pos('local_Cheb_growth_inside_old_A0',lg(A0)-6/sq(bstar*(M-1)))
    pos('local_growth_exponent_forty',40-6*(n0+1/bstar)/sq(M-1))
    pos('rounding_degree_cap',nbar-n0-2/bstar)
    pos('right_endpoint_integral_factor',1-12/bstar)
    flag('complex_target_extra_degree_factor',2*(H+1)+2<10**9)
    flag('complex_reconstruction_tail_coefficient',2*10**6*10**9+202<10**16)
    pos('analytic_target_remainder_constant',202-2*iv(A0)/(rho-A0))

    # These analytic growth rates and observations are round-10 inputs.
    gnorm=n0*lg(rho)-G-qhalf
    genergy=n0*lg(rho)-Gf
    pos('normalized_tail_linear_rate_exceeds_46',gnorm-46)
    pos('energy_tail_linear_rate_exceeds_73',genergy-73)
    tail_logs=lg(10**16)+5*lg(nbar*bstar)
    pos('normalized_entire_tail_below_one',gnorm*bstar-40*sq(bstar)-tail_logs)
    pos('normalized_entire_tail_decreases',gnorm-20/sq(bstar)-5/bstar)
    pos('energy_entire_tail_below_one',genergy*bstar-40*sq(bstar)-tail_logs)
    pos('energy_entire_tail_decreases',genergy-20/sq(bstar)-5/bstar)
    flag('threshold_signal_coefficient',10**13*nbar**5+1<10**60)
    flag('energy_signal_coefficient',5*10**41*nbar**5+1<10**90)

    # Combine normalized threshold, Q-energy duality and inherited exterior bounds.
    flag('low_solve_exterior_coefficient',10**8*10**90==10**98)
    flag('threshold_times_anchor_coefficient',10**60*10**65==10**125)
    flag('threshold_times_direct_coefficient',10**60*10**14==10**74)
    flag('three_completed_terms_fit',10**98+10**125+10**74<10**140)
    flag('completed_polynomial_degree',max(8,9,6)<=12)
    pos('raw_cosine_growth_below_five',5-Q(3,2)*pi)
    flag('raw_physical_complex_prefactor',2*172947960+200<10**10)
    flag('raw_polynomial_fits',10**10<10**140)
    pos('exterior_ratio_is_decreasing',(2*pi*sq(2*astar)-5)*sq(bstar)-24)
    flag('chebyshev_truncation_factor',Q(2)/(Q(2)-1)==2)
    flag('two_exponential_terms_factor',40>=5)
    flag('cell_source_variation_constant',2*3*2==12)
    flag('combined_tail_constant',2*2*12*4==192)
    flag('combined_polynomial_degree',power+2+10==24)

    # Uniform two-variable bounds, a>=10^6, B>=10^6.
    gamma=dy(4*pi-2*pi*sq(2))
    cstar=dy(6*lg(2)-gamma-40/sq(astar))
    Kpoly=192*Cpoly/eps
    logK=lg(Kpoly)
    Xstar=sq(astar*bstar)
    maxP=logK+24*lg(3*astar*bstar)
    pos('relative_margin_before_polynomials',cstar-Q(438,1000))
    pos('polynomial_over_X_is_decreasing',maxP-48)
    pos('uniform_polynomial_cost_less_than_X_over_500',Xstar/500-maxP)
    pos('uniform_error_exponent_043',cstar-Q(1,500)-Q(43,100))
    pos('shell_budget_at_domain_endpoint',Q(43,100)*Xstar-lg(64)-4*lg(bstar))
    pos('shell_budget_increases_in_B',Q(43,200)*Xstar-4)
    flag('degree_fits_prior_moment_cap',3<66 and 8<66) # 3(a+L)+8 <= 66(a+L+1)

    # The critical positivity/reserve arguments use only n<=66(a+L+1).
    Sstar=astar+bstar+1
    crit=2*pi*sq(2*astar*bstar)
    reserve=crit-lg(8*66**5/eps)-lg(bstar+1)-15*lg(Sstar)
    endpoint=crit+Q(1,2)*lg(bstar)-4*lg(Sstar)-lg(32)
    pos('uniform_critical_reserve_at_endpoint',reserve)
    pos('reserve_increases_in_L',crit/2-16)
    pos('reserve_increases_in_a',2*pi*sq(2)*bstar-15)
    pos('movable_endpoint_mass_exceeds_one',endpoint)
    pos('endpoint_condition_increases_in_L',crit/2-4)
    pos('endpoint_condition_increases_in_a',2*pi*sq(2)*bstar-4)
    pos('pointwise_endpoint_density_dominates_error',bstar*Sstar**6/(8*eps)-2)
    flag('half_open_reserve_loss',Q(4,64)==Q(1,16))
    pos('half_open_compact_interval_reserve',Q(15,16)-Q(1,2))
    flag('invariant_budget_closes',Q(1,2)+Q(9,128)<1)

    # Exact first-cell degree of the previously certified no-Theta tuple.
    a=10**16; kap=Q('0.090169943749'); b=kap*a
    flag('finite_b_is_integer',b.denominator==1)
    b=int(b); B=b+2
    k=isqrt(36*a*B)
    if k*k<36*a*B: k+=1
    old=64*(a+b)
    flag('exact_new_degree_floor_check',(k-1)**2<36*a*B<=k*k)
    flag('first_degree_is_recorded_value',k==18016986359999298)
    flag('first_degree_reduced',old>38*k)
    pos('old_gap_source_is_NOT_in_boundary_layer',Q('0.2360679775')*a-b-4)
    x=dy(sq(a*B)); R=a+B+1
    logE=dy(logK+24*lg(R)+gamma*x+40*sq(B)-k*lg(2))
    pos('finite_cell_bound_below_uniform_043',-Q(43,100)*x-logE)
    gold=(5*sq(5)-11)/2
    pos('unchanged_kappa_record_below_golden_endpoint',gold-kap)

    failure=[c['name'] for c in checks if not c['passed']]
    examples=[]
    for r in [Q('0.090169943749'),Q(1),Q(10**6),Q(10**12)]:
        L=r*a
        assert L.denominator==1
        L=int(L)
        kn=isqrt(36*a*(L+2))
        if kn*kn<36*a*(L+2):kn+=1
        ko=64*(a+L)
        examples.append({'L_over_a':str(r),'L':str(L),'old_degree':str(ko),
                         'new_degree':str(kn),'ratio_old_to_new':pack(Q(ko,kn))})
    result={'status':'conditional_numerical_inequalities_passed' if not failure else 'failed',
        'scope':'Numerical constants for analysis.md only. Not independent proof of inherited analytic premises. No spectrum or nodes computed.',
        'bits':args.bits,'check_count':len(checks),'failed':failure,
        'geometry':{'M':str(M),'rho':str(rho),'n0':n0,'B_min':str(bstar),
                    'local_column_prefactor':'10^140 B^12','local_column_rate':'40 sqrt(B)'},
        'tail':{'degree':'ceil(6 sqrt(a(L+2)))','uniform_bound':'exp(-0.43 sqrt(a(L+2)))',
                'gamma':pack(gamma),'uniform_margin_before_polynomial':pack(cstar),
                'max_log_prefactor_at_domain_endpoint':pack(maxP),'log_Kpoly':pack(logK)},
        'fixture':{'a0':str(a),'b0':str(b),'kappa':str(kap),'old_first_degree':str(old),
                   'new_first_degree':str(k),'first_cell_log_error_upper_bound':pack(logE),
                   'uniform_first_cell_log_error_bound':pack(-Q(43,100)*x)},
        'examples':examples,'checks':checks}
    path=Path(__file__).resolve().parent/args.output
    if args.verify:
        stored=json.loads(path.read_text())
        if stored!=result:raise SystemExit('Certificate does not match recomputation')
    else:path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'checks':len(checks),'failed':failure,
        'new_first_degree':k,'old_first_degree':old,'ratio':float(Q(old,k)),
        'first_cell_log_error_upper':float(logE.hi)},indent=2))
    if failure:raise SystemExit(1)

if __name__=='__main__':main()
