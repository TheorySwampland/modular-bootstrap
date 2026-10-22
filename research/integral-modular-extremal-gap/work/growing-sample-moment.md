# Growing polynomial moment of the actual sample coefficients

The current shifted raw sample source has finite absolute moments of order proportional to charge, despite the exponentially large diagonal sample cost. For every fixed $0\le\varepsilon<.0001$, put $M_a=\lfloor\varepsilon a\rfloor$. Then

$$
\boxed{
\sum_{|J|\le\kappa a}\sum_{k\ge1}
|d_{J,k}|\left(1+\frac{\lambda_{J,k}}a\right)^{M_a}
\le\operatorname{poly}(a)
\exp\!\left\{\left[R_0+\varepsilon\log(1+\beta)\right]a\right\},
}
\tag{1}
$$

where

$$
R_0=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
=8.32211508423\ldots,
\qquad \beta=.36,\quad\kappa=.15.
\tag{2}
$$

In particular, $\varepsilon=.00001$ gives leading rate below $8.322119$ and an eventual bound $e^{8.323a}$. This supplies an actual growing-order moment for smoothing or differentiation arguments. Its rate exceeds the initialization cap, so (1) is not itself a complete inverse-energy estimate.

The [entry](../ENTRY.md) was read in full. The inputs are the exact coefficient formula from [shifted response sampling](shifted-response-sampling.md), the two-sided off-axis product estimate in [the window derivative bound](window-derivative-bound.md), and the actual zero separation in [resolvent sampling](resolvent-sampling.md). The source is the fixed current member described in [the tilted spectral shell](tilted-spectral-shell.md), including its actual scalar integer multiplicity. No diagonal lower-bound calculation is repeated. The new upper moment estimate awaits independent review.

## A uniform lower bound for the zero derivative

Write

$$
A=4B,\qquad
u_k=4\sqrt B\sqrt{E_k(B)-B},\qquad
\mathcal F_B(z)=
\Pi_B\!\left(B+\frac{z^2}{16B}\right)
=\prod_{k\ge1}\frac{u_k^2-z^2}{u_k^2+A^2}.
\tag{3}
$$

The accepted actual zero geometry supplies constants $c,D>0$, uniform in large $B$, such that

$$
u_1\ge c,\qquad
|u_k-u_\ell|\ge c|k-\ell|,
\qquad u_k=k+O(1).
\tag{4}
$$

The two-sided product estimate one unit above the real axis is

$$
c(2+A+u)^{-D}e^{-\pi A}
\le|\mathcal F_B(u+i)|
\le C(2+A+u)^D e^{-\pi A},
\qquad u\ge0.
\tag{5}
$$

At a real zero $u_n$, every other factor satisfies

$$
\frac{|u_k^2-(u_n+i)^2|^2}{|u_k^2-u_n^2|^2}
=1+\frac{2u_k^2+2u_n^2+1}
{(u_k-u_n)^2(u_k+u_n)^2}
\le1+\frac{C}{|u_k-u_n|^2}.
\tag{6}
$$

Equation (4) makes the sum of the last reciprocal squares bounded independently of $n,B$. Hence the product of the nonvanishing-factor ratios is bounded above by an absolute constant. The one vanishing factor and the energy chain rule now give

$$
\boxed{
|\Pi_B'(E_n)|
\ge
\frac{cB(2+4B+u_n)^{-D}}{\sqrt{1+4u_n^2}}
e^{-4\pi B}.
}
\tag{7}
$$

For example, the exact prefactor before bounding the other factors is $16B/\sqrt{1+4u_n^2}$. The products in (6) converge normally, so passage from finite products is legitimate.

Let

$$
\lambda_{J,k}=E_k(B)+\delta_J,\qquad
p_{J,k}=\frac{\lambda_{J,k}/a-c}{d},\qquad
\delta_J=\frac{J^2}{4B},
\quad c=.255,\quad d=.025.
\tag{8}
$$

The derivative of the shifted product at this sample is exactly $\Pi_B'(E_k)$. The uniform zero count converts (7) to

