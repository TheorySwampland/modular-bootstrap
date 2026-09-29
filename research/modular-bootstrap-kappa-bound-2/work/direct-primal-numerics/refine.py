"""High-precision finite-system refinement and integer-rounding diagnostic."""
import csv
import json
from pathlib import Path
import mpmath as mp
from primal import SAMPLE, HOLDOUT, OUT

mp.mp.dps=1250

def run(a_text):
 a=mp.mpf(a_text);g=a/5;prefix='a-'+a_text.replace('.','_')
 with (OUT/(prefix+'-active.csv')).open() as f: data=list(csv.DictReader(f))
 energy=[mp.mpf(r['energy']) for r in data];spin=[int(r['abs_spin']) for r in data]
 def zm(z):return mp.mpc(str(z.real),str(z.imag))
 def phi(z,e,j):return mp.sqrt(z.imag)*mp.exp(-2*mp.pi*z.imag*e)*mp.cos(2*mp.pi*z.real*j)
 def vac(z):return mp.sqrt(z.imag)*mp.exp(2*mp.pi*a*z.imag)*abs(1-mp.exp(2j*mp.pi*z))**2
 def matrixrow(z):
  s=-1/z;l=2*mp.pi*a/min(z.imag,s.imag)
  row=[mp.exp(4*mp.pi*mp.sqrt(a*e)-l)*(phi(z,e,j)-phi(s,e,j)) for e,j in zip(energy,spin)]
  rhs=-(vac(z)-vac(s)+phi(z,g,0)-phi(s,g,0))*mp.exp(-l)
  return row,rhs
 mat=[];rhs=[]
 for z in map(zm,SAMPLE):
  r,b=matrixrow(z);mat.append(r);rhs.append(b)
 mat=mp.matrix(mat);rhs=mp.matrix(rhs);u=mp.lu_solve(mat,rhs)
 assert all(x>0 for x in u)
 d=[x*mp.exp(4*mp.pi*mp.sqrt(a*e)) for x,e in zip(u,energy)]
 # Positive integer multiplicity per sign, so parity is preserved exactly.
 integers=[int(mp.nint(w/(2 if j else 1))) for w,j in zip(d,spin)]
 assert all(n>0 for n in integers)
 csvpath=OUT/(prefix+'-integer.csv')
 with csvpath.open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['energy','abs_spin','integer_multiplicity_each_sign'])
  w.writerow([mp.nstr(g,20),0,1])
  for e,j,n in zip(energy,spin,integers):w.writerow([mp.nstr(e,20),j,n])
 def chk(z):
  s=-1/z;res=vac(z)-vac(s)+phi(z,g,0)-phi(s,g,0)
  bound=mp.mpf(0)
  for e,j,n in zip(energy,spin,integers):
   res+=(2 if j else 1)*n*(phi(z,e,j)-phi(s,e,j))
   bound+=(1 if j else mp.mpf('.5'))*(mp.sqrt(z.imag)*mp.exp(-2*mp.pi*z.imag*e)+mp.sqrt(s.imag)*mp.exp(-2*mp.pi*s.imag*e))
  v=max(abs(vac(z)),abs(vac(s)))
  def lg(x):return float(mp.log10(abs(x))) if x else None
  return dict(x=float(z.real),y=float(z.imag),absolute_residual_log10=lg(res),vacuum_relative_residual_log10=lg(res/v),nearest_integer_error_envelope_log10=lg(bound))
 summary=dict(a=float(a),kappa=.2,mp_decimal_precision=mp.mp.dps,positive_refined_weights=True,active_bulk_count=len(integers),count_per_sign_digits_max=max(len(str(n)) for n in integers),sample_check=[chk(zm(z)) for z in SAMPLE],holdout_check=[chk(zm(z)) for z in HOLDOUT],linear_solve_residual_log10=float(mp.log10(max(abs(x) for x in (mat*u-rhs)))))
 (OUT/(prefix+'-integer-summary.json')).write_text(json.dumps(summary,indent=2)+'\n')
 print(prefix, 'positive',True,'digits',summary['count_per_sign_digits_max'],'sample max absolute log10',max(x['absolute_residual_log10'] for x in summary['sample_check']),'holdout max relative log10',max(x['vacuum_relative_residual_log10'] for x in summary['holdout_check']),flush=True)

if __name__=='__main__':
 for a in ('30.0','30.125'):run(a)
