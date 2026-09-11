# Positivity in metric-collision sums

Date: 12 September 2026. The [infinite row completion](infinite-cycle-route.md) constructs a normally convergent signed modular function with both exact Virasoro vacuum rows, but its chosen example has a negative thermal coefficient. This note studies positivity of other metric-collision sums, without using that particular negative excitation.

The main result is an obstruction for a precisely defined class of compact metric curves: one uniformly isolated charge pair identifies the complete signed distribution of metric parameters. Positivity of the final state spectrum then forces a positive probability mixture of Narain theories, so oscillator chiral states survive. If the final state spectrum is locally finite and integer, the explicit family below reduces to one Narain theory or an equal mixture of two, at possibly limiting parameter values. For half-integer collision weights, the separate integer-flux theorem makes that finite-mixture conclusion follow from positivity alone.

A complementary construction shows why endpoint support matching alone cannot prove such a result. A countable collection of metric differences, with integer weights and summable displacements, can telescope to a positive Narain spectrum even when all sampled nonzero charge spectra are pairwise disjoint. The cancellation occurs through accumulation, rather than literal reuse of endpoints. Neither result supplies an isolated-vacuum positive spectrum or a Conjecture C counterexample.

## Collision sum on a compact metric curve

Fix an integer \(K\geq2\), a compact interval \(I\), and a smooth curve \(t\mapsto G(t)\) of positive definite \(K\times K\) Narain metrics, with zero antisymmetric background field. Write \(\mathcal Z_{G(t)}\) for the two-variable partition function in [equation (8) of the preceding note](infinite-cycle-route.md#a-compact-family-with-each-prescribed-charge-row). Its charge weights satisfy

\[
\Delta_t(p,n)=\frac12\bigl(p^tG(t)^{-1}p+n^tG(t)n\bigr),
\qquad
J(p,n)=p^tn,
\tag{1}
\]

and its common oscillator factor is \(\eta(\tau_L)^{-K}\eta(\tau_R)^{-K}\).

Choose \(t_0,s_e,t_e\in I\), real coefficients \(a_e\), and assume

\[
\sum_e |a_e|\,|s_e-t_e|<\infty.
\tag{2}
\]

The associated functional on \(C^1(I)\) is

\[
\nu(f)=f(t_0)+\sum_e a_e\bigl(f(s_e)-f(t_e)\bigr),
\qquad \nu(1)=1.
\tag{3}
\]

It is a distribution of order at most one supported on \(I\), since each difference is bounded by \(|s_e-t_e|\sup_I|f'|\). Define

\[
\mathcal F(\tau_L,\tau_R)
=\nu\bigl(t\mapsto\mathcal Z_{G(t)}(\tau_L,\tau_R)\bigr).
\tag{4}
\]

Compactness of the metric curve gives a uniform positive quadratic lower bound on (1). Its metric derivatives are bounded by a constant times \(|p|^2+|n|^2\). Gaussian convergence and (2) therefore imply absolute normal convergence of the grouped function sum (4) on \(\mathbb H^2\). It is a fully modular invariant analytic function. No positive or measure-valued interpretation of \(\nu\) is assumed at this stage.

Let \(\mu_t\) be the complete state measure in the nonnegative total dimension \(\Delta\), including oscillator descendants but with the common vacuum exponent removed. For a smooth compactly supported test function \(\varphi(\Delta)\), compactness leaves only finitely many charge vectors and oscillator levels that can meet its support. Thus

\[
\mathscr S(\varphi)
=\nu\bigl(t\mapsto\mu_t(\varphi)\bigr)
\tag{5}
\]

is a well-defined distribution of order at most one on \([0,\infty)\). Its Laplace transform is the normalized thermal trace

\[
\mathscr S(e^{-2\pi y\Delta})
=e^{-\pi Ky/6}\mathcal F(iy,iy),\qquad y>0.
\tag{6}
\]

The Gaussian estimates justify (6) directly for the grouped differences. They do not assert absolute convergence of their signed spectral variation.

When positivity is stated as the existence of an alternative positive state decomposition of the function \(\mathcal F\), its total-dimension measure must equal (5). Here is the relevant uniqueness argument. For any \(y_0>0\), exponential weighting makes \(\mathscr S\) a tempered distribution of order at most one: derivatives of the weighted charge and oscillator sums are bounded by a finite thermal moment, uniformly on the compact metric curve, and (2) is summable. A proposed positive measure with all-temperature convergence becomes a finite measure under the same weighting. Their equal Laplace transforms on \(y>0\) extend to the right complex half-plane by the one-variable identity theorem. On the vertical line through \(y_0\), they are the equal Fourier transforms of the weighted distributions. Fourier inversion on Schwartz test functions gives equality of those distributions, and hence of the original ones. It is therefore legitimate to test positivity of a hypothetical state decomposition by restricting \(\mathscr S\) to an energy band.

## An isolated band forces a positive metric measure

Assume there is an open bounded interval \(U\subset(0,\infty)\), a positive integer \(m\), and a smooth diffeomorphism \(E:I\to E(I)\subset U\), such that

\[
\mu_t\big|_U=m\,\delta_{E(t)}
\quad\text{for every }t\in I.
\tag{7}
\]

This is an assumption on the full state spectrum, so possible oscillator descendants and all other charge vectors must be excluded from the band.

**Proposition 1.** Under (2) and (7), if the normalized thermal trace (6) admits a nonnegative all-temperature Radon spectral measure, then \(\nu\) is a positive probability measure and

\[
\mathcal F(\tau_L,\tau_R)
=\int_I\mathcal Z_{G(t)}(\tau_L,\tau_R)\,d\nu(t).
\tag{8}
\]

Consequently \(\mathcal F\) cannot have the isolated Virasoro vacuum row at charge \(K\).

**Proof.** Equations (5) and (7) give the distributional identity

\[
\mathscr S\big|_U=m\,E_*\nu.
\tag{9}
\]

The uniqueness argument above identifies this with the restriction of the proposed positive measure. Since \(E\) is a diffeomorphism onto its compact image, pulling back (9) proves that \(\nu\) itself is a positive Radon measure. Its total mass is one by (3). Equation (8) is then the original definition (4), now represented by an ordinary positive integral.

Every Narain theory in (8) contains the same zero-charge oscillator sector with coefficient one. The positive probability mixture therefore contains this sector with coefficient one as well. In particular it has at least \(K\) states at \((h,\bar h)=(1,0)\), and the same statement on the other chiral axis. At \(c=K>1\), these level-one chiral states are not descendants of the Virasoro vacuum, whose level-one descendant is absent. Thus the isolated Virasoro vacuum condition fails.

Equivalently, the right-vacuum projection on the positive left-temperature axis is at least \(\eta(ix)^{-K}\). The required row is

\[
\chi_0^{(K)}(ix)
=\eta(ix)^{-K}B_K(e^{-2\pi x})
<\eta(ix)^{-K},
\qquad x>0,
\tag{10}
\]

because \(B_K(q)=(1-q)\prod_{n\geq1}(1-q^n)^{K-1}\) lies strictly between zero and one for \(0<q<1\). Positive integration and a uniform compact-metric thermal bound justify this equivalent projection statement. \(\square\)

Only nonnegative total-dimension spectral measure was needed in Proposition 1. No coefficient positivity of a putative factorization, no positivity of the original collision weights, and no discreteness or integrality were used to obtain the probability measure.

**Corollary 1.1.** If, in addition, the final state measure is locally finite and integer atomic, then

\[
\nu=\frac1m\sum_{j=1}^r n_j\delta_{u_j},
\qquad n_j\in\mathbb Z_{>0},
\qquad \sum_{j=1}^r n_j=m.
\tag{11}
\]

In particular \(r\leq m\).

Indeed, the band measure \(mE_*\nu\) is integer atomic and has total mass \(m\). Pullback gives (11). Its atoms \(u_j\) can be limiting parameter values; they need not be original edge endpoints. This conclusion uses the final integer state measure directly and does not require any exchange of the original signed endpoint coefficients.

## An explicit family in which all radii vary

Take

\[
I=[3,4],\qquad
G(t)=t\,\operatorname{diag}(1,\alpha_2,\ldots,\alpha_K),
\qquad
\frac14\leq\alpha_i\leq\frac13.
\tag{12}
\]

Every radius varies with \(t\). There is no fixed spectator partition function being factored out. Set

\[
U=(3/25,9/50)=(0.12,0.18),
\qquad
E(t)=\frac1{2t}\in[1/8,1/6].
\tag{13}
\]

The full state spectrum in \(U\) consists exactly of the pure-momentum charges \(p=\pm e_1,n=0\). Both have \(h=\bar h=1/(4t)\), so their multiplicity is two.

To verify the exclusion of all other states, in any direction \(i\geq2\) the smallest possible nonzero pure-momentum energy is at least \(3/8\), and the smallest nonzero pure-winding energy is at least \(3/8\). First-direction winding has energy at least \(3/2\). First-direction momentum of absolute value at least two has energy at least \(1/2\). The diagonal quadratic form adds all these nonnegative contributions, and oscillator descendants add an integer of at least one. No other charge or oscillator state can enter (13).

Thus (7) holds with \(m=2\). For every choice of signed collision weights and endpoints satisfying (2), positivity of the final thermal spectral measure forces a positive Narain probability mixture and excludes the isolated vacuum. Under the full positive integer locally finite state requirement, (11) sharpens this to

\[
\mathcal F=\mathcal Z_{G(u)}
\quad\text{or}\quad
\mathcal F=\frac12\bigl(\mathcal Z_{G(u)}+\mathcal Z_{G(v)}\bigr),
\qquad u,v\in[3,4].
\tag{14}
\]

The two parameters may coincide. Formula (14) is a necessary conclusion, not an assertion that every displayed mixture satisfies every desired primary condition. Its unavoidable oscillator chiral states already exclude membership in \(\mathcal T_K\).

**Corollary 1.2.** If \(2a_e\in\mathbb Z\) in (3), the classification (14) follows from the positivity hypothesis of Proposition 1 without separately assuming final integrality or local finiteness.

Indeed, smoothness on the compact interval gives \(\|G(s_e)-G(t_e)\|\leq C|s_e-t_e|\), so (2) implies the summable metric displacement condition of [Integer flux](integer-flux-route.md#application-to-nearby-narain-metrics). The metrics and their straight interpolations lie in a common compact positive set. Proposition 1 has already represented the entire function as the positive Narain mixture (8), so its full state distribution is positive. The integer-flux closure theorem therefore gives locally finite integer state coefficients, and Corollary 1.1 applies with \(m=2\). Its base hypothesis is the positive integer Narain state measure; the base may have additional chiral charges, so no genericity restriction on \(t_0\) is needed here. This invokes the separately proved flux theorem, rather than inferring integrality from ordinary distributional convergence.

This obstruction holds at every fixed integer \(K\geq2\) and does not require a high-gap hypothesis. It concerns collision sums supported on the family (12), or on other curves satisfying (7). The multi-parameter sequence used for the exact row in [Infinite modular correction](infinite-cycle-route.md) has not been shown to satisfy such a band condition and is not excluded by this proposition.

## Accumulation can telescope disjoint endpoint spectra

The preceding theorem uses isolation of a spectral band over the entire compact parameter set. Pairwise disjoint spectra at the sampled endpoints are insufficient.

Let \(C\subset[0,1]\) be the standard ternary Cantor set, and let \((a_e,b_e)\) be the complementary open intervals. Their lengths sum to one: at stage \(n\), \(2^{n-1}\) intervals of length \(3^{-n}\) are removed, and \(\sum_{n\geq1}2^{n-1}3^{-n}=1\). All gap endpoints are rational, each occurs only once, and none is zero or one.

For any \(C^1\) function \(f\),

\[
\sum_e\bigl(f(b_e)-f(a_e)\bigr)
=\sum_e\int_{a_e}^{b_e}f'(t)\,dt
=f(1)-f(0).
\tag{15}
\]

The sum is absolutely convergent, since \(\sum_e|b_e-a_e|=1\) and \(f'\) is bounded. The middle equality uses that the omitted Cantor set has measure zero, which follows from the displayed length sum.

Apply (15) to any smooth compact Narain metric path. On each compact subset of \(\mathbb H^2\), the metric derivative of the partition function is uniformly bounded. Therefore

\[
\mathcal Z_{G(0)}
+\sum_e\bigl(\mathcal Z_{G(b_e)}-\mathcal Z_{G(a_e)}\bigr)
=\mathcal Z_{G(1)}
\tag{16}
\]

is an absolutely normally convergent series of grouped modular functions, with integer weights and summable metric displacements. The identical equation holds for their spectral distributions, by applying (15) to each smooth spectral test function.

The right side of (16) is an actual positive, locally finite integer Narain state spectrum. Thus an infinite list of distinct signed metric endpoints can produce a finite positive metric completion.

This can happen even when nonzero-charge state supports are pairwise disjoint at all sampled metrics. Choose positive real numbers \(\alpha,\beta\) algebraically independent over \(\mathbb Q\), and set

\[
G(t)=(\alpha+\beta t)I_K.
\tag{17}
\]

Such choices exist: one can avoid the countable family of nonzero rational-polynomial zero sets in the positive quadrant. For distinct rational sample times \(t,u\), the two numbers \(r=\alpha+\beta t\), \(s=\alpha+\beta u\) are algebraically independent, since this is an invertible rational linear change of the variables \(\alpha,\beta\).

Suppose a state based on charge \((p,n)\) at \(rI_K\), with oscillator level \(L\in\mathbb Z_{\geq0}\), had the same total dimension as a state based on \((p',n')\) at \(sI_K\), with level \(L'\). Writing

\[
A=|p|^2,\quad B=|n|^2,\quad
A'=|p'|^2,\quad B'=|n'|^2,
\]

the equality would imply

\[
A s+B r^2s-A'r-B'rs^2
+2(L-L')rs=0.
\tag{18}
\]

Algebraic independence and the distinct monomials in (18) force \(A=B=A'=B'=0\) and \(L=L'\). Hence the only shared state dimensions are those of the common zero-charge oscillator sector. In particular all nonzero charge spectra, including their oscillator shifts, are disjoint between distinct sampled metrics.

Nevertheless, (16) remains exact. The endpoint evaluations cannot be read as coefficients of the final measure term by term: their distributions converge through accumulating spectra. Subtracting its right side gives an exact zero series with no repeated metric endpoints and pairwise disjoint nonzero-charge spectra.

There is no conflict with Proposition 1. A positive result in an isolated-band family is allowed to collapse to a metric at a limiting parameter value. The Cantor example proves that such a collapse need not use a finite graph of literal endpoint matches. Its final Narain theory retains oscillator chiral states, so it does not repair the isolated-vacuum construction.

## Scope of the progress

A uniformly isolated spectral band supplies a concrete way to turn final state positivity into a positive measure on a modular construction's parameters. That is substantially stronger than requiring signs of chosen factors, and its hypothesis can be checked against the complete state spectrum. The all-varying curve (12) satisfies it at every \(K\).

The Cantor identity shows why algebraically unrelated endpoints and pairwise support disjointness do not substitute for this uniform isolation. Summable transport controls a distributional limit but permits complete cancellation at accumulating spectral points. The existing exact Virasoro-row completion still requires a separate global positivity analysis; no band identifying its complete parameter distribution is currently available.

## Verification

The isolated-band theorem, explicit energy separation, probability-measure conclusion and integer bound of two limiting metrics were independently derived and accepted during development. A separate reviewer verified the Cantor-gap identity and the algebraically independent endpoint example. Three complete artifact reviews accepted the proofs and scopes; the final review also checked the added half-integer corollary against every metric-transport hypothesis in the independently reviewed integer-flux theorem. The lead read the full main argument and checked its conclusions. No required mathematical correction remains, and this note is frozen.

The review specifically retained the base-on-curve hypothesis, full-state rather than charge-only band, identification of an alternative positive thermal measure by Fourier–Laplace uniqueness, allowance for limiting parameter atoms, and the shared zero-charge oscillator sector in the Cantor example. Math delimiters, whitespace and the two linked work-note paths were checked. The Narain convention is the versioned one cited in the preceding note; all additional statements here have direct proofs.
