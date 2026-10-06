# Integer rigidity on an arbitrary third-unit grid

## Statement

Let
\[
\Theta(\tau,w)=\sum_{p,q\ge0}d(p,q)e^{2\pi i(p\tau+qw)}
\]
have locally finite atomic support, integer coefficients, integer spin \(p-q\in\mathbb Z\), and absolute thermal convergence at every positive temperature. Assume full homogeneous modular invariance of
\[
F(\tau)=\sqrt{\operatorname{Im}\tau}\,\Theta(\tau,-\bar\tau).
\]
Suppose, for an arbitrary real number \(b\), that
\[
p+q\in b+\frac13\mathbb Z
\tag{1}
\]
at every occupied spectral point.

Then \(\Theta\) has finite holomorphic separation rank. The previously reviewed [integer finite-rank theorem](../atomic-rigidity/finite-rank.md) consequently makes \(F\) a finite circle-theta combination, determined by its scalar sector. A scalar-free kernel satisfying these hypotheses is zero. If the kernel is nonzero, \(b\) is rational.

No rationality assumption on \(b\), finite-rank assumption, positive gap, coefficient positivity, or Cardy bound is used. One fixed finite coefficient denominator is also allowed, by scaling. The theorem concerns this single third-unit grid; it does not assert the result for arbitrary finite sets of irrational phases or for general support.

The proof cancels the irrational multiplier in ratios of integer columns, algebraizes those ratios on an elliptic universal cover, and then recovers a common congruence level and a finite-dimensional section space. It does not apply an arithmetic theorem directly to a series with an irrational leading exponent.

## Fractional normalization and scalar character

Write \(E=b+m/3\) and \(J=p-q\), with \(m,J\in\mathbb Z\). Then
\[
p=\frac b2+\frac{m+3J}{6},\qquad
q=\frac b2+\frac{m-3J}{6}.
\]
Put
\[
Q=e^{2\pi i\tau/6},\qquad W=e^{2\pi iw/6},
\qquad \delta=\{3b\}-\frac14\in[-1/4,3/4),
\]
where \(\{x\}=x-\lfloor x\rfloor\). Purity lets us write
\[
p=\frac{\{3b\}+r}{6},\qquad
q=\frac{\{3b\}+s}{6},\qquad r,s\in\mathbb Z_{\ge0}.
\]
The integer spin condition gives \(r-s\in6\mathbb Z\). Division by the eta factors yields
\[
K(\tau,w):=\frac{\Theta(\tau,w)}{\eta(\tau)\eta(w)}
=Q^\delta W^\delta A(Q,W),
\qquad A\in\mathbb Z[[Q,W]].
\tag{2}
\]
The series \(A\) is holomorphic on the full unit bidisk. Unequal imaginary parts are controlled by the thermal sum at their minimum; reciprocal Euler products preserve integrality and converge normally. Fractional powers in (2) mean their exponential expressions on \(\mathbb H\).

In particular,
\[
K(T^6\tau,w)=\lambda K(\tau,w),\qquad
K(\tau,T^6w)=\lambda K(\tau,w),
\qquad
\lambda=e^{2\pi i\delta}=e^{6\pi i(b-1/12)}.
\tag{3}
\]
Let \(\Gamma=\mathrm{PSL}_2(\mathbb Z)\), and let \(\iota\) be its reflection automorphism, with \(\iota(S)=S\) and \(\iota(T)=T^{-1}\). Full modularity gives
\[
K(\gamma\tau,\iota(\gamma)w)=K(\tau,w).
\tag{4}
\]
The physical-slice identity extends to \(\mathbb H^2\) by holomorphic uniqueness. Conjugating (3) by (4) shows that every left peripheral conjugate \(\gamma T^6\gamma^{-1}\) acts by the same scalar \(\lambda\). For a nonzero kernel, these actions define a character
\[
\chi:N\longrightarrow\mathbb C^\times,\qquad
N=\langle\!\langle T^6\rangle\!\rangle_\Gamma,
\tag{5}
\]
invariant under conjugation by \(\Gamma\). Any word relation acts trivially on the nonzero kernel, so the product of its scalar multipliers is one; this proves well-definedness. The character is unitary.

