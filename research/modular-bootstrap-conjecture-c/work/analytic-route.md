# Angular and elliptic route

Date: 11 September 2026. Scope: Conjecture C with the exact admissible class in [the authoritative statement](../input/source/notes/conjectures/conjectures.tex). This note establishes several limitations of proposed mechanisms; it does not prove or disprove Conjecture C. The algebraic argument and the construction below were independently checked by a second agent.

## Result

* A finite derivative functional evaluated only at the order-three elliptic point that is nonnegative on every allowed high-dimension primary must also vanish on the vacuum when integer spin is unrestricted. Adding finitely many derivatives at the usual point \(i\) does not change this: the elliptic contribution must vanish identically. This is a restriction on that certificate class, not a redundancy theorem for the full modular constraint.
* For every fixed \(c\ge13\), all exact elliptic constraints through derivative order two admit a finite spectrum with integer multiplicities, integer spins, no nonvacuum chiral primary, and arbitrarily large dimension gap. Such a finite spectrum fails full modular invariance and is not a counterexample to C.
* Thermal vacuum control above height one cannot be moved to the elliptic point by a modular transformation. The latter's entire modular orbit has height at most \(\sqrt3/2\).
* A twist accumulation theorem at unbounded spin does not locate a primary at dimension \(c/12+o(c)\). The missing estimate concerns the spin at which the accumulation starts, as well as uniformity in \(c\).

## Exact elliptic identity

Write

$$
a=\frac{c-1}{12},\qquad
F(x,y)=\sqrt y\,|\eta(x+iy)|^2Z(x+iy,x-iy).
$$

The reduced partition function is modular invariant. Its primary kernel and vacuum are

$$
K_{\Delta,J}(x,y)=\sqrt y\,e^{-2\pi y(\Delta-a)}e^{2\pi ixJ},
$$

$$
V=K_{0,0}-K_{1,1}-K_{1,-1}+K_{2,0}.
$$

All finite derivatives can be passed through the spectral sum: on a compact neighborhood with \(y\ge y_*>0\), derivatives insert a polynomial in \(\Delta,J\), and \(|J|<\Delta\) permits domination by the convergent thermal sum at any smaller positive height. This also works when \(F\) is complex away from \(x=0,-1/2\); no parity symmetry is assumed.

Set

$$
\rho=-\frac12+i y_0,\qquad y_0=\frac{\sqrt3}{2},\qquad
\beta_0=2\pi y_0=\sqrt3\pi,
$$

$$
b=\frac1{2\beta_0}=\frac1{2\sqrt3\pi},\qquad
D=a+b,\qquad r=e^{-\beta_0},\qquad v=1+r.
$$

The derivative of \(ST:\tau\mapsto-1/(\tau+1)\) at \(\rho\) is a nontrivial rotation of order three. The chain rule therefore gives

$$
F_x=F_y=0,\qquad F_{xx}=F_{yy},\qquad F_{xy}=0
\quad\text{at }\rho.
$$

For the Hessian relation, the term involving second derivatives of the coordinate transformation disappears because the gradient vanishes. A symmetric two-by-two matrix invariant under a rotation by \(2\pi/3\) is a multiple of the identity. These are all constraints on the Taylor expansion through order two.

At \(x=-1/2\), the integer-spin phase is \((-1)^J\). With

$$
w_{\Delta,J}=d_{\Delta,J}e^{-\beta_0\Delta},\qquad k=2b^2=\frac1{6\pi^2},
$$

the two nontrivial parity-even identities are

$$
\sum_{\Delta,J}(-1)^Jw_{\Delta,J}(\Delta-D)=A,
\qquad A=v^2D-2rv,
\tag{1}
$$

$$
\sum_{\Delta,J}(-1)^Jw_{\Delta,J}
\bigl[(\Delta-D)^2+J^2-k\bigr]=-B,
\tag{2}
$$

$$
B=v^2(D^2-k)-4rv(D-1).
$$

The other two identities are the vanishing of the corresponding signed \(J\) and \(J(\Delta-D)\) sums. They need not be trivial without parity symmetry.

To check the normalization directly, put \(E=\Delta-a\). Then

$$
\frac{\partial_yK}{2\pi K}=b-E,
\qquad
\frac{(\partial_y^2-\partial_x^2)K}{4\pi^2K}
=(E-b)^2+J^2-2b^2
\quad\text{at }\rho.
$$

