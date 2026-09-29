# Complete angular curve at fixed charge

The proposed infinite-spin extension of the finite angular-grid construction encounters two exact obstructions: the raw Fourier operator does not preserve its natural exponentially weighted space, and at height \(1/2\) the actual vacuum forces additional low radial bulk. This batch does not construct a positive integer spectrum crossing on the whole curve, exclude every such spectrum, or determine \(\kappa_*\).

## Actual-vacuum constraint

[Mandatory low bulk](low-bulk.md) proves that T periodicity and exact S crossing on any open interval of \(x+i/2\) force the first and third logarithmic thermal identities at \(i\). The proof transports the crossing residual to two tangent circles through \(i\), divides by their analytic defining functions, and uses the odd thermal residual. Parity is not assumed. A single finite thermal cap at some \(s<1/2\) suffices for all continuation and derivatives used in this argument.

For every real \(a\ge1\), after removing one unit primary at any positive energy and allowed spin, a positive pure remainder must have positive mass below \(a+1\). For every fixed

\[
C>\frac2\pi+\frac{2e^{-2\pi}}{1-e^{-2\pi}},
\]

the threshold improves to \(a+C\) for all sufficiently large real \(a\), uniformly in the removed unit's energy. The proof uses a monotone ratio of the first and third primary thermal kernels, with the prescribed Virasoro vacuum retained exactly.

Thus a unit gap pin plus bulk entirely at the warm Cardy-exponent saddles \(E\ge4a\) cannot solve the complete height-\(1/2\) curve. Spin-dependent saddle energies and small energy corrections preserving that lower bulk cutoff do not remove the contradiction. This is a positive-real-measure obstruction, so allowing large or noninteger multiplicities does not help. It concerns multiplicity after removing one copy, not the second distinct primary energy.

## Fourier obstruction

[Fourier seam](fourier-seam.md) works at any fixed warm height \(0<v<\sqrt3/2\). For sufficiently large fixed \(a\), the exact cold-vacuum source, including the warm vacuum and unit scalar pin, has alternating \(n^{-2}\) interval Fourier tails. Its sufficiently large even-spin coefficients are negative.

The positive periodized vacuum coefficients instead satisfy

\[
p_{a,v}(n)\sim C_{a,v}|n|^{-1/2}
\exp\!\left[-2\pi v|n|+2\pi\sqrt{2a|n|}\right],
\qquad C_{a,v}>0.
\]

The endpoint mismatch therefore defeats a uniformly small relative perturbation argument at fixed \(a\), even when its pointwise amplitude is exponentially small in \(a\). Every individual cold primary column has some finite-order endpoint mismatch and exits an exponentially weighted Fourier sequence space containing finitely supported inputs. Direct primary periodization also diverges logarithmically. An exact solution would have to cancel these mismatches collectively; the operator obstruction does not exclude that possibility.

## Scope of analytic propagation

[Curve rigidity](curve-rigidity.md) proves that, under absolute convergence at every positive temperature, crossing on an open horizontal interval extends to the entire horizontal line. It then gives an explicit compact signed ordinary measure with pure support, integer spin, any prescribed positive signed gap, full chiral analyticity, and crossing on the complete line, but without full S invariance. The inverse transform is an explicit Bessel density, not a distribution involving derivatives of delta functions.

At height \(1/2\), that example has a nonzero fifth thermal residual coefficient. The first and third identities above therefore do not imply all thermal identities from analytic and group relations alone. The example has negative weights and a continuous component, and has no prescribed vacuum. Whether positivity and discrete integer multiplicity upgrade a complete curve identity to full modularity remains unresolved.

## Review and continuation

[Independent review](review.md) records the proof checks. The result narrows the next construction problem: introduce the required lower radial bulk and enforce collective endpoint matching in a function space that includes it. Merely sending the existing finite-grid construction to infinite angular resolution cannot supply either condition.

The existing finite-grid integer witnesses remain valid under their stated finite-sample quantifiers. No claim about the target's full modular spectrum, exact-gap existence interval, or all-real-\(a\) optimum follows from this batch.
