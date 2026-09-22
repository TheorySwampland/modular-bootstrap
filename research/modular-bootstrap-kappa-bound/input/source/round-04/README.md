# Conjecture D: fourth kappa-estimate round

Start with `analysis.md`. It gives the analytic arguments and assumptions.

**Explicit checked value:** kappa = 2.28e-6, K0 = 3,100,000,000.

**Sufficient open endpoint for the fixed new estimates:**
2.28883138144989900634...e-6. This is not a sharp obstruction.

The new inverse/anchor estimates hold for B >= 10,000. Every repair in the
finite starting tuple and its all-larger-K continuation meets this domain.
The same canonical operator, anchor, moment degree, selector requirements,
and recursive repair mechanism are retained. No repository is modified and
no new spectrum is computed; previously adopted levels do not transfer.

## Reproduce

Python standard library only; no network calls and no installed packages needed.

```sh
python verify_round4.py --verify
```

Omit `--verify` to regenerate `verification.json`. There are 121 passing exact
rational-interval comparisons. `replay-summary.json` is the compact replay
output. `higher-precision-replay.json` records successful replay at increased
arithmetic precision; this is not an independent analytic proof.

The arithmetic verifies the sufficient inequalities in the note. The
foundational kernel, arithmetic and Gram/positive-compression statements,
integer-quadrature theorem, and the remaining recursion premises are not
formally verified here. No inverse matrix, moment array, node or energy-level
query is evaluated.
