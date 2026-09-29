# Atomic construction review

The unit entry and complete problem were reread. This review independently checks the explicit sixfold eta-integral construction in [construction.md](construction.md), including its infinite-rank version, and preserves a separate hyperbolic triangle construction with a polynomial thermal bound. These results concern signed real coefficients. They do not establish integer multiplicities or realization as a difference of two positive target spectra.

**Verdict.** The explicit sixfold construction and the separate finite-rank integer classification both pass independent review. The construction has exact gap \(13/12\), three total-energy phases, and a version of infinite holomorphic separation rank. Finite orbit combinations have exact gaps \(13/12+M/3\) for every integer \(M\ge0\). These examples satisfy every fixed-\(a\) target-shaped Cardy upper estimate. The elementary coefficient calculation proves nonintegrality in its chosen normalization; the independently audited finite-rank integer theorem excludes every nonzero integral rescaling of any finite-rank scalar-free example. Integer directions of infinite rank remain unresolved.

## Sixfold construction audit

The whole explicit construction was read independently. The primitive \(\int_{i\infty}^{\tau}\eta^4\) is single-valued on \(\mathbb H\), has the displayed cusp expansion, and has no critical point. Differentiation of its \(S\)-transform yields the additive constant \(-2iI\); the cusp limit removes the additive constant in its \(T\)-transform. Therefore its normalized coordinate really obeys

\[
z(S\tau)=1-z(\tau),\qquad
z(T\tau)=\zeta z(\tau),\qquad
z(-\overline\tau)=\overline{z(\tau)}.
\]

The affine translation lattice is \(\mathbb Z+\zeta\mathbb Z\), because \(ST^3\) translates by one and conjugation by \(T\) translates by \(\zeta\). The construction only requires these exact transformation identities, not a global uniformization claim.

The frequency maps \(R(m,n)=(n,n-m)\) and \(C(m,n)=(m,m-n)\) follow directly from the displayed linear coordinates \(X,Y\). For \(k=(1,3)\), its rotation orbit and reflected rotation orbit are disjoint. The factor \(-i\) in the antisymmetric orbit difference is correct: complex conjugation interchanges the two orbit sums, so the entire two-variable Taylor coefficients are real. The physical function is purely imaginary and odd in angular position. Its opposite-spin coefficients are real and opposite, which is the intended signed spectrum convention.

The sum with \(c_\ell=10^{2-2\ell^2}\) converges normally on all compact subsets of \(\mathbb C^2\). Each individual exponential grows at most exponentially in \(\ell\) there, while \(c_\ell\) decays quadratically in its exponent. All symmetries, derivatives, and finite translations therefore pass through the sum. The disjoint torus frequency orbits also prove that neither the finite seed nor the infinite sum vanishes.

The support argument uses a genuine holomorphic bidisk series, not a formal modular expansion. After the fractional eta monomial has been removed, \(z(\tau)\), the eta product, and their composition with the entire torus kernel are holomorphic in \(Q=e^{2\pi i\tau/6}\) and \(W=e^{2\pi iw/6}\) for \(|Q|,|W|<1\). For any fixed radius less than one, Cauchy's estimate at a strictly larger radius gives absolute summability of all coefficients on the smaller bidisk. This proves all-temperature total variation, with no appeal to cancellations in the physical modular function.

The exact labels are

\[
p=\frac1{24}+\frac r6,\quad
\bar p=\frac1{24}+\frac s6,\quad
E=\frac1{12}+\frac{r+s}{6},\quad
J=\frac{r-s}{6}.
\]

Rotation invariance forces \(r-s\in6\mathbb Z\), and antisymmetry kills \(r=s\). Hence spin is integral, purity holds with margin \(1/12\), the scalar sector vanishes, and the total-energy phases lie in \(1/12+\frac13\mathbb Z\). The map from \((r,s)\) to \((E,J)\) is injective and only finitely many pairs occur below any energy cutoff.

For the leading term, the given

\[
\alpha=\pi\left(\frac5{\sqrt3}+i\right)
\]

