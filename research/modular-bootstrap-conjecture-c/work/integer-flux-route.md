# Integer flux in a modular collision series

Date: 12 September 2026. The [infinite modular correction](infinite-cycle-route.md) constructs a normally convergent signed series with the exact isolated Virasoro vacuum row. Its infinite spectrum is initially a distribution of order at most one. This note proves a conditional improvement: for the summable metric displacements used there, positivity of the final primary distribution would automatically imply a locally finite spectrum with positive integer multiplicities and all-temperature convergence. Discreteness and integrality are therefore not additional independent hypotheses once that positivity is proved in this specific construction class.

No positive primary distribution is constructed here. The previously chosen modular function still has its certified negative first excitation. The theorem concerns the structure of any successful repair within the stated summable-displacement class, and does not apply to arbitrary normally convergent signed modular series.

## Integer dipole and cumulative function

Use energy and spin coordinates

\[
t=h+\bar h,\qquad J=h-\bar h\in\mathbb Z,
\qquad t\geq |J|.
\tag{1}
\]

Here \(t\) is the unshifted dimension, not the shifted energy \(E=\Delta-a\) used in the functional notes. For each fixed \(J\), let \(\sigma_{0,J}\) be a signed locally finite integer atomic measure supported on \([|J|,\infty)\), with finite total variation on bounded intervals. Consider integer coefficients \(m_\alpha\) and pairs

\[
(t_\alpha^+,J_\alpha),\quad(t_\alpha^-,J_\alpha),
\qquad t_\alpha^\pm\geq |J_\alpha|,
\qquad m_\alpha\in\mathbb Z.
\tag{2}
\]

Put

\[
I_\alpha(t)
={\bf1}_{t_\alpha^+\leq t}
-{\bf1}_{t_\alpha^-\leq t}.
\tag{3}
\]

This is a signed interval indicator; its distributional derivative is
\(\delta_{t_\alpha^+}-\delta_{t_\alpha^-}\). Assume the local transport bound

\[
\sum_\alpha |m_\alpha|
\int_0^R |I_\alpha(t)|\,dt<\infty
\quad\text{for every }R<\infty.
\tag{4}
\]

This bound is taken after grouping equal-spin pairs, before differentiating. It does not assert finite total variation of the endpoint measures.

The cumulative correction

\[
F_J(t)=\sum_{\alpha:J_\alpha=J}m_\alpha I_\alpha(t)
\tag{5}
\]

converges absolutely in \(L^1_{\rm loc}\). Tonelli's theorem also gives absolute pointwise convergence for almost every \(t\). Since each nonzero summand at such a point is a nonzero integer, only finitely many summands can be active there. Consequently

\[
F_J(t)\in\mathbb Z
\quad\text{for almost every }t.
\tag{6}
\]

Set

\[
N_J(t)=\sigma_{0,J}((-\infty,t])+F_J(t).
\tag{7}
\]

Extend all terms by zero for \(t<0\). Then \(N_J\) is locally integrable and integer-valued almost everywhere. Its derivative is exactly the grouped spectral distribution

\[
\sigma_J
=\sigma_{0,J}
+\sum_{\alpha:J_\alpha=J}
m_\alpha(\delta_{t_\alpha^+}-\delta_{t_\alpha^-}).
\tag{8}
\]

Only finitely many spins can meet any bounded energy window, by (1). Thus (8) also defines a distribution on the ambient \((t,J)\)-plane supported on the closed physical cone. Positivity below means positivity against ambient nonnegative test functions, including tests that meet its boundary; it must not discard possible atoms on \(t=|J|\).

## Positivity forces integer atoms

**Conditional closure theorem.** Under (1)–(4), if the full distribution \(\sigma\) is positive, it is a locally finite integer atomic measure. Its nonzero masses are positive integers.

