"""Certify one finite-exterior cell-moment obstruction for the neutral a=4 seed.

The unknown exact residual correction is retained only through its certified
Hilbert norm. This script does not identify that correction with a polynomial.
Run with uv run --with numpy --with python-flint python <this-file>.
"""
import argparse
import hashlib
import json
import math
import time
from pathlib import Path

import numpy as np
from flint import arb, arb_mat, ctx

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--seed', type=Path, default=root / 'affine-neutral-seed-pilot.npz')
parser.add_argument('--profile', type=Path, default=root / 'affine-neutral-seed-profile.json')
parser.add_argument('--inverse', type=Path, default=root / 'neutral-seed-inverse.json')
parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
parser.add_argument('--bits', type=int, default=1024)
parser.add_argument('--degree', type=int, default=80)
parser.add_argument('--cutoff', type=int, default=200)
parser.add_argument('--test-degree', type=int, default=4096)
args = parser.parse_args()
ctx.prec = args.bits
K, M, test_degree = args.degree, args.cutoff, args.test_degree
assert K >= 40 and M >= 100 and test_degree > 0
start = time.monotonic()

def report(stage, **values):
    print(json.dumps(dict(stage=stage, elapsed=time.monotonic()-start, **values)), flush=True)

def show(value):
    return value.str(30)

def exact(value):
    numerator, denominator = float(value).as_integer_ratio()
    return arb(numerator) / denominator

def poly_add(left, right):
    answer = [arb(0) for _ in range(max(len(left), len(right)))]
    for index, value in enumerate(left):
        answer[index] += value
    for index, value in enumerate(right):
        answer[index] += value
    return answer

def integral(poly, power, low, high):
    return sum((value * (high**(index+power+1)-low**(index+power+1)) /
                (index+power+1) for index, value in enumerate(poly)), arb(0))

raw = np.load(args.seed)
profile = json.loads(args.profile.read_text())
inverse = json.loads(args.inverse.read_text())
assert profile['status'] == inverse['status'] == 'PASS'
assert arb(inverse['inverse_upper']) < 11181
assert hashlib.sha256(args.seed.read_bytes()).hexdigest() == profile['seed_sha256']
assert hashlib.sha256(args.inverse.read_bytes()).hexdigest() == profile['inverse_sha256']
a, D, C = arb(4), arb(3)/5, arb(36)/25
pi = arb.pi()
scale = exact(raw['scale'])

def tau(band, spin):
    return band + arb(spin*spin)/(4*band)

blocks = []
node_offset = coefficient_offset = 0
for spin, label in [(0, 'I'), (0, 'X'), (1, 'I'), (1, 'X'), (2, 'X')]:
    left = arb(spin) if label == 'I' or spin >= 2*float(D) else tau(D, spin)
    right = tau(D, spin) if label == 'I' else tau(C, spin)
    low, high = (left-spin).sqrt(), (right-spin).sqrt()
    if label == 'I':
        energies = [exact(value) for value in raw['E'][node_offset:node_offset+32]]
        coordinates = [(energy-spin).sqrt() for energy in energies]
        values = [scale*exact(value)/(energy if spin == 0 else (energy+spin).sqrt())
                  for value, energy in zip(raw['z'][node_offset:node_offset+32], energies)]
        matrix = arb_mat([[coordinate**degree for degree in range(32)] for coordinate in coordinates])
        solution = matrix.solve(arb_mat([[value] for value in values]))
        poly = [solution[degree, 0] for degree in range(32)]
        coefficient_offset += 32
    else:
        center, stretch = -(low+high)/(high-low), 2/(high-low)
        basis = [[arb(1)], [center, stretch],
                 [2*center**2-1, 4*center*stretch, 2*stretch**2],
                 [4*center**3-3*center, 12*center**2*stretch-3*stretch,
                  12*center*stretch**2, 4*stretch**3]]
        poly = [arb(0)]
        for polynomial, value in zip(basis, raw['y'][coefficient_offset:coefficient_offset+4]):
            poly = poly_add(poly, [scale*exact(value)*term for term in polynomial])
        coefficient_offset += 4
    blocks.append(dict(spin=spin, label=label, low=low, high=high, poly=poly))
    node_offset += 32

def row_moment(spin, degree):
    answer = arb(0)
    for block in blocks:
        if block['spin'] != spin:
            continue
        polynomial, low, high = block['poly'], block['low'], block['high']
        if spin == 0:
            answer += 2*integral(polynomial, 2*degree+1, low, high)
        else:
            answer += 2*sum((arb(math.comb(degree, index))*spin**(degree-index)*
                             integral(polynomial, 2*index, low, high)
                             for index in range(degree+1)), arb(0))
    return answer

