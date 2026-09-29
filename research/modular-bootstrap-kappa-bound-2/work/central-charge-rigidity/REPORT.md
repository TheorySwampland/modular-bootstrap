# Central-charge rigidity audit

Date: 2026-09-29. The target is the exact spectrum in [the problem](../../input/problem.md). No OPE, rationality, differentiable family, or finite-dimensional chiral algebra assumption is added.

## Result

This route does not establish that the allowed central charges are rational, countable, or otherwise too sparse to meet the all-real-a quantifier. It also produces no continuous-central-charge target family. The [primary-source audit](literature.md) identifies no result that supplies either conclusion under the target assumptions.

Two exact statements clarify the obstruction a rigidity argument would need to overcome.

* Every target partition function at c>1 has **infinite holomorphic separation rank**. In particular, finite-character arithmetic cannot be imported merely from discreteness and integrality: a finite holomorphic factorization is incompatible with the stipulated vacuum and absence of nonvacuum chiral states.
* Central charge is fixed by the leading growth of the ordered primary energies, counted with multiplicity. Changing a requires a nonzero fractional change in their asymptotic scale. Bounded or sublinear energy motion cannot interpolate between different central charges, but unrestricted global rearrangement remains possible.

The [independent review](review.md) checks both arguments. Neither statement changes the current bound on κ.

## Infinite holomorphic rank

Write

\[
\chi_0(\tau)=\frac{e^{-\pi i a\tau}(1-e^{2\pi i\tau})}{\eta(\tau)},
\qquad a=(c-1)/12>0.
\]

**Proposition 1.** No finite-dimensional vector space of holomorphic functions on the upper half-plane that is invariant under modular precomposition contains \(\chi_0\).

For every integer n, modular invariance of such a space would put

\[
f_n(\tau)=\chi_0\!\left(-\frac1{\tau+n}\right)
\]

in the space. The eta transformation gives

\[
\eta(\tau)f_n(\tau)=e^{-\pi i n/12}H(\tau+n),
\qquad
H(z)=\frac{e^{\pi i a/z}-e^{\pi i(a-2)/z}}{\sqrt{-iz}}.
\]

The square root is the holomorphic branch on the upper half-plane. Along \(\tau=-n+iy\),

\[
H(iy)=y^{-1/2}e^{\pi a/y}(1-e^{-2\pi/y})\longrightarrow+\infty.
\]

Every \(H(\tau+m)\) with \(m\ne n\) stays bounded on the same approach, because its argument tends to the nonzero real number \(m-n\). Thus a finite linear relation among the \(f_n\), after multiplication by the common nonvanishing function \(\eta\), forces the coefficient of \(f_n\) to vanish. Repeating for every term proves linear independence. This contradicts finite dimension.

**Proposition 2.** A target partition function admits no representation

\[
\mathcal Z(\tau,w)=\sum_{j=1}^r f_j(\tau)g_j(w),\qquad r<\infty,
\]

with all \(f_j,g_j\) holomorphic on the upper half-plane. Here \(w=-\bar\tau\) on the physical locus, and \(\mathcal Z\) denotes the independently complexified partition function.

To justify this complexification, use

\[
\mathcal Z(\tau,w)=\chi_0(\tau)\chi_0(w)
+\sum_\alpha d_\alpha\chi_{h_\alpha}(\tau)\chi_{\bar h_\alpha}(w).
\]

On compact subsets of \(\mathbb H^2\), absolute and locally uniform convergence follow from the original all-temperature convergence, by bounding both imaginary parts below by their positive minimum. It is therefore holomorphic in both variables. The physical modular identities extend to

\[
\mathcal Z(S\tau,Sw)=\mathcal Z(\tau,w),
\qquad
\mathcal Z(\tau+1,w-1)=\mathcal Z(\tau,w).
\]

Uniqueness here follows from the identity theorem on the maximal totally real physical locus \(w=-\bar\tau\); equivalently one can locally use the independent complexifications of the real and imaginary parts of \(\tau\).

Let

\[
\mathscr V=\operatorname{span}\{\mathcal Z(\,\cdot\,,w):w\in\mathbb H\}.
\]

A finite separation-rank representation would make \(\mathscr V\) finite dimensional. The displayed modular identities make it invariant under precomposition by S and T: the right section parameter becomes \(Sw\) and \(w+1\), respectively.

The right vacuum projection is

\[
\lim_{t\to\infty}e^{-\pi ct/12}\mathcal Z(\tau,it)=\chi_0(\tau),
\]

uniformly for \(\tau\) in compact subsets. Indeed, \(e^{-\pi ct/12}\chi_0(it)\to1\), whereas a nonvacuum character obeys

\[
e^{-\pi ct/12}\chi_{\bar h}(it)
=e^{-2\pi t\bar h}\prod_{n=1}^{\infty}(1-e^{-2\pi tn})^{-1}.
\]

The pure condition supplies \(\bar h\ge a/2>0\). Factoring out the additional decay from any fixed \(t_0>0\) bounds the nonvacuum sum by a compact-dependent constant times \(e^{-\pi a(t-t_0)}\); the remaining sum at \(t_0\) is finite. A finite-dimensional subspace of the space of holomorphic functions is closed in the compact-open topology. Hence \(\chi_0\in\mathscr V\), contradicting Proposition 1.

