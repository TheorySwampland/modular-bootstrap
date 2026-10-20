"""Freeze the contact LP candidate with integer shapes and rational weights."""
from __future__ import annotations
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import sys
sys.dont_write_bytecode = True
import importlib.util
import json
import hashlib
from fractions import Fraction
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("freeze_helper", BASE / "angular-contact-search.py")
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

source_path = BASE / "angular-contact-search.json"
source = json.loads(source_path.read_text())["record"][-1]["report"]
shape = np.array([[round(x["J"]), round(x["B"])] for x in source["shape"]])
numerator = [round(x["n"] * .995 * 10**12) for x in source["shape"]]
weight = np.array(numerator) / 10**12
report = c.h.root_report(shape, weight, .8965)
R = np.ceil(c.s.nome(1 - report["root"]) * 1.00005 * 10**10) / 10**10
rv = c.s.nome(report["root"])
vband = [np.floor((rv - .0001) * 10**10) / 10**10,
         np.ceil((rv + .0001) * 10**10) / 10**10]
primary = c.challenge(shape, weight, 1e-5, R, 135,
                      np.array([[x["point"][0], x["point"][1]]
                                for x in json.loads(source_path.read_text())["record"][-1]["primary_peak"]]))
vacuum = c.challenge(shape, weight, *vband, 21, np.empty((0, 2)))
frozen = [{"J": int(J), "B": int(B), "n": str(Fraction(int(n), 10**12))}
          for (J, B), n in zip(shape, numerator)]
result = {"status": "FROZEN_EXACT_INPUT_NUMERICAL_CANDIDATE_NOT_CERTIFIED",
          "source": source_path.name, "source_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
          "rounding_rule": "nearest integer J,B; weights times .995 then nearest multiple of 1e-12",
          "relative_strength_uncertainty": "1/1000",
          "primary_radial_upper": str(Fraction(str(R))),
          "vacuum_radial_domain": [str(Fraction(str(x))) for x in vband],
          "primary_maximum_list": primary, "vacuum_maximum_list": vacuum,
          **report, "shape": frozen}
(BASE / "angular-contact-candidate.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"root": report["root"], "mu": report["mu_reflect"],
                  "primary": primary[0], "vacuum": vacuum[0],
                  "negative_vacuum_cell_gap": report["negative_vacuum_cell_gap"],
                  "R": R, "vband": vband}), flush=True)