def scalar_half():
    return sum((2*integral(block['poly'], 2, block['low'], block['high'])
                for block in blocks if block['spin'] == 0), arb(0))

for spin in range(3):
    block = next(block for block in blocks if block['spin'] == spin and block['label'] == 'X')
    low, high = block['low'], block['high']
    if spin == 0:
        old = [row_moment(0, 0), scalar_half(), row_moment(0, 1), row_moment(0, 2)]
        target = [arb(-3), -D.sqrt(), 2*a-2-D, -a*a-(a-2)**2-D*D]
        powers = [0, 1, 2, 3]
        matrix = arb_mat([[2*integral([arb(0)]*power+[arb(1)], exponent, low, high)
                           for power in powers] for exponent in [1, 2, 3, 5]])
    else:
        old = [row_moment(spin, degree) for degree in range(3)]
        target = [arb(1), 1-a, (a-1)**2] if spin == 1 else [arb(0)]*3
        powers = [0, 1, 2]
        matrix = arb_mat([[2*sum((arb(math.comb(degree, index))*spin**(degree-index)*
                                  integral([arb(0)]*power+[arb(1)], 2*index, low, high)
                                  for index in range(degree+1)), arb(0))
                           for power in powers] for degree in range(3)])
    correction = matrix.solve(arb_mat([[wanted-current] for wanted, current in zip(target, old)]))
    for index, power in enumerate(powers):
        block['poly'][power] += correction[index, 0]

moments = {}
for spin in range(3):
    values = []
    for degree in range(K+1):
        value = row_moment(spin, degree)
        if spin == 0:
            value += (-a)**degree + (2-a)**degree + D**degree
        elif spin == 1:
            value -= (1-a)**degree
        if degree <= 2:
            assert value.contains(0)
            value = arb(0)
        values.append(value)
    moments[spin] = values
report('literal_source_reconstructed')

# Finite denominator sums for output spin 3 and input rows 0,+/-1,+/-2.
output_spin = 3
mobius = [1]*(M+1)
prime = [True]*(M+1)
for number in range(2, M+1):
    if prime[number]:
        for multiple in range(number, M+1, number):
            mobius[multiple] *= -1
        for multiple in range(number*number, M+1, number*number):
            mobius[multiple] = 0
        for multiple in range(2*number, M+1, number):
            prime[multiple] = False
