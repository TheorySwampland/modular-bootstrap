# Growing scalar functionals

Date: 11 September 2026. Scope: the full torus class in the [authoritative statement](../input/source/notes/conjectures/conjectures.tex), under a hypothetical fixed positive gap margin. This note strengthens the necessary projected remainder rate from [scalar positivity](scalar-positivity-route.md). It includes the exponential cost of the growing polynomial and controls its application to the ordinary cutoff completion exactly.

## Result

For every fixed \(\varepsilon>0\), a family with

$$
g\geq(1/12+\varepsilon)c,\qquad c\longrightarrow\infty,
$$

must satisfy

$$
\boxed{
\Gamma_{\mathrm{nc}}
\geq\frac{10397}{10000}\,\pi\sqrt{\varepsilon/3}.
}
\tag{1}
$$

Here \(\Gamma_{\mathrm{nc}}\) is the constant-plus-Eisenstein rate of the ordinary cutoff remainder, with the central-charge limit preceding cutoff removal, as defined in [the remainder note](remainder-rate-route.md). The factor \(1.0397\) is a rigorously verified improvement over the preceding factor one. It is a convenient explicit value, not a claim of optimality.

The functional has order proportional to \(c\), with a gap-sign factor times the square of a polynomial in a finite Laplace shift. Its coefficient normalization has exponential cost, which is included in (1). The argument requires neither integer multiplicities nor parity symmetry or a positive twist gap. No upper remainder estimate tending to zero, and no proof of Conjecture C, follows.

## An exact positive scalar model of the denominator-one orbit

Write

$$
a=\frac{c-1}{12},\qquad
V_a(\tau)=\sqrt{\operatorname{Im}\tau}\,
e^{2\pi a\operatorname{Im}\tau}|1-e^{2\pi i\tau}|^2.
$$

The denominator-one part of the angular vacuum completion unfolds to

$$
A_{1,a}(t)=\int_{\mathbb R}V_a\!\left(-\frac1{x+it}\right)dx.
\tag{2}
$$

This integral converges absolutely. At large \(|x|\), its square-root height is \(O_t(|x|^{-1})\), while the vacuum null factor is \(O_t(|x|^{-2})\). No Poincaré regularization is needed for (2).

For \(a>2\), set

$$
A_\pm=\frac{a-1\pm\sqrt{a(a-2)}}2.
$$

The following identity is exact:

$$
A_{1,a}(t)=\sqrt t\int_0^\infty
\rho_{1,a}(E)e^{-2\pi Et}\,dE,
\tag{3}
$$

where

$$
\begin{aligned}
\rho_{1,a}(E)=\frac1E\big[&
\cosh(4\pi\sqrt{aE})
+\cosh(4\pi\sqrt{(a-2)E})\\
&-2\cosh(4\pi\sqrt{A_+E})
-2\cosh(4\pi\sqrt{A_-E})+2\big].
\end{aligned}
\tag{4}
$$

This is the zeta-free density in the [scalar-crossing calculation](scalar-crossing-route.md), now identified directly with an ordinary convergent orbit integral.

For completeness, consider one virtual seed with shifted polar energy \(-A\) and spin \(J\), where \(A>|J|\). Its transformed exponential is

$$
\exp\!\left[
\frac{\pi(A+J)}{t-ix}+\frac{\pi(A-J)}{t+ix}
\right].
$$

Expand after subtracting its zeroth term, and use

$$
\int_{\mathbb R}
(t-ix)^{-\alpha}(t+ix)^{-\beta}\,dx
=\frac{2\pi\Gamma(\alpha+\beta-1)}
{(2t)^{\alpha+\beta-1}\Gamma(\alpha)\Gamma(\beta)}.
\tag{5}
$$

The parameters in this use are \(\alpha=k+1/2\), \(\beta=l+1/2\), with \(k+l\geq1\). The series is absolutely integrable after that subtraction. Summing at fixed \(k+l\) gives the seed density

$$
\frac{
\cosh(4\pi\sqrt{\alpha_+E})
+\cosh(4\pi\sqrt{\alpha_-E})-2}{E},
\qquad
\alpha_\pm=\frac{A\pm\sqrt{A^2-J^2}}2.
$$

Combining the vacuum seeds \((A,J;d)=(a,0;1),(a-1,\pm1;-1),(a-2,0;1)\) cancels the zeroth terms and proves (3)–(4).

The density in (4) is positive on \(E>0\). Its coefficient of \(E^{m-1}\) is

$$
\frac{(16\pi^2)^m}{(2m)!}
\left[a^m+(a-2)^m-2(A_+^m+A_-^m)\right].
$$

