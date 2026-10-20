# Exterior modular balayage

Date: 2026-10-21. Status: an exact exterior-root transport identity, its stationary jump, and a reference-circle inversion formula. The transport preserves the full inner primary phase but leaves an explicit Green-function defect at outer radii. It is not an upper-gap improvement certificate or an outer-root exclusion theorem.

The [entry](../ENTRY.md) was reread in full. This note uses no parameter scan, numerical execution, or previous check replay. The companion [radial-balayage-interface.md](radial-balayage-interface.md) treats inner roots. The complete phase and its analytic root-map factor are those of [theta-background-field.md](theta-background-field.md).

## Modular domain

Write

\[
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n,
\qquad
j(q)-j(w)=\frac{w-q}{qw}F(q,w),
\]

\[
F(q,w)=1-\sum_{k,l\ge1}c_{k+l-1}q^kw^l.
\tag{1}
\]

The coefficient majorant \(c_n\le100\cdot100^{n+1}\) established in [full-modular-equilibrium.md](full-modular-equilibrium.md) gives, for \(S=1/2000\),

\[
|1-F(q,w)|
\le100\frac{(100S)^2}{(1-100S)^2}
=\frac{100}{361}<1
\qquad(|q|,|w|\le S).
\tag{2}
\]

Thus \(j\) is injective on the punctured disk \(0<|q|\le S\), with a simple pole at zero. Its derivative is nonzero there, including on every circle used below.

Fix \(0<t<S\). The curve

\[
\Gamma_t=\{j(te^{i\theta}):-\pi\le\theta\le\pi\}
\tag{3}
\]

is an analytic Jordan curve. Let \(\Omega_t\) be its bounded interior. The punctured nome disk \(0<|q|<t\) maps onto the exterior of \(\overline{\Omega_t}\), while \(t<|q|<S\) maps into \(\Omega_t\).

Consequently an outer nome root \(t<|w|<S\) gives a root value \(\mathcal A=j(w)\in\Omega_t\). The balayage construction below in fact applies to any nonreal \(\mathcal A\in\Omega_t\), whether or not its nome preimage lies in this small disk.

## Positive boundary transport

Let \(\omega_{\mathcal A}\) be harmonic measure on \(\Gamma_t\), viewed from \(\mathcal A\in\Omega_t\). It is a positive probability measure. Pull it back by \(\theta\mapsto j(te^{i\theta})\). For a conjugate root pair, use the sum of the pullbacks of \(\omega_{\mathcal A}\) and \(\omega_{\overline{\mathcal A}}\).

If \(\nu\) is a positive shape measure of mass \(N\), supported in a compact subset of the nonreal interior of \(\Omega_t\), this produces an even full circular root measure \(\sigma\) with

\[
\sigma(\mathbb T)=2N,\qquad d\sigma(\theta)=g(\theta)\,d\theta.
\tag{4}
\]

For \(N>0\), its density \(g\) is smooth, strictly positive, and even. Compact interior support and the analytic boundary give all derivative bounds needed below.

Define the original and transported potentials by

\[
\mathcal L_\nu(q)=
\int\bigl[
\log|j(q)-\mathcal A|
+\log|j(q)-\overline{\mathcal A}|
\bigr]\,d\nu(\mathcal A),
\]

\[
\mathcal L_\sigma(q)=
\int_{-\pi}^{\pi}
\log|j(q)-j(te^{i\theta})|\,d\sigma(\theta).
\tag{5}
\]

For a fixed \(x\notin\overline{\Omega_t}\), the function
\(\mathcal A\mapsto\log|x-\mathcal A|\) is harmonic in \(\Omega_t\). Harmonic measure therefore gives

\[
\log|x-\mathcal A|
=\int_{\Gamma_t}\log|x-\xi|\,d\omega_{\mathcal A}(\xi).
\tag{6}
\]

It follows that

\[
\boxed{\quad
\mathcal L_\sigma(q)=\mathcal L_\nu(q)
\qquad(0<|q|<t).
\quad}
\tag{7}
\]

Equality extends continuously to \(|q|=t\). There is no omitted analytic \(j\)-correction and no additive normalization constant in (7).

