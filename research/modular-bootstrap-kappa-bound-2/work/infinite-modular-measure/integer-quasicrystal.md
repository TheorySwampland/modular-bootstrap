# Integer mass and Fourier self-duality

Date: 2026-09-29. This note tests an infinite construction mechanism for [the exact spectrum problem](../../input/problem.md). It proves a rigidity statement for positive unit-mass Fourier eigenmeasures and an explicit integrality failure for symmetrizing a nonperiodic Fourier quasicrystal. Neither is an obstruction to the full target class. The [review record](integer-quasicrystal-review.md) states the independent checks.

## Convention

Use the Fourier transform with kernel \(e^{-2\pi i x\cdot\xi}\). On \(\mathbb R^2\), put

\[
B=\operatorname{diag}(1,-1),\qquad
\mathscr F_B\mu=B_*\widehat\mu,\qquad
Q(p)=\frac{p_L^2-p_R^2}{2},\qquad
E(p)=\frac{p_L^2+p_R^2}{2}.
\]

Thus \(\mathscr F_B\) is Fourier transformation for the Lorentz pairing. The integer-spin constraint is \(Q(p)\in\mathbb Z\), equivalently multiplication by \(e^{2\pi iQ}\) fixes the measure. All distributional Fourier identities in this note are identities of tempered distributions. The atom masses here are masses on the full momentum plane, before folding signs.

## Positive unit-mass rigidity

**Proposition.** Let \(\mu=\sum_{\lambda\in\Lambda}\delta_\lambda\ne0\) be a locally finite tempered counting measure on \(\mathbb R^2\). If

\[
\mathscr F_B\mu=\mu,
\tag{1}
\]

then \(\Lambda\) is a lattice of covolume one and \(\Lambda^*=B\Lambda\). If also \(Q(\Lambda)\subset\mathbb Z\), there is \(R>0\), up to coordinate reflections and exchange, such that

\[
\Lambda=\left\{
\left(\frac{mR+n/R}{\sqrt2},\frac{mR-n/R}{\sqrt2}\right):m,n\in\mathbb Z
\right\}.
\tag{2}
\]

In particular the origin is present, and the first positive \(E\) obeys

\[
E_1=\frac12\min(R^2,R^{-2})\le\frac12.
\tag{3}
\]

**Proof.** Equation (1) gives \(\widehat\mu=B_*\mu\ge0\), so \(\mu\) is positive definite as a distribution. The atom function

\[
A(x)=\mu(\{x\})\in\{0,1\}
\]

is positive definite in the ordinary finite-matrix sense. Here is a direct justification that needs no uniform separation. Choose \(g_\epsilon\in C_c^\infty\), supported in the radius-\(\epsilon\) ball, with \(\|g_\epsilon\|_2=1\), and put \(\psi_\epsilon=g_\epsilon*\widetilde g_\epsilon\). Then \(\psi_\epsilon(0)=1\), \(|\psi_\epsilon|\le1\), and \(\psi_\epsilon\) is supported in the radius-\(2\epsilon\) ball. Distributional positive definiteness says that, for every finite collection of points \(x_i\), the matrix

\[
\left[\mu\bigl(\psi_\epsilon(\,\cdot-(x_i-x_j))\bigr)\right]_{i,j}
\]

is positive semidefinite. Local finiteness and \(\epsilon\downarrow0\) give the matrix \([A(x_i-x_j)]\). In particular

\[
|A(x)|\le A(0).
\tag{4}
\]

Since some atom is nonzero, \(A(0)=1\). If \(\lambda\in\Lambda\), the equality \(A(\lambda)=A(0)\) in the positive definite Gram matrix implies

\[
A(x+\lambda)=A(x)\quad\text{for every }x.
\tag{5}
\]

For example, in a Gram realization the vectors for 0 and \(\lambda\) have squared distance \(2A(0)-2\Re A(\lambda)=0\); pairing their difference with the vector at any third point proves (5). Consequently \(\Lambda\) is an additive subgroup. Local finiteness makes it a discrete subgroup.

