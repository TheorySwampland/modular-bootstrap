# Uniform row mass and boosted density

Exact modularity controls proportional energy windows uniformly on every closed subcone of the physical spin cone. An arbitrarily narrow positive Lorentz smoothing consequently supplies a uniform exponential density lower bound on every high-energy spin row, including arbitrarily close to the spin edge. This removes the separate onset threshold for each fixed row in the earlier mesh statement.

The key is to shift the angular contour to unequal positive chiral temperatures. Its row-dependent exponential factor occurs in both the main term and the error and must be retained. The restriction $|J|/E<0.836095\ldots$ obtained by estimating on an unshifted contour is unnecessary.

The input is the positive primary measure $\nu$ of an admissible real spectrum at one fixed $a\ge4$, with shifted gap at least $\kappa a>0$. The [entry](../ENTRY.md) was read in full. The new deduction uses the convergent [Gaussian identity](spectral-input.md), equation (5), and the positive denominator-one reference $\mu_a$ in [relative crossing](relative-crossing.md). Constants below may depend on this fixed input. These are new analytic deductions, without separate independent review.

The result does not construct a canonical-vacuum integral spectrum. The boost transforms the polar vacuum; restoring it while solving the full nonlinear rounding equation remains necessary. The gap loss of the positive smoothing can, however, be made arbitrarily small.

## Shifted row comparison

Put

$$
P_\nu(p,q)=\int e^{-\pi p(E+J)-\pi q(E-J)}\,d\nu(E,J),
\qquad
P_{\nu,J}(y)=\int e^{-2\pi yE}\,d\nu_J(E).
\tag{1}
$$

The Gaussian identity at zero frequency says

$$
P_\nu(p,q)+V_a(p,q)
=(pq)^{-1/2}\{P_\nu(p^{-1},q^{-1})+V_a(p^{-1},q^{-1})\},
\quad
V_a(p,q)=e^{\pi a(p+q)}(1-e^{-2\pi p})(1-e^{-2\pi q}).
\tag{2}
$$

It holds for $\Re p,\Re q>0$, with the positive-real branches continued analytically. Fix real $p,q>0$, and write

$$
y=(p+q)/2,\qquad h=(p-q)/2,\qquad p_x=p-ix,\quad q_x=q+ix.
\tag{3}
$$

The angular coefficient on the direct side is $e^{-2\pi hJ}P_{\nu,J}(y)$. The all-real-line coefficient of the transformed vacuum is $e^{-2\pi hJ}P_{\mu,J}(y)$. Indeed, put $z=x+ih$. The reference identity at equal temperature becomes an integral along $\operatorname{Im}z=h$; move it to the real line inside $|\operatorname{Im}z|<y$. The two vacuum null differences make its integrand $O(|\Re z|^{-3})$ uniformly on this finite strip, so the vertical sides vanish. The factor from the angular exponential is precisely $e^{-2\pi hJ}$. This also follows directly from the explicit positive reference density.

Subtracting these coefficients gives the exact ordinary-convergent identity

$$
\begin{aligned}
P_{\nu,J}(y)-P_{\mu,J}(y)
=e^{2\pi hJ}\bigg[&
\int_{-1/2}^{1/2}e^{-2\pi iJx}(p_xq_x)^{-1/2}
P_\nu(p_x^{-1},q_x^{-1})\,dx\\
&-\int_{-1/2}^{1/2}e^{-2\pi iJx}V_a(p_x,q_x)\,dx\\
&-\int_{|x|>1/2}e^{-2\pi iJx}(p_xq_x)^{-1/2}
V_a(p_x^{-1},q_x^{-1})\,dx\bigg].
\end{aligned}
\tag{4}
$$

Fix $R\ge1$, and assume $0<p,q\le1/2$ and $R^{-1}\le p/q\le R$. Then there is a constant $C_{a,\nu,R}$ such that

