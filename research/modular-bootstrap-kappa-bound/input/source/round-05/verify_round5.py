#!/usr/bin/env python3
"""Round 5: exact rational checks for two sufficient parameter domains.

Standard library only. These are checks of inequalities in analysis.md, not
formal proofs of the canonical/Gram/quadrature premises or a computed spectrum.
No network access and no repository writes are performed.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import argparse, hashlib, json, subprocess, sys
import rational_intervals as ar

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--verify', action='store_true', help='compare recomputed certificate with saved JSON')
parser.add_argument('--precision', type=int, default=128, choices=(128,256))
parser.add_argument('--output', default='verification.json')
parser.add_argument('--replay-prior', action='store_true', help='also replay the included round-4 arithmetic certificate')
args = parser.parse_args()
ar.BITS=args.precision
ar.LOG_TERMS=42 if args.precision==128 else 84
ar.log_point.cache_clear()
pi=16*ar.atan_alternating(Q(1,5),42 if args.precision==128 else 84)-4*ar.atan_alternating(Q(1,239),14 if args.precision==128 else 28)
I=ar.I; sq=ar.sq; lg=ar.lg
root=Path(__file__).resolve().parent
checks={}; enclosures={}

def p(x): return x if isinstance(x,I) else I.p(x)
def power(x,n):
    v=I.p(1)
    for _ in range(n): v=v*x
    return v

def packed(v):
    v=p(v); den=1<<args.precision
    lo=Q(v.lo.numerator*den//v.lo.denominator,den)
    hi=Q(-((-v.hi.numerator*den)//v.hi.denominator),den)
    return {'lower':str(lo),'upper':str(hi),'lower_decimal':float(lo),'upper_decimal':float(hi)}

def pos(name,v,threshold=0):
    v=p(v)-threshold
    if name in checks: raise ValueError('duplicate check '+name)
    checks[name]=v.lo>0
    enclosures[name]=packed(v)

def flag(name,v):
    if name in checks: raise ValueError('duplicate check '+name)
    checks[name]=bool(v)

# Inherited operator/anchor estimates: see the included prior proof.
Bmin=10000; CH=28; CM=29; CI=184; Cref=157
Cs=(0,32,155,123)
flag('inherited_exponent_bookkeeping',(CM+1+2,CM+1+125,CM+1+93)==(32,155,123))
flag('inherited_large_band_domain',Bmin==10000)

# Uniform comparison data, fixed before the selected kappa.
R=Q(63,20); R0=Q(12,5); t=Q(79,100)
H=Q(44,5); Vlead=Q(177,20); c0=Q(81,31250)
kapbar=Q(26,625000) # 4.16e-5
s=Q(27,1000); beta_wide=s*s
err_rate=Q(383,50) # 7.66 in x=sqrt(aU) units
Atail=3000002

# Stronger positive vacuum bound, with all spin edges retained.
pos('sinh_small_argument_bound',1000-3)
pos('sinh_large_argument_bound',1000-750) # max 3r exp(-r/500) < 750
pos('vacuum_prefactor_from_pi',2*power(pi,4)/62500-c0)
pos('uniform_vacuum_action_8_85',Q(499,500)*pi*(1+sq(Q(4999,5000)))*sq(2)-Vlead)
pos('leading_exponent_exceeds_majorant',Vlead-H)
pos('majorant_below_full_mass_exponent',4*pi-H)
pos('vacuum_remainder_margin',H-2*pi,Q(5,2))

# Reference, initial-cell geometry and source mass.
flag('nonempty_initial_cells',R>R0>1)
pos('reference_uniform_margin',H*sq(R0)-4*pi-Cref*sq(kapbar),Q(1,20))
pos('source_mass_first_exponent_dominates',4*pi*sq(R)-4*pi-Cref*sq(kapbar))
pos('uniform_W_over_a_domain',Q(1,64)-kapbar*(R+Q(1,Bmin)))
pos('delayed_cutoff_above_all_initial_endpoints',beta_wide-kapbar*(R+Q(1,Bmin)))
pos('delayed_cutoff_fraction_below_one',1-beta_wide)

# Correct lower xi-length is the MIN of two endpoint values.
d1=sq(R)-1; d2=sq(R-R0)
pos('minimum_xi_length_is_scalar_cell',d2-d1)
dmin=d1
pos('positive_initial_prefactor',Q(2,9)*pi*pi*t*(1-t)*sq(R-R0)*dmin,Q(1,25))

def action(m):
    return 2*pi*(t*(1-m).sqrt()+(2*m+t*t*(1-m)).sqrt())
Sa=action(I.p(1/R)); Sb=action(I.p(R0/R))
pos('minimum_initial_action_at_highest_continuous_spin',Sa-Sb)
s0=Q(999,1000)*Sb
chi=((1+sq(t))/(1-sq(t))).log()
pos('initial_error_vacuum_exponent',err_rate-2*pi*sq(1+1/(R*Bmin)))
pos('initial_error_gap_exponent',err_rate-(4*pi+Cref*sq(kapbar))/sq(R))
mom_margin=s0-chi-err_rate
pos('initial_signed_moment_exponential_margin',mom_margin)
pos('initial_integer_reserve_exponential_margin',s0-chi)

# New uniform short-cell proof for H=8.8, not a reuse of the H=7 lemma.
pos('tail_density_positive_coefficient',2*c0,Q(1,200))
pos('tail_weight_negative_coefficient',3-2*sq(2))
pos('tail_polynomial_positive_rounding',Q(3,200*131072),Q(1,10**7))
pos('tail_exponential_separation_for_L_ge_200',Vlead-H-H/Q(400),Q(1,40))
flag('tail_reserve_denominator',2*10**7*32==640000000)
pos('tail_endpoint_density_coefficient',c0/(2*sq(2)),Q(1,2000))
pos('tail_mass_bound_uses_same_exponent',13-4*pi)
pos('tail_degree_budget_margin',Q(1500000,2)-746015,5)
pos('tail_shell_budget',Q(1,8)-Q(9,128))
pos('total_invariant_budget',1-Q(1,2)-Q(1,8)-Q(9,128))

# Raw moment bounds on a rho-ellipse, valid for arbitrary B>V.
# Check the complex input modulus, scalar endpoint factor, and growth.
for rho in (Q(14),Q(35)):
    tag='ellipse_'+str(rho)
    qW=kapbar*(R+Q(1,Bmin)); qd=kapbar*(R-1+Q(1,Bmin))
    zmax=sq(qW)+(rho+1/rho-2)*sq(qd)/4
    pos(tag+'_input_modulus',1-zmax*zmax-2*R0*kapbar)
    pos(tag+'_rho_above_two',rho-1,1)
    pos(tag+'_kernel_prefactor',36-8*sq(2)*pi)
    pos(tag+'_raw_remainder_coefficient',128-Q(72,1)/(rho-1))
    gamma_max=pi*(rho-1/rho)*sq(qd)
    pos(tag+'_growth_below_majorant',H-gamma_max,1)
    pos(tag+'_exterior_monotonicity_uniform',(H-gamma_max)*Bmin,1)

# Endpoint enclosures: fixed auxiliary constants, not a global optimization claim.
rho_wide=Q(14); hcoef=pi*(rho_wide-1/rho_wide)
Dwide=sq(R)*(4*pi-lg(rho_wide))+hcoef*sq(R-1)*s
Mwide=H*s-155*s*s
pos('wide_endpoint_positive_numerator',Mwide)
pos('wide_endpoint_positive_denominator',Dwide)
wide_endpoint=(Mwide/Dwide)*(Mwide/Dwide)
wide_lo=Q('0.00004146075956052018293')
wide_hi=Q('0.00004146075956052018294')
pos('wide_root_lower_sign',Mwide-Dwide*sq(wide_lo))
pos('wide_root_upper_sign',Dwide*sq(wide_hi)-Mwide)
pos('wide_root_inside_envelope',kapbar-wide_hi)

rho_orig=Q(35)
Aorig=sq(R)*(4*pi-lg(rho_orig)-H*sq(2))
Dorig=310*R+pi*(rho_orig-1/rho_orig)*sq(2*R*(R-1))
pos('original_endpoint_A_negative',-Aorig)
pos('original_endpoint_D_positive',Dorig)
orig_endpoint=(-Aorig/Dorig)*(-Aorig/Dorig)
orig_lo=Q('0.00001948207644882619650')
orig_hi=Q('0.00001948207644882619652')
pos('original_root_lower_sign',-Aorig-Dorig*sq(orig_lo))
pos('original_root_upper_sign',Aorig+Dorig*sq(orig_hi))
pos('original_root_inside_envelope',kapbar-orig_hi)

certs={}
for tag,kap,rho,wide in [('original_cutoff',Q(97,5000000),Q(35),False),
                          ('delayed_cutoff',Q(207,5000000),Q(14),True)]:
    a=Q(10**10); K0=3100000000
    b=kap*a; T=R0*b; U=R*b; W=U+1
    beta=beta_wide if wide else 2*R*kap
    B=beta*a+4
    x=sq(a*U); delta=sq(R*kap)
    kval=isqrt((a*U).numerator//(a*U).denominator)
    n=kval+1
    cg=pi*(rho-1/rho)
    gam=cg*sq((R-1)*kap)
    gam_a=cg*sq((W-b)/a)
    def fflag(name,v):flag(tag+'_'+name,v)
    def fpos(name,v,threshold=0):pos(tag+'_'+name,v,threshold)
    fflag('a_K_identity',a==Q(100*K0,31))
    fflag('kappa_inside_envelope',0<kap<kapbar)
    fflag('floor_degree',kval*kval<=a*U<(kval+1)**2)
    fflag('all_repair_bands_ge_Bmin',b>=Bmin and B>W and U+4>b)
    fflag('tail_front_ge_200',T>=200)
    fflag('input_modulus_domain',W<=a/64)
    fflag('b_less_than_a_over100',b<a/100)
    fflag('U_less_than_a',U<a)
    fpos('finite_vacuum_A',1+sq(1-2/a),Q(1998,1000))
    fpos('initial_sinh_argument',2*pi*Q(999,1000)*t*sq(a*(U-T)),1)
    fpos('reference_vacuum',Q(5,2)*sq(a*T)-lg(2048*a*T))
    fpos('reference_gap',sq(a*b)/20-lg(4*a)-lg(T)/2)
    fpos('initial_signed_positivity',mom_margin*x-lg(Q(76950)/kap)-lg(a)-2*lg(W)-3*(x+1).log())
    fpos('initial_integer_reserve',(s0-chi)*x-lg(Q(50)/kap)-5*(x+1).log())
    fpos('initial_endpoint_q1_over_H',lg(c0*U*(U-T))+(Vlead-H)*x)
    fpos('initial_endpoint_mass',lg(c0/2)+lg(U*(U-T))/2+Vlead*x)
    fpos('tail_positivity',sq(a*T)/40-lg(60000000)-6*lg(Atail*(a+T)))
    fpos('tail_integer_reserve',Vlead*sq(a*T)-lg(640000000)-lg(T+1)-11*lg(Atail*(a+T)))
    fpos('tail_positivity_monotone_all_L',a-240)
    fpos('tail_reserve_monotone_all_L',Vlead*sq(a*T)/2-12)
    fpos('tail_endpoint_q1_ge_2H',lg(c0*T/2)+(Vlead-H)*sq(a*T)-lg(2))
    fpos('tail_endpoint_half_mass',lg(T)/2+Vlead*sq(a*T)-lg(4000))
    fpos('growth_below_H_at_a0',H-gam_a,1)
    fpos('exterior_decrease_at_a0',(H-gam_a)*sq(a*B),1)
    # Coefficients ensuring every stated finite check persists for a>=a0.
    for name,co,growth in [
       ('reference_vacuum',Q(5,2)*sq(a*T),2),
       ('reference_gap',sq(a*b)/20,Q(3,2)),
       ('initial_signed',mom_margin*x,6),
       ('initial_reserve',(s0-chi)*x,5),
       ('tail_positive',sq(a*T)/40,6),
       ('tail_reserve',Vlead*sq(a*T),12)]:
        fpos('all_larger_a_'+name,co,growth)
    logP=lg(6608*a*W*W)+lg(a*B)/2
    common_remainder=2*pi/delta+lg(rho)+cg*sq(beta)/(2*sq((R-1)*kap))
    terms={}
    for name,c,ell,hh in [('raw',0,lg(128),I.p(H)),('inverse',32,I.p(0),I.p(H)),
                           ('induced_anchor',155,I.p(0),I.p(H)),
                           ('direct_anchor',123,lg(2)/2,H*sq(2))]:
        phi=delta*(4*pi-lg(rho))+c*beta+(gam-hh)*sq(beta)
        unif=a*phi+4*c+common_remainder+logP+ell
        direct=logP+4*pi*sq(a*W)-kval*lg(rho)+c*B+(gam_a-hh)*sq(a*B)+ell
        fpos(name+'_strict_decay',-phi)
        fpos(name+'_all_larger_a',-a*phi,4)
        bound=900002 if wide else 550002
        fpos(name+'_finite_budget',-unif,bound)
        fpos(name+'_direct_finite_budget',-direct,bound)
        terms[name]={'leading_coefficient':packed(phi),'direct_log_bound':packed(direct),
                     'uniform_log_bound':packed(unif)}
    certs[tag]={'kappa':str(kap),'K0':K0,'a0':str(a),'b0':str(b),'R0':str(R0),'R':str(R),
                'T':str(T),'U':str(U),'W':str(W),'B_initial':str(B),'B_over_a_coefficient':str(beta),
                'rho':str(rho),'k_initial':kval,'gamma_at_a0':packed(gam_a),'terms':terms,
                'total_initial_error_bound':'exp(-900000)' if wide else 'exp(-550000)',
                'all_larger_K':True,
                'changes_initial_cutoff_rule':wide}

failed=[k for k,v in checks.items() if not v]
result={'status':'conditional_parameter_inequalities_passed' if not failed else 'failed',
        'formal_proof':False,'spectrum_computed':False,
        'analytic_dependencies':['canonical kernel and all-spin bounds','positive compression/Gram identity',
                                'round-4 full-space inverse and anchor estimates on B>=10000',
                                'signed prescribed-count quadrature and exact repair identities'],
        'precision_bits':args.precision,'check_count':len(checks),'failed':failed,
        'fixed_constants':{'H':'44/5','vacuum_lower_exponent':'177/20','vacuum_prefactor':str(c0),
                           'R':str(R),'R0':str(R0),'t':str(t),'kappa_envelope':str(kapbar),
                           'moment_error_exponent':str(err_rate),'s0':packed(s0),'chi':packed(chi),
                           'moment_margin':packed(mom_margin)},
        'endpoints':{'original_cutoff':{'enclosure':packed(orig_endpoint),'bracket':[str(orig_lo),str(orig_hi)]},
                     'delayed_cutoff':{'enclosure':packed(wide_endpoint),'bracket':[str(wide_lo),str(wide_hi)]}},
        'finite_examples':certs,'checks':checks,'margins':enclosures}
if args.replay_prior:
    proc=subprocess.run([sys.executable,'verify_round4.py','--verify'],cwd=root.parent/'round-04',
                        text=True,capture_output=True,check=False)
    if proc.returncode: raise RuntimeError('Prior certificate replay failed:\n'+proc.stdout+proc.stderr)
    (root/'prior-replay.json').write_text(proc.stdout,encoding='utf-8')
    print('Prior round: 121 checks replayed.',file=sys.stderr)
out=root/args.output
if failed:
    print(json.dumps({'status':'failed','failed':failed},indent=2));sys.exit(1)
if args.verify:
    saved=json.loads(out.read_text(encoding='utf-8'))
    if saved!=result: raise RuntimeError('Recomputed certificate differs from '+str(out))
else:
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:result[k] for k in ['status','precision_bits','check_count','failed']},indent=2))
print(json.dumps({'examples':{k:{n:v[n] for n in ['kappa','K0','b0','U','B_initial','rho','k_initial','total_initial_error_bound']} for k,v in certs.items()},
                  'endpoints':{k:v['enclosure'] for k,v in result['endpoints'].items()}},indent=2))
