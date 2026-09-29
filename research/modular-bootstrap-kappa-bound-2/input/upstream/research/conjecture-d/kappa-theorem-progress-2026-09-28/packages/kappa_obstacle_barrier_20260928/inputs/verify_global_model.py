#!/usr/bin/env python3
"""Strict constants for the saturated Dirichlet GLOBAL source model.
The globality follows from the Abel/shape-derivative proof in global_model.md.
These constants are NOT universal spectral upper bounds and are NOT, by
 themselves, existence certificates. No quadrature, mesh, or float decisions.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json
from interval_arithmetic import IV,PI,coerce,SCALE
from elliptic_series import KE,MU_LO,MU_HI,ORDER

def atan_small(x,n=60):
    x=coerce(x)
    if x.lo<0 or x.hi>=coerce(1).lo:raise ValueError('Requires 0<=x<1')
    # Endpoints evaluated separately to retain monotonicity and alternating remainder.
    def endpoint(a):
        a=coerce(a);val=coerce(0)
        for j in range(n):val=val+(-1)**j*a**(2*j+1)/(2*j+1)
        rem=a**(2*n+1)/(2*n+1)
        return val+(IV(0,rem.hi) if n%2==0 else IV(-rem.hi,0))
    lo=endpoint(F(x.lo,SCALE));hi=endpoint(F(x.hi,SCALE))
    return IV(lo.lo,hi.hi)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',default='global_model_validation.json');args=ap.parse_args()
    ml=coerce(F(MU_LO));mh=coerce(F(MU_HI));mi=IV(ml.lo,mh.hi)
    Kl,El,_,_=KE(ml);Kh,Eh,_,_=KE(mh);K,E,tk,te=KE(mi)
    qold=coerce(F('12.567'));qnew=coerce(F('12.56656'))
    shape=mi*(1-mi)/(E*E)
    old=(4*PI/qold)**2*shape;new=(4*PI/qnew)**2*shape
    optbeta=new/(1-mi)
    beta=coerce(F('.3561546'));s=coerce(F('.142351'));x=coerce(F('.14235'))
    _,Es,_,_=KE(1-s/beta)
    flux=4*PI*(beta-s).sqrt()-qnew*beta*Es
    # Abel theorem gives a positive bound on the WHOLE source [ell,x], not only x.
    lower=2*flux/PI*atan_small(((s-x)/x).sqrt())
    checks=[]
    def pos(name,v):
        v=coerce(v);checks.append({'name':name,'passed':v.lo>0,'margin':v.as_json()})
    pos('root_lower_positive',ml);pos('root_upper_below_one',1-mh)
    pos('critical_equation_positive_at_lower',(1-ml)*Kl-ml*El)
    pos('critical_equation_negative_at_upper',-((1-mh)*Kh-mh*Eh))
    pos('elliptic_second_kind_positive',E)
    pos('new_gauge_smaller_than_legacy',qold-qnew)
    pos('finite_endpoint_exceeds_OLD_model_critical_value',x-old)
    pos('finite_endpoint_below_NEW_model_critical_value',new-x)
    pos('NEW_model_critical_below_0142351665',F('.142351665')-new)
    pos('new_fixed_saturated_flux_positive',flux)
    pos('Abel_uniform_source_margin_positive',lower)
    result={'passed':all(c['passed'] for c in checks),'checks_passed':sum(c['passed'] for c in checks),'checks_total':len(checks),
       'checks':checks,'critical_m':mi.as_json(),'K_saturated_global_q_old':old.as_json(),
       'K_saturated_global_q_new':new.as_json(),'optimal_beta_q_new':optbeta.as_json(),
       'K_saturated_global_ideal_q_four_pi':shape.as_json(),
       'fixed_geometry_flux':flux.as_json(),'fixed_geometry_Abel_uniform_margin':lower.as_json(),
       'uniform_source_interval':['7/100','2847/20000'],
       'elliptic_series_order':ORDER,'elliptic_parameter_not_modulus':True,
       'scope':'Global necessary and sufficient source threshold ONLY within the stated saturated Dirichlet family, proved analytically by Abel identity. Not a spectral upper bound, not optimality of all finite charts, not an existence bridge.'}
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print(f"{result['checks_passed']}/{result['checks_total']} global-model constant checks passed")
    print(json.dumps({k:result[k] for k in ['K_saturated_global_q_old','K_saturated_global_q_new','optimal_beta_q_new','fixed_geometry_flux','fixed_geometry_Abel_uniform_margin']},indent=2))
    if not result['passed']:raise SystemExit(1)
if __name__=='__main__':main()
