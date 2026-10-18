# Conjecture D — round 9

This package contains a conditional analytical extension of the construction,
not a computed spectrum or a formal verification of the foundational theorems.

## Results

* Explicit finite point: **kappa = 0.01503**, a0 = 10^10, K0 = 3100000000.
* Fixed rational-constant endpoint: 0.015031134411738959222359639666...
* Stronger open-family endpoint: **pi^2 / (4 [64000 log(10001/9999)]^2)**,
  approximately 0.015059821068255609.
* New gap squeeze: a+b <= Delta1 <= a+b+1.

The structural change is to delay the **gap-opening repair itself**. The low
source is still supported only below b, but the repair cutoff is larger. This
preserves the vacuum continuum exactly between b and the repair cutoff and
makes short-cell quadrature available immediately. There is no special long
initialization or one-node-per-row initialization. The all-spin anchor is the
unchanged round-8 anchor. The short-cell degree coefficient can be reduced to 64.

Read `analysis.md` for the proof, inherited premises, changed hypotheses,
all-energy and all-larger-K arguments, and precise limitations. Read
`REVIEW.md` for the checked dependency and scope boundaries.

## Verify

From this directory, using Python's standard library:

```sh
python -B verify_round9.py --verify --replay-prior
python -B verify_round9.py --precision 256 --output verification_256.json --verify
```

There are 73 passed numerical comparisons at each precision. They include
rational interval bounds for the endpoints and the explicit finite parameter
chain. They are not 73 proofs of analytic theorems. The included round-8 and
nested round-4 through round-7 certificates replay successfully; their 57
inherited files are unchanged.

The complete gap-repair relative error at the finite point is less than
exp(-580000). All subsequent short-cell errors have a summable budget. The
first cell still has degree 649619200000, and no actual moments, integer mass
ceilings, or node coordinates were evaluated. No runtime improvement for a
complete spectrum is claimed.
