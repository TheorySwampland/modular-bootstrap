#!/usr/bin/env python3
"""Exact-rational checks for round 7; not a formal proof or spectrum calculation."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import rational_intervals as ar

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--precision',type=int,choices=(128,256),default=128)
ap.add_argument('--output',default='verification.json')
ap.add_argument('--verify',action='store_true')
ap.add_argument('--replay-prior',action='store_true')
args=ap.parse_args()
ar.BITS=args.precision; ar.LOG_TERMS=42 if args.precision==128 else 84
ar.log_point.cache_clear()
pi=16*ar.atan_alternating(Q(1,5),ar.LOG_TERMS)-4*ar.atan_alternating(Q(1,239),14 if args.precision==128 else 28)
I=ar.I; sq=ar.sq; lg=ar.lg
root=Path(__file__).resolve().parent
checks={}; intervals={}
def p(v):return v if isinstance(v,I) else I.p(v)
def pack(v):
 v=p(v); den=1<<args.precision
 lo=Q(v.lo.numerator*den//v.lo.denominator,den)
 hi=Q(-((-v.hi.numerator*den)//v.hi.denominator),den)
 return {'lo':str(lo),'hi':str(hi),'lo_display':float(lo),'hi_display':float(hi)}
def pos(key,v,threshold=0):
 if key in checks:raise ValueError('duplicate '+key)
 v=p(v)-threshold;checks[key]=v.lo>0;intervals[key]=pack(v)
def flag(key,v):
 if key in checks:raise ValueError('duplicate '+key)
 checks[key]=bool(v)

Bstar=10**6; Mband=10**8; Hobs=10000
Dker=345895983; Lop=2000000000
ellrho=Q(21,20); AA=Q(10001,9999)
CH=Q(253,10); CM=Q(127,5); qhalf=Q(51,4)
C=Q(77,2); Cref=Q(193,5)
center=Q(Mband+1,2); semiax=Q(Mband-1,4)*(ellrho+1/ellrho)
left=semiax-center; zmax=semiax+center
pos('ellipse_left_regime',semiax-center-sq(Mband))
pos('ellipse_growth_3066',3066-4*pi*sq(left))
pos('ellipse_Q_prefactor',400000-8*sq(2)*pi*sq(zmax+2))
pos('inverse_analytic_polynomial_constant',2*10**9-sq(3)*(400000+4*172947960))
pos('inverse_analytic_absorption',Bstar-lg(2*10**9)-3*lg(Bstar))
pos('inverse_analytic_absorption_all_B',Bstar-3)
pos('observation_norm_constant',(5*10**18)**2-Hobs*Lop*(Mband+1)**3)
pos('observation_domega',Q(2*Hobs,Mband+1),Q(1,Hobs))
pos('polynomial_observation_sup',sq(Hobs-1),2)
pos('polynomial_observation_derivative',1-Q(16,Hobs-1))
pos('approximation_L2_error_constant',4000-2*sq(Hobs-1)/(ellrho-1))
pos('energy_target_remainder_constant',100-2*AA/(ellrho-AA))
# Safe degree-dependent sums used for scalar Hilbert reconstruction.
s=AA/ellrho
pos('derivative_tail_constant',10**6-4/(1-s)**3)
flag('reconstruction_signal_constant',6*10001+30004<10**5)
flag('reconstruction_noise_constant',4000*10**5+10**7<10**9)
flag('degree_rounding',63202<64000 and 63702<64000)
pos('inverse_signal_rounding',10**75-2*5*10**23*64000**10-50000)
pos('inverse_noise_rounding',10**60-2*10**9*64000**10)
Nrate=63200
noise=Nrate*lg(ellrho/AA)-3067
pos('inverse_tail_rate',noise)
pos('inverse_tail_Bstar',noise*Bstar-lg(4*10**60)-11*lg(Bstar))
pos('inverse_tail_all_B',noise*Bstar,11)
sgap=CH/2-Nrate*lg(AA)
pos('inverse_coercivity_Bstar',sgap*Bstar-lg(Q(4,3)*10**75)-12*lg(Bstar))
pos('inverse_coercivity_all_B',sgap*Bstar,12)
pos('measure_transfer_Bstar',(CM-CH)*Bstar-lg(64*Dker**2)-Q(15,2)*lg(Bstar))
pos('measure_transfer_all_B',(CM-CH)*Bstar,Q(15,2))

# New anchor is [B,10^8 B], with the same low inverse and threshold row.
pos('anchor_Q_prefactor',2*10**10-8*pi*pi*zmax*Q(5,3))
flag('anchor_column_constant',12*2*10**10<3*10**11)
pos('anchor_analytic_absorption',(3093-3066-CM)*Bstar-lg(2*3*10**11)-4*lg(Bstar))
pos('anchor_analytic_all_B',(3093-3066-CM)*Bstar,4)
flag('anchor_reconstruction_noise',10001*4000+100<10**8)
an=63700*lg(ellrho/AA)-3093
pos('anchor_normalization_tail_rate',an)
pos('anchor_normalization_tail_Bstar',an*Bstar-lg(4*10**8)-4*lg(64000*Bstar))
pos('anchor_normalization_tail_all_B',an*Bstar,4)
ic=lg(Q(80000*10001**2,9))+2*lg(AA)
pos('anchor_I_lower_Bstar',(2*qhalf-2*63700*lg(AA))*Bstar-ic-8*lg(64000*Bstar))
pos('anchor_I_lower_all_B',(2*qhalf-2*63700*lg(AA))*Bstar,8)
ss=64000*lg(ellrho)-3093-qhalf
pos('anchor_same_interval_sup_rate',ss)
pos('anchor_same_interval_sup_Bstar',ss*Bstar-lg(40000))
pos('anchor_same_interval_L2',71-sq(5000))
flag('anchor_direct_sup_constant',72*64002+1<10**7)
pos('anchor_TV_constant',25-lg(Mband))

# Schur-to-pointwise argument, reproved with the larger support.
Cpoly=10**37
pos('low_column_polynomial_constant',4*10**7-3780*sq(Mband))
pos('low_column_absorption',Q(Bstar,100)-lg(4*10**7)-3*lg(Bstar))
pos('low_column_all_B',Q(Bstar,100)-3)
pos('theta_sum_absorption',Q(Bstar,100)-lg(6))
pos('theta_half_moment_absorption',Q(Bstar,100)-lg(Mband*Bstar)/2)
pos('theta_half_moment_all_B',Q(Bstar,100),Q(1,2))
pos('complex_kernel_prefactor_absorption',Q(Bstar,100)-lg(Dker*Mband*Bstar))
pos('complex_kernel_all_B',Q(Bstar,100),1)
pos('local_complex_growth',152-CM-Q(4,100)-4*pi*sq(Q(Mband,Bstar)))
pos('local_complex_prefactor',51-16*pi)
lt=300*lg(2)-152
pos('local_analytic_tail_rate',lt)
pos('local_analytic_tail_Bstar',lt*Bstar-lg(2*(301*Bstar+1)))
pos('local_analytic_tail_all_B',lt*Bstar,1)
pos('pointwise_polynomial_constant',Cpoly-(301*Lop*Mband**3+302))
# Whole arbitrary-input exterior cost C=38.5. Direct support begins at B.
pos('low_inverse_real_output',Q(Bstar,100)-lg(Dker)-lg(Bstar)-lg(Bstar)/2)
pos('arbitrary_repair_absorption',(C-CM-qhalf)*Bstar-lg(3*Cpoly)-4*lg(Bstar))
pos('arbitrary_repair_all_B',(C-CM-qhalf)*Bstar,4)
pos('gap_source_absorption',(Cref-C)*Bstar-lg(13400)-Q(5,2)*lg(Bstar))
pos('gap_source_all_B',(Cref-C)*Bstar,Q(5,2))
pos('raw_low_absorption',Q(Bstar,100)-lg(1536)-Q(5,2)*lg(Bstar))
pos('raw_low_all_B',Q(Bstar,100),Q(5,2))
pos('moment_induced_relative_absorption',(C-CM-qhalf-Q(1,100))*Bstar-lg(Cpoly)-Q(7,2)*lg(Bstar)-2*lg(Bstar+2))
pos('moment_induced_relative_all_B',(C-CM-qhalf-Q(1,100))*Bstar,Q(11,2))
pos('moment_direct_absorption',(C-CM-qhalf-Q(1,100))*Bstar-lg(10**7)-lg(Bstar))
pos('moment_inverse_absorption',(26-CM-Q(1,100))*Bstar-lg(Dker)-2*lg(Bstar))
pos('tail_sum_absorption',(39-C)*Bstar-lg(132))
flag('tail_whole_cost',2*39+15==93)
pos('tail_degree_margin',Q(1500000,2)-93,5)

# Inherited positive background and all-energy tail constants.
h=Q(44,5); lead=Q(177,20); c0=Q(81,31250); R0=Q(12,5); Atail=3000002
pos('vacuum_action',Q(499,500)*pi*(1+sq(Q(4999,5000)))*sq(2)-lead)
pos('vacuum_prefactor',2*pi*pi*pi*pi/62500-c0)
pos('positive_background_above_majorant',lead-h)
pos('vacuum_remainder_margin',h-2*pi,Q(5,2))
pos('tail_density_positive_constant',2*c0,Q(1,200))
pos('tail_polynomial_constant',Q(3,200*131072),Q(1,10**7))
pos('tail_energy_separation',lead-h-h/400,Q(1,40))
pos('tail_endpoint_constant',c0/(2*sq(2)),Q(1,2000))
pos('source_exponent_rounding',13-4*pi)
pos('tail_shell_budget',Q(1,8)-Q(9,128))
pos('whole_invariant_budget',1-Q(1,2)-Q(1,8)-Q(9,128))

cases=[
 {'name':'retained_initial_degree','R':Q(63,20),'t':Q(79,100),'bar':Q('0.000536'),
  'kap':Q('0.000535'),'u':Q(11,100),'rho':Q(16,5),'pden':25,'e0':Q(383,50),'goal':1000000},
 {'name':'one_node_initial_rows','R':Q(49,20),'t':Q(4,5),'bar':Q('0.000655'),
  'kap':Q('0.00065'),'u':Q(4,35),'rho':None,'pden':100,'e0':Q(87,10),'goal':10000000}]
examples={}; endpoints={}
for case in cases:
 tag=case['name']; R=case['R']; t=case['t']; bar=case['bar']; kap=case['kap']; us=case['u']; beta=us*us
 denpos=case['pden']; e0=case['e0']; rho=case['rho']; linear=rho is None
 def cp(k,v,threshold=0):pos(tag+'_'+k,v,threshold)
 def cf(k,v):flag(tag+'_'+k,v)
 cf('scale_order',R>R0>1)
 d1=sq(R)-1;d2=sq(R-R0);dmin=d2 if linear else d1
 cp('correct_length_minimum',(d1-d2) if linear else (d2-d1))
 cp('positive_prefactor',Q(2,9)*pi*pi*t*(1-t)*sq(R-R0)*dmin,Q(1,denpos))
 def ac(m):return 2*pi*(t*(1-m).sqrt()+(2*m+t*t*(1-m)).sqrt())
 Slo=ac(I.p(1/R)); Shi=ac(I.p(R0/R))
 cp('action_minimum_at_upper_spin',Slo-Shi)
 s0=Q(999,1000)*Shi; chi=((1+sq(t))/(1-sq(t))).log()
 mm=s0-e0 if linear else s0-e0-chi
 cp('initial_positivity_exponent',mm)
 cp('reference_envelope',h*sq(R0)-4*pi-Cref*sq(bar),Q(1,20))
 cp('signed_vacuum_envelope',e0-2*pi*sq(1+1/(R*Bstar)))
 cp('signed_gap_envelope',e0-(4*pi+Cref*sq(bar))/sq(R))
 cp('source_vacuum_dominance',4*pi*sq(R)-4*pi-Cref*sq(bar))
 cp('protecting_cutoff',beta-bar*(R+Q(1,Bstar)))
 cp('source_modulus_domain',Q(1,64)-bar*(R+Q(1,Bstar)))
 if not linear:
  qW=bar*(R+Q(1,Bstar)); qd=bar*(R-1+Q(1,Bstar))
  zmaxc=sq(qW)+(rho+1/rho-2)*sq(qd)/4
  cp('complex_modulus',1-zmaxc*zmaxc-2*R0*bar)
  cp('rho_above_two',rho,2)
  cp('complex_gamma',h-pi*(rho-1/rho)*sq(qd),1)
  cp('raw_coefficient',128-Q(72)/(rho-1))
  DD=sq(R)*(4*pi-lg(rho))+pi*(rho-1/rho)*us*sq(R-1)
 else: DD=4*pi*sq(R)
 MM=h*us-C*beta
 cp('endpoint_M',MM);cp('endpoint_D',DD)
 ep=(MM/DD)*(MM/DD)
 # Outward decimal brackets are inferred from exact rational intervals.
 scale=10**26
 rlo=Q(ep.lo.numerator*scale//ep.lo.denominator,scale)
 rhi=Q(-((-ep.hi.numerator*scale)//ep.hi.denominator),scale)
 cp('endpoint_left_sign',MM-DD*sq(rlo));cp('endpoint_right_sign',DD*sq(rhi)-MM)
 cp('endpoint_within_envelope',bar-rhi)
 endpoints[tag]={'interval':[str(rlo),str(rhi)],'interval_display':pack(ep),'formula':'(M/D)^2','M':pack(MM),'D':pack(DD)}
 a=Q(10**10);K0=3100000000;b=a*kap;T=R0*b;U=R*b;W=U+1;B=beta*a+4;x=sq(a*U);delta=sq(R*kap)
 k=1 if linear else isqrt((a*U).numerator//(a*U).denominator)
 n=k+1
 cf('a_K_relation',a==Q(100*K0,31));cf('inside_envelope',0<kap<bar)
 cf('large_band_domain',b>=Bstar and B>W and U+4>b)
 cf('small_input_domain',b<a/100 and W<a/64)
 cf('tail_front_domain',T>=200)
 cf('moment_rule',k==1 if linear else k*k<=a*U<(k+1)**2)
 cp('positive_sinh_domain',2*pi*Q(999,1000)*t*sq(a*(U-T)),1)
 cp('vacuum_A_domain',1+sq(1-2/a),Q(1998,1000))
 cp('reference_vacuum_finite',Q(5,2)*sq(a*T)-lg(2048*a*T))
 cp('reference_gap_finite',sq(a*b)/20-lg(4*a*(T+2)**2))
 if linear:
  momrhs=lg(Q(2*denpos*1548)/kap)+lg(a)+3*lg(W)+3*lg(n)+chi
  cp('first_degree_signed_positivity',mm*x-momrhs)
  cp('initial_reserve_extra',(s0*x-chi)-lg(Q(2*denpos)/kap)-5*lg(n))
  momgrowth=4
 else:
  cp('full_degree_signed_positivity',mm*x-lg(Q(77400)/kap)-lg(a)-3*lg(W)-3*(x+1).log())
  cp('initial_reserve',(s0-chi)*x-lg(Q(50)/kap)-5*(x+1).log())
  momgrowth=7
 cp('endpoint_positive_density',lg(c0*U*(U-T))+(lead-h)*x)
 cp('endpoint_mass_increment',lg(c0/2)+lg(U*(U-T))/2+lead*x)
 cp('tail_moment_positivity',sq(a*T)/40-lg(60000000)-6*lg(Atail*(a+T)))
 cp('tail_reserve',lead*sq(a*T)-lg(640000000)-lg(T+1)-11*lg(Atail*(a+T)))
 cp('tail_all_L_positivity',a-240)
 cp('tail_all_L_reserve',lead*sq(a*T)/2,12)
 cp('tail_endpoint_positive',lg(c0*T/2)+(lead-h)*sq(a*T)-lg(2))
 cp('tail_endpoint_increment',lg(T)/2+lead*sq(a*T)-lg(4000))
 cp('relative_error_monotonicity',h*sq(a*B),4)
 for nm,co,gr in [('reference_vacuum',Q(5,2)*sq(a*T),2),('reference_gap',sq(a*b)/20,3),
                 ('initial_moments',mm*x,momgrowth),('tail_moments',sq(a*T)/40,6),('tail_reserve',lead*sq(a*T),12)]:
  cp('all_larger_a_'+nm,co,gr)
 terms={}
 if linear:
  phi=DD*sq(kap)-MM
  logP=lg(26504*a)+Q(7,2)*lg(W)+2*lg(B+2)
  bound=a*phi+4*C+2*pi/delta+logP
  direct=4*pi*sq(a*W)+C*B-h*sq(a*B)+logP
  cp('initial_strict_error_rate',-phi)
  cp('initial_finite_error',-bound,case['goal'])
  cp('initial_direct_error',-direct,case['goal'])
  cp('initial_error_all_larger_a',-a*phi,Q(13,2))
  terms['complete_arbitrary_input_repair']={'rate':pack(phi),'uniform_log_bound':pack(bound),'direct_log_bound':pack(direct)}
  cf('node_selector_algebra',k==1 and n==2)
 else:
  qr=pi*(rho-1/rho);gamma=qr*sq((R-1)*kap);ga=qr*sq((W-b)/a)
  cp('finite_complex_growth',h-ga,1)
  logP=lg(6626*a*W**3)+lg(a*B)/2
  rem=2*pi/delta+lg(rho)+qr*us/(2*sq((R-1)*kap))
  # New direct anchor starts at B, not 2B: use h, without a sqrt(2) bonus.
  for nm,cc,le in [('raw',Q(0),lg(128)),('inverse',Q(26),I.p(0)),('induced',C,I.p(0)),('direct',C,I.p(0))]:
   phi=delta*(4*pi-lg(rho))+cc*beta+(gamma-h)*us
   bound=a*phi+4*cc+rem+logP+le
   direct=logP+4*pi*sq(a*W)-k*lg(rho)+cc*B+(ga-h)*sq(a*B)+le
   cp(nm+'_strict_rate',-phi)
   cp(nm+'_finite_error',-bound,case['goal']+2)
   cp(nm+'_direct_error',-direct,case['goal']+2)
   cp(nm+'_all_larger_a',-a*phi,5)
   terms[nm]={'rate':pack(phi),'uniform_log_bound':pack(bound),'direct_log_bound':pack(direct)}
 examples[tag]={'kappa':str(kap),'a0':str(a),'K0':K0,'b':str(b),'T':str(T),'U':str(U),
   'B_initial':str(B),'anchor_support_upper':str(Mband*B),'initial_degree':k,
   'initial_row_count':2*(T.numerator//T.denominator)+1,'all_K_ge_K0':True,
   'full_initial_error_upper_bound':f'exp(-{case["goal"]})','s0':pack(s0),'chi':pack(chi),'terms':terms,
   'spectrum_computed':False,'initial_selector':'one repeated node at the exact xi mean' if linear else 'signed integer quadrature through degree k'}

failed=[k for k,v in checks.items() if not v]
result={'status':'conditional_inequalities_passed' if not failed else 'failed','formal_proof':False,'spectrum_computed':False,
 'precision_bits':args.precision,'check_count':len(checks),'failed':failed,'operator_domain_B_min':Bstar,
 'new_constants':{'Hilbert_inverse':str(CH),'measure_inverse':str(CM),'anchor_I_inverse_exponent':str(2*qhalf),
   'arbitrary_repair_exponent':str(C),'reference_repair_exponent':str(Cref),'anchor_interval':'[B,100000000 B]'},
 'premises':['canonical kernel and continued all-spin arithmetic estimate','full positive compression/Gram identity',
  'measure inverse transfer','signed quadrature theorem for tail cells','complete local repair and modular limit mechanism'],
 'examples':examples,'endpoints':endpoints,'checks':checks,'margins':intervals}
out=root/args.output
if args.verify:
 if not out.exists():raise SystemExit('No saved certificate at '+str(out))
 saved=json.loads(out.read_text())
 if saved!=result:raise SystemExit('Recomputed certificate differs from saved certificate')
else:out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'status':result['status'],'checks':len(checks),'failed':failed,
 'examples':{n:{k:v[k] for k in ['kappa','initial_degree','full_initial_error_upper_bound']} for n,v in examples.items()},
 'endpoints':{n:v['interval_display'] for n,v in endpoints.items()}},indent=2))
if args.replay_prior:
 prior=root.parent/'round-06/verify_round6.py'
 cp=subprocess.run([sys.executable,str(prior),'--verify','--replay-prior'],capture_output=True,text=True,timeout=120)
 (root/'prior-replay.txt').write_text(cp.stdout+cp.stderr)
 if cp.returncode:raise SystemExit('Prior replay failed')
if failed:raise SystemExit(1)
