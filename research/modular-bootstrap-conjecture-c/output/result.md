# Conjecture C: earlier reviewed progress

Historical record: 13 September 2026, through the conditional integer-construction batch of the forty-second continuation. The subsequent [counterexample result](counterexample.md) and [full discrete construction](../work/discrete-counterexample.md) close the task by disproving Conjecture C. The partial results and statements of unresolved status below retain their earlier scope; they are not the current status of the exploration. The statements distinguish existing literature from deductions proved and independently reviewed here; no novelty claim is made.

## Target and applicable baseline

The [authoritative definition](../input/source/notes/conjectures/conjectures.tex) fixes \(c_L=c_R=c>1\), a unique vacuum, no nonidentity chiral primary, discrete primary pairs, positive integer multiplicities, thermal convergence, and exact modular invariance on the whole upper half-plane. The gap includes every spin. The target is

\[
\limsup_{c\to\infty}\frac{G_{\mathrm{torus}}(c)}c\le\frac1{12}.
\]

The strongest applicable published asymptotic upper bound verified in this source search is \(0.1176008\ldots\), from [Hartman–Mazáč–Rastelli, arXiv:1905.01319v2, Section 7.3](https://arxiv.org/html/1905.01319v2#S7.SS3). Its functional applies to the larger positive thermal class and therefore to every spectrum in this unit. The [source audit](../work/source-audit.md) verifies this transfer and identifies unresolved assumptions in stronger inspected claims; it does not certify an exhaustive search or independently reprove the HMR construction.

## Quantitative necessary condition for a counterexample

Fix \(\varepsilon>0\) and suppose a sequence has gap at least \((1/12+\varepsilon)c\). Put

\[
a=\frac{c-1}{12},\quad b=\frac1{4\pi},\quad
r=e^{-2\pi},\quad
A_c=(a+b)(1-r)^2+2r(1-r).
\]

An exact derivative of thermal crossing gives

\[
\sum_\alpha d_\alpha e^{-2\pi\Delta_\alpha}
(\Delta_\alpha-a-b)=A_c.
\]

Consequently, for any lower gap bound \(g>a+b\),

\[
\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}
\le \frac{A_c}{g-a-b}e^{-2\pi(y-1)g},
\qquad y\ge1.
\]

This proves exponential primary vacuum dominance at each fixed \(y>1\), uniformly in real angular potential, and

\[
\log Z(iy,-iy)=\frac{\pi c}{6}\max(y,1/y)+O_\varepsilon(1).
\]

The logarithmic remainder is uniformly bounded for all \(y>0\) at sufficiently large \(c\). Thus the hypothetical violating gap itself supplies nonrotating thermal sparsity.

This control does not extend directly to the elliptic point. At height \(y_0=\sqrt3/2\), the absolute primary mass relative to the elliptic vacuum grows with exponential rate

\[
\frac{\pi}{12\sqrt3}\,c.
\]

The signed sum contains \((-1)^J\). An error bound on each term cannot be promoted to a small error on the whole equation without controlling this exponentially large absolute mass.

There is nevertheless an exact tail estimate. For each prescribed \(N(c)=o(c)\) and any fixed \(\delta>0\), moments with factors \((\Delta/c)^n\) or \(((\Delta-a)/a)^n\), \(n\le N(c)\), have an exponentially small absolute tail above \((1/3+\delta)c\). Its exponent is bounded by

\[
\Phi_{y_0}(L)=\frac\pi3\sqrt{12L-1}-2\pi y_0L<0,
\qquad L>1/3.
\]

At \(L=1/3\), this estimate supplies no strictly negative exponential rate. It also supplies no control through orders comparable to an unknown number of retained levels. The complete proof, quantifiers, and independent-review corrections are in [thermal-control.md](../work/thermal-control.md).

