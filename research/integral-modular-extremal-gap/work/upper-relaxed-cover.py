"""Generic primary certificate for the net angular expression sum u_i(G_i-48).

This is preparation code: creating this file does not execute a cover.  It
imports the frozen centered enclosure read-only, preserving its Fourier-tail
bound, bivariate midpoint numerator, and positive sum-of-squares denominator.
J, B, and n may be exact rational strings or JSON integers; B,n must be positive.
The Fourier coefficients are formed as exact fmpq linear combinations of the
integer E4^6, E4^3*Delta, and Delta^2 coefficient arrays.  No rational shape
parameter is rounded or converted to an integer.

NET BOUND.  Let p(r)=(1+r)^2/(2*r)>0.  The inherited enclosure supplies
ld_i_upper>=L_i(r,v), where G_i=p(r)*L_i.  Each whole atom is bounded by
 Upper[u_i*(p(r)*ld_i_upper-48)],
and only then summed.  Thus the same strength u_i multiplies both terms;
independent intervals u_i in [(1-epsilon)n_i,(1+epsilon)n_i] remain intact.
The radial prefactor must not be taken outside the net sum.

NEGATIVE COSINE.  For 0<=v<=1, t=(1-v)/(1+v) lies in [0,1], and the exact
reflection identity is H(r,-v)=t*H(r,v)-48*(1-t)*sum u_i.  Hence a positive-
cosine bound H<beta extends to [-1,1] whenever beta>-48*minimum_total_strength.
This is also the necessary strict condition at r=0 and v=-1.  The driver
checks it explicitly, allowing any rational beta satisfying this condition.

PREFIX.  The inherited absolute-Fourier/Cauchy recipe bounds the raw sum S on
0<r<=h.  Subtracting 48*minimum_total_strength gives a valid net upper bound.
The initial rational h is halved until the positive denominator condition and
the requested strict bound are proved.  This covers the entire cusp prefix,
not just its endpoint; all absolute series and tail majorants increase with h.

RESUME.  A fresh run starts with one rational rectangle [h,r_upper] x [0,1].
A continuation processes only the preceding pending list, into a NEW stream.
Previously accepted streams are hashed as bytes, never replayed.  All lineage
paths are filenames relative to the common metadata directory.  The previous
producer must be terminal before continuation.  Existing artifacts are never
overwritten.  Every output states that its bound concerns sum u_i(G_i-48).

Fresh run, when explicitly scheduled:
 uv run --with python-flint python <this-file> --shape <shape.json>
     --bound 199/100 --uncertainty 1/1000 --r-upper 1/128
     --output <new.json> --limit 300000
Continuation, inheriting the exact bound and tolerance:
 uv run --with python-flint python <this-file> --shape <same-shape.json>
     --resume-from <previous.json> --output <new-segment.json> --limit 300000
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
import sys
import time

sys.dont_write_bytecode=True
CENTERED_DRIVER=Path(__file__).with_name('upper-measure-cover-fast.py')
spec=importlib.util.spec_from_file_location('relaxed_centered_enclosure',CENTERED_DRIVER)
centered=importlib.util.module_from_spec(spec)
spec.loader.exec_module(centered)
old,a,SOURCE=centered.old,centered.a,centered.SOURCE
sha256=centered.sha256
FORMAT='relaxed-primary-net-cover-v1'


def exact_rational(value):
    if type(value) not in (int,str):
        raise ValueError('Shape parameters must be exact rational strings or JSON integers.')
    return Q(value)


def normalize_shape(document):
    shape=[]
    for row in document['shape']:
        J,B,n=(exact_rational(row[key]) for key in ('J','B','n'))
        if B<=0 or n<=0:
            raise ValueError('Every B and n must be strictly positive.')
        shape.append((J,B,n))
    if not shape:
        raise ValueError('At least one positive shape is required.')
    return shape,[dict(zip(('J','B','n'),map(str,row))) for row in shape]


def fq(value):
    return old.fmpq(value.numerator,value.denominator)


class Enclosure(centered.Enclosure):
    def __init__(self,shapes,uncertainty,precision=160):
        old.ctx.prec=precision
        old.N=24
        old.R=old.fmpq(1,1000)
        assert old.arb(24*old.R/(1-old.R)).exp()<4
        self.rational_shapes=shapes
        self.shapes=[(fq(J),fq(B),n) for J,B,n in shapes]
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
        # Bypass the accepted constructor's integer-only shape conversion.
        # Its radial/angular methods work with these exact rational arrays.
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
            result+=(strength*(factor*ld-48)).upper()
        return result

    def prefix(self,h):
        total=a(0)
        q=a(h)**2
        z=q/a(Q(str(old.R)))
        tails_unit=[z**(old.N+1)/(1-z),
                    (old.N+1)*z**(old.N+1)/(1-z)**2,
                    (old.N+1)**2*z**(old.N+1)*(1+z)/(1-z)**3]
        for w,majorant,strength in zip(self.cert.coeff,self.cert.majorant,self.cert.strength):
            tails=[majorant*t for t in tails_unit]
            ps=[old.horner([abs(wi)*i**k for i,wi in enumerate(w)],q) for k in range(3)]
            error=8*(ps[0]*tails[2]+ps[2]*tails[0]+2*ps[1]*tails[1]+tails[0]*tails[2])
            p=old.horner([0]+[abs(c) for c in w[1:]],q)+tails[0]
            if not p<1:
                return None
            divided=a(0)
            for d in range(1,old.N+1):
                ac=[abs(w[j]*w[j+d]) for j in range(old.N+1-d)]
                divided+=8*d*d*a(h)**(2*d-1)*old.horner(ac,q*q)
            divided+=error/a(h)
            total+=strength*(1+a(h))**2*divided/(2*(1-p)**2)
        raw=total.upper()
        return raw,(raw-48*a(self.minimum_mass)).upper()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shape',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--resume-from',type=Path)
    parser.add_argument('--bound',type=Q)
    parser.add_argument('--uncertainty',type=Q)
    parser.add_argument('--r-lower',type=Q,help='Initial cusp-prefix endpoint; may be halved to prove its bound.')
    parser.add_argument('--r-upper',type=Q)
    parser.add_argument('--precision',type=int)
    parser.add_argument('--radial-balance',type=Q,default=Q(1,16))
    parser.add_argument('--limit',type=int,default=300000)
    args=parser.parse_args()
    if args.limit<=0 or args.radial_balance<=0:
        parser.error('The node limit and radial balance must be positive.')
    stream_path=args.output.with_suffix('.rectangle.jsonl.gz')
    if args.output.exists() or stream_path.exists():
        parser.error('Output metadata and rectangle stream must both be new paths.')
    shape_bytes=args.shape.read_bytes()
    shapes,canonical_shape=normalize_shape(json.loads(shape_bytes))
    shape_hash=hashlib.sha256(shape_bytes).hexdigest()
    previous_bytes=args.resume_from.read_bytes() if args.resume_from else None
    previous=json.loads(previous_bytes) if previous_bytes is not None else None
    if previous:
        assert previous['format']==FORMAT and not previous['complete']
        assert args.output.resolve().parent==args.resume_from.resolve().parent
        assert previous['shape']==canonical_shape and previous['shape_sha256']==shape_hash
        assert previous['source_sha256']==sha256(SOURCE)
        assert previous['centered_driver_sha256']==sha256(CENTERED_DRIVER)
        bound=Q(previous['bound']) if args.bound is None else args.bound
        uncertainty=Q(previous['strength_relative_uncertainty']) if args.uncertainty is None else args.uncertainty
        r_upper=Q(previous['radial_domain'][1]) if args.r_upper is None else args.r_upper
        precision=previous['precision_bits'] if args.precision is None else args.precision
        h=Q(previous['prefix_domain'][1])
        assert args.r_lower is None or args.r_lower==h
        assert str(bound)==previous['bound']
        assert str(uncertainty)==previous['strength_relative_uncertainty']
        assert str(r_upper)==previous['radial_domain'][1]
        assert precision==previous['precision_bits']
    else:
        if args.bound is None:
            parser.error('--bound is required for a fresh cover.')
        bound=args.bound
        uncertainty=Q(1,1000) if args.uncertainty is None else args.uncertainty
        r_upper=Q(1,128) if args.r_upper is None else args.r_upper
        precision=160 if args.precision is None else args.precision
        h=min(Q(1,10000),r_upper/2) if args.r_lower is None else args.r_lower
    assert 0<h<r_upper<=Q(1,128)
    assert 0<=uncertainty<1 and precision>=96
    cert=Enclosure(shapes,uncertainty,precision)
    assert bound>-48*cert.minimum_mass, 'The strict bound must hold at the cusp and cosine -1.'
    segments=[]
    inherited_seconds=0
    producer_history=[]
    if previous:
        pending=[tuple(Q(x) for x in rect) for rect in previous['pending_rectangle']]
        tried,passed=previous['tried'],previous['passed']
        maximum=old.arb(previous['maximum_upper'])
        maxrect=tuple(Q(x) for x in previous['maximum_rectangle']) if previous['maximum_rectangle'] else None
        prefix_raw=old.arb(previous['prefix_raw_upper'])
        prefix_net=old.arb(previous['prefix_net_upper'])
        assert prefix_net<a(bound)
        inherited_seconds=previous['seconds']
        producer_history=previous.get('producer_history',[])+[previous['driver_sha256']]
        parent_stream=args.resume_from.with_suffix('.rectangle.jsonl.gz')
        inherited_hash=hashlib.sha256()
        with gzip.open(parent_stream,'rb') as stream:
            while block:=stream.read(1024*1024):
                inherited_hash.update(block)
        assert inherited_hash.hexdigest()==previous['rectangle_sha256']
        assert args.resume_from.read_bytes()==previous_bytes, 'Previous metadata changed while starting.'
        segments=previous.get('prior_cover_segment',[])+[{
            'metadata_path':args.resume_from.name,
            'metadata_sha256':hashlib.sha256(previous_bytes).hexdigest(),
            'rectangle_path':parent_stream.name,'rectangle_sha256':inherited_hash.hexdigest(),
            'driver_sha256':previous['driver_sha256'],
            'scope':'Previously accepted net-bound leaves only; no bound replay.'}]
    else:
        while True:
            prefix=cert.prefix(h)
            if prefix is not None and prefix[1].is_finite() and prefix[1]<a(bound):
                prefix_raw,prefix_net=prefix
                break
            h/=2
        pending=[(h,r_upper,Q(0),Q(1))]
        tried=passed=0
        maximum=prefix_net
        maxrect=None
    assert args.shape.read_bytes()==shape_bytes, 'Shape input changed while starting.'
    segment_roots=[[str(x) for x in rect] for rect in pending]
    initial_tried,initial_passed=tried,passed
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
    method_count={'centered':0,'legacy':0}
    with gzip.open(stream_path,'xt') as stream:
        while pending and tried<initial_tried+args.limit:
            rect=pending.pop()
            value=cert.evaluate(rect)
            method='centered'
            tried+=1
            if not(value.is_finite() and value<a(bound)):
                alternate=cert.evaluate(rect,legacy=True)
                if alternate.is_finite() and alternate<a(bound):
                    value,method=alternate,'legacy'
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
                    'seconds':now-started}),flush=True)
                last=now
    result={
        'format':FORMAT,'complete':not pending,'mode':'primary','shape':canonical_shape,
        'bound_type':'net_sum_u_times_G_minus_48','bound':str(bound),
        'strength_relative_uncertainty':str(uncertainty),
        'minimum_total_strength':str(cert.minimum_mass),
        'radial_domain':['0',str(r_upper)],'angular_cosine_domain':['-1','1'],
        'explicit_cosine_cover':['0','1'],
        'reflection':'H(-v)=t H(v)-48(1-t)sum(u), t=(1-v)/(1+v)',
        'prefix_domain':['0',str(h)],'prefix_raw_upper':str(prefix_raw),
        'prefix_net_upper':str(prefix_net),'tried':tried,'passed':passed,'pending':len(pending),
        'pending_rectangle':[[str(x) for x in rect] for rect in pending],
        'maximum_upper':str(maximum),'maximum_rectangle':[str(x) for x in maxrect] if maxrect else None,
        'rectangle_sha256':digest.hexdigest(),'source_sha256':sha256(SOURCE),
        'driver_sha256':sha256(Path(__file__)),'centered_driver_sha256':sha256(CENTERED_DRIVER),
        'base_driver_sha256':sha256(centered.BASE_DRIVER),'shape_sha256':shape_hash,
        'shape_path':os.path.relpath(args.shape.resolve(),args.output.resolve().parent),
        'coefficient_sha256':hashlib.sha256(json.dumps([[str(c) for c in w] for w in cert.cert.coeff]).encode()).hexdigest(),
        'precision_bits':old.ctx.prec,'series_degree':old.N,'Cauchy_radius':str(old.R),
        'producer_history':producer_history,'prior_cover_segment':segments,
        'prior_cover_segment_path_base':'metadata_directory','segment_initial_rectangle':segment_roots,
        'segment_tried':tried-initial_tried,'segment_passed':passed-initial_passed,
        'segment_method_count':method_count,'radial_balance':str(args.radial_balance),
        'real_denominator':'sum of squares with separate E4 and Delta Cauchy tails',
        'finite_numerator':'frozen bivariate midpoint enclosure, with legacy fallback',
        'seconds':inherited_seconds+time.monotonic()-started}
    with args.output.open('x') as metadata:
        metadata.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)
    if pending:
        raise SystemExit(2)


if __name__=='__main__':
    main()
