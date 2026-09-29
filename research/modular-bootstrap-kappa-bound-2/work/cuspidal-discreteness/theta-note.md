# Finite unary-theta obstruction

Finite products of rational unary theta series cannot give a nonzero scalar-free homogeneous modular spectrum. This includes different left and right levels, arbitrary complex coefficient matrices, and coefficient matrices whose modular invariance holds only after theta-function identities. Every invariant function in this class is a finite linear combination of circle Narain theta functions. Consequently its scalar projection is injective, and an origin-free nonzero member has signed energy gap strictly below \(1/2\).

This is a theorem about the stated theta ansatz. It does not assume that an arbitrary discrete homogeneous modular spectrum has finite holomorphic separation rank, a finite-image modular representation, or a unary-theta expansion. The general scalar-free discrete-spectrum question remains open here.

## Statement

For a positive integer \(N\), set

\[
\theta_{N,r}(\tau)=\sum_{n\equiv r\; (2N)}q^{n^2/(4N)},
\qquad r\in\mathbb Z/(2N),\quad q=e^{2\pi i\tau}.
\]

Let \(F\) be a finite sum

\[
F(\tau)=\sqrt y\sum_{N,M}\sum_{r\; (2N),\;s\; (2M)}
c_{N,M,r,s}\,\theta_{N,r}(\tau)
\overline{\theta_{M,s}(\tau)},
\qquad y=\operatorname{Im}\tau,
\tag{1}
\]

with arbitrary complex coefficients. Suppose \(F\) is invariant under the full modular group. Then there are finitely many radii \(R_j>0\) and coefficients \(\lambda_j\in\mathbb C\) such that

\[
F(\tau)=\sqrt y\sum_j\lambda_j\Theta_{R_j}(\tau),
\quad
\Theta_R(\tau)=\sum_{m,n\in\mathbb Z}
e^{-\pi y(m^2/R^2+n^2R^2)+2\pi ixmn}.
\tag{2}
\]

In particular:

* If the \(J=0\) Fourier coefficient of \(F\) vanishes identically, then \(F=0\).
* The same conclusion follows if all positive-energy scalar coefficients vanish, even without separately requiring the origin coefficient to vanish.
* Every such \(F\) is parity even, \(F(-x+iy)=F(x+iy)\).
* If \(F\ne0\) and its origin coefficient vanishes, its signed spectrum has gap less than \(1/2\). Thus it cannot be a nonzero gap-preserving direction between target spectra with gap at least \(1/2\).

The conclusion requires neither positivity nor integrality of the coefficient matrix or of the resulting signed spectrum.

## Weil invariant

The theta vector of level \(N\) belongs to the rank-one even lattice \(L_N=\sqrt{2N}\,\mathbb Z\). A product block in (1) transforms through the discriminant module

\[
D_{N,M}=L_N^*/L_N\oplus (L_M^*/L_M)^-,
\qquad
Q(r,s)=\frac{r^2}{4N}-\frac{s^2}{4M}\pmod1.
\tag{3}
\]

Its signature is zero. The factor \(\sqrt y\) cancels the absolute modular weight, so only this finite Weil representation acts on the coefficients. A coefficient matrix itself need not be invariant: theta components have relations such as \(\theta_{N,r}=\theta_{N,-r}\). This causes no problem. Average the coefficients over a common finite quotient through which all product representations factor. Because the represented function \(F\) is already invariant, this averaging leaves \(F\) unchanged and replaces each block by invariant coefficients. This is the standard averaging argument for an equivariant linear map; it does not require the map from coefficients to functions to be injective.

For equal levels, the diagonal subgroup of \(D_{N,N}\) is self-dual and isotropic. Bieker's Theorem 1.1 states that whenever a discriminant form admits such a subgroup, its Weil-invariant space is spanned by characteristic vectors of all self-dual isotropic subgroups. [Bieker, *Invariants for the Weil representation and modular units for orthogonal groups of signature (2,2)*, Theorem 1.1 / 3.1](https://arxiv.org/pdf/2108.08107).

The same spanning assertion holds for (3) with arbitrary \(N,M\), with the invariant space equal to zero if there is no self-dual isotropic subgroup. Here is the extra argument. Every primary component \(D_{N,M,p}\) needs at most two generators. Its signature is even: this holds for every odd-primary discriminant form, and the 2-primary component is a sum of two odd-rank cyclic forms, hence has even signature as well. The local invariant classification of Müller–Scheithauer says that each invariant is a sum of isotropic lifts from the listed fundamental discriminant forms. Every nontrivial fundamental form needs at least three generators for odd \(p\), and four for \(p=2\). Thus only the trivial fundamental form can occur here. [Müller–Scheithauer, *The invariants of the Weil representation of \(SL_2(\mathbb Z)\)*, the table preceding Theorem 7.9 and Theorem 7.9](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/invariants.pdf).

