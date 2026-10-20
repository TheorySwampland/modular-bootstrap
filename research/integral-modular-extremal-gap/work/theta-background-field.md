# Exact theta background field

Date: 2026-10-21. Status: an exact simplification of the complete angular phase and a whole-radius comparison theorem. The primary criterion below can replace the earlier sufficient bound on the shape factor alone. Numerical feasibility and the other physical interfaces must still be supplied by an actual measure.

The [entry](../ENTRY.md) was read in full. No older certificate is rerun. The preceding [half-angle compensation](half-angle-compensation.md) remains valid; this note identifies a loss in its sufficient estimate and removes it at the level of the full phase.

## Complete angular phase

Use the elliptic nome \(r=e^{-\pi K(1-z)/K(z)}\), put \(q=r^2\), and write \(s=z(1-z)\). The exact product identity is

\[
s=16r\prod_{n\ge1}(1+r^{2n-1})^{-24}.
\tag{1}
\]

For example, this follows from
\(s^2=256D(r^2)/\vartheta_3(r)^{24}\) and the product for \(\vartheta_3\), with the branch fixed at the cusp. Let \(\nu\) be a positive shape measure of mass \(N\), represented by conjugate root pairs \(\mathcal A=j(w)\), \(\overline{\mathcal A}=j(\bar w)\). Its phase is

\[
\Psi_{\mu,\nu}(z)
=-\left(\frac1{12}+2N\right)\log s
+\int\log[(j(z)-\mathcal A)(j(z)-\overline{\mathcal A})]\,d\nu
-2\pi(\mu-1/12)t(z)+\text{constant}.
\tag{2}
\]

All angular statements below concern its real part, so the choice of continuous logarithm away from zeros does not affect them.

Write

\[
j(q)-j(w)=\frac{w-q}{qw}F(q,w),
\quad
F(q,w)
=1-qw\sum_{n\ge1}c_n\sum_{k=0}^{n-1}q^kw^{n-1-k}.
\tag{3}
\]

For roots \(w=pe^{i\theta}\) on one circle, let \(\sigma\) denote the symmetric circular measure of full mass \(2N\), and set

\[
U(\phi)=\int\log|e^{i\phi}-e^{i\theta}|\,d\sigma(\theta),
\qquad
\mathcal R_\nu(q)
=\int[\log F(q,w)+\log F(q,\bar w)]\,d\nu.
\tag{4}
\]

Assume \(F\) is zero-free on the relevant primary disk, as is ensured by the positive-series small-nome bounds used below. Its analytic logarithm is normalized to zero at \(q=0\).

On a horizontal nome contour put \(q=r^2e^{i\phi}\), and define
\(\xi=\min(r^2/p,p/r^2)\). In the following formula \(\Psi\) is viewed as a function of the nome through the elliptic lambda map. The exact real angular increment of (2) is

\[
\begin{aligned}
\mathcal E_\nu(r,\phi)
:={}&\operatorname{Re}\Psi_{\mu,\nu}(r^2e^{i\phi})
-\Psi_{\mu,\nu}(r^2)\\
={}&-(2+48N)
\sum_{n\ge1}
\log\frac{1+r^{2n-1}}
{|1+r^{2n-1}e^{i(2n-1)\phi/2}|}\\
&+P_\xi U(\phi)-P_\xi U(0)
+\operatorname{Re}[\mathcal R_\nu(r^2e^{i\phi})-\mathcal R_\nu(r^2)].
\end{aligned}
\tag{5}
\]

Here \(P_\xi\) is normalized circular Poisson convolution. The term containing \(\mu\) has constant real part along this contour. The radial logarithms in (3) also cancel in the angular difference. The identity at the root circle is understood through the continuous logarithmic potential; extended value \(-\infty\) is allowed at atoms.

In particular, there is no separate discriminant correction in (5). In the alternative factorization using \(W_{\mathcal A}(q)\), the \(+2N\log(D(q)/q)\) inside the shape factor cancels the base term \(-2N\log(D(q)/q)\) exactly. Bounding the latter by zero before treating the former loses this cancellation. The earlier construction compensated the resulting \(48N\) first harmonic and bounded its higher harmonics; all of those discriminant costs disappear from (5). The coefficient \(2+48N\) of the odd product is retained.

## Exact first-factor field

For \(0<a<1\), define the even periodic function

\[
D_a(\phi)
=\log\frac{1+a}{|1+ae^{i\phi/2}|}
=-\frac12\log[1-2A_aC(\phi)],
\quad
A_a=\frac a{(1+a)^2},
\quad
C(\phi)=1-\cos(\phi/2),
\tag{6}
\]

on \(-\pi\le\phi\le\pi\), followed by periodic continuation. The first term of the sum in (5), on this folded interval, is exactly \(D_r\). Thus replacing \(D_r\) by its lower bound \(A_rC\) is unnecessary.

The useful comparison is

