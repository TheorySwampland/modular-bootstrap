# A positive edge-deflated transport and its postponed obstruction

Taylor deflation at the actual spectral edge gives a different rational transport with a positive target reserve and a strictly subcap complete derivative response. A linear number of additional turning injections disappear exactly. Nevertheless the concrete candidate below is excluded by its first postponed injection: a new lower bound for the actual weighted discrete edge norm gives a real-window response rate above (7.67), while the required cap is below (7.540).

The edge norm estimate does not import the old coupled zero measure. Its proof uses the original discrete sampling inequality only after replacing the singular edge weight by a regular denominator. Thus it retains the actual first spectral node and the large edge weights of the new problem.

The [entry](../ENTRY.md) was read in full. The exact construction, projection budget, and postponed kernel are proved in [edge-hermite-pade.md](edge-hermite-pade.md). The auxiliary inputs are the uniform norm comparison in [resolvent-sampling.md](resolvent-sampling.md), the target-zero comparison in [pade-szego-rate.md](pade-szego-rate.md), and the complete real-window interface in [radial-window-obstruction.md](radial-window-obstruction.md). No previous certificate is rerun.

## Concrete new transport

Keep the physical geometry

$$
\beta=.36,\quad \kappa=.15,\quad s=.23,\quad z=.28,
\quad c=.255,\quad d=.025,\quad p_0=4.2,
\quad \epsilon_0=.001.
\tag{1}
$$

Let \(\mu_a=\sum_jw_{j,a}\delta_{s_{j,a}}\) be the complete positive Bessel resolvent measure. Choose

$$
\begin{gathered}
m=\lfloor .223a\rfloor,\qquad K=\lfloor .0001a\rfloor,
\qquad H=2\lfloor .0005a\rfloor,\\
\lambda=.223,\qquad\rho=.0001,\qquad\eta=.001,
\qquad d\mu_{a,H}(p)=\frac{d\mu_a(p)}{(p-p_0)^H}.
\end{gathered}
\tag{2}
$$

The even integer \(H\) is used for the captured-node estimate below. Taylor deflation writes

$$
F_a(\xi)=T_{H-1}(\xi)+(\xi-p_0)^HF_{a,H}(\xi),
\qquad F_{a,H}(\xi)=\int\frac{d\mu_{a,H}(p)}{p-\xi}.
\tag{3}
$$

Apply the original weighted type-\((m,m)\) Padé construction to \(F_{a,H}\), with the unchanged target weight \(L_a(u)(q_a-u)\,du\). Write its denominator, numerator, and target-zero polynomial as \(Q,A,W\), where \(\deg W=2m+1\). Every zero of \(Q\) lies above the first actual spectral node, and every zero of \(W\) lies in \((-1,1)\). The model for the original function is

$$
R_H(\xi)=T_{H-1}(\xi)+(\xi-p_0)^H\frac{A(\xi)}{Q(\xi)},
\qquad
e(\xi)=\frac{q_a-\xi}{4\pi a}[F_a(\xi)-R_H(\xi)]
=(\xi-p_0)^He_H(\xi).
\tag{4}
$$

Use \(D_0=L_aQ\), \(T=\mathcal P_\Lambda(t)t^K\), and \(D=TD_0\). To cover the first postponed jet as well as the canceled block, put

$$
\begin{gathered}
k_*=K+H+2,\qquad
B_{K,H}=K+H+\max\left(K,\left\lceil\frac{k_*}{2}\right\rceil\right),\\
N=m+\deg L_a+B_{K,H}+68,\qquad
\frac Na\longrightarrow\nu=.22465.
\end{gathered}
\tag{5}
$$

The finite budget \(m\ge2B_{K,H}+\deg L_a+135\) holds eventually with ample slack. It implies the exact enlarged jet identity

$$
\mathscr L_Dr_j=b_je,
\qquad
\mathscr L_Df=f-\frac{\Pi_N(Df)}D,
\qquad 0\le j\le K+H+1.
\tag{6}
$$

Both the endpoint-value and target-Cauchy terms are absent in (6). The corresponding linear density is \(\rho+\eta=.0011\), eleven times the former \(\rho\).

The finite scalar-cut augmentation is also allowed: replace \(D\) by \((c+d\xi)\mathcal P_\Lambda(t)D\), increase \(N\) by \(140\), and use the corresponding fixed budget constant \(344\). None of the exponents below changes.

## Actual target reserve

