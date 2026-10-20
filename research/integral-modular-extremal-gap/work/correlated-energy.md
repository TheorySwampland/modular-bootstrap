# A near-null witness rejects the Legendre transport

The ordinary Legendre transport from [source-energy.md](source-energy.md) fails the actual inverse-energy criterion, even though it uses all source spin rows and stays within the compensation box. This strengthens the earlier [ellipse-envelope limitation](source-ellipse.md): the present argument tests the signed source against a genuine all-spin modular null function.

Keep

$$
 \kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
 s=\frac14,\qquad z=\frac7{20},\qquad B=\beta a.
 \tag{1}
$$

Let $w_N$ be the exact denominator-one Legendre transport, of any degree sequence satisfying its box constraint eventually. With the actual full MWK clearing source, prescribed unit atom, and exact fixed-anchor objective from the source-energy note,

$$
 \boxed{
 \liminf_{a\to\infty}\frac1a\log\sqrt{\mathcal J_B(w_N)}
 \ge4\pi\left(\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right)
 =8.322115084\ldots.
 }
 \tag{2}
$$

The sufficient initialization cap is $4\pi\sqrt\beta=7.539822369\ldots$. Thus this entire ordinary Legendre transport family cannot establish the proposed $\kappa=.15$ initialization through that energy criterion. It is not an obstruction to other bounded compensators or to a sharper physical exterior estimate.

The same witness does **not** exclude the full compensation box. Its target capacity has an exponent larger than the source overlap by $0.470753221\ldots$. A compensator adapted to this witness can therefore cancel it with an exponentially small fraction of the box. The subsequent [switching-weight transport](window-transport.md) gives an explicit all-spin realization for the full MWK source and unit atom, with linearly many rowwise weighted moments and certified box slack. The remaining problem is simultaneous control of the other near-null directions.

## Exact all-spin test

Use the fixed order $\nu=32$ and $\Lambda=4\pi B$. Define

$$
 f_{\nu,B}(E)=\mathbf1_{[0,B]}(E)
 (1-E/B)^{\nu/2}I_\nu\!\left(\Lambda\sqrt{1-E/B}\right),
$$

$$
 (Hf)(e)=2\pi\int_0^\infty J_0(4\pi\sqrt{eE})f(E)\,dE,
 \qquad d_\nu=I_\nu(\Lambda)-I_{\nu+1}(\Lambda),
$$

$$
 v_B=\frac{f_{\nu,B}-Hf_{\nu,B}}{d_\nu}
       -\frac{f_{\nu+1,B}-Hf_{\nu+1,B}}{d_{\nu+1}}.
 \tag{3}
$$

The exact transform is

$$
 (Hf_{\nu,B})(E)
 =\Lambda^{\nu+1}\frac{J_{\nu+1}(\Lambda\sqrt{E/B-1})}
 {\bigl(\Lambda\sqrt{E/B-1}\bigr)^{\nu+1}},
 \tag{4}
$$

with its entire quotient continuation. In particular, below $B$ it equals $(1-E/B)^{-(\nu+1)/2}I_{\nu+1}(\Lambda\sqrt{1-E/B})$.

The [explicit-window proof](../../modular-bootstrap-kappa-bound/output/inverse-rate.md) gives the following facts using the canonical compact-column modular identity, kernel symmetry, polynomial bounds, and Gram positivity also present in the accepted input here:

$$
 Hv_B=-v_B,\qquad v_B(0)=0,\qquad
 (I+R)V_B=0,\quad (V_B)_J(E)=v_B(E),
 \tag{5}
$$

and, for $F_B=\mathbf1_{\Omega_B}V_B$,

$$
 0\le\langle F_B,P_BF_B\rangle
 \le\operatorname{poly}(B)e^{-8\pi B}.
 \tag{6}
$$

These identities retain every integer spin. For clarity about the transfer of the lemma, the odd Laguerre expansion of (3), corrected to vanish at zero, converges in a weighted $C^1$ norm because the compact seed vanishes to fixed high order at $B$. Finite odd Laguerre tests annihilate every compact-column modular completion, its threshold, and its constant term. Passing to the limit gives (5). The exterior Bessel formula gives

$$
 \sum_J\int_{\Omega_B^c}(1+E)|v_B(E)|\,d\omega_J
 \le\operatorname{poly}(B)e^{-4\pi B},
$$

and the corresponding squared bound has exponent $-8\pi B$. Writing $V_B=F_B+W_B$ and using (5) gives

$$
 \langle F_B,P_BF_B\rangle
 =\langle W_B,(I+R)W_B\rangle,
$$

which proves (6) by the accepted polynomial kernel bound. No infinite growing MWK measure is paired with $R$ in this argument.

On every compact subinterval of $0<x<\beta$, fixed-order Bessel asymptotics give a positive leading amplitude and

$$
 v_B(ax)=\operatorname{poly}(a)\,
 e^{a f_\beta(x)}(1+O(a^{-1})),\qquad
 f_\beta(x)=4\pi\left(\sqrt{\beta(\beta-x)}-\beta\right).
 \tag{7}
