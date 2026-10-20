# The actual coupled Padé potential

The two actual zero measures in the Padé construction have a unique limiting pair. The spectral denominator zeros are the balayage of the target interpolation zeros onto the positive half-line; the target zeros are a fixed mixture of the arcsine law and the reverse balayage. Both statements follow from exact finite-degree formulas and the accepted norm comparison for the complete discrete resolvent.

This determines the actual normalized denominator potential off the spectral half-line, rather than bounding it by an endpoint reference. It also determines the exact endpoint Padé error exponent. For the original unit-atom source and \(m=\lfloor .227a\rfloor\), the actual derivative quotient has a limiting rate \(R_{\mathrm{act}}\) with

$$
\boxed{
7.51716<R_{\mathrm{act}}<7.519653
<4\pi\sqrt{.36}.
}
\tag{1}
$$

The strict upper margin exceeds \(0.02016\). This is an improvement of [the preceding Bernstein–Szegő bound](pade-szego-rate.md). The already controlled angular span and shrinking radial neighborhood inherit the upper bound through the same source-error interface. The full inverse estimate and the signed radial middle interval remain open.

The [entry](../ENTRY.md) was read in full. The source is the original \(\nu^{\mathrm P}\), or its module augmentation \(\nu^{\mathrm B}\), with its unit scalar atom. No modified large-multiplicity source is used here. The companion [paired radial evolution](radial-paired-evolution.md) retains the entire wave and isolates the additional coefficient that still requires an estimate.

## Statement

Put

$$
\begin{gathered}
F=[-1,1],\qquad E=[p_0,\infty),\qquad p_0=\frac{21}{5},\\
\ell=2m+1,\qquad
\tau_a=\frac1\ell\sum_{j=1}^{\ell}\delta_{x_{j,a}},
\qquad
\nu_a=\frac1m\sum_{j=1}^{m}\delta_{p_{j,a}} .
\end{gathered}
\tag{2}
$$

Here \(x_{j,a}\) are the actual zeros of \(Q_{m,a}F_a-A_{m,a}\), and \(p_{j,a}\) are the actual zeros of \(Q_{m,a}\). The notation \(p_{j,a}\) in this note denotes Padé denominator zeros, not the infinite Bessel spectral nodes. All the former lie strictly above \(p_0\).

Define two probability-preserving balayage operators by their point kernels:

$$
\begin{aligned}
d(\mathcal B_E\delta_x)(p)
&=\frac{\sqrt{p_0-x}}
{\pi(p-x)\sqrt{p-p_0}}\,dp,
&&x\in F,\quad p>p_0,\\
d(\mathcal B_F\delta_p)(x)
&=\frac{\sqrt{p^2-1}}
{\pi(p-x)\sqrt{1-x^2}}\,dx,
&&p\in E,\quad -1<x<1.
\end{aligned}
\tag{3}
$$

Let \(\omega_F(dx)=dx/(\pi\sqrt{1-x^2})\) be the arcsine probability measure. For \(m/a\to\lambda>0\) in the degree range of the varying-denominator theorem in [resolvent-sampling.md](resolvent-sampling.md), the actual zero measures converge weakly:

$$
\boxed{
\tau_a\longrightarrow\tau,\qquad
\nu_a\longrightarrow\nu=\mathcal B_E\tau,
\qquad
\tau=\frac34\omega_F+\frac14\mathcal B_F\nu .
}
\tag{4}
$$

The spectral measures \(\nu_a\) are tight on the ordinary half-line. The unique solution is the positive series

$$
\boxed{
\tau=\frac34\sum_{k=0}^{\infty}
4^{-k}(\mathcal B_F\mathcal B_E)^k\omega_F .
}
\tag{5}
$$

The series converges in total variation, and its tail after \(k=N\) has mass \(4^{-N-1}\). The empirical measures in (4) converge weakly; no total-variation convergence of discrete empirical measures to the continuous limit is asserted.

Set \(A(z)=\sqrt{p_0-z}\), with positive real part off \(E\), and \(b(x)=\sqrt{p_0-x}\). Uniformly on compact subsets of \(\mathbb C\setminus E\),