The vector \((a,a-2,0,0)\) majorizes \((A_+,A_+,A_-,A_-)\). The coefficient vanishes for \(m=1\), and strict convexity makes it positive for every \(m\geq2\). In particular, \(\rho_{1,a}(E)=32\pi^4E+O_a(E^2)\) near zero.

At \(E=ua\), uniformly for \(u\) in a compact positive interval,

$$
\rho_{1,a}(ua)
\sim\frac{(1-e^{-2\pi\sqrt u})^2}{2ua}
e^{4\pi a\sqrt u}.
\tag{6}
$$

This follows by expanding the square roots in (4); the vacuum null factor remains strictly positive. A useful bound for the tails is

$$
0\leq\rho_{1,a}(E)
\leq C a^2 E e^{4\pi\sqrt{aE}},
\qquad a>2,\ E>0,
\tag{7}
$$

with an absolute constant. For example, bound the positive coefficient bracket by \(2a^m\), start the series at \(m=2\), and use the Taylor remainder bound for the hyperbolic cosine.

## Transfer to the ordinary cutoff completion

Let \(A_{c,\eta}(t)=\int_{-1/2}^{1/2}(P_{c,\eta}-V_a)(x+it)dx\), using the cutoff completion in the [angular note](angular-integral-route.md). For each fixed \(0<Y<U<\infty\) and \(0<\eta<\min(1,Y)\),

$$
\sup_{t\in[Y,U]}
|A_{c,\eta}(t)-A_{1,a}(t)|
\leq C_{\eta,Y,U}
\left[e^{2\pi a\eta}+e^{2\pi a/(4Y)}\right].
\tag{8}
$$

The identity term cancels because its cutoff equals one. Denominator-one terms unfold as in (2), with the extra cutoff \(\chi_\eta(t/(x^2+t^2))\). Its omitted part has image height at most \(\eta\), and its remaining amplitude has a uniformly integrable \(|x|^{-3}\) tail. Every term with denominator at least two has image height at most \(1/(4Y)\). Only finitely many such terms survive at fixed cutoff on the compact strip. These observations prove (8), with constants independent of \(c\).

The exact identity (3) and error (8) are needed here. Applying order proportional to \(c\) differences to a fixed-height asymptotic formula with only a relative \(O(c^{-1})\) error would not justify the calculation below.

## A growing bounded gap functional

Put

$$
R=\pi\sqrt{\varepsilon/3},\qquad
Y_*=(12\varepsilon)^{-1/2},\qquad
Y=\frac{17}{20}Y_*,
$$

and choose

$$
s_c=\frac1{\pi\varepsilon c},\qquad
d_c=\frac{s_c}{2},\qquad
n_c=\left\lfloor\frac{Rc}{50}\right\rfloor,
\qquad q=e^{-2},\quad p=q/2.
\tag{9}
$$

Define the polynomial and its real coefficients by

$$
K_c(z)=
\frac{(z-q)(z-p)^{2n_c}}
{(1+q)(1+p)^{2n_c}}
=\sum_{j=0}^{N_c}b_{c,j}z^j,
\qquad N_c=2n_c+1.
\tag{10}
$$

All roots are positive, so the coefficients alternate in sign. Consequently,

$$
\sum_{j=0}^{N_c}|b_{c,j}|=1.
\tag{11}
$$

The normalization explicitly pays the exponential coefficient cost \((1+p)^{2n_c}\). The degree obeys \(N_c/c\to R/25\).

For a scalar function \(f\), let

$$
\mathcal L_c[f]
=\int_Y^{Y+d_c}
\sum_{j=0}^{N_c}b_{c,j}
\frac{f(t+js_c)}{\sqrt{t+js_c}}\,dt.
\tag{12}
$$

The actual scalar mass is \(B_c(t)=\sqrt t\int e^{-2\pi Et}d\mu_{c,0}(E)\), with \(E\geq\varepsilon c+1/12\). Hence

$$
e^{-2\pi E s_c}<q,
\qquad
\mathcal L_c[B_c]
=\int d\mu_{c,0}(E)
\int_Y^{Y+d_c}e^{-2\pi Et}K_c(e^{-2\pi Es_c})dt
\leq0.
\tag{13}
$$

This is exact for the discrete scalar measure; no continuum replacement of the actual spectrum is made.

All integration windows in (12) are disjoint, and their union lies in \([Y,U]\) with \(U=Y_*\) for sufficiently large \(c\): their upper endpoint divided by \(Y_*\) tends to \(17/20+2/25=0.93\). The scalar norm identity therefore gives

$$
|\mathcal L_c[R_0]|\leq C_c\|\Pi_{\mathrm{nc}}R\|_2,
\tag{14}
$$

where

