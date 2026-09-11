# Scalar cusp asymptotic and absolute integrability

Date: 11 September 2026. This note uses the complete torus spectrum in the [authoritative statement](../input/statement.md). It proves a fixed-central-charge asymptotic for the scalar Fourier mode and converts ordinary absolute scalar action into exponential weighted \(L^1\) conditions. Those conditions replace the pointwise envelopes in the [Jensen endpoint obstruction](theta-source-audit.md#proof-of-the-endpoint-obstruction).

The resulting intermediate corollary excludes nonzero exact scalar annihilators with finite absolute full-scalar action for \(c>13\). The separate [integrable Fourier converse](integrable-scalar-route.md) uses the endpoint equivalence proved here to strengthen the threshold to \(c\geq7\). Neither result excludes physical torus spectra or proves Conjecture C. All asymptotic constants below may depend on the fixed central charge and the individual spectrum. No uniform large-\(c\) estimate, parity assumption, or positive lower bound on twist is used.

## Statement

Fix \(c>1\), a spectrum \(Z\in\mathcal T_c\), and write

\[
a=\frac{c-1}{12}>0,\qquad A_c=2\pi a,\qquad
F(\tau)=\sqrt{\operatorname{Im}\tau}\,|\eta(\tau)|^2Z(\tau,\bar\tau),
\qquad
F_0(y)=\int_{-1/2}^{1/2}F(x+iy)\,dx.
\tag{1}
\]

The function \(F\) is modular invariant. Its scalar mode is positive and obeys

\[
\boxed{
F_0(y)=\frac{y}{\sqrt{2a}}e^{A_c/y}\,[1+O(y)]
\quad(y\downarrow0),\qquad
F_0(y)\sim\sqrt y\,e^{A_cy}
\quad(y\to\infty).
}
\tag{2}
\]

For a measurable complex weight \(\psi\), ordinary absolute scalar action means

\[
\int_0^\infty |\psi(y)|F_0(y)\frac{dy}{y^2}<\infty.
\tag{3}
\]

This is equivalent to local integrability of \(\psi\) on \((0,\infty)\) together with

\[
\boxed{
\int_1^\infty|\psi(y)|y^{-3/2}e^{A_cy}\,dy<\infty,
\qquad
\int_0^1|\psi(y)|y^{-1}e^{A_c/y}\,dy<\infty.
}
\tag{4}
\]

No strict exponential margin is needed in (4). The equivalence is about integrals and does not assert any pointwise decay of \(\psi\).

## Uniform angular vacuum estimate

Let \(\Delta_j=h_j+\bar h_j>0\), \(J_j=h_j-\bar h_j\in\mathbb Z\), and let \(d_j>0\) denote the primary multiplicities. The character formula gives

\[
F(x+iy)=\sqrt y\,e^{A_cy}
\left[
1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y}
+\sum_jd_j e^{-2\pi y\Delta_j}e^{2\pi ixJ_j}
\right].
\tag{5}
\]

The assumed thermal convergence makes this series absolutely and uniformly convergent in \(x\) at every fixed positive height. On any compact height interval it is also uniformly convergent, by using its lower endpoint as a majorant. Termwise scalar integration is therefore valid:

\[
F_0(y)=\sqrt y\,e^{A_cy}
\left[1+e^{-4\pi y}+\sum_{j:J_j=0}d_j e^{-2\pi y\Delta_j}\right]>0.
\tag{6}
\]

In particular, \(F_0\) is continuous. The full function \(F(x+iy)\) need not be real when the spectrum lacks parity; no real-valuedness assumption will enter the estimates.

Fix \(Y_*=\sqrt3/2\). Discreteness, finite multiplicities below every finite dimension, and the absence of an additional vacuum imply a positive dimension gap \(g>0\) whenever the nonvacuum spectrum is nonempty. If it is empty, simply omit its contribution below. With

\[
M(Y)=\sum_jd_j e^{-2\pi Y\Delta_j},
\]

thermal convergence and positivity give

\[
M(Y)\leq M(Y_*)e^{-2\pi g(Y-Y_*)},\qquad Y\geq Y_*.
\tag{7}
\]

It follows from (5), uniformly for every real \(X\), that

\[
|F(X+iY)|\leq C\sqrt Y\,e^{A_cY},
\qquad
F(X+iY)=\sqrt Y\,e^{A_cY}
\left[1+O(e^{-\delta Y})\right],
\tag{8}
\]

