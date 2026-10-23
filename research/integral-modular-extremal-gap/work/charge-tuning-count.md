# Charge tuning of modular count predictions

Date: 2026-10-23. Status: a sparse-charge restriction on finite arithmetic certificates is proved. Finitely many fixed vacuum evaluation or jet functionals have count predictions simultaneously arbitrarily close to integers at unbounded real charges. A more general exponential-polynomial family has an exact affine congruence criterion for this recurrence. Under a full-rank pure-exponential hypothesis the approximation can be exponentially accurate. These statements concern predicted moments, not existence of integral spectra at the selected charges.

The [entry](../ENTRY.md) was read in full. Its target is a limsup over real charge, so a universal upper bound must exclude favorable sparse charge sequences as well as typical charges. The [localized counting criterion](localized-counting-hierarchy.md) and [contact stability certificate](modular-contact-count-stability.md) make the distance of a predicted count from the integers an explicit resource. The theorem below determines when a finite fixed family can retain a positive uniform distance. New deductions await separate review.

## Exponential-polynomial prediction

Let \(d(a)\in\mathbb R^m\) have the exact form

\[
d(a)=b+\sum_{r=1}^R e^{s_ra}P_r(a),\qquad
0<s_1<\cdots<s_R,
\quad P_r(a)=\sum_{\ell=0}^{D_r}v_{r,\ell}a^\ell,
\tag{1}
\]

where all coefficient vectors and exponents are fixed. Define the lattice of exact integer relations

\[
\Lambda=\{k\in\mathbb Z^m:k\cdot v_{r,\ell}=0
\text{ for every }r,\ell\},
\tag{2}
\]

and the compact subgroup of the torus

\[
H=\{x\in\mathbb R^m/\mathbb Z^m:
k\cdot x=0\pmod1\text{ for every }k\in\Lambda\}.
\tag{3}
\]

Fix any window length \(L>0\). Let \(\nu_A\) be the distribution modulo one of \(d(a)\) when \(a\) is uniform on \([A,A+L]\).

**Theorem.** As \(A\to\infty\), \(\nu_A\) converges weakly to Haar probability measure on the affine torus \(b+H\).

In particular, the following are equivalent:

1. For every \(\epsilon>0\), every sufficiently large window \([A,A+L]\) contains \(a\) with \(\max_j\operatorname{dist}(d_j(a),\mathbb Z)<\epsilon\).
2. \(k\cdot b\in\mathbb Z\) for every \(k\in\Lambda\).

If condition 2 fails for a particular \(k\), then every \(a\) obeys the explicit lower bound

\[
\max_j\operatorname{dist}(d_j(a),\mathbb Z)
\ge\frac{\operatorname{dist}(k\cdot b,\mathbb Z)}{\|k\|_1}>0.
\tag{4}
\]

### Proof

For each fixed integer vector \(k\), consider the Fourier coefficient

\[
\widehat\nu_A(k)=\frac1L\int_A^{A+L}
e^{2\pi i k\cdot d(a)}\,da.
\tag{5}
\]

When \(k\in\Lambda\), the phase is exactly \(k\cdot b\), so (5) equals \(e^{2\pi i k\cdot b}\). Otherwise, choose the largest \(s_r\) for which \(k\cdot P_r\) is nonzero. Its highest polynomial term dominates both the first and second derivatives of the phase for sufficiently large \(a\). Thus the first derivative has a fixed sign, is monotone, and has magnitude at least

\[
c_k A^{\ell_k}e^{s_rA}
\]

throughout \([A,A+L]\), for some \(c_k>0\) and integer \(\ell_k\ge0\). Integrating by parts in (5), and using monotonicity of the reciprocal derivative, gives \(\widehat\nu_A(k)\to0\).

These are exactly the Fourier coefficients of Haar measure on \(b+H\). Trigonometric polynomials uniformly approximate continuous torus functions, so convergence of all Fourier coefficients proves the asserted weak convergence. This argument is the continuous-parameter Weyl criterion; it requires no number-theoretic assumption on the real coefficients in (1).

If condition 2 holds, \(0\in b+H\). Every neighborhood of zero has positive Haar measure relative to that torus. A continuous nonnegative bump supported in the \(\epsilon\)-neighborhood and positive at zero therefore has a positive limiting average. Every sufficiently large charge window contains a point where the bump is positive, proving condition 1.

If condition 2 fails, \(k\cdot d(a)=k\cdot b\) exactly for the offending relation. For any \(n\in\mathbb Z^m\),

\[
\operatorname{dist}(k\cdot b,\mathbb Z)
\le |k\cdot(d(a)-n)|\le\|k\|_1\|d(a)-n\|_\infty.
\]

Taking the infimum over \(n\) proves (4), which contradicts condition 1. \(\square\)

An additive error tending uniformly to zero on these fixed-length windows does not change the qualitative theorem. A charge-independent nonzero offset generally does change it and must be retained in \(b\). In particular, leading exponential rates alone do not determine the arithmetic conclusion.

## Canonical vacuum application

