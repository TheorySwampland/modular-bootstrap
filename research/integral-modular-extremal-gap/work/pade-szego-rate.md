# A sharper actual Padé source rate

The unchanged actual Padé compensator has a stronger complete derivative-source bound:

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\frac{|\langle\dot G,h^{\mathrm P}\rangle|}
{\sqrt{Q_{\beta a}(\dot G)}}
\le R_{\mathrm{Sz}}
<7.521824
<4\pi\sqrt\beta .
}
\tag{1}
$$

Here \(\beta=9/25\), \(\kappa=3/20\), and \(m=\lfloor .227a\rfloor\), with the actual source, kernel, and denominator from [positive resolvent orthogonality](resolvent-orthogonality.md). The complete signed MWK source, every physical spin row, the prescribed unit atom, and the retained small-source block are included. The strict margin exceeds \(0.01799\). The previous bound for this same observable was \(7.53921761558\ldots\).

The improvement is an elementary comparison for the actual target interpolation zeros. A rational comparison weight has explicit Bernstein–Szegő polynomials, so its zero phase can be counted directly. No continuous replacement of the discrete spectral measure, limiting assumption about the actual Padé denominator, or oscillatory cancellation estimate is used.

The [entry](../ENTRY.md) was read in full. This is a new deduction from the accepted positive square error formula and actual derivative-energy estimate. It does not estimate the full inverse energy or close the remaining macroscopic radial interval. The companion [exact radial transfer cut](radial-transfer-cut.md) identifies the entire-wave term that still has to be controlled for that interval.

## Actual target comparison

Retain the positive Stieltjes function \(F_a\), its actual weighted Padé pair \((Q_{m,a},A_{m,a})\), and

$$
\begin{gathered}
p_0=\frac{21}{5},\qquad \ell=2m+1,\\
W_{m,a}(x)=\prod_{j=1}^{\ell}(x-x_{j,a}),\qquad
-1<x_{1,a}<\cdots<x_{\ell,a}<1 .
\end{gathered}
\tag{2}
$$

These are the zeros of \(Q_{m,a}F_a-A_{m,a}\). The exact square formula makes \(W_{m,a}\) the degree-\(\ell\) orthogonal polynomial for the positive target weight

$$
\begin{aligned}
\omega_a(x)&=\frac{\rho_a(x)I_a(x)}{|Q_{m,a}(x)|},\\
I_a(x)&=\int
\frac{Q_{m,a}(p)^2}{(p-x)W_{m,a}(p)}\,d\mu_a(p),
\qquad -1\le x\le1 .
\end{aligned}
\tag{3}
$$

As proved in [the previous error estimate](pade-error-rate.md), every zero of \(Q_{m,a}\) exceeds \(p_0\), the finite exceptional weight obeys \(|(\log\rho_a)'|\le C_0\), and \(0<I_a'/I_a\le(p_0-x)^{-1}\). Therefore

$$
(\log\omega_a)'(x)
\le C_0+\frac{m+1}{p_0-x}.
\tag{4}
$$

Choose a fixed positive integer \(M_0\ge C_0(p_0+1)\), and set

$$
r=m+1+M_0,\qquad v_r(x)=(p_0-x)^{-r}.
\tag{5}
$$

Then \((\log v_r)'-(\log\omega_a)'\ge0\). Monotone-weight zero comparison gives

$$
x_{j,a}\le z_{j,\ell},
\tag{6}
$$

where \(z_{j,\ell}\) are the increasing degree-\(\ell\) zeros for \(v_r(x)\,dx\). This is a finite-\(a\), rootwise comparison for the actual Padé system. Its constants are uniform once the fixed geometry is chosen.

Introduce the two comparison measures

$$
d\nu_r(x)=\frac{v_r(x)}{\sqrt{1-x^2}}\,dx,\qquad
d\nu_r^+(x)=(1+x)\,d\nu_r(x).
\tag{7}
$$

The ratio between the density of \(\nu_r^+\) and \(v_r(x)\,dx\) is \(\sqrt{(1+x)/(1-x)}\), which is strictly increasing. Thus the degree-\(\ell\) zeros \(t_{j,\ell}\) for \(\nu_r^+\) satisfy

$$
z_{j,\ell}\le t_{j,\ell}.
\tag{8}
$$

All the weights in this comparison are integrable and positive in the interval. The endpoint singularities are integrable; the same zero-motion identity used in the earlier error estimate applies by a limiting argument.

Let \(y_{1,n}<\cdots<y_{n,n}\) be the degree-\(n\) zeros for \(\nu_r\), with \(n=\ell+1\). The Christoffel transform by \(1+x\) interlaces them:

