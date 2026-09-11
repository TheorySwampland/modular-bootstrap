# Fixed-subspace cut experiment

Date: 11 September 2026. Status: five bounded LP solves at each of two parameter choices, with fresh grids, local minimization, and 80-digit checks. A separate reviewer checked the fixed transform, added-row evaluation, positive row scaling, coefficient reconstruction, and scope. No positivity certificate is produced.

## Finding

The earlier rank-128 degree-48 sampled vacuum lift above one does not survive the first batch of actual negative-point constraints. With the SVD subspace held fixed, its lift falls from \(3.86942\) to \(0.810820\) after 80 cuts, and to \(0.143850\) after four batches. This is a concrete observation about the chosen restricted candidate space. It does not bound the optimum over all 408 elliptic directions.

At degree 24, all 108 basis directions are retained. Its sampled lift was already below one and moves from \(0.677965\) to \(0.676232\). Both final candidates still have negative values on new physical points.

## Fixed coordinate and cut policy

The [new helper](elliptic-cut.py) regenerates the exact initial sampling rule used by the [conditioning experiment](elliptic-conditioning.md):

* Degree 48: \(c=26\), gap \(2.9\), 1274 points from twelve unstaggered Chebyshev nodes per integer spin plus the established near-threshold offsets. The augmented SVD retains its leading 128 directions, with relative singular cutoff \(10^{-8}\).
* Degree 24: \(c=26\), gap \(3.2\), the union of the 32-node unstaggered grid and 101-node staggered grid, including the same near-threshold offsets. All 108 directions are retained. The union has 5795 points.

Both use height \(y=1/\sqrt3\) and the same cutoff formula, basis ordering, column scaling, vacuum augmentation, and SVD implementation as the earlier helper. Every run computes this initial transform exactly once. The transform and its column scale remain fixed as constraints are added.

Initial constraints use the corresponding \(U\) rows from the SVD. A new physical point contributes its original Laguerre kernel row multiplied by the same fixed transform. Each inequality and its thermal offset are divided by the same positive row scale. The script then reconstructs the original polynomial coefficients and reports original-basis residuals after every solve, including their difference from the transformed-row action.

At iteration \(r=0,\ldots,4\), the independent staggered grid uses

$$
N_{\rm grid}=3D+67+19r
$$

nodes per spin, plus the established threshold offsets. The new count changes the interior grid every round. The output records how many validation points are absent from the current training set.

The helper identifies sampled negative local minima at each integer spin and polishes at most the 24 most negative brackets by bounded scalar minimization. Those negative polished points receive priority to cover distinct basins; the remaining cut slots are filled by the most negative unused grid points. Exact duplicate points are discarded. At most 80 points are added per iteration. This is a diversified negative-point policy, not a global sorting of all polished and grid values.

A separate original-basis audit confirmed that every recorded added point has residual below \(-10^{-7}\). No additional LP solve was used for that audit. The final iteration receives a genuinely new grid and local-polishing check even though no further cuts are added.

## Result by iteration

The vacuum lift is normalized so that a value greater than one is necessary for a positive vacuum action. The residual column reports the most negative value found after local polishing; it is not a certified global minimum.

| Iteration | Degree-48 lift | Degree-48 residual | Degree-24 lift | Degree-24 residual |
| --- | --- | --- | --- | --- |
| 0 | \(3.8694203184\) | \(-1998.8658324\) | \(0.6779651416\) | \(-1.0818585731\) |
| 1 | \(0.8108198957\) | \(-343.0259777\) | \(0.6766166193\) | \(-0.1019730859\) |
| 2 | \(0.3292370797\) | \(-19.7647070\) | \(0.6763237327\) | \(-0.4618356519\) |
| 3 | \(0.1570629708\) | \(-13.8665081\) | \(0.6762506909\) | \(-0.2595686758\) |
| 4 | \(0.1438495105\) | \(-1.2479836492\) | \(0.6762323757\) | \(-0.0161737359\) |

