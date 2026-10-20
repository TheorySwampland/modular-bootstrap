# Padé denominator root potential

The actual Padé denominator is bracketed, root by root, by two positive orthogonal-polynomial problems on the same infinite discrete real spectrum. The upper reference problem becomes ordinary orthogonality for the compact discrete measure
\(y^2d\mu_a\) under \(y=(p+1)^{-1}\). This transformation removes the degree-dependent weight exactly.

The comparison gives a finite-\(a\) lower bound for the source-to-target denominator gain. The proved norm comparison in [resolvent-sampling.md](resolvent-sampling.md) supplies a Bernstein–Markov inequality for the actual compact discrete measure. It yields an explicit asymptotic gain and a positive box margin at degree \(0.227a\), without replacing the real spectrum by a continuous measure.

The [entry](../ENTRY.md) was read in full. The exact positive measure and weighted Padé construction come from [resolvent-orthogonality.md](resolvent-orthogonality.md). No numerical root scan is used.

## Actual reference problem

Let

$$
p_0=\frac{21}{5},\qquad
C_0=\frac{125}{18},\qquad
\mu_a=\sum_{n\ge1}h_{n,a}\delta_{p_{n,a}},
\tag{1}
$$

where the complete actual spectrum satisfies

$$
\begin{aligned}
p_{n,a}&=p_0+C_0(n/a)^2+O((n+1)/a^2),\\
h_{n,a}&=\beta^{-1}(1+O(a^{-1}))>0,\qquad \beta=\frac9{25},\\
\sum_{n\ge1}\frac{h_{n,a}}{1+p_{n,a}}&\le Ca .
\end{aligned}
\tag{2}
$$

All errors are uniform in \(n\). In particular, the infinite tail is retained.

Let \(Q_{m,a}\) be the actual monic Padé denominator of degree \(m\). The exact square-error theorem supplies a polynomial

$$
W_{m,a}(p)=\prod_{j=1}^{2m+1}(p-x_{j,a}),
\qquad -1<x_{j,a}<1,
\tag{3}
$$

such that \(Q_{m,a}\) is orthogonal to all lower-degree polynomials for \(d\mu_a/W_{m,a}\).

Define the monic degree-\(m\) reference polynomials \(Q^-_{m,a}\) and \(Q^+_{m,a}\) by the positive measures

$$
d\nu^-_{m,a}(p)=\frac{d\mu_a(p)}{(p-1)^{2m+1}},
\qquad
d\nu^+_{m,a}(p)=\frac{d\mu_a(p)}{(p+1)^{2m+1}}.
\tag{4}
$$

Their moments through degree \(2m\) are finite by (2), so both polynomials exist uniquely. Write their ordered roots as

$$
\zeta^-_{1,a}<\cdots<\zeta^-_{m,a},\qquad
\zeta_{1,a}<\cdots<\zeta_{m,a},\qquad
\zeta^+_{1,a}<\cdots<\zeta^+_{m,a}.
\tag{5}
$$

All these roots are real, simple, and greater than \(p_0\).

## Exact root comparison

For every \(a,m\) for which the preceding construction is defined,

$$
\boxed{
\zeta^-_{j,a}\le\zeta_{j,a}\le\zeta^+_{j,a}
\qquad(1\le j\le m).
}
\tag{6}
$$

The proof is the discrete form of Markov's monotonicity principle. For completeness, it follows from the following direct variation formula, so no continuity assumption on the underlying spectral measure is needed.

Let a positive measure vary as \(d\nu_s=e^{s\psi}d\nu_0\), with the required moments differentiable. Let \(P_m(\,\cdot\,;s)\) be its monic orthogonal polynomial, \(z_j(s)\) a root, and

$$
\Lambda_j(p;s)=\frac{P_m(p;s)}{p-z_j(s)}.
\tag{7}
$$

Differentiating orthogonality against \(\Lambda_j\) and subtracting the constant \(\psi(z_j)\) gives

