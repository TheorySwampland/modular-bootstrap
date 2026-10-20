"""New base-measure scalar and complete negative-vacuum certificate.

All enclosures use Arb.  The vacuum envelope is a continuous-cell proof, using
the quasiconvexity of each real H polynomial and the monotonicity of the elliptic
correction g.  No whole-real P or M+ inequality is evaluated or assumed.
Angular certificates are separate required inputs to the exclusion theorem.
"""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import time

from flint import arb, ctx


def a(x):
    if isinstance(x, Q):
        return arb(x.numerator) / x.denominator
    return arb(x)


def agm(z):
    arithmetic, geometric = a(1), (1-z).sqrt()
    for _ in range(24):
        arithmetic, geometric = ((arithmetic+geometric)/2,
                                 (arithmetic*geometric).sqrt())
    return arithmetic.union(geometric)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shape', type=Path, required=True)
    parser.add_argument('--v-lower', type=Q, required=True)
    parser.add_argument('--v-upper', type=Q, required=True)
    parser.add_argument('--envelope-gap', type=Q, default=Q(1,1000))
    parser.add_argument('--primary-r-upper', type=Q, default=Q(1,128))
    parser.add_argument('--mu-upper', type=Q)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--limit', type=int, default=100000)
    args = parser.parse_args()
    ctx.prec = 256
    started = time.monotonic()
    shape_data = json.loads(args.shape.read_text())
    shape = [(Q(row['J']),Q(row['B']),Q(row['n'])) for row in shape_data['shape']]
    assert all(J>=0 and B>0 and n>0 for J,B,n in shape)
    mass = sum((n for _,_,n in shape), Q(0))
    N, r = a(mass), a(Q(1,8)+3*mass)
    log2 = a(2).log()

    def stationary(z):
        s = z*(1-z)
        j = 256*(1-s)**3/s**2
        f = sum((a(n)*((2+s)*j*(a(J)-j)/
                       ((1-s)*((a(J)-j)**2+a(B)**2))-1)
                 for J,B,n in shape),a(0))
        return a(1)/12+(1-2*z)*(1-24*f)/(24*agm(z)**2)

    lo, hi = args.v_lower, args.v_upper
    assert Q(1,2)<lo<hi<1
    assert stationary(a(lo))>0 and stationary(a(hi))<0
    while hi-lo>Q(1,10**35):
        mid=(lo+hi)/2
        value=stationary(a(mid))
        if value>0:
            lo=mid
        elif value<0:
            hi=mid
        else:
            raise ArithmeticError('Increase precision for an undecidable midpoint.')
    v=a(lo).union(a(hi))
    av,aw=agm(v),agm(1-v)
    ratio=av/aw
    assert a(Q(1,2))<ratio<1
    mu=(1+ratio**2)/12
    mu_upper=args.mu_upper
    if mu_upper is None:
        mu_upper=Q(math.ceil(float(mu.mid())*10**8)+1,10**8)
    assert mu<a(mu_upper)
    vacuum_nome=(-arb.pi()*ratio).exp()
    primary_nome=(-arb.pi()/ratio).exp()
    assert primary_nome<a(args.primary_r_upper)
    mixing=v*(1-v)/(4*(v*(1-v)+2))
    assert 0<mixing<a(Q(1,85))
    H_reflect=1-v/aw**2
    scalar_margin=mu-r*H_reflect
    assert scalar_margin>0
    # Diagnostic only: the root identity can certify that the old class is left.
    reflected_P=(2-3*v+2*av**2-72*v*N)/(1-v)

    def real_h(s,J,B):
        return ((1-s)**3-J*s*s/256)**2+B*B*s**4/65536

    def phase(z):
        s=z*(1-z)
        j=256*(1-s)**3/s**2
        return (-(256*s).log()/12+arb.pi()*agm(z)/agm(1-z)/6+
                sum((a(n)*(((j-a(J))**2+a(B)**2).log()-2*s.log())
                     for J,B,n in shape),a(0)))

    vacuum_phase=phase(v)
    # A rational upper endpoint covers the unknown root, with negligible excess.
    denominator=10**12
    envelope_upper=Q((hi.numerator*denominator+hi.denominator-1)//hi.denominator,
                     denominator)
    assert v<a(envelope_upper) and envelope_upper<1

    @lru_cache(maxsize=None)
    def g(z):
        if z==0:
            return a(0)
        zz=a(z)
        return (16/zz).log()-arb.pi()*agm(zz)/agm(1-zz)

    def envelope_cell(l,u):
        sl,su=l*(1-l),u*(1-u)
        smin=min(sl,su)
        smax=Q(1,4) if l<=Q(1,2)<=u else max(sl,su)
        out=-(a(Q(1,12))+6*N)*(1-a(u)).log()-g(l)/6+16*N*log2
        for J,B,n in shape:
            # H is quasiconvex on [0,1/4], so its true maximum is at an endpoint.
            hmax=max(real_h(smin,J,B),real_h(smax,J,B))
            assert hmax>0
            out+=a(n)*a(hmax).log()
        return out

    pending=[(Q(0),envelope_upper)]
    leaves=[]
    tried=0
    maximum=a(-1000)
    while pending and tried<args.limit:
        l,u=pending.pop()
        upper=envelope_cell(l,u)
        tried+=1
        if upper<a(vacuum_phase.lower())-a(args.envelope_gap):
            leaves.append([str(l),str(u),str(upper.upper())])
            maximum=maximum.max(upper.upper())
        else:
            mid=(l+u)/2
            pending.extend([(l,mid),(mid,u)])
    complete=not pending
    result={
        'status':'PASS' if complete else 'PENDING_ENVELOPE',
        'scope':__doc__.strip(),
        'shape':shape_data['shape'],'total_strength':str(mass),
        'vacuum_root_bracket':[str(lo),str(hi)],
        'stationary_endpoint_value':[str(stationary(a(lo))),str(stationary(a(hi)))],
        'reflected_coefficient':str(mu),'rational_upper':str(mu_upper),
        'rational_upper_decimal':f'{float(mu_upper):.8f}',
        'vacuum_nome':str(vacuum_nome),'primary_nome':str(primary_nome),
        'vacuum_contour_height':str(ratio),
        'primary_reflected_contour_height':str(1/ratio),
        'primary_radial_upper_required':str(args.primary_r_upper),
        'mixing_G0_at_vacuum':str(mixing),
        'reflected_H':str(H_reflect),'scalar_mass_margin':str(scalar_margin),
        'P_at_reflected_root_diagnostic':str(reflected_P),
        'old_P_positive_class_violation_certified':bool(reflected_P<0),
        'vacuum_saddle_phase':str(vacuum_phase),
        'negative_vacuum_envelope':{
            'complete':complete,'domain':['0',str(envelope_upper)],
            'requested_gap':str(args.envelope_gap),'maximum_upper':str(maximum),
            'proved_gap_lower':str((vacuum_phase-maximum).lower()),
            'tried':tried,'passed':len(leaves),'pending':len(pending),
            'cell':leaves,'pending_cell':[[str(x) for x in t] for t in pending],
            'endpoint_extension_at_zero':str(16*N*log2),
            'method':'Quasiconvex H endpoint maximum; increasing g uses left endpoint.'},
        'proof_dependency':'real-phase-relaxation.md; upper-relaxed-interface.md',
        'whole_real_P_condition_used':False,
        'whole_real_Mplus_condition_used':False,
        'angular_cover_performed':False,
        'global_angular_certificate_still_required':True,
        'precision_bits':ctx.prec,'AGM_steps':24,
        'shape_sha256':hashlib.sha256(args.shape.read_bytes()).hexdigest(),
        'driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'seconds':time.monotonic()-started,
    }
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:value for key,value in result.items()
                     if key not in ['shape','negative_vacuum_envelope']},indent=2))
    print(json.dumps({key:value for key,value in result['negative_vacuum_envelope'].items()
                     if key not in ['cell','pending_cell']},indent=2))
    if not complete:
        raise SystemExit(2)


if __name__=='__main__':
    main()
