#!/usr/bin/env python3
"""Round 6: exact rational checks for Schur-controlled threshold anchors.

This verifies the numerical inequalities in analysis.md, not its analytic
premises or a computed spectrum. Python standard library only, no network.
"""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import rational_intervals as ar

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--precision',type=int,choices=(128,256),default=128)
parser.add_argument('--output',default='verification.json')
parser.add_argument('--verify',action='store_true')
parser.add_argument('--replay-prior',action='store_true')
args=parser.parse_args()
ar.BITS=args.precision
ar.LOG_TERMS=42 if args.precision==128 else 84
ar.log_point.cache_clear()
pi=16*ar.atan_alternating(Q(1,5),ar.LOG_TERMS)-4*ar.atan_alternating(Q(1,239),14 if args.precision==128 else 28)
I=ar.I; sq=ar.sq; lg=ar.lg
root=Path(__file__).resolve().parent
checks={}; margins={}
def p(v):return v if isinstance(v,I) else I.p(v)
def pack(v):
    v=p(v); d=1<<args.precision
    a=Q(v.lo.numerator*d//v.lo.denominator,d)
    b=Q(-((-v.hi.numerator*d)//v.hi.denominator),d)
    return {'lo':str(a),'hi':str(b),'lo_display':float(a),'hi_display':float(b)}
def pos(name,v,threshold=0):
    if name in checks:raise ValueError('duplicate: '+name)
    v=p(v)-threshold; checks[name]=v.lo>0; margins[name]=pack(v)
def flag(name,v):
    if name in checks:raise ValueError('duplicate: '+name)
    checks[name]=bool(v)

Bmin=10000; Lwide=20000; Dker=345895983; Lop=2000000000
Cpoly=10**26
# Inherited operator identities/bounds are named premises, not counted as proofs.
# New wide-anchor normalization, on [2B,20000B].
A=Q(101,99); rhoA=Q(3,2); Jmax=Q(83333,8)
pos('wide_ellipse_growth',364-4*pi*sq(Q(3325,4)))
pos('wide_scalar_bracket_prefactor',3000000-16*pi*pi*Jmax*Q(5,3))
pos('wide_weighted_column_prefactor',10**8-12*3000000)
pos('wide_analytic_majorant_absorption',2*Bmin-lg(2*10**8)-4*lg(Bmin))
pos('wide_analytic_majorant_monotone',2*Bmin-4)
flag('wide_analytic_exponent',364+29+2==395)
pos('wide_extrapolation_remainder_constant',5-2*A/(rhoA-A))
pos('wide_q_L2_to_sup',sq(99)-2)
pos('wide_q_derivative_constant',1-Q(16,99))
pos('wide_reconstruction_tail_constant',5000-4040-5)
mA=1030*lg(rhoA/A)-395
pos('wide_anchor_normalization_tail_rate',mA)
pos('wide_anchor_normalization_tail_at_Bmin',mA*Bmin-lg(20000)-4*lg(1031*Bmin))
pos('wide_anchor_normalization_tail_monotone',mA*Bmin,4)
constI=lg(Q(50*404**2,9))+2*lg(A)
pos('wide_anchor_I_exponent_42',42*Bmin-2060*lg(A)*Bmin-8*lg(1031*Bmin)-constI)
pos('wide_anchor_I_monotone',(42-2060*lg(A))*Bmin,8)
mSup=1100*lg(rhoA)-395-21
pos('wide_anchor_sup_relative_tail_rate',mSup)
pos('wide_anchor_sup_relative_tail_at_Bmin',mSup*Bmin-lg(40))
pos('wide_anchor_sup_L2_factor',8-sq(50))
flag('wide_anchor_sup_polynomial_constant',9*1101+1<10000)
pos('wide_anchor_sup_exponential_absorption',Bmin-lg(10000*Bmin))
pos('wide_anchor_sup_absorption_monotone',Bmin-1)
pos('anchor_TV_from_L2',16-lg(10000))

# Uniform norm and pointwise lemma, valid for both anchor intervals.
pos('low_column_norm_constant',10**6-3024*sq(Lwide))
pos('low_column_norm_absorption',Bmin-lg(10**6)-3*lg(Bmin))
pos('low_column_norm_monotone',Bmin-3)
pos('theta_sum_absorption',Bmin-lg(5))
pos('theta_half_moment_absorption',Bmin-lg(Lwide*Bmin)/2)
pos('theta_half_moment_monotone',Bmin-Q(1,2))
# D(1+log(Lwide B)) <= D Lwide B; the latter is an intentionally loose polynomial.
pos('complex_kernel_factor_absorption',Bmin-lg(Dker*Lwide*Bmin))
pos('complex_kernel_factor_monotone',Bmin-1)
pos('local_ellipse_cosine_prefactor',51-16*pi)
pos('local_ellipse_imaginary_square_root',1-Q(5,16))
pos('local_complex_growth_18B',18-4*pi*sq(Q(Lwide,Bmin)))
flag('local_complex_majorant_60B',32+1+18<60)
localtail=100*lg(2)-60
pos('local_pointwise_tail_rate',localtail)
pos('local_pointwise_tail_at_Bmin',localtail*Bmin-lg(2*(101*Bmin+1)))
pos('local_pointwise_tail_monotone',localtail*Bmin,1)
pos('schur_pointwise_polynomial_constant',Cpoly-(101*Lop*Lwide**3+102))
# Absorption at e=B after taking the actual exterior maximum.
pos('pointwise_relative_prefactor_absorption',Bmin-lg(Cpoly)-Q(7,2)*lg(Bmin)-2*lg(Bmin+2))
pos('pointwise_relative_prefactor_monotone',Bmin-Q(11,2))
pos('reference_pointwise_prefactor_absorption',Bmin-lg(Cpoly)-4*lg(Bmin))
pos('reference_prefactor_monotone',Bmin-4)
pos('reference_three_term_sum_absorption',Bmin-lg(3))
pos('gap_source_prefactor_absorption',Bmin-lg(13400)-Q(5,2)*lg(Bmin))
pos('gap_source_prefactor_monotone',Bmin-Q(5,2))
pos('raw_low_measure_absorption',Bmin-lg(1536)-Q(5,2)*lg(Bmin))
pos('raw_low_measure_monotone',Bmin-Q(5,2))
# Simple derivative conditions behind exterior maxima.
pos('induced_exterior_polynomial_decrease',Q(44,5)*Bmin,4)

R=Q(63,20); R0=Q(12,5); t=Q(79,100)
H=Q(44,5); Vlead=Q(177,20); c0=Q(81,31250)
err_rate=Q(383,50); Atail=3000002
flag('initial_geometry',R>R0>1)
d1=sq(R)-1; d2=sq(R-R0)
pos('initial_minimum_xi_length_is_scalar',d2-d1)
pos('initial_positive_prefactor',Q(2,9)*pi*pi*t*(1-t)*sq(R-R0)*d1,Q(1,25))
def action(m):return 2*pi*(t*(1-m).sqrt()+(2*m+t*t*(1-m)).sqrt())
Sa=action(I.p(1/R)); Sb=action(I.p(R0/R))
pos('initial_minimum_action_at_high_spin',Sa-Sb)
s0=Q(999,1000)*Sb
chi=((1+sq(t))/(1-sq(t))).log()
mom_margin=s0-chi-err_rate
pos('initial_signed_exponential_margin',mom_margin)
pos('initial_reserve_exponential_margin',s0-chi)
# Inherited vacuum and tail proof: replay numerical domains explicitly.
pos('vacuum_action_8_85',Q(499,500)*pi*(1+sq(Q(4999,5000)))*sq(2)-Vlead)
pos('vacuum_prefactor',2*pi*pi*pi*pi/62500-c0)
pos('positive_exponent_above_H',Vlead-H)
pos('H_below_source_exponent',4*pi-H)
pos('vacuum_remainder_margin',H-2*pi,Q(5,2))
pos('tail_positive_coefficient',2*c0,Q(1,200))
pos('tail_polynomial_rounding',Q(3,200*131072),Q(1,10**7))
pos('tail_separation_at_200',Vlead-H-H/400,Q(1,40))
flag('tail_reserve_denominator',2*10**7*32==640000000)
pos('tail_endpoint_coefficient',c0/(2*sq(2)),Q(1,2000))
pos('tail_source_rounding',13-4*pi)
pos('shell_budget',Q(1,8)-Q(9,128))
pos('total_invariant_budget',1-Q(1,2)-Q(1,8)-Q(9,128))

cases=[
 dict(name='original_anchor',q=92,L=3,c=123,ref=124,bar=Q('0.0000632'),
      kap=Q('0.000063'),u=Q(17,500),rho=Q(56,5),goal=2000000,
      rtlo=Q('0.00006316731374852609910892'),rthi=Q('0.00006316731374852609910894')),
 dict(name='wide_anchor',q=21,L=20000,c=52,ref=53,bar=Q('0.000308'),
      kap=Q('0.000306'),u=Q(813,10000),rho=Q(113,25),goal=2600000,
      rtlo=Q('0.00030643453122971408994322'),rthi=Q('0.00030643453122971408994324'))]
certs={}; endpoints={}
for case in cases:
    tag=case['name']; q=case['q']; C=case['c']; Cref=case['ref']; bar=case['bar']
    rho=case['rho']; us=case['u']; kap=case['kap']; beta=us*us
    def cp(name,v,threshold=0):pos(tag+'_'+name,v,threshold)
    def cf(name,v):flag(tag+'_'+name,v)
    cf('cost_bookkeeping',C==29+1+q+1 and Cref==C+1)
    cp('reference_margin',H*sq(R0)-4*pi-Cref*sq(bar),Q(1,20))
    cp('source_first_exponent_dominates',4*pi*sq(R)-4*pi-Cref*sq(bar))
    cp('initial_error_vacuum_rate',err_rate-2*pi*sq(1+1/(R*Bmin)))
    cp('initial_error_gap_rate',err_rate-(4*pi+Cref*sq(bar))/sq(R))
    cf('source_constants',2*(3301+12)==6626 and 2*25*(1536+12)==77400)
    cp('cutoff_protects_initial_cells',beta-bar*(R+Q(1,Bmin)))
    cp('input_W_domain',Q(1,64)-bar*(R+Q(1,Bmin)))
    qW=bar*(R+Q(1,Bmin)); qd=bar*(R-1+Q(1,Bmin))
    zmax=sq(qW)+(rho+1/rho-2)*sq(qd)/4
    cp('complex_ellipse_input_modulus',1-zmax*zmax-2*R0*bar)
    cp('rho_above_two',rho,2)
    cp('raw_remainder_coefficient',128-Q(72)/(rho-1))
    gamma_max=pi*(rho-1/rho)*sq(qd)
    cp('complex_growth_below_H',H-gamma_max,1)
    cp('complex_growth_monotonicity',(H-gamma_max)*Bmin,1)
    # New tail bound is for the new operator; it is not the old anchor's bound.
    cp('tail_four_term_relative_rounding',Bmin-lg(132))
    cp('tail_direct_prefactor',Bmin-lg(2)/2)
    ctail=C+1
    cp('new_tail_degree_budget',Q(1500000,2)-(2*ctail+15),5)
    Dw=sq(R)*(4*pi-lg(rho))+pi*(rho-1/rho)*us*sq(R-1)
    Mw=H*us-C*beta
    cp('endpoint_M_positive',Mw)
    cp('endpoint_D_positive',Dw)
    cp('endpoint_lower_sign',Mw-Dw*sq(case['rtlo']))
    cp('endpoint_upper_sign',Dw*sq(case['rthi'])-Mw)
    cp('endpoint_inside_envelope',bar-case['rthi'])
    endpoints[tag]={'formula':'(M/D)^2','M':pack(Mw),'D':pack(Dw),
                    'interval':[str(case['rtlo']),str(case['rthi'])]}
    a=Q(10**10); K0=3100000000; b=kap*a; T=R0*b; U=R*b; W=U+1; B=beta*a+4
    x=sq(a*U); delta=sq(R*kap); kval=isqrt((a*U).numerator//(a*U).denominator)
    cg=pi*(rho-1/rho); gamma=cg*sq((R-1)*kap); gam_a=cg*sq((W-b)/a)
    cf('a_K_relation',a==Q(100*K0,31))
    cf('inside_envelope',0<kap<bar)
    cf('degree_floor',kval*kval<=a*U<(kval+1)**2)
    cf('all_bands_in_large_B_domain',b>=Bmin and B>W and U+4>b)
    cf('tail_front_above_200',T>=200)
    cf('small_input_domains',b<a/100 and U<a and W<a/64)
    cp('initial_sinh_domain',2*pi*Q(999,1000)*t*sq(a*(U-T)),1)
    cp('finite_vacuum_A',1+sq(1-2/a),Q(1998,1000))
    cp('reference_vacuum_test',Q(5,2)*sq(a*T)-lg(2048*a*T))
    cp('reference_gap_test',sq(a*b)/20-lg(4*a*(T+2)**2))
    cp('initial_signed_test',mom_margin*x-lg(Q(77400)/kap)-lg(a)-3*lg(W)-3*(x+1).log())
    cp('initial_reserve_test',(s0-chi)*x-lg(Q(50)/kap)-5*(x+1).log())
    cp('initial_endpoint_q1_over_H',lg(c0*U*(U-T))+(Vlead-H)*x)
    cp('initial_endpoint_mass',lg(c0/2)+lg(U*(U-T))/2+Vlead*x)
    cp('tail_positive_test',sq(a*T)/40-lg(60000000)-6*lg(Atail*(a+T)))
    cp('tail_reserve_test',Vlead*sq(a*T)-lg(640000000)-lg(T+1)-11*lg(Atail*(a+T)))
    cp('tail_positive_all_L',a-240)
    cp('tail_reserve_all_L',Vlead*sq(a*T)/2-12)
    cp('tail_endpoint_q1_ge_2H',lg(c0*T/2)+(Vlead-H)*sq(a*T)-lg(2))
    cp('tail_half_interval_mass',lg(T)/2+Vlead*sq(a*T)-lg(4000))
    cp('finite_gamma_below_H',H-gam_a,1)
    cp('finite_exterior_polynomial_decrease',H*sq(a*B),4)
    for name,coeff,growth in [
      ('reference_vacuum',Q(5,2)*sq(a*T),2),('reference_gap',sq(a*b)/20,3),
      ('initial_signed',mom_margin*x,7),('initial_reserve',(s0-chi)*x,5),
      ('tail_positive',sq(a*T)/40,6),('tail_reserve',Vlead*sq(a*T),12)]:
        cp('all_larger_a_'+name,coeff,growth)
    logP=lg(6626*a*W**3)+lg(a*B)/2
    rem=2*pi/delta+lg(rho)+cg*us/(2*sq((R-1)*kap))
    terms={}
    for nm,cc,ell,hh in [('raw',0,lg(128),I.p(H)),('inverse',32,I.p(0),I.p(H)),
                          ('induced_anchor',C,I.p(0),I.p(H)),('direct_anchor',C,lg(2)/2,H*sq(2))]:
        phi=delta*(4*pi-lg(rho))+cc*beta+(gamma-hh)*us
        unif=a*phi+4*cc+rem+logP+ell
        direct=logP+4*pi*sq(a*W)-kval*lg(rho)+cc*B+(gam_a-hh)*sq(a*B)+ell
        cp(nm+'_strict_rate',-phi)
        cp(nm+'_all_larger_a',-a*phi,5)
        cp(nm+'_uniform_finite_budget',-unif,case['goal']+2)
        cp(nm+'_direct_finite_budget',-direct,case['goal']+2)
        terms[nm]={'rate':pack(phi),'uniform_log_bound':pack(unif),'direct_log_bound':pack(direct)}
    certs[tag]={'kappa':str(kap),'a0':str(a),'K0':K0,'b0':str(b),'T':str(T),'U':str(U),
      'B_initial':str(B),'anchor_support_upper_for_initial_repair':str(case['L']*B),
      'u':str(us),'rho':str(rho),'k_initial':kval,'C_induced':C,'C_reference':Cref,
      'normalization_half_exponent':q,'new_anchor':tag=='wide_anchor','all_K_ge_K0':True,
      'initial_error_bound':f'exp(-{case["goal"]})','terms':terms}
failed=[k for k,v in checks.items() if not v]
result={'status':'conditional_inequalities_passed' if not failed else 'failed','formal_proof':False,
        'spectrum_computed':False,'precision_bits':args.precision,'check_count':len(checks),'failed':failed,
        'premises':['canonical kernel and all-spin arithmetic bound','full positive compression/Gram identity',
                    'round-4 full-space inverse on B>=10000','round-4 original-anchor normalization (original case only)',
                    'signed equal-weight quadrature and complete modular repair/limit mechanism'],
        'new_arguments':['wide-anchor propagation','Schur-complement energy bound',
                         'analytic L2-to-pointwise conversion','complete new-anchor tail estimates'],
        'parameters':{'R':str(R),'R0':str(R0),'t':str(t),'H':str(H),'Bmin':Bmin,'wide_L':Lwide,
          'pointwise_polynomial_constant':Cpoly,'s0':pack(s0),'chi':pack(chi),'moment_margin':pack(mom_margin)},
        'endpoints':endpoints,'examples':certs,'checks':checks,'margins':margins}
if failed:
    print(json.dumps({'failed':failed},indent=2));sys.exit(1)
if args.replay_prior:
    proc=subprocess.run([sys.executable,'verify_round5.py','--verify','--replay-prior'],
        cwd=root/'inputs'/'round5',text=True,capture_output=True)
    if proc.returncode:raise RuntimeError(proc.stdout+'\n'+proc.stderr)
    (root/'prior-replay.txt').write_text(proc.stdout+'\n'+proc.stderr)
output=root/args.output
if args.verify:
    if json.loads(output.read_text())!=result:raise RuntimeError('Saved certificate differs.')
else:output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':result['status'],'checks':len(checks),'failed':failed,
                  'examples':{k:{n:v[n] for n in ('kappa','K0','U','B_initial','k_initial','initial_error_bound')} for k,v in certs.items()},
                  'endpoints':endpoints},indent=2))
