# Actual exterior lower bound for the heat window

Date: 2026-09-22. This note completes the weak-heat part of the actual-witness analysis. It uses the exact witness and source normalization in [heat-window.md](../work/heat-window.md) and the explicit contributing contour proved in [heat-cycle-lemma.md](heat-cycle-lemma.md). The contour proof and its rational inequalities were independently checked by two reviewers. The complete contour and actual-ratio argument passed a further [independent review](../work/heat-tail-independent-review.md). No parameter scan enters the argument.

## Result and scope

Fix

\[
0<\kappa\le\frac14,\qquad \kappa<\beta<1,\qquad
0<u\le\frac15,\qquad 0\le\eta\le\beta^{3/2}.
\]

All parameters are fixed before \(a\to\infty\). For \(\eta=0\), use the fixed-order witness with \(\nu=32\). For \(\eta>0\), use \(\nu_a=\lceil2\pi\eta a\rceil\). In either case, the adjacent order is normalized separately at zero, as in (9) of the heat-window note. Let \(v_a\) denote the resulting witness and put

\[
\mathcal Q_a=
\frac{\left|\sum_J\int v_a(E)\,d\nu_{\kappa a,J}(E)\right|}
{\displaystyle\sum_J\int_{\Omega_{\beta a}^c}
 |v_a(E)|H_{a,J}(E)\,d\omega_J(E)}.
\tag{1}
\]

The source and majorant have exactly the inherited meaning of the heat-window theorem. The denominator is its actual absolute pairing, not a contour upper estimate. Then

\[
\boxed{
\limsup_{a\to\infty}\frac1a\log\mathcal Q_a
\le2\pi\left(\log5-\frac{17}{10}\right)<0.
}
\tag{2}
\]

Thus this part of the fixed-parameter heat-window family cannot produce a nonnegative exponential obstruction from its actual unsigned relative ratio. The result does not address arbitrary linear combinations of windows, parameters depending on \(a\), or the full modular dual class. It does not assert feasibility of a repair.

## Exact contour and action

Write

\[
\lambda=2\pi a,\qquad d=1-u^2,\qquad x_0=u^{-2},
\qquad R=\sqrt{x_0d/\beta},\qquad M=\beta R.
\]

The minus heat transform has the exact Bromwich representation

\[
I_\nu(\lambda,x)
=\frac{1+u}{2\pi i}\int_{\Re z=\sigma>0}
\frac{\exp\{\lambda[\beta(z+z^{-1})-ux-xd/(z+u)]\}}
{z^{\nu+1}(z+u)}\,dz.
\tag{3}
\]

For integral \(\nu\), the integrand is single-valued and holomorphic away from its two isolated singularities \(0,-u\). The large left closing arc vanishes, so (3) equals a counterclockwise closed contour surrounding both singularities. This step is exact for every \(a\).

For growing order, write \(\nu=\lambda\eta+\delta\), with \(0\le\delta<1\), and use

\[
\Psi(z;x)=\beta(z+z^{-1})-xF_u(z)-\eta\log z,
\qquad F_u(z)=\frac{uz+1}{z+u}=u+\frac d{z+u}.
\tag{4}
\]

For fixed order, set \(\eta=0\), and keep the entire power \(z^{-\nu-1}\) in the amplitude. At \(x=x_0\), put

\[
z=Rw-u=R(w-v),\quad p=R^{-2},\quad v=u/R,\quad q=\eta/M.
\]

The phase becomes

\[
\Psi=-u(x_0+\beta)-\eta\log R+Mf_v(w),
\qquad
f_v(w)=w-w^{-1}+\frac p{w-v}-q\log(w-v).
\tag{5}
\]

The bounds

\[
p<0.042,\quad v<0.041,\quad q<0.205,\quad
c=\sqrt{1-p}>0.978
\]

hold throughout the stated parameter range. At \(v=0\), the two saddles are

\[
w_0^\pm=\frac{q\pm i\sqrt{4(1-p)-q^2}}2,
\qquad \Re f_0(w_0^\pm)=-q\log c\ge0.
\]

The contour lemma proves a unique simple saddle \(w_*^\pm(v)\) within distance \(0.01\) of each \(w_0^\pm\), uniformly for \(0\le v\le u/R\). It constructs an exact closed cycle passing through both full saddles, with negative real second derivative on each local arc and a strict real-phase gap on the remaining cycle. Consequently both saddle coefficients are nonzero. This is a contribution theorem, not an inference from the locations of polynomial roots.

A sharper action estimate follows by varying only \(v\), holding \(p,q\) fixed. The unique simple saddle depends analytically on \(v\); on its disk \(|w_*-v|>0.927\). Stationarity gives

