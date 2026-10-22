# A complete-packet cutoff for large physical spin

The positive denominator-one packet from every physical row $|J|\ge .136a$ has a complete absolute rate below $7.531$, uniformly for bounded genuine moving scales. This includes every positive sample, the physical source endpoint, and all actual Padé root-node collisions. In particular the row $J=\lfloor .14a\rfloor$ used to obstruct a global divided-difference sign has a subcap contribution to the physical diagnostic.

The estimate uses the actual denominator's established first two root moments. A convexity inequality combines those moments with the full Legendre decay, leaving the actual spare degree to sum the entire sample sequence. It supplies a spin cutoff rather than cancellation in the surviving range $0<|J|<.136a$. A stronger boundary-norm estimate developed in parallel may improve this numerical cutoff.

The [entry](../ENTRY.md) was read in full. The unchanged packet and its genuine-window sample estimate are in [the joint packet](joint-spectral-packet.md). The actual moment theorem is [the Padé root calculation](pade-complex-moment.md), equations (4)–(5). The entire signed MWK remainder is already subcap by [the packet remainder estimate](spectral-packet-remainder.md), so this note treats the positive denominator-one source. The complementary actual-polynomial spin-aggregation identity is in [the Gaussian packet calculation](gaussian-spin-packet.md). The present deductions await independent review.

## Actual row moment

Keep

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad s=.23,\quad z=.28,
\quad c=.255,\quad d=.025,\quad p_0=4.2,\\
m/a\to\lambda=.227,\quad K/a\to\rho=.0001,
\quad N/a\to\nu=.2272,\quad N-m-K\sim\rho a.
\end{gathered}
\tag{1}
$$

Put $j=|J|/a$, $h=j^2/(4\beta)$, $b=\beta+h$, and $b_q=(b-c)/d=p_0+h/d$. Here $b$ is an energy coordinate and $b_q$ a target coordinate. Let $r_{i,J}>b$ be the actual normalized-energy roots of the monic Padé denominator. The proved discrete moment theorem gives, uniformly for $0\le j\le\kappa$,

$$
\frac1m\sum_i\frac1{r_{i,J}-\kappa}\ge L(b)-\eta_a,
\qquad
\frac1m\sum_i\frac1{(r_{i,J}-\kappa)^2}\le V(b)+\eta_a,
\qquad \eta_a\longrightarrow0,
\tag{2}
$$

where

$$
\begin{aligned}
L(b)&=\frac{1-\sqrt{(b-s)/(b-\kappa)}}{s-\kappa},\\
V(b)&=\frac{1-\sqrt{(b-z)/(b-\kappa)}
\frac{2(b-z)+3(z-\kappa)}{2(b-\kappa)}}{(z-\kappa)^2}.
\end{aligned}
\tag{3}
$$

These inequalities concern the actual discrete roots. They follow from their exact comparison with the two reference root problems and their uniform reciprocal-coordinate counting laws; no continuum denominator is substituted.

For an actual sample write $u=p_{n,a}-p_0>0$ and $q=b_q+u$, so its normalized energy is $b+du=c+dq$. Since the source satisfies $E/a\le\kappa$, root support first gives

$$
\left|\frac{Q_{r,a}(q)}{Q_{r,a}(\xi(E))}\right|
\le\left|\frac{Q_{r,a}(q)}{Q_{r,a}(-p_0)}\right|.
\tag{4}
$$

Jensen's inequality applied to the squared individual root ratios then proves

$$
\boxed{
\left|\frac{Q_{r,a}(q)}{Q_{r,a}(\xi(E))}\right|
\le F_{b,a}(q)^{m/2},
\quad
F_{b,a}(q)=1-2d(q+p_0)[L(b)-\eta_a]
+d^2(q+p_0)^2[V(b)+\eta_a].
}
\tag{5}
$$

