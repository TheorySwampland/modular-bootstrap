"""Parameterized full angular certificate for a new rational shape family.

The accepted Fourier/tail enclosure is imported read-only. Every shape input,
radial domain, strength uncertainty, and target is explicit in the output. The
primary mode also evaluates a new analytic cusp-prefix bound for these shapes.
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
SOURCE = (Path(__file__).resolve().parents[2] /
          'modular-bootstrap-kappa-bound-2/work/upper-bound-audit/vacuum/certificate.py')
spec = importlib.util.spec_from_file_location('accepted_angular_enclosure', SOURCE)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
a = lambda x: old.arb(x.numerator) / x.denominator if isinstance(x, Q) else old.arb(x)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--shape', type=Path, required=True)
    parser.add_argument('--mode', choices=['primary', 'vacuum'], required=True)
    parser.add_argument('--r-lower', type=Q, required=True)
    parser.add_argument('--r-upper', type=Q, required=True)
    parser.add_argument('--bound', type=Q, required=True)
    parser.add_argument('--uncertainty', type=Q, default=Q(1, 1000))
    parser.add_argument('--limit', type=int, default=3000000)
    parser.add_argument('--resume', action='store_true')
    parser.add_argument('--radial-balance', type=Q)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    assert 0 < args.r_lower < args.r_upper < Q(1, 5)
    assert 0 < args.uncertainty < 1 and args.bound > 0
    data = json.loads(args.shape.read_text())
    shapes = [(int(row['J']), int(row['B']), Q(row['n'])) for row in data['shape']]
    assert all(J >= 0 and B > 0 and n > 0 for J, B, n in shapes)
    old.ctx.prec = 160
    old.N = 24 if args.mode == 'primary' else 48
    old.R = old.fmpq(1, 1000 if args.mode == 'primary' else 20)
    assert args.r_upper**2 < Q(str(old.R))
    old.SHAPE = [(J, B, 1) for J, B, _ in shapes]
    cert = old.Certificate()
    cert.strength = [a((1-args.uncertainty)*n).union(a((1+args.uncertainty)*n))
                     for _, _, n in shapes]

    # Preserve the sum-of-two-squares structure at the positive real nome.
    # The original expanded polynomial is needlessly ill-conditioned near
    # J*D=E4^3 for the new narrow-B shapes. The finite Fourier numerator and
    # its analytic tail bound remain unchanged.
    ecoef = [1]+[240*sum(d**3 for d in range(1,k+1) if k%d==0)
                for k in range(1,old.N+1)]
    dp = old.fmpz_poly([0,1])
    for k in range(1,old.N+1):
        factors = [0]*(min(old.N//k,24)*k+1)
        for j in range(min(old.N//k,24)+1):
            factors[k*j] = (-1)**j*math.comb(24,j)
        dp = (dp*old.fmpz_poly(factors)).truncate(old.N+1)
    dcoef = [int(dp[k]) for k in range(old.N+1)]

    def prefix(h):
        # Same analytic proof as the accepted primary prefix, with every
        # numerical quantity recomputed for the new shapes and strengths.
        total = a(0)
        q = a(h)**2
        zeta = q / a(Q(str(old.R)))
        t = [zeta**(old.N+1)/(1-zeta),
             (old.N+1)*zeta**(old.N+1)/(1-zeta)**2,
             (old.N+1)**2*zeta**(old.N+1)*(1+zeta)/(1-zeta)**3]
        for w, majorant, strength in zip(cert.coeff, cert.majorant, cert.strength):
            tails = [majorant*tk for tk in t]
            ps = [old.horner([abs(wi)*i**k for i, wi in enumerate(w)], q)
                  for k in range(3)]
            error = 8*(ps[0]*tails[2]+ps[2]*tails[0]+2*ps[1]*tails[1]+tails[0]*tails[2])
            p = old.horner([0]+[abs(c) for c in w[1:]], q) + tails[0]
            assert p < 1
            divided = a(0)
            for d in range(1, old.N+1):
                ac = [abs(w[j]*w[j+d]) for j in range(old.N+1-d)]
                divided += 8*d*d*a(h)**(2*d-1)*old.horner(ac, q*q)
            divided += error/a(h)
            total += strength*(1+a(h))**2*divided/(2*(1-p)**2)
        assert total < a(args.bound)
        return str(total.upper())

    prefix_bound = prefix(args.r_lower) if args.mode == 'primary' else None

    @lru_cache(maxsize=30000)
    def radial(lo, hi):
        r = a(lo).union(a(hi))
        factor, data = cert.radial(r)
        q, R = r*r, a(Q(str(old.R)))
        zeta = a(hi)**2/R
        tail_factor = zeta**(old.N+1)/(1-zeta)
        er = 1+480*R*(1+4*R+R*R)/(1-R)**4
        e = old.horner(ecoef,q)+old.arb(0,(er*tail_factor).upper())
        d = old.horner(dcoef,q)+old.arb(0,(4*R*tail_factor).upper())
        positive = []
        for (J,B,_),(corr,omitted,_) in zip(shapes,data):
            w = (e**3-J*d)**2+B*B*d*d
            positive.append((corr,omitted,w*w))
        return factor,positive

    @lru_cache(maxsize=30000)
    def angular(lo, hi):
        return cert.angular(a(lo).union(a(hi)))

    def split(rect):
        lo, hi, va, vb = rect
        radial_balance = args.radial_balance or (Q(1) if args.mode == 'primary' else Q(1,32))
        if radial_balance*(hi-lo)/(args.r_upper-args.r_lower) > vb-va:
            mid = (lo+hi)/2
            return [(lo, mid, va, vb), (mid, hi, va, vb)]
        mid = (va+vb)/2
        return [(lo, hi, va, mid), (lo, hi, mid, vb)]

    started = last = time.monotonic()
    stack = [(args.r_lower, args.r_upper, Q(0), Q(1))]
    tried = passed = 0
    maximum = a(-1000)
    maxrect = None
    digest = hashlib.sha256()
    stream_path = args.output.with_suffix('.rectangle.jsonl.gz')
    prior_seconds = 0
    producer_history = []
    if args.resume:
        previous = json.loads(args.output.read_text())
        assert not previous['complete'] and previous['shape']==data['shape']
        assert previous['bound']==str(args.bound) and previous['mode']==args.mode
        assert previous['strength_relative_uncertainty']==str(args.uncertainty)
        assert previous['radial_domain']==['0' if prefix_bound else str(args.r_lower),str(args.r_upper)]
        assert previous['prefix_domain']==(['0',str(args.r_lower)] if prefix_bound else None)
        stack = [tuple(Q(x) for x in rect) for rect in previous['pending_rectangle']]
        tried,passed = previous['tried'],previous['passed']
        maximum = old.arb(previous['maximum_upper'])
        maxrect = tuple(Q(x) for x in previous['maximum_rectangle'])
        prior_seconds = previous['seconds']
        producer_history = previous.get('producer_history',[])+[previous['driver_sha256']]
        with gzip.open(stream_path,'rb') as saved:
            while block := saved.read(1024*1024):
                digest.update(block)
        assert digest.hexdigest()==previous['rectangle_sha256']
    additional_limit = tried+args.limit
    with gzip.open(stream_path, 'at' if args.resume else 'wt') as stream:
        while stack and tried < additional_limit:
            rect = stack.pop()
            lo, hi, va, vb = rect
            value = cert.evaluate(a(lo).union(a(hi)), a(va).union(a(vb)),
                                  radial(lo, hi), angular(va, vb))
            tried += 1
            if value.is_finite() and value < a(args.bound):
                passed += 1
                if value.upper() > maximum:
                    maximum, maxrect = value.upper(), rect
                line = json.dumps([str(x) for x in rect]+[str(value.upper())])+'\n'
                stream.write(line)
                digest.update(line.encode())
            else:
                stack.extend(split(rect))
            now = time.monotonic()
            if now-last > 15:
                print(json.dumps({'tried':tried,'passed':passed,'pending':len(stack),
                                  'seconds':now-started}), flush=True)
                last = now
    result = {'complete':not stack,'mode':args.mode,'shape':data['shape'],
              'strength_relative_uncertainty':str(args.uncertainty),
              'radial_domain':['0' if prefix_bound else str(args.r_lower),str(args.r_upper)],
              'angular_cosine_domain':['-1','1'],'bound':str(args.bound),
              'prefix_bound':prefix_bound,'prefix_domain':['0',str(args.r_lower)] if prefix_bound else None,
              'tried':tried,'passed':passed,'pending':len(stack),
              'pending_rectangle':[[str(x) for x in rect] for rect in stack],
              'maximum_upper':str(maximum),'maximum_rectangle':[str(x) for x in maxrect] if maxrect else None,
              'rectangle_sha256':digest.hexdigest(),
              'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              'driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'producer_history':producer_history,
              'real_denominator':'sum of squares with separate E4 and D Cauchy tails',
              'shape_sha256':hashlib.sha256(args.shape.read_bytes()).hexdigest(),
              'precision_bits':old.ctx.prec,'series_degree':old.N,'Cauchy_radius':str(old.R),
              'seconds':prior_seconds+time.monotonic()-started}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)
    if stack:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
