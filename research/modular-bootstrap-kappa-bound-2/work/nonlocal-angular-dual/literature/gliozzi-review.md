# Independent audit of the Gliozzi cutoff argument

Date: 2026-09-29. Reviewer: `upper_bound_audit/cold_pair/raw_review`. The unit's `ENTRY.md` and [precise spectral problem](../../../input/problem.md) were read in full. This audit uses the primary HTML versions of [Gliozzi, arXiv:2007.00684v3](https://arxiv.org/html/2007.00684v3) and [Gliozzi, arXiv:1908.00029v4](https://arxiv.org/html/1908.00029v4), accessed on the date above.

**Verdict: do not import the claimed universal no-go or a new κ bound.** The finite-support moment contradiction is correct. Its application to the complete spectrum requires a derivative-order-uniform truncation estimate that the stated Cardy argument does not supply. A direct saddle calculation exposes the missing uniformity. The earlier source also has an exact spin-dependent second-order identity whose replacement by a pure dimension moment needs additional control. These findings identify gaps in the derivation; they do not construct a modular counterexample or prove the claimed no-go false.

## Source claim and target

The 2020 paper uses large-central-charge alternating dimension moments, truncates them near four times its threshold, and applies a finite-support contradiction requiring more moment inequalities than retained dimension levels. Its Section 2 argues that the Cardy cutoff is independent of every finite derivative order. The earlier paper explicitly assumes that the number of retained levels is smaller than the number of controlled equations; its exact second-order sum rule also contains the squared spin. See [2007.00684v3, equations (5)–(18)](https://arxiv.org/html/2007.00684v3) and [1908.00029v4, equations (19)–(27)](https://arxiv.org/html/1908.00029v4).

For the audit write

\[
D=\Delta_+=a+\frac{1}{2\sqrt3\pi},\qquad
\beta=\sqrt3\pi,\qquad
t_\alpha=\frac{\Delta_\alpha-D}{D}.
\]

The task's exact gap is \(\Delta_1=(1+\kappa)a\). For every fixed positive κ and sufficiently large \(a\), this places all nonvacuum dimensions strictly above \(D\). Thus a valid theorem of the claimed strength would be directly consequential. But the target assumptions give local finiteness at each fixed central charge, not a uniform bound on the number of distinct dimensions below a cutoff proportional to central charge. They also allow spin of order central charge.

The audit below grants the favorable leading Cardy envelope. It does not need to challenge whether the source's sparseness hypotheses can be established in the target gap regime.

## The finite algebra is valid

Here is an independent proof that avoids any truncation or asymptotic assumption. Let \(t_1,\ldots,t_m>0\) be distinct and let \(w_i\) be arbitrary signed real weights. Set

\[
s_n=\sum_{i=1}^m w_i t_i^n.
\]

These moments cannot satisfy

\[
(-1)^{n+1}s_n>0,\qquad n=1,\ldots,m+1.
\]

Indeed, expand

\[
P(t)=t\prod_{i=1}^m(t-t_i)
=\sum_{n=1}^{m+1}c_n t^n.
\]

Every coefficient is nonzero and has sign \((-1)^{m+1-n}\). Hence all \(c_ns_n\) have the same nonzero sign, whereas

\[
\sum_{n=1}^{m+1}c_ns_n
=\sum_i w_iP(t_i)=0.
\]

This is the precise finite-support obstruction. Coincident dimension levels may first be merged by their net signed weight; zero net weights may be removed.

## The missing uniform estimate

Let \(m(D)\) count the retained distinct dimension levels. The application needs the signs of every moment through order \(m(D)+1\) at the same central charge. A result proved for each fixed \(n\) as \(D\to\infty\) does not imply that assertion.

There are two separate uniformity requirements: the large-\(D\) moment equation must retain its sign through those growing orders, and the discarded spectral tail must preserve all of those signs. Neither follows from convergence of every individual derivative series. Choosing \(D\) after a fixed order has been selected is insufficient when the necessary order itself depends on the spectrum at that \(D\).

A finite-moment construction makes the logical distinction concrete. For any fixed \(N\), choose any distinct positive nodes \(t_1<\cdots<t_N\), even inside a fixed compact positive interval. Define

\[
L_i(x)=\prod_{j\ne i}\frac{x-t_j}{t_i-t_j},\qquad
w_i=\frac{L_i(-1)}{t_i}.
\]

Polynomial interpolation gives

\[
\sum_{i=1}^Nw_it_i^n=(-1)^{n+1},
\qquad n=1,\ldots,N.
\]

The weights have alternating nonzero signs, so they can be separated into positive even-spin and negative odd-spin contributions at the algebraic level. This is not a modular spectrum and does not satisfy the problem's integrality requirement. Its purpose is precise: no fixed finite set of these alternating moments alone supplies the contradiction when the number of contributing levels is unconstrained.

## The high-order Cardy saddle

The following calculation is an independent diagnostic of the proposed truncation estimate. Put \(\Delta=D(1+y)\), with \(y>0\). Combining the leading entropy envelope with the Boltzmann and moment factors gives the exponential expression

\[
\Phi_n(y)
=\pi D\left[4\sqrt y-\sqrt3(1+y)\right]
+n\log y.
\]

The proposed cutoff \(\Delta=4D\) is \(y=3\). Direct evaluation gives

\[
\Phi_n(3)=n\log3,\qquad
\Phi_n'(3)=-\frac{\pi D}{\sqrt3}+\frac n3.
\]

The stationary point is unique because \(\Phi_n''(y)<0\), and it satisfies

\[
\sqrt{y_n}
=\frac{1+\sqrt{1+\sqrt3\,n/(\pi D)}}{\sqrt3}.
\]

It lies beyond the proposed cutoff whenever

\[
n>\sqrt3\pi D.
\]

For \(n\gg D\), the characteristic dimension grows proportionally to \(n\), rather than remaining of order \(D\) with an order-independent constant. Thus even the favorable Cardy envelope cannot establish the claimed cutoff uniformly in derivative order. This statement does not assert that the actual parity-signed spectral tail saturates the envelope; it establishes that the stated absolute-growth estimate cannot make the required inference.

There is also a boundary issue even at fixed order. For \(\Delta=4D+s\), with bounded positive \(s\),

\[
\Phi_n\left(3+\frac sD\right)
=n\log3-\frac{\pi s}{\sqrt3}
+O\!\left(\frac{s^2+ns}{D}\right).
\]

Consequently, being strictly above \(4D\) does not by itself give exponential suppression in \(D\). Prefactors and spectral averaging would be needed to quantify this boundary layer. Moving the cutoff to \((4+\eta)D\), with fixed \(\eta>0\), repairs exponential suppression for each fixed \(n\), but leaves the growing-order problem intact. The same moment factor also prevents promoting a fixed-order small tail to a bound uniform through arbitrary finite orders.

## The spin term is a second missing control

Let \(v=1+e^{-\beta}\), \(u=2e^{-\beta}\), and introduce the actual signed sums

\[
M_0=\sum_\alpha(-1)^{J_\alpha}d_\alpha e^{-\beta\Delta_\alpha},
\qquad
S_J=\sum_\alpha(-1)^{J_\alpha}d_\alpha e^{-\beta\Delta_\alpha}J_\alpha^2,
\]

\[
M_2=\sum_\alpha(-1)^{J_\alpha}d_\alpha e^{-\beta\Delta_\alpha}
\left(\frac{\Delta_\alpha-D}{D}\right)^2.
\]

Dividing the earlier source's exact second-order identity by \(D^2\) gives

\[
M_2+\frac{S_J}{D^2}
-\frac{M_0}{6\pi^2D^2}
=-v^2+\frac{2uv}{D}+O(D^{-2}).
\]

Accordingly, the pure moment conclusion \(M_2=-v^2+O(D^{-1})\) requires control of the omitted combination, specifically

\[
S_J-\frac{M_0}{6\pi^2}=O(D).
\]

Such control is not supplied by pointwise purity, integer spin, or absolute convergence at each fixed central charge. Purity permits \(|J|\) of order \(D\), and a termwise small-spin approximation would not by itself justify interchanging the large-central-charge limit with the infinite signed sum. No uniform estimate of this omitted spin moment is established in the cited passage. Even if that issue were repaired, the independent growing-order truncation problem would remain.

## What remains usable

The finite-support algebraic lemma is rigorous and reusable. It would apply to a spectrum once one independently proved a common truncation whose number of effective positive nodes is smaller than the number of simultaneously controlled alternating moment signs. For example, a uniformly bounded effective support together with the required uniform sign estimates would suffice. Those are additional hypotheses, not consequences established here for the full target spectrum.

The same nonuniformity also prevents importing multiplicity or spin-ordering conclusions obtained by inverting a growing truncated moment system; moreover, a Vandermonde inverse needs conditioning control before a componentwise asymptotic remainder can be retained after inversion.

No new universal bound, value of κ, or endpoint-attainability statement follows from this source audit. The finite-support result is retained as a conditional tool. The universal no-go must remain unverified for the task's full real-central-charge and complete-spectrum quantifiers.

As a supplementary implementation check, `uv run --with sympy python` verified the stationary-point equation and the cutoff derivative exactly, and checked the interpolation moments and alternating weight signs at one rational-node example for each support size one through eight. These finite checks passed; the displayed algebra establishes the stated formulas without a numerical approximation.

The independent `nonlocal_literature` investigator read this full audit and checked the polynomial signs, interpolation construction, Cardy saddle and boundary expansion, and the omitted spin combination against the exact source equation. That review passed with no mathematical correction required. In particular, this audit requires no example of a modular family with many retained levels; the absence of the needed uniform bound in the argument is the relevant logical issue.
