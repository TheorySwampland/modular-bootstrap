"""New continuous mixed-real enclosure for arbitrary rational multiplier shapes."""

import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
from flint import arb, ctx


def a(x):
    return arb(x.numerator)/x.denominator if isinstance(x, Q) else arb(x)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--shape', type=Path, required=True)
    parser.add_argument('--bound', type=Q, required=True)
    parser.add_argument('--uncertainty', type=Q, default=Q(1,1000))
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--limit', type=int, default=1000000)
    args = parser.parse_args()
    ctx.prec = 160
    data = json.loads(args.shape.read_text())
    shape = [(int(r['J']),int(r['B']),Q(r['n'])) for r in data['shape']]
    strength = [a((1-args.uncertainty)*n).union(a((1+args.uncertainty)*n)) for _,_,n in shape]
    total = sum(strength, a(0))

    def bound(lo, hi):
        z = a(lo).union(a(hi))
        s = z*(1-z)
        summed = a(0)
        for (J,B,_),n in zip(shape,strength):
            A = (1-s)**3-J*s*s/256
            H = A*A+B*B*s**4/65536
            if not H > 0:
                return None
            dH = 2*A*(-3*(1-s)**2-J*s/128)+B*B*s**3/16384
            summed += n*dH/H
        return 1-72*total-12*(1-z)*(1-2*z)*summed

    stack = [(Q(0),Q(1))]
    leaf = []
    tried = 0
    started = time.monotonic()
    minimum = a(10)
    while stack and tried < args.limit:
        lo,hi = stack.pop()
        value = bound(lo,hi)
        tried += 1
        if value is not None and value > a(args.bound):
            leaf.append([str(lo),str(hi),str(value.lower())])
            minimum = minimum.min(value.lower())
        else:
            mid = (lo+hi)/2
            stack.extend([(lo,mid),(mid,hi)])
    result = {'complete':not stack,'shape':data['shape'],
              'strength_relative_uncertainty':str(args.uncertainty),
              'domain':['0','1'],'bound':str(args.bound),
              'minimum_lower':str(minimum),'tried':tried,'passed':len(leaf),'pending':len(stack),
              'leaf':leaf,'pending_interval':[[str(x) for x in t] for t in stack],
              'driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'shape_sha256':hashlib.sha256(args.shape.read_bytes()).hexdigest(),
              'precision_bits':ctx.prec,'seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['leaf','pending_interval','shape']},indent=2),flush=True)
    if stack:
        raise SystemExit(2)


if __name__=='__main__':
    main()