$$
\begin{aligned}
C_c^2
={}&\frac3\pi|\mathcal L_c[1]|^2
+2\sum_j b_{c,j}^2
\int_{Y+js_c}^{Y+d_c+js_c}u\,du,\\
\frac{2Yd_c}{N_c+1}
\leq{}&C_c^2
\leq\frac{3d_c^2}{\pi Y}+2Ud_c.
\end{aligned}
\tag{15}
$$

The lower estimate uses \(\sum_jb_{c,j}^2\geq1/(N_c+1)\). Thus the explicit Cauchy–Schwarz norm bound has zero exponential rate. Both the polynomial coefficient cost and the shrinking-window cost have been accounted for. No assertion about equality with the operator norm on the scattering-compatible subspace is needed.

The constant term in (15) is retained. The functional does not generally annihilate constants, so (14) concerns the constant-plus-Eisenstein projection.

## Exact exponential separation

Set \(x=E/(\varepsilon c)\). The time integral in (13) is exactly

$$
\int_Y^{Y+d_c}e^{-2\pi Et}dt
=e^{-2\pi YE}\frac{1-e^{-x}}{2\pi\varepsilon c x}.
\tag{16}
$$

By (3), the same kernel evaluates \(\mathcal L_c[A_{1,a}]\) against the positive density \(\rho_{1,a}\). Equation (6) and \(2n_c/c\to R/25\) give the normalized exponential rate

$$
F(x)=2\sqrt x-\frac{17}{20}x
+\frac1{25}\log\left|
\frac{e^{-2x}-p}{1+p}
\right|.
\tag{17}
$$

The density contribution is \(2R\sqrt x\); the Laplace factor contributes \(-17Rx/20\); the logarithmic term includes the full coefficient normalization. The extra factor \((e^{-2x}-q)/(1+q)\) determines the gap sign and has zero exponential rate away from \(x=1\).

The elementary inequalities proved below are

$$
\boxed{
F(99/100)>1.03971416,
\qquad
\sup_{x\geq1}F(x)<1.03966.
}
\tag{18}
$$

The first point lies strictly below the gap. A small fixed neighborhood of it gives a positive contribution with exponent greater than \(1.0397R\). The entire negative contribution, supported on \(x\geq1\), has upper exponent at most \(1.03966R\). The uniform positive-density asymptotic (6) proves the local lower estimate; (7) gives an integrable Gaussian-in-\(\sqrt{x}\) tail after the factor \(e^{-17Rcx/20}\), and proves the global upper estimate by the ordinary Laplace bound.

For clarity, the polynomial zero at \(x=1+\tfrac12\log2\) causes no loss of uniformity in that bound. Remove a fixed small neighborhood of it, use uniform convergence of the logarithmic exponents on the complement, and bound the kernel directly by a fixed small number to the power \(2n_c\) within that neighborhood. The floor in \(n_c\) affects none of these rates. The zero at the gap endpoint can only reduce the upper estimate.

It follows that \(\mathcal L_c[A_{1,a}]>0\) eventually and

$$
\liminf_{c\to\infty}\frac1c
\log\mathcal L_c[A_{1,a}]>1.0397R.
\tag{19}
$$

Here and below, limits run along the hypothetical family. The strict inequality follows because (18) supplies a strictly larger fixed rate.

Choose any fixed

$$
0<\eta<\min\left(1,Y,\frac1{4Y}\right).
\tag{20}
$$

Equations (8), (11), and (12) imply

$$
|\mathcal L_c[A_{c,\eta}-A_{1,a}]|
\leq\frac{d_c}{\sqrt Y}C_{\eta,Y,U}
\left[e^{2\pi a\eta}+e^{2\pi a/(4Y)}\right].
$$

Its exponential rate is at most

$$
\frac{\pi}{24Y}=\frac5{17}R,
\tag{21}
$$

which is strictly below (19). Thus (19) also holds with the actual cutoff completion \(A_{c,\eta}\).

The exact identity \((R_{c,\eta})_0=B_c-A_{c,\eta}\), (13), and (14) now give

$$
\|\Pi_{\mathrm{nc}}R_{c,\eta}\|_2
\geq\frac{\mathcal L_c[A_{c,\eta}]}{C_c}.
\tag{22}
$$

Taking the central-charge limit at every fixed cutoff (20), then removing the cutoff, proves (1). The height interval is fixed once \(\varepsilon\) is fixed. The degree and window sizes depend on \(c\), but they stay within that one compact interval, and (8) is uniform there. No central-charge-dependent cutoff is used.

## An elementary certificate for the rate comparison

The following proof of (18) covers the full half-line; it is not a sampled extremum calculation. Put

$$
x_p=1+\frac{\log2}{2},\qquad
b(x)=2\sqrt x-\frac{17}{20}x.
$$

