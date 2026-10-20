# Limit of the transported-source ellipse estimate

For the explicit Legendre transport in [the source-energy note](source-energy.md), optimizing the Bernstein ellipse does not improve the scalar endpoint column exponent. This remains true up to the transport's actual leading exponential degree ceiling, which is larger than the simpler sufficient ceiling used in that note. It is a limitation of the rowwise analytic-envelope estimate; it does not lower-bound the actual signed, all-spin inverse energy.

**Updated status:** a separate [actual near-null witness](correlated-energy.md) now rejects this Legendre family in the quadratic energy itself. The ellipse result below remains a method limitation; the stronger conclusion uses the Bessel window and a smaller ellipse to bound the partial projection.

Keep

$$
 \kappa=\frac3{20},\quad \beta=\frac9{25},\quad
 s=\frac14,\quad z=\frac7{20},\quad q=4\pi+10^{-6},
$$

and choose the remote anchor parameter once large enough for the bounded normalized domain containing the ellipses $0\le r\le g(0)$ defined below. This is an allowed fixed-anchor choice in the source-energy note. Set

$$
 \alpha=\sqrt s,\quad c=\frac{\sqrt s+\sqrt z}{2},\quad
 d=\frac{\sqrt z-\sqrt s}{2},\quad p=\sqrt\kappa,
 \qquad
 g(x)=\operatorname{arcosh}\frac{c-\sqrt x}{d}.
 \tag{1}
$$

The final comparison is

$$
 \lambda_*:=\frac{4\pi(\alpha-p)}{g(\kappa)}
 =0.740328264\ldots
 <0.966956042\ldots
 =q\sqrt\beta\,\frac{p\sqrt{(c-p)^2-d^2}}{\sqrt{\beta-\kappa}}.
 \tag{2}
$$

The left side is the degree ceiling imposed by the compensation box. The right side is the initial slope of the relevant ellipse growth. Consequently the best ellipse radius is its limiting source-boundary radius, and the resulting scalar endpoint exponent is

$$
 4\pi\sqrt\kappa+q\sqrt{\beta(\beta-\kappa)}
 =8.322115359\ldots
 >4\pi\sqrt\beta=7.539822369\ldots.
 \tag{3}
$$

No further radius optimization can close this inequality within the stated estimate.

## Exact exponential degree ceiling

Let the transport degree satisfy $N/a\to\lambda\ge0$. Retain the source entropy inside the integral in formula (4) of the source-energy note instead of using its largest mass and largest Legendre extrapolation separately. The same kernel estimate then gives

$$
 \limsup\frac1a\log\|w/H_a\|_\infty
 \le\max_{0\le x\le\kappa}
 \left[4\pi(\sqrt x-\alpha)+\lambda g(x)\right].
 \tag{4}
$$

This is uniform in spin. For $|j|\le x$, the difference between the target and source chiral entropies is minimized at $j=0$:

$$
 \sqrt{s+j}+\sqrt{s-j}-\sqrt{x+j}-\sqrt{x-j}
 \ge2(\sqrt s-\sqrt x).
$$

The remaining reference-measure factors and the Legendre kernel prefactor are polynomial in $a$ and $N$. Thus (4) maximizes the full weighted source exponent over the entire source interval.

Write $b_x=\sqrt{(c-\sqrt x)^2-d^2}$. On $0<x\le\kappa$,

$$
 \frac{d}{dx}\left[4\pi\sqrt x+\lambda g(x)\right]
 =\frac1{\sqrt x}\left(2\pi-\frac{\lambda}{2b_x}\right).
 \tag{5}
$$

The function $b_x$ is decreasing. Moreover $\lambda_*<4\pi b_\kappa$: writing $g=g(\kappa)>0$, this is the elementary inequality

$$
 \frac{d(\cosh g-1)}g<d\sinh g,
$$

which follows by differentiating $g\sinh g-\cosh g+1$. Hence the expression in (4) is increasing throughout the source interval for every $0\le\lambda\le\lambda_*$. Its maximum is the endpoint, so every $\lambda<\lambda_*$ gives an exponentially admissible transport.

Conversely, at the scalar target endpoint $e=sa$, every summand in the Legendre transport has the same positive sign:

$$
 P_n(-1)P_n(x(E))=P_n(\cosh g(E/a))>0.
$$

The $n=N$ term alone gives a lower bound. The integral representation of $P_N(\cosh g)$, restricted to angles of length $N^{-1/2}$, gives $P_N(\cosh g)\ge C_gN^{-1/2}e^{Ng}$ on a fixed source neighborhood. The exact denominator-one scalar density has exponential rate $4\pi\sqrt x$. Integrating over source energies approaching $\kappa a$ therefore yields

$$
 \liminf\frac1a\log\|w/H_a\|_\infty
 \ge4\pi(p-\alpha)+\lambda g(\kappa).
 \tag{6}
$$

The essential supremum has this bound even if the density is assigned zero at the endpoint: its one-sided target limit is continuous and equals the displayed positive sum. Thus every $\lambda>\lambda_*$ violates the box exponentially. Equations (4)–(6) establish the exact leading exponential degree ceiling. They do not decide feasibility at equality, where polynomial factors matter.

## Convex ellipse growth

For $A>0$, define

$$
 M_A(r)=\max_{0\le\theta\le2\pi}
 \operatorname{Re}\sqrt{A-\left(c+d\cosh(r+i\theta)\right)^2},
 \qquad r\ge0,
 \tag{7}
$$