satisfies \(\operatorname{Im}(\alpha^6)=1280\pi^6/\sqrt3\). The coefficient of \(z^6\) is therefore \(64\pi^6/(3\sqrt3)\). Multiplication by the sixth power of the primitive's leading coefficient gives exactly \(81\sqrt3/I^6\). All lower Taylor degrees vanish by rotation and antisymmetry, and the infinite sum multiplies this nonzero coefficient by the positive number \(\sum_\ell c_\ell\ell^6\). Thus the signed gap is attained at \(E=13/12\), \(J=\pm1\).

The infinite-rank argument is valid. Finite rank would make left translation by one an operator on a finite-dimensional section space. Its characteristic polynomial would then annihilate the kernel. Fourier uniqueness on the physical torus forces that polynomial to vanish at every \(e^{\ell\alpha}\), which are pairwise distinct because their absolute values strictly increase. Normal convergence justifies all translations and coefficient extractions. The nonzero derivative of the eta primitive supplies a local inverse, so finite rank after pullback would imply finite rank of the entire kernel by vanishing minors and holomorphic uniqueness.

The thermal upper estimate also passes. Boundedness of the invariant function \(y|\eta|^4\) gives \(|z'|\le C/y\), and vertical integration on a period-six strip yields \(|z|\le C(1+\log(1/y))\). The infinite Gaussian orbit sum is at most \(\exp(C(|z|+|v|)^2+C)\). At the larger Cauchy radius, the two eta factors cost \(O(t^{-1/2})\); the two coefficient sums cost \(O(t^{-2})\). This gives precisely

\[
P_{\mathrm{abs}}(t)
\le Ct^{-5/2}\exp(C\log^2(1/t))
\quad(0<t\le1).
\]

The exact gap gives exponential decay for \(t\ge1\). Since \(\log^2(1/t)=o(1/t)\), the stated cap \(D_a t^{-1}e^{2\pi a/t}\) follows for each fixed \(a>0\). Finite orbit sums improve the small-\(t\) bound to a polynomial. No constant uniform as \(a\downarrow0\), and no realization as a target-pair difference, is being inferred.

The subsequently added all-\(M\) exact-gap family also passes. For the distinct nodes \(x_\ell=\ell^2\), the coefficient of the top power in Lagrange interpolation is

\[
\sum_{\ell=1}^{M+1}
\frac{x_\ell^r}{\prod_{j\ne\ell}(x_\ell-x_j)}
=\begin{cases}0,&0\le r<M,\\1,&r=M.\end{cases}
\]

Dividing these weights by \(x_\ell^3\) cancels every homogeneous component of degrees \(6,8,\ldots,6+2M-2\), since \(G_{\ell k}(z,v)=G_k(\ell z,\ell v)\). The degree-\(6+2M\) coefficient at \(z^{M+6}v^M\) is

\[
-\frac{6i(\alpha\beta)^M(\alpha^6-\beta^6)}
{(M+6)!\,M!},\qquad \beta=-\overline\alpha,
\]

which is nonzero for every \(M\). The primitive's nonzero linear term and the eta product's constant term preserve the first surviving total degree. Consequently the exact gap is \(13/12+M/3\), attained at spins \(\pm1\), for every integer \(M\ge0\). The interpolation weights are rational, but the resulting spectral coefficients need not be. This is a discrete exact-gap family, not arbitrary real gap tunability.

Finally, the arithmetic calculation retains its stated limited scope. Direct moments give

\[
\frac{[z^7v]G_k}{[z^6]G_k}
=-\frac{|\alpha|^2}{7}
=-\frac{4\pi^2}{3}.
\]

Neither higher primitive coefficients nor eta-product coefficients enter the bidegree \((7,1)\). After leading-coefficient normalization, this gives \(-3/I^2\), or its displayed positive moment-ratio multiple for the infinite sum. The product inequality for \(I\) follows from \(\prod_j(1-a_j)\ge1-\sum_j a_j\) with four copies of each factor. An independent 50-digit interval replay gave

\[
0.3347454700272860<L<I<U<0.3351037316477933,
\]

and enclosed the normalized infinite next coefficient in

\[
[-26.785123,\,-26.700121].
\]

The moment-ratio bound \(1\le(\sum c_\ell\ell^8)/(\sum c_\ell\ell^6)<1.000193\) is conservative: the \(\ell=2\) difference is \(192\cdot10^{-6}\), while the \(\ell\ge3\) numerator tail is below \(10^{-12}\). These estimates prove nonintegrality in the normalization used. They do not prove that no different overall scale makes every coefficient integral.

No mathematical correction was requested. A notation-only issue in the first displayed definition names the primitive \(\nu\) while the subsequent text calls it \(u\); it was reported to the author. This review did not edit the construction or its verifier.

## Finite-rank integer theorem audit

The complete [finite-rank theorem](finite-rank.md), [source audit](source.md), and earlier [finite unary-theta classification](../cuspidal-discreteness/theta-note.md) were read. The application chain passes. The primary rationality argument and the vector-valued unbounded-denominators theorem were checked directly, and the original Serre–Stark chapter was downloaded and inspected at its definitions, Theorem A, and Corollaries 1–3. This is an audit of their hypotheses and the reductions, not a new proof of those arithmetic theorems.

The integer-column extraction is valid even if the right-frequency projection is dense. On a compact set in the left chiral variable, the absolute double series has a fixed positive-temperature majorant. The right Bohr average can therefore be taken termwise and converges locally uniformly to the desired column. All averages lie in the finite-dimensional closed section space. Conversely, the absolutely convergent sum of columns reconstructs each section, so the columns span that space.

Integer spin makes each nonzero column a single unit-coset Fourier series, and purity supplies its least exponent \(p_j\ge0\). Division by eta gives a basis

\[
f_j=q^{p_j-1/24}\sum_{n\ge0}a_{j,n}q^n,
\qquad a_{j,n}\in\mathbb Z.
\]

These functions have a finite-dimensional modular orbit and semisimple \(T\). Their vertical-strip growth is at most \(O(e^{\pi y/12})\), including after any modular precomposition. Thus the initial exponent is the only initially irrational piece of each arithmetic expansion.

The field-conjugation argument in [Rastelli–Rayhaun, Section III, equations (20)–(27)](https://arxiv.org/html/2308.06312) applies to this setting. Its analytic inputs are finite modular orbit and the stated exponential strip bound. Invariance of integer coefficients under field automorphisms is the arithmetic input; their signs play no role. The proof therefore supplies rationality of \(p_j-1/24\) without a positivity, VOA, vacuum, or finite-image assumption.

[Calegari–Dimitrov–Tang, Definition 7.3.1 and Theorem 7.3.3](https://www.math.uchicago.edu/~fcale/papers/UDC.pdf) require holomorphy, an integer-weight finite-dimensional representation, semisimple \(T\), and moderate strip growth. All are present at weight zero. Their rational-Puiseux variation in Section 7.4.6, or the bounded-denominator conclusion for the whole vector in Corollary 7.3.4 after rationality, gives a common congruence subgroup. Finite image and unitarity are not prerequisites. Multiplication by a sufficiently large power of \(\Delta\) removes initial cusp poles while preserving integral coefficients; division afterward yields weakly holomorphic modular functions, which is the correct intermediate conclusion.

Holomorphy of \(h_j=\eta f_j\) at every cusp is supplied separately by purity. For any modular matrix \(\gamma\), its weight-\(1/2\) transform is an eta multiplier times \(\eta(f_j\circ\gamma)\). The same \(O(e^{\pi y/12})\) bound cancels the eta decay, leaving a bounded cusp expansion with no negative exponents.

The deep-level conversion is correct. For \(D=24M\) and \(\gamma\in\Gamma_1(576M^2)\), the conjugate

\[
\begin{pmatrix}D&0\\0&1\end{pmatrix}
\gamma
\begin{pmatrix}D^{-1}&0\\0&1\end{pmatrix}
\]

has integral entries and lies in \(\Gamma(M)\). Thus \(f_j(D\tau)\) is invariant there. Euler's identity expresses \(\eta(D\tau)\) as a unary theta series with the standard theta multiplier and a Dirichlet character trivial on that subgroup. Holomorphy at rational cusps is preserved by dilation. This checks the hypotheses for [Serre–Stark, Theorem A and Corollary 1](https://people.mpim-bonn.mpg.de/zagier/files-restricted/doi/10.1007/BFb0065293/fulltext.pdf); no noncongruence version of their theorem is invoked.

Undoing the dilation produces only finitely many rational unary theta scales. To check the final normalization explicitly, for a term \(\sum_n a(n)q^{\alpha n^2}\) choose a period multiple \(K\) with \(\alpha K\in\mathbb Z\), set \(N=\alpha K^2\), and split \(n\) modulo \(K\). A residue \(n_0\) becomes precisely the component with index \(2\alpha K n_0\) modulo \(2N\). Therefore the previously proved finite unary-theta classification applies to the left-right pairing. Its finite Weil-representation averaging accommodates theta identities, and the circle scalar sieve then gives zero for a scalar-free direction.

The conclusion is exactly conditional on finite holomorphic rank. A nonzero scalar-free integer direction must have infinite rank. In particular a finite-rank real example cannot acquire all-integer atomic coefficients after a nonzero global rescaling. The proof does not infer finite rank from integrality or finitely many energy phases, and it does not resolve the infinite-rank real example's arithmetic status.

## Hyperbolic triangle supplement

The following independently checked alternative uses \(N\ge7\). It gives a nonzero pure, gapped, scalar-free real atomic spectrum with finitely many energy phases, and a polynomial absolute thermal bound. Its gap is bounded below by \(13/12\); exact attainment and holomorphic separation rank are not asserted in this supplement.

## Orbifold lift

Fix an integer \(N\ge7\), and let \(\Lambda_N\) be the orientation-preserving triangle group of signature \((2,3,N)\). The compact orbifold

\[
X_N=\Lambda_N\backslash\mathbb D
\]

has underlying Riemann sphere, with three marked cone points. Remove the order-\(N\) point. The resulting orbifold has signature \((2,3,\infty)\), hence has the modular orbifold as its conformal uniformization. Equivalently, the universal cover of \(\mathbb D\) with the \(\Lambda_N\)-orbit of the order-\(N\) point deleted is a half-plane. Its covering map supplies

\[
u_N:\mathbb H\longrightarrow\mathbb D,\qquad
u_N(\gamma\tau)=\varrho_N(\gamma)u_N(\tau),
\]

where

\[
\varrho_N:\operatorname{PSL}_2(\mathbb Z)\twoheadrightarrow\Lambda_N,
\qquad
\varrho_N(T)^N=1.
\]

This is a holomorphic covering onto the disk with that discrete orbit removed; it is not a biholomorphism onto the disk. The quotient description is also enough to identify the kernel as the normal closure of \(T^N\). The relation \(T^N=1\) does not make the quotient finite when \(N\ge7\).

In particular \(u_N(\tau+N)=u_N(\tau)\). In the variable

\[
Q=e^{2\pi i\tau/N},
\]

it descends to a bounded holomorphic map \(v_N:\mathbb D^\times\to\mathbb D\), which extends across zero. Its value at zero is the order-\(N\) cone point. Apply a disk automorphism so this value is zero. With compatible reflection normalization,

\[
v_N(0)=0,\qquad
v_N(\overline Q)=\overline{v_N(Q)},\qquad
|v_N(Q)|\le|Q|.
\tag{1}
\]

The last assertion is Schwarz's lemma. The reflection normalization follows either by lifting the reflection of the three-point orbifold or by choosing corresponding mirrored triangle domains. It is important to preserve this normalization when checking the reality of the atomic coefficients.

## Odd eigenfunction

Take a real Dirichlet eigenfunction on a hyperbolic triangle with angles \(\pi/2,\pi/3,\pi/N\), choosing its positive Laplacian eigenvalue above \(1/4\). Such eigenvalues exist because the compact Dirichlet problem has an unbounded discrete spectrum. Odd reflection across all three sides extends the eigenfunction to a nonzero real eigenfunction \(\Phi\) on \(\mathbb D\). The corner angles are integral submultiples of \(\pi\), so the reflection relations close consistently; local elliptic regularity gives a smooth, real-analytic extension across the sides and vertices.

The extended function is invariant under \(\Lambda_N\) and odd under each side reflection. It is bounded because it descends to a compact orbifold. Choose the reflection appearing in (1) to be \(z\mapsto\overline z\), so

\[
\Phi(\overline z)=-\Phi(z).
\tag{2}
\]

Every disk Laplace eigenfunction extends holomorphically to its complex double. This applies to compact-quotient eigenfunctions, not just cusp forms on a noncompact quotient; see [Krötz, Theorem 7.1 and the description of the crown](https://archive.mpim-bonn.mpg.de/4076/1/preprint_2007_50.pdf). In disk coordinates write this extension as \(\widetilde\Phi(z,w)\), with physical slice \(w=\overline z\).

The two exact symmetries are

\[
\widetilde\Phi(w,z)=-\widetilde\Phi(z,w),\qquad
\overline{\widetilde\Phi(\overline w,\overline z)}
=\widetilde\Phi(z,w).
\tag{3}
\]

They follow first on the physical slice from oddness and reality, then on the bidisk by holomorphic uniqueness. Consequently the Taylor coefficients of

\[
H(Q,R)=i\,\widetilde\Phi(v_N(Q),v_N(R))
\tag{4}
\]

are real and antisymmetric under interchange of their indices. The factor \(i\) is essential: the physical function \(i\Phi\) is purely imaginary, while its Fourier coefficients in the angular variable are real.

## Atomic spectrum

Define

\[
F(\tau)=i\sqrt y\,|\eta(\tau)|^2\Phi(u_N(\tau)),
\qquad \tau=x+iy.
\tag{5}
\]

The factor \(\sqrt y\,|\eta|^2\) is exactly invariant under the full modular group. Equivariance of \(u_N\) and invariance of \(\Phi\) prove full modular invariance of \(F\). This uses no arithmetic restriction on a charge parameter.

Write \(\eta(\tau)=q^{1/24}E(q)\), where \(E(q)=\prod_{m\ge1}(1-q^m)\). The holomorphic numerator of (5) is

\[
(QR)^{N/24}E(Q^N)E(R^N)H(Q,R).
\tag{6}
\]

After removing the displayed fractional monomial, this is holomorphic on the full bidisk. Therefore its Taylor expansion converges absolutely on every smaller closed bidisk. On the physical slice it gives

\[
\frac{F(\tau)}{\sqrt y}
=\sum_{k,l\ge0}b_{kl}
e^{-2\pi y[1/12+(k+l)/N]}
e^{2\pi ix(k-l)/N},
\qquad b_{kl}\in\mathbb R,\quad b_{lk}=-b_{kl}.
\tag{7}
\]

Full \(T\)-invariance eliminates every coefficient with \(k-l\notin N\mathbb Z\). This can be seen directly by applying the root-of-unity rotation to the bidisk series; uniqueness of its Taylor coefficients gives the congruence. Thus

\[
E=\frac1{12}+\frac{k+l}{N},\qquad
J=\frac{k-l}{N}\in\mathbb Z.
\tag{8}
\]

The map from \((k,l)\) to \((E,J)\) is injective. Hence there is no hidden aggregation issue in identifying coefficients. The support is locally finite, and

\[
E-|J|=\frac1{12}+\frac{2\min(k,l)}N\ge\frac1{12}.
\tag{9}
\]

Antisymmetry gives \(b_{kk}=0\), so the scalar sector vanishes exactly. Every nonzero spin is an integer of absolute value at least one, yielding

\[
E\ge\frac{13}{12}.
\tag{10}
\]

This is a gap lower bound, not an assertion that the first possible label has nonzero coefficient. Absolute convergence on smaller bidisks proves \(\sum|b_{kl}|e^{-2\pi tE}<\infty\) for every \(t>0\). Nonzero \(\Phi\) and the open image of \(u_N\) ensure \(F\ne0\). The Fourier series and its differentiated versions decay exponentially at the modular cusp, so \(F\) belongs to the scalar-free cuspidal \(L^2\) space.

The energy phases lie in the finite set

\[
E\bmod1\in
\left\{\frac1{12}+\frac jN\bmod1:0\le j<N\right\}.
\tag{11}
\]

This does not contradict the existing unit- or half-unit-phase theorem: that theorem uses spherical triangle quotients, whereas \(N\ge7\) gives a hyperbolic triangle quotient.

## Polynomial absolute thermal bound

The convergence argument can be strengthened beyond mere finiteness at each positive temperature. Write the eigenvalue of \(\Phi\) as \(s(1-s)\), with \(s=1/2+ir\). A bounded hyperbolic eigenfunction is the Poisson transform of a distribution on the boundary circle; [Anantharaman–Zelditch, Theorem 3.2](https://irma.math.unistra.fr/~anantharaman/intertwiningPeyrJune111.pdf), records this representation and explicitly applies it to bounded cocompact automorphic eigenfunctions. Thus for a distribution \(T_\Phi\) of some finite order \(m\),

\[
\widetilde\Phi(z,w)
=\left\langle T_\Phi(\theta),
\left[\frac{1-zw}
{(1-ze^{-i\theta})(1-we^{i\theta})}\right]^s
\right\rangle.
\tag{12}
\]

The logarithms defining the power are the branches normalized at \(z=w=0\). Each of the three factors inside the logarithm lies in a right half-plane. Consequently the imaginary part of the logarithm is uniformly bounded on the bidisk. For \(|z|,|w|\le r_0<1\), the modulus of the undifferentiated kernel is at most

\[
C_s(1-r_0)^{-1}.
\]

Each derivative in \(\theta\) introduces at most one additional inverse power of \(1-r_0\). The definition of distributional order therefore gives

\[
\sup_{|z|,|w|\le r_0}
|\widetilde\Phi(z,w)|
\le C(1-r_0)^{-(m+1)}.
\tag{13}
\]

Using (1), the same bound holds for \(H\). Let \(H(Q,R)=\sum h_{kl}Q^kR^l\). For \(0<r_0<1\), apply Cauchy's estimate at radius \(R_0=(1+r_0)/2\):

\[
\begin{aligned}
\sum_{k,l\ge0}|h_{kl}|r_0^{k+l}
&\le
\sup_{|Q|,|R|\le R_0}|H(Q,R)|
\left(1-\frac{r_0}{R_0}\right)^{-2}\\
&\le C(1-r_0)^{-(m+3)}.
\end{aligned}
\tag{14}
\]

Euler's pentagonal identity has coefficients \(0,\pm1\) at quadratic indices. Hence

\[
\sum_{j\ge0}|[q^j]E(q)|\,r_0^{Nj}
\le C_N(1-r_0)^{-1/2}.
\tag{15}
\]

Multiplying the two eta factors in (6) costs at most one further inverse power. With \(r_0=e^{-2\pi t/N}\), equations (14)–(15) imply

\[
P_{\mathrm{abs}}(t)
:=\sum_{E,J}|d(E,J)|e^{-2\pi tE}
\le Ct^{-B},
\qquad 0<t\le1,\qquad B=m+4.
\tag{16}
\]

For \(t\ge1\), equation (10) and the finite value \(P_{\mathrm{abs}}(1)\) give exponential decay. Enlarging \(C\) makes the bound \(Ct^{-B}\) valid for all \(t>0\).

For every fixed \(a>0\), the elementary maximum of \(x^{B-1}e^{-x}\) now gives

\[
P_{\mathrm{abs}}(t)
\le C_a t^{-1}e^{2\pi a/t}
\qquad(t>0).
\tag{17}
\]

Any prescribed positive prefactor in this estimate can be met by a sufficiently small nonzero real rescaling of \(F\), for that fixed \(a\). This does not realize the rescaled spectrum as an actual difference of two target partitions.

## Integer boundary

The proof gives real Taylor coefficients, not integer ones. Neither compactness, algebraic triangle angles, nor a choice of eigenfunction normalization proves that all nonzero coefficients are commensurable. A scalar rescaling cannot be assumed to fix this issue.

The easy integer example \(\sqrt y\,|\eta|^2\) shows that signed integrality, pure support, a positive gap, and full modular invariance alone do not imply vanishing. Its scalar coefficients are nonzero, so it does not answer the scalar-free question. The present triangle construction supplies the complementary scalar-free example with real coefficients.

One tempting integer construction using \(A_1^7\) lattice gluing also collapses: each theta coset depends only on Hamming weight, and a quadratic-form-preserving binary map preserves that weight modulo four. Each nontrivial residue class has at most two relevant weights. The transition matrix between two weight classes has prescribed equal row and column sums, forcing the two off-diagonal counts to agree. Consequently the aggregated partition function is unchanged by replacing the gluing map by its inverse, and the proposed parity-odd difference vanishes.

No integer rigidity theorem removing the finite-rank hypothesis is established here. In particular, this review does not turn a bound on physical \(L^2\) norms into a boundary evaluation estimate, infer coefficient quantization from rational energy locations, or assert finite holomorphic separation rank for the hyperbolic-triangle construction.
