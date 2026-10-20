# Source and contour geometry for quadratic window filters

The original normalized Bessel windows admit a single-polynomial double-contour representation. This note gives a structural obstruction for a class of its positive real saddles, an exact pruning criterion for conjugate-root quadratics, and sufficient analytic conditions for global contour dominance.

The obstruction concerns actual dominant saddle rates. A maximum-modulus envelope, a stationary point alone, or an angular grid is not substituted for an asymptotic theorem. The result does not exclude filters outside the stated branch.

## Setup and exact coefficient cost

Use the double-contour representation and determinant amplitude in [the normalization note](window-filter-normalization.md). Choose a fixed finite collection of real quadratics

$$
 Q_j(w)=(w-A_j)^2+D_j^2,\qquad A_j\ge0,\quad D_j>0,
 \qquad R_j=\sqrt{A_j^2+D_j^2},
 \tag{1}
$$

and integers $m_j\ge0$. Put

$$
 \tau_j=\frac{m_j}{a},\qquad
 \gamma=\beta-2h\sum_j\tau_j,\qquad
 \beta=\frac9{25},\qquad h>0,
 \tag{2}
$$

with $\gamma\in[0.30,0.36]$. The base scale is $B_0=\gamma a$, and the largest grid scale is exactly $\beta a$. In the original double contour, take

$$
 P_b(Z)=\prod_j Q_j(e^{-4\pi h}Z)^{m_j}.
 \tag{3}
$$

Every $Q_j(-w)$ has nonnegative coefficients. Consequently the weighted coefficient norm is exactly

$$
 e^{4\pi B_0}\sum_i|b_i|e^{4\pi hi}
 =
 e^{4\pi\gamma a}\prod_j Q_j(-1)^{m_j},
 \qquad P_b(Z)=\sum_i b_iZ^i.
 \tag{4}
$$

The original thermal norm $\sum_i|c_i|e^{-4\pi B_i}$ differs from (4) by a factor comparable to $a^{-3}$, uniformly on the fixed scale band. Thus dividing by (4) changes the true root-energy normalization only by a polynomial factor.

For comparison, a general fixed polynomial $Q$ of degree $d$, with
$M=\max_{|z|=1}|Q(z)|$, satisfies the exact inequalities

$$
 M^N\le\|Q^N\|_{\ell^1}
 \le\sqrt{dN+1}\,M^N.
 \tag{5}
$$

The first is the triangle inequality. For the second, apply Cauchy–Schwarz to the coefficient vector and Parseval to its squared norm. Hence $\log M$, rather than necessarily $\log\|Q\|_{\ell^1}$, is the exponential coefficient cost of a fixed polynomial power. For (1), $M=Q_j(-1)$ and equality of the alternating coefficient signs gives the stronger exact identity (4), including for the product.

After the normalization (4), the real part of the double-contour phase is

$$
 \begin{aligned}
 \mathcal F_x(\zeta,\eta)
 ={}&2\pi\gamma\operatorname{Re}
       (\zeta+\zeta^{-1}+\eta+\eta^{-1}-2)
       -2\pi x\operatorname{Re}(\zeta^{-1})\\
 &+\sum_j\tau_j\log
 \frac{\left|Q_j\!\left(
 e^{2\pi h(\zeta+\zeta^{-1}+\eta+\eta^{-1}-2)}
 \right)\right|}{Q_j(-1)}.
 \end{aligned}
 \tag{6}
$$

At a positive saddle $(\zeta,\eta)=(q,1)$, define

$$
 t=2\pi h(q+q^{-1}),\qquad
 z=e^t,\qquad
 u(t)=\sum_j\tau_j\log\frac{Q_j(e^t)}{Q_j(-1)}.
 \tag{7}
$$

Then the normalized saddle value is

$$
 S(x)=2\pi\gamma(q+q^{-1})-\frac{2\pi x}{q}+u(t).
 \tag{8}
$$

The logarithmic slopes are