The proof uses the unique complete Virasoro vacuum, a positive lower bound on every nonvacuum right weight, thermal convergence, and full modularity. Integral multiplicities are not needed for this proposition. It does not claim that irrational c is necessary: rational values of c also have infinite holomorphic rank in this target class.

This explains the precise failure of a proposed arithmetic shortcut. Rationality results for finite holomorphic character representations do not apply to the target's infinite character sum. Replacing Virasoro characters by finitely many extended characters does not evade Proposition 2, since the absence of nonvacuum chiral primaries prevents an enlarged vacuum character from absorbing the issue.

## Thermal determination of central charge

For a target spectrum with shifted gap b>0, let

\[
P_a(s)=\sum_\alpha d_\alpha e^{-2\pi s\widehat E_\alpha},
\qquad
Q_a(s)=e^{2\pi as}(1-e^{-2\pi s})^2.
\]

Reduced S invariance on the imaginary axis gives the exact relation

\[
P_a(s)=s^{-1}\bigl(Q_a(1/s)+P_a(1/s)\bigr)-Q_a(s).
\]

For any fixed \(s_0>0\), the gap bounds

\[
P_a(1/s)\le P_a(s_0)e^{-2\pi(1/s-s_0)b}
\]

once \(1/s\ge s_0\). Consequently,

\[
P_a(s)\sim s^{-1}e^{2\pi a/s}\qquad(s\downarrow0).
\tag{1}
\]

The leading coefficient and exponential scale follow from the unique vacuum. They are not additional regularity assumptions on the density of levels.

Define the counting function and ordered energies, with multiplicity, by

\[
N_a(E)=\sum_{\widehat E_\alpha\le E}d_\alpha,
\qquad
\widehat E_1\le\widehat E_2\le\cdots.
\]

**Proposition 3.** Every target spectrum satisfies

\[
\log N_a(E)\sim4\pi\sqrt{aE},
\qquad
\widehat E_n\sim\frac{(\log n)^2}{16\pi^2a}.
\tag{2}
\]

Here is a self-contained exponential Tauberian argument. Put \(t=2\pi s\), \(L(t)=P_a(t/(2\pi))\), and \(A=4\pi^2a\). Equation (1) implies

\[
\log L(t)=A/t+O(\log(1/t)).
\]

The upper bound \(N_a(E)\le e^{tE}L(t)\), with \(t=\sqrt{A/E}\), gives

\[
\limsup_{E\to\infty}\frac{\log N_a(E)}{\sqrt E}\le2\sqrt A.
\]

For the lower bound, normalize \(e^{-tE}\,dN_a(E)\) to a probability measure. Fix \(0<\delta<1\). Chernoff bounds using \(L(\alpha t)/L(t)\) with \(\alpha=(1+\delta)^{-1/2}\), and \(L(\beta t)/L(t)\) with \(\beta=(1-\delta)^{-1/2}\), show that its mass outside

\[
I_t=[(1-\delta)A/t^2,(1+\delta)A/t^2]
\]

is exponentially small as \(t\downarrow0\). The leading logarithms of these two tail bounds, multiplied by \(t/A\), are respectively

\[
2\sqrt{1+\delta}-2-\delta<0,
\qquad
2\sqrt{1-\delta}-2+\delta<0.
\]

Undoing the tilt on \(I_t\) yields

\[
N_a((1+\delta)A/t^2)
\ge e^{(1-\delta)A/t}L(t)(1-o(1)).
\]

Its logarithm is at least \((2-\delta)A/t+o(1/t)\). Letting \(\delta\downarrow0\) proves the matching lower coefficient. Inverting the monotone counting function proves the second statement in (2), including when some levels have large multiplicity.

For two target spectra at parameters a and a', this gives the exact comparison

\[
\frac{\widehat E_n(a')}{\widehat E_n(a)}\longrightarrow\frac{a}{a'}.
\tag{3}
\]

Thus a levelwise deformation with \(\widehat E_n(a')-\widehat E_n(a)=o(\widehat E_n(a))\), in the ordered multiplicity-counted labeling, can only relate equal a. A continuous-a construction may still move the high-energy spectrum by the required fractional amount; continuity at every fixed level does not imply the forbidden uniform sublinear estimate.

There is also a direct comparison for primary counting measures in the common shifted-energy/spin coordinates. If \(\mu_a-\mu_{a'}\) has finite total variation, then \(|P_a(s)-P_{a'}(s)|\) is bounded as \(s\downarrow0\). Equation (1) makes this impossible unless \(a=a'\). At equal a, the already proved [finite-total-variation modular rigidity](../convex-formulation/duality.md) further forces equality of the two measures. Changing central charge cannot be accomplished by retaining a tail and altering only finitely much total primary multiplicity.

## Scope

The all-real-a requirement asks for independently chosen spectra. It supplies neither a differentiable family nor a canonical matching of the levels at different a. Proposition 3 therefore constrains a proposed interpolation mechanism, not the set of central charges itself. Proposition 2 prevents an arithmetic proof from silently replacing this problem with a finite-character one.

An actual rigidity obstruction would need to control the infinite holomorphic rank and the order-E tail rearrangement that the target permits. Conversely, an exact continuous-a construction would need to supply that rearrangement while preserving integer spins, integer multiplicities, the complete vacuum, purity, and full crossing. None of the finite-character arguments or approximate constructions audited in the literature note meets those obligations.
