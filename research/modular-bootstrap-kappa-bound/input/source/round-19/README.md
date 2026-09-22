# Round 19: a square-root moment degree for the no-lattice half-open construction

The kappa record is **unchanged**. This package contains a new conditional analytic estimate for the complete modular repair near a rectangular cutoff. Combined with the earlier no-6Theta initialization and half-open node selector, it replaces the old tail degree `ceil(64(a+L))` by `ceil(6 sqrt(a(L+2)))` for `a,L >= 10^6`.

Start with `analysis.md`. Its assumptions are explicit: the canonical kernel, positive Gram identity, quantitative rectangular inverse, full exterior estimates, and prescribed-count quadrature are inherited analytical premises. The numerical verifier checks only the constants and algebraic implications stated there.

## Run the new verifier

From this directory, with Python 3 and its standard library:

```sh
python -B verify_round19.py --verify
python -B verify_round19.py --bits 256 --output verification_256.json --verify
```

Omitting `--verify` regenerates the selected certificate. Both saved certificates were regenerated and recomputed in verify mode. All decisions use exact rational intervals, not the decimal display fields.

## Selected inherited replays

```sh
(cd inputs/round10 && python -B verify_round10.py --verify)
(cd inputs/round13 && python -B verify_round13.py --verify)
```

Only these selected replays are claimed. The original no-Theta/half-open comparison ZIP is included unchanged; it in turn includes the larger round-13 dependency archive. Minimal round-10 and round-13 copies here make the selected replays convenient. `dependency_preservation.json` identifies every copied item, and `replay_results.json` records actual executions.

## Scope

The construction uses the shaped repair for the one initial gap opening and the rectangular repair for all subsequent short cells. This is a new selector/operator history, not the old individual spectrum with smaller numbers substituted. It retains a unique first scalar at shifted energy b and no lattice contribution in the partition function.

No larger kappa, actual node, exact mass ceiling, numerical spectrum, or runtime bound is supplied. The degree reduction does not evaluate or bound the number of nodes, which is set by the integer cell mass. `REVIEW.md` is a self-audit, not an independent referee report.
