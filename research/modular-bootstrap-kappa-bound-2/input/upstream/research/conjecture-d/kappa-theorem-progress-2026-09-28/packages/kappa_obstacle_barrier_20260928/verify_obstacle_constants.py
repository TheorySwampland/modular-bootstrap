#!/usr/bin/env python3
"""Constants for the strict harmonic-envelope obstacle theorem.
The all-support theorem is analytic, not checked on a source/support grid.
These constants are NOT universal spectral upper bounds.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json
from interval_arithmetic import IV,PI,coerce,SCALE
from elliptic_series import KE,MU_LO,MU_HI,ORDER
from verify import PARAMETERS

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
    ap=argparse.ArgumentParser();ap.add_argument('--output',default='obstacle_validation.json');args=ap.parse_args()
    ml=coerce(F(MU_LO));mh=coerce(F(MU_HI));mi=IV(ml.lo,mh.hi)
    Kl,El,_,_=KE(ml);Kh,Eh,_,_=KE(mh);K,E,tk,te=KE(mi)
    q=coerce(F(PARAMETERS['q']));shape=mi*(1-mi)/(E*E)
    critical=(4*PI/q)**2*shape
    old=(4*PI/coerce(F('12.567')))**2*shape
    q_needed=4*PI*(shape/coerce(F('0.15'))).sqrt()
    beta,s,x=[coerce(F(PARAMETERS[k])) for k in ('beta','s','K')]
    _,Es,_,_=KE(1-s/beta)
    flux=4*PI*(beta-s).sqrt()-q*beta*Es
    margin=2*flux/PI*atan_small(((s-x)/x).sqrt())
    checks=[]
    def pos(name,v):
        v=coerce(v);checks.append({'name':name,'passed':v.lo>0,'margin':v.as_json()})
    pos('root_lower_positive',ml);pos('root_upper_below_one',1-mh)
    pos('critical_equation_positive_at_lower',(1-ml)*Kl-ml*El)
    pos('critical_equation_negative_at_upper',-((1-mh)*Kh-mh*Eh))
    pos('elliptic_E_positive',E)
    pos('new_finite_lower_bound_improves_previous',x-F('0.14235'))
    pos('finite_certificate_strictly_below_envelope_obstruction',critical-x)
    pos('q_gauge_above_four_pi',q-4*PI)
    pos('fixed_q_obstruction_below_ideal_q_obstruction',shape-critical)
    pos('ideal_envelope_obstruction_below_015',F('0.15')-shape)
    pos('operator_q_required_for_015_below_four_pi',4*PI-q_needed)
    pos('new_fixed_target_start_below_contact_by_positive_flux',flux)
    pos('new_Abel_bound_positive_on_entire_compact_source',margin)
    pos('finite_target_gap_positive',s-x)
    vals={'critical_m':mi,'K_envelope_q_current':critical,'K_envelope_q_legacy':old,
          'K_envelope_ideal_q_four_pi':shape,'q_strictly_required_for_015':q_needed,
          'new_fixed_geometry_flux':flux,'new_fixed_geometry_Abel_margin':margin,
          'finite_lower_bound':x,'previous_lower_bound':coerce(F('0.14235'))}
    out={'passed':all(c['passed'] for c in checks),'checks_passed':sum(c['passed'] for c in checks),'checks_total':len(checks),'checks':checks,
         'values':{k:v.as_json() for k,v in vals.items()},'elliptic_series_order':ORDER,
         'elliptic_convention':'parameter m, not modulus',
         'uniform_source_interval':[PARAMETERS['ell'],PARAMETERS['K']],
         'scope':'Constants only. The normal jump, superharmonic majorant and arbitrary finite real compensation-support theorem are proved in obstacle_barrier.md. This is an upper bound on a stated strict harmonic-envelope certificate system, not on kappa-star or all modular spectra.'}
    Path(args.output).write_text(json.dumps(out,indent=2)+'\n')
    print(f"{out['checks_passed']}/{out['checks_total']} obstacle-constant checks passed")
    print(json.dumps(out['values'],indent=2))
    if not out['passed']:raise SystemExit(1)
if __name__=='__main__':main()
