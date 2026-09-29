# Elliptic arithmetic source audit

**Conclusion.** Let \(E/\mathbb Q\) be an elliptic curve with an algebraic local parameter \(t\) at its origin, and let \(\ell_E(t)\) be its formal logarithm for a fixed nonzero invariant differential defined over \(\mathbb Q\). If \(f:\mathbb C\to\mathbb C\) is entire and

\[
f(\ell_E(t))\in D^{-1}\mathbb Z[[t]]
\]

for some fixed positive integer \(D\), then \(f\) is constant. This follows from Bost's general formal-germ algebraicity theorem. It requires neither a differential equation, finite-dimensional modular orbit, nor a bound on the growth order of \(f\).

The algebraic local parameter and the fixed denominator are substantive hypotheses. The argument below also specifies the additional convergence requirements for coefficients in a general number field.

## Source theorem

The original primary source is Bost, *Algebraic leaves of algebraic foliations over number fields*, Publications Mathématiques de l'IHÉS 93 (2001), 161–221. Despite the title, **Theorem 3.4, printed pp. 185–186**, concerns arbitrary smooth formal germs, not just leaves of an algebraic foliation. It assumes:

* A smooth formal germ in an algebraic variety over a number field, through a rational point.
* Positive nonarchimedean sizes \(R_{\mathfrak p}\), with \(\sum_{\mathfrak p}\log R_{\mathfrak p}^{-1}<\infty\).
* Analyticity at every complex embedding.
* At one embedding, a globally holomorphic map from a Liouville complex manifold that induces a local biholomorphism onto the germ.