\[
\boxed{
P_\xi D_a(\phi)-P_\xi D_a(0)
\le D_{a\sqrt\xi}(\phi),
\qquad 0\le\xi\le1,\quad |\phi|\le\pi.
}
\tag{7}
\]

This is a radial comparison of the exact field, not a small-\(a\) expansion.

To prove it, use the principal square root and put

\[
H_a(z)=\log|1+a\sqrt z|.
\]

It extends continuously across the negative real cut. Away from the cut it is harmonic. On \(z=-t\), \(0<t<1\), its upward minus downward normal derivative is

\[
\frac a{\sqrt t(1+a^2t)}>0.
\tag{8}
\]

There is no atom at zero, since the flux through a radius-\(\epsilon\) circle is \(O(\sqrt\epsilon)\). Thus \(H_a\) is subharmonic in the unit disk, with its Riesz measure supported on the negative radius:

\[
d\lambda_a(-t)=\frac a{2\pi\sqrt t(1+a^2t)}\,dt.
\]

If \(\widehat H_a\) is the harmonic extension of its boundary values, Green's formula gives

\[
\widehat H_a(z)-H_a(z)
=\int_0^1
\log\left|\frac{1+tz}{z+t}\right|
\frac a{2\pi\sqrt t(1+a^2t)}\,dt.
\tag{9}
\]

For \(z=\xi e^{i\phi}\), each Green kernel is minimized at \(\phi=0\). Indeed, its derivative with respect to \(c=\cos\phi\) has the sign of
\(-(1-\xi^2)(1-t^2)\). The right side of (9) therefore has its angular minimum at zero. Since \(D_a=\log(1+a)-H_a\) on the unit circle, subtracting the values of (9) at \(\xi e^{i\phi}\) and \(\xi\) proves (7). Boundary values follow by continuity.

Also,

\[
\partial_aD_a(\phi)
=\frac{(1-\cos(\phi/2))(1-a)}
{(1+a)[1+2a\cos(\phi/2)+a^2]}\ge0
\quad(0<a<1).
\tag{10}
\]

Consequently, with \(a=\sqrt p\), (7) implies

\[
P_\xi D_a(\phi)-P_\xi D_a(0)
\le
\begin{cases}
D_r(\phi),&r\le a,\\
D_{p/r}(\phi)\le D_r(\phi),&a\le r<1.
\end{cases}
\tag{11}
\]

This supplies the entire inner disk and outer radial interval from the same boundary field.

## Root-map feedback

Because the root measure is symmetric, the coefficients in

\[
\mathcal R_\nu(q)=-\sum_{k\ge1}a_kq^k
\tag{12}
\]

are real. They depend linearly on \(\nu\) and need not all be positive. Consider a positive equilibrium measure whose external field is

\[
V(\phi)
=Q D_a(\phi)
-\sum_{k\ge1}a_kp^k(1-\cos k\phi),
\qquad Q>0.
\tag{13}
\]

The coefficients in (13) are those of the measure itself. This is a linear self-consistency equation once the support arc and \(Q\) are fixed.

Suppose its deficit \(U(0)+V-U\) is even and increasing on \([0,\pi]\). This holds for the usual one-arc equilibrium when the associated line field is convex; positivity, convexity, and the required norm bounds must be proved for the chosen solution. The Poisson comparison then gives

\[
P_\xi U(\phi)-P_\xi U(0)
\le P_\xi V(\phi)-P_\xi V(0).
\tag{14}
\]

For every inner radius \(r^2\le p\), the \(k\)-th term in (13) is multiplied by \(\xi^k=(r^2/p)^k\). It cancels the \(k\)-th angular increment of (12) exactly. Equations (7) and (14) therefore imply

\[
P_\xi U(\phi)-P_\xi U(0)
+\operatorname{Re}[\mathcal R_\nu(r^2e^{i\phi})-\mathcal R_\nu(r^2)]
\le QD_r(\phi)
\qquad(r\le a).
\tag{15}
\]

All root-map harmonics are canceled simultaneously; no truncation is implicit in this statement.

For the outer interval \(a\le r\le R<1\), put \(y=p/r\). The remaining feedback is

\[
\sum_{k\ge1}a_k(r^{2k}-y^{2k})(1-\cos k\phi).
\tag{16}
\]

Two elementary estimates control it:

\[
D_r(\phi)-D_y(\phi)
\ge C(\phi)(r-y)\frac{1-R}{(1+R)^3},
\tag{17}
\]

\[
\begin{aligned}
|\text{(16)}|
&\le4C(\phi)\sum_{k\ge1}k^2|a_k|(r^{2k}-y^{2k})\\
&\le\frac{8C(\phi)(r-y)}R
\sum_{k\ge1}k^3|a_k|R^{2k}.
\end{aligned}
\tag{18}
\]

Equation (17) follows by integrating (10). In (18), use \(1-\cos k\phi\le4k^2C(\phi)\) and the mean-value bound \(r^{2k}-y^{2k}\le2kR^{2k-1}(r-y)\).

Hence the single sufficient inequality

