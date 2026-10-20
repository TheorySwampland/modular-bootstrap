# A saddle limitation and a wider transport band

The double-contour filter has a rigorous obstruction on a specified positive-saddle branch: if its normalized radial profile has a global supporting tangent at the source with nonpositive intercept, a source strong enough to reach the energy cap necessarily leaves a larger target capacity. For conjugate-root quadratics, an explicit source-slope test implies this obstruction.

A bounded phase-design pass did not produce a separating filter. It supplies no exclusion outside the proved branch. The constructive result of this pass is instead a wider-support compensator: on $[.23a,.28a]$, the actual-window weighted transport can match $\lfloor.18a\rfloor+1$ weighted moments per source row while retaining an exponential box margin greater than $.0425a$. This is progress on an admissible compensator, not a bound on its full inverse energy or a higher-gap initializer.

## Exact normalization and the saddle branch

Keep

$$
 \kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
 R_*=4\pi\sqrt\beta.
 \tag{1}
$$

Use the exact original-window double contour from [window-filter.md](window-filter.md). For conjugate-root factors

$$
 Q_j(w)=(w-A_j)^2+D_j^2,\qquad A_j\ge0,\quad D_j>0,
 \tag{2}
$$

choose multiplicities $m_j$, put $\tau_j=m_j/a$, and set

$$
 \gamma=\beta-2h\sum_j\tau_j,\qquad
 P_b(Z)=\prod_jQ_j(e^{-4\pi h}Z)^{m_j}.
 \tag{3}
$$

The scale interval must stay in a fixed compact positive range, here $\gamma\ge.30$. The exact original coefficients are
$c_i=b_i d_{32}(4\pi B_i)d_{33}(4\pi B_i)$.
Since every $Q_j(-w)$ has nonnegative coefficients, the true cost satisfies

$$
 T_a\asymp a^{-3}
 e^{4\pi\gamma a}\prod_jQ_j(-1)^{m_j}.
 \tag{4}
$$

No separate estimate of the two adjacent Bessel orders is made.

There is also a useful exact asymptotic norm formula for a general fixed polynomial. If $Q$ has degree $d$ and $M_r=\max_{|z|=r}|Q(z)|$, then

$$
 M_r^N\le\|Q^N\|_{r,1}
 \le\sqrt{dN+1}\,M_r^N.
 \tag{5}
$$

The lower bound is the triangle inequality; the upper bound is Cauchy–Schwarz for coefficients followed by Parseval on the radius-$r$ circle. Thus a general fixed power has exponential coefficient cost $\log M_r$, even when its coefficient signs do not make the norm exactly multiplicative. Formula (4) is the stronger exact product identity available for the factors (2).

At a positive saddle $(\zeta,\eta)=(q,1)$, define

$$
 t=2\pi h(q+q^{-1}),\qquad
 u(t)=\sum_j\tau_j
       \log\frac{Q_j(e^t)}{Q_j(-1)}.
 \tag{6}
$$

After normalization by (4), the phase is