If the sample is an actual denominator root, its left side is zero and the inequality holds directly. Otherwise it is the usual arithmetic-geometric mean inequality for the $m$ nonnegative squared root ratios.

## Combining the polynomial and Legendre factors

Write $\phi(q)=q+\sqrt{q^2-1}$. Uniformly for $b\in[.36,.375625]$ and all sufficiently large $a$,

$$
\boxed{
\frac{F_{b,a}(q)}{\phi(q)^2}
\le\frac{F_{b,a}(b_q)}{\phi(b_q)^2},
\qquad q\ge b_q.
}
\tag{6}
$$

Here is a finite algebraic proof. Write $F_{b,a}(q)=Aq^2+Bq+C$. The function $F_{b,a}(q)/q^2=A+B/q+C/q^2$ is convex in $1/q$ because $C>0$. Its maximum on $q\in[b_q,\infty]$ is therefore at an endpoint. The endpoint $b_q$ is the larger one because $Bb_q+C>0$. Both inequalities have uniform strict margins before the $\eta_a$ perturbation: $L\le2.666$, $L(b)(b-\kappa)<.56$, $V\ge9$, and $b\ge.36$ give

$$
\begin{aligned}
C&\ge1-2(2.666)(.105)>.44,\\
Bb_q+C
&=1-2L(b)(b-\kappa)
+V(b)\bigl[(b-\kappa)^2-(b-c)^2\bigr]\\
&>1-1.12+9(.105)(.315)>.177.
\end{aligned}
\tag{7}
$$

The constants in (7) follow directly from the monotone integral formulas behind (3), or their displayed radical expressions. Finally $\phi(q)/q$ increases on $q>1$, which proves (6).

There is a useful coarse bound at the left endpoint:

$$
F_{b,a}(b_q)<.392
\tag{8}
$$

uniformly over all physical rows, for sufficiently large $a$. To see its strict margin, set $D=b-\kappa\in[D_0,D_1]=[.21,.225625]$. The functions $D L(b)$ and $D^2V(b)$ both decrease in $D$. Their positive reference integral formulas are respectively the first and second moments of

$$
\frac{t}{1-\frac{s-\kappa}{D}(1-t)},\qquad
\frac{t}{1-\frac{z-\kappa}{D}(1-t)}
\tag{9}
$$

under the arcsine probability measure. Hence

$$
\begin{aligned}
F_{b,\infty}(b_q)
&\le1-2D_1L(\kappa+D_1)+D_0^2V(\kappa+D_0)\\
&= .3913258623\ldots<.392.
\end{aligned}
\tag{10}
$$

The uniform $\eta_a\to0$ in (2) preserves (8).

The actual turning-factor ratio is at most $[u/(b_q+p_0)]^K$. Moreover

$$
\frac{u}{b_q+p_0}\le\frac q{b_q}
\le\frac{\phi(q)}{\phi(b_q)}.
\tag{11}
$$

The exterior Legendre kernel has the uniform bound

$$
|\mathcal K_N(q,\xi(E))|
\le\operatorname{poly}(a,q)e^{Ng(E/a)}\phi(q)^{-N},
\qquad g(x)=\operatorname{arcosh}\frac{c-x}{d}.
\tag{12}
$$

The fixed polynomial in (12) permits use of the bound uniformly up the entire positive half-line. Combining (5)–(6) and (11)–(12) yields

$$
\begin{aligned}
\left|\frac{P_J(\lambda_{J,n})}{P_J(E)}\right|
|\mathcal K_N(q,\xi(E))|
\le{}&\operatorname{poly}(a,q)e^{Ng(E/a)}
F_{b,a}(b_q)^{m/2}\phi(b_q)^{-N}\\
&\times\left[\frac{\phi(q)}{\phi(b_q)}\right]^{-(N-m-K)}.
\end{aligned}
\tag{13}
$$

