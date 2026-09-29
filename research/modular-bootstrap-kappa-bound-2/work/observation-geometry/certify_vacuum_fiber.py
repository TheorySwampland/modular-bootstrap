"""Replay the finite vacuum witness and certify a null packet inside its fiber.

The positive candidates are defined analytically by the reserve system and a
common geometric scalar tail. This verifier checks the source witness, exact
rational observation geometry, explicit packet bounds, and delayed-tail cost.
"""

from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from flint import arb, ctx


HERE = Path(__file__).resolve().parent
PREFIX = HERE.parent / "prefix-numerics"
sys.path.insert(0, str(PREFIX))
from reserve import certify as certify_prefix  # noqa: E402


def ball(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def product(values):
    result = arb(1)
    for value in values:
        result *= value
    return result


def report(value):
    return value.str(55)


def certify(precision):
    with TemporaryDirectory(prefix="modular-vacuum-fiber-") as temporary:
        base = certify_prefix(precision, Path(temporary))
    ctx.prec = precision
    samples = json.loads((PREFIX / "pin20-sample.json").read_text())
    heights = {Fraction(1, 2)}
    for x, y in samples:
        x, y = Fraction(x), Fraction(y)
        heights.update((y, y / (x * x + y * y)))
    assert len(samples) == 146 and len(heights) == 183
    assert min(heights) == Fraction(1, 2) and max(heights) == 2
    assert min(heights - {Fraction(1, 2)}) == Fraction(7, 8)
    assert Fraction(7, 4) not in heights and Fraction(4, 7) not in heights

    cap = arb(base["thermal_cap"])
    radius = arb(base["certified_augmented_neighborhood_radius_lower"])
    conservative_radius = ball(Fraction(684, 10**61))
    tau = ball(Fraction(1, 10**60))
    assert radius > conservative_radius
    assert 6 * tau < conservative_radius
    assert cap > 1 and cap < ball(Fraction(11, 10) * 10**164)

    pi = arb.pi()
    roots = [(-2 * pi * ball(height)).exp() for height in sorted(heights)]
    norm = product(1 + root for root in roots)
    assert norm > 0 and norm < 2**183
    temperature = ball(Fraction(7, 4))
    inverse_root = (-2 * pi / temperature).exp()
    direct_root = (-2 * pi * temperature).exp()
    at_inverse = product(inverse_root - root for root in roots)
    at_direct = product(direct_root - root for root in roots)
    c0 = (-pi).exp() - inverse_root
    d0 = inverse_root - (-7 * pi / 4).exp()
    assert c0 > ball(Fraction(1, 100))
    assert d0 > ball(Fraction(1, 50))
    assert at_inverse < 0
    polynomial_lower = ball(Fraction(1, 100 * 50**182))
    assert -at_inverse > polynomial_lower
    assert abs(at_direct) < 1

    start_energy = 120
    direct = temperature.sqrt() * (-2 * pi * temperature * start_energy).exp() * at_direct
    inverted = (-2 * pi / temperature * start_energy).exp() * at_inverse / temperature.sqrt()
    ratio = abs(direct / inverted)
    assert ratio < ball(Fraction(1, 2))
    ratio_bound = 200 * (-112 * arb(1)).exp()
    assert ratio < ratio_bound and ratio_bound < ball(Fraction(1, 2))
    packet_residual = (direct - inverted) / norm
    packet_lower = ball(Fraction(1, 10**555))
    difference_lower = ball(Fraction(1, 10**615))
    assert packet_residual > packet_lower
    assert tau * packet_residual > difference_lower

    # A candidate with at least half the pair's residual difference must pay
    # this much thermal total variation for a correction supported above H.
    cutoff = 4100
    kernel_prefactor = temperature.sqrt() + 1 / temperature.sqrt()
    cost_lower = difference_lower * (pi * cutoff / 7).exp() / (2 * kernel_prefactor)
    assert kernel_prefactor < 3 and cost_lower > 2 * cap

    return {
        "precision_bits": precision,
        "a": "30",
        "gap": "6",
        "fixed_integer_prefix_cutoff": "24",
        "exact_full_S_sample_count": len(samples),
        "distinct_height_count": len(heights),
        "height_minimum": str(min(heights)),
        "nonanchor_height_minimum": str(min(heights - {Fraction(1, 2)})),
        "height_maximum": str(max(heights)),
        "thermal_cap": report(cap),
        "base_neighborhood_radius": report(radius),
        "adopted_radius": "6.84e-59",
        "packet_scale": "1e-60",
        "augmented_rhs_norm_upper": "6e-60",
        "packet_energy_interval": [120, 303],
        "common_infinite_tail": "sum_{m>=1} 2^(-m) delta_(303+m,0), scaled by 1e-60",
        "new_sample": ["0", "7/4"],
        "polynomial_degree": len(heights),
        "coefficient_l1_norm": report(norm),
        "c0": report(c0),
        "d0": report(d0),
        "inverse_polynomial_value": report(at_inverse),
        "direct_polynomial_value": report(at_direct),
        "direct_over_inverted_ratio": report(ratio),
        "packet_crossing_residual": report(packet_residual),
        "packet_residual_lower": "1e-555",
        "candidate_residual_difference": report(tau * packet_residual),
        "difference_lower": "1e-615",
        "delayed_cutoff": cutoff,
        "kernel_prefactor": report(kernel_prefactor),
        "at_least_one_candidate_correction_cost_lower": report(cost_lower),
        "twice_canonical_cap": report(2 * cap),
        "base_source_hash": base["hash"],
        "verifier_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "An explicit same-vacuum, same-thermal-value positive real pair at 146 fixed samples. Both retain the integer prefix through 24 and a positive infinite scalar tail. At least one admits no signed correction above 4100 with thermal total variation at most twice the canonical cap that restores the new sample. No full modularity, integer tail, all-stage feasibility, or kappa claim.",
    }


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--precision", type=int, default=2048)
    parser.add_argument("--output", type=Path, default=HERE / "vacuum-fiber-certificate.json")
    arguments = parser.parse_args()
    result = certify(arguments.precision)
    arguments.output.write_text(json.dumps(result, indent=2) + "\n")
    print("Certified same-vacuum fiber, packet difference, and delayed-tail cost.")
    print("Difference:", result["candidate_residual_difference"])
    print("Necessary correction cost:", result["at_least_one_candidate_correction_cost_lower"])
