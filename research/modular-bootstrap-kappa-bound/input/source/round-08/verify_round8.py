#!/usr/bin/env python3
"""Round-8 exact inequality certificate; not a formal operator proof or spectrum."""
from __future__ import annotations
import argparse
import hashlib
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
    args=ap.parse_args()
    ar.BITS=args.precision
    ar.LOG_TERMS=42 if args.precision==128 else 84
    ar.log_point.cache_clear()
    pi=16*ar.atan_alternating(Q(1,5),ar.LOG_TERMS)-4*ar.atan_alternating(Q(1,239),14 if args.precision==128 else 28)
    I=ar.I; sq=ar.sq; lg=ar.lg
    root=Path(__file__).resolve().parent
    checks:dict[str,bool]={}; margins={}
    def interval(v):return v if isinstance(v,I) else I.p(v)
    def pack(v):
        v=interval(v); den=1<<args.precision
        lo=Q(v.lo.numerator*den//v.lo.denominator,den)
        hi=Q(-((-v.hi.numerator*den)//v.hi.denominator),den)
        return {'lo':str(lo),'hi':str(hi),'lo_display':float(lo),'hi_display':float(hi)}
    def pos(key,v,threshold=0):
        if key in checks:raise ValueError('Duplicate check: '+key)
        v=interval(v)-threshold;checks[key]=v.lo>0;margins[key]=pack(v)
    def flag(key,v):
        if key in checks:raise ValueError('Duplicate check: '+key)
        checks[key]=bool(v)
    B0=10**6; M=10**8; H=10**4; Lam=M+1
    D=345895983; CZ=172947960; L=2*10**9
    CH=Q(253,10); CM=Q(127,5); qhalf=Q(51,4)
    rho=Q(21,20); A=Q(10001,9999)
    normal_rate=Q(257,20) # 12.85 for the normalized threshold functional
    C=Q(13); Cref=Q(131,10)
    Nrate=64000; nfac=64001
    center=Q(M+1,2); semiax=Q(M-1,4)*(rho+1/rho); zmax=center+semiax
    # Inherited quantitative bounds are replayed, not inferred from the new checks.
    flag('inherited_domain',B0==10**6)
    # General input-spin threshold row: exact endpoint-preserving kernel bounds.
    pos('physical_ellipse_regime',semiax-center-sq(M))
    pos('physical_ellipse_growth',3066-4*pi*sq(semiax-center))
    pos('general_higher_column_prefactor',2*10**10-8*pi*pi*(zmax+2)*Q(5,3))
    pos('continued_central_column_prefactor',3*10**10-2*10**10-4*CZ)
    flag('weighted_column_integral_constant',12*3*10**10<4*10**11)
    pos('general_threshold_analytic_absorption',(3094-3066-CM)*B0-lg(8*10**11)-4*lg(B0))
    pos('general_threshold_analytic_all_B',(3094-3066-CM)*B0,4)
    # Norm on high strips; edge rows |J|=B are explicitly included.
    pos('strip_weight_log_bound',40-2*lg(M))
    flag('strip_row_count_bound',2*B0+1<=3*B0)
    pos('strip_total_TV_constant',121-120)
    pos('observation_measure_lower',Q(2*H,M+1),Q(1,H))
    flag('scalar_subset_normalization',qhalf==Q(51,4))
    pos('observation_polynomial_sup_constant',sq(H-1),2)
    pos('observation_polynomial_derivative_constant',1-Q(16,H-1))
    pos('observation_approximation_L2_constant',4000-2*sq(H-1)/(rho-1))
    pos('low_target_approximation_constant',50-2*A/(rho-A))
    # Eliminate the scalar sqrt(z) exactly before energy extrapolation.
    flag('low_reconstruction_signal_constant',100*(6*10001+1)<10**7)
    flag('low_reconstruction_tail_constant',4000*(6*10001+1)+50<10**9)
    g=Nrate*lg(rho/A)-3094-qhalf
    pos('normalized_threshold_tail_rate',g,3)
    pos('normalized_threshold_tail_at_B0',g*B0-lg(10**9)-7*lg(nfac*B0))
    pos('normalized_threshold_tail_all_B',g*B0,7)
    sgap=normal_rate-Nrate*lg(A)
    pos('normalized_threshold_signal_at_B0',sgap*B0-lg(2*10**7)-7*lg(nfac*B0)-lg(A))
    pos('normalized_threshold_signal_all_B',sgap*B0,7)
    pos('normalized_threshold_combining_two_terms',normal_rate*B0-lg(2))
    sg=Nrate*lg(rho)-3094-qhalf
    pos('direct_anchor_same_interval_rate',sg)
    pos('direct_anchor_same_interval_remainder',sg*B0-lg(4000*nfac*B0+50))
    pos('direct_anchor_same_interval_all_B',sg*B0,1)
    flag('direct_anchor_sup_constant',100*nfac+1<10**7)
    # Algebraic sanity tests for the reconstruction identity, not a theorem proof.
    pp=[Q(3,7),Q(-5,11),Q(2),Q(7,13),Q(-1,19),Q(5,3)]
    c=Q(17,23)
    qq={2*n:v for n,v in enumerate(pp)};qq[1]=c
    rr={j:(j-1)*v for j,v in qq.items()}
    flag('rank_elimination_polynomial_identity',rr[1]==0 and all(rr[2*n]==(2*n-1)*v for n,v in enumerate(pp)))
    flag('rank_reconstruction_polynomial_identity',all(rr[2*n]/(2*n-1)==v for n,v in enumerate(pp)))
    # Multi-spin anchor rough norms, used only to suppress approximation remainders.
    pos('strip_TV_11',11-sq(120))
    pos('strip_weighted_TV_44',44-4*sq(120))
    pos('log_C_vs_sqrt_B',sq(B0)-1-lg(Lam*B0))
    pos('log_C_vs_sqrt_B_all_B',sq(B0)/2,1)
    pos('anchor_general_low_column_constant',10**18-12*D*sq(120*Lam))
    pos('anchor_low_column_absorption',Q(B0,100)-lg(10**18)-4*lg(B0))
    pos('anchor_low_column_all_B',Q(B0,100),4)
    pos('anchor_TV_below_low_solve',Q(2541,100)*B0-lg(44*B0))
    pos('anchor_TV_below_low_solve_all_B',Q(2541,100)*B0,1)
    pos('anchor_norm_sum_absorption',Q(B0,100)-lg(2))
    pos('anchor_half_moment_absorption',Q(B0,100)-lg(Lam*B0)/2)
    pos('anchor_half_moment_all_B',Q(B0,100),Q(1,2))
    pos('local_real_prefactor_absorption',Q(B0,100)-lg(D*Lam*B0))
    pos('local_real_prefactor_all_B',Q(B0,100),1)
    pos('anchor_local_complex_growth',152-CM-Q(4,100)-4*pi*sq(Q(Lam,B0)))
    pos('complex_kernel_51_constant',51-16*pi)
    gtheta=300*lg(2)-152
    pos('anchor_local_tail_rate',gtheta,55)
    pos('anchor_local_tail_at_B0',gtheta*B0-lg(2*(301*B0+1)))
    pos('anchor_local_tail_all_B',gtheta*B0,1)
    pos('anchor_pointwise_constant',10**37-(301*L*Lam**3+302))
    # Half-inverse exterior estimate for arbitrary finite measures, including atoms.
    pos('low_solution_L2_constant',10**14-2*D*sq(L))
    pos('low_solution_half_moment_absorption',Q(B0,100)-lg(4*D)-4*lg(B0))
    pos('low_solution_half_moment_all_B',Q(B0,100),4)
    pos('low_solution_kernel_absorption',Q(B0,100)-lg(D*B0))
    pos('low_solution_kernel_all_B',Q(B0,100),1)
    pos('low_solution_local_growth',26-CH-Q(2,100)-4*pi/sq(B0))
    glow=100*lg(2)-26
    pos('low_solution_local_tail_rate',glow,43)
    pos('low_solution_local_tail_at_B0',glow*B0-lg(2*(101*B0+1)))
    pos('low_solution_local_tail_all_B',glow*B0,1)
    flag('low_solution_pointwise_constant',101*10**14+1<10**17)
    flag('raw_plus_low_solution_constant',D+10**17<10**18)
    pos('low_solution_rate_below_threshold',normal_rate-CH/2)
    flag('full_repair_polynomial_sum',10**18+10**37+10**7<10**38)
    pos('full_repair_exponent_absorption',(C-normal_rate)*B0-lg(10**38)-4*lg(B0))
    pos('full_repair_exponent_all_B',(C-normal_rate)*B0,4)
    pos('gap_source_TV_absorption',(Cref-C)*B0-lg(3301)-2*lg(B0))
    pos('gap_source_TV_all_B',(Cref-C)*B0,2)
    # Changed-operator tail: r[nu] = R nu - r[(R nu)_low d omega] when a(nu)=0.
    pos('raw_low_TV_constant',385-3*128)
    pos('tail_polynomial_absorption',Q(B0,10)-lg(384)-Q(3,2)*lg(B0)-2*lg(B0+2))
    pos('tail_polynomial_all_B',Q(B0,10),Q(7,2))
    pos('tail_two_terms_absorption',Q(9,10)*B0-lg(129))
    flag('full_tail_rate',2*14+14+1==43)
    pos('tail_degree_budget_margin',Q(1500000,2)-43,5)
    # Vacuum/tail inequalities retained from the previous round.
    h=Q(44,5); lead=Q(177,20); c0=Q(81,31250); Atail=3000002
    pos('uniform_positive_vacuum_action',Q(499,500)*pi*(1+sq(Q(4999,5000)))*sq(2)-lead)
    pos('uniform_positive_vacuum_prefactor',2*pi*pi*pi*pi/62500-c0)
    pos('positive_vacuum_vs_majorant',lead-h)
    pos('vacuum_remainder_margin',h-2*pi,Q(5,2))
    pos('tail_density_positive_coefficient',2*c0,Q(1,200))
    pos('tail_polynomial_coefficient',Q(3,200*131072),Q(1,10**7))
    pos('tail_energy_separation',lead-h-h/400,Q(1,40))
    pos('tail_endpoint_coefficient',c0/(2*sq(2)),Q(1,2000))
    pos('source_exponent_rounding',13-4*pi)
    pos('tail_shell_budget',Q(1,8)-Q(9,128))
    pos('full_invariant_budget',1-Q(1,2)-Q(1,8)-Q(9,128))
    # One-node initialization; arbitrary-TV repair needs no high moments here.
    R0=Q(12,5); R=Q(49,20); t=Q(4,5); bar=Q('0.00575')
    kap=Q('0.00573'); u=Q(22,65); beta=u*u; e0=Q(87,10)
    flag('auxiliary_order',1<R0<R)
    d1=sq(R)-1; d2=sq(R-R0)
    pos('first_degree_minimum_length',d1-d2)
    pos('first_degree_positive_prefactor',Q(2,9)*pi*pi*t*(1-t)*sq(R-R0)*d2,Q(1,100))
    def action(m):return 2*pi*(t*(1-m).sqrt()+(2*m+t*t*(1-m)).sqrt())
    ac_low=action(I.p(1/R)); ac_high=action(I.p(R0/R))
    pos('action_minimum_at_highest_old_spin',ac_low-ac_high)
    s0=Q(999,1000)*ac_high; chi=((1+sq(t))/(1-sq(t))).log(); mm=s0-e0
    pos('first_degree_positive_action_gap',mm,Q(83,100))
    pos('reference_envelope',h*sq(R0)-4*pi-Cref*sq(bar),Q(1,20))
    pos('signed_vacuum_envelope',e0-2*pi*sq(1+1/(R*B0)))
    pos('signed_gap_envelope',e0-(4*pi+Cref*sq(bar))/sq(R))
    pos('source_vacuum_dominance',4*pi*sq(R)-4*pi-Cref*sq(bar))
    pos('initial_protection_envelope',beta-bar*(R+Q(1,B0)))
    pos('small_initial_scale_envelope',Q(1,64)-bar*(R+Q(1,B0)))
    flag('gap_smallness_envelope',bar<Q(1,100))
    flag('cutoff_quadratic_stationary',2*C*u==h)
    DD=4*pi*sq(R); MM=h*u-C*beta
    pos('endpoint_M_positive',MM);pos('endpoint_D_positive',DD)
    ep=(MM/DD)*(MM/DD)
    scale=10**28
    ep_lo=Q(ep.lo.numerator*scale//ep.lo.denominator,scale)
    ep_hi=Q(-((-ep.hi.numerator*scale)//ep.hi.denominator),scale)
    pos('endpoint_left_sign',MM-DD*sq(ep_lo))
    pos('endpoint_right_sign',DD*sq(ep_hi)-MM)
    pos('endpoint_within_envelope',bar-ep_hi)
    a=Q(10**10); K0=3100000000; b=kap*a; T=R0*b; U=R*b; W=U+1; B=beta*a+4
    delta=sq(R*kap); x=sq(a*U); k=1; n=2
    flag('central_charge_index',a==Q(100*K0,31))
    flag('finite_parameter_envelope',0<kap<bar)
    flag('all_repair_bands_large',b>=B0 and B>W and U+4>b)
    flag('initial_scale_domain',b<a/100 and W<a/64)
    flag('tail_minimum_front',T>=200)
    flag('initial_degree_one',k==1 and n==2)
    pos('sinh_argument_domain',2*pi*Q(999,1000)*t*sq(a*(U-T)),1)
    pos('vacuum_action_finite_domain',1+sq(1-2/a),Q(1998,1000))
    rv=Q(5,2)*sq(a*T); rg=sq(a*b)/20
    pos('finite_reference_vacuum',rv-lg(2048*a*T))
    pos('finite_reference_gap',rg-lg(4*a*(T+2)**2))
    momrhs=lg(Q(309600)/kap)+lg(a)+3*lg(W)+3*lg(n)+chi
    pos('finite_signed_affine_positivity',mm*x-momrhs)
    pos('optional_initial_variation_reserve',s0*x-chi-lg(Q(200)/kap)-5*lg(n))
    pos('initial_endpoint_density_positive',lg(c0*U*(U-T))+(lead-h)*x)
    pos('initial_endpoint_mass_increase',lg(c0/2)+lg(U*(U-T))/2+lead*x)
    tm=sq(a*T)/40; tr=lead*sq(a*T)
    pos('finite_tail_moment_positivity',tm-lg(60000000)-6*lg(Atail*(a+T)))
    pos('finite_tail_variation_reserve',tr-lg(640000000)-lg(T+1)-11*lg(Atail*(a+T)))
    pos('tail_all_L_moment_monotonicity',a,240)
    pos('tail_all_L_reserve_monotonicity',lead*sq(a*T)/2,12)
    pos('tail_endpoint_density_positive',lg(c0*T/2)+(lead-h)*sq(a*T)-lg(2))
    pos('tail_endpoint_mass_increase',lg(T)/2+lead*sq(a*T)-lg(4000))
    pos('arbitrary_repair_exterior_monotonicity',h*sq(a*B),4)
    pos('tail_growth_negative',h*sq(a),5)
    for name,coef,loss in [('reference_vacuum',rv,2),('reference_gap',rg,3),('affine_positivity',mm*x,4),('tail_moments',tm,6),('tail_reserve',tr,12)]:
        pos('all_larger_a_'+name,coef,loss)
    phi=DD*sq(kap)-MM
    logP=lg(6626*a)+3*lg(W)+2*lg(B+2)
    logbound=a*phi+4*C+2*pi/delta+logP
    direct=4*pi*sq(a*W)+C*B-h*sq(a*B)+logP
    pos('initial_strict_error_rate',-phi)
    pos('initial_full_finite_error',-logbound,3000000)
    pos('initial_direct_finite_error',-direct,3000000)
    pos('finite_bound_encloses_direct_bound',logbound-direct)
    pos('initial_error_all_larger_a',-a*phi,6)
    old_kap=Q(13,20000)
    result={'status':'conditional_inequalities_passed' if all(checks.values()) else 'failed',
      'formal_proof':False,'spectrum_computed':False,'precision_bits':args.precision,
      'check_count':len(checks),'failed':[x for x,y in checks.items() if not y],
      'premises':['canonical kernel and continued all-spin arithmetic bounds','positive compression/Gram identity on full finite bands',
                  'round-7 Hilbert and measure inverse and scalar-strip normalization estimates','tail signed integer quadrature and full modular limit'],
      'new_bounds':{'normalized_threshold_exponent':str(normal_rate),'low_inverse_exterior_exponent':str(CH/2),
                    'complete_arbitrary_TV_repair_exponent':str(C),'reference_exponent':str(Cref),
                    'large_band_domain':B0,'tail_rate_coefficient':43},
      'anchor':{'type':'all-low-spin-row normalized threshold strips','M':M,
                'spin_rows':'all integer J with |J| <= B','row_interval':'[|J|+B, |J|+M B]',
                'no_atoms':True,'low_output_zero': 'analytic identity, not a numerical test'},
      'endpoint':{'formula':'(121/(325*pi*sqrt(49/20)))^2','bracket':[str(ep_lo),str(ep_hi)],'value_interval':pack(ep)},
      'example':{'kappa':str(kap),'a0':str(a),'K0':K0,'b0':str(b),'R0':str(R0),'R':str(R),'T':str(T),'U':str(U),
                 'B_initial':str(B),'anchor_support_upper_bound':str(Lam*B),'initial_degree':1,
                 'initial_row_count':2*(T.numerator//T.denominator)+1,'all_K_ge_K0':True,
                 'total_initial_error_upper':'exp(-3000000)','rate':pack(phi),'finite_log_bound':pack(logbound),
                 'direct_log_bound':pack(direct),'increase_over_prior_explicit':str(kap/old_kap),
                 'gap_slope':str((1+kap)/12),'signed_affine_action':pack(s0),'action_margin':pack(mm)},
      'checks':checks,'margins':margins}
    out=root/args.output
    if args.verify:
        if not out.exists():raise SystemExit('Saved certificate missing: '+str(out))
        if json.loads(out.read_text())!=result:raise SystemExit('Recomputed certificate differs from saved result')
    else:out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['status','check_count','failed','new_bounds','endpoint','example']},indent=2))
    if args.replay_prior:
        paths=[root.parent/'round-07/verify_round7.py',root.parent/'round-06/verify_round6.py',
               root.parent/'round-05/verify_round5.py',
               root.parent/'round-04/verify_round4.py']
        prior=[root.parent/f'round-0{n}' for n in (4,5,6,7)]
        replay=[]
        for path in paths:
            before={str(p.relative_to(root.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for d in prior for p in d.rglob('*') if p.is_file()}
            cp=subprocess.run([sys.executable,'-B',str(path),'--verify'],capture_output=True,text=True,timeout=120)
            after={str(p.relative_to(root.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for d in prior for p in d.rglob('*') if p.is_file()}
            replay.append({'script':str(path.relative_to(root.parent)),'returncode':cp.returncode,'inputs_unchanged':before==after,'stdout':cp.stdout,'stderr':cp.stderr})
            if cp.returncode or before!=after:raise SystemExit('Prior replay or preservation check failed: '+str(path))
        (root/'prior-replay.json').write_text(json.dumps(replay,indent=2)+'\n')
    if not all(checks.values()):raise SystemExit(1)

if __name__=='__main__':main()