Let \(Q_H^+\) denote the degree-\(m\) monic orthogonal polynomial for \(d\mu_{a,H}(p)/(p+1)^{2m+1}\), and let \(Q_0^+\) use \(\mu_a\). The usual target-root comparison and monotonicity of the ratio \((p-p_0)^{-H}\) give, root by root,

$$
\zeta_j(Q)\le\zeta_j(Q_H^+)\le\zeta_j(Q_0^+).
\tag{7}
$$

This is a finite-\(a\) comparison of positive discrete measures, valid also for \(H\sim\eta a\). The accepted original reference estimate therefore gives

$$
\liminf\frac1m\log\left|\frac{Q(-p_0)}{Q(-1)}\right|
\ge g_-:=2\log\frac{\sqrt{2p_0}+\sqrt{p_0+1}}{2\sqrt{p_0+1}}.
\tag{8}
$$

Define

$$
\Phi(x)=4\pi\left[\sqrt x+\sqrt{\beta(\beta-x)}-\beta\right],
\quad g_0=\operatorname{arcosh}p_0,\quad
L_0=\log\frac{21}{13}.
\tag{9}
$$

The all-spin box proof uses only (8), the locations of the growing roots, and the projection degree. Its source phase remains increasing; its target curvature is bounded above by
\(\lambda/[d^2(p_0-1)^2]+\rho/(\beta-z)^2<35\), while \(\Phi''<-43\). The left target endpoint remains the worse endpoint. Thus the complete actual transport obeys

$$
\frac{|w_{a,J}|}{H_{a,J}}
\le\operatorname{poly}(a)e^{-(\eta_{\rm box}+o(1))a},
\qquad
\eta_{\rm box}
=\Phi(s)-\Phi(\kappa)-\nu g_0+\lambda g_-+\rho L_0
>.0048.
\tag{10}
$$

The exact expression equals \(.00489081999\ldots\). The full signed MWK remainder and the atom are included by total variation. The estimate permits any prescribed integer atom of size at most \(\operatorname{poly}(a)e^{4\pi\sqrt\kappa a}\).

For the scalar-cut prescription applied to the new denominator, its stronger size estimate remains

$$
M(a)\asymp a^{-1}e^{4\pi\sqrt\kappa a}.
\tag{11}
$$

Indeed the positive cut representation uses only the rightward location of the growing roots and the same finite nonsingular factors. Its source phase has coefficient \(N/a\to.22465\), so the physical endpoint slope in [large-multiplicity-derivative.md](large-multiplicity-derivative.md) remains greater than \(5\). The same endpoint comparison proves (11), including rounding. Below, the actual lower obstruction is asserted for the unit atom or this selected multiplicity; an arbitrary larger polynomial prefactor is not treated as negligible in a signed integral.

## Capturing the singular edge weight

Set

$$
I_H(\xi)=\int\frac{Q(p)^2}{(p-\xi)W(p)}\,d\mu_{a,H}(p),
\qquad
\mathcal K_H(\xi)=\frac{I_H(\xi)}{Q(\xi)^2}.
\tag{12}
$$

For real \(\xi<-1\), orthogonality gives the exact constrained minimum

$$
\mathcal K_H(\xi)=
\min_{\substack{\deg P\le m\\P(\xi)=1}}
\int\frac{P(p)^2}{(p-\xi)W(p)}\,d\mu_{a,H}(p).
\tag{13}
$$

Write \(H=2r\), and capture the first \(r\) actual spectral nodes with
\(C_r(p)=\prod_{j=1}^r(p-s_{j,a})\). At those nodes this polynomial is zero. At every remaining node,

$$
0\le\frac{C_r(p)^2}{(p-p_0)^{2r}}\le1,
\qquad |C_r(\xi)|^2\ge|\xi-p_0|^{2r}.
\tag{14}
$$

Split \(W=W_{\rm rem}W_{\rm del}\) by deleting any \(H\) target zeros, so \(\deg W_{\rm rem}=2(m-r)+1\). On the spectral support, \(W_{\rm del}(p)\ge(p_0-1)^H\). In (13), use the trial polynomial \(C_r(p)P_{m-r}(p)/C_r(\xi)\), and then minimize over \(P_{m-r}(\xi)=1\). Equations (13)–(14) prove the finite-\(a\) inequality

$$
|F_a(\xi)-R_H(\xi)|
\le
\frac{|W_{\rm del}(\xi)|}{(p_0-1)^H}
|W_{\rm rem}(\xi)|
\min_{\substack{\deg P\le m-r\\P(\xi)=1}}
\int\frac{P(p)^2}{(p-\xi)W_{\rm rem}(p)}\,d\mu_a(p).
\tag{15}
$$