$$
y_{j,n}<t_{j,\ell}<y_{j+1,n},
\qquad 1\le j\le\ell .
\tag{9}
$$

For completeness, the transformed polynomial is proportional to
\([B_n(x)-B_n(-1)B_{n-1}(x)/B_{n-1}(-1)]/(x+1)\), where \(B_n,B_{n-1}\) are the monic polynomials for \(\nu_r\). Its orthogonality follows after multiplication by \(1+x\). The ordinary interlacing of \(B_n,B_{n-1}\) makes its numerator alternate sign at successive zeros of \(B_n\); its additional zero is \(-1\). This proves (9).

## Explicit zero phase

Put

$$
q=p_0-\sqrt{p_0^2-1}\in(0,1),\qquad
p_0=\frac{1+q^2}{2q}.
\tag{10}
$$

For all sufficiently large \(m\), \(r<n\). Up to its positive leading coefficient, the degree-\(n\) orthogonal polynomial for \(\nu_r\) is

$$
\begin{aligned}
B_n(\cos\theta)
&=\operatorname{Re}\!\left[
e^{in\theta}(1-qe^{-i\theta})^r
\right]\\
&=\sum_{k=0}^r {r\choose k}(-q)^kT_{n-k}(\cos\theta).
\end{aligned}
\tag{11}
$$

The displayed normalization need not be monic; its zeros are the ones used in (9). To verify orthogonality directly, set \(z=e^{i\theta}\) and \(h(z)=(1-qz)^r\). After division by \(|h(z)|^2\), the expression in (11) becomes

$$
\frac12\left[\frac{z^n}{h(z)}+
\frac{z^{-n}}{h(z^{-1})}\right].
\tag{12}
$$

The first summand has only Fourier powers at least \(n\), since \(1/h\) is analytic in a disk larger than the unit disk; the second has only powers at most \(-n\). Their integral against any \(T_j(\cos\theta)\), \(j<n\), vanishes. The factors \((2q)^r\) relating \(v_r(\cos\theta)\) to \(|h(e^{i\theta})|^{-2}\) are constant. This proves (11).

The phase in (11) is

$$
\phi_{n,r}(\theta)
=n\theta+r\arg(1-qe^{-i\theta}),
\qquad 0\le\theta\le\pi .
\tag{13}
$$

It starts at zero and ends at \(n\pi\). Moreover,

$$
\begin{aligned}
\phi_{n,r}'(\theta)
&=n+r\frac{q\cos\theta-q^2}{1-2q\cos\theta+q^2}\\
&=n-\frac r2+\frac r2 P_q(\theta),\\
P_q(\theta)
&=\frac{1-q^2}{1-2q\cos\theta+q^2}
=\frac{\sqrt{p_0^2-1}}{p_0-\cos\theta}.
\end{aligned}
\tag{14}
$$

