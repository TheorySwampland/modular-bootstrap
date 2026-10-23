# Affine-neutral a=8 diagnostic

The same compact affine-neutral construction as [the a=4 certificate](affine-neutral-seed.md) has an a=8 successor with a certified continuous annulus floor. Its interior density is not yet corrected exactly, so this cubic profile is not an admissible integer spectrum.

The fixed model uses a=8, D=6/5, C=72/25, seed rows 0 through ±5, and interior rows 0 through ±2. Each interior profile has 32 nodal coefficients; every annulus profile remains cubic. There are 120 coefficients, 115 finite equalities, and five free variables. The full vacuum quartet, protected unit atom, row moments through degree two, and scalar square-root moment are unchanged.

The [original producer](affine-neutral-seed-a8-pilot.py), [coefficient data](affine-neutral-seed-a8-pilot.npz), and [diagnostic](affine-neutral-seed-a8-pilot.json) preserve the first 512-bit equality-elimination solve. Its coarse finite LP was feasible, but the finer floating annulus check was negative. The [budget producer](affine-neutral-seed-a8-budget.py) and [budget output](affine-neutral-seed-a8-budget.json) define and certify the exact affine projection of that original source.

The [adaptive producer](affine-neutral-seed-a8-adaptive.py), [final coefficient data](affine-neutral-seed-a8-adaptive.npz), and [adaptive output](affine-neutral-seed-a8-adaptive.json) retain the same polynomial space. Source integration uses 128 nodes per block. Every candidate is projected exactly onto the affine moments using 4096-bit Arb. A 241-point scan in each annulus row supplies its worst point and two nearby points as new LP constraints. Four solves enlarged the constraint count from 390 to 396, 399, and finally 402.

The final floating scan has floor slack greater than 0.0099999983 times the source scale 3.4830932165414172e16 in every row. The interior point residual is less than 8.305e-10 times that scale. These are diagnostics, not interval bounds on the full density.

For the final exactly projected source before any interior correction, Bernstein integration at 4096 bits certifies

* Compact-source total variation V < 3.419207e19, including the protected atom and both signs of each nonzero row.
* First absolute energy moment M1 < 1.033058e20.
* log(V)/8 < 5.622316, below the exterior reference rate 4π√0.36 = 7.539822369.

The shared [interval producer](neutral-a8-profile.py), [method](neutral-a8-profile.md), and [cubic certificate](affine-neutral-seed-a8-profile.json) subsequently establish the continuous statement at 4096 bits, cosine degree 100, and denominator cutoff 1200:

* The full annulus density minus 0.05 times the full leading vacuum density is greater than 3.1639285e14 in every row.
* The weighted interior residual norm is less than 1.7583283e7.
* Both bounds include the infinite denominator and cosine tails, exact affine projection, and the square-root approximation error.

The annulus bound uses 64 Bernstein cells per row. The residual bound integrates the squared polynomial exactly and adds its rigorously enclosed error in the weighted norm. The direct point scan and the continuous certificate are different evidence, and the latter is the retained result.

A uniform annulus response gain would need to be below approximately 1.7994e7 to fit this cubic profile's global residual bound into its smallest annulus margin. A larger uniform bound is inconclusive for this source; a source-specific correction could be smaller. The independent [degree-six branch](neutral-rich-annulus.md) has a much lower residual and is the preferred exact-correction candidate.

This finite-charge cost does not establish an asymptotic rate. An exact interior correction and its corrected-source tail budget remain separate requirements for this cubic source.