$$
\boxed{
|P_{\nu,J}(y)-P_{\mu,J}(y)|
\le \frac{C_{a,\nu,R}}{pq}
\exp\!\left[
\pi(p-q)J+\pi a\left(4p+4q+\frac1{4p}+\frac1{4q}\right)
\right].
}
\tag{5}
$$

Here the constant is independent of the integer row. To prove the bound, set $s_p=p/(p^2+x^2)$ and $s_q=q/(q^2+x^2)$. Their ratio lies in $[R^{-1},R]$. If both are at most one, positivity and (2) imply

$$
P_\nu(s_p,s_q)
\le(s_ps_q)^{-1/2}
\left[P_\nu(1,1)+e^{\pi a(1/s_p+1/s_q)}\right].
$$

The subtracted direct vacuum is positive here and can be discarded. On $|x|\le1/2$,

$$
\frac1{s_p}+\frac1{s_q}
=p+q+x^2\left(\frac1p+\frac1q\right)
\le p+q+\frac1{4p}+\frac1{4q}.
$$

The product of the two prefactors is $|p_xq_x|^{1/2}/\sqrt{pq}\le C/\sqrt{pq}$. If instead one of $s_p,s_q$ is greater than one, both are greater than $1/R$, so positivity bounds the primary transform by the fixed finite number $P_\nu(1/R,1/R)$; its outside prefactor is at most $(pq)^{-1/2}$. This bounds the first integral of (4).

The direct vacuum integral has absolute value at most $4e^{\pi a(p+q)}$ and vanishes unless $J\in\{0,1,-1\}$. In the exterior integral, the two length-two null differences yield the pointwise majorant

$$
4\pi^2|p_xq_x|^{-3/2}e^{\pi a(s_p+s_q)}
\le4\pi^2|x|^{-3}e^{4\pi a(p+q)},\qquad |x|\ge1/2.
$$

It is integrable. Multiplying all three bounds by the same positive factor $e^{\pi(p-q)J}$ proves (5). In particular, this factor cannot be replaced by one when it is exponentially small.

## Uniform thermal saddle

Define

$$
S_a(E,J)=2\pi\sqrt a\left(\sqrt{E+J}+\sqrt{E-J}\right),
\qquad
k(j)=\frac12\left[(1+j)^{-1/2}+(1-j)^{-1/2}\right].
\tag{6}
$$

At observation energy $X$ and integer $J=jX$ choose

$$
p=\frac{\sqrt a}{\sqrt{X+J}},\qquad
q=\frac{\sqrt a}{\sqrt{X-J}},\qquad
 y_X(j)=\frac{p+q}2=\frac{\sqrt a\,k(j)}{\sqrt X}.
\tag{7}
$$

For every fixed $\theta<1$, the ratio $p/q$ stays in a compact positive interval when $|J|\le\theta X$. The positive reference density has

$$
\log\frac{d\mu_{a,J}}{dE}
=S_a(E,J)+O_{a,\theta}(\log E)
\tag{8}
$$

uniformly on a closed subcone. Its two vacuum null differences are exponentially negligible relative to the leading hyperbolic cosines there. Their spin-edge zeros make the density integrable at the endpoint.

With $E=Xe$, the reference thermal exponent divided by $2\pi\sqrt{aX}$ is

$$
\sqrt{e+j}+\sqrt{e-j}-k(j)e.
\tag{9}
$$

Its unique maximum is at $e=1$. For $|j|\le\theta<1$, the saddle stays a fixed distance from the spin edge and its curvature is uniformly nonzero. Outside any fixed relative neighborhood, the exponent has a uniform loss; the explicit reference density supplies polynomial majorants at the edge and at infinity. Integrating above and below near the saddle therefore gives the uniform estimate

$$
\begin{aligned}
\log P_{\mu,J}(y_X(j))
&=S_a(X,J)-\pi(p+q)X+O_{a,\theta}(\log X)\\
&=\pi a\left(\frac1p+\frac1q\right)
+\pi(p-q)J+O_{a,\theta}(\log X).
\end{aligned}
\tag{10}
$$