$$

Here the notation $\operatorname{poly}(a)$ denotes a fixed nonzero polynomial order times a positive continuous amplitude on that compact interval. An absolute upper bound with the same exponential factor holds uniformly on $0\le x\le\kappa$. The exact leading amplitude is the positive $G_\nu$ expression in the cited window proof.

## The transported source retains the witness

Let $\mu_L^{(1)}$ be the exact denominator-one low source and write

$$
 u\,d\omega=-\mu_L^{(1)}+w_N\,d\omega.
$$

The source overlap has exponent

$$
 A_a:=\langle V_B,\mu_L^{(1)}\rangle
 =\exp\left[\bigl(S+o(1)\bigr)a\right],\qquad
 S=4\pi\left(\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}-\beta\right)
 =3.798221663\ldots.
 \tag{8}
$$

Indeed, $4\pi\sqrt x+f_\beta(x)$ is strictly increasing through $0\le x\le\kappa$, because $\kappa<\beta/(1+\beta)$. The source is positive, and $v_B$ is positive on a fixed neighborhood of the endpoint for large $a$. The scalar row alone gives the endpoint lower exponent. All smaller source energies have a strict exponential deficit, and the all-spin measure and entropy bounds supply the matching upper exponent. Thus a sign change of $v_B$ close to zero cannot cancel (8).

Put

$$
 c=\frac{\sqrt s+\sqrt z}{2},\quad
 d=\frac{\sqrt z-\sqrt s}{2},\quad
 p=\sqrt\kappa,\quad
 g(x)=\operatorname{arcosh}\frac{c-\sqrt x}{d}.
$$

As proved in the ellipse note, box admissibility forces

$$
 \limsup\frac Na\le\lambda_*
 :=\frac{4\pi(\sqrt s-p)}{g(\kappa)}
 =0.740328264\ldots.
 \tag{9}
$$

The proof includes the weighted source maximum over all $x\le\kappa$, not only an endpoint necessary condition. In this range, $4\pi\sqrt x+(N/a)g(x)$ is maximized at $\kappa$, up to $o(1)$ when the degree approaches the ceiling.

The transport has the exact pairing identity

$$
 \langle V_B,w_Nd\omega\rangle
 =\int \Pi_N\widetilde v_a\!\left(\sqrt{E/a}\right)
                  d\mu_L^{(1)}(E,J),
 \tag{10}
$$

where $\Pi_N$ is Legendre projection on $[\sqrt s,\sqrt z]$ and $\widetilde v_a(t)$ is the entire continuation of the **interior formula** $v_B(at^2)$. This continuation agrees with the physical window on the source and target, both of which lie below $B$. It need not agree with the compactly defined window above $B$; only its analytic continuation is used to estimate the projection coefficients.

For a fixed ellipse radius $r$, the integral representation of $I_n(z)/z^n$ gives

$$
 \max_{t=c+d\cosh(r+i\theta)}|\widetilde v_a(t)|
 \le\operatorname{poly}(a)
 e^{4\pi a(\sqrt\beta M_\beta(r)-\beta)},
 \tag{11}
$$

where $M_\beta$ is the explicit ellipse maximum from the ellipse note. This estimate has no unknown inverse or anchor constant: it follows from the actual Bessel formula. The entire quotients remove the apparent singularities when the ellipse crosses $at^2=B$.

Choose the **smaller** radius $r=\log4<g(\kappa)$. The positive-coefficient cubic argument of the ellipse note, now at this radius, proves

$$
 M_\beta(\log4)
 =\sqrt{\beta-p_r^2},\qquad
 p_r=c-\frac{17d}{8}
 =0.448470512\ldots,
$$

$$
 M_\beta(\log4)=0.398590265\ldots.
 \tag{12}
$$

Analytic Legendre coefficient bounds and $|P_n(-\cosh g)|\le e^{ng}$ therefore give

$$
 \left|\Pi_N\widetilde v_a(\sqrt x)\right|
 \le\operatorname{poly}(a,N)
 \exp\left[4\pi a(\sqrt\beta M_\beta(r)-\beta)
                      +N(g(x)-r)\right]
 \tag{13}
$$

for every source $0\le x\le\kappa$. The partial sum, rather than its remainder, is being bounded here; this is why $r<g(\kappa)$ is useful.

Combine (10), (13), and the weighted source maximum from (9). The transported contribution has exponent at most $S-\eta$, where

$$
 \eta=4\pi\sqrt\beta
       \left[\sqrt{\beta-\kappa}-M_\beta(\log4)\right]
       -\lambda_*\left[g(\kappa)-\log4\right]
 =0.059942876\ldots>0.
 \tag{14}
$$

A coarse strict certificate uses $\lambda_*<.75$, $g(\kappa)<1.914$, $\log4>1.386$, $\sqrt{\beta-\kappa}>.4582$, and $M_\beta(\log4)<.3987$. Together with $\pi>3.14$, these give $\eta>.052392$. The [constant checker](correlated-energy-check.py) verifies these finite inequalities with rational Taylor bounds.

