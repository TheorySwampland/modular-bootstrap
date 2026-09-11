# Scalar variational ceiling

Date: 11 September 2026. Scope: the denominator-one scalar mechanism developed in [growing-scalar-route.md](growing-scalar-route.md). The result below is a ceiling on what a specified functional mechanism can certify, not an upper bound on the physical remainder rate and not a counterexample to Conjecture C.

## Result

Put

$$
a=\frac{c-1}{12},\qquad
E_0=\varepsilon c+\frac1{12},\qquad
R=\pi\sqrt{\varepsilon/3},\qquad
Y_*=(12\varepsilon)^{-1/2},
$$

where \(\varepsilon>0\) is fixed and \(c\to\infty\). Let \(A_{1,a}\) denote the exact positive scalar average of the denominator-one vacuum orbit. A height functional whose primary kernel is nonpositive for \(E\geq E_0\) can force a remainder through its positive action on \(A_{1,a}\).

The optimal exponential rate of this action, divided by the **exact operator norm on the constant-plus-Eisenstein space**, obeys

$$
\boxed{
1.0397R\ \leq\ \mathcal B(\varepsilon)\ \leq\ 2R.
}
\tag{1}
$$

Here the optimization allows arbitrary real \(c\)-dependent square-integrable height weights, each family supported in one fixed compact interval of \((0,\infty)\); then it takes the supremum over such intervals. The precise definition is given below. It includes every polynomial family with order \(O(c)\), shifts \(O(c^{-1})\), and heights in a fixed compact interval. No polynomial degree, root-location, or coefficient-sign assumption is needed for the upper bound.

A stronger finite inequality holds for noncompact and moving supports when the normalization is the explicit ambient scalar Cauchy–Schwarz cost used in the preceding notes. For fixed compact support, a new coercivity theorem proves that this cost and the exact noncuspidal norm are uniformly equivalent. Thus (1) is not caused by paying an avoidable exponential coefficient cost on that class.

Since \(2R\to0\) as \(\varepsilon\downarrow0\), optimizing this denominator-one mechanism cannot contradict the available constant norm upper bound for arbitrarily small margins. This leaves the actual projected norm rate unconstrained from above.

## Positive scalar input

The exact result from the growing-functional note is

$$
A_{1,a}(y)=\sqrt y\int_0^\infty
\rho_{1,a}(E)e^{-2\pi Ey}\,dE,
\qquad \rho_{1,a}(E)>0\quad(a>2,E>0).
\tag{2}
$$

The density is the explicit four-term hyperbolic-cosine combination there. In particular,

$$
\rho_{1,a}(ua)
\sim\frac{v(u)}{2ua}e^{4\pi a\sqrt u},
\qquad v(u)=(1-e^{-2\pi\sqrt u})^2,
\tag{3}
$$

uniformly on compact positive \(u\)-intervals, and

$$
0\leq\rho_{1,a}(E)\leq C a^2E e^{4\pi\sqrt{aE}}.
\tag{4}
$$

These are ordinary convergent identities. No regularized MWK remainder or inverse-Laplace norm inference is used.

## A finite inequality without a support restriction

For a real measurable weight \(h\), define

$$
L_h[f]=\int_0^\infty h(y)f(y)\,dy,
\qquad
k_h(E)=\int_0^\infty h(y)\sqrt y\,e^{-2\pi Ey}\,dy.
$$

Assume

$$
\int y^2|h(y)|^2dy<\infty,\qquad
\int |h(y)|dy<\infty,\qquad
\int |h(y)|A_{1,a}(y)dy<\infty.
\tag{5}
$$

The last condition gives absolute Fubini in (2). It also makes each \(k_h(E)\), \(E>0\), absolutely defined: the positive density mass on \((0,E)\) bounds \(\sqrt y e^{-2\pi Ey}\) by a constant times \(A_{1,a}(y)\).

The explicit scalar norm cost is

$$
C_h^2=
\frac3\pi\left|\int h(y)dy\right|^2
+2\int y^2|h(y)|^2dy.
\tag{6}
$$

