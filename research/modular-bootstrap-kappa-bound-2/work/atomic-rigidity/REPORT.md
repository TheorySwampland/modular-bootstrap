# Atomic arithmetic boundary

The real-coefficient atomic problem has explicit counterexamples to scalar determination. The integer problem has a new rigidity theorem under finite holomorphic separation rank. These conclusions concern homogeneous modular directions; they do not construct a positive partition with its required vacuum and do not determine \(\kappa_*\).

## Real construction

[The explicit construction](construction.md) gives a nonzero homogeneous modular function

\[
F(\tau)=\sqrt{\operatorname{Im}\tau}
\sum_{E,J}d(E,J)e^{-2\pi E\operatorname{Im}\tau+2\pi iJ\operatorname{Re}\tau}
\]

whose coefficients are real and signed, whose support is locally finite, and whose scalar sector vanishes identically. It has integer spin and

\[
E\ge |J|+\frac1{12},\qquad
E\in\frac1{12}+\frac13\mathbb Z,
\qquad E_{\rm gap}=\frac{13}{12}.
\]

Its absolute thermal sum converges at every positive temperature. For each fixed \(a>0\), it obeys a bound of the form \(D_a t^{-1}e^{2\pi a/t}\); a nonzero rescaling fits any prescribed positive \(D_a\) at that fixed \(a\).

The construction integrates \(\eta^4\) to an affine modular coordinate. A reflection-odd orbit of Fourier characters on the hexagonal torus supplies an entire two-variable kernel. A single orbit has finite separation rank; a normally convergent Gaussian sum of distinct orbits has infinite rank. The latter has thermal growth at most a power of \(1/t\) times \(\exp(C\log^2(1/t))\), well below every fixed positive Cardy exponential.

Finite rational mixtures of the same orbits have exact gaps

\[
E_{\rm gap}=\frac{13}{12}+\frac M3,
\qquad M=0,1,2,\ldots.
\]

Thus there is no universal upper gap bound for real signed atomic scalar-free directions. This discrete family does not provide arbitrary real exact-gap tuning.

These examples show that atomicity, full chiral holomorphy, finite energy phases, purity, and a Cardy-shaped thermal upper bound do not by themselves imply scalar determination. They are compatible with the previously proved [critical spectral mass lower bound](../atomic-cusp-boundary/REPORT.md), which is a necessary boundary-growth property rather than a nonexistence theorem.

## Integer finite-rank theorem

[The arithmetic theorem](finite-rank.md) proves that every pure homogeneous modular direction with signed integer coefficients, all-temperature absolute convergence, and finite holomorphic separation rank lies in a finite circle-theta span. Its scalar sector therefore determines it. In particular, a scalar-free such direction is zero.

The proof extracts integer Fourier columns into the finite section space. Integer spin makes these columns eigenvectors of \(T\). Rastelli–Rayhaun supplies rational exponents; the vector-valued theorem of Calegari–Dimitrov–Tang supplies congruence modularity without assuming finite image. Purity then supplies holomorphy at every cusp, and Serre–Stark reduces the sections to unary theta functions. The existing finite unary-theta classification and circle scalar sieve finish the argument.

Neither rational energies nor finite modular image is assumed. A positive gap is unnecessary. Integrality and finite rank are material hypotheses. In particular, no nonzero overall rescaling of a finite-rank real scalar-free example can make all its coefficients integers.

## Remaining question

The reviewed results above do not classify integer atomic directions of infinite rank. The explicit infinite-rank example has a noninteger coefficient after its leading coefficient is normalized to one; that check alone does not exclude every possible rescaling or every infinite orbit mixture. The positive target problem is more restrictive still and remains open.

The natural next arithmetic question is whether infinitely many orbit coefficients can enforce integral finite jets while preserving entire convergence. Any further result on that question must use additional arithmetic information; the real construction rules out a proof based only on the analytic and support properties listed above.

## Verification

[The independent review](review.md) checks the full sixfold construction, the infinite-rank argument, the all-\(M\) exact-gap family, and the complete integer finite-rank proof. [The source audit](source.md) records the precise arithmetic hypotheses and primary references. The review also preserves a separate hyperbolic-triangle construction, which is not needed for the elementary example.

The result is analytic. Exact symbolic checks support the orbit coefficients and low-order interpolation identities; the displayed arguments cover all degrees and all temperatures. No numerical modular residual or finite jet is substituted for full modular invariance.