Use the full reduced vacuum crossing term

\[
C_a(\tau)=\sqrt y\,e^{2\pi ay}|1-e^{2\pi i\tau}|^2
-\sqrt{y_S}\,e^{2\pi ay_S}|1-e^{2\pi i(-1/\tau)}|^2,
\qquad y_S=\operatorname{Im}(-1/\tau)>0.
\tag{6}
\]

Let \(A_1,\ldots,A_m\) be real functionals consisting of finitely many physical evaluations or fixed finite real derivatives at fixed points of the upper half-plane. Their coefficients and points are independent of \(a\). Define the exact vacuum predictions

\[
d_j(a)=-A_j[C_a].
\tag{7}
\]

Every component of (7) has the form (1) with \(b=0\). For an evaluation, the positive exponents are \(2\pi y\) and \(2\pi y_S\). A fixed derivative only introduces a polynomial in \(a\) multiplying those same exponentials. The null-state factors are retained in the coefficient vectors; dropping them would change the arithmetic trajectory.

Since \(b=0\), condition 2 of the theorem holds automatically, regardless of any linear dependence among the functionals. Therefore, for every fixed \(\epsilon>0\) and every sufficiently large \(A\), some

\[
a\in[A,A+L]
\quad\text{satisfies}\quad
\max_{j\le m}\operatorname{dist}(-A_j[C_a],\mathbb Z)<\epsilon.
\tag{8}
\]

The relation lattice may be nontrivial, and the trajectory need not fill the whole torus. It always approaches its origin. In terms of the physical central charge, the window has width \(12L\), because \(c=12a+1\).

Thus a finite fixed family of canonical vacuum count predictions cannot have the property that at every sufficiently large charge at least one predicted count is a fixed positive distance from all integers. This closes one particular way to turn finite-charge fractional counts into a limsup upper bound.

Equation (8) does **not** make a positive-real spectrum integral, show that any candidate spectrum exists at the selected charge, or imply \(\gamma_{\mathbb Z}=\gamma_{\mathbb R}\). It also does not rule out an exact certificate exploiting fractional distances that vanish with charge. The [contact construction](modular-contact-count-stability.md) generally uses charge-dependent interpolation points or coefficients and can lie outside the fixed-family hypothesis.

## Quantitative shrinking target

A rate can be proved without Diophantine hypotheses in the following full-rank case. Suppose

\[
d(a)=b+A\begin{pmatrix}e^{s_1a}\\\vdots\\e^{s_Ra}\end{pmatrix},
\qquad A\in\mathbb R^{m\times R},\quad\operatorname{rank}A=m.
\tag{9}
\]

The exponents remain fixed, distinct, and positive. For each \(L>0\), there is a constant \(C\) depending only on \(A,s_1,\ldots,s_R,L\) such that, for all sufficiently large \(A_0\) and every nonzero \(k\in\mathbb Z^m\),

\[
\left|\frac1L\int_{A_0}^{A_0+L}e^{2\pi ik\cdot d(a)}\,da\right|
\le C e^{-s_1A_0/R}\|k\|_2^{-1/R}.
\tag{10}
\]

Here \(A_0\) denotes the lower window endpoint, while the matrix is denoted by \(A\).

### Uniform derivative bound

Let \(\phi_k(a)=k\cdot(d(a)-b)\), and form the invertible matrix

\[
V_{\ell r}=s_r^\ell,\qquad 1\le\ell,r\le R.
\]

For every \(a\in[A_0,A_0+L]\),

\[
\begin{pmatrix}\phi_k'(a)\\\vdots\\\phi_k^{(R)}(a)\end{pmatrix}
=V\,\operatorname{diag}(e^{s_ra})A^{\mathsf T}k.
\]

Since \(A^{\mathsf T}\) is injective, there is a fixed \(c_0>0\) such that

\[
\max_{1\le\ell\le R}|\phi_k^{(\ell)}(a)|
\ge c_0 e^{s_1A_0}\|k\|_2.
\tag{11}
\]

For example, one can take \(c_0=R^{-1/2}\sigma_{\min}(V)\sigma_{\min}(A^{\mathsf T})\). Here the latter singular value is the least singular value on the \(m\)-dimensional domain.

Set \(\lambda=c_0 e^{s_1A_0}\|k\|_2/2\). Each equation \(\phi_k^{(\ell)}(a)=\pm\lambda\) has at most \(R\) real roots. This follows from the elementary zero bound for a nonzero sum of \(R+1\) real exponentials, including exponent zero: divide by the lowest exponential, differentiate, and apply Rolle's theorem inductively. Splitting at those roots partitions the window into at most \(2R^2+1\) pieces. On each piece at least one fixed derivative order \(\ell\le R\) has magnitude at least \(\lambda\).

