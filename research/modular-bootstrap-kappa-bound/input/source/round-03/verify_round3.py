#!/usr/bin/env python3
"""Numerical certification of the estimates in analysis.md (standard library).

This verifies exact rational inequalities used in new analytic proofs. It is
NOT a formal verification of the kernel or Gram theorem, and computes no
spectrum. No network or repository writes. Run with --verify to compare with
the saved result; without it regenerate verification.json.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import argparse, json
from rational_intervals import I, sq, lg, pi

checks = {}
intervals = {}
def pos(name, value, threshold=0):
    value = value if isinstance(value, I) else I.p(value)
    value = value-threshold
    checks[name] = value.lo > 0
    den = 1 << 128
    lout=Q((value.lo.numerator*den)//value.lo.denominator,den)
    hout=Q(-((-value.hi.numerator*den)//value.hi.denominator),den)
    intervals[name] = dict(lower=str(lout), upper=str(hout),
                           lower_decimal=float(lout), upper_decimal=float(hout))
def flag(name, value): checks[name] = bool(value)

D=345895983; CZ=172947960; Lop=2000000000
# A. Hilbert inverse: a Bernstein ellipse over [1,3] with rho=12.
zmax=Q(193,24)
pos('H_kernel_exponential', 102**2-16*pi*pi*(zmax*zmax+1))
pos('H_kernel_coefficient', 700000000-32*pi*pi*(zmax*zmax+1)-4*CZ)
pos('H_scalar_quotient_boundary_distance', Q(145,24)-2, 4)
pos('H_row_prefactor', 2000000000-700000000*sq(3)-12)
pos('H_row_absorption_116', 116-102-lg(2000000000)/2-Q(3,2))
pos('H_Legendre_growth', 4-2-sq(3))
pos('H_observation_norm', Q(1500000)**2-Q(2187,2)*Lop)
pos('H_first_coefficient', 2000000000-6*113*1000000*sq(3)-50000)
gH=112*lg(3)-116
pos('H_tail_monotone', gH, 1)
pos('H_tail_at_B2', -lg(4)-lg(800)+2*gH)
pos('H_inverse_340', 170-112*lg(4)-lg(Q(8000000000,3))/2-Q(7,4))
pos('M_inverse_370', 370-340-lg(16*D*D)/2-Q(7,2)-1)

# B. Original anchor, still supported on [2B,3B].
center=(sq(2)+sq(3))/2; halfwidth=(sq(3)-sq(2))/2
pos('anchor_ellipse_radius_lt18', 18-center-halfwidth*Q(40001,400))
z0=center/halfwidth
pos('anchor_target_growth_lt20', 20-z0-(z0*z0-1).sqrt())
pos('anchor_interval_length_gt_point3', 2*halfwidth-Q(3,10))
pos('anchor_kernel_exponent_227', 227**2-16*pi*pi*325)
pos('anchor_column_prefactor', 2000000-12*32*pi*pi*325-432)
pos('anchor_column_absorption_237', 237-227-lg(2000000)/2-2)
pos('anchor_F_absorption_610', 610-370-237-lg(2)/2)
gA=270*lg(10)-610
pos('anchor_tail_monotone', gA, Q(1,2))
pos('anchor_tail_at_B2', -lg(4)-lg(1086)+2*gA)
pos('anchor_normalization_1640', 1640-540*lg(20)
    -(2*lg(20)+2*lg(271)+lg(Q(64,9)))/2-1)
# Recover a sup/L2 bound on the same physical interval by approximation.
gS=300*lg(200)-610-820
pos('anchor_sup_tail_monotone', gS, Q(1,2))
pos('anchor_sup_tail_at_B2', 2*gS-lg(1206))
pos('anchor_sup_polynomial_absorption', 5-lg(603)/2-Q(1,2))
pos('anchor_scalar_map_polynomial_absorption', 6-lg(1500)/2-Q(3,2))
pos('anchor_halfmoment_absorption', 2-lg(6)/2)
pos('compact_kernel_polynomial_absorption', 11-lg(3*D)/2-Q(1,2))
pos('raw_moment_to_measure_absorption', 6-lg(1536)/2-Q(5,4))
pos('gap_source_prefactor_absorption', 9-lg(13400)/2-Q(5,4))

CH,CM,CI=340,370,1640
Cpsi=CI//2; Cv=CM+6+Cpsi; Ctheta=Cv+1; Chalf=Ctheta+1
Canchor_ind=Chalf+11; Canchor_direct=Cpsi+5
Cu=CM+6; Cinv=Cu+12; Cind=Cu+Canchor_ind; Cdirect=Cu+Canchor_direct
Csigma=CM+Ctheta+1
Cref=Csigma+1+11+1+9
flag('derived_constants', (Cpsi,Ctheta,Chalf,Canchor_ind,Canchor_direct,Cinv,Cind,Cdirect,Cref)
     ==(820,1197,1198,1209,825,388,1585,1201,1590))

# C. Exactly bounded initial ellipse height (not a new cell/degree rule).
gamma=1/sq(2)
eta_effective=gamma/pi
pos('ellipse_kernel_modulus', 1-Q(43,576))
pos('ellipse_rho_ge2_at_V_le_a_over64', 8*eta_effective, Q(3,2))
pos('ellipse_gamma_lt1', 1-gamma)
pos('ellipse_two_gamma_lt7', 7-2*gamma)

# D. Entire parameter chain for a finite starting point.
kappa=Q(17,2*10**9); K=3100000000; a=Q(100*K,31); b=kappa*a
R0=Q(33,10); R=16*R0; CN=Q(13); envelope=Q(43,5*10**9)
reference_reserve=Q(1,500)
T=R0*b; U=R*b; W=U+1; B=2*U+4
x=sq(a*U); k=isqrt((a*U).numerator//(a*U).denominator)
delta=sq(R*kappa); lam=(eta_effective/delta).log()
rho=eta_effective*sq(a/W)
Aind=4*pi-(7-gamma)*sq(2); Adirect=4*pi-14+gamma*sq(2)
flag('a_identity', a==10000000000)
flag('b_identity', b==85)
flag('floor_degree_identity', k*k<=a*U<(k+1)**2)
flag('envelope_inclusion', 0<kappa<=envelope)
flag('a_ge100', a>=100); flag('b_ge2', b>=2); flag('T_ge10', T>=10)
flag('R0_gt3',R0>3); flag('R_ge16R0',R>=16*R0)
flag('b_lt_a_over100', b<a/100); flag('W_le_a_over64',W<=a/64)
flag('U_le_a',U<=a); flag('rho_ge2',rho.lo>=2)
pos('reference_margin_uniform',7*sq(R0)-4*pi-Cref*sq(envelope),reference_reserve)
pos('negative_mass_vacuum_exponent',CN-2*pi*sq(R0+Q(1,2)))
pos('negative_mass_repair_exponent',CN-4*pi-Cref*sq(envelope))
pos('moment_exponent',4-lg(6)-CN/sq(R))
pos('finite_reference_vacuum',Q(5,7)*sq(a*T)-lg(2048*a*T))
pos('finite_reference_repair',reference_reserve*sq(a*b)-lg(4*a)-lg(T)/2)
pos('finite_initial_selector',(4-lg(6))*x-lg(12288)-5*(x+1).log())
pos('finite_initial_negative_reserve',(4-lg(6))*x-CN*sq(a*b)
    -lg(12288*3304)-lg(a)-2*lg(T+1)-3*(x+1).log())
Atail=3000002
pos('finite_tail_positivity',sq(a*T)/2-lg(600000)-6*lg(Atail*(a+T)))
pos('finite_tail_selector',8*sq(a*T)-lg(6400000)-lg(T+1)-11*lg(Atail*(a+T)))
# Tail estimates keep the original K*=1,500,000 and every original tail rule.
# The inherited 373000 bound is still true; a sharper bound is not needed.
pos('tail_uniform_derivative_positivity',a-12)
pos('tail_uniform_derivative_reserve',4*sq(a*T)-12)
pos('tail_error_degree_margin',Q(1500000,2)-746015,5)
pos('tail_shell_budget',Q(1,8)-Q(9,128))

pref=lg(6608)+lg(a)+2*lg(W)+(lg(a)+lg(B))/2
source=4*pi*sq(a*W)+Cref*b-k*rho.log()
error_bounds={}
for name, coeff, A, extra in [
    ('raw',0,Aind,lg(128)),('inverse',Cinv,Aind,I.p(0)),
    ('induced_anchor',Cind,Aind,I.p(0)),
    ('direct_anchor',Cdirect,Adirect,lg(2)/2)]:
    C=2*coeff+Cref/R
    margin=lam-A-C*delta
    decay=-(7-gamma)*sq(a*B) if name!='direct_anchor' else gamma*sq(a*B)-7*sq(2*a*B)
    logdirect=pref+source+coeff*B+decay+extra
    loguniform=-x*margin+4*coeff+7/delta+lam+pref+extra
    pos(name+'_asymptotic',margin)
    pos(name+'_finite_direct_budget',-lg(32)-logdirect)
    pos(name+'_finite_uniform_budget',-lg(32)-loguniform)
    pos(name+'_scaling_coefficient',x*margin,4)
    error_bounds[name]=dict(direct_log_upper=float(logdirect.hi),
                           uniform_log_upper=float(loguniform.hi))
for name, value, loss in [
    ('reference_vacuum',Q(5,7)*sq(a*T),2),
    ('reference_repair',reference_reserve*sq(a*b),Q(3,2)),
    ('initial_selector',(4-lg(6))*x,5),
    ('initial_negative',(4-lg(6))*x-CN*sq(a*b),6),
    ('tail_positivity',sq(a*T)/2,6),('tail_selector',8*sq(a*T),12)]:
    pos(name+'_all_larger_a',value,loss)

# E. Enclose the monotone asymptotic endpoint without calling Lambert W.
C=2*Cind+Cref/R

def endpoint_margin(v):
    d=sq(R*v)
    return (eta_effective/d).log()-Aind-C*d
lo=Q('8.53426226263736e-9'); hi=Q('8.53426226263737e-9')
pos('endpoint_lower_bracket',endpoint_margin(lo))
pos('endpoint_upper_bracket',-endpoint_margin(hi))
flag('endpoint_below_preselected_envelope',hi<envelope)
pos('direct_always_easier',Aind-Adirect)
flag('direct_linear_cost_easier',Cdirect<Cind)
pos('near_endpoint_rational_feasible',endpoint_margin(Q('8.53e-9')))
# Optimize the same inequalities over R0 and R as well. Strict endpoint
# conditions are not asserted at the endpoint itself.
def joint_margin(v):
    z=sq(v)
    u=4*(4*pi+Cref*z)/7  # sqrt(R) at the limiting reference condition
    d=u*z
    return (eta_effective/d).log()-Aind-2*Cind*d-Cref*z/u
jlo=Q('8.53802998443284e-9'); jhi=Q('8.53802998443285e-9')
pos('joint_endpoint_lower',joint_margin(jlo))
pos('joint_endpoint_upper',-joint_margin(jhi))
u_at_hi=4*(4*pi+Cref*sq(jhi))/7
pos('joint_R0_below_3point3',R0-u_at_hi*u_at_hi/16)
pos('joint_R0_above3_even_at_zero', (4*pi/7)*(4*pi/7)-3)
pos('joint_moment_reserve_all_R_ge48',4-lg(6)-CN/sq(48))
pos('joint_monotonic_R_condition',2*Cind*48-Cref)
flag('joint_endpoint_below_envelope',jhi<envelope)
# Crude total error conclusion follows from uniform bounds for four terms.
maxlog=max(v['uniform_log_upper'] for v in error_bounds.values())
# Report conversion is not used as proof: certify each term below e^-25002.
for name, coeff, A, extra in [
    ('raw',0,Aind,lg(128)),('inverse',Cinv,Aind,I.p(0)),
    ('induced_anchor',Cind,Aind,I.p(0)),('direct_anchor',Cdirect,Adirect,lg(2)/2)]:
    margin=lam-A-(2*coeff+Cref/R)*delta
    pos(name+'_very_small_error',x*margin-4*coeff-7/delta-lam-pref-extra,25002)
pos('total_error_four_terms',2-lg(4))

report=dict(status='passed' if all(checks.values()) else 'failed',
    scope='Exact numerical inequalities supporting new analytic estimates, conditional on the canonical kernel, all-spin arithmetic bound and positive-compression theorem. No formal theorem verification; no spectrum computation.',
    check_count=len(checks),checks=checks, intervals=intervals,
    constants=dict(CH=CH,CM=CM,normalization=CI,psi=Cpsi,theta=Ctheta,
       theta_halfmoment=Chalf,anchor_induced=Canchor_ind,anchor_direct=Canchor_direct,
       inverse_term=Cinv,induced_term=Cind,direct_term=Cdirect,reference=Cref),
    parameters={key:str(v) for key,v in dict(kappa=kappa,K=K,a=a,b=b,R0=R0,R=R,
       CN=CN,T=T,U=U,W=W,B0=B,k_initial=k,tau0=Q(1,64),K_star=1500000,
       c_budget=Q(1,64),envelope=envelope,reference_reserve=reference_reserve).items()},
    ellipse=dict(gamma='1/sqrt(2)',effective_eta='1/(pi*sqrt(2))'),
    endpoint_bracket=dict(lower=str(lo),upper=str(hi),coefficient_C=str(C)),
    joint_endpoint_bracket=dict(lower=str(jlo),upper=str(jhi)),
    error_bounds=error_bounds, underlying_analytic_theorems_formally_verified=False,
    spectrum_computed=False, repository_modified=False)

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--verify',action='store_true')
    args=parser.parse_args(); out=Path(__file__).with_name('verification.json')
    if args.verify:
        if json.loads(out.read_text())!=report: raise SystemExit('Saved certificate mismatch')
    else: out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(status=report['status'],check_count=len(checks),
        failed=[n for n,v in checks.items() if not v],parameters=report['parameters'],
        error_bounds=error_bounds, endpoint_bracket=report['endpoint_bracket'],
        joint_endpoint_bracket=report['joint_endpoint_bracket']),indent=2))
    if not all(checks.values()): raise SystemExit(1)
if __name__=='__main__': main()