Z = {spin: [arb(0) for _ in range(K+1)] for spin in [-2, -1, 0, 1, 2]}
for denominator in range(1, M+1):
    sums = {0: arb(sum(divisor*mobius[denominator//divisor]
                        for divisor in [1, 3] if denominator % divisor == 0))}
    if denominator == 1:
        sums.update({spin: arb(1) for spin in [-2, -1, 1, 2]})
    else:
        counts = {spin: {} for spin in [-2, -1, 1, 2]}
        for residue in range(1, denominator):
            if math.gcd(residue, denominator) != 1:
                continue
            inverse_residue = pow(residue, -1, denominator)
            for spin in counts:
                phase = (output_spin*residue+spin*inverse_residue) % denominator
                phase = min(phase, denominator-phase)
                counts[spin][phase] = counts[spin].get(phase, 0)+1
        cosine = {phase: (2*pi*phase/denominator).cos()
                  for phase in set().union(*(set(value) for value in counts.values()))}
        sums.update({spin: sum((count*cosine[phase] for phase, count in tally.items()), arb(0))
                     for spin, tally in counts.items()})
    for spin, value in sums.items():
        power = arb(1)/denominator**7
        step = arb(1)/(denominator*denominator)
        for degree in range(3, K+1):
            Z[spin][degree] += value*power
            power *= step
report('arithmetic_sums')

# Output variable x=E-3=u^2 avoids a later ill-conditioned polynomial shift.
field_x = [arb(0) for _ in range(K+1)]
for degree in range(3, K+1):
    input_polynomial_moment = {}
    for spin in [1, 2]:
        values = []
        for first in range(degree+1):
            second = degree-first
            coefficient = [0]*(degree+1)
            for r in range(first+1):
                left = math.comb(first, r)*spin**(first-r)
                for t in range(second+1):
                    coefficient[r+t] += left*math.comb(second, t)*(-spin)**(second-t)
            values.append(sum((arb(value)*moments[spin][index]
                               for index, value in enumerate(coefficient)), arb(0)))
        input_polynomial_moment[spin] = values
    common = 2*(-1)**degree*(2*pi)**(2*degree)/math.factorial(2*degree)
    for first in range(degree+1):
        source = Z[0][degree]*moments[0][degree]
        for spin in [1, 2]:
            values = input_polynomial_moment[spin]
            source += Z[spin][degree]*values[first] + Z[-spin][degree]*values[degree-first]
        coefficient = common*math.comb(2*degree, 2*first)*source
        for index in range(first+1):
            field_x[degree-first+index] += coefficient*math.comb(first, index)*(2*output_spin)**(first-index)
report('full_source_polynomial',edge=show(field_x[0]),edge_derivative=show(field_x[1]))

# Uniform error of the complete source field on 3<=E<=4.
source_variation = arb(profile['source_tv_upper'])
third_moment = arb(profile['source_third_moment_upper'])

def cosine_tail(z):
    ratio = z*z/((2*K+3)*(2*K+4))
    assert ratio < 1
    return z**(2*K+2)/math.factorial(2*K+2)/(1-ratio)

Emax = arb(4)
z_polar = 4*pi*(a*Emax).sqrt()
z_seed = 4*pi*(tau(C, 2)*Emax).sqrt()
arithmetic_error = (4*pi)**6*Emax**3*third_moment/(1800*M**5)*(z_polar/(M+1)).cosh()
taylor_error = 2*arb(2*K+2).zeta()*(4*cosine_tail(z_polar)+source_variation*cosine_tail(z_seed))
field_error = arithmetic_error+taylor_error

# Integrate the degree-N nonnegative test without expanding (1-u)^N.
# beta_integral[m]=int_0^1 u^m(1-u)^N du.
denominator_degree = 40
beta_integral = [arb(1)/(test_degree+1)]
for degree in range(1, 2*(K+denominator_degree+1)+1):
    beta_integral.append(beta_integral[-1]*degree/(test_degree+degree+1))
denominator_coefficient = [arb(1)/arb(2*output_spin).sqrt()]
for degree in range(1, denominator_degree+2):
    denominator_coefficient.append(denominator_coefficient[-1]*
                                   (arb('-0.5')-(degree-1))/degree/(2*output_spin))
finite_moment = 2*sum((value*denominator_coefficient[degree]*beta_integral[2*(index+degree)]
                       for index, value in enumerate(field_x)
                       for degree in range(denominator_degree+1)), arb(0))
denominator_error = 2*abs(denominator_coefficient[-1])*sum(
    (abs(value)*beta_integral[2*(index+denominator_degree+1)]
     for index, value in enumerate(field_x)), arb(0))
measure_weight = 2/(arb(2*output_spin).sqrt()*(test_degree+1))
source_moment_error = field_error*measure_weight+denominator_error

# The exact neutral inverse correction q is NOT evaluated as an explicit seed.
residual_norm = arb(profile['residual_norm_upper'])
q_norm = 11181*residual_norm
half_moment_squared = arb(2)/3*C**arb('1.5')
for spin in [1, 2]:
    top = tau(C, spin)
    half_moment_squared += 2*(top*top-spin*spin).sqrt()
q_half_moment = q_norm*half_moment_squared.sqrt()
q_point_error = 36*pi*Emax.sqrt()*q_half_moment
q_moment_error = q_point_error*measure_weight

# Any accepted endpoint is h=sqrt(V-3) in [1/sqrt(2),1].
# Its difference from the full unit-u moment is exponentially negligible.
field_sup = sum((abs(value) for value in field_x), arb(0))+field_error+q_point_error
endpoint_error = field_sup*measure_weight*(1-1/arb(2).sqrt())**(test_degree+1)
upper = finite_moment+source_moment_error+q_moment_error+endpoint_error
lower = finite_moment-source_moment_error-q_moment_error-endpoint_error
status = 'NEGATIVE_CELL_MOMENT' if upper < 0 else 'UNRESOLVED'
record = dict(status=status,bits=ctx.prec,output_spin=output_spin,energy_cell_endpoint=[3.5,4.0],
              test_degree=test_degree,test='(1-sqrt(E-3))^N',kernel_degree=K,arithmetic_cutoff=M,
              uncorrected_edge=show(field_x[0]),uncorrected_edge_derivative=show(field_x[1]),
              uniform_field_error=show(field_error),arithmetic_error=show(arithmetic_error),
              taylor_error=show(taylor_error),finite_moment=show(finite_moment),
              source_moment_error=show(source_moment_error),denominator_error=show(denominator_error),
              q_norm_upper=show(q_norm),q_half_moment_upper=show(q_half_moment),
              q_point_error_upper=show(q_point_error),q_moment_error_upper=show(q_moment_error),
              endpoint_error_upper=show(endpoint_error),corrected_moment_lower=show(lower),
              corrected_moment_upper=show(upper),elapsed=time.monotonic()-start,
              seed_sha256=hashlib.sha256(args.seed.read_bytes()).hexdigest(),
              profile_sha256=hashlib.sha256(args.profile.read_bytes()).hexdigest(),
              inverse_sha256=hashlib.sha256(args.inverse.read_bytes()).hexdigest())
args.output.write_text(json.dumps(record,indent=2)+'\n')
report('done',result=record)