This subgroup has full rank. Otherwise the Fourier transform of a measure supported on its proper linear span would be invariant under all translations perpendicular to that span. A nonzero locally finite pure-point measure cannot have that invariance, whereas \(\widehat\mu=B_*\mu\) is such a measure. Poisson summation now gives

\[
\widehat\mu=\operatorname{covol}(\Lambda)^{-1}
\sum_{\xi\in\Lambda^*}\delta_\xi.
\]

Comparing atom masses and supports proves covolume one and \(\Lambda^*=B\Lambda\).

The chirp condition makes the Lorentz lattice integral and even: \(B(v,w)=Q(v+w)-Q(v)-Q(w)\in\mathbb Z\), and \(B(v,v)=2Q(v)\in2\mathbb Z\). Its Gram determinant is \(-1\). In any integral basis its Gram matrix is \(\left(\begin{smallmatrix}2u&v\\v&2w\end{smallmatrix}\right)\), with \(v^2-4uw=1\), so it has a rational null direction and hence a primitive integral null vector \(e\). Unimodularity supplies a lattice vector \(f\) with \(B(e,f)=1\). Replacing \(f\) by \(f-Q(f)e\) makes it null while preserving this pairing. These two vectors form a basis because their Gram determinant is \(-1\). In the ambient null coordinates they give (2). Finally \(E=(m^2R^2+n^2/R^2)/2\), proving (3). \(\square\)

The same proof applies to positive integer atom masses if the atom at the origin has mass one: (4) then forces every nonzero mass to equal one. It does not classify positive integer measures with larger origin mass. More generally, (4) proves that every nonzero positive pure-point Fourier eigenmeasure has a nonzero origin atom. An origin-free homogeneous correction therefore needs signs.

## A nonperiodic example loses integer mass under symmetrization

[Kurasov–Sarnak](https://arxiv.org/html/2004.05678), Section 3 and Theorem 2, construct a positive unit-mass Fourier quasicrystal from

\[
P(z_1,z_2)=1-\frac13z_1+\frac13z_2^2-z_1z_2^2,
\qquad \ell_1,\ell_2>0,\quad \ell_1/\ell_2\notin\mathbb Q.
\]

Let \(\mu\) count the real zeros of \(P(e^{2\pi i\ell_1x},e^{2\pi i\ell_2x})\). The zero set is even and meets each arithmetic progression finitely. Their trace formula (27), converted to the present Fourier convention, gives

\[
\widehat\mu(\{2n\ell_2\})
=-(2n\ell_2)[z_1^0z_2^{2n}]\log P
=(-1)^n\frac{2\ell_2}{3^n},\qquad n\ge1.
\tag{6}
\]

Indeed \(\log P(0,z_2)=\log(1+z_2^2/3)\), and irrationality prevents another monomial from producing the same frequency. The normalization follows by setting \(\xi_j=2\pi\ell_j\) and \(h(t)=\phi(t/(2\pi))/(2\pi)\) in (27).

Evenness makes \(\nu=\mu+\widehat\mu\) an exact Fourier eigenmeasure. Eventually \(2n\ell_2\) is outside the zero set, so (6) gives its nonzero masses there. They alternate sign and tend to zero. No nonzero common scalar can make all these masses integers; infinitely many would have absolute value strictly between zero and one. This explicit symmetrization fails both positivity and integrality. It does not classify other correlated uses of the construction.

## Consequence for the target

The proposition closes the particularly simple proposal of obtaining an origin-free, positive unit-count homogeneous modular direction from an infinite nonperiodic measure. The explicit example shows why positive integer mass on one side of a Fourier quasicrystal identity does not survive the natural Fourier symmetrization.

Neither statement rules out the required spectrum. Its primary measure solves an affine crossing equation with a vacuum source, its multiplicities need not be one, and a sign-symmetric momentum lift has orbit-dependent masses such as \(d/4\). In addition, Cardy growth makes the whole positive primary measure non-tempered. The [analytic interpolation note](vacuum-interpolation.md) shows that this growth still permits Gaussian identities, while identifying an independent obstruction to fixed arithmetic sampling grids.

No admissible spectrum, exact proportional gap, new interval of \(\kappa\), or endpoint statement is established here.
