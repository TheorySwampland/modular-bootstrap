"""Cheap legacy-first pending vacuum continuation with optional restriction.

The cheap path caches accepted Certificate.radial and Certificate.angular data
and calls accepted Certificate.evaluate directly, replacing only the real
denominator by the unchanged E4/Delta-tail sum of squares.  Midpoint Fourier
arrays and derivative arrays are evaluated only after that cheap bound fails.
This changes evaluation cost, not the mathematical enclosure.

The frozen upper-relaxed-vacuum-cover.py supplies the unchanged N=48,R=1/20
raw enclosure and optional correlated derivatives.  This version changes
only evaluation order and the pending-domain bookkeeping.  It first tries
the legacy bound, then the centered bound.  Correlation is disabled by default.
The candidate, independent strength box, raw target, and precision are inherited
without alteration.  No accepted bound is re-evaluated and no prior artifact
is modified.

RESTRICTION PROOF.  Let D be the preceding radial domain times [0,1].  Its
accepted rectangles A and pending rectangles P cover D.  For a strictly
interior radial interval I, the unchanged accepted records restricted to I,
together with {P_j intersect (I x [0,1])}, cover I x [0,1].  An old accepted
bound remains valid on every subset.  Therefore only the clipped pending
rectangles need further proof.  Empty intersections are discarded; a nonempty
zero-width intersection is retained, so no boundary point is silently removed.
Closed rectangle boundaries may overlap exactly as in the original cover.

Metadata records the exact old and new domains, the original pending list and
its canonical-JSON SHA256, every discarded empty intersection, and every clipped
root with its original index.  Accepted streams and their hashes are retained
unchanged in the source chain.  Cumulative tried/passed counts and the maximum
upper bound refer to all retained proof records, including records outside the
new domain; they do not assert a new-domain partition count or maximum location.
The raw expression and target are explicitly distinguished from all net bounds.

SOURCE VERSION.  The immediate predecessor must be the frozen vacuum driver, the frozen
restricted driver, or this exact cheap version.  Subsequent repeats of this version inherit
the already restricted domain by omitting --r-lower/--r-upper.  A further
restriction requires both endpoints strictly inside that preceding domain.
All imported source hashes and every parent metadata/stream hash are recorded.

SIGINT, SIGTERM, SIGUSR1, or --stop-file requests graceful completion of the
current rectangle followed by writing the pending stack.  Outputs are created
exclusively.  The previous producer must be terminal before continuation.

Intended next continuation after a terminal restricted checkpoint:
 uv run --with python-flint python <this-file>
     --resume-from <terminal-restricted-segment.json> --output <new-vacuum.json>
     --limit 300000
Later continuation: use the preceding output as --resume-from, a fresh output
name, and omit the radial restriction flags.
"""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
import gzip
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import signal
import sys
import time

sys.dont_write_bytecode=True
VACUUM_DRIVER=Path(__file__).with_name('upper-relaxed-vacuum-cover.py')
spec=importlib.util.spec_from_file_location('restricted_vacuum_enclosure',VACUUM_DRIVER)
vacuum=importlib.util.module_from_spec(spec)
spec.loader.exec_module(vacuum)
old,a,SOURCE=vacuum.old,vacuum.a,vacuum.SOURCE
sha256=vacuum.sha256
FORMAT='relaxed-vacuum-cheap-raw-cover-v1'
RESTRICTED_DRIVER=Path(__file__).with_name('upper-relaxed-vacuum-restricted.py')


class CheapLegacyEnclosure(vacuum.Enclosure):
    @lru_cache(maxsize=10000)
    def legacy_radial(self,lo,hi):
        r=a(lo).union(a(hi))
        factor,data=self.cert.radial(r)
        q=r*r
        R=a(Q(str(old.R)))
        zeta=a(hi)**2/R
        tail_factor=zeta**(old.N+1)/(1-zeta)
        er=1+480*R*(1+4*R+R*R)/(1-R)**4
        e=old.horner(self.ecoef,q)+old.arb(0,(er*tail_factor).upper())
        d=old.horner(self.dcoef,q)+old.arb(0,(4*R*tail_factor).upper())
        e3,d2=e**3,d*d
        positive=[]
        for (J,B,_),(corr,omitted,_) in zip(self.shapes,data):
            w=(e3-J*d)**2+B*B*d2
            positive.append((corr,omitted,w*w))
        return factor,positive

    @lru_cache(maxsize=10000)
    def legacy_angular(self,lo,hi):
        return self.cert.angular(a(lo).union(a(hi)))

    def evaluate(self,rect,legacy=False):
        if not legacy:
            return super().evaluate(rect)
        lo,hi,va,vb=rect
        return old.Certificate.evaluate(
            self.cert,a(lo).union(a(hi)),a(va).union(a(vb)),
            self.legacy_radial(lo,hi),self.legacy_angular(va,vb))