The singular edge measure has disappeared from the right side. The original uniform sampling theorem and exact continuous constrained norm apply to every such \(W_{\rm rem}\); its zeros need not be those of another Padé problem.

At \(\xi=-p_0\), put

$$
\mathcal G(u)=
\log\frac{\sqrt{2p_0}+\sqrt{p_0-u}}
{\sqrt{2p_0}-\sqrt{p_0-u}},\qquad
\mathcal G_{\max}=\mathcal G(-1)<2.126.
\tag{16}
$$

The right side of (15) is at most a polynomial factor times
\((13/8)^H\exp[-\sum_{\rm rem}\mathcal G(x_j)]\).
The original universal target-zero estimate remains valid for \(W\): its proof uses only the rightward location of the denominator roots and
\(0<I_H'/I_H\le(p_0-u)^{-1}\) on the target, both unchanged. Hence

$$
\sum_{j=1}^{2m+1}\mathcal G(x_j)
\ge(2m+o(a))g_{\rm Sz},\qquad g_{\rm Sz}>1.76275.
\tag{17}
$$

Deleting \(H\) roots loses at most \(H\mathcal G_{\max}\). Equations (15)–(17) give

$$
\limsup\frac1a\log|F_a(-p_0)-R_H(-p_0)|
\le-2\lambda g_{\rm Sz}
+\eta\left[\mathcal G_{\max}+\log(13/8)\right].
\tag{18}
$$

This bound keeps the actual infinite spectrum. It neither truncates the measure nor supposes that the constructed denominator equals the capture polynomial.

## Complete derivative budget

The positive square gives the source comparison

$$
\frac{|F_a(\xi(x))-R_H(\xi(x))|}
{|F_a(-p_0)-R_H(-p_0)|}
\le
\left(\frac{\beta-x}{\beta-\kappa}\right)^H
\left(\frac{s-x}{s-\kappa}\right)^{2m+1},
\qquad \epsilon_0\le x\le\kappa.
\tag{19}
$$

The remaining denominator and positive integral ratios have the favorable sign. The full source phase is still maximized at \(\kappa\), because
\(\Phi'(x)-2\lambda/(s-x)-\eta/(\beta-x)>0\) throughout this interval. Therefore the absolute full-source estimate, including every spin row, the signed remainder and the full allowed atom multiplicity, has normalized derivative rate at most

$$
\begin{aligned}
R_H^{\rm der}
&:=R_0-2\lambda g_{\rm Sz}
+\eta[\mathcal G_{\max}+\log(13/8)]<7.538542,\\
R_0&=4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}].
\end{aligned}
\tag{20}
$$

The elementary bounds \(R_0<8.322116\), \(g_{\rm Sz}>1.76275\), and \(\mathcal G_{\max}+\log(13/8)<2.612\) already prove the displayed inequality. It is strictly below \(4\pi\sqrt\beta>7.53982\). The actual derivative energy is unchanged. Its real-axis replacement errors are bounded by the existing formulas with \(N/a=.22465<.2272\), so they remain below \(6.869\). Thus (20) is an actual-energy upper bound, not only a raw coefficient estimate.

## A new lower bound at the actual edge

The next injection involves \(e_H(p_0)\), whose old exponent cannot be imported. We instead bound the product needed in its source coefficient:

$$
\mathcal E_H
=e_H(p_0)\left|\frac{Q(p_0)}{Q(-p_0)}\right|
=\frac{q_a-p_0}{4\pi a}
\frac{W(p_0)I_H(p_0)}{|Q(p_0)Q(-p_0)|}>0.
\tag{21}
$$

On the entire original spectral support, \(p-p_0\le p+1\) and \(W(p)\le(p+1)^{2m+1}\). Consequently

$$
I_H(p_0)
\ge\int\frac{Q(p)^2}{(p+1)^{2m+H+2}}\,d\mu_a(p)
\ge ca\int_{p_0}^{\infty}
\frac{Q(p)^2\,dp}{(p+1)^{2m+H+2}\sqrt{p-p_0}}.
\tag{22}
$$

The second inequality is precisely the original sampling theorem, with ambient degree \(m+H/2\) and numerator degree at most that value. Its degree density is \(.2235\), safely in the proved range. Every denominator root in (22) is \(-1\); there is no singular edge weight in this application.

Use \(y=(p+1)^{-1}\) and \(q(y)=y^mQ(y^{-1}-1)\), a polynomial of degree at most \(m\). The continuous integral in (22) is

