"""Resume only pending rectangles using a centered Fourier enclosure.

No accepted rectangle is re-evaluated.  The accepted infinite Fourier-tail
bound, real sum-of-squares denominator, and logarithm monotonicity are retained.
The sole change is a pathwise mean-value enclosure of the FINITE numerator.

For q=r^2 and c_d(q)=q^d sum_j w_j*w_(j+d)*q^(2*j), put
T(q,v)=(1+v) sum_d c_d(q)*U_(d-1)(v)^2.  With rectangle midpoints q0,v0,

 T(q,v) = T(q0,v0)
          +(q-q0) integral_0^1 T_q(q0+t*(q-q0),v) dt
          +(v-v0) integral_0^1 T_v(q0,v0+t*(v-v0)) dt.

The two derivative sums are enclosed BEFORE interval multiplication.  Hence
cancellation between Fourier modes is preserved.  Their exact formulas are

 c_d'(q)=q^(d-1) sum_j (2*j+d)*w_j*w_(j+d)*q^(2*j),
 T_q=(1+v) sum_d c_d'(q)*U_(d-1)^2,
 T_v=sum_d c_d(q)*(U_(d-1)^2+2*(1+v)*U_(d-1)*U_(d-1)').

On [-1,1], |U_n'|<=n(n+1)(n+2)/3 and
|U_n''|<=(n-1)n(n+1)(n+2)(n+3)/15.  These follow by differentiating
U_n's positive Chebyshev expansion: T_k'=k U_(k-1), and each resulting
U-polynomial expansion has nonnegative coefficients, so its absolute maximum
is bounded by its value at 1.  The endpoint values follow by differentiating
the generating function (1-2*v*t+t*t)^(-1).

All numerical enclosures use Arb, including every infinite-tail error.
The positive sum of squares uses separate E4 and Delta Cauchy tails, exactly
as upper-shape-cover.py.  The original evaluator is a valid fallback and
can also be intersected with the new upper bound.

Probe a few pending rectangles (does not write a cover):
 uv run --with python-flint python <this-file> --resume-from <metadata>
     --shape <shape-json> --probe-indices=-1,-2,-5,-10

Resume after the prior producer is TERMINAL, writing a distinct new segment:
 uv run --with python-flint python <this-file> --resume-from <metadata>
     --shape <shape-json> --output <new-metadata> --limit <node-limit>

The prior segment is hashed as bytes only; none of its accepted bounds is
replayed.  Provenance paths are filenames relative to the metadata directory;
all continuation segments must remain in that directory.
"""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
import gzip
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
BASE_DRIVER = Path(__file__).with_name('upper-shape-cover.py')
spec = importlib.util.spec_from_file_location('measure_cover_base', BASE_DRIVER)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
old, a, SOURCE = base.old, base.a, base.SOURCE


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Enclosure:
    def __init__(self, shapes, uncertainty):
        old.ctx.prec = 160
        old.N = 24
        old.R = old.fmpq(1, 1000)
        old.SHAPE = [(J, B, 1) for J, B, _ in shapes]
        self.shapes = shapes
        self.cert = old.Certificate()
        self.cert.strength = [a((1-uncertainty)*n).union(a((1+uncertainty)*n))
                              for _, _, n in shapes]
        self.ecoef = [1]+[240*sum(d**3 for d in range(1,k+1) if k%d==0)
                         for k in range(1, old.N+1)]
        dp = old.fmpz_poly([0,1])
        for k in range(1,old.N+1):
            factors = [0]*(min(old.N//k,24)*k+1)
            for j in range(min(old.N//k,24)+1):
                factors[k*j] = (-1)**j*math.comb(24,j)
            dp = (dp*old.fmpz_poly(factors)).truncate(old.N+1)
        self.dcoef = [int(dp[k]) for k in range(old.N+1)]
        self.dcorr = [[[c*(2*j+d) for j,c in enumerate(cd)]
                       for d,cd in enumerate(corr,1)] for corr in self.cert.corr]

    @lru_cache(maxsize=10000)
    def radial(self, lo, hi):
        r = a(lo).union(a(hi))
        factor, data = self.cert.radial(r)
        q = a(lo*lo).union(a(hi*hi))
        q0 = a((lo*lo+hi*hi)/2)
        qdelta = old.arb(0,a((hi*hi-lo*lo)/2).upper())
        R = a(Q(str(old.R)))
        zeta = a(hi)**2/R
        tail_factor = zeta**(old.N+1)/(1-zeta)
        er = 1+480*R*(1+4*R+R*R)/(1-R)**4
        e = old.horner(self.ecoef,q)+old.arb(0,(er*tail_factor).upper())
        d = old.horner(self.dcoef,q)+old.arb(0,(4*R*tail_factor).upper())
        positive = []
        centered = []
        for (J,B,_),(corr,omitted,_),cds,dds in zip(
                self.shapes,data,self.cert.corr,self.dcorr):
            w = (e**3-J*d)**2+B*B*d*d
            positive.append((corr,omitted,w*w))
            cmid, deriv = [], []
            qm_power, q_power = q0, a(1)
            for cd,dd in zip(cds,dds):
                cmid.append(old.horner(cd,q0*q0)*qm_power)
                deriv.append(old.horner(dd,q*q)*q_power)
                qm_power *= q0
                q_power *= q
            centered.append((cmid,deriv,omitted,w*w))
        return factor,positive,centered,qdelta

    @lru_cache(maxsize=10000)
    def angular(self, lo, hi):
        v = a(lo).union(a(hi))
        mid = a((lo+hi)/2)
        radius = a((hi-lo)/2)
        delta = old.arb(0,radius.upper())
        point, square, mixed = [], [], []
        up, un, dup, dun = a(0), a(1), a(0), a(0)
        for n in range(old.N):
            if n:
                up, un, dup, dun = un,2*mid*un-up,dun,2*un+2*mid*dun-dup
            d1 = n*(n+1)*(n+2)//3
            d2 = (n-1)*n*(n+1)*(n+2)*(n+3)//15 if n>=2 else 0
            ui = un+old.arb(0,(d1*radius).upper())
            dui = dun+old.arb(0,(d2*radius).upper())
            point.append(un*un)
            square.append(ui*ui)
            mixed.append(ui*ui+2*(1+v)*ui*dui)
        return v,mid,delta,point,square,mixed

    def evaluate(self, rect, legacy=False):
        lo,hi,va,vb = rect
        factor,positive,centered,qdelta = self.radial(lo,hi)
        v,vmid,vdelta,point,square,mixed = self.angular(va,vb)
        if legacy:
            return self.cert.evaluate(a(lo).union(a(hi)),v,(factor,positive),square)
        result = a(0)
        for (cmid,deriv,omitted,denominator),strength in zip(centered,self.cert.strength):
            if not denominator > 0:
                return old.arb('nan')
            t0 = (1+vmid)*sum((c*u for c,u in zip(cmid,point)),a(0))
            tq = (1+v)*sum((c*u for c,u in zip(deriv,square)),a(0))
            tv = sum((c*u for c,u in zip(cmid,mixed)),a(0))
            divided = -4*(t0+qdelta*tq+vdelta*tv)+old.arb(0,omitted)
            au = (divided/denominator).upper()
            yl = max(a(0),(1-v).lower())
            if yl.is_zero():
                ld = au
            elif 1+au*yl > 0:
                ld = (au*yl).log1p()/yl
            else:
                return old.arb('nan')
            if not ld.is_finite():
                return old.arb('nan')
            result += (strength*ld).upper()
        return factor*result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resume-from',type=Path,required=True)
    parser.add_argument('--shape',type=Path,required=True)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--limit',type=int,default=300000)
    parser.add_argument('--radial-balance',type=Q,default=Q(1,16))
    parser.add_argument('--probe-indices',help='Comma-separated indices of pending rectangles; no cover is written.')
    args = parser.parse_args()
    previous_bytes = args.resume_from.read_bytes()
    previous = json.loads(previous_bytes)
    shape_data = json.loads(args.shape.read_text())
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
    shapes = [(int(row['J']),int(row['B']),Q(row['n'])) for row in shape_data['shape']]
    assert all(J>=0 and B>0 and n>0 for J,B,n in shapes)
    cert = Enclosure(shapes,Q(1,1000))
    pending = [tuple(Q(x) for x in rect) for rect in previous['pending_rectangle']]
    if args.probe_indices is not None:
        report = []
        for index in (int(x) for x in args.probe_indices.split(',')):
            rect = pending[index]
            start = time.monotonic()
            legacy = cert.evaluate(rect,legacy=True)
            fast = cert.evaluate(rect)
            report.append({'pending_index':index,'rectangle':[str(x) for x in rect],
                           'legacy_upper':str(legacy.upper()),'centered_upper':str(fast.upper()),
                           'legacy_pass':bool(legacy.is_finite() and legacy<a(Q(511,250))),
                           'centered_pass':bool(fast.is_finite() and fast<a(Q(511,250))),
                           'seconds':time.monotonic()-start})
        print(json.dumps({'probe_only':True,'prior_metadata_sha256':hashlib.sha256(previous_bytes).hexdigest(),
                          'driver_sha256':sha256(Path(__file__)),'result':report},indent=2))
        return
    assert args.output is not None and args.output.resolve()!=args.resume_from.resolve()
    assert args.output.resolve().parent==args.resume_from.resolve().parent
    assert args.limit>0 and args.radial_balance>0
    assert not args.output.exists(), 'Use a new output segment; never overwrite an existing cover.'
    stream_path = args.output.with_suffix('.rectangle.jsonl.gz')
    assert not stream_path.exists()
    parent_stream = args.resume_from.with_suffix('.rectangle.jsonl.gz')
    inherited_hash = hashlib.sha256()
    with gzip.open(parent_stream,'rb') as stream:
        while block := stream.read(1024*1024):
            inherited_hash.update(block)
    assert inherited_hash.hexdigest()==previous['rectangle_sha256']
    assert args.resume_from.read_bytes()==previous_bytes, 'Prior metadata changed while starting.'
    segments = previous.get('prior_cover_segment',[])+[{
        'metadata_path':args.resume_from.name,
        'metadata_sha256':hashlib.sha256(previous_bytes).hexdigest(),
        'rectangle_path':parent_stream.name,
        'rectangle_sha256':inherited_hash.hexdigest(),
        'driver_sha256':previous['driver_sha256'],
        'scope':'Previously accepted leaves only; bounds not replayed.'}]
    domain_width = Q(1,128)-Q(1,10000)

    def split(rect):
        lo,hi,va,vb = rect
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
    fast_pass=legacy_pass=0
    with gzip.open(stream_path,'wt') as stream:
        while pending and tried<initial_tried+args.limit:
            rect=pending.pop()
            value=cert.evaluate(rect)
            method='centered'
            tried+=1
            if not(value.is_finite() and value<a(Q(511,250))):
                alternate=cert.evaluate(rect,legacy=True)
                if alternate.is_finite() and alternate<a(Q(511,250)):
                    value,method=alternate,'legacy'
            if value.is_finite() and value<a(Q(511,250)):
                passed+=1
                fast_pass+=method=='centered'
                legacy_pass+=method=='legacy'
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
                                  'segment_tried':tried-initial_tried,'seconds':now-started}),flush=True)
                last=now
    result={key:previous[key] for key in (
        'mode','shape','strength_relative_uncertainty','radial_domain','angular_cosine_domain',
        'bound','prefix_bound','prefix_domain','shape_sha256','precision_bits','series_degree','Cauchy_radius')}
    result.update({'complete':not pending,'tried':tried,'passed':passed,'pending':len(pending),
        'pending_rectangle':[[str(x) for x in rect] for rect in pending],
        'maximum_upper':str(maximum),'maximum_rectangle':[str(x) for x in maxrect],
        'rectangle_sha256':digest.hexdigest(),'source_sha256':sha256(SOURCE),
        'driver_sha256':sha256(Path(__file__)),'base_driver_sha256':sha256(BASE_DRIVER),
        'producer_history':previous.get('producer_history',[])+[previous['driver_sha256']],
        'prior_cover_segment':segments,'prior_cover_segment_path_base':'metadata_directory',
        'segment_tried':tried-initial_tried,
        'segment_passed':passed-initial_passed,'segment_centered_passed':fast_pass,
        'segment_legacy_passed':legacy_pass,'radial_balance':str(args.radial_balance),
        'real_denominator':'sum of squares with separate E4 and D Cauchy tails',
        'finite_numerator':'pathwise bivariate midpoint mean-value enclosure; original tail retained',
        'seconds':previous['seconds']+time.monotonic()-started})
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)
    if pending:
        raise SystemExit(2)


if __name__=='__main__':
    main()
