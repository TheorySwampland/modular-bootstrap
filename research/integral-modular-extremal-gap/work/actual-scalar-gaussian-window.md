# Actual scalar Gaussian error for a cold window

The positive scalar shaped-radius Gaussian rule with $n/a=.66$ has an actual order-$32$ cold-window discrepancy of upper limiting exponential rate $8.1014197206\ldots$, strictly above the exterior reserve $4\pi\sqrt{.36}=7.5398223686\ldots$. The discrepancy retains both terms $Hf-f$ of the window. Its leading term is an oscillating pair of nonzero complex saddle contributions; a positive-series argument is not used.

This is a scalar-row quadrature statement. It does not by itself prove a lower bound for the full all-spin inverse source: other spin rows are present in that source pairing. The statement also concerns this Gaussian rule, not every positive moment design.

The [entry](../ENTRY.md) was read in full. The target and exact source are [positive quadrature source](positive-quadrature-source.md). The elementary contour calculation is [Gaussian cold saddle contour](gaussian-cold-saddle-contour.md). The orthogonal-polynomial step below is a direct hard-edge/soft-edge Riemann--Hilbert adaptation, using the standard Bessel and Airy constructions presented in [Vanlessen, Section 3](https://arxiv.org/pdf/math/0504604). The source paper proves Laguerre-type asymptotics; the exact canonical prefactor and finite inactive endpoint are handled explicitly below, rather than attributed to its theorem. This new deduction awaits independent review.

## Scalar statement

Fix

$$
L=\frac35,\qquad \beta=L^2,\qquad
\lambda=4\pi,\qquad \alpha=\frac{33}{50},\qquad
a_n=\frac n\alpha,\qquad C_n=\beta a_n.
\tag{ASG-1}
$$

The exact scalar canonical measure, in $u=\sqrt{E/a}$, is

$$
d\mu_a(u)=w_a(u)\,du,
\qquad
w_a(u)=\frac{16\sinh^2(A_a u)\sinh^2(B_a u)}u,
\quad 0\le u\le L,
\qquad
A_a=\pi a(1+\sqrt{1-2/a}),\quad
B_a=\pi a(1-\sqrt{1-2/a}).
\tag{ASG-2}
$$

Let $Q_{n,a}$ be its $n$-point positive Gaussian rule. Use the actual normalized cold window

$$
F_a(u)=\frac{e^{\lambda C}}{d_m(\lambda C)}
\left[Hf_{m,C}(a u^2)-f_{m,C}(a u^2)\right],
\qquad m=32,
\qquad d_m(t)=I_m(t)-I_{m+1}(t).
\tag{ASG-3}
$$

Only its values $0\le u\le L$ are used. On this interval the compact term equals its entire power-series expression, so that expression provides a valid complex continuation for the Gaussian error formula. No continuation of the physical compact support is asserted.

There is a nonzero complex constant $A_*$ such that, along (ASG-1),

$$
\int_0^L F_{a_n}\,d\mu_{a_n}-Q_{n,a_n}(F_{a_n})
=a_n^{1/2}e^{G a_n}
\left[2\operatorname{Re}(A_*e^{i\omega a_n})+O(a_n^{-1})\right],
\tag{ASG-4}
$$

where

$$
G=8.1014197206354\ldots,
\qquad \omega=-.1214120811294\ldots.
\tag{ASG-5}
$$

In particular,

$$
\limsup_{n\to\infty}a_n^{-1}
\log\left|\int F_{a_n}\,d\mu_{a_n}-Q_{n,a_n}(F_{a_n})\right|
=G>4\pi\sqrt\beta.
\tag{ASG-6}
$$

The fixed choice $.66<\pi(\sqrt\beta-\sqrt{.15})$ lies strictly in the proven positive-gap regime. The charge family removes any floor-function convention from the leading prefactor.

## Exact Gaussian resolvent and its asymptotic

Let $p_{n,a}$ be the monic orthogonal polynomial and set

$$
q_{n,a}(z)=\int_0^L\frac{p_{n,a}(u)}{z-u}\,d\mu_a(u).
$$

The Gaussian resolvent error is exactly

$$
\mathscr E_{n,a}(z)
=\int_0^L\frac{d\mu_a(u)}{z-u}
-\sum_{r=1}^n\frac{\omega_r}{z-u_r}
=\frac{q_{n,a}(z)}{p_{n,a}(z)}
=\frac{\displaystyle\int_0^L\frac{p_{n,a}(u)^2}{z-u}\,d\mu_a(u)}{p_{n,a}(z)^2}.
\tag{ASG-7}
$$

The last equality follows because the difference quotient of $p_{n,a}$ has degree $n-1$. The first equality follows from polynomial division and Gaussian exactness.

Put

$$
d=L-\frac{4\alpha}{\lambda}=.3899154751\ldots,
\qquad
z(w)=L-\frac\alpha\lambda(w+2+w^{-1}),\quad |w|>1,
$$

and define, with consistent logarithmic branches,

$$
W(z(w))=\lambda L-2\alpha(1+w^{-1}+\log w).
\tag{ASG-8}
$$

For $a=n/\alpha$, $e^{aW}$ is single-valued outside $[d,L]$. On fixed compact sets away from this active interval, including boundary values on compact subintervals of the inactive interval $(0,d)$,

$$
\mathscr E_{n,a}(z)=\mathcal A(z)e^{aW(z)}(1+O(a^{-1})),
\tag{ASG-9}
$$

where $\mathcal A$ is analytic and nonzero at every finite point outside $[d,L]$. The statement at the inactive real interval is understood on its two banks; their exponentially smaller difference is the original measure jump.

Here are the details needed to adapt the standard asymptotic to the exact weight. Write

$$
w_a(u)=e^{\lambda a u}h_a(u),\qquad
h_a(u)=\frac{4e^{(2A_a-\lambda a)u}
(1-e^{-2A_a u})^2\sinh^2(B_a u)}u.
\tag{ASG-10}
$$

On a fixed complex neighborhood of $[d,L]$, $h_a$ is analytic and nonzero for all large $a$, and

$$
h_a(u)=h(u)(1+O(a^{-1})),\qquad
h(u)=\frac{(1-e^{-2\pi u})^2}{u},
\tag{ASG-11}
$$

uniformly together with each fixed number of derivatives. On the inactive physical interval $[0,d]$, $h_a$ is uniformly bounded; its zero and charge-dependent derivatives at $0$ do not affect an exponentially small jump estimate.

The equilibrium density for the linear external field is explicitly

$$
\rho_{\rm eq}(u)=\frac{\lambda}{2\pi\alpha}
\sqrt{\frac{u-d}{L-u}}\,\mathbf1_{[d,L]}(u).
\tag{ASG-12}
$$

It has a regular soft edge at $d$, a regular hard edge of order zero at $L$, and a strict variational inequality on every compact subset of $[0,d)$. If $g(z)=\int\log(z-u)\rho_{\rm eq}(u)\,du$ and $\ell$ is its equilibrium constant, then $W=\alpha\ell-2\alpha g$; this gives (ASG-8), with real boundary value $\operatorname{Re}W(u)=\lambda u$ on $[d,L]$.

For completeness, the Riemann--Hilbert argument uses the following transformations. The orthogonal-polynomial matrix has $Y_{11}=p_{n,a}$ and $Y_{12}=-q_{n,a}/(2\pi i)$. The $g$ transformation and lens opening give the outer jump
$\left(\begin{smallmatrix}0&h_a\\-h_a^{-1}&0\end{smallmatrix}\right)$ on $[d,L]$. Its solution is

$$
N_a(z)=D_{a,\infty}^{\sigma_3}
\begin{pmatrix}
\frac{r+r^{-1}}2&\frac{r-r^{-1}}{2i}\\
-\frac{r-r^{-1}}{2i}&\frac{r+r^{-1}}2
\end{pmatrix}
D_a(z)^{-\sigma_3},
\quad
r(z)=\left(\frac{z-L}{z-d}\right)^{1/4},
\tag{ASG-13}
$$

where $D_a$ is the nonvanishing Szegő function with $D_{a,+}D_{a,-}=h_a$ and positive value at infinity. The branch of $r$ tends to one at infinity. Formula (ASG-11) gives $N_a=N+O(a^{-1})$ on compact sets outside the active interval.

One explicit definition is
$D_a(z)=\exp\left[\frac{\sqrt{(z-d)(z-L)}}{2\pi}\int_d^L\frac{\log h_a(t)}{(z-t)\sqrt{(L-t)(t-d)}}\,dt\right]$,
where the square root is asymptotic to $z$ at infinity and $\log h_a$ is real on the active interval. This formula also makes the limiting, analytic, and nonvanishing properties immediate.

The usual Airy construction at $d$ and order-zero Bessel construction at $L$ match $N_a$ with error $O(a^{-1})$ on fixed disk boundaries. Their conformal maps are regular because the density in (ASG-12) has nonzero edge coefficients. The analytic prefactors $h_a$ and their inverses are uniformly bounded on those disks, so the matching errors remain uniform. The lens jumps away from the disks decay exponentially. The residual jump on $[0,d-\varepsilon]$ also decays exponentially by the strict variational inequality, with a uniformly bounded factor $h_a$. No local model is required at $0$: it lies in the inactive region, and the original weight vanishes there. The resulting small-norm problem therefore has $R=I+O(a^{-1})$, uniformly off its contours and in the two inactive boundary values. This is the standard Bessel/Airy construction, with the only exact-weight modifications (ASG-10)--(ASG-11) and the inactive finite endpoint just accounted for.

Undoing the transformations in the first row gives

$$
\mathcal A(z)=-2\pi i\frac{N_{12}(z)}{N_{11}(z)}.
\tag{ASG-14}
$$

Both numerator and denominator are nonzero at a finite point outside $[d,L]$: their possible zeros would require $r^2=1$ or $r^2=-1$, respectively, hence $(z-L)/(z-d)=1$, which is impossible. The Szegő factors are nonzero. This proves the nonvanishing assertion in (ASG-9), not merely its exponential upper bound.

## Both window terms survive in the saddle amplitude

Set $s(z)=1-z^2/\beta$. On a neighborhood of either saddle below, the fixed-order Bessel asymptotic gives

$$
F_a(z)=a\,\mathcal B(z)e^{aH(z)}(1+O(a^{-1})),
\qquad
H(z)=\lambda\sqrt\beta\sqrt{\beta-z^2},
\tag{ASG-15}
$$

with

$$
\mathcal B(z)=\frac{\lambda\beta}{m+1/2}
s(z)^{-(2m+3)/4}\bigl(1-s(z)^{m+1/2}\bigr).
\tag{ASG-16}
$$

The term $1-s^{m+1/2}$ is exactly the leading contribution of $Hf-f$. It must not be discarded. Globally on the fixed contour, the positive-series Bessel bound gives a polynomial times $e^{a\operatorname{Re}H}$; (ASG-15) is only needed in the two saddle neighborhoods, where the growing Bessel branch has strictly positive real action.

## Dominant contour and oscillation

Let $\Phi(w)=W(z(w))+H(z(w))$. The contour calculation gives a conjugate saddle pair

$$
\begin{aligned}
w_*&=3.3248522339054\ldots+3.0255122686632\ldots i,\\
z_*&=.3116915142962\ldots-.1510400825065\ldots i,\\
\Phi(w_*)&=G+i\omega.
\end{aligned}
\tag{ASG-17}
$$

On the circle $|w|=|w_*|$, the real part of $\Phi$ is a strictly concave function of $\cos\arg w$. Hence these are its only two global maxima. The angular second derivative at each has strictly negative real part and is nonzero. The left real intersection of this ellipse is $z_0=.2471723508\ldots$. The original interval $[0,z_0]$ is enclosed by appending an inactive stem. Its original-measure jump contributes at most

$$
\exp\!\left[a\max_{0\le u\le z_0}
\{\lambda u+\lambda L\sqrt{L^2-u^2}\}+o(a)\right]
=\exp[(7.2282522248\ldots+o(1))a],
\tag{ASG-18}
$$

which is strictly smaller than $e^{Ga}$. The analytic outer term has identical boundary values across that stem and cancels; alternatively its stem maximum is $8.064356\ldots<G$.

At the saddle,

$$
s(z_*)=.7935041845536\ldots+.2615439557549\ldots i,
\qquad
s(z_*)^{32.5}=-.0017532285138\ldots-.0023167276438\ldots i.
\tag{ASG-19}
$$

In particular $|s(z_*)|<1$, so the actual window factor in (ASG-16) is nonzero. The resolvent factor (ASG-14), the contour Jacobian, and the saddle Gaussian factor are also nonzero. Applying the ordinary complex saddle expansion to the exact Gaussian error contour therefore gives (ASG-4), with a nonzero $A_*$. The two contributions are conjugate because the original measure, quadrature rule, and window are real on the physical interval.

Finally, $\omega/\alpha\in(-.19,-.18)$, so it is separated from $\pi\mathbb Z$. For every nonzero $A_*$, the two consecutive quantities
$\operatorname{Re}(A_*e^{in\omega/\alpha})$ and
$\operatorname{Re}(A_*e^{i(n+1)\omega/\alpha})$
cannot both approach zero uniformly in $n$. Thus the oscillating leading term has a subsequence bounded away from zero, proving the lower part of (ASG-6); the saddle bound proves the upper part. No irrationality assertion about the phase is needed.

## Uniform small-spin version of the resolvent lemma

The resolvent asymptotic used above holds uniformly on every fixed scaled-spin range $|j|\le j_0<2d^2$. The exact row has physical interval $[\sqrt{|j|/2},L]$ and weight

$$
w_{a,j}(v)=\frac{16}{v}
\prod_{\pm}\sinh\!\left(A_a\left(v\pm\frac{j}{2v}\right)\right)
\sinh\!\left(B_a\left(v\pm\frac{j}{2v}\right)\right)
=e^{\lambda av}h_{a,j}(v).
\tag{ASG-20}
$$

On a common complex neighborhood of $[d,L]$, these analytic nonvanishing prefactors converge uniformly at rate $O(a^{-1})$ to

$$
h_j(v)=\frac{1-2e^{-2\pi v}\cosh(\pi j/v)+e^{-4\pi v}}v.
\tag{ASG-21}
$$

The strict inequality $j_0<2d^2$ ensures that both chiral arguments $v\pm j/(2v)$ have uniformly positive real part on a sufficiently small common neighborhood. The physical left endpoint stays a fixed distance inside the inactive region. Its weight is uniformly bounded after removing $e^{\lambda av}$, and its possibly varying boundary layer is multiplied by a uniform exponential variational gap. Thus the same outer, Airy, Bessel, and small-norm construction applies without a new local model at that moving endpoint. In particular,

$$
\mathscr E_{n,a,j}(z)=\mathcal A_j(z)e^{aW(z)}(1+O(a^{-1})),
\qquad |j|\le j_0<2d^2,
\tag{ASG-22}
$$

uniformly on the fixed contour away from its active interval. Here $\mathcal A_j$ is nonzero, is even and analytic in $j$ near zero, and tends to $\mathcal A_0$ as $j\to0$. The phase $W$ is unchanged. For the present parameter, $j_0=.30<2d^2=.304068\ldots$ is permitted.

This uniform lemma supplies the orthogonal-polynomial input for summing a window saddle over spins $J=O(\sqrt a)$. Showing that this sum retains the nonzero scalar contribution, controlling the remaining scaled spins, and relating the result to the complete inverse seminorm with its threshold correction remain separate physical steps.
