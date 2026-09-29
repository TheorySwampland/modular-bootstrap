"""Certify one physical reserve-frame extension budget, not spectral existence.

Run: uv run --with python-flint==0.9.0 python <this-file>
"""

import hashlib
import json
from pathlib import Path

from flint import arb, arb_mat, ctx


ROOT = Path(__file__).resolve().parent
ctx.prec = 1024


def rational(n, d=1):
    return arb(n) / d


def run():
    pi = arb.pi()
    s = rational(1, 4)
    cutoff = arb(100)
    shell_width = arb(1)
    packet_width = rational(1, 4)
    angular_count = 5
    spin = tuple(range(-2, 3))
    radial = (rational(1, 2), rational(2, 3))
    density_floor = arb(20_000_000)
    beta_cap = 2 * pi * s
    packet_count = len(radial) + 1

    def integrated(rate, packet):
        start = packet_width * packet
        stop = packet_width * (packet + 1)
        return ((-rate * start).exp() - (-rate * stop).exp()) / rate

    columns = [(j, packet) for j in spin for packet in range(packet_count)]
    rows = [[integrated(beta_cap, packet) for _, packet in columns]]
    samples = []
    # For each radial value: one real x=0 row, and sqrt(2)-weighted
    # real/imag rows at x=1/5 and 2/5. Negative x rows are conjugates.
    squared_shell_bound = ((2 * cutoff + 1) * (beta_cap * shell_width).exp()) ** 2
    for v in radial:
        beta = 2 * pi * v
        for angular in range(3):
            x_prime = rational(angular, angular_count)
            denominator = x_prime**2 + v**2
            x = -x_prime / denominator
            y = v / denominator
            alpha = 2 * pi * y
            gamma = alpha - beta
            assert gamma > 0
            amplitude = (y / v).sqrt()
            attenuation = amplitude * (-gamma * cutoff).exp()
            real_row, imaginary_row = [], []
            for j, packet in columns:
                dominant = integrated(beta, packet)
                correction = attenuation * integrated(alpha, packet)
                real_row.append(
                    dominant * (2 * pi * x_prime * j).cos()
                    - correction * (2 * pi * x * j).cos()
                )
                imaginary_row.append(
                    dominant * (2 * pi * x_prime * j).sin()
                    - correction * (2 * pi * x * j).sin()
                )
            shell_bound = (2 * cutoff + 1) * (
                (beta * shell_width).exp()
                + attenuation * (alpha * shell_width).exp()
            )
            if angular == 0:
                assert all(value.contains(0) for value in imaginary_row)
                rows.append(real_row)
                squared_shell_bound += shell_bound**2
            else:
                rows.append([arb(2).sqrt() * value for value in real_row])
                rows.append([arb(2).sqrt() * value for value in imaginary_row])
                # The pair +/-x contributes twice the squared complex norm.
                squared_shell_bound += 2 * shell_bound**2
            samples.append(
                {
                    "s_image_x": x_prime.str(30),
                    "s_image_y": v.str(30),
                    "physical_x": x.str(30),
                    "physical_y": y.str(30),
                    "include_conjugate_partner": angular > 0,
                }
            )

    matrix = arb_mat(rows)
    assert matrix.nrows() == 11 and matrix.ncols() == 15
    gram = matrix * matrix.transpose()
    determinant = gram.det()
    assert determinant > 0
    inverse = gram.inv()
    inverse_row_bound = arb(0)
    for i in range(inverse.nrows()):
        row_bound = sum(
            (inverse[i, j].abs_upper() for j in range(inverse.ncols())),
            arb(0),
        )
        inverse_row_bound = inverse_row_bound.max(row_bound)
    singular_lower = (1 / inverse_row_bound).sqrt()
    shell_bound = squared_shell_bound.sqrt()
    correction_l2_bound = shell_bound / singular_lower
    assert correction_l2_bound < density_floor / 2
    reserve_thermal_mass = (
        angular_count
        * density_floor
        * (-beta_cap * cutoff).exp()
        * (1 - (-beta_cap * packet_width * packet_count).exp())
        / beta_cap
    )
    report = {
        "scope": (
            "Conditional physical finite-frame certificate. Any positive real "
            "candidate with the specified reserve densities can absorb downward "
            "rounding of its (99,100] shell while preserving these samples and "
            "the s=1/4 cap exactly. No modular seed or all-stage family is supplied."
        ),
        "cutoff": "100",
        "shell": ["99", "100"],
        "thermal_s": "1/4",
        "reserve_spin": list(spin),
        "reserve_energy_interval": ["100", "403/4"],
        "reserve_density_floor_each_spin": "20000000",
        "density_packet_width": "1/4",
        "packet_count_each_spin": 3,
        "independent_real_crossing_equations": 10,
        "additional_cap_equations": 1,
        "matrix_shape": [11, 15],
        "gram_determinant_interval": determinant.str(60),
        "smallest_singular_value_lower_bound": singular_lower.str(60),
        "scaled_shell_error_norm_upper_bound": shell_bound.str(60),
        "density_correction_euclidean_norm_upper_bound": correction_l2_bound.str(60),
        "density_change_proved_below_half_reserve": True,
        "required_reserve_thermal_mass": reserve_thermal_mass.str(60),
        "sample": samples,
        "precision_bits": ctx.prec,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (ROOT / "frame-certificate.json").write_text(json.dumps(report, indent=2) + "\n")
    print("certified", report["matrix_shape"], "physical reserve frame")
    print("minimum singular lower:", report["smallest_singular_value_lower_bound"])
    print("required density correction:", report["density_correction_euclidean_norm_upper_bound"])


if __name__ == "__main__":
    run()
