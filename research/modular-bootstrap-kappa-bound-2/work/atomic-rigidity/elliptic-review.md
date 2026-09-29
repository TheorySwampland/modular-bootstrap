# Independent review of elliptic integrality rigidity

## Verdict

**PASS.** Bost's algebraization theorem applies to the proposed elliptic graph. It proves a stronger statement than the scalar-free application: an entire two-variable kernel in the normalized elliptic logarithms, whose pullback has integer coefficients, must be a constant integer. The entire \(N=6\) construction therefore has no nonzero scalar-free integral member, at either finite or infinite holomorphic separation rank.

This review independently checked the primary theorem statements, the arithmetic normalization, the smooth formal model, analyticity at every place, the extraction of entire Taylor columns, and the finite-index period argument. It concerns the entire elliptic-kernel family, not every finite-phase modular spectrum. The independent finite-rank classification remains a separate result with different hypotheses.

## Arithmetic normalization

Write

\[
q=e^{2\pi i\tau},\qquad Q=q^{1/6},\qquad
u(\tau)=\int_{i\infty}^{\tau}\eta(s)^4\,ds,
\qquad U=\frac{\pi i}{3}u.
\]

If \(\eta^4=Q\sum_{n\ge0}b_nQ^{6n}\), where \(b_n\in\mathbb Z\) and \(b_0=1\), then

\[
U(Q)=\sum_{n\ge0}\frac{b_n}{6n+1}Q^{6n+1}
=Q+O(Q^7).
\tag{1}
\]

The normalized coordinate in [construction.md](construction.md) is \(z=AU\), with \(A=3/(2\pi I)\). For any entire kernel \(G(z,v)\), the function

\[
H(U,V)=G(AU,AV)
\tag{2}
\]

is entire on \(\mathbb C^2\). Thus the potentially transcendental period normalization is absorbed into an entire function; it does not enter the arithmetic local coordinate.

Define

\[
X=\frac{E_4}{\eta^8},\qquad
Y=\frac{E_6}{\eta^{12}}.
\]

The Eisenstein identity and the Ramanujan differential identities give

\[
Y^2=X^3-1728,\qquad
\frac{dX}{dU}=-2Y,\qquad
dU=-\frac{dX}{2Y}.
\tag{3}
\]

For example, with \(\mathcal D=q\,d/dq\), one has \(\mathcal D X=-Y\eta^4/3\) and \(\mathcal D U=\eta^4/6\), so the sign and factor in (3) agree. This identifies \(U\) with the local elliptic logarithm for the differential \(\omega=-dX/(2Y)\) on the algebraic elliptic curve

\[
E/\mathbb Q:\quad Y^2=X^3-1728.
\]

At its origin \(O\), use the algebraic parameter

\[
t=\frac XY=\frac{E_4\eta^4}{E_6}
\in Q+Q^7\mathbb Z[[Q^6]].
\tag{4}
\]

Each factor contributing to the unit \(t/Q\) has integer coefficients and constant term one. Consequently the compositional inverse \(Q(t)\) has integer coefficients and leading term \(t\); its recursive construction divides only by the leading coefficient one. In particular,

\[
U(Q(t))=\ell_E(t),\qquad \ell_E(t)=t+O(t^7).
\tag{5}
\]

The coordinate is integral geometrically as well. In the projective model \(Y_{\rm p}^2Z_{\rm p}=X_{\rm p}^3-1728Z_{\rm p}^3\), take the chart \(Y_{\rm p}=1\) at \(O=[0:1:0]\). With \(t=X_{\rm p}/Y_{\rm p}\) and \(s=Z_{\rm p}/Y_{\rm p}\), its equation is

\[
s=t^3-1728s^3.
\tag{6}
\]

The derivative with respect to \(s\) of \(s-t^3+1728s^3\) is one at the origin. Thus the formal neighborhood is \(\operatorname{Spf}\mathbb Z[[t]]\). Even the bad reduction elsewhere in the fibers at \(2\) and \(3\) does not make this formal coordinate singular. Removing those finitely many primes would also suffice for the algebraization theorem.

## The one-variable lemma

The precise lemma used here is:

> Let \(E/\mathbb Q\) be an elliptic curve, \(t\) an algebraic local parameter at its origin, and \(\ell_E(t)\) the logarithm for a nonzero invariant differential defined over \(\mathbb Q\). If \(f\) is entire on \(\mathbb C\) and \(f(\ell_E(t))\in\mathbb Z[[t]]\), then \(f\) is constant.