$$
\int_0^{1/(p_0+1)}
\frac{q(y)^2y^{H+1/2}}{\sqrt{1-(p_0+1)y}}\,dy
\ge52^{-H-1/2}\int_{1/52}^{5/26}q(y)^2\,dy.
\tag{23}
$$

The point \(p=p_0\) corresponds to the right endpoint \(y=5/26\), whereas \(p=-p_0\) corresponds to \(y=-5/16\). After mapping the interval in (23) to \([-1,1]\), the latter point is \(-29/6\). Expansion in the orthonormal Legendre basis gives

$$
|q(5/26)q(-5/16)|
\le\operatorname{poly}(m)e^{m\operatorname{arcosh}(29/6)}
\int_{1/52}^{5/26}q(y)^2\,dy.
\tag{24}
$$

For example, the endpoint norm of evaluation is polynomial, and the other evaluation is at most a polynomial times \((29/6+\sqrt{(29/6)^2-1})^m\). This proves (24) for every polynomial of the indicated degree, including the actual \(Q\).

Finally, \(W(p_0)\ge(p_0-1)^{2m+1}\) and
\(|Q(p_0)Q(-p_0)|=(p_0^2-1)^m|q(5/26)q(-5/16)|\). Equations (21)–(24) yield

$$
\boxed{
\liminf\frac1a\log\mathcal E_H
\ge-\lambda J_0-\eta\log52,\qquad
J_0=\log(13/8)+\operatorname{arcosh}(29/6)
<2.743314.
}
\tag{25}
$$

This lower bound already accounts for all possible cancellation of the enormous edge weights by the actual denominator. It uses neither a continuous surrogate for \(\mu_{a,H}\) nor a claim that \(e_H(p_0)\) alone has rate zero.

## First postponed complete coefficient

Let \(r_j\) and \(b_j\) be the genuine Bessel scale jets and their exact transfer coefficients. The first postponed identity from the companion note simplifies to

$$
\begin{aligned}
\mathscr L_Dr_{k_*}
=b_{k_*}e-\frac{\chi}{T}\left[
e_H(p_0)\frac{D_0(p_0)}{D_0(\xi)}\mathcal K_N(p_0,\xi)
+\frac{K_N(\xi,p_0)}{D_0(\xi)}\mathcal I_H(p_0)
\right],\\
\chi=\mathcal P_\Lambda(0)
\frac{(35)_{K+H+1}}{\Lambda^{K+H+1}}
\left(\frac\beta d\right)^{H+1},
\qquad
\mathcal I_H(p_0)=\int_{-1}^1\frac{D_0(u)e_H(u)}{u-p_0}\,du.
\end{aligned}
\tag{26}
$$

Here \(\mathcal K_N\) is the projected simple-pole residual and \(K_N\) is the Legendre kernel. The first term retains the entire physical jet; the two terms in brackets are its exact remaining projection contribution.

The Taylor normalization now has exponent

$$
\lim\frac1a\log\left|
\frac{(4\pi a)^{k_*}}{k_*!}\chi
\right|
=-\rho\log\beta-\eta\log d.
\tag{27}
$$

The rising-factorial quotient has only polynomial size. Combining (25), (27), the source endpoint value \(|t(\kappa)|=(\beta-\kappa)/\beta\), and \(\mathcal K_N(p_0,-p_0)=e^{o(a)}\), the endpoint term in the complete normalized source coefficient has lower rate

$$
\boxed{
R_{\rm next}
\ge R_0-\lambda J_0-\rho\log(\beta-\kappa)
-\eta\log(52d)
>7.7102.
}
\tag{28}
$$

The exact expression on the right is \(7.71024980\ldots\). The factor \(52d=1.3\) shows explicitly how the large edge-weight scale combines with the actual Bessel residue.

This endpoint source has a fixed sign on the retained interval. Its physical logarithmic derivative is bounded, since its growing denominator roots remain to the right of \(p_0\). The positive full-spin endpoint mass occupies order \(\sqrt a\) comparable rows. Its full signed MWK remainder is exponentially smaller by the same integrated physical-interval comparison as before. The unit atom is exponentially smaller; the multiplicity (11) is only \(O(a^{-1/2})\) of the full positive contribution. Thus (28) is a lower bound for the complete signed endpoint term.

The two other terms in (26) cannot cancel it. The positive target-square proof is independent of the spectral weights and gives

$$
\frac{|\mathcal I_H(p_0)|}{e_H(p_0)|D_0(p_0)|}
\le\operatorname{poly}(a)
\left[\frac1{2(p_0-1)}\right]^{2(2m+1)}.
\tag{29}
$$

