# Linear-order elliptic route

Date: 2026-09-11. Status: the radial intersection, the unrestricted-degree separable obstruction, and the projected generating formula were independently checked. The generating family is an exact algebraic construction, without a proved positive certificate. This note continues the mixed-evaluation investigation into derivative orders proportional to \(c\).

## Outcome

Two simple attempts to exploit \(D\sim c\) are excluded exactly:

* A spin-independent polynomial in the exact elliptic derivative span is necessarily a multiple of the first derivative. Its degree cannot grow at all, and the mixed-evaluation coefficient remains \(1/3\).
* A sum of functions of the separate left and right chiral variables cannot give a coefficient below \(1/6\), even when its polynomial degree grows arbitrarily rapidly with \(c\). This obstruction uses actual allowed spins approaching the chiral boundary and holds with arbitrary coefficient sizes.

Thus increasing polynomial order is insufficient within these ansätze. Approaching \(1/12\) through the proposed architecture requires genuine mixed dependence on the two chiral variables. A concrete projected Laguerre family with that dependence is given below; its full positivity remains unresolved.

## Exact space

Use the conventions and independently verified coordinate derivation in [the elliptic basis](elliptic-basis.md). Set

\[
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad
r=\frac{\sqrt3}{2},\qquad \beta=2\pi r=\sqrt3\pi,
\qquad X=\beta(E+J),\quad Y=\beta(E-J).
\]

The product polynomials

\[
B_{pq}(X,Y)=L_p^{(-1/2)}(X)L_q^{(-1/2)}(Y)
\]

form a basis. The exact elliptic annihilator is the span of terms with

\[
p-q\not\equiv0\pmod3.
\tag{1}
\]

Here the function acted on in local coordinates includes the invariant factor \((1-w\bar w)^{-1/2}\). This factor is part of the basis derivation, not an omitted approximation. At finite order, the resulting primary action is \((-1)^J\sqrt r\,e^{-\beta E}P(X,Y)\).

For reference, define

\[
v_n=L_n^{(-1/2)}(-\beta a)
+e^{-\beta}L_n^{(-1/2)}\bigl(\beta(2-a)\bigr).
\]

The vacuum action of \(B_{pq}\), after removing \(\sqrt r e^{\beta a}\), is exactly \(v_pv_q\). This retains all four vacuum terms and their spin phases.

## Radial intersection at every degree

The Laguerre generating function gives the addition identity

\[
L_n^{(0)}(X+Y)
=\sum_{p+q=n}L_p^{(-1/2)}(X)L_q^{(-1/2)}(Y).
\tag{2}
\]

Every polynomial independent of spin is a polynomial in \(X+Y=2\beta E\), so it has a unique expansion

\[
P(E)=\sum_n a_nL_n^{(0)}(2\beta E).
\]

By (2), its product-basis coefficient at \((p,q)\) is exactly \(a_{p+q}\). To satisfy (1), this coefficient must vanish whenever \(p-q\equiv0\pmod3\).

Every even \(n\), including zero, contains the forbidden pair \((n/2,n/2)\). Every odd \(n\ge3\) contains the forbidden pair \(((n+3)/2,(n-3)/2)\). At \(n=1\), both pairs \((1,0)\) and \((0,1)\) are allowed. Distinct total degrees have distinct basis coefficients, so there is no cancellation between them. Therefore

\[
\boxed{
\{P\text{ in the exact elliptic span}:\partial_JP=0\}
=\operatorname{span}\{L_1^{(0)}(2\beta E)\}
=\operatorname{span}\{1-2\beta E\}.
}
\tag{3}
\]

This is an exact statement for every finite degree, including any prescribed \(D(c)\). Multiplying a proposed one-variable Chebyshev or Laguerre extremizer by an order-dependent normalization does not avoid it. Combining the surviving direction with one thermal evaluation pair is exactly the two-generator family in [the mixed-evaluation note](mixed-evaluation-route.md), whose optimal coefficient is \(1/3\).

## Separable obstruction at arbitrary order

Fix \(0<y<r\), and retain the thermal evaluation action

\[
H_y(E)=\sqrt y\,e^{-2\pi yE}-y^{-1/2}e^{-2\pi E/y}.
\]

Consider the more general separable polynomial action

\[
L_{\Delta,J}=A H_y(E)
+(-1)^J\sqrt r\,e^{-\beta E}
\bigl[q(E+J)+q(E-J)\bigr],
\tag{4}
\]

where \(q\) is any real polynomial. Its degree and coefficients may depend arbitrarily on \(c\). The exact elliptic separable ansatz corresponds to taking \(q(s)=Q(\beta s)\), with the Laguerre modes of \(Q\) divisible by three absent. The proof below relaxes that restriction.

Positivity at fixed spin and \(E\to\infty\) requires \(A\ge0\). If \(A=0\), the finite polynomial parity obstruction forces the entire second term to vanish, so a certificate requires \(A>0\). Put

\[
\kappa=2\pi(r-y),\qquad
h(E)=\frac{A H_y(E)}{\sqrt r\,e^{-\beta E}}
\le A\sqrt{y/r}\,e^{\kappa E}.
\tag{5}
\]

Suppose the proposed gap is at most \(\widetilde g=\gamma c\), for a fixed \(\gamma>1/12\). It suffices to test dimensions above this surrogate threshold. Let \(t=\widetilde g-a\). At spin zero, positivity implies

\[
q(s)\ge-\frac12h(s)\qquad(s\ge t).
\tag{6}
\]

For any odd integer \(J\), positivity at \(E=s+J\) gives

\[
q(s)\le h(s+J)-q(s+2J)
\le h(s+J)+\frac12h(s+2J),
\tag{7}
\]

