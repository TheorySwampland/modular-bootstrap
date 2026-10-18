# Conjecture-D kappa optimization, round 7

Read `analysis.md` for the proof and its conditional scope.

Explicit finite values:
- `kappa=107/200000` with the original high initial moment degree.
- `kappa=13/20000` with a first-degree, one-repeated-node initial replacement.

Both use a new continuous threshold anchor on `[B,100000000 B]` and a delayed
initial cutoff. The larger sufficient endpoint is
`0.00065358704383695435407030...`, excluded from the open proof domain.
The explicit examples work at every `K>=3100000000` under the named analytic
premises. No spectrum, actual cell mass, moment, or node coordinate is computed.

Run:

```sh
PYTHONDONTWRITEBYTECODE=1 python verify_round7.py --verify --replay-prior
PYTHONDONTWRITEBYTECODE=1 python verify_round7.py --precision 256 --output verification_256.json --verify
```

The standard-library verifier checks 189 exact rational comparisons. It does
not formally verify analytic theorems. `SELF_REVIEW.md` records the substantive
scope and consistency checks. `inputs/round6/` preserves the preceding package;
`dependency-preservation.json` compares all 28 original files byte for byte.