The actual node count is $O(a\sqrt u+1)$. Since $\phi(q)/\phi(b_q)\ge q/b_q=1+u/b_q$ and $N-m-K\sim\rho a$, the last factor absorbs every fixed polynomial in $u$ and makes the full node sum polynomial in $a$. This is uniform in the complete physical spin range. The genuine-window ratio $V_{B-t\sqrt a}(\lambda_{J,n})/\Pi'_B(E_n)$ contributes only a further fixed polynomial and $e^{O(\sqrt a)}$, uniformly for bounded $t\ge0$.

## Physical energy endpoint

The leading MWK numerator is bounded above by a polynomial times

$$
\exp\{a A_j(x)\},\qquad
A_j(x)=2\pi\left(\sqrt{x+j}+\sqrt{x-j}\right),
\qquad j\le x=E/a\le\kappa.
\tag{14}
$$

The actual shifted product contributes, after its prescribed $e^{4\pi\beta a}$ normalization,

$$
\exp\left\{4\pi a\sqrt{\beta(\beta-x+h)}+o(a)\right\}.
\tag{15}
$$

The null factors are retained in the source; (14) is only an upper bound for their exact positive expression. The reference measure $dE/\sqrt{E^2-J^2}$ has at most logarithmic mass on each nonzero row, so the physical edge is included without division by a vanishing leading numerator.

For every physical $j$, the function

$$
A_j(x)+4\pi\sqrt{\beta(\beta-x+h)}+\nu g(x)
\tag{16}
$$

is strictly increasing on its source interval. Indeed, $A_j'(x)\ge2\pi/\sqrt\kappa>16.22$, while the magnitudes of the two negative derivatives are below $8.23$ and $2.23$, respectively. The same strict inequality holds with $N/a$ for sufficiently large $a$. Thus the source maximum in the complete row bound occurs at $x=\kappa$, uniformly including $j\uparrow\kappa$.

Equations (8), (13)–(16) prove the all-node row envelope

$$
\boxed{
\mathcal R(j)=
2\pi\left(\sqrt{\kappa+j}+\sqrt{\kappa-j}\right)
+4\pi\sqrt{\beta\left(\beta-\kappa+\frac{j^2}{4\beta}\right)}
+\nu\left[\operatorname{arcosh}p_0-
\operatorname{arcosh}\left(p_0+\frac{j^2}{4\beta d}\right)\right]
+\frac\lambda2\log(.392).
}
\tag{17}
$$

All estimates are absolute and retain the actual full sample sequence. Finite floors and normalizations contribute $o(a)$ uniformly.

## Subcap spin range

The first three terms of (17) decrease with $j$ on $[.136,.15]$. The derivative of the entropy term is

$$
\pi\left[\frac1{\sqrt{\kappa+j}}-
\frac1{\sqrt{\kappa-j}}\right]<-20
\tag{18}
$$

there; the positive product derivative is below $1.72$, and the Legendre derivative is nonpositive. Therefore $\mathcal R(j)\le\mathcal R(.136)$ on this interval. Direct substitution in the exact radical-logarithmic expression gives

$$
\mathcal R(.136)=7.5296959074\ldots<7.531
<4\pi\sqrt\beta=7.5398223686\ldots.
\tag{19}
$$

Let $\mathfrak H_a^{\rm abs}(t)$ be the absolute packet majorant restricted to $.136a\le |J|\le\kappa a$, using the exact positive denominator-one source and all nodes. There are only $O(a)$ such rows. The proved uniform bounds therefore give

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{0\le t\le T}\mathfrak H_a^{\rm abs}(t)
\le7.5296959074\ldots<7.531.
}
\tag{20}
$$

The separately controlled full signed MWK remainder is also subcap, so these high spins can be omitted from the complete diagnostic at a subcap cost. This conclusion does not require any sign, oscillatory cancellation, or divided-difference property of the high-spin row. The remaining question concerns the aggregate of the lower-spin leading packet, for which the Gaussian and actual-denominator identities in the companion note retain explicit deformation terms.
