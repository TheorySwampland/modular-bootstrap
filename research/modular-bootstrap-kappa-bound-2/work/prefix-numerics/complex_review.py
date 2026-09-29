"""Replay reserve algebra with independently reconstructed complex kernels.

All output goes to a separate directory. The integer prefix must match exactly,
reported rigorous scalar bounds must overlap, and canonical files stay unchanged.
"""
from argparse import ArgumentParser
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import tempfile

from flint import acb, arb, ctx
import reserve


OUT = Path(__file__).resolve().parent
COMPARED_FIELDS = [
    "original_weight_relative_correction_upper",
    "reserve_relative_rounding_correction_upper",
    "thermal_prefix",
    "thermal_tail",
    "thermal_cap",
    "thermal_cap_strict_slack",
    "certified_augmented_neighborhood_radius_lower",
    "crossing_rounding_error_norm_upper",
    "rounding_budget_over_neighborhood_radius_upper",
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def q(value):
    if isinstance(value, arb):
        return value
    f = Fraction(str(value))
    return arb(f.numerator) / f.denominator


def state(z, energy, spin):
    exponent = acb(0, arb.pi()) * (
        z * (q(energy) + int(spin))
        - z.conjugate() * (q(energy) - int(spin))
    )
    return z.imag.sqrt() * exponent.exp()


def pair(z, energy, spin):
    if spin == 0:
        return state(z, energy, 0)
    return (state(z, energy, spin) + state(z, energy, -spin)) / 2


def complex_vacuum(z):
    qq = (acb(0, 2 * arb.pi()) * z).exp()
    result = (
        z.imag.sqrt()
        * (acb(0, -30 * arb.pi()) * (z - z.conjugate())).exp()
        * (1 - qq) * (1 - qq.conjugate())
    )
    assert result.imag.contains(0)
    return result


def vacuum(x, y):
    return complex_vacuum(acb(q(x), q(y))).real


def build(samples, energy, spin, prefix, precision):
    ctx.prec = precision
    refs = [
        2 * arb.pi()
        * ((30 * (q(e) + int(j))).sqrt() + (30 * (q(e) - int(j))).sqrt())
        for e, j in zip(energy, spin)
    ]
    factors = [ref.exp() for ref in refs]
    matrix, rhs = [], []
    for x, y in samples:
        z = acb(q(x), q(y))
        sz = -1 / z
        scale = (-60 * arb.pi() / z.imag.min(sz.imag)).exp()
        row = []
        for e, j, factor in zip(energy, spin, factors):
            entry = scale * factor * (pair(z, e, j) - pair(sz, e, j))
            assert entry.imag.contains(0)
            row.append(entry.real)
        fixed = [complex_vacuum(z), complex_vacuum(sz)]
        for e, j, n in prefix:
            for signed_spin in ([j] if j == 0 else [j, -j]):
                fixed[0] += n * state(z, e, signed_spin)
                fixed[1] += n * state(sz, e, signed_spin)
        target = scale * (fixed[1] - fixed[0])
        assert target.imag.contains(0)
        matrix.append(row)
        rhs.append(target.real)
    return matrix, rhs, refs


def check(point, prefix, energy, spin, weight):
    z = acb(q(point[0]), q(point[1]))
    sz = -1 / z

    def full(zz):
        result = complex_vacuum(zz)
        for e, j, n in prefix:
            for signed_spin in ([j] if j == 0 else [j, -j]):
                result += n * state(zz, e, signed_spin)
        for e, j, w in zip(energy, spin, weight):
            if j:
                result += (w / 2) * state(zz, e, j)
                result += (w / 2) * state(zz, e, -j)
            else:
                result += w * state(zz, e, 0)
        return result

    residual = full(z) - full(sz)
    assert residual.imag.contains(0)
    relative = residual.real / complex_vacuum(z).real.max(complex_vacuum(sz).real)
    return dict(
        x=point[0], y=point[1],
        residual_interval=residual.real.str(40),
        relative_interval=relative.str(40),
        relative_absolute_log10_upper=float(relative.abs_upper().log() / arb(10).log()),
    )


def main(precision, output_dir):
    original = json.loads((OUT / "frozen24-certificate.json").read_text())
    assert all(digest(OUT / name) == expected for name, expected in original["hash"].items())
    before = {
        name: digest(OUT / name)
        for name in [*original["hash"], "frozen24-certificate.json"]
    }
    if output_dir is None:
        output_dir = Path(tempfile.mkdtemp(prefix="prefix-complex-review-"))
    assert output_dir.resolve() != OUT.resolve()
    # Share the reviewed exact reserve algebra, replacing its entire kernel path.
    reserve.build = build
    reserve.check = check
    reserve.vacuum = vacuum
    result = reserve.certify(precision, output_dir)
    assert (output_dir / "frozen24-prefix.csv").read_bytes() == (OUT / "frozen24-prefix.csv").read_bytes()
    for name in COMPARED_FIELDS:
        assert arb(result[name]).overlaps(arb(original[name])), name
    assert all(digest(OUT / name) == expected for name, expected in before.items())
    print("Complex replay passed; all canonical files unchanged.", flush=True)
    print("Output directory:", output_dir, flush=True)
    print("Independent fitted enclosure:", result["fitted_residual_enclosure_max"], flush=True)
    print("Verifier SHA-256:", digest(Path(__file__)), flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=2304)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    main(args.precision, args.output_dir)