Insert the four formal vacuum kernels to obtain (1) and (2). In particular, the two vacuum subtraction terms have odd spin, so their phases turn their coefficients positive at \(\rho\).

These formulas agree with Eqs. (19)–(21) in the [arXiv HTML rendering of Gliozzi, v4](https://arxiv.org/html/1908.00029v4). That rendering numbers the additional finite-support hypothesis \(m<n_0\) as Eq. (27); the journal/PDF numbering differs. Here the identities have been derived directly, without that hypothesis.

## Finite derivative positivity obstruction

**Lemma.** Fix \(c>1\) and a proposed gap \(g\in\mathbb R\). Let \(P,Q\in\mathbb R[\Delta,J]\), and let \(\beta_1>\beta_0>0\). If

$$
(-1)^Je^{-\beta_0\Delta}P(\Delta,J)
+e^{-\beta_1\Delta}Q(\Delta,J)\ge0
\tag{3}
$$

for every integer \(J\) and every real \(\Delta>\max\{g,|J|\}\), then \(P=0\).

**Proof.** Suppose \(P\ne0\), and write

$$
P(\Delta,J)=\sum_{m=0}^M a_m(J)\Delta^m,
\qquad a_M\ne0.
$$

Fix any integer \(J\). Multiply (3) by \(e^{\beta_0\Delta}\Delta^{-M}\) and send \(\Delta\to+\infty\). The \(Q\) term vanishes exponentially, so

$$
(-1)^J a_M(J)\ge0
\quad\text{for every }J\in\mathbb Z.
$$

A nonzero polynomial \(a_M\) has a fixed nonzero sign for all sufficiently large positive real arguments. It cannot satisfy this inequality at both arbitrarily large even and odd integers. This contradiction proves \(P=0\). The proof with \(Q=0\) is identical.

**Application.** Any real-valued linear combination of finitely many derivatives of the reduced kernel at \(\rho\) has the form

$$
\alpha_\rho[K_{\Delta,J}]
=(-1)^Je^{-\beta_0\Delta}P_c(\Delta,J),
$$

after absorbing positive constants depending only on \(c\) into a real polynomial. Smooth changes of local coordinate and smooth nonzero prefactors preserve this polynomial property at finite derivative order. The same statement holds for finite linear combinations of the local \(ST\) crossing equations, since \(ST\) fixes \(\rho\). If a functional is formulated using complex derivatives, take its real-valued action, or its real part, before imposing positivity.

Likewise, a finite derivative functional at \(i\) has action \(e^{-2\pi\Delta}Q_c(\Delta,J)\). Since \(2\pi>\beta_0\), the lemma shows that a standard upper certificate using only derivatives at \(i\) and \(\rho\), and nonnegative on every allowed individual primary, must have \(P_c=0\). Its \(\rho\) contribution also vanishes on the vacuum because the vacuum is the four-kernel linear combination displayed above. Consequently its action is already supplied by the derivatives at \(i\).

This is an exact statement at each \(c\). Allowing the finite derivative order to increase with \(c\) does not remove it. Restricting to a finite spin range does remove its hypothesis and can hide the eventual parity sign failure.

The result does not cover nonlinear constraints on integer multiplicities, spectrum-dependent estimates of whole sums, angular integrals, infinite-order functionals, imposed spin restrictions, or extra evaluation points with equal or slower exponential decay. It also does not show that the primal feasible set is unchanged by the \(ST\) equations. In particular, a point at \(x=0,y=y_0\) has the same decay rate and a positive spin phase; including such data lies outside (3).

## Integer witness for the second-order truncation

**Proposition.** Fix \(c\ge13\). For every finite \(g\), there is a partition-function-shaped finite character sum with a unique vacuum and three distinct nonvacuum pairs, all with \(h,\bar h>0\), integer spin, and positive integer multiplicity, whose dimension gap exceeds \(g\), and whose reduced partition function satisfies every \(ST\) constraint through derivative order two at \(\rho\).

This proposition concerns only a finite set of constraints. It is not an element of \(\mathcal T_c\).

**Proof of the real-weight construction.** At \(c\ge13\), \(D\ge1\). Since \(r<1/3\) and \(0<k<1\),

$$
A=v(vD-2r)>0,
$$

$$
\frac B{v^2}=D^2-k-\frac{4r}{v}(D-1)
\ge D^2-(D-1)-k\ge1-k>0.
$$

Choose \(u>D+\sqrt k\) and \(s>0\). Put a scalar at dimension \(u\) and an equal-multiplicity pair of spins \(+1,-1\) at dimension \(u+s\). Write

$$
x=u-D,\qquad z=x+s,
$$

$$
R_e=x-\frac{k}{x},\qquad
R_o=z+\frac{1-k}{z},
$$

$$
U_o=\frac{B+AR_e}{R_o-R_e},\qquad U_e=A+U_o.
$$

The denominator

$$
R_o-R_e=s+\frac{1-k}{x+s}+\frac{k}{x}>0
$$

and the numerator are positive. Define the scalar Boltzmann weight and the total weight of the odd pair by

$$
W_e=\frac{U_e}{x},\qquad W_o=\frac{U_o}{z}.
$$

They satisfy

$$
W_ex-W_oz=A,
$$

$$
W_e(x^2-k)-W_o(z^2+1-k)=-B,
$$

which are precisely (1) and (2). The equal \(+1,-1\) pair makes the signed \(J\) and \(J(\Delta-D)\) sums vanish.

**Exact integrality.** The scalar multiplicity and each odd-spin multiplicity required by this construction are the smooth functions

$$
n_e(u,s)=W_e(u,s)e^{\beta_0u},\qquad
n_o(u,s)=\frac{W_o(u,s)}2e^{\beta_0(u+s)}.
$$

Fix a small bounded neighborhood of \((t,s)=(0,1)\) with \(s>0\), and let \(u=L+t\). Direct expansion of the preceding rational expressions gives

$$
e^{-\beta_0L}
\bigl(n_e(L+t,s),n_o(L+t,s)\bigr)
\longrightarrow
G(t,s):=
\left(\frac{Ae^{\beta_0t}}s,
\frac{Ae^{\beta_0(t+s)}}{2s}\right)
\tag{4}
$$

in \(C^1\) on that neighborhood as \(L\to\infty\). The Jacobian determinant is

$$
\det DG=\beta_0^2G_1G_2>0.
$$

Choose a smaller neighborhood on which \(G\) is a diffeomorphism. By the stability of the inverse-function theorem under \(C^1\) perturbation, the image of the normalized map on the left side of (4) contains a fixed open ball in the positive quadrant for all sufficiently large \(L\). More explicitly, choose a closed target ball strictly inside the image of that smaller neighborhood; uniform closeness of the map and its derivative preserves an inverse on a still smaller target ball.

The grid \(e^{-\beta_0L}\mathbb Z_{>0}^2\) has mesh tending to zero and therefore intersects this ball. At its preimage, both \(n_e\) and \(n_o\) are exactly positive integers. Since \(t,s\) stay bounded and \(L\) can grow arbitrarily large, \(u>g\) and \(u+s>1\) can both be enforced. The corresponding weights are \(h=\bar h=u/2\) for the scalar and

$$
(h,\bar h)=\left(\frac{u+s+1}{2},\frac{u+s-1}{2}\right)
\quad\text{and its reversal}
$$

for the odd pair. All are strictly positive. This proves the proposition.

**Why it fails full modular invariance.** A finite primary sum has \(F(0,y)=O(\sqrt y)\) as \(y\to0^+\). Its vacuum makes \(F(0,1/y)\) grow as \(y^{-1/2}e^{2\pi a/y}\). Thus imaginary-axis \(S\) crossing fails. The proposition separates the exact low-order elliptic constraint from the complete spectral problem; it provides no approximate or exact torus counterexample.

## Large central charge and spin

Dividing the exact Hessian equation (2) by \(D^2\) yields

$$
\sum(-1)^Jw_{\Delta,J}
\left[
\left(\frac{\Delta-D}{D}\right)^2
+\frac{J^2}{D^2}-\frac{k}{D^2}
\right]
=-\frac B{D^2}.
$$

For individual terms with \(J=\Theta(c)\), the spin term is of leading order. The admissibility condition \(|J|<\Delta\) allows these terms. Even if each fixed spin is harmless, it does not justify dropping the spin term from the infinite signed sum. A sufficient additional estimate would be a uniform bound

$$
\frac1{D^2}\sum d_{\Delta,J}e^{-\beta_0\Delta}J^2=o(1),
$$

or a justified estimate of the signed version that controls cancellations. Neither follows from termwise convergence. This is one independent obstruction to replacing the exact elliptic system by a one-variable moment hierarchy.

The [exact thermal estimate](thermal-control.md) quantifies the problem further. Under a hypothetical fixed linear gap excess, the positive mass \(\sum d_{\Delta,J}e^{-\beta_0\Delta}\) grows at exponential rate \(\pi/(12\sqrt3)\) in \(c\). Consequently even a per-term correction of order \(1/c\) or \(1/c^2\) need not have a small summed effect. The same note establishes exponentially small absolute tails above \((1/3+\delta)c\), for every fixed \(\delta>0\), uniformly through any prescribed derivative range \(N(c)=o(c)\). What remains uncontrolled is the signed spin-dependent contribution below that cutoff and the derivative order required by an elimination argument.

## Thermal orbit geometry

The exponential vacuum-dominance part of the [thermal estimate](thermal-control.md) concerns fixed heights above one. For any \(\gamma=\begin{pmatrix}p&q\\m&n\end{pmatrix}\in PSL(2,\mathbb Z)\),

$$
\operatorname{Im}(\gamma\rho)
=\frac{y_0}{|m\rho+n|^2}
=\frac{y_0}{m^2-mn+n^2}
\le y_0<1.
$$

The denominator is a positive integer because the lower row is nonzero. Hence no modular transformation moves \(\rho\) into the region of thermal vacuum dominance. Any proposed proof that combines thermal sparsity with elliptic stationarity needs an additional estimate within the lower part of the fundamental domain, including signed angular contributions.

## Twist-to-dimension gap

The class \(\mathcal T_c\) assumes \(h,\bar h>0\) term by term. It does not assume a positive infimum of \(2\min(h,\bar h)\). Discreteness in total dimension and thermal convergence do not themselves supply one: the kinematic sequence

$$
h_n=n+\frac1n,\qquad \bar h_n=\frac1n,\qquad
J_n=n,\qquad \Delta_n=n+\frac2n
$$

has integer spin, no chiral term, finite counts at bounded total dimension, convergent thermal sums, and twist tending to zero. This sequence is not asserted modular invariant; it exhibits the missing implication among the elementary spectral conditions.

The [rigorous twist accumulation theorem of Pal–Qiao–Rychkov, v3](https://arxiv.org/html/2212.04893v3), assumes a positive twist gap and gives sequences with one chiral weight unbounded and the other approaching \((c-1)/24\). The [fixed-spin asymptotic theorem of Pal–Qiao–van Rees, v1](https://arxiv.org/html/2505.02897v1), strengthens control at large integer spin. Neither quoted conclusion specifies a primary at \(|J|=o(c)\), uniformly over \(\mathcal T_c\).

The basic issue is exact:

$$
\Delta=t+|J|.
$$

If a hypothetical violating spectrum obeys \(\Delta_1\ge a+\delta\), then every primary with \(t\le a+\eta\) necessarily has

$$
|J|\ge\delta-\eta.
$$

Thus a gap excess \(\delta=\varepsilon c\) is compatible with twist accumulation beginning only at spins of order \(c\) or larger. For a route to C, a sufficient new statement would be: for every \(\varepsilon>0\), uniformly for large \(c\) and all \(Z\in\mathcal T_c\), some primary has \(t\le a+\varepsilon c/2\) and \(|J|\le\varepsilon c/2\). The available accumulation conclusion provides neither that joint window nor its uniform onset.

## Remaining direction

The finite-functional obstruction identifies an architectural choice for further work: an effective angular certificate must use information outside finite derivatives at \(i\) and \(\rho\), or use constraints on sums beyond termwise positivity. Two concrete possibilities remain to test: angular integration or additional evaluation points sharing the elliptic decay rate; and quantitative parity cancellation estimates that are uniform in central charge and derivative order. Neither has been completed here.

## Source version

* Authoritative local statement: [conjectures.tex](../input/source/notes/conjectures/conjectures.tex), dated 9 September 2026, read in full.
* Gliozzi, [arXiv:1908.00029v4](https://arxiv.org/abs/1908.00029v4), revised 26 April 2020; exact first and second sum rules checked in the HTML full text on 11 September 2026. Equation numbering differs between renderings; identify a formula by its content as well as its number.
* Pal–Qiao–Rychkov, [arXiv:2212.04893v3](https://arxiv.org/abs/2212.04893v3), revised 17 May 2023; full text and record accessed 11 September 2026.
* Pal–Qiao–van Rees, [arXiv:2505.02897v1](https://arxiv.org/abs/2505.02897v1), submitted 5 May 2025; full text and record accessed 11 September 2026.

The finite-functional lemma and integer truncation construction above are independently derived in this exploration. No novelty claim is made.