Indeed, if \(H\subset D_{N,M,p}\) is isotropic, the subquotient \(H^\perp/H\) also needs at most two generators: a subgroup of a finite abelian \(p\)-group with at most two generators has at most two generators, and taking a quotient cannot increase this number. A lift from the trivial discriminant form therefore requires \(H^\perp/H=0\), which says exactly that \(H\) is self-dual. The prime-by-prime decomposition of the Weil invariant space then gives the claimed global span.

## Circle lattice

For a self-dual isotropic subgroup \(H\subset D_{N,M}\), its inverse image in \(L_N^*\oplus L_M^*\) is an even unimodular lattice \(\Lambda_H\) of signature \((1,1)\). The theta function obtained by summing product components indexed by \(H\) is precisely its Siegel–Narain theta function with the original left and right real axes.

For completeness, every even unimodular lattice of this signature has a null basis \(v,w\) with \((v,w)=1\). To see this, write its integral Gram matrix as

\[
\begin{pmatrix}2a&b\\b&2c\end{pmatrix},
\qquad b^2-4ac=1.
\]

The square discriminant supplies a nonzero rational null vector, which can be scaled to a primitive integral vector \(v\). Unimodularity gives an integral \(w\) with \((v,w)=1\). If \(w^2=2k\), replace \(w\) by \(w-kv\), making it null without changing the pairing. The resulting Gram determinant is \(-1\), so these vectors form a full lattice basis.

After harmless sign choices and possibly interchanging the null generators, their coordinates along the fixed left and right axes are

\[
v=\frac1{\sqrt2R}(1,1),
\qquad w=\frac R{\sqrt2}(1,-1)
\]

for some \(R>0\). A vector \(mv+nw\) therefore has

\[
E=\frac{m^2/R^2+n^2R^2}{2},\qquad J=mn.
\]

Its theta function is exactly \(\Theta_R\). This proves (2). In a mixed-level block, existence of \(H\) in particular forces \(NM\) to be a square, because \(|H|^2=|D_{N,M}|=4NM\); blocks violating this condition have zero invariant projection.

## Scalar injection

Apply \(\Theta_R=\Theta_{1/R}\), normalize every radius to \(R\ge1\), and combine repeated radii. If the largest remaining radius is \(R_*>1\), the smallest positive energy in the combined spectrum is

\[
E_* = \frac1{2R_*^2},\qquad J=0.
\]

Its coefficient is \(2\lambda_{R_*}\ne0\). No smaller radius contributes there: its first momentum scalar has larger energy, and every winding scalar has energy at least \(1/2\). If the only remaining radius is 1, the scalar at \(E=1/2\) instead has coefficient \(4\lambda_1\ne0\). This proves scalar injectivity and is the finite-support case of the [circle-theta theorem](../homogeneous-direction/README.md).

Each circle origin has coefficient one. Thus origin cancellation means \(\sum_j\lambda_j=0\). A nonzero combination satisfying this cannot consist solely of radius 1, so \(R_*>1\) and its exact signed gap is \(1/(2R_*^2)<1/2\). Parity follows directly from \(m\mapsto-m\) in each circle spectrum. In particular, a parity-odd or antisymmetric matrix ansatz either vanishes after theta identities or fails modular invariance.

## Scope and review

The statement also covers finite products of rational unary series \(\sum_n a(n)q^{\alpha n^2}\) with \(\alpha>0\) rational and periodic coefficients \(a(n)\): choose a period multiple \(K\) with \(\alpha K\in\mathbb Z\), put \(N=\alpha K^2\), and decompose into residue classes modulo \(K\). Each class is a component \(\theta_{N,r}\) with \(r=2\alpha K n\pmod{2N}\). Rationally shifted unary series reduce similarly after clearing denominators.

The Weil-classification inputs are the cited mathematical theorems; the reduction from those inputs to (2) and scalar injectivity is supplied above. The [independent review](theta-review.md) checks the equal-level argument, finite-group averaging, the mixed-level generator bound, and the scalar-injectivity implication. A separate small-level numerical commutant check found no antisymmetric exception; it is exploratory evidence only and is not used in the proof.

No classification of general noncongruence weight-\(1/2\) vectors, infinite theta superpositions without absolute convergence, or infinite-rank holomorphic kernels is claimed. Those possibilities remain outside this obstruction.