When \(\ell=1\), split further at the at most \(R-1\) zeros of \(\phi_k''\), so that the first derivative is monotone. The first-derivative and higher-derivative van der Corput estimates then bound the integral over each piece by \(C_R\lambda^{-1/R}\) when \(\lambda\ge1\). The precise estimates used are [Tao, Lemmas 2.4–2.5](https://www.math.ucla.edu/~tao/247b.1.07w/notes8.pdf). There are only \(O(R^2)\) pieces, uniformly in \(k,A_0\). Dividing by \(L\) proves (10).

### A compactly supported torus test

For \(0<\epsilon<1/2\), let

\[
T_\epsilon(x)=\left(1-\frac{\operatorname{dist}(x,\mathbb Z)}\epsilon\right)_+,
\qquad F_\epsilon(x)=\prod_{j=1}^m T_\epsilon(x_j).
\tag{12}
\]

The one-dimensional Fourier coefficients are \(\epsilon\,\operatorname{sinc}^2(\pi k\epsilon)\), with \(\operatorname{sinc}(u)=\sin(u)/u\). They are nonnegative and sum to one. The product has mean \(\epsilon^m\), nonnegative Fourier coefficients, and coefficient sum one. Absolute Fourier convergence and (10) therefore give

\[
\frac1L\int_{A_0}^{A_0+L}F_\epsilon(d(a))\,da
\ge\epsilon^m-Ce^{-s_1A_0/R}.
\tag{13}
\]

Consequently, for every fixed

\[
0<\rho<\frac{s_1}{mR},
\tag{14}
\]

every sufficiently large window contains a charge with

\[
\max_j\operatorname{dist}(d_j(a),\mathbb Z)<e^{-\rho A_0}.
\tag{15}
\]

The rate is a sufficient uniform estimate, not an optimal simultaneous-approximation exponent. Polynomial prefactors, rank-deficient coefficient matrices, and charge-dependent coefficient families are covered only by the qualitative result when its stated form applies; (10)–(15) are not asserted for them.

## Consequence for a finite counting family

Let \(f_{j,a}\) be finitely many actual filters and suppose a positive-real modular candidate \(\mu_a\) has exact filtered counts \(S_j(a)=d_j(a)\) of the form (9). Write

\[
U_j(a)=\int f_{j,a}(1-f_{j,a})\,d\mu_a.
\]

If all these transition uncertainties obey \(U_j(a)\ge e^{-\rho a}\), with \(\rho\) strictly below the threshold in (14), then there are unbounded charges at which **every** shifted quadratic test for those filters is satisfied by this real candidate. To see this, choose a slightly larger exponent \(\rho'\) still below that threshold and apply (15). Since \(a\in[A_0,A_0+L]\), the resulting fractional distances are eventually smaller than \(e^{-\rho a}\). The required lower variance \(\{S_j\}(1-\{S_j\})\) is no larger than that distance.

This conditional statement concerns only the finitely many specified filters. It does not say that the candidate passes all integrality constraints. It shows that a nonzero localization uncertainty can leave favorable sparse charges even when the candidate is never itself an integer measure.

There is also an unconditional implication for proof strategy: fixed-accuracy estimates around the predictions (7) cannot establish a positive charge-uniform fractional separation. The centers themselves violate such a separation in every sufficiently late fixed-width window. Excluding the resulting charge sequence requires additional information, such as a genuinely charge-dependent functional family, more and more independent counts, sharper uncertainty estimates, or an affine arithmetic relation of the type (4).

## Exact offset and possible escape

The offset criterion distinguishes two elementary examples:

* \(d(a)=(e^a,e^{2a})\) reaches \(\mathbb Z^2\) exactly at \(a=\log n\). Both counts may be noninteger at most other charges, but those charges cannot control a limsup.
* \(d(a)=(e^a,2e^a+1/2)\) has the relation \(2d_1-d_2=-1/2\). Equation (4) gives distance at least \(1/6\) from \(\mathbb Z^2\) for every charge.

These are arithmetic examples, not modular spectra. The second indicates a potentially useful new target: an exact noninteger affine congruence among a finite set of sharply localized counts could survive charge tuning. Fixed unnormalized canonical vacuum functionals have offset zero and cannot provide that obstruction by themselves. Subtracting known spectral contributions, normalizing with charge-dependent factors, or introducing more general functional families changes the analysis and must retain the complete source and uncertainty budget.

The [finite count rigidity theorem](finite-count-affine-rigidity.md) narrows this opening. A finite physical evaluation or jet response that is exactly discrete-valued on any open energy interval in a spin row vanishes identically on that row. Applying this to the three vacuum spin rows makes its full affine vacuum source zero. Honest sharp subtraction and a correctly transformed spin-residue lattice also cannot manufacture a fractional offset. An explicit normalized parity cusp relation does have a source tending to one half, but its actual transition uncertainty tends to at least one half and makes the signed quadratic test automatic. Approximate contact matching, relations specific to the unknown spectrum, and more general functionals remain outside these obstructions.

The present result therefore does not improve the physical bracket. It identifies an additional requirement on any nonlinear argument intended to determine \(\gamma_{\mathbb Z}\): fractional count information must be robust under the problem's allowed choice of sparse real charges, rather than only at isolated fixed charges or at the level of leading entropy exponents.
