#!/usr/bin/env python3
"""Exact inequalities for the fourth kappa-estimate round (standard library).

Not a formal proof of the canonical kernel/Gram/quadrature premises. No
spectrum, matrix, moment, or node is computed. No repository is written.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import argparse, json
from rational_intervals import I, sq, lg, pi

checks, intervals = {}, {}
def pos(name, val, threshold=0):
    val=(val if isinstance(val,I) else I.p(val))-threshold
    checks[name]=val.lo>0
    den=1<<128
    low=Q((val.lo.numerator*den)//val.lo.denominator,den)
    high=Q(-((-val.hi.numerator*den)//val.hi.denominator),den)
    intervals[name]={'lower':str(low),'upper':str(high),
                     'lower_decimal':float(low),'upper_decimal':float(high)}
def flag(name,val): checks[name]=bool(val)

def power(x,n):
    out=I.p(1)
    for _ in range(n): out=out*x
    return out

Bstar=10000; D=345895983; CZ=172947960; Lop=2000000000
# 1. Physical-edge coordinates and polynomial approximation in energy.
rhoH=Q(3,2); AH=Q(101,99)
cH=Q(10001,2); aH=Q(9999,4)*(rhoH+1/rhoH)
vH2=aH-cH
flag('H_sqrt_height_endpoint_regime',aH>=cH+100)
flag('H_sqrt_height_exact',vH2==Q(3325,8))
pos('H_imaginary_exponential_257',257**2-16*pi*pi*vH2)
pos('H_energy_modulus_plus2_lt11000',11000-cH-aH-2)
pos('H_higher_prefactor_4000',4000-8*sq(2)*pi*sq(11000))
pos('H_integrated_kernel_prefactor',2000000000-4000*sq(3)-4*CZ*sq(3))
pos('H_analytic_majorant_exp258',Bstar-lg(2000000000)-3*lg(Bstar))
pos('H_analytic_majorant_monotone',1-Q(3,Bstar))
pos('H_observation_coefficient',Q(5*10**11)**2-100*Lop*10001**3)
pos('H_approximation_ratio_lt_point7',Q(7,10)-AH/rhoH)
pos('H_low_value_remainder_coefficient',5-2*AH/(rhoH-AH))
# With s<=0.7, the derivative series tail is <=200(N+1)^2 s^N.
s=Q(7,10)
pos('H_derivative_tail_coefficient',200-2*(1/(1-s)+2*s/(1-s)**2+s*(1+s)/(1-s)**3))
# Elementary derivative bound from Chebyshev coefficients, NOT sharp Markov.
pos('H_polynomial_derivative_observation',1-Q(16,99))
pos('H_polynomial_signal_prefactor',10**45-Q(25*10**14)*681**10*AH-50000)
pos('H_polynomial_tail_prefactor',10**35-402000*681**10)
gH=680*lg(rhoH/AH)-258
pos('H_tail_rate',gH)
pos('H_tail_Bstar',gH*Bstar-lg(4*10**35)-11*lg(Bstar))
pos('H_tail_all_B_monotone',gH-Q(11,Bstar))
hsignal=14-680*lg(AH)
pos('H_inverse_exp28',hsignal*Bstar-lg(Q(4*10**45,3))-12*lg(Bstar))
pos('H_inverse_all_B_monotone',hsignal-Q(12,Bstar))
pos('M_inverse_exp29',Bstar-lg(64*D*D)-Q(15,2)*lg(Bstar))
pos('M_inverse_all_B_monotone',1-Q(15,2*Bstar))

# 2. Same anchor on [2B,3B]; energy approximation with the exact sqrt term.
rhoA=Q(144); AA=5+2*sq(6)
cA=Q(5,2); aA=(rhoA+1/rhoA)/4; vA2=aA-cA
pos('anchor_height_endpoint_regime',aA-cA-sq(6))
pos('anchor_imaginary_exponent_73',73**2-16*pi*pi*vA2)
pos('anchor_complex_modulus_lt39',39-cA-aA)
pos('anchor_Q_column_prefactor',6400-16*pi*pi*39)
pos('anchor_weighted_column_prefactor',100000-12*6400)
pos('anchor_analytic_part_exp104',2*Bstar-lg(200000)-4*lg(Bstar))
pos('anchor_analytic_part_monotone',2-Q(4,Bstar))
pos('anchor_z_interval_length',sq(3)-sq(2),Q(3,10))
pos('anchor_polynomial_reconstruction_coefficient',500-4*(2*54+1))
pos('anchor_target_approximation_coefficient',1-2*AA/(rhoA-AA))
gA=40*(rhoA/AA).log()-104
pos('anchor_normalization_tail',gA*Bstar-lg(4*501*41**4)-4*lg(Bstar))
pos('anchor_normalization_tail_monotone',gA-Q(4,Bstar))
# delta >= 3/[2000(N+1)^4 A^N], and I_B >= delta^2.
gnorm=92-40*AA.log()
pos('anchor_normalization_exp184',gnorm*Bstar-lg(Q(2000,3))-4*lg(41*Bstar)-AA.log())
pos('anchor_normalization_all_B',gnorm-Q(4,Bstar))
gsup=42*lg(rhoA)-104-92
pos('anchor_direct_sup_relative_tail',gsup*Bstar-lg(200*Bstar))
pos('anchor_direct_sup_relative_tail_monotone',gsup-Q(1,Bstar))
pos('anchor_sup_absorption_exp1',Bstar-lg(200*Bstar))
pos('anchor_sup_absorption_monotone',1-Q(1,Bstar))
# Every following absorption is checked at Bstar and is monotone thereafter.
for name, C, p in [('scalar_column',1500,3),('half_moment',3,Q(1,2)),
                   ('compact_kernel',3*D,1),('moment_measure',1536,Q(5,2)),
                   ('gap_source',13400,Q(5,2))]:
    # half_moment uses sqrt(3B), not 3*sqrt(B); this looser version is safe.
    pos(name+'_polynomial_absorption',Bstar-lg(C)-p*lg(Bstar))
    pos(name+'_absorption_monotone',1-p/Bstar)
pos('sum_two_absorption',Bstar-lg(2))
CH,CM,CI=28,29,184
Cpsi=CI//2; Cv=CM+1+Cpsi; Ctheta=Cv+1; Chalf=Ctheta+1
Canchind=Chalf+1; Canchdir=Cpsi+1; Cu=CM+1
Cinv=Cu+2; Cind=Cu+Canchind; Cdirect=Cu+Canchdir
Csigma=CM+Ctheta+1; Cref=Csigma+1+1+1+1
flag('derived_constants', (Cpsi,Ctheta,Chalf,Canchind,Canchdir,Cinv,Cind,Cdirect,Cref)
     ==(92,123,124,125,93,32,155,123,157))

# 3. Auxiliary scales. R<16R0 is justified by a new initial-moment proof.
kappa=Q('2.28e-6'); envelope=Q('2.3e-6'); K=3100000000
a=Q(100*K,31); b=kappa*a; R=Q(7,2); R0=Q(17,5); t=Q(2,3)
T=R0*b; U=R*b; W=U+1; B=2*U+4
x=sq(a*U); delta=sq(R*kappa); k=isqrt((a*U).numerator//(a*U).denominator)
gamma=1/sq(2); eta=gamma/pi
lam=(eta/sq((R-1)*kappa)).log(); rho=eta*sq(a/(W-b))
flag('parameter_a_identity',a==10000000000)
flag('parameter_b_identity',b==22800)
flag('parameter_floor_degree',k*k<=a*U<(k+1)**2)
flag('kappa_in_prospective_envelope',0<kappa<envelope)
flag('all_repair_bands_in_new_domain',b>=Bstar)
flag('old_rows_have_nonempty_cells',R>R0>3)
flag('initial_ends_protected',B>U+1)
flag('T_ge10',T>=10)
flag('b_lt_a_over100',b<a/100)
flag('W_le_a_over64',W<=a/64)
flag('U_le_a',U<=a)
flag('initial_rho_lower_ge2',rho.lo>=2)
pos('initial_complex_kernel_domain',1-Q(43,576))
pos('initial_ellipse_gamma_domain',1-gamma)
pos('reference_margin_uniform',7*sq(R0)-4*pi-Cref*sq(envelope),Q(1,10))
pos('source_mass_max_not_product',4*pi*sq(R)-4*pi-Cref*sq(envelope))
pos('finite_reference_vacuum',Q(5,7)*sq(a*T)-lg(2048*a*T))
pos('finite_reference_repair',sq(a*b)/10-lg(4*a)-lg(T)/2)

# 4. Direct positive-background argument on the upper 1-t=1/3 of each xi cell.
# For m<=b/U, action decreases; for m>=b/U, it is concave, hence endpoint min.
def action(m):
    return 2*pi*(t*(1-m).sqrt()+(2*m+t*t*(1-m)).sqrt())
Sa=action(I.p(1/R)); Sb=action(I.p(R0/R))
pos('initial_action_min_at_j_equals_b',Sb-Sa)
s0=Q(999,1000)*Sa
chi=(5+2*sq(6)).log()
pos('initial_length_lower_bound',sq(R)-1-sq(R-R0))
pos('positive_density_prefactor',Q(2,9)*pi*pi*t*(1-t)*(R-R0),Q(1,25))
pos('finite_vacuum_A_lower', (1-2/I.p(a)).sqrt()+1,Q(1998,1000))
pos('finite_sinh_argument_lower',2*pi*Q(999,1000)*sq(a)*t*sq(U-T),1)
# Bound total signed error on all initial cells by 1539 a W^2 exp(7x).
pos('initial_error_vacuum_exp7_uniform',7-2*pi*sq(1+1/(R*Bstar)))
pos('initial_error_repair_exp7_uniform',7-(4*pi+Cref*sq(envelope))/sq(R))
moment_negative=s0-chi-7
pos('initial_moment_exponential_margin',moment_negative)
pos('finite_initial_negative_reserve',moment_negative*x-lg(Q(76950)/kappa)-lg(a)-2*lg(W)-3*(x+1).log())
pos('finite_initial_integer_reserve',(s0-chi)*x-lg(Q(50)/kappa)-5*(x+1).log())
# Endpoint interval [U,U+1] has q1>=2H and ordinary mass derivative >1.
pos('endpoint_q1_over_H',lg(Q(162,625)*(U*U-T*T))+x-lg(2))
pos('endpoint_mass_derivative',lg(Q(81,625)*(U-T))+8*x)

# 5. Exact moment/error scales; fixed-tail proof unchanged.
Atail=3000002
pos('tail_positivity',sq(a*T)/2-lg(600000)-6*lg(Atail*(a+T)))
pos('tail_integer_reserve',8*sq(a*T)-lg(6400000)-lg(T+1)-11*lg(Atail*(a+T)))
pos('tail_uniform_derivative_positivity',a-12)
pos('tail_uniform_derivative_reserve',4*sq(a*T)-12)
pos('tail_error_degree_margin',Q(1500000,2)-746015,5)
pos('tail_shell_budget',Q(1,8)-Q(9,128))
pos('floor_and_W_correction_at_most_7_over_delta',7-2*pi-R/(2*(R-1)))
Aind=4*pi-7*sq(2)+1; Adirect=4*pi-13
pref=lg(6608)+lg(a)+2*lg(W)+(lg(a)+lg(B))/2
source=4*pi*sq(a*W)-k*rho.log()
error_bounds={}
for name,c,Ai,extra in [('raw',0,Aind,lg(128)),('inverse',Cinv,Aind,I.p(0)),
                       ('induced_anchor',Cind,Aind,I.p(0)),('direct_anchor',Cdirect,Adirect,lg(2)/2)]:
    margin=lam-Ai-2*c*delta
    decay=-(7-gamma)*sq(a*B) if name!='direct_anchor' else gamma*sq(a*B)-7*sq(2*a*B)
    logdirect=pref+source+c*B+decay+extra
    loguniform=-x*margin+4*c+7/delta+lam+pref+extra
    pos(name+'_asymptotic_margin',margin)
    pos(name+'_finite_direct_budget',-lg(32)-logdirect)
    pos(name+'_finite_uniform_budget',-lg(32)-loguniform)
    pos(name+'_scaling_coefficient',x*margin,4)
    pos(name+'_total_small_error',-loguniform,99002)
    error_bounds[name]={'direct_log_upper':float(logdirect.hi),'uniform_log_upper':float(loguniform.hi)}
pos('total_four_terms_factor',2-lg(4))
for name,v,p in [('reference_vacuum',Q(5,7)*sq(a*T),2),('reference_repair',sq(a*b)/10,Q(3,2)),
                 ('initial_negative',moment_negative*x,6),('initial_integer',(s0-chi)*x,5),
                 ('tail_positive',sq(a*T)/2,6),('tail_integer',8*sq(a*T),12)]:
    pos(name+'_all_larger_a',v,p)
# Strict asymptotic root, fixed current estimates and R,R0,t (no global claim).
def margin(v):
    return (eta/sq((R-1)*v)).log()-Aind-2*Cind*sq(R*v)
lo=Q('2.288831381449898e-6'); hi=Q('2.288831381449900e-6')
pos('endpoint_lower',margin(lo))
pos('endpoint_upper',-margin(hi))
flag('endpoint_below_envelope',hi<envelope)
pos('direct_condition_easier_constant',Aind-Adirect)
flag('direct_condition_easier_linear',Cdirect<Cind)

report={'status':'passed' if all(checks.values()) else 'failed',
        'scope':'Exact numerical inequalities for new analytic estimates, conditional on canonical kernel, arithmetic, positive-compression, signed quadrature and recursion. No spectrum or formal proof verification.',
        'check_count':len(checks),'checks':checks,'intervals':intervals,
        'constants':dict(B_min=Bstar,CH=CH,CM=CM,CI=CI,psi=Cpsi,theta=Ctheta,
                         theta_halfmoment=Chalf,anchor_induced=Canchind,anchor_direct=Canchdir,
                         inverse_term=Cinv,induced_term=Cind,direct_term=Cdirect,reference=Cref),
        'parameters':{s:str(v) for s,v in dict(kappa=kappa,envelope=envelope,K0=K,a0=a,b0=b,R0=R0,R=R,
                      t=t,T=T,U=U,W=W,B0=B,k_initial=k,K_star=1500000,c_budget=Q(1,64)).items()},
        'initial_action_rate_lower':float(s0.lo),'initial_moment_rate_margin_lower':float(moment_negative.lo),
        'error_bounds':error_bounds,'endpoint_bracket':{'lower':str(lo),'upper':str(hi)},
        'canonical_kernel_formally_verified':False,'spectrum_computed':False,'repository_modified':False}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--verify',action='store_true');args=parser.parse_args()
    out=Path(__file__).with_name('verification.json')
    if args.verify:
        if json.loads(out.read_text())!=report: raise SystemExit('Saved certificate mismatch')
    else: out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({s:report[s] for s in ['status','check_count','constants','parameters','error_bounds','endpoint_bracket']},indent=2))
    failed=[s for s,v in checks.items() if not v]
    if failed:
        print('FAILED: '+', '.join(failed)); raise SystemExit(1)
if __name__=='__main__': main()
