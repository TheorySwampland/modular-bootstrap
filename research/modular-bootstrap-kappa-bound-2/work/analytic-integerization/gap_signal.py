"""Certify the conditional gap-signal estimates; no spectrum is constructed."""

import hashlib
import json
from pathlib import Path

from flint import arb, ctx


ctx.prec = 512
ROOT = Path(__file__).resolve().parent


def run():
    pi = arb.pi()
    a, b, t = arb(30), arb(6), arb(2)
    s = arb(1) / 2
    h = arb(134)
    q = t * (-2 * pi * (t - 1 / t) * b).exp()
    assert q < 1

    def vacuum(y):
        return y.sqrt() * (2 * pi * a * y).exp() * (
            1 - (-2 * pi * y).exp()
        ) ** 2

    cap = t.sqrt() * (vacuum(t) - vacuum(1 / t)) / (1 - q)
    absolute_signal = (4 * pi * b - 1) * (-2 * pi * b).exp()
    relative_signal = absolute_signal * (-2 * pi * a).exp()
    displacement_signal = (8 * pi**2 * b - 6 * pi) * (-2 * pi * b).exp()
    bulk_bound = 2 * cap * (1 + 4 * pi * h) * (-2 * pi * (1 - s) * h).exp()
    assert h >= 1 / (2 * pi * (1 - s))
    assert absolute_signal > bulk_bound
    result = {
        "scope": "Conditional first-jet pin signal and bulk-only correction obstruction.",
        "a": "30",
        "gap": "6",
        "thermal_s": "1/2",
        "bulk_change_minimum_energy": "134",
        "absolute_unit_pin_first_jet": absolute_signal.str(55),
        "pin_jet_relative_to_exp_2pi_a": relative_signal.str(55),
        "gap_displacement_first_jet_derivative": displacement_signal.str(55),
        "two_bulk_thermal_cap_jet_bound": bulk_bound.str(55),
        "pin_signal_proved_larger_than_bulk_bound": True,
        "precision_bits": ctx.prec,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (ROOT / "gap-signal.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
