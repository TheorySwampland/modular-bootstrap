# Exact endpoint transform and nonlocal gap surgery

Starting revision: 2c28d9e. The [entry](../../../ENTRY.md) and [problem](../../../input/problem.md) were reread. This note gives an exact trace identity for the full endpoint family and an obstruction to compact, or sufficiently rapidly decaying, gap surgery. It does not construct a positive representing measure at \(g=0.8038A\), and it does not exclude a correction with a general noncompact tail.

The precise new statement is: **a signed measure invisible to every endpoint functional, whose total variation has all positive exponential moments, has zero total energy marginal.** In this class, the endpoint transform determines the energy distribution even though it need not determine the spin distribution. Thus two positive representing measures with different gaps cannot differ by a compact correction or a correction satisfying this exponential integrability condition.

## Exact trace identity

Use the endpoint parameters and complete kernel from [the preceding design report](../../full-spin-separation/design/REPORT.md):

\[
L=\frac{\pi}{1+r^2},\quad t=\frac{\pi r}{1+r^2},\quad
c_r=\cos(L/2),\quad w=\frac12+c_r^2,
\]

\[
q=\pi(r+r^{-1}),\quad m=\frac{\pi r(1+r^2)}{r^2+1/4},
\quad d=\pi r,\quad
\beta=\frac{\pi(1+r^2)}{2(r^2+1/4)},
\]

\[
R_0=\frac{1+r^2}{r},\qquad
R_b=\frac{1+r^2}{\sqrt{r^2+1/4}},\qquad
R_L=\sqrt{1+r^2}.
\]

Let \(\mu\) be a real signed Radon measure on

\[
Y_0=\{(E,J):J\in\mathbb Z,\ E\ge |J|\}.
\]

Initially assume only that \(\int e^{-sE}\,d|\mu|<\infty\) for every real \(s>0\). Define, for real \(s>0,\theta\),

\[
P(s,\theta)=\int e^{-sE}\cos(\theta J)\,d\mu(E,J),\qquad
P_{\rm o}(s,\theta)=\frac{P(s,\theta)-P(s,\theta+\pi)}2.
\]

Because spins are integers, \(P_{\rm o}\) is exactly the odd-spin trace. Writing \(\mathcal T_\mu(r)=\int\mathcal A_r\,d\mu\), direct expansion of the angular square gives the exact identity

\[
\begin{aligned}
\mathcal T_\mu(r)={}&
wP_{\rm o}(t,0)-2c_rP_{\rm o}(t,L/2)+\frac12P_{\rm o}(t,L)\\
&+wR_0\left[-P(4q,0)+\frac12P(q,\pi)\right]\\
&+c_rR_b\left[2P(4m,4\beta)-P(m,\beta+\pi)\right]\\
&+\frac{R_L}{4}\left[P(d,0)-2P(4d,0)\right].
\end{aligned}
\tag{1}
\]

All terms converge absolutely under the stated Boltzmann condition. In particular, the outer crossed term is a **total energy trace**, not a parity trace: its cusp factor is \((-1)^J\cos(\pi J)=1\), while its ordinary factor is \(\cos(4\pi J)=1\). This integer-spin identity is essential below.

Equation (1) is the exact relation a representing measure must satisfy with right side \(K_r(A)\) for all \(r>0\). It leaves the spin-conditioned transforms coupled; no positivity or inversion claim is inferred from treating the four lines separately.

## Entire transform class

For the remainder of the proof, impose the stronger condition

\[
\boxed{\int e^{uE}\,d|\mu|(E,J)<\infty
\qquad\text{for every real }u>0.}
\tag{2}
\]

Every finite signed measure with compact energy support satisfies (2). Condition (2) also allows noncompact signed corrections whose total variation decays sufficiently rapidly; the condition is stated in integral form rather than as an assumed pointwise density bound.

Purity gives \(|J|\le E\). For every compact subset of \(\mathbb C^2\), the integrand defining \(P(s,\theta)\), and each of its derivatives, are dominated by a constant times \(e^{uE}\) for some finite \(u\). Polynomial powers of \(E\) and \(J\) are absorbed by increasing \(u\). Dominated holomorphic differentiation therefore makes \(P(s,\theta)\) entire in both variables. This includes the scalar function \(P(s,0)\) at \(s=0\).

All parameters in (1), except the two explicitly displayed square roots in \(R_b\) and \(R_L\), are single-valued meromorphic functions, or single-valued exponentials and cosines of meromorphic functions, on

