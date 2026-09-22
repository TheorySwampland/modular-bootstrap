#!/usr/bin/env python3
"""Non-certifying consistency checks. Written analytic identities are the proofs."""
import json
from pathlib import Path
import mpmath as mp
mp.mp.dps=90
out=[]
for t in map(mp.mpf,['0.125','0.5','1','3','10']):
    xi=mp.pi**(-(1+2j*t)/2)*mp.gamma((1+2j*t)/2)*mp.zeta(1+2j*t)
    w=mp.pi/(t*mp.sinh(mp.pi*t))
    lhs=w/abs(xi)**2
    rhs=1/abs(mp.zeta(2j*t))**2
    U=mp.log(2)
    ff=-2*(1-mp.cos(t*U/2))**2/(U*t*t)
    spin1=-2*mp.cos(t*U)*ff
    spin2=(2**(-1j*t))*(1+2**(2j*t))*ff
    out.append({'t':str(t),'relative_spectral_normalization_difference':mp.nstr(abs(lhs/rhs-1),12),
                'four_spin_scalar_amplitude':mp.nstr(abs(2*(spin1+spin2)),12)})
payload={'status':'exploratory_only_NOT_interval_certificate','precision_digits':mp.mp.dps,'samples':out}
Path(__file__).with_suffix('.json').write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps(payload,indent=2))