where \(Y\geq Y_*\), \(C<\infty\), and one can take \(\delta=2\pi\min(1,g)>0\). For an empty nonvacuum spectrum take \(\delta=2\pi\). The error in the second estimate is an absolute bound on a possibly complex quantity. Formula (6) and the same estimate already prove the large-height asymptotic in (2).

Only the positive dimension gap at this fixed spectrum is used in (7). A uniform twist gap is unnecessary.

## Small-height scalar integral

Take \(0<y\leq1/4\) and split the period into the central arc \(|x|\leq2y\) and its complement.

### Complementary arc

For any modular transformation with lower row \((m,n)\), the transformed height is

\[
Y=\frac{y}{|m(x+iy)+n|^2}
=\frac{y}{(mx+n)^2+m^2y^2}.
\tag{9}
\]

On \(2y<|x|\leq1/2\), every such height is at most \(1/(4y)\):

* If \(|m|\geq2\), the denominator is at least \(4y^2\).
* If \(|m|=1\) and \(n=0\), it exceeds \(5y^2\).
* If \(|m|=1\) and \(n\ne0\), then \(|mx+n|\geq1/2\), so \(Y\leq4y\leq1/(4y)\).
* If \(m=0\), the determinant condition forces \(|n|=1\), so \(Y=y\leq1/(4y)\).

Choose a modular transformation that maps \(x+iy\) into the standard fundamental domain. Its height is at least \(Y_*\), and the preceding upper bound still applies. Modular invariance and (8), using the monotonicity of \(\sqrt Y\,e^{A_cY}\), now give

\[
\left|
\int_{\{2y<|x|\leq1/2\}}F(x+iy)\,dx
\right|
\leq C' y^{-1/2}e^{A_c/(4y)}.
\tag{10}
\]

This estimate controls absolute values, including any lack of parity.

### Central arc

On \(|x|\leq2y\), the exact \(S\) transformation gives

\[
Y=\operatorname{Im}\frac{-1}{x+iy}
=\frac{y}{x^2+y^2}\geq\frac1{5y}.
\tag{11}
\]

For sufficiently small \(y\), this is in the large-height region of (8). Let

\[
I(y)=\int_{-2y}^{2y}
\sqrt{\frac{y}{x^2+y^2}}\,
\exp\!\left(\frac{A_cy}{x^2+y^2}\right)\,dx.
\tag{12}
\]

Uniform angular vacuum dominance then proves

\[
\int_{-2y}^{2y}F(x+iy)\,dx
=I(y)\left[1+O(e^{-\delta/(5y)})\right].
\tag{13}
\]

Indeed, the absolute error is bounded by a constant times \(e^{-\delta/(5y)}I(y)\). The positive main integral permits this relative estimate even though the original integrand may be complex.

Set \(x=y^{3/2}u\). Then

\[
I(y)=y e^{A_c/y}
\int_{-2/\sqrt y}^{2/\sqrt y}
(1+yu^2)^{-1/2}
\exp\!\left(-\frac{A_cu^2}{1+yu^2}\right)\,du.
\tag{14}
\]

On this integration interval \(1+yu^2\leq5\), so the integrand is bounded by \(e^{-A_cu^2/5}\). It converges pointwise to \(e^{-A_cu^2}\), and dominated convergence gives the normalization \(\sqrt{\pi/A_c}=1/\sqrt{2a}\).

For the stated error estimate, write the integrand in (14) as \(b_y(u)\). Whenever \(|u|\leq2/\sqrt y\) and \(0\leq v\leq y\),

\[
|\partial_v b_v(u)|
\leq \left(\frac{u^2}{2}+A_cu^4\right)e^{-A_cu^2/5}.
\tag{15}
\]

Integrating the mean-value estimate between \(v=0\) and \(v=y\), and bounding the omitted Gaussian tail, yields

\[
I(y)=\frac{y}{\sqrt{2a}}e^{A_c/y}[1+O(y)].
\tag{16}
\]

Relative to (16), the complementary arc (10) is \(O(y^{-3/2}e^{-3A_c/(4y)})\), and the error in (13) is exponentially small as well. This proves the small-height statement in (2).

The proof is at fixed \(c\) and fixed spectrum. In particular, it does not claim that the constants controlling (7), (8), or the approach to the asymptotic remain bounded along a sequence \(c\to\infty\).

## Exact integrability equivalence

The positive ratios in (2) approach positive finite constants. Thus, in sufficiently small and sufficiently large height intervals, \(F_0(y)y^{-2}\) is bounded above and below by positive constant multiples of the respective weights in (4). On any remaining compact interval, continuity and (6) bound \(F_0(y)y^{-2}\) above and below by positive constants. These comparisons prove both directions of (3)–(4), including the local integrability condition.

