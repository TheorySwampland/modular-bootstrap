# Round 13 research package

Start with `analysis.md`. The new lemma permits the exact critical vacuum
exponent 2 pi in a polynomially weakened error comparison. The explicit
conditional finite value is kappa=0.090169943749 at a0=10^16.

The asymptotic endpoint is **unchanged**: (5 sqrt(5)-11)/2. No value above it,
no exact node, and no complete numerical spectrum is certified here.

`verify_round13.py` checks numerical inequalities in the written conditional
argument. `rational_intervals.py` is preserved from the prior package.
`inputs/kappa_round12/` preserves all prior inputs and verifiers. The
`exploratory/` matrix diagnostics are not used in the theorem or its verifier.

Reproduce:

```sh
python -B verify_round13.py --verify --replay-prior
python -B verify_round13.py --precision 256 --output verification_256.json --verify
```
