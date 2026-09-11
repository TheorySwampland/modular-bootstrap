# Rotating Laguerre functional and rapidity localization

Date: 11 September 2026. This note tests explicit analytic families inside the [rotating functional target](rotating-route.md#functional-target). The target remains a vacuum-positive functional that is nonnegative on every allowed integer-spin primary above \((1/12+\varepsilon)c\), for every fixed \(\varepsilon>0\) at sufficiently large \(c\).

The natural single-degree Laguerre family fails even when its odd degree is proportional to \(c\), and compact signed rapidity measures do not repair it. The same obstruction covers a common nonnegative combination of odd Laguerre degrees. An exact geometric resummation also fails, including arbitrary central-charge-dependent displacement and measure choices that are finite at each fixed \(c\).

These are exact sign obstructions to specified families, not an obstruction to the complete rotating functional space. In particular, independently weighted combinations of several odd degrees remain open. No numerical screening is needed for the conclusions below, and no Conjecture C certificate is obtained.

## Exact odd Laguerre basis

Use

\[
a=\frac{c-1}{12}>0,\qquad E=\Delta-a,\qquad
t_\sigma=2\pi(E\cosh u+\sigma J\sinh u).
\tag{1}
\]

The parity-averaged primary kernel from the rotating note is

\[
K_{E,J}(s,u)=\frac12\sum_{\sigma=\pm1}
e^{s/2-e^s t_\sigma}.
\tag{2}
\]

The average is an operation on the functional; it does not assume parity of the spectrum. Exact \(S\) crossing makes its full averaged partition function even in \(s\).

Put \(w=\tanh(s/2)\), so \(e^s=(1+w)/(1-w)\). Multiplication by the even factor \((1-w^2)^{-1/2}\) gives

\[
(1-w^2)^{-1/2}e^{s/2-e^s t}
=\frac{e^{-t}}{1-w}
\exp\!\left(-\frac{2tw}{1-w}\right)
=e^{-t}\sum_{n\geq0}L_n(2t)w^n,
\tag{3}
\]

where

\[
L_n(x)=\sum_{k=0}^n\binom nk\frac{(-x)^k}{k!}.
\]

The last generating identity follows by summing this finite polynomial formula over \(n\). Define

\[
B_n(E,J;u)
=\frac12\sum_{\sigma=\pm1}e^{-t_\sigma}L_n(2t_\sigma).
\tag{4}
\]

Every odd coefficient in (3) annihilates a modular partition function. At a fixed finite maximal degree, the odd \(B_n\) span exactly the same space as the odd normal derivatives in equations (33)–(35) of the rotating note. The change of coordinates and even multiplier are triangular; the coefficient of the highest derivative in the \(n\)-th coefficient is \(2^n/n!\ne0\).

The exact vacuum row is

\[
U_n(u)=B_n(-a,0;u)-2B_n(1-a,1;u)+B_n(2-a,0;u).
\tag{5}
\]

It retains the four null-subtraction rows, rather than replacing the vacuum by one nondegenerate kernel.

For any fixed \(c\), finite odd degree bound \(N\), and finite signed real measures supported in a compact rapidity interval, the corresponding spectral identity is ordinarily convergent. The bound \(|J|<\Delta\) gives an exponential majorant \(C(1+\Delta)^N e^{-2\pi e^{-U}\Delta}\) on \(|u|\leq U\); thermal convergence absorbs the polynomial. This remains valid when \(N=N(c)\) grows, provided it is finite at each fixed \(c\).

## A measure sign forced by large integer spin

The following lemma does not use a special polynomial basis or modular crossing.

**Lemma.** Let \(P\) be a nonzero real polynomial of degree \(N\), with leading coefficient \(p_N\), and let \(\mu\) be a finite signed real measure with compact support. Define

\[
\mathcal L_{P,\mu}(E,J)
=\int_{\mathbb R}\frac12\sum_{\sigma=\pm1}
e^{-t_\sigma}P(t_\sigma)\,d\mu(u).
\tag{6}
\]

Suppose, for some finite lower gap, this is nonnegative on every allowed primary:

\[
\mathcal L_{P,\mu}(E,J)\geq0,
\qquad J\in\mathbb Z,\quad E+a>|J|,
\quad E+a\geq g.
\tag{7}
\]

Let \(\mu_{\mathrm e}\) be the even part of \(\mu\). Then

\[
\boxed{p_N\mu_{\mathrm e}\text{ is a nonnegative measure}.}
\tag{8}
\]

Thus a common polynomial cannot use an arbitrary cancellation between positive and negative rapidity weights while maintaining positivity on the full primary tail.

### Localization away from zero rapidity

Only the even part of the measure acts in (6), so replace \(\mu\) by \(\mu_{\mathrm e}\). Its two sign terms then have equal integrals.

Fix a positive integer \(j\), let \(v\) range over a compact subinterval of \((0,\infty)\), and test the actual integer spin and continuous dimension

\[
J=j,\qquad E=j\coth v,\qquad \Delta=a+j\coth v.
\tag{9}
\]

These states obey \(\Delta>|J|\) and exceed every fixed gap for sufficiently large \(j\), uniformly on that interval. The exact hyperbolic identity

\[
2\pi(E\cosh u-J\sinh u)
=\lambda_j(v)\cosh(u-v),\qquad
\lambda_j(v)=\frac{2\pi j}{\sinh v}
\tag{10}
\]

turns the primary action into a localized Laplace transform:

\[
G_j(v):=\mathcal L_{P,\mu}(j\coth v,j)
=\int e^{-\lambda_j(v)\cosh(u-v)}
P(\lambda_j(v)\cosh(u-v))\,d\mu(u).
\tag{11}
\]

For every nonnegative \(\phi\in C_c^\infty((0,\infty))\), positivity gives

\[
\int \phi(v)\,
\frac{e^{\lambda_j(v)}\lambda_j(v)^{1/2-N}}{\sqrt{2\pi}}
G_j(v)\,dv\geq0.
\tag{12}
\]

The kernel in this integral is a Gaussian approximate identity in the center \(v\). More precisely,

\[
\begin{aligned}
T_j\phi(u)
:={}&\int\phi(v)\sqrt{\frac{\lambda_j(v)}{2\pi}}\,
e^{-\lambda_j(v)(\cosh(u-v)-1)}
\frac{P(\lambda_j(v)\cosh(u-v))}{\lambda_j(v)^N}\,dv\\
&\longrightarrow p_N\phi(u)
\end{aligned}
\tag{13}
\]

uniformly for \(u\) in any fixed compact set.

To justify this for measures, rather than only densities, choose a compact positive interval containing the support of \(\phi\) in its interior. There \(\lambda_j(v)\) is a smooth positive multiple of \(j\), bounded above and below by fixed multiples of \(j\). Near \(u=v\), use

\[
\cosh(u-v)-1=\frac{(u-v)^2}{2}+O((u-v)^4),
\qquad
\frac{P(\lambda\cosh(u-v))}{\lambda^N}
=p_N\cosh(u-v)^N+O(\lambda^{-1}).
\]

On \(|u-v|\leq j^{-2/5}\), rescaling by \(\sqrt{\lambda_j(u)}\) gives a Gaussian of total mass one, with uniformly vanishing error. On the complement, the exponential is \(O(e^{-c j^{1/5}})\) times a fixed polynomial in \(j\). Outside a slightly larger positive interval it has a uniform exponential bound as well. These estimates prove (13), including at atoms or singular parts of the rapidity measure.

Finite total variation and (13) allow the limit in (12), giving

\[
p_N\int\phi(u)\,d\mu(u)\geq0.
\tag{14}
\]

Thus \(p_N\mu\) is nonnegative on the positive half-line, and evenness gives the same result on the negative half-line.

### An atom at zero rapidity

The preceding test leaves only \(\mu(\{0\})\). At the allowed scalar test \(J=0\), dominated convergence gives

\[
e^{2\pi E}(2\pi E)^{-N}\mathcal L_{P,\mu}(E,0)
\longrightarrow p_N\mu(\{0\})
\qquad(E\to\infty).
\tag{15}
\]

Indeed the normalized exponential is \(e^{-2\pi E(\cosh u-1)}\), and the normalized polynomial is uniformly bounded on the compact rapidity support. Their product tends to \(p_N\) at zero and to zero elsewhere. Equation (7) makes the limit nonnegative. This completes the proof of (8).

The order of limits is important: fix \(c\), the finite degree and the measure, then send the tested primary dimension and spin to infinity. Universal primary positivity requires these tests even when the degree or coefficient size grows very rapidly with \(c\). No estimate uniform in degree is being inferred from the approximate identity.

## Failure of a common positive odd-Laguerre combination

Choose any finite odd maximal degree \(N\), and set

\[
P(t)=\sum_{\substack{1\leq n\leq N\\n\ \mathrm{odd}}}
\alpha_nL_n(2t),\qquad
\alpha_n\geq0,\qquad \sum_n\alpha_n>0.
\tag{16}
\]

Allow an arbitrary compact signed rapidity measure \(\mu\). This includes a single odd Laguerre degree, every finite positive geometric truncation, and choices with \(N(c)\) proportional to \(c\). The coefficients and measure may depend arbitrarily on \(c\), while remaining finite at that \(c\).

The leading coefficient of \(P\) is negative, because its maximal nonzero degree is odd. The localization lemma therefore forces

\[
\mu_{\mathrm e}\leq0
\tag{17}
\]

whenever the primary action is nonnegative throughout the required domain.

For \(a\geq2\), the exact vacuum row of every summand in (16) is strictly positive at every real rapidity. Here is a direct sign proof. Write

\[
H_n(x)=e^xL_n(-2x)
=e^x\sum_{k=0}^n\binom nk\frac{(2x)^k}{k!},
\quad
x_0=2\pi a\cosh u,\quad
d_\pm=2\pi e^{\pm u}.
\]

For \(x\geq0\), \(H_n''(x)>0\). The four-term row (5) is exactly

\[
\begin{aligned}
U_n(u)
&=H_n(x_0)-H_n(x_0-d_+)-H_n(x_0-d_-)
+H_n(x_0-d_+-d_-)\\
&=\int_0^{d_+}\int_0^{d_-}
H_n''(x_0-v-w)\,dv\,dw>0,
\end{aligned}
\tag{18}
\]

because the smallest argument is \(2\pi(a-2)\cosh u\geq0\). Combining (17) with (18) proves

\[
\boxed{
c\geq25,\quad \mathcal L_{P,\mu}\geq0
\text{ on the full primary domain}
\quad\Longrightarrow\quad
\mathcal L_{P,\mu}^{\mathrm{vac}}\leq0.
}
\tag{19}
\]

If the even measure is nonzero, the vacuum action is strictly negative. If its even part vanishes, the functional acts as zero. Thus no family (16) supplies a certificate, at any proposed finite gap, for \(c\geq25\).

This conclusion is exact for every finite \(N(c)\). It is not based on retaining only the leading term of a large-\(c\) vacuum expansion; all four vacuum shifts were used in (18).

The common-measure hypothesis is substantial. General measures depending independently on the odd degree, as in the original rotating target, do not reduce to (6). Nor does (19) cover a common polynomial with both positive and negative odd-Laguerre coefficients. Those sign choices are already essential in familiar thermal combinations and must be retained in a more general attempt.

## Exact geometric resummation

There is also a convergent analytic resummation whose signs can be decided without truncating the derivative order. For \(0<z<1\), put

\[
s=\log\frac{1+z}{1-z}>0,\qquad q=e^s>1.
\]

Taking the odd part of (3) gives

\[
\sum_{\substack{n\geq1\\n\ \mathrm{odd}}}
z^n e^{-t}L_n(2t)
=\frac{
q^{1/2}e^{-qt}-q^{-1/2}e^{-t/q}
}{2\sqrt{1-z^2}}.
\tag{20}
\]

After rapidity averaging, the numerator is exactly the finite evaluation difference \(F_{\mathrm{sym}}(s,u)-F_{\mathrm{sym}}(-s,u)\). Defining the functional by these evaluations makes its action on every physical partition function ordinarily convergent. No interchange of an infinite degree sum with the spectrum is required.

Absorb the positive factor in (20) into a compact signed measure, replace it by its even part, and consider

\[
\mathcal D_{q,\mu}(E,J)
=\int\left[
q^{1/2}e^{-2\pi q(E\cosh u-J\sinh u)}
-q^{-1/2}e^{-2\pi q^{-1}(E\cosh u-J\sinh u)}
\right]d\mu(u).
\tag{21}
\]

Suppose this is nonnegative on all allowed primaries above a finite gap. Use the same integer-spin tests (9), now with

\[
\lambda_j(v)=\frac{2\pi q^{-1}j}{\sinh v}.
\]

Multiply by \(e^{\lambda_j(v)}\sqrt{\lambda_j(v)/(2\pi)}\) and integrate against a nonnegative test function supported in a compact positive interval. The slow term converges to

\[
-q^{-1/2}\int\phi\,d\mu.
\]

The fast term is uniformly exponentially small: its normalized exponent is

\[
-\lambda_j(v)\bigl(q^2\cosh(u-v)-1\bigr)
\leq-(q^2-1)\lambda_j(v).
\tag{22}
\]

The same approximate-identity argument therefore forces \(\mu\leq0\) off zero. At zero, the scalar test gives

\[
e^{2\pi q^{-1}E}\mathcal D_{q,\mu}(E,0)
\longrightarrow-q^{-1/2}\mu(\{0\}),
\tag{23}
\]

by dominated convergence. Thus \(\mu\leq0\) as a measure, including its possible atom at zero.

The exact vacuum is

\[
V(s,u)=e^{s/2+2\pi a e^s\cosh u}
\prod_{\sigma=\pm1}(1-e^{-2\pi e^{s+\sigma u}}).
\tag{24}
\]

For every \(a>0\), its logarithmic derivative is positive:

\[
\partial_s\log V(s,u)
=\frac12+2\pi a e^s\cosh u
+\sum_{\sigma=\pm1}
\frac{2\pi e^{s+\sigma u}}{e^{2\pi e^{s+\sigma u}}-1}>0.
\tag{25}
\]

Hence \(V(s,u)-V(-s,u)>0\), while the measure forced by primary positivity is nonpositive. It follows that

\[
\boxed{
c>1,\quad \mathcal D_{q,\mu}\geq0
\text{ on the full primary domain}
\quad\Longrightarrow\quad
\mathcal D_{q,\mu}^{\mathrm{vac}}\leq0.
}
\tag{26}
\]

The inequality is strict for a nonzero even measure. Negative \(z\) merely reverses the overall orientation of the odd series and is included by changing the measure's sign; \(z=0\) gives zero.

This is a single-displacement result. The displacement and measure can depend on \(c\), with \(q(c)>1\) finite and the measure compact and finite at each fixed \(c\). Approaching \(q=1\) or allowing \(q\to\infty\) along the central-charge sequence does not evade the proof, since the tail test is performed separately at each \(c\). An independently weighted mixture of different displacements is not covered.

## What the failed family requires next

The odd Laguerre basis is a concrete analytic reformulation of the full rotating derivative target. Its simplest orthogonal modes and positive coefficient combinations have now been tested through the exact vacuum and the unbounded integer-spin tail, including degrees proportional to \(c\). Their failure is caused by localization of the rapidity measure, not by a finite spin truncation or an inference from the free-energy approximation.

A subsequent certificate attempt must retain cancellations between odd degrees with opposite Laguerre signs, allow their rapidity measures to differ, or combine displacements in a way not reduced to (21). The present proof does not decide whether any such combination has a positive vacuum row and globally nonnegative primary action at a gap \((1/12+\varepsilon)c\).

In particular, the positive continuous \(S\)-vacuum density cannot silently replace these integer-spin tests: its spin variable is real and continuous, and its support extends below any positive shifted gap. Neither its positivity nor the rotating wedge estimate supplies the missing certificate.

## Verification

The odd Laguerre change of basis, common-polynomial localization, and exact four-shift vacuum sign were derived independently. A separate reviewer checked the geometric-resummation normalization, integer-spin tests, uniform approximate identity for finite measures, the atom at zero, the exponentially small fast term and the exact vacuum monotonicity.

The tests keep \(J\) integer while varying the continuous dimension. The high-energy limit is taken after fixing each finite-degree functional or finite displacement. Thus the conclusions apply to the specified central-charge-dependent families without assuming parity, a uniform twist gap, bounded coefficients or a finite primary spectrum.