The algebra in the second line uses $a/p=p(X+J)$ and $a/q=q(X-J)$. Comparing (5) with (10), the difference between their exponential terms is

$$
\frac{3\pi a}{4}\left(\frac1p+\frac1q\right)
-4\pi a(p+q)\ge\delta_{a,\theta}\sqrt X
\tag{11}
$$

for all sufficiently large $X$, uniformly in the rows. Thus for every $\theta<1$ there are $\delta>0$, $C,M,X_0$ such that

$$
\boxed{
\left|\frac{P_{\nu,J}(y_X(j))}
{P_{\mu,J}(y_X(j))}-1\right|
\le C X^M e^{-\delta\sqrt X},
\qquad X\ge X_0,\quad |J|\le\theta X.
}
\tag{12}
$$

This is a relative estimate for positive-temperature row sums, obtained from an absolutely convergent shifted-contour identity. It does not assume complex-angular vacuum dominance for the full spectrum.

## Proportional-window count

**Theorem 1.** Fix $0<\alpha<\beta$ and $\theta<1$. Then

$$
\boxed{
\sup_{\substack{J\in\mathbb Z\\|J|\le\theta\beta X}}
\frac{\left|
\log\nu_J([\alpha X,\beta X])-S_a(\beta X,J)
\right|}{\sqrt X}
\longrightarrow0
\qquad(X\to\infty).
}
\tag{13}
$$

Every mass inside the logarithm is positive once $X$ is sufficiently large. The convergence is also uniform when $\alpha,\beta$ vary over a compact set with $\alpha>0$ and $\beta-\alpha>0$.

For the upper bound, use the saddle temperature corresponding to endpoint energy $\beta X$ and the same spin:

$$
\nu_J([\alpha X,\beta X])
\le e^{2\pi y\beta X}P_{\nu,J}(y).
\tag{14}
$$

Equations (5) and (12) give

$$
\log\nu_J([\alpha X,\beta X])
\le S_a(\beta X,J)+O(\log X)
\tag{15}
$$

uniformly in the specified rows. This upper bound also applies to the cumulative mass $\nu_J([0,\beta X])$.

For the lower bound, choose a small fixed $\varepsilon>0$ with

$$
\alpha<\beta-2\varepsilon,
\qquad
\frac{\theta\beta}{\beta-\varepsilon}<\theta_1<1.
\tag{16}
$$

Take the saddle temperature $y_0$ at
$X_*=(\beta-\varepsilon)X$. Positive-measure Chernoff estimates at temperatures $(1+\eta)y_0$ and $(1-\eta)y_0$, for a sufficiently small fixed $\eta>0$, show that

$$
\int_{E\notin[(\beta-2\varepsilon)X,\beta X]}
e^{-2\pi y_0E}\,d\nu_J(E)
\le e^{-c_\varepsilon\sqrt X}P_{\nu,J}(y_0).
\tag{17}
$$

To justify using (12) at both changed temperatures, their reference saddles vary continuously with $\eta$ and remain in a fixed strict subcone $|J|/E<1$, uniformly in the rows in (13). The logarithmic reference Laplace transform is smooth in these compact parameters. Its derivative with respect to $2\pi y$ is minus the saddle energy at leading order. Thus the upper-tail Chernoff exponent has leading linear change proportional to $X_*-\beta X<0$, and the lower-tail exponent to $(\beta-2\varepsilon)X-X_*<0$. Choosing $\eta$ small makes both changes uniformly negative; the $O(\log X)$ Laplace errors and exponentially small actual-input errors are absorbed. This proves (17).

At least half the thermal row mass is consequently in the indicated central interval for all sufficiently large $X$. Removing its Boltzmann factor at the lower endpoint gives

