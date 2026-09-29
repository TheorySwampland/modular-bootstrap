"""Certify integer multiplicities with movable energies at 147 observations.

The saved finite real solution is reconstructed, all tail weights are rounded
down, and a Krawczyk contraction encloses an exact root in energy coordinates.
Nothing in an earlier work directory is written.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
from flint import arb, arb_mat, ctx

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'prefix-continuation'
PRIMAL = HERE.parent / 'prefix-numerics'
sys.path.insert(0, str(PRIMAL))
from primal import build, check, digest, maximum, q, vacuum

HASH = {
    'stage147-active.csv': '664e9fb0a3d401dc5eba07227a298226dfc6463d1515cfe2d62bd23cb6dcd8f6',
    'stage147-sample.json': '7ff46e0e18f468f4f238fe246dfa183a49965de8746043d31d558c4f8d7e4859',
}
PREFIX_HASH = '562257e31058b1d913cfe99a70c7c5e57f639b8dbb2291aeb8d90b589899b3cf'
PRIMAL_HASH = '7a087a8cafc007efa5af74aa96ed5fa250ac498880a15791870682c650b64c74'


def report(value):
    return value.str(55)


def norm(matrix):
    return maximum(sum(matrix[i,j].abs_upper() for j in range(matrix.ncols()))
                   for i in range(matrix.nrows()))


def inputs():
    for name, sha in HASH.items():
        assert digest(SOURCE / name) == sha
    assert digest(PRIMAL / 'frozen24-prefix.csv') == PREFIX_HASH
    assert digest(PRIMAL / 'primal.py') == PRIMAL_HASH
    with (SOURCE / 'stage147-active.csv').open() as stream:
        data = list(csv.DictReader(stream))
    energy = [Fraction(row['energy']) for row in data]
    spin = [int(row['abs_spin']) for row in data]
    with (PRIMAL / 'frozen24-prefix.csv').open() as stream:
        prefix = [(Fraction(row['energy']), int(row['abs_spin']),
                   int(row['integer_multiplicity_each_sign'])) for row in csv.DictReader(stream)]
    samples = json.loads((SOURCE / 'stage147-sample.json').read_text())
    assert len(samples) == len(energy) == 147
    assert prefix[0] == (Fraction(6), 0, 1)
    assert all(e > max(24,j) for e,j in zip(energy,spin))
    return prefix, samples, energy, spin


def run(precision, output):
    start = time.monotonic()
    prefix, samples, energy, spin = inputs()
    matrix, rhs, reference = build(samples, energy, spin, prefix, precision)
    n = len(samples)
    A = arb_mat(matrix)
    u = A.solve(arb_mat([[v] for v in rhs]), algorithm='precond')
    assert all(u[i,0] > 0 for i in range(n))
    real_weight = [u[i,0] * reference[i].exp() for i in range(n)]
    each = []
    for weight, j in zip(real_weight, spin):
        integer = (weight / (2 if j else 1)).floor().unique_fmpz()
        assert integer is not None and integer > 0
        each.append(int(integer))
    total = [integer*(2 if j else 1) for integer,j in zip(each,spin)]
    fraction = [real_weight[i] - total[i] for i in range(n)]
    assert all(v > 0 and v < (2 if j else 1) for v,j in zip(fraction,spin))
    # Rounding error computed from correlated weight discrepancies; A*u=b.
    residual = A * arb_mat([[-fraction[i]/reference[i].exp()] for i in range(n)])
    identity = arb_mat([[int(i == j) for j in range(n)] for i in range(n)])
    pi = arb.pi()
    side = []
    jacobian = []
    for pair in samples:
        x,y = map(Fraction,pair)
        den = x*x+y*y
        xx,yy = -x/den,y/den
        scale = 2*pi*30/q(min(y,yy))
        left = [q(y).sqrt()*(-2*pi*q(y)*q(e)-scale).exp()
                *(2*pi*q(x)*j).cos()*w for e,j,w in zip(energy,spin,total)]
        right = [q(yy).sqrt()*(-2*pi*q(yy)*q(e)-scale).exp()
                 *(2*pi*q(xx)*j).cos()*w for e,j,w in zip(energy,spin,total)]
        side.append((q(y),q(yy),left,right))
        jacobian.append([-2*pi*q(y)*left[j]+2*pi*q(yy)*right[j] for j in range(n)])
    J = arb_mat(jacobian)
    inverse = J.solve(identity, algorithm='precond')
    # The preconditioner is an exact dyadic matrix, not an interval choice.
    B = arb_mat([[inverse[i,j].mid() for j in range(n)] for i in range(n)])
    assert all(B[i,j].rad() == 0 for i in range(n) for j in range(n))
    predictor = -(B*residual)
    beta = norm(predictor)
    assert beta > 0
    # Every floor-or-ceiling residual lies in K*diag(parity quantum)*[-1,1]^n.
    BA = B*A
    rounding_map = arb_mat([[BA[i,j]/reference[j].exp()*(2 if spin[j] else 1)
                            for j in range(n)] for i in range(n)])
    rounding_zonotope = norm(rounding_map)
    centered_rms = maximum(sum(rounding_map[i,j].abs_upper()**2 for j in range(n)).sqrt()/2
                           for i in range(n))
    exponent = int((2*rounding_zonotope).log_base(10).ceil().unique_fmpz())
    radius_text = '1e' + str(exponent)
    radius = arb(radius_text)
    assert radius > beta
    displacement = arb(0, radius_text)
    delta_matrix = []
    for y,yy,left,right in side:
        dl = (-2*pi*y*displacement).expm1()
        dr = (-2*pi*yy*displacement).expm1()
        delta_matrix.append([-2*pi*y*left[j]*dl+2*pi*yy*right[j]*dr for j in range(n)])
    defect = identity-B*J
    assert norm(defect) < 1
    # Use the exact dyadic radius represented by Arb's outward-rounded ball.
    box_radius = displacement.rad()
    exact_radius = Fraction(float(box_radius))
    assert q(exact_radius) == box_radius
    delta_jacobian = arb_mat(delta_matrix)
    contraction_matrix = defect-B*delta_jacobian
    floor_contraction = norm(contraction_matrix)
    # Every ceiling choice adds one unit per sign in its column. The same
    # preconditioner works for all 2^n choices; columnwise factors are in {0,1}.
    ceiling_derivative = arb_mat([[(J[i,j]+delta_jacobian[i,j])
                                  *(2 if spin[j] else 1)/total[j]
                                  for j in range(n)] for i in range(n)])
    ceiling_increment = norm(B*ceiling_derivative)
    contraction = floor_contraction+ceiling_increment
    assert contraction < 1
    selfmap_margin = box_radius-rounding_zonotope-contraction*box_radius
    assert selfmap_margin > 0
    assert all(q(e)-box_radius > max(24,j) for e,j in zip(energy,spin))
    thermal_prefix = sum(w*(2 if j else 1)*(-pi*q(e)).exp() for e,j,w in prefix)
    thermal_base = sum(w*(-pi*q(e)).exp() for e,w in zip(energy,total))
    ceiling_thermal = sum((2 if j else 1)*(-pi*q(e)).exp() for e,j in zip(energy,spin))
    thermal_upper = thermal_prefix+(thermal_base+ceiling_thermal)*(pi*box_radius).exp()
    transport_box = (thermal_base+ceiling_thermal)*(pi*box_radius).expm1()
    predictor_transport = sum(w*(-pi*q(e)).exp()*(pi*predictor[i,0].abs_upper()).expm1()
                              for i,(e,w) in enumerate(zip(energy,total)))
    rounding_predictor_transport = sum(
        (w+(2 if spin[i] else 1))*(-pi*q(e)).exp()
        *(pi*sum(rounding_map[i,j].abs_upper() for j in range(n))).expm1()
        for i,(e,w) in enumerate(zip(energy,total)))
    nonlinear_transport_remainder = (thermal_base+ceiling_thermal)*(pi*rounding_zonotope).exp() \
        *(pi*contraction*box_radius).expm1()
    cap = q(2).sqrt()*(vacuum(0,2)-vacuum(0,Fraction(1,2)))/(1-2*(-18*pi).exp())
    cap_slack = cap-thermal_upper
    assert cap_slack > 0
    physical_box = [q(e)+displacement for e in energy]
    test = ('31/256','359/384')
    assert list(test) not in samples
    weight_box = [arb(w)+arb((2 if j else 1)/2,(2 if j else 1)/2)
                  for w,j in zip(total,spin)]
    holdout = check(test,prefix,physical_box,spin,weight_box)
    assert not arb(holdout['residual_interval']).contains(0)
    # A diagnostic contrasts the actual residual with an uncorrelated norm bound.
    raw_bound = norm(B)*norm(residual)
    output.mkdir(parents=True,exist_ok=True)
    with (output/'integer-motion.csv').open('w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['base_energy','abs_spin','integer_multiplicity_each_sign','energy_displacement_ball'])
        writer.writerows((str(e),j,w,report(displacement)) for e,j,w in zip(energy,spin,each))
    result = dict(a='30',gap='6',precision_bits=precision,exact_sample_count=n,
        fixed_integer_prefix_rows=len(prefix),movable_integer_tail_rows=n,
        integer_tail_signed_support=sum(2 if j else 1 for j in spin),
        minimum_per_sign_integer_multiplicity=str(min(each)),
        maximum_per_sign_integer_multiplicity=str(max(each)),
        scaled_rounding_residual_norm_upper=report(norm(residual)),
        actual_energy_predictor_norm_upper=report(beta),
        generic_inverse_times_residual_upper=report(raw_bound),
        generic_to_actual_ratio=report(raw_bound/beta),
        rounding_zonotope_predictor_bound=report(rounding_zonotope),
        independent_centered_rounding_coordinate_rms_bound=report(centered_rms),
        nominal_energy_box_radius=radius_text,
        outward_energy_box_radius=report(box_radius),
        exact_energy_box_radius_rational=str(exact_radius),
        approximate_inverse_defect_upper=report(norm(defect)),
        floor_energy_box_contraction_upper=report(floor_contraction),
        ceiling_choice_derivative_increment_upper=report(ceiling_increment),
        contraction_norm_upper=report(contraction),
        selfmap_margin_lower=report(selfmap_margin.lower()),
        minimum_purity_and_prefix_clearance=str(min(e-max(24,j) for e,j in zip(energy,spin))),
        thermal_cap=report(cap),thermal_at_every_energy_in_box_upper=report(thermal_upper),
        thermal_cap_slack_lower=report(cap_slack.lower()),
        energy_box_thermal_transport_upper=report(transport_box),
        actual_predictor_thermal_transport_upper=report(predictor_transport),
        all_rounding_predictor_thermal_transport_upper=report(rounding_predictor_transport),
        exact_floor_root_thermal_transport_upper=report(predictor_transport+nonlinear_transport_remainder),
        every_exact_root_thermal_transport_upper=report(rounding_predictor_transport+nonlinear_transport_remainder),
        nonlinear_thermal_transport_remainder_upper=report(nonlinear_transport_remainder),
        unfitted_point_failure=holdout,
        all_floor_or_ceiling_choices_certified=True,
        number_of_rounding_patterns=str(2**n),
        rounding_pattern_definition='Each saved floor multiplicity per sign may independently be increased by one. For each of the 2^147 patterns the same common energy box contains a unique exact sampled root and obeys the displayed cap.',
        exact_root_definition='Unique zero of the 147 saved scaled full-S equations in the common energy box around saved rational tail energies; multiplicities are the saved exact integers and the frozen24 prefix is fixed.',
        proof='For every floor-or-ceiling pattern the exact dyadic preconditioner B gives ||I-B*DF||_infinity <= contraction < 1 throughout the box. Its initial predictor is bounded by the rounding zonotope norm; that norm plus contraction*radius is below radius. Banach contraction yields an exact sampled root. Invertibility follows from ||I-B*J||<1.',
        scope='Finite entirely integer spectrum with 147 exact sampled full-S equations and one cap, at real energies specified by a unique root. Explicitly fails an unfitted crossing equation. No full modularity or all-accuracy result.',
        hash={**HASH,'frozen24-prefix.csv':PREFIX_HASH,'primal.py':PRIMAL_HASH,
              'certify_motion.py':digest(Path(__file__)),'integer-motion.csv':digest(output/'integer-motion.csv')},
        elapsed_seconds=time.monotonic()-start)
    (output/'motion-certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    for name in ['actual_energy_predictor_norm_upper','generic_inverse_times_residual_upper','generic_to_actual_ratio',
                 'rounding_zonotope_predictor_bound','independent_centered_rounding_coordinate_rms_bound',
                 'nominal_energy_box_radius','contraction_norm_upper','ceiling_choice_derivative_increment_upper','thermal_cap_slack_lower']:
        print(name,result[name],flush=True)
    print('elapsed_seconds',result['elapsed_seconds'],flush=True)


if __name__ == '__main__':
    parser=ArgumentParser()
    parser.add_argument('--precision',type=int,default=2048)
    parser.add_argument('--output-dir',type=Path,default=HERE)
    args=parser.parse_args()
    run(args.precision,args.output_dir)