Let \(G_{\Omega_t}(x,\mathcal A)\) denote the positive Dirichlet Green function, normalized by
\(G_{\Omega_t}(x,\mathcal A)=-\log|x-\mathcal A|+O(1)\) near its pole. For \(x\in\Omega_t\),

\[
\int_{\Gamma_t}\log|x-\xi|\,d\omega_{\mathcal A}(\xi)
-\log|x-\mathcal A|
=G_{\Omega_t}(x,\mathcal A).
\tag{8}
\]

Set

\[
\mathcal G_\nu(x)=
\int\bigl[
G_{\Omega_t}(x,\mathcal A)
+G_{\Omega_t}(x,\overline{\mathcal A})
\bigr]\,d\nu(\mathcal A).
\tag{9}
\]

The exact outer formula is

\[
\boxed{\quad
\mathcal L_\sigma(q)-\mathcal L_\nu(q)
=\mathcal G_\nu(j(q))
\qquad(t<|q|<S).
\quad}
\tag{10}
\]

Equations (7) and (10) follow directly from the defining Dirichlet problem. They do not approximate \(j\) by its cusp pole.

## Complete primary phase

Put \(q=r^2\) and retain the exact odd-product decrement

\[
\mathcal B_r(\phi)=
\sum_{\substack{n\ge1\\n\ {\rm odd}}}
\log\frac{1+r^n}{|1+r^ne^{in\phi/2}|}.
\tag{11}
\]

For either shape measure of mass \(N\), its complete angular phase is

\[
\mathcal E(r,\phi)
=-(2+48N)\mathcal B_r(\phi)
+\mathcal L(qe^{i\phi})-\mathcal L(q).
\tag{12}
\]

This is the full-phase cancellation from [theta-background-field.md](theta-background-field.md), including the analytic root map. Since balayage preserves \(N\), (7) gives

\[
\mathcal E_\sigma(r,\phi)=\mathcal E_\nu(r,\phi)
\qquad(q\le t).
\tag{13}
\]

For \(t<q<S\), the exact difference is

\[
\boxed{
\mathcal E_\sigma(r,\phi)-\mathcal E_\nu(r,\phi)
=\mathcal G_\nu(j(qe^{i\phi}))
-\mathcal G_\nu(j(q)).
}
\tag{14}
\]

The positivity of a Green function does not determine the sign of this angular difference.

Indeed, take a single nonreal outer root \(w\) with \(t<|w|<S\), and set \(q=|w|\), \(\phi=\arg w\). The first term on the right of (14) is \(+\infty\), whereas the second is finite. The original root potential is \(-\infty\) at that point; its swept potential is finite. Thus there is no universal inequality \(\mathcal E_\sigma\le\mathcal E_\nu\) on the outer radial interval.

This is not solely an issue of extended values. Replace the root atom by a smooth conjugate distribution in a small disk about its root value. At the former pole, the Green potential grows like the logarithm of the reciprocal disk radius, while its value at the positive real reference point stays bounded. For sufficiently small fixed radius, the angular difference is finite and strictly positive on an open neighborhood. A universal pointwise dominance theorem therefore also fails for smooth outer sources.

An actual construction must estimate (14) together with the full old phase. The equality on \(q\le t\), or a favorable stationary change alone, does not establish the all-radius primary condition.

## Stationary normalization and jump

The exact stationary reward per conjugate pair is

