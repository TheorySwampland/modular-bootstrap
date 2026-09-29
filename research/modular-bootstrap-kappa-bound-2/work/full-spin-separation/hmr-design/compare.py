# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3,<2", "numpy", "scipy"]
# ///
"""Compare recorded HMR quadratures and the exact endpoint pair in log scale."""

import importlib.util
import json
from pathlib import Path

import mpmath as mp


mp.mp.dps = 100
directory = Path(__file__).resolve().parent
low = json.loads((directory / "sample-20.json").read_text())
high = json.loads((directory / "sample-28.json").read_text())
lo_record = low["record"][0]
hi_record = high["record"][0]
lo_value = {item["E"]: item for item in lo_record["value"]}
hi_value = {item["E"]: item for item in hi_record["value"]}

spec = importlib.util.spec_from_file_location("endpoint_design", directory.parent / "design" / "design.py")
endpoint_design = importlib.util.module_from_spec(spec)
spec.loader.exec_module(endpoint_design)
A = mp.mpf(high["A"])
cold = endpoint_design.Endpoint(".1", str(A))
warm = endpoint_design.Endpoint(".15", str(A))
log_epsilon = mp.log(640) + warm.logK - cold.logK + (warm.d - cold.t) * 100 * A
log_denominator = mp.log1p(-mp.exp(log_epsilon))


def endpoint_pair(energy, spin):
    sc, lc = cold.log_primary(energy, spin)
    sw, lw = warm.log_primary(energy, spin)
    largest = max(lc, lw + log_epsilon)
    normalized = -sc * mp.exp(lc - largest) + sw * mp.exp(lw + log_epsilon - largest)
    return int(mp.sign(normalized)), largest + mp.log(abs(normalized)) - log_denominator


def nstr(value):
    return mp.nstr(value, 40)


quadrature_difference = []
for energy, item in lo_value.items():
    refined = hi_value[energy]
    old = item["omega_over_vacuum"]
    new = refined["omega_over_vacuum"]
    quadrature_difference.append({
        "E": energy,
        "same_sign": old["sign"] == new["sign"],
        "sign_order20": old["sign"],
        "sign_order28": new["sign"],
        "log_abs_change": nstr(mp.mpf(new["log_abs"]) - mp.mpf(old["log_abs"])),
    })

comparison = []
lower = []
upper = []
for energy_text, item in hi_value.items():
    energy = mp.mpf(energy_text)
    h = item["omega_over_vacuum"]
    for spin in (0, 3):
        fs, fl = endpoint_pair(energy, spin)
        log_ratio = fl - mp.mpf(h["log_abs"])
        requirement = None
        if fs < 0 and h["sign"] > 0:
            requirement = "lambda_at_least"
            lower.append((log_ratio, energy_text, spin))
        elif fs > 0 and h["sign"] < 0:
            requirement = "lambda_at_most"
            upper.append((log_ratio, energy_text, spin))
        comparison.append({
            "E": energy_text,
            "J": spin,
            "F_sign": fs,
            "log_abs_F": nstr(fl),
            "H_sign": h["sign"],
            "log_abs_H": h["log_abs"],
            "repair_requirement": requirement,
            "log_ratio": nstr(log_ratio),
        })


def log_x(d):
    return mp.loggamma(4 * d + 4) - (8 * d + 5) * mp.log(2) - 3 * mp.loggamma(d + 1) - mp.loggamma(d + 2)


tail_bessel = []
d0 = mp.mpf(hi_record["d0"])
gamma = mp.mpf(113703) / 10**7
for item in hi_record["value"]:
    energy = mp.mpf(item["E"])
    if energy < 10000:
        continue
    phase = energy - A - mp.mpf(".125")
    twice = mp.nint(2 * phase)
    cosine = mp.mpf((-1) ** int(twice)) if 2 * phase == twice else mp.cos(2 * mp.pi * phase)
    estimate = mp.mpf(0)
    for channel in (0, 1):
        d = d0 + mp.mpf("1.5") * channel
        D = 8 * A + 4 * channel + 2
        coefficient = 32 * mp.pi * mp.exp(log_x(d) - log_x(d0)) * (1 - 4 * gamma * d / (d + 1)) * mp.mpf(65536) ** hi_record["M"]
        estimate += (1 + (-1) ** channel * cosine) * coefficient * 2 * mp.besselk(0, 2 * mp.pi * mp.sqrt(D * energy))
    tail_bessel.append({
        "E": item["E"],
        "exact_formula_quadrature_sign": item["omega_over_X0"]["sign"],
        "log_quadrature_over_local_Bessel_model": nstr(mp.mpf(item["omega_over_X0"]["log_abs"]) - mp.log(estimate)),
        "scope": "Asymptotic local model is a normalization check, not an error certificate.",
    })

obstruction = None
if lower and upper:
    lower_max = max(lower)
    upper_min = min(upper)
    obstruction = {
        "lower_sample": {"log_lambda": nstr(lower_max[0]), "E": lower_max[1], "J": lower_max[2]},
        "upper_sample": {"log_lambda": nstr(upper_min[0]), "E": upper_min[1], "J": upper_min[2]},
        "log_lower_minus_log_upper": nstr(lower_max[0] - upper_min[0]),
        "sampled_feasible_lambda_interval": bool(lower_max[0] <= upper_min[0]),
        "status": "Numerical necessary-condition comparison only; quadrature errors are not certified.",
    }

print(json.dumps({
    "status": "UNCERTIFIED_FINITE_CHARGE_DIAGNOSTIC",
    "A": int(A),
    "log_epsilon": nstr(log_epsilon),
    "vacuum_log_change": nstr(mp.mpf(hi_record["vacuum_over_X0"]["log_abs"]) - mp.mpf(lo_record["vacuum_over_X0"]["log_abs"])),
    "matched_quadrature_comparison": quadrature_difference,
    "endpoint_pair_comparison": comparison,
    "tail_Bessel_normalization_check": tail_bessel,
    "sampled_repair_obstruction": obstruction,
}, indent=2))