$$
\begin{aligned}
\log\nu_J([\alpha X,\beta X])
&\ge S_a(X_*,J)
-2\pi y_0\varepsilon X-O(\log X)\\
&\ge S_a(\beta X,J)-C_{a,\theta,\alpha,\beta}
\varepsilon\sqrt X-O(\log X).
\end{aligned}
\tag{18}
$$

The derivative of $S_a(E,J)$ is uniformly $O(X^{-1/2})$ on this subcone. Let $X\to\infty$, then $\varepsilon\downarrow0$. Equations (15) and (18) prove (13). All choices remain uniform over the stated compact families of endpoints.

Unlike a statement at each fixed $J$, (13) allows the row itself to change with $X$. No density of the original input is assumed.

## Boosted density on a growing cone

Let $w$ be an even continuous probability density supported on $[-T,T]$, with $T>0$, positive on the open interval. Apply the positive Lorentz smoothing to $\nu$, and denote its ordinary row density by $\rho_{w,J}(E)$.

For $J\ne0$, set $j=|J|$ and write $E=j\cosh r$, $e=j\cosh u$. The exact formula is

$$
\rho_{w,J}(E)
=\frac1{2\sqrt{E^2-j^2}}
\int\left[
w\left(\frac{u-r}{2}\right)
+w\left(\frac{u+r}{2}\right)
\right]\,d\nu_J(e).
\tag{19}
$$

It is the density formula in [edge transfer](edge-transfer.md), not an assumed pointwise density for $\nu$. The scalar row has the corresponding logarithmic energy formula.

The largest source energy in (19) is

$$
e_+(E,J)=E\cosh(2T)+\sqrt{E^2-J^2}\sinh(2T).
\tag{20}
$$

For $0\le\lambda\le1$, define

$$
d_T(\lambda)=\cosh(2T)+\sqrt{1-\lambda^2}\sinh(2T),
\qquad
q_T(\lambda)=\frac{\lambda}{d_T(\lambda)}.
\tag{21}
$$

The latter is increasing in $\lambda$. For $\lambda>0$ it is also
$q_T(\lambda)=\operatorname{sech}(\operatorname{arcosh}(1/\lambda)+2T)$.

**Theorem 2.** Fix any $T>0$ and any $\theta_{\rm out}\in(0,1]$. Then

$$
q_T(\theta_{\rm out})\le q_T(1)=\operatorname{sech}(2T)<1.
\tag{22}
$$

For every $\epsilon>0$, there is an $E_0$ independent of the integer row such that, for almost every $E\ge E_0$ with $|J|\le\theta_{\rm out}E$ and $E>|J|$,

$$
\boxed{
\rho_{w,J}(E)\ge
\exp\left[
2\pi\sqrt a\,e^T
\left(\sqrt{E+J}+\sqrt{E-J}\right)
-\epsilon\sqrt E
\right].
}
\tag{23}
$$

If $\theta_{\rm out}<1$, the logarithm of the density equals the displayed Cardy expression up to $o(\sqrt E)$ uniformly in the same cone. When $\theta_{\rm out}=1$, only the lower bound is claimed arbitrarily close to the edge: the density's explicit inverse square-root edge factor can contribute additional growth.

For the proof, choose a small fixed $\delta>0$ and restrict the first summand of (19) to

$$
T-2\delta\le\frac{u-r}{2}\le T-\delta.
\tag{24}
$$

Take $\delta<T/3$. The minimum of $w$ on that compact interval is positive. The two source energy endpoints are

$$
e_\pm^\delta
=E\cosh(2t_\pm)
+\sqrt{E^2-J^2}\sinh(2t_\pm),
\quad
t_-=T-2\delta,\quad t_+=T-\delta.
\tag{25}
$$

Their ratios to $E$ vary over a compact positive set, and their difference is at least a fixed positive multiple of $\delta E$, uniformly even as $|J|/E\to1$. The strict interior-cone condition in (22) persists at $t_+$ for every sufficiently small $\delta$. Theorem 1 therefore gives a uniform lower bound for the source mass in this proportional window. The prefactor in (19) is at least $1/(2E)$, so