$$
 S(x)=2\pi\gamma(q+q^{-1})-\frac{2\pi x}{q}+u(t),
 \qquad
 x=(1-q^2)\bigl[\gamma+hu'(t)\bigr].
 \tag{7}
$$

These are rates of the original double-contour integral only when the saddle is nondegenerate and globally dominant. The determinant contributes a nonzero fixed-order amplitude and a polynomial prefactor on that branch. It cannot be dropped to infer dominance from stationarity alone.

The [geometry analysis](window-saddle-geometry.md) proves an exact one-dimensional test for the auxiliary $\eta$ circle and explicit sufficient inequalities for global product-circle dominance. Their coefficients are rational functions of the quadratic parameters, together with fixed elementary constants. These tests can certify a proposed saddle without replacing a continuous contour by an angular grid.

## A conditional obstruction with a strict margin

Suppose the actual source rate comes from a dominant positive saddle at $x=\kappa$, and the actual target capacity has a dominant positive saddle near $x=s=.26$. At the source, put

$$
 t_\kappa=2\pi h(q_\kappa+q_\kappa^{-1}),\qquad
 k=u'(t_\kappa),\qquad
 C=u(t_\kappa)-kt_\kappa,\qquad
 G=\gamma+hk.
 \tag{8}
$$

Assume the supporting-line condition

$$
 u(t)\ge kt+C\quad(t\ge4\pi h),
 \qquad C\le0.
 \tag{9}
$$

Source stationarity then gives

$$
 S(\kappa)=4\pi\sqrt{G(G-\kappa)}+C.
 \tag{10}
$$

At any positive target saddle, the supporting line and the elementary minimum of $2\pi Gq+2\pi(G-s)/q$ give

$$
 S(s)\ge4\pi\sqrt{G(G-s)}+C
 \qquad(G>s).
 \tag{11}
$$

If the source rate $4\pi\sqrt\kappa+S(\kappa)$ reaches $R_*$, then $C\le0$ forces

$$
 G\ge G_0=
 \frac{\kappa+\sqrt{\kappa^2+
                 4(\sqrt\beta-\sqrt\kappa)^2}}2
 =0.3005371332\ldots.
 \tag{12}
$$

Subtracting (10) from (11), including the entropy weights, yields

$$
 \begin{aligned}
 \Theta(s)-\Theta(\kappa)
 &\ge4\pi\left[
 \sqrt s-\sqrt\kappa+
 \sqrt{G(G-s)}-\sqrt{G(G-\kappa)}
 \right]\\
 &\ge0.2548232364\ldots>0.254,
 \qquad \Theta(x)=4\pi\sqrt x+S(x).
 \end{aligned}
 \tag{13}
$$

The bracket increases with $G>s$. The strict coarse bound is certified by [window-saddle-check.py](window-saddle-check.py). The scalar target interval already has this larger rate, so the full spin box cannot be separated on this branch.

For the quadratics (2), the supporting-line hypothesis has a simple sufficient condition. Let $z_\kappa=e^{t_\kappa}$ and

$$
 L_j(w)=\frac{2w(w-A_j)}{(w-A_j)^2+D_j^2}.
 \tag{14}
$$

If every active factor satisfies $L_j(z_\kappa)\in[0,2]$, its logarithmic tangent is a global lower support. For $A_j>0$, this is exactly

$$
 A_j\le z_\kappa\le\frac{A_j^2+D_j^2}{A_j}.
 \tag{15}
$$

To see the support property, for $k_j=L_j(z_\kappa)\in(0,2)$,

$$
 (L_j(w)-k_j)Q_j(w)
 =(2-k_j)w^2+2A_j(k_j-1)w-k_j(A_j^2+D_j^2)
 \tag{16}
$$

has exactly one positive root, namely $z_\kappa$, and changes sign there from negative to positive. Evaluating the global support at $t=0$ bounds the normalized intercept above by $\log[Q_j(1)/Q_j(-1)]\le0$. The endpoint slopes and $A_j=0$ follow directly.

Thus a successful quadratic mixture in the dominant positive-saddle regime must contain a factor whose source slope is negative or greater than two. This is a necessary condition only. Complex dominant saddles, noncircular deformations, saddle collisions, and profiles without (9) remain outside the theorem.

## The bounded design pass

For fixed grid spacing and source and target contour radii, the normalized double-contour phase is affine in the multiplicity rates $\tau_j$. Source stationarity, the scale budget, and sampled source-dominance and target-capacity inequalities therefore form a finite linear program.

The target energy maximum can be performed exactly before angular sampling. For $r=\operatorname{Re}(\zeta^{-1})$,

$$
 \max_{s\le x\le z}\bigl(4\pi\sqrt x-2\pi rx\bigr)
 \tag{17}
$$

occurs at the clipped point $x=r^{-2}$ when $r>0$, or at $z$ when $r\le0$. This retains the whole energy band in the phase comparison. The all-spin entropy is no larger than the scalar entropy used here.

A bounded exploratory pass over positive source saddles and products of (2) found no positive source-minus-capacity margin with the source rate constrained above the cap. Its best sampled margin remained negative. This neither excludes the continuous parameter class nor proves that an unselected contour cannot work. No further finite-charge interpolation or new charge sweep was performed, and this pass is not used as evidence for the analytic obstruction (13).

The useful consequence is to separate two questions. The narrow box has a genuine signed-filter difficulty, but the original initialization problem permits a different compensator support. The next result spends that freedom on a wider explicit transport instead of presuming that a failed narrow-box design settles the full energy problem.

## A wider actual-window transport

Set

$$
 s_+=\frac{23}{100},\qquad z_+=\frac7{25},\qquad
 \lambda=\frac9{50},\qquad N=\lfloor\lambda a\rfloor.
 \tag{18}
$$

Keep the actual compressed $\beta$-window and its switching function from [window-transport.md](window-transport.md):

$$
 F_B=\mathbf1_{\Omega_B}V_B,\qquad
 q_J(E)=-(RF_B)_J(E)
       =v_B(E)+(RW_B)_J(E),\qquad B=\beta a.
 \tag{19}
$$

The same uniform exterior estimate and positive interior asymptotic apply on the larger fixed interval $[s_+,z_+]$. In particular, $q_J(E)>0$ on that target for large $a$, uniformly in all used source rows $|J|\le\kappa a$.

Let

$$
 \sigma=\mu_L^{\rm MWK}-\delta_{(\kappa a,0)},\qquad
 \xi(E)=\frac{2E/a-s_+-z_+}{z_+-s_+},\qquad
 K_N(u,v)=\sum_{n=0}^N\frac{2n+1}{2}P_n(u)P_n(v).
 \tag{20}
$$

Define the compensator, including the full MWK source and the prescribed unit atom, by

$$
 \boxed{
 w_J(E)=
 \frac{2\sqrt{E^2-J^2}}{a(z_+-s_+)q_J(E)}
 \int_{|J|}^{\kappa a}
 K_N(\xi(E),\xi(y))q_J(y)\,d\sigma_J(y)
 }
 \tag{21}
$$

on $s_+a<E<z_+a$ and $|J|\le\kappa a$, and set it to zero elsewhere.
The scalar atom is included in the signed integral. Legendre reproduction proves exactly

$$
 \int q_J(E)(E/a)^k\,d(\nu_w)_J(E)=0
 \quad(0\le k\le N),\qquad
 \nu_w=-\mu_L^{\rm MWK}+\delta_{(\kappa a,0)}+w\,d\omega.
 \tag{22}
$$

In particular,

$$
 \boxed{\langle F_B,R_\Omega\nu_w\rangle=0.}
 \tag{23}
$$

This identity uses the actual row-dependent switching function, not only its uncompressed Bessel approximation.

## Uniform box estimate on the wider band

Put

$$
 \begin{aligned}
 f_\beta(x)&=4\pi\left(\sqrt{\beta(\beta-x)}-\beta\right),\\
 \Phi(x)&=4\pi\sqrt x+f_\beta(x),\\
 g_+(x)&=\operatorname{arcosh}
             \frac{s_++z_+-2x}{z_+-s_+}.
 \end{aligned}
 \tag{24}
$$

The full-source estimate and the all-spin entropy comparison in the original transport proof give, with one uniform polynomial prefactor,

$$
 \frac{|w_J(at)|}{H_{a,J}(at)}
 \le\operatorname{poly}(a)
 \exp\left\{
 a\left[
 \sup_{0\le x\le\kappa}
       \bigl(\Phi(x)+\lambda g_+(x)\bigr)-\Phi(t)
 \right]\right\}.
 \tag{25}
$$

This estimate includes the continuous MWK remainder, the scalar atom, and the integrated spin-edge singularities. Its proof uses the same exact formula (21) and the bound
$|K_N(\xi(E),\xi(y))|\le (N+1)^2e^{Ng_+(y/a)}/2$.
Changing the two fixed target endpoints changes only the elementary phase and constants.

The source phase is increasing, since for $0<x\le\kappa$,

$$
 \begin{aligned}
 \frac d{dx}\bigl(\Phi(x)+\lambda g_+(x)\bigr)
 &=
 \frac{2\pi}{\sqrt x}
 -\frac{2\pi\sqrt\beta}{\sqrt{\beta-x}}
 -\frac{\lambda}{\sqrt{(s_+-x)(z_+-x)}}\\
 &>\frac{7\pi}{3}-\frac95>0.
 \end{aligned}
 \tag{26}
$$

Here $\sqrt\kappa<2/5$, $\sqrt{\beta-\kappa}>9/20$, and
$\sqrt{(s_+-\kappa)(z_+-\kappa)}>1/10$.
Also, $\Phi$ is strictly concave, so its target minimum occurs at an endpoint.
Consequently,

$$
 \boxed{
 |w_J(E)|\le\operatorname{poly}(a)e^{-\eta_+a}H_{a,J}(E),
 \qquad
 \eta_+=
 \min\{\Phi(s_+),\Phi(z_+)\}
 -\Phi(\kappa)-\lambda\operatorname{arcosh}(21/5).
 }
 \tag{27}
$$

The new constants are

$$
 \begin{gathered}
 \Phi(s_+)=4.2212478272\ldots,\qquad
 \Phi(z_+)=4.2581886948\ldots,\\
 \Phi(\kappa)=3.7982216631\ldots,\qquad
 \operatorname{arcosh}(21/5)=2.1137482309\ldots,\\
 \eta_+=0.04255148258\ldots>0.0425.
 \end{gathered}
 \tag{28}
$$

The strict final inequality is checked with exact rational bounds in [window-saddle-check.py](window-saddle-check.py), using Machin's formula for $\pi$, integer-square-root enclosures, and a positive Taylor lower bound proving $\cosh(2.114)>21/5$. Thus $|w|\le H_a/4$ for all sufficiently large $a$.

The degree $\lambda=.18$ is conservative for this estimate: its endpoint ceiling is

$$
 \frac{\min\{\Phi(s_+),\Phi(z_+)\}-\Phi(\kappa)}
      {\operatorname{arcosh}(21/5)}
 =0.2001308187\ldots.
 \tag{29}
$$

The smaller degree retains a strict exponential reserve.

## What the wider support changes

The new band contains the entropy maximum $x=\gamma/(1+\gamma)$ of every individually cap-relevant positive window $\gamma\in[G_0,\beta]$, since

$$
 .23<\frac3{13}
 <\frac{\gamma}{1+\gamma}
 \le\frac9{34}<.28.
 \tag{30}
$$

This explains one concrete advantage of allowing support below $.26a$. It does not exclude a signed combination of windows, whose capacity depends on cancellation across the whole band.

The proved transport increases the linear weighted-moment degree from $.10a$ on the old narrow band to $.18a$ on the wider band and cancels the same actual $\beta$-window projection exactly. The higher weighted moments have not been identified with a complete family of small-energy vectors. Ordinary row masses and the scalar square-root moment need not vanish. The remaining inverse-energy directions, the arithmetic contribution, and the fixed threshold anchor are therefore still part of the initialization problem.

No asymptotic full-box separator is proved in this batch, and no higher-gap initializer or change to the current gap interval follows from the new moment degree.
