# Arithmetic continuation on the modular cover

**Result.** Fix \(N\geq7\), let \(C_N/\mathbb Q\) be the compact arithmetic full-level modular curve described below, let \(O\) be its standard cusp, and write \(Q=q^{1/N}\). Let

\[
\pi:(\mathbb D,0)\longrightarrow(C_N(\mathbb C),O)
\]

be its universal covering. A meromorphic function on \(\mathbb D\) whose germ at \(0\), expressed in \(Q\), belongs to \(D^{-1}\mathbb Z((Q))\) for a fixed positive integer \(D\), is algebraic over \(\mathbb Q(C_N)\), in the sense that its germ satisfies an algebraic relation over that function field. If the function is holomorphic everywhere on \(\mathbb D\), it is constant.

There is no finite-dimensional modular-orbit or differential-equation hypothesis. The special input is the **all-prime integral modular cusp coordinate together with a strictly positive archimedean capacity gain**. Mere disk uniformization of an arbitrary arithmetic curve does not give the result.

## Arithmetic cusp

Use Katz's arithmetic level structure, a **symplectic** isomorphism

\[
\mu_N\times\mathbb Z/N\mathbb Z\xrightarrow{\sim}E[N]
\]

with its canonical pairing. The symplectic condition selects the connected \(\mathbb Q\)-model whose complex curve is the connected \(\Gamma(N)\) quotient. Katz defines this condition in §2.0.4, printed p. 477, and describes the smooth affine model over \(\mathbb Z\) in §2.5, printed p. 482. [Katz, *p-adic interpolation of real analytic Eisenstein series*, Annals of Mathematics 104 (1976), 459–571](https://web.math.princeton.edu/~nmk/old/padicinterp.pdf)

Bost–Charles, §9.3.4, printed pp. 160–161, explicitly provides a partial compactification by the standard cusp, smooth over \(\mathbb Z\), whose completed cusp neighborhood is

\[
\operatorname{Spf}\mathbb Z[[Q]].
\]

There is no inversion of \(N\). Their prose abbreviates the moduli condition to an isomorphism of group schemes; it must be read with Katz's symplectic condition, since without it the assertion of geometric irreducibility would omit pairing components. [Bost–Charles, *Quasi-projective and formal-analytic arithmetic surfaces*, §9.3.4](https://arxiv.org/abs/2206.14242)

Compactify this arithmetic model without changing the standard cusp neighborhood. Its generic fiber is the compact curve \(C_N\). The resulting model need not be smooth away from the chosen section; the argument only uses the displayed smooth formal neighborhood.

There is an independent cyclotomic formulation: Conrad, Lemma 4.2.4 and equation (4.2.1), author-PDF p. 37, gives the all-prime full-level cusp charts over \(\mathbb Z[\zeta_N]\), with parameter \(q^{1/N}\), and verifies compatibility with the Weil pairing. The \(\mathbb Q\)-model above avoids an unnecessary separate argument at conjugate complex embeddings. [Conrad, *Arithmetic moduli of generalized elliptic curves*](https://math.stanford.edu/~conrad/papers/kmpaper.pdf)

## Strict Schwarz gain

The analytic Tate map extends to

\[
a:(\mathbb D,0)\longrightarrow(C_N(\mathbb C),O),
\]

with \(Q=w\) in the source coordinate \(w\). It is locally an isomorphism at \(0\). The formal tangent generator

\[
e=\left.\frac{\partial}{\partial Q}\right|_O
\]

is integral at every prime, and the tangent norm transported from the unit \(w\)-disk assigns it norm \(1\). Thus this initial disk has arithmetic tangent degree \(0\), exactly as observed in Bost–Charles §9.3.4.

Lift \(a\) through \(\pi\):

\[
a=\pi\circ u,\qquad
u:\mathbb D\longrightarrow\mathbb D,\qquad u(0)=0.
\]

The Tate disk map is not the universal cover: only \(w=0\) maps to its standard cusp, whereas generic noncuspidal points have infinitely many preimages; it also omits the other cusps of the compact curve. Consequently \(u\) is not a disk automorphism. The strict Schwarz lemma gives

\[
0<\kappa:=|u'(0)|<1.
\]

Equivalently, the conformal radius of the universal disk measured in the \(Q\)-tangent coordinate is

\[
r_Q=\kappa^{-1}>1.
\]

This is the exact argument in Bost–Charles, Proposition 9.3.5, printed pp. 158–159. Their application concerns an étale fundamental group; here the same tangent-norm inequality is applied to a formal graph.

## Algebraicity criterion

Bost–Chambert-Loir supplies three distinct ingredients:

* **Definition 3.7 and Proposition 3.8:** a smooth formal curve is \(A\)-analytic if it is analytic at every place and its nonarchimedean sizes have positive product. A smooth integral formal model outside finitely many primes, together with analyticity everywhere, suffices.
* **Lemma 4.5:** the canonical nonarchimedean tangent seminorm is bounded by the inverse formal-germ size times the integral tangent norm.
* **Proposition 5.15 and Theorem 6.1:** analytic parametrization bounds the canonical tangent seminorm by the capacitary norm; strictly positive canonical Arakelov tangent degree then implies algebraicity.

The source locations are manuscript pp. 13, 20–21, 32–33, and 37–38, respectively. The target in Proposition 5.15 is projective, so a meromorphic scalar function is permitted by using its graph in \(C_N\times\mathbb P^1\). [Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*](https://arxiv.org/abs/math/0702593)

These are quantitative assertions. They do not replace the disk by a Liouville manifold and do not set its canonical norm to zero.

## Graph proof

Let \(F\) be the meromorphic function on the universal disk and let

\[
g(Q)\in D^{-1}\mathbb Z((Q))
\]

be its local germ. Clear the fixed denominator. To remove a possible pole at the cusp, choose \(k\geq0\) so that

\[
h(Q):=\frac{Dg(Q)}{j(Q)^k}\in\mathbb Z[[Q]].
\]

This is possible because

\[
\frac1{j(Q)}\in Q^N+Q^{2N}\mathbb Z[[Q^N]].
\]

If the pole order of \(g\) in \(Q\) is less than \(N\), \(k=1\) suffices. In particular this suffices for a column \(g=h_{\mathrm{column}}/\eta\) whose original frequencies are nonnegative and whose \(q\)-pole order is at most \(1/24\). When \(N\geq24\), the normalized germ \(g/j\) has \(Q\)-order at least \(N-\lfloor N/24\rfloor\geq23\), so its graph tangent is literally \((\partial_Q,0)\).

The function

\[
H(z)=\frac{D F(z)}{j(\pi(z))^k}
\]

is meromorphic on the full universal disk and holomorphic near \(z=0\). Its possible poles at zeros of \(j\) are harmless in the projective target. Consider its graph map

\[
\Phi:\mathbb D\longrightarrow
(C_N\times\mathbb P^1)(\mathbb C),
\qquad z\longmapsto(\pi(z),H(z)).
\]

Near the standard cusp the formal graph is defined by the integral power series \(h(Q)\) in the chart \(\mathbb Z[[Q]]\). It is a smooth formal graph over \(\mathbb Z\), and its tangent line has the integral generator still denoted \(e=\partial_Q\). At every finite prime the graph can be straightened by subtracting \(h(Q)\) in the second local coordinate, an integral formal coordinate change. Its size is \(1\); it is analytic because integral coefficients converge on the open \(p\)-adic unit disk. It is also complex analytic by construction. Hence it is \(A\)-analytic and

\[
\|e\|_{\mathrm{can},p}\leq1
\qquad\text{for every finite prime }p.
\]

At the archimedean place, differentiating \(a=\pi\circ u\) gives

\[
\Phi'(0)=u'(0)^{-1}e
\]

under the identification of the tangent line with that of the graph. Choose \(\kappa<r<1\) and apply Proposition 5.15 on \(|z|<r\), whose capacitary norm assigns \(\partial_z\) norm \(1/r\). Already this gives \(\|e\|_{\mathrm{can},\infty}\leq\kappa/r<1\). Letting \(r\uparrow1\) yields the sharper bound

\[
\|e\|_{\mathrm{can},\infty}\leq\kappa<1.
\]

Therefore the canonical Arakelov degree satisfies the explicit lower bound

\[
\widehat{\deg}\bigl(T\widehat{\operatorname{Graph}(h)}\bigr)
=-\sum_v\log\|e\|_{\mathrm{can},v}
\geq-\log\kappa>0.
\]

Theorem 6.1 makes the graph algebraic. Its projection to \(C_N\) is nonconstant, so its function field is finite over \(\mathbb Q(C_N)\). Thus \(h\), and hence \(g\), is algebraic over \(\mathbb Q(C_N)\).

An alternative handles the original Laurent germ directly in \(C_N\times\mathbb P^1\). The Laurent series defines an analytic map from the full open \(p\)-adic unit disk to the projective target, so Proposition 5.15 again bounds its canonical tangent norm by \(1\), even if the reciprocal series at infinity has bad-prime denominators. The \(g/j^k\) normalization above avoids having to distinguish that norm bound from the weaker formal-size estimate.

## Holomorphic conclusion

If the original \(F\) is holomorphic on the full universal disk, algebraicity forces constancy. Indeed let \(\Gamma\) be the deck group of \(\pi\), and choose a polynomial relation for \(F\) with coefficients in \(\mathbb C(C_N)\). Every translate \(F\circ\gamma\), \(\gamma\in\Gamma\), is a root of the same polynomial over the field of meromorphic functions on \(\mathbb D\). There are finitely many distinct translates.

The stabilizer \(\Gamma_F\) consequently has finite index in \(\Gamma\). The function descends holomorphically to the compact finite cover \(\Gamma_F\backslash\mathbb D\) of \(C_N\), and is constant there. This last assertion uses holomorphy; a meromorphic function can instead be a nonconstant algebraic function.

For a spectral application, this note proves the arithmetic continuation step only. One must separately establish that the relevant normalized columns extend meromorphically over the **filled** universal cover, rather than merely being holomorphic on the original upper half-plane. Any subsequent use of unbounded denominators, cusp widths, or Wohlfahrt's theorem belongs to the modular classification argument.

## General limitation

There is no analogue based only on full-disk continuation and integer coefficients in an arbitrary algebraic local parameter. Bost–Charles, Proposition 6.4.1 and Corollary 6.4.2, printed pp. 95–96, gives a constructive counterexample mechanism: if a real gluing series \(\psi(t)=z\) has \(\lambda=\psi'(0)>1\), recursive rounding produces

\[
\varphi(t)=t+\sum_{n\geq2}a_nt^n\in\mathbb Z[[t]]
\]

such that

\[
f(z)=\varphi(\psi^{-1}(z))
=\lambda^{-1}z+\sum_{n\geq2}c_nz^n,
\qquad |c_n|\leq\frac12\lambda^{-n}.
\]

Thus \(f\) is nonconstant and holomorphic on a neighborhood of the closed unit disk.

For example, take the smooth compact genus-two curve \(y^2=x^5-x+1\) with real rational point \((0,1)\). Normalize its universal covering at that point compatibly with conjugation. Starting with local parameter \(t_0=x\), choose a positive integer \(M\) sufficiently large and use \(t=t_0/M\). Its inverse uniformizing germ then has \(\psi'(0)>1\), so the preceding construction gives an integer \(t\)-series with nonconstant full-disk continuation. Such a function is nonalgebraic by the finite-cover argument above.

This rescaling also changes the arithmetic tangent data at primes dividing \(M\). It supplies no counterexample to the modular result, whose \(Q\)-coordinate has an integral tangent generator at every prime and a strict positive conformal-radius gain. The recent preprint arXiv:2512.07098 is unnecessary here: its revised general theorem is conditional on an additional analytic conjecture, whereas the simply connected rounding result used above is already proved in Bost–Charles.
