# Conjecture D — round 11

A constant-vacuum-action protected region gives a larger **conditional** sufficient family.

* Finite checked value: `kappa=9/100=0.09`, `a0=10^10`, `K0=3100000000`.
* Fixed finite-constant endpoint: approximately `0.09007190112257850`.
* Stronger open-family endpoint: `(5 sqrt(5)-11)/2`, approximately `0.0901699437494742410229341718`.
* Complete gap error at the finite tuple: less than `exp(-9000000)`.
* 128 exact rational inequality checks pass at both arithmetic precisions.

Read `analysis.md` for the actual proofs, definitions, inherited premises and limitations. The new region is

`Omega_B = {E>=|J|, E>0, sqrt(E+J)+sqrt(E-J)<=2 sqrt(B)}`.

This changes the compressed inverse and the anchor. It is not an evaluation of the previously adopted spectrum, and no actual moments or nodes are computed. The endpoint is not an impossibility bound or proof of sharp optimality.

## Reproduce

Python standard library only:

```sh
python -B verify_round11.py --verify --replay-prior
python -B verify_round11.py --precision 256 --output verification_256.json --verify
```

Without `--verify`, the selected JSON certificate is regenerated. All decisions use exact Fraction intervals. Display decimals do not decide a check. `inputs/kappa_round10/` preserves the supplied preceding archive and its nested dependencies. `dependency-preservation.json` verifies every archived file byte for byte.

`REVIEW.md` records self-review points, not independent review or formal verification. `manifest.json` binds the delivered files by SHA-256.