\[
h_t(\mathcal A)
=2\operatorname{Re}\frac{t j'(t)}{j(t)-\mathcal A}-\kappa
=-\operatorname{Re}\frac{2t j'(t)}{\mathcal A-j(t)}-\kappa.
\tag{15}
\]

For a full even root measure \(\sigma\) of mass \(2N\), its physical reward is
\(\frac12\int h_t\,d\sigma\). Equivalently, away from a boundary support,

\[
\mathcal S(\sigma)
=t\frac{d}{dt}\mathcal L_\sigma(t)-\kappa N,
\tag{16}
\]

where the roots are held fixed during differentiation. This factor of one half is essential: \(\sigma\) counts both members of every pair.

Move the boundary roots inward to \(w=\rho t e^{i\theta}\), \(0<\rho<1\), retaining the same angular measure \(g(\theta)\,d\theta\). Call the resulting measure \(\sigma_\rho\).
The factorization (1) gives the exact identity

\[
h_t(j(w))
=\operatorname{Re}\frac{1+w/t}{1-w/t}
-H_t(w)-\kappa,
\qquad
H_t(w)=1-2\operatorname{Re}
\left[t\,\partial_q\log F(q,w)\right]_{q=t}.
\tag{17}
\]

The analytic factor \(H_t\) is continuous through \(|w|=t\). For \(w=\rho t e^{i\theta}\), the first term is the Poisson kernel \(P_\rho(\theta)\); for \(w=t\rho^{-1}e^{i\theta}\), it is \(-P_\rho(\theta)\).

Since \(P_\rho\,d\theta\) converges to \(2\pi\delta_0\), the two physical one-sided limits are

\[
\begin{aligned}
\mathcal S_{\rm inward}
&=\pi g(0)
-\frac12\int_{-\pi}^{\pi}
[H_t(te^{i\theta})+\kappa]g(\theta)\,d\theta,\\
\mathcal S_{\rm outward}
&=-\pi g(0)
-\frac12\int_{-\pi}^{\pi}
[H_t(te^{i\theta})+\kappa]g(\theta)\,d\theta.
\end{aligned}
\tag{18}
\]

By (7), the second limit equals the reward of the original exterior source: it is the radial derivative of the common potential approached from \(q<t\). Therefore

\[
\boxed{
\lim_{\rho\uparrow1}\mathcal S(\sigma_\rho)
=\mathcal S(\nu)+2\pi g(0).
}
\tag{19}
\]

The improvement is strict for a nonzero exterior measure. It retains the full \(j\)-stationary kernel. For a normalization check, a full uniform circle of mass \(2N\) has \(g(0)=N/\pi\); the jump is \(2N\). The individual limits in (18) have pole terms \(\pm N\), so no further factor of one half belongs in (19).

## Radial approximation and central cut

The uncut inward measures converge to the swept complete angular phase at every physical radius. This convergence can be controlled uniformly in the divided angular norm.

Let
\(m_n=\int\cos(n\theta)\,d\sigma(\theta)\).
Smoothness gives \(\sum n^2|m_n|<\infty\). The cusp part of the angular increment for a root circle of radius \(p\) is

\[
\sum_{n\ge1}\frac{m_n}{n}
\left[\min\!\left(\frac qp,\frac pq\right)\right]^n
(1-\cos n\phi).
\tag{20}
\]

The two radial factors for \(p=\rho t\) and \(p=t\) differ by at most \(n|\log\rho|\). Together with
\(1-\cos n\phi\le n^2(1-\cos\phi)\), this gives an angular error
\(O(|\log\rho|)(1-\cos\phi)\), uniformly across the root circle.
For \(q\le\rho t\), the same argument retains an extra factor \(q/(\rho t)\). Thus the error, divided by
\(D_{\sqrt q}(\phi)\), is \(O(1-\rho)\) uniformly on every fixed primary interval \(0<q\le q_{\max}<S\).

Here
\(D_r(\phi)=\log[(1+r)/|1+re^{i\phi/2}|]\) is the folded first-factor field.
The analytic root-map term obeys the same conclusion by its convergent bidisk series: radial differentiation in \(w\) and two angular derivatives in \(q\) are uniformly bounded, with an additional factor \(q\) at the cusp.
Consequently the limit just discussed is the full phase in (13)–(14), not a cusp-only substitute for it.

A fixed positive central cut is still needed for compact positive-width shapes. The order of limits matters. If one first deletes a fixed arc \(|\theta|<\varepsilon\) and only then sends \(\rho\uparrow1\), the Poisson contribution in (18) vanishes. That procedure loses the stationary jump.

Instead choose \(\rho<1\), and then a positive cut with

\[
\varepsilon=o(1-\rho)
\tag{21}
\]

along any limiting sequence of candidate families. Since \(g\) is bounded near zero and
\(P_\rho\le(1+\rho)/(1-\rho)\), the removed stationary contribution satisfies

\[
\left|\Delta\mathcal S_{\rm cut}\right|
=O\!\left(\frac{\varepsilon}{1-\rho}+\varepsilon\right)=o(1).
\tag{22}
\]

The analytic \(H_t\) and mass terms account for the \(O(\varepsilon)\) part. This preserves (19) in the indicated joint limit.

For each actual proposed multiplier, \(\rho\), \(\varepsilon\), its finite approximation, and all strength choices must be fixed before the large-charge limit. Equation (22) is stationary bookkeeping; it does not replace the necessary divided-angular cut estimate, outer Green comparison, complete vacuum inequalities, or real-phase interface.

## Reference-circle inversion price

The lack of a primal all-radius order does not prevent a dual comparison at the reference circle. The following identity isolates its full modular remainder.

Suppose \(K\) is a positive even angular price, normalized with \(dm=d\phi/(2\pi)\), and define

\[
J_k=\int(1-\cos k\phi)K(\phi)\,dm.
\tag{23}
\]

Write

\[
-\log F(q,w)=\sum_{k,l\ge1}b_{kl}q^kw^l,
\qquad b_{kl}\ge0,
\]

\[
\widetilde F(z)=F_{\rm dual}(z)
-2\sum_{k,l\ge1}b_{kl}t^{k+l}(J_k+k)z^l.
\tag{24}
\]

Here \(F_{\rm dual}\) is the analytic function associated with the conformal angular price, characterized by

\[
\int B_z(\phi)K(\phi)\,dm
=\operatorname{Re}\frac{1+z}{1-z}-1
-\operatorname{Re}F_{\rm dual}(z)
\qquad(|z|<1),
\tag{25}
\]

with \(B_z\) the paired cusp angular kernel. Assume the exact interior cap
\(\operatorname{Re}\widetilde F(z)\le M\) for \(|z|\le1\).
Let \(I(w)\) be the same price paired with the complete modular root increment.

For an outer root \(t<|w|\le S\), put

\[
\rho=\frac t{|w|},\qquad
\zeta=\frac t{\overline w},\qquad
w^\#=\frac{t^2}{\overline w}=t\zeta.
\tag{26}
\]

The cusp angular kernels agree under this inversion, while their stationary Poisson terms change sign. Exact substitution gives

\[
\begin{aligned}
I(w)-h_t(j(w))-\kappa+M
={}&2\operatorname{Re}\frac{1+\zeta}{1-\zeta}
+M-\operatorname{Re}\widetilde F(\zeta)\\
&+2\operatorname{Re}
\sum_{k,l\ge1}
b_{kl}t^k(w^l-(w^\#)^l)(J_k+k).
\end{aligned}
\tag{27}
\]

All analytic root-map terms remain in this formula.
Since \(w,w^\#\) have the same argument,

\[
|w^l-(w^\#)^l|
=|w|^l(1-\rho^{2l})
\le l(1-\rho^2)S^l.
\tag{28}
\]

Also
\(2\operatorname{Re}[(1+\zeta)/(1-\zeta)]
\ge(1-\rho^2)/2\).
Thus a sufficient exterior pricing condition is

\[
\boxed{
\sum_{k,l\ge1}l\,b_{kl}t^kS^l(J_k+k)\le\frac14.
}
\tag{29}
\]

For example, if \(K\le(26/25)K_m\), then
\(J_k\le(26/25)k^2\sqrt m\le(26/25)k^2\), because
\(\int(1-\cos\phi)K_m\,dm=\sqrt m\).
It suffices that

\[
\frac{51}{25}
\sum_{k,l\ge1}k^2l\,b_{kl}t^kS^l
\le\frac14.
\tag{30}
\]

The construction of the full modular price, its interior cap, and its exact coefficient bounds belong to the companion [full-modular-adjoint.md](full-modular-adjoint.md). Equations (27)–(30) supply the exterior extension mechanism on the stated small-nome disk. They do not extend the root parameter beyond that disk without an additional argument, nor do they replace the outer-radius primal defect (14).

## Scope

Exterior modular balayage preserves mass and every inner angular phase exactly, while its inward approximation gains the stationary jump \(2\pi g(0)\). The remaining outer angular defect is exactly (14). A general pointwise favorable sign is false, even for smooth sources.

The inversion price is a separate statement at the reference circle, conditional on a proved positive price and cap. Neither mechanism alone verifies a new physical multiplier, the complete vacuum null combination, or an improved spectral constant.