Every reported solve returned a numerical optimum. All used one numerical thread, a 20-second solver limit, feasibility tolerances \(10^{-9}\), and small-matrix threshold \(10^{-12}\). The reconstructed vacuum lifts agree with the SVD-coordinate values to the shown precision.

For degree 48, training grows to 1594 points. Its final original training residual is approximately \(-9.95\times10^{-12}\), while the new validation grid has 21,974 points, of which 21,525 were not training points. Polishing finds

$$
(\Delta,J)\approx(3.185391756565283,3),
\qquad \mathcal R\approx-1.2479836492.
$$

The largest row scale grows to approximately 3877, illustrating how the initial SVD sampling failed to represent some inter-node behavior. Rescaling the added inequalities preserves their meaning and keeps the solver coefficients manageable.

For degree 24, training grows to 6049 points. Its final original training residual is approximately \(-3.11\times10^{-10}\), while 8988 of the final 9281 validation points are new. Polishing finds

$$
(\Delta,J)\approx(4.935487995942062,4),
\qquad \mathcal R\approx-0.0161737359.
$$

The worst found residual need not improve monotonically: each iteration optimizes a different candidate and uses a different validation grid. The sampled vacuum objective does decrease as constraints accumulate.

At every iteration the two worst found points and the vacuum action are independently re-evaluated at 80 decimal digits from the reconstructed coefficients. These checks retain the negative signs above. They use the analytic Laguerre recurrence and recomputed transcendental constants, not the transformed constraint rows.

## Artifact and resource

The [degree-48 JSON](elliptic-cut-c26-d48.json) and [degree-24 JSON](elliptic-cut-c26-d24.json) contain initial-grid descriptions, singular values, basis pairs, coefficients at every iteration, every added cut, solver settings, original/transformed discrepancies, fresh-grid counts, polished points, and high-precision checks.

The five degree-48 solves and all validation took about 3.98 seconds, with process peak memory 183.34 MiB. The five degree-24 solves and validation took about 7.69 seconds, with peak 454.63 MiB. The latter repeated dense-solver process used substantially more memory than its matrices alone suggest; process-isolated LP calls would be appropriate for a future continuation with a strict memory cap. No further solves were run after these two bounded experiments.

Reproduce from the repository root with the recorded cached dependencies:

    UV_CACHE_DIR=/private/tmp/modular-bootstrap-c-uv-cache uv run --no-project --offline --with numpy==2.5.3 --with scipy==1.18.1 python research/modular-bootstrap-conjecture-c/work/elliptic-cut.py --degree 48 --gap 2.9 --output research/modular-bootstrap-conjecture-c/work/elliptic-cut-c26-d48.json

    UV_CACHE_DIR=/private/tmp/modular-bootstrap-c-uv-cache uv run --no-project --offline --with numpy==2.5.3 --with scipy==1.18.1 python research/modular-bootstrap-conjecture-c/work/elliptic-cut.py --degree 24 --gap 3.2 --output research/modular-bootstrap-conjecture-c/work/elliptic-cut-c26-d24.json

The initial sampling metadata are sufficient to regenerate the transforms. No earlier script or result file was edited.

## Interpretation

The apparent degree-48 success was caused by missing positivity constraints in the sparse initial sample. It disappears while retaining exactly the same rank-128 polynomial subspace. The omitted 280 directions remain untested by this experiment, so the lift below one gives no impossibility result for the full degree-48 space.

Degree 24 retains the full finite basis mathematically, but floating-point LP optima are not exact dual bounds. Its lift below one is screening evidence only. Neither final candidate has the positive vacuum action needed for exclusion, so expensive positivity certification of those coefficients would not advance Conjecture C.

The finite grids omit dimensions and spins beyond their cutoff. Bounded local minimization does not prove that a bracket contains only one extremum or that every extremum was found. The 80-digit checks certify neither roots nor inequalities. Any future promising candidate still needs exact or interval-controlled continuous extrema and a separate full-tail argument.
