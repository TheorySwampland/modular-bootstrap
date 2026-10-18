# Round 8: all-spin threshold normalization

The conditional sufficient range is

`0 < kappa < (121/(325*pi*sqrt(49/20)))^2 = 0.005732422459925003498939120...`.

A fully checked finite parameter tuple uses `kappa=573/100000`, `a0=10^10`,
`K0=3100000000`, `R0=12/5`, `R=49/20`, and `B_init=(22/65)^2*a+4`.
Its full initial error is below `exp(-3000000)` and all finite conditions
persist for every larger K. There is one repeated atom per initial spin row;
no actual atom coordinates or masses have been computed.

The new anchor uses all low input spins and normalization strips
`[|J|+B, |J|+10^8*B]`. It is a variant, not the formerly adopted spectrum.
The main gain is a normalized threshold functional bound and a half-inverse
exterior estimate, not a new unconditioned inverse theorem.

Read `analysis.md` for proofs, inherited premises, domains and limitations.
Read `SELF_REVIEW.md` for the principal checks and remaining review boundaries.

Reproduce with Python's standard library:

```sh
python -B verify_round8.py --verify --replay-prior
python -B verify_round8.py --precision 256 --output verification_256.json --verify
```

The new certificate has 135 passed exact rational comparisons, at both
precisions. It is not formal verification of the analytic lemmas or a spectrum.
The preceding package is preserved under `inputs/round7/` with its own inputs.
