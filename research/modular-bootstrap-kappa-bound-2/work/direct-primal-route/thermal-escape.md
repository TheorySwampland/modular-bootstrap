# Thermal escape in the finite integer hierarchy

Status: derived on 2026-09-29; independently reviewed by the direct-primal-route/review-primal-obstruction subagent, with no mathematical defect found. This is a quantitative necessary condition on the [finite approximation hierarchy](../../output/integer-compactness.md), not a new bound on κ.

The full sample geometry imposes a scale that is invisible to a fixed jet at \(\tau=i\). For fixed real \(a,b>0\), a finite spectrum that satisfies crossing with bounded error at the neighboring points \(i(T-1)\) and \(iT\) must reach energy \(aT^2+O(T)\) and contain at least \(\exp(4\pi aT+O(\log T))\) states, counted with multiplicity. These requirements hold as \(T\to\infty\) at fixed a; increasing a with the stage is unnecessary in the proof and would miss its purpose.

## Exact inequality

Use the shifted energy E, the vacuum \(V_a\), the primary Laplace sum \(P_\mu\), and the crossing residual \(R_{a,\mu}\) from the compactness result. For \(t>1\), set

\[
\begin{aligned}
D_a(t)&=V_a(it)-V_a(i/t),\\
q_b(t)&=t\exp[-2\pi b(t-t^{-1})],\\
A_t&=\sqrt t\,[D_a(t)-\eta_t],\\
B_t&=\frac{\sqrt t\,[D_a(t)+\eta_t]}{1-q_b(t)}.
\end{aligned}
\tag{1}
\]

Suppose \(\mu\) is a finite positive counting measure supported on \(E\ge b\), its total cardinality with multiplicity is M, its largest energy is L, and

\[
|R_{a,\mu}(is)|\le\eta_s,\qquad
|R_{a,\mu}(it)|\le\eta_t,
\qquad 1<s<t.
\]

Assume \(q_b(s),q_b(t)<1\) and \(D_a(s)>\eta_s\), \(D_a(t)>\eta_t\). The residual identity and positivity give

\[
A_r\le P_\mu(1/r)\le B_r,\qquad r=s,t.
\tag{2}
\]

The upper estimate is precisely the compactness estimate. For the lower estimate, retain the nonnegative term \(rP_\mu(r)\) in

\[
P_\mu(1/r)=\sqrt r[D_a(r)-R_{a,\mu}(ir)]+rP_\mu(r).
\]

Two necessary inequalities follow:

\[
\boxed{
L\ge\frac{\log(A_t/B_s)}{2\pi(s^{-1}-t^{-1})},
\qquad
M\ge\frac{A_t^{\,t/(t-s)}}{B_s^{\,s/(t-s)}}.
}
\tag{3}
\]

The first follows termwise from

\[
P_\mu(1/t)\le
e^{2\pi(s^{-1}-t^{-1})L}P_\mu(1/s).
\]

For the second, expand multiplicities into unit atoms and apply Hölder with \(\theta=s/t\):

\[
\sum_{j=1}^{M}e^{-2\pi E_j/t}
\le M^{1-\theta}
\left(\sum_{j=1}^{M}e^{-2\pi E_j/s}\right)^\theta.
\]

Neither inequality uses spin, parity, or an isolated modular-vacuum model. The same inequalities apply to positive real atomic weights if M denotes their total weight. The cardinality interpretation uses integer multiplicity.

## Neighboring sample

Fix \(a,b>0\) and a finite uniform residual bound \(\eta_r\le\eta\). Directly from the explicit vacuum,

\[
\log A_r=2\pi ar+\log r+O_{a,b,\eta}(r^C e^{-cr}),
\qquad
\log B_r=2\pi ar+\log r+O_{a,b,\eta}(r^C e^{-cr}),
\tag{4}
\]

for some positive c and finite C. For example any \(c<\min(2\pi a,2\pi b,2\pi)\) works after adjusting the constant. Indeed, the leading vacuum term is \(\sqrt r e^{2\pi ar}(1-e^{-2\pi r})^2\), whereas \(V_a(i/r)=O_a(r^{-5/2})\), and \(q_b(r)=O_b(r e^{-2\pi br})\).

Set \(s=T-1\), \(t=T\), with integer \(T\to\infty\). Equation (3) becomes

