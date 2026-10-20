"""Pending-only continuation with a global radial mean-value enclosure.

This driver imports upper-measure-cover-fast.py read-only and first tries its
centered enclosure.  On failure it bounds radial variation AFTER summing all
weighted shape derivatives.  The candidate, independent strength box, target,
positive denominator, and centered angular enclosure are unchanged.

DERIVATION.  Write q=r^2, y=1-v, p=(1+r)^2/(2*r), and
 F(r,v)=p(r)*sum_i u_i*L(A_i(r,v),y), L(A,y)=log(1+A*y)/y,
with the continuous value L(A,0)=A.  Here A_i=D_i/B_i, B_i=W_i(q)^2,
 D_i=-4*(1+v)*sum_(m<n) w_m*w_n*q^(m+n)*U_(n-m-1)(v)^2.
For every fixed allowed strength vector u and angle v,
 F_r=sum_i u_i*(p'*L_i+p*(A_i)_r/(1+A_i*y)),
 (A_i)_r=(D_i)_r/B_i-A_i*(B_i)_r/B_i.
All terms in F_r are summed as full intervals BEFORE taking an absolute bound.
Consequently, on a rectangle I_r x I_v, with midpoint rc and radius hr,
 F(r,v)<=Upper F(rc,I_v)+hr*Upper abs(F_r(I_r,I_v)).
The first term is the unchanged centered angular enclosure.  Each derivative
step requires B_i>0 and 1+A_i*y>0 over the entire box; otherwise this method
declines and the ordinary centered/legacy enclosure or subdivision is used.
L_i uses the full accepted log_divided interval, not an upper-only value,
because p'=(1-r^(-2))/2 is negative on this domain.

INFINITE TAIL.  Set Pk=sum_(j<=N)|w_j|*j^k*q^j and let Tk bound the same
sum over j>N.  With z=hi^2/R, m=N+1 and the accepted Cauchy majorant M,
 T0=M*z^m/(1-z),
 T3=M*m^3*z^m*(1+4*z+z^2)/(1-z)^4.
Indeed (m+s)^3<=m^3*(s+1)^3 and the displayed generating function sums
(s+1)^3*z^s.  Differentiating the omitted Fourier pairs gives the uniform
radial error
 Er=16/lo*(P0*T3+P3*T0+T0*T3).
This uses |U_(n-m-1)|<=n-m, 1+v<=2, and
 (m+n)*(m-n)^2=m^3+n^3-m^2*n-m*n^2<=m^3+n^3.
Mixed retained/tail pairs contribute at most P0*T3+P3*T0.  Unordered
tail/tail pairs give T0*T3-T1*T2<=T0*T3.  The finite derivative is exactly
 -8*r*(1+v)*sum_d c_d'(q)*U_(d-1)(v)^2,
where c_d'(q) is already enclosed by the frozen centered driver.  The original
undifferentiated omitted bound is retained in A_i without modification.

REAL DENOMINATOR.  For e=E4(q), d=Delta(q), t=e^3-J*d,
 w=t^2+B^2*d^2, B_i=w^2,
 wr=2*t*(3*e^2*er-J*dr)+2*B^2*d*dr, (B_i)_r=2*w*wr.
The accepted separate Cauchy majorants are Me and Md=4*R.  With
 t1=(N+1)*z^(N+1)/(1-z)^2, the symmetric derivative-tail radii are
 2*Me*t1/lo and 2*Md*t1/lo, added to the exact finite derivatives of e,d.
Every infinite-series error is therefore retained in the global derivative.

All arithmetic is Arb.  Only pending rectangles are processed.  Previous
accepted streams are hashed as bytes, never replayed.  Provenance paths are
filenames relative to the common metadata directory.  A prior producer must
be terminal before a continuation is launched.
"""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
CENTERED_DRIVER=Path(__file__).with_name('upper-measure-cover-fast.py')
spec=importlib.util.spec_from_file_location('measure_centered_enclosure',CENTERED_DRIVER)
centered=importlib.util.module_from_spec(spec)
spec.loader.exec_module(centered)
old,a,SOURCE=centered.old,centered.a,centered.SOURCE
sha256=centered.sha256