\[
\boxed{
\frac8R\sum_{k\ge1}k^3|a_k|R^{2k}
\le Q\frac{1-R}{(1+R)^3}
}
\tag{19}
\]

absorbs all of (16) into \(Q(D_r-D_y)\). Combining (11), (14), and (19) extends (15) to every \(0<r\le R\).

Every term of the odd-product sum in (5) is nonnegative. Thus a positive self-consistent equilibrium satisfying (19) and

\[
\delta_{\rm p}:=2+48N-Q>0
\tag{20}
\]

obeys the exact whole-primary estimate

\[
\boxed{
\mathcal E_\nu(r,\phi)
\le-\delta_{\rm p}D_r(\phi)
\le-\delta_{\rm p}\frac r{(1+r)^2}
(1-\cos(\phi/2)),
\qquad 0<r\le R,\quad |\phi|\le\pi.
}
\tag{21}
\]

There is no separate discriminant cost or root-map remainder cost in (20). Condition (19) is still a substantive requirement; canceling at the root circle alone would not establish (21).

The remaining angles on the full contour also satisfy the corresponding estimate. Reflection across \(\phi=\pi\) conjugates the \(q\)-dependent root contribution, leaving its real increment unchanged, whereas the actual first odd-factor decrement is at least its folded value. Every higher odd-factor decrement remains nonnegative. Therefore the same strict damping holds without discarding any angular portion.

## Positive cut and finite transfer

The uncut arc reaches a real root and is not itself a compact positive-width shape family. A fixed positive central cut is still required before invoking the finite-measure theorem.

If the density is even and decreases away from zero, deleting the central arc can only decrease the cusp potential's angular increment. Removing mass \(dN\) decreases the odd-product coefficient in (5) by \(48\,dN\). The deleted root-map term has an absolute coefficient majorant proportional to \(dN\). Reapply the first-factor bound to the retained measure, leaving its higher odd factors nonpositive. If \(A_2(S)\) bounds the second coefficient moment per unit shape mass at \(S=R^2\), the resulting loss in the sufficient estimate is at most

\[
dN\left[48+\frac{4A_2(R^2)}{A_R}\right]D_r(\phi),
\qquad A_R=\frac R{(1+R)^2}.
\tag{22}
\]

Here positivity of the majorant coefficients makes \(A_2(r^2)/A_r\) increase with \(r\). Thus a sufficiently small fixed cut preserves any strict margin in (20). This argument uses the proved monotonicity of the density; positivity alone would not justify its favorable cusp sign.

Vacuum stationarity is linear in the overall strength \(Q\). If its uncut reward is positive, the exact strength required after cutting converges to its uncut value. The primary margin, the outer condition (19), and any strict vacuum and real-phase inequalities then persist. A quantitative implementation may instead bound the removed stationary reward explicitly.

The remaining finite approximation applies to the complete divided phase, rather than to the old shape-only cost \(G-48N\). Its dependence on the measure is affine, including the \(48N\) part of (5). On a compact positive-width shape rectangle it is jointly upper semicontinuous; complex zeros have value \(-\infty\), and the divided angular endpoint has its usual continuous limit. At the cusp, (1) gives a uniform negative leading term. The argument in [upper-measure.md](upper-measure.md#angular-approximation-lemma) consequently preserves a fixed fraction of (21) under sufficiently fine finite positive rational approximation and sufficiently small independent strength perturbations.

This gives the following direct-phase version of the [replacement theorem](real-phase-relaxation.md#replacement-theorem). Keep its vacuum stationarity, strict complete-vacuum angular damping, negative-vacuum envelope, scalar negative-primary inequality, and HMR mixing hypotheses. Replace the old sufficient primary inequality on \(G-48N\) by a strict bound of the form (21) on a radial interval containing the reflected primary nome. Its conclusion is unchanged.

Indeed, the low-primary proof uses the primary angular condition only to obtain strict saddle damping and \(M'(z)<0\). Both follow from (21). The negative real-primary term is then controlled by the same scalar envelope. The endpoint layer uses smaller cusp nomes and the same one-sided bound; its three-strength cycle remains \(12N\eta\log2+O(\eta^2)>0\). The entire unbounded high-primary range uses the exact two-channel complementary real formula, with \(C_0+C_1=2\), and does not require an angular estimate at larger nomes. The complete vacuum retains \(F_0-2F_1+F_2\). Finally, all finite multipliers, strength scales, and contours are fixed before the large-charge limit and the accepted swapping theorem.

These statements remove a sufficient-estimate loss and provide a systematic full-field interface. They do not by themselves solve its stationary and vacuum budgets, characterize all admissible HMR multipliers, or determine the sharp spectral constant.

The companion [full-modular-equilibrium.md](full-modular-equilibrium.md) supplies the analytic fixed-point construction and one complete directed instance, including the stationary, vacuum, real-phase, and finite-transfer conditions. Its sole new computation proves \(\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<0.11631552\) under the retained HMR premise.