$$
\boxed{
\frac1{|\Pi_J'(\lambda_{J,k})|}
\le C a^{D_1}(1+p_{J,k})^{D_1}e^{4\pi\beta a}
}
\tag{9}
$$

for a fixed $D_1$ and every used row and sample. This lower derivative estimate is uniform over the whole actual infinite spectrum; it has no uncontrolled fixed-band exponential constant.

## Exact coefficient envelope

The current denominator has $D_a=m+K$ growing real factors, all with energy roots at or above $\tau_J\ge B$. Its remaining factor is $1$ on nonzero rows and the fixed scalar augmentation on the scalar row. Put

$$
S_a=N-D_a,
\qquad
D_a/a\to.2271,
\qquad
S_a/a\to.0001.
\tag{10}
$$

The exact raw coefficient formula, in absolute value, is

$$
|d_{J,k}|
\le
\frac1{|\Pi_J'(\lambda)|}
\int
\Pi_J(E)\left|\frac{P_J(\lambda)}{P_J(E)}\right|
|\ell_N^+(E,\lambda)|\,d|\sigma_J|(E),
\qquad \lambda=\lambda_{J,k}.
\tag{11}
$$

It retains the complete retained MWK source and the actual scalar gap multiplicity. No estimate of their signs is used in this upper bound.

Let $p=(\lambda/a-c)/d\ge p_0=4.2$, and write $h(p)=\operatorname{arcosh}p$. For a growing root $r\ge B$ and a source point $E\le g$,

$$
\frac{|r-\lambda|}{r-E}
\le
\max\left\{1,\frac{\lambda-B}{B-g}\right\}
=\mathcal D(p),
\qquad
\mathcal D(p)=\max\left\{1,\frac{p-p_0}{2p_0}\right\}.
\tag{12}
$$

The first inequality again follows by writing $(r-\lambda)/(r-g)$ as a convex combination of $1$ and $(B-\lambda)/(B-g)$. The equality uses the current exact relation $B-g=2adp_0$. The fixed scalar factor contributes only $\operatorname{poly}(a)(1+p)^{D_2}$.

The positive Legendre integral and the exact right-pole Christoffel–Darboux formula give, uniformly on the retained source,

$$
|\ell_N^+(ax,\lambda)|
\le\operatorname{poly}(a)
\exp\left[N\operatorname{arcosh}\frac{c-x}{d}-Nh(p)\right].
\tag{13}
$$

The source-to-sample distance is at least $(\beta-\kappa)a$. The uniform upper bound for $Q_N(p)$ used in (13) holds on the full half-line $p\ge p_0$.

The accepted shifted product action and complete MWK entropy imply

$$
\int\Pi_J(E)
e^{N\operatorname{arcosh}((c-E/a)/d)}\,d|\sigma_J|(E)
\le\operatorname{poly}(a)
e^{a\Phi_0(\kappa)+Nh(p_0)},
\tag{14}
$$

uniformly in all source rows. Here $\Phi_j(x)\le\Phi_0(x)$ and $\Phi_0(x)+(N/a)\operatorname{arcosh}((c-x)/d)$ is increasing on the retained interval. The scalar multiplicity has the same endpoint entropy and is included in (14).

The crucial elementary cancellation is

$$
\boxed{
\mathcal D(p)e^{-h(p)}\le e^{-h(p_0)}
\qquad(p\ge p_0).
}
\tag{15}
$$

When $\mathcal D(p)=1$ this is immediate. Otherwise,

$$
\mathcal D(p)e^{-h(p)}
\le\frac{p}{2p_0(p+\sqrt{p^2-1})}
<\frac1{2p_0}<e^{-h(p_0)}.
\tag{16}
$$

Combining (9) and (11)–(15), there are fixed constants $C,D_3$ for which

$$
\boxed{
|d_{J,k}|
\le Ca^{D_3}(1+p_{J,k})^{D_3}
e^{R_0a}
e^{-S_a[h(p_{J,k})-h(p_0)]}.
}
\tag{17}
$$

Thus all leading growing-degree costs cancel except for the actual surplus $S_a$. A sample that is itself a root of $P_J$ has zero coefficient and is automatically covered; no division by that root value is made.

## Summing a growing moment

For $x=\lambda/a=c+dp$, the elementary derivative comparison

$$
\frac1{\sqrt{p^2-1}}
\ge\frac1{p+(1+c)/d}
\tag{18}
$$

gives, after integrating from $p_0$,

$$
h(p)-h(p_0)
\ge\log\frac{1+x}{1+\beta}.
\tag{19}
$$

Consequently, for any nonnegative exponent $M$,

$$
(1+\lambda/a)^M
e^{-S_a[h(p)-h(p_0)]}
\le
(1+\beta)^M
e^{-(S_a-M)[h(p)-h(p_0)]}.
\tag{20}
$$

Choose a fixed integer $L>D_3+2$. Whenever $M\le S_a-L$, the last exponential in (20) is at most its version with $S_a-M$ replaced by $L$. Since $h(p)\ge\log p$, the resulting weight, after multiplication by $(1+p)^{D_3}$, is bounded by a fixed multiple of $(1+p)^{-2}$.

The actual shifted zero count is uniform:

$$
p_{J,k}\asymp1+(k/a)^2.
\tag{21}
$$

It follows that the sum over every row's complete infinite sequence is $O(a)$, and the number of used rows is also $O(a)$. Therefore the stronger finite-charge statement is

$$
\boxed{
\sum_{J,k}|d_{J,k}|(1+\lambda_{J,k}/a)^M
\le Ca^{D_4}e^{R_0a}(1+\beta)^M,
\qquad 0\le M\le S_a-L,
}
\tag{22}
$$

for fixed $L,D_4,C$. Taking $M=\lfloor\varepsilon a\rfloor$ with fixed $\varepsilon<.0001$ proves (1).

At $\varepsilon=.00001$ the rate in (1) is

$$
R_0+.00001\log1.36
=8.32211815908\ldots<8.323.
\tag{23}
$$

This bound supplies the requested growing polynomial moment for the actual source. It does not remove the large leading source rate; any heat-filter or high-frequency application must still show how its physical-band cancellation offsets that rate in the actual inverse metric.