Including the Legendre kernel ratio leaves suppression exponent
\(4\lambda\log[2(p_0-1)]-2\nu g_0>.70\).
For the first term of (26), Cauchy's bound on the unchanged analytic transfer function \(|b(\Delta,E)|\le C_*e^{8|\Delta|}\), at radius \(k_*/8\), gives normalized coefficient cost

$$
\sigma_*=(\rho+\eta)\log\frac{32\pi e}{\rho+\eta}<.0137.
\tag{30}
$$

Equation (20) therefore bounds its complete absolute source rate by \(7.538542+.0137<7.553\). This is strictly below (28).

## Complete real-window obstruction

For either source variant define

$$
\begin{gathered}
\sigma_M=\mu^{\rm MWK}_{0<E\le\kappa a}-M(a)\delta_{(\kappa a,0)},
\qquad M=1\ \text{or the prescription in (11)},\\
\mathfrak F_a(u)=e^{4\pi\beta a}
\sum_J\int_{E>\epsilon_0a}v_{\beta a}(E)
\mathscr L_D\mathcal R_{\beta+u,a}(\xi(E/a))\,d\sigma_{M,J}(E).
\end{gathered}
\tag{31}
$$

The entire physical window remains inside \(\mathcal R\). Equations (26)–(30) prove

$$
\liminf\frac1a\log|[u^{k_*}]\mathfrak F_a(u)|>7.7102.
\tag{32}
$$

Truncate this analytic function at degree \(\lceil a\rceil\) on the same fixed disk \(|u|\le1/(4000\pi)\). Its bound is
\(\exp[(R_0+\nu g_0+.008+o(1))a]\).
On the real interval \([-10^{-6},0]\), the Taylor tail has rate below \(4.45\). The endpoint polynomial inequality retains the coefficient in (32) exactly and costs

$$
\mathfrak m_*=(\rho+\eta)
\left[2+\log\frac1{(\rho+\eta)^2\,10^{-6}}\right]
<.032385.
\tag{33}
$$

The actual upper energy estimate contributes a further loss smaller than \(4\pi10^{-6}<.000013\). Real-axis source replacements remain below \(6.869\), and the complete omitted low block remains below \(5\). Hence

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log
\sup_{\beta-10^{-6}\le\gamma\le\beta}
\frac{|\langle G_{\gamma,a},h_a^{\rm edge}\rangle|}
{\sqrt{Q_{\beta a}(G_{\gamma,a})}}
>7.67>4\pi\sqrt\beta.
}
\tag{34}
$$

Here \(h_a^{\rm edge}\) is the actual response of the new transport, with its original or scalar-cut modified atom. The exact actual source identity uses the row residual
\[
q_{\gamma,J}
-\frac{q_{\beta,J}}D\Pi_N\left(D\frac{q_{\gamma,J}}{q_{\beta,J}}\right)
\]
on the retained source, and adds \(\int_{E\le\epsilon_0a}q_{\gamma,J}\,d\sigma_{M,J}\) on the low block. Thus no entire-wave term, spin row, atom, or physical tail has been omitted in passing to (34). As before, the maximizing \(\gamma\) may depend on \(a\); (34) is sufficient for an actual inverse-norm lower obstruction.

## Meaning of the edge scale

The singular measure itself does have a large scale. Uniform node separation and the first-node asymptotic imply, for integers \(H\ge1\),

$$
\log\mu_{a,H}([p_0,\infty))
=2H\log a+O(H)+O(1).
\tag{35}
$$

For \(H\to\infty\), its normalized mass concentrates on the first actual spectral node: the ratio of the first and second node distances is bounded away from one, and the remaining squared-node tail is summable. In particular, \(H\sim\eta a\) produces a \(2\eta\log a\) term in the normalized logarithm of this mass. This explains why the old coupled-potential limit cannot simply be transferred.

Equations (14)–(18) show that this mass growth alone is not an obstruction: an actual-node capture trial removes its superexponential cost from a physical approximation bound. Equations (21)–(34) identify the more decisive limitation. Even after that capture and exact Hermite cancellation, the product of the new edge error and its denominator transfer remains too large at the first postponed physical jet.

The new construction therefore achieves its advertised algebraic cancellation and its positive reserve, but this concrete linear-Hermite candidate still fails the full inverse cap. The result does not exclude every Hermite density or every rational scheme. It isolates the new edge norm that a further construction must reduce, without assuming the old zero distribution or merely repeating the former two-degree retuning.
