"""Numerical cross-checks of exact analytic identities; NOT interval proofs."""
from pathlib import Path
import mpmath as mp,json
mp.mp.dps=90

def m(s):
 if s==0:return mp.mpf(1)
 return mp.power(2,-2*s)*mp.zeta(-2*s)/mp.zeta(2*s)
def m_gamma(s):
 return 2*mp.power(4*mp.pi,-2*s)*mp.gamma(2*s)*mp.cos(mp.pi*s)*mp.zeta(-2*s)/mp.zeta(1-2*s)
def b(s,e,j):
 j=abs(j)
 S=mp.sqrt(e+j)+mp.sqrt(e-j); D=2*j/S
 sig=sum(mp.power(d,2*s) for d in range(1,j+1) if j%d==0)
 return sig/mp.zeta(2*s)*(mp.power(S,-2*s)+mp.power(D,-2*s))
checks=[]
for t in [mp.mpf('0.1'),mp.mpf('0.73'),mp.mpf('3'),mp.mpf('12.5')]:
 s=1j*t
 checks.append({'t':str(t),'reflection_error':mp.nstr(abs(m(s)*m(-s)-1),10),'unitarity_error':mp.nstr(abs(abs(m(s))-1),10),'gamma_zeta_formula_error':mp.nstr(abs(m(s)-m_gamma(s)),10)})
for j in [1,2,5]:
 e=mp.mpf(j)+mp.mpf('2.75');s=mp.mpf('0.37')*1j
 checks.append({'spin':j,'mixed_intertwining_error':mp.nstr(abs(b(s,e,j)-m(s)*b(-s,e,j)),10)})
for s in [mp.mpf('-.7'),mp.mpf('-.4')]:
 checks.append({'s':str(s),'gamma_zeta_formula_error':mp.nstr(abs(m(s)-m_gamma(s)),10)})
result={'status':'floating_diagnostic_of_written_exact_identities','dps':mp.mp.dps,'checks':checks}
p=Path(__file__).with_name('mellin_checks.json');p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
