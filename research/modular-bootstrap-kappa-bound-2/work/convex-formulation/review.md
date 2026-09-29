# Independent review

Two separate reviewers checked the arguments in [the formulation note](duality.md), after reading the unit entry and complete problem statement. Neither review assumed the old repair construction or an external modular-functional theorem.

## Cone review

The first reviewer checked the coercive imaginary-axis inequality, compactness, tail passage, product-space separation, and extension from the dense observation set to full \(S\) crossing.

The review found no gap, with these essential hypotheses retained:

* The gap is strictly positive. This makes \(y\exp[-2\pi g(y-1/y)]<1\) at sufficiently large imaginary heights.
* The spectral domain has \(|J|\le E\) and integer \(J\), so bounded-energy sets are compact and have only finitely many spin rows.
* The countable observation set is dense and contains imaginary heights tending to infinity.
* Thermal tail bounds are used to pass crossing kernels to the vague limit; local vague convergence alone would not suffice.
* The functionals supplied by separation have finite support in observation coordinates, but their positivity condition remains global on an unbounded spectral domain.

The reviewer also verified that integer candidate crossing images and the fixed exact-gap integer subclass are closed, since bounded local counting mass and a unit boundary atom survive subsequences. These sets need not be convex.

## Rigidity review

The second reviewer checked the homogeneous no-positive-gap obstruction, finite-total-variation modular rigidity, and the finite-mass crossing-fiber corollary. The modular-orbit argument with \(\gamma_N=\left(\begin{smallmatrix}1&0\\N&1\end{smallmatrix}\right)\) correctly forces a finite-variation homogeneous transform to vanish. Fourier projection and Laplace uniqueness then force the measure to vanish.

The reviewer confirmed the nonconvexity witness using \(\delta_{(g,0)}\), \(2\delta_{(g,0)}\), and their fractional midpoint. The claim concerns candidate spectra before imposing the particular vacuum equation, rather than the singleton crossing image of already feasible spectra.

The reviewer supplied a boundary counterexample showing why the positive-gap hypothesis in the fiber corollary must not be dropped. Define the Narain theta measure

\[
\nu_R=\sum_{m,n\in\mathbb Z}
\delta_{((m^2R^2+n^2/R^2)/2,mn)},\qquad R>0.
\]

Its reduced theta transform is modular invariant by Gaussian Poisson summation, the origin has multiplicity one, and every nonzero atom has even multiplicity because \((m,n)\mapsto(-m,-n)\) preserves the spectral point. Thus

\[
\mu=\frac12(\nu_R+\delta_{(0,0)}),\qquad
\sigma=\frac12\delta_{(0,0)}
\]

satisfy \(A\mu=A\sigma\). Here \(\mu\) is a positive integer spectrum and \(\sigma\) is a finite fractional measure, but \(\mu\ne\sigma\). The difference \(\nu_R/2\) has infinite total variation, so finite-variation rigidity is not contradicted.

## Evidence status

These are independently checked mathematical derivations. They provide neither an actual spectrum above the current conditional baseline nor a new universal numerical bound on \(\kappa_*\). They are independent of the conditional upstream assumptions P1–P4, and establish only the structural claims explicitly stated in the formulation note.