class Enclosure(centered.Enclosure):
    @lru_cache(maxsize=10000)
    def radial_derivative(self,lo,hi):
        r=a(lo).union(a(hi))
        q=a(lo*lo).union(a(hi*hi))
        R=a(Q(str(old.R)))
        z=a(hi*hi)/R
        t0=z**(old.N+1)/(1-z)
        t1=(old.N+1)*z**(old.N+1)/(1-z)**2
        t3=(old.N+1)**3*z**(old.N+1)*(1+4*z+z*z)/(1-z)**4
        me=1+480*R*(1+4*R+R*R)/(1-R)**4
        md=4*R
        e=old.horner(self.ecoef,q)+old.arb(0,(me*t0).upper())
        d=old.horner(self.dcoef,q)+old.arb(0,(md*t0).upper())
        er=2*r*old.horner([k*self.ecoef[k] for k in range(1,old.N+1)],q)
        dr=2*r*old.horner([k*self.dcoef[k] for k in range(1,old.N+1)],q)
        er+=old.arb(0,(2*me*t1/a(lo)).upper())
        dr+=old.arb(0,(2*md*t1/a(lo)).upper())
        out=[]
        for (J,B,_),coeff,majorant in zip(self.shapes,self.cert.coeff,self.cert.majorant):
            t=e**3-J*d
            w=t*t+B*B*d*d
            wr=2*t*(3*e*e*er-J*dr)+2*B*B*d*dr
            denominator_derivative=2*w*wr
            p0=old.horner([abs(c) for c in coeff],q)
            p3=old.horner([abs(c)*k**3 for k,c in enumerate(coeff)],q)
            tail0,tail3=majorant*t0,majorant*t3
            omitted_derivative=16/a(lo)*(p0*tail3+p3*tail0+tail0*tail3)
            out.append((denominator_derivative,omitted_derivative.upper()))
        return out

    def global_radial(self,rect,detail=False):
        lo,hi,va,vb=rect
        r=a(lo).union(a(hi))
        factor,_,data,qdelta=self.radial(lo,hi)
        v,vmid,vdelta,point,square,mixed=self.angular(va,vb)
        y=a(1-vb).union(a(1-va))
        pprime=(1-1/(r*r))/2
        gradient=a(0)
        for (cmid,deriv,omitted,denominator),(br,drtail),strength in zip(
                data,self.radial_derivative(lo,hi),self.cert.strength):
            if not denominator>0:
                return old.arb('nan')
            t0=(1+vmid)*sum((c*u for c,u in zip(cmid,point)),a(0))
            tq=(1+v)*sum((c*u for c,u in zip(deriv,square)),a(0))
            tv=sum((c*u for c,u in zip(cmid,mixed)),a(0))
            divided=-4*(t0+qdelta*tq+vdelta*tv)+old.arb(0,omitted)
            divided_r=-8*r*tq+old.arb(0,drtail)
            ratio=divided/denominator
            argument=1+ratio*y
            if not argument>0:
                return old.arb('nan')
            ratio_r=divided_r/denominator-ratio*br/denominator
            ld=old.log_divided(ratio,y)
            if not ld.is_finite():
                return old.arb('nan')
            gradient+=strength*(pprime*ld+factor*ratio_r/argument)
        midpoint=(lo+hi)/2
        middle=self.evaluate((midpoint,midpoint,va,vb))
        if not(middle.is_finite() and gradient.is_finite()):
            return old.arb('nan')
        bound=middle+a((hi-lo)/2)*abs(gradient).upper()
        if detail:
            return bound,gradient,middle
        return bound


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resume-from',type=Path,required=True)
    parser.add_argument('--shape',type=Path,required=True)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--limit',type=int,default=300000)
    parser.add_argument('--radial-balance',type=Q,default=Q(1,16))
    parser.add_argument('--probe-indices',help='Comma-separated pending indices; no cover is written.')
    args=parser.parse_args()
    previous_bytes=args.resume_from.read_bytes()
    previous=json.loads(previous_bytes)
    shape_data=json.loads(args.shape.read_text())
    assert not previous['complete'] and previous['mode']=='primary'
    assert previous['shape']==shape_data['shape']
    assert previous['bound']=='511/250'
    assert previous['radial_domain']==['0','1/128']
    assert previous['prefix_domain']==['0','1/10000']
    assert previous['strength_relative_uncertainty']=='1/1000'
    assert previous['source_sha256']==sha256(SOURCE)
    assert previous['shape_sha256']==sha256(args.shape)
    assert previous['precision_bits']==160 and previous['series_degree']==24
    assert previous['Cauchy_radius']=='1/1000'
    shapes=[(int(row['J']),int(row['B']),Q(row['n'])) for row in shape_data['shape']]
    assert all(J>=0 and B>0 and n>0 for J,B,n in shapes)
    cert=Enclosure(shapes,Q(1,1000))
    pending=[tuple(Q(x) for x in rect) for rect in previous['pending_rectangle']]
    if args.probe_indices is not None:
        report=[]
        for index in (int(x) for x in args.probe_indices.split(',')):
            rect=pending[index]
            start=time.monotonic()
            ordinary=cert.evaluate(rect)
            global_result=cert.global_radial(rect,detail=True)
            if isinstance(global_result,tuple):
                improved,gradient,middle=global_result
            else:
                improved=global_result
                gradient=middle=old.arb('nan')
            report.append({'pending_index':index,'rectangle':[str(x) for x in rect],
                'centered_upper':str(ordinary.upper()),'radial_upper':str(improved.upper()),
                'gradient_interval':str(gradient),'radial_midpoint_upper':str(middle.upper()),
                'centered_pass':bool(ordinary.is_finite() and ordinary<a(Q(511,250))),
                'radial_pass':bool(improved.is_finite() and improved<a(Q(511,250))),
                'seconds':time.monotonic()-start})
        print(json.dumps({'probe_only':True,'prior_metadata_sha256':hashlib.sha256(previous_bytes).hexdigest(),
            'driver_sha256':sha256(Path(__file__)),'centered_driver_sha256':sha256(CENTERED_DRIVER),
            'source_sha256':sha256(SOURCE),'result':report},indent=2))
        return
    assert args.output is not None and args.output.resolve()!=args.resume_from.resolve()
    assert args.output.resolve().parent==args.resume_from.resolve().parent
    assert args.limit>0 and args.radial_balance>0
    assert not args.output.exists(), 'Use a new output segment.'
    stream_path=args.output.with_suffix('.rectangle.jsonl.gz')
    assert not stream_path.exists()
    parent_stream=args.resume_from.with_suffix('.rectangle.jsonl.gz')
    inherited_hash=hashlib.sha256()
    with gzip.open(parent_stream,'rb') as stream:
        while block:=stream.read(1024*1024):
            inherited_hash.update(block)
    assert inherited_hash.hexdigest()==previous['rectangle_sha256']
    assert args.resume_from.read_bytes()==previous_bytes, 'Prior metadata changed while starting.'
    segments=previous.get('prior_cover_segment',[])+[{
        'metadata_path':args.resume_from.name,'metadata_sha256':hashlib.sha256(previous_bytes).hexdigest(),
        'rectangle_path':parent_stream.name,'rectangle_sha256':inherited_hash.hexdigest(),
        'driver_sha256':previous['driver_sha256'],
        'scope':'Previously accepted leaves only; bounds not replayed.'}]
    domain_width=Q(1,128)-Q(1,10000)

    def split(rect):
        lo,hi,va,vb=rect
        if args.radial_balance*(hi-lo)/domain_width>vb-va:
            mid=(lo+hi)/2
            return [(lo,mid,va,vb),(mid,hi,va,vb)]
        mid=(va+vb)/2
        return [(lo,hi,va,mid),(lo,hi,mid,vb)]

    started=last=time.monotonic()
    tried,passed=previous['tried'],previous['passed']
    initial_tried,initial_passed=tried,passed
    maximum=old.arb(previous['maximum_upper'])
    maxrect=tuple(Q(x) for x in previous['maximum_rectangle'])
    digest=hashlib.sha256()
    method_count={'centered':0,'global_radial':0,'legacy':0}
    with gzip.open(stream_path,'wt') as stream:
        while pending and tried<initial_tried+args.limit:
            rect=pending.pop()
            value=cert.evaluate(rect)
            method='centered'
            tried+=1
            if not(value.is_finite() and value<a(Q(511,250))):
                alternate=cert.global_radial(rect)
                if alternate.is_finite() and alternate<a(Q(511,250)):
                    value,method=alternate,'global_radial'
                else:
                    alternate=cert.evaluate(rect,legacy=True)
                    if alternate.is_finite() and alternate<a(Q(511,250)):
                        value,method=alternate,'legacy'
            if value.is_finite() and value<a(Q(511,250)):
                passed+=1
                method_count[method]+=1
                if value.upper()>maximum:
                    maximum,maxrect=value.upper(),rect
                line=json.dumps([str(x) for x in rect]+[str(value.upper()),method])+'\n'
                stream.write(line)
                digest.update(line.encode())
            else:
                pending.extend(split(rect))
            now=time.monotonic()
            if now-last>15:
                print(json.dumps({'tried':tried,'passed':passed,'pending':len(pending),
                    'segment_tried':tried-initial_tried,'method_count':method_count,
                    'seconds':now-started}),flush=True)
                last=now
    result={key:previous[key] for key in (
        'mode','shape','strength_relative_uncertainty','radial_domain','angular_cosine_domain',
        'bound','prefix_bound','prefix_domain','shape_sha256','precision_bits','series_degree','Cauchy_radius')}
    result.update({'complete':not pending,'tried':tried,'passed':passed,'pending':len(pending),
        'pending_rectangle':[[str(x) for x in rect] for rect in pending],
        'maximum_upper':str(maximum),'maximum_rectangle':[str(x) for x in maxrect],
        'rectangle_sha256':digest.hexdigest(),'source_sha256':sha256(SOURCE),
        'driver_sha256':sha256(Path(__file__)),'centered_driver_sha256':sha256(CENTERED_DRIVER),
        'base_driver_sha256':sha256(centered.BASE_DRIVER),
        'producer_history':previous.get('producer_history',[])+[previous['driver_sha256']],
        'prior_cover_segment':segments,'prior_cover_segment_path_base':'metadata_directory',
        'segment_tried':tried-initial_tried,'segment_passed':passed-initial_passed,
        'segment_method_count':method_count,'radial_balance':str(args.radial_balance),
        'real_denominator':'sum of squares with separate E4 and D Cauchy tails and derivative tails',
        'finite_numerator':'frozen centered enclosure with optional global radial mean-value bound',
        'derivative_tail':'moment3 bound 16/r_min*(P0*T3+P3*T0+T0*T3)',
        'seconds':previous['seconds']+time.monotonic()-started})
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)
    if pending:
        raise SystemExit(2)


if __name__=='__main__':
    main()
