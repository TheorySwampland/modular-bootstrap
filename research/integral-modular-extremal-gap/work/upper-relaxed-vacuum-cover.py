"""Optional pending-only vacuum continuation: centered and total derivatives.

This separate preparation driver accepts terminal incomplete vacuum metadata
from upper-shape-cover.py, or an earlier segment produced by this driver.
It never modifies those producers, metadata, or accepted rectangle streams.
No numerical probe or cover is run merely by creating or importing this file.

The expression here is RAW sum_i u_i*G_i(r,v); there is NO -48 term.  Every
output explicitly records bound_type='raw_sum_u_times_G', mode='vacuum'.
The degree is 48 and the Cauchy radius is 1/20.  The candidate, radial interval,
independent strength tolerance, and precision are inherited exactly from the
preceding metadata.  The raw bound is inherited unless --bound supplies a
WEAKER rational target, at least the preceding bound.  Every inherited leaf
then satisfies the new target because it already proved the stronger bound;
both targets are recorded explicitly in the lineage.  There is no cusp prefix.
For the intended
26-atom continuation the radial interval is [69/500,1383/10000], the raw bound
is 3/2, and independent weights vary by 1/1000; these are input data, not hidden
defaults.  Exact rational shape coefficients are constructed without integer
truncation.  Negative cosine follows from S(r,-v)=((1-v)/(1+v))*S(r,v), so the
inherited strict raw bound must be positive.

ENCLOSURE.  The finite numerator uses the unchanged bivariate midpoint formula
from upper-measure-cover-fast.py.  All infinite Fourier tails and the separate
E4/Delta tails in the real positive sum-of-squares denominator are retained.
The raw upper value is p(r)*sum_i Upper[u_i*ld_i_upper], p=(1+r)^2/(2*r)>0.
This is the original raw expression; the net relaxed driver's -48 evaluation
is overridden explicitly.

Optional total-radial or total-bivariate mean-value bounds use the derivative
machinery in upper-relaxed-cover-correlated.py.  Removing the constant -48 does
not change either derivative.  For S=sum_i u_i*p*L(A_i,1-v),
 Sr=sum_i u_i*(p'*L_i+p*(A_i)_r/(1+A_i*(1-v))),
 Sv=p*sum_i u_i*((A_i)_v/(1+A_i*(1-v))+A_i^2*H2(A_i*(1-v))).
The full weighted sums are enclosed BEFORE taking absolute values.  The new
midpoint evaluations are raw, so the resulting bounds apply to S itself.
H2(z)=integral_0^1 t/(1+t*z)^2 dt is handled at its removable zero exactly as
in that imported derivative driver, with a certified Taylor remainder.

At N=48,R=1/20, the same analytic tail derivation gives
 Er=16/r_min*(P0*T3+P3*T0+T0*T3),
 Ev=16/3*(P0*T4+P4*T0+T0*T4),
where Pk is the retained absolute moment, and with z=r_upper^2/R,m=N+1,
 Tk=M*m^k*z^m*Eulerian_k(z)/(1-z)^(k+1).
Eulerian_3=1+4z+z^2 and Eulerian_4=1+11z+11z^2+z^3.  Separate E4/Delta
radial derivative tails are propagated through the sum-of-squares denominator.
The derivation is independent of the chosen N,R whenever q<R.  Strict positive
denominator and logarithm-argument checks gate each derivative application.
Centered and legacy enclosures remain available on every failure.

CONTINUATION.  Previously accepted streams are hashed as bytes, never replayed.
Only the exact pending list is processed into an exclusively created new
stream and metadata file.  All ancestry paths are filenames relative to the
common metadata directory.  SIGINT, SIGTERM, SIGUSR1, or --stop-file requests a
graceful stop after the current rectangle and writes the pending stack.
The preceding producer must be terminal before this continuation is launched.

Future command, only if a terminal vacuum checkpoint remains incomplete:
 uv run --with python-flint python <this-file> --resume-from <vacuum.json>
     --shape <exact-shape.json> --output <new-vacuum-segment.json>
     --limit 300000 --correlation both [--bound 2]
--correlation none uses the centered/legacy vacuum improvement alone.
Optional --probe-indices=-1,-3 creates no cover; it is provided for a future
separately authorized local benchmark, not executed during preparation.
"""

