# Independent disjunctive certificate review

## Verdict

The compactness, finite disjunction, continuum support approximation, and auxiliary thermal example in [the report](REPORT.md) pass independent review. The [verifier](certify.py) was replayed with `python-flint==0.9.0`; the resulting [certificate](certificate.json) is byte-for-byte identical to the saved file. A separate agent independently verified the two thermal margins at 200-bit precision.

One explanatory sentence required qualification: the convex hull of a capped integer feasible set need not equal its capped positive real relaxation. The proof does not use that claim. The familiar convex-hull identity applies to the uncapped finite atomic image, with closure as needed; it should not be asserted for the capped prefix class. This correction was communicated to the author before approval of the integrated statement.

No actual Virasoro-vacuum exclusion, efficient algorithm, existence construction, or change to a κ bound follows from this result.

## Compactness check

The thermal cap gives a uniform bound on measure mass in every compact energy interval. The support space is locally compact and has only finitely many spin sectors on each such interval. Vague subsequential compactness follows, and lower semicontinuity of the positive thermal integral preserves the cap.

Integrality is correctly imposed on the open set E<H. Bounded local integer mass cannot converge to a fractional or diffuse measure in that open set; atoms may collide, leave compact subsets, or reach H. Fractional mass at H remains allowed. The pin is retained by taking a constant-spin subsequence and extracting the positive remainder after subtracting one unit atom. The finite disjunction over all allowed gap spins is necessary for an exclusion of the full exact-gap class, and is included.

The crossing moments are continuous on the capped class because every sampled modular height strictly exceeds s. The uniform exterior estimate tends to zero before passing from vague convergence to convergence of the complete moments. The report correctly excludes equality of a sampled height with s from this argument.

Increasing H and adding exact sample equations gives nested compact classes. A point in their intersection is integer on every finite energy interval and obeys dense local crossing with the same cap and gap pin. The previously proved local criterion then gives full crossing and all-temperature convergence. Thus nonexistence forces an empty finite stage. A universal cap is required to infer unrestricted nonexistence; an arbitrary prescribed cap gives only capped nonexistence. The report makes this distinction explicitly.

## Prefix and tail check

The prefix count bound includes multiplicity. The finite list of spins, finite list of possible counts, closed energy intervals, and closed cap condition give a finite union of compact parameter spaces. Boundary atoms at H create duplicate representations but no additional measures: they may instead be absorbed into the real tail. Conversely the integer restriction of any admissible measure to E<H gives an allowed prefix.

The weighted feature w tends uniformly to zero at infinity, including along unbounded spin. Its image together with zero is compact. Its convex hull is therefore compact in the finite-dimensional moment space and consists of finite convex combinations. Assigning unused thermal budget to zero proves that the possible tail vectors are exactly B times this convex hull. The finite representation converts back to actual finite-energy real atoms; the zero coordinate requires no atom at infinity. The zero-budget case is also correct.

For each prefix, the sign in the support-function criterion is correct: membership of −r in the tail set implies λ·r+B h(λ)≥0 for every λ. Failure of membership gives a strictly negative value for some λ by strict separation from a compact convex set.

Continuity in the prefix variables and compactness produce a finite menu. Taking the maximum of the continuous minimum of its finitely many inequalities gives a uniform strictly negative margin. Rational approximation of the separators preserves strict separation because the feature hull is bounded. Replacing each support function by a sufficiently close conservative rational upper bound also preserves the margin, since 0≤B≤M.

The resulting disjunction must cover every allowed prefix. A separator for one optimized prefix, a finite list of sampled prefixes, or an energy grid alone is insufficient.

## Computable certificate check

The exterior support bound is uniform in spin, so the energy cutoff permits a finite spin enumeration without discarding uncontrolled modes. Differentiating the weighted kernel at fixed spin gives exactly the stated derivative bound; the oscillatory phase does not depend on E. The mesh error is therefore controlled uniformly on the retained intervals. Exterior decay, mesh refinement, and arithmetic refinement yield arbitrarily tight global support enclosures.

For rational input parameters and samples, the proposed prefix-box check is complete in principle. Each box point either lies strictly outside the cap or satisfies a strictly negative menu inequality. These open conditions cover the compact union of coordinate boxes, so sufficiently fine interval subdivision certifies them. Feasible cap-boundary points are covered by the strict menu inequality; they need not be rejected by a strict cap test. The menu inequalities can be evaluated continuously on the full boxes even where B becomes negative, while correctness is asserted only on B≥0.

This is a semidecision statement with no useful complexity bound. In particular, the potentially very large count and spin bounds are finite, not computationally small.

## Thermal example check

For E≥1, put q=e^(−3πE). Then

\[
u_2'(E)=-\frac{\pi}{\sqrt2}e^{-\pi E}(1-8q)<0.
\]

The logarithmic derivative of r=u₄/u₂ obeys

\[
\frac{r'}{\pi r}
=\frac12+\frac{30e^{-15\pi E/2}}{1-4e^{-15\pi E/2}}
-\frac{6q}{1-2q}
>\frac1{14}>0,
\]

using q<1/16. Positivity of both kernels follows from the same elementary bound.

If the integer prefix contains at least two unit atoms, its u₂ moment alone exceeds the target tolerance. If it contains at most one, the tail must supply at least u₂(1)/2−ε in u₂ moment. Its ratio r is at least r(H), while the prefix ratio is at least r(1). Consequently the residual u₄−r(1)u₂ exceeds the largest value allowed by the two componentwise tolerances. These alternatives exhaust all finite prefix counts. Finiteness of the displayed moments excludes an infinite integer count on the bounded prefix interval.

The certified margins are

\[
0.006296829640873974786\ldots>0,
\qquad
0.003774882591960033373\ldots>0.
\]

Spin does not affect these thermal kernels. Positive tail mass at H is covered by the non-strict ratio inequality. No cap is used, so an additional cap preserves the obstruction; a claim of feasible real relaxation under that cap must allow the explicit fractional source. A retained unit gap atom means at least one unit of mass, so the source 3δ₁/2 still meets that relaxed pin requirement.

The example establishes an integrality obstruction for the specified auxiliary atomic source. It does not substitute that source for the prescribed vacuum, and proves no new target exclusion.
