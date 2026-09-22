# Conjecture D — round 18

This package **does not raise kappa**. It gives an exact even all-spin thermal
null vector and two-sided exponential-scale estimates for the full shaped
inverse and its spinning Schur residual:

- lower inverse bound: `exp(4*pi*B)/(2^61*B^10)`;
- upper inverse bound: `10^162*B^14*exp(25.134*B)` for `B>=10^6`;
- limiting rate bounds: `4*pi <= liminf <= limsup <= 8*pi`.

The proofs, their domains and inherited premises are in `analysis.md`.
There is also a necessary lower bound for actual modular repairs, and a
source-specific overlap calculation. No new spectrum is computed.

Run `python -B verify_round18.py --verify` and, for the higher-precision result,
`python -B verify_round18.py --bits 256 --output verification_256.json --verify`.
These check numerical constants, not functional-analytic theorems.

The preceding archive is preserved as `inputs/round17.zip`. The only historical
certificate replayed in this round is the round-16 scalar constant checker;
its files and actual output are included. No repository file was changed.