$$
\boxed{
\frac1a\log\frac{Q_{m,a}(z)}{Q_{m,a}(0)}
\longrightarrow
2\lambda\int_F
\log\frac{A(z)+b(x)}{\sqrt{p_0}+b(x)}\,d\tau(x).
}
\tag{6}
$$

The analytic logarithm is zero at \(z=0\). In particular,

$$
\boxed{
\frac1a\frac{Q_{m,a}'(z)}{Q_{m,a}(z)}
\longrightarrow
-\lambda\int_F
\frac{d\tau(x)}{A(z)[A(z)+b(x)]}.
}
\tag{7}
$$

These are actual coupled potentials. They do not give microscopic signed asymptotics on \(E\).

## Exact continuous constrained norm

Suppress the charge indices temporarily. Let

$$
W(p)=\prod_{j=1}^{2m+1}(p-x_j),\qquad
b_j=\sqrt{p_0-x_j},\qquad
S=\sum_j b_j,
\qquad -1<x_j<1.
\tag{8}
$$

For a real \(\xi<p_0\), introduce the constrained norms

$$
\begin{aligned}
\mathcal K_a(\xi)
&=\min_{\substack{\deg P\le m\\P(\xi)=1}}
\int\frac{|P(p)|^2}{(p-\xi)W(p)}\,d\mu_a(p),\\
\mathcal K_{\mathrm c}(\xi)
&=\min_{\substack{\deg P\le m\\P(\xi)=1}}
\int_{p_0}^{\infty}
\frac{|P(p)|^2}{(p-\xi)W(p)\sqrt{p-p_0}}\,dp .
\end{aligned}
\tag{9}
$$

For the actual \(W=W_{m,a}\), the accepted varying-denominator sampling theorem applies to \((p-\xi)W(p)\), uniformly for \(\xi\) in every fixed compact subset of \((-\infty,1]\). Taking the minima preserves its two-sided inequality:

$$
c\,a\,\mathcal K_{\mathrm c}(\xi)
\le \mathcal K_a(\xi)
\le C\,a\,\mathcal K_{\mathrm c}(\xi).
\tag{10}
$$

This comparison is for the actual infinite discrete measure and all admissible coefficient vectors. No approximation of its nodes is made.

The continuous minimum can be computed exactly. Put

$$
\mathcal P(u)=\prod_j(u+i b_j),\qquad
Q_{\mathrm c}(p)
=\frac{\mathcal P(\sqrt{p-p_0})+
\mathcal P(-\sqrt{p-p_0})}{2iS}.
\tag{11}
$$

The numerator is an even polynomial in \(u=\sqrt{p-p_0}\), with leading term \(2iS u^{2m}\). Hence \(Q_{\mathrm c}\) is a real monic degree-\(m\) polynomial in \(p\). On the real \(u\)-axis, writing \(\mathcal P^*(u)=\prod_j(u-i b_j)\), one has

$$
\frac{Q_{\mathrm c}(p_0+u^2)}{W(p_0+u^2)}
=\frac1{2iS}
\left[\frac1{\mathcal P^*(u)}-\frac1{\mathcal P(u)}\right].
\tag{12}
$$

Multiplication by a polynomial in \(u^2\) of degree at most \(m-1\) leaves decay at least \(u^{-3}\). Closing the two terms in their pole-free half-planes proves that \(Q_{\mathrm c}\) is orthogonal to every polynomial of degree at most \(m-1\) for \(dp/(W(p)\sqrt{p-p_0})\). Therefore \(Q_{\mathrm c}(p)/Q_{\mathrm c}(\xi)\) is the minimizer in (9), by the same constrained-variation argument as for the actual Padé square.

Write

$$
A=\sqrt{p_0-\xi},\qquad
\Pi_+(\xi)=\prod_j(A+b_j),\qquad
\Pi_-(\xi)=\prod_j(A-b_j),\qquad
r(\xi)=\frac{\Pi_-(\xi)}{\Pi_+(\xi)} .
\tag{13}
$$

Then \(|r(\xi)|<1\), and substitution of \(u=iA\) in (11) gives

$$
Q_{\mathrm c}(\xi)
=\frac{(-1)^m}{2S}\,[\Pi_+(\xi)-\Pi_-(\xi)] .
\tag{14}
$$

The same contour calculation, now including the pole at \(u=iA\) or \(u=-iA\), gives

$$
\int_{p_0}^{\infty}
\frac{Q_{\mathrm c}(p)}
{(p-\xi)W(p)\sqrt{p-p_0}}\,dp
=\frac{(-1)^m\pi}{S A\Pi_+(\xi)} .
\tag{15}
$$

Orthogonality replaces one factor \(Q_{\mathrm c}(p)\) in the quadratic integral by \(Q_{\mathrm c}(\xi)\). Consequently

$$
\boxed{
\mathcal K_{\mathrm c}(\xi)
=\frac{2\pi}
{A\,\Pi_+(\xi)^2[1-r(\xi)]}.
}
\tag{16}
$$

This identity holds for every real \(\xi<p_0\); only the use of (10) here is restricted to compact subsets of \((-\infty,1]\).

## From the actual target zero to the actual denominator

For the actual \(Q,W\), define the positive integral

$$
I_a(\xi)=
\int\frac{Q_{m,a}(p)^2}{(p-\xi)W_{m,a}(p)}\,d\mu_a(p).
\tag{17}
$$

Actual orthogonality gives \(\mathcal K_a(\xi)=I_a(\xi)/Q_{m,a}(\xi)^2\). For real \(\xi,\eta\) in any fixed compact set below \(p_0\), the ratio \(I_a(\xi)/I_a(\eta)\) is bounded above and below by fixed positive constants: compare the positive factors \((p-\eta)/(p-\xi)\) before integrating.

On a fixed compact subset of \((-\infty,1]\), \(A\) and all \(b_j\) are bounded above and below, and \(|r(\xi)|\le q_K^{2m+1}\) for some \(q_K<1\). Combining (10), (16), and (17) therefore yields the finite-\(a\) identity with bounded error

$$
\boxed{
\log\left|
\frac{Q_{m,a}(\xi)}{Q_{m,a}(\eta)}
\right|
=\sum_{j=1}^{2m+1}
\log\frac{\sqrt{p_0-\xi}+\sqrt{p_0-x_{j,a}}}
{\sqrt{p_0-\eta}+\sqrt{p_0-x_{j,a}}}
+O_K(1).
}
\tag{18}
$$

The constant is uniform over the actual \(W\). This is the main forward estimate: it links the actual denominator to the actual target zeros at finite degree.

Every sequence has a subsequence with \(\tau_a\to\tau_*\), since the target interval is compact. Define

$$
H_a(z)=\frac1m\log\frac{Q_{m,a}(z)}{Q_{m,a}(0)}
=\frac1m\sum_j\log(1-z/p_{j,a}) .
\tag{19}
$$

The last representation makes this a locally bounded analytic family on \(\mathbb C\setminus E\), uniformly over all possible \(p_{j,a}>p_0\). Equation (18) identifies every locally uniform subsequential limit on the real interval \(F\), and hence throughout that analytic domain:

$$
H_a(z)\longrightarrow
2\int_F
\log\frac{A(z)+b(x)}{\sqrt{p_0}+b(x)}
\,d\tau_*(x).
\tag{20}
$$

Its negative derivative on the real side is the Stieltjes transform of \(\mathcal B_E\tau_*\). Indeed direct integration in (3), with \(p=p_0+u^2\), gives

$$
\int_E\frac{d(\mathcal B_E\delta_x)(p)}{p-\xi}
=\frac1{A(\xi)[A(\xi)+b(x)]}.
\tag{21}
$$

Stieltjes-transform convergence thus identifies every subsequential spectral limit with \(\mathcal B_E\tau_*\). The latter has mass one, so no mass escapes to infinity. One can see tightness directly by evaluating the transforms at \(\xi=-L\): the integral of \(L/(L+p)\) tends to one as \(L\to\infty\), uniformly after taking the charge limit. This proves the first relation in (4), without invoking a general varying-weight zero theorem.

## From the actual denominator to the actual target zero

The actual target orthogonality weight is

$$
\omega_a(x)=\frac{\rho_a(x)I_a(x)}{|Q_{m,a}(x)|},
\qquad -1\le x\le1.
\tag{22}
$$

The finite exceptional factor obeys a uniform logarithmic-derivative bound, and \(0<I_a'/I_a\le(p_0-x)^{-1}\). Hence, with a fixed constant \(C_1\),

$$
\left|
\frac{d}{dx}\log[\rho_a(x)I_a(x)]
\right|\le C_1 .
\tag{23}
$$

There are uniformly enough actual denominator roots in a bounded interval to absorb this fixed error by removing finitely many roots. Here is a consequence of the forward estimate that supplies this fact without a reference-root comparison. Differentiating the locally uniform limit (20) at zero gives, along every subsequence,

$$
\liminf_{a\to\infty}\frac1m\sum_j\frac1{p_{j,a}}
\ge c_*:=
\frac1{\sqrt{p_0}[\sqrt{p_0}+\sqrt{p_0+1}]}>0.
\tag{24}
$$

For sufficiently large \(a\), the mean is at least \(c_*/2\). With \(P_*=4/c_*\), at least \((p_0c_*/4)m\) of the roots lie below \(P_*\): otherwise the mean would be smaller than \(c_*/2\), using \(p_{j,a}\ge p_0\).

Choose fixed integers

$$
M_-\ge C_1(P_*+1),\qquad
M_+\ge C_1(p_0+1).
\tag{25}
$$

Delete \(M_-\) roots with \(p_{j,a}\le P_*\) from \(Q_{m,a}\), obtaining \(Q_-\), and form \(Q_+\) by appending \(M_+\) copies of \(p_0\) to its root list. On \(F\), use the positive reciprocal-polynomial weights \(v_\pm=1/|Q_\pm|\). Equation (23) shows that \(\omega_a/v_-\) and \(v_+/\omega_a\) are increasing. Indeed each deleted root contributes at least \(1/(P_*+1)\) to \((\log|Q|^{-1})'\), while each appended root contributes at least \(1/(p_0+1)\).

Monotone-weight zero comparison therefore brackets every degree-\(\ell\) actual target zero between the corresponding zeros for \(v_-(x)\,dx\) and \(v_+(x)\,dx\). Both comparison denominators have degree \(m+O(1)\), and differ from the actual root list by only \(O(1)\) entries.

For any such denominator with roots \(s_1,\ldots,s_d\ge p_0\), define

$$
q_j=s_j-\sqrt{s_j^2-1},\qquad
h(z)=\prod_{j=1}^d(1-q_jz).
\tag{26}
$$

The degree-\(n\) orthogonal polynomial for
\(dx/[\prod_j(s_j-x)\sqrt{1-x^2}]\), whenever \(n>d\), is proportional to

$$
\operatorname{Re}\!\left[e^{in\theta}h(e^{-i\theta})\right],
\qquad x=\cos\theta .
\tag{27}
$$

The Fourier proof is exactly the elementary calculation in [pade-szego-rate.md](pade-szego-rate.md), now with possibly different \(q_j\). Its strictly increasing phase has derivative

$$
\phi'(\theta)=n-\frac d2+
\frac12\sum_{j=1}^d
\frac{\sqrt{s_j^2-1}}{s_j-\cos\theta}.
\tag{28}
$$

Thus its zero counting function differs by \(O(1)\) from the probability mixture consisting of \(n-d/2\) copies of the arcsine law and half a copy of \(\mathcal B_F\delta_{s_j}\) for each root, divided by \(n\).

Changing the arcsine factor to Lebesgue measure changes this count by at most another fixed amount. To see this, bracket the Lebesgue weight between the zero sets for its arcsine weight multiplied by \(1-x\) and by \(1+x\), using the increasing ratio \(\sqrt{(1+x)/(1-x)}\). Each is a one-factor Christoffel transform, so its zeros interlace the degree-\((\ell+1)\) arcsine-weight polynomial. This is the same explicit interlacing argument as in the preceding note.

The addition or deletion of the fixed number of poles in (25) changes each normalized cumulative distribution by \(O(1/\ell)\). Consequently the actual empirical distribution satisfies

$$
\boxed{
\sup_{x\in F}
\left|
\tau_a([-1,x])
-\left[
\left(1-\frac{m}{2\ell}\right)\omega_F
+\frac{m}{2\ell}\mathcal B_F\nu_a
\right]([-1,x])
\right|
\le\frac C\ell .
}
\tag{29}
$$

Every constant here is independent of \(a,m\). Taking a subsequential limit proves
\(\tau_*=\tfrac34\omega_F+\tfrac14\mathcal B_F\nu_*\).

## Unique coupled limit

Combining the two preceding sections gives, for every subsequential limit,

$$
\tau_*=\frac34\omega_F+
\frac14\mathcal T\tau_*,
\qquad
\mathcal T=\mathcal B_F\mathcal B_E .
\tag{30}
$$

The positive operator \(\mathcal T\) preserves probability and has norm at most one on signed measures in total variation. The affine map in (30) is therefore a contraction with factor \(1/4\). Its unique fixed point is (5). Every subsequence has the same limit, proving (4), (6), and (7).

For an explicit integral interpretation, the two balayage kernels admit probability parametrizations

$$
\begin{aligned}
p&=p_0+(p_0-x)\tan^2u,
&&u\ \text{uniform on }[0,\pi/2],\\
y&=\frac{p\cos\theta+1}{p+\cos\theta},
&&\theta\ \text{uniform on }[0,\pi].
\end{aligned}
\tag{31}
$$

The first follows directly from (3). For the second, the substitution gives
\(\tan(\phi/2)=\sqrt{(p-1)/(p+1)}\tan(\theta/2)\) with \(y=\cos\phi\), which is the Poisson density in (3).

Equation (5), together with (31), is an explicit positive representation with a geometric remainder. It can be used to bound any continuous target potential without replacing the actual coupled system by an arbitrary reference measure.

## Exact endpoint error exponent

At \(\xi=-p_0\), \(A=\sqrt{2p_0}\) exceeds every \(b_j\). Hence \(0<r(\xi)<1\) and

$$
|W(\xi)|\mathcal K_{\mathrm c}(\xi)
=\frac{2\pi}{A}\frac{r(\xi)}{1-r(\xi)},
\qquad
r(\xi)=\exp\!\left[-\sum_jG(x_{j,a})\right],
\tag{32}
$$

where

$$
G(x)=\log
\frac{\sqrt{2p_0}+\sqrt{p_0-x}}
{\sqrt{2p_0}-\sqrt{p_0-x}},
\qquad
g_{\mathrm{act}}=\int_F G\,d\tau .
\tag{33}
$$

The exact actual Padé square is
\(\varepsilon_a=|W(-p_0)|\mathcal K_a(-p_0)\). Applying both sides of (10), rather than only a trial-polynomial upper bound, gives

$$
\boxed{
\lim_{a\to\infty}\frac1a\log\varepsilon_a
=-2\lambda g_{\mathrm{act}}.
}
\tag{34}
$$

The factor \(a\) and the fixed comparison constants have zero exponential rate. Weak convergence in (4) applies to the continuous function \(G\), and \(r\) is exponentially small.

The complete original signed source asymptotic in [frobenius-transport.md](frobenius-transport.md), with the degree extension in [pade-error-rate.md](pade-error-rate.md), is

$$
e^{4\pi\beta a}\langle\dot G,h^{\mathrm P}\rangle
=-\varepsilon_a e^{R_0a+o(a)}
+O(e^{6.67a+o(a)}),
\qquad
R_0=4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}].
\tag{35}
$$

The original unit atom, full signed MWK remainder, and all spins are part of this identity; the retained low block has a smaller rate. The corresponding module augmentation has the same first-derivative raw residual and replacement rate below \(6.68\). Both error rates are below the lower bound in (1). Using the matching actual derivative energy therefore proves

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log\frac{|\langle\dot G,h^\bullet\rangle|}
{\sqrt{Q_{\beta a}(\dot G)}}
=R_{\mathrm{act}}
:=R_0-2(.227)g_{\mathrm{act}},
\qquad \bullet\in\{\mathrm P,\mathrm B\}.
}
\tag{36}
$$

