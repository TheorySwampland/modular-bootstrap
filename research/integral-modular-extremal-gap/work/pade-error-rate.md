# Actual Padé square-error rate

The actual weighted Frobenius–Padé error admits a stronger estimate without replacing its discrete spectral measure by a continuous one. A polynomial built from the actual target interpolation zeros gives a product of Green-distance factors. A Jacobi zero comparison and two exact root moments then bound that product.

Keep the actual \(F_a,Q_{m,a},A_{m,a},W_{m,a}\) and transport from [frobenius-transport.md](frobenius-transport.md), and define its endpoint error by

$$
\varepsilon_a
=(q_a+p_0)
\left|F_a(-p_0)-\frac{A_{m,a}(-p_0)}{Q_{m,a}(-p_0)}\right|,
\qquad p_0=\frac{21}{5}.
\tag{1}
$$

For every fixed positive linear degree \(m/a\to\lambda\),

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\varepsilon_a
\le-2\lambda g_*,
\qquad
g_*=1.72444376355\ldots .
}
\tag{2}
$$

This bound applies to the full, actual, unbounded discrete measure
\(\mu_a=\sum_n h_{n,a}\delta_{p_{n,a}}\). It requires no limit distribution for the Padé denominator zeros. At \(\lambda=.227\), it gives the complete normalized derivative-pairing upper rate

$$
\boxed{
R_0-2(.227)g_*
=7.53921761558\ldots
<4\pi\sqrt\beta
=7.53982236861\ldots ,
\qquad R_0=8.32211508423\ldots .
}
\tag{3}
$$

The same actual compensator is admissible: [pade-root-potential.md](pade-root-potential.md), using the discrete norm comparison in [resolvent-sampling.md](resolvent-sampling.md), proves a box margin greater than \(0.0008\) at this degree. Thus the box bound and (3) hold simultaneously for the complete source. The normalization in (3) is the explicit factor \(e^{4\pi\beta a}\). The subsequent [derivative-energy theorem](derivative-window-energy.md) proves \(Q(\dot G)=e^{-8\pi\beta a+o(a)}\), so (3) now also bounds the actual unit-energy derivative quotient. That matching denominator estimate is an additional result; it does not follow from the previously available upper energy bound alone. No upper bound on the complete inverse energy or the threshold-anchor coordinate is proved.

The [entry](../ENTRY.md) was read in full. The exact weighted Padé construction and positivity are supplied by [resolvent-orthogonality.md](resolvent-orthogonality.md). The strict constant comparisons are checked with rational intervals in [pade-error-check.py](pade-error-check.py).

## Polynomial using the actual target zero

Suppress the indices \(m,a\). Write the \(2m+1\) actual zeros of \(QF-A\) as \(x_j\in(-1,1)\), so

$$
W(\xi)=\prod_{j=1}^{2m+1}(\xi-x_j).
\tag{4}
$$

The exact square formula and its constrained minimum are

$$
\begin{aligned}
\left|F(\xi)-\frac{A(\xi)}{Q(\xi)}\right|
&=|W(\xi)|
\min_{\substack{\deg P\le m\\P(\xi)=1}}
\int\frac{P(p)^2}{(p-\xi)W(p)}\,d\mu_a(p),
\qquad \xi<-1 .
\end{aligned}
\tag{5}
$$

For clarity, this minimum is exact: \(Q(p)/Q(\xi)\) is the minimizer, since any admissible variation is \((p-\xi)S(p)\), \(\deg S\le m-1\), and its cross term vanishes by the orthogonality of \(Q\) for \(d\mu_a/W\).

Set

$$
b_j=\sqrt{p_0-x_j},\qquad
\mathcal P(u)=\prod_{j=1}^{2m+1}(u+i b_j).
\tag{6}
$$

The imaginary part of \(\mathcal P(u)\) contains only even powers of \(u\). Hence

$$
P_W(p):=
\frac{\mathcal P(\sqrt{p-p_0})+\mathcal P(-\sqrt{p-p_0})}{2i}
\tag{7}
$$

is a real polynomial in \(p\) of degree at most \(m\); the square root is merely a convenient way to write that polynomial. For \(p\ge p_0\),

$$
|P_W(p)|^2
\le|\mathcal P(\sqrt{p-p_0})|^2
=\prod_j(p-p_0+b_j^2)=W(p).
\tag{8}
$$