\[
\begin{aligned}
L&\ge aT(T-1)
+\frac{T(T-1)}{2\pi}\log\frac{T}{T-1}+o(1),\\
\log M&\ge2\pi a(2T-1)
+T\log T-(T-1)\log(T-1)+o(1).
\end{aligned}
\tag{5}
\]

Equivalently,

\[
\begin{aligned}
L&\ge aT^2-aT+\frac{T}{2\pi}-\frac1{4\pi}+o(1),\\
M&\ge e^{1-2\pi a}\,T\,e^{4\pi aT}(1+o(1)).
\end{aligned}
\tag{6}
\]

The errors remain valid after multiplying (4) by \(T^2\), because they decay exponentially. For a sequence of finite approximants, M and L in these formulas refer to the approximant being tested at the two indicated samples.

These are necessary bounds, not sufficient conditions. In particular, storing one very large integer multiplicity cheaply does not evade the energy bound.

## Concentration at a moving energy

The necessity of large energies is stronger than the existence of a negligible outlier. Define the thermal probability measure at inverse temperature \(1/T\) by

\[
d\nu_T(E,J)=\frac{e^{-2\pi E/T}}{P_\mu(1/T)}d\mu(E,J).
\]

Fix \(0<\delta<1\). If the bounded-error crossing condition holds at the three real thermal parameters

\[
T,\qquad T\sqrt{1-\delta},\qquad T\sqrt{1+\delta},
\]

then Chernoff's inequality and (2) give, as \(T\to\infty\) at fixed a,b,

\[
\begin{aligned}
\nu_T\{E\le(1-\delta)aT^2\}
&\le[\sqrt{1-\delta}+o(1)]
\exp[-2\pi aT(1-\sqrt{1-\delta})^2],\\
\nu_T\{E\ge(1+\delta)aT^2\}
&\le[\sqrt{1+\delta}+o(1)]
\exp[-2\pi aT(\sqrt{1+\delta}-1)^2].
\end{aligned}
\tag{7}
\]

For the upper bound use the exponential parameter \(\theta=1-(1+\delta)^{-1/2}\):

\[
\nu_T\{E\ge(1+\delta)aT^2\}
\le e^{-2\pi\theta(1+\delta)aT}
\frac{B_{T/(1-\theta)}}{A_T}.
\]

For the lower bound use \(\phi=(1-\delta)^{-1/2}-1\) and

\[
\nu_T\{E\le(1-\delta)aT^2\}
\le e^{2\pi\phi(1-\delta)aT}
\frac{B_{T/(1+\phi)}}{A_T}.
\]

If the chosen sample enumeration contains only rational thermal parameters, use rational positive \(\theta,\phi\) sufficiently close to these minimizers; the exponential rates weaken continuously and stay strictly positive. Thus (7) is a statement about finite crossing samples, rather than a hidden assumption of full modularity.

In particular, the count in the energy band \([(1-\delta)aT^2,(1+\delta)aT^2]\) obeys

\[
\mu\{(1-\delta)aT^2\le E\le(1+\delta)aT^2\}
\ge [1-o(1)]\,T\,e^{2\pi a(2-\delta)T}.
\tag{8}
\]

This follows by multiplying the band's thermal mass by \(e^{2\pi(1-\delta)aT}\). The count refers to multiplicity. The slightly stronger total-count exponent and prefactor in (6) come from neighboring samples and Hölder, rather than from a fixed-width band.

## Consequence for construction

The compactness theorem fixes a and b first and then includes every integer thermal sample. Hence every successful finite-stage construction must grow beyond every fixed energy window. An ansatz with all its nodes at \(E=a+O_N(\sqrt a)\), established only by taking \(a\to\infty\) for fixed N, contains no stage-uniform control of the required moving region \(E\asymp aT^2\). A proposed cubature extension must supply that control explicitly.

The result does not prohibit a construction whose maximum energy and cardinality grow with the stage. It does not create a finite infeasibility witness for any \(\kappa<1\), and it does not improve either endpoint bound on \(\kappa_*\). Its concrete value is an exact lower cost and localization requirement that any direct finite-primal algorithm must meet. Unlike a fixed-order jet statement, it applies at every fixed real a and every positive exact gap b, including \(b=\kappa a\).
