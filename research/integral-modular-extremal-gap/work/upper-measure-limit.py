"""Certify the reflected elliptic ratio from the already proved base root bracket.

This is a new consequence of the strict-measure closure theorem. It does not
rerun the scalar root certificate or any continuous-domain cover.
"""

import hashlib
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
import sys
import mpmath as mp

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent
SOURCE = BASE.parents[1] / 'modular-bootstrap-kappa-bound-2/work/upper-bound-audit/source/round-20-checks.py'
spec = importlib.util.spec_from_file_location('accepted_scalar_formula', SOURCE)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
mp.mp.dps = 160
mp.iv.dps = 130
scalar_path = BASE / 'upper-measure-scalar.json'
scalar = json.loads(scalar_path.read_text())
assert scalar['status']=='PASS' and scalar['scales'][-1]=='1'
v = old.iv(scalar['family'][-1]['vacuum_root']['bracket'])
t = old.agm(v) / old.agm(1-v)
mu = (1+t*t)/12
upper = F(145601,1250000)
assert mu.b < old.iv(upper).a
result = {
    'status':'PASS',
    'scope':__doc__.strip(),
    'vacuum_root_bracket':scalar['family'][-1]['vacuum_root']['bracket'],
    'limiting_coefficient':old.outward(mu,45),
    'rational_upper':str(upper),
    'rational_upper_decimal':'0.11648080',
    'margin':old.outward(old.iv(upper)-mu,45),
    'interval_decimal_precision':mp.iv.dps,
    'AGM_steps':24,
    'scalar_certificate_sha256':hashlib.sha256(scalar_path.read_bytes()).hexdigest(),
    'shape_sha256':scalar['shape_sha256'],
    'theorem_dependency':'upper-measure.md: strict-measure closure and finite endpoint-cycle lemma',
    'global_cover_required':['upper-measure-primary.json','upper-measure-vacuum.json','upper-measure-real.json'],
    'new_global_cover_performed':False,
    'inherited_positive_HMR_kernel_theorem':True,
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