The same error estimate improves the already proved upper bounds for the large angular span, its small-spectral-block projection, and the shrinking radial neighborhood in the last section of [pade-szego-rate.md](pade-szego-rate.md), by replacing \(R_{\mathrm{Sz}}\) with \(R_{\mathrm{act}}\). Fixed positive radial intervals still require their separate Taylor-remainder recipe. No exact-rate assertion for the modified large-scalar source follows from (35).

## A positive numerical bound

Define

$$
G_{\mathrm{arc}}=\int_FG\,d\omega_F,\qquad
\mathcal H(p)=\int_FG\,d(\mathcal B_F\delta_p).
\tag{37}
$$

The function \(G\) decreases strictly. In (31), \(y\) decreases as \(p\) increases, so \(\mathcal H(p)\) increases strictly to \(G_{\mathrm{arc}}\). Likewise, for every \(x\le1\), the first parametrization in (31) is at least
\(p_0+(p_0-1)\tan^2u\). Applying (4) gives the bounds

$$
\boxed{
\frac34G_{\mathrm{arc}}
+\frac14\frac2\pi\int_0^{\pi/2}
\mathcal H\!\left(p_0+(p_0-1)\tan^2u\right)\,du
\le g_{\mathrm{act}}\le G_{\mathrm{arc}} .
}
\tag{38}
$$

