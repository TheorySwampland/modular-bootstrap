"""Pending-only net cover with correlated derivatives of the total expression.

This separate driver imports upper-relaxed-cover.py read-only.  It first tries
the unchanged centered net enclosure, then an optional correlated mean-value
bound, then the unchanged legacy enclosure.  Accepted rectangles in preceding
segments are never re-evaluated.  There is no numerical work at module import.

TOTAL DERIVATIVE.  For fixed independently allowed positive strengths u_i,
 H(r,v)=sum_i u_i*(p(r)*L(A_i(r,v),1-v)-48), p=(1+r)^2/(2*r),
 L(A,y)=log(1+A*y)/y, L(A,0)=A.
Let B_i=W_i(q)^2, q=r^2, A_i=D_i/B_i.  The exact derivatives are
 H_r=sum_i u_i*[p'*L_i+p*(A_i)_r/(1+A_i*y)],
 H_v=p*sum_i u_i*[(A_i)_v/(1+A_i*y)+A_i^2*H2(A_i*y)],
 (A_i)_r=(D_i)_r/B_i-A_i*(B_i)_r/B_i, (A_i)_v=(D_i)_v/B_i,
 H2(z)=integral_0^1 t/(1+t*z)^2 dt
      =[log(1+z)-z/(1+z)]/z^2, H2(0)=1/2.
H2 is positive and decreasing for z>-1; its endpoint hull encloses an interval.
For |z|<1/8, a 32-degree exact rational Taylor polynomial is used, with remainder
<=|z|^33/(1-|z|).  Thus its removable zero causes no cancellation problem.
The full L interval is the accepted log_divided enclosure, not its upper end.
All weighted derivative terms are summed BEFORE taking any absolute bound.

For a rectangle with midpoint (rc,vc), radii hr,hv, valid alternatives are
 H<=Upper H(rc,vc)+hr*Upper|H_r|+hv*Upper|H_v|,
 H<=Upper H(rc,I_v)+hr*Upper|H_r|.
The midpoint values use the unchanged net enclosure; the second alternative
retains its angular interval bound.  Either inequality holds simultaneously
for every fixed allowed strength vector, so independent strength uncertainty
is preserved.  The constant -48 disappears only on differentiation and stays
inside every midpoint atom.  Each derivative application requires B_i>0 and
1+A_i*(1-v)>0 on the entire rectangle.  Failure declines this method, without
changing the centered/legacy fallback or any accepted rectangle.

FINITE NUMERATOR.  With c_d(q)=q^d sum_j w_j*w_(j+d)*q^(2*j),
 D=-4*(1+v)*sum_d c_d(q)*U_(d-1)(v)^2 plus the inherited omitted tail.
Write M_d(v)=U_(d-1)^2+2*(1+v)*U_(d-1)*U'_(d-1).  Then
 D_r=-8*r*(1+v)*sum_d c'_d(q)*U_(d-1)^2,
 D_v=-4*sum_d c_d(q)*M_d(v).
The latter finite sum is centered in q as
 sum c_d(q0)*M_d + (q-q0)*sum c'_d(I_q)*M_d,
so common radial dependence is also preserved inside the angular derivative.
The inherited centered angular data already enclose U and U' rigorously.

INFINITE DERIVATIVE TAIL.  Let Pk=sum_(j<=N)|w_j|j^k q^j, and let Tk bound
the complementary sum.  With z=hi^2/R, m=N+1, and Cauchy majorant M,
 T0=M*z^m/(1-z),
 T3=M*m^3*z^m*(1+4*z+z^2)/(1-z)^4,
 T4=M*m^4*z^m*(1+11*z+11*z^2+z^3)/(1-z)^5.
These follow from (m+s)^k<=m^k(s+1)^k and exact geometric generating functions.
Valid symmetric derivative-error radii are
 Er=16/r_min*(P0*T3+P3*T0+T0*T3),
 Ev=16/3*(P0*T4+P4*T0+T0*T4).
For Er use (j+k)(j-k)^2<=j^3+k^3.  For Ev use |U_(d-1)|<=d,
|U'_(d-1)|<=(d^3-d)/3, hence |M_d|<=(4*d^4-d^2)/3<=4*d^4/3,
and (j-k)^4<=j^4+k^4.  Mixed retained/tail pairs give P0*Tk+Pk*T0;
unordered tail/tail pairs are bounded by T0*Tk.  No derivative tail is omitted.

REAL DENOMINATOR.  With e=E4(q), d=Delta(q), t=e^3-J*d,
 w=t^2+B^2*d^2, B_i=w^2,
 wr=2*t*(3*e^2*er-J*dr)+2*B^2*d*dr, (B_i)_r=2*w*wr.
The existing separate E4 and Delta Cauchy errors are retained.  Their radial
derivatives add radii 2*Me*t1/r_min and 2*Md*t1/r_min, where Md=4*R,
t1=(N+1)*z^(N+1)/(1-z)^2, and Me is the accepted E4 majorant.

STOP AND PROVENANCE.  SIGINT, SIGTERM, or SIGUSR1 requests a graceful stop after
the current rectangle; the pending stack is then saved in the fresh segment.
--stop-file requests the same behavior when the named file exists.  No signal
is sent by this script.  Only a terminal previous segment may be resumed.
Metadata/streams are exclusively created; lineage paths are relative filenames.

Future continuation command, only after the prior segment terminates:
 uv run --with python-flint python <this-file> --resume-from <previous.json>
     --output <new.json> --limit 300000 --correlation both
Future local diagnostic (no cover), if separately authorized:
 uv run --with python-flint python <this-file> --resume-from <previous.json>
     --probe-indices=-1,-3
"""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import signal
import sys
import time