On \([1,x_p)\), the logarithm in (17) is \(\log(e^{-2x}-p)-\log(1+p)\). Its second derivative is negative, as is \(b''\). Moreover, \(F'(1)=-1/100\). Therefore \(F\) decreases there and

$$
F(x)\leq F(1)
=\frac{23}{20}-\frac1{25}\log(2e^2+1)
<1.0396552.
$$

For \(x>x_p\), the logarithm \(\log((p-e^{-2x})/(1+p))\) increases with \(x\). The function \(b\) has maximum \(20/17\) and decreases for \(x>400/289\). Split this region at \(17/10\) and \(19/10\). The following upper estimates result:

| Interval | Bound for \(b\) | Bound for the logarithm | Upper bound for \(F\) |
| --- | --- | --- | --- |
| \((x_p,17/10]\) | \(20/17\) | \(-3.438\) | \(1.038951\) |
| \([17/10,19/10]\) | \(1.162681\) | \(-3.1599\) | \(1.036285\) |
| \([19/10,\infty)\) | \(1.14181\) | \(-2.75862\) | \(1.0314652\) |

For the positive point, the rational bounds

$$
\sqrt{0.99}>0.9949874,
\qquad
\log\frac{e^{-1.98}-p}{1+p}>-2.719016
$$

give

$$
F(0.99)
>2(0.9949874)-\frac{17}{20}(0.99)
-\frac{2.719016}{25}
=1.03971416.
$$

All decimal endpoints here are exact rationals. They were checked with rational arithmetic, using

$$
S_{40}(z)=\sum_{k=0}^{40}\frac{z^k}{k!},\qquad
S_{40}(z)\leq e^z\leq
S_{40}(z)+\frac{z^{41}/41!}{1-z/42},
\qquad 0\leq z\leq4,
\tag{23}
$$

and reciprocal intervals for negative arguments. The tail bound is geometric, since every successive omitted-term ratio is at most \(z/42\). Logarithm comparisons were checked by exponentiating, and square-root comparisons by squaring positive rational endpoints. The required exponential comparisons are precisely

$$
\begin{aligned}
e^{-1.98}-p&>(1+p)e^{-2.719016},\\
2e^2+1&>e^{2.75862},\\
p-e^{-3.4}&<(1+p)e^{-3.438},\\
p-e^{-3.8}&<(1+p)e^{-3.1599}.
\end{aligned}
$$

Together with \(\sqrt{1.7}<1.3038405\) and \(\sqrt{1.9}<1.378405\), these prove every entry of the table. The rational checker uses no floating-point search or numerical assumption.

## Comparison and limitation

The available thermal upper estimate is still

$$
\Gamma_{\mathrm{nc}}\leq\Gamma\leq\frac{\pi}{6y_0},
\qquad y_0=\frac{\sqrt3}{2}.
$$

With \(\kappa=10397/10000\), (1) only implies

$$
\varepsilon\leq\frac1{9\kappa^2}
\approx0.102787761,
\qquad
\frac1{12}+\varepsilon\lesssim0.186122.
$$

This improves the weak \(7/36\) comparison from the preceding scalar functional, while remaining far weaker than the existing published universal gap bound. In particular, it does not exclude arbitrarily small fixed positive margins. More generally, a new upper estimate \(\Gamma_{\mathrm{nc}}\leq\gamma\) would combine with this note to require \(\varepsilon\leq3\gamma^2/(\kappa^2\pi^2)\).

The calculation establishes a concrete use of order proportional to \(c\) beyond the preceding fixed odd-order obstruction. It does not optimize over all polynomial squares, all bounded scalar functionals, or the scattering-compatible dual norm. No inverse-Laplace density exponent is substituted for a norm exponent: the bounded functional (14), the coefficient normalization (10), and the exact transfer (8) supply that implication.

## Verification

One independent reviewer verified the exact density (3)–(4), coefficient positivity, and uniform cutoff error (8), including an independent small-energy coefficient check. Another independently established the full-half-line inequality (18) by the rational certificate (23), and checked the scaling, disjoint-window norm bounds, floor in the degree, and cutoff quantifiers. The rational assertions were executed successfully through \(\texttt{uv run}\) using only Python's standard-library fraction arithmetic.

The [exact rational checker](growing-scalar-check.py) is retained with this note. From the repository root, run:

    UV_CACHE_DIR=/private/tmp/modular-bootstrap-c-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/modular-bootstrap-c-pycache uv run python research/modular-bootstrap-conjecture-c/work/growing-scalar-check.py

It certifies the four exponential comparisons, three square-root comparisons and rational endpoint arithmetic above. The analytic interval argument, not a finite sampled grid, extends those checks to the whole tail.

The general fixed-gap problem remains open. The new result is the necessary rate (1), together with an exact transfer that makes growing scalar polynomial functionals legitimate for the ordinary cutoff remainder.