import argparse
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import signal
import sys
import time

sys.dont_write_bytecode=True
CORRELATED_DRIVER=Path(__file__).with_name('upper-relaxed-cover-correlated.py')
spec=importlib.util.spec_from_file_location('vacuum_correlated_enclosure',CORRELATED_DRIVER)
correlated=importlib.util.module_from_spec(spec)
spec.loader.exec_module(correlated)
relaxed=correlated.relaxed
old,a,SOURCE=correlated.old,correlated.a,correlated.SOURCE
sha256=correlated.sha256
FORMAT='relaxed-vacuum-raw-cover-v1'


class Enclosure(correlated.Enclosure):
    def __init__(self,shapes,uncertainty,precision=160):
        old.ctx.prec=precision
        old.N=48
        old.R=old.fmpq(1,20)
        assert old.arb(24*old.R/(1-old.R)).exp()<4
        self.rational_shapes=shapes
        self.shapes=[(relaxed.fq(J),relaxed.fq(B),n) for J,B,n in shapes]
        self.minimum_mass=(1-uncertainty)*sum((n for _,_,n in shapes),Q(0))
        self.ecoef=[1]+[240*sum(d**3 for d in range(1,k+1) if k%d==0)
                        for k in range(1,old.N+1)]
        ep=old.fmpz_poly(self.ecoef)
        dp=old.fmpz_poly([0,1])
        for k in range(1,old.N+1):
            factors=[0]*(min(old.N//k,24)*k+1)
            for j in range(min(old.N//k,24)+1):
                factors[k*j]=(-1)**j*math.comb(24,j)
            dp=(dp*old.fmpz_poly(factors)).truncate(old.N+1)
        self.dcoef=[int(dp[k]) for k in range(old.N+1)]
        e3=(ep**3).truncate(old.N+1)
        e6=(e3*e3).truncate(old.N+1)
        e3d=(e3*dp).truncate(old.N+1)
        d2=(dp*dp).truncate(old.N+1)
        self.cert=object.__new__(old.Certificate)
        self.cert.coeff=[[
            old.fmpq(int(e6[k]))-2*J*int(e3d[k])+(J*J+B*B)*int(d2[k])
            for k in range(old.N+1)] for J,B,_ in self.shapes]
        self.cert.corr=[[[w[k]*w[k+d] for k in range(old.N-d+1)]
                          for d in range(1,old.N+1)] for w in self.cert.coeff]
        R=old.R
        er=1+480*R*(1+4*R+R*R)/(1-R)**4
        dr=4*R
        self.cert.majorant=[er**6+2*abs(J)*er**3*dr+(J*J+B*B)*dr*dr
                            for J,B,_ in self.shapes]
        self.cert.strength=[a((1-uncertainty)*n).union(a((1+uncertainty)*n))
                            for _,_,n in shapes]
        self.cert.evaluated=0
        self.dcorr=[[[c*(2*j+d) for j,c in enumerate(cd)]
                      for d,cd in enumerate(corr,1)] for corr in self.cert.corr]
        self.h2_coefficient=[old.fmpq((-1)**k*(k+1),k+2) for k in range(33)]

    def evaluate(self,rect,legacy=False):
        lo,hi,va,vb=rect
        factor,positive,data,qdelta=self.radial(lo,hi)
        v,vmid,vdelta,point,square,mixed=self.angular(va,vb)
        result=a(0)
        for ordinary,terms,strength in zip(positive,data,self.cert.strength):
            cmid,deriv,omitted,denominator=terms
            if not denominator>0:
                return old.arb('nan')
            if legacy:
                divided=-4*(1+v)*sum((c*u for c,u in zip(ordinary[0],square)),a(0))
                divided+=old.arb(0,omitted)
            else:
                t0=(1+vmid)*sum((c*u for c,u in zip(cmid,point)),a(0))
                tq=(1+v)*sum((c*u for c,u in zip(deriv,square)),a(0))
                tv=sum((c*u for c,u in zip(cmid,mixed)),a(0))
                divided=-4*(t0+qdelta*tq+vdelta*tv)+old.arb(0,omitted)
            au=(divided/denominator).upper()
            yl=max(a(0),(1-v).lower())
            if yl.is_zero():
                ld=au
            elif 1+au*yl>0:
                ld=(au*yl).log1p()/yl
            else:
                return old.arb('nan')
            if not ld.is_finite():
                return old.arb('nan')
            result+=(strength*ld).upper()
        return factor*result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resume-from',type=Path,required=True)
    parser.add_argument('--shape',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--limit',type=int,default=300000)
    parser.add_argument('--bound',type=Q,help='Optional weaker raw target, at least the preceding bound.')
    parser.add_argument('--radial-balance',type=Q,default=Q(1,32))
    parser.add_argument('--correlation',choices=['none','radial','full','both'],default='both')
    parser.add_argument('--stop-file',type=Path)
    parser.add_argument('--probe-indices',help='Optional future local diagnostic; no cover is created.')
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
    assert not previous['complete'] and previous['mode']=='vacuum'
    assert previous.get('bound_type','raw_sum_u_times_G')=='raw_sum_u_times_G'
    assert previous.get('prefix_domain') is None and previous.get('prefix_bound') is None
    assert previous['source_sha256']==sha256(SOURCE)
    if 'format' in previous:
        assert previous['format']==FORMAT
        assert previous['correlated_driver_sha256']==sha256(CORRELATED_DRIVER)
        assert previous['relaxed_driver_sha256']==sha256(correlated.RELAXED_DRIVER)
        assert previous['centered_driver_sha256']==sha256(relaxed.CENTERED_DRIVER)
    else:
        # The original raw driver has no format/bound_type tag; identify it
        # explicitly rather than interpreting an arbitrary net certificate.
        assert previous['driver_sha256']==sha256(relaxed.centered.BASE_DRIVER)
    shape_path=args.shape
    if shape_path is None:
        if 'shape_path' not in previous:
            parser.error('--shape is required when importing original raw-cover metadata.')
        shape_path=args.resume_from.parent/previous['shape_path']
    shape_bytes=shape_path.read_bytes()
    shapes,canonical_shape=relaxed.normalize_shape(json.loads(shape_bytes))
    _,previous_shape=relaxed.normalize_shape({'shape':previous['shape']})
    assert previous_shape==canonical_shape
    assert previous['shape_sha256']==hashlib.sha256(shape_bytes).hexdigest()
    uncertainty=Q(previous['strength_relative_uncertainty'])
    inherited_bound=Q(previous['bound'])
    bound=inherited_bound if args.bound is None else args.bound
    assert bound>=inherited_bound, 'Inherited raw leaves can only be reused at the same or a weaker target.'
    precision=previous['precision_bits']
    r_lower,r_upper=(Q(x) for x in previous['radial_domain'])
    assert 0<r_lower<r_upper<Q(1,5) and r_upper*r_upper<Q(1,20)
    assert 0<=uncertainty<1 and bound>0 and precision>=96
    assert previous['angular_cosine_domain']==['-1','1']
    assert previous['series_degree']==48 and previous['Cauchy_radius']=='1/20'
    cert=Enclosure(shapes,uncertainty,precision)
    pending=[tuple(Q(x) for x in rect) for rect in previous['pending_rectangle']]
    if args.probe_indices is not None:
        result=[]
        for index in (int(x) for x in args.probe_indices.split(',')):
            rect=pending[index]
            started=time.monotonic()
            legacy=cert.evaluate(rect,legacy=True)
            ordinary=cert.evaluate(rect)
            alternative=cert.correlated(rect,args.correlation,detail=True) if args.correlation!='none' else {
                'bound':old.arb('nan'),'method':'disabled'}
            result.append({'pending_index':index,'rectangle':[str(x) for x in rect],
                'legacy_raw_upper':str(legacy.upper()),'centered_raw_upper':str(ordinary.upper()),
                'correlated_raw_upper':str(alternative['bound'].upper()),
                'correlated_method':alternative['method'],
                'radial_gradient':str(alternative.get('radial_gradient')),
                'angular_gradient':str(alternative.get('angular_gradient')),
                'choice':[[method,str(value.upper())] for method,value in alternative.get('choice',[])],
                'centered_pass':bool(ordinary.is_finite() and ordinary<a(bound)),
                'correlated_pass':bool(alternative['bound'].is_finite() and alternative['bound']<a(bound)),
                'seconds':time.monotonic()-started})
        print(json.dumps({'probe_only':True,'mode':'vacuum','bound_type':'raw_sum_u_times_G',
            'result':result,'driver_sha256':sha256(Path(__file__)),
            'correlated_driver_sha256':sha256(CORRELATED_DRIVER),
            'inherited_bound':str(inherited_bound),'bound':str(bound),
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
        'bound_type':'raw_sum_u_times_G','mode':'vacuum',
        'bound_proved':str(inherited_bound),'reused_at_bound':str(bound),
        'scope':'Previously accepted raw vacuum leaves only; no bound replay.'}]
    tried,passed=previous['tried'],previous['passed']
    initial_tried,initial_passed=tried,passed
    roots=[[str(x) for x in rect] for rect in pending]
    maximum=old.arb(previous['maximum_upper'])
    maxrect=tuple(Q(x) for x in previous['maximum_rectangle']) if previous['maximum_rectangle'] else None
    width=r_upper-r_lower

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
            if not(value.is_finite() and value<a(bound)) and args.correlation!='none':
                alternative,alternative_method=cert.correlated(rect,args.correlation)
                if alternative.is_finite() and alternative<a(bound):
                    value,method=alternative,alternative_method
            if not(value.is_finite() and value<a(bound)):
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
    result={'format':FORMAT,'complete':not pending,'mode':'vacuum','shape':canonical_shape,
        'bound_type':'raw_sum_u_times_G','bound':str(bound),
        'inherited_bound':str(inherited_bound),'segment_bound':str(bound),
        'target_change':'unchanged' if bound==inherited_bound else 'weaker raw target; inherited leaves already prove the stronger preceding bound',
        'strength_relative_uncertainty':str(uncertainty),
        'radial_domain':[str(r_lower),str(r_upper)],'angular_cosine_domain':['-1','1'],
        'explicit_cosine_cover':['0','1'],'reflection':'S(-v)=((1-v)/(1+v))*S(v)',
        'prefix_domain':None,'prefix_bound':None,'tried':tried,'passed':passed,'pending':len(pending),
        'pending_rectangle':[[str(x) for x in rect] for rect in pending],
        'maximum_upper':str(maximum),'maximum_rectangle':[str(x) for x in maxrect] if maxrect else None,
        'rectangle_sha256':digest.hexdigest(),'source_sha256':sha256(SOURCE),
        'driver_sha256':sha256(Path(__file__)),'correlated_driver_sha256':sha256(CORRELATED_DRIVER),
        'relaxed_driver_sha256':sha256(correlated.RELAXED_DRIVER),
        'centered_driver_sha256':sha256(relaxed.CENTERED_DRIVER),
        'base_driver_sha256':sha256(relaxed.centered.BASE_DRIVER),
        'shape_sha256':hashlib.sha256(shape_bytes).hexdigest(),
        'shape_path':os.path.relpath(shape_path.resolve(),args.output.resolve().parent),
        'coefficient_sha256':hashlib.sha256(json.dumps([[str(c) for c in w] for w in cert.cert.coeff]).encode()).hexdigest(),
        'precision_bits':old.ctx.prec,'series_degree':old.N,'Cauchy_radius':str(old.R),
        'producer_history':previous.get('producer_history',[])+[previous['driver_sha256']],
        'prior_cover_segment':segments,'prior_cover_segment_path_base':'metadata_directory',
        'segment_initial_rectangle':roots,'segment_tried':tried-initial_tried,
        'segment_passed':passed-initial_passed,'segment_method_count':method_count,
        'radial_balance':str(args.radial_balance),'correlation':args.correlation,
        'real_denominator':'sum of squares with separate E4 and Delta Cauchy derivative tails',
        'finite_numerator':'centered numerator; optional total weighted derivative mean value; raw expression',
        'derivative_tail':'Er=16/rmin*(P0T3+P3T0+T0T3); Ev=16/3*(P0T4+P4T0+T0T4)',
        'stop_requested':stop['requested'],'stop_signal':stop['signal'],
        'stop_reason':'complete' if not pending else ('signal' if stop['signal'] else ('stop_file' if stop['requested'] else 'node_limit')),
        'seconds':previous['seconds']+time.monotonic()-started}
    with args.output.open('x') as metadata:
        metadata.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)
    if pending:
        raise SystemExit(2)


if __name__=='__main__':
    main()
