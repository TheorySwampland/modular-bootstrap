"""Arb certificate for explicit finite integer spectra at specified sample points.
Run: uv run --with python-flint python <this-file>
Only the stated finite equations are certified, not modularity on H.
"""
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from flint import arb, ctx

OUT=Path(__file__).resolve().parent
ctx.prec=4096
THRESHOLD=arb('1e-18')
# Exact immutable manifest of intended finite equations.
SAMPLE_RATIONAL=tuple([(Fraction(0),Fraction(y)) for y in ('1.08','1.2','1.45','1.8','2.3','3','4.2','6')]+[(Fraction(x),Fraction(y)) for y in ('1.2','1.8','2.5','3.5') for x in ('0.125','0.25')]+[(Fraction('0.375'),Fraction('2.5')),(Fraction('0.5'),Fraction('3.5'))])
assert len(SAMPLE_RATIONAL)==18

def q(x):
 f=Fraction(str(x));return arb(f.numerator)/f.denominator

def run(a_text):
 prefix='a-'+a_text.replace('.','_');a=Fraction(a_text);gap=a/5
 csvpath=OUT/(prefix+'-integer.csv')
 with csvpath.open() as f: rows=list(csv.DictReader(f))
 states=[(Fraction(r['energy']),int(r['abs_spin']),int(r['integer_multiplicity_each_sign'])) for r in rows]
 assert all(n>0 and e>=gap and e>=j>=0 for e,j,n in states)
 assert any(e==gap for e,j,n in states)
 samples=json.loads((OUT/(prefix+'-summary.json')).read_text())['sample_check']
 assert tuple((Fraction(str(s['x'])),Fraction(str(s['y']))) for s in samples)==SAMPLE_RATIONAL
 pi=arb.pi();aa=q(a)
 def value(x,y):
  xx=q(x);yy=q(y);root=yy.sqrt();decay=(-2*pi*yy).exp()
  ans=root*(2*pi*aa*yy).exp()*(1-2*decay*(2*pi*xx).cos()+decay*decay)
  for e,j,n in states:
   ans += root*(-2*pi*yy*q(e)).exp()*(2*pi*xx*j).cos()*n*(2 if j else 1)
  return ans
 checks=[];maximum=arb(0)
 for item in samples:
  x=Fraction(str(item['x']));y=Fraction(str(item['y']));den=x*x+y*y
  r=value(x,y)-value(-x/den,y/den)
  passed=bool(r.abs_upper()<THRESHOLD)
  assert passed,(a_text,x,y,r)
  maximum=maximum.max(r.abs_upper())
  checks.append(dict(x=str(x),y=str(y),real_residual_interval=r.str(50),imaginary_residual_exact='0 by equal +/- spin multiplicities',absolute_residual_lt_1e_minus_18=passed))
 # Independent off-axis witness that the finite candidate is not modular.
 x=Fraction(1,2);y=Fraction(6,5);den=x*x+y*y
 failure=value(x,y)-value(-x/den,y/den)
 assert failure.abs_lower()>arb('1e115')
 failure_record=dict(x=str(x),y=str(y),real_residual_interval=failure.str(50),absolute_residual_gt_1e115=True)
 result=dict(certified_holdout_failure=failure_record,a=str(a),kappa='1/5',gap=str(gap),precision_bits=ctx.prec,integer_csv_sha256=hashlib.sha256(csvpath.read_bytes()).hexdigest(),all_states_positive_integer_pure=True,exact_finite_gap=True,finite_primary_support_size=sum(2 if j else 1 for e,j,n in states),maximum_absolute_residual_upper_enclosure=maximum.str(50),all_18_samples_abs_residual_lt_1e_minus_18=all(c['absolute_residual_lt_1e_minus_18'] for c in checks),sample=checks,scope='Finite sample certificate only. This finite spectrum fails full modular invariance; see independent holdout residuals.')
 (OUT/(prefix+'-arb-certificate.json')).write_text(json.dumps(result,indent=2)+'\n')
 print(prefix,result['maximum_absolute_residual_upper_enclosure'],'certified',len(checks),'samples',flush=True)

if __name__=='__main__':
 for a in ('30.0','30.125'):run(a)
