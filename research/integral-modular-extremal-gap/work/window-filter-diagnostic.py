"""Reevaluate the saved true-window filter; no interpolation or charge sweep.

Run with uv run --with mpmath python <this-file> --output <diagnostic.json>.
The arithmetic is high precision, not an interval certificate.
"""

import argparse
import json
from pathlib import Path

import mpmath as mp


def text(value):
    return mp.nstr(value, 40)


class Window:
    def __init__(self, a, gamma):
        self.B = a * gamma
        self.lam = 4 * mp.pi * self.B
        i0 = mp.besseli(32, self.lam)
        i1 = mp.besseli(33, self.lam)
        i2 = i0 - 66 * i1 / self.lam
        self.d0, self.d1 = i0 - i1, i1 - i2

    def normalized_order(self, energy):
        t = mp.sqrt(1 - energy / self.B)
        z = self.lam * t
        i0 = mp.besseli(32, z)
        i1 = mp.besseli(33, z)
        i2 = i0 - 66 * i1 / z
        return (
            (t**32 * i0 - t**-33 * i1) / self.d0,
            (t**33 * i1 - t**-34 * i2) / self.d1,
        )


def run(input_path, precision):
    case = json.loads(input_path.read_text())["case"][0]
    mp.mp.dps = precision
    a = mp.mpf(case["a"])
    kappa = mp.mpf(".15")
    windows = [Window(a, mp.mpf(gamma)) for gamma in case["gamma"]]
    source_orders = [window.normalized_order(kappa * a) for window in windows]
    coefficient = [
        mp.mpf(value) / (orders[0] - orders[1])
        for value, orders in zip(case["normalized_coefficient"], source_orders)
    ]
    tail = mp.fsum(
        abs(value) * mp.exp(-4 * mp.pi * window.B)
        for value, window in zip(coefficient, windows)
    )
    alpha = [value / window.d0 for value, window in zip(coefficient, windows)]
    degree = len(alpha) - 1
    log_normalized = [
        mp.log(abs(value) / mp.binomial(degree, i))
        for i, value in enumerate(alpha)
    ]
    newton_gap = [
        log_normalized[i] - (log_normalized[i - 1] + log_normalized[i + 1]) / 2
        for i in range(1, degree)
    ]
    result = {
        "scope": (
            "High-precision reevaluation of saved coefficients, without another "
            "interpolation solve. No interval enclosure, asymptotic certificate, "
            "or root-location certificate."
        ),
        "input_file": input_path.name,
        "a": case["a"],
        "degree": degree,
        "precision_digits": precision,
        "newton_log_gap_min": text(min(newton_gap)),
        "newton_log_gap_max": text(max(newton_gap)),
        "newton_log_gap_all_negative": all(value < 0 for value in newton_gap),
        "energy": [],
    }
    for x_string in (".15", ".26", ".265", ".27"):
        x = mp.mpf(x_string)
        orders = (
            source_orders if x == kappa
            else [window.normalized_order(a * x) for window in windows]
        )
        terms0 = [value * pair[0] for value, pair in zip(coefficient, orders)]
        terms1 = [value * pair[1] for value, pair in zip(coefficient, orders)]
        terms_v = [
            value * (pair[0] - pair[1])
            for value, pair in zip(coefficient, orders)
        ]
        f0, f1, direct_v = map(mp.fsum, (terms0, terms1, terms_v))
        difference_v = f0 - f1
        record = {
            "x": x_string,
            "log_abs_F32_over_T_over_a": text(mp.log(abs(f0) / tail) / a),
            "log_abs_F33_over_T_over_a": text(mp.log(abs(f1) / tail) / a),
            "log_abs_V_over_T_over_a": text(mp.log(abs(direct_v) / tail) / a),
            "cross_order_gain_over_a": text(
                mp.log(max(abs(f0), abs(f1)) / abs(direct_v)) / a
            ),
            "F32_cancellation_digits": text(
                mp.log10(mp.fsum(abs(t) for t in terms0) / abs(f0))
            ),
            "F33_cancellation_digits": text(
                mp.log10(mp.fsum(abs(t) for t in terms1) / abs(f1))
            ),
            "V_cancellation_digits": text(
                mp.log10(mp.fsum(abs(t) for t in terms_v) / abs(direct_v))
            ),
            "relative_difference_of_two_evaluations": text(
                abs(direct_v - difference_v) / abs(direct_v)
            ),
        }
        if x == kappa:
            record["source_point_residual"] = text(abs(direct_v - 1))
        result["energy"].append(record)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input", type=Path,
        default=Path(__file__).with_name("window-continuum-pilot-scaling.json"),
    )
    parser.add_argument("--dps", type=int, default=300)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(args.input, args.dps)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