def clip_pending(original,r_lower,r_upper):
    roots=[]
    retained=[]
    discarded=[]
    for index,strings in enumerate(original):
        lo,hi,va,vb=(Q(x) for x in strings)
        assert lo<=hi and 0<=va<vb<=1
        left,right=max(lo,r_lower),min(hi,r_upper)
        if left>right:
            discarded.append({'original_index':index,'rectangle':strings,
                              'intersection':'empty','candidate_endpoints':[str(left),str(right)]})
        else:
            rect=(left,right,va,vb)
            roots.append(rect)
            retained.append({'original_index':index,'original_rectangle':strings,
                             'clipped_rectangle':[str(x) for x in rect]})
    return roots,retained,discarded


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resume-from',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--shape',type=Path)
    parser.add_argument('--r-lower',type=Q)
    parser.add_argument('--r-upper',type=Q)
    parser.add_argument('--limit',type=int,default=300000)
    parser.add_argument('--radial-balance',type=Q,default=Q(1,32))
    parser.add_argument('--correlation',choices=['none','radial','full','both'],default='none')
    parser.add_argument('--stop-file',type=Path)
    args=parser.parse_args()
    if args.limit<=0 or args.radial_balance<=0:
        parser.error('The node limit and radial balance must be positive.')
    if (args.r_lower is None)!=(args.r_upper is None):
        parser.error('Supply both radial restriction endpoints, or neither.')
    assert args.output.resolve().parent==args.resume_from.resolve().parent
    stream_path=args.output.with_suffix('.rectangle.jsonl.gz')
    if args.output.exists() or stream_path.exists():
        parser.error('Output metadata and rectangle stream must both be new paths.')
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
    assert previous['bound_type']=='raw_sum_u_times_G'
    assert previous['source_sha256']==sha256(SOURCE)
    assert previous['correlated_driver_sha256']==sha256(vacuum.CORRELATED_DRIVER)
    assert previous['relaxed_driver_sha256']==sha256(vacuum.correlated.RELAXED_DRIVER)
    assert previous['centered_driver_sha256']==sha256(vacuum.relaxed.CENTERED_DRIVER)
    if previous['format']==vacuum.FORMAT:
        assert previous['driver_sha256']==sha256(VACUUM_DRIVER)
    elif previous['format']=='relaxed-vacuum-restricted-raw-cover-v1':
        assert previous['driver_sha256']==sha256(RESTRICTED_DRIVER)
        assert previous['vacuum_driver_sha256']==sha256(VACUUM_DRIVER)
    else:
        assert previous['format']==FORMAT
        assert previous['driver_sha256']==sha256(Path(__file__))
        assert previous['vacuum_driver_sha256']==sha256(VACUUM_DRIVER)
        assert previous['restricted_driver_sha256']==sha256(RESTRICTED_DRIVER)
    assert previous.get('prefix_domain') is None and previous.get('prefix_bound') is None
    assert previous['angular_cosine_domain']==['-1','1']
    assert previous['series_degree']==48 and previous['Cauchy_radius']=='1/20'
    old_lower,old_upper=(Q(x) for x in previous['radial_domain'])
    restricted=args.r_lower is not None
    r_lower,r_upper=(args.r_lower,args.r_upper) if restricted else (old_lower,old_upper)
    assert 0<r_lower<r_upper<Q(1,5) and r_upper*r_upper<Q(1,20)
    if restricted:
        assert old_lower<r_lower<r_upper<old_upper, 'The new interval must be strictly interior.'
    original_pending=previous['pending_rectangle']
    pending,clipped,discarded=clip_pending(original_pending,r_lower,r_upper)
    original_pending_hash=hashlib.sha256(json.dumps(original_pending,separators=(',',':')).encode()).hexdigest()
    restriction={
        'applied':restricted,'previous_radial_domain':[str(old_lower),str(old_upper)],
        'new_radial_domain':[str(r_lower),str(r_upper)],
        'original_pending_rectangle':original_pending,
        'original_pending_sha256':original_pending_hash,
        'pending_hash_encoding':'UTF-8 json.dumps(list,separators=(comma,colon)), without trailing newline',
        'discarded_empty_intersection':discarded,'clipped_pending_root':clipped,
        'accepted_stream_action':'unchanged; prior bounds are used only on their intersection with the new domain',
        'coverage':'prior accepted union pending covered the old domain; their restrictions cover the new domain'}
    shape_path=args.shape or args.resume_from.parent/previous['shape_path']
    shape_bytes=shape_path.read_bytes()
    shapes,canonical_shape=vacuum.relaxed.normalize_shape(json.loads(shape_bytes))
    _,previous_shape=vacuum.relaxed.normalize_shape({'shape':previous['shape']})
    assert previous_shape==canonical_shape
    assert previous['shape_sha256']==hashlib.sha256(shape_bytes).hexdigest()
    uncertainty,bound=Q(previous['strength_relative_uncertainty']),Q(previous['bound'])
    precision=previous['precision_bits']
    assert 0<=uncertainty<1 and bound>0 and precision>=96
    cert=CheapLegacyEnclosure(shapes,uncertainty,precision)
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
        'driver_sha256':previous['driver_sha256'],'bound_type':'raw_sum_u_times_G','mode':'vacuum',
        'bound_proved':str(bound),'reused_at_bound':str(bound),
        'prior_radial_domain':[str(old_lower),str(old_upper)],
        'used_on_radial_domain':[str(r_lower),str(r_upper)],
        'scope':'Accepted raw vacuum stream retained unchanged; bounds valid on intersections; no replay.'}]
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
    method_count={'legacy':0,'centered':0,'total_radial':0,'total_bivariate':0}
    print(json.dumps({'restriction':restricted,'prior_pending':len(original_pending),
        'clipped_pending':len(pending),'discarded_empty':len(discarded),
        'radial_domain':[str(r_lower),str(r_upper)],'raw_bound':str(bound),
        'evaluation_order':['legacy','centered']+([] if args.correlation=='none' else ['correlated'])}),flush=True)
    with gzip.open(stream_path,'xt') as stream:
        while pending and tried<initial_tried+args.limit and not stop['requested']:
            if args.stop_file and args.stop_file.exists():
                stop['requested']=True
                break
            rect=pending.pop()
            value=cert.evaluate(rect,legacy=True)
            method='legacy'
            tried+=1
            if not(value.is_finite() and value<a(bound)):
                alternative=cert.evaluate(rect)
                if alternative.is_finite() and alternative<a(bound):
                    value,method=alternative,'centered'
            if not(value.is_finite() and value<a(bound)) and args.correlation!='none':
                alternative,alternative_method=cert.correlated(rect,args.correlation)
                if alternative.is_finite() and alternative<a(bound):
                    value,method=alternative,alternative_method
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
        'bound_type':'raw_sum_u_times_G','bound':str(bound),'inherited_bound':str(bound),
        'segment_bound':str(bound),'target_change':'unchanged',
        'strength_relative_uncertainty':str(uncertainty),
        'radial_domain':[str(r_lower),str(r_upper)],'previous_radial_domain':[str(old_lower),str(old_upper)],
        'angular_cosine_domain':['-1','1'],'explicit_cosine_cover':['0','1'],
        'reflection':'S(-v)=((1-v)/(1+v))*S(v)','prefix_domain':None,'prefix_bound':None,
        'tried':tried,'passed':passed,'pending':len(pending),
        'pending_rectangle':[[str(x) for x in rect] for rect in pending],
        'count_scope':'All retained proof records, including accepted records outside a restricted domain.',
        'maximum_upper':str(maximum),'maximum_rectangle':[str(x) for x in maxrect] if maxrect else None,
        'maximum_scope':'All retained accepted proof records; its rectangle can lie outside the restricted domain.',
        'domain_restriction':restriction,'rectangle_sha256':digest.hexdigest(),
        'source_sha256':sha256(SOURCE),'driver_sha256':sha256(Path(__file__)),
        'vacuum_driver_sha256':sha256(VACUUM_DRIVER),
        'restricted_driver_sha256':sha256(RESTRICTED_DRIVER),
        'correlated_driver_sha256':sha256(vacuum.CORRELATED_DRIVER),
        'relaxed_driver_sha256':sha256(vacuum.correlated.RELAXED_DRIVER),
        'centered_driver_sha256':sha256(vacuum.relaxed.CENTERED_DRIVER),
        'base_driver_sha256':sha256(vacuum.relaxed.centered.BASE_DRIVER),
        'shape_sha256':hashlib.sha256(shape_bytes).hexdigest(),
        'shape_path':os.path.relpath(shape_path.resolve(),args.output.resolve().parent),
        'coefficient_sha256':hashlib.sha256(json.dumps([[str(c) for c in w] for w in cert.cert.coeff]).encode()).hexdigest(),
        'precision_bits':old.ctx.prec,'series_degree':old.N,'Cauchy_radius':str(old.R),
        'producer_history':previous.get('producer_history',[])+[previous['driver_sha256']],
        'prior_cover_segment':segments,'prior_cover_segment_path_base':'metadata_directory',
        'segment_initial_rectangle':roots,'segment_tried':tried-initial_tried,
        'segment_passed':passed-initial_passed,'segment_method_count':method_count,
        'radial_balance':str(args.radial_balance),'correlation':args.correlation,
        'evaluation_order':['legacy','centered']+([] if args.correlation=='none' else ['correlated']),
        'real_denominator':'sum of squares with separate E4 and Delta Cauchy tails',
        'finite_numerator':'cheap accepted legacy first; centered fallback; optional total weighted derivative mean value',
        'legacy_evaluation_path':'Certificate.radial/angular/evaluate, with unchanged separate-tail SOS denominator',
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
