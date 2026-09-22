# Conjecture-D kappa analysis, round 5

Read `analysis.md` for the proofs and scope.

Two sufficient parameter endpoints are established, conditional on the stated analytic premises:

- Retain `B_init=2U+4`: endpoint about `1.94820764488261965e-5`; finite example `kappa=1.94e-5`.
- Use `B_init=(27/1000)^2*a+4`: endpoint about `4.14607595605201829e-5`; finite example `kappa=4.14e-5`.

Both finite examples use `a0=10^10`, `K0=3100000000`, and extend to every larger K at their respective fixed kappa. The second changes the common initial repair cutoff; it is not claimed to preserve the earlier spectrum. No new spectrum or node was computed.

Run the exact-rational arithmetic certificates with the Python standard library:

```sh
python verify_round5.py --verify --replay-prior
python verify_round5.py --precision 256 --output verification_256.json --verify
```

The default and higher-precision certificates each contain 146 passing numerical comparisons. The included preceding round's 121 comparisons are also replayable. These certificates are not formal proofs of the canonical/Gram/inverse/anchor/quadrature premises.

`manifest.json` records SHA-256 hashes. No repository or earlier working file was modified.