By contrast, the scalar vacuum alone is

\[
F_{\mathrm{vac},0}(y)
=\sqrt y\left(e^{A_cy}+e^{2\pi(a-2)y}\right).
\tag{17}
\]

At small height this is asymptotic to \(2\sqrt y\). Finite absolute action on (17) consequently supplies only \(\int_0^1|\psi(y)|y^{-3/2}dy<\infty\), rather than the second exponential weighted norm in (4). The full scalar asymptotic, including its endpoint lower bound, is essential. An upper bound on \(F_0\) alone would not give the required necessity.

## Weighted integral Jensen theorem

Here is an independent intermediate obstruction that uses (4) directly. Let \(\psi\) be locally integrable and suppose that, for some \(A,B>0\),

\[
M_+=\int_1^\infty|\psi(y)|y^{-3/2}e^{Ay}\,dy<\infty,
\qquad
M_-=\int_0^1|\psi(y)|y^{-1}e^{B/y}\,dy<\infty.
\tag{18}
\]

Define

\[
W(s)=\int_0^\infty\psi(y)y^{s-2}\,dy,\qquad
\Lambda(s)=\pi^{-s}\Gamma(s)\zeta(2s),\qquad
\varphi(s)=\frac{\Lambda(1-s)}{\Lambda(s)}.
\tag{19}
\]

Assume exact scalar Eisenstein annihilation:

\[
W(s)+\varphi(s)W(1-s)=0,
\qquad \operatorname{Re}s=\frac12.
\tag{20}
\]

