# Independent review of vacuum recurrence

Date: 2026-09-29. Reviewed artifact: [vacuum-recurrence.md](vacuum-recurrence.md). Verdict: all three propositions and the exact vacuum formula pass under their stated hypotheses. The source qualification and the distinction between a full zero set and a signed vacuum divisor were checked after revision. No mathematical correction remains requested.

This review independently checks the argument against the [target character convention](../../input/problem.md) and the cited primary source. It does not infer almost periodicity from the target spectrum axioms.

## Vacuum normalization

The dictionary \(p_L^2=2h-a\), \(p_R^2=2\bar h-a\) gives \((p_L^2+p_R^2)/2=\Delta-a=\widehat E\) and \((p_L^2-p_R^2)/2=J\). The variable called \(E\) in the note is therefore the shifted primary energy, not the cylinder energy.

For \(a>2\), the two imaginary radii in each chiral factor are positive and distinct. Sign averaging introduces no extra physical multiplicity: an even Gaussian has the same value at both signs, so

\[
v_a(e^{\pi izp^2})
=e^{-\pi iaz}-e^{-\pi i(a-2)z}
=e^{-\pi iaz}(1-e^{2\pi iz}).
\]

Taking the second argument to be \(-\bar\tau\) yields the complex conjugate of the first chiral factor. Hence the product is exactly \(|q^{-a/2}(1-q)|^2\). The four choices of chiral radii, each with four momentum signs, give sixteen distinct points with coefficients \(\pm1/4\). Their total signed mass is zero, but the finite measure is nonzero; Proposition 1 uses nonzero local mass and does not require a nonzero total mass.

The Fourier convention in the note gives

\[
\frac12\left(e^{-2\pi i(i\sqrt b)s}+e^{-2\pi i(-i\sqrt b)s}\right)
=\cosh(2\pi\sqrt b\,s).
\]

Thus the signs, factors of \(2\pi\), and tensor product in equation (10) are correct. Since \(\sqrt a>\sqrt{a-2}>0\), its density is positive off the two coordinate axes.

## Signed aggregate recurrence

Proposition 1 passes for locally finite complex Radon measures, interpreted through total variation on compact sets. Choose a sufficiently small ball about an off-real atom \(p\) that misses both the real plane and every other point in the finite exceptional set. A test function supported there can isolate its nonzero mass.

Every real translate of this test function still misses the real plane because the imaginary coordinates of its support remain unchanged. Its convolution with the exceptional finite measure is a finite sum of compactly supported functions of the real translation vector. The convolution is nonzero at the origin. If \(\varepsilon<|H(0)|/2\), any \(\varepsilon\)-almost period \(t\) must satisfy \(|H(t)|>|H(0)|/2\). Relative density supplies such \(t\) outside every compact set, contradicting compact support.

This argument permits arbitrary signed cancellation before forming the aggregate. The hypothesis must still hold for that aggregate. In particular, the proof does not assert that an arbitrary infinite sum of almost-periodic channels remains almost periodic; nor does it assert that every admissible modular spectrum is an almost-periodic measure.

## Correlated common-zero recurrence

Proposition 2 passes without a product decomposition. A direct stability argument fills in its only abbreviated analytic step. Let \(A=DF(p)\) be invertible and choose a closed ball \(\overline B(p,r)\) away from the real plane, with

\[
\sup_{z\in\overline B(p,r)}
\|I-A^{-1}DF(z)\|\le\frac14.
\]

For a holomorphic perturbation \(G\), uniform closeness to \(F\) on a slightly larger ball gives derivative closeness on this ball by Cauchy's estimate. Make the perturbation small enough that

\[
\sup_{z\in\overline B(p,r)}
\|A^{-1}(DG(z)-DF(z))\|\le\frac14,
\qquad
\|A^{-1}G(p)\|\le\frac r2.
\]