A bounded [self-dual zero test](../work/research-log.md#thirty-first-continuation-self-dual-zero-test) gives a conditional transition law. If every shifted energy satisfies \(E\ge\kappa a\), \(\kappa>0\) fixed, then the canonical primary measure \(v_1^{-1}\sum d_\alpha e^{-2\pi\Delta_\alpha}\delta_{E_\alpha/a}\) converges to \(\delta_1\), and

\[
\frac{F_a(1+z/(2\pi a))}{v_1e^{2\pi a}}\longrightarrow2\cosh z
\]

locally uniformly in complex \(z\). Each fixed-index zero therefore has \(y_{a,k}=1+i(k+1/2)/(2a)+o(a^{-1})\), and exact thermal crossing places it on \(|y|=1\) for large \(a\). These are complex thermal continuations, not physical conjugate torus parameters. The forced primary mass is at \(\Delta\approx2a\), compatible with a near-C violation. A finite positive integer model reproduces the local pattern while failing S crossing. The direct vacuum-dominance argument does not supply zero-freeness; an additional complete-class restriction would be needed to turn the forced zeros into a contradiction. No admissible sequence or gap exclusion follows here.

## Rotating control under a violating gap

The [rotating investigation](../work/rotating-route.md) extends vacuum control to independent positive left and right temperatures. For fixed \(\varepsilon>0\), choose

\[
0<U<\tfrac12\log(1+24\varepsilon),\qquad
y_L=e^{s+u},\quad y_R=e^{s-u},\quad |u|\leq U.
\]

Let \(\mathcal Z(z,w)\) be the normally convergent holomorphic two-character extension of the original spectrum, and use \(F=(y_Ly_R)^{1/4}\eta(iy_L)\eta(iy_R)\mathcal Z(iy_L,iy_R)\). Under the hypothetical gap \(g\geq(1/12+\varepsilon)c\), this reduced partition function satisfies, uniformly for sufficiently large \(c\),

\[
F(s,u)=V(|s|,u)[1+r(s,u)],\qquad
0\leq r(s,u)\leq C_{\varepsilon,U}
e^{-2\pi g e^{-|u|}(e^{|s|}-1)},
\]

where

\[
V(s,u)=e^{s/2+2\pi a e^s\cosh u}
\prod_{\sigma=\pm1}(1-e^{-2\pi e^{s+\sigma u}}).
\]

At \(s=0\) this gives a bounded ratio; on \(|s|\geq s_0>0\) it gives uniform exponential vacuum dominance. The region includes mixed temperatures, with one of \(y_L,y_R\) below one. At negative \(s\), the formula uses the vacuum at the \(S\)-transformed point. No parity or positive uniform twist gap is assumed.

The proof extends physical \(S\) crossing to the convergent two-variable character series and uses an auxiliary parity average. The gap and \(|J|<\Delta\) give the effective-energy lower bound

\[
(\Delta-a)\cosh u\pm J\sinh u
\geq g e^{-U}-a\cosh U
\geq \frac{e^{-U}(1+24\varepsilon-e^{2U})}{24}\,c.
\]

The first normal derivative then bounds the mass ratio. Modular \(S\) at the locus equates the original and averaged masses, and termwise positivity propagates the estimate. The exact odd derivative actions are \(\tfrac12\sum_{\sigma=\pm1}e^{-t_\sigma}P_n(t_\sigma)\), with \(t_\sigma=2\pi[(\Delta-a)\cosh u+\sigma J\sinh u]\), \(P_0=1\), and \(P_{n+1}=(1/2-t)P_n+tP_n'\). Finite signed rapidity integrals of these actions obey exact crossing with no spin cutoff.

This supplies a quantitatively controlled family to test at derivative order proportional to \(c\), not a separating functional. The note distinguishes this gap-dependent deduction from the published \(SP\) locus and audits the extra twist and limit assumptions in inspected lightcone results. In particular, fixed-theory large-spin estimates and a theorem requiring \(J\gg c^3\) do not locate the state needed at \(J=O(c)\).

The lead's [entropy extension](../work/rotating-route.md#spin-dependent-count-from-the-rotating-bound) obtains a uniform window count at spin proportional to \(c\) in a restricted heavy region. If \(x=h/c,\bar x=\bar h/c\), set \(e=x+\bar x-1/12\), \(j=x-\bar x\). For

\[
e>|j|,\qquad \sqrt{e^2-j^2}\geq\frac1{12},
\qquad \left|\operatorname{arctanh}\frac je\right|<2U,
\]

the multiplicity-weighted count in a chiral window of width \(\delta c\) about \((cx,c\bar x)\) has entropy per \(c\)

\[
\mathcal S(e,j)=\frac{\pi}{\sqrt3}
\left(\sqrt{e+j}+\sqrt{e-j}\right),
\]

when \(c\) tends to infinity first and then \(\delta\downarrow0\). Both iterated upper and lower limits agree. In the interior, the primary canonical measure concentrates exponentially at \(x=(1+y_L^{-2})/24,\bar x=(1+y_R^{-2})/24\). The proof uses neighboring real-temperature values and Chernoff bounds, without differentiating an asymptotic error. The boundary count follows separately from the fixed-locus upper bound and nearby interior windows; no boundary canonical concentration is claimed.

The same locus bound gives \(d_\alpha\leq C_{\varepsilon,U}\exp[2\pi\min_{|v|\leq U}(\Delta_\alpha\cosh v+J_\alpha\sinh v)]\). Its exponent is \(4\pi\sqrt{h_\alpha\bar h_\alpha}\) when \(|J_\alpha|/\Delta_\alpha\leq\tanh U\), with a different endpoint value outside that cone. It does not give the low-twist sparsity condition everywhere. The forced window centers all have \(\Delta/c\geq1/6\), so the shrinking-window limit does not reach the region required for C or give a count at each individual integer spin.

The [individual spin theorem](../work/spin-sector-integer-route.md) strengthens this to a thermal law at each integer spin in a smaller domain. Put \(t_L=y+b,\ t_R=y-b,\ p=t_Lt_R,\ u=\tfrac12\log(t_L/t_R)\), and restrict \((y,b)\) to a fixed compact subset of

\[
y>0,\quad |b|<y,\quad p<3/4,\quad |u|<U.
\]

For each integer \(J\) whose unique tilt obeys

\[
\frac Ja=\frac12(t_L^{-2}-t_R^{-2}),
\]

the raw primary mass \(M_J(y)=\sum_{J_\alpha=J}d_\alpha e^{-2\pi y\Delta_\alpha}\) satisfies uniformly

\[
M_J(y)=
\frac{(1-e^{-2\pi/t_L})(1-e^{-2\pi/t_R})}
{\sqrt p\,\sqrt{a(t_L^{-3}+t_R^{-3})}}\,
\exp\!\left[
\pi a(t_L^{-1}+t_R^{-1}-2y)+2\pi bJ
\right]\left[1+O(a^{-1})\right].
\]

An exact periodic contour shift, full complex \(S\) crossing and the rotating bound give uniform Gaussian angular decay on the entire period. The condition \(p<3/4\) is what controls the far angular region. The local saddle retains the full vacuum null factor. No parity assumption, twist gap or formal extraction of a Fourier coefficient is used.

At fixed \(J/a\), neighboring temperatures then give exponential conditional concentration of \(\Delta/a\) at \(D_*=1+\tfrac12(t_L^{-2}+t_R^{-2})\). The multiplicity-weighted count at that exact spin in a window \(|\Delta/a-D_*|<\delta\) has logarithm divided by \(a\) within \(2\pi y\delta+O_\delta(\log a/a)\) of \(2\pi(t_L^{-1}+t_R^{-1})\). Since \(D_*>7/3\), these forced individual-spin windows have limiting dimension ratio above \(7/36\), beyond the region needed for C. This law already holds for positive real multiplicities; its integer-test consequences are recorded below.

The [extreme-spin theorem](../work/exterior-transition-route.md) treats a different, noncompact tilted regime under the same hypothetical violating gap. Fix \(y\) in a compact subinterval of \((0,1/2)\), take \(t_L=\tau\), \(t_R=2y-\tau\), and solve the preceding saddle equation for \(J>0\). For all sufficiently small \(\tau\), the same mass formula holds with relative error \(O_Y(\tau/a)+O_{\varepsilon,Y}(e^{-\kappa a})\), uniformly at every rate \(\tau\to0\), including rates faster than exponential in \(a\). Interchanging the two chiral temperatures gives the same leading law for negative spin, without assuming parity. Here \(\tau\sim\sqrt{a/(2|J|)}\), and the actual angular width is \([a(\tau^{-3}+(2y-\tau)^{-3})]^{-1/2}\). A full-period bound absorbs the hot transformed channel even after division by this shrinking width; no positive infimum twist gap is assumed.

With \(A_J(y)=e^{2\pi y|J|}M_J(y)\), the prefactor is essential to the uniform normalization

\[
\log\!\left[\sqrt{|J|}\,e^{-2\pi\sqrt{2a|J|}}A_J(y)\right]
=\pi a\left(\frac1{2y}-2y\right)+O_Y(a\tau+1).
\]

Neighboring temperatures therefore imply exponential conditional concentration

\[
\frac{\Delta-|J|}{a}\longrightarrow1+\frac1{4y^2},
\qquad a\to\infty,\quad |J|/a\to\infty.
\]

Every such integer-spin sector is eventually nonempty. Taking these limits before \(y\uparrow1/2\) gives \(\limsup(\Delta_{\min}(J)-|J|)/a\leq2\). The forced dimensions satisfy \(\Delta\geq|J|\gg c\), so this does not bound the all-spin primary gap at the required scale. Also \(\log A_J(y)/\sqrt{a|J|}\to2\pi\sqrt2\): these sectors retain large masses, and the previously tested integer corrections retain the stated small relative upper envelopes. No contradiction follows from these estimates. No extension beyond the controlled exterior fugacity disc is proved. For each fixed \(c\), dominated convergence gives a separate relative \(o(1)\) version as \(|J|\to\infty\) without the violating-gap assumption; its onset and rate need not be uniform in \(c\).

The [rotating functional investigation](../work/rotating-functional-route.md) then tests explicit analytic families. The change \(w=\tanh(s/2)\) and an even multiplier turn the odd derivative span into kernels \(\tfrac12\sum_\sigma e^{-t_\sigma}L_n^{(0)}(2t_\sigma)\), \(n\) odd. For any common polynomial \(P\) integrated against a compact signed rapidity measure \(\mu\), global primary positivity forces its leading coefficient times the even part of \(\mu\) to be a nonnegative measure. The proof uses exact integer spins \(J=k\) and shifted energies \(E=k\coth v\), which form Gaussian approximate identities in rapidity as \(k\to\infty\); a scalar test treats an atom at zero.

Consequently, for \(c\geq25\), a common nonnegative combination of odd Laguerre degrees cannot have both globally nonnegative primary action and positive vacuum action. This includes a single degree and arbitrary finite degree depending on \(c\), even proportional to \(c\). The exact four-term vacuum row has a positive mixed-difference integral, while primary positivity forces the rapidity measure to be nonpositive. One exact geometric resummation likewise fails for every \(c>1\), including any displacement and compact measure finite at each \(c\). Opposite Laguerre signs, independently weighted degrees, and mixtures of displacements remain outside these restrictions.

The [spin-window comparison](../work/spin-window-route.md) proves that the rotating asymptotic data alone cannot force an asymptotic gap slope strictly below \(1/6\). For every sufficiently large real \(c\), a positive discrete comparison spectrum has unit integer multiplicities, integer spin, the unique Virasoro vacuum, strict positive chiral weights, local finiteness and all-temperature convergence. Its gap satisfies \(g_c>2a=(c-1)/6\) and \(g_c/c\to1/6\). On every compact subset of \(y_Ly_R<1\), its primary mass obeys

\[
M_c(y_L,y_R)=
\frac{(1-e^{-2\pi/y_L})(1-e^{-2\pi/y_R})}{\sqrt{y_Ly_R}}
\exp\!\left[\pi a\left(y_L^{-1}+y_R^{-1}-y_L-y_R\right)\right]
\left[1+O(e^{-\kappa c})\right],
\]

with \(\kappa>0\) depending on the compact set. Its primary mass is bounded on every compact part of the fixed locus \(y_Ly_R=1\). Thus it also reproduces the corresponding interior concentration and iterated window-entropy limit above, including the boundary: first \(c\to\infty\) at fixed rescaled width, then that width tends to zero. It satisfies all positive angular matrix inequalities. These facts follow by periodizing the positive two-chiral vacuum density at integer spin, deleting all shifted energies \(E<a\), and discretizing each spin by cumulative-count quantiles. Exponential estimates control the deletion and integer rounding.

The comparison explicitly fails the cusp at \(1/2\), so it is not modular and no exact thermal derivative identity is asserted for it. It shows the limit of the asymptotic data actually matched, not of every rotating crossing constraint. For the direct positive-temperature vacuum saddle, \(z_L^*z_R^*=a/\sqrt{E^2-J^2}\); access to the hot domain requires \(\sqrt{E^2-J^2}>a\). A denominator-\(q\) saddle has a cold modular image only if \(\sqrt{E^2-J^2}>q^2a\), giving limiting dimension ratio at least \((1+q^2)/12\), with further rapidity restrictions where applicable. This calculation does not justify a contour deformation or exclude a differently controlled oscillatory argument. The note separately audits the large-\(c\) scope and additional low-twist hypotheses of the inspected primary literature.

## Independent rotating degree and projected multiplication

The [mixed rotating investigation](../work/mixed-rotating-route.md) allows a different real even compactly supported finite signed rapidity measure \(\mu_n\) at each Laguerre degree. With \(E=\Delta-a\), define

\[
f_n(t)=e^{-t}L_n^{(0)}(2t),\qquad
t_u=2\pi(E\cosh u-J\sinh u),\qquad
K(E,J)=\sum_n\int f_n(t_u)\,d\mu_n(u).
\]

These finite-measure representations are injective on every allowed integer-spin primary tail. If \(K\) is nonnegative there and \(N\) is its highest nonzero degree, integer-spin localization forces \((-2)^N\mu_N/N!\) to be a nonnegative measure. In particular, an odd top degree has \(\mu_N\leq0\), while this argument does not fix the signs of lower measures. This is a necessary condition, not a classification of all positive functionals. Compact distributions involving derivatives are outside this injectivity theorem. Even rapidity measures make the Fourier-odd projection \(\Pi_-=(1-\mathcal F)/2\) retain precisely the odd degrees, so those degrees give exact modular derivative functionals.

For smooth compact rapidity densities, the note derives an exact recurrence for multiplication by \((2\pi)^2(E^2-J^2)\) followed by \(\Pi_-\). For example,

\[
\Pi_-\!\left[(2\pi)^2(E^2-J^2)
\int b(u)f_1(t_u)\,du\right]
=\int\left[\frac32b(u)f_3(t_u)+(b(u)-b''(u))f_1(t_u)\right]du.
\]

The positive physical multiplier \(\Delta^2-J^2=4h\bar h\) does not itself preserve the Fourier-odd space for any nonzero finite odd-degree family of compact \(C^2\) densities: its highest forbidden even-degree coefficient cannot cancel. Projection restores modular parity but can destroy primary positivity. Starting from the positive tail kernel \(-f_1(2\pi E)\), one projected multiplication is negative at actual integer spins \(J\to\infty\), \(E=J-a/2\), where \(\bar h=a/4>0\). Smooth compact approximations give the same failure at a fixed such witness, even for a proposed gap \((1/12+\varepsilon)c\). Thus a scalar or real-momentum test does not cover the physical tail with \(E<|J|\).

Let \(\mathscr L=\Pi_-\circ[(\Delta^2-J^2)\cdot]\) on the Fourier-odd space. Every odd iterate \(\mathscr L^m[-f_1(2\pi E)]\) has an eventual negative integer-spin tail, for arbitrary finite odd \(m\), including \(m\) depending on \(c\). A separate exact vacuum theorem covers all iterates, including even \(m\): for \(c\geq25\), every nonzero finite nonnegative combination of \(\mathscr L^m[-\sum_{n\ {\rm odd}}\alpha_n f_n(2\pi E)]\), with \(\alpha_n\geq0\) and a nonzero seed, has strictly negative full vacuum action. At imaginary momenta, the conjugated operator preserves nonnegative polynomial coefficients; the four null-subtracted vacuum rows form a strictly negative mixed-difference integral.

The latter theorem concerns the specified atomic zero-rapidity seeds, with arbitrary finite iteration order and nonnegative coefficients. It does not assert the same sign for general rapidity-dependent seeds or signed combinations. Iterating the atomic construction may require compact distributions rather than finite measures in rapidity; the note keeps that distinction separate from injectivity, and its smooth approximations depend on the chosen iteration and witness. These results exclude the tested positivity-preserving shortcuts without eliminating general independently weighted signed functionals.

The [signed rapidity extension](../work/signed-rapidity-route.md) now treats the nonzero-rapidity iterate family. For \(F_{n,u}=-e^{-t_u}L_n(2t_u)\), \(n\) odd, every kernel

\[
\int P(\mathscr L)F_{n,u}\,d\mu(u)
\]

with a nonzero real polynomial \(P\) of odd highest iteration degree and a nonzero even compact finite signed measure \(\mu\) fails primary positivity above every finite gap, for all \(c>1\). A timelike integer-spin approximate identity first forces the leading coefficient of \(P\) times \(\mu\) to be nonnegative. On the actual physical tail \(E=J-a/2\), an imaginary-momentum recurrence then gives the opposite sign for every squeeze, uniformly over the compact support. This uses the original finite measure directly, without extending the earlier injectivity theorem to distributions.

A separate theorem holds for \(c\geq49\): every finite iterate of every symmetrized squeezed negative odd-Laguerre seed has strictly negative full vacuum action. Shifting the imaginary squared momenta by \(a-2\) makes the conjugated operator preserve nonnegative polynomial coefficients over the entire vacuum null-subtraction rectangle. The sufficient charge threshold is independent of the rapidity and finite iteration order, including choices depending on \(c\).

Consequently, a finite signed sum with one independently chosen monomial iterate and odd seed at each distinct rapidity magnitude cannot separate the vacuum. Integer-spin tests isolate each magnitude and force every coefficient to be nonnegative, after which the vacuum theorem applies. For polynomial packets at distinct magnitudes, with one fixed seed per magnitude, the necessary conditions are weaker: positive leading coefficients, even highest iteration at the outermost magnitude, and at least one negative lower coefficient if the vacuum is to be positive. Signed cancellation at a shared rapidity and overlapping continuous profiles remain open; no feasibility follows from these necessary conditions.

The [signed quadratic packet theorem](../work/even-packet-route.md) now tests negative lower coefficients at one shared rapidity. Put \(K_{n,u}=(F_{n,u}+F_{n,-u})/2\). For every fixed rapidity bound \(U\) and gap margin \(\delta>0\), there are \(\eta>0\) and \(a_0\) such that

\[
(\mathscr L^2-\alpha\mathscr L+\beta)K_{n,u}
\]

cannot have strictly positive complete vacuum action and nonnegative action on every physical primary above \(g\leq(2-\delta)a\), whenever \(a\geq a_0\), \(|u|\leq U\), and the positive odd seed degree obeys \(n+1\leq\eta a\). The real coefficients \(\alpha,\beta\) are arbitrary and may depend on all parameters with no growth bound. In particular the obstruction covers every sublinear seed schedule and every fixed \(0<\varepsilon<1/12\) at proposed gap \((1/12+\varepsilon)c\).

The proof finds a physical scalar test label

\[
J_*=0,\qquad E_*=a\cosh(2u)+O(n+1)
\]

at which the first-iterate ratio equals the exact null-subtracted vacuum ratio. Let \(R_1=(\mathscr LK)/K\) and \(S=(\mathscr L^2K)/K-R_1^2\), with the analogous ratios formed from complete vacuum actions. At the matching point the difference of variances is

\[
S_{\rm v}-S_{\rm p}
=\frac{4\cosh^3u+
2\cosh(2u)\cosh u\,\sinh^2(2u)}{\pi}a^3
+O\!\left(a^2(n+1)\right)>0.
\]

The seed is positive at this scalar label and has negative full vacuum action. Exact equality of the first ratios cancels both free coefficients, making the two desired signs incompatible. The four vacuum rows have bounded signed weights and first-ratio spread only \(O(a)\); their subtraction preserves the displayed leading coefficient. A direct Jacobi-matrix root bound for \(L_n\) controls logarithmic amplitude derivatives and proves the growing-degree estimate without replacing the polynomial by its leading monomial. Larger linear seed degree, unbounded rapidity, several packets and higher iteration polynomials remain outside the theorem.

The [coupled quadratic theorem](../work/overlapping-packet-route.md) extends this obstruction to every fixed finite set \(0\leq u_1<\cdots<u_r<\infty\). With one odd seed \(K_i=K_{n_i,u_i}\) at each magnitude, allow

\[
\mathcal K=\sum_{i=1}^r
(\gamma_i\mathscr L^2+\alpha_i\mathscr L+\beta_i)K_i
\]

with arbitrary real coefficients depending on \(c\), without a bound on their sizes. For each fixed rapidity set and \(\delta>0\), some \(\eta>0,a_0\) exclude positive full vacuum action together with global physical primary positivity when \(a\geq a_0\), \(\max_i(n_i+1)\leq\eta a\), and \(g\leq(2-\delta)a\). Thus every sublinear seed schedule fails in this fixed finite family.

The proof uses a common positive combination of integer-spin test labels near

\[
E_i=a\cosh(2u_i),\qquad
J_i=\operatorname{round}(a\sinh(2u_i)).
\]

Normalized cross-packet weights have exponential rate

\[
I_{ki}=4\pi\cosh u_i\,[\cosh(u_k-u_i)-1]>0
\qquad(k\ne i).
\]

An exact matrix inversion matches every packet's zeroth row, and a controlled adjustment of the energies matches every first-iterate row. These equalities cancel all \(\alpha_i,\beta_i\), regardless of their tuning. The common comparison's second-ratio variance is \(O(a^2N)+O(a^4e^{-\kappa_0 a})\), whereas each complete vacuum variance is \(4a^3\cosh^3u_i/\pi+O(a^2N)\), where \(N=\max_i(n_i+1)\) and \(\kappa_0>0\) is fixed. Integer-spin tail tests force each nonzero \(\gamma_i\) to be positive. The second-row deficit then contradicts the required vacuum sign; if all \(\gamma_i\) vanish, exact matching alone suffices.

The comparison weights are positive real test weights, not integer multiplicities of a proposed spectrum. Rapidity separation is fixed: \(I_{ki}\) tends to zero quadratically as two magnitudes approach. Growing packet count, coalescing profiles, multiple independently signed seeds at the same magnitude, larger linear seed degree, and higher iteration polynomials remain outside this theorem.

The [coalescent comparison theorem](../work/coalescent-comparison-route.md) covers a different limit. Fix a finite packet count, one fixed positive odd degree \(n_i\) per packet, a fixed \(U\geq0\), and distinct fixed offsets \(v_i\). Let

\[
u_i(a)=U+\frac{v_i}{\sqrt a}.
\]

For \(U=0\), take distinct nonnegative offsets; for \(U>0\), either sign is allowed. Every real coefficient in \(\sum_i(\gamma_i\mathscr L^2+\alpha_i\mathscr L+\beta_i)K_i\) may depend arbitrarily on \(a\). For every fixed \(\delta>0\), no member is nonnegative on all physical integer-spin labels above \(g\leq(2-\delta)a\) and strictly positive on the full vacuum, once \(a\) is sufficiently large.

Write the common comparison coordinates as \(E=a\cosh(2U)+\sqrt a\,X\), \(J=a\sinh(2U)+\sqrt a\,Y\). At positive \(U\), set \(H=\cosh U\), \(S=\sinh U\), and use scaled coordinates \(Z=HY-SX\), \(W=HX-SY\). The normalized mass and centered first rows converge to

\[
f_i=e^{2\pi v_iZ-2\pi Hv_i^2},
\qquad
g_i=2H(W-2Sv_i)f_i,
\]

and the centered second row tends to \(g_i^2/f_i\). Taking \(Z\) centered Gaussian of variance \(H/\pi\), and \(W=(S/H)Z+\xi\) with independent centered Gaussian \(\xi\) of variance \(0<\operatorname{Var}\xi<1/(\pi H)\), matches all limiting mass and first rows. Its second moments are strictly below \(4H^3/\pi\), the limit of the complete vacuum variance divided by \(a^3\). At \(U=0\), both reciprocal branches survive and the mass rows become \(e^{-2\pi v_i^2}\cosh(2\pi v_iY)\); a separate Gaussian comparison gives the same strict deficit.

A positive finite moment lemma retains independent reserve atoms and replaces the Gaussian by at most \(5r+1\) labels. Round the spins to integers, evaluate the common exponential normalization at those actual rounded labels, and adjust only the reserve weights. The mass and first rows then match exactly at finite \(a\), while the second deficit persists. All test dimensions are at least \(2a-O(\sqrt a)\). Integer-spin tail isolation forces \(\gamma_i\geq0\), so the exact identities remove all uncontrolled lower-coefficient errors. These are real positive comparison weights. The result has fixed seed degrees and fixed offsets; growing degrees, further coalescing offsets, growing packet count and higher iteration polynomials are not covered.

The subsequent [degree extension](../work/coalescent-degree-route.md) permits varying odd seeds with

\[
N(a)=\max_i(n_i(a)+1)=o(\sqrt a),
\]

under the same fixed packet count, central rapidity and distinct offsets. The largest Laguerre root is below \(4n\), and the sum of roots is \(n^2\). At arguments of order \(a\), the logarithmic correction to the leading monomial is \(O(N^2/a)\). This controls all normalized comparison rows with error

\[
\epsilon_a=\frac{N}{\sqrt a}+\frac{N^2}{a}\longrightarrow0.
\]

The full four-null vacuum remains negative on each seed; its first ratio is \(a^2[1+\cosh(2u_i)]+O(aN)\), and its variance divided by \(a^3\) is \(4\cosh^3u_i/\pi+O(N/a)\). At positive central rapidity, the reciprocal branch remains exponentially suppressed. At zero central rapidity, the branch first-ratio spread contributes \(O(N^2/a)\) to the normalized variance, which still vanishes. The same finite reserve atoms therefore need only \(O(\epsilon_a)\) weight corrections. The exact identities still cancel arbitrary lower coefficients. No regularity in the integer degree schedule is required, but degrees of order \(\sqrt a\) or larger are outside this proof.

## Exact limitation of the elliptic derivative method

Fix \(c\) and any finite derivative order. A primary's contribution to a real finite derivative functional at \(\rho=-1/2+i\sqrt3/2\), combined with one at \(i\), has the form

\[
(-1)^J e^{-\sqrt3\pi\Delta}P_c(\Delta,J)
+e^{-2\pi\Delta}Q_c(\Delta,J),
\]

with real polynomials \(P_c,Q_c\). If this is nonnegative for every sufficiently large \(\Delta>|J|\) and every integer spin \(J\), then \(P_c=0\).

For fixed \(J\), the slower elliptic exponential dominates as \(\Delta\to\infty\). The highest \(\Delta\)-coefficient of \(P_c\) would therefore need alternating sign at successive integers \(J\), which a nonzero polynomial cannot have. Its vacuum contribution vanishes too, because the vacuum is a finite linear combination of the same kernels.

Thus finite derivatives at \(i\) and \(\rho\) cannot obtain a new contribution from \(\rho\) in a certificate with exact positivity for every allowed primary. This remains true when the finite order grows with \(c\). It does **not** show that the complete elliptic equations are redundant in the primal spectrum problem.

A separate exact construction shows that, for each fixed \(c\ge13\), all elliptic constraints through order two admit finite spectra with positive integer multiplicities and arbitrarily large gap. Continuous adjustment of two dimensions makes the multiplicities exactly integer by the inverse-function theorem. These spectra fail thermal modular crossing and are not counterexamples. Both proofs and the exact spin-dependent Hessian identity are in [analytic-route.md](../work/analytic-route.md).

A [reproducible numerical illustration](../work/elliptic-witness.md) at \(c=13\) uses three primary pairs with exact integer counts and dimensions close to \(10,11,11\). At 90-digit arithmetic its four normalized elliptic residuals are below \(1.2\times10^{-86}\), while the normalized thermal crossing defect at \(y=2\) is about \(-0.99999977\). This illustrates the weakness of that truncation; the finite-precision dimensions are not an interval-certified exact root. The example does not obey the thermal-control hypothesis above.

## Tested extension with an additional temperature

One way to control the elliptic spin tail is to add thermal evaluation crossing between \(iy\) and \(i/y\), at a fixed \(0<y<y_0=\sqrt3/2\). For this one evaluation pair together with elliptic derivatives of maximal order \(D(c)=o(c)\), arbitrary \(c\)-dependent coefficients still cannot produce a gap coefficient below

\[
\gamma_y=\frac{1/y-y}{12(y_0-y)}
=\frac13+\frac{(\sqrt3y-1)^2}{12y(y_0-y)}
\ge\frac13.
\]

The first elliptic vertical derivative attains the coefficient \(1/3\), with an order-one additive correction, at \(y=1/\sqrt3\). Its positivity is proved on the entire dimension and integer-spin domain. The obstruction for sublinear order uses spin finite differences and polynomial interpolation: its explicit loss grows as \(\exp(O(D))=\exp(o(c))\), which cannot offset the vacuum exponential.

Thus this particular extension resolves the eventual spin-sign problem but has a weaker coefficient than the existing universal bound. Derivative order comparable to \(c\), multiple evaluation pairs, moving heights, angular integrals, and an additional derivative component at \(i\) are outside the barrier proved here. The [complete mixed-evaluation derivation](../work/mixed-evaluation-route.md) records its exact criterion, constructive sufficiency, uniformity argument, and independent review.

## Continuation at high derivative order

The [exact elliptic basis](../work/elliptic-basis.md) is generated by

\[
L_p^{(-1/2)}\!\left(\beta(E+J)\right)
L_q^{(-1/2)}\!\left(\beta(E-J)\right),
\qquad p-q\not\equiv0\pmod3,\quad
\beta=\sqrt3\pi,\quad E=\Delta-a.
\]

A rotation-invariant multiplier in disk coordinates makes this formula exactly equivalent to the finite modular derivative constraints. The four vacuum terms factorize into \(v_pv_q\). Symmetrizing the functional preserves its universal positivity domain and vacuum action without assuming parity of the spectrum.

The [linear-order analysis](../work/linear-order-route.md) proves two further restrictions. At any finite degree, a spin-independent polynomial in this exact span is only a multiple of the first derivative. A separable sum of left and right polynomials cannot improve the \(1/6\) coefficient in the fixed single-evaluation architecture, even with arbitrarily growing degree and coefficient size. Thus genuinely mixed left/right dependence is necessary for this route toward \(1/12\).

The [numerical campaign](../work/linear-order-experiment.md) tested that mixed space through degree 48. SVD conditioning improved training residuals to roughly \(10^{-10}\). However, independent dimension grids revealed substantial negative primary actions, confirmed at 80-digit precision. In particular, a rank-128 degree-48 trial had a sampled vacuum lift above one but failed positivity by about \(1992\) at an allowed spin-one point. No computed polynomial is a certificate, and a restricted numerical subspace cannot establish a bound on the full-space optimum.

The [fixed-subspace continuation](../work/elliptic-cut.md) added those actual negative points while keeping the initial coordinate transform fixed. After the first 80 cuts, the degree-48 lift fell from \(3.86942\) to \(0.810820\), below the required value one. Five iterations ended at \(0.143850\); the full-rank degree-24 trial stayed below one throughout. Fresh grids and local minimization still rejected both final polynomials. The omitted degree-48 directions remain untested, and the floating-point optima do not establish exact infeasibility.

## Sharp fixed-order relaxation

The [finite-jet theorem](../work/finite-jet-route.md) treats the entire mixed angular and thermal derivative space at \(i\), rather than a chosen functional family. Fix the total derivative order \(D\). Retain every spectral axiom of the torus class, including integer spin, positive integer multiplicity, strict positive chiral weights, local finiteness and all-temperature convergence, but replace full \(S\) crossing by its Taylor coefficients through order \(D\). Exact \(T\) invariance is retained. Let \(G_D(c)\) be the gap supremum in this relaxation, allowing finite or infinite primary lists and including zero.

For every fixed \(D\) and every sufficiently large real \(c\), finite witnesses with at most \(2\binom{D+2}{2}\) labeled primary terms have gap at least \(2a-a^{2/3}\). For every fixed \(D\geq3\), a matching scalar cubic gives

\[
2a-a^{2/3}\leq G_D(c)\leq2a+O(1),
\qquad
\lim_{c\to\infty}\frac{G_D(c)}c=\frac16.
\]

The same limit holds if the supremum is restricted to finite primary support. No symmetry of the physical class is assumed: with \(\ell_n(z)=L_n^{(-1/2)}(2\pi z)\), the proof matches every unsymmetrized Laguerre product \(\ell_p(E+J)\ell_q(E-J)\) with odd \(p+q\leq D\).

The continuous starting point is the positive \(S\)-image of the exact vacuum. Its canonically weighted joint density, centered at \(E=a,J=0\) and scaled by \(\sqrt a\), converges with every fixed moment to a nonsingular two-dimensional Gaussian. Integer-spin periodization changes those moments exponentially little. Truncating to \(|E-a|,|J|\leq a^{2/3}\) loses only a moderate-deviation tail. A uniformly invertible Gram matrix then corrects every polynomial moment through degree \(D\) while preserving positivity.

A second positive moment correction reserves explicit interpolation nodes before finite cubature. Their normalized thermal weights are bounded below by an inverse power of \(a\). After rounding physical multiplicities to positive integers, the reserved energies correct the exponentially small error exactly: the polynomial operator \(a^{-1/2}\partial_X-2\pi\) is invertible, so the energy Jacobian has a controlled inverse. The gap survives these shifts. The first and third scalar derivative rows supply the upper bound, also for infinite support by absolute convergence.

The finite witnesses fail full thermal modularity: at fixed constructed \(c\), their reduced sum is \(O(\sqrt y)\) as \(y\downarrow0\), while the modular vacuum image grows as \(y^{-1/2}e^{2\pi a/y}\). The theorem therefore identifies a sharp limitation of every fixed finite mixed jet, including integer multiplicity constraints, without proving C or excluding derivative orders growing with \(c\). Its versioned source discussion distinguishes the known scalar fixed-order asymptotic from the full mixed integer construction proved here.

The [quantified growing-jet extension](../work/growing-jet-route.md) replaces the fixed-order limit by uniform estimates. There is an absolute \(a_0\) such that, for every real \(a\geq a_0\) and integer \(1\leq D\leq10^{-8}a\), a finite positive integer witness for the full \(D\)-jet has at most \(2(D+1)^2\) labeled primary terms and

\[
g\geq2a-100\sqrt{a(D+\log a)}.
\]

The constants are conservative, and the lower threshold is independent of \(D\). Combining this lower bound with the fixed scalar cubic upper bound gives, for every integer-valued schedule \(D(a)=o(a)\) eventually at least three,

\[
\lim_{c\to\infty}\frac{G_{D(a)}(c)}c=\frac16,
\]

also for the finite-support supremum. The explicit schedule \(D(a)=\lfloor a/\log a\rfloor\) is included once it enters the stated range. The uniform small linear band has a nonvanishing fractional gap loss; the theorem does not assert sharp slope \(1/6\) at fixed positive \(D/a\).

The polynomial coordinates are scaled by \(\sqrt{aD}\). An explicit positive density bound on a central square, sampled on actual integer-spin rows, gives a Gram inverse norm at most \(\sqrt a\,e^{64D}\). Tensor interpolation provides a rectangular energy frame with smallest singular value at least \(e^{-8D}\). Tail loss at width \(100\sqrt{a(D+\log a)}\) dominates both corrections needed to match all moments and reserve those interpolation atoms. Complex periodization controls the degree-dependent sampling error directly. After integer rounding, the rectangular energy Jacobian and a uniform Hessian bound give an exact correction of size at most \(e^{-10a}\), confined to the reserved core atoms.

Thus integrality does not strengthen the complete mixed-jet relaxation at any sublinear order to a gap coefficient below \(1/6\). A proof using only such finite jets must enter a positive linear order scale to approach C. Every constructed witness still fails full modularity at fixed charge; no statement about admissible torus spectra is inferred from the relaxation.

The [linear reference moment theorem](../work/linear-jet-moment-route.md) examines the stronger moment problem used in that construction. Let \(\rho_a\) be the canonically normalized positive continuous \(S\)-vacuum measure. Define \(F_D^A(a)\), for \(A=\mathbb R\) or \(\mathbb Z\), as the supremum of zero and the support floors \(E\geq G\geq0\) among positive finite-total-mass measures on \(J\in A,\ |J|<E+a\) that match every polynomial moment of \(\rho_a\) through degree \(D\), including the constant moment. Their weights are real. If \(D/a\to\kappa>0\), then

\[
\limsup_{a\to\infty}\frac{F_D^{\mathbb Z}(a)}a
\leq
\limsup_{a\to\infty}\frac{F_D^{\mathbb R}(a)}a
\leq \left(1-e^{-4\pi/\kappa}\right)^2<1.
\]

For \(0<\kappa<\pi/2\), let \(r_\kappa\in(1/2,1)\) solve \(\kappa=4\pi r_\kappa(1-r_\kappa)^2\). A tensor quadrature gives the complementary real-spin bound

\[
\liminf_{a\to\infty}\frac{F_D^{\mathbb R}(a)}a
\geq r_\kappa^2(2r_\kappa-1)>0.
\]

It uses at most \((\lfloor D/2\rfloor+1)^2\) nodes, all with \(E>|J|\), and matches the complete mixed moment vector. No integer-spin or integer-multiplicity lower bound follows. The two estimates do not coincide and do not determine the optimal reference floor.

For the upper bound, any nonzero polynomial \(P\) of degree at most \(n\), with \(2n+1\leq D\), gives the localizer \(G\leq\int EP^2\,d\rho_a/\int P^2\,d\rho_a\). A finite Laguerre approximation to an exponential tilt controls this quotient at linear \(n/a\). The full tensor version is a compression of the sum of the two chiral Jacobi matrices. For the lower bound, monotone logarithmic-derivative comparison moves the chiral quadrature zeros to the right of explicit Gaussian zeros, giving a positive floor without an order-dependent asymptotic theorem.

Fixing the entire reference vector therefore cannot retain \(E/a\to1\) at any positive linear order ratio. This is a limitation of that reference construction, not an upper bound on \(G_D(c)\): actual modular crossing fixes only the odd Laguerre tensor rows, while the even moments and constant mass remain free. The note also tests direct scalar modular-odd projection of the displayed localizers. For those explicit fixed-tilt Laguerre truncations in the proved linear-order regime and \(0\leq G=O(a)\), the projected polynomial has negative full vacuum action; reversing its sign makes its large-energy tail negative. That simple projection does not produce a physical separator, and no claim is made about all possible odd completions.

The [actual odd radial theorem](../work/linear-odd-crossing-route.md) instead works entirely within crossing's odd radial span. Put \(x=4\pi(\Delta-a)\), \(A=4\pi a\), \(r=e^{-2\pi}\), and \(M_d(x)=-d!L_d^{(0)}(x)\) for odd \(d\). These are monic, with \(M_1=x-1\). The complete vacuum action is

\[
\mathcal V_A[p]=p(-A)-2r\,p(4\pi-A)+r^2p(8\pi-A).
\]

For every \(A\geq10000\), every finite degree \(D\), and every polynomial

\[
p=b_1M_1+\sum_{\substack{3\leq d\leq D\\d\ {\rm odd}}}b_dM_d,
\qquad b_1\in\mathbb R,\quad b_d\geq0\ (d\geq3),
\]

positive vacuum action forces \(p(A)<0\). If any higher coefficient is nonzero, the explicit margin is

\[
p(A)<-\frac3A
\sum_{\substack{3\leq d\leq D\\d\ {\rm odd}}}
b_d\,d!L_d^{(0)}(-A)<0.
\]

The tested point is an actual physical scalar label, \(J=0,\ \Delta=2a,\ h=\bar h=a>0\). Thus this family cannot certify a gap at or below \(2a\), with no restriction on how the finite degree grows with \(a\). The proof retains full null subtraction as a convex finite difference. A Laguerre root comparison treats \(d<A/4\); the uniform bound \(|L_d(A)|\leq e^{A/2}\) and a positive-term lower bound for \(L_d(-A)\) treat every remaining degree. The cited bound was checked in [DLMF 18.14.8](https://dlmf.nist.gov/18.14.E8).

There is also a coefficient-independent sign-change restriction for \(a>2\). A nonzero odd radial polynomial with \(p(x)\leq0\) on \(0\leq x\leq\gamma\) and \(p(x)\geq0\) for \(x\geq\gamma\) has strictly negative vacuum action. The exact vacuum integral has a strictly increasing Bessel weight relative to \(e^{-x}dx\); Laguerre orthogonality then fixes this sign. Therefore an eventually nonnegative polynomial with positive vacuum action must have at least two distinct sign-changing roots on the positive axis.

A radial certificate approaching C must consequently have mixed signs among its higher monic odd-Laguerre coefficients and the stated root structure. These are necessary conditions on the ansatz. They do not prove feasibility of the odd-only moment problem at linear order, do not fix even moments, and do not give a \(1/6\) barrier for the unrestricted radial or mixed span.

The [signed radial resummation](../work/signed-radial-resummation-route.md) supplies an explicit valid certificate outside that restricted coefficient cone. For \(x=4\pi(\Delta-a)\), \(A=4\pi a\), define

\[
T_s[x^k]=\left(\frac2s\right)^k k!L_k^{(0)}\!\left(\frac{x}{2s}\right),
\qquad
f_{s,P}(x)=e^{-sx/2}P(x)-s^{-1}e^{-x/(2s)}T_sP(x).
\]

This is the Fourier-odd part of a two-dimensional radial Gaussian polynomial. Its full vacuum action is \(\mathfrak V_A[f]=f(-A)-2f(4\pi-A)+f(8\pi-A)\); the Gaussian factors already contain the null weights. A finite differential operator applied to exact thermal crossing proves its action on every spectrum. The infinite odd-Laguerre expansion also converges absolutely against the spectrum, by a positive-temperature majorant.

Choose \(s=1+2\log A/A\), and \(Q=-(x-R)(x-u)^2\), \(P=T_{1/s}Q\). The note specifies \(R,u\) from the first three moments of an explicit positive Bessel probability measure: \(u\) is the minimizing linear-polynomial Rayleigh root, and \(R\) is the corresponding lower quotient plus two. For large \(A\), all four monomial coefficients of \(P\) are positive and \(Q\leq0\) on \(x\geq R\). This proves \(f_{s,P}>0\) on the whole required primary ray.

With \(C_s=e^{sA/2}(1-e^{-2\pi s})^2\), the exact cold and hot vacuum terms divided by \(C_sA\) tend to sixteen and eight, respectively. Hence the full vacuum action is strictly positive for sufficiently large \(A\). The resulting unconditional full-class bound is

\[
\Delta_1\leq
2a-\sqrt{\frac a\pi}
+\frac1\pi\log(4\pi a)
+\frac{7+8\pi/(e^{2\pi}-1)}{4\pi}
+o(1).
\]

Its leading coefficient remains \(1/6\), so it does not improve the applicable published bound recorded above. It establishes a signed functional with a complete tail sign and exact vacuum subtraction, rather than a sampled candidate or a counterexample spectrum.

The [linear root-floor theorem](../work/root-floor-transform-route.md) sharpens the higher-degree primary-sign criterion. For any degree \(d\geq1\), \(Q=\prod_{j=1}^d(r_j-x)\) and \(R=\min_jr_j\geq2sd\), coefficientwise order gives

\[
T_{1/s}Q(x)\succeq\prod_{j=1}^d(s^2x+r_j-2sd)\succeq0.
\]

Every coefficient is strictly positive when \(R>2sd\). A formal Laguerre generating function proves the equal-root case, and a positive subset expansion proves the general case. Equal roots give next-to-top coefficient \(d\,s^{2d-2}(R-2sd)\), so the uniform minimum-root threshold is sharp for this coefficient property. For \(Q=-(x-r)\prod_i(x-u_i)^2\), the criterion proves strict functional positivity on the entire ray \(x\geq r\). If every root is at least \(\gamma A\) and \(s\leq s_{\max}\), it applies whenever \(\limsup d/A<\gamma/(2s_{\max})\), including a positive linear degree range. The earlier quadratic-in-degree sufficient bound remains valid but is weaker. This coefficient theorem leaves vacuum domination and low-threshold root placement to separate estimates.

The [small-root theorem](../work/small-root-transform-route.md) separates the simple sign-transition root from the others. For \(m\geq1\),

\[
Q=(r-x)\prod_{j=1}^m(u_j-x),\qquad
r\geq2s,\qquad u_j\geq2s(m+2),
\]

the inverse transform is coefficientwise at least \(T_{1/s}[(2s-x)(2s(m+2)-x)^m]\). This boundary polynomial has positive coefficients except for its degree-\(m\) coefficient, which is zero. Every coefficient becomes strictly positive unless all roots remain at those boundary values. The formal Laguerre generating function satisfies a positive recurrence at the boundary; root differentiation and a positive subset expansion prove the general case. The other-root floor is sharp at \(r=2s\). Without an upper restriction on the other roots, no smaller \(r\) has such a uniform lower-root guarantee.

For \(m=2n\) and paired roots, the hypotheses become

\[
Q=(r-x)q(x)^2,\qquad
r\geq2s,\qquad \min_i u_i\geq4s(n+1),
\]

where \(q\in\mathbb R[x]\) has degree \(n\) and roots \(u_i\). They prove strict positivity of \(f_{s,P}\) on the entire ray \(x\geq r\), including at the boundary \(r=2s\). The simple-root threshold is therefore no longer required to grow with degree.

The full vacuum places a separate restriction on that parameter. For every \(A>8\pi\), \(s>0\), and \(n\geq1\) in this paired-root class, the exact positive reference measure satisfies

\[
\mathcal R(q)=\frac{\int yq(y)^2\,d\nu_{s,A}}
{\int q(y)^2\,d\nu_{s,A}}
\geq\frac{s^2(A-8\pi)}{32}.
\]

Gaussian integration by parts and Jensen control smaller degrees. At larger degrees, a lower bound on the Bessel logarithmic derivative makes the weighted reference density increase on an explicit interval. Since all roots of \(Q\) are positive, its Gaussian hot action has a strictly positive full null difference; positive full vacuum thus requires \(r>\mathcal R(q)\). For \(s\geq1\), the threshold \(a+r/(4\pi)\) furnished by the proof \(Q\leq0\) exceeds \(a+(a-2)/32\), with leading coefficient \(11/128>1/12\). This does not exclude the same functional having an earlier positivity threshold \(x_0<r\) through cancellation of its two terms.

More generally, any fixed floor \(\min_i u_i\geq\rho sn\), \(\rho>0\), gives \(\mathcal R(q)\geq c_\rho s^2(A-8\pi)\) for an explicit \(c_\rho>0\). For a sequence with \(A\to\infty\), positive paired roots, \(r>0\), \(s\geq1\), positive full vacuum and \(r/A\to0\), the estimates imply the necessary scales

\[
\liminf\frac{n}{sA}\geq\frac18,\qquad
\frac{\min_i u_i}{n}\longrightarrow0.
\]

The first follows from \(\mathcal R(q)\geq(s\sqrt{A-8\pi}-2\sqrt{2sn})_+^2\); the second uses the explicit dependence of \(c_\rho\) on \(\rho\). Neither is a sufficient construction, and both concern the simple-root threshold rather than the unrestricted sign of a radial functional.

The [growing radial certificate](../work/growing-radial-certificate-route.md) supplies the vacuum and root estimates in a positive linear degree range. For \(A\geq10^6\) and any integer \(1\leq n\leq A/1024\), take the positive Bessel probability measure \(\nu_{s,A}\) defined in that note, and its monic degree-\(n+1\) orthogonal polynomial \(\pi_{n+1}\), with smallest Gauss node \(\lambda_1\). Set

\[
q_n(x)=\frac{\pi_{n+1}(x)}{x-\lambda_1},\qquad
R=\lambda_1+1,\qquad
Q(x)=-(x-R)q_n(x)^2,\qquad P=T_{1/s}Q.
\]

The note gives an explicit lower bound \(H_{A,n}>0\) for the squared norm of every monic degree-\(n\) polynomial under \(\nu_{s,A}\), uniformly for \(1\leq s\leq2\). It is the maximum of a factorial Hermite bound and a central-interval Legendre bound. Define

\[
W_{A,n}=\log\frac{8(6A)^{2n+1}}{H_{A,n}},\qquad
s=\frac{W_{A,n}}A+\sqrt{1+\left(\frac{W_{A,n}}A\right)^2}.
\]

These choices use only \(A,n\), and \(0<W_{A,n}/A<0.02\). A positive mixture of noncentral six-dimensional Gaussian squared norms gives uniform enclosures for every Gauss node, and a polynomial Stein identity gives

\[
0.82s^2A\leq\lambda_j<5A-1,\qquad
\lambda_1\leq s^2A-\frac12\sqrt{An}.
\]

Every root of \(Q\) exceeds \(2s(2n+1)\), so the root-floor theorem proves \(f_{s,P}>0\) on the full ray \(x\geq R\). Orthogonality gives the exact cold expectation \(\int Q\,d\nu_{s,A}=\int q_n^2\,d\nu_{s,A}\geq H_{A,n}\). The chosen squeeze makes the full null-subtracted hot contribution, divided by \(C_s\), at most \(H_{A,n}/2\). Thus the full vacuum action is strictly positive, with a lower bound \(\tfrac12 C_s\int q_n^2\,d\nu_{s,A}\), and every admissible spectrum obeys

\[
\Delta_1<a+\frac R{4\pi},\qquad
R\leq A-\frac12\sqrt{An}+\frac{21}{10}W_{A,n}+1.
\]

The central norm estimate implies

\[
\limsup\frac RA
\leq1-\frac12\sqrt\kappa
+\frac{21}{10}\kappa\log\frac{576e^{1/8}}\kappa
\quad\text{when }n/A\to\kappa\in(0,1/1024].
\]

At \(\kappa=10^{-6}\), the right side is strictly less than \(1-1/2500\), yielding the unconditional eventual bound

\[
\boxed{\Delta_1\leq\left(\frac16-\frac1{30000}\right)c.}
\]

This remains weaker than the verified published coefficient \(0.1176008\ldots\). It proves that the signed construction can maintain a positive full vacuum and global primary sign at growing degree. Its degree \(2n+1\) concerns finite derivatives at the two positive temperatures \(s,1/s\); its self-dual odd-Laguerre expansion is generally infinite, with the previously proved convergence. No finite self-dual jet certificate is inferred. For sublinear \(n\to\infty\) with \(\log A=o(\sqrt{An})\), the same construction has \(s\to1\) and \(R\leq A-(1/2-o(1))\sqrt{An}\). Approaching C would require a much smaller \(R/A\), while preserving both signs outside the current estimates.

The [radial-edge construction](../work/radial-edge-route.md) gives a larger explicit improvement within this method. Take \(s=23/20\), \(n=\lfloor A/25\rfloor\), \(z=3681/2500\), and \(q_A(x)=(zA-x)^n\). Define \(R_A=1+\int yq_A^2\,d\nu_{s,A}/\int q_A^2\,d\nu_{s,A}\), then \(Q_A=(R_A-x)q_A^2\) and \(P_A=T_{1/s}Q_A\). A uniform large-degree Laplace argument, with both competing saddles and the unbounded first-moment tail controlled, gives \(R_A/A\to81/100\). Exact rational estimates make the normalized hot vacuum exponentially smaller than the cold norm, with a rate margin exceeding \(191/28750\). The existing coefficient criterion proves the full ray sign, so

\[
\limsup_{c\to\infty}\frac{G_{\mathrm{torus}}(c)}c
\leq\frac{181}{1200}.
\]

This remains weaker than the applicable published bound. For arbitrary fixed \(s>1,z>0,\kappa>0\), \(n/A\to\kappa\), the same repeated-root profile with \(R_A\geq0\), \(R_A=O(A)\), and eventually positive full vacuum must satisfy \(\liminf R_A/A>5/7\). The full hot null bracket has a positive limiting factor, so exponential cancellation cannot evade that parameter restriction. This again concerns the threshold furnished by \(Q_A\leq0\); earlier positivity of the same functional is not excluded. Following the strategic reassessment, further refinements of this repeated-root family are paused.

The [signed resummation note](../work/signed-radial-resummation-route.md) also bounds the specified family. At any fixed \(s>1\), arbitrary signed polynomial profiles with sublinear degree allowances including degree one have sharp leading physical threshold \((1+s^2)a\). Below \((s^2-\epsilon)A\) in the \(x\) variable, every \(D=o(A)\) and a sufficiently small positive linear degree range are excluded. The proof uses a positive reference density on a central interval, interpolation and exponentially controlled tails, without a coefficient sign premise. Separately, for any \(s(A)\to1\), every fixed polynomial degree fails to certify a leading physical gap strictly below \(2a\). An exponential-polynomial differential equation proves that statement even when the vacuum action is degenerate in the leading asymptotic. Neither restriction covers jointly growing degree and coalescing squeeze or the unrestricted radial and mixed spaces.

## Fourier product formulation and bounded test

The [Fourier product note](../work/fourier-product-route.md) adapts a spinning sphere-packing construction to the Virasoro vacuum using entire Gaussian polynomials. For a real polynomial \(P\), define \(Q=\mathscr FP\) by

\[
\widehat{e^{-\pi v^2}P(v^2)}(w)=e^{-\pi w^2}Q(w^2),
\]

Rotating \(r=(x+y)/\sqrt2,t=(x-y)/\sqrt2\), with \(x^2=E+J,y^2=E-J\), gives the exact primary action

\[
e^{-2\pi E}H_P(E,J),\qquad
H_P=Q(z_+)Q(z_-)-P(z_+)P(z_-),\qquad
z_\pm=E\pm\sqrt{E^2-J^2}.
\]

The kernel is a finite \(S\)-odd derivative, justified directly by all-temperature convergence, without a tempered primary counting measure. Its exact vacuum action is \(e^{2\pi a}[H_P(-a,0)-2e^{-2\pi}H_P(1-a,1)+e^{-4\pi}H_P(2-a,0)]\). Finite real sums of these products span the whole finite \(S\)-derivative space after parity averaging. This does not assume parity of the spectrum.

The mixed chiral region \(0<E<|J|<E+a\) is essential: there \(z_-= \overline{z_+}\) and primary positivity becomes \(|Q(z)|^2-|P(z)|^2\geq0\) on portions of circles with integer radius \(|z|=|J|\), rather than only on real arguments. The single-product ansatz has an arbitrary-degree restriction. Writing \(A=(P+Q)/2\), \(B=(P-Q)/2\), a nonzero globally nonnegative primary action forces \(\deg B>\deg A\), and, after a common sign choice, \(A\geq0\) on \([0,\infty)\) with negative leading coefficient for \(B\). Actual integer-spin tails with \(z_-=r,z_+=N^2/r\) prove this restriction. A nonconstant affine \(A/B\) violates the degree condition; an affine \(B/A\) reduces to constant \(A\) and linear \(B\), whose positive primary sign is incompatible with positive vacuum action. Even-degree \(P\) is excluded for a single nonzero product; general odd degrees, rational quotients and signed sums remain open.

The [bounded numerical test](../work/fourier-functional-experiment.md) searches the symmetric odd-total-degree Laguerre product basis at \(c=48,96\), with proposed gap \(c/12+0.01c\). Degree 15 returns zero optimizers in its full 36-dimensional numerical basis. Degree 25 retains only 89 and 88 of 91 singular directions, respectively, and produces positive sampled vacuum objectives; both reconstructed polynomials fail fresh primary checks. Independent 100-digit real-polynomial evaluation and a separate 125-digit direct Laguerre calculation confirm scalar cancellation ratios \(-0.5547411\) and \(-0.3216433\). Reconstructed training residuals also reveal numerical loss. A degree-three larger-gap control passes its sampled checks.

These five one-thread cases took about 1.02 seconds of recorded case time, with cumulative peak RSS about 232 MB. No tested target candidate is a certificate. A zero optimizer, discarded singular directions, or a sampled control gives neither exact infeasibility nor global positivity. The retained script, raw coefficients and independent sign checks make the failures reproducible without extending the earlier elliptic search.

The [Fourier quotient analysis](../work/fourier-quotient-route.md) gives an exact integral for the full null-subtracted vacuum. Write \(u(r)=e^{-\pi r^2}A(r^2)\), \(v(r)=e^{-\pi r^2}B(r^2)\), with Fourier parities \(+1,-1\), real polynomials and nonzero \(A\geq0\) on \([0,\infty)\). For \(R=B/A\), set

\[
W_a(x)=\cosh(2\pi\sqrt a\,x)-\cosh(2\pi\sqrt{a-2}\,x),\qquad
\Gamma_a(r,t)=W_a((r+t)/\sqrt2)W_a((r-t)/\sqrt2).
\]

The second hyperbolic cosine is understood by its entire continuation when \(a<2\). Then \(\Gamma_a\geq0\) on real coordinates for every \(a>0\), and the exact product vacuum action is

\[
\Lambda^{\rm vac}
=4\iint_{\mathbb R^2}u(r)v(t)\Gamma_a(r,t)\,dr\,dt
=4\iint_{\mathbb R^2}R(t^2)u(r)u(t)\Gamma_a(r,t)\,dr\,dt.
\]

The polynomial expression interprets the quotient at zeros of \(A\). These absolutely convergent integrals already contain every vacuum null term; no additional null multipliers are inserted. The weight is positive, but it includes continuous spins and energies below the proposed gap, so integrating the primary sign against it would extend that sign beyond its proved domain.

For \(a\geq1\), equivalently \(c\geq13\), the Taylor coefficients of \(W_a\) are nonnegative. Define \(D=r\partial_r+1/2\) and \(T=r^2+(4\pi^2)^{-1}\partial_r^2\). If \(v\) is a finite nonnegative combination of odd-length ordered words in \(D,-T\) applied to \(u\), then \(\Lambda^{\rm vac}\leq0\). Integration by parts reverses each word, and rotation cancels terms of odd coordinate parity; the retained operators preserve nonnegative Taylor coefficients. This excludes the whole stated cone at arbitrary finite degree, even growing with \(c\), without assuming primary positivity.

Signed coefficients change the result. For \(u=e^{-\pi r^2}\), the choice \(v=-T^3u+M Tu\) has positive exact vacuum action when \(M\) exceeds an explicit positive vacuum ratio. Its primary polynomial satisfies

\[
H(E,J)=128E^3-96EJ^2+O_M(E^2+J^2+E+1)
\geq32E^3-O_{a,M}(E^2+E+1)
\]

throughout \(|J|<E+a\). Hence it is positive above some finite threshold, uniformly over all allowed spins, and gives a valid finite-gap certificate at each fixed \(c\geq13\). The example proves that the cone obstruction cannot extend to every Fourier product merely by linear spanning.

The [signed cubic follow-up](../work/signed-cubic-route.md) determines the missing scale. For \(\tau_0=1/(2\pi)\), \(q=e^{-2\pi}\) and \(s=q/(1-q)\), its exact vacuum action factors as

\[
\Lambda_M^{\rm vac}
=4e^{2\pi a}(1-q)^2(2a+\tau_0+4s)\,[M-M_0(a)],
\qquad M_0(a)=16a^2+O(a),
\]

with the full rational expression for \(M_0\) retaining every null term. For \(a\geq1\) and \(M\geq M_0\), let \(\rho>7a\) be the unique root above \(6a\) of \(H_M(E,E+a)\), and put \(j_*=\lceil a+\rho\rceil-1\). The exact all-integer-spin positivity threshold is the unique zero \(\eta\) of \(H_M(E,j_*)\) in \((j_*-a,\rho)\). Thus \(\rho-1<\eta<\rho\): integer spin changes the boundary estimate by less than one.

Increasing \(M\) worsens the primary sign in this region. Optimizing over the strictly positive-vacuum class \(M>M_0\) therefore gives

\[
g_{\rm cubic}(c)
=a+\inf_{M>M_0(a)}\eta(a,M)
=8a+O(1)=\frac23c+O(1).
\]

This exhausts the constant-\(A\), Fourier-odd cubic family up to positive normalization; it is much weaker than the verified published bounds. A scalar test sees the root \(E/a=1\), whereas actual allowed spins near \(J=E+a\) force \(E/a=7\). The note resolves the strict-vacuum lattice endpoint separately and does not optimize arguments with zero vacuum action that additionally use support or integrality. Higher degree, nonconstant nonnegative \(A\), and signed sums remain outside the cubic result.

## Angular coupling and exact functional norm

The [spin-coupled analysis](../work/spin-coupled-route.md) tests several full-domain alternatives to the failed polynomial candidates. If an angular weight is nonnegative both as a function and in every Fourier coefficient, with its zeroth Fourier coefficient normalized to one, its filtered mass lies between \(M_0(y)\) and \(M(y)\). Under a violating sequence, at fixed \(0<y<\sqrt3/2\), the local spin law therefore forces the same leading exponential mass, even when the filter depends on \(c\). General positive angular matrix tests can remove \(J=0,\pm1\), so this restriction does not apply to every spectrally positive filter.

For the ordinary positive \(S\)-vacuum orbit, a stronger first-order restriction holds separately in every real spin:

\[
\langle E\rangle_{J,y}\geq\frac{\nu_a}{y^2},
\qquad
\nu_a=\frac{(\sqrt a+\sqrt{a-2})^2}{4},\quad a>2.
\]

It follows from the exact product Laplace density, its logarithmic derivative, integration by parts and Jensen's inequality. Every nonnegative energy-independent spin filter with finite mass and first moment inherits the bound, including all finite angular matrix quadratic tests. Hence its \((E_0-E)\) action cannot give a positive vacuum-orbit signal when \(E_0\leq\nu_a/y^2\). For \(E_0=\varepsilon c+O(1)\), this covers fixed \(0<\varepsilon<1/12\) at all \(y\leq1\) for large \(c\). General energy-dependent filters and the complete modular remainder are outside the statement.

The same note identifies the resummed mixed Laguerre generator exactly with a three-point \(ST\) orbit evaluation. One fixed nonzero generator parameter, combined with one fixed thermal anchor below both orbit heights, still has a certificate coefficient at least \(1/3\). An exact spin-zero positivity test and the vacuum rates suffice for this restriction. Multiple generators, moving parameters and degenerate limits remain open.

The lead's [angular norm theorem](../work/angular-norm-route.md) addresses the normalization of more general weights. Fix \(I=[Y,U]\subset(0,\infty)\), and periodize an ordinary seed \(f(x,y)=\sum_{|m|\leq N}f_m(y)e^{2\pi imx}\), supported in \(I\), over \(\Gamma_\infty\backslash\operatorname{PSL}_2(\mathbb Z)\). The exact functional norm on the full modular \(L^2\) space is \(\|\mathcal Pf\|_2\). Unlike a scalar weight, nonzero angular modes also couple to cusp forms.

Unfolding gives an identity-plus-compact matrix Gram operator, with an explicit Kloosterman cosine kernel. A geometric support argument proves injectivity for every finite \(N\), including rough \(L^2\) height coefficients. Thus the Rayleigh infimum

\[
\lambda_N(I)=\inf_{f\ne0}
\frac{\|\mathcal Pf\|_2^2}
{\int_I\int_0^1|f(x,y)|^2\,dx\,dy/y^2}
\]

is positive at every fixed bandwidth. If \(Y\geq1\), periodization is isometric. If \(Y<1\), however, constants depending on the fixed interval satisfy

\[
0<\lambda_N(I)\leq C_Ie^{-\kappa_I N}
\qquad(N\ \text{sufficiently large}).
\]

The construction approximates an exact periodic coboundary by cutting off height and truncating its analytic angular Fourier series; both errors are exponentially small while its seed norm is at least a constant times \(N^{-1/2}\). This proves no matching decay rate. It rules out a bandwidth-independent extension of scalar coercivity: at \(N\) proportional to \(c\), replacing the exact modular norm by the seed norm can change an exponential rate. The constructed weights have no established favorable primary sign or vacuum action, so they are not gap certificates.

The [fundamental-domain positivity theorem](../work/cap-positive-functional.md) restricts a different proposed use of ordinary weights. Let \(w\) be a measurable complex weight on the standard fundamental domain \(\mathcal F\), with \(\int_{\mathcal F}|w|y^{-3/2}e^{-2\pi by}\,dx\,dy<\infty\) at one finite height-damping parameter \(b\). Fix \(a>0\) and any finite threshold \(E_0\). If its primary action

\[
K_J(E)=\int_{\mathcal F}w(x,y)y^{-3/2}
e^{-2\pi Ey}e^{2\pi iJx}\,dx\,dy
\]

is real and nonnegative for every integer \(J\), \(E\geq\max(E_0,b)\), \(|J|<E+a\), then \(w=0\) almost everywhere on \(\mathcal F\cap\{y<1\}\). Arbitrary signed cancellation between heights and an additional component above height one are included. The claim is pointwise in central charge, permits \(w_c\) and unbounded height support, and requires no parity. For a real functional, it applies to its Hermitian angular projection, which carries its full real action.

The proof uses the positive Fourier coefficients of \(\cos^{2n}(\pi x)\), all at spins in the physical band at shifted energy \(n+n_0\). The exact geometry \(y-\pi^{-1}\log\cos(\pi x)\geq1\) makes each fixed-spin action at most \(C_J\sqrt n e^{-2\pi n}\). A Cauchy-transform argument for finite complex moment measures then removes every Fourier coefficient below height one. Thus the result does not assume positivity at each separate height. The height is sharp for smooth ordinary weights supported just above one; a real analytic weight on the connected interior of \(\mathcal F\) must instead vanish identically. This gives no remainder norm upper bound. Folding an arbitrary crossing functional to \(\mathcal F\) does not preserve its action on each nonmodular primary, and transformed kernels, distributions and quadratic overlaps remain outside the theorem.

## Completeness of the local hierarchy

The [crossing-completeness theorem](../work/crossing-completeness.md) proves that a positive measure with integer spin, support \(\Delta\ge g>0\), \(|J|\le\Delta\), one finite thermal moment at \(0<y_*<\sqrt3/2\), and every exact elliptic coefficient constraint has all-temperature convergence and full modular invariance. Local crossing analytically continues the thermal sum through any putative positive abscissa of convergence; positivity forbids that continuation unless the original sum already converges at every positive temperature.

For a fixed thermal height \(0<y<\sqrt3/2\), put

\[
h_y=\frac{\log(1/y)}{2\pi(1/y-y)}.
\]

When \(g>a+h_y\), the thermal crossing kernel is positive on the full support domain and bounds the moment at \(y\). On any closed subset of that domain, exactly one of two alternatives holds: an exact fully modular positive measure exists, or a finite combination of that thermal pair and elliptic coefficients has nonnegative action on every primary and strictly positive vacuum action. Compact normalized measures give the alternative; the convergence theorem removes any apparent loss of thermal normalization at infinite dimension.

This is completeness for a positive-measure relaxation at fixed \(c\), with no bound on the necessary derivative order. If every finite elliptic truncation together with the same coercive thermal equality is separately feasible with positive integer multiplicities, compactness also gives an integer modular limit on the closed domain. Strict exclusion of the chiral boundary is not preserved by this argument. Absence of a linear certificate alone does not establish integer finite feasibility. These distinctions prevent using the theorem as a proof of C.

The [boundary construction](../work/chiral-boundary-limit.md) makes the nonclosure explicit. At \(c=2\), for every finite derivative order there is a finite spectrum with positive integer multiplicities, strictly positive nonvacuum chiral weights, gap exactly \(1/2\), all elliptic constraints through that order, and the same thermal evaluation equality. Such spectra can converge in every positive-temperature Laplace transform to a fully modular discrete integer measure with chiral boundary atoms. The construction uses a positive nondegenerate-kernel decomposition of two self-dual bosons, finite truncation, boundary displacement, and an invertible dimension-adjustment map. Each finite spectrum fails full modular invariance; its modular limit violates strict chiral exclusion. This is neither an asymptotic counterexample nor a proof that another admissible spectrum with that fixed gap cannot exist.

The [global primal reassessment](../work/global-primal-reassessment.md) makes strict chiral exclusion part of an exact criterion. Fix \(c>1\), \(0<y<1\) and \(g>a+h_y\). Existence of a spectrum in \(\mathcal T_c\) with gap at least \(g\) is equivalent to

\[
\exists\,(Y_L)_{L\geq\lceil g\rceil},\quad Y_L>y,
\qquad\forall N\qquad\exists\mu_N,
\]

where each \(\mu_N\) is a finite positive integer primary measure with \(\Delta\geq g\), integer spin and \(|J|<\Delta\), accompanied by the prescribed unit vacuum. It satisfies every full mixed \(S\)-jet row at \(i\) through order \(N\) and the same coercive thermal pair at \(y\), each to residual at most \(1/N\). In addition its raw primary evaluations obey

\[
\begin{aligned}
B_{+,N}(Y_L)&=\int e^{-2\pi(yh+Y_L\bar h)}\,d\mu_N
\leq\tfrac12e^{-2\pi yL},\\
B_{-,N}(Y_L)&=\int e^{-2\pi(Y_Lh+y\bar h)}\,d\mu_N
\leq\tfrac12e^{-2\pi yL},
\qquad\lceil g\rceil\leq L\leq N.
\end{aligned}
\]

A unit atom with \(\Delta\leq L\) must then have \(\min(h,\bar h)\geq\log2/[2\pi(Y_L-y)]\). The shared schedule prevents boundary atoms in the integer compact limit; thermal coercivity and the complete mixed jet reconstruct all-temperature convergence and full modularity. Conversely, dominated convergence supplies a schedule for any exact strict spectrum, and finite spectral truncations supply the approximate witnesses. Each stage has finitely many constraints, but unbounded support size, energy, spin and multiplicity. This is neither a bounded finite-dimensional search nor a finite linear certificate. Choosing a different schedule at every stage would lose the conclusion. The criterion reformulates the missing uniform control; it does not derive it from the large-gap hypothesis.

A separate fixed-order test shows why high gap alone does not repair this problem. For fixed \(D\) and \(0<\varepsilon<1/12\), at every sufficiently large \(c\), append one unit primary \((h,\bar h)=(m+t,t)\), where \(m=\lceil(1/12+\varepsilon)c\rceil\) and \(0<t\leq1\), to the existing integer \(D\)-jet witness. Its normalized polynomial-moment residual is \(O_{D,\varepsilon}(a^{D/2}e^{-2\pi m})\). The quantitatively invertible anchor map cancels it by exponentially small energy shifts, keeping spins and integer multiplicities fixed. The complete mixed jet remains exact, and the gap is \(m+2t\), while any such boundary test at a fixed integer cutoff \(L>m\) and finite \(Y>y\) fails for sufficiently small \(t\). This family does not impose the extra thermal anchor, does not provide an all-order limit at fixed \(c\), and fails full modularity. It excludes a proposed finite-jet closure inference, not the possibility of high-gap compactness under the complete torus conditions.

There is now a [quantitative finite-order estimate](../work/quantitative-crossing.md). Positivity bounds the complexified crossing defect on a lens-shaped overlap domain; a conformal map and the Schwarz estimate turn vanishing elliptic coefficients through order \(D\) into a bound \(C e^{\Lambda c}q^{D+1}\), with explicit \(q<1\) at each fixed interior point. For a positive relaxation with gap at least \((1/12+\varepsilon)c\), exact thermal crossing at \(y=1/2\), and sufficiently large \(c\), the conservative choice \(D\geq\lceil4c\rceil\) gives

\[
|F(6i/5)-F(5i/6)|\leq C_*e^{-0.13c}.
\]

The constant \(C_*\) and the onset in \(c\) are explicit in the proof. A standard-library rational interval calculation verifies the numerical constants. Symmetric elliptic constraints suffice for this thermal consequence without assuming parity of the spectrum. This supplies uniform control at linear derivative order, but no gap contradiction or upper bound on the order of an exclusion certificate. Its thermal anchor differs from the numerical searches at \(y=1/\sqrt3\).

## Global integer correction

The [global correction audit](../work/global-integer-correction.md) tests the passage from approximate real-positive or rounded data to an exact integer modular spectrum. Its strongest conclusion uses only positive primary mass and exact thermal crossing. Let two spectra have the same central charge and exact unit vacuum, all-temperature convergence, and nonvacuum gaps at least \(g>a=(c-1)/12\). Write \(P_i(y)=\int e^{-2\pi y\Delta}\,d\mu_i\), \(N_i(D)=\mu_i([0,D])\), and \(H=N_1-N_2\), with spin summed out. Then

\[
\int_0^\infty H(D)e^{-tD}\,dD
=O\!\left(t^{-2}e^{-4\pi^2(g-a)/t}\right)
\qquad(t\downarrow0).
\]

If \(H\) is eventually nonnegative or eventually nonpositive, then \(H\equiv0\). Otherwise its positive and negative values both occur arbitrarily far out. Eventual sign makes one Jordan part of \(H(D)dD\) compactly supported. Exponential flatness first gives equal finite masses, then finite differences give equal moments of every order. The compact part's moment bound forces the other part into the same compact interval, where moment uniqueness proves equality. No integrality or parity is needed. Equality concerns total-dimension distributions only; it does not identify spin assignments.

Consequently, a bijective matching with fixed positive multiplicities between two such exact spectra cannot move every energy in one direction unless every energy shift vanishes. This does not require bounded shifts. The strict inequality \(g>a\) is essential to the flatness argument. A positive integer vacuum-free theta block exists at gap exactly \(a\); adding it to an eligible reference with gap at least \(a\), if one is available, gives a cumulatively dominant pair at the threshold. This conditional example supplies no unit-vacuum reference above the threshold.

For bounded shifts of rounded data, exact crossing gives a separate residual test. If \(P_{\rm ref}\) and \(P_{\rm tar}\) are exact positive spectra with the same unit vacuum and gaps at least \(g>0\), then at fixed \(c\)

\[
\frac{P_{\rm tar}(y)}{P_{\rm ref}(y)}-1
=O(e^{-2\pi g/y}).
\]

If the target keeps the rounded multiplicities and moves every energy by at most \(B<\infty\), its rounded mass \(P_m\) must therefore satisfy

\[
\left|\log\frac{P_m(y)}{P_{\rm ref}(y)}\right|
\leq2\pi By+O(e^{-2\pi g/y}).
\]

A nonunit limiting thermal amplitude or a relative error of order \(\sqrt y\) cannot be repaired in this way. No rounding of an eligible high-gap reference is shown to violate this necessary condition.

There is also a precise limitation of a direct infinite-dimensional Newton argument. Parameterize energy changes by \(\Delta_n\mapsto\Delta_n+b_nu_n\), \(u\in\ell^\infty\), with positive \(b_n\leq1\) chosen to preserve the strict chiral domain and a lower gap floor. The full crossing derivative is compact into \(C(K)\) on every fixed compact \(K\subset\mathbb H\), and also in the bounded holomorphic supremum norm on a specified complex neighborhood of \((x,y)=(0,1)\). It has infinite rank when infinitely many distinct energies exceed \(a\). It cannot map onto the closed span of its analytic columns, so no bounded right inverse exists there. The proof also supplies a quantitative finite-column approximation condition on any residual in the bounded-shift range. Stronger residual norms, loss of regularity and specially structured residuals remain outside this conclusion.

Upward rounding of a discrete real-positive reference preserves all-temperature convergence only if its unweighted counting series already converges at every positive temperature. A small smooth invertible transport of an absolutely continuous reference remains absolutely continuous. These are prerequisites for the tested construction mechanisms, not obstructions to every modular completion.

The [harmonic inversion test](../work/global-integer-correction.md#harmonic-inversion-and-coefficient-positivity) identifies a further limitation of controlling a correction through its modular function norm. Let \(E_t^*=\Lambda(1/2+it)E_{1/2+it}\), with \(\Lambda(s)=\pi^{-s}\Gamma(s)\zeta(2s)\), and take a nonzero even nonnegative smooth bump \(\beta\) supported on \([-\delta,\delta]\). The real fully modular packet \(H_T=\int_0^\infty\beta(t-T)E_t^*dt\), \(T>\delta\), obeys

\[
\|(1+\mathcal L)^mH_T\|_2^2
=O\!\left(T^{4m}\log^2T\,e^{-\pi T}\right)\longrightarrow0
\]

for every fixed nonnegative integer \(m\), where \(\mathcal L=-y^2(\partial_x^2+\partial_y^2)\). It also tends to zero in \(C^\infty\) on each compact modular region. Nevertheless, with \(E=\Delta-a=\cosh u\), its spin-one inverse density is

\[
\rho_{T,1}(E)\,dE=2C_\beta(u)\cos(Tu)\,du,
\qquad C_\beta(u)=\int\beta(v)\cos(vu)\,dv.
\]

On the energy interval \(I=\cosh U\) for any fixed nondegenerate compact interval \(U\subset(0,\pi/(2\delta))\), its total variation tends to \((4/\pi)\int_U C_\beta>0\), with equal limiting positive and negative mass. The scalar inverse is an ordinary finite signed measure, justified by integration by parts before exchanging the spectral integral and Laplace transform. All other spins have support \(E\geq|J|\) and finite thermal total variation at every positive temperature. Thus the packets have an actual signed continuous primary measure with integer spin, strict chiral support and no vacuum, not merely a formal inverse.

For a fixed positive modular reference whose spin-one density is bounded on this interval, one fixed rescaling of the bump makes the perturbed density have negative mass bounded away from zero as \(T\to\infty\). The continuous Di Ubaldo–Perlmutter reference at sufficiently large allowed \(c=48k+1\), reviewed in the linked note, supplies the threshold application with its exact unit vacuum. Closeness is measured by the difference \(H_T\); the vacuum-bearing reference itself is not in \(L^2\). This construction relaxes discreteness, stays at gap infimum \(a\), and fails positivity. It gives neither an admissible counterexample nor a uniform large-\(c\) correction estimate. In particular, no neighborhood defined only by finitely many of these modular Sobolev bounds can guarantee primary positivity there. Neither this audit nor cumulative-order rigidity proves C.

The [moment-matched construction](../work/global-integer-correction.md#moment-matched-integer-construction), with its [continuous-anchor refinement](../work/global-integer-correction.md#continuous-anchor-and-linear-moment-degree), supplies a conditional constructive result for a specific residual class. Fix \(c>1\). Start with a positive exactly modular, all-temperature reference having the unit vacuum, strictly nonchiral support, an already integer locally finite atomic part, and continuum in each spin beginning at \(L_J^0=\max(b_0,|J|)\), \(b_0\ge2\). Suppose its numerator has the uniform exterior reserve \(q_j(e)\ge m\sqrt e\,e^{\gamma\sqrt e}\) above a fixed calibration height \(E_*\), where \(\gamma\) is the universal kernel-growth constant in the proof. The continuum weights on every cell of width between \(1/2\) and \(1\) must also have one uniform doubling constant, the stated half-interval mass lower bound, and the absolute local-mass bound at quadrature degree

\[
T(L)=3+\max(E_*,L),\qquad
k(L)=\left\lceil K T(L)\right\rceil.
\]

Here \(K\) is fixed from the reference constants before testing the local-mass hypothesis. The precise resolution interval and sufficient lower bound are given in the linked proof. Under all these hypotheses, there is a fully admissible discrete positive-integer torus spectrum at the same charge, preserving the vacuum and with gap at least the reference gap.

The construction chooses consecutive spinwise cells with integer continuum mass and matches moments through \(k(L)\), using one unit-weight node per unit of cell mass. The [Gilboa–Peled theorem](https://arxiv.org/pdf/1507.01505v2), Theorem 1.1, supplies every sufficiently large prescribed node count under its doubling and local-mass condition. A complex input estimate for the full canonical kernel makes the induced error decay geometrically in the moment degree, with output envelope \(\sqrt e e^{\gamma\sqrt e}\). The bounded finite-measure inverse of the positive operator \(P_B\), together with an absolutely continuous anchor above the cutoff, prescribes the complete change exactly below it and cancels the scalar threshold. It produces no new exterior atoms and leaves previously processed intervals unchanged except for possible additional integer weight at shared endpoints. The anchor's signed direct continuum is included in the summable relative error budget. That budget preserves the continuous reserve until each cell is processed. The complete modular outputs converge in every exponentially weighted total-variation norm, so compact stabilization yields local finiteness and normal convergence preserves full modular invariance. No infinite ungrouped seed integral is used.

The anchor is obtained from the extended threshold row \(\zeta_B\). The entire scalar coordinate \(F_B(z)=\zeta_B(Bz^2,0)\) has \(F_B(0)=-1\) and fixed-disk bound \(e^{CB}\). The retained analytic propagation lemma therefore gives

\[
I_B=\int_{2B}^{3B}\zeta_B(E,0)^2\,\frac{dE}{E}\ge e^{-CB}.
\]

The scalar seed \(\zeta_B(E,0)\mathbf1_{[2B,3B]}dE/(EI_B)\) has threshold response one and variation at most \(e^{CB}\) after its low response is canceled. It replaces division by \(H_B\), including at cutoffs where \(H_B=0\). The resulting completion cost is \(e^{CB}\); the preceding selected-denominator construction and its larger degree remain valid but are no longer needed for this refinement.

The limiting actual reference already has integer surviving atoms; its scalar constant direction is continuous. The [actual doubling theorem](../work/cutoff-response.md#uniform-doubling-of-the-actual-continuum) now proves that finite-window nonnegativity implies positive density almost everywhere and one finite doubling constant \(D_{a,b}\) for all spins and all cells of width between \(1/2\) and one. At large output energy, the full numerator is uniformly comparable to the positive profile

\[
2D_a(e+|j|)D_a(e-|j|)
+2\cosh\!\left(2\pi\sqrt{\frac{3a}{10}(e+|j|)}\right),
\qquad
D_a(x)=\cosh(2\pi\sqrt{ax})-\cosh(2\pi\sqrt{(a-2)x}).
\]

After division by the physical weight, this profile is a positive mixture of shifted powers \((e-|j|)^{\pm1/2}\), multiplied by factors with bounded logarithmic derivatives on unit cells. Its tail doubling constant is at most \(Ce^{Ca}\). The remaining compact region has finitely many spins and finitely many analytic zeros of finite order, which gives a finite constant there. This argument does not bound the compact-region \(D_{a,b}\) effectively in charge. The tail reserve gives eventual local mass growth at each fixed charge, but the required initial absolute masses involving \(C(2D_{a,b})\) and the finite-window sign premise remain unproved. No reference satisfying every construction hypothesis or admissible counterexample sequence has been established.

Under the same sign premise, the [actual reference calibration](../work/global-integer-correction.md#actual-reference-calibration) removes a further parameter uncertainty. The first self-dual thermal derivative bounds its complete nonvacuum shifted-energy mass by \(\mathcal M(2\pi)\le Ce^{2\pi a}\); thermal inversion then gives \(\mathcal M(1)\le Ce^{4\pi^2a}\). The positive tail can use \(m=1\) above \(E_*=C_*a\). These bounds permit one absolute constant \(K\) in the refined construction's degree, fixed independently of the charge and admitted cutoff. Thus initial cells at \(L=O(a)\) need degree \(O(a)\), with smallest resolution length of order \(a^{-2}\). The absolute mass at those resolutions and the effective compact doubling threshold remain unverified for this general procedure. The following construction verifies prescribed counts by a different initial cell and moment coordinate.

### Integer completion from the actual finite sign window

The [small-cutoff calibration](../work/cutoff-response.md#small-cutoff-calibration), (T1)–(T34), is uniform for every \(1\le b<a/100\), subject to the actual definition \(H_b\ne0\). Positivity on the universal sign window bounds the full scalar coefficient and compact response by

\[
\log(2+|\lambda|+\mathcal U_a)
\le A\sqrt{ab}+Bb+C\log a.
\]

The proof retains all vacuum and pair inputs, every denominator and continued central coefficient, all theta preprocessing and the entire scalar rank moment. Combining this estimate with the full baseline lower bound gives

\[
q_{b,j}(e)\ge\tfrac12q_{C_a,j}(e)
\ge c_*a^{-3/2}e^{D_*\sqrt{ae}},
\qquad e\ge\max(R_*b,|j|),\qquad D_*=2\pi\sqrt{0.59},
\]

where \(R_*>1\) is absolute. Global nonnegativity is therefore equivalent to nonnegativity on the finite all-spin window \(b<e\le R_*b\). The absolute continuum mass up to every finite \(V\ge b\), individually and summed over spins, satisfies \(\log(2+M_{\rm abs}(V))\le A\sqrt{aV}+BV+C\log a\). This sharper scale is essential for the initial construction.

The [complete integerization theorem](../work/global-integer-correction.md#integer-completion-at-a-small-proportional-cutoff), (B1)–(B23), now proves that there is an absolute \(\kappa_0>0\) such that, for every fixed \(0<\kappa<\kappa_0\) and all sufficiently large allowed \(a=100K/31\), the actual conditions

\[
b=\kappa a,\qquad H_b\ne0,\qquad
q_{b,j}(e)\ge0
\quad\bigl(j\in\mathbb Z,\ \max(b,|j|)<e\le R_*b\bigr)
\]

imply the existence of \(Z\in\mathcal T_{12a+1}\) with \(\Delta_1(Z)\ge a+b\). The charge threshold is uniform over any fixed compact subinterval of \((0,\kappa_0)\). No independent initial-mass or doubling hypothesis remains.

The finite initial phase treats every \(|j|\le R_*b\) in a cell ending near \(U=8R_*b\). In \(x=\sqrt{E-|j|}\), the complete kernel is entire, the scalar rank term is linear, and both its threshold and rank contributions cancel under matched moments. A Bernstein ellipse has parameter at least \(\eta\sqrt{a/(U+1)}\). Its moment gain with \(k=\lfloor c_0\sqrt{aU}\rfloor\) dominates the full interval mass and continuous-anchor cost when the fixed ratio \(U/a\) is sufficiently small.

The upper half of each initial \(x\)-cell has exponentially large positive density. Elementary Chebyshev and variation bounds verify the exact prescribed-count criterion in [Kane, arXiv:1112.4900v3, Proposition 20](https://arxiv.org/pdf/1112.4900v3): for an interval measure of integer mass \(M\), \(\inf_{p\ge0,\deg p\le k,\operatorname{Var}p=1}\int p\,d\mu>1/2\) supplies exactly \(M\) unit nodes. Endpoint adjustment makes the cell mass integer. A common correction cutoff protects all initial rows. Subsequent unit cells use a separate arbitrary-energy ellipse estimate and \(k_{\rm tail}=O(a+L)\); their exponentially large masses verify the same criterion uniformly. Every complete correction has zero threshold, the prescribed low output and a summably small continuous exterior, including its signed remote anchor density.

Compact stabilization and convergence in every thermal total-variation norm give full \(S,T\) modularity, local finiteness, positive integer multiplicities, the unchanged unit vacuum and gap, and strict nonchiral support. The construction sums complete modular outputs. The actual finite sign premise and initial admitted definition remain unproved. A positive admitted sequence at a fixed ratio, or in a compact positive ratio interval, would contradict C; none has been established here.

## Ordinary measure constraint from the Hecke wave

The [Hecke wave note](../work/hecke-wave-route.md) gives a coupled low-spin condition on every fully modular high-gap target, including the exact integer class. Put \(a=(c-1)/12>2\), \(E=\Delta-a\), and \(F=\sqrt y|\eta|^2Z\). The canonical signed baseline

\[
B=F_{\rm MWK}+6\Theta,\qquad
\Theta=\sqrt y\sum_{m,n\in\mathbb Z}e^{-\pi y(m^2+n^2)+2\pi imnx}
\]

has the exact unit vacuum and cancels the MWK scalar atom \(-6\delta_0\). Its induced primary measure has local finite variation and absolute thermal convergence at every positive temperature. Its scalar continuum is regular at zero. Thus a target with shifted gap \(b>0\) gives \(U=F_{\rm target}-B\in L^2(\mathcal F)\). The baseline is signed; its positivity is not needed or asserted. Subtracting the positive Di Ubaldo–Perlmutter threshold reference directly would leave scalar and spinning atoms at \(E=0\), giving logarithmic divergence of this difference's squared norm.

For a prime \(p\), let \(T_p\) have its normalized factor \(p^{-1/2}\) and write \(\mathscr D=-y^2(\partial_x^2+\partial_y^2)\). The known Lindenstrauss–Venkatesh operator obeys

\[
\mathcal A_p=T_p-2\cos\!\left(\log p\sqrt{\mathscr D-1/4}\right),\qquad
V=\mathcal A_pU=\mathcal A_p\Pi_{\rm cusp}U,
\quad
\|V\|_2\leq2(\sqrt p+p^{-1/2})\|\Pi_{\rm cusp}U\|_2.
\]

The entire cosine includes eigenvalues below \(1/4\). Both terms have identical eigenvalues on constants and Eisenstein series, so the output is cuspidal without a parity assumption. The operator, norm bound and finite wave propagation are established prior work, directly checked in [Lindenstrauss–Venkatesh, arXiv:math/0503724v1, section 2](https://arxiv.org/html/math/0503724v1#S2) and [Booker–Strömbergsson–Venkatesh, section 3.1, (20)–(22)](https://math.stanford.edu/~akshay/research/bsv.pdf).

Assume \(b>p\), and let \(\nu_j=\mu_{{\rm target},j}-\mu_{B,j}\) denote actual primary measures. The note derives their wave action using the local wave equation and all-temperature total variation:

\[
\frac{V_1(pY)}{\sqrt{pY}}
=\int e^{-2\pi YE}\,
d\left[\nu_p-\Phi_{p,+*}\nu_1-\Phi_{p,-*}\nu_1\right]\!(E),
\qquad
\Phi_{p,\pm}(E)=
\frac{(p^2+1)E\pm(p^2-1)\sqrt{E^2-1}}2.
\]

This identity uses ordinary measures and does not exchange a harmonic series with its inverse transform. The energy variable on the right is \(p\) times the spin-one shifted energy of \(V\). Both proper maps satisfy \(\Phi_{p,+}\geq\Phi_{p,-}\geq E\). For a target in the exact integer class, the transported target difference is therefore a locally finite signed integer atomic measure supported on \(E\geq b\). No integrality of dimensions is assumed. On \((p,b)\), the measure in brackets is exactly minus the baseline defect. The fixed theta contribution cancels identically for prime \(p\).

Write \(q_{B,j}(u)=\sqrt{E^2-j^2}\,r_{B,j}(E)\) at \(E=j\cosh u\), with even extension. For any fixed nondegenerate compact interval \(I\Subset(0,\log p)\), and \(b>p\cosh(\sup I)\), the folded positive-rapidity inverse density of \(V\) is forced to be

\[
\begin{aligned}
D_{a,p}(u)
&=q_{B,1}(u+\log p)+q_{B,1}(u-\log p)-q_{B,p}(u)\\
&=\frac{\pi^2(p-p^{-1})e^{-u}}a
\exp\!\left(2\pi\sqrt{2ap}\,e^{u/2}\right)
\left[1+O_I(a^{-1/2})\right]>0.
\end{aligned}
\]

The last inequality holds uniformly on \(I\) for sufficiently large \(a\). The proof retains the exact vacuum null subtraction, finite regularized zeroth term and the full higher-denominator tail. It does not use the uniform-spin Kloosterman bound labelled conjectural in Keller–Maloney's Appendix B. All-temperature variation instead follows from the explicit higher-order density bound and smooth Fourier coefficients at any fixed height.

Every fixed-margin violating sequence eventually satisfies the displayed conditions with fixed \(p,I\). Thus its correction has a nonzero cuspidal part with this prescribed inverse density. An ordinary \(L^2\) constant-plus-Eisenstein correction of \(B\) cannot produce such a target. The raw local inverse density alone gives no norm lower bound.

The [bounded thermal extension](../work/hecke-wave-route.md#bounded-thermal-test-and-exponential-cuspidal-rate) obtains a norm estimate by controlling the actual target contribution. For fixed prime \(p\), the complete baseline thermal response is

\[
H_{a,p}(t)=\int_0^\infty e^{-2\pi pt\cosh u}D_{a,p}(u)\,du
\sim \frac{\pi^2(p^2-1)t^{5/2}}{\sqrt2\,a^{5/2}}
e^{2\pi(a-1)/t},
\]

uniformly on each fixed compact positive-height interval. Here \(D_{a,p}\) is the baseline defect formula extended to all rapidities, not a claim that the target defect is known at every energy. The saddle moves to \(p\cosh u=a/t^2+O(1)\), so the previous compact-rapidity asymptotic cannot simply be integrated. An exact null-term factorization retains the cancellation of the leading exponentials. The full higher-denominator tail is bounded by \(O(a^{3/2}e^{\pi a/(2t)})\).

For the shifted primary sum \(M_a(t)=\sum_\alpha d_\alpha e^{-2\pi t(\Delta_\alpha-a)}\), positivity and exact thermal crossing give \(M_a(1)\leq Q(a,b)e^{2\pi a}\), with \(Q=O_\varepsilon(1)\) under a fixed margin. Discarding the positive transported spin-\(p\) term and bounding both negative spin-one terms by \(\Phi_{p,\pm}\geq E\) yields

\[
\frac{V_1(pt)}{\sqrt{pt}}
\geq H_{a,p}(t)-2Q(a,b)e^{2\pi a-2\pi b(t-1)},
\qquad t\geq1.
\]

The fixed strip functional \(\mathcal L[V]=\int_Y^{Y+d}V_1(pt)/\sqrt{pt}\,dt\), \(Y>1,d>0\), has norm at most \(\sqrt{dY+d^2/2}\). Its baseline response is asymptotic to \(\pi(p^2-1)Y^{9/2}e^{2\pi(a-1)/Y}/(2\sqrt2\,a^{7/2})\). For a target with \(g\geq(1/12+\varepsilon)c\), set \(b=\varepsilon c+1/12\). Every fixed \(Y>1/(12\varepsilon)\) makes the complete negative target integral exponentially smaller when \(0<\varepsilon<1/12\). Taking the central-charge limit before optimizing \(Y\) proves

\[
\boxed{
\liminf_{c\to\infty}\frac1c
\log\!\left(1+\|\Pi_{\rm cusp}(F_{\rm target}-B)\|_2\right)
\geq2\pi\varepsilon,\qquad 0<\varepsilon<1/12.
}
\]

The limit inferior is along any hypothetical sequence with that fixed margin. This is a bounded functional estimate on the actual correction, and does not infer a norm from unsmoothed inverse density. It needs positivity and exact modularity but not integrality. No contradictory upper norm estimate is proved.

The [canonical subtraction comparison](../work/remainder-rate-route.md#canonical-vacuum-subtraction) now relates this ordinary baseline to the cutoff remainder. For fixed \(a_0>2\), \(a\geq a_0\), and \(0<\eta<\sqrt3/2\), it proves

\[
\|B_a-P_{a,\eta}\|_2
\leq C_{a_0,\eta}+C(a-a_0)e^{2\pi a\eta}.
\]

The MWK charge difference is an ordinarily convergent Poincaré sum: the difference of its regulated seeds gains one power of height. Removing the cutoff leaves only seed heights below \(\eta\). On the fundamental domain the identity coset vanishes, and the remaining sum is bounded by a multiple of \(E_{3/2}-y^{3/2}\in L^2\). This extends the earlier compact-height scalar comparison to the full norm; the scalar threshold atom is cancelled by the fixed theta term.

Consequently, for each full or orthogonal spectral projection \(\Pi\),

\[
\lim_{\eta\downarrow0}\limsup_{c\to\infty}
\frac{\log(1+\|\Pi(F-P_{a,\eta})\|_2)}c
=\limsup_{c\to\infty}
\frac{\log(1+\|\Pi(F-B_a)\|_2)}c.
\]

At every fixed \(\eta<\min(\sqrt3/2,12\varepsilon)\), the cuspidal limit-inferior lower bound transfers as well. It can be strengthened to the even cuspidal projection for either subtraction: average the target with its reflection, apply the positive real-multiplicity theorem, and use that both references are even. This imposes no parity on the original target. Conversely, the established cutoff noncuspidal lower rate \(1.0397\pi\sqrt{\varepsilon/3}\) transfers to \(F-B_a\). The available full upper rate remains \(\pi/(3\sqrt3)\); it supplies no contradiction. These statements compare the specified canonical subtractions, not arbitrary charge-dependent signed modular additions.

The [growing-prime test](../work/hecke-wave-route.md#ceiling-of-the-single-thermal-comparison-with-a-growing-prime) also treats \(p/a\to r\in(0,\kappa)\), \(b/a\to\kappa\in(0,1)\), at fixed \(Y>1\). Its full baseline action is

\[
\mathcal B(r,Y)=\sup_{e\geq r/2}
\left[2\sqrt e-Y\left(e+\frac{r^2}{4e}\right)\right]\leq\frac1Y.
\]

The available upper-bound action on the negative target term is

\[
\mathcal N(r,Y)=1-\inf_{z\geq\kappa}
\left[(Y-1)z+\frac{Yr^2}{4z}\right].
\]

For \(1<Y\leq1/\kappa\), one has \(\mathcal B\leq\mathcal N\); for \(Y>1/\kappa\), the signal satisfies \(\mathcal B<\kappa\). Thus this prime scaling and the same thermal mass estimate cannot improve the fixed-prime limiting rate. The target action is only an upper bound, so the comparison makes no assertion about the actual amount of cancellation. Arbitrary bounded wave functionals and stronger physical tail estimates remain open.

Finally, [finite-prime compatibility](../work/hecke-wave-route.md#compatibility-of-several-primes) is automatic on ordinary rapidity measures: with \(H_pQ_j=Q_{pj}+\mathbf1_{p\mid j}Q_{j/p}\), \(W_p=\tau_{\log p}+\tau_{-\log p}\), and \(R_p=(H_p-W_p)Q\), all the \(H_p,W_q\) commute. Hence \((H_p-W_p)R_q=(H_q-W_q)R_p\), even for nonmodular input sequences. The prescribed baseline defects satisfy all such overlaps automatically. Each finite measure test requires threshold support at its finitely many involved spins, supplied eventually by the growing gap; no all-spin uncensored-support assumption is added. Existence of one common square-summable cusp coefficient sequence and positivity of the final spectrum remain separate, unresolved conditions.

## Angular consequence and a conditional norm criterion

For a hypothetical sequence with gap at least \((1/12+\varepsilon)c\), define the fixed-spin canonical mass \(M_J(y)=\sum_{J_\alpha=J}d_\alpha e^{-2\pi y\Delta_\alpha}\), with \(M(y)\) the sum over spins. The [angular integral derivation](../work/angular-integral-route.md) proves, for fixed \(0<y<y_0\) and uniformly for \(|J|\le K\sqrt a\),

\[
\frac{M_J(y)}{M(y)}
=\frac{y^{3/2}}{\sqrt{2a}}
\exp\!\left(-\frac{\pi y^3J^2}{2a}\right)[1+o(1)].
\]

It uses positivity, integer spin, and full modular crossing, with no positive twist-gap or parity hypothesis. Within these spin sectors the dimension concentrates at \(\Delta/c=(1+y^{-2})/12\). The resulting conditional scalar-gap coefficient \(7/36\) does not exclude arbitrarily small positive margins above \(1/12\).

There is also a precise condition on the modular completion. Subtract from the reduced partition function \(F\) a locally finite modular sum \(P_{c,\eta}\) of the vacuum, using a smooth seed-height cutoff \(\eta\), and set \(R_{c,\eta}=F-P_{c,\eta}\). This remainder is square-integrable for the hypothetical high-gap sequence. The family-dependent rate

\[
\Gamma[\{Z_n\}]
=\lim_{\eta\downarrow0}\limsup_{n\to\infty}
\frac1{c_n}\log\!\left(1+\|R_{c_n,\eta}\|_2\right)
\]

exists and is independent of the compatible cutoff shape. A gap margin \(0<\varepsilon<1/12\) forces

\[
\Gamma[\{Z_n\}]\ge2\pi\varepsilon.
\]

The [remainder analysis](../work/remainder-rate-route.md) now locates this growth more precisely. For every fixed \(Y>\max(1,(12\varepsilon)^{-1})\) and fixed cutoff \(0<\eta<1/Y\), the norm on the cusp above \(Y\) has exact exponential rate \(\pi/(6Y)\). Consequently, for \(0<\varepsilon<1/12\), the full rate \(\Gamma\) equals its rate on the fixed compact region below \(Y\).

A weaker sufficient criterion only uses the orthogonal projection \(\Pi_{\mathrm{nc}}\) onto the constant and Eisenstein components. Define \(\Gamma_{\mathrm{nc}}\) by the same successive limits as \(\Gamma\), replacing \(R\) by \(\Pi_{\mathrm{nc}}R\). The [growing scalar functional](../work/growing-scalar-route.md) gives the strongest reviewed necessary rate:

\[
\frac{10397}{10000}\pi\sqrt{\varepsilon/3}
\leq\Gamma_{\mathrm{nc}}\leq\Gamma,
\qquad \varepsilon>0.
\]

The [first bounded scalar functional](../work/scalar-positivity-route.md) gave the coefficient one in front of \(\pi\sqrt{\varepsilon/3}\), already exceeding \(2\pi\varepsilon\) for \(0<\varepsilon<1/12\). Put \(E_0=\varepsilon c+1/12\). For scalar mass \(B(t)=\sqrt t\int_{E\geq E_0}e^{-2\pi Et}\,d\mu_0(E)\), a positive shift obeys \(B(t+s)\leq\sqrt{(t+s)/t}\,e^{-2\pi E_0s}B(t)\). Integrating on a fixed height interval gives a functional bounded in the projected norm. The completion violates its sign when \(t>(12\varepsilon)^{-1/2}\). A fixed odd-order product of the same shifts cannot improve that exponent.

The growing construction uses \((z-q)(z-q/2)^{2n}\), with \(q=e^{-2}\), \(z=e^{-2E/(\varepsilon c)}\), and degree asymptotic to \(\pi\sqrt{\varepsilon/3}\,c/25\). Its coefficient absolute sum is normalized to one, paying the full exponential cost. The denominator-one vacuum orbit has an exact positive scalar density; all other images and cutoff omissions have uniformly smaller exponential rates. A rational certificate separates a positive interval below the gap from the entire allowed tail. This proves the factor \(1.0397\) above; it is not a sampled optimum or a claim of optimality.

For each ordinary square-integrable cutoff remainder, write \(m=(3/\pi)\int_{\mathcal F}R\,d\mu_{\mathrm{hyp}}\) and \(R_0(y)=\int_{-1/2}^{1/2}R(x+iy)\,dx\). The exact scalar identity is

\[
\|\Pi_{\mathrm{nc}}R\|_2^2
=\frac{\pi}{3}|m|^2
+\frac12\int_0^\infty|R_0(y)-m|^2\,\frac{dy}{y^2}.
\]

Thus proving \(\Gamma_{\mathrm{nc}}=0\) for every hypothetical violating sequence at each fixed \(0<\varepsilon<1/12\) would prove C; larger margins are covered by choosing a smaller one. **This vanishing-rate estimate is unproved.** Separate positivity bounds on the actual scalar mass and the completion do not control their mean-subtracted difference in this norm.

The available upper estimate remains \(\Gamma_{\mathrm{nc}}\leq\pi/(6y_0)\). With \(\kappa=10397/10000\), it only yields the gap coefficient \(1/12+1/(9\kappa^2)\approx0.186122\), giving no improvement on the published universal all-spin bound. It still permits arbitrarily small fixed positive margins.

The [quadratic overlap audit](../work/research-log.md#eighteenth-continuation-actual-quadratic-overlap) quantifies what a stronger upper estimate would require. On the standard fundamental domain, fix \(0<\eta<y_0\), write \(N=F-V\), \(W=P_{c,\eta}-V\), and regard their restrictions as square-integrable quotient functions. Then \(R=N-W\), \(W\geq0\), and both \(\|W\|_2\) and \(\|\Pi_{\mathrm{nc}}W\|_2\) have exact exponential rate \(\pi/6\). Set \(n=\Pi_{\mathrm{nc}}N\), \(w=\Pi_{\mathrm{nc}}W\). For a sequence with \(\delta=\lim(g-a)/c\in(0,1/12)\), suppose the proposed bound \(\Gamma_{\mathrm{nc}}\leq2\pi\delta\) held. Choose \(\eta<\min(y_0,12\delta)\) and put \(k=\pi/6-2\pi\delta>0\). It would force

\[
\frac{\|n-w\|_2}{\|w\|_2}\leq e^{-kc+o(c)},
\qquad
0\leq1-\frac{\operatorname{Re}\langle n,w\rangle}
{\|n\|_2\|w\|_2}
\leq e^{-2kc+o(c)}.
\]

These are conditional requirements, not proved physical estimates. The exact quadratic identity retains the mixed overlap. Positive Gram matrices alone do not provide this exponential matching; the full product also has spectrum-dependent vacuum-primary terms that can grow at the cusp when the gap lies between \(a\) and \(2a\).

The [variational analysis](../work/scalar-variational-route.md) now proves a limit on this denominator-one mechanism. Let \(\mathcal B(\varepsilon)\) optimize the exponential rate of positive action on the denominator-one orbit, divided by the exact operator norm on the full noncuspidal space, over functionals supported in any one fixed compact height interval whose primary kernel is nonpositive for \(E\geq E_0\). Then

\[
1.0397R\leq\mathcal B(\varepsilon)\leq2R,
\qquad R=\pi\sqrt{\varepsilon/3}.
\]

The upper bound allows arbitrary \(c\)-dependent real \(L^2\) weights on that interval, with no degree or coefficient restriction. Subtracting the Laplace kernel at \(E_0\) gives a finite global norm involving \(\log[(E+E_0)^2/(4EE_0)]\), which bounds the signal by the low-energy density. The associated incomplete-Eisenstein Gram operator is identity plus a compact operator with no kernel. Consequently the explicit scalar Cauchy–Schwarz cost and the exact operator norm are uniformly equivalent on each fixed interval; their ratio cannot hide an exponential improvement.

The [physical-overlap investigation](../work/physical-overlap-route.md) extends the same ceiling to the entire scalar vacuum cutoff completion. Every modular denominator has a positive continuum. Subtracting the fixed \(a=0\) vacuum seed makes the orbit difference ordinarily absolutely convergent; its zeroth-order terms cancel before integration. This gives an exact transfer from the complete positive continuum to the cutoff completion. On any one fixed compact height interval, the normalized transfer error has rate at most \(\pi\eta/6\), which vanishes when the cutoff is removed after the central-charge limit. No regularized threshold atom is silently inserted.

Thus even all scalar vacuum denominators together retain the upper certification rate \(2R\), below the available physical norm upper bound for \(0<\varepsilon<1/36\). Further optimization of this mechanism cannot prove C with that upper bound. This is a method ceiling, not an upper bound on \(\Gamma_{\mathrm{nc}}\) or a feasible high-gap spectrum. Additional physical overlap information, nonzero-spin coupling, and moving supports with separately controlled exact norms remain outside it. The scalar variational note also gives an exact general-polynomial formulation with the coefficient cost retained; no optimum or attainability of \(2R\) is asserted.

There is additional exact angular information. For arbitrary real nodes \(x_j\), with \(E_\alpha=\Delta_\alpha-a\), the primary matrix

\[
(K_y)_{jk}=\sum_\alpha d_\alpha e^{-2\pi yE_\alpha}
e^{2\pi iJ_\alpha(x_j-x_k)}
\]

is positive semidefinite and obeys \(K_{y+s}\preceq e^{-2\pi E_0s}K_y\). Nevertheless, a positive periodized \(S\)-vacuum density, truncated below \(E_0\), satisfies all these matrix inequalities and differs from the untruncated periodized profile by exponentially small absolute normalized error whenever \(y\sqrt{12\varepsilon}<1\). It therefore retains the central Gaussian limit. Quantile discretization imposes unit integer multiplicities, local finiteness, all-temperature convergence, the required gap and strict chiral exclusion, while preserving that leading comparison.

Adding the exact vacuum to this comparator does not make it modular. At \(1/2+iy\), fixed \(c\) and \(y\downarrow0\), its reduced function grows at most polynomially; exact modularity would require \((2\sqrt y)^{-1}e^{\pi a/(2y)}\). This explicit failure isolates the missing information in the leading central-arc tests. The comparator supplies no exact thermal-crossing identity or counterexample, and no improved physical remainder upper bound has been derived.

The [rational-cusp investigation](../work/rational-cusp-route.md) derives stronger necessary data directly from modularity under a violating gap. At \(p/q+iy\), transformed height \(Y=1/(q^2y)\geq1\), the exact vacuum image determines the primary angular sum with an explicit all-spin error. On the grid \(p/Q\), take \(y=\lambda/Q^2\), with fixed \(0<\lambda<1\). The primary Gram matrix normalized by its diagonal obeys

\[
\|G-I\|_{\mathrm{op}}
\leq C_\varepsilon(Q-1)
\exp\!\left[-\frac{3\pi aQ^2}{2\lambda}\right].
\]

This is uniform even if \(Q\) grows with \(c\), and gives exponentially accurate spin-residue equidistribution. For \(0<\varepsilon<1/12\), the normalized gap-shift matrix also approaches the identity when the relative height shift is fixed and both heights remain below \(Q^{-2}\). Local rational arcs have a uniform Gaussian profile on scale \(q y^{3/2}/\sqrt a\). These estimates supply necessary angular information but no negative eigenvalue or contradiction; nearly coincident points within arcs require separate control.

A distinct exact construction shows the limitation of fixed finite evaluations. Fix \(m\geq2\) and finitely many distinct heights \(y_j<\min(m^{-2},(12\varepsilon)^{-1/2})\). For all sufficiently large real \(c\), a finite positive integer primary spectrum with gap at least \((1/12+\varepsilon)c\), strict chiral exclusion and the exact vacuum satisfies every selected crossing equation at \(p/m+iy_j\), for \(0\leq p<m\). Positive residue targets are realized by energy tiers near \(a/y_j^2\). After rounding multiplicities to integers, exponentially small energy shifts solve the finite equations exactly by a uniformly invertible Jacobian. The witness is nonmodular and fails the self-dual thermal derivative identity. No open arc, growing set of evaluations or extra derivative is matched by this construction.

The [positive rational-arc model](../work/rational-arc-model.md) addresses leading profiles on open shrinking arcs through a different, infinite spectrum. For every fixed \(Q\geq2\) and positive \(\varepsilon\), at a sufficiently small fixed \(y>0\), it constructs both positive continuous and unit-integer discrete primary spectra with the proposed gap. With the exact vacuum added, they reproduce every principal vacuum image at \(x=p/q+u/\sqrt c\), \(q\leq Q\), bounded \(u\), with relative error \(e^{-\kappa c+o(c)}\). The comparison uses the exact image and null factor, rather than its less accurate Gaussian approximation.

The construction starts with the joint density of denominators \(1,\ldots,Q\). Subtracting the \(a=0\) baseline gives an ordinary convergent orbit identity and removes a divergent scalar zeroth-order term. After gap truncation, denominator one dominates unless one chiral energy is small; every remaining negative defect has \(|J|>E_0/2\). At the same energy, a positive packet with spin polynomial

\[
z^J\left(1+z^{-\operatorname{sgn}J}
+\cdots+z^{-(\ell-1)\operatorname{sgn}J}\right)^{\lfloor\delta c\rfloor},
\qquad \ell=\operatorname{lcm}(1,\ldots,Q),
\]

cancels each defect without leaving the physical spin domain, for sufficiently small fixed \(\delta>0\). The packet vanishes to order proportional to \(c\) at each noncentral selected rational. Its central thermal cost is included and remains below that principal profile. All-spin integrated estimates prove convergence at every temperature. Spinwise quantile discretization gives unit multiplicities and local finiteness, with a uniform angular error bounded by \(C_y(1+E_0)e^{-2\pi yE_0}\).

Both arc models are explicitly nonmodular. At fixed constructed \(c\) and \(y\downarrow0\), a localized odd-spin defect forces the positive repair to grow at least as \(C y^{3/2}e^{\pi a/(16y)+o(1/y)}\); the signed pre-repair discrepancy and integerization error are only polynomial. Exact thermal crossing instead requires a decaying heavy correction. Thus positivity, integrality and finitely many leading rational-arc profiles are compatible with a large gap. The proved comparison bounds do not reach the much finer absolute transformed-heavy error required by modularity. The theorem concerns fixed \(Q\), fixed height and bounded scaled arcs, and gives no physical remainder norm upper bound.

The [cusp-coupling extension](../work/cusp-coupling-route.md) adds the exact self-dual first derivative and finitely many fixed thermal crossing pairs to the finite rational-grid system. Fix a grid denominator \(m\geq2\), finitely many grid heights in \((0,m^{-2})\), and finitely many additional thermal heights in \((0,1)\). Their nonempty union has maximum \(U<1\). The resulting positive integer relaxation has the sharp supremum gap slope

\[
\lim_{c\to\infty}\frac{G_{\rm fin}(c)}c
=\frac{1+1/U}{12}.
\]

The upper bound holds even for positive measures: the ratio of the thermal crossing kernel at \(U\) to the derivative kernel is eventually increasing. The vacuum rates then force the shifted gap to be at most \(a/U+O_U(1)\). For the lower bound, a new scalar tier with shifted energy \(\beta a\), \(0<\beta<1/U\), supplies the derivative while contributing exponentially little to the normalized hot equations. The full coupled matrix and energy Jacobian remain invertible. Rounding multiplicities and correcting the energies gives exact finite integer witnesses for every sufficiently large real \(c\), with gap \((1+\beta)a+o(1)\).

Unlike the earlier finite witness, these spectra obey the exact derivative mass bound. They therefore attain the physical absolute transformed-heavy error estimate at every sampled cusp point, as well as exact crossing there. They match no open arc and fail full modularity. Each fixed system has optimal slope greater than \(1/6\); the infimum over fixed anchors approaching one is \(1/6\). No uniform theorem is claimed for anchors moving with \(c\), and endpoint attainment at finite \(c\) is not needed.

The [moving-anchor theorem](../work/moving-anchor-route.md) closes the single-anchor limit left outside that fixed-height argument. Let \(0<U(c)<1\), \(U(c)\to1\), and \(s_c=-\log U(c)>0\). With the exact first derivative and the crossing pair at \(U(c)\), even while retaining any fixed finite hot cusp system of the preceding type, the gap supremum satisfies

\[
a+R_c-O(a^{-1})\leq G_{\rm mov}(c)\leq a+R_c,
\qquad R_c=a+O(1+a s_c),
\qquad \frac{G_{\rm mov}(c)}c\longrightarrow\frac16.
\]

Here \(R_c\) is the unique large root of the exact derivative-normalized anchor equation specified in the note. This holds for every positive approach rate, including rates faster than any exponential. Subtracting the redundant derivative and dividing by the kernel derivative at \(R_c\) gives a uniformly almost affine second equation. Two scalar energies at \(R_c\pm a^{-1}\) admit positive weights, and their energy Jacobian costs only \(O(a)\); integer rounding is then corrected exactly. The apparent \(c^{-1/2}\) obstruction of the earlier separated-tier construction is therefore a conditioning artifact.

The root offset changes on the scale \(a s_c\). Writing \(d_{\rm vac}=2e^{-2\pi}/(1-e^{-2\pi})\), one has \(R_c-a\to d_{\rm vac}+2/\pi\) when \(a s_c\to0\), whereas \(R_c-a/U(c)\to d_{\rm vac}+1/\pi\) when \(a s_c\to\infty\). The note gives the uniform finite crossover formula and keeps cancellation between opposite exponential branches, essential for arbitrary approach rates. Strict \(U(c)<1\) matters: at exactly one the crossing pair is an identity.

For each fixed number of coalescing anchors, Newton divided differences turn the exact crossing evaluations into an analytic deformation of odd derivative rows. The reserved energy Jacobian in the finite-jet theorem then gives exact integer witnesses within a charge- and order-dependent radius. Diagonalization supplies some increasing anchor count and uniformly coalescing heights with gap slope \(1/6\). It does not prescribe either growth rate, and the higher derivative identities at the undeformed point need not remain exact. All these witnesses are finite and explicitly nonmodular.

The cusp-coupling note also proves a separate obstruction to every nonnegative additive repair of the specified gap-truncated finite-denominator signed continuum, with fixed \(Q\geq2\) and \(E_0=\varepsilon c+1/12\). At odd integer spins with \(J/c\to j>\varepsilon\), its negative edge has integrated mass of exponential rate \(\pi\sqrt{j/24}\) per \(c\). Any nonnegative addition making the measure positive must cover this edge. Its reduced thermal mass \(\mathcal H_c(y)\) consequently satisfies

\[
\liminf_{c\to\infty}\frac1c\log\mathcal H_c(y)
\geq H_\varepsilon(y)
:=\sup_{j\geq\varepsilon}
\left(\pi\sqrt{j/24}-2\pi yj\right).
\]

For sufficiently small fixed \(y\), this rate is \(\pi/(192y)\). It exceeds both the signed baseline's discrepancy rate and the physical absolute heavy allowance \(\pi/6-2\pi\varepsilon(1/y-1)\). Thus every such positive additive repair fails absolute thermal crossing precision at those heights, independently of its spin correlations or its behavior on other arcs. The preceding quantile discretization has exponentially smaller thermal error and inherits the obstruction. General signed redistribution remains possible. If it attains the required absolute precision, its positive and negative thermal variations must both pay this rate. These are restrictions on repairs of a specified baseline, not on every positive integer spectrum, and they give no upper bound on the actual modular remainder norm.

The [full scalar-crossing audit](../work/scalar-crossing-route.md) makes the necessary cancellation explicit in a different, regularized completion. Put \(E=\Delta-a\). Its MWK vacuum scalar continuum is strictly positive for \(a>2,E>0\), while a violating gap makes the actual scalar measure vanish for \(0<E<\varepsilon c+1/12\). On that interval their signed difference is exactly the negative vacuum continuum. For any \(0<u_1<u_2<12\varepsilon\), the absolute correction mass on \([u_1a,u_2a]\) has exponential rate \((\pi/3)\sqrt{u_2}\) per central charge. This inverse-Laplace density rate is not an automorphic norm rate.

The audit also bounds a transformed heavy contribution uniformly and identifies the unproved Mellin interchange and central-charge-dependent spectral amplitudes in the inspected scalar formulas. Neither the negative correction nor those amplitudes has been ruled out by the torus assumptions. The regularized MWK remainder is distinct from the ordinary cutoff remainder in the norm identity above.

The [integral-functional investigation](../work/scalar-functional-route.md) rules out two specified repairs of the logarithmic scalar kernel. With \(t=2\pi\sqrt{2E}\), a compactly supported real-radius distribution cannot produce a nonzero kernel admitting a pointwise exponential majorant with decay rate strictly greater than one. Noncompact signed radius measures with the stated finite logarithmic-square moment cannot even satisfy \(\int_1^\infty e^{Bt}|K(t)|\,dt<\infty\) for \(B>1\). The noncompact theorem obstructs absolute pairing with the continuous Cardy tail for \(c>7\); it does not prove divergence for every individual discrete scalar spectrum. An explicit Gaussian weight cancels the unknown constant and yields an eventually positive kernel, but its tail fails that absolute-convergence test.

Compactly supported height functionals instead give exponential decay in \(E\) and a finite exact vacuum action. However, exact annihilation of every smooth Eisenstein packet forces such a functional to vanish: its entire Mellin transform has finite exponential type, while the scattering poles would impose zeros of order \(R\log R\) inside radius \(R\). The theorem concerns cancellation over the full packet space, which has not been identified with the space of physical remainders.

The [noncompact theta construction](../work/theta-functional-route.md) gives a nonzero exact annihilator. Its height weight has polynomial factors multiplying \(e^{-\pi y}\) at infinity and \(e^{-\pi/y}\) at zero. It kills the constant and every Eisenstein packet and consequently acts as zero on every ordinary modular \(L^2\) remainder. For \(E>0\), its scalar primary action is

\[
k(E)=\frac{t^2}{32\sinh^2(t/2)}
\left(3-t\coth(t/2)\right),
\qquad t=2\pi\sqrt{2E},
\qquad k(0)=\frac18.
\]

The kernel is eventually negative, but its ordinary vacuum integral diverges for \(c\geq7\); for \(1<c<7\), the vacuum action has the sign compatible with cancellation by sufficiently heavy primaries. Every finite polynomial extension of this completed-zeta ansatz retains the same divergence boundary. The exact remainder identity cannot be split into separately divergent physical and completion integrals. The construction is a radius derivative of an existing theta identity, with its normalization and sign derived in the work note.

Two converse results cover larger specified classes. Let \(W(s)=\int_0^\infty\psi(y)y^{s-2}\,dy\), suppose \(W(s)+\varphi(s)W(1-s)=0\) for the modular Eisenstein scattering coefficient \(\varphi\), and assume absolute endpoint envelopes \(\operatorname{poly}(y)e^{-Ay}\) at infinity and \(\operatorname{poly}(y^{-1})e^{-B/y}\) at zero, with \(A,B>0\). Constant annihilation then follows automatically. The conclusions for a nonzero weight are:

| Endpoint hypothesis | Necessary condition |
| --- | --- |
| Locally integrable weight with the stated zeroth-order envelopes | \(AB\leq4\pi^2\), by forced zeta zeros and Jensen's formula in the [endpoint audit](../work/theta-source-audit.md). |
| Smooth weight with the same \(A,B\) bounding every Euler derivative, with derivative-dependent polynomial powers | \(A\leq\pi\), by the [smooth converse](../work/hardy-scalar-route.md). |

For the second result, absolute Möbius summation produces a radial \(L^1(\mathbb R^4)\) function. Mellin continuation, cancellation of all relevant zeta zeros, and a justified contour shift identify it with its own Fourier transform. Hardy uncertainty then excludes \(A>\pi\), for every \(B>0\). The explicit theta example attains \(A=B=\pi\).

Strict margins \(A,B>2\pi a\) suffice for absolute pairing with the full physical scalar partition function. The first converse excludes nonzero weights with these margins for \(c\geq13\), and the smooth converse excludes them for \(c\geq7\). Finite absolute action alone implies neither a pointwise envelope nor derivative bounds, so these two arguments by themselves cover only their stated classes.

The [ordinary-integral converse](../work/integrable-scalar-route.md) now removes that regularity restriction. For any admissible spectrum at fixed \(c\geq7\), every measurable weight satisfying

\[
\int_0^\infty|\psi(y)|F_0(y)\frac{dy}{y^2}<\infty,
\qquad
W(s)+\varphi(s)W(1-s)=0
\quad(\Re s=\tfrac12)
\]

vanishes almost everywhere. Thus no nonzero such weight can have absolute action on the full physical scalar function and annihilate every Eisenstein packet. The [fixed-\(c\) cusp proof](../work/scalar-cusp-route.md) supplies the necessary endpoint lower bound:

\[
F_0(y)\sim\frac{y}{\sqrt{2a}}e^{2\pi a/y}
\quad(y\downarrow0),
\qquad
F_0(y)\sim\sqrt y\,e^{2\pi ay}
\quad(y\to\infty).
\]

Absolute action is therefore equivalent to two exponential weighted \(L^1\) conditions, including their exact polynomial factors. The measurable Möbius transform lies in radial \(L^1(\mathbb R^4)\); a Gaussian-damped Mellin inversion proves Fourier self-duality without derivative bounds. A critical weighted uncertainty theorem then forces zero even at \(c=7\). For \(1<c<7\), the explicit theta weight has finite absolute full-scalar action, so this transition is sharp for the stated class.

The [hot-end extension](../work/integrable-scalar-route.md#critical-small-height-bound) strengthens the underlying measurable theorem. Suppose an exact packet annihilator has

\[
\int_1^\infty|\psi(y)|y^{-3/2}e^{Ay}\,dy<\infty,
\qquad
\int_0^1|\psi(y)|y^{-1}e^{B/y}\,dy<\infty,
\qquad A,B>0.
\]

It vanishes whenever \(\max(A,B)\geq\pi\), including equality. Self-duality makes the measurable Möbius transform Schwartz. Two theta inversions and a radial projection transfer the hot weighted moment to the same critical four-dimensional uncertainty bound. Thus a nonzero exact annihilator with polynomial exponential envelopes also has \(\max(A,B)\leq\pi\), without derivative assumptions; this sharpens the preceding envelope conclusions.

The [vacuum-subtraction application](../work/integrable-scalar-route.md#vacuum-subtraction-and-positive-summation) retains one cold moment \(A>0\), but no absolute cold vacuum action. Removing the two scalar vacuum terms leaves the hot asymptotic unchanged. At \(c\geq7\), absolute height interchange with the nonvacuum primary sum therefore forces \(B=2\pi a\geq\pi\), hence \(\psi=0\). Assigning the vacuum a finite part cannot repair that nonvacuum divergence.

Within the same moment class, suppose a nonzero real exact annihilator has \(\sigma\psi\geq0\) almost everywhere on some \((0,\eta)\), with \(\sigma\in\{-1,1\}\). Its kernel \(k_\psi(E)\) eventually has the strict sign \(\sigma\), and every admissible spectrum at fixed \(c\geq7\) obeys, for sufficiently large finite \(E_0\),

\[
\sum_{\substack{J_\alpha=0\\\Delta_\alpha-a>E_0}}
d_\alpha\,\sigma k_\psi(\Delta_\alpha-a)=+\infty.
\]

The fixed hot sign transfers the divergent critical moment through Tonelli, while the complementary-height absolute action is finite. The explicit theta kernel has \(\sigma=-1\), with hot integrand asymptotic to a positive multiple of \(y^{-4}e^{(2\pi a-\pi)/y}\). No finite order-preserving extension of finite summation can assign these tails a value if its domain includes the tail and its finite truncations.

The general endpoint theorem concerns absolute height interchange, which is stronger than convergence of already integrated kernels. The stronger series result uses the fixed hot sign. At \(c\geq7\), convergence of the scalar kernel series for a nonzero real weight in this exact-annihilation moment class would require both positive and negative height weight on sets of positive measure arbitrarily close to zero. The results retain exact cancellation of every Eisenstein packet and one positive cold exponential moment. They do not exclude arbitrary conditional or continued actions, complex contours, spectrum-dependent subtractions or inequalities on physical overlaps. No emptiness theorem or proof of C follows. The [versioned source comparison](../work/theta-source-audit.md#source-comparison) retains the separate convergence hypotheses of the inspected scalar and Lorentzian formulas.

## Construction obstruction

The [construction audit](../work/construction-route.md) gives independently reviewed obstructions within specified families:

| Family | Exact obstruction |
| --- | --- |
| Tensor product of positive-central-charge factors | A weight-two chiral primary under the total Virasoro algebra. |
| Permutation orbifold of identical factors, including factorwise internal symmetries | An explicit invariant weight-four chiral primary with positive norm. |
| Conventional free-boson lattice rotation/shift orbifold | An \(O(n)\)-invariant weight-four chiral primary survives. Enhanced automorphisms and deformations are outside the proof. |
| Finite \(S\)-closed holomorphic character span with bounded-below, locally finite real exponents and absolute convergence at every temperature | The \(S\)-transform of the exact Virasoro vacuum has a \(y^{-3/2}e^{\pi y/12}\) asymptotic, incompatible with the nonzero leading coefficient of a discrete character series. |
| Rounding a continuous modular density at fixed normalization | Positive integer measures are closed under locally finite vague limits and finite all-temperature Laplace limits. A diffuse limit requires changing these hypotheses. |
| Globally single-valued meromorphic functions of independent \(j\) variables, algebraic functions of those variables, or ordinary smooth coarse-\(j\) descent near \(1728\) | Separate modular orbit or local separate \(S\) invariance contradicts the isolated Virasoro vacuum. |
| Convergent vacuum-image sum with fixed nonnegative coset weights | Modular invariance forces equal weights; the unweighted positive orbit diverges, so the only convergent invariant sum is zero. |
| Standard Keller–Maloney vacuum completion plus finitely many signed seeds with shifted total energy \(E\geq0\) | An uncancelled scalar moment pole prevents the induced continuum from vanishing on any open interval. If the full measure is positive, its gap is at most \((c-1)/12\), and it retains a continuous scalar component. |

The explicit positive Poincaré construction checked in the literature retains a continuous component and has gap \((c-1)/12\). It supplies neither an eligible discrete spectrum nor a fixed excess over the target coefficient. Adding atomic states cannot remove its continuous component.

The [infinite-completion analysis](../work/infinite-completion-route.md) strengthens the finite-block obstruction. Positivity gives holomorphy in two independent upper-half-plane variables, and dominated convergence projects onto the unique right vacuum without a positive twist-gap hypothesis. The separate left transforms

\[
\mathcal Z\!\left(-\frac1{\tau+n},\sigma\right),
\qquad n\in\mathbb Z,
\]

are linearly independent: after the vacuum projection, each transformed vacuum has a distinct cusp at which its exponential rate exceeds those of the other terms in any finite relation. An algebraic function of the two \(j\)-invariants has only finitely many possible transformed roots and therefore cannot represent an eligible spectrum. Ordinary smoothness in the coarse \(j\) coordinate near \(1728\) would instead force local separate \(S\) invariance, which is also incompatible with the vacuum projection.

These are restrictions on the stated completion families at every fixed \(c>1\), not a general no-go theorem for infinite spectra. The weighted vacuum-orbit obstruction likewise concerns nonnegative multiples of the vacuum images; it does not exclude a different seed or a regularized construction with independently verified spectral coefficients.

The [spinning-seed investigation](../work/spinning-seed-route.md) directly tests one regularized alternative. A seed can have total dimension above \(a+\varepsilon c\) while one chiral weight is below \(a/2\); its induced scalar continuum can be negative near threshold, so positivity of seed weights is insufficient for a termwise obstruction. Nevertheless, each fixed seed induces an entire continuous scalar density, separately from its threshold atom. After a common normalization of its Taylor coefficients, every seed with \(E\geq0\) has a generating function holomorphic near the positive axis, whereas the vacuum contribution has a nonzero simple pole at \(z=1/(2a)\). This proves the finite-correction statement in the table, for every \(a>0\), even with signed weights and a number of seeds depending on \(c\).

The theorem uses the specified Keller–Maloney regularization. A singular infinite resummation can change an analytic continuum into a distribution and is outside the proof. Termwise convergence of the induced densities at threshold is an additional assumption, stronger than convergence of the original thermal trace; it would rule out infinitely many positive integer seeds with a fixed positive shifted-energy margin.

The [compact uncensored repair theorem](../work/spinning-seed-route.md#compact-uncensored-repair) addresses a different proposal: cancel a low-energy continuum through a compact signed seed measure's direct contribution. Fix \(a>2\), and let the finite-variation seed measure be supported on \(|J|\leq E\leq M<\infty\). For each fixed input spin, an auxiliary uncensored modular completion proves \(Z_{j,J}(1/2)=O_J(|j|)\), without assuming a joint arithmetic bound. The repair therefore changes the rapidity density at a large-spin edge by only \(O_\nu(|j|)\), whereas the exact vacuum baseline at positive odd spin has edge value \(-\exp(\pi\sqrt{2aj})[1+o_a(1)]\). Its full denominator-one term cancels, denominator two supplies this negative exponent, and the entire remaining denominator sum is smaller. Continuity yields a negative interval above every sufficiently large odd-spin edge. Theta atoms cannot restore positivity. Thus no such compact uncensored repair gives a globally positive reference, irrespective of how its support or coefficients grow with central charge.

The [censored extension](../work/spinning-seed-route.md#necessary-censored-support) retains a necessary condition for compact repairs with \(E\geq0\): each directional seed deficit \(\sup[-E\mp J]_+\) must be at least \(a/4\). With physical seed weights, each orientation consequently needs total-variation support of twist at most \(3a/4=(c-1)/16\). The equality case and sufficiency are unresolved. This is a condition on the compact seed representation, not a general spectral twist theorem. Arbitrary modular corrections and noncompact or singular seed completions remain outside these obstructions.

The [continuous reference construction](../work/gapped-continuous-reference.md) now supplies an explicit positive baseline that can survive compact uncensored repairs at sufficiently high energy. On the unbounded sequence \(a=100K/31\), \(K\in\mathbb Z_{>0}\), put

\[
F_a^+=B_a+\mathcal P_{a/100,K}+\mathcal P_{a/100,-K}.
\]

For every sufficiently large allowed \(a\), its full ordinary primary measure is nonnegative, with strictly positive continuous density at every integer spin above its edge. Each direct seed has multiplicity one, total dimension \(101a/100\), and smaller chiral weight \(7a/20\). The scalar threshold atom has multiplicity \(4d(K)\), so the reference retains gap \(a\). The proof combines exact scalar coefficient comparisons with uniform estimates near and away from the nonzero-spin edge. Selberg's identity upgrades the preceding fixed-input bound to \(|Z_{m,n}(1/2)|\leq C|mn|\), controlling the regularized constants while \(K\) grows with \(a\). With \(w_j(e)=\sqrt{e^2-j^2}\) and \(w_0(e)=e\), the uniform lower tail is

\[
w_j(e)\rho^+_j(e)\geq c_*a^{-3/2}
e^{2\pi\sqrt{59ae/100}},\qquad e\geq1,\quad e>|j|.
\]

The same construction proves exact signed removal of the entire band \(0\leq e<b\), including atoms, for every cutoff outside a locally finite exceptional set, provided the background has no low censored identity atom there. The full induced kernel is symmetric after multiplication by \(w_j\). Its compression gives a compact self-adjoint operator; analytic continuation of kernel images makes each negative eigenvalue strictly decrease as the cutoff increases, so only locally finitely many cutoffs have eigenvalue \(-1\). A scalar seed above the band solves the remaining threshold compatibility condition. The proof works in finite variation and does not incorrectly treat scalar mass as bounded on all of \(L^2(de/e)\).

The [kernel theorem](../work/low-band-kernel.md) gives a stronger global statement about this equation. In weighted density coordinates, let \(g_b\) have scalar component \(\sqrt e\) and all other components zero. The exact canonical point-pair continuation and its spectral Gram representation prove

\[
P_b=I+K_b+12|g_b\rangle\langle g_b|>0.
\]

Each finite-band \(P_b\) is boundedly invertible. The rank-one subtraction and strict eigenvalue monotonicity imply that \(I+K_b\) has exactly one exceptional cutoff \(b_*\), with \(\sqrt{\zeta(3)/(4\pi^2\zeta(2))}<b_*<1/4\). Every \(b\ge1/4\) is invertible; its negative index is one. The proof retains the scalar zero-energy axis terms separately and establishes the energy Gram identity on smooth compact interior tests before extending it to the Hilbert space. It does not infer pointwise positivity from inverse Laplace transformation.

Taking \(b=a/400\) therefore requires no exceptional-cutoff avoidance for sufficiently large \(a\). It keeps the direct censored pair above the removed band and gives an unbounded family of exactly modular **signed** functions with a fixed positive support-gap margin. Each compact repair has induced numerator \(O_\nu(e)\), so the displayed uniform positive lower tail dominates it eventually at every spin. The subsequent [positive-anchor construction](../work/gapped-continuous-reference.md#positive-scalar-anchor) removes the direct-atom sign issue after adding a positive vacuumless modular function. For every nonexceptional cutoff, it permits a strictly positive scalar anchor and leaves every remaining atom nonnegative. At cutoffs proportional to \(a\), the continuum can still have either sign immediately above the gap and in a finite intermediate region. No uniform bound on that region or useful upper estimate for the inverse has been obtained.

An [explicit null seed](../work/low-band-kernel.md#exact-null-seed-and-conditioning) shows that polynomial control of the full Hilbert inverse is impossible, even with freedom to select cutoffs. Its scalar Mellin identity lifts to a null function of the ordinary full Poincaré sum by absolute self-unfolding; truncating it gives

\[
\|(I+K_b)^{-1}\|_{\mathcal H_b\to\mathcal H_b}
\ge c_0 b^{-7/2}e^{2\pi\sqrt{2b}}
\]

for all sufficiently large \(b\). This is a lower bound on the operator norm, not an estimate of the response to the actual vacuum and spinning-pair source. This scalar estimate alone remains compatible with subexponential upper control and supplies no sign conclusion; the full-spin thermal theorem below excludes that upper control.

The [complementary-tail Gram identity](../work/low-band-kernel.md#complementary-tail-gram-bound) strengthens the conditioning test for the positive compression itself. The full null seed has zero scalar moment, so the Gram energy of its low restriction equals that of its omitted tail. The complete scalar rank-one cancellation then gives

\[
\|P_b^{-1}\|\ge c_1 b^{-9/2}[\log(2+b)]^{-1}e^{4\pi\sqrt{2b}}.
\]

This remains a subexponential lower bound in \(b\). The [actual-source overlap](../work/low-band-kernel.md#null-direction-source-overlap) with this fixed null direction is also explicit: at \(b=\kappa a\), with fixed \(\kappa\in[1/400,1/200]\) and \(S_a=4\pi a\sqrt\kappa\), its normalized magnitude is of order \(a^{7/4}e^{-2\pi\sqrt{2\kappa a}}\). The resulting certified dual-energy lower bound is \(J_b(\rho_L)\ge c_\kappa e^{2S_a}/(a^{3/2}\log(2+a))\). This is below the ordinary squared source-norm scale \(e^{2S_a}/\sqrt a\) and therefore does not itself force amplification. It is not an upper bound on the null-direction variational quotient or the source response. The full-spin quantitative theorem below gives an amplification lower rate; an upper estimate and continuum sign remain open.

The [fixed angular thermal theorem](../work/low-band-kernel.md#fixed-angular-window-and-exponential-conditioning) gives the stronger generic conditioning conclusion

\[
\liminf_{b\to\infty}\frac{\log\|P_b^{-1}\|}{b}\ge4\pi,
\qquad
\liminf_{b\to\infty}\frac{\log\|(I+K_b)^{-1}\|}{b}\ge4\pi.
\]

Choose fixed heights \(0<y_0<y_2<y_*<1\) and a nonnegative smooth even angular weight supported sufficiently close to zero that every S-image height exceeds \(y_*\). Balance each of the two lower-height thermal crossings against the highest height to cancel its scalar value at zero. The resulting exact full-spin null vectors have zero scalar half-moment, finite ordinary norm and all polynomial absolute moments. Their leading energy tails decay as \(e^{-2\pi y_k E}\) with Schwartz Fourier coefficients in spin; the other terms have a strictly faster exponential envelope.

For either vector with slow rate \(\alpha=2\pi y_k\), the full tail squared norm is \(O(b^{-1}e^{-2\alpha b})\), its first spin moment is \(O(b^{-1}e^{-\alpha b})\), and its half-energy moment is \(O(b^{-1/2}e^{-\alpha b})\). The proof splits spins at \(b/2\) and treats the integrable square-root edge explicitly, uniformly even when \(b\) is an integer. The joint kernel bound and exact complementary-tail identity therefore make the positive low Gram energy \(O(b^{-1}e^{-2\alpha b})\), while the ordinary low norm tends to a positive constant. This gives \(\|P_b^{-1}\|\ge c_{y_0}b e^{4\pi y_0b}\).

For \(I+K_b\), use both independent null vectors. Their low restrictions span a two-dimensional space with uniformly positive ordinary Gram matrix and positive-operator Rayleigh quotients at most \(Cb^{-1}e^{-4\pi y_0b}\). The rank-one subtraction has at most one nonpositive direction and is invertible for \(b\ge1/4\). The second min–max value is consequently positive and at most this bound, giving the same inverse lower estimate. A single small indefinite Rayleigh quotient would not justify this inference. Both operators are compact perturbations of the identity, so these subunit min–max values correspond to discrete eigenvalues.

Hold every test fixed while \(b\to\infty\), then take the supremum over fixed \(y_0<1\). This proves the displayed logarithmic lower rates, without asserting a fixed prefactor at \(y_0=1\). It excludes every \(e^{o(b)}\) full-inverse upper bound. It supplies no source-specific upper estimate, scalar threshold quotient or continuum sign.

The [cutoff-dependent null-family test](../work/null-seed-concentration.md) determines a limitation of strengthening the earlier residual estimate (N15) through its scalar absolute-tail bound. Arithmetic dilation of even Laguerre eigenfunctions, with two explicit endpoint conditions, gives exact scalar seeds annihilated by the full-spin completion. For Laguerre degree at most \(2N\), their omitted moment satisfies

\[
T_b(f):=\int_b^\infty E^{-1/2}|f(E)|dE
\ge c_1 b^{1/4}(N+1)^{-1/2}e^{-C_1\sqrt b}
\|f\|_{L^2(de/e)}.
\]

The proof transfers a four-dimensional Fourier concentration bound through arithmetic dilation in weighted spaces, then uses finite-degree Laguerre and Sobolev estimates. It includes even differential modifications of the original Bose seed. At \(b=a/400\) and \(\log(N_a+1)=o(a)\), this scalar absolute-tail budget cannot certify residuals of size \(e^{-\gamma a}\) by the existing estimate, for fixed \(\gamma>0\). The full-spin thermal family is outside that restricted class and establishes the exponential inverse bound above. No lower bound on the scalar family's actual oscillatory residual, inverse upper bound or exterior density sign follows.

The anchor proof uses an ordinary large-input limit \(k_M/\sqrt M\to-12g_b\) in finite variation, where \(g_b=e^{-1/2}de\) in the low scalar sector. If \(L_b=-\mathfrak a_bA_b^{-1}g_b\ne0\), a positive constant modular addition makes its compatibility sign opposite to that of a sufficiently high scalar anchor. If \(L_b=0\), positive circle theta functions supply compatibility of both signs: Euler–Maclaurin summation at a nonintegral cutoff leaves a first nonzero endpoint derivative multiplied by a Bernoulli polynomial, which has both signs. This covers every generic cutoff without assuming nonvanishing of \(L_b\). The added function has a nonnegative primary measure and changes no vacuum term. Its coefficient and the positive anchor coefficient need not be integers.

The [constant-response theorem](../work/low-band-kernel.md#constant-response-zero) now proves that \(d_b=\mathfrak a_b(P_b^{-1}g_b)\) has locally finite zeros, including across integer spin openings. The proof continues a fixed finite spin system to imaginary interval weights, where its nonzero-spin block is \(I+iT\) with \(T\) self-adjoint; its normalized scalar response has nonzero germ \(-2\). Analytic Fredholm continuation and the triangular operator at each spin opening exclude accumulation of zeros. Thus the constant-compatible Schur response is available at generic cutoffs in any proportional interval. No sign or lower magnitude bound is obtained, and this additional nonvanishing is not proved for the prescribed sequence \(b=a/400\).

A [finite-reserve limitation](../work/gapped-continuous-reference.md#finite-constant-reserve-direction) makes the tuning issue explicit. At \(b>1/(4\pi)\), the exact finite-anchor repair of the modular constant is nonzero and vacuumless, with shifted support at least \(b\). Its thermal derivative has zero integral against the strictly positive weight \((2\pi e-1/2)e^{-2\pi e}\). Whenever its anchor coefficient is nonnegative, its continuum must therefore be negative on some open interval. Increasing this reserve without bound cannot monotonically establish positivity of another repaired background. This does not exclude a bounded useful reserve or another anchor choice. When the constant response is nonzero, its finite negative continuum is consistent with the constant direction tending to zero in the large-anchor limit.

There is also an actual [positive continuous gap construction](../work/gapped-continuous-reference.md#positive-fixed-cutoff-construction) at a fixed additive cutoff. For every sufficiently large allowed \(a\), take \(b=1/100\) and a scalar anchor at \(M=1/50\). Only the scalar sector occurs below \(b\); its induced kernel is nonpositive, and the positive operator \(-K_b\) has total-variation norm at most \(160b^2=0.016\). Its Neumann inverse gives a positive anchor and a controlled low-band repair. Exact scalar coefficient positivity bounds the full scalar correction by less than half the original exterior density. The common all-spin lower tail controls the other sectors, using \(4\sqrt b<2\sqrt{59/100}\). The result is a fully modular nonnegative ordinary primary measure with exact unit vacuum, positive physical chiral weights, nonnegative atoms and support gap

\[
\Delta_{\rm supp}=a+\frac1{100}
=\frac c{12}-\frac{11}{150}.
\]

This closes positivity for the stated additive gap. It remains below \(c/12\), is continuous, and does not supply a fixed positive asymptotic margin or an admissible discrete integer spectrum. The proportional-cutoff continuum sign is still the unresolved construction step.

The [cutoff-response identity](../work/cutoff-response.md#threshold-compatible-flow) now retains the actual threshold constraint while varying the cutoff. Its finite transfer is a bordered Schur elimination, and its differential form is

\[
\partial_b q_b(z)=-\sum_{|j|<b}\frac{T_b(z,(b,j))q_b(b,j)}{w_j(b)}.
\]

The explicit kernel \(T_b\) is generally nonsymmetric and obeys a corresponding Riccati identity. For a fixed source, the positive Gram energy has a derivative equal to a sum of squared boundary responses. Neither statement determines pointwise signs: the flow kernel has opposite scalar and nonzero-spin couplings already at small cutoff. The proof handles the square-root opening of each integer spin and the exact jump caused by required low-atom subtraction. Scalar threshold mass is used on regular response columns; it is not imposed as a closed constraint on the Hilbert space.

There is also an actual [fixed-source negative regime](../work/cutoff-response.md#fixed-source-remote-anchor-limit). Keep the central charge and baseline fixed, with threshold mass \(D>0\); take the remote-anchor limit first and then \(b\downarrow0\). Uniformly on a fixed compact scalar interval, its numerator is \(\rho_0(e)-D\sqrt e/(2\sqrt b)+O(\sqrt b)\), hence negative for sufficiently small \(b\). Local uniform convergence gives the same sign for sufficiently remote finite anchors at each such cutoff. This does not concern anchors scaled as \(M=2b\), or the limit of growing central charge at proportional cutoff.

A separate [certified edge failure](../work/remote-anchor-edge.md) applies at fixed \(b=1/2\) as the central charge grows. The normalized full-kernel response obeys \(-1.352<H_{1/2,2}<-1.351\). There are no omitted low input spins at this cutoff; exact zeta coefficients include every denominator, and analytic Taylor and resolvent bounds control the numerical remainder. The actual low source concentrates at \(E=b\). At the spin-two edge the leading vacuum numerator vanishes exactly, so the negative repair dominates the full background there. Consequently there is \(M_0\) such that every fixed \(M\ge M_0\) gives a positive anchor but negative spin-\(\pm2\) continuum just above \(e=2\), for all sufficiently large allowed \(a\). The charge threshold and negative interval may depend on \(M\); no uniform interval width is claimed. This is a failure of the specified unreserved remote-anchor family, not of other anchors, reserves or proportional-cutoff constructions.

At \(b=\kappa a\), the [actual input profile](../work/cutoff-response.md#actual-proportional-cutoff-source) is an energy boundary layer of fixed width \(\sqrt\kappa/(2\pi)\), with Gaussian spin width of order \(\sqrt a\). Exact full-denominator bounds justify its three integrated norm and moment asymptotics after low-atom preprocessing. Its normalized scalar correlation tends to zero before inversion. These statements identify the source entering the transfer equation; they provide no estimate of its inverse response or exterior sign. A single real \(\kappa\in[1/400,1/200]\) can be chosen so that the threshold denominator is nonzero along the entire allowed sequence, by avoiding the countable union of rescaled zero sets; no explicit or rational choice is asserted.

The [first complete kernel action](../work/cutoff-response.md#first-kernel-action) now has an exponentially accurate reduction. For fixed \(\kappa\in[1/400,1/200]\), the actual preprocessed low measure differs from the exact denominator-one vacuum packet by at most a polynomial in \(a\) times \(e^{2\pi a\sqrt\kappa}\) in total variation. The same exponential error controls the action of the full kernel uniformly at all output spins with \(|j|\leq e\leq C_1a\). The packet itself has rate \(e^{4\pi a\sqrt\kappa}\). Keeping its exact form matters because the local Gaussian approximation has only algebraic relative accuracy before the oscillatory transform.

The exact action is a spin-Poisson sum over coprime denominator and frequency indices, retaining the inverse-residue phase and the analytically continued zeroth term. The inner Fourier sum is absolutely convergent, while continuation of the outer sum must precede any unproved interchange with large-\(a\) asymptotics. At the output edge near \(e=j=\kappa a\), one channel exists for every denominator \(s\) with local frequency mismatch approaching \((1-1/\sqrt2)/s\). This mismatch supplies no uniform exponential suppression as \(s\) grows. A separate denominator-one channel has an exact Bessel formula and an oscillatory asymptotic with its full vacuum-null factor and additive error. Its sign does not determine the complete action. Physical output spins are integer; one may take \(j=\lceil\kappa a\rceil\). The estimates below cover the full sum through the Gaussian spin range \(|j|\le L\sqrt a\) at macroscopic energy. The physical edge and threshold-compatible inverse still require control.

For scalar output, the [full first-action estimate](../work/cutoff-response.md#full-scalar-first-action) now controls every denominator and every low input spin. Put \(S_a=4\pi a\sqrt\kappa\), \(A_\kappa=\tfrac12(1-e^{-2\pi\sqrt\kappa})^2\), and retain the exact actual-source moment \(m_a=\langle g_b,\rho_L\rangle\). For each fixed \(C>0\), uniformly on \(0\le e\le Ca\),

\[
q_{K\nu_a,0}(e)=-12\sqrt e\,m_a
+O\!\left(\frac{e^{S_a}}{\sqrt a}\log^2(2+a)\right),
\qquad
m_a\sim\frac{A_\kappa}{2\pi\sqrt a}e^{S_a}.
\]

Thus \(q_{K\nu_a,0}(\eta a)/e^{S_a}\to-6A_\kappa\sqrt\eta/\pi\) uniformly on compact positive \(\eta\) intervals. The full \(K\)-action is negative there and has no fixed exponential improvement over the source rate. Its leading term is exactly the scalar rank-one term: for \(R=K+12|g\rangle\langle g|\), the actual scalar output is bounded by the displayed remainder. In a fixed scalar boundary strip \(e=b-t\), \(t\) bounded, this gives \((P_b\rho_L)_0(e)/\rho_{L,0}(e)\to1\) in weighted coordinates. These are estimates for one application of the operator and do not determine the inverse or repaired continuum.

The proof uses the exact Ramanujan divisor expansion at nonzero input spin, a totient summatory estimate for the scalar input and a divisor-weighted Gaussian sum. It accounts for the actual preprocessed source with exponentially smaller replacement error. It also supplies local large-anchor errors \(O(M^{-1/4}\log M)\) in the scalar sector and \(O_j(M^{-1/2}\log M)\) at each fixed nonzero spin, after normalization by \(\sqrt M\). No numerical anchor threshold or nonzero-spin exterior sign follows.

The [actual-source Gram test](../work/low-band-kernel.md#actual-source-gram-representation) identifies what is needed to pass from a first action to an inverse estimate. At fixed band, the minimum norm of a Riesz vector representing a source \(r\) is \(J_b(r)^{1/2}\), where \(J_b(r)=\langle r,P_b^{-1}r\rangle\). With \(\delta=(P_b-I)r\),

\[
J_b(r)=\|r\|^2-\langle r,\delta\rangle+J_b(\delta),
\qquad
\|P_b^{-1}r-r\|_{P_b}^2=J_b(\delta).
\]

The [full-source Gram estimate](../work/low-band-kernel.md#actual-source-gram-rayleigh-estimate) now controls the mixed term for the prescribed preprocessed source \(r=\rho_L\), without an independently growing reserve. Uniformly in the fixed cutoff-ratio interval,

\[
|\langle r,(P_b-I)r\rangle|
\le C e^{2S_a}a^{-3/4}\log(2+a),
\qquad
\frac{\langle r,P_br\rangle}{\|r\|^2}
=1+O(a^{-1/4}\log(2+a)).
\]

This pairs the full action with the actual source and includes all physical spins and both energy variables. Weighted variation in each variable, using the zeroth and first spin moments, makes the Gaussian replacement cost \(O(e^{2S_a}/a)\). Both energy collapses and phase linearization cost \(O(e^{2S_a}\log(2+a)/a)\). The global central estimate below bounds the double Gaussian central sum by \(O(X^{5/2}\log(2X))\), \(X=\sqrt a\). An explicit all-spin extension of the reciprocal higher-sum proof gives a double sum \(O(X^2\log^3(2X))\). The scalar output row is isolated by the Ramanujan formula and is only \(O(X^2)\); the divisor estimate for nonzero output spin is not applied at zero.

The exact inverse identity therefore becomes

\[
J_b(r)=\|r\|^2+J_b(\delta)+o(\|r\|^2).
\]

Hence \(J_b(r)/\|r\|^2\to1\) if and only if \(J_b(\delta)/\|r\|^2\to0\). Positive-operator Cauchy–Schwarz also gives \(J_b(r)\ge\|r\|^2/[1+Ca^{-1/4}\log(2+a)]\). These are actual-source statements; neither controls the inverse from above. The following full-spin test now settles the previously unresolved normalized behavior.

The [thermal null theorem](../work/low-band-kernel.md#thermal-null-test-and-actual-source-amplification) proves, for the same prescribed source and uniformly over \(\kappa\in[1/400,1/200]\),

\[
\frac{J_b(\delta)}{\|r\|^2}\longrightarrow\infty,
\qquad
\frac{J_b(r)}{\|r\|^2}\longrightarrow\infty.
\]

The test uses a periodized Gaussian angular average of exact thermal S-crossing differences. A second thermal height cancels the scalar value at zero, which removes the canonical seed's threshold atom from the null identity. Each difference already has zero rank-one moment. Applying the functional directly to the full canonical completion gives an exact all-spin Gram null vector, with ordinary convergence and all scalar axes accounted for.

After scaling a finite collection of heights, the high restriction of that vector has profile \(W(j/\sqrt a)F(E-b)\), where \(F(t)=\sum_i c_i e^{-\alpha_i t}\) and \(\pi<\alpha_i<3\pi/2\). The balancing and transformed terms are exponentially smaller on the tail. The tail Gram energy is asymptotic to its ordinary squared norm, by the complete double Gaussian estimate, while the actual-source overlap tests

\[
L_{\lambda_\kappa}(F)=\sum_i\frac{c_i}{\lambda_\kappa-\alpha_i},
\qquad \lambda_\kappa=2\pi/\sqrt\kappa.
\]

The source-overlap error uses the exponentially accurate exact vacuum packet first and then its pointwise Gaussian remainder with the thermal weight retained. The mixed low-source/high-tail Gram term is smaller than the overlap; positivity alone would not give that comparison. Consequently every fixed nonzero finite \(F\) yields normalized dual-defect lower bound \(2\lambda_\kappa|L_{\lambda_\kappa}(F)|^2/\|F\|_2^2\).

This functional is unbounded on the finite exponential span in \(L^2(0,\infty)\). Boundedness would give an \(L^2\) Laplace transform agreeing with \(1/(\lambda_\kappa-z)\) on an open positive interval, contradicting its pole inside the transform's holomorphy domain. Choose a finite test first, then take the charge limit; arbitrarily large fixed-test quotients prove the divergence. Compactness of the cutoff-ratio interval gives the uniform version using finitely many tests at each desired lower bound. This first argument makes no growing-complexity interchange and supplies no divergence rate.

There is also an explicit finite certificate. For distinct rates, let \(\mathsf G_{ij}=1/(\alpha_i+\alpha_j)\), \(v_i=1/(\lambda_\kappa-\alpha_i)\), and choose \(c=\mathsf G^{-1}v\). Its normalized quotient equals

\[
2\lambda_\kappa v^T\mathsf G^{-1}v
=\prod_{i=1}^N\left(\frac{\lambda_\kappa+\alpha_i}{\lambda_\kappa-\alpha_i}\right)^2-1
\ge(41/39)^{2N}-1.
\]

The identity follows from a finite Cauchy determinant and its Schur complement. The bound is uniform in the cutoff ratio; \(N\) stays fixed during each charge limit. It is not a growth rate in \(a\).

Thus the source itself cannot approximate its inverse in relative Gram energy, and a bounded multiple of its squared norm cannot upper-bound the dual defect. The proved first-action boundary ratio and Gram Rayleigh quotient remain valid.

The [scalar-subtraction theorem](../work/low-band-kernel.md#amplification-after-scalar-subtraction) strengthens this to

\[
\inf_{\eta\in\mathbb C}\frac{J_b(r-\eta g_b)}{\|r\|^2}
\longrightarrow\infty,
\qquad
\inf_{\eta\in\mathbb C}\frac{J_b(\delta-\eta g_b)}{\|r\|^2}
\longrightarrow\infty,
\]

uniformly over the same cutoff-ratio interval. The infimum is taken at each finite cutoff and allows arbitrary coefficient size and dependence on charge. The normalization is the ordinary squared norm of the original prescribed source. In particular the first assertion applies to the exact threshold-compatible source \(r-\lambda_b g_b\) wherever its compatibility denominator is nonzero, without first bounding \(\lambda_b\).

For the proof, restrict the finite exponential profile to \(M(F)=\int_0^\infty F(t)dt=0\). Its scalar tail half-moment is \(O_F(b^{-3/2})\), whereas a fixed auxiliary exponential \(H\) has a nonzero half-moment of order \(b^{-1/2}\). Subtracting the exact ratio of these moments times the auxiliary thermal null test therefore costs only \(O_F(b^{-1})\) in the finite coefficient vector and makes the low test exactly orthogonal to \(g_b\) at each finite cutoff. Its leading tail energy and source overlap are unchanged. Exact orthogonality, rather than a small moment, removes an arbitrarily large scalar subtraction from the variational pairing.

The functional \(L_{\lambda_\kappa}\) remains unbounded on this zero-integral subspace. If it were bounded, its Riesz representative would have Laplace transform \(1/(\lambda_\kappa-z)-c/z\) on the positive interval of rates. The pole at \(z=\lambda_\kappa\) still contradicts holomorphy. This uses only the algebraic codimension-one condition inside the finite exponential span and assumes no continuity of \(M\) on all of \(L^2\).

There is again an explicit finite certificate. Put \(m_i=1/\alpha_i\), \(A_\Sigma=\sum_i1/\alpha_i\), and \(\mathscr P_N=\prod_i(\lambda_\kappa+\alpha_i)/(\lambda_\kappa-\alpha_i)\). Project \(\mathsf G^{-1}v\) to \(m^Tc=0\) in the \(\mathsf G\) metric. For \(N\ge2\), its attained quotient is

\[
\mathscr P_N^2-1-
\frac{[1-(-1)^N\mathscr P_N]^2}{\lambda_\kappa A_\Sigma}
\ge\left(1-\frac{3}{10\sqrt2\,N}\right)
\left(\frac{41}{39}\right)^{2N}-1
\longrightarrow\infty.
\]

Here the rates can be fixed as \(\alpha_i=\pi+\pi i/[2(N+1)]\). The constrained Cauchy identities follow by rational interpolation; the exact finite-cutoff half-moment correction preserves their limiting quotient. Choose a finite \(N\) first, then take the charge limit. No growth rate in \(a\) follows from this limit order.

Thus scalar threshold subtraction cannot reduce the inverse energy to a bounded multiple of the original source's squared norm. The assertion about \(\delta-\eta g_b\) concerns subtraction from the defect itself. The defect of the shifted source is instead \(\delta-\eta(P_b-I)g_b\), and no conclusion about that different quantity is used.

The [quantitative extension](../work/low-band-kernel.md#quantitative-amplification-from-a-growing-thermal-family) now controls the error constants before increasing the number of tests. There are \(c_*>0\) and \(a_0<\infty\), independent of \(\kappa\), such that every allowed \(a\ge a_0\) obeys

\[
\inf_{\eta\in\mathbb C}\frac{J_b(r-\eta g_b)}{\|r\|^2}
\ge c_*a^{\varepsilon_*},
\qquad
\inf_{\eta\in\mathbb C}\frac{J_b(\delta-\eta g_b)}{\|r\|^2}
\ge c_*a^{\varepsilon_*},
\qquad
\varepsilon_*=
\frac{\log(41/39)}{8\log(2^{15})}
\approx0.00060125.
\]

The normalization and arbitrary scalar-subtraction scope are unchanged. This is an explicit lower growth rate for the prescribed actual source, including its exact threshold-compatible inverse source wherever that coefficient is defined.

For a finite profile with rates in the closed interval \([\pi,3\pi/2]\), put \(B=\sum_i|c_i|\). Its fixed polynomial moments are bounded by constants times \(B\), and \(|F(-t)|\le Be^{(3\pi/2)t}\). The full tail Gram error, after division by its common packet scale, is at most \(CB^2a^{-1/4}\log(2+a)\); the normalized source and defect overlap errors are at most \(CBa^{-1/4}\log(2+a)\). These estimates have thresholds independent of the number and spacing of rates. The proof retains all physical edges and denominator sums. The actual-source replacement uses the uniform positive gap \(S_a/2-(3\pi/2)b\), and the thermal remainder has gap at least \(\pi b/10\). The exact scalar-moment correction has coefficient at most \(CB/a\).

For the equally spaced constrained Cauchy vector, the cofactor formula gives an entrywise inverse-matrix sum at most \(C(36e)^{2N}\). The factorials from the rate spacing cancel its apparent powers of \(N\). The scalar projection costs at most another \(2^N\), so \(B_N\le C(2^{15})^N\). Its exact profile satisfies \(L(F_N)=\|F_N\|_2^2=:h_N\), with \(2\lambda_\kappa h_N\ge\tfrac12(41/39)^{2N}\) for all sufficiently large \(N\), uniformly in \(\kappa\).

Only after proving those uniform estimates choose

\[
N(a)=\left\lfloor\frac{\log a}{16\log(2^{15})}\right\rfloor.
\]

Then \(B_N\le Ca^{1/16}\), the normalized Gram error is \(O(a^{-1/8}\log(2+a))\), and the normalized overlap error is \(O(a^{-3/16}\log(2+a))\). The exact scalar cancellation holds at each finite charge. The variational quotient is therefore at least \((1-o(1))2\lambda_\kappa h_N\), and the finite certificate gives the displayed power. The small exponent is a convenient rigorous choice, with no optimality claimed.

The [Laguerre thermal theorem](../work/low-band-kernel.md#laguerre-thermal-amplification) improves this to a stretched exponential lower bound. Put

\[
\Xi(a)=\sqrt{\frac{\sqrt a}{\log(2\sqrt a)}}.
\]

For one \(c_*>0\), uniformly in the same cutoff-ratio interval and every sufficiently large allowed \(a\),

\[
\inf_{\eta\in\mathbb C}\frac{J_b(r-\eta g_b)}{\|r\|^2}
\ge c_*e^{2\log(33/31)\Xi(a)},
\qquad
\inf_{\eta\in\mathbb C}\frac{J_b(\delta-\eta g_b)}{\|r\|^2}
\ge c_*e^{2\log(33/31)\Xi(a)}.
\]

Every polynomial upper bound for these normalized energies is therefore false. For each fixed \(0<\sigma<1/4\), the theorem also supplies a lower bound \(c_\sigma e^{c_\sigma a^\sigma}\). These remain statements about the prescribed source and subtraction from its unshifted defect, with the original source's ordinary squared norm as denominator. The first bound includes the exact threshold-compatible coefficient wherever it is defined.

The test uses \(\alpha=5\pi/4\), normalized Laguerre functions \(\ell_n(t)=\sqrt{2\alpha}e^{-\alpha t}L_n(2\alpha t)\), and the adjacent pair \(F_n=\ell_n+\ell_{n+1}\). Orthogonality gives \(\|F_n\|_2^2=2\), while \(\int F_n=0\). On the negative argument axis \(F_n(-t)>0\), and its exact source functional is

\[
\mathcal L_n(\lambda)=\int_0^\infty e^{-\lambda t}F_n(-t)dt
=\frac{\sqrt{2\alpha}}{\lambda-\alpha}(1+\rho_\lambda)\rho_\lambda^n,
\qquad
\rho_\lambda=\frac{\lambda+\alpha}{\lambda-\alpha}\ge\frac{33}{31}.
\]

The Laguerre recurrence and a scaled Cauchy–Schwarz weight give \(\int t^k|F_n(t)|dt\le C_k(n+1)^{k+1/2}\). Differentiating the explicit thermal-rate construction realizes this profile as an exact full-spin null vector. A fixed complex-rate disk controls every finite derivative order: the transformed height and angular factor together retain positive exponential decay on the entire physical cone, including \(|j|=E\). The faster remainder is bounded by \(C151^{n+1}e^{-(2\pi/25)b}e^{-(8\pi/5)(E-b)}\). Scalar-origin cancellation and all absolute moment domains survive differentiation; no spectral continuation is exchanged with a growing derivative order.

After restricting to \(b\le E\le2b\), \(|j|\le b/2\), the scaled moment bounds control the measure replacement and both energy changes. On setting both energies to \(b\), each signed spin mass is exactly zero. Thus the entire remaining kernel pairing vanishes, including the continued constant, every denominator and the rank correction. This step needs no arithmetic cancellation estimate. With \(X=\sqrt a\) and \(C_X=\kappa^{-1/4}/X\), the tail Gram energy is

\[
2C_X+O\!\left((n+1)^2X^{-2}\log(2X)\right),
\]

and the mixed source–tail term is \(O(e^{S_a}(n+1)^{3/2}X^{-2}\log(2X))\). Positivity of the backward profile makes the Gaussian source-overlap error relative, of size \(O((n+1)^2/a)\). The exact packet's endpoint factors and the complex-rate remainder retain a fixed exponential loss uniformly through the chosen degree range.

The scalar half-moment is canceled exactly by an auxiliary fixed-height null, with coefficient \(O((n+1)^{3/2}/b)\). Crude moment bounds and positive Gram Cauchy–Schwarz control that correction. Choose \(n=\lfloor\Xi(a)\rfloor\) only after proving the uniform estimates. The corrected low Gram energy is then positive and at most \(CC_X\); no relative Gram asymptotic is required. Its source and defect pairings have opposite leading values of magnitude \(A_\kappa e^{S_a}C_X\mathcal L_n(\lambda)\). The variational inequality gives a constant times \(\rho_\lambda^{2n}\), proving the displayed lower bound.

The [linear-degree theorem](../work/low-band-kernel.md#exponential-actual-source-amplification) strengthens this to a positive exponential rate. Set

\[
\varepsilon=10^{-6},\qquad n=\lfloor\varepsilon a\rfloor,\qquad
\beta_*:=\log(33/31)-160\pi\varepsilon>\tfrac12\log(33/31)>0.
\]

For every sufficiently large allowed \(a\), uniformly in \(\kappa\in[1/400,1/200]\),

\[
\min\left\{
\inf_{\eta\in\mathbb C}\frac{J_b(r-\eta g_b)}{\|r\|^2},
\inf_{\eta\in\mathbb C}\frac{J_b(\delta-\eta g_b)}{\|r\|^2}
\right\}
\ge\frac{c_*a^{-3/2}}{n+1}e^{2\beta_*n}.
\]

Thus the lower logarithmic rate in \(a\), even after taking the cutoff-ratio infimum, is at least \(2\varepsilon\beta_*>0\). Every subexponential upper bound for the normalized actual inverse energy is excluded. The source, original squared-norm denominator, arbitrary complex subtraction and unshifted-defect scope are unchanged; the actual threshold-compatible coefficient is included wherever defined. No independently growing reserve is introduced.

The proof allows a polynomial Gram denominator. The exact thermal jet and its ordinary domain hold at every finite degree. At the explicit linear degree, the factors \(151^{n+1}\) and \(e^{4(n+1)}\) still fit inside the fixed faster-height and outer-spin exponential losses. On \(|j|\le b/2\), retain all \(E\ge b\) and use the polynomial Laguerre moments directly. All remaining spin endpoints are controlled by \(w_j(|j|+t)^{-1}\le(|j|t)^{-1/2}\), uniformly at integer cutoffs. The full tail has squared norm \(O(a^{-1/2})\), and first-spin and half-energy moments \(O(\sqrt{n+1})\). The complete joint kernel bound gives Gram energy \(O(n+1)\), with no energy collapse or arithmetic cancellation required.

For a lower source overlap, use only the scalar part of the exact positive vacuum packet. On \(0\le t\le b/2\), its ordinary density is at least

\[
\frac{c_*}{a}\exp\!\left(S_a-\lambda_\kappa t-16000\pi t^2/a\right).
\]

The positive probability density proportional to \(e^{-\lambda_\kappa t}F_n(-t)\) has exact mean

\[
\frac2{\lambda_\kappa-\alpha}-\frac1{\lambda_\kappa}
+\frac{2\alpha n}{\lambda_\kappa^2-\alpha^2}
\le\frac{n+1}{40}.
\]

Markov's inequality therefore retains at least half its mass below \(t=(n+1)/20\). This lies inside the low band and costs at most \(160\pi\varepsilon n\) in the Cardy exponent. Its exact transform supplies \((33/31)^n\). Discard the other positive packet components before subtracting the signed thermal remainder and actual-source replacement error; both errors retain a fixed exponential loss below \(e^{S_a}\). The resulting actual overlap is at least \(c_*e^{S_a}a^{-1}e^{\beta_*n}\). This avoids extending the earlier relative Gaussian approximation to linear degree.

Cancel the scalar half-moment exactly with the same fixed-height null. The coarse coefficient bound \(O(\sqrt{n+1})\) suffices: the corrected Gram energy is \(O(n+1)\), and its mixed pairing with the actual source is \(e^{S_a}O(\sqrt{n+1})\). The correction to the source overlap is also \(e^{S_a}\) times a polynomial. These terms are negligible against the positive exponential overlap, so both the source and defect variational inequalities give the displayed bound.

There is also a direct ordinary inverse-vector conclusion. The full joint kernel is dominated by two Hilbert-space product kernels, with factors \(|j|\) and \(\sqrt E\). Their low-band squared norms are respectively \(O(b^3)\) and \(O(b^2)\), including the scalar origin and every integer-spin opening. Thus \(\|P_b\|\le1+C(b^3+b^2)\). For \(w=P_b^{-1}s\), the inequality \(J_b(s)=\langle w,P_bw\rangle\le\|P_b\|\|w\|^2\) proves

\[
\min\left\{
\inf_{\eta\in\mathbb C}\frac{\|P_b^{-1}(r-\eta g_b)\|^2}{\|r\|^2},
\inf_{\eta\in\mathbb C}\frac{\|P_b^{-1}(\delta-\eta g_b)\|^2}{\|r\|^2}
\right\}
\ge\frac{c_*a^{-9/2}}{n+1}e^{2\beta_*n}.
\]

Their lower logarithmic rates are therefore also at least \(2\varepsilon\beta_*\). This inference uses the polynomial upper bound for \(P_b\), with no upper bound on its inverse. The coefficient is not optimized.

A separate [direct scalar check](../work/cutoff-response.md#scalar-sign-change-of-growing-laguerre-tests) shows why these amplification probes do not themselves furnish a positive exterior test. The elementary inequality \(L_N(4/N)+L_{N-1}(4/N)\le-2/3\), together with a positive value at argument \(1/(4N)\), gives opposite scalar signs at excess energies \(2/(\alpha N)\) and \(1/(8\alpha N)\), where \(N=n+1\). Both survive uniformly through the stated linear degree range. The exact transform of \(F_n\) and an ordinary Gamma integral improve its signed high half-moment to \(O(b^{-3/2})\), independently of degree, and the exact scalar correction to \(O(b^{-1})\). It preserves the two signs. These are signs of the test function, with no negative-continuum conclusion.

The [quantitative compression theorem](../work/low-band-kernel.md#exponential-inverse-upper-bound) now supplies a full inverse upper bound. There is an absolute finite constant \(C\) such that, for every real \(b\ge1\),

\[
\|P_b^{-1}\|\le e^{Cb},\qquad
\|(I+K_b)^{-1}\|\le e^{Cb}.
\]

Together with the lower logarithmic rate at least \(4\pi\), this establishes exponential growth order for both full Hilbert inverse norms. The upper constant is not optimized or numerically certified. Every input spin and every integer opening is included.

For a unit Hilbert vector \(f\) supported below \(b\), set \(q=\langle f,P_bf\rangle\). The entire output at energy \(e=bz^2\) has a bound \(e^{C_Rb}\) on each fixed complex disk. The full cosine series retains a factor of the input energy \(E\), so its scalar input integral is bounded by Cauchy–Schwarz even when the unweighted scalar mass is infinite. In the scalar output, divide its entire function by \(z\); its zero at zero makes that quotient holomorphic and handles the rank-one square-root term.

Positivity of the larger compression \(P_{3b}\) bounds the squared output norm on \(2b<e<3b\) by \(Cb^3q\). That physical observation interval is common to every old spin. An elementary fixed-disk estimate propagates this smallness to \(0\le z\le1\): Taylor truncation followed by the shifted Legendre basis gives \(\sup|F|\le14M^{2/3}\|F\|_{L^2([\sqrt2,\sqrt3])}^{1/3}\) for a holomorphic function bounded by \(M\) on the disk of radius \(1000\). The complete proof includes its normalization, polynomial extrapolation constants and optimized finite Taylor degree. It yields \(\|R_bf\|\le e^{C_1b}q^{1/6}\), with the scalar measure recovered from its holomorphic quotient. Since \(f=P_bf-R_bf\) and \(\|P_bf\|\le Cb^{3/2}\sqrt q\), one obtains \(q\ge e^{-C_2b}\). Analyticity alone is not used as a quantitative estimate.

For \(I+K_b=P_b-12g_bg_b^*\), the lower quadratic bound survives on \(g_b^\perp\). There can be at most one spectral value below it; the known unique negative eigenvalue occupies that position. A fixed negative scalar test at cutoff \(1/4\) keeps that eigenvalue uniformly away from zero at all larger cutoffs. This proves the second inverse upper bound without a scalar compatibility denominator.

For any input \(s\), it follows that \(J_b(s)\le e^{Cb}\|s\|^2\) and \(\|P_b^{-1}s\|^2\le e^{2Cb}\|s\|^2\). At the prescribed proportional cutoffs, the actual unshifted source and its unshifted defect consequently have upper bounds exponential in \(a\) on the original source scale; for the defect use \(\|\delta\|\le Cb^3\|r\|\). Choosing \(\eta=0\) also bounds the scalar-subtraction infima from above. Thus there are uniform \(c_1,C_1>0\) such that each of the four normalized infima displayed above lies between \(e^{c_1a}\) and \(e^{C_1a}\) for sufficiently large allowed charge. Their exponential growth order is established, with no sharp rate asserted.

The arbitrary-input upper bound uses that input's own norm. By itself it does not control the specified threshold-compatible scalar coefficient or the unbounded threshold mass functional. These inverse-norm results neither exclude every proportional-cutoff construction nor produce an admissible spectrum. The Laguerre lower-bound profiles have nonzero input-spin components and remain outside the distinct scalar absolute-tail restriction discussed above.

The [quantitative threshold-mass theorem](../work/low-band-kernel.md#quantitative-threshold-mass) now supplies the required mass-domain estimate for the actual numerator. Define \(\|s\|_{\mathcal Y_b}=\sum_{|j|<b}|c_j|\int|s_j|d\mu_j\), with \(c_0=-1\), \(c_j=2d(|j|)\) for nonzero spin. The refined joint kernel bound and the divisor count give

\[
\|R_bf\|_{\mathcal Y_b}\le Cb^{5/2}\log^2(2+b)\|f\|_{\mathcal H_b},
\qquad \mathfrak a_b(R_bf)=\langle t_b,f\rangle,
\quad \|t_b\|\le Cb^{5/2}\log^2(2+b).
\]

The scalar input is controlled by its finite half-energy moment, and the scalar output is integrable despite the measure \(de/e\). The row's exact rank-one contribution is \(-24\sqrt b\,g_b\), and its remaining scalar coordinate is \(O(b^2\log(2+b)E)\). Every integer-spin opening is included. For \(s\in\mathcal H_b\cap\mathcal Y_b\), the equation \(P_b^{-1}s=s-R_bP_b^{-1}s\) proves both finite absolute weighted response mass and

\[
\mathfrak a_b(P_b^{-1}s)
=\mathfrak a_b(s)-\langle t_b,P_b^{-1}s\rangle.
\]

The response equation initially uses the source's mass norm and Hilbert norm. A [finite-measure inverse theorem](../work/low-band-kernel.md#finite-measure-inverse) then extends both full inverses to every finite signed or complex measure \(\nu\) on \(0<E<b\), \(|J|\le E\), with scalar zero atoms kept separate. Write \(\mathcal R_b\nu=(R_b\nu)d\mu\). The absolute kernel bound gives \(\|R_b\nu\|_{\mathcal H_b}\le Cb^{3/2}\log(2+b)\|\nu\|_{\rm TV}\), \(\|\mathcal R_b\nu\|_{\rm TV}\le Cb^2\log(2+b)\|\nu\|_{\rm TV}\), and the compatible Hilbert-to-mass bound. Set \(u=P_{b,H}^{-1}R_b\nu\). Its equation \(u=R_b\nu-R_bu\) first proves finite mass; then

\[
P_{b,M}^{-1}\nu=\nu-u\,d\mu,
\qquad \|P_{b,M}^{-1}\|_{{\rm TV}\to{\rm TV}}\le e^{Cb}.
\]

The homogeneous measure equation forces its solution into the Hilbert space and proves uniqueness. Replacing \(R\) by \(Q\) gives the same result for \(A_{b,M}\). The theorem includes positive nonzero-spin edge atoms and, under the closed upper-endpoint convention, atoms at \(E=b\), even in the newly opening spin channel. Every singular input part is preserved, including singular continuous measures, since the correction is an ordinary density. No atomic Gram form or positivity-preserving inverse is asserted.

Both measure inverse norms also retain lower logarithmic rate at least \(4\pi\). For sufficiently large \(b\), a discrete Hilbert eigenvalue \(\theta_b\) with \(0<|\theta_b|<1\) attains the inverse norm. Its eigenvector has finite mass because \((\theta_b-1)f_b=R_bf_b\), or \(Q_bf_b\). The same measure eigenvector gives the identical reciprocal eigenvalue in total variation, without comparing its two norms. Since \(\|\nu\|_{\rm TV}\le\|\nu\|_c\le4\sqrt b\|\nu\|_{\rm TV}\), the upper and lower statements hold in divisor-weighted variation as well. Thus both full finite-measure inverse norms have exponential growth order, including all integer openings. The scalar threshold functional is bounded in that mass norm and remains unbounded in the ordinary Hilbert norm.

The actual preprocessed source has \(\|\rho_L\|_{\mathcal Y_b}\le Ce^{S_a}\) and \(\|\rho_L\|\le Ce^{S_a}a^{-1/4}\). Counting the removed theta atoms with their divisor weights gives \(|D|\le Ca^{3/2}\). The quantitative mass estimate, or the stronger measure inverse theorem, consequently proves uniformly over the stated cutoff-ratio interval,

\[
|\mathfrak a_b(P_b^{-1}\rho_L)|+|D|\le e^{Ca},
\qquad
|\lambda_b|\le\frac{e^{Ca}}{|H_b|}\quad(H_b\ne0).
\]

The numerator estimate also holds at zeros of \(H_b\). The denominator itself has an exponential upper bound. A separate [quantitative selection theorem](../work/low-band-kernel.md#quantitative-denominator-selection) now gives an absolute finite constant \(C\) and, for every integer \(N\ge1\), a cutoff

\[
b_N\in[N+3/8,N+5/8],\qquad
|H_{b_N}|\ge\exp\![-C(N+1)^5\log(N+3)].
\]

The proof quantifies the fixed-spin continuation used in the locally finite zero theorem. With scalar coordinates \(e=bx^2\), \(f_0=xF_0\), all continued blocks act on a fixed sum of \(2N+1\) ordinary \(L^2([0,1])\) spaces. The exact scalar zeros remove the apparent division by \(x\); the scalar rank kernel is \(24by\). The arcosh branches glue on the upper half disk \(|b|<10(N+1)\) and neighborhoods of zero and \(N+1/2\), without continuation across the intervening real branch points.

Taking output Taylor radius \(1+1/\log[100(N+1)]\) bounds the magnitudes of the output and input energies by \(C(N+1)\). The intact cosine series, with its continued zeroth term, then has bound \(e^{C(N+1)}\). Its output Taylor series converges normally in trace norm. The rank of a degree-\(m\) approximation is at most \((2N+1)(m+1)\), and its geometric remainder bounds all singular values. The border adds only two ranks. Their \(\log(1+s_k)\) sum controls the ordinary and bordered Fredholm determinants by

\[
|\Delta_N(b)|,\ |\mathcal F_N(b)|
\le\exp\!\bigl[C(N+1)^3\log(N+3)\bigr].
\]

At zero the nonzero-spin block is \(I+iT_N\) with \(T_N\) self-adjoint and trace class. Thus \(|\Delta_N(0)|\ge1\) and \(\mathcal F_N(0)=-2\Delta_N(0)\). Both determinants are holomorphic throughout the stated domain, including any zeros of the continued operator determinant. On the physical interval, positivity and the injective coordinate map prove \(\Delta_N\ne0\) and \(H_b=\sqrt b\,\mathcal F_N/\Delta_N\). This avoids requiring a bounded complex inverse.

The remaining propagation estimate is self-contained. For any holomorphic \(F\) on the same upper domain and two endpoint disks, with \(|F|\le M\), \(M\ge2\), \(|F(0)|\ge1\), one has

\[
\max_{x\in[N+3/8,N+5/8]}|F(x)|
\ge M^{-768\pi(N+1)^2}.
\]

An annular maximum principle first gives a point near \(i/32\) with value at least \(M^{-3}\). In an upper half disk of radius \(4(N+1)\), the Poisson integral of the target interval minus a suitable multiple of the height is a harmonic barrier: it is nonpositive on the semicircle, has boundary value one on the target's interior and zero elsewhere on the real diameter away from its endpoints. Its value at that point is at least \([192\pi(N+1)^2]^{-1}\). The subharmonic maximum principle gives the displayed exponent. Uniform boundedness inside the upper domain suffices at the omitted branch points. Applying this to \(\mathcal F_N\), and then using the determinant upper bound, proves the stated denominator selection.

For the actual allowed charges, take \(N_a=\lfloor3a/800\rfloor\) and \(b(a)=b_{N_a}\). Then \(b(a)/a\to3/800\) and lies in \([1/400,1/200]\) for all sufficiently large \(a\). The uniform numerator theorem yields

\[
|\lambda_{b(a)}|\le\exp\!\bigl[Ca^5\log(2+a)\bigr].
\]

This is quantitative control of the actual compatibility quotient on a selected sequence. The constants are not optimized or numerically certified, and no one fixed cutoff ratio is asserted to have this separation. A lower bound \(|H_b|\ge e^{-C_0a}\) on selectable proportional cutoffs would give the stronger exponential-in-\(a\) coefficient estimate; it remains unproved. Such separation is sufficient rather than necessary, since actual numerator cancellation could also control the quotient. The finite-energy continuum sign remains separate.

The [actual absolute-moment theorem](../work/low-band-kernel.md#actual-absolute-moment-amplification) adds a source-specific lower bound through a different argument. For \(f=P_b^{-1}(s-\eta g_b)\), project its equation onto \(g_b^\perp\) before taking norms. The full kernel gives \(\|R_bf\|\le Cb\log(2+b)M_{1/2}(f\,d\mu)\), and \(|\langle g_b,f\rangle|\le M_{1/2}(f\,d\mu)\). Therefore

\[
\|f\|_{\mathcal H_b}\le\|s\|_{\mathcal H_b}
+C'b\log(2+b)M_{1/2}(f\,d\mu),\qquad b\ge1,
\]

uniformly over every complex \(\eta\). For \(s=r\) or \(s=\delta\), the retained ordinary inverse-vector lower eventually dominates the polynomial \(\|s\|\) term. With \(n=\lfloor10^{-6}a\rfloor\), \(N=n+1\) and the same \(\beta_*>0\) as above, this proves

\[
\min_{s\in\{r,\delta\}}\inf_{\eta\in\mathbb C}
\frac{M_{1/2}((P_b^{-1}(s-\eta g_b))d\mu)^2}{\|r\|^2}
\ge\frac{c_*a^{-13/2}}{N\log^2(2+a)}e^{2\beta_*n}.
\]

Since \(M_{1/2}(f\,d\mu)\le\sqrt b\|f\,d\mu\|_{\rm TV}\), the corresponding total-variation squared ratio has lower bound \(c_*a^{-15/2}e^{2\beta_*n}/[N\log^2(2+a)]\). Both bounds have positive lower logarithmic rate \(2\cdot10^{-6}\beta_*\), with the original unshifted source's squared Hilbert norm as denominator. The unshifted responses and all four infima also have exponential upper bounds on that scale, by selecting \(\eta=0\). An upper bound for a specified arbitrary subtraction still uses its own input norm.

For \(s=r\), the actual compatible coefficient \(\eta=\lambda_b\) is included in these lower bounds. Restoring the mandatory theta atoms increases both absolute moments, since the atomic and continuous parts are mutually singular. The shifted defect remains a separate test quantity. These results control absolute variation; they supply no sign or lower bound for the signed arithmetic edge coefficient, and no continuum-positivity conclusion.

The boundary-strip estimates control the spin components of the unshifted defect \(\delta=(P_b-I)r\) uniformly through \(|j|\le L\sqrt a\), for each fixed \(L\). The new full inverse upper bound complements those estimates, while the selected-cutoff theorem bounds the compatibility quotient on the stated larger scale. The exterior-column signs needed for positivity remain open. One global shortcut remains excluded: at fixed sufficiently large \(a\), with the reference preprocessing frozen, the actual continuum has no finite-norm Gram representative on all compact energy tests. Scalar translated bumps have uniformly bounded Gram norm but source pairings tending to infinity. This gives no obstruction to a finite representing vector at one chosen proportional cutoff. A separate continued cusp-feature calculation confirms divergence of the naive vacuum assignment, without identifying that divergent sum with the canonical entire kernel.

The [complete fixed-spin calculation](../work/cutoff-response.md#full-first-action-at-fixed-nonzero-output-spin) supplies the nonzero-output estimate just used. Fix \(j\ne0\) and \(0<\eta_0<\eta_1\), before \(a\to\infty\). Uniformly for \(\eta_0a\le e\le\eta_1a\), the actual preprocessed source obeys

\[
q_{K\nu_a,j}(e)=q_{R\nu_a,j}(e)
=O_{j,\eta_0,\eta_1}(e^{S_a}a^{-1/4}).
\]

The proof reduces the exact source to a Gaussian input-spin measure with total-variation error \(O(e^{S_a}a^{-3/2})\); energy collapse and phase linearization cost \(O(e^{S_a}\log(2+a)/\sqrt a)\). A smooth auxiliary modular completion bounds the entire central-zeta Gaussian sum by \(O_j(X^{3/2})\), \(X=\sqrt a\), including its higher-order Fourier remainder. For the remaining full higher-kernel sum, Poisson summation and reciprocal modular phases give a periodic mean \(c_{|n|}(j)/|n|\) with discrepancy \(O(|n|)\). Partial summation bounds its oscillatory branch by \(O_j(\log^2(2X))\), while a symmetric Gaussian second difference controls the shifted branch, including integer resonances. Restoring the Poisson factor gives \(O_j(X\log^2(2X))\). No continued constant or denominator has been discarded.

Consequently \((P_b\rho_L)_j(b-t)/\rho_{L,j}(b-t)=1+O_j(a^{-1/4})\) for bounded \(t\ge0\); together with the sharper scalar estimate this holds on every fixed finite set of output spins. The constants in this first version may depend on that set.

The [uniform Gaussian-spin theorem](../work/cutoff-response.md#full-first-action-through-the-gaussian-spin-range) now extends the estimate to every integer \(|j|\le L\sqrt a\), for each fixed \(L>0\). For the prescribed preprocessed source, with no independently growing reserve, uniformly on compact positive ranges of \(e/a\),

\[
|q_{R\nu_a,j}(e)|\le C_L e^{S_a}a^{-1/4}\log(2+a).
\]

Here \(R\) is the rank-one-corrected kernel; at nonzero output spin it equals \(K\), while its scalar bound follows from the stronger earlier cancellation. The weighted Gaussian replacement and phase reduction are uniform in this range. The complete higher-kernel sum is \(O(Xd(|j|)\log^2(2X))\), \(X=\sqrt a\), for nonzero \(j\); its proof retains every reciprocal phase and exact resonance.

The central arithmetic estimate is stronger in scope. For each Schwartz weight \(W\), all \(X\ge1\) and every nonzero integer \(j\),

\[
\left|\sum_{J\ne0}Z_{j,J}(1/2)W(J/X)\right|
\le C_W\left(X\sqrt{|j|}+X^{5/4}|j|^{1/4}\right)
\log(2+|j|X).
\]

Selberg's divisor identity reduces the sum to arithmetic progressions for a single fixed auxiliary modular completion. Positive Hecke averages of the absolutely convergent Eisenstein series bound those progressions. The finite-modulus Weil estimate bounds the complete auxiliary higher-order Fourier remainder by \(O(N^{-1/4}\log(2+N))\) at height \(1/N\), with both Fourier signs retained. Tracking the Eisenstein parameter explicitly before choosing it near one gives the single logarithmic loss. No conjectural central-zeta bound or evaluation at the Eisenstein pole is used.

It follows that \((P_b\rho_L)_j(b-t)/\rho_{L,j}(b-t)=1+O_{L,T_0}(a^{-1/4}\log(2+a))\) uniformly for integer \(|j|\le L\sqrt a\) and \(0\le t\le T_0\). The Gram action \(P_b\rho_L\) is therefore positive on this entire boundary strip at sufficiently large charge. This gives neither a full ordinary or dual defect-norm estimate nor control of the physical edge \(e=|j|\asymp a\), the inverse, threshold quotient or solved continuum. The microscopic scalar sign below concerns a different energy range.

The [microscopic actual-source test](../work/low-band-kernel.md#microscopic-scalar-scale) now gives a complementary sign and lower bound. For the specified preprocessed reference, at fixed \(\kappa\in[1/400,1/200]\), put \(C_\kappa=A_\kappa\kappa^{1/4}/(\sqrt2\pi)\) and \(\delta_a=(P_b-I)\rho_L\). Locally uniformly for fixed \(x>0\),

\[
\sqrt a e^{-S_a}\delta_{a,0}(x/a)
\longrightarrow C_\kappa[\cos(4\pi\sqrt{\kappa x})-1].
\]

The same limit holds for \((P_b\rho_L)_0(x/a)\), so that first action is strictly negative on every fixed compact \(x\)-interval excluding the zeros \(n^2/(4\kappa)\), for sufficiently large allowed charge. Gaussian input spins become uniform modulo each fixed denominator; the Ramanujan residue average kills every denominator greater than one, while a uniform \(O_X(1/N)\) tail justifies the full sum. This is an interior first-action statement, with no sign inferred for the inverse or exterior continuum.

Scalar tests supported at \(e=O(1/a)\) have Gram energy approaching their ordinary norm. The [dual defect estimate](../work/low-band-kernel.md#actual-dual-defect-energy-lower-bound) consequently gives

\[
a e^{-2S_a}J_b(\delta_a)\longrightarrow\infty.
\]

This scalar test alone excludes an \(O(e^{2S_a}/a)\) bound without deciding smallness relative to \(\|\rho_L\|^2\asymp e^{2S_a}/\sqrt a\); the full-spin thermal theorem above proves a divergent ratio. The [ordinary scalar norm estimate](../work/low-band-kernel.md#scalar-norm-versus-full-source-norm) makes the norm distinction explicit: \(a e^{-2S_a}\|\delta_{a,0}\|_0^2\to\infty\), but \(\|\delta_{a,0}\|_0^2=O(e^{2S_a}\log^5(2+a)/a)\). Thus the scalar defect exceeds the scalar input in norm, while its ratio to the full source norm is \(O(a^{-1/4}\log^{5/2}(2+a))\to0\). Neither ordinary-norm conclusion controls the nonzero-spin defect or supplies a dual-energy upper bound.

There is nevertheless an exact [finite-column identity](../work/low-band-kernel.md#exact-source-identity) for the threshold-compatible exterior response:

\[
q_b(z)=\sum_i m_iT_b(z,p_i)+\frac{6\eta_{g,b}(z)}{H_b},
\qquad H_b=\mathfrak a_b(P_b^{-1}g_b)\ne0.
\]

The finite list contains the four vacuum rows, the censored pair and the negatives of the positive-energy low-theta atoms removed during preprocessing. The separate \(+6\) term accounts for the original scalar threshold of \(6\Theta\). Every scalar input square-root term cancels from \(T_b\), so its input energy continues as an entire function at fixed input spin. Thus the censored values use the canonical entire kernel, with no termwise continuation of the divergent feature sum. The formula preserves all threshold data but does not assign a sign to the solved continuum.

The [actual exterior observable](../work/cutoff-response.md#positive-thermal-observable-of-the-actual-exterior) gives a related exact identity that removes the inverse from a tested response. If \(f\) is an exponentially decaying full thermal null with \(Pf=0\), \(f_0(0)=0\) and \(\langle g,f\rangle=0\), then at every finite cutoff with \(H_b\ne0\),

\[
\langle f_H,q_H\rangle=\langle f,\rho\rangle
=-\sum_i m_i f(p_i).
\]

The first equality follows by pairing the low null equation with \(P_b^{-1}(\rho_L-\lambda_b g_b)\); the scalar coefficient cancels exactly. The second uses the ordinary canonical modular completion of each seed, including censored input. All integrals converge absolutely at fixed charge, including the scalar origin and nonzero-spin edges. Direct atoms remain separate.

A positive periodic Poisson angular weight \(p_h(x)=\sinh h/[\cosh h-\cos(2\pi x)]\) has Fourier coefficients \(e^{-h|j|}\). Balance a crossing at a fixed height \(y\in(1/2,3/4)\) against height \(4/5\) to cancel the scalar origin. For fixed \(0<h<8\pi/5-2\pi y\), the resulting null satisfies

\[
f_j(E)=\sqrt y\,e^{-2\pi yE-h|j|}+O(e^{-(8\pi/5)E}),
\qquad
f_j(E)>0
\]

on the entire physical cone above one fixed energy. The linear Fourier exponent is essential to this estimate at \(|j|=E\). Hence it is a positive test of every exterior sector once \(b=\kappa a\) is sufficiently large. For the prescribed preprocessed source, with no independently growing reserve, its exact signed-continuum pairing is

\[
\langle f_H,q_H\rangle
=\frac{p_h(0)y}{\sqrt{2a}}
(1-e^{-2\pi/y})^2 e^{2\pi a/y}
\bigl(1+O(a^{-1})\bigr)>0,
\]

uniformly over the admitted cutoff ratios. The coefficient follows from the transformed vacuum's unique height maximum at zero angle. The balancing height, positive-energy censored pair and preprocessed theta list contribute smaller terms. This positive pairing does not imply pointwise nonnegativity of the continuum. Its exponential scale is fixed by the transformed vacuum and does not control the response near the removed band. The same sign limitation holds for the stated fixed finite combinations of thermal heights with positive slowest tail; charge-dependent cancellations require a separate estimate.

The [actual large-output theorem](../work/cutoff-response.md#actual-large-output-response) supplies a pointwise upper estimate for the complete compact correction. Subtract twice the radius-one theta function from the fixed canonical auxiliary \(\mathcal P_{1,1}\). The two scalar threshold terms cancel, leaving a smooth modular function bounded on the full upper half-plane. The fixed-height Fourier bootstrap proves thermal convergence before any index-dependent height is used. At height \(1/|j|\), its higher-order row, direct seed and theta row are uniformly bounded, while the central row is \(2Z_{j,1}(1/2)|j|^{-1/2}K_0(2\pi)\). Hence

\[
|Z_{j,1}(1/2)|\le C\sqrt{|j|},\qquad
|Z_{m,n}(1/2)|\le C\sqrt{|mn|}\,
\sigma_{-1}(\gcd(|m|,|n|)),\quad mn\ne0.
\]

The second bound uses the exact finite Selberg divisor identity at its regular central value. Both index signs are included; a single zero index has zero central value. Combining this estimate with the full higher-order kernel gives

\[
|Q_\nu(e,j)|\le C\sqrt e\log(2+b)M_{1/2}(\nu),
\qquad M_s(\nu)=\sum_J\int E^s\,d|\nu_J|(E),
\]

for every finite signed uncensored measure supported on \(0<E\le b\), \(|J|\le E\), and every physical output \(e\ge|j|\). Physical endpoint atoms are allowed; a scalar threshold atom remains separate. Nonzero-spin edges use continuous numerator limits.

For the prescribed actual repair, let \(f=P_b^{-1}(\rho_L-\lambda g_b)\), with \(\lambda\) fixed by the threshold condition, and include the removed low theta atoms in \(\nu=\nu^{\rm at}+f\,d\mu\). The scalar band equation gives \(f_0(E)=-(\lambda+12\langle g_b,f\rangle)\sqrt E+O(E)\), proving finite ordinary mass without presuming it from the Hilbert norm. Restoring the atoms makes the complete input threshold exactly \(\sum_Jc_Jm_J=4d(K)\), where \(c_0=-1\), \(c_J=2d(|J|)\) and \(m_J=\nu_J((0,b])\). The actual exterior is therefore

\[
q_b(e,j)=q_{C_a,j}(e)
-\bigl(\lambda+12\langle g_b,f\rangle\bigr)g(e,j)-Q_\nu(e,j).
\]

The rank-one coefficient is retained in the scalar sector. Set \(\mathcal U_a=|\lambda|+C\log(2+b)M_{1/2}(\nu)\), with one sufficiently large absolute constant. The full baseline lower bound gives \(q_b(e,j)\ge c_*a^{-3/2}e^{2\pi\sqrt{0.59ae}}-\sqrt e\,\mathcal U_a\). The full inverse upper theorem and Cauchy–Schwarz for the half-energy moment give \(\mathcal U_a\le Ca^2e^{Cb}(e^{S_a}+|\lambda|)\). Thus the [quantitative positive tail](../work/cutoff-response.md#quantitative-positive-tail) is

\[
\boxed{q_b(e,j)>0\quad\text{for}\quad
e\ge C_1a+\frac{C_2}{a}\log^2(2+|\lambda|),
\qquad j\in\mathbb Z,\quad |j|\le e.}
\]

The constants are absolute and finite for the stipulated cutoff-ratio interval, but are not optimized or numerically certified. The result holds for every sufficiently large allowed charge and every admitted \(H_b\ne0\), regardless of the coefficient's size or sign; the proof controls unbounded output energies uniformly. A uniform \(O(a)\) onset would follow from \(\log(2+|\lambda|)=O(a)\), which remains unproved. The high atoms stay separately nonnegative. Positivity from the cutoff up to this onset is still unresolved.

The quantitative numerator estimate also gives a [tail bound in the universal band denominator](../work/cutoff-response.md#quantitative-positive-tail):

\[
q_b(e,j)>0\quad\text{if}\quad
e\ge C_3a+\frac{C_4}{a}\log^2(2+|H_b|^{-1}),
\qquad j\in\mathbb Z,\quad |j|\le e.
\]

Indeed \(\log(2+|\lambda_b|)\le Ca+\log(2+|H_b|^{-1})\), and squaring yields this sufficient onset. The denominator depends only on the full band operator; the source and mandatory atom preprocessing have already been included in the uniform numerator estimate. The quantitatively selected cutoffs \(b(a)=b_{\lfloor3a/800\rfloor}\) now give

\[
\boxed{q_{b(a)}(e,j)>0\quad\text{for}\quad
e\ge Ca^9\log^2(2+a),\qquad j\in\mathbb Z,\quad |j|\le e.}
\]

This is a charge-uniform sufficient onset for the actual solved continuum, including all physical integer-spin edge limits; the surviving high atoms are nonnegative separately. It follows by inserting \(\log(2+|H_{b(a)}|^{-1})\le Ca^5\log(2+a)\) in the preceding tail bound. It is an upper bound on an onset, with no sharpness or lower bound on the actual onset asserted. An unconditional \(O(a)\) onset and positivity throughout the remaining interval above the cutoff are still unproved.

The [linear-window theorem](../work/cutoff-response.md#a-linear-window-for-actual-positivity) gives a different, exact reduction. There is an absolute finite \(C_0\) such that, at every sufficiently large allowed charge and every admitted proportional cutoff,

\[
\boxed{
q_{b,j}(e)\ge0\ \text{for all }e>\max(b,|j|),\ j\in\mathbb Z
\quad\Longleftrightarrow\quad
q_{b,j}(e)\ge0\ \text{for }\max(b,|j|)<e\le C_0a,\ j\in\mathbb Z.
}
\]

Its source-independent input is a quantitative sign theorem for \(\eta_{g,b}=g-R_{HL}P_b^{-1}g_b\). The exact all-spin thermal null \(h_j(E)=e^{-x}x(x^2-9x/2+3)\), \(x=2\pi E\), has zero scalar threshold value, zero half moment and \(Ph=0\). Thus \(\langle h_H,\eta_{g,b}\rangle=0\), while \(h\) is positive above \((9+\sqrt{33})/(8\pi)\). Quantitative scalar analytic propagation, anchored by \(1-12C_b\le1-12C_1<0\), and the full exponential inverse upper bound show that both positive and negative \(h\)-weighted masses of \(\eta_g\), summed over spins, are at least \(e^{-Kb}\) inside \(b<e<Lb\), for fixed absolute \(K,L\). Both signs in the scalar sector alone are not claimed.

The actual unshifted residual obeys \(|\eta_{\rho,b}|\le e^{Ca}\) on that same finite window, with every vacuum, pair, rank and preprocessed theta term retained. If the actual continuum is nonnegative there, pairing separately with the two sign portions forces \(|\lambda_b|\le e^{C'a}\). The coefficient-dependent tail then supplies positivity above another constant times \(a\), proving the equivalence. In particular any negative continuum has a witness below \(C_0a\), and \(|\lambda_b|>e^{C'a}\) forces one already below \(Lb\). This uses no denominator lower bound and applies separately at each cutoff, including integer openings with the fixed atom convention. The constant is not optimized or numerically certified. The theorem does not establish its finite-window premise, an unconditional exponential coefficient upper bound, or a discrete integer spectrum.

At a positive integer edge \(e=j=k>b\), the vacuum denominator-one term vanishes exactly. The censored pair supplies the leading exponential, and the [exact edge formula](../work/cutoff-response.md#exact-nonzero-spin-edge) is

\[
q_b(k,k)=e^{2\pi\sqrt{0.6ak}}
-2\sum_{J\ne0}Z_{k,J}(1/2)m_J+\mathcal E_{a,k},
\]

with \(|\mathcal E_{a,k}|\le Cak e^{\pi\sqrt{2ak}}+Ck^{1/4}\sigma_{-1/2}(k)\log(2+kb)M_{1/4}(\nu)\). The complete higher-order bound follows from the [finite-modulus Weil estimate](https://arxiv.org/pdf/2208.01295v2), page 1, (1.1)–(1.2), and retains scalar input and the subtracted cosine bracket. Along an allowed integer sequence \(k/a\to\sigma>\kappa_+\), if this error is negligible at the pair's exponential scale, a limiting normalized signed arithmetic response above one forces a negative edge and an open negative interval, while one below one proves a positive edge. No such signed mass estimate or uniform interval width is asserted. The single threshold constraint does not evaluate that distinct arithmetic response, and inverse norm lower bounds do not determine its sign.

The [infinite-seed investigation](../work/infinite-seed-route.md) replaces that threshold-convergence assumption with a necessary cancellation estimate for standard finite regulators. At fixed \(c\), nonnegative spinning-seed weights have induced nonvacuum scalar threshold coefficient \(D_N=-6+2\sum_n w_{n,N}\sigma_0(|J_n|)\). If \(D_N\to\infty\) and the scalar Laplace transforms \(Q_N(y)\) remain bounded at a fixed \(y>0\), the negative weighted variation is at least \(D_N-Q_N(y)\) and diverges. Positive integer limiting weights on infinitely many distinct seeds suffice for this divergence. Thus these completed regulators cannot all be positive with bounded thermal trace. Final-spectrum integrality does not imply integer seed weights, and a thermally convergent signed resummation remains possible: an explicit nonmodular measure example has divergent cancellation and a positive atomic limit.

For positive integers \(M,B\) and the quadratic lattice \(E_n=Mn^2-B,\ J_n=Mn^2+B\), the fixed-denominator Abel limit produces atoms at \(e=\ell^2/(2M)\) after removing a smooth term that diverges already at denominator one. The ordinary denominator series for its first atom then fails the necessary term condition, as proved using coherent roots modulo prime powers. These facts do not permit exchanging regulators or exclude a combined continuation.

An exact two-component theta construction nevertheless supplies a globally modular, all-temperature absolutely convergent expansion with integer atomic coefficients. For the uncut \(M=B=1\) lattice, its first scalar atom is \(984\delta_{1/2}\) in shifted energy. At \(c>25\), all its nondegenerate kernels have strictly positive chiral weights, but it has no Virasoro vacuum and contains a nonscalar seed with \(E=-1,J=1\), of dimension \(a-1\). Positivity of all coefficients is unproved, and equality with an infinite KM resummation is not asserted. It is not an eligible counterexample.

Removing finitely many low lattice seeds through the prescribed KM subtraction and inserting the completed Virasoro vacuum defines another exact modular function. For \(c>25\), its scalar continuum is nonzero on every open interval: the vacuum moment pole at \(z=1/(2a)\) survives these subtractions and every further finite signed \(E\geq0\) correction. If the resulting full nonvacuum measure is positive, its gap is at most \(a\), and it is not purely atomic. This excludes the specified finite repair; a different infinite modular correction remains open. No infinite completion satisfying all torus conditions has been obtained.

The [increasing-index theta investigation](../work/infinite-theta-route.md) supplies a concrete row-level mechanism for such an infinite correction. For every integer \(N\geq3\), it expresses \(1-q\) as an absolutely normally convergent sum of unary theta components with integer coefficients \(\pm1\), with every term of its infinite correction starting at exponent at least \((N-1)^2\). Multiplying by \(q^{-\xi}\), where \(\xi=(c-1)/24\), gives the exact vacuum numerator. This preserves local finiteness of the original exponents but changes the individual modular transformation laws; it does not supply a full modular pairing. For the unshifted identity, applying \(S\) gives paired correction rows with nonsummable total variation on every positive energy interval, while their holomorphic function series still converges normally.

A different estimate obstructs a specified positive pairing construction. Let \(f_{M,r}\) be weight-\(1/2\) forms in the standard \(2M\)-component unary Weil representation, with integer Fourier coefficients, every exponent at least \(-\xi\), and a coefficient of modulus one at \(-\xi\). For the diagonal modular pairing

\[
F_M(\tau)=\sqrt y\sum_{r\bmod 2M}|f_{M,r}(\tau)|^2,
\qquad
\mathcal A_M(Y)=\int_0^1F_M(x+iY)\,dx,
\]

flatness of the \(S\) matrix, coefficient extraction and \(|n|\leq n^2\) for integers give

\[
\mathcal A_M(2/5)\geq
2\sqrt{M/5}\,e^{8\pi\xi/5}.
\]

At fixed \(c\), these blocks cannot have bounded scalar averages as \(M\to\infty\). If their complete state spectra are nonnegative, bounded thermal traces would also bound those averages and are therefore impossible. A specified integral positive semidefinite metric on copies of the same Weil representation obeys the same estimate under the same exponent floor for nonnull coefficients and with squared seminorm one for its polar coefficient. The estimate needs no convergence of a selected component or interchange with vacuum projection.

The metric restriction is essential. An explicit embedding into higher written index gives integral positive semidefinite metrics on the residue space while leaving the entire modular function unchanged. This counterexample prevents extending the trace bound to arbitrary residue metrics; it does not isolate the vacuum. General signed pairings and increasing rational normalization denominators are also outside the integral bound, and final-spectrum integrality does not imply an integral vector-valued factorization. The infinite theta row has therefore advanced to an explicit convergent identity, with its full positive modular completion still unconstructed.

The [indefinite-theta investigation](../work/indefinite-theta-route.md) now gives a concrete modular limit beyond the preceding pairing bounds. For coprime integers \(P,Q>1\), let \(M=PQ\), \(u\equiv1\pmod{2P}\), \(u\equiv-1\pmod{2Q}\). The exact pairing

\[
\sum_{r\bmod2M}\theta_{M,r}(\tau)
\overline{\theta_{M,ur}(\tau)}
\]

is the circle Narain charge spectrum at \(R^2=P/Q\). Its integral symmetric permutation matrix commutes with the Weil representation and has \((P-1)(Q-1)/2\) negative eigenvalues even after identifying equal theta labels. The expansion nevertheless has positive integer charge coefficients.

As \(P/Q\) tends to a positive irrational number, the full partition functions converge normally in the two independent character variables and thermally at every positive temperature. The limit remains discrete with positive integer multiplicities. Its zero-right-charge row improves from \(\theta_{M,0}\) to one while the full traces stay bounded. Irrational exponents distinguish this limit from the earlier fixed-level embedding. Thus positive final coefficients do not force a positive semidefinite pairing, and increasing theta index can improve an actual charge row.

This does not isolate the Virasoro vacuum. For \(K\geq2\) copies, \(c=K\), the oscillator series \(S(q)=\prod_{n\geq1}(1-q^n)^{-1}\) leaves the reduced row \(q^{-(K-1)/24}S(q)^{K-1}\), instead of \(q^{-(K-1)/24}(1-q)\). The exact difference has nonnegative integer coefficients and coefficient \(K\) at weight one. The full Virasoro-primary decomposition is positive and integer but retains \(K\) chiral primaries of weight one in each chirality. This family therefore fails chiral exclusion and has gap at most one as \(K\) grows.

For a separate finite factorization \(Z=f^tH\bar f/|\eta|^2\) with real coefficient vectors and real symmetric \(H\), assume grouped factor exponents \(e\geq-\xi\), \(\xi=(c-1)/24\). Write \(a_e\) for its coefficient vectors and \(b=a_{-\xi}\). Exact vacuum rows require \(b^tHb=1\) and \(b^tHa_e=v_e\), where \(v_e=\mathbf1_{e=-\xi}-\mathbf1_{e=1-\xi}\). The residual vectors \(c_e=a_e-v_e b\) then give every candidate primary coefficient as \(c_e^tHc_{e'}\). Positivity requires this bilinear form to be nonnegative on pairs in the cone generated by those vectors; integrality is a separate condition. This cone condition and positive semidefiniteness are incomparable.

A proposed gap \(g\) makes \(W_g=\operatorname{span}\{c_e:0<e+\xi<g/2\}\) totally isotropic in \(b^{\perp_H}\). If \(H\) has inertia \((p,q,z)\), then

\[
\dim W_g-\dim(W_g\cap\ker H)\leq\min(p-1,q).
\]

This is a quantitative necessary condition within the stated factorization, exponent-floor and exact vacuum-window assumptions. No such factorization is inferred for the full torus class, and no global coefficient cone completing the required vacuum has been constructed.

The [oscillator-correction investigation](../work/oscillator-correction-route.md) tests the remaining chiral row directly. At fixed common oscillator rank \(K>1\), the required charge numerator is

\[
B_K(q)=(1-q)\prod_{n\geq1}(1-q^n)^{K-1}.
\]

It has coefficient \(-K\) at \(q\) and is not a polynomial. Negative numerator weights alone are not an obstruction to positive final multiplicities: the exact reflection identity \(Z_{\mathrm{orb}}(R)=\tfrac12 Z_R+Z_2-\tfrac12 Z_1\), in the self-dual-radius-one convention, removes the circle current while preserving positive integer states. Its generic right-vacuum numerator is \(1-q+q^4-q^9+\cdots\), so an extra chiral primary remains at weight four. Products at \(c=K\) retain relative-stress primaries and twisted states of dimension \(1/8\), and fail the target.

For an irreducible simply-laced root lattice \(Q\) of rank \(r\), connected horizontal-group projection, including transformations mixing Cartan and charged currents, has the exact vacuum-module character

\[
\eta^{-r}P_Q(q),\qquad
P_Q(q)=\prod_{\alpha>0}(1-q^{\operatorname{ht}\alpha})
=\prod_{i=1}^r\prod_{j=1}^{m_i}(1-q^j),
\]

where \(m_i\) are the exponents. Weyl constant-term extraction proves this identity. For \(r>1\), unitarity turns the first extra character coefficient into a chiral primary at weight \(m_2+1\): weights \(3,4,5,6,8\) for the \(A,D,E_6,E_7,E_8\) families respectively. Reducible systems retain relative stress tensors; neutral oscillator directions retain currents. Subgroups of the specified connected group cannot remove these invariants. This character alone is not asserted to be a modular partition function.

Disconnected enhanced symmetry is addressed separately for \(V_{A_{N-1}}=L_1(\mathfrak{sl}_N)\), \(N\geq4\). An explicit oscillator vector \(W_4\) is annihilated by positive Virasoro modes and every root-current zero mode. It is even under the outer automorphism and hence fixed by the full automorphism group. Its exact norm is

\[
\|W_4\|^2=
\frac{144(N-1)(N-2)(N-3)(N+1)}
{N^2(5N+17)}>0.
\]

Every consistent unitary orbifold whose left action is through that group retains \(W_4\) tensored with the right vacuum. This excludes chiral isolation in this unbounded \(c=N-1\) family even when the projection mixes charged and oscillator currents. It is not a restriction on arbitrary deformations or signed differences of orbifold partition functions.

Finally, at fixed \(K\), the connected-singlet polynomials \(P_Q\) for ADE root systems of rank at most \(K\) span a finite-dimensional polynomial space. Signed combinations of functions with exact vacuum rows \(\eta^{-K}P_Q\) cannot converge to the required row if their two-variable functions converge locally normally and their right-vacuum projections converge uniformly over the regulators. The row limit then remains in that closed polynomial space, whereas \(B_K\) is not a polynomial. A coefficientwise sum has the same obstruction when projection commutes with the sum. Infinitely many distinct full modular spectra and signed coefficients are allowed; no finite-dimensional modular orbit is inferred.

Uniform vacuum projection is an additional hypothesis. A sufficient condition is uniformly bounded weighted signed variation and uniformly vanishing variation in \(0<\bar h<\delta\) as \(\delta\downarrow0\), for every fixed positive left temperature. Positive integer atoms at \((h,\bar h)=(j+1/N,1/N)\), with fixed integer \(j>0\), show why local normal convergence and bounded thermal moments alone do not suffice: every approximant has zero right-vacuum row, while its limit has one. This example is nonmodular. A successful correction within the stated row class would need such nonuniform projection or different ingredients; no admissible correction has been constructed.

The [modular vacuum-limit note](../work/modular-vacuum-limit-route.md) now realizes projection failure with exact modular functions. At fixed \(c=2\), two circle factors with \(R_N^2=1+\sqrt2/N\), \(N\geq6\), have positive integer Virasoro-primary decompositions, gaps \(1/(2R_N^2)>0.4\), and normal convergence at every pair of independent temperatures to the self-dual-radius theory. Their exact right-vacuum rows change from \(\eta^{-2}\) at every finite \(N\) to \(\theta_1^2/\eta^2\) in the limit, where \(\theta_1(\tau)=\sum_{k\in\mathbb Z}q^{k^2}\). Four primaries at \((h,\bar h)=(1+\epsilon_N,\epsilon_N)\), \(\epsilon_N=1/(2N^2R_N^2)\), reach \((1,0)\). The row crossover for \(Y_N\to\infty\) with \(Y_N/N^2\to t\) is \(\theta_1(\tau+it/2)^2/\eta(\tau)^2\), for finite \(t\), and \(\eta^{-2}\) for \(t=\infty\).

Every member already has two oscillator chiral primaries, so this is a modular example in the larger chiral class at one fixed central charge, not a sequence in \(\mathcal T_2\) or a counterexample to C. The signed modular sequence \(Z_*-Z_N\) converges normally to zero while retaining the same nonzero projected row. It proves that signed modular cancellation can remain invisible to a limit taken before vacuum projection.

There is a stronger obstruction at fixed \(c\) when every regulator itself has a positive Virasoro-primary decomposition with the same one prescribed vacuum. Normalize its right-vacuum row by \(q^{c/24}\mathcal E(q)^{-1}\), where \(\mathcal E(q)=\prod_{n\geq1}(1-q^n)^{-1}\). If these normalized rows lie in a fixed finite-dimensional analytic space \(W\) excluding \(1-q\), some finite coefficient functional separates that vacuum from \(W\). Positivity then forces a uniform positive amount of chiral primary multiplicity below a fixed finite integer weight. This mass persists in every independent-temperature limit, so a positive limiting spectrum cannot have the isolated vacuum, even without uniform vacuum projection. The theorem applies to the preceding bounded-degree connected-singlet numerator space, and to other finite-dimensional row spaces whose vacuum exclusion is proved separately. It does not apply to signed regulators whose final limit alone is positive.

For the actual strict class there is an exact fixed-\(c\) criterion. If \(g>a+1/(4\pi)\), every family \(Z_N\in\mathcal T_c\) with gap at least \(g\) has uniform thermal bounds from the first moment and modular inversion. Uniform right-vacuum projection fails if and only if actual primaries have a subsequence approaching \((J,0)\) for some fixed integer \(J\geq g\). Uniform bounds at a lower left temperature exclude escape to infinite left weight, and integer multiplicity prevents a colliding primary from losing its mass. This identifies the remaining boundary issue; no proof excludes such a collision by full modularity, and the constants are not uniform in an unbounded-\(c\) limit.

The lead's [signed Hecke investigation](../work/hecke-vacuum-route.md) rules out a different finite construction space. Write \(D(q)=(1-q)\mathcal E(q)\), so \(\chi_0^{(c)}=q^{-c/24}D(q)\). A seed \(Z\in\mathcal T_{c_0}\) has, under the unnormalized scalar Hecke transform \(\mathsf H_n\), exact right-vacuum row \(q^{-nc_0/24}D(q^n)\). Only the covering term with denominator one can have zero right weight; all other covering terms have a positive shift in both chiral weights.

For every \(N\geq2\),

\[
D(q)\notin
\operatorname{span}_{\mathbb C}
\left\{
\prod_kD(q^k)^{m_k}:\
m_k\in\mathbb Z_{\geq0},\quad\sum_k k m_k=N
\right\}.
\]

Indeed, the stronger row theorem excludes any finite combination of cycle products omitting the monomial \(D(q)\) itself. The exact eta transformation at \(q=e^{-t}\) gives a convergent sum of exponential rates \(\sum m_k/k-24j/L\), \(L\) a common multiple of the cycle lengths. Only finitely many rates are at least one. Their coefficients are analytic in \(\sqrt t\), so any rates greater than one must cancel identically. At rate one, every available monomial has at least two factors and contributes \(O(t^3)\), whereas the target contributes \(t^{3/2}/\sqrt{2\pi}\). This remains a contradiction after all possible subleading exponential contributions and signed cancellations.

Thus no finite homogeneous signed Hecke polynomial of covering degree \(N\geq2\) can have the isolated Virasoro vacuum at \(c=Nc_0\), regardless of its gap or the size of its coefficients. This extends the product obstruction to arbitrary signed combinations in this specified space. At fixed \(N,c_0\), positive-regulator limits are also excluded by the finite-dimensional row theorem above. General signed limits without projection continuity, other modular operations and cancellation of higher vacuum poles remain outside the result.

The [infinite modular correction](../work/infinite-cycle-route.md) now realizes the whole isolated vacuum row by an actual convergent signed modular series, at every integer charge \(K\geq2\). It also proves that a specified choice of this series fails positivity. Put

\[
B_K(q)=(1-q)\prod_{n\geq1}(1-q^n)^{K-1}
=1+\sum_{M\geq1}b_Mq^M,\qquad
\theta_M(\tau)=\sum_{j\in\mathbb Z}q^{Mj^2}.
\]

Square-divisor inversion gives the normally convergent row identity

\[
B_K-1=\sum_{M\geq1}w_M(\theta_M-1),
\qquad
w_M=\frac12\sum_{d^2\mid M}\mu(d)b_{M/d^2},
\qquad 2w_M\in\mathbb Z.
\]

For each \(M\), an explicit rank-two Narain metric, supplemented by irrational spectator circles, has exactly \(\theta_M\) as its chiral charge row in either direction. The metrics for \(M\geq2\) stay in a common compact set. An arbitrarily small transcendental metric perturbation removes all nonzero chiral charges. The difference \(\mathcal T_M\) of these two modular partition functions has zero vacuum coefficient and projected row \(\eta^{-K}(\theta_M-1)\). A generic base torus supplies the unit vacuum.

The perturbations can be chosen small enough that

\[
\mathcal F_K=\mathcal Z_{\rm base}+\sum_{M\geq1}w_M\mathcal T_M
\]

converges absolutely and normally on two independent upper half-planes. A separate Gaussian estimate controls the normalized sum uniformly as either imaginary argument tends to \(i\infty\) with the other variable in a compact set. It justifies both vacuum projections, giving, locally uniformly in \(\tau\),

\[
\lim_{Y\to\infty}e^{-\pi KY/12}\mathcal F_K(\tau,iY)
=\eta(\tau)^{-K}B_K(q)=\chi_0^{(K)}(\tau),
\]

and the identical left projection. Thus the exact row follows from a proved convergence argument, not solely from formal coefficients. Each finite grouped partial sum has signed integer state coefficients: the zero-charge oscillator part cancels in each difference, and opposite nonzero charges give even multiplicities before multiplication by the half-integer \(w_M\). The infinite spectral sum is controlled only as a distribution of order at most one; no locally finite final measure or final integer atomic coefficients are asserted.

The explicit \(M=1\) metric has a long circle and \(w_1=-K/2\). Its small negative charge pair is separated from the generic base, its nearby perturbation and the entire infinite tail. With \(e_*=1/[2(1000+\sqrt2)]\), the full thermal trace obeys

\[
e^{-\pi Ky/6}\mathcal F_K(iy,iy)
=1-Ke^{-2\pi e_*y}+o(e^{-2\pi e_*y}).
\]

It is therefore less than one for sufficiently large \(y\), excluding every positive state decomposition with a unit vacuum. In particular this is not an admissible torus spectrum or a high-gap counterexample. The construction settles the analytic row-completion step for this signed mechanism while exposing a concrete positivity failure.

The note also clarifies the restriction on ordinary infinite Hecke sums. At fixed output charge \(c\), products from seeds in \(\mathcal T_{c_i}\), \(c_i>1\), satisfy \(\sum k_i<c\), so only finitely many cycle patterns occur. Absolute signed variation of their positive state measures at one thermal pair permits termwise vacuum projection and reduces the problem to the earlier finite-row theorem. If the untouched degree-one \(D\)-row ingredient is absent, the required row is excluded; if it is allowed, its aggregate coefficient must equal one. The new Narain construction uses grouped differences with cancellation before this variation is taken, and ingredients with oscillator chiral states, outside that restricted Hecke class.

The [integer-flux theorem](../work/integer-flux-route.md) narrows the remaining spectral requirement for this construction class. At each fixed integer spin, pair opposite nonzero charges before multiplying by the half-integer coefficients. Every nearby metric difference then becomes an integer-weight energy dipole. Summable metric displacement gives a strongly \(L^1_{\rm loc}\)-convergent sum of integer-valued interval indicators for its cumulative function. If the final spectral distribution is positive, that cumulative function is nondecreasing and integer-valued almost everywhere. It can therefore change only by positive integer jumps, finitely many in each bounded window. Positivity automatically implies local finiteness and positive integer atomic multiplicity in this stated class.

Gaussian weighted transport bounds identify the resulting measure's all-temperature transform with the grouped modular function. The locally finite signed integer convolution by \(\prod_{n\geq1}(1-q^n)\) in both variables preserves the transport representation. After subtracting the exact vacuum polynomial, it defines the candidate primary distribution

\[
\nu=(\mathcal C\otimes\mathcal C)*\sigma
-(\delta_{(0,0)}-\delta_{(1,0)}-\delta_{(0,1)}+\delta_{(1,1)}),
\qquad
\mathcal C(q)=\prod_{n\geq1}(1-q^n).
\]

Here \(\sigma\) is the normalized state distribution and the product coefficients denote integer translation measures. If \(\nu\geq0\), the theorem applies directly to the primaries, not merely to the states. Both isolated vacuum projections remove its two boundary axes by positive dominated convergence. Thus, for compact-metric summable-displacement series with the exact rows, primary positivity is equivalent to membership in \(\mathcal T_K\). This supplies no positive example or gap estimate. Mere normal convergence, or a uniform bound on regulator transport cost, is insufficient: an explicit sequence of signed integer dipoles with bounded cost converges to two positive fractional atoms because its cumulatives converge only weakly.

The [metric-collision positivity theorem](../work/metric-collision-positivity-route.md) separately excludes a class of possible repairs. Suppose a compact metric curve has an energy band containing exactly one fixed-multiplicity state orbit, whose dimension is a diffeomorphism of the curve parameter. That band identifies the entire parameter distribution of any summable-displacement collision series based on the curve. A positive final thermal measure forces the parameter distribution to be a positive probability measure. The function is consequently a positive mixture of Narain theories and retains their common oscillator chiral states.

For the explicit family

\[
G(t)=t\,\operatorname{diag}(1,\alpha_2,\ldots,\alpha_K),
\qquad 3\leq t\leq4,\quad
\tfrac14\leq\alpha_i\leq\tfrac13,
\]

all radii vary, and the band \(0.12<\Delta<0.18\) contains only the two charges \(p=\pm e_1,n=0\), at \(\Delta=1/(2t)\). A positive final thermal measure already excludes the isolated Virasoro row, without assuming discreteness. A locally finite integer final measure forces the function to be one Narain theory or an equal mixture of two, possibly at limiting curve parameters. If all collision weights are half-integers, the integer-flux theorem supplies that integrality and local finiteness from positivity itself.

Pairwise disjoint nonzero-charge endpoint spectra do not prove an analogous obstruction. The complementary intervals \((a_e,b_e)\) of the measure-zero ternary Cantor set obey

\[
\mathcal Z_{G(0)}
+\sum_e\bigl(\mathcal Z_{G(b_e)}-\mathcal Z_{G(a_e)}\bigr)
=\mathcal Z_{G(1)}
\]

for every smooth compact metric path, with summable displacement and normal convergence. A scalar metric path with algebraically independent slope and intercept makes the nonzero-charge spectra, including oscillator shifts, disjoint at all sampled rational endpoints. The identity still telescopes to an actual positive integer Narain spectrum through accumulation. Its chiral states survive. The previously constructed exact-row sequence has no proved identifying band and is not excluded by the curve theorem.

The [compact-sequence positivity analysis](../work/compact-row-positivity-route.md) removes the earlier deliberately anisotropic first metric. Use the same compact rank-two formula at every index, or its specified compact diagonal first-metric alternative. For every positive scalar perturbation \(0<\delta_M<1/200\), the complete primary distribution on \(0<\Delta<1/4\) contains exactly the two \(M=3\) winding atoms:

\[
b_3\left[
\delta_{(1/12,1/12)}
-\delta_{(1/12+\delta_3/4,\,1/12+\delta_3/4)}
\right],
\qquad
b_3=\frac{(K-1)[10-(K-4)^2]}6\ne0.
\]

Uniform integer-vector estimates exclude every other momentum, winding, spectator, oscillator and base state from that band. One coefficient is therefore negative for every integer \(K\geq2\), independently of all further perturbation choices used for convergence and projection. For arbitrary symmetric perturbations of norm below \(1/200\), the same isolated-band argument requires the \(11\) entry of the \(M=3\) perturbation to vanish if positivity is to hold.

A determinant-preserving shear provides an actual improvement. For each first block \(G=\begin{pmatrix}A&B\\B&C\end{pmatrix}\), replace it by

\[
G(s)=\begin{pmatrix}
A&B+s\\
B+s&C+(2Bs+s^2)/A
\end{pmatrix}.
\]

It preserves \(G_{11}\) and \((G^{-1})_{22}\), hence both weights of every charge with \(p_1=0,n_2=0\), including its full spectator and oscillator tower. Those sectors cancel exactly within each difference. Transcendental \(s\) removes all nonzero chiral charges. Every residual original charge at each fixed index lies strictly above \(g_*=1/(2\sqrt2)\); sufficiently small shears retain that inequality. Choices compatible with summability and both uniform vacuum projections therefore give a fully modular signed function with the same exact isolated rows and no primary support on \(0<\Delta<g_*\). This is an empty band of a distribution at a fixed energy scale, not an admissible spectrum or an asymptotic gap.

The [algebraic isolation theorem](../work/algebraic-collision-route.md) proves a further failure when these shears are chosen as \(s_M=\pi2^{-L_M}\), with \(s_M\leq2^{-M}/(1+|w_M|)\). A nonpreserved perturbed charge has a nonconstant quadratic polynomial in \(s_M\) as its energy, with positive quadratic coefficient, so cannot have dimension in \(\mathbb Q(\sqrt2)\). The original charges at dimension \(1/2\) are classified exactly: square-index winding pairs are shear-preserved and cancel; one first-metric momentum pair leaves coefficient \(2w_1=-K\).

The infinite tail requires an additional argument. Bounded original charge energies have a common rational denominator \(O(M^3)\) in \(\mathbb Q(\sqrt2)\). The field norm therefore bounds every nonzero distance to \(1/2\) below by a constant times \(M^{-6}\). For a fixed nonnegative smooth bump rescaled to \(\phi_r\), with \(0\leq\phi_r\leq1\), value one at \(1/2\), support in its radius-\(r\) neighborhood and \(\|\partial_E\phi_r\|_\infty\leq C/r\), exponential weighted transport then gives

\[
\lim_{r\downarrow0}
\langle\nu_K^{\rm sh},\phi_r\rangle=-K,
\qquad
\text{tail}=O\!\left(r^{-1}2^{-c_0r^{-1/6}}\right).
\]

Here \(\nu_K^{\rm sh}\) is the full primary distribution and \(c_0>0\) is fixed. Below dimension one it agrees with the state distribution, so the negative test excludes a positive primary decomposition without presupposing global atomicity. Mere summability of arbitrary shear sizes does not supply this rate. Different metrics, a compensating base or additional modular corrections, and other perturbation or convergence classes remain outside this obstruction.

The [background-field construction](../work/background-row-route.md) supplies a different family of row seeds. With antisymmetric \(B\), the charge dimension is

\[
\Delta_{G,B}(p,n)=\frac12\left[(p-Bn)^TG^{-1}(p-Bn)+n^TGn\right],
\qquad J=p^Tn.
\]

A chiral pair \(p=(G+B)n\), \(p^Tn=M\), has pure momentum and pure winding companions of dimension \(\bigl[M+(Bn)^TG^{-1}(Bn)\bigr]/2\). Thus the half-dimension companion forced at \(M=1\) when \(B=0\) can be lifted by a nonzero background.

For the explicit rank-two matrices

\[
B_*=\frac12\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
G_\gamma=\begin{pmatrix}1&1/2\\1/2&\gamma\end{pmatrix},
\]

the nonzero charge gap at \(\gamma=1\) is exactly \(2/3\). Taking \(\gamma=1+\sqrt2/100\) leaves exactly the two chiral lines \(n=(s,0),p=(s,0)\) and \(n=(s,0),p=(-s,-s)\); both charge rows are \(\theta_1\). Scaling \(G_\gamma\) by \(1+t\), with \(t=\pi2^{-N}\), \(N\geq10\), removes all nonzero charged chiral vectors. Both metrics retain a common charge gap strictly above \(1/2\), proved by a uniform quadratic-form comparison. More generally, a scaling outside \(\mathbb Q(\gamma)\) suffices. The oscillator currents remain, so this is a signed row-correction ingredient rather than an admissible spectrum.

For every \(M\), choose \(n=(k,1)\), \(p=(\ell,r)\), where \(k=\lfloor\sqrt M\rfloor\), \(\ell=\lfloor M/k\rfloor\), and \(r=M-k\ell\). With \(v=p-B_*n\),

\[
G_M=\frac{vv^T}{M}
+\sqrt2\left(I-\frac{nn^T}{|n|^2}\right)
\]

lies uniformly between \(I/16\) and \(9I\). Its exact charged chiral lines are \((sn,sp)\) and \((sn,s(-p+2B_*n))\), giving \(\theta_M\) in both directions. Appending diagonal \(\sqrt2\) spectators gives the same rows at any integer \(K\geq2\). Those spectators have light charge states, so the rank-two gap claim does not extend to the whole rank-\(K\) family.

The same square-divisor coefficients as above now assemble these background-field differences into an actual normally convergent signed modular function with both isolated Virasoro vacuum rows. Uniform metric bounds give \(\Delta\geq(|p|^2+|n|^2)/72\) and a quadratic energy-derivative bound along sufficiently small scalings. In the vacuum limit, original chiral charges are controlled by their integer spin; uniformly small Gaussian tails reduce all remaining charges to a finite continuity argument. Diagonally small dyadic parameters meet both projection conditions together with summable displacement.

Finite grouped sums have signed integer coefficients and unit vacuum, while the infinite sum is controlled as a distribution of order at most one. The integer-flux proof extends to fixed \(B_*\): ambient positivity of the primary distribution, including its boundary, would imply a locally finite positive integer all-temperature spectrum, and the exact rows would remove the forbidden chiral axes. This admissibility criterion is conditional. The new family avoids the first-seed half-dimension mechanism, but neither a positive completion nor a fixed-margin asymptotic gap has been obtained.

A subsequent [background-positivity theorem](../work/background-positivity-route.md) excludes the specified optional \(M=1\) replacement \(G_\gamma\), \(\gamma=1+\sqrt2/100\), in that completion. With the stated base and all other metrics fixed, every dyadic scalar sequence satisfying \(|w_M|t_M\leq2^{-M}\) has the negative primary shrinking-test limit

\[
-4K
\qquad\text{at}\qquad
\Delta=x=\frac{\gamma}{2(\gamma-1/4)}
=\frac{7498-25\sqrt2}{11246}\in(1/2,2/3).
\]

There are exactly eight original first-block charges at \(x\), all with spin zero, and \(w_1=-K/2\). Every other original seed energy has form \(U+\sqrt2 V\) with nonnegative rational \(U,V\), whereas \(x\) has negative \(\sqrt2\) coefficient. A common denominator \(O(M^3)\) gives separation \(|\Delta-x|\geq cM^{-6}\) on bounded energy windows. Nonzero perturbed charge energies are transcendental and cannot equal \(x\). Exponential transport then bounds the shrinking-test tail by \(O(\epsilon^{-1}2^{-c\epsilon^{-1/6}})\), so this is a statement about the full distribution despite accumulation. On \(0<\Delta<1\), state and nonvacuum primary distributions coincide.

Thus the improved first seed still gives a signed completion with negative primary action. This theorem covers the optional replacement and the stated base, other metrics and scaling family; it does not exclude the unreplaced uniform \(M=1\) formula or compensating modular corrections.

The [uniform background obstruction](../work/uniform-background-route.md) now excludes the unreplaced first metric as well, at the different target

\[
x=\frac12+\frac{\sqrt2}{8}.
\]

An elementary all-index charge classification finds exactly eight spin-zero states at \(x\), all from \(M=1\). Equating the rational and \(\sqrt2\) coefficients of the energy first forces parity constraints. The winding equations then force zero winding for every possible \(k=\lfloor\sqrt M\rfloor\geq3\), while the pure momentum equation requires \(M=k^2\) and \(k^2+1\mid8\). The remaining \(k=1\) cases give only the eight stated \(M=1\) charges. Spectator and oscillator contributions are excluded by the target coefficients and \(x<1\).

The same quadratic-field separation and exponentially summable transport give a primary shrinking-test limit \(-4K\) for every integer \(K\geq2\), for every stated dyadic scalar sequence. No numerical exhaustion or quantitative transcendence estimate is used. Both specified first-metric choices in the background construction therefore fail positivity; different metrics, bases, nonscalar perturbations and compensating modular terms remain outside these proofs.

The [mixed row calculation](../work/row-overlap-route.md) gives a separate necessary condition for future repairs. Consider a finite real signed combination of rank-\(K\) Narain theories, \(K\geq2\), with unit vacuum coefficient. Let \(L,R,H\) be its signed charge multiplicities at \((1,0),(0,1),(1,1)\). If both level-one chiral state coefficients vanish, then \(L=R=-K\). The common oscillator factors and exact Virasoro vacuum subtraction give

\[
[P]_{(1,1)}=H-K^2.
\]

Thus primary positivity requires \(H\geq K^2\), and a primary gap strictly greater than two requires \(H=K^2\). This identity needs only level-one row cancellation, without assuming a finite combination can realize the complete isolated vacuum rows.

If only one original seed has unit chiral charges, with one unit line on each axis, each line has multiplicity two and that seed's coefficient is \(w_1=-K/2\). Lattice closure supplies four distinct mixed charges at \((1,1)\). Writing \(H_{\rm extra}\) for every other signed charge contribution there yields

\[
[P]_{(1,1)}=-K^2-2K+H_{\rm extra}.
\]

A repair therefore needs net additional mixed multiplicity at least \(K^2+2K\) for positivity, and exactly that value for gap greater than two. Additional charges from the same negative first seed alone worsen the deficit.

For an infinite grouped sum, these conclusions require local distribution control. A sufficient condition is that all grouped tail terms vanish on common neighborhoods of the four charge corners, leaving a locally finite head with the stated counts. More generally, nonnegative smooth compactly supported translated shrinking tests, with value one at their centers, may have charge limits \(1,-K,-K,H\) at those corners along one common sequence. Locally finite oscillator convolution then gives the full primary test limit \(H-K^2\) at \((1,1)\). A negative limit excludes positivity without asserting a formal atom. Normal convergence and exact analytic vacuum projections alone do not imply this hypothesis.

Separating the two axes does not suffice by itself. Under the note's explicit unit-line and mixed-charge assumptions, aggregate bilateral and single-axis coefficients \(b,\ell,r\) obey \(b+\ell=b+r=-K/2\) and \([P]_{(1,1)}=4b-K^2\). Taking \(b=0\) still leaves deficit \(-K^2\). Signed overlap can compensate: the change \((b,\ell,r)\mapsto(b+t,\ell-t,r-t)\) preserves both level-one rows and increases the mixed count by \(4t\). When the paired seeds have the same complete charge row on each populated axis, it preserves those full rows as well. No theorem here bounds the possible compensation or proves positivity at all other labels. These identities do not give a universal obstruction to signed row repair.

The [explicit compensation construction](../work/row-compensation-route.md) realizes that overlap with four actual rank-\(K\) Narain theories, for every integer \(K\geq2\). Starting from \(G_0=\operatorname{diag}(1,\sqrt2)\), two commuting Lorentz boosts with \(\tanh\alpha=\sqrt3/10\) produce a left-only seed \(Z_L\), a right-only seed \(Z_R\) and a seed \(Z_N\) with no nonzero charged chiral vectors. The note supplies all four algebraic metrics and backgrounds, with common \(\sqrt2\) spectators. The finite integer combination

\[
\mathcal R_K=Z_0-Z_L-Z_R+Z_N
\]

is fully modular, has zero vacuum coefficient and both complete chiral rows identically zero. Its primary coefficient at \((1,1)\) is \(+4\). Thus \(t_K\mathcal R_K\), with \(t_K=K(K+2)/4\), cancels the earlier mixed deficit whenever that deficit is present. The multiplier is an integer for every even \(K\).

The same exact charge analysis gives its entire nonzero primary profile in \(0<\Delta\leq11/20\). Every listed state has spin zero; spectator terms cancel.

| Dimension | Signed primary multiplicity |
|---|---:|
| \(\sqrt2/4\) | \(+2\) |
| \(25\sqrt2/97\) | \(-4\) |
| \(103\sqrt2/388\) | \(+2\) |
| \(1/2\) | \(+4\) |
| \(50/97\) | \(-8\) |
| \(103/194\) | \(+4\) |

A uniform quadratic-form bound makes this a complete low-energy classification. Since the band lies below dimension one, oscillator and primary-convolution shifts do not alter it. A surrounding signed spectrum could in principle compensate these negative coefficients, so the correction's own negativity is not by itself an obstruction to every repair.

There is nevertheless a full-distribution obstruction for its application to the unreplaced uniform background completion \(\mathcal F_K\). At \(x_*=25\sqrt2/97\), every original endpoint is absent: its energy \(U+\sqrt2V\), with nonnegative rational \(U,V\), could equal \(x_*\) only with \(U=0\) and \(V=25/97<1/2\). The winding equation forces \(V>1/2\) for any nonzero first-block winding, and any nonzero remaining first-block momentum has \(V\geq1/2\). Pure spectators and the fixed half-background base have incompatible arithmetic denominators. Perturbed nonzero-charge endpoints are transcendental.

The quadratic-field norm gives separation of order \(M^{-6}\), while the stated dyadic weighted transport is exponentially summable. Shrinking tests therefore have zero primary limit for the full \(\mathcal F_K\) at \(x_*\). Adding the finite correction gives

\[
\lim_{\epsilon\downarrow0}
\langle\nu_{\mathcal F_K+t\mathcal R_K},\phi_\epsilon\rangle
=-4t<0,\qquad t>0.
\]

In particular, \(t=t_K\) gives \(-K(K+2)\). This excludes that combined construction without assuming that the original \((1,1)\) coefficient has separately been extracted. The proof retains the unreplaced first metric, stated base and dyadic scalar perturbations; other metrics, corrections at \(x_*\), and general signed constructions remain unexcluded.

The [compensation-tower theorem](../work/compensation-tower-route.md) extends the obstruction to infinitely many signed corrections with colliding endpoints. Fix the same starting radius \(\rho=2^{1/4}\) and spectators. For rational \(0<u\leq1/32\), use the four-seed correction \(\mathcal R_K(u)\) with \(\sinh^2\alpha=u\). Every such correction has zero vacuum, both complete chiral rows zero and individual primary coefficient \(+4\) at \((1,1)\). For arbitrary real signed weights, the condition

\[
\sum_j|w_j|u_j^2<\infty,\qquad
\mathcal T_K=\sum_jw_j\mathcal R_K(u_j)
\]

ensures normal modular convergence and convergence of the full state and primary distributions. Separate evenness in the two boost parameters gives the second-moment bound. A further uniform estimate on the vacuum strips proves both exact zero chiral projections; normal convergence alone is not used for that interchange. The individual mixed coefficients cannot be formally summed when the total weight diverges.

Set \(d=\sqrt2/4\). In the isolated scalar band \([d,17d/16]\), the primary distribution is twice the rescaled compact distribution

\[
\mu=\sum_jw_j(\delta_0-2\delta_{u_j}+\delta_{2u_j}),
\qquad r=(\Delta-d)/d.
\]

Its zeroth and first moments vanish. After aggregating equal parameters into \(\Lambda\), call the tower nontrivial when \(\Lambda\ne0\). The kernel map \(\Lambda\mapsto\mu\) is injective, by successive dyadic interval restrictions. A positive compactly supported measure with zero mass must vanish, so every nontrivial tower fails separate primary positivity. For nonnegative weights, a common nonnegative quadratic test gives a strictly negative action proportional to \(-\sum_jw_ju_j^2\). Dyadic weights \(w_j=2^j\), \(u_j=2^{-j}/32\) obey the convergence condition, but exact telescoping leaves a delta derivative at \(d\).

The stronger combined statement also allows arbitrary signed weights: no nontrivial tower in this class makes the specified unreplaced \(\mathcal F_K+\mathcal T_K\) positive. The background shrinking-test limit is zero at every positive rational tower endpoint \(d(1+r)\), \(0<r\leq1/16\), by targetwise arithmetic separation and exponential transport. Presumed combined positivity therefore forces \(\mu\) to be nonnegative away from zero. The spin-zero background has a locally integrable primitive, so presumed positivity also supplies such a primitive for \(\mu\) across zero. Normalize that primitive \(N\) to vanish below zero. Zero mass makes it vanish beyond the support; nonnegativity of \(\mu\) on \((0,\infty)\) makes \(N\leq0\), while the zero first moment gives \(\int N=0\). Hence \(\mu=0\), contradicting injectivity for a nontrivial tower.

This theorem retains the fixed radius, bounded rational boosts, absolute weighted second moment, and unreplaced background with its stated dyadic transport. The following result treats a specific varying-radius extension; general signed radius sums and external compensating terms remain open.

The [varying-radius investigation](../work/varying-radius-route.md) uses the same four-seed boost difference with arbitrary second-circle radius \(\rho>0\), fixed \(\sqrt2\) spectators, and \(0<u\leq1/32\). Put \(d=1/(2\rho^2)\) and \(\epsilon=\min(d,1/(4d))\). Momentum-winding exchange and the separate boost involutions give the exact full-spectrum identity \(\mathcal R_K(d,u)=\mathcal R_K(1/(4d),u)\). In the common open primary band \(0<\Delta<\sqrt2/4\), the complete correction is the restriction of

\[
\mu_{\epsilon,u}
=2\sum_{m\geq1}\left[
\delta_{\epsilon m^2}-2\delta_{(1+u)\epsilon m^2}
+\delta_{(1+2u)\epsilon m^2}\right].
\]

The proof excludes every first-circle charge, spectator, mixed momentum-winding state and oscillator in that band. All light harmonics must be retained as \(\epsilon\to0\). For arbitrary signed weights, the sufficient condition

\[
S:=\sum_j\frac{|w_j|u_j^2}{\sqrt{\epsilon_j}}<\infty
\]

gives normal modular convergence and convergence of full state and primary distributions, with agreement of their thermal transforms. A uniform Gaussian count supplies the radius factor \(\epsilon^{-1/2}\), while separate evenness of the boost difference supplies \(u^2\). Finite terms have both zero chiral rows under the note's arithmetic radius condition. The infinite chiral projection is not justified by this estimate and is not asserted.

For nonnegative weights and an active sequence \(\epsilon_j\to0\), the condition is necessary: if \(S=\infty\), a fixed compact positive low-energy test and a fixed sufficiently cold thermal evaluation both diverge. The uniform small-\(\epsilon\) coefficient is proportional to \([1-2(1+u)^{-1/2}+(1+2u)^{-1/2}]/\sqrt\epsilon\), which is comparable to \(u^2/\sqrt\epsilon\). If \(S<\infty\), nonnegative weights give the exact distributional support edge

\[
\inf\operatorname{supp}\sum_jw_j\mu_{\epsilon_j,u_j}
=\inf_{j:w_j>0}\epsilon_j.
\]

The proof handles colliding harmonics and excludes residual delta derivatives at zero before using a positive Laplace transform. Consequently, whenever the infimum is zero, adding this tower to a same-central-charge background empty on a positive interval cannot yield a positive locally finite primary spectrum. The specified unreplaced uniform background is empty on \(0<\Delta<1/72\), so it is covered. These conclusions require nonnegative weights; no necessity or support theorem for arbitrary signed sums is inferred.

The actual arithmetic momentum telescoper makes the failure concrete. With \(d_0=\sqrt2/4\), integer \(N\geq32\), \(d_j=d_0(N+j)\), \(u_j=(N+j)^{-1}\) and \(w_j=j+1\), the entire momentum branch telescopes to \(2\sum_{m\geq1}\delta_{d_0Nm^2}\). Its dual light energies are \(\epsilon_j=\sqrt2/[2(N+j)]\), so the terms of \(S\) are asymptotic to a positive constant times \(j^{-1/2}\). Its winding contribution diverges even on a fixed compact low-energy test. This is not a convergent full modular correction. Further variants of this family are paused after the global reassessment.

## Signed integer cusp ambiguity

The [integer cusp test](../work/integer-cusp-rigidity-test.md) gives an exact modular test of proposed signed rigidity. Let \(C\) be the difference of the \(D\)- and \(A\)-type \(\widehat{su(2)}_4\) partition functions specified in that note. For every integer \(n\geq1\) and target charge \(c>2n\), the full function \(C^n\) has a discrete, absolutely convergent signed integer nonvacuum Virasoro expansion with integer spin and

\[
h,\bar h\geq\frac{c-2n}{24}>0,
\qquad
\Delta_{\min}=\frac{c+n}{12}
=a+\frac{n+1}{12}.
\]

It changes no vacuum, chiral primary or coefficient below that support. It does change some separately polar nonchiral rows \(h<(c-1)/24\), which are permitted by the complete class. Taking \(c_n=2n+1\) gives \(\Delta_{\min}/c_n\to1/8\), so signed support exceeds \(a+\delta c\) for every fixed \(0<\delta<1/24\) eventually.

Every power has a negative coefficient. For odd \(n\) the leading scalar coefficient is \((-4)^n\); for even \(n\) the scalar coefficient at \(\Delta=(c+n+5)/12\) is \(9n(-4)^{n-1}<0\). Even powers are nevertheless pointwise nonnegative. Thus pointwise positivity of a modular function cannot replace positivity of its primary coefficients.

For \(H_n=\sqrt y|\eta|^2C^n\), the noncuspidal projection is nonzero. Along even \(n\), its positive mean gives \(\|\Pi_{\mathrm{nc}}H_n\|_2\geq K r^n\) for fixed \(K,r>0\). Integer multiplication by \(\lceil e^{c_n^2}\rceil\) therefore makes its logarithmic norm rate per \(c_n\) diverge, with the same support and row cancellation. This excludes a finite rate estimate based only on those signed conditions. An actual positive spectrum \(Z+mC^n\) would still require \(d_Z(h,\bar h)\geq m|b_{h,\bar h}|\) at every negative coefficient for \(m>0\). No eligible base satisfying that overlap, positive pair, or admissible counterexample is constructed. The source audit distinguishes positive-coefficient cusp nonexistence from signed existence and retains the finite-dimensional hypotheses of separate character theorems.

## Integer constraint and its scale

The [integer-transform investigation](../work/integer-transform-route.md) groups identical primary pairs and introduces

\[
A_y(t,x)=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}
e^{2\pi i(t\Delta_\alpha+xJ_\alpha)}.
\]

The angular integral and a normalized triangular time window give the exact complete-spectrum inequality

\[
\mathcal I_T(y)
=\frac1T\int_{-T}^T\left(1-\frac{|t|}{T}\right)
\int_{-1/2}^{1/2}|A_y(t,x)|^2\,dx\,dt
\geq\sum_\alpha d_\alpha^2e^{-4\pi y\Delta_\alpha}
\geq M(2y).
\]

It holds for every \(T,y>0\); a Gaussian window obeys the same bound. The first inequality follows from nonnegative squared-sinc cross terms at equal spin, and the second uses the unit lower bound on integer multiplicities. No spacing estimate is assumed.

Under a fixed violating gap and fixed \(0<y<1/2\), the normalized integer floor \(M(2y)/M(y)^2\) has exponential rate \(-\pi/(4y)\). A coherent peak around \(t=x=0\), present for arbitrary positive weights, already gives \(\mathcal I_T/M(y)^2\geq C\min(c^{-1},c^{-2}T^{-1})\). Therefore the integer floor adds no leading exponential restriction when \(\log T=o(c)\), and is still dominated by this peak whenever \(\limsup c^{-1}\log T<\pi/(4y)\). No sufficiently strong upper bound at exponentially long times is known here.

The [exact complex-time test](../work/integer-transform-route.md#complex-time-and-diagonal-modular-reduction) excludes a direct modular-reduction upper estimate at those long times. Use \(z=t+x+iy\), \(w=t-x+iy\) in the two-character holomorphic extension. For \(\gamma=\left(\begin{smallmatrix}m&n\\r&s\end{smallmatrix}\right)\), the exact action is

\[
z'=\frac{mz+n}{rz+s},\qquad
w'=\frac{mw-n}{-rw+s}.
\]

When \(r\ne0\), the transformed heights obey \(Y_LY_R\leq1/(4r^4t^2)\). For \(y<1\) and \(|t|>1/2\), no diagonal modular image reaches a rotating cold domain \(Y_LY_R\geq1\). More quantitatively, write exact primary crossing as \(A=C_\gamma A'+D_{\rm vac}\), retaining the eta multiplier and the exact vacuum difference. Taking absolute values only of the transformed primary terms gives \(Q_\gamma=|C_\gamma|M(Y_L,Y_R)+|D_{\rm vac}|\), where \(M(Y_L,Y_R)=\sum_\alpha d_\alpha e^{-2\pi(Y_Lh_\alpha+Y_R\bar h_\alpha)}\). At sufficiently large \(c\) under the same fixed violating margin,

\[
K_{\varepsilon,y}M(y)\leq\inf_\gamma Q_\gamma(t,x;y)\leq M(y),
\qquad |t|\geq\sqrt{1-y^2}.
\]

This holds uniformly in \(x,t\) and every modular matrix, even when they grow with \(c\). Thermal \(S\), the positive reciprocal-temperature vacuum and exact determinant bounds prove the lower estimate. Integrating the optimized envelope gives normalized exponential rate zero whenever \(T(c)\to\infty\). This is a lower bound on the size of that upper envelope, not on the actual average. Angular Parseval and the existing Gaussian spin bound give the separate actual estimate \(\mathcal I_T/M(y)^2=O(c^{-1/2})\), uniformly in \(T>0\). A new cancellation estimate could be stronger; no such estimate is proved here.

At every fixed \(c>1\), exact thermal crossing instead gives \(M(y)\sim y^{-1}e^{2\pi a/y}\) as \(y\downarrow0\). It proves that the positive primary counting measure and its pushforward to \((\sqrt h,\sqrt{\bar h})\) are not tempered; when \(\Delta>a\), the real radial pushforward is also not tempered. Thus the inspected Fourier-quasicrystal classifications cannot be applied to these measures. Thermal weighting produces a finite measure with a continuous Fourier transform and does not restore the required discrete Fourier support.

An interval-count certificate does transfer to the full class: globally certified upper and lower functionals can bound a finite spin-resolved count between two numbers containing no nonnegative integer. Constructing such certificates uniformly at large \(c\), with justified tails and sufficient absolute precision, remains unresolved. The reviewed low-central-charge numerical literature supplies no such asymptotic certificate.

The [direct interval-transform test](../work/integer-transform-route.md#direct-interval-transform-and-its-physical-tail) now treats an exactly tuned half-unit proposal. For shifted energy \(E=\Delta-a\), the single-character \(S\) kernel is \(2\pi J_0(4\pi\sqrt{EE'})\). Transposing the indicator of \(0<u<v\) gives

\[
H_{u,v}(E')=
\frac{\sqrt v\,J_1(4\pi\sqrt{vE'})-
\sqrt u\,J_1(4\pi\sqrt{uE'})}{\sqrt{E'}}.
\]

It has both signs arbitrarily far out on allowed scalar labels. More strongly, at every fixed \(c>1\), the known all-spin primary window lower bound and fixed-width sign windows of this Bessel kernel prove

\[
\sum_\alpha d_\alpha[H_{u,v}(\Delta_\alpha-a)]_+
=\sum_\alpha d_\alpha[-H_{u,v}(\Delta_\alpha-a)]_+
=+\infty
\]

on every eligible spectrum. The energy-ordered signed cutoff sums also fail the Cauchy condition. This conclusion uses a justified local count lower bound; polynomial kernel decay alone would not suffice. Its onset can depend on the spectrum and the chosen interval, and no uniform large-\(c\) count asymptotic is imported.

For \(c>25\), the full vacuum action \(Q_{a;u,v}=H_{u,v}(-a)-2H_{u,v}(1-a)+H_{u,v}(2-a)\) is strictly positive. For any \(u>0\), a unique \(v>u\) tunes it to exactly \(1/2\). With \(u=\eta c\), \(\eta>0\) fixed, that width has rate \(c^{-1}\log(v-u)\to-4\pi\sqrt{\eta/12}\). The narrow interval retains the tail sign failure and both divergences at every fixed \(c\). Thus this exact sub-unit signal is not a valid integer-count certificate. A different regulated action must prove convergence, the full primary inequalities and the required absolute error; arbitrary globally certified interval functionals remain open.

The [nonlinear integer theorem](../work/nonlinear-source-route.md) supplies exact improvements to positive real-weight bounds. Define

\[
\mathcal M(\beta)=\sum_\alpha d_\alpha e^{-\beta\Delta_\alpha},
\qquad
\mathcal E(\beta)=\sum_\alpha d_\alpha\Delta_\alpha e^{-\beta\Delta_\alpha}.
\]

For a lower gap \(g>0\), put \(L=e^{-\beta g}\), \(k=\lfloor\mathcal M(\beta)/L\rfloor\), and \(\theta=\mathcal M(\beta)/L-k\in[0,1)\). Expanding each integer multiplicity into unit entries and applying convex concentration gives, for every \(\beta>0\) and real \(p>1\),

\[
\begin{aligned}
\mathcal E(\beta)&\geq
g\mathcal M(\beta)+\frac L\beta\,\theta\log(1/\theta),\\
\mathcal M(p\beta)&\leq
L^{p-1}\mathcal M(\beta)-L^p(\theta-\theta^p).
\end{aligned}
\]

The logarithmic correction is zero at \(\theta=0\). All-temperature convergence justifies the infinite-list limit. These bounds are sharp among integer spectra with only the prescribed thermal mass and lower gap: \(k\) unit entries at \(g\) and at most one remaining entry suffice, with spin zero if desired. This is kinematic sharpness, not modular feasibility. A real multiplicity \(3/2\) at \(g\) violates both improvements, so a real lower bound \(d_\alpha\geq1\) is insufficient.

The exact self-dual identity is \(\mathcal E(2\pi)=(a+b)\mathcal M(2\pi)+A_c\), with the complete null-subtracted \(A_c\) defined above. It yields the nonlinear necessary condition

\[
(g-a-b)\mathcal M(2\pi)
+\frac{e^{-2\pi g}}{2\pi}\,
\theta_0\log(1/\theta_0)\leq A_c,
\qquad
\theta_0=\{e^{2\pi g}\mathcal M(2\pi)\},
\]

for every admissible spectrum with gap at least \(g>a+b\). Braces denote fractional part. The positive real-measure inequality is recovered by dropping the second term.

Under a fixed violating gap \(g\geq(1/12+\varepsilon)c\), at fixed \(\beta=2\pi y\), \(0<y<1\), let \(D_\beta=L\theta\log(1/\theta)/\beta\). The thermal law gives the upper envelope

\[
0\leq\frac{D_\beta}{\mathcal M(\beta)}
\leq\frac1{e\beta}
\exp\!\left\{-c\left(\frac{\pi}{6y}+2\pi\varepsilon y\right)+o(c)\right\}.
\]

The two-temperature improvement is at most \((p-1)p^{-p/(p-1)}L^p\). Either correction can vanish, and leading exponential thermal data do not locate the fractional-part bands: resolving them needs absolute mass precision on the scale \(L\). These estimates delimit the two displayed cuts, not every nonlinear use of integrality.

The source mechanism agrees with the two-coordinate integer geometry in [Chiang–Huang–Huang–Li–Rodina–Weng, arXiv:2308.11692v3, §5](https://arxiv.org/html/2308.11692v3); its higher-dimensional boundary pattern is conjectural. The note's bounded primary-source update, checked on 12 September 2026, distinguishes finite extremal flows, diagonal neural reconstruction and continuous higher-genus densities from a full-class large-\(c\) gap result. None of the inspected updates supplies the missing proof or counterexample. This is a conclusion about those checked sources, and the applicable verified published baseline above is unchanged.

The [Newton hierarchy theorem](../work/newton-integer-route.md) gives an exact characterization of integrality. For any positive measure \(\mu\) on \(0<z\leq1\), with \(A=\int z\,d\mu<\infty\), set

\[
S_n=\int z^n\,d\mu,\qquad
\mathscr D_\mu(t)=
\exp\!\left(\sum_{n\geq1}\frac{(-1)^{n-1}}nS_nt^n\right)
=\sum_{k\geq0}e_kt^k.
\]

Then all \(e_k\geq0\) if and only if the germ extends to an entire function, if and only if \(\mu\) is purely atomic with positive integer masses, locally finite away from zero. Integer atoms give the normally convergent product \(\prod_j(1+z_jt)^{m_j}\). Conversely, coefficient positivity and analyticity along the positive real axis force an entire extension; the logarithmic derivative's Stieltjes measure is then concentrated at its poles with positive integer residues. The proof controls the infinite tail under the weighted mass assumption. An atom at zero in a compactified weighted measure would give an exponential factor and is explicitly excluded.

The finite initial segment has a sharp universal limitation:

\[
e_k\geq\binom Ak\geq0
\qquad(0\leq k\leq A+1).
\]

This holds for arbitrary positive real weights. It follows by writing \(\mathscr D_\mu(t)=(1+t)^A H(t/(1+t))\), where \(H\) has nonnegative Taylor coefficients. Fractional single-atom examples make the guaranteed range optimal for each \(A>0\). Conversely, the first failing index has no upper bound depending only on \(A\): noninteger measures with the same \(A\) can pass any prescribed finite initial segment. For \(A>1\), this remains true even with an atom at the cap \(z=1\).

In the thermal application \(z=e^{-\beta(\Delta-g)}\), \(S_n=e^{n\beta g}\mathcal M(n\beta)\). Under a fixed violating gap and fixed \(\beta=2\pi y\), \(0<y<1\),

\[
\log A\geq
c\left(\frac{\pi}{6y}+2\pi\varepsilon y\right)+o(c).
\]

Thus every positive real-weight candidate with that gap and thermal law automatically passes this dimension-only hierarchy through every subexponential order. This concerns the individual coefficient signs, not every nonlinear inequality using the same temperature coordinates. The full infinite hierarchy still detects noninteger dimension multiplicity. Applying it separately at every integer spin characterizes joint integrality. The total hot mass alone does not bound each spin sector, while the individual-spin theorem above supplies such control in its explicit domain. The theorem assumes a positive underlying measure and supplies neither modularity nor a uniform finite cutoff.

The [sharp third-moment theorem](../work/third-thermal-moment-route.md) supplies a stronger joint constraint using three temperatures. Write

\[
s=\frac{\mathcal M(2\beta)}{\mathcal M(\beta)^2},
\quad n=\lfloor1/s\rfloor,\quad
p_+=\frac{1+\sqrt{((n+1)s-1)/n}}{n+1},
\quad p_-=1-np_+,
\quad F_3(s)=np_+^3+p_-^3.
\]

For every positive integer primary spectrum,

\[
\mathcal M(3\beta)\geq\mathcal M(\beta)^3F_3(s).
\]

This is the sharp kinematic minimum given the first two thermal masses, and it remains sharp under every feasible prescribed atom cap. The minimizing unit list has \(n\) entries of size \(\mathcal M(\beta)p_+\) and at most one residual entry. A countably infinite positive list has strict inequality. The finite proof classifies global minima by constrained second variation; merging a vanishing tail proves the infinite extension. The cap follows from the sharp second-moment packing bound and its monotonicity.

The real multiplicity \(5/2\) at atom \(x=2/5\), with the specified cap \(L=1/2\), passes the earlier first-mass cap bounds and the first three Newton signs. It has \((P_1,P_2,P_3)=(1,2/5,4/25)\), while \(F_3(2/5)=(80-\sqrt{10})/450>4/25\), so the joint inequality excludes it. Tightening the cap to \(2/5\) already exposes it through the older second-moment bound; the example retains its stipulated cap.

The excess above Cauchy–Schwarz is

\[
D_3(s)=F_3(s)-s^2=np_+p_-(p_+-p_-)^2,
\qquad
0\leq D_3(s)\leq\frac{4s^3}{27(1-s)}
\quad(0<s<1).
\]

Its small-\(s\) upper coefficient is sharp: \(\limsup_{s\downarrow0}D_3(s)/s^3=4/27\), while reciprocal integers give zero. Under a fixed violating gap, at fixed \(\beta=2\pi y\) with \(0<y<1/2\), the hot thermal law gives \(\log s=-\pi c/(4y)+o(c)\). The relative improvement over \(\mathcal M(2\beta)^2/\mathcal M(\beta)\) is therefore at most \(\exp[-\pi c/(4y)+o(c)]\), and may vanish. The theorem demonstrates information beyond the initial Newton signs but supplies no modular contradiction or asymptotic gap bound.

In that individual-spin domain, let \(G_J=\max(g,|J|)\), \(L_J=e^{-2\pi yG_J}\) and \(A_J=M_J(y)/L_J\). The local law gives, uniformly on each stipulated compact set,

\[
\log A_J\geq2\pi ay(p^{-1}-1)-\tfrac12\log a-O(1).
\]

Thus the sectorwise Newton signs are automatic through every subexponential degree even for positive real multiplicities. The normalized mass-and-energy and two-temperature improvements are \(O(A_J^{-1})\). The sharp third-moment relative gain is at most \(4/[27(A_J-1)]\), using only the sector cap, without a second local law at \(2y\). These gains can vanish. The statements cover the specified individual-spin and temperature domain; they do not cover the far-spin tail, every hot temperature or all joint nonlinear constraints.

The [spin-graded hierarchy](../work/graded-integer-route.md) characterizes joint integrality without separate sector bounds. For a positive measure on \(\Delta\geq g>0,\ J\in\mathbb Z,\ |J|<\Delta\), convergent at one \(\beta>0\), put \(z=e^{-\beta(\Delta-g)}\) and

\[
S_n(\theta)=\int z^n e^{inJ\theta}\,d\mu,\qquad
\exp\!\left[\sum_{n\geq1}\frac{(-1)^{n-1}}nS_n(\theta)t^n\right]
=\sum_{k,Q}e_{k,Q}t^ke^{iQ\theta}.
\]

All \(e_{k,Q}\) are nonnegative if and only if the joint measure is purely atomic with positive integer masses. In the forward direction, dimension aggregation gives an entire function and discrete integer dimension masses. The coefficient bound \(|E_k(\theta)|\leq E_k(0)\), with \(E_k(\theta)=\sum_Qe_{k,Q}e^{iQ\theta}\), gives an entire function at every real phase. An irrational phase separates the finitely many spins at each dimension; the normally meromorphic logarithmic derivative then has each joint mass as a residue, hence as an integer zero multiplicity. This is a one-temperature measure theorem, not a modularity or all-temperature existence result.

Dimension aggregation can miss a low-order violation: masses \(A-3/2\) and \(3/2\) at a common dimension \(\Delta_0>1\), at spins zero and one, with \(g=\Delta_0\) and integer \(A\geq3\), pass the entire dimension hierarchy but give \(e_{3,3}=-1/16\). Four angular samples extract this coefficient. The example is nonmodular and lacks the angular suppression used next.

For raw entries \(x=e^{-\beta\Delta}\leq L=e^{-\beta g}\), define \(P_n(\theta)=\int x^ne^{inJ\theta}\,d\mu\), \(M=P_1(0)\), \(\delta=L/M\) and \(\mathcal E_k(\theta)=L^k\sum_Qe_{k,Q}e^{iQ\theta}\). An exact absolute majorant gives

\[
\left|\mathcal E_k(\theta)-\frac{P_1(\theta)^k}{k!}\right|
\leq\frac{M^k}{k!}
\left[\prod_{j=0}^{k-1}(1+j\delta)-1\right]
\leq\frac{M^k}{k!}R_k,\qquad
R_k=e^{k(k-1)\delta/2}-1.
\]

Under a fixed violating gap, fix \(0<y<\sqrt3/2\), \(\beta=2\pi y\), and a positive integer modulus \(m\). The established angular law exponentially suppresses every nonzero residue angle. The coefficient folded into total spin \(r\) modulo \(m\) consequently obeys

\[
\mathcal E_k^{[r]}\geq
\frac{M^k}{mk!}
\left[1-(m-1)e^{-\kappa ck}-mR_k\right],
\qquad k\geq1,
\]

for some \(\kappa>0\) at large \(c\). The angular term is absent for \(m=1\). Since \(\delta\leq e^{-\rho_yc+o(c)}\), where \(\rho_y=\pi/(6y)+2\pi\varepsilon y\), every residue is positive uniformly for \(1\leq k\leq K(c)\) whenever \(\limsup c^{-1}\log K(c)<\rho_y/2\), including every subexponential prefix. This holds for the positive real-weight modular relaxation as well. Fixed-modulus projection therefore loses the desired obstruction in that range. Individual total-spin coefficients, growing moduli, other temperature regimes and coupled constraints remain outside this conclusion.

The [growing-modulus theorem](../work/growing-modulus-route.md) goes beyond that fixed-modulus restriction. At fixed \(0<y<\sqrt3/2\), the exact primary spin characteristic function \(\phi(x)=P_1(2\pi x)/M\), in the angular convention above, obeys

\[
|\phi(x)|\leq e^{-\lambda ax^2},\qquad |x|\leq1/2,
\]

for some \(\lambda>0\) and all sufficiently large \(c\). The local spin law supplies a positive mass of order \(a^{-1/2}\) at each integer spin in a central interval. Applying \(1-\cos t\) to two independent spins gives the unit-prefactor bound near zero; the previous global Gaussian estimate treats the rest of the period. This exact bound can be raised to arbitrarily large integer powers.

There is \(\eta>0\) such that, whenever \(m\leq\eta\sqrt{ak}\), \(k^2\delta\leq1\) and \(\delta\leq e^{-8}\), the projected exterior coefficients satisfy

\[
\mathcal E_k^{[r]}\geq
\frac{M^k}{mk!}
\left[\frac34-\frac54R_k-C\sqrt a\,\delta\right].
\]

The identity permutation mixes the sum of \(k\) spins modulo \(m\). Every other permutation with at least \(k/2\) fixed points retains a residue bound of order \(1/m\); permutations with fewer fixed points have cycle defect greater than \(k/4\). Their total majorant \(T_k\) satisfies \(\sqrt{k}T_k\leq C_0\delta\). This removes the factor \(m\) multiplying \(R_k\) in the earlier coarse estimate.

Under the violating-gap thermal law, positivity therefore holds uniformly throughout every nonempty band

\[
\max\!\left(1,\left\lceil\frac{m(c)^2}{\eta^2a}\right\rceil\right)
\leq k\leq K(c),
\qquad K(c)^2\delta(c)\longrightarrow0.
\]

For example, exponential schedules with \(\log m/c\to\mu\) and \(\log k/c\to\sigma\) are included when \(0\leq2\mu<\sigma<\rho_y/2\). If additionally \(m^2/(ak)\to0\) within this band, the coefficients are \(M^k/(mk!)[1+o(1)]\), uniformly in the residue. For a modulus growing faster than \(\sqrt a\), this guaranteed band need not start at degree one. Earlier degrees at that modulus and larger moduli can still carry an obstruction. The theorem does not establish a whole initial hierarchy outside its band, joint integrality or a modular counterexample.

The [individual graded-spin theorem](../work/graded-spin-saddle-route.md) retains the Fourier coefficient at one total spin \(Q\). For \(t_L=y+b,\ t_R=y-b,\ p=t_Lt_R,\ u=\tfrac12\log(t_L/t_R)\), work on a fixed compact subset of

\[
y>0,\qquad |b|<y,\qquad p<3/4,\qquad |u|<U.
\]

Let \(M_b=\int e^{-2\pi(y\Delta+bJ)}\,d\mu\), and let \(m_b,\sigma_b^2\) be the exact spin mean and variance in that tilted probability measure. Choose \(b\) by \(m_b=Q/k\), and put

\[
L_b=e^{-2\pi(y-|b|)g},\qquad
\delta_b=L_b/M_b,\qquad
R_{k,b}=e^{k(k-1)\delta_b/2}-1.
\]

Writing \(\mathfrak e_{k,Q}\) for the raw exterior coefficient, so that \(\mathfrak e_{k,Q}=e^{-2\pi kyg}e_{k,Q}\) in the earlier cap-scaled convention, the theorem gives

\[
\mathfrak e_{k,Q}
=\frac{e^{2\pi bQ}M_b^k}
{k!\sqrt{2\pi k\sigma_b^2}}
\left[1+O\!\left((ak)^{-1}+R_{k,b}+\sqrt a\,\delta_b\right)\right].
\]

For \(k\geq2\), the error holds when \(k^2\delta_b\leq1\) at sufficiently large \(a\); the cycle errors vanish at degree one. Uniform positivity follows when \(k^2\delta_b\to0\). Exact saddles exist whenever the leading tilt \(b_0\), defined by \(Q/(ka)=-2yb_0/(y^2-b_0^2)^2\), remains in a fixed compact part of the same domain; \(b-b_0=O(a^{-1})\). Thus the covered average total spin \(Q/k\) includes a nonzero interval proportional to \(a\).

The proof first controls the tilted logarithmic mass holomorphically, then proves an ordinary-convolution local law at the exact mean, uniformly at every integer degree. Splitting the remaining permutation terms by fixed-point count preserves its angular width. The formula retains the exact \(M_b,m_b,\sigma_b^2\); replacing them by their leading vacuum expressions before raising to exponentially large powers is not justified by this result.

The cap ratio satisfies \(\delta_b\leq C\exp[-a\rho_\varepsilon(y,b)]\), where

\[
\rho_\varepsilon(y,b)
=\pi(t_L^{-1}+t_R^{-1}-2y)
+2\pi(1+12\varepsilon)(y-|b|)>0.
\]

Consequently every degree prefix with \(\limsup a^{-1}\log K_a<\tfrac12\inf\rho_\varepsilon\) on the stipulated compact set is covered uniformly. This includes every subexponential prefix. The result holds for positive real weights and concerns tuples with fixed total spin, rather than exterior tests performed separately within one original spin sector. Average total spins outside the controlled domain, other temperatures and degrees beyond the collision estimate remain possible sources of an integer obstruction.

The [dense exterior theorem](../work/dense-exterior-route.md) extends this automatic-positive range using the exact fugacity function. Put \(v=r e^{-2\pi(y\Delta+bJ)}\), and define

\[
\mathcal F(r,b)=\int\log(1+v)\,d\mu,\qquad
H=\int\frac{v}{(1+v)^2}
\begin{pmatrix}1&J\\J&J^2\end{pmatrix}d\mu.
\]

The count and spin saddle equations are \(\int v/(1+v)\,d\mu=k\) and \(\int Jv/(1+v)\,d\mu=Q\). If their solution stays in the same fixed compact tilted domain, \(rL_b\leq\eta<1\), and \(k\geq a\), then

\[
\mathfrak e_{k,Q}
=\frac{e^{\mathcal F(r,b)+2\pi bQ}r^{-k}}
{2\pi\sqrt{\det H}}\,[1+O(k^{-1})],
\qquad \det H\asymp ak^2.
\]

All quantities in the positive main term are exact. Fractional multiplicities are allowed: the logarithmic generating function is analytic on the entire count circle because \(rL_b<1\). An integer shear centers the spin variable without changing the integration torus. Canonical moment bounds and the unit-prefactor angular estimate then localize both angles and control the relative error.

At fixed \(b\), if \(k\delta_b<1\), the count equation has a unique solution satisfying

\[
rL_b\leq\frac{k\delta_b}{1-k\delta_b}.
\]

Hence \(k\delta_b\leq\vartheta<1/2\) implies a uniform fugacity cap below one. To locate an individual-spin saddle, require this cap inequality throughout a fixed compact neighborhood of the canonical mean saddle \(m_{b_0}=Q/k\). The exact occupation mean differs from \(m_b\) by \(O(\sqrt a)\), its derivative along the count constraint has magnitude comparable to \(a\), and the exact saddle lies at \(b=b_0+O(a^{-1/2})\). A cap bound at a single tilt does not replace the neighborhood premise.

At zero tilt and fixed \(0<y<\sqrt3/2\), every folded residue coefficient is positive uniformly for

\[
k\geq a,\qquad k\delta_0\leq\vartheta<1/2,\qquad
m\leq\zeta_{y,\vartheta}\sqrt{ak}.
\]

If additionally \(m^2/(ak)\to0\), its asymptotic is

\[
\mathcal E_k^{[s]}
=\frac{e^{\mathcal F(r,0)}r^{-k}}
{m\sqrt{2\pi H_{00}}}\,[1+o(1)],
\]

uniformly in the residue. The previous dilute theorem supplies the lower degrees in its modulus band; a modulus growing faster than \(\sqrt a\) can still leave earlier degrees uncovered. Individual-spin positivity covers a full prefix when the stipulated saddle neighborhoods are available.

The sufficient exponential degree rate is now \(\limsup a^{-1}\log K_a<\inf\rho_\varepsilon\) on the compact neighborhood, replacing one half of that rate. Folded exponential schedules are included for \(0\leq2\mu<\sigma<\rho_y\), where \(\log m/c\to\mu\) and \(\log k/c\to\sigma\). At the actual normalized cap mass \(M_b/L_b\), the theorem reaches any fixed fraction below one half, with the stated neighborhood condition for individual spin. Neither one half nor \(rL_b=1\) is proved to be a positivity transition. The latter is the boundary of the analytic argument for arbitrary real multiplicities. Degrees beyond this range and average spins outside the controlled domain remain unresolved.

## Remaining gap and next direction

This section preserves the handoff before the final signed-reference construction. At that stage the goal remained a complete-class upper bound or an admissible fixed-margin sequence, and the partial results below did not settle it. The later [counterexample](counterexample.md) supplies the required sequence without adding OPE, parity symmetry or a finite spin cutoff to the class.

The complete ENTRY.md reread and two fresh independent reassessments exposed a local optimum in the research allocation. Recent radial bounds remain weaker than the verified literature baseline; extreme-spin and exterior positivity estimates still describe heavy states compatible with a violating gap; the specified compensation families fail admissibility. These are useful reviewed results, but their successive refinements have not supplied the missing full-class mechanism. Further repeated-root tuning, automatic-positivity extensions and variants of the investigated compensation towers are paused. Their detailed proofs and scope remain in the preceding record.

For the analytic direction, the unresolved quantity is a physical upper bound on the noncuspidal remainder rate defined above. A concrete sufficient target is the following: for every admissible sequence with \(\delta=\lim(g_n-a_n)/c_n>0\), prove \(\Gamma_{\mathrm{nc}}\leq2\pi\delta\). The existing lower bound, taking its margin up to \(\delta\), would then imply \(1.0397\sqrt{\delta/3}\leq2\delta\), which is impossible for \(0<\delta<1.0397^2/12\). The verified published bound limits any violating subsequence to \(\delta\leq0.1176008\ldots-1/12\), strictly inside that interval. **This proposed upper estimate is unproved.** The independent Green/Laplacian attempt supplied no such estimate. Its exact covariant repair retains an indefinite source even for complete positive descendant blocks, an uncontrolled overlap with the actual remainder, and a noncoercive energy form.

The [fundamental-domain support theorem](../work/cap-positive-functional.md) excludes an ordinary linear cap estimate whose kernel is nonnegative on the entire physical primary tail: even with signed height cancellations and a cold component, the weight vanishes below height one. This does not cover arbitrary transformed crossing functionals or quadratic overlaps. The [quadratic audit](../work/research-log.md#eighteenth-continuation-actual-quadratic-overlap) now quantifies the missing step. The completion difference has exact projected norm rate \(\pi/6\); the proposed bound requires its relative norm matching to the actual nonvacuum projection at rate \(k=\pi/6-2\pi\delta\), and normalized real overlap deficit at rate \(2k\). The exact product retains that uncontrolled mixed term. Neither Gram positivity, vacuum-only product subtraction nor the covariant source supplies the required estimate.

The [signed integer cusp construction](../work/integer-cusp-rigidity-test.md) rules out replacing coefficientwise positivity with signed rigidity: fully modular signed integer perturbations can preserve the vacuum and chiral rows with a support-gap ratio approaching \(1/8\), while their noncuspidal norm rate is arbitrarily large. Every power has explicit negative primary coefficients, including pointwise nonnegative even powers. A physical argument must bound their exact overlap with positive coefficients of an eligible spectrum; no such base or bound has been obtained. This finite test is complete, and further variants are paused.

Vacuum-only renormalization does not repair the [tested scalar elimination](../work/integrable-scalar-route.md#vacuum-subtraction-and-positive-summation). Under one cold exponential moment, absolute nonvacuum height interchange already fails for a nonzero exact packet annihilator at \(c\geq7\). Within the theorem's two-moment class, a nonzero real weight of one sign near zero also has a divergent positive kernel tail after sign normalization. A proposed continued or contour action must establish its own convergence, crossing identity and primary positivity; finite-part notation alone supplies none of them. This test is complete, with no further endpoint refinement planned.

For the primal direction, the new [shared-schedule criterion](../work/global-primal-reassessment.md) expresses every admissibility condition through finite integer constraints and one schedule chosen before their orders. It neither supplies the schedule nor proves the finite problems feasible. A counterexample requires solving those problems at every order at each member of an unbounded central-charge sequence, retaining one fixed positive gap margin. A proof through infeasibility requires excluding every schedule at sufficiently large central charge for every positive margin. The new high-gap boundary insertion shows that a fixed complete mixed jet cannot enforce the schedule; it does not settle the fully modular high-gap closure question. Further work must obtain boundary control from exact global crossing information, or establish its impossibility, before an approximating construction is promoted toward an admissible spectrum.

The [global correction audit](../work/global-integer-correction.md) adds necessary conditions to that primal requirement: above \(a\), a distinct exact total-dimension distribution must cross the reference's cumulative count in both directions arbitrarily far out; bounded corrections must meet the thermal accuracy test and the quantitative finite-column range condition. Compactness prevents a general bounded Banach inverse in the tested analytic norm, but does not exclude a construction for special residuals. Exact harmonic packets also show that smallness in every fixed modular Sobolev norm need not preserve primary positivity, even near a positive continuous threshold reference. The [moment-matched construction](../work/global-integer-correction.md#moment-matched-integer-construction) supplies exact quantization under quantitative reference hypotheses. Its newer [small-cutoff theorem](../work/global-integer-correction.md#integer-completion-at-a-small-proportional-cutoff) closes the initial and later integer counts for the actual limiting family without any additional doubling or mass assumption. At sufficiently small fixed positive cutoff ratio, the remaining premise is the actual all-spin nonnegativity on \(b<e\le R_*b\), together with the initial definition \(H_b\ne0\). The [calibration](../work/cutoff-response.md#small-cutoff-calibration) and square-root coordinate are uniform as that ratio decreases. Establishing an admitted positive sequence would now suffice for a complete-class counterexample. The exact chiral Gaussian transform was separately tested; at \(c>25\), its nonzero direct real-parameter kernels and their positive mixtures have the wrong vacuum sign, while signed mixtures still require a new primary-positivity argument.

Two direct global integer dual tests are now closed in the [integer-transform note](../work/integer-transform-route.md): optimizing a modular image before taking primary absolute values leaves a time-averaged envelope with zero exponential rate, and transposing a sharp finite interval gives a divergent signed action even when its exact vacuum signal is \(1/2\). The subsequent [finite Gram test](../work/research-log.md#twenty-second-continuation-finite-gram-test) gives a Schur disk with radius tending to one for fixed separated hot anchors; it supplies no missing exponential suppression. Further use of the quadratic integer floor requires a cancellation estimate on the actual average that retains its atomic plateau. Further use of interval integrality requires a different convergent action with global primary inequalities and absolute error below the integer spacing. These tests do not eliminate either general mechanism, and further variants of the failed direct constructions are paused.

The [Hecke wave condition](../work/hecke-wave-route.md) now gives a bounded physical norm lower estimate as well as an exact measure relation. For every \(0<\varepsilon<1/12\), a fixed-margin violating sequence forces even cuspidal norm rate at least \(2\pi\varepsilon\), without a parity assumption. The [canonical comparison](../work/remainder-rate-route.md#equality-of-projected-rates) proves equality of the ordinary-baseline and successive cutoff rates, so reference choice no longer separates these two formulations. The proof controls the actual negative target tail; it does not infer norm growth from raw inverse density. The same single thermal comparison cannot improve this rate by taking \(p/a\to r\in(0,12\varepsilon)\) at fixed height. Formal compatibility of finitely many prime relations is automatic. The [physical upper audit](../work/research-log.md#twenty-fifth-continuation-physical-cusp-upper-estimate) isolates an uncontrolled target–baseline difference in the low even cusp coefficients. The available positive thermal and analytic majorants retain an upper exponent larger than the lower rate. A stronger cancellation estimate, or one common square-summable cusp sequence satisfying all ordinary-measure conditions, scalar scattering and final primary positivity, remains necessary. Neither has been obtained; further tuning of the tested single thermal comparison is paused.

The subsequent [regulated cusp pairing](../work/research-log.md#twenty-sixth-continuation-regulated-cusp-pairing) gives a convergent Rankin–Selberg residue for a fixed even coefficient, but its uncut single-primary kernel has only polynomial decay. The exact discrete target leaves the negative baseline continuum as the correction's absolutely continuous part, forcing divergence of its absolute Mellin action for every real \(s>1\). Removing the height cutoff before taking the residue is essential. The [direct corner calculation](../work/research-log.md#twenty-sixth-continuation-fixed-cusp-kernel-at-the-elliptic-corner) also shows that every fixed nonzero even cusp kernel retains \(e^{-2\pi(\sqrt3/2)E}\), even at an elliptic zero; scalar and spin-one kernels have opposite eventual signs. These results invalidate the tested absolute residue estimate and cold-kernel domination. They neither determine the actual coefficient sum's growth nor exclude a different convergent functional with proved positivity.

The [September 2026 source refresh](../work/source-audit.md#september-2026-source-refresh) does not change this status. The newest inspected analytic functional has a different character and convergence regime, while numerical and perturbative proposals do not furnish the required exact spectrum. The checked lattice-orbifold and Ising-product constructions have explicit forbidden chiral primaries. No stronger applicable theorem or admissible violating sequence was established by that bounded audit.

The earlier [spinwise zero-mass equation](../work/research-log.md#twenty-seventh-continuation-low-band-seed-equation) remains a distinct constrained problem. The subsequent [continuous reference construction](../work/gapped-continuous-reference.md) uses the full canonical kernel and one scalar anchor, proving exact signed gap opening at the prescribed proportional cutoff \(b=a/400\). The [kernel structure](../work/low-band-kernel.md) removes exceptional-cutoff avoidance and isolates a rank-one indefinite term, but the positive compression's inverse does not automatically preserve density signs. Starting from \(B_a\) alone still fails positivity by the compact uncensored obstruction. The positive censored-pair baseline supports a fully positive additive-gap construction, and a positive modular addition resolves the atoms at proportional cutoffs. A useful next estimate must control the inverse acting on the actual source and the remaining continuum when \(b\) is proportional to \(a\); polynomial control of the full Hilbert inverse is excluded, while the small-cutoff Neumann argument and eventual tail positivity do not supply the required sign. Any later integer correction must retain the full admissibility conditions.

When the constant response is nonzero, the [threshold-compatible large-anchor limit](../work/research-log.md#threshold-compatible-limiting-source) cancels the rank-one inverse denominator and expresses the exterior continuum directly through \(P_b^{-1}\rho\) and \(P_b^{-1}g_b\). The positive constant addition cancels from that limiting continuum as well. Its exact pointwise sign, or a sufficient sign estimate for finite anchors, remains unproved.

The [quantitative denominator selection](../work/low-band-kernel.md#quantitative-denominator-selection) strengthens the locally finite zero theorem: it supplies cutoffs with \(|H_{b(a)}|\ge\exp[-Ca^5\log(2+a)]\) and \(b(a)/a\to3/800\). The [quantitative mass theorem](../work/low-band-kernel.md#quantitative-threshold-mass) bounds the actual compatibility numerator by \(e^{Ca}\), including every prescribed atom subtraction. Together these give \(|\lambda_{b(a)}|\le\exp[Ca^5\log(2+a)]\) and an all-spin positive tail above \(Ca^9\log^2(2+a)\). A selected bound \(|H_b|\ge e^{-C_0a}\), or suitable cancellation in the actual quotient, would improve this sufficient onset to \(O(a)\); that stronger estimate and the intervening continuum sign remain open.

The [exact cutoff transfer](../work/cutoff-response.md#exact-threshold-increment) supplies a source-preserving way to study that sign, with explicit spin openings and preprocessing jumps. Its nonsymmetric kernel does not support a general positivity-preserving flow argument. The fixed-source, small-cutoff negative regime also shows that taking the anchor to infinity can lose positivity; estimates for a useful finite anchor remain relevant.

The [exact thermal observable](../work/cutoff-response.md#positive-thermal-observable-of-the-actual-exterior) tests the solved exterior directly and cancels the inverse and scalar threshold coefficient. The exhibited all-spin positive weight has a positive pairing with transformed-vacuum rate \(e^{2\pi a/y}\). Thus this fixed-height observable cannot witness a negative continuum sector or control the boundary response. The growing adjacent Laguerre probes also fail the nonnegative-weight requirement: they retain two opposite scalar signs strictly above the cutoff, even after their exact half-moment correction. This is a direct test-function obstruction, not a sign of the repaired density. A sign test using the exact identity needs a different nonnegative weight with justified cancellations on the relevant scale.

The [full-kernel spin-two certificate](../work/remote-anchor-edge.md#finite-positive-anchor) additionally excludes every sufficiently remote fixed anchor at \(b=1/2\) for large allowed charge, despite a positive anchor coefficient. This controls an actual failed branch, while leaving the proportional-cutoff inverse problem and other finite-anchor choices unresolved.

For the actual proportional-cutoff source, the [uniform Gaussian-spin estimate](../work/cutoff-response.md#full-first-action-through-the-gaussian-spin-range) controls the complete rank-one-corrected first action for \(|j|\le L\sqrt a\), at macroscopic energy. A weighted Gaussian reduction, positive Hecke averages for the central coefficients and full reciprocal denominator summation give relative source-scale bound \(O_L(a^{-1/4}\log(2+a))\). Thus the entire Gaussian boundary strip is controlled. The later [actual large-output theorem](../work/cutoff-response.md#actual-large-output-response) controls the solved correction by its half-energy variation and proves all-spin positivity above \(C_1a+C_2a^{-1}\log^2(2+|\lambda|)\). The physical edge \(j\sim a\) near the cutoff retains an explicit signed arithmetic mass response. The selected-cutoff theorem bounds \(\lambda\) and supplies a uniform \(Ca^9\log^2(2+a)\) sufficient tail onset. The [linear-window theorem](../work/cutoff-response.md#a-linear-window-for-actual-positivity) now places a witness to any actual continuum negativity below \(C_0a\), at every admitted proportional cutoff. The all-spin sign in this linear window is unresolved.

The [full scalar estimate](../work/cutoff-response.md#actual-first-action) establishes the first such cancellation: its negative leading \(K\)-term is the rank-one piece, and its removal leaves \(O(e^{S_a}\log^2a/\sqrt a)\). This also rules out asking for a fixed exponential saving in the entire first \(K\)-action. The scalar boundary-strip identity estimate for \(P_b\rho_L\) must still be upgraded to control of the inverse on the actual source; it does not supply that upgrade by itself.

The [full-source Gram estimate](../work/low-band-kernel.md#actual-source-gram-rayleigh-estimate) controls the mixed term in the exact inverse identity. The subsequent [linear-degree theorem](../work/low-band-kernel.md#exponential-actual-source-amplification) proves a lower logarithmic rate at least \(2\cdot10^{-6}[\log(33/31)-160\pi\cdot10^{-6}]>0\) for the actual inverse energy relative to \(\|\rho_L\|^2\), uniformly in the cutoff-ratio interval and after arbitrary scalar subtraction. A polynomial upper bound for \(P_b\) transfers the same positive rate bound to the ordinary inverse-vector squared-norm ratio. The new [full inverse upper bound](../work/low-band-kernel.md#exponential-inverse-upper-bound) establishes exponential growth order for the unshifted source and defect, and for the normalized scalar-subtraction infima. It uses complete Gram positivity, the exact complex kernel and a quantitative fixed-disk propagation lemma. The quantitative mass theorem now controls the actual compatibility numerator. The new determinant and harmonic-barrier argument controls its band denominator at selected cutoffs on the stated fifth-power logarithmic scale. The [linear-window theorem](../work/cutoff-response.md#a-linear-window-for-actual-positivity) now makes the all-spin sign on \(b<e\le C_0a\) the exact remaining continuum condition. Proving that condition would itself supply the required exponential coefficient bound; no separate denominator estimate is needed for this implication. The arbitrary shifted-input bound uses that input's own norm. The scalar defect's small ordinary norm cannot replace its dual energy. A fixed global Riesz representative is unavailable; finite-cutoff lifts still exist. The quantitative positive tail does not settle the finite interval above the cutoff or supply a complete-class conclusion.

The [fixed angular thermal theorem](../work/low-band-kernel.md#fixed-angular-window-and-exponential-conditioning) gives lower logarithmic rate at least \(4\pi\) in \(b\) for both full inverse norms. The upper bound \(e^{Cb}\) establishes their exponential growth order, with no sharp rate. The [finite-measure transfer](../work/low-band-kernel.md#finite-measure-inverse) proves the same exponential order for both full inverse norms in ordinary and divisor-weighted total variation, including positive-energy atoms. The [projected source equation](../work/low-band-kernel.md#actual-absolute-moment-amplification) separately transfers the actual inverse-vector lower to squared absolute half-energy variation and squared total variation, with arbitrary scalar subtraction and the original source squared Hilbert normalization; neither norm result fixes a signed exterior coefficient. The [null-seed concentration bound](../work/null-seed-concentration.md#the-absolute-tail-budget-for-finite-laguerre-degree) still limits its distinct scalar Laguerre family: subexponential-degree differential null seeds cannot give an exponential-in-charge certificate through their absolute omitted-tail estimate alone. It does not restrict the full-spin thermal construction or the quantitative compression upper argument.

The [threshold-removal residual](../work/research-log.md#twenty-eighth-continuation-exact-threshold-removal-residual) further rules out corrections summable in inverse-energy variation or reciprocal-energy transport cost when the removed threshold mass is positive. Exact thermal crossing forces a negative tail with divergent critical cost. This does not preclude a tail small relative to Cardy growth, and it does not exclude compact Poincaré inputs, whose induced output is noncompact. It identifies a tail that an actual iterative construction must accommodate.

The [normalized reconstruction test](../work/research-log.md#twenty-eighth-continuation-normalized-seed-reconstruction) supplies an exact Poincaré representation for every hypothetical target using the analytic damping weight \(e^{-2\pi B/y}\) times the vacuum. Its nonidentity tail has an ordinary all-temperature inverse supported at \(E\geq\max(B,|J|)\), and a local convolution inverse preserves the target gap for \(B\geq b\). However, the normalized seed has a negative scalar continuum just above \(B\), and, at every sufficiently large damping parameter for each fixed target, a genuine complex-temperature pole prevents all-temperature variation of that seed. A useful finite damping parameter is not excluded. The result shows why exact pointwise reconstruction and preserved low support cannot supply the missing global primary-measure control by themselves.

The reassessments and subsequent tests have not supplied a complete-class gap bound or construction. A new branch should begin with a concrete identity, estimate or construction whose success would constrain the near-\(c/12\) region under the exact torus axioms, and an explicit test of its key step. Another compatible asymptotic law or excluded member of a restricted family is insufficient reason by itself to reopen the paused investigations.

## Verification and handoff

The thermal proof, elliptic obstruction and integer truncation witness, mixed-evaluation barriers, angular norm criterion, crossing completeness, chiral-boundary construction, explicit chiral states, finite-character obstruction, and integer-measure closure received independent mathematical review. Numerical kernels and coordinate transformations received separate source review and original-basis checks. Detailed derivations are retained in the linked work notes. Their stated domains are part of the results. The [verification record](../work/verification.md) distinguishes mathematical review, numerical evidence, and repository checks.

All research changes are confined to this unit. The fixed input and repository instructions are preserved. The [research log](../work/research-log.md) records the natural commit batches, review corrections, and continuation point.