At a source point \(\xi<-1\), let \(A_\xi=\sqrt{p_0-\xi}\). It exceeds every \(b_j\). Evaluation of the polynomial in (7) at this point gives

$$
|P_W(\xi)|
=\frac12\left[
\prod_j(A_\xi+b_j)-\prod_j(A_\xi-b_j)
\right]>0 .
\tag{9}
$$

Define

$$
r_W(\xi)
=\prod_j\frac{A_\xi-b_j}{A_\xi+b_j}
=\exp\left\{-\sum_{j=1}^{2m+1}G_\xi(x_j)\right\},
\qquad
G_\xi(x)=
\log\frac{\sqrt{p_0-\xi}+\sqrt{p_0-x}}
{\sqrt{p_0-\xi}-\sqrt{p_0-x}}.
\tag{10}
$$

Since \(|W(\xi)|=\prod_j(A_\xi^2-b_j^2)\), equations (8)–(9) yield

$$
\frac{|W(\xi)|}{P_W(\xi)^2}
=\frac{4r_W(\xi)}{(1-r_W(\xi))^2}.
\tag{11}
$$

Use \(P_W(p)/P_W(\xi)\) as the competitor in (5). The actual measure satisfies
\(\int (p-\xi)^{-1}d\mu_a(p)\le Ca\) uniformly on the retained source. Therefore

$$
\boxed{
\left|F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}\right|
\le
Ca\,\frac{4r_W(\xi)}{(1-r_W(\xi))^2}.
}
\tag{12}
$$

This is a finite-\(a\) estimate involving only the actual target interpolation zeros. In particular, the earlier replacement of every target zero by the right endpoint is unnecessary.

## Target orthogonality and comparison

Put

$$
I_a(x)=
\int\frac{Q_{m,a}(p)^2}{(p-x)W_{m,a}(p)}\,d\mu_a(p),
\qquad -1\le x\le1 .
\tag{13}
$$

It is strictly positive, and differentiation under the integral gives

