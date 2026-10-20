"""Certify the universal real-positivity barrier for positive shape measures.

This new scalar certificate does not evaluate a multiplier family or replay an
angular, real, or saddle certificate. Its mathematical dependency is the exact
one-point dual identity derived in measure-dual.md.
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path

from flint import arb, ctx


ctx.prec = 256
STEPS = 24


def rational(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def agm(v):
    """Enclose AGM(1,sqrt(1-v)) by the geometric/arithmetic iterates."""
    arithmetic, geometric = arb(1), (1 - v).sqrt()
    for _ in range(STEPS):
        arithmetic, geometric = ((arithmetic + geometric) / 2,
                                 (arithmetic * geometric).sqrt())
    return arithmetic.union(geometric)


def barrier(v):
    return 3 * v - 2 - 2 * agm(v) ** 2


root_lower = '0.9073695540971772063950773056703235947875'
root_upper = '0.9073695540971772063950773056703235947876'
lower_sign = barrier(rational(root_lower))
upper_sign = barrier(rational(root_upper))
assert lower_sign < 0 < upper_sign

root = rational(root_lower).union(rational(root_upper))
mu = (1 + (agm(root) / agm(1 - root)) ** 2) / 12
mu_lower = '0.11491034167269644588995227176735269770'
mu_upper = '0.11491034167269644588995227176735269772'
assert rational(mu_lower) < mu < rational(mu_upper)
assert rational('0.11491034') < mu < rational('0.11491035')

result = {
    'status': 'PASS',
    'scope': __doc__.strip(),
    'root_equation': '3v-2 = 2 AGM(1,sqrt(1-v))^2 = pi^2/(2K(v)^2)',
    'root_rational_bracket': [root_lower, root_upper],
    'lower_endpoint_sign_ball': str(lower_sign),
    'upper_endpoint_sign_ball': str(upper_sign),
    'mu_formula': '(1+(AGM(1,sqrt(1-v))/AGM(1,sqrt(v)))^2)/12',
    'mu_ball': str(mu),
    'mu_rational_bracket': [mu_lower, mu_upper],
    'method_floor_greater_than': '0.11491034',
    'spectral_lower_bound_claimed': False,
    'existing_upper_bound_changed': False,
    'agm_steps': STEPS,
    'precision_bits': ctx.prec,
    'driver_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