First, positivity isolates each spin component: a nonnegative smooth test function in the spin variable can equal one at one integer and vanish at every other integer in its compact support. Thus each \(\sigma_J=N_J'\) is a positive distribution on the real energy line.

A positive distribution is a Radon measure. For completeness, on a fixed compact set choose a nonnegative smooth cutoff \(\chi\) equal to one near that set. Positivity bounds its action on a smooth function supported there by \(\|\varphi\|_\infty\langle\sigma_J,\chi\rangle\). Hence its action extends continuously to compactly supported continuous functions and has the positive measure representation. In particular \(N_J\) has a nondecreasing representative. Because \(N_J=0\) below zero, that representative is the cumulative function of \(\sigma_J\), with no undetermined additive constant.

The right-continuous representative is integer-valued at every finite point: approach any point from above through the full-measure set where (6)–(7) are integer-valued. Local boundedness and monotonicity force this sequence of integers to stabilize. An integer-valued nondecreasing right-continuous function can change only by jumps of positive integer size. It has only finitely many jumps on each compact interval, since its total increase there is finite. This proves the theorem at each spin. Finitely many relevant spins then prove local finiteness on the full cone.

Equivalently, positivity in this class is exactly the existence of nondecreasing representatives for the integer-valued cumulative functions \(N_J\). It can be expressed without assuming that the final distribution is already a measure:

\[
N_J(v)\geq N_J(u)
\quad\text{at all Lebesgue points }u<v,
\quad J\in\mathbb Z.
\tag{9}
\]

Endpoint uniqueness is not a substitute for (9). The proof allows infinitely many interval contributions to cancel before differentiation; it does not identify the atoms of the limit by inspecting individual endpoints.

## Weighted transport and the thermal transform

For all-temperature control, impose the stronger bound

\[
\sum_J\int e^{-\beta t}\,d|\sigma_{0,J}|(t)<\infty,
\qquad
\sum_\alpha |m_\alpha|
\int_0^\infty e^{-\beta t}|I_\alpha(t)|\,dt<\infty
\quad(\beta>0).
\tag{10}
\]

The absolute weighted integral of the base cumulative function is at most \(1/\beta\) times the first expression in (10). Therefore

\[
\sum_J\int_0^\infty e^{-\beta t}|N_J(t)|\,dt<\infty.
\tag{11}
\]

Suppose positivity holds. For any \(\beta_L,\beta_R>0\), put

\[
\lambda=\frac{\beta_L+\beta_R}{2},
\qquad
\gamma=\frac{\beta_L-\beta_R}{2},
\qquad \lambda>|\gamma|.
\]

Since the cumulative functions vanish for \(t<|J|\), the absolute value of the following integrand is bounded using (11) with \(\beta=\lambda-|\gamma|>0\). Tonelli's theorem gives

\[
\begin{aligned}
\sum_J\int e^{-\lambda t-\gamma J}\,d\sigma_J(t)
&=\lambda\sum_J e^{-\gamma J}
\int_0^\infty e^{-\lambda t}N_J(t)\,dt\\
&<\infty.
\end{aligned}
\tag{12}
\]

Indeed, for a positive atom at \(s\geq0\), the identity is
\(e^{-\lambda s}=\lambda\int_s^\infty e^{-\lambda t}\,dt\); no boundary assumption at infinite energy is needed. Absolute convergence in the cumulative representation permits integrating each interval contribution:

\[
\lambda\int_0^\infty e^{-\lambda t}I_\alpha(t)\,dt
=e^{-\lambda t_\alpha^+}-e^{-\lambda t_\alpha^-}.
\tag{13}
\]

Thus the thermal transform of the positive measure is exactly the originally grouped transform. For complex independent temperatures, positivity and (12) give normal convergence on \(\mathbb H^2\); polynomial derivative factors are absorbed by a slightly smaller positive imaginary part. Equality at independent imaginary temperatures determines the holomorphic transform uniquely, by applying the one-variable identity theorem successively to the two variables.

## Application to nearby Narain metrics

Fix an integer \(K\geq2\). Let a base Narain theory have any positive definite charge metric \(G_0\), and consider

\[
\mathcal F
=\mathcal Z_{G_0}
+\sum_M w_M(\mathcal Z_{G_M}-\mathcal Z_{G'_M}),
\qquad
2w_M\in\mathbb Z.
\tag{14}
\]

Assume that, apart from finitely many terms, the positive metrics \(G_M,G'_M\) and their straight interpolations lie in a common compact subset of the positive definite matrices, and

\[
\sum_M |w_M|\,\|G_M-G'_M\|<\infty.
\tag{15}
\]

These are fixed-\(K\) assumptions. The constants below can depend on \(K\) and the compact metric set. The construction in [Infinite modular correction](infinite-cycle-route.md#uniform-projection-for-each-nearly-coincident-pair) satisfies them, since \(|w_M|\delta_M\leq2^{-M}\) and only its \(M=1\) metric is exceptional.

Pair every nonzero charge vector \((p,n)\) with its opposite. At either metric the pair has the same two weights and multiplicity two. After multiplication by \(w_M\), the paired charge coefficient is the integer \(2w_M\). The spin \(p^tn\) is independent of the metric. The zero charge cancels in each difference. Adding left and right oscillator levels \(k,l\geq0\) multiplies by their integer multiplicities, shifts the weights by \((k,l)\), and preserves equality of spin within each dipole. Thus the normalized state distribution of (14) has the form (8) with integer \(m_\alpha\).

Write \(Q=|p|^2+|n|^2\). Compactness supplies constants \(c_0,C_0>0\) such that along every relevant interpolation

\[
t_G(p,n)\geq c_0Q,
\qquad
|t_{G_M}(p,n)-t_{G'_M}(p,n)|
\leq C_0\|G_M-G'_M\|Q.
\tag{16}
\]

For a bounded energy window, only bounded \(Q\) and bounded oscillator levels can contribute to an interval meeting that window. Equation (16) and (15) prove (4).

They also prove (10). For each \(\beta>0\), the charge contribution is bounded by a constant times

\[
\|G_M-G'_M\|
\sum_{p,n}Q e^{-\beta c_0Q},
\tag{17}
\]

and the oscillator sum contributes
\(\mathcal E(e^{-\beta})^{2K}<\infty\).
The finitely many exceptional metric pairs obey their own positive Gaussian lower bounds. The base is a positive all-temperature Narain spectrum. Hence every hypothesis of the integer closure and thermal-transform statements is verified.

It follows that positivity of the final **state** distribution would already force a locally finite positive integer state spectrum with the transform (14). State positivity alone does not imply positivity of Virasoro-primary multiplicities. The next step keeps that distinction.

## Exact primary distribution

Let

\[
\mathcal C(q)=\prod_{n\geq1}(1-q^n)
=\sum_{k\geq0}c_kq^k,
\qquad c_k\in\mathbb Z.
\tag{18}
\]

For every \(0<r<1\),
\(\sum_k|c_k|r^k\leq\prod_{n\geq1}(1+r^n)<\infty\);
this follows by expanding finite products and passing to the limit coefficient by coefficient. No coefficient asymptotic is needed.

Let \(\sigma\) denote the normalized state distribution of (14), with the common \(q_L^{-K/24}q_R^{-K/24}\) vacuum exponent removed. Write \(\tau_{k,l}\) for translation by \((k,l)\) in the two weights, and define

\[
\begin{aligned}
\nu
&=\sum_{k,l\geq0}c_kc_l\,\tau_{k,l}\sigma-V,\\
V
&=\delta_{(0,0)}-\delta_{(1,0)}
-\delta_{(0,1)}+\delta_{(1,1)}.
\end{aligned}
\tag{19}
\]

On a bounded energy window, only finitely many translates can occur, so (19) is a well-defined distribution on the physical cone. This is the exact candidate nonvacuum Virasoro-primary distribution at central charge \(K\); \(V\) is the unique Virasoro vacuum polynomial.

The integer base and dipole representation survives (19). Translations keep paired spins equal and all weights nonnegative; their coefficients are integers. Local transport is still finite. For weighted transport, the additional absolute factor is bounded by
\(\sum_{k,l}|c_kc_l|e^{-\beta(k+l)}<\infty\).
Subtracting \(V\) merely changes the finite signed integer base. Therefore (4) and (10) hold for \(\nu\) as well.

Consequently, **if \(\nu\) is positive as a distribution**, it is automatically a locally finite positive integer atomic measure with all-temperature convergence. Its transform is exactly

\[
\begin{aligned}
P(\tau_L,\tau_R)
&=\mathcal C(q_L)\mathcal C(q_R)
q_L^{K/24}q_R^{K/24}\mathcal F(\tau_L,\tau_R)\\
&\hspace{1cm}-(1-q_L)(1-q_R).
\end{aligned}
\tag{20}
\]

This assertion includes convergence and equality of transforms; it is not a merely formal division by the descendant character.

## Positivity plus the isolated row gives an admissible spectrum

Suppose in addition that (14) has the exact two isolated vacuum projections, as already proved for the modular completion:

\[
\lim_{Y\to\infty}e^{-\pi KY/12}
\mathcal F(\tau,iY)=\chi_0^{(K)}(\tau),
\tag{21}
\]

locally uniformly in \(\tau\), and with the variables interchanged. If the primary distribution \(\nu\) is positive, (20) and (21) imply, at every \(x>0\),

\[
\lim_{Y\to\infty}
\int e^{-2\pi xh-2\pi Y\bar h}\,d\nu(h,\bar h)
=0.
\tag{22}
\]

All-temperature convergence permits dominated convergence at any fixed lower right height. The left side is therefore
\(\int_{\bar h=0}e^{-2\pi xh}\,d\nu\).
Its vanishing and positivity exclude the complete \(\bar h=0\) axis. The mirrored limit excludes the \(h=0\) axis. In particular \(\nu\) contains no extra vacuum. Every nonvacuum atom satisfies strictly \(h,\bar h>0\), without imposing or proving a uniform positive twist gap.

Multiplying (20) by \(\mathcal E(q_L)\mathcal E(q_R)\) reconstructs the original function as the vacuum character product plus the positive integer nonvacuum Virasoro-character sum. The vacuum contribution has positive coefficients because
\((1-q)\mathcal E(q)=\prod_{n\geq2}(1-q^n)^{-1}\).
Full modularity comes from (14), with normal convergence justified by (15). All other conditions follow from (12), (19), and (22).

Thus, within the compact-metric summable-displacement class (14)–(15) and under the exact row hypothesis (21),

\[
\boxed{\ \nu\geq0
\quad\Longleftrightarrow\quad
\mathcal F\in\mathcal T_K.\ }
\tag{23}
\]

For the reverse implication, an admissible primary expansion has physical transform (20), and the weighted distribution representation has that same physical transform by (10)–(13). Fourier integration in the real angular potential isolates each integer spin. At that spin, exponential weighting makes the cumulative function integrable, and its distributional derivative is tempered. Uniqueness of the resulting energy Laplace transform follows by analytic continuation and Fourier uniqueness for the weighted tempered distribution. Thus the distributions coincide; no separate assumption that their independent-variable extensions agree is needed.

This is a fixed-central-charge admissibility criterion. It supplies no lower bound on the primary gap and no positive example. In a search for a counterexample to C, positivity in (23) and a fixed-margin gap on an unbounded sequence of \(K\) remain necessary unsolved tasks.

## Bounded transport without convergence is insufficient

The summability in (4) cannot be replaced by a uniform bound on the total transport cost of separate regulators. Fix \(0<\theta<1\), keep spin zero, and consider the signed integer measures

\[
\sigma_n=\delta_2+
\sum_{j=0}^{n-1}
\left(\delta_{1+j/n}-\delta_{1+(j+\theta)/n}\right).
\tag{24}
\]

Every regulator has total dipole displacement \(\theta\). For a continuously differentiable test function,

\[
\sum_{j=0}^{n-1}
\left[\varphi(1+j/n)-\varphi(1+(j+\theta)/n)\right]
\longrightarrow
\theta[\varphi(1)-\varphi(2)].
\tag{25}
\]

This follows by integrating \(-\varphi'\) over the short disjoint intervals and taking a Riemann sum. Therefore

\[
\sigma_n\longrightarrow
\theta\delta_1+(1-\theta)\delta_2
\tag{26}
\]

distributionally, and locally normally in every complex thermal parameter. The limit is positive with fractional multiplicities.

The cumulative corrections in (24) are zero-one interval patterns on \([1,2]\); their weak limit is the constant \(\theta\) on that interval. They do not converge in \(L^1\), since their \(L^1\) distance from that limit is \(2\theta(1-\theta)\). By contrast, the actual summable interval series (4) gives strong local \(L^1\) convergence and preserves almost-everywhere integer values. This counterexample concerns signed regulators and does not contradict positive integer-measure closure.

## Verification

The lead derived the interval representation, positivity closure, weighted transform, and primary convolution. An independent reviewer checked the hypotheses and supplied the bounded-transport fractional-limit counterexample. A second reviewer read the full artifact and accepted the weighted transform, primary convolution, boundary exclusion and admissibility equivalence; its suggested clarification makes physical Fourier–Laplace uniqueness explicit in the reverse implication of (23). The first reviewer then read the complete final artifact, checked every displayed equation and the metric bounds in the construction note, and accepted it without further correction. No numerical calculation or external classification theorem is used. The conclusion is restricted to the stated summable integer dipoles; mere normal convergence of grouped functions does not furnish (4) or (10).
