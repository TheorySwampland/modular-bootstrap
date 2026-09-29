# Independent review of common boost rigidity

**Verdict: pass.** Independently reviewed [boost.md](boost.md), including the canonical sign lift, the scalar-sector isolation, finite complex measure uniqueness, and the passage from transform equality to spectral equality. No correction to the stated theorem is required.

Reviewer: `/root/direct_primal_route/eigenmeasure_gap`. The reviewer wrote the separate induction note but did not edit the boost source. This is a proof audit, not a numerical verification.

## Canonical lift and invariant sector

The prescribed vacuum numerator has exactly the four atoms \((-a,0)\), \((1-a,1)\), \((1-a,-1)\), and \((2-a,0)\), with coefficients \(+1,-1,-1,+1\). For \(a>2\), both chiral squared momenta of each atom are negative. A real Lorentz matrix therefore keeps these lifts in the imaginary plane, and keeps the pure remainder in the real plane. It preserves \(J\) in either case. A real-momentum remainder cannot contribute to \(E<0\), and the two vacuum spin-one atoms cannot contribute to \(J=0\).

For a lifted scalar atom \((-u,0)\), the four canonical sign choices lie on the two null directions \((1,1)\) and \((1,-1)\). The eigenvalues of \(B_t\) on those directions are \(e^t\) and \(e^{-t}\). Thus the two projected energies have weights exactly \(1/2\), not one:

\[
L_t\delta_{(-u,0)}
=\tfrac12\delta_{(-ue^{2t},0)}
+\tfrac12\delta_{(-ue^{-2t},0)}.
\]

The identity \(L_t=L_{-t}\) also holds on every canonical separate-sign lift: replacing one original momentum by its negative exchanges the two energy outcomes while preserving their coefficients and spin. This is a property of the common canonical operation; it would fail as an inference about a noncanonical lift with invisible odd components.

## Finite-measure argument

After the logarithmic change of negative scalar energy, the two scalar coefficients are both positive one. Their convolution equation is exactly source equation (10). Its Fourier transform contains a common factor two on both sides, which cancels to give source equation (12).

Evenness of the finite complex measure \(\rho\) makes its Fourier transform even; it does not require reality or positivity. The quotient of cosines is even, continuous, and nonzero near zero. Hence its product with \(e^{i(m'-m)\xi}\) can be even on an interval only if \(m'=m\). No derivative or logarithmic moment is used. Since \(a\mapsto a(a-2)\) is injective on \((2,\infty)\), this gives \(a'=a\).

After this equality, \(\widehat\rho=1\) off the discrete zero set of \(\cos(d\xi)\). Continuity fills that set, and finite-measure Fourier uniqueness gives \(\rho=\delta_0\). The map \(t\mapsto2t\) is a Borel bijection, so \(\sigma_{\mathrm{ev}}=\delta_0\). Its odd part acts trivially by \(L_t=L_{-t}\), proving identity of the entire common operation wherever the mixture is defined. This conclusion is stronger than equality of the two vacuum parameters alone.

## Transform-equality caveat

The source correctly states the theorem first for ordinary spectral measures. For clarity, the sufficient transform hypothesis can be made explicit: the two resulting integer-spin measures must admit absolutely convergent Fourier–Laplace transforms for every \(x\in\mathbb R\), \(y>0\), with the absolute thermal integral finite at each \(y\). This permits spin extraction by integration in \(x\) and yields, for each fixed spin, a complex difference measure \(\mu\) with

\[
\int_{\mathbb R}e^{-2\pi yE}\,d|\mu|(E)<\infty
\quad(y>0).
\]

The scalar energy support may be unbounded below after boosting, so one should not silently use a one-sided support theorem. Instead the transform is holomorphic on \(\operatorname{Re}z>0\): domination on a compact substrip follows from the two endpoint thermal bounds. If it vanishes for real \(z=y>0\), the identity theorem makes it vanish at \(z=y_0+it\). This is the Fourier transform of the finite tilted measure \(e^{-2\pi y_0E}\mu\); ordinary Fourier uniqueness then gives \(\mu=0\). Thus the caveat is valid even for two-sided energy support under the stated all-temperature absolute hypothesis.

An unevaluated formal boost integral, or convergence claimed only after an unspecified cancellation, does not establish these hypotheses. Source equation (14) correctly addresses the stronger assumption of absolute integration before cancellation: its ground-scalar majorant is at least \(|\sigma|(\mathbb R)\).

The result excludes only this common finite-measure spectral operation. Its scope does not depend on the existence of an imaginary-vacuum Fourier representation, and it does not exclude atom-dependent boosts, conditional distributions, new polar sources, or separate modular corrections. No conclusion for the universal \(\kappa_*\) follows.
