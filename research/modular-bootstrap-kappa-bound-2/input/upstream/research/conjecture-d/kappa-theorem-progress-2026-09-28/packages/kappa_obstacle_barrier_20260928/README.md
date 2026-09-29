# Modular bootstrap — lower bound and obstacle comparison

Research date: 2026-09-28. Repository commit:
`9116027bf2876591a0283459e8a1dd0d26270f43`.
No manuscript or repository changes.

## Results and scope

* **Conditional existence:** for each fixed `0 < kappa <= 0.142351`, every sufficiently
  large **real** `a` admits a spectrum in `U_(12a+1)` with **exact** shifted gap `kappa*a`.
  This retains the previous P1–P4 assumptions; their foundations were not independently
  re-proved. The numerical improvement over 0.14235 is `10^(-6)`.
* **New analytic obstruction:** the critical saturated solution extends as a continuous
  superharmonic majorant across its contact set. It bounds arbitrary finite unions of
  real compensation intervals and finite regular outer domains satisfying the stated
  strict harmonic-envelope inequalities. At `q=12.56656`, their threshold is
  `0.1423516644467403558...`. **This is not an upper bound on kappa-star or all spectra.**

## Read

`report.md`: finite construction, complete parameter conditions, closure, and all 40 gauge coefficients.

`obstacle_barrier.md`: normal derivative, distributional Laplacian, least-superharmonic
majorant, and the precise arbitrary-support comparison theorem.

`proof-map.md`: dependency and limitation ledger.

## Reproduce

Python 3, standard library only:

```sh
python3 verify.py --output validation.json --certificate-output certificate.json
python3 check_saved_certificates.py --output certificate_recheck.json
python3 verify_obstacle_constants.py --output obstacle_validation.json
```

Expected: 61/61 main checks; independent coefficient check passes; 14/14 obstacle-constant checks.
The main certificate includes 624 **whole source intervals**, not point samples.
Target control is an exact potential identity and lower polynomial. Circle control is
an all-angle Fourier coefficient norm plus a rigorous infinite-series remainder.
The new obstacle theorem is proved analytically, not by these arithmetic checks.

Candidate gauge design is separately reproducible:

```sh
python3 prepare_background.py
python3 design_gauge.py --certificate background_design_input.json --output gauge_design.json
```

The design solver only proposes coefficients. The existence proof uses fixed rational
coefficients and independently recomputed outward bounds, not solver status.

Prior certificate replay:

```sh
PYTHONPATH=. python3 inputs/verify.py --output prior_replay.json --certificate-output prior_certificate_replay.json
cmp inputs/validation.json prior_replay.json
cmp inputs/certificate.json prior_certificate_replay.json
python3 inputs/check_saved_certificates.py inputs/certificate.json --output prior_checker_replay.json
PYTHONPATH=. python3 inputs/verify_global_model.py --output prior_model_replay.json
cmp inputs/global_model_validation.json prior_model_replay.json
```

Not supplied or claimed: numerical a0, actual multiplier quantiles or primary spectrum,
independent P1–P4 foundational audit, universal spectral optimality, or a proof at 0.15.