This geometric step imposes no torsion assumption on \(\lambda\). The [sigma deformation](../real-gap-deformation/REPORT.md) supplies real-coefficient examples with arbitrary peripheral phase. Integrality enters later.

## Elliptic cover and column ratio

The geometric facts proved in [the entire-descent note](../atomic-rigidity/descent.md) are
\[
\Gamma'\backslash\mathbb H
\cong(\mathbb C/\Lambda)\setminus\{0\},
\qquad N=\Gamma''=[\Gamma',\Gamma'],
\]
\[
U:\mathbb H\longrightarrow\mathbb C\setminus\Lambda
\quad\text{is a universal covering with deck group }N.
\tag{6}
\]
Here \(\Gamma'\) is the index-six commutator subgroup, and a suitable normalization gives \(\Lambda=\mathbb Z+e^{\pi i/3}\mathbb Z\). That proof derives the genus, width-six cusp, Abel map, and equality of normal closures without arithmetic or rank assumptions.

Expand
\[
K(\tau,w)=\sum_{s\ge0}g_s(\tau)W^{\delta+s},
\qquad
g_s(\tau)=Q^\delta A_s(Q),\quad A_s\in\mathbb Z[[Q]].
\tag{7}
\]
Choose a nonzero column \(g_*\). Every column has the same \(N\)-character \(\chi\), so
\[
r_s=\frac{g_s}{g_*}=\frac{A_s(Q)}{A_*(Q)}
\tag{8}
\]
is an \(N\)-invariant meromorphic function. It descends to \(\mathbb C\setminus\Lambda\).

For continuation across the punctures, equation (4) gives, for each fixed \(\gamma\in\Gamma\),
\[
g_s(\gamma\tau)
=[W^s]\left(W^{-\delta}K(\tau,\iota(\gamma)^{-1}w)\right).
\tag{9}
\]
Extract the coefficient on a fixed \(W\)-circle, lifted to a horizontal \(w\)-segment of length six. The factor \(W^{-\delta}\) uses the same lift; quasiperiods cancel, making the expression single-valued. The transformed segment is compact in \(\mathbb H\), so (2) bounds the integrand uniformly by \(O(|Q|^\delta)\). Normality of \(N\) gives \(g_s(\gamma(\tau+6))=\lambda g_s(\gamma\tau)\). Hence
\[
g_s(\gamma\tau)=Q^\delta A_{s,\gamma}(Q),
\qquad A_{s,\gamma}\text{ holomorphic at }Q=0.
\tag{10}
\]
The integer part of the lower order is uniform in \(s\); the bound's constant need not be. This is a fixed-contour argument, not a nonuniform sum of transformed columns.

Ratios cancel \(Q^\delta\). The Abel coordinate has a nonzero linear term in the local cusp coordinate \(Q\), so the resulting Laurent expansion extends meromorphically across every lattice puncture. Thus
\[
r_s(U)\text{ is meromorphic on all of }\mathbb C.
\tag{11}
\]
Zeros of the denominator are permitted.

## Arithmetic algebraization of a ratio

Use the arithmetic normalization from [the elliptic theorem](../atomic-rigidity/elliptic.md):
\[
U_0(\tau)=\frac{\pi i}{3}\int_{i\infty}^{\tau}\eta(z)^4\,dz,
\qquad
X=\frac{E_4}{\eta^8},\quad Y=\frac{E_6}{\eta^{12}},
\qquad Y^2=X^3-1728.
\]
This uniformizes an elliptic curve \(\mathcal E/\mathbb Q\), with \(j=X^3\). At its rational point at infinity,
\[
t=\frac XY=Q+Q^7\mathbb Z[[Q^6]],
\qquad Q=t+t^7\mathbb Z[[t^6]].
\tag{12}
\]
Both formal coordinate changes are integral.

Fix a nonzero ratio \(r=r_s\), and choose \(k\ge0\) so that \(h=r/j^k\) is holomorphic and vanishes at the cusp. Its formal \(t\)-series is rational. Write the denominator in (8) as \(Q^\ell(a+QB(Q))\), with nonzero integer \(a\) and \(B\in\mathbb Z[[Q]]\). Outside primes dividing \(a\), inversion is integral after removing \(Q^\ell\). At every prime, including those dividing \(a\), it converges on a sufficiently small disk. Equation (12) and \(j^{-1}\in Q^6\mathbb Z[[Q^6]]\) preserve these properties.

The formal graph of \(h\) in \(\mathcal E\times\mathbb P^1\) at \((O,0)\) is therefore smooth, analytic at every place, and has a smooth integral formal model outside finitely many primes. It is \(A\)-analytic by Bost–Chambert-Loir Proposition 3.8.

By (11), its complex graph is uniformized by
\[
\mathbb C\longrightarrow\mathcal E(\mathbb C)\times\mathbb P^1(\mathbb C),
\qquad u\longmapsto(\exp_{\mathcal E}(u),h(u)).
\tag{13}
\]
This map is holomorphic into the projective target even at poles, and its first derivative is nonzero. Proposition 5.15, applied on \(|u|<R\), bounds the canonical norm of a fixed nonzero formal tangent vector by \(C/R\), with \(C\) independent of \(R\). Its archimedean canonical seminorm is thus zero. \(A\)-analyticity makes its Arakelov degree well-defined; that degree equals \(+\infty\). Theorem 6.1 algebraizes the graph. The source explicitly permits infinite degree, with \(-\log0=+\infty\). [Bost–Chambert-Loir, Proposition 3.8, Proposition 5.15, and §6 through Theorem 6.1](https://arxiv.org/pdf/math/0702593)

The resulting algebraic curve is defined over \(\mathbb Q\), with nonconstant projection to \(\mathcal E\). Thus \(h\), and then \(r\), is algebraic over \(\mathbb Q(\mathcal E)\). The finite map \(j=X^3\) makes \(r\) algebraic over \(\mathbb Q(j)\).

This argument permits arbitrary growth on the complex plane. It requires only positive-radius local analyticity at bad primes, and makes no hyperbolic capacity claim.

## Integral denominator lemma

A quotient of integral series need not itself have bounded denominators. The following lemma supplies the missing implication.

Let \(\mathcal R=\mathbb Z[[Q]][Q^{-1}]\). If \(r\in\operatorname{Frac}(\mathcal R)\) is algebraic over \(\mathbb Q(j)\), with \(j\in\mathcal R\), then there is a nonzero \(P\in\mathbb Z[X]\) such that
\[
P(j)r\in\mathcal R.
\tag{14}
\]
Indeed, clear denominators in an algebraic relation to obtain
\[
a_d(j)r^d+a_{d-1}(j)r^{d-1}+\cdots+a_0(j)=0,
\qquad a_i\in\mathbb Z[X],\quad a_d\ne0.
\]
Then \(H=a_d(j)r\) satisfies
\[
H^d+a_{d-1}(j)H^{d-1}
+a_{d-2}(j)a_d(j)H^{d-2}
+\cdots+a_0(j)a_d(j)^{d-1}=0.
\tag{15}
\]
It is integral over \(\mathcal R\) and belongs to its fraction field. The ring \(\mathcal R\) is normal: \(\mathbb Z\) is Noetherian and normal, its power-series ring is normal, and localization preserves normality. Thus \(H\in\mathcal R\). [Stacks Project, Lemmas 10.37.5, 10.37.6, and 10.37.9](https://stacks.math.columbia.edu/tag/037B)

Membership in the fraction field is supplied by the original integer columns; algebraicity alone would not supply it. The conclusion is an integral Laurent series, stronger than bounded denominators.

## Congruence and one common level

Algebraicity over \(j\) gives a finite modular orbit of \(r\): every \(r\circ\gamma\) solves the same polynomial over the meromorphic function field of \(\mathbb H\), which has only finitely many distinct roots. Thus its stabilizer has finite index.

Put \(H=P(j)r\) as in (14). The monic relation (15), with coefficients holomorphic on \(\mathbb H\), excludes an interior pole: its leading term would have strictly larger pole order than every other term. At each cusp, (10) makes \(H\) meromorphic in \(Q\). A sufficiently large power of \(\Delta\) clears the finitely many cusp poles. The resulting \(\Delta^L H\) is a holomorphic modular form of integer weight \(12L\) for a finite-index subgroup, with integral expansion in \(q^{1/6}\).

The scalar unbounded-denominators theorem makes this form congruence modular. Dividing by the full-level factors makes \(r\) congruence modular as a meromorphic function. [Calegari–Dimitrov–Tang, Theorem 1.0.1](https://www.math.uchicago.edu/~fcale/papers/UDC.pdf)

Let \(H_r\) be the normal core of its stabilizer in \(\Gamma\). It is a normal congruence subgroup containing \(N\), since \(N\) is normal and fixes \(r\). Thus \(T^6\in H_r\). Its geometric level \(n_r\), the order of \(T\) in the quotient, divides six. The \(\mathrm{PSL}_2(\mathbb Z)\) version of Wohlfahrt's theorem gives
\[
\Gamma(6)\subset\Gamma(n_r)\subset H_r.
\tag{16}
\]
Every ratio is therefore fixed by the same subgroup \(\Gamma(6)\), independently of its column. [Hsu, Definitions 2.1–2.2 and Theorems 2.3–2.4](https://wstein.org/edu/Fall2003/252/lectures/09-19-03/Hsu-Identifying_congruence_subgroups_of_the_modular_group.pdf)

## One pole divisor and finite rank

Each \(r_s\) is now meromorphic on compact \(X(6)\). A single effective divisor \(D\) bounds all their poles.

Remove small neighborhoods of its finitely many cusps. Cover the remaining compact set by finitely many coordinate neighborhoods lifted to relatively compact subsets of \(\mathbb H\). On each lift the numerator \(g_s\) is holomorphic, so every pole is bounded by a zero of the one fixed nonzero function \(g_*\). It has finitely many zeros, with finite orders, on those compact lifts. Taking their union and maximum orders gives one finite interior bound.

At a cusp represented by \(\gamma\), equation (10) gives
\[
r_s(\gamma\tau)=
\frac{A_{s,\gamma}(Q)}{A_{*,\gamma}(Q)}.
\]
The denominator is not identically zero and has fixed finite leading order \(\ell_\gamma\); every numerator has order at least zero. Thus the pole order is at most \(\ell_\gamma\), uniformly in \(s\). The denominator has no other zeros sufficiently near this cusp. Finitely many cusps give the claimed common divisor.

Consequently
\[
r_s\in H^0(X(6),\mathcal O(D))
\quad\text{for every }s.
\tag{17}
\]
Riemann–Roch makes this space finite-dimensional. Multiplication by \(g_*\) puts all columns in a finite-dimensional subspace of \(\operatorname{Hol}(\mathbb H)\). Normal convergence of (7), and closure of this subspace for compact convergence, put every left section of \(K\) there as well. A basis and finitely many evaluation functionals recover holomorphic coefficient functions in the right variable. Thus \(K\), and then \(\Theta\), has finite holomorphic separation rank.

The integer finite-rank theorem applies with exactly the original purity, integer spin, integrality, convergence, and modularity hypotheses. Its arithmetic step makes all occupied chiral frequencies rational; its final conclusion is the finite circle-theta span with injective scalar projection. If \(\Theta\ne0\), an occupied energy \(E\) is rational and \(E-b\in\frac13\mathbb Z\), so \(b\in\mathbb Q\). Equivalently, (3) is torsion. Scalar-free vanishing follows.

## Boundary and review

The scalar character alone permits non-torsion monodromy. The arithmetic restriction comes from projective column ratios, the normal-ring denominator lemma, and the common-level and common-divisor arguments. Neither the original fractional series nor a lone arbitrary quotient is declared integral without proof.

This theorem excludes nonzero scalar-free integer kernels on every grid \(b+\frac13\mathbb Z\), including irrational \(b\), and forces rational \(b\) for any nonzero integer kernel on such a grid. It does not classify arbitrary finite irrational phase sets, construct a positive-vacuum spectrum, or change an established bound on \(\kappa_*\).

The ratio algebraization, denominator upgrade, and common-divisor mechanism received independent checks during development. A complete read-only review of this actual file is being requested separately.