using the square-root determination with nonnegative real part. This maximum is convex in $r$. Indeed, $u(t)=|\operatorname{Re}\sqrt{A-t^2}|$ is a continuous subharmonic function on the plane: locally away from $\pm\sqrt A$, it is the absolute value of a harmonic function, and the two branch points are removable for subharmonicity. Compose with $t(w)=c+d(w+w^{-1})/2$ on $\mathbb C\setminus\{0\}$. The annular maximum principle, with the harmonic comparison affine in $\log|w|$, proves convexity of its circular maximum. That maximum is exactly (7). It is also even in $r$, hence nondecreasing for $r\ge0$.

For the scalar endpoint, take $A=\beta$, $g=g(\kappa)$, and write

$$
 a_e=c-p,\qquad b_e=\sqrt{a_e^2-d^2},\qquad
 U=A-p^2=\frac{21}{100},\qquad k_e=\frac{b_e^2}{a_e^2}.
$$

The ellipse at $r=g$ has left endpoint $p$ and semiaxes $a_e,b_e$. Its maximum in (7) occurs at that left endpoint:

$$
 M_A(g)=\sqrt U.
 \tag{8}
$$

Here is an elementary certificate for (8). Put $t=X+iY$ on the ellipse and $X=p+v$, where $0\le v\le2a_e$. Then $Y^2=k_ev(2a_e-v)$. For $X\ge p$, the desired bound $\operatorname{Re}\sqrt{A-t^2}\le\sqrt U$ is equivalent to

$$
 U(X^2-p^2)-Y^2(X^2+U)\ge0.
$$

After division by $v$ for $v>0$, the left side is the cubic

$$
 \begin{aligned}
 D(v)={}&2[pU-k_ea_eA]
 +[U-k_e(4a_ep-A)]v\\
 &+2k_e(p-a_e)v^2+k_ev^3.
 \end{aligned}
 \tag{9}
$$

Every coefficient is positive. The rational enclosures

$$
 .387<p<.388,\quad .5455<c<.546,\quad
 .0455<d<.046,\quad .1575<a_e<.159
 \tag{10}
$$

give $p>a_e$, $4a_ep<.246768<A=.36$, and $a_eA<.05724<.08127<pU$. Since $0<k_e<1$, these prove the assertion. The point $v=0$ gives equality, establishing (8).

For $r$ close to $g$, the leftmost point supplies the smooth lower bound

$$
 M_A(r)\ge\ell(r):=\sqrt{A-(c-d\cosh r)^2},
 \qquad
 \ell'(g)=\frac{p b_e}{\sqrt U}.
$$

The bound touches at $g$ by (8). Convexity then implies that $\ell'(g)$ is a subgradient and therefore

$$
 M_A(r)\ge\sqrt U+\frac{p b_e}{\sqrt U}(r-g)
 \qquad(r\ge g).
 \tag{11}
$$

## Best radius in the energy envelope

The source-energy column is a Hilbert-valued analytic function of $t=\sqrt{E/a}$. When the scalar target ellipse stays in $\operatorname{Re}t>0$, its established directional bound has exponential rate $q\sqrt\beta M_A(r)$. A Legendre projection through degree $N$ evaluated at the source point $t=\sqrt x$ has tail factor $e^{-N(r-g(x))}$, up to polynomial factors, provided $r>g(x)$. This follows from the ordinary analytic Legendre coefficient estimate together with $|P_n(-\cosh g)|\le e^{ng}$. It applies to the complete nonraw source vector, including its fixed anchor component. For the endpoint $x=\kappa$, this direct branch argument permits $g<r<g(0)$.

Even granting the directional majorant at every chosen larger fixed ellipse gives the optimistic radius optimization

$$
 \inf_{r>g}\left[q\sqrt\beta M_A(r)-\lambda(r-g)\right].
 \tag{12}
$$

Larger radii can require larger normalized target domains and different remote anchor parameters, all fixed before the large-$a$ limit. Equation (12) does not assert one uniform fixed-anchor estimate over an unbounded family of radii. It deliberately grants each radius the stated majorant, making the method comparison more favorable.

By (11) and (2), for every box-admissible degree $\lambda\le\lambda_*$ this infimum is exactly $q\sqrt\beta\sqrt U$, approached as $r\downarrow g$. The valid restricted interval $g<r<g(0)$ has the same infimum. Thus enlarging the ellipse past the directly controlled scalar branch could not help even under the more favorable assumed majorant in (12). Adding the scalar source entropy gives (3).

The comparison in (2) has a coarse rational certificate. From (10),

$$
 b_e^2>.02269025>(.1506)^2,\qquad \sqrt U<.459.
$$

Using $\pi>157/50$ therefore gives

$$
 q\sqrt\beta\,\frac{p b_e}{\sqrt U}>0.95689468.
$$

Also $a_e/d>3$ and $\cosh(3/2)<3$ imply $g>3/2$. With $\pi<22/7$, (10) gives

$$
 \lambda_*<4\frac{22}{7}\frac{.113}{3/2}
 =0.94704762\ldots.
$$

These strict bounds suffice without relying on the more accurate decimals in (2). The finite checks are included in [the source-energy checker](verify-source-energy.py).

This calculation stops the proposed ellipse optimization: retaining the moment cancellation and optimizing the radius still returns the existing scalar column envelope. It does not rule out an improved estimate exploiting cancellation between spin rows, a tighter source-specific analytic growth bound, or a different compensator. The actual all-spin quadratic energy remains the open target.
