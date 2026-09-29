# Movable interpolation and the summable tensor obstruction

Date: 2026-09-29. Status: passed [independent review](movable-review.md). This note does not construct an admissible spectrum or establish a κ interval.

Moving the Radchenko–Viazovska nodes is supported by precise interpolation theorems. However, summing countably many chiral affine completions cannot cancel their mixed vacuum terms under the absolute summability assumption below, even when both chiral S eigenvalues are used and the combined node set is dense. The obstruction is that the required aggregate chiral correction would have to be the continuous vacuum S density, while a summable countable aggregate remains atomic.

## Perturbation input

[Ramos–Sousa, Theorem 1.4](https://arxiv.org/html/2005.10337) permits real nodes

\[
\lambda_n=\sqrt{n+\varepsilon_n},\qquad
\varepsilon_0=0,\qquad
\sup_n(1+n)^{5/4}|\varepsilon_n|<\delta
\]

for a sufficiently small positive δ. It supplies a Fourier interpolation formula for even Schwartz functions and polynomial bounds on the resulting basis functions along the real line. The coefficients of the associated crystalline measures are evaluations of those basis functions; they are not prescribed atom masses.

[Cassese–Ramos, Theorems 1.2 and 1.4](https://arxiv.org/html/2503.15733v1) strengthens this conclusion: decay \(|\varepsilon_n|<c(1+n)^{-5/4-\eta}\), with η>0 and sufficiently small c, gives absolute convergence in the Schwartz topology; perturbations \(|\varepsilon_n|\le c e^{-Cn}\), with c sufficiently small and C sufficiently large, give entire basis functions of order 2 and type π. These are precise ways to move infinitely many nodes. They do not assert simultaneous prescription of the source-dependent Fourier masses, positivity, or integrality. Entire continuation of each basis function also needs to be distinguished from absolute convergence of its interpolation series at every imaginary source and every positive temperature.

A single sequence \(\lambda_n\to\infty\) still has a locally finite chiral projection. The positive [chiral density theorem](../chiral-spectrum/REPORT.md) excludes such a projection for the target spectrum. Using countably many different node sequences is the natural next test. The theorem below rules out a broad, explicit version of that test, without relying on arithmetic properties of the nodes.

## Summable tensor theorem

Fix a>2 and write, in the real inverse-temperature variable s>0,

\[
u(s)=e^{\pi as}(1-e^{-2\pi s}),\qquad
(Rf)(s)=s^{-1/2}f(1/s).
\tag{1}
\]

For each sign \(\sigma\in\{+1,-1\}\), let \(C_i^\sigma\) and \(D_j^\sigma\) be Laplace transforms of countably atomic signed or complex measures supported on \([0,\infty)\). Write

\[
\|C\|_s=\int_{[0,\infty)}e^{-2\pi sx}\,d|\mu_C|(x)<\infty
\qquad(s>0),
\tag{2}
\]

and use the analogous notation for D. The measures may have dense support; local finiteness of their sets of atoms is not assumed. Suppose

\[
R(u-C_i^\sigma)=\sigma(u-C_i^\sigma),\qquad
R(u-D_j^\sigma)=\sigma(u-D_j^\sigma).
\tag{3}
\]

Let \(w_{ij}^\sigma\) be complex coefficients. Assume that, for at least one \(s_0\in(0,1)\),

\[
\sum_{\sigma,i,j}|w_{ij}^\sigma|
(1+\|C_i^\sigma\|_{s_0})(1+\|D_j^\sigma\|_{s_0})<\infty.
\tag{4}
\]

Consider the sum, initially at \(s,t>s_0\),

\[
\Theta(s,t)=\sum_{\sigma,i,j}w_{ij}^\sigma
\big(u(s)-C_i^\sigma(s)\big)
\big(u(t)-D_j^\sigma(t)\big).
\tag{5}
\]

Then (5) cannot have vacuum coefficient one and have all its mixed vacuum-primary terms vanish. In particular it cannot produce the prescribed vacuum plus a pure real-real atomic tail.

Condition (4) is a sufficient explicit assumption, rather than a claim that every convergent representation satisfies it. Monotonicity of the absolute Laplace norms gives convergence for all \(s,t>s_0\). Each factor in (5) has the stated S eigenvalue, so the sum is invariant under simultaneous S wherever both sides converge. The theorem allows arbitrary moving nodes in every C and D and arbitrary signs in the final real-real coefficients.

### Proof

Set

\[
b_\sigma=\sum_{i,j}w_{ij}^\sigma,\qquad
A_\sigma(s)=\sum_{i,j}w_{ij}^\sigma C_i^\sigma(s).
\tag{6}
\]

By (4), each \(A_\sigma\) is the Laplace transform of an atomic complex measure with finite absolute Laplace norm at \(s_0\), and is holomorphic on \(\Re s>s_0\). This remains true when the union of the countably many node sets is dense: after the tilt \(e^{-2\pi s_0x}\), the sum converges in total variation, and the resulting measure is concentrated on their countable union. Its topological support may be larger.

The desired vacuum normalization and cancellation of the left-primary/right-vacuum term require

\[
b_++b_-=1,\qquad A_++A_-=0.
\tag{7}
\]

Only this one mixed cancellation is needed for the contradiction. The other one would be required by purity as well. Since a>2, both vacuum exponents are negative and every C and D exponent is nonnegative. Uniqueness of absolutely convergent Laplace transforms separates these mixed terms from the vacuum and pure real-real terms.

On the nonempty interval \(s_0<s<1/s_0\), both s and 1/s lie in the absolute convergence region. Equation (3), after summation, therefore implies

\[
RA_\sigma=\sigma A_\sigma+b_\sigma(Ru-\sigma u).
\tag{8}
\]

Apply R to \(A_++A_-=0\), insert (8), and use (7). The result is

\[
0=2A_++Ru+(b_--b_+)u,
\]

or

\[
A_+=\frac{b_+-b_-}{2}u-\frac12Ru.
\tag{9}
\]

Equation (9) initially holds on \((s_0,1/s_0)\). Both sides are holomorphic on \(\Re s>s_0\), so the identity theorem extends it throughout that half-plane. The atomic measure bound gives \(|A_+(s)|\le\|A_+\|_{s_0}\) for real \(s\ge s_0\). In contrast, \(u(s)\sim e^{\pi as}\), while \((Ru)(s)\sim2\pi s^{-3/2}\). Therefore (9) forces

\[
b_+=b_-=\frac12,\qquad A_+=-\frac12Ru.
\tag{10}
\]

The elementary Gaussian integral gives

\[
(Ru)(s)=\int_0^\infty e^{-2\pi sx}\rho_a(x)\,dx,
\tag{11}
\]

\[
\rho_a(x)=\frac{\sqrt2}{\sqrt x}
\left[\cosh(2\pi\sqrt{2ax})-
\cosh(2\pi\sqrt{2(a-2)x})\right].
\tag{12}
\]

This density is strictly positive for x>0 and integrable after every positive exponential tilt. Its normalization agrees with the existing [vacuum interpolation note](../infinite-modular-measure/vacuum-interpolation.md).

Equation (10) would identify an atomic complex measure with \(-\rho_a(x)\,dx/2\). To justify uniqueness in the present class, tilt both measures by \(e^{-2\pi s_1x}\) with \(s_1>s_0\), obtaining finite complex measures. Equality of their Laplace transforms extends holomorphically to \(\Re s>s_0\); evaluating on \(s=s_1+i\mathbb R\) and applying uniqueness of Fourier transforms of finite measures gives equality of the tilted measures. An atomic measure cannot equal the nonzero absolutely continuous measure in (12). This contradiction proves the theorem.

## Spin constraint on a shell perturbation

Moving non-Cartesian nodes is also a known operation. [Ramos–Stoller, Theorem 2 and Remark 1.1](https://arxiv.org/html/2103.12015) proves Fourier uniqueness under very small deformations of spherical sampling surfaces and records discrete uniqueness sets on the unperturbed spheres. These results do not provide a positive integer atomic summation formula with an imaginary source.

There is an elementary additional obstruction to using the near-spherical geometry for the present target. Suppose real momentum nodes obey

\[
p_L^2+p_R^2=n+\varepsilon,\qquad n\in\mathbb Z,
\qquad \varepsilon\longrightarrow0
\]

uniformly along nodes of diverging total energy. With integer spin \((p_L^2-p_R^2)/2=J\), their left chiral exponent is

\[
x=\frac{p_L^2}{2}=\frac n4+\frac J2+\frac\varepsilon4.
\tag{13}
\]

Consequently \(\operatorname{dist}(x,\tfrac14\mathbb Z)\to0\) along every high-energy tail. Choose a compact interval I in \((0,\infty)\) a positive distance from \(\tfrac14\mathbb Z\). Above a sufficiently large total-energy cutoff no left exponent lies in I. The target's local finiteness leaves only finitely many such states below that cutoff. Removing those states contradicts the chiral density theorem, which requires primary exponents in I at arbitrarily large opposite chiral energy. Therefore asymptotically vanishing squared-radius perturbations do not supply the required geometry, even after imposing an arbitrary allowed angular subset on each shell.

## Remaining coupling problem

The cited perturbation theorems reconstruct a function from its values at chosen moving nodes. They do not prove an inverse theorem for choosing those nodes so that evaluations of the resulting dual basis have prescribed integer values. That nonlinear mass problem is still absent even in one dimension.

For the target problem, a useful interpolation construction must also have correlated two-variable support: the spin hyperbolae \(p_L^2-p_R^2\in2\mathbb Z\), locally dense chiral projections, and only the simultaneous Fourier/S relation. The theorem above shows why absolutely summable combinations of completed one-variable factors cannot furnish that coupling. A successful representation of form (5) must have divergent factorwise absolute norm in (4) at every sub-self-dual temperature \(s_0<1\), even if its final two-variable atomic sum is absolutely thermally convergent. Establishing such a construction would require controlling its cancellations before the factorwise rearrangements used here; no such control or construction is proved in this note.