In particular \(\phi_{n,r}'\ge n-rq/(1+q)>0\). Its \(n\) zeros occur at \(\phi_{n,r}(\theta_j)=(j-\tfrac12)\pi\). The zero counting function therefore differs from \(\phi_{n,r}/\pi\) by at most one. For every fixed continuously differentiable function \(H\) on \([-1,1]\), integration by parts against this bounded discrepancy gives

$$
\begin{aligned}
\sum_{j=1}^n H(y_{j,n})
&=\left(n-\frac r2\right)
\frac1\pi\int_0^\pi H(\cos\theta)\,d\theta\\
&\quad+\frac r2\frac1\pi
\int_0^\pi H(\cos\theta)P_q(\theta)\,d\theta
+O_H(1).
\end{aligned}
\tag{15}
$$

The error is uniform in \(n,r\); it is bounded by a fixed multiple of the total variation of \(H(\cos\theta)\). Since \(n=2m+2\) and \(r=m+1+M_0\), the limiting normalized zero measure is the explicit positive measure

$$
d\tau_{\mathrm{Sz}}(x)
=\left[\frac34+\frac14
\frac{\sqrt{p_0^2-1}}{p_0-x}\right]
\frac{dx}{\pi\sqrt{1-x^2}}.
\tag{16}
$$

Only the comparison polynomial has been assigned this distribution. No equality with the limiting distribution of the actual \(W_{m,a}\) is asserted.

## Positive error gain

Use the decreasing positive function

$$
G(x)=\log
\frac{\sqrt{2p_0}+\sqrt{p_0-x}}
{\sqrt{2p_0}-\sqrt{p_0-x}},
\qquad -1\le x\le1,
\tag{17}
$$

and define

$$
\begin{aligned}
g_{\mathrm{Sz}}
&=\int_{-1}^1G(x)\,d\tau_{\mathrm{Sz}}(x)\\
&=\frac1\pi\int_0^\pi
G(\cos\theta)\left[
\frac34+\frac14P_q(\theta)
\right]\,d\theta\\
&=1.7627563765\ldots .
\end{aligned}
\tag{18}
$$

Equations (6), (8), and (9) imply

$$
\begin{aligned}
\sum_{j=1}^{\ell}G(x_{j,a})
&\ge\sum_{j=1}^{\ell}G(t_{j,\ell})\\
&\ge\sum_{j=2}^{n}G(y_{j,n})
\ge \ell g_{\mathrm{Sz}}-C .
\end{aligned}
\tag{19}
$$

The last inequality uses (15), \(n=\ell+1\), and the boundedness of \(G\). The constant \(C\) is independent of \(m,a\).

The exact positive variational error estimate in [pade-error-rate.md](pade-error-rate.md) states, at the right source endpoint \(\xi=-p_0\),

$$
\begin{aligned}
\varepsilon_a
&:=\left|F_a(-p_0)
-\frac{A_{m,a}(-p_0)}{Q_{m,a}(-p_0)}\right|\\
&\le Ca\,\frac{4r_{W,a}}{(1-r_{W,a})^2},
\qquad
r_{W,a}=
\exp\!\left[-\sum_{j=1}^{\ell}G(x_{j,a})\right].
\end{aligned}
\tag{20}
$$

Since \(G\) has a strictly positive minimum, (19)–(20) give the new finite-\(a\) estimate

$$
\boxed{
\varepsilon_a\le Ca\exp[-2m g_{\mathrm{Sz}}+C].
}
\tag{21}
$$

This estimate concerns the entire infinite positive measure \(\mu_a\) in the actual Padé problem. Its proof never truncates that measure.

## Complete source implication

The original full-source transfer uses the exact positive error ratio and its endpoint monotonicity. Its unchanged hypotheses hold at \(\lambda=m/a\to .227\); inserting (21) gives

$$
\begin{aligned}
R_0&=4\pi\left[\sqrt\kappa+
\sqrt{\beta(\beta-\kappa)}\right],\\
R_{\mathrm{Sz}}&=R_0-2(.227)g_{\mathrm{Sz}},\\
\limsup_{a\to\infty}\frac1a
\log\left|
e^{4\pi\beta a}\langle\dot G,h^{\mathrm P}\rangle
\right|
&\le R_{\mathrm{Sz}}.
\end{aligned}
\tag{22}
$$

The actual-kernel replacement rate is below \(6.67\), the retained small-source augmented-energy rate is below \(4.524\), and both are below \(R_{\mathrm{Sz}}\). The earlier proof already includes the full signed MWK remainder, the unit atom, and every physical spin row. Thus these components have not been omitted when (21) is substituted.

The [matching derivative-energy theorem](derivative-window-energy.md) gives

$$
Q_{\beta a}(\dot G)=e^{-8\pi\beta a+o(a)}.
\tag{23}
$$

Combining (22) with (23) proves the actual quotient in (1). The existing box margin at degree \(.227a\) is unchanged because neither the Padé pair nor the compensator has been changed.

The same substitution is available in the previously proved block estimates described below. It supplies no estimate for the paired entire-wave residual of a fixed macroscopic scale separated from \(\beta\).

## Constant certificate

The only new numerical calculation is [pade-szego-bound.py](pade-szego-bound.py), run with 96-bit Arb balls and \(4096\) midpoint nodes. For its integrand

$$
f(\theta)=G(\cos\theta)
\left[\frac34+\frac14P_q(\theta)\right],
\tag{24}
$$

one has \(|f''(\theta)|\le4\) on \([0,\pi]\). Here are elementary bounds sufficient for that estimate:

$$
\begin{gathered}
0<G\le3,\qquad |G'|\le\frac35,\qquad
|G''|\le\frac3{10},\\
0<P_q\le2,\qquad
|\partial_\theta P_q|\le\frac12,\qquad
|\partial_\theta^2P_q|\le1 .
\end{gathered}
\tag{25}
$$

The derivatives of \(G\) in (25) are with respect to \(x\). They follow directly from

$$
G'(x)=-\frac{\sqrt{2p_0}}{(p_0+x)\sqrt{p_0-x}},
\qquad
G''(x)=
\frac{\sqrt{2p_0}(p_0-3x)}
{2(p_0+x)^2(p_0-x)^{3/2}}.
\tag{26}
$$

The bounds for \(P_q\) follow by differentiating its final expression in (14). Therefore \(|\partial_\theta G(\cos\theta)|\le3/5\) and \(|\partial_\theta^2G(\cos\theta)|\le9/10\). The product rule gives a bound below \(4\) in (24).

For the averaged integral \(g_{\mathrm{Sz}}=\pi^{-1}\int_0^\pi f\), the midpoint error is consequently at most \(\pi^2/(6N^2)\), \(N=4096\). The outward interval computation, including this remainder, verifies

$$
\begin{gathered}
1.7627562<g_{\mathrm{Sz}}<1.7627566,\\
R_{\mathrm{Sz}}<7.521824,\qquad
4\pi\sqrt\beta-R_{\mathrm{Sz}}>0.01799 .
\end{gathered}
\tag{27}
$$

This certificate concerns only the explicit constants in the new analytic comparison. It does not test the unresolved full inverse estimate, and no earlier certificate was rerun.

## Inherited controlled family

There are two already constructed compensators: \(w^{\mathrm P}\) in the original Padé note and its module augmentation \(w^{\mathrm B}\) in [window-block-transport.md](window-block-transport.md). They use the same actual \(Q_{m,a},A_{m,a},W_{m,a}\), hence the same improved \(\varepsilon_a\). The source in each case has its original unit atom:

$$
\nu^\bullet
=-\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
+\delta_{(\kappa a,0)}+w^\bullet\,d\omega,
\qquad
h^\bullet=(R\nu^\bullet)_{\Omega_{\beta a}},
\quad \bullet\in\{\mathrm P,\mathrm B\}.
\tag{28}
$$

No scalar multiplicity growing with \(a\) is used. The retained low block and any separately chosen threshold-anchor construction retain their established meanings. The bounds here concern the displayed source pairing and do not assert its full inverse or anchor energy bound.

For \(h^{\mathrm B}\), the following deductions are immediate substitutions into accepted estimates, without new Gram arguments. First, [large-angular-gram.md](large-angular-gram.md) proves its actual uniform Gram bound and reduces its complete source coordinates linearly to \(\varepsilon_a\), with subexponential coefficient losses. All remaining errors have rate at most \(4\pi\sqrt z\), \(5\), or \(7.15\), below \(R_{\mathrm{Sz}}\). Therefore its entire growing angular span, including its projection into the actual small spectral block, obeys

$$
\limsup_{a\to\infty}\frac1a
\log\sup_{0\ne F\in\mathcal A_a}
\frac{|\langle F,h^{\mathrm B}\rangle|}
{\sqrt{Q_{\beta a}(F)}}
\le R_{\mathrm{Sz}} .
\tag{29}
$$

Here \(\mathcal A_a\) is either span defined there, with \(\sqrt B\le M\) and \(M\log B=o(B)\), for example \(M=\lfloor B^{2/3}\rfloor\). The unchanged module source estimate also applies to the actual derivative direction in (1) with \(h^{\mathrm B}\).

Second, the Taylor remainder in [window-block-transport.md](window-block-transport.md) is superexponentially small for every \(\delta_a\to0\). Its other errors have rate below \(6.68\). Thus

$$
\limsup_{a\to\infty}\frac1a\log
\sup_{\beta-\delta_a\le\gamma\le\beta}
\frac{|\langle G_\gamma,h^{\mathrm B}\rangle|}
{\sqrt{Q_{\beta a}(G_\gamma)}}
\le R_{\mathrm{Sz}} .
\tag{30}
$$

This includes the radial endpoint. It is an individual-window statement on that continuum.

Third, a fixed positive interval requires retaining the separate Taylor-remainder cost. In the explicit recipe of [fixed-radial-window.md](fixed-radial-window.md), replace \(R_{\mathrm P}\) by \(R_{\mathrm{Sz}}\) and \(\eta\) by \(\eta_{\mathrm{Sz}}=4\pi\sqrt\beta-R_{\mathrm{Sz}}\), leaving every other constant unchanged. That recipe defines a new positive width \(\delta_{\mathrm{Sz}}\), independent of \(a\), and proves

$$
\limsup_{a\to\infty}\frac1a\log
\sup_{\beta-\delta_{\mathrm{Sz}}\le\gamma\le\beta}
\frac{|\langle G_\gamma,h^{\mathrm B}\rangle|}
{\sqrt{Q_{\beta a}(G_\gamma)}}
\le R_{\mathrm{Sz}}+\frac{\eta_{\mathrm{Sz}}}{4}
<7.526324 .
\tag{31}
$$

The accepted macroscopic Gram corollary in that note gives the same rate on its growing frequency-grid span inside each fixed compact \(\Gamma\subset[\beta-\delta_{\mathrm{Sz}},\beta)\). No claim that the newly chosen width exceeds the earlier width is made. In particular, (31) does not replace the rate on the old fixed interval by \(R_{\mathrm{Sz}}\) without re-estimating its remainder, and (29)–(31) do not extend to the modified large-scalar-atom source.
