# Arithmetic source audit

The audited arithmetic route is decisive **conditional on finite holomorphic separation rank**. It does not prove that an arbitrary atomic automorphic kernel has finite rank. It also does not require rational energies, finite \(T\)-order, positivity, or an operator algebra as an input.

## Finite orbit

Let \(Q=e^{2\pi i\tau}\). The relevant analytic consequence of Rastelli–Rayhaun is:

> If a nonzero holomorphic function \(g\) has finite-dimensional modular orbit, the stated moderate growth, and an expansion \(g=Q^\alpha\sum_{n\geq0}a_nQ^n\) with \(a_n\in\mathbb Z\), then \(\alpha\in\mathbb Q\).

This is an extraction from their proof, rather than a separately numbered theorem in their paper. Their definition of quasi-automorphy requires finite-dimensional \(\operatorname{span}\{g(\gamma\tau):\gamma\in\operatorname{SL}_2(\mathbb Z)\}\) and, on every vertical strip bounded away from the real axis, a bound \(A\exp(B\operatorname{Im}\tau)\). Equations (21)–(27) use field conjugation and the incompatibility of an \(e^{-\alpha/\tau}\) factor with finite logarithmic cusp expansions. The argument uses that integers are fixed by field automorphisms; it does not use their signs. It even permits logarithmic other components. [Rastelli–Rayhaun, *Rationality in four dimensions*, Physical Review D 109 (2024), 105018, §III, pp. 105018-4–5, equations (20)–(27)](https://arxiv.org/abs/2308.06312)

The proof cites Anderson–Moore, Proposition 2, for preservation of quasi-automorphy under coefficient-and-exponent field conjugation. The newer paper supplies the logarithmic asymptotic argument explicitly. Thus an initially irrational prefactor is not, by itself, an escape from the finite-orbit arithmetic result. An arbitrary non-arithmetic-progression exponent set, or an infinite-dimensional orbit, remains outside this conclusion.

## Congruence

Calegari–Dimitrov–Tang define their vector-valued forms by holomorphy on \(\mathbb H\), a finite-dimensional \(\operatorname{PSL}_2(\mathbb Z)\)-representation, integer weight, semisimple \(T\), and moderate growth in vertical strips. The representation need not be irreducible or unitary. Definition 7.3.1 and Remark 7.3.2 explicitly allow irrational exponents in the ambient representation. Theorem 7.3.3 concludes that a selected component with an integral ordinary Fourier expansion is a classical modular form on a congruence subgroup. Section 7.4.6 records rational-Puiseux variants. Finite local monodromy is derived, rather than assumed. [Calegari–Dimitrov–Tang, *The unbounded denominators conjecture*, JAMS 38 (2025), Definition 7.3.1, Remark 7.3.2, Theorem 7.3.3, and §7.4.6](https://math.uchicago.edu/~fcale/papers/UDC.pdf)

For a component that initially has a cusp pole, first multiply by a sufficiently high power of \(\Delta\); divide it out after applying the theorem. The resulting weight-zero component is therefore a **weakly holomorphic modular function**: it is holomorphic on \(\mathbb H\), but can have cusp poles. Calling this component holomorphic at every cusp would be an unjustified strengthening.

The semisimplicity condition is material. Question 7.4.5 discusses the logarithmic setting; its proposed extension is not the theorem used here. The half-integral-weight reduction is explicitly mentioned in footnote 5, but dividing a weight-\(1/2\) section by \(\eta\) gives a particularly direct weight-zero application.

## Application to an integer column

Suppose a finite-dimensional space \(V\) of holomorphic weight-\(1/2\) sections is stable under the modular action and is spanned by columns

\[
h_r(\tau)=\sum_{p\geq0}d(p,r)e^{2\pi i p\tau},
\qquad d(p,r)\in\mathbb Z,
\qquad p-r\in\mathbb Z.
\]

Assume these expansions converge absolutely at every positive imaginary part. These are the section-space hypotheses to establish from finite rank by extraction of right-frequency columns; the cited arithmetic papers do not establish that extraction.

Each nonzero column is a \(T\)-eigenfunction. Choose a finite column basis \(h_1,\ldots,h_m\), and put \(g_j=h_j/\eta\). Division cancels the common half-weight automorphy factor and gives an honest weight-zero modular representation. Its \(T\)-matrix is semisimple, since the chosen columns are \(T\)-eigenvectors and division by \(\eta\) adds the same scalar twist.

If \(p_j\) is the least frequency with nonzero coefficient in \(h_j\), then

\[
g_j(\tau)
=Q^{p_j-1/24}
\left(\sum_{n\geq0}b_{j,n}Q^n\right)
\prod_{n\geq1}(1-Q^n)^{-1},
\qquad b_{j,n}\in\mathbb Z.
\]

Thus \(g_j=Q^{p_j-1/24}\sum_{n\geq0}a_{j,n}Q^n\) with \(a_{j,n}\in\mathbb Z\). Every modular transform of \(h_j\) is a finite linear combination of the columns and has nonnegative frequencies. Consequently every transform of \(g_j\) has at most \(O(e^{\pi y/12})\) growth as \(y\to\infty\), uniformly on bounded real intervals.

Rastelli–Rayhaun gives \(p_j-1/24\in\mathbb Q\). The selected-component theorem of Calegari–Dimitrov–Tang then supplies a congruence subgroup fixing \(g_j\). Taking a common principal subgroup, there is \(M\geq1\) such that all \(g_j\) are invariant under \(\Gamma(M)\).

The original \(h_j=\eta g_j\) has the Dedekind eta multiplier on that subgroup. Its holomorphy at **all** cusps follows separately from the nonnegative-frequency property of its full modular orbit. This is exactly where purity supplies a stronger conclusion than the bounded-denominator theorem alone.

## Theta normalization

Serre–Stark uses the standard theta multiplier, so it is useful to make the conversion explicit. Set \(D=24M\). Euler's identity gives

\[
\eta(24M\tau)
=\frac12\sum_{n\in\mathbb Z}\chi_{12}(n)Q^{Mn^2}.
\]

This has weight \(1/2\), level \(576M\), and character \(\chi_{12M}\). For \(\gamma\in\Gamma_1(576M^2)\), conjugation by \(\operatorname{diag}(24M,1)\) gives a matrix in \(\Gamma(M)\). Thus \(g_j(24M\tau)\) is invariant there, and the eta-theta character is trivial there. It follows that

\[
h_j(24M\tau)\in
M_{1/2}\!\left(\Gamma_1(576M^2)\right)
\]

with the conventional theta multiplier. This route avoids any assertion that the eta multiplier itself has a congruence kernel. For the standard eta/theta convention, see [Calegari's Arizona Winter School notes, §4.6](https://www.math.uchicago.edu/~fcale/papers/AWS.pdf).

Serre–Stark, Theorem A and Corollary 1, states that \(M_{1/2}(\Gamma_1(N))\) is spanned by

\[
\theta_{\psi,t}(\tau)
=\sum_{n\in\mathbb Z}\psi(n)Q^{tn^2},
\qquad 4r(\psi)^2t\mid N,
\]

where \(\psi\) is an even primitive Dirichlet character. Corollary 3 gives the equivalent description by finitely many square classes with even periodic coefficient functions. Holomorphy at every cusp and a congruence level are essential hypotheses. Undoing the dilation proves that each original \(h_j\) is a finite unary-theta combination with rational scales. [Serre–Stark, *Modular forms of weight \(1/2\)*, Lecture Notes in Mathematics 627 (1977), §1.4 and §2.1, printed pp. 31–35](https://people.mpim-bonn.mpg.de/zagier/files-restricted/doi/10.1007/BFb0065293/fulltext.pdf)

Therefore, once the finite column-space hypotheses hold on both chiral sides, the kernel reduces to a finite unary-theta pairing. Any subsequent circle-span classification or scalar-injectivity conclusion is a separate theorem; it is not contained in the sources audited here.

## Infinite rank

The results above do not establish that integer atomic coefficients force a finite modular orbit. Integrality belongs to the **joint** spectrum and does not imply an arithmetic holomorphic factorization without a column-space argument.

The one-boson Narain family already prevents the broader claim that atomic integrality and modularity alone force rational energies. In the normalization

\[
F_R(\tau)=\sqrt y\sum_{m,n\in\mathbb Z}
\exp\!\left[-\pi y\left(m^2R^{-2}+n^2R^2\right)+2\pi i xmn\right],
\]

one has \(E=(m^2R^{-2}+n^2R^2)/2\), \(J=mn\), and \(E\geq|J|\), for arbitrary \(R>0\). Generic radii give irrational energies and infinitely many chiral phases. Differences of two radii remove the common zero-energy atom and retain signed integer coefficients and a positive gap, but do **not** have zero scalar sector in general. This is a limitation example, not a scalar-free counterexample. [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, *Harmonic analysis of 2d CFT partition functions*, equation (3.8)](https://arxiv.org/abs/2107.10744)

No integer scalar-free counterexample, and no theorem removing finite rank, was obtained in this audit.

## Geometric input

The following sources support the geometric ingredients of the proposed real-coefficient construction; they do not by themselves verify its complete spectral or arithmetic properties.

For the hyperbolic triangle with angle fractions \((1/3,1/2,1/N)\), \(N\geq7\), Schwarz reflection produces the disk uniformization and the triangle-group monodromy. The local branch at an order-\(N\) vertex is a \(1/N\)-power times a nonvanishing analytic factor, in a suitable coordinate. Composing the Schwarz map with \(j/1728\) cancels the order-three and order-two branching at the modular elliptic points; its cusp branch is locally a nonzero multiple of \(q_N=e^{2\pi i\tau/N}\). These facts provide the holomorphic equivariant lift from the modular upper half-plane to the triangle disk. [Bihun–Chakravarty, *The Chazy XII equation and Schwarz triangle functions*, SIGMA 13 (2017), 095, §2.2 p. 6 and §3.2 p. 10](https://arxiv.org/abs/1712.09033)

Krötz–Schlichtkrull, Theorem 3.2, gives holomorphic extension to the full crown for **every smooth Laplace eigenfunction** on a noncompact Riemannian symmetric space. It needs neither a lattice nor an \(L^2\) hypothesis. A smooth eigenfunction on a compact triangle orbifold lifts to such an eigenfunction on the disk, including at the elliptic fixed points. For the hyperbolic plane the crown is the product of the disk and its conjugate complex disk. [Krötz–Schlichtkrull, *Holomorphic extension of eigenfunctions*, Math. Ann. 345 (2009), 835–841, Theorem 3.2](https://arxiv.org/html/0812.0724#S3); [Krötz, *Crown theory for the upper half plane*, §3](https://arxiv.org/abs/0705.1243)