\[
\frac d{dv}f_v(w_*(v))
=\frac p{(w_*(v)-v)^2}+\frac q{w_*(v)-v},
\]

and hence

\[
\left|\frac d{dv}f_v(w_*(v))\right|
\le\frac{0.042}{0.927^2}+\frac{0.205}{0.927}<\frac12.
\]

Starting from \(\Re f_0\ge0\) and using \(Mv=\beta u\), the upper-half-plane saddle \(z_*=Rw_*^+-u\) therefore satisfies

\[
\boxed{
C:=\Re\Psi(z_*;x_0)
\ge-u(x_0+\beta)-\eta\log R-\frac{\beta u}{2}.
}
\tag{6}
\]

All contour estimates have strict margins in a larger parameter box. For each fixed allowed \((u,\beta,\eta)\), they consequently persist on an open neighborhood of \(x_0\). The saddle expansion is uniform when \(x=x_0+s/a\), \(|s|\le1\), and in the growing-order residual powers \(\delta\in[0,2]\).

## Plus transform and normalization

Let \(N\) be the zero-energy normalization exponent. For fixed order \(N=2\beta\). For growing order,

\[
z_0=\frac{\eta+\sqrt{\eta^2+4\beta^2}}{2\beta},
\qquad
N=\beta(z_0+z_0^{-1})-\eta\log z_0.
\tag{7}
\]

The latter is the positive-real minimum of the zero-energy phase, so \(N\le2\beta\). In the weak regime \(\eta\le\beta^{3/2}<\beta\), one also has \(1<z_0<2\) and

\[
N\ge2\beta-\beta\log2>0.
\tag{8}
\]

The plus transform uses heat parameter \(1/u\). Its real phase strictly decreases along each positive vertical line away from its real point. The line \(\Re z=1\) therefore gives the elementary complete-transform upper rate

\[
\limsup_{a\to\infty}\frac1\lambda\log|T_rf_{\nu,\beta a}(xa)|
\le2\beta-x,
\tag{9}
\]

uniformly near \(x_0\); the same holds for the adjacent order. The prefactor is absolutely integrable on this line, and the growing-order logarithmic term is nonpositive there. After normalization and multiplication by the scalar critical weight, (8) gives

\[
2\sqrt{x_0}+2\beta-x_0-N
\le2+2/u-u^{-2}\le-13.
\tag{10}
\]

By contrast, the complex-pair weighted normalized rate will exceed \(1\). Thus neither plus transform can cancel that pair.

The adjacent-order subtraction also leaves a nonzero complex coefficient. In growing order the zero-energy asymptotic is

\[
d_{\nu,r}
\sim D_\delta\lambda^{-1/2}e^{\lambda N},
\qquad D_\delta>0,
\qquad D_{\delta+1}=D_\delta/z_0.
\]

At the complex saddle, replacing \(\nu\) by \(\nu+1\) multiplies the local minus-transform amplitude by \(z_*^{-1}\). Since the witness subtracts the two normalized odd transforms, its surviving complex coefficient is proportional to

\[
\frac{z_0}{z_*}-1\ne0.
\tag{11}
\]

For fixed order, the normalization is

\[
d_{\nu,r}
\sim\frac{r(\nu+1/2)}{\sqrt{2\pi}(2\beta)^{3/2}}
\lambda^{-3/2}e^{2\beta\lambda},
\]

so the surviving coefficient is instead proportional to

\[
\frac{\nu+1/2}{(\nu+3/2)z_*}-1\ne0.
\tag{12}
\]

Both inequalities follow because \(z_*\) is nonreal. The remaining local Gaussian amplitude is nonzero by the contour lemma. In growing order all these factors depend continuously on \(\delta\) in a compact interval and are bounded away from zero in modulus. Their constants need only be uniform in \(a\) for each fixed parameter triple.

## Absolute pairing over a fixed energy interval

Put \(\Theta=\Im\Psi(z_*;x_0)\). The exact contributing contour, the negligible plus transform, and (11)–(12) give the uniform local form

\[
\begin{aligned}
v_a(x_0a+s)
={}&\lambda^\gamma e^{\lambda(C-N)}
\bigl[
2\Re\{b_a e^{i\lambda\Theta}
 e^{-2\pi F_u(z_*)s}\}+O(\lambda^{-1})
\bigr],\\
&\hspace{35mm}|s|\le1,
\end{aligned}
\tag{13}
\]

where \(\gamma=1\) for fixed order and \(\gamma=0\) for growing order. The coefficients obey \(0<c_1\le|b_a|\le c_2<\infty\). In (13), the error is additive after the common displayed exponential and polynomial factors; a relative error for the real oscillatory sum is not asserted.