Then \(z\mapsto z-A^{-1}G(z)\) is a contraction of the closed ball into itself, with Lipschitz constant at most \(1/2\). Its fixed point is a zero of \(G\). Apply this with \(G(z)=F(z+t)\), using the joint almost-periodicity condition on a compact set of imaginary parts containing the larger ball. The translated zero belongs to \(B(p+t,r)\). An unbounded sequence of almost periods separated by more than \(2r\) gives distinct zeros, all a fixed positive distance from the real plane.

Finite real-frequency exponential sums satisfy the required joint condition by simultaneous recurrence on a compact torus. For bounded real frequencies and absolutely summable vector coefficients, the tails converge uniformly on each compact imaginary set, so the same conclusion follows by uniform approximation. These checks concern all components simultaneously. The one-variable finite-multiplicity extension is valid by Rouché's theorem. The note correctly leaves arbitrary singular intersections in several variables outside the proposition.

The revised consequence refers to the full common-zero set. It does not identify a positive zero-counting measure with the signed null-subtracted vacuum. Cancellation of several divisors would have to be handled at the aggregate level of Proposition 1 or by a separate argument.

## Finite divisor transform

Proposition 3 passes on the declared test class \(C_c^\infty(\mathbb R^d)\). Finite evaluation commutes with the integral defining the entire Fourier transform, giving exactly the smooth density \(G_D\). Its exponential growth at infinity causes no problem for compactly supported tests; the argument does not invoke a tempered Fourier transform.

After coalescing repeated nodes, the stated Vandermonde argument is valid. For each nonzero vector \(z_k-z_\ell\in\mathbb C^d\), the real vectors \(w\) satisfying \((z_k-z_\ell)\cdot w=0\) form a proper real subspace. A finite union of these cannot fill \(\mathbb R^d\). Choose \(w\) outside that union and set \(\lambda_k=-2\pi i z_k\cdot w\). If \(G_D\) vanished identically, its first \(m\) derivatives along \(sw\) would give

\[
\sum_{k=1}^m c_k\lambda_k^n=0,
\qquad 0\le n\le m-1.
\]

The determinant is \(\prod_{k<\ell}(\lambda_\ell-\lambda_k)\ne0\), so all net coefficients vanish. Consequently a nonzero finite divisor has a nonzero absolutely continuous transform. Such a measure cannot be the difference of two locally finite pure-point measures. This conclusion also permits finite signed combinations of zeros and poles. It does not cover an infinite rearrangement of real atoms.

## Primary-source scope

Favorov's theorem assumes an entire almost-periodic function of exponential growth with zeros in a finite horizontal strip. Its definition of the complex evaluation transform appears in Section 3, equations (11)–(13). In Section 4, condition (5) supplies local absolute summability of the logarithmic-derivative coefficients; dominated convergence and a local supremum bound then produce the pure-point measure in equation (15). The introduction explicitly warns that inverse transformation need not recover the original complex-zero measure. These details support the revised source description, and supply no unconditional modular completion theorem. [Primary source](https://arxiv.org/html/2504.03365v1)

The three reviewed propositions are proved directly and do not depend on extending that source theorem to several variables. Their valid conclusion is the exclusion of the two specified mechanisms: an almost-periodic final aggregate with a finite nonempty off-real part, and finite divisor surgery preserving a pure-point transform. Non-almost-periodic analytic functionals, infinite rearrangement of real atoms, general correlated interpolation, and the value or endpoint attainability of \(\kappa_*\) remain outside this review.

The later scope clarification following equation (10) was independently checked and passes. Proposition 3 uses \(\phi\in C_c^\infty(\mathbb R^d)\) as a real-frequency test and evaluates its entire Fourier transform at complex nodes. It does not evaluate \(\phi\) itself at imaginary nodes. Accordingly its pure-point output hypothesis is a statement about measures on real frequency space, and does not classify an analytic-Gaussian Fourier-invariance equation carrying the imaginary vacuum on both sides. No proof or formula changed with this clarification.
