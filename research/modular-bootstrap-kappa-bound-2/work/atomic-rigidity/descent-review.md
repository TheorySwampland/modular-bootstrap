# Independent review of entire descent

## Verdict

**PASS.** The complete [descent proof](descent.md) establishes the claimed equivalence between homogeneous pure modular kernels on the exact energy grid \(1/12+(1/3)\mathbb Z\) and entire two-variable kernels with the stated hexagonal translation and rotation symmetries. The argument does not assume finite holomorphic rank, a finite modular image, real coefficients, integrality, or a scalar condition.

The review checked the energy congruence, bidisk convergence, modular reflection convention, subgroup identity, universal covering, normalization of the period lattice, joint extension at the punctures, Hartogs extension, uniqueness, and the full converse. No substantive gap or incorrect factor was found. The arithmetic corollary is a valid application of the separately reviewed [entire elliptic rigidity theorem](elliptic.md); the present review checks that interface and relies explicitly on [elliptic-review.md](elliptic-review.md) for its arithmetic algebraization input.

## Spectral coordinate and holomorphic identity

The change of variables in equation (6) is exact. If \(p+q=1/12+m/3\) and \(p-q=J\), then

\[
p=\frac1{24}+\frac{m+3J}{6},\qquad
q=\frac1{24}+\frac{m-3J}{6}.
\]

The two numerators \(r=m+3J\), \(s=m-3J\) are integers. Purity makes them nonnegative: already \(r=-1\) would give \(p=-1/8<0\). In particular, the proof correctly derives the stronger chiral lower bound \(p,q\ge1/24\) from this particular phase offset. It does not impose that bound on a general pure spectrum.

Absolute thermal convergence gives normal convergence on compact subsets of \(\mathbb H^2\), by using the smaller of the two imaginary parts. After the common fractional monomial is removed, the remaining series \(D(Q,W)\) is holomorphic on the full unit bidisk, including its axes. The eta products divided out in equation (7) are nonvanishing holomorphic units there. Thus \(K=B(Q,W)\) has separate period six and a jointly holomorphic extension to either cusp coordinate being zero. No cancellation or interchange of a conditionally convergent signed series is used.

The reflection automorphism is the correct one for the physical slice \(w=-\bar\tau\): it fixes \(S\) projectively and sends \(T\) to \(T^{-1}\). Dividing by the eta factors makes the modular identity weight zero. Its continuation off the physical slice is legitimate because that slice is a maximal totally real open set in the local complex coordinates \(x=(\tau-w)/2\), \(y=(\tau+w)/(2i)\). Successive one-variable identity theorems give the displayed identity on the connected product domain.

Conjugating the separate \(T^6\) identity by this full product identity gives invariance under the separate normal closure \(N\). This is an operator identity on the whole holomorphic section space; that space need not be finite-dimensional.

## Group and period normalization