$$
0<\frac{I_a'(x)}{I_a(x)}
\le\frac1{p_0-x}.
\tag{14}
$$

The target orthogonality of \(QF-A=W I/Q\) says that \(W\), of degree
\(\ell=2m+1\), is an orthogonal polynomial for the positive weight

$$
\omega_a(x)
=\frac{\rho_a(x)I_a(x)}{|Q_{m,a}(x)|},
\qquad
\rho_a(x)=L_a(x)(q_a-x).
\tag{15}
$$

Every exceptional factor is uniformly separated from the target, its modulus is uniformly bounded, and their number is at most 68. Thus
\(|(\log\rho_a)'|\le C_0\) there, with \(C_0\) independent of \(a,m\). Every zero \(\zeta_j\) of \(Q_{m,a}\) lies to the right of \(p_0\). Hence

$$
\frac{d}{dx}\log\omega_a(x)
\le
C_0+\frac{m+1}{p_0-x}.
\tag{16}
$$

Choose

$$
\alpha_m=\frac{2(m+1)}{p_0-1}+2C_0
=\frac58m+O(1).
\tag{17}
$$

The Jacobi weight \(v_m(x)=(1+x)^{\alpha_m}\) satisfies

$$
\frac{d}{dx}\log v_m(x)
=\frac{\alpha_m}{1+x}
\ge
C_0+\frac{m+1}{p_0-x},
\qquad -1<x<1 .
\tag{18}
$$

The inequality follows by multiplying by \(1+x\) and maximizing each nonnegative term at \(x=1\).

The monotone-weight zero comparison now gives, in increasing order,

$$
x_{j,a}\le y_{j,m},\qquad j=1,\ldots,\ell,
\tag{19}
$$

where \(y_{j,m}\) are the zeros of the Jacobi polynomial
\(P_\ell^{(0,\alpha_m)}\).

Here is the sign argument behind this comparison. For a smooth interpolation between two positive weights, let \(\psi\) be the logarithmic derivative of the weight with respect to the interpolation parameter. If \(z_i\) is a simple orthogonal-polynomial zero and \(L_i(x)=P_\ell(x)/(x-z_i)\), differentiation of orthogonality gives

$$
\frac{dz_i}{dt}
=
\frac{
\int (x-z_i)\bigl[\psi(x)-\psi(z_i)\bigr]L_i(x)^2w_t(x)\,dx
}{
\int L_i(x)^2w_t(x)\,dx
}.
\tag{20}
$$

Thus every zero moves right when \(\psi\) is increasing. Apply this with the weight ratio \(v_m/\omega_a\), which is increasing by (18). Endpoint limits are obtained by approximation from positive truncated weights; the Jacobi exponent is positive, so all relevant integrals are finite.

At \(\xi=-p_0\), abbreviate

$$
G(x)=G_{-p_0}(x)
=\log\frac{\sqrt{2p_0}+\sqrt{p_0-x}}
{\sqrt{2p_0}-\sqrt{p_0-x}}.
\tag{21}
$$

This function is decreasing on \([-1,1]\). Consequently

$$
\sum_j G(x_{j,a})\ge\sum_j G(y_{j,m}).
\tag{22}
$$

No condition on the limiting spectral atom density was used in this step.

## Two exact Jacobi root moments

The Jacobi differential equation is

$$
(1-x^2)Y''
+\bigl[\alpha_m-(\alpha_m+2)x\bigr]Y'
+\ell(\ell+\alpha_m+1)Y=0 .
\tag{23}
$$

Comparing its highest three coefficients gives

$$
\frac1\ell\sum_j y_{j,m}
=\frac{\alpha_m}{2\ell+\alpha_m},
\tag{24}
$$

and

$$
\frac1\ell\sum_j y_{j,m}^2
=
\frac{
\alpha_m^3+2\alpha_m^2\ell-\alpha_m^2
+4\alpha_m\ell^2-4\alpha_m\ell
+4\ell^3-4\ell^2
}{
(\alpha_m+2\ell)^2(\alpha_m+2\ell-1)
}.
\tag{25}
$$

Since \(\alpha_m/\ell=5/16+O(m^{-1})\), these are

$$
\frac1\ell\sum_j y_{j,m}
=\frac5{37}+O(m^{-1}),\qquad
\frac1\ell\sum_j y_{j,m}^2
=\frac{22429}{50653}+O(m^{-1}).
\tag{26}
$$

This uses finite-degree coefficient identities, not a varying-weight zero-distribution theorem.

Let

$$
u=-\frac{487}{1369},\qquad
\vartheta=\frac{37}{58}.
\tag{27}
$$

The two-point probability measure
\(\vartheta\delta_u+(1-\vartheta)\delta_1\) has exactly the first two moments in (26). Let \(H\) be the quadratic polynomial matching \(G(u),G'(u)\), and \(G(1)\). Direct differentiation gives

$$
G'''(x)
=-
\frac{\sqrt{2p_0}\,
(7p_0^2-10p_0x+15x^2)}
{4(p_0-x)^{5/2}(p_0+x)^3}<0 .
\tag{28}
$$

The Hermite interpolation remainder therefore has the sign

$$
G(x)-H(x)
=\frac{G'''(\eta_x)}6(x-u)^2(x-1)\ge0,
\qquad -1\le x\le1 .
\tag{29}
$$

Equations (26)–(29) yield

$$
\begin{aligned}
\frac1\ell\sum_jG(y_{j,m})
&\ge\frac1\ell\sum_jH(y_{j,m})\\
&=
\frac{37}{58}G\!\left(-\frac{487}{1369}\right)
+\frac{21}{58}G(1)+O(m^{-1}).
\end{aligned}
\tag{30}
$$

Define the explicit constant

$$
\boxed{
g_*=
\frac{37}{58}G\!\left(-\frac{487}{1369}\right)
+\frac{21}{58}G(1)
=1.72444376355\ldots .
}
\tag{31}
$$

Combining (22) and (30),

$$
\sum_jG(x_{j,a})\ge(2m+1)g_*-O(1).
\tag{32}
$$

The constant in \(O(1)\) is uniform in \(a,m\). The bounds on \(\rho_a\), its derivative, and the spectral support are uniform.

## Actual error and full-source transfer

The positive minimum of \(G\) on the target makes \(r_W(-p_0)\) exponentially small. Its denominator in (12) is therefore harmless. Equations (12) and (32) prove

$$
\varepsilon_a\le Ca\,e^{-2mg_*+C},
\tag{33}
$$

which establishes (2).

The full-source normalization from the earlier transport proof extends to every \(\lambda=m/a\le.24\). Indeed the source error ratio is still

$$
\frac{|\mathcal E_a(\xi(x))|}{\varepsilon_a}
\le C\left(\frac{s-x}{s-\kappa}\right)^{2m+1},
\tag{34}
$$

and its normalized leading-source phase has derivative at least

$$
\Phi'(x)-\frac{2\lambda}{s-x}
>
\frac{7\pi}{3}-6>0 .
\tag{35}
$$

The MWK remainder and the unit atom have the same strict relative entropy deficits as before. Hence the raw complete source pairing is
\(-\varepsilon_a\exp\{\Phi(\kappa)a+o(a)\}\).

The coarse actual-kernel replacement estimate remains valid because all Padé denominator zeros are to the right of the source and target. Its normalized rate is at most

$$
L(\lambda)=\Phi(\kappa)+\lambda g(\kappa)-f_\beta(z).
\tag{36}
$$

At \(\lambda=.227\), \(L(\lambda)<6.67\), while the fixed small source has augmented-energy rate below \(4.524\). Both are below the desired cap. Therefore

$$
\limsup_{a\to\infty}\frac1a
\log\left|e^{4\pi\beta a}\langle\dot G,h^{\mathrm P}\rangle\right|
\le
\max\{R_0-2\lambda g_*,L(\lambda)\},
\tag{37}
$$

giving (3).

The companion root-potential argument supplies the compatible box estimate at \(\lambda=.227\). The actual reference orthogonal polynomials obey

$$
\liminf_{a\to\infty}\frac1m
\log\left|\frac{Q_{m,a}(-p_0)}{Q_{m,a}(-1)}\right|
\ge
g_-,
\qquad
g_-=2\log\frac{\sqrt{p_0+1}+\sqrt{2p_0}}
{2\sqrt{p_0+1}}
=.25412663055\ldots ,
\tag{38}
$$

and the same actual compensator has box margin at least

$$
\Phi(s)-\Phi(\kappa)-.227[g(\kappa)-g_-]
=.000892060869\ldots>0 .
\tag{39}
$$

Equation (38) follows from the norm comparison for the actual discrete reference measure, followed by exact root comparison. It is not inferred from weak convergence of the spectral measure or from the earlier continuous proxy. The rational interval checker verifies that the margin in (39) exceeds \(0.0008\), and that the upper rate in (3) is below the cap by more than \(0.0006\). These finite checks certify the constants, separately from the analytic estimates.

The strictly positive gap in (3) concerns one complete derivative observable with the displayed exponential normalization. In particular, only
\(Q(\dot G)\le\operatorname{poly}(a)e^{-8\pi\beta a}\) is used here.
To deduce the same upper rate for
\(|\langle\dot G,h^{\mathrm P}\rangle|/\sqrt{Q(\dot G)}\),
one would additionally need
\(\liminf a^{-1}\log Q(\dot G)\ge-8\pi\beta\), or a stronger
direct comparison. Neither is asserted in this note.
The other inverse-energy directions, the ordinary row moments, and the
normalized threshold anchor remain uncontrolled. No improved
\(\kappa\) or \(\gamma_{\mathbb Z}\) follows from (3) alone.

## Complete inverse interface

The actual-to-raw replacement already extends beyond this one observable.
For every \(\gamma\in[.30,\beta]\), set
\(G_\gamma=\mathbf1_{\Omega_{\beta a}}V_{\gamma a}\) and
\(q_\gamma=-RG_\gamma\).
The uniform exterior estimate in
[wide-window-overlap.md](wide-window-overlap.md) gives

$$
e^{4\pi\gamma a}
\left|\int(q_\gamma-v_{\gamma a})\,d\nu^{\mathrm P}\right|
\le \operatorname{poly}(a)
\int\sqrt E\,d|\nu^{\mathrm P}|.
\tag{40}
$$

The proved box estimate and the full-source entropy bound imply

$$
\limsup\frac1a\log\int\sqrt E\,d|\nu^{\mathrm P}|
\le
\max\{4\pi\sqrt\kappa,\,
      4\pi\sqrt z-\eta_{\mathrm P}\}
<6.65<4\pi\sqrt\beta .
\tag{41}
$$

Thus every individual window's replacement error is below the cap.
For an arbitrary finite signed window combination, however, the same
estimate has the factor

$$
\mathcal T_a(c)=\sum_i|c_i|e^{-4\pi\gamma_i a}.
\tag{42}
$$

The existing estimate is
\(\sqrt{Q(G_c)}\le\operatorname{poly}(a)\mathcal T_a(c)\),
where \(G_c=\sum_i c_iG_{\gamma_i}\).
An upper bound on an inverse norm would instead require control after
division by the actual \(\sqrt{Q(G_c)}\). There is no proved reverse
comparison of that norm with (42), and no frame or completeness theorem
identifying this window family with the full Hilbert-space dual.
Cancellations in a growing signed combination can therefore change the
relevant normalization. Bounds for every fixed window or every fixed
derivative order would still leave this issue open.

There is an exact way to state the missing approximation problem.
Write \(P=P_{\beta a}\), \(q_\theta=Q(\theta)>0\), and let
\(\zeta_J(E)\) be the actual threshold-response column from
[source-energy-dual.md](source-energy-dual.md). For \(f\in
\mathcal H_{\Omega_{\beta a}}\) and \(s_0\in\mathbb R\), put

$$
\begin{aligned}
\phi_{f,s_0}(E,J)&=(Rf)_J(E)-s_0\zeta_J(E),\\
\mathfrak n_a(f,s_0)&=\langle f,Pf\rangle+s_0^2/q_\theta.
\end{aligned}
\tag{43}
$$

The complete objective has the exact dual-norm identity

$$
\boxed{
\sqrt{\mathcal J_{\beta a}(w^{\mathrm P})}
=
\sup_{\mathfrak n_a(f,s_0)\le1}
\left|6s_0+\int\phi_{f,s_0}\,d\nu^{\mathrm P}\right|.
}
\tag{44}
$$

This is ordinary Cauchy–Schwarz in the two orthogonal energy
coordinates, with equality in their Riesz direction. The normalized
anchor is included in the same supremum.

For a scalar response \(\phi_J\) continuous on the target and
integrable against the source, define
the rowwise rational-projection defect on the retained source by

$$
\mathscr D_{a,J}\phi(y)
=
\frac{\phi_J(y)}{q_{\beta,J}(y)}
-
\frac{
\Pi_n\!\left[
D_{m,a}\frac{\phi_J}{q_{\beta,J}}
\right](\xi(y/a))}
{D_{m,a}(\xi(y/a))}.
\tag{45}
$$

The target function inside \(\Pi_n\) is expressed in the target
coordinate. Formula (15) of the transport note gives exactly

$$
\int\phi\,d\nu^{\mathrm P}
=
-\int_{E\le2}\phi\,d\sigma
-\sum_J\int_{E>2}
q_{\beta,J}(E)\,\mathscr D_{a,J}\phi(E)\,d\sigma_J(E).
\tag{46}
$$

All terms use the full signed MWK source and the prescribed unit atom.
For \(\phi=\phi_{f,s_0}\), the fixed small-source term and the constant
\(6s_0\), uniformly under \(\mathfrak n_a\le1\), have root-energy
rate below \(4.524\) by the fixed-anchor column theorem.
The missing sufficient estimate is therefore

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\sup_{\mathfrak n_a(f,s_0)\le1}
\left|
\sum_J\int_{E>2}
q_{\beta,J}(E)\,
\mathscr D_{a,J}\phi_{f,s_0}(E)\,d\sigma_J(E)
\right|
<4\pi\sqrt\beta .
}
\tag{47}
$$

Equation (47) is a uniform approximation estimate in the actual
dual energy norm. The present Padé theorem controls the differentiated
window's pairing under the explicit exponential normalization in (3);
it supplies no uniform bound on the unit ball in (47).
Even the threshold-only
case \(f=0\) requires the weighted projection error of
\(\zeta_J/q_{\beta,J}\), which has not been bounded. Ordinary row
masses and the scalar square-root moment are not among the current
reproduced rational moments; restoring those alone would still leave
the nonnegative Schur contribution described in
[correlated-schur.md](correlated-schur.md).

A natural intermediate problem is simultaneous approximation of the
raw ratios \(v_{\gamma a}/v_{\beta a}\) over a complex neighborhood of
\(\gamma=\beta\), with a coefficient norm compatible with their actual
energy Gram form. This is a block rational-approximation problem.
For each fixed derivative order \(r\), the relevant numerator is
\(\left.\partial_\gamma^r v_{\gamma a}\right|_{\gamma=\beta}\)
over the fixed denominator \(v_{\beta a}\). Its poles at simple
window zeros remain simple. Higher-order poles appearing after
separate differentiation of a moving-denominator logarithmic formula
are not intrinsic to this fixed-denominator formulation.
Neither the required simultaneous estimate nor the full dual
completion in (47) is asserted here.
