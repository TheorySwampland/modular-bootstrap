"""Certify a finite integrality obstruction using actual thermal crossing kernels."""
from hashlib import sha256
import json
from pathlib import Path
from flint import arb, ctx

OUT = Path(__file__).resolve().parent


def main():
    ctx.prec = 256
    pi = arb.pi()
    gap = arb(1)
    cutoff = arb(21) / 20
    tolerance = arb(1) / 10000

    def kernel(t, energy):
        t = arb(t)
        return (-2 * pi * energy / t).exp() / t.sqrt() - t.sqrt() * (-2 * pi * t * energy).exp()

    z = (-3 * pi).exp()
    assert z < arb(1) / 16
    unit = kernel(2, gap)
    ratio = kernel(4, gap) / unit
    ratio_increment = kernel(4, cutoff) / kernel(2, cutoff) - ratio
    high_count_margin = 2 * kernel(2, cutoff) - 3 * unit / 2 - tolerance
    low_count_margin = ratio_increment * (unit / 2 - tolerance) - tolerance * (1 + ratio)
    assert unit > 0 and ratio_increment > 0
    assert high_count_margin > 0 and low_count_margin > 0
    result = {
        'precision_bits': ctx.prec,
        'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'gap': '1',
        'integer_prefix_strict_cutoff': '21/20',
        'component_tolerance': '1/10000',
        'thermal_samples': ['2i', '4i'],
        'source_measure': '(3/2) delta_(E=1,J=0)',
        'monotonicity_sufficient_parameter_interval': z.str(60),
        'unit_u2_interval': unit.str(60),
        'ratio_at_gap_interval': ratio.str(60),
        'ratio_increment_interval': ratio_increment.str(60),
        'count_at_least_two_margin_interval': high_count_margin.str(60),
        'count_at_most_one_margin_interval': low_count_margin.str(60),
        'no_integer_prefix_positive_real_tail_solution': True,
        'scope': 'Actual thermal crossing kernels and a fractional atomic source; this source is not the prescribed Virasoro vacuum. No kappa exclusion is claimed.',
    }
    (OUT / 'certificate.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