Set \(\varphi(t)=f(\ell_E(t))\). Its formal graph through \((O,\varphi(0))\) in \(E\times\mathbb A^1\) is defined over \(\mathbb Q\), smooth of dimension one, and projects isomorphically onto the formal neighborhood of \(O\). In particular, \(f\) need not have an a priori arithmetic description away from its germ.

The graph has the required arithmetic property. At every prime, \(\varphi\in\mathbb Z_p[[t]]\) converges on \(|t|_p<1\). At the complex place it converges near zero because \(f\) is entire and \(\ell_E\) is a convergent local logarithm. Outside the finitely many primes required for a model of \(E\) and \(t\), the graph is a smooth formal curve over the integral base. Bost–Chambert-Loir, Definition 3.7 and Proposition 3.8, therefore give \(A\)-analyticity. Their discussion after Proposition 3.8 distinguishes this smooth-model argument from a mere convergence-radius estimate. [Primary source, p. 13](https://arxiv.org/pdf/math/0702593)

At the complex place, normalize \(\exp_E:\mathbb C\to E(\mathbb C)\) by \(\exp_E^*\omega=dU\). The globally holomorphic map

\[
\Phi:\mathbb C\longrightarrow E(\mathbb C)\times\mathbb C,
\qquad
U\longmapsto\bigl(\exp_E(U),f(U)\bigr)
\tag{7}
\]

induces a formal isomorphism onto the graph at zero: its first component has nonzero derivative. The source \(\mathbb C\) is Liouville. Bost's ICM Proposition 5.3 therefore supplies condition \(L_\infty\), and Theorem 6.1 algebraizes the graph. Global injectivity of (7), an algebraic differential equation for \(f\), and a growth-order bound on \(f\) are not hypotheses. [Primary source, pp. 17 and 19](https://www.imo.universite-paris-saclay.fr/~jean-benoit.bost/Accueil_files/ICM06BostDef.pdf)

The original published statement is Bost, Theorem 3.4: it concerns arbitrary smooth formal germs and concludes that the germ is a branch of an algebraic subvariety of the same dimension. Its ambient variety need not be proper. This independently confirms the interpretation of the ICM reformulation. [Original primary source, pp. 185–186](https://www.numdam.org/article/PMIHES_2001__93__161_0.pdf)

No \(p\)-adic interpretation of the globally entire function \(f\) is being assumed. The integer series \(\varphi(t)\) defines the \(p\)-adic graph directly.

## Algebraicity forces constancy

Let \(C\) be the irreducible algebraic curve containing the graph germ. Its projection to \(E\) is nonconstant because its derivative at the germ is nonzero. Hence its function field is a finite extension of \(\mathbb C(E)\), and there is a nonzero polynomial

\[
P(U,Z)\in\mathbb C(E)[Z],
\qquad P(U,f(U))=0.
\tag{8}
\]

Here the coefficients are viewed as elliptic meromorphic functions of \(U\). The identity initially holds near zero and then globally by meromorphic continuation.

Let \(\Lambda=\ker\exp_E\), a rank-two lattice. For every \(\lambda\in\Lambda\), periodicity of the coefficients in (8) gives

\[
P(U,f(U+\lambda))=0.
\tag{9}
\]

The field of meromorphic functions on \(\mathbb C\) contains at most \(\deg_ZP\) distinct roots of this fixed nonzero polynomial. Therefore the set of entire functions \(f(U+\lambda)\), \(\lambda\in\Lambda\), is finite. Its stabilizer

\[
\Lambda_f=\{\lambda\in\Lambda:f(U+\lambda)=f(U)\}
\tag{10}
\]

has finite index in \(\Lambda\), so it is again a rank-two lattice. The entire function \(f\) is bounded on a compact fundamental parallelogram and therefore on all of \(\mathbb C\). Liouville's theorem makes \(f\) constant.

This argument does not assume that the algebraic curve is globally a single-valued graph over \(E\). The finite orbit of translates supplies exactly the finite-index lattice that is needed. Allowing meromorphic \(f\) would invalidate the final step; ordinary nonconstant elliptic functions provide examples.

## Entire column and two-variable conclusion

Suppose \(H\) is entire on \(\mathbb C^2\) and

\[
H(\ell_E(t),\ell_E(s))\in\mathbb Z[[t,s]].
\tag{11}
\]

For every \(m\ge0\), define

\[
f_m(U)=[s^m]H(U,\ell_E(s)).
\tag{12}
\]

This is an entire function of \(U\). Since \(\ell_E(s)\) has zero constant term, the coefficient in (12) uses only the derivatives \(\partial_V^jH(U,0)\) with \(0\le j\le m\), each an entire function of \(U\). Equation (11) gives

\[
f_m(\ell_E(t))\in\mathbb Z[[t]].
\]

The one-variable lemma makes every \(f_m\) constant. Thus \(H(U,\ell_E(s))\) is independent of \(U\) near \(s=0\); local invertibility of \(\ell_E\) and analytic continuation make \(H\) independent of \(U\) everywhere. Applying the one-variable lemma to \(H(0,V)\) then makes \(H\) a constant integer.

There is no finite-rank assumption or interchange of an uncontrolled infinite decomposition. Only one fixed Taylor coefficient is extracted at each application of the lemma.

## Spectral application

Let \(G(z,v)\) be any entire kernel of the type used in the \(N=6\) pullback, and set

\[
\Theta(\tau,w)=\eta(\tau)\eta(w)G(z(\tau),z(w)).
\tag{13}
\]

With \(W=e^{2\pi iw/6}\) and \(B(q)=\prod_{n\ge1}(1-q^n)\),

\[
\frac{\Theta(\tau,w)}{q_\tau^{1/24}q_w^{1/24}}
=B(Q^6)B(W^6)H(U(Q),U(W)).
\tag{14}
\]

An integer atomic spectrum in this family means that the left side has integer coefficients as a \(Q,W\) series. The pair of powers determines \((E,J)\) injectively, so collecting equal spectral points does not weaken that assertion. Both \(B\) and \(B^{-1}\) have integer power series. Dividing (14) by these units yields

\[
H(U(Q),U(W))\in\mathbb Z[[Q,W]].
\tag{15}
\]

Composing independently with the integral inverse \(Q(t)\) in both variables yields (11). Therefore

\[
G(z,v)\equiv C,\qquad C\in\mathbb Z,\qquad
\Theta(\tau,w)=C\,\eta(\tau)\eta(w).
\tag{16}
\]

The scalar sector of (16) has leading coefficient \(C\) at \(E=1/12,J=0\). Scalar vanishing consequently forces \(C=0\). Antisymmetry also forces \(C=0\), but is not necessary for this conclusion.

In particular, every nonzero scalar-free entire kernel in [construction.md](construction.md), including its infinite-rank Gaussian orbit sum and every nonzero exact-gap combination, fails integrality after every nonzero scalar rescaling. This follows by applying the same theorem to the rescaled entire kernel. A common fixed denominator is equally impossible: multiply it away first.

## Scope check

* The integer input is the full two-variable coefficient array. Integrality of only the thermal diagonal does not suffice, because distinct spins can cancel there.
* The parameter \(t=X/Y\) is algebraic and integral. Replacing it by an arbitrary formal coordinate, especially by the logarithm itself, would invalidate the arithmetic-model step.
* The base field here is \(\mathbb Q\). A version over a general number field must verify convergence at every complex embedding; one entire continuation alone does not supply that.
* Entire continuation in the elliptic variables is essential. Holomorphy only on the upper-half-plane product or on a bounded covering domain does not provide the Liouville parametrization used in (7).
* The theorem excludes the entire elliptic construction as an integer repair mechanism. It does not classify all signed integer atomic cusp spectra, prove that every three-phase spectrum admits this representation, or determine the positive-vacuum optimum \(\kappa_*\).

## Full application audit

The complete [elliptic.md](elliptic.md), including its finite-jet consequence, has now been read independently and **passes**. Its one-variable lemma permits any fixed complex scaling of the elliptic uniformization. This slight generalization is valid: the hypothesis that the resulting graph series is integral supplies its \(\mathbb Q\)-structure directly, and the period-orbit proof does not require that scaling to be algebraic. The concrete modular application nevertheless fixes the arithmetic normalization (1) to verify integrality of the coordinate change.

The Montel conclusion also follows with the stated hypotheses. Suppose successive entire kernels have integral spectral coefficients through degrees tending to infinity, retain a fixed nonzero nonconstant Taylor coefficient, and are locally uniformly bounded on \(\mathbb C^2\). A locally uniformly convergent subsequence has an entire limit. Each fixed spectral coefficient eventually belongs to \(\mathbb Z\), and convergence of Taylor coefficients makes its limit integral. The retained nonconstant coefficient excludes a constant limit, contradicting the theorem.

The separate descent argument was not used or assumed in this review. The source note [elliptic-source.md](elliptic-source.md) was also read and agrees with the primary sources checked above.
