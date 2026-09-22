# Round 6: Schur-controlled anchors for the Conjecture-D mechanism

Read `analysis.md` for the mathematical derivation, dependencies, exact scope,
and distinction between sufficient endpoints and a sharp obstruction.

Two finite examples, both at a0=10^10 and K0=3100000000:

- Original anchor: kappa=63/1000000; total initial relative error < exp(-2000000).
- Wider anchor [2B,20000B]: kappa=153/500000; total initial relative error < exp(-2600000).

These are conditional parameter families, not computed spectra. The original
kernel and inverse are unchanged. The second case changes the anchor, and
both use new delayed initial-cutoff coefficients. No previously adopted
spectrum or frozen all-m implementation is updated.

## Run

Python standard library only; no network or repository write is performed.

```sh
python verify_round6.py --verify --replay-prior
python verify_round6.py --precision 256 --output verification_256.json --verify
```

Omit `--verify` to regenerate a certificate. Both supplied certificates pass
197 exact-rational comparisons. The prior 146- and 121-check certificates
were replayed. `dependency-preservation.json` records byte-for-byte comparison
with the source round-5 ZIP. Arithmetic check counts do not measure analytic
proof strength; the Schur and pointwise arguments are in the research note.

## Files

- `analysis.md`: complete new derivation and scope.
- `verify_round6.py`, `rational_intervals.py`: reproducible arithmetic checks.
- `verification.json`, `verification_256.json`: rational enclosures and results.
- `SELF_REVIEW.md`: mathematical and scope checks performed in this round.
- `inputs/round5/`: unchanged prior research inputs, including round 4.
- `manifest.json`: SHA-256 bindings of the included files.

The very wide anchor is an analytic device, not a claim of faster spectrum
computation. No actual inverse, cell moment, exact node, or new energy level
was evaluated. Fundamental analytic premises are not formally verified here.
