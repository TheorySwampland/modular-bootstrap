# Stationary rigidity from distinct atom levels

Write \(\lambda=2\pi\), fix \(0<s<1\), and put \(\sigma=\lambda s\). A unit atom of spin \(J_i\in\mathbb Z\) is represented by

\[
q_i=e^{-\sigma E_i},\qquad
0\le q_i\le e^{-\sigma\max(b,|J_i|)},\qquad
\sum_iq_i\le M.
\tag{1}
\]

One protected scalar atom stays at \(E=b\). Other atoms may move; repeated levels have their integer multiplicities combined. A free level means a positive coordinate strictly inside its purity and gap bound and not protected by another constraint. Distinct levels, not multiplicity, are counted below.

## Finite-jet certificate

Let \(r\in\mathbb R^m\) be the actual vacuum-plus-primary crossing derivatives through total order \(D\) at \(i\), taking real and imaginary parts. Redundant rows may be retained. Let \(W\) be any fixed positive definite matrix, and minimize

\[
\mathcal E=\tfrac12r^TWr
\tag{2}
\]

under (1), with all free atom energies variable. Each primary feature has the form \(e^{-\lambda E}p_j(E,J)\), with \(p_j\) of total degree at most \(D\). At a first-order stationary point, define

\[
P(E,J)=\sum_j(Wr)_jp_j(E,J).
\]

The cap multiplier \(\zeta\ge0\) gives, at every free level,

\[
\partial_E\left[e^{-\lambda E}P(E,J)+\zeta e^{-\sigma E}\right]=0,
\]

or

\[
Q(E,J)-\sigma\zeta e^{(\lambda-\sigma)E}=0,
\qquad Q=P_E-\lambda P.
\tag{3}
\]

There is no need to invoke an infinite-dimensional multiplier theorem. If the cap is inactive, each finite-coordinate variation gives zero derivative. If it is active, varying two free thermal coordinates by opposite amounts gives equal coordinate derivatives; decreasing one coordinate is feasible and makes that common derivative nonpositive. Its negative is \(\zeta\). Finite positive multiplicities cancel from the energy stationarity equation.

**Certificate.** Suppose \(D+1\) distinct spins each have at least \(D+2\) distinct free energy levels. Then the stationary point has \(r=0\).

For a fixed spin, the left side of (3) has at most \(D+1\) distinct real zeros if \(\zeta\ne0\): its derivative of order \(D+1\) is a nonzero exponential, so repeated Rolle's theorem gives that bound. The first selected spin therefore forces \(\zeta=0\). The same row's polynomial \(Q\) vanishes identically. A polynomial satisfying \(P_E-\lambda P=0\) is zero. Each of the other selected spins likewise gives \(P(E,J)=0\) for every \(E\). Since its degree in \(J\) is at most \(D\), \(D+1\) spin values force \(P\equiv0\).

This polynomial identity also applies to the prescribed polar vacuum, whose reduced transform is the signed combination

\[
(-a,0),\quad (1-a,1),\quad (1-a,-1),\quad (2-a,0)
\]

with coefficients \(1,-1,-1,1\). Hence \(Wr\) annihilates both the candidate's primary contribution and its actual vacuum contribution. Pairing with the full residual gives \(r^TWr=0\), so \(r=0\). This handles row dependencies correctly; no artificial full-rank assumption is used.

A smaller triangular certificate uses \(D+2\) levels at one spin, followed by \(D,D-1,\ldots,1\) levels at \(D\) further spins. After the first spin kills \(\zeta\), factor \(Q\) successively by each \(J-J_k\). The required total is \((D+1)(D+2)/2+1\) levels. The rectangular criterion is simpler to inspect.

The finite statement is a certificate for a stationary point, not a proof that a minimizer retains these free levels. The [collision example](collision.md) exhibits the relevant loss of diversity under local minimization.

## Full local-crossing certificate

Let \(K\) be a compact physical patch with nonempty interior and finite measure \(\omega\), positive on every nonempty relatively open subset of its interior. Put

\[
(x',y')=\left(-\frac{x}{x^2+y^2},\frac{y}{x^2+y^2}\right),
\qquad
\tau=\inf_K\min(y,y')>s.
\tag{4}
\]

Let \(k(E,J;z)\) be the actual reduced primary crossing column

\[
k(E,J;z)=\sqrt y\,e^{-\lambda yE+2\pi ixJ}
-\sqrt{y'}\,e^{-\lambda y'E+2\pi ix'J}.
\]

Use the full actual residual \(R\), including the fixed vacuum, and the loss

\[
\mathcal E=\tfrac12\int_K|R(z)|^2\,d\omega(z).
\tag{5}
\]

The cap makes this functional well-defined and continuously differentiable in the thermal \(\ell^1\) coordinates. In particular,

\[
|\partial_{q_i}k(E_i,J_i;z)|
\le C_K e^{-\lambda(\tau-s)E_i}.
\tag{6}
\]

Assume that, for every integer spin \(J\), its count \(n_J(L)\) of distinct free levels through energy \(L\) satisfies

\[
\limsup_{L\to\infty}\frac{n_J(L)}L=\infty.
\tag{7}
\]

Then every first-order stationary point of (5) under the cap is an exact local-crossing root.

To prove it, define the real-energy adjoint potential

\[
U_J(E)=\operatorname{Re}\int_K\overline{R(z)}\,k(E,J;z)\,d\omega(z).
\]

Its correct entire extension is

\[
U_J(w)=\frac12\int_K\left[
\overline{R(z)}k(w,J;z)
+R(z)\overline{k(\bar w,J;z)}\right]d\omega(z).
\tag{8}
\]

The temperatures in the compact patch lie in a finite positive interval. Thus (8), its derivative, and \(e^{-\sigma w}\) are entire of finite exponential type. Stationarity at the free levels says

\[
U'_J(E)-\sigma\zeta e^{-\sigma E}=0.
\tag{9}
\]

A nonzero entire function of finite exponential type has only \(O(L)\) distinct zeros in \(|w|\le L\). For completeness, choose a center where the function is nonzero, apply Jensen's formula on concentric radii \(L\) and \(2L\), and bound the outer logarithmic maximum by \(C+CL\). Every zero in the inner disk contributes at least \(\log2\). Changing the center changes only the constants. Condition (7) therefore makes the function in (9) identically zero, separately for every \(J\).

It follows that \(U_J(E)+\zeta e^{-\sigma E}\) is constant. It tends to zero as \(E\to+\infty\). Moreover \(U_J(E)=O_J(e^{-\lambda\tau E})\); because \(\tau>s\), division by \(e^{-\sigma E}\) forces \(\zeta=0\). Hence \(U_J\equiv0\) for every spin and every real energy, including the polar vacuum energies.

Pair this identity with every candidate primary and with the four vacuum terms above. Absolute convergence follows from the cap and (4). It gives

\[
\int_K|R|^2\,d\omega=0.
\]

Continuity makes crossing vanish on the open patch. The proved [one-cap local criterion](../uniform-crossing-control/local-criterion.md) then gives full modularity and all-temperature convergence; an all-temperature assumption on the candidate was unnecessary.

This is a nonlinear stationary-rigidity statement with a directly interpretable spectral hypothesis. Cardy growth of total multiplicity alone does not imply (7): many unit atoms can collide. Even (7) at every finite stage is not closed under thermal transport, as the explicit [boundary sequence](boundary.md) shows.
