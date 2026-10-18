# Conjecture D: research round 16

The new result is a scalar-only, full-function-space inverse **upper** bound:

\[
\|(P_B^{00})^{-1}\|\le \exp(300\sqrt B),\qquad B\ge1000.
\]

It uses the inherited exact scalar Mellin realization, a support-preserving nonunitary arithmetic inverse, an unconditional explicit reciprocal-zeta estimate, a full Hankel-space propagation bound, and fractional Sobolev interpolation. Together with round 15's opposite-direction bound, it identifies the scalar logarithmic inverse scale as \(\Theta(\sqrt B)\).

**Neither kappa nor a full-spin repair exponent is improved.** The coupled conclusion is a reduction of the linear-in-B exponential inverse rate to the nonzero-spin Schur residual. Read `analysis.md` and `REVIEW.md` for the exact scope and dependencies.

## Reproduce

Python's standard library is sufficient for the numerical checks:

```sh
python -B verify_round16.py --verify
python -B verify_round16.py --bits 256 --output verification_256.json --verify
```

There are 44 exact numerical/algebraic comparisons at each precision. They check constants in the written proof, not the analytic operator theorems themselves.

## Contents

- `analysis.md`: complete new proof and remaining coupled limitation.
- `REVIEW.md`: self-audit of domains and inequality directions, not independent peer review.
- `claims.json`: machine-readable scope and unchanged kappa record.
- `verify_round16.py`, `rational_intervals.py`: exact numerical-constant verification.
- `verification.json`, `verification_256.json`: completed outputs.
- `null_witness_replay.txt`, `scalar_B2_replay.txt`: the two prior certificate replays actually performed.
- `inputs/kappa_round15/`: unchanged prior archive and its nested dependencies.
- `dependency-preservation.json`, `manifest.json`: byte preservation and SHA-256 provenance.

No full recursive replay of all older certificates, numerical spectrum, moments, nodes, repository write, or adopted-instance change is claimed.