sys.dont_write_bytecode=True
RELAXED_DRIVER=Path(__file__).with_name('upper-relaxed-cover.py')
spec=importlib.util.spec_from_file_location('relaxed_net_enclosure',RELAXED_DRIVER)
relaxed=importlib.util.module_from_spec(spec)
spec.loader.exec_module(relaxed)
old,a,SOURCE=relaxed.old,relaxed.a,relaxed.SOURCE
sha256=relaxed.sha256


class Enclosure(relaxed.Enclosure):
    def __init__(self,shapes,uncertainty,precision=160):
        super().__init__(shapes,uncertainty,precision)
        self.h2_coefficient=[old.fmpq((-1)**k*(k+1),k+2) for k in range(33)]

    def h2_endpoint(self,z):
        if not 1+z>0:
            return old.arb('nan')
        if z.is_zero():
            return a(Q(1,2))
        rho=abs(z).upper()
        if rho<a(Q(1,8)):
            remainder=rho**33/(1-rho)
            return old.horner(self.h2_coefficient,z)+old.arb(0,remainder.upper())
        return (z.log1p()-z/(1+z))/(z*z)

    def h2(self,z):
        return self.h2_endpoint(z.lower()).union(self.h2_endpoint(z.upper()))

    @lru_cache(maxsize=10000)
    def derivative_radial(self,lo,hi):
        r=a(lo).union(a(hi))
        q=a(lo*lo).union(a(hi*hi))
        R=a(Q(str(old.R)))
        z=a(hi*hi)/R
        t0=z**(old.N+1)/(1-z)
        t1=(old.N+1)*z**(old.N+1)/(1-z)**2
        t3=(old.N+1)**3*z**(old.N+1)*(1+4*z+z*z)/(1-z)**4
        t4=(old.N+1)**4*z**(old.N+1)*(1+11*z+11*z*z+z**3)/(1-z)**5
        me=1+480*R*(1+4*R+R*R)/(1-R)**4
        md=4*R
        e=old.horner(self.ecoef,q)+old.arb(0,(me*t0).upper())
        d=old.horner(self.dcoef,q)+old.arb(0,(md*t0).upper())
        er=2*r*old.horner([k*self.ecoef[k] for k in range(1,old.N+1)],q)
        dr=2*r*old.horner([k*self.dcoef[k] for k in range(1,old.N+1)],q)
        er+=old.arb(0,(2*me*t1/a(lo)).upper())
        dr+=old.arb(0,(2*md*t1/a(lo)).upper())
        data=[]
        for (J,B,_),coeff,majorant in zip(self.shapes,self.cert.coeff,self.cert.majorant):
            t=e**3-J*d
            w=t*t+B*B*d*d
            wr=2*t*(3*e*e*er-J*dr)+2*B*B*d*dr
            br=2*w*wr
            p0=old.horner([abs(c) for c in coeff],q)
            p3=old.horner([abs(c)*k**3 for k,c in enumerate(coeff)],q)
            p4=old.horner([abs(c)*k**4 for k,c in enumerate(coeff)],q)
            tail0,tail3,tail4=majorant*t0,majorant*t3,majorant*t4
            omitted_r=16/a(lo)*(p0*tail3+p3*tail0+tail0*tail3)
            omitted_v=a(Q(16,3))*(p0*tail4+p4*tail0+tail0*tail4)
            data.append((br,omitted_r.upper(),omitted_v.upper()))
        return data

    def gradient(self,rect,angular=True):
        lo,hi,va,vb=rect
        r=a(lo).union(a(hi))
        factor,_,data,qdelta=self.radial(lo,hi)
        v,vmid,vdelta,point,square,mixed=self.angular(va,vb)
        y=a(1-vb).union(a(1-va))
        pprime=(1-1/(r*r))/2
        radial_sum=a(0)
        angular_sum=a(0)
        for (cmid,deriv,omitted,denominator),(br,tail_r,tail_v),strength in zip(
                data,self.derivative_radial(lo,hi),self.cert.strength):
            if not denominator>0:
                return None
            t0=(1+vmid)*sum((c*u for c,u in zip(cmid,point)),a(0))
            tq=(1+v)*sum((c*u for c,u in zip(deriv,square)),a(0))
            tv=sum((c*u for c,u in zip(cmid,mixed)),a(0))
            divided=-4*(t0+qdelta*tq+vdelta*tv)+old.arb(0,omitted)
            divided_r=-8*r*tq+old.arb(0,tail_r)
            ratio=divided/denominator
            argument=1+ratio*y
            if not argument>0:
                return None
            ratio_r=divided_r/denominator-ratio*br/denominator
            ld=old.log_divided(ratio,y)
            if not ld.is_finite():
                return None
            radial_sum+=strength*(pprime*ld+factor*ratio_r/argument)
            if angular:
                tvq=sum((c*u for c,u in zip(deriv,mixed)),a(0))
                divided_v=-4*(tv+qdelta*tvq)+old.arb(0,tail_v)
                ratio_v=divided_v/denominator
                h2=self.h2(ratio*y)
                if not h2.is_finite():
                    return None
                angular_sum+=strength*factor*(ratio_v/argument+ratio*ratio*h2)
        if not(radial_sum.is_finite() and angular_sum.is_finite()):
            return None
        return radial_sum,angular_sum

    def correlated(self,rect,mode='both',detail=False):
        gradient=self.gradient(rect,angular=mode!='radial')
        if gradient is None:
            return {'valid':False,'bound':old.arb('nan'),'method':'unavailable'} if detail else (old.arb('nan'),'unavailable')
        gr,gv=gradient
        lo,hi,va,vb=rect
        rc,vc=(lo+hi)/2,(va+vb)/2
        hr,hv=a((hi-lo)/2),a((vb-va)/2)
        radial_error=hr*abs(gr).upper()
        choices=[]
        if mode in ('radial','both'):
            center_angular=self.evaluate((rc,rc,va,vb))
            if center_angular.is_finite():
                choices.append(('total_radial',center_angular+radial_error))
        if mode in ('full','both'):
            center_point=self.evaluate((rc,rc,vc,vc))
            if center_point.is_finite():
                choices.append(('total_bivariate',center_point+radial_error+hv*abs(gv).upper()))
        choices=[(method,value) for method,value in choices if value.is_finite()]
        if not choices:
            return {'valid':False,'bound':old.arb('nan'),'method':'unavailable'} if detail else (old.arb('nan'),'unavailable')
        method,best=choices[0]
        for alternative,value in choices[1:]:
            if value.upper()<best.upper():
                method,best=alternative,value
        if detail:
            return {'valid':True,'bound':best,'method':method,'radial_gradient':gr,
                    'angular_gradient':gv,'choice':choices}
        return best,method


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resume-from',type=Path,required=True)
    parser.add_argument('--shape',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--limit',type=int,default=300000)
    parser.add_argument('--radial-balance',type=Q,default=Q(1,16))
    parser.add_argument('--correlation',choices=['radial','full','both'],default='both')
    parser.add_argument('--stop-file',type=Path)
    parser.add_argument('--probe-indices',help='Optional local diagnostic; no cover stream is created.')
    args=parser.parse_args()
    if args.limit<=0 or args.radial_balance<=0:
        parser.error('The node limit and radial balance must be positive.')
    stop={'requested':False,'signal':None}

    def request_stop(signum,frame):
        stop['requested']=True
        stop['signal']=signal.Signals(signum).name

    for name in ('SIGINT','SIGTERM','SIGUSR1'):
        if hasattr(signal,name):
            signal.signal(getattr(signal,name),request_stop)
    previous_bytes=args.resume_from.read_bytes()
    previous=json.loads(previous_bytes)
    assert previous['format']==relaxed.FORMAT and not previous['complete']
    assert previous['bound_type']=='net_sum_u_times_G_minus_48'
    assert previous['source_sha256']==sha256(SOURCE)
    assert previous['centered_driver_sha256']==sha256(relaxed.CENTERED_DRIVER)
    if 'relaxed_driver_sha256' in previous:
        assert previous['relaxed_driver_sha256']==sha256(RELAXED_DRIVER)
    shape_path=args.shape or args.resume_from.parent/previous['shape_path']
    shape_bytes=shape_path.read_bytes()
    shapes,canonical_shape=relaxed.normalize_shape(json.loads(shape_bytes))
    assert previous['shape']==canonical_shape
    assert previous['shape_sha256']==hashlib.sha256(shape_bytes).hexdigest()
    uncertainty=Q(previous['strength_relative_uncertainty'])
    bound=Q(previous['bound'])
    precision=previous['precision_bits']
    h,r_upper=Q(previous['prefix_domain'][1]),Q(previous['radial_domain'][1])
    assert 0<h<r_upper<=Q(1,128) and 0<=uncertainty<1
    cert=Enclosure(shapes,uncertainty,precision)
    assert bound>-48*cert.minimum_mass
    assert previous['minimum_total_strength']==str(cert.minimum_mass)
    assert previous['series_degree']==old.N and previous['Cauchy_radius']==str(old.R)
    pending=[tuple(Q(x) for x in rect) for rect in previous['pending_rectangle']]
    if args.probe_indices is not None:
        result=[]
        for index in (int(x) for x in args.probe_indices.split(',')):
            rect=pending[index]
            started=time.monotonic()
            ordinary=cert.evaluate(rect)
            alternative=cert.correlated(rect,args.correlation,detail=True)
            result.append({'pending_index':index,'rectangle':[str(x) for x in rect],
                'centered_upper':str(ordinary.upper()),'correlated_upper':str(alternative['bound'].upper()),
                'correlated_method':alternative['method'],
                'radial_gradient':str(alternative.get('radial_gradient')),
                'angular_gradient':str(alternative.get('angular_gradient')),
                'choice':[[method,str(value.upper())] for method,value in alternative.get('choice',[])],
                'centered_pass':bool(ordinary.is_finite() and ordinary<a(bound)),
                'correlated_pass':bool(alternative['bound'].is_finite() and alternative['bound']<a(bound)),
                'seconds':time.monotonic()-started})
        print(json.dumps({'probe_only':True,'result':result,
            'driver_sha256':sha256(Path(__file__)),'relaxed_driver_sha256':sha256(RELAXED_DRIVER),
            'prior_metadata_sha256':hashlib.sha256(previous_bytes).hexdigest()},indent=2))
        return
    if args.output is None:
        parser.error('--output is required outside probe mode.')
    assert args.output.resolve().parent==args.resume_from.resolve().parent
    stream_path=args.output.with_suffix('.rectangle.jsonl.gz')
    if args.output.exists() or stream_path.exists():
        parser.error('Output metadata and rectangle stream must both be new paths.')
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
        'scope':'Previously accepted net-bound leaves only; no bound replay.'}]
    tried,passed=previous['tried'],previous['passed']
    initial_tried,initial_passed=tried,passed
    roots=[[str(x) for x in rect] for rect in pending]
    maximum=old.arb(previous['maximum_upper'])
    maxrect=tuple(Q(x) for x in previous['maximum_rectangle']) if previous['maximum_rectangle'] else None
    width=r_upper-h

    def split(rect):
        lo,hi,va,vb=rect
        if args.radial_balance*(hi-lo)/width>vb-va:
            mid=(lo+hi)/2
            return [(lo,mid,va,vb),(mid,hi,va,vb)]
        mid=(va+vb)/2
        return [(lo,hi,va,mid),(lo,hi,mid,vb)]

    started=last=time.monotonic()
    digest=hashlib.sha256()
    method_count={'centered':0,'total_radial':0,'total_bivariate':0,'legacy':0}
    with gzip.open(stream_path,'xt') as stream:
        while pending and tried<initial_tried+args.limit and not stop['requested']:
            if args.stop_file and args.stop_file.exists():
                stop['requested']=True
                break
            rect=pending.pop()
            value=cert.evaluate(rect)
            method='centered'
            tried+=1
            if not(value.is_finite() and value<a(bound)):
                alternative,alternative_method=cert.correlated(rect,args.correlation)
                if alternative.is_finite() and alternative<a(bound):
                    value,method=alternative,alternative_method
                else:
                    alternative=cert.evaluate(rect,legacy=True)
                    if alternative.is_finite() and alternative<a(bound):
                        value,method=alternative,'legacy'
            if value.is_finite() and value<a(bound):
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
                    'seconds':now-started,'stop_requested':stop['requested']}),flush=True)
                last=now
    result={key:previous[key] for key in (
        'format','mode','shape','bound_type','bound','strength_relative_uncertainty',
        'minimum_total_strength','radial_domain','angular_cosine_domain','explicit_cosine_cover',
        'reflection','prefix_domain','prefix_raw_upper','prefix_net_upper','shape_sha256',
        'shape_path','coefficient_sha256','precision_bits','series_degree','Cauchy_radius')}
    result.update({'complete':not pending,'tried':tried,'passed':passed,'pending':len(pending),
        'pending_rectangle':[[str(x) for x in rect] for rect in pending],
        'maximum_upper':str(maximum),'maximum_rectangle':[str(x) for x in maxrect] if maxrect else None,
        'rectangle_sha256':digest.hexdigest(),'source_sha256':sha256(SOURCE),
        'driver_sha256':sha256(Path(__file__)),'relaxed_driver_sha256':sha256(RELAXED_DRIVER),
        'centered_driver_sha256':sha256(relaxed.CENTERED_DRIVER),
        'base_driver_sha256':sha256(relaxed.centered.BASE_DRIVER),
        'producer_history':previous.get('producer_history',[])+[previous['driver_sha256']],
        'prior_cover_segment':segments,'prior_cover_segment_path_base':'metadata_directory',
        'segment_initial_rectangle':roots,'segment_tried':tried-initial_tried,
        'segment_passed':passed-initial_passed,'segment_method_count':method_count,
        'radial_balance':str(args.radial_balance),'correlation':args.correlation,
        'real_denominator':'sum of squares with separate E4 and Delta Cauchy derivative tails',
        'finite_numerator':'frozen centered numerator; optional total weighted derivative mean value',
        'derivative_tail':'Er=16/rmin*(P0T3+P3T0+T0T3); Ev=16/3*(P0T4+P4T0+T0T4)',
        'stop_requested':stop['requested'],'stop_signal':stop['signal'],
        'stop_reason':'complete' if not pending else ('signal' if stop['signal'] else ('stop_file' if stop['requested'] else 'node_limit')),
        'seconds':previous['seconds']+time.monotonic()-started})
    with args.output.open('x') as metadata:
        metadata.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)
    if pending:
        raise SystemExit(2)


if __name__=='__main__':
    main()