For \(\Gamma=\mathrm{PSL}_2(\mathbb Z)\), the character \(\chi(T)=\zeta\), \(\chi(S)=-1\) realizes its full abelianization \(C_6\). Hence its kernel is exactly \(\Gamma'=[\Gamma,\Gamma]\), of index six. The elliptic conjugacy classes have nontrivial character, so this subgroup is torsion-free. The cusp stabilizer surjects onto the quotient, giving one cusp of width six. The area calculation then gives genus one, as stated.

The differential character is also correct: pullback by \(S\) multiplies \(\eta^4d\tau\) by \(-1\), while pullback by \(T\) multiplies it by \(\zeta\). At the cusp,

\[
\eta^4d\tau
=\frac3{\pi i}\prod_{n\ge1}(1-Q^{6n})^4\,dQ.
\]

This verifies both the numerical factor and the absence of a cusp zero. The differential is nonzero in the interior as well. It is therefore a nowhere-zero differential on the compact genus-one surface.

Writing \(u=\int_{i\infty}^{\tau}\eta^4\), the integration constant in \(u(S\tau)+u(\tau)\) is \(2u(i)=-2iI\). The translation constant in \(u(T\tau)=\zeta u(\tau)+c\) vanishes at infinity. These checks give exactly

\[
U(S\tau)=1-U(\tau),\qquad U(T\tau)=\zeta U(\tau),
\]

with \(U(i)=1/2\) and leading coefficient \(A=3/(2\pi I)>0\).

There is no unproved choice of a finite-index period sublattice. Every word in the two affine transformations has translation part in \(\mathbb Z[\zeta]\); words in \(\Gamma'\) have trivial linear part. Conversely, \(ST^3\) translates by one and its \(T\)-conjugate translates by \(\zeta\). Every period of the differential comes from a loop in \(\Gamma'\). Thus the full period lattice, not merely a sublattice, is \(\Lambda=\mathbb Z+\zeta\mathbb Z\).

The genus-one Abel map identifies the compactification with \(\mathbb C/\Lambda\). Removing its marked cusp identifies the original quotient with the punctured torus. Pulling back the covering \(\mathbb C\setminus\Lambda\to(\mathbb C/\Lambda)\setminus\{0\}\) along its universal cover shows that \(U:\mathbb H\to\mathbb C\setminus\Lambda\) is a surjective universal covering. Its deck group is the kernel of the map from the punctured-torus fundamental group to that of the compact torus, namely \([\Gamma',\Gamma']\).

Finally, the peripheral loop \(T^6\) is a commutator of free generators, up to conjugacy and orientation. Its normal closure inside the free group \(\Gamma'\) is exactly \([\Gamma',\Gamma']\), since adjoining that relation gives \(\mathbb Z^2\). This subgroup is characteristic in \(\Gamma'\) and normal in \(\Gamma\). The two opposite normal-closure inclusions in equation (15) therefore follow. The proof correctly distinguishes \(N\), \(\Gamma'\), and the principal congruence subgroup \(\Gamma(6)\).

## Descent and extension

Separate deck invariance permits holomorphic descent under the product covering, giving \(G_0\) on \((\mathbb C\setminus\Lambda)^2\). The affine coefficients of the reflected modular element are their complex conjugates. This statement concerns the real modular matrices and the affine representation; it does not assume that the spectral coefficients are real. It gives precisely the paired periods \((\lambda,\bar\lambda)\), rather than two independent period lattices.

The local removal step supplies joint holomorphy, which is stronger than pointwise boundedness in the first variable. Near \(Z=0\), the inverse \(Q(Z)\) exists because \(\mathcal U'(0)=A\ne0\). Near any \(V_0\notin\Lambda\), a local covering lift \(w(V)\) exists. Both coordinates in

\[
B\left(Q(Z),e^{2\pi iw(V)/6}\right)
\]

are holomorphic, and, after shrinking the neighborhood, lie in a compact sub-bidisk. This proves the needed parameter-uniform extension directly. Agreement with the original descent on the punctured neighborhood follows from the cusp lift and deck invariance.

The translation step is valid because \(\bar\Lambda=\Lambda\): translating a point with its second coordinate outside the lattice keeps that coordinate outside the lattice. The analogous second-variable construction is also valid. Uniqueness on the common dense open subset makes all local extensions compatible. Their union is exactly \(\mathbb C^2\setminus(\Lambda\times\Lambda)\).

The remaining missing points are isolated in complex dimension two. Hartogs' removable-point theorem applies in a small polydisk around each of them, without a growth bound at the intersection. It gives the claimed entire function. Its uniqueness and the continuation of its symmetries follow from the identity theorem. The repeated notation \(G_{\mathrm{ext}}\) for translated local extensions is harmless: the right-hand side denotes the already constructed chart at the origin.

## Converse and arithmetic interface

For an entire \(G\) satisfying the stated symmetries, its pullback times the normalized eta products is holomorphic on the full \((Q,W)\) bidisk. Rotation kills coefficients except when \(r-s\) is divisible by six. This also implies that \(r+s\) is even, so

\[
J=\frac{r-s}{6}\in\mathbb Z,\qquad
E=\frac1{12}+\frac{r+s}{6}
\in\frac1{12}+\frac13\mathbb Z.
\]

Thus the converse does recover the third-unit energy grid, rather than merely a sixth-unit grid. The labels determine \((r,s)\) uniquely. Nonnegative indices give purity and local finiteness, and absolute convergence of a holomorphic bidisk Taylor series gives the required thermal total variation at every positive temperature. The affine \(S\) action is a simultaneous sign reversal followed by the paired period one, so the assumed symmetries also give full modularity. The reality equivalence follows from the invertible real local substitution, as claimed.

For the added integer corollary, distinguish the coordinate in this note from the arithmetic coordinate

\[
U_0(\tau)=\frac{\pi i}{3}\int_{i\infty}^{\tau}\eta(s)^4\,ds.
\]

The exact relation is \(U=A U_0\), with \(A=3/(2\pi I)\). Hence \(\mathcal G(u,v)=G(Au,Av)\) is entire and expresses the same spectral kernel in the normalization used by [elliptic.md](elliptic.md). Integral spectral coefficients give its required integral \(Q,W\) coefficient array; division by the two normalized eta products preserves integrality. The separately audited theorem therefore gives \(\mathcal G=C\in\mathbb Z\), and hence

\[
G=C,\qquad
\Theta(\tau,w)=C\eta(\tau)\eta(w),\qquad
\mathcal F(\tau)=C\sqrt y\,|\eta(\tau)|^2.
\]

The leading scalar coefficient is \(C\) at \(E=1/12\), so a vanishing scalar sector forces zero. This deduction uses [elliptic-review.md](elliptic-review.md) for the algebraization theorem; that source theorem is not independently re-audited here. Neither the descent nor this interface replaces the exact phase offset by an arbitrary one. Antisymmetry remains sufficient for scalar vanishing and is not inferred from scalar vanishing alone.

## Source check

The cited [Knibbeler–Lombardo–Veselov paper, Section 8](https://arxiv.org/html/2002.09388v2#S8), was inspected directly. It identifies the modular commutator quotient as a one-punctured equianharmonic torus and gives free generators. Its discussion distinguishes that quotient from the twelve-punctured \(\Gamma(6)\) quotient. Passing from the paper's \(\mathrm{SL}_2\) convention to the projective action agrees with the index-six calculation above.

[DLMF §23.18](https://dlmf.nist.gov/23.18) supplies the cited eta modular transformation. The translation phase also follows directly from the eta product. The argument's further group, covering, and puncture-removal steps are supplied in the reviewed proof and were checked above; the source reference is not being used to assume the entire descent conclusion.

This review establishes the analytic descent, its converse, and the formal application of the separately reviewed arithmetic theorem. It makes no conclusion about arbitrary energy phases, arbitrary discrete spectra, positive-vacuum existence, or the value of \(\kappa_*\).