The [scalar norm identity](remainder-rate-route.md#exact-scalar-norm-identity) gives \(|L_h[R_0]|\leq C_h\|\Pi_{\mathrm{nc}}R\|_2\) for every ordinary modular \(L^2\) remainder. Suppose additionally that

$$
k_h(E)\leq0\qquad(E\geq E_0).
\tag{7}
$$

Then

$$
\boxed{
\frac{(L_h[A_{1,a}])_+}{C_h}
\leq J_a(E_0),
\qquad
J_a(E_0)=\frac1{\sqrt2}\int_0^{E_0}
\rho_{1,a}(E)
\sqrt{\log\frac{(E+E_0)^2}{4EE_0}}\,dE.
}
\tag{8}
$$

The ratio is only taken for \(h\ne0\), and \(x_+=\max(x,0)\). This is homogeneous in \(h\), with no bound on its size, complexity, or support.

To prove it, subtract the gap-endpoint kernel. For \(0<E<E_0\), (7) gives

$$
k_h(E)\leq k_h(E)-k_h(E_0).
$$

Although a single Laplace primary is not in the global scalar \(L^2(dy/y^2)\) space, its difference from the endpoint primary is. Frullani's identity gives exactly

$$
\int_0^\infty
\left(e^{-2\pi Ey}-e^{-2\pi E_0y}\right)^2\frac{dy}{y}
=\log\frac{(E+E_0)^2}{4EE_0}.
\tag{9}
$$

Weighted Cauchy–Schwarz therefore implies

$$
k_h(E)
\leq\frac{C_h}{\sqrt2}
\sqrt{\log\frac{(E+E_0)^2}{4EE_0}}.
$$

The contribution of \(E\geq E_0\) to \(L_h[A_{1,a}]\) is nonpositive. Integrating the last inequality over the remaining positive density proves (8). The square-root logarithm is integrable at zero against \(\rho_{1,a}(E)=O_a(E)\).

This subtraction avoids a potential support loophole. Bounding a single primary by its global scalar norm would fail, and merely bounding the low-energy mass on a height interval would introduce that interval's logarithmic length. Equation (9) needs neither step.

## The ceiling has rate \(2R\)

For \(E_0/a\to u\in(0,\infty)\), the right side of (8) has the explicit asymptotic

$$
\boxed{
J_a(E_0)
\sim
\frac{v(E_0/a)}{16\sqrt2\,\pi^2aE_0}
e^{4\pi\sqrt{aE_0}}.
}
\tag{10}
$$

Indeed, put \(E=E_0-t\). At fixed \(t\geq0\),

$$
\sqrt{\log\frac{(E+E_0)^2}{4EE_0}}
\sim\frac{t}{2E_0},
\qquad
\frac{\rho_{1,a}(E_0-t)}{\rho_{1,a}(E_0)}
\sim e^{-\beta t},
\quad \beta=2\pi\sqrt{a/E_0}.
$$

The endpoint integral is \(\int_0^\infty t e^{-\beta t}dt=\beta^{-2}\). Thus \(J_a(E_0)\sim\rho_{1,a}(E_0)/(8\sqrt2\pi^2a)\), giving (10). To justify domination, split at a fixed \(\theta E_0\), \(0<\theta<1\). Equation (4) makes the lower piece exponentially smaller. On the upper piece, (3) and concavity of \(\sqrt E\) give an exponential envelope in \(t\), while the logarithmic weight has the displayed linear behavior near the endpoint.

Consequently,

$$
\lim_{c\to\infty}\frac1c\log J_a(E_0)
=4\pi\sqrt{\varepsilon/12}=2R.
\tag{11}
$$

Equations (8)–(11) prove a uniform ceiling for every \(c\)-dependent family satisfying (5)–(7), when charged the cost (6). They do not assert that the upper envelope \(J_a\) is attainable.

## Exact norm on a fixed height interval

The normalization issue can be resolved for every fixed interval \(I=[Y,U]\subset(0,\infty)\), with \(Y<U\). For \(h\in L^2(I)\), let

$$
N_h=\|L_h\|_{\mathrm{nc}}
$$

be the exact operator norm on the full constant-plus-Eisenstein subspace, with the ordinary automorphic \(L^2\) norm. Then there are constants depending only on \(I\) such that

$$
\boxed{
0<\alpha_I\int_I y^2|h(y)|^2dy
\leq N_h^2
\leq\beta_I\int_I y^2|h(y)|^2dy
\quad(h\ne0).
}
\tag{12}
$$

Thus \(C_h\) and \(N_h\) are uniformly equivalent on that interval. The constants do not depend on \(c\), on the polynomial order, or on oscillations of \(h\). The statement concerns the whole noncuspidal subspace, not just remainders known to arise from physical spectra.

Here is the Gram-operator proof. Set \(f(y)=y^2h(y)\mathbf1_I(y)\) and periodize:

$$
P_f(\tau)=\sum_{\gamma\in\Gamma_\infty\backslash PSL_2(\mathbb Z)}
f(\operatorname{Im}\gamma\tau).
$$

The positive lower support height makes the sum locally finite and confines its support to a compact part of the fundamental domain. Unfolding gives

$$
\langle R,P_f\rangle
=\int_I R_0(y)\overline{h(y)}dy.
$$

Its pairing with every cusp form vanishes, so \(P_f\) is the noncuspidal Riesz representative and \(N_h=\|P_f\|_2\). The formula extends from smooth \(h\) to \(L^2(I)\) by the bounded Gram form below.

Write \(g(y)=yh(y)\). Splitting a primitive bottom row \((q,d)\), \(q>0\), into residue classes modulo \(q\) and unfolding integer translations gives

$$
(P_f)_0(y)
=f(y)+\sum_{q\geq1}\varphi_{\mathrm E}(q)
\int_{\mathbb R}f\!\left(\frac{y}{q^2(x^2+y^2)}\right)dx,
$$

where \(\varphi_{\mathrm E}\) is Euler's totient. Under \(v=y/[q^2(x^2+y^2)]\), the two inverse branches together have Jacobian

$$
\frac{\sqrt y}{qv^{3/2}\sqrt{1-q^2yv}}.
$$

Therefore

$$
N_h^2=\langle g,(\mathrm{Id}+K_I)g\rangle_{L^2(I)},
\qquad
K_I=\sum_{q\leq1/Y}T_q,
\tag{13}
$$

with symmetric kernels

$$
T_q(y,v)=
\frac{\varphi_{\mathrm E}(q)\mathbf1_{q^2yv<1}}
{q\sqrt{yv}\sqrt{1-q^2yv}}.
\tag{14}
$$

Each \(T_q\) is compact. For \(0<\delta\leq1/2\), its part on \(0<1-q^2yv<\delta\) has Schur norm at most

$$
\frac{2\sqrt2\,\varphi_{\mathrm E}(q)}{q^2Y}\sqrt\delta.
$$

This follows from the substitution \(u=1-q^2yv\) in the row and column integrals. On the complementary region the kernel is bounded on \(I^2\), hence Hilbert–Schmidt. The sum in (13) is finite, so \(K_I\) is compact and self-adjoint.

Finally, \(\mathrm{Id}+K_I\) is positive and has no kernel. A kernel vector would give \(P_f=0\), hence a compact-height functional annihilating every smooth Eisenstein packet. The [compact-distribution nonannihilator theorem](scalar-functional-route.md#compact-height-functional) applies with \(\psi(y)=y^2h(y)dy\), an order-zero compact distribution, and implies \(h=0\). That theorem uses the finite exponential type of the entire Mellin transform and the larger forced zero count from Eisenstein scattering; it requires neither smoothness of \(h\) nor an assumption about the physical overlap space.

A positive self-adjoint identity-plus-compact operator with zero kernel is bounded below. This proves (12). If \(Y>1\), the sum in (13) is empty and \(N_h^2=\int_Iy^2|h|^2dy\) exactly.

On a fixed interval,

$$
2\int_Iy^2|h|^2dy
\leq C_h^2
\leq\left(2+\frac3\pi\int_I\frac{dy}{y^2}\right)
\int_Iy^2|h|^2dy,
$$

which completes the claimed comparison with (6). No uniform lower bound for \(\alpha_I\) is asserted as the interval moves towards an endpoint or grows without bound.

## Precise optimal-rate statement

For a fixed interval \(I\), allow every sequence of nonzero real weights \(h_c\in L^2(I)\) satisfying (7). Define

$$
\mathcal B(\varepsilon)=
\sup_{0<Y<U<\infty}\;
\sup_{\{h_c\}\subset L^2([Y,U])}
\limsup_{c\to\infty}\frac1c
\log\left(1+\frac{(L_{h_c}[A_{1,a}])_+}{N_{h_c}}\right).
\tag{15}
$$

The inner supremum is restricted by (7). Each interval remains fixed throughout the central-charge limit. Equations (8), (11), and (12) imply \(\mathcal B(\varepsilon)\leq2R\). The explicit growing polynomial in the preceding note, whose positive denominator-one signal has rate greater than \(1.0397R\), proves the lower bound in (1). Exact norm comparison introduces no exponential loss.

There is a sharper ceiling at each fixed lower height. Let

$$
H(\tau)=
\begin{cases}
2-\tau,&0<\tau\leq1,\\
1/\tau,&\tau\geq1.
\end{cases}
$$

Then every family supported in \([Y,U]\) satisfies

$$
\limsup_{c\to\infty}\frac1c
\log\left(1+\frac{(L_{h_c}[A_{1,a}])_+}{N_{h_c}}\right)
\leq R H(Y/Y_*)<2R.
\tag{16}
$$

To see this, discard the nonpositive high-energy contribution and put \(A_{<}(y)=\sqrt y\int_0^{E_0}\rho_{1,a}(E)e^{-2\pi Ey}dE\). Ordinary Cauchy–Schwarz and (12) bound the ratio by a constant times \(\|A_<\|_{L^2(I,dy/y^2)}\). Its exact exponential rate, from (3)–(4), is

$$
R\max_{0\leq x\leq1}
\left(2\sqrt x-\frac{Y}{Y_*}x\right)
=RH(Y/Y_*).
$$

The maximum over heights occurs at the lower endpoint \(Y\). Arbitrarily small fixed neighborhoods suffice for the lower Laplace estimate, so no endpoint evaluation is being treated as a bounded functional.

## General polynomial formulation

The preceding ceiling applies without a polynomial representation. Such a representation nevertheless makes the exact optimization problem explicit and prevents hidden coefficient losses.

Fix \(\alpha,k,\beta>0\) and \(0<\theta<1\), and choose

$$
Y=\alpha Y_*,\qquad
s_c=\frac{k}{2\pi\varepsilon c},\qquad
d_c=\theta s_c,\qquad q=e^{-k}.
$$

For any nonzero real polynomial \(P_c\) of degree at most \(\lfloor\beta Rc\rfloor\), define

$$
Q_c(z)=(z-q)P_c(z)^2,
\qquad
K_c(z)=\frac{Q_c(z)}{\|Q_c\|_{\mathrm{coef},1}}.
\tag{17}
$$

Its allowed-energy sign is nonpositive already at \(E\geq\varepsilon c\), so it obeys (7). Use its coefficients in the disjoint shifted windows of the preceding note. The heights stay in a fixed interval, since their upper endpoint divided by \(Y_*\) is at most \(\alpha+2k\beta+o(1)\).

With \(x=E/(\varepsilon c)\), the exact denominator-one signal is

$$
\int_0^\infty W_c(x)K_c(e^{-kx})dx,
\qquad
W_c(x)=\rho_{1,a}(\varepsilon cx)
e^{-\alpha Rcx}\frac{1-e^{-\theta kx}}{2\pi x}.
\tag{18}
$$

Taking the supremum of the positive part of (18) over these polynomials, and then the \(\limsup\) of \((Rc)^{-1}\log(1+\text{supremum})\), defines an exact finite-degree asymptotic optimization problem. It retains endpoint ties and all signed cancellations. The norm cost is already included at exponential scale: disjoint windows give upper and lower polynomial bounds on the normalized cost, uniformly over the coefficients and the stated degree range, and (12) transfers these to the exact norm.

For arbitrary real polynomials, roots may be negative or occur in complex conjugate pairs. The correct exponential normalization uses the unit circle \(\mathbb T\):

$$
\|Q_c\|_{\infty,\mathbb T}
\leq\|Q_c\|_{\mathrm{coef},1}
\leq\sqrt{2\deg P_c+2}\,\|Q_c\|_{\infty,\mathbb T}.
\tag{19}
$$

The right inequality follows from Cauchy–Schwarz on coefficients and circle Parseval. Since \(1-q\leq|z-q|\leq1+q\) on the circle,

$$
1-q\leq
D_c:=\frac{\|Q_c\|_{\mathrm{coef},1}}{\|P_c\|_{\infty,\mathbb T}^2}
\leq(1+q)\sqrt{2\deg P_c+2}.
\tag{20}
$$

Let \(\mu_c=(Rc)^{-1}\sum_{P_c(r)=0}\delta_r\), counting multiplicity, and set

$$
U_c(z)=\int
\log\frac{|z-r|}{\max(1,|r|)}\,d\mu_c(r),
\qquad
M_c=\sup_{|w|=1}U_c(w).
$$

The harmless rootwise denominator allows roots escaping to infinity; it cancels from \(U_c-M_c\). For real \(z\), the following identity is exact:

$$
K_c(z)=\frac{z-q}{D_c}
\exp\{2Rc[U_c(z)-M_c]\}.
\tag{21}
$$

Zeros are interpreted by continuity. The maximum-modulus principle implies \(U_c(z)-M_c\leq0\) for \(0\leq z\leq1\). Thus the natural candidate rate profile is

$$
\Phi_c(x)=2\sqrt x-\alpha x
+2[U_c(e^{-kx})-M_c],
\tag{22}
$$

whose low-energy supremum is at most \(H(\alpha)\). This reproduces (16) directly for the general polynomial class.

If a limiting potential profile and the necessary Laplace estimates have been justified, strict separation

$$
\sup_{0<x<1}\Phi(x)>
\sup_{x\geq1}\Phi(x)
$$

is a sufficient positive-signal criterion. It is not the definition of all feasible signals: tied exponents require prefactor analysis. Weak convergence of root measures alone also does not justify the Laplace estimates, because roots can approach a real evaluation point exponentially closely. The exact problem (18) and ceiling (8) need no limiting-potential assumption.

Using \(\prod_r(1+|r|)\) as though it were the exact coefficient cost would be incorrect for general roots. For instance, \(P(z)=(1+z^2)^n\) gives \(\|(z-q)P^2\|_{\mathrm{coef},1}=(1+q)4^n\), whereas squaring that rootwise product would charge \((1+q)16^n\). Equations (19)–(21) avoid this artificial loss.

## Consequence for the research direction

The only available universal projected-norm upper bound in this unit is

$$
\Gamma_{\mathrm{nc}}\leq\frac{\pi}{6y_0},
\qquad y_0=\frac{\sqrt3}{2}.
$$

Even the ceiling \(2R\) lies strictly below this bound when

$$
0<\varepsilon<\frac1{48y_0^2}=\frac1{36}.
\tag{23}
$$

Therefore no further optimization of denominator-one gap-sign functionals on fixed compact height intervals, even using their exact noncuspidal norm, can turn that available upper bound into a contradiction for these arbitrarily small positive margins. Attaining a larger factor between \(1.0397\) and two would be quantitative progress within the same limitation.

The scope of this conclusion matters. It does not bound \(\Gamma_{\mathrm{nc}}\) itself, prove existence of a high-gap spectrum, or exclude a bound using additional information about the physical overlap amplitudes. It treats higher-denominator completion terms as errors, as in the preceding proof; using their exact action as an essential part of a different certificate is outside (15). A family of moving intervals can also lose the uniform coercivity constant in (12), although the ambient-cost ceiling (8) still applies. Weights without the ordinary absolute pairings (5), exact noncompact annihilators, and functionals coupling scalar and nonzero-spin information require separate analysis.

The remaining useful change is therefore structural: improve the physical norm upper bound, exploit information beyond the denominator-one scalar density, or justify a different endpoint and normalization mechanism. The variational calculation supplies no route from coefficient optimization alone to the full \(1/12\) objective.

## Verification

The finite endpoint-subtraction inequality, Frullani normalization, and asymptotic prefactor received independent review, including a separate domination check. The exact Gram kernel, both Jacobian branches, totient multiplicity, thin-strip Schur bound, rough-\(L^2\) extension, and application of the compact-distribution theorem received two additional independent checks. The general real-polynomial normalization and root-potential representation were derived separately and checked against the earlier explicit positive-root construction.

No numerical optimization or new spectral model is used in this note. Its substantive conclusions are the finite bound (8), fixed-interval coercivity (12), and the method ceiling (1).