The oscillation frequency in \(s\) is nonzero:

\[
\Im[-F_u(z_*)]=\frac{d\Im z_*}{|z_*+u|^2}>0.
\tag{14}
\]

For any fixed nonreal \(F\), the continuous function

\[
\vartheta\longmapsto
\int_{-1}^1\left|\Re\{e^{i\vartheta}e^{-2\pi Fs}\}\right|\,ds
\]

has a strictly positive minimum on the phase circle: if its minimum were zero, the cosine with nonzero frequency would vanish throughout an interval. Compactness in phase, the lower bound on \(|b_a|\), and the additive error in (13) therefore imply

\[
\int_{-1}^1|v_a(x_0a+s)|\,ds
\ge c\lambda^\gamma e^{\lambda(C-N)}
\tag{15}
\]

for all sufficiently large \(a\). This averaging removes individual cosine zeros without any assumption about the phase sequence \(\lambda\Theta\) or the rounding sequence \(\delta_a\).

The scalar measure is \(d\omega_0=dE/E\). Uniformly for \(|s|\le1\),

\[
H_{a,0}(x_0a+s)\frac{ds}{x_0a+s}
=a^{-11}e^{2\lambda\sqrt{x_0}}h_a(s)\,ds,
\]

where \(h_a\) tends uniformly to a strictly positive function. Since \(x_0>\beta\), this interval lies in the exterior for all sufficiently large \(a\). Taking only this scalar interval in the denominator yields

\[
\boxed{
\liminf_{a\to\infty}\frac1a\log
\sum_J\int_{\Omega_{\beta a}^c}|v_a|H_{a,J}\,d\omega_J
\ge2\pi\bigl(2/u+C-N\bigr).
}
\tag{16}
\]

## Elementary separation from the source

By (6), \(N\le2\beta\), and \(R>1\),

\[
\begin{aligned}
2/u+C-N
&\ge\frac1u-\frac32\beta u-2\beta-\eta\log R\\
&\ge\frac1u-\frac32\beta u-2\beta
-\beta^{3/2}\left[\log(1/u)-\frac12\log\beta\right].
\end{aligned}
\tag{17}
\]

The right side decreases with \(\beta\in(0,1]\): its derivative is

\[
-\frac32u-2-\frac32\sqrt\beta\log(1/u)
+\frac34\sqrt\beta\log\beta+\frac12\sqrt\beta<0.
\]

At \(\beta=1\), writing \(t=1/u\ge5\) gives \(t-3/(2t)-2-\log t\), which increases with \(t\). Consequently

\[
\boxed{2/u+C-N\ge\frac{27}{10}-\log5>1.}
\tag{18}
\]

For the last strict inequality, \(e^{17/10}>5\) already follows by summing the first five nonnegative terms of its exponential series.

The reviewed source theorem gives the exact numerator rate

\[
2\pi\max_{0\le x\le\kappa}\{2\sqrt x+S_\eta(x)-N\}.
\]

Here \(S_\eta(0)=N\) and \(S_\eta'(x)=-F_u(z_x)<0\); for fixed order use \(S_0=\Phi_u\). Thus this rate is at most \(4\pi\sqrt\kappa\le2\pi\). Combining this upper bound with (16)–(18) proves (2).

## Review boundary

The conclusion uses the actual exterior lower bound (16), so it is stronger than a limitation on the earlier vertical-contour majorant. It applies only to the specified normalized adjacent-order heat witness with fixed parameters. Its source numerator still uses the original vacuum-source factorization and remainder premises. The exterior argument itself is an exact contour calculation followed by a local Gaussian expansion and an absolute-value integral over a fixed scalar energy interval.


## Full fixed-parameter family

Combine (2) with the actual-ratio result in [heat-saddle.md, equation (27)](heat-saddle.md). For every fixed

\[
0<\kappa\le1/4,\qquad \kappa<\beta<1,\qquad
0<u<1,\qquad \eta\ge0,
\]

the prescribed adjacent-order heat witness satisfies

\[
\boxed{\limsup_{a\to\infty}a^{-1}\log\mathcal Q_a<0.}
\]

The moderate-heat region uses the exterior interval immediately beyond the protected boundary; the large-order region uses the same interval and a different source comparison. The present complex-cycle argument covers their remaining weak-heat region. The fixed-order choice at η = 0 is ν = 32; at η > 0 it is ν_a = ceil(2πηa). This is a pointwise statement in fixed parameters, not a negative margin uniform over all parameters, and it does not cover parameters changing with a or arbitrary linear combinations of windows.