$$
\log\rho_{w,J}(E)
\ge S_a(e_+^\delta,J)-o(\sqrt E)-O(\log E).
\tag{26}
$$

The exact identity

$$
\sqrt{e_+(E,J)+J}+\sqrt{e_+(E,J)-J}
=e^T\left(\sqrt{E+J}+\sqrt{E-J}\right)
\tag{27}
$$

follows by squaring
$\sqrt{E\pm J}\cosh T+\sqrt{E\mp J}\sinh T$.
Replacing $T$ by $T-\delta$ gives the analogous expression in (26). Letting $\delta$ decrease after choosing the desired error proves (23), uniformly in the output cone. The same proof on the scalar row uses source energies between $Ee^{2(T-2\delta)}$ and $Ee^{2(T-\delta)}$.

For the upper bound when $\theta_{\rm out}<1$, the prefactor in (19) is $O(E^{-1})$ uniformly, and the integrand is bounded by $2\|w\|_\infty$. Every contributing source energy is at most $e_+(E,J)$. The cumulative version of (15), applied at that endpoint, bounds its row mass by $\exp[S_a(e_+,J)+O(\log E)]$. Equations (22) and (27) then give the matching upper rate.

## All-row mesh and remaining obstruction

Taking $\theta_{\rm out}=1$ is allowed for every fixed $T>0$. The source window remains in the closed subcone

$$
\frac{|J|}{e_+^\delta}\le\operatorname{sech}(2(T-\delta))<1,
\tag{28}
$$

uniformly even for output points arbitrarily close to $E=|J|$. The threshold may depend strongly on $T$; no bound uniform as $T\downarrow0$ is claimed.

Since $\sqrt{E+J}+\sqrt{E-J}\ge\sqrt{2E}$ on the physical cone, (23) gives the simple uniform bound

$$
\rho_{w,J}(E)\ge
\exp\left[
\left(2\pi\sqrt{2a}\,e^T-\epsilon\right)\sqrt E
\right]
\tag{29}
$$

for every integer row at sufficiently large physical energy. The threshold is independent of $J$.

Consequently the distinct unit-quantile nodes have, on every fully contained high-energy cell, the common mesh bound

$$
x_{J,i+1}-x_{J,i}
\le C_c e^{-c\sqrt{x_{J,i}}},
\qquad
c<2\pi\sqrt{2a}\,e^T.
\tag{30}
$$

This follows directly by integrating the density lower bound across a cell of mass one; a harmless reduction of $c$ absorbs the variation of $\sqrt E$ over the cell. On $E\ge|J|+1$, and above a fixed gap-slack threshold, the energy-movement scale may be fixed at $1/2$. Any fixed polynomially weighted cell mass is then eventually smaller than that squared scale, uniformly in $J$.

Equation (30) removes the separate onset threshold for each fixed row in [spinning innovation](spinning-innovation.md). It does not by itself prove an all-angular sampling or source inequality; row-trace nulls and the corresponding quotient remain essential. It also makes no uniform movement-slack assertion for the first quantiles arbitrarily close to $E=|J|$.

The gap of the boosted positive measure is guaranteed to be at least $e^{-2T}$ times the original shifted gap. Since $T>0$ is arbitrary, this particular loss can be made arbitrarily small before taking the large-energy limit. It no longer imposes a fixed loss of gap slope.

The polar vacuum is transformed by the same operation. Equations (23) and (30) therefore provide a uniform supply of integer-quantile nodes and do not prove $\gamma_{\mathbb Z}=\gamma_{\mathbb R}$. Canonical vacuum restoration, an all-angular source estimate in the row-trace quotient, and a convergent nonlinear correction must still be supplied. The companion [trace quotient](trace-quotient.md) addresses the second of these at the level of a conditional node frame.