\[
X=\mathbb C\setminus\{0,i,-i,i/2,-i/2\}.
\]

Their possible essential singularities at omitted points do not create monodromy. Equation (1) thus defines a holomorphic function on the covering of \(X\) that tracks the two square-root branches.

Choose a positive real base point \(r_0\), with both square roots initially positive, and a based loop \(\gamma\) that goes once around \(i\) and has winding number zero around the other four omitted points. Such a loop can be formed by traveling to a sufficiently small circle around \(i\), traversing it once, and returning on the same path. Under this continuation, \(R_L\) changes sign; \(R_b\) returns to its original value because neither \(i/2\) nor \(-i/2\) is enclosed. Every other term in (1) returns unchanged.

Consequently the continued germ obeys

\[
\boxed{\mathcal T_\mu^\gamma(r)-\mathcal T_\mu(r)
=-\frac{\sqrt{1+r^2}}2
\left[P(\pi r,0)-2P(4\pi r,0)\right].}
\tag{3}
\]

This is an identity of germs near \(r_0\). Applying it at other positive base points gives the same formula, with the continued germ defined by the corresponding based loop.

## Reconstruction and nullspace

Set

\[
Q(s)=P(s,0)-2P(4s,0).
\]

The monodromy in (3) determines \(Q\). In turn, the exact dilation identity implies

\[
P(s,0)=2^{-N}P(s/4^N,0)
-\sum_{n=1}^N2^{-n}Q(s/4^n).
\]

Since \(P(s,0)\) is entire, it is bounded near zero. Letting \(N\to\infty\) gives the explicit reconstruction

\[
\boxed{P(s,0)=-\sum_{n=1}^{\infty}2^{-n}Q(s/4^n).}
\tag{4}
\]

The series converges locally uniformly in complex \(s\), since \(Q\) is bounded on each compact set. Equations (3)–(4) are an exact transform relation, rather than an endpoint asymptotic or a finite set of sample constraints.

Suppose now that

\[
\mathcal T_\mu(r)=0
\]

on any nonempty open interval of positive real \(r\). The identity theorem and analytic continuation make this the zero germ on every continued branch. Equation (3) forces \(Q=0\), and (4) forces \(P(s,0)=0\) for every complex \(s\). Equivalently, Taylor coefficients satisfy \((1-2\cdot4^n)P^{(n)}(0,0)=0\) for every \(n\ge0\).

Condition (2) makes the total energy marginal a finite signed measure. Uniqueness of its Fourier transform \(P(i\xi,0)\) therefore proves

\[
\boxed{\mu_E(B):=\mu(\{(E,J):E\in B\})=0
\quad\text{for every Borel set }B\subset[0,\infty).}
\tag{5}
\]

This does not assert \(\mu=0\). For example, opposite signed masses at \((E,J)\) and \((E,-J)\) are invisible to the even-in-spin kernel and have zero energy marginal. The theorem allows spin redistribution while forbidding any change in the energy distribution within the class (2).

## Consequence for gap surgery

Let \(\nu,\widetilde\nu\) be positive Radon measures on \(Y_0\), with all positive-temperature Boltzmann moments, representing the same complete endpoint vacuum for every \(0<r\le1\). Suppose their signed difference \(\mu=\widetilde\nu-\nu\) satisfies (2). Then \(\mathcal T_\mu=0\) on that interval and (5) gives

\[
\widetilde\nu_E=\nu_E.
\]

In particular, if \(\nu\) has positive mass below a proposed new gap \(g\), no such correction can produce \(\widetilde\nu(E<g)=0\). A correction that raises the gap must violate (2), and in particular must alter an unbounded high-energy tail. A compact removal of the low-energy measure can only be completed by a correction outside this entire-transform class.

This implication is conditional on starting from an exact representing measure. Applying a cutoff to a positive trial density that does not yet obey (1) has an additional residual and is not covered merely by calling the cutoff a null correction.

The result does not quantify the slowest allowed tail or prove its positivity. It leaves open whether a suitable noncompact correction exists near \(g=0.8038A\). It also does not promote an auxiliary continuous representing measure to a discrete integer-multiplicity modular spectrum in the target class.

## Verification

The accompanying verifier checks (1) against the original finite-atom kernel, follows both square roots continuously along an actual complex loop around \(i\), verifies (3), and checks the finite form of (4) and its explicit remainder. These computations audit algebra and branch tracking on signed atomic examples; the proof of (2)–(5) is analytic and covers the full stated class.