whenever the first state is physical and above \(\widetilde g\), and \(s+2J\ge t\). The second step uses a separate spin-zero state, also in the positivity domain.

To bound \(q(-a)\), choose an odd integer \(j_0\) with \(\widetilde g\le j_0<\widetilde g+2\). Apply (7) at \(s=-a+\epsilon\), \(J=j_0\), and then let \(\epsilon\downarrow0\). Each tested primary has \(\Delta=j_0+\epsilon>|J|\), so it respects the exclusion of chiral primaries. Polynomial continuity gives

\[
q(-a)\le h(j_0-a)+\frac12h(2j_0-a).
\tag{8}
\]

To bound \(q(2-a)\), choose an odd integer \(j_2\) with \(\widetilde g-2\le j_2<\widetilde g\) and apply (7) at \(s=2-a\), \(J=j_2\). The tested dimension is \(j_2+2\ge\widetilde g\) and strictly exceeds its spin. Its spin-zero partner has dimension \(2j_2+2\ge\widetilde g\) for sufficiently large \(c\).

Using (5) in these two inequalities gives

\[
q(-a),\ q(2-a)
\le C_y A e^{\kappa(2t+a)},
\tag{9}
\]

where \(C_y\) is independent of the degree, coefficients, and central charge. No estimate on \(|q|\) at the vacuum is required: upper bounds suffice because the vacuum coefficients below are positive.

Write \(s_r=e^{-\beta}\). The elliptic vacuum action in (4) is

\[
V_\rho=2\sqrt r\,e^{\beta a}(1+s_r)
\bigl[q(-a)+s_rq(2-a)\bigr]
\le C'_y A e^{\beta a+\kappa(2t+a)}.
\tag{10}
\]

Meanwhile, the thermal evaluation acts on the vacuum as

\[
A H_{y,\mathrm{vac}}
\sim -A y^{-1/2}(1-e^{-2\pi/y})^2 e^{2\pi a/y}.
\]

For their sum to be strictly positive, the exponents require

\[
\frac{1/y-r}{12}
\le(r-y)\left(2\gamma-\frac1{12}\right).
\]

Consequently any certificate sequence of the form (4) satisfies

\[
\boxed{
\liminf_{c\to\infty}\frac{g(c)}c
\ge \frac{1/y-y}{24(r-y)}
=\frac16+\frac{(\sqrt3y-1)^2}{24y(r-y)}
\ge\frac16.
}
\tag{11}
\]

The surrogate threshold handles an arbitrary lower subsequence of proposed gaps, including those below \(c/12\). This is a necessary bound; no attainment result at \(1/6\) is asserted.

An asymmetric sum \(Q(X)+R(Y)\) has the same obstruction. Averaging the functional with its spin-reflected version preserves primary positivity, the vacuum action, and the exact elliptic span, and turns it into the symmetric form (4). This averaging is an operation on the functional; it does not assume parity of the spectrum.

## A genuinely mixed generating family

There is an exact way to project a radial polynomial into the allowed span, but the output acquires spin dependence. Define

\[
R_n(E,J)=\sum_{\substack{p+q=n\\p-q\not\equiv0\ (3)}}B_{pq}(X,Y).
\tag{12}
\]

Let \(\omega=e^{2\pi i/3}\), and use

\[
G(z;X)=\sum_{n\ge0}L_n^{(-1/2)}(X)z^n
=(1-z)^{-1/2}\exp\!\left(-\frac{Xz}{1-z}\right).
\]

Removing the root-of-unity average of \(G(z;X)G(z;Y)\) projects out exactly the forbidden \(p-q\equiv0\) terms. For real \(|z|<1\), let \(d=1+z+z^2\). Direct simplification gives

\[
\boxed{
\begin{aligned}
\sum_{n\ge0}R_n(E,J)z^n
=\frac23\bigg[&\frac1{1-z}
\exp\!\left(-\frac{2\beta Ez}{1-z}\right)\\
&-\frac1{\sqrt d}
\exp\!\left(\frac{\beta E(z+2z^2)}d\right)
\cos\!\left(\frac{\sqrt3\beta Jz}d\right)\bigg].
\end{aligned}
}
\tag{13}
\]

Thus \(R_0=0\), \(R_1=1-2\beta E\), \(R_2=B_{20}+B_{02}\) is separable, and \(R_3=B_{12}+B_{21}\) is the first genuinely mixed term. Every finite linear combination of the \(R_n\) satisfies the exact elliptic selection rule. Another concrete allowed family is the symmetric adjacent-index product \(B_{n,n+1}+B_{n+1,n}\), of total order \(2n+1\).

Equation (13) also explains why projecting a favorable radial extremizer does not preserve its positivity estimate. For \(0<z<1\), the second term has a growing exponential in \(E\) before the universal factor \(e^{-\beta E}\) is restored, and an oscillating spin factor. Its effective height after restoration is

\[
r_{\rm eff}=r\frac{1-z^2}{1+z+z^2}<r.
\]

The finite-degree tail still decays at height \(r\), but a large-degree approximation can imitate this smaller height over a substantial dimension range. A proof must control the transition and every integer spin. The formal generating identity alone is not an upper certificate and does not justify exchanging a degree limit with the spectral sum.

## Remaining step

The radial and separable shortcuts are excluded at linear order and beyond. The remaining concrete candidates are mixed product polynomials, or finite projected combinations in (12), with order proportional to \(c\). Their vacuum values are explicit, but no uniform bound on the full parity-weighted action over

\[
\Delta\ge (1/12+\varepsilon)c,\qquad J\in\mathbb Z,\qquad |J|<\Delta
\]

has been obtained. Establishing such a bound, or finding a further obstruction that uses their exact mixed structure, is the unresolved part of this route.