$$
 L_j(w)=\frac{wQ_j'(w)}{Q_j(w)}
 =\frac{2w(w-A_j)}{(w-A_j)^2+D_j^2}.
 \tag{9}
$$

Stationarity at the source gives

$$
 x=(1-q^2)G,\qquad
 G=\gamma+h u'(t)
   =\gamma+h\sum_j\tau_j L_j(z).
 \tag{10}
$$

A dominant positive saddle has $G>0$ and $0<q<1$, since its $\eta$ curvature is $4\pi G$. When the nondegenerate global saddle hypotheses hold, the determinant amplitude is nonzero and positive for $q<1$. The scalar leading-source and scalar target-capacity rates are then

$$
 \Theta(x)=4\pi\sqrt x+S(x).
 \tag{11}
$$

The source endpoint is $\kappa=0.15$, and the target interval starts at $s=0.26$. Target capacity includes a scalar interval adjacent to $s$, so its exponential rate is at least $\Theta(s)$ when the saddle asymptotic holds there.

## Supporting-line obstruction

This statement applies to a general differentiable normalized radial profile $u$, not only to (7). Suppose the actual source rate is given by a dominant positive saddle $q_\kappa$ and the actual target rate by a dominant positive saddle $q_s$. Put

$$
 t_\kappa=2\pi h(q_\kappa+q_\kappa^{-1}),\qquad
 k=u'(t_\kappa),\qquad
 C=u(t_\kappa)-kt_\kappa,\qquad
 G=\gamma+hk.
 \tag{12}
$$

Assume

$$
 \boxed{
 u(t)\ge kt+C\quad(t\ge4\pi h),\qquad C\le0.
 }
 \tag{13}
$$

The first inequality is a global supporting line at the source, including the target saddle's radial argument. It is an assumption on the actual real-axis values of the filter.

Source stationarity gives $q_\kappa^2=1-\kappa/G$. Substituting (12) at the source therefore yields the exact saddle value

$$
 S(\kappa)=4\pi\sqrt{G(G-\kappa)}+C.
 \tag{14}
$$

At any positive target saddle, (13) gives

$$
 \begin{aligned}
 S(s)
 &\ge2\pi G(q_s+q_s^{-1})-\frac{2\pi s}{q_s}+C\\
 &\ge4\pi\sqrt{G(G-s)}+C
 \qquad(G>s).
 \end{aligned}
 \tag{15}
$$

The second inequality is the elementary minimum of
$2\pi Gq+2\pi(G-s)/q$.
It does not require the target saddle to minimize the actual radial phase over all positive radii.

Suppose the source reaches the root-energy threshold

$$
 \Theta(\kappa)\ge4\pi\sqrt\beta.
 \tag{16}
$$

Since $C\le0$, (14) forces

$$
 G\ge G_0:=
 \frac{\kappa+
 \sqrt{\kappa^2+4(\sqrt\beta-\sqrt\kappa)^2}}2
 =0.3005371332\ldots>s.
 \tag{17}
$$

Combining (14)–(15) gives

$$
 \Theta(s)-\Theta(\kappa)\ge
 4\pi\left[
 \sqrt s-\sqrt\kappa+
 \sqrt{G(G-s)}-\sqrt{G(G-\kappa)}
 \right].
 \tag{18}
$$

The right side is increasing in $G>s$. Indeed, the derivative of
$\sqrt{G(G-x)}$ in $G$ equals
$(2-x/G)/(2\sqrt{1-x/G})$, which is increasing in $x/G$.
At $G_0$, the right side of (18) is

$$
 0.2548232364\ldots>0.254.
 \tag{19}
$$

The strict coarse bound can also be checked directly using
$0.30053<G_0<0.30054$ and rational square-root bounds.

Therefore a branch satisfying (13) cannot both reach the root-energy threshold and have its source exceed the full target capacity. The target's scalar contribution alone has a strictly larger exponential rate.

A circular maximum-modulus envelope is convex in $\log|z|$, but this does not establish (13) for $\log|Q(e^t)|$. Replacing the actual radial value by that envelope would change the theorem's hypotheses. Branches violating the supporting-line condition, having $C>0$, or lacking a dominant positive target saddle remain outside this obstruction.

## Exact quadratic pruning criterion

For a single quadratic in (1), suppose its source slope satisfies

$$
 0\le k_j:=L_j(z_\kappa)\le2.
 \tag{20}
$$

Then the tangent to $\log Q_j(e^t)$ at $\log z_\kappa$ is a global lower support on the entire real line. To prove this, calculate

$$
 (L_j(w)-k_j)Q_j(w)
 =(2-k_j)w^2+
   2A_j(k_j-1)w-k_jR_j^2.
 \tag{21}
$$

For $0<k_j<2$, this quadratic has exactly one positive root. That root is $z_\kappa$, and the expression is negative before the root and positive after it. Thus the difference between the logarithmic profile and its source tangent decreases to zero, then increases. The endpoint cases $k_j=0,2$ follow directly from (9).

For $A_j>0$, condition (20) is equivalently

$$
 \boxed{A_j\le z_\kappa\le\frac{A_j^2+D_j^2}{A_j}.}
 \tag{22}
$$

When $A_j=0$, the slope lies strictly between zero and two for every positive $z_\kappa$, and the conclusion holds without a restriction.

The normalized tangent intercept obeys

$$
 \log\frac{Q_j(z_\kappa)}{Q_j(-1)}
 -k_j\log z_\kappa
 \le
 \log\frac{Q_j(1)}{Q_j(-1)}
 \le0,
 \tag{23}
$$

because the global support can be evaluated at $t=0$, and $A_j\ge0$ implies $Q_j(1)\le Q_j(-1)$.

Summing these supporting lines with the nonnegative coefficients $\tau_j$ proves (13) whenever every active quadratic satisfies (20). Hence:

$$
 \boxed{
 \begin{gathered}
 \text{If every active source slope belongs to }[0,2],\\
 \text{a source reaching }4\pi\sqrt\beta
 \text{ cannot exceed full target capacity}\\
 \text{on a branch with dominant positive source and target saddles.}
 \end{gathered}
 }
 \tag{24}
$$

This prunes a class with negative polynomial coefficients, beyond the positive-Laurent case. A successful mixture in the stated positive-saddle regime must contain an active quadratic with
$z_\kappa<A_j$ or
$z_\kappa>(A_j^2+D_j^2)/A_j$.
That necessary condition is not sufficient for success.

## Exact auxiliary-angle condition

There is a simple necessary test for a proposed source saddle to dominate its full product contour. Hold $\zeta=q>0$ fixed and let $\eta=e^{i\varphi}$. With

$$
 c=2\pi h(q+q^{-1}),\qquad z=e^c,\qquad
 v=e^{4\pi h(\cos\varphi-1)}
 \in[e^{-8\pi h},1],
 $$

the polynomial argument is the positive real number $zv$. The exact phase change is

$$
 \mathcal F_x(q,e^{i\varphi})-\mathcal F_x(q,1)
 =
 \frac{\gamma}{h}\log v+
 \sum_j\tau_j\log\frac{Q_j(zv)}{Q_j(z)}.
 \tag{25}
$$

Thus dominance on this auxiliary circle is equivalent to

$$
 \boxed{
 \int_v^1
 \left[\gamma+h\sum_j\tau_jL_j(zw)\right]
 \frac{dw}{w}\ge0
 \quad(e^{-8\pi h}\le v\le1).
 }
 \tag{26}
$$

Its endpoint $v=e^{-8\pi h}$ is an inexpensive necessary condition. A sufficient condition is nonnegativity of the integrand throughout the interval.

For each quadratic, its exact global minimum slope is

$$
 \min_{w\ge0}L_j(w)
 =1-\frac{R_j}{D_j}=:-m_j^\circ,
 \qquad
 w=\frac{A_jR_j}{R_j+D_j},
 \qquad m_j^\circ\ge0.
 \tag{27}
$$

Consequently the linear inequality

$$
 \gamma\ge h\sum_j\tau_jm_j^\circ
 \tag{28}
$$

is sufficient for (26). A strict margin gives a strict angular gap. It is often sharper to minimize each rational function $L_j$ only over $[ze^{-8\pi h},z]$, or to check the combined rational expression directly. Its denominator is positive on this interval, so clearing denominators reduces its sign and critical-point tests to a finite polynomial problem.

## Sufficient global product-contour bound

The following explicit criterion controls both contour angles together. At a proposed source saddle $(q,1)$, set

$$
 c=2\pi h(q+q^{-1}),\qquad
 d=2\pi h(q-q^{-1}),\qquad z=e^c,
 \qquad K=2\pi[\gamma q+(\gamma-x)/q].
 \tag{29}
$$

For $\zeta=qe^{i\theta}$ and $\eta=e^{i\varphi}$, put

$$
 y=1-\cos\theta,\qquad v=1-\cos\varphi.
 $$

The polynomial argument is $\rho e^{i\psi}$, where

$$
 \rho=z e^{-cy-4\pi hv},\qquad
 \psi=d\sin\theta.
 \tag{30}
$$

Define the explicit nonnegative constants

$$
 m_j^\circ=\frac{R_j}{D_j}-1,\qquad
 b_j^\circ=\frac{A_jR_j}{2(R_j-A_j)^2}.
 \tag{31}
$$

Then, on the entire product contour,

$$
 \boxed{
 \mathcal F_x(qe^{i\theta},e^{i\varphi})
 -\mathcal F_x(q,1)
 \le
 -\Delta_\zeta y-\Delta_\eta v,
 }
 \tag{32}
$$

where

$$
 \Delta_\zeta=
 K-c\sum_j\tau_jm_j^\circ
   -2d^2\sum_j\tau_jb_j^\circ,\qquad
 \Delta_\eta=
 4\pi\left[\gamma-h\sum_j\tau_jm_j^\circ\right].
 \tag{33}
$$

In particular,

$$
 \boxed{\Delta_\zeta>0,\qquad\Delta_\eta>0}
 \tag{34}
$$

gives the global Gaussian modulus gap required for the double-contour saddle theorem. With the stationary equations and uniform parameter margins, it also supplies positive angular curvature. The determinant's zero at $\eta=1$ is still treated by the prefactor formula in the normalization note; it is not omitted from the integral.

To prove (32), first integrate the slope lower bound in (27):

$$
 \log\frac{Q_j(\rho)}{Q_j(z)}
 \le m_j^\circ(cy+4\pi hv).
 \tag{35}
$$

For angular rotation, direct expansion gives

$$
 \begin{aligned}
 |Q_j(\rho e^{i\psi})|^2-Q_j(\rho)^2
 ={}&(1-\cos\psi)
 \left[
 4A_j\rho(\rho^2+R_j^2)
 -4R_j^2\rho^2(1+\cos\psi)
 \right]\\
 \le{}&4A_j\rho(\rho^2+R_j^2)(1-\cos\psi).
 \end{aligned}
 \tag{36}
$$

Using $\log(1+w)\le w$ gives

$$
 \log\frac{|Q_j(\rho e^{i\psi})|}{Q_j(\rho)}
 \le
 \frac{A_j\rho(\rho^2+R_j^2)}{Q_j(\rho)^2}\,\psi^2.
 \tag{37}
$$

The rational factor has the exact global maximum

$$
 \sup_{\rho>0}
 \frac{A_j\rho(\rho^2+R_j^2)}{Q_j(\rho)^2}
 =b_j^\circ.
 \tag{38}
$$

For a direct calculation, put $\rho=R_je^t$ and
$a_j=A_j/R_j<1$.
The factor becomes
$a_j\cosh t/[2(\cosh t-a_j)^2]$,
which decreases as $\cosh t$ increases from one. Finally,
$\psi^2=d^2\sin^2\theta\le2d^2y$.
Combining (35)–(38) with the base exponential's exact change
$-Ky-4\pi\gamma v$
proves (32).

The constants can be reduced without changing the proof. It suffices to take

$$
 m_j^\circ\ge
 \max\left(0,-\min_{\rho\in\mathcal I}L_j(\rho)\right),
 \qquad
 b_j^\circ\ge
 \max_{\rho\in\mathcal I}
 \frac{A_j\rho(\rho^2+R_j^2)}{Q_j(\rho)^2},
 \qquad
 \mathcal I=[ze^{-2c-8\pi h},z].
 \tag{39}
$$

For fixed $q,h,A_j,D_j$, all these constants are fixed, and (33) is affine in the weights $\tau_j$, after using (2). These are analytic sufficient constraints suitable for a bounded linear feasibility problem. Failure of (34) does not rule out contour dominance or a useful filter.

## Scope

The supporting-line obstruction and quadratic pruning are exact conditional limitations on dominant positive saddle branches. The auxiliary-angle identity is a necessary and sufficient one-dimensional test on that circle, while (34) is a conservative sufficient test on the full product contour.

None of these statements excludes a mixture with slopes outside $[0,2]$, a complex dominant saddle, a noncircular deformation, or a regime where saddle points merge. A finite unsuccessful parameter search would not establish such an exclusion.