The lower bound is strictly stronger than the preceding comparison
\(\tfrac34G_{\mathrm{arc}}+\tfrac14\mathcal H(p_0)\).

The new certificate [pade-coupled-bound.py](pade-coupled-bound.py) evaluates a lower Darboux sum for the increasing \(u\)-integrand in (38), using \(256\) equal subintervals. Each \(\mathcal H(p)\) is evaluated by \(512\) midpoint nodes in its uniform-\(\theta\) representation. All operations use 96-bit Arb balls.

The required midpoint error bounds are elementary. The previous note gives
\(|\partial_\theta^2G(\cos\theta)|\le1\). For \(p\ge p_0\), writing \(c=\cos\theta\) and \(Y=(pc+1)/(p+c)\), one has

$$
|Y_\theta|\le\frac{13}{8},\qquad
|Y_{\theta\theta}|\le\frac{169}{64},
\qquad
|\partial_\theta^2G(Y)|<3.
\tag{39}
$$

Indeed \(Y_c=(p^2-1)/(p+c)^2\le13/8\) and
\(|Y_{cc}|\le65/64\); combine these with
\(|G'|\le3/5\), \(|G''|\le3/10\). Thus the averaged midpoint errors are at most \(\pi^2/(24N^2)\) and \(\pi^2/(8N^2)\), respectively, with \(N=512\). No numerical error estimate is required for the outer lower Darboux inequality.

The outward calculation proves

$$
\begin{gathered}
g_{\mathrm{act}}>1.7675393466976,\qquad
g_{\mathrm{act}}<1.7730179969806,\\
R_{\mathrm{act}}<7.5196522208378<7.519653,\\
R_{\mathrm{act}}>7.5171649136093>7.51716,\qquad
4\pi\sqrt\beta-R_{\mathrm{act}}>0.02016 .
\end{gathered}
\tag{40}
$$

Only this new constant computation was run. The root-limit proof is analytic and uses the already established discrete norm comparison.

## Remaining signed estimate

Equation (7) now supplies the actual \(Q'/aQ\) term on every fixed off-spectrum contour in the paired phase equation of [radial-signed-phase.md](radial-signed-phase.md). The independent signed source factor in that equation is still present. The weak zero limit also does not control the microscopic values or phases of \(Q\) on the spectral half-line.

Accordingly, neither the entire-wave contribution in [radial-transfer-cut.md](radial-transfer-cut.md) nor the scalar polynomial-boundary forcing in [radial-paired-evolution.md](radial-paired-evolution.md) has been estimated below the cap by this argument. The new result determines the actual coupled denominator potential and the exact special-observable source exponent; it does not replace those remaining signed estimates by a positive majorant.
