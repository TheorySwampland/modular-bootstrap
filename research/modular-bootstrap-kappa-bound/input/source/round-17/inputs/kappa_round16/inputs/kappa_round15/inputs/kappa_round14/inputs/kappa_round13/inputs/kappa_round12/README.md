# Round 12: a closer finite point, not a higher asymptotic endpoint

This package contains conditional research on the Conjecture-D modular-repair construction.

- Explicit finite value: `kappa = 901699/10000000 = 0.0901699`.
- Starting parameters: `a0 = 200000000000000000000`, `K0 = 62000000000000000000`.
- Fixed new geometry has sufficient endpoint about `0.0901699276299592072`.
- The stronger open-family endpoint remains `(5 sqrt(5)-11)/2`; it has **not increased** this round.
- Complete gap-error bound at the finite tuple: `< exp(-70000000000000)`.

Read `analysis.md` for the assumptions, adjusted normalization and pointwise bounds, full tail conditions, and the two carefully scoped method-limit arguments. `REVIEW.md` records important audit boundaries.

## Reproduce

The certificate uses only Python's standard library:

```sh
python -B verify_round12.py --verify --replay-prior
python -B verify_round12.py --precision 256 --output verification_256.json --verify
```

There are 131 passed rational comparisons at both supplied precisions. These are numerical checks inside a conditional analytic proof, not formal verification, independent verification of all preceding claims, or a computed spectrum.

`inputs/kappa_round11/` preserves the preceding archive. `dependency-preservation.json` compares its members byte-for-byte against that archive. `manifest.json` hashes the delivered files. `final_replay.txt` and `final_verify_256.txt` record executed verification.

The optional `exploratory/` scripts use NumPy/SciPy and are **not** part of the certificate. Their surrogate assumptions and numerical optimizations establish no operator theorem or nonexistence result.

No repository or adopted-spectrum change was made. Actual source moments, mass ceilings, nodes, inverse matrices and spectral levels remain unevaluated.
