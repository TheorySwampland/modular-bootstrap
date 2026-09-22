# Conjecture D — round 10

An energy-dependent modular-repair estimate increases the conditionally proved
explicit gap parameter to **kappa = 0.01805**. After optimizing the sufficient
error model and choosing fixed propagation geometry before the large-K limit,
the open-family endpoint is the positive root of

`8*kappa^3 + 76*kappa^2 + 54*kappa - 1 = 0`,

approximately `0.01805866865325651401794552`.

Read `analysis.md` for the complete proof, its inherited assumptions, and the
changes to the all-spin anchor. The polynomial equation is not a universal
spectral obstruction. No spectrum has been numerically constructed.

## Verify

Python's standard library is sufficient:

```sh
python -B verify_round10.py --verify --replay-prior
python -B verify_round10.py --precision 256 --output verification_256.json --verify
python -B verify_bundle.py
```

Omitting `--verify` regenerates the corresponding numerical certificate. All
comparisons use exact rational intervals. The reports are numerical inequality
checks supporting the conditional analytic proof, not formal verification of
the canonical continuation, Gram identity, or quadrature theorem.

## Files

`analysis.md` contains the argument. `SELF_REVIEW.md` identifies the main
mathematical review points. `verification.json` and `verification_256.json`
record 110 passed numerical comparisons. `inputs/kappa_round9/` preserves the
complete previous research package, including earlier dependencies. The
preservation report compares every input to the original provided ZIP.

At the explicit tuple, `a=10^10`, `b=180500000`, `B_gap=1242000000`, and the
complete gap-error logarithm is bounded above by approximately -41846.14135.
All larger K at the same parameters and all later cell energies are covered
by the stated monotonicity proofs. No new actual mass, node, or energy level
is evaluated, and no repository file or adopted instance is changed.
