"""Independent geometry and recorded-bound review of the new 33/20 cover."""

import sys
sys.dont_write_bytecode=True
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
import gzip,json,hashlib,time
from flint import arb,ctx
ctx.prec=192
base=Path(__file__).resolve().parent
summary=json.loads((base/'upper-primary-165.json').read_text())
rootlo=Q(1,10000);roothi=Q(1,128);width=roothi-rootlo
# In these root coordinates 1/2 < 128*width <1, so the producer's
# longest-side split must alternate v,r,v,r,... . We derive this independently.
assert Q(1,2)<128*width<1
cursor=Q(1);area=Q(0);count=0;depths=Counter();digest=hashlib.sha256();maximum=arb(0)
t=time.monotonic();last=t

def dyadic(lo,hi):
 w=hi-lo
 assert w>0 and w.numerator==1
 d=w.denominator
 assert d & (d-1)==0
 dep=d.bit_length()-1
 k=lo*d
 assert k.denominator==1 and 0<=k<d
 assert hi==Q(k+1,d)
 return int(k),dep

with gzip.open(base/'upper-primary-165.rectangle.jsonl.gz','rt') as f:
 for line in f:
  digest.update(line.encode());rec=json.loads(line)
  ra,rb,va,vb=map(Q,rec[:4])
  assert rootlo<=ra<rb<=roothi and 0<=va<vb<=1
  ix,a=dyadic((ra-rootlo)/width,(rb-rootlo)/width)
  iy,b=dyadic(va,vb)
  assert b==a or b==a+1
  code=0
  for level in range(b):
   code=(code<<1)|((iy>>(b-1-level))&1)
   if level<a:code=(code<<1)|((ix>>(a-1-level))&1)
  depth=a+b
  # The recorded DFS always visits child1 first. Consecutive leaf code
  # intervals must tile [0,1] exactly in descending order.
  assert Q(code+1,2**depth)==cursor
  cursor=Q(code,2**depth)
  area+=(rb-ra)*(vb-va)
  up=arb(rec[4]);assert up<arb(33)/20
  maximum=maximum.max(up)
  depths[depth]+=1;count+=1
  now=time.monotonic()
  if now-last>15:
   print(json.dumps({'count':count,'seconds':now-t}),flush=True);last=now
assert cursor==0 and area==width
assert summary['complete'] and summary['pending']==0 and summary['pending_rectangle']==[]
assert summary['passed']==count and summary['tried']==2*count-1
assert summary['radial_domain']==['0','1/128'] and summary['bound']=='33/20'
assert summary['rectangle_sha256']==digest.hexdigest()
source=base.parents[1]/'modular-bootstrap-kappa-bound-2/work/upper-bound-audit/primary/certificate.py'
assert hashlib.sha256(source.read_bytes()).hexdigest()==summary['source_sha256']
result={'status':'PASS','scope':'Independent exact rational partition and recorded-bound review only; unchanged functional and prefix certificates not rerun.','complete_partition':True,'rectangle_count':count,'every_recorded_bound_below':'33/20','area':str(area),'expected_area':str(width),'depth_count':dict(sorted(depths.items())),'maximum_recorded_upper':str(maximum),'rectangle_sha256':digest.hexdigest(),'source_sha256':summary['source_sha256'],'seconds':time.monotonic()-t}
(base/'upper-primary-165-review.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