An almost-everywhere identity on that line suffices. This is the exact scattering convention used in [the integral-functional note](scalar-functional-route.md#compact-height-functional). It is an assumption on the functional, not a property required of a physical spectrum.

**Theorem.** If \(\psi\) is not zero almost everywhere, then (18)–(20) imply

\[
\boxed{AB\leq4\pi^2.}
\tag{21}
\]

No pointwise envelope, smoothness, or derivative bound is required.

### Mellin growth from a weighted norm

For \(s=\sigma+it\), factoring the two finite norms in (18) gives

\[
|W(\sigma+it)|
\leq
M_+\sup_{y\geq1}\left(y^{\sigma-1/2}e^{-Ay}\right)
+M_-\sup_{v\geq1}\left(v^{1-\sigma}e^{-Bv}\right).
\tag{22}
\]

The same estimate with additional powers of \(|\log y|\) proves locally uniform convergence of every Mellin derivative. Hence \(W\) is entire.

For \(p\geq A\), the exact first supremum with exponent \(p\) is \((p/(eA))^p\); similarly the second is \((p/(eB))^p\) when \(p\geq B\). Using \(p=\sigma-1/2\) and \(p=1-\sigma\), respectively, gives

\[
\begin{aligned}
\log|W(\sigma+it)|
&\leq \sigma\log\sigma-\sigma(1+\log A)+O(\log\sigma),
&&\sigma\to+\infty,\\
\log|W(\sigma+it)|
&\leq |\sigma|\log|\sigma|-|\sigma|(1+\log B)+O(\log|\sigma|),
&&\sigma\to-\infty.
\end{aligned}
\tag{23}
\]

The opposite endpoint term is uniformly bounded in each limit. On bounded real-part intervals, (22) bounds \(W\) uniformly in \(t\). The constants can depend on the weight. Using other fixed polynomial factors in (18) would change only the logarithmic error terms.

### Forced zero and Jensen comparison

After clearing meromorphic factors, (20) extends to

\[
\Lambda(s)W(s)+\Lambda(1-s)W(1-s)=0
\tag{24}
\]

on the plane. At a nontrivial zeta zero \(\rho\) of multiplicity \(m\), \(\Lambda(\rho/2)\) has that zero while

\[
\Lambda(1-\rho/2)
=\pi^{-1+\rho/2}\Gamma(1-\rho/2)\zeta(2-\rho)\ne0.
\tag{25}
\]

The last inequality follows from \(\operatorname{Re}(2-\rho)>1\). Thus \(W\) has a zero of multiplicity at least \(m\) at \(1-\rho/2\). At \(s=1\), (24) also forces \(W(0)=0\), so constant annihilation follows automatically.

Mellin uniqueness gives \(W\not\equiv0\) when \(\psi\) is not zero almost everywhere; this can be seen by Fourier uniqueness after the substitution \(y=e^x\) on any vertical line. Choose a real \(s_0\) with \(W(s_0)\ne0\).

The two-term Riemann–von Mangoldt count is

\[
N_\zeta(T)
=\frac{T}{2\pi}\log\frac{T}{2\pi}
-\frac{T}{2\pi}+O(\log T).
\tag{26}
\]

The needed version is supplied, with a stronger error bound, by [Hasanalizade–Shen–Wong, arXiv:2107.06506v1, 14 July 2021, equation (1.1) and Corollary 1.2](https://arxiv.org/pdf/2107.06506v1). Counting both signs of the imaginary part of \(\rho\), and using that the real parts of \(1-\rho/2\) stay in a bounded interval, gives

\[
n_W(R)\geq
\frac{2R}{\pi}(\log R-\log\pi-1)-O(\log R),
\tag{27}
\]

where \(n_W(R)\) counts zeros in \(|s-s_0|\leq R\), including multiplicity. For example, all zeta zeros with \(|\operatorname{Im}\rho|\leq2R-K\) lie in that disk for a fixed sufficiently large \(K\).

Jensen's formula, along radii avoiding boundary zeros, therefore yields

\[
\frac1{2\pi}\int_0^{2\pi}
\log|W(s_0+Re^{i\theta})|\,d\theta
\geq
\frac{2R}{\pi}\log R
-\frac{2R}{\pi}(\log\pi+2)+o(R).
\tag{28}
\]

Here integration of the error in (27) contributes only \(O((\log R)^2)\).

For the upper bound, average (23) with \(\sigma=s_0+R\cos\theta\). The fixed shift \(s_0\), the logarithmic errors, and the bounded-real-part portions contribute \(o(R)\). The elementary identities

\[
\int_0^{\pi/2}\cos\theta\,d\theta=1,\qquad
\int_0^{\pi/2}\cos\theta\log(\cos\theta)\,d\theta=\log2-1
\tag{29}
\]

give

\[
\frac1{2\pi}\int_0^{2\pi}
\log|W(s_0+Re^{i\theta})|\,d\theta
\leq
\frac{2R}{\pi}\log R
+\frac{2R}{\pi}(\log2-2)
-\frac{R}{\pi}\log(AB)+o(R).
\tag{30}
\]

Comparing (28) and (30), dividing by \(R\), and sending \(R\) to infinity proves (21). This comparison needs the linear term in (26), not only its leading \(T\log T\) behavior.

## Intermediate consequence and scope

Apply (21) with the exact rates in (4), namely \(A=B=A_c=2\pi a\). If a nonzero weight has finite absolute action on the full physical scalar mode and satisfies (20), then

\[
(2\pi a)^2\leq4\pi^2,\qquad a\leq1,\qquad c\leq13.
\tag{31}
\]

Thus the weighted-integral Jensen argument excludes such weights for \(c>13\), strictly. It leaves \(c=13\) open and is not asserted to have the optimal threshold. Unlike the previous envelope corollary, it makes no pointwise or Euler-derivative assumption and needs no strict rate margin.

The restriction to full absolute scalar action is essential. Vacuum-only integrability initially gives a Mellin transform only in \(\operatorname{Re}s>1/2\), with a continuous critical-line boundary. Scattering reflection can then give a meromorphic continuation with possible poles at \(s=\rho/2\). The corresponding candidate small-height powers \(y^{1-\rho/2}\) are compatible with that vacuum-only integral because \(\operatorname{Re}\rho<1\). This observation identifies a missing inference in a vacuum-only proof; it does not assert existence of an annihilator realizing those poles.

The theorem concerns measurable height weights with the ordinary absolute action (3) and exact cancellation of every scalar Eisenstein mode. It does not cover conditional summation, regularized or contour-defined actions, or inequalities that retain information about physical overlap coefficients instead of imposing (20). It also does not justify extending an unbounded height functional from a dense packet subspace to all modular \(L^2\) functions. None of those extensions is needed for the obstruction proved here.

## Verification

The fixed-\(c\) scalar asymptotic, modular-image height bound, complex angular error, saddle coefficient and \(O(y)\) refinement were checked independently. A separate reviewer checked the weighted-norm supremum estimates, both Jensen constants and the strict \(c>13\) conclusion. The vacuum-only distinction received an additional independent check.

This note records a broad-class obstruction to one exact-elimination strategy. It does not establish a gap contradiction or a bound on \(G_{\mathrm{torus}}(c)\).
