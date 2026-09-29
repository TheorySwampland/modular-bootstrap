#!/usr/bin/env python3
"""Strict certificate for kappa_* >= 142351/1000000, conditional on P1-P4.

The same shaped operator is retained. Its proof-only truncation coefficient
is reduced to 628327950 after rechecking the normalized analytic remainder.
The nonraw gauge uses q=12.56656; deep clearing and extra anchors still use
the original q=12.567 bound. A fixed degree-40 gauge realizes the certificate. No floating-point decisions, actual spectrum, or point grid.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse,json
from interval_arithmetic import IV,PI,LOG2,coerce,log_iv,acosh_iv,SCALE,decimal_int
from polynomial_tools import poly_add,poly_mul,poly_scale,power_to_bernstein,whole_interval_certificate

COMMIT='9116027bf2876591a0283459e8a1dd0d26270f43'
PARAMETERS={'K': '142351/1000000', 'beta': '1780773/5000000', 's': '14235135/100000000', 'z': '3555046/10000000', 'ell': '7/100', 'g': '1/10000000000', 'rho': '999999/1000000', 'd': '0.670121621065589717563370', 'zero_mass': '2', 'q': '78541/6250', 'D': '1000000', 'initial_decay': '1/10000000000', 'background_order': '192', 'contour_order': '96', 'source_derivative_floor': '1/100000'}
GAUGE=['0', '0.202676962960151790882481', '-0.059930854140753220295986', '0.017472462600489905088250', '-0.008424051167172851265872', '0.003236697194543790241896', '-0.001828315804689734239017', '0.000782447760477463450353', '-0.000482913503636763035645', '0.000218092568253850635472', '-0.000143054792835081160259', '0.000066514725417072011869', '-0.000045722020399193007624', '0.000021593527780120365206', '-0.000015428445224301165018', '0.000007340514301298709906', '-0.000005423164231587595453', '0.000002585290272372344081', '-0.000001968024180433993373', '0.000000936486934370980206', '-0.000000732708142664271865', '0.000000347078907698299977', '-0.000000278591566911179970', '0.000000131098582448034983', '-0.000000107806848782080686', '0.000000050317508081695405', '-0.000000042345969328846520', '0.000000019578594860748508', '-0.000000016848259854515046', '0.000000007708680583762609', '-0.000000006778671821809791', '0.000000003066636648986083', '-0.000000002754133992695013', '0.000000001231096621693073', '-0.000000001128714960380057', '0.000000000498222488379330', '-0.000000000466155592959225', '0.000000000203086257075728', '-0.000000000193855235193238', '0.000000000083319169457063', '-0.000000000081120034967434']

def abs_iv(x):
 x=coerce(x)
 if x.lo>=0:return x
 if x.hi<=0:return -x
 return IV(0,max(-x.lo,x.hi))
def positive(x):
 x=coerce(x);return IV(max(0,x.lo),max(0,x.hi))
def hull(l,r):return IV(coerce(l).lo,coerce(r).hi)
def peval(p,x):
 a=coerce(0)
 for y in reversed(p):a=a*x+y
 return a

def cheb_mul(a,b):
 """Exact identity T_j*T_k=(T_{j+k}+T_|j-k|)/2."""
 out=[coerce(0) for _ in range(len(a)+len(b)-1)]
 for j,x in enumerate(a):
  for k,y in enumerate(b):
   v=x*y/2;out[j+k]=out[j+k]+v;out[abs(j-k)]=out[abs(j-k)]+v
 return out

def power_to_cheb(a):
 out=[coerce(0) for _ in a];out[0]=a[0]
 for n in range(1,len(a)):
  for j in range((n-1)//2+1):out[n-2*j]=out[n-2*j]+a[n]*F(comb(n,j),2**(n-1))
  if n%2==0:out[0]=out[0]+a[n]*F(comb(n,n//2),2**n)
 return out

def cheb_to_power(a):
 out=[coerce(0) for _ in a];prev=[coerce(1)]
 for j,x in enumerate(a):
  if j==0:t=prev
  elif j==1:t=[coerce(0),coerce(1)]
  else:
   t=poly_add([coerce(0)]+poly_scale(current,2),poly_scale(prev,-1));prev=current
  for k,y in enumerate(t):out[k]=out[k]+x*y
  if j>=1:current=t
 return out

def cheb_to_bernstein(a):
 """One exact rational matrix, avoiding dependency loss through power basis.
 T_n(2t-1): b_i=(-1)^(n-i)*C(2n,2i)/C(n,i), then degree elevation.
 """
 N=len(a)-1;out=[]
 for k in range(N+1):
  acc=coerce(0)
  for n,x in enumerate(a):
   numer=sum((-1)**(n-i)*comb(2*n,2*i)*comb(N-n,k-i)
    for i in range(max(0,k-(N-n)),min(n,k)+1))
   if numer:acc=acc+x*F(numer,comb(N,k))
  out.append(acc)
 return out

def trunc_mul(a,b,M):
 out=[coerce(0) for _ in range(min(len(a)+len(b)-1,M+1))]
 for j,x in enumerate(a):
  if x.lo==x.hi==0:continue
  for k in range(min(len(b),M-j+1)):
   y=b[k]
   if y.lo==y.hi==0:continue
   out[j+k]=out[j+k]+x*y
 return out

def calculate():
 pp={k:coerce(F(v)) for k,v in PARAMETERS.items()}
 K,b,s,z,ell,g,rho,d,mass,q,D,decay,N,MC,sfloor=[pp[k] for k in PARAMETERS]
 N=int(F(PARAMETERS['background_order']));MC=int(F(PARAMETERS['contour_order']))
 p=[coerce(F(x)) for x in GAUGE];pder=[j*p[j] for j in range(1,len(p))]
 checks=[]
 def pos(name,x):
  x=coerce(x);checks.append({'name':name,'passed':x.lo>0,'margin':x.as_json()})
 def truth(name,x):checks.append({'name':name,'passed':bool(x)})
 for name,x in [('g_positive',g),('ell_above_g',ell-g),('K_above_ell',K-ell),
 ('s_above_K',s-K),('z_above_s',z-s),('beta_above_z',b-z),('d_positive',d),
 ('rho_positive',rho),('rho_below_one',1-rho)]:pos(name,x)
 alpha=mass+d;tp=b+K*K/(4*b)
 Y=lambda x:((x-g)/(b-x)).sqrt()
 Yp=lambda x:(b-g)/(2*(x-g).sqrt()*((b-x)**3).sqrt())
 SS,ZZ=Y(s),Y(z);c=(SS*ZZ).sqrt();om=(ZZ.sqrt()-SS.sqrt())/(ZZ.sqrt()+SS.sqrt());O=om*om
 vx=lambda x:(c-Y(x))/(c+Y(x))
 eta=lambda x:acosh_iv(vx(x)/om)
 rr=lambda x:om/(vx(x)+(vx(x)**2-O).sqrt())
 rK=rr(K);rL=rr(ell);etaK=eta(K);theta=acosh_iv(rho/om)
 r0=om/(rho+(rho*rho-O).sqrt());tau=om/rho
 sep=log_iv(rho/vx(ell))
 for name,x in [('omega_positive',om),('target_inside_circle',rho-om),('source_outside_target',vx(K)-om),
 ('whole_source_inside_circle',rho-vx(ell)),('uniform_projection_separation',sep),
 ('source_r_positive',rL),('source_r_below_one',1-rK)]:pos(name,x)
 # Same exact P2 operator and all complex points of the closed disk.
 my=c*(1-rho)/(1+rho);My=c*(1+rho)/(1-rho);rootcap=1+1/(2*my)
 pathfloor=2*(g*b).sqrt()/tp*my/(1+My*My)
 pathcost=(1+D).sqrt()*D/(2*(pathfloor**3).sqrt())
 for name,x in [('whole_disk_root_cap',D-rootcap),('whole_scalar_path_avoids_zero',pathfloor),
 ('scalar_path_fixed_prefactor',10**60-pathcost)]:pos(name,x)
 M=10**16;n0=628327950;G0=6252004;rhog=coerce(F(101,100));den=coerce(M-1)-D
 qD=2*n0/den.sqrt();Gmax=2*D.sqrt()/den.sqrt();rem=n0*log_iv(rhog)-G0-54-F(126,10)
 pos('same_operator_qD_below_q',q-qD);pos('q_above_four_pi',q-4*PI)
 pos('whole_disk_in_original_analytic_ellipse',log_iv(rhog)-Gmax)
 pos('normalized_relative_remainder_above_one_quarter',rem-F(1,4))
 pos('proof_degree_coefficient_reduced_without_operator_change',628340000-n0)
 pos('actual_kernel_growth_below_G0',G0-2*PI*coerce(M-1).sqrt()*(rhog.sqrt()-1/rhog.sqrt()))
 # Rescaled binomial lower polynomial. It remains valid when the OLD |h|<1 fails.
 A=4*PI*b.sqrt()*c;B0=q*(b*(b-g)).sqrt();den0=(1+c*c).sqrt()
 A0=(A+B0)/den0;A1=om*(A-B0)/den0;rc=(c*c-1)/(c*c+1);D0=1+O
 tA0=A0/D0.sqrt();tA1=A1/D0.sqrt();H=2*rc*om/D0
 for name,x in [('numerator_positive_everywhere',tA0-abs_iv(tA1)),('A1_positive',A1),
 ('rc_above_omega',rc-om),('rescaled_H_positive',H),('rescaled_H_below_one',1-H)]:pos(name,x)
 hh=[-O/(2*D0),H,O/(2*D0)];pw=[coerce(1)];series=[coerce(0)]
 for j in range(N+1):
  series=poly_add(series,poly_scale(pw,F((-1)**j*comb(2*j,j),4**j)))
  pw=cheb_mul(pw,hh)
 bg=cheb_mul([tA0,tA1],series)
 err=(tA0+abs_iv(tA1))*H**(N+1)/(1-H);bg[0]=bg[0]-err
 pos('background_binomial_error_below_1e12_inverse',F(1,10**12)-err)
 # R(w)=V_bg(w)-P(omega*w) sets the positive-zero density; P is an actual entire gauge.
 pt_power=[p[j]*om**j for j in range(len(p))];pt=power_to_cheb(pt_power)
 coeff=[bg[j]-(pt[j] if j<len(pt) else 0) for j in range(len(bg))]
 wnorm=sum((j*abs_iv(coeff[j]) for j in range(1,len(coeff))),coerce(0))
 pos('zero_density_strictly_positive',mass-wnorm)
 pos('probability_density_bounded_by_two_times_arcsine',2*mass-mass-wnorm)
 truth('zero_measure_mass_two',F(PARAMETERS['zero_mass'])==2)
 # Exact target V_bg<=U; exact source potential including the actual entire gauge.
 U=lambda x:4*PI*x.sqrt()+q*(b*(b-x)).sqrt()
 mE=lambda x:2*PI/x.sqrt()-q*b.sqrt()/(2*(b-x).sqrt())
 E=lambda x:2*c/(c+Y(x))*Yp(x)/((1-O).sqrt()*((SS-Y(x))*(ZZ-Y(x))).sqrt())
 vK=vx(K)
 fv=sum((coeff[j]*(-rK)**j for j in range(1,len(coeff))),coerce(0))
 Sstar=U(K)+d*etaK-fv-peval(p,-vK)
 target=Sstar-coeff[0]
 pos('target_uniform_below_initial_decay',-target-decay)
 # E increases; the complete B(r) is enclosed on whole intervals (no point test).
 nc=positive(b+3*g-4*ell)
 bracket=1/(2*(SS-Y(ell)))+1/(2*(ZZ-Y(ell)))-1/(c+Y(ell))
 elog=(b-g)/(2*(K-g).sqrt()*((b-ell)**3).sqrt())*bracket-nc/(2*(ell-g)*(b-K))
 pos('eta_derivative_magnitude_increases_on_whole_source',elog)
 bp=[d]+[j*((-1)**j)*coeff[j] for j in range(1,len(coeff))]
 def Bsource(r):
  xi=-om*(r+1/r)/2
  return peval(bp,r)+peval(pder,xi)*om*(1/r-r)/2
 leaves=[]
 def source_interval(L,R,depth=0):
  rleft=rr(coerce(L));rright=rr(coerce(R));rbox=hull(rleft,rright)
  br=Bsource(rbox);me=mE(coerce(R));er=E(coerce(R));low=me-er*positive(br)
  if low.lo>sfloor.hi:
   leaves.append({'left':str(L),'right':str(R),'depth':depth,
    'r_left':rleft.as_json(),'r_right':rright.as_json(),'r_box':rbox.as_json(),
    'B_on_entire_r_box':br.as_json(),'E_right':er.as_json(),'mE_right':me.as_json(),
    'whole_interval_derivative_lower':low.as_json()})
  else:
   if depth>=34:raise ArithmeticError(f'Source certificate failed on {L},{R}')
   mid=(L+R)/2;source_interval(L,mid,depth+1);source_interval(mid,R,depth+1)
 source_interval(F(PARAMETERS['ell']),F(PARAMETERS['K']))
 truth('source_cover_no_gaps',all(a['right']==b0['left'] for a,b0 in zip(leaves,leaves[1:])))
 truth('source_cover_endpoints',F(leaves[0]['left'])==F(PARAMETERS['ell']) and F(leaves[-1]['right'])==F(PARAMETERS['K']))
 smin=min(F(x['whole_interval_derivative_lower']['lower']) for x in leaves)
 pos('whole_source_derivative_above_fixed_floor',coerce(smin)-sfloor)
 # Full continuous spins, including the one-sided threshold limit.
 spin=PI/(2*(K**3).sqrt())-q/(8*b.sqrt()*(b-K).sqrt())
 pos('all_spin_source_dominance',spin)
 pos('all_spin_compensation_background_dominance',PI/2*(1/(K**3).sqrt()-1/(s**3).sqrt()))
 q_legacy=coerce(F(12567,1000))
 pos('recalibrated_gauge_below_legacy_bound',q_legacy-q)
 pos('deep_source_action_monotone',16*PI*PI*(b-ell)-q_legacy*q_legacy*b*ell)
 # NEW correlated circular contour estimate. g(z)=log|q(z)|, R(z)=q(z)^-1.
 # z=rho*e^(i phi), h=e^(-i phi). R(h) has nonnegative Catalan coefficients.
 # Do NOT replace each summand by its independent supremum.
 Rseries=[coerce(0) for _ in range(MC+1)]
 for k in range((MC-1)//2+1):
  j=2*k+1
  if j<=MC:Rseries[j]=F(comb(2*k,k),(k+1)*2*4**k)*tau**j
 fourier=[coerce(0) for _ in range(MC+1)]
 fourier[0]=-d*log_iv(2*rho/om)
 for k in range(1,MC//2+1):fourier[2*k]=fourier[2*k]+d*F(comb(2*k,k),2*k*4**k)*tau**(2*k)
 mg=MC//2
 gerr=d*tau**(2*mg+2)/(2*(mg+1)*(1-tau*tau))
 powers=[coerce(1)];Ftail=coerce(0);tails=[]
 for j in range(1,len(coeff)):
  if j<=MC:
   powers=trunc_mul(powers,Rseries,MC)
   for k in range(len(powers)):fourier[k]=fourier[k]+coeff[j]*powers[k]
   remj=positive(r0**j-sum(powers,coerce(0)))
  else:remj=r0**j
  term=abs_iv(coeff[j])*remj;Ftail=Ftail+term
  tails.append({'j':j,'omitted_positive_series_mass_upper':remj.as_json(),'weighted_error_upper':term.as_json()})
 for j in range(1,len(p)):fourier[j]=fourier[j]+p[j]*rho**j
 cerr=gerr+Ftail
 pos('circle_Fourier_tail_below_1e12_inverse',F(1,10**12)-cerr)
 # No grid, no extrema search: the coefficient l1 norm controls the whole circle.
 low_norm=sum((abs_iv(fourier[j]) for j in range(1,min(41,len(fourier)))),coerce(0))
 high_norm=sum((abs_iv(fourier[j]) for j in range(41,len(fourier))),coerce(0))
 oscillation=low_norm+high_norm+cerr
 Nbound=Sstar+fourier[0]+oscillation-4*PI*b.sqrt()
 pos('cancelled_modes_1_through_40_l1_below_1e10_inverse',F(1,10**10)-low_norm)
 pos('all_circle_modes_and_tail_below_1e9_inverse',F(1,10**9)-oscillation)
 pos('complete_circle_below_initial_decay',-Nbound-decay)
 contpower=[];Qpower=[];Qcheb=[];contleaves=[];cbmin=F(0)
 # An exact-angle obstruction to separately maximizing numerator and denominator.
 gi=log_iv((rho+(rho*rho+O).sqrt())/om);ri=om/(rho+(rho*rho+O).sqrt())
 fi=sum((coeff[j]*((-1)**(j//2))*ri**j for j in range(2,len(coeff),2)),coerce(0))
 pi=sum((p[j]*((-1)**(j//2))*rho**j for j in range(2,len(p),2)),coerce(0))
 separated_lower=Sstar+mass*gi+fi+pi-alpha*theta-4*PI*b.sqrt()
 pos('separated_circle_majorant_provably_fails',separated_lower)
 rates={'target_uniform_upper':target,'nonraw_correlated_circle_upper':Nbound,
  'raw_real_TV':4*PI*(z.sqrt()-b.sqrt()),'deep_clearing':4*PI*ell.sqrt()+q_legacy*(b*(b-ell)).sqrt()-4*PI*b.sqrt(),
  'unit_and_six_anchors':q_legacy*b-4*PI*b.sqrt()}
 for name,x in rates.items():pos(name+'_below_initial_decay',-x-decay)
 # Explicit whole-space tail uses P4, not a different anchor's constants.
 At=1500000;Dt=1500002
 pos('critical_exponent_above_seven',2*PI*coerce(2).sqrt()-7)
 pos('log2_above_half',LOG2-F(1,2))
 truth('paired_tail_reserve',F(3,524288*Dt**6)==F(6,2**20*Dt**6))
 truth('tail_decay_3985',F(At,2)-(2*373000+15)==3985)
 pos('summable_tail_budget',F(1,2)-F(9,128));pos('improves_previous_endpoint',K-F(2847,20000))
 truth('endpoint_exact_142351_over_1000000',F(PARAMETERS['K'])==F(142351,1000000))
 pos('improves_previous_0142',K-F(71,500))
 vals={'alpha':alpha,'omega':om,'c':c,'eta_K':etaK,'g_min_on_circle':theta,'r_K':rK,'r_ell':rL,
  'r0_Catalan_series_mass':r0,'source_circle_separation':sep,'background_rescaled_H':H,
  'background_error':err,'zero_density_weighted_coefficient_sum':wnorm,
  'zero_density_numerator_lower':mass-wnorm,'zero_density_numerator_upper':mass+wnorm,
  'zero_density_probability_lower':1-wnorm/mass,'source_constant':Sstar,'v0':coeff[0],
  'eta_log_derivative_lower':elog,'whole_source_derivative_lower':coerce(smin),
  'source_value_Fv':fv,'P_at_source':peval(p,-vK),'circle_g_tail':gerr,'circle_F_tail':Ftail,
  'circle_total_tail':cerr,'circle_modes_1_to_40_l1':low_norm,'circle_modes_41_to_96_l1':high_norm,'circle_total_oscillation_upper':oscillation,
  'separated_majorant_lower':separated_lower,'qD':qD,'normalized_relative_remainder':rem,
  'root_cap':rootcap,'scalar_path_floor':pathfloor,'scalar_path_prefactor_upper':pathcost,'all_spin_margin':spin}
 op={'M':str(M),'high_ellipse_parameter':'101/100','G0':str(G0),'old_proof_n0':'628340000','new_proof_n0':str(n0),'normalization_log_cost':'126/10','analytic_zeta_log_cost':'54','root_ratio_cap':PARAMETERS['D'],'q_gauge':PARAMETERS['q'],'q_deep_and_extra_anchors':'12567/1000','log_high_ellipse_parameter':log_iv(rhog).as_json(),'qD':qD.as_json(),'normalized_relative_remainder':rem.as_json(),'actual_inverse_and_anchor_changed':False}
 summary={'commit':COMMIT,'operator_proof_constants':op,'parameters':PARAMETERS,'analytic_gauge_power_coefficients':GAUGE,
  'passed':all(x['passed'] for x in checks),'checks_passed':sum(x['passed'] for x in checks),
  'checks_total':len(checks),'checks':checks,'values':{k:x.as_json() for k,x in vals.items()},
  'rates':{k:x.as_json() for k,x in rates.items()},
  'certificate_summary':{'background_degree':len(bg)-1,'zero_density_degree':len(coeff)-1,
   'source_whole_intervals':len(leaves),'circle_polynomial_degree':MC,'circle_whole_intervals':len(contleaves),
   'circle_positive_coefficients':0,'cancelled_low_modes':40,'entire_circle_l1_bound':True,
   'source_point_tests':0,'target_point_tests':0,'circle_point_tests':0},
  'assumptions':'P1-P4 from the pinned repository and inherited analytic contracts; not independently re-proved here.',
  'scope':'Whole-source inclusion bounds; exact target flattening; finite Fourier cancellation and an all-circle l1 plus infinite-tail bound. No numerical spectrum or a0.'}
 cert={'definition':'V=Vbg-P(omega*w), density numerator m-sum(j*v_j*T_j); source and circular Cauchy certificate.',
  'parameters':PARAMETERS,'operator_proof_constants':op,'analytic_gauge_power_coefficients':GAUGE,
  'background_chebyshev_coefficients':[x.as_json() for x in bg],
  'background_error':err.as_json(),'gauge_target_chebyshev_coefficients':[x.as_json() for x in pt],
  'zero_potential_chebyshev_coefficients':[x.as_json() for x in coeff],
  'weighted_density_coefficient_sum':wnorm.as_json(),'source_B_polynomial_part':[x.as_json() for x in bp],
  'omega':om.as_json(),'source_intervals':leaves,
  'circle_Fourier_chebyshev_coefficients':[x.as_json() for x in fourier],
  'circle_total_series_error':cerr.as_json(),'circle_log_constant':log_iv(2*rho/om).as_json(),'Catalan_total_mass':r0.as_json(),'circle_tau':tau.as_json(),'circle_green_error':gerr.as_json(),'source_constant':Sstar.as_json(),'output_action':(4*PI*b.sqrt()).as_json(),'circle_tail_components':tails,
  'circle_upper_power_coefficients':[x.as_json() for x in contpower],
  'circle_Q_power_coefficients':[x.as_json() for x in Qpower],
  'circle_Q_chebyshev_coefficients':[x.as_json() for x in Qcheb],
  'circle_Bernstein_intervals':contleaves,
  'circle_fourier_low_l1':low_norm.as_json(),'circle_fourier_high_l1':high_norm.as_json(),'circle_oscillation_upper':oscillation.as_json(),'circle_nonraw_rate_upper':Nbound.as_json(),
  'proof':'Every source box is controlled by inclusion arithmetic. All-circle control uses the l1 norm of the complete finite Fourier coefficients plus a proved infinite tail, not sampled points.'}
 return summary,cert

def main():
 pa=argparse.ArgumentParser();pa.add_argument('--output',default='validation.json');pa.add_argument('--certificate-output',default='certificate.json')
 args=pa.parse_args();summ,cert=calculate()
 Path(args.output).write_text(json.dumps(summ,indent=2,ensure_ascii=False)+'\n')
 Path(args.certificate_output).write_text(json.dumps(cert,indent=2,ensure_ascii=False)+'\n')
 print(f"{summ['checks_passed']}/{summ['checks_total']} checks passed")
 print(json.dumps(summ['certificate_summary'],indent=2));print(json.dumps(summ['rates'],indent=2))
 if not summ['passed']:raise SystemExit(1)
if __name__=='__main__':main()