It follows that the **actual signed source**, with all its spinning rows, obeys

$$
 |\langle F_B,u\rangle|
 =\exp\left[\bigl(S+o(1)\bigr)a\right].
 \tag{15}
$$

Thus the ordinary polynomial transport leaves this genuine near-null direction essentially unchanged.

## Transfer to the actual energy and anchor

Energy Cauchy–Schwarz and (6), (15) imply

$$
 \|P^{-1/2}u\|
 \ge\operatorname{poly}(a)^{-1}e^{(S+4\pi\beta)a}.
 \tag{16}
$$

The full source-energy objective uses $Ru$, not $u$. Their relation is exact:

$$
 Ru=(P-I)u,
 \qquad
 \|P^{-1/2}Ru\|
 \ge\|P^{-1/2}u\|-\|P^{1/2}u\|.
 \tag{17}
$$

The refined Legendre estimate gives

$$
 \|u\|\le\operatorname{poly}(a)
 e^{[4\pi\sqrt\kappa+(N/a)g(\kappa)]a}
 \le e^{(2\pi+o(1))a}.
 \tag{18}
$$

This is an $L^2(d\omega)$ bound: the scalar source vanishes at zero, and the target is separated from every used spin edge. Since $\|P\|$ is polynomial in $B$, the second term in (17) has rate at most $2\pi=6.283185307\ldots$, strictly below $S+4\pi\beta=8.322115084\ldots$. Hence the induced leading source retains the lower exponent (2).

For the actual MWK initialization, its induced source is

$$
 h_{\nu_w}=Ru-R\mu_L^{\rm rem}+R\delta_{(b,0)}.
$$

The already established fixed-$q$ bounds in the source-energy note give root inverse-energy rates below $6.014884$ for these two additional terms. Reverse triangle inequality in the same $P^{-1}$ norm therefore preserves (2). Finally,

$$
 \mathcal J_B(w)
 =\|P^{-1/2}h_{\nu_w}\|^2
       +|6-z_{\nu_w}|^2Q(\theta)
 \ge\|P^{-1/2}h_{\nu_w}\|^2.
$$

The threshold anchor cannot cancel this first positive term. The conclusion holds for the exact fixed anchor already chosen; no anchor or observation parameter is taken to a limit after $a$.

## Capacity of the full box

Let $T$ contain the scalar target interval $[sa,za]$, and let $h=H_a/4$. The support may be the original rows $|J|\le\kappa a$ or every physical row in that energy interval. For either choice,

$$
 C_a:=\int_T h\,|v_B|\,d\omega,
 \qquad
 \lim_{a\to\infty}\frac1a\log C_a
 =\max_{s\le x\le z}\left[4\pi\sqrt x+f_\beta(x)\right].
 \tag{19}
$$

The scalar row supplies the lower bound, while the scalar entropy is the upper bound for every spin. The maximum occurs at

$$
 x_* =\frac{\beta}{1+\beta}=\frac9{34}
 =0.264705882\ldots\in(s,z),
$$

and gives

$$
 \lim\frac1a\log C_a
 =4\pi\left(\sqrt{\beta(1+\beta)}-\beta\right)
 =4.268974884\ldots.
 \tag{20}
$$

Its surplus over (8) is $0.470753221\ldots$. Consequently this witness has ample cancellation capacity inside the full box.

This conclusion also applies to the actual dual switching function $(RF_B)_J(E)$. The exact null relation gives $RF_B=-V_B-RW_B$. The exterior estimate used in (6) implies $RW_B=\operatorname{poly}(a)e^{-4\pi B}$ on the compact target. It is exponentially smaller than $v_B$ there. Thus replacing $v_B$ by $RF_B$ in (19) leaves its exponent unchanged.

For a concrete single-test correction, choose a fixed smooth nonnegative bump $\chi(E-x_*a)$ of bounded width in the scalar row. Put $h_*=h\chi$ and define

$$
 w_*(E,0)=t_a h_*(E)\operatorname{sgn}(RF_B)_0(E),\qquad
 t_a=-\frac{\langle F_B,R\nu_0\rangle}
 {\int h_*|(RF_B)_0|\,d\omega_0},
 \quad \nu_0=-\mu_L^{\rm MWK}+\delta_{(b,0)}.
 \tag{21}
$$

Take $0\le\chi\le1$ and a bump nonzero near its center. Then (21) cancels the exact dual projection, and

$$
 |t_a|=\exp[-(0.470753221\ldots+o(1))a].
 \tag{22}
$$

Hence $|w_*|\le H_a/4$ eventually, with exponential slack. It controls one exact inverse-energy test and supplies no full-energy upper bound. In particular, its scalar support does not address the independent angular null tests. The latter limitation motivates compensation adapted to a family of thermal and angular windows, rather than returning to ordinary monomial transport.