The conclusion is that the formal germ is a branch of an algebraic subvariety of the same dimension. [Original theorem](https://www.numdam.org/article/PMIHES_2001__93__161_0.pdf)

The requested reformulation appears in Bost, *Evaluation maps, slopes, and algebraicity criteria*, ICM 2006:

* **Theorem 6.1, manuscript p. 19:** a smooth \(A\)-analytic formal germ satisfying condition \(L_v\) at some place is algebraic.
* **Proposition 5.3, manuscript p. 17:** the Liouville parametrization just described implies condition \(L\).
* **§5.3, manuscript p. 16:** \(\mathbb C\) is among the Liouville manifolds.

Here Liouville means that every bounded-above plurisubharmonic function is constant. Only a local isomorphism onto the germ is required; the entire parametrizing map need not be globally injective. [ICM primary source](https://www.imo.universite-paris-saclay.fr/~jean-benoit.bost/Accueil_files/ICM06BostDef.pdf)

Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, **Definition 3.7 and Proposition 3.8, manuscript p. 13**, supply the arithmetic input. \(A\)-analyticity requires analyticity at every place and a positive product of the nonarchimedean sizes. A smooth formal curve that is analytic at every place and extends to a smooth formal curve over \(\mathcal O_K[1/N]\) is \(A\)-analytic. Almost all sizes are then \(1\). [Primary source](https://arxiv.org/abs/math/0702593)

The discussion immediately after Proposition 3.8 warns that the product condition on **sizes** is stronger than the corresponding condition on ordinary convergence radii: \(\log(1+t)\) has radius \(1\) at every finite place but does not define an \(A\)-analytic graph. The smooth integral model, not merely a radius estimate, supplies the needed implication here.

## Entire graph

Fix the complex exponential map

\[
\exp_E:\mathbb C\longrightarrow E(\mathbb C)
\]

so that the chosen invariant differential pulls back to \(dU\). Put

\[
\varphi(t)=f(\ell_E(t)).
\]

Its formal graph \(\widehat C\) is a smooth one-dimensional formal subscheme of \(E\times\mathbb A^1\), through \((O,\varphi(0))\). The graph is defined over \(\mathbb Q\) because \(\varphi\in\mathbb Q[[t]]\); no arithmetic description of the globally entire function is needed.

When \(\varphi\in D^{-1}\mathbb Z[[t]]\), all finite-place convergence radii are positive. After clearing \(D\), and excluding the finitely many primes needed for a model of \(E\), the parameter and the graph, it extends to a smooth formal curve over \(\mathbb Z[1/N]\). Complex convergence follows from the entire function and the convergent local elliptic logarithm. There is only one archimedean place of \(\mathbb Q\). Proposition 3.8 therefore gives \(A\)-analyticity.

The entire map

\[
\Phi:\mathbb C\longrightarrow E(\mathbb C)\times\mathbb C,
\qquad
U\longmapsto\bigl(\exp_E(U),f(U)\bigr)
\]

induces a local isomorphism onto the graph at \(U=0\), because its first component has nonzero differential there. Its source \(\mathbb C\) is Liouville. Bost's theorem consequently makes \(\widehat C\) algebraic.

Choose the irreducible algebraic curve containing this branch. Its projection to \(E\) is nonconstant, hence induces a finite function-field extension. It follows that \(f(U)\) is algebraic over the field of elliptic functions for the period lattice \(\Lambda=\ker\exp_E\). An algebraic relation valid near \(0\) continues globally as an identity of meromorphic functions on \(\mathbb C\).

## Finite period

Choose a nonzero polynomial

\[
P(U,Z)\in\mathbb C(E)[Z],
\qquad P(U,f(U))=0,
\]

where the coefficients, viewed as functions of \(U\), are \(\Lambda\)-periodic. For every \(\lambda\in\Lambda\),

\[
P(U,f(U+\lambda))=0.
\]

A polynomial of degree \(d\) over the field of meromorphic functions on \(\mathbb C\) has at most \(d\) distinct roots in that field. Thus the set of entire functions

\[
\{f(U+\lambda):\lambda\in\Lambda\}
\]

is finite. Its stabilizer

\[
\Lambda_f=\{\lambda\in\Lambda:f(U+\lambda)=f(U)\}
\]

has finite index in \(\Lambda\), and hence is a rank-two lattice. The entire function \(f\) is bounded on a compact fundamental parallelogram for \(\Lambda_f\), and periodicity makes it bounded on \(\mathbb C\). Therefore \(f\) is constant.

This step uses global entireness. Meromorphic elliptic functions supply immediate nonconstant examples if poles are allowed.

## Normalization at the modular cusp

Use

\[
q=e^{2\pi i\tau},\qquad Q=q^{1/6},
\qquad
\prod_{m\geq1}(1-q^m)^4=\sum_{n\geq0}b_nq^n,
\qquad b_n\in\mathbb Z.
\]

For the primitive normalized by

\[
u_{\mathrm{original}}(\tau)
=\int_{i\infty}^{\tau}\eta(w)^4\,dw,
\]

define

\[
U=\frac{\pi i}{3}u_{\mathrm{original}}
=\sum_{n\geq0}\frac{b_n}{6n+1}Q^{6n+1}.
\]

Then \(U(0)=0\) and \(dU/dQ=\eta^4/Q\). This fixes the logarithm scale arithmetically; an unspecified complex rescaling should not be inserted into the formal-parameter statement.

Set

\[
X=\frac{E_4}{\eta^8},
\qquad
Y=\frac{E_6}{\eta^{12}}.
\]

The identity \(E_4^3-E_6^2=1728\eta^{24}\) gives the curve

\[
E:\quad Y^2=X^3-1728.
\]

Writing \(\mathcal D=q\,d/dq\), the Ramanujan identities give

\[
\mathcal D X=-\frac13Y\eta^4,
\qquad
\mathcal D Y=-\frac12X^2\eta^4,
\qquad
\mathcal D U=\frac16\eta^4.
\]

Consequently

\[
\frac{dX}{dU}=-2Y,\qquad
\frac{dY}{dU}=-3X^2,
\qquad
dU=-\frac{dX}{2Y}.
\]

Thus \(U\) is exactly the elliptic logarithm for the algebraic invariant differential \(\omega=-dX/(2Y)\).

The algebraic local parameter at \(O\) is

\[
t=\frac XY=\frac{E_4\eta^4}{E_6}
\in Q+Q^7\mathbb Z[[Q^6]].
\]

It has an integral compositional inverse

\[
Q(t)\in t+t^7\mathbb Z[[t^6]].
\]

This follows recursively from the leading coefficient \(1\), with no divisions needed. It also follows that

\[
U(Q(t))=\ell_E(t),
\qquad
\ell_E(t)=t+O(t^7).
\]

For a concrete check, exact series arithmetic gives

\[
\begin{aligned}
t(Q)&=Q+740Q^7+390794Q^{13}
+209389400Q^{19}+O(Q^{25}),\\
U(Q)&=Q-\frac47Q^7+\frac2{13}Q^{13}
+\frac8{19}Q^{19}+O(Q^{25}).
\end{aligned}
\]

The parameter is integral in a model independently of these expansions: near \(O=[0:1:0]\) in the projective Weierstrass model, set \(t=X_{\mathrm{proj}}/Y_{\mathrm{proj}}\) and \(s=Z_{\mathrm{proj}}/Y_{\mathrm{proj}}\). The equation is

\[
s=t^3-1728s^3.
\]

Its derivative with respect to \(s\) at the origin is \(1\), so it defines \(s\in\mathbb Z[[t]]\). The formal neighborhood of \(O\) is therefore smooth with integral coordinate \(t\), including at the primes of bad reduction elsewhere in the fiber.

In particular, if an entire function \(f\) satisfies

\[
f(U(Q))\in D^{-1}\mathbb Z[[Q]],
\]

composition with \(Q(t)\) gives

\[
f(\ell_E(t))\in D^{-1}\mathbb Z[[t]].
\]

Its graph is a formal graph over \(\mathbb Q\), and the preceding theorem applies.

## Entire kernel

The one-variable conclusion also controls an entire kernel \(G(U,V)\) without any finite-rank hypothesis. Suppose

\[
G(U(Q),U(R))\in D^{-1}\mathbb Z[[Q,R]]
\]

with one fixed denominator \(D\). For each \(n\), define

\[
f_n(U)=[R^n]G(U,U(R)).
\]

This is an entire function of \(U\): extracting a fixed coefficient involves only finitely many \(V\)-derivatives of \(G\) at \(V=0\). Moreover,

\[
f_n(U(Q))\in D^{-1}\mathbb Z[[Q]].
\]

Every \(f_n\) is therefore constant. Since \(U(R)\) is locally invertible at \(0\), this makes \(G\) independent of \(U\). Applying the same argument in the other variable makes \(G\) constant.

For a modular-kernel application, the required input is the displayed integral two-variable power series after the specific kernel normalization. Formal integrality of unrelated coordinates or of only a diagonal restriction is not this hypothesis.

## Scope

* An arbitrary formal coordinate is insufficient. Choosing the formal coordinate itself to be an elliptic logarithm would make \(f(U)=U\) appear integral. The coordinate must come from the algebraic curve, or have the smooth integral-model property used above.
* With coefficients in a general number field, a fixed denominator supplies the finite-place conditions, but convergence at **every** complex embedding must be proved separately. Entire continuation at one embedding does not imply it at the others.
* Mere \(S\)-integrality supplies the smooth model away from \(S\); positive convergence radii at the exceptional finite places are additional requirements. Under those and all archimedean convergence conditions, the same \(A\)-analyticity criterion applies.
* No Cardy estimate, Fourier-coefficient growth bound, holonomicity assumption, or finite modular representation is used in the entire-graph argument.