$$
\boxed{
z_j'(s)=
\frac{\displaystyle
\int (p-z_j)\bigl(\psi(p)-\psi(z_j)\bigr)
\Lambda_j(p;s)^2\,d\nu_s(p)}
{\displaystyle
\int\Lambda_j(p;s)^2\,d\nu_s(p)}.
}
\tag{8}
$$

To verify the denominator, note that
\(\partial_sP_m-\partial_sP_m(z_j)\Lambda_j/P_m'(z_j)\)
is divisible by \(p-z_j\); after multiplication by \(\Lambda_j\), its integral vanishes by orthogonality. Also
\(\partial_sP_m(z_j)=-P_m'(z_j)z_j'\).
Thus increasing \(\psi\) makes every root increase, and decreasing \(\psi\) makes every root decrease. A primary treatment that also discusses discrete parts is [“On Markov's theorem on zeros of orthogonal polynomials revisited”](https://doi.org/10.1016/j.amc.2018.07.048); equation (8) supplies the version used here.

For the comparison with \(Q^+\), take

$$
\psi_+(p)
=\log\frac{(p+1)^{2m+1}}{W_{m,a}(p)}.
\tag{9}
$$

Its derivative is

$$
\psi_+'(p)
=\sum_{j=1}^{2m+1}
\left[\frac1{p+1}-\frac1{p-x_{j,a}}\right]<0.
\tag{10}
$$

Interpolating from \(\nu^+\) to \(\mu_a/W_{m,a}\) therefore moves every root to the left. Similarly,

$$
\psi_-(p)
=\log\frac{(p-1)^{2m+1}}{W_{m,a}(p)},\qquad
\psi_-'(p)
=\sum_{j=1}^{2m+1}
\left[\frac1{p-1}-\frac1{p-x_{j,a}}\right]>0
\tag{11}
$$

moves every root to the right from \(\nu^-\). The interpolating log ratios are bounded on the spectral support, and their derivatives in the interpolation parameter have all moments needed in (8). This proves (6) on the actual unbounded discrete spectrum.

For \(u>1\) and \(v\in[-1,1]\), the function

$$
p\longmapsto\log\frac{p+u}{p-v}
\tag{12}
$$

is decreasing. Consequently (6) gives the exact potential inequality

$$
\boxed{
\log\left|\frac{Q_{m,a}(-u)}{Q_{m,a}(v)}\right|
\ge
\log\left|\frac{Q^+_{m,a}(-u)}{Q^+_{m,a}(v)}\right|.
}
\tag{13}
$$

The lower reference similarly gives an upper bound. The source-to-left-target gain needed for the box estimate is the case \(u=p_0,v=-1\).

## Möbius orthogonality

Put

$$
y_{n,a}=\frac1{p_{n,a}+1},\qquad
\tau_a=\sum_{n\ge1}h_{n,a}y_{n,a}^2\delta_{y_{n,a}},
\qquad
L=\frac1{p_0+1}=\frac5{26}.
\tag{14}
$$

This is a finite positive discrete measure. Its support lies in
\((0,L_a]\), where

$$
L_a=y_{1,a}=L+O(a^{-2}),\qquad L_a<L.
\tag{15}
$$

The normalized reciprocal polynomial

$$
\mathcal R_{m,a}(y)
=y^m Q^+_{m,a}(y^{-1}-1)
\tag{16}
$$

has degree \(m\), constant coefficient one, and is orthogonal for \(\tau_a\):

$$
\boxed{
\int \mathcal R_{m,a}(y)P(y)\,d\tau_a(y)=0
\qquad(\deg P<m).
}
\tag{17}
$$

Indeed, the original orthogonality against \(p^j\), \(0\le j<m\), becomes

$$
\int
\mathcal R_{m,a}(y)
y^{m-1-j}(1-y)^j\,d\tau_a(y)=0.
\tag{18}
$$

The \(m\) displayed test polynomials form a basis of the polynomials of degree at most \(m-1\). The exponent \(y^2\) in (14) is therefore exact; it does not depend on \(m\).

If \(y_{1,m,a},\ldots,y_{m,m,a}\) are the zeros of \(\mathcal R_{m,a}\), then they are the reciprocals \((\zeta^+_{j,a}+1)^{-1}\), in reverse order. Equation (13) becomes the finite-\(a\) bound

$$
\boxed{
\log\left|\frac{Q_{m,a}(-u)}{Q_{m,a}(v)}\right|
\ge
\sum_{j=1}^m
\log\frac{1+(u-1)y_{j,m,a}}
         {1-(v+1)y_{j,m,a}}.
}
\tag{19}
$$

In particular,

$$
\log\left|\frac{Q_{m,a}(-p_0)}{Q_{m,a}(-1)}\right|
\ge
\sum_{j=1}^m\log\bigl(1+(p_0-1)y_{j,m,a}\bigr).
\tag{20}
$$

This reduces the required denominator gain to the root potential of an ordinary orthogonal polynomial for the actual compact measure \(\tau_a\). It is not an orthogonal polynomial for a continuous replacement.

The same calculation for \(Q^-\) uses \(y=(p-1)^{-1}\) and the positive measure \(y^2d\mu_a\) under that different map.

## Actual sampling bound

Fix \(\lambda_*<\sqrt{p_0+1}/8\). The actual sampling theorem proves the following Bernstein–Markov bound, uniformly for \(m\le\lambda_*a\):

$$
\boxed{
\|P\|_{[0,L]}
\le C(m+1)^{3/2}a^{-1/2}
\left(\int|P|^2\,d\tau_a\right)^{1/2}
\qquad(\deg P\le m),
}
\tag{21}
$$

In particular, it applies on the whole interval \([0,L]\), not only on the convex hull \([0,L_a]\) of the discrete support. If \(m/a\to\Lambda>0\) in this range, the polynomial factor in (21) is \(e^{o(m)}\).

Here is the exact bridge from [resolvent-sampling.md](resolvent-sampling.md). For any polynomial \(R\) of degree at most \(m\), put

$$
P(p)=(p+1)^mR\bigl((p+1)^{-1}\bigr).
\tag{21a}
$$

This is a polynomial of degree at most \(m\), and

$$
\int|R(y)|^2\,d\tau_a(y)
=
\int\frac{|P(p)|^2}{(p+1)^{2m+2}}\,d\mu_a(p).
\tag{21b}
$$

The fixed-extra-power version of the sampling theorem applies: the corresponding proper rational space has dimension \(2m+2\), a fixed change from \(2m+1\). Its lower norm comparison, followed by \(y=(p+1)^{-1}\), gives

$$
\begin{aligned}
\int|R|^2\,d\tau_a
&\ge ca
\int_{p_0}^{\infty}
\frac{|P(p)|^2}
{(p+1)^{2m+2}\sqrt{p-p_0}}\,dp\\
&=ca\int_0^L
|R(y)|^2\,
\frac{y^{1/2}}{\sqrt{1-(p_0+1)y}}\,dy.
\end{aligned}
\tag{21c}
$$

The final continuous integral is a comparison norm supplied by the actual sampling theorem; the minimizing discrete polynomial remains unchanged.

Let \(M=\|R\|_{[0,L]}\). Markov's derivative inequality gives
\(\|R'\|_{[0,L]}\le2m^2M/L\). Around a point attaining \(M\), there is a one-sided or two-sided interval inside \([0,L]\) of length at least \(c(m+1)^{-2}\) on which \(|R|\ge M/2\). The weight in (21c) has mass at least \(c(m+1)^{-3}\) on every such interval: it is bounded below by \(y^{1/2}\), and an interval next to zero has the smallest possible integral of that lower bound. Therefore

$$
\|R\|_{[0,L]}
\le C(m+1)^{3/2}
\left(
\int_0^L|R(y)|^2
\frac{y^{1/2}}{\sqrt{1-(p_0+1)y}}\,dy
\right)^{1/2}
\le C(m+1)^{3/2}a^{-1/2}\|R\|_{L^2(\tau_a)}.
\tag{21d}
$$

This proves (21) for all polynomials simultaneously, including those whose coefficients depend on \(a\). Ordinary weak convergence of \(a^{-1}\tau_a\) would not by itself give this estimate at a degree proportional to \(a\).

For reference, the exact spectral asymptotic (2), uniform positivity of \(h_{n,a}\), and elementary tail domination give

$$
\frac{\tau_a((0,L_a])}{a}
\longrightarrow
\frac1\beta\int_0^\infty
\frac{du}{(p_0+1+C_0u^2)^2}
=\frac{\pi}
{4\beta(p_0+1)^{3/2}\sqrt{C_0}}>0.
\tag{22}
$$

Thus the total mass is comparable to \(a\). This is a consequence of the actual discrete spectrum and suffices for the normalization in (21); it is not used as a substitute for (21).

Let \(T_{m,a}\) be the monic normalization of \(\mathcal R_{m,a}\). By its extremal \(L^2(\tau_a)\) property, comparison with the monic Chebyshev polynomial on \([0,L_a]\) gives

$$
\|T_{m,a}\|_{L^2(\tau_a)}
\le
2\sqrt{\tau_a((0,L_a])}
\left(\frac{L_a}{4}\right)^m.
\tag{23}
$$

Combining (21)–(23) yields

$$
\|T_{m,a}\|_{[0,L_a]}
\le e^{o(m)}\left(\frac{L_a}{4}\right)^m.
\tag{24}
$$

This implies convergence of its normalized zero measure to the arcsine measure

$$
\boxed{
\frac1m\sum_{j=1}^m\delta_{y_{j,m,a}}
\ \Longrightarrow\
\frac{\mathbf1_{(0,L)}(y)}
{\pi\sqrt{y(L-y)}}\,dy.
}
\tag{25}
$$

Here is a short proof that keeps the role of (21) explicit. All zeros lie in \([0,L_a]\). Take a weakly convergent subsequence of their zero measures. The Joukowski maximum principle and (24) give, for \(z\notin[0,L]\),

$$
\limsup\frac1m\log|T_{m,a}(z)|
\le
\log(L/4)+g_{[0,L]}(z),
\tag{26}
$$

where \(g_{[0,L]}\) is the Green function with pole at infinity. The right side is the logarithmic potential of the arcsine measure. The limiting zero potential is harmonic off \([0,L]\); its difference from the arcsine potential is nonpositive there and vanishes at infinity. Infinity is an interior point of that harmonic domain on the sphere, so the maximum principle makes the difference identically zero. Equality of the Stieltjes transforms then identifies the limiting measure. Every subsequence has the same limit, proving (25).

For completeness, the Joukowski estimate in (26) follows directly by applying the maximum principle to
\(w^{-m}T_{m,a}(L_a/2+(L_a/4)(w+w^{-1}))\)
on \(|w|\ge1\). No asymptotic formula for a continuous surrogate orthogonal polynomial is required.

## Reference potential

For \(m/a\to\Lambda\) with \(0<\Lambda<\sqrt{p_0+1}/8\), the proved bound (21), together with (19) and (25), yields, uniformly for \(u,v\) in fixed compact physical ranges,

$$
\begin{aligned}
\liminf_{a\to\infty}\frac1m
\log\left|\frac{Q_{m,a}(-u)}{Q_{m,a}(v)}\right|
&\ge G_+(u,v),\\
G_+(u,v)
&=
2\log
\frac{1+\sqrt{1+(u-1)L}}
     {1+\sqrt{1-(v+1)L}}.
\end{aligned}
\tag{27}
$$

The formula follows by putting \(y=L(1+\cos\theta)/2\) in the arcsine integral, or by differentiating that elementary integral and fixing its value at zero.

At the endpoint relevant to the box,

$$
\boxed{
G_+(p_0,-1)
=2\log
\frac{\sqrt{p_0+1}+\sqrt{2p_0}}
     {2\sqrt{p_0+1}}
=0.254126630557\ldots .
}
\tag{28}
$$

There is also a concrete root-count consequence. For every fixed \(P>p_0\), (6) and (25) imply

$$
\boxed{
\liminf_{a\to\infty}
\frac{\#\{j:\zeta_{j,a}\le P\}}m
\ge
1-\frac2\pi
\arcsin\sqrt{\frac{p_0+1}{P+1}}.
}
\tag{29}
$$

For example, at least half of the actual Padé roots lie below \(2p_0+1=9.4\), in the limiting lower-density sense. This is a proved statement about the actual denominator in the displayed degree range. Its proof uses the uniform discrete norm comparison, rather than weak measure convergence alone.

## Degree \(0.227a\)

Take

$$
m=\lfloor\Lambda a\rfloor,\qquad
\Lambda=\frac{227}{1000},\qquad
s=\frac{23}{100},\quad z=\frac7{25},\quad
\kappa=\frac3{20}.
\tag{30}
$$

The actual transport uses denominator \(L_aQ_{m,a}\) and projection degree \(n=m+k_a+1\), with \(k_a\le68\). The finite-degree correction does not change the exponential rate.

Define

$$
\Phi(x)=4\pi\left[
\sqrt x+\sqrt{\beta(\beta-x)}-\beta
\right],
\qquad
g(x)=\operatorname{arcosh}\frac{c-x}{d},
\quad c=\frac{51}{200},\ d=\frac1{40}.
\tag{31}
$$

All Padé roots exceed \(p_0\). Consequently the source phase

$$
\Phi(x)-a^{-1}\log|Q_{m,a}(\xi(x))|
+(n/a)g(x)
\tag{32}
$$

is increasing on \(0<x\le\kappa\), for large \(a\): the denominator term has positive derivative, \(\Phi'(x)>7\pi/3\), and \((n/a)|g'(x)|<2.28\).

On the target, the second derivative of
\(\Phi(x)-a^{-1}\log|Q_{m,a}(\xi(x))|\)
is bounded above by

$$
-43+\frac{m/a}{d^2(p_0-1)^2}
<-43+35.5<0.
\tag{33}
$$

The bounded exceptional factor adds only \(O(a^{-1})\) to this target curvature. The target minimum is therefore at an endpoint. It is the left endpoint \(s\), since \(\Phi(z)>\Phi(s)\) and
\(|Q_{m,a}(-1)|>|Q_{m,a}(1)|\).

Thus the full source-and-target box margin has the lower asymptotic bound

$$
\eta_{\mathrm P}
\ge
\Phi(s)-\Phi(\kappa)
-\Lambda\operatorname{arcosh}p_0
+\liminf\frac1a
\log\left|\frac{Q_{m,a}(-p_0)}{Q_{m,a}(-1)}\right|.
\tag{34}
$$

The proved sampling range contains \(\Lambda=.227\), so (28) gives

$$
\boxed{
\eta_{\mathrm P}
\ge
\Phi(s)-\Phi(\kappa)
-.227\bigl[\operatorname{arcosh}p_0-G_+(p_0,-1)\bigr]
=0.000892060869\ldots>0.
}
\tag{35}
$$

The corresponding endpoint threshold is

$$
\frac{\Phi(s)-\Phi(\kappa)}
     {\operatorname{arcosh}p_0-G_+(p_0,-1)}
=0.227479700208\ldots .
\tag{36}
$$

Equation (35), the all-spin entropy comparison, and the finite-factor estimates establish an eventual box bound for the degree chosen in the companion Padé error calculation. The root-potential and box conclusions are therefore proved for the actual discrete construction.

The full inverse-energy objective and its anchor remain open. An upper bound for the explicitly rescaled pairing \(e^{4\pi\beta a}|\langle\dot G,h\rangle|\), as in [pade-error-rate.md](pade-error-rate.md), does not by itself bound the exactly normalized quotient \(|\langle\dot G,h\rangle|/\sqrt{Q(\dot G)}\): that would also require a matching lower rate for \(Q(\dot G)\). Neither that quotient nor the complete inverse and anchor is controlled by the box theorem here.
