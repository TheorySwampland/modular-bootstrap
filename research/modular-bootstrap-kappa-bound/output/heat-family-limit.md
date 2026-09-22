# Limit of the heat contour bound

Date: 2026-09-22. This note proves a limitation of the explicit contour-rate formula in [heat-window.md](../work/heat-window.md), including both fixed and growing order. It does not bound the attainable κ of the construction, and it does not rule out a stronger analysis of the actual heat witness that improves its exterior upper estimate. The full proof passed [independent review](../work/heat-family-review.md).

## Theorem

Fix

\[
0<\kappa\le\frac14,\qquad \kappa<\beta<1,\qquad
0<u<1,\qquad \eta\ge0.
\]

Define

\[
F_u(z)=\frac{uz+1}{z+u},\qquad
\Psi_{u,\eta}(z;x)=\beta(z+z^{-1})-xF_u(z)-\eta\log z,
\]

\[
S_\eta(x)=\inf_{z>0}\Psi_{u,\eta}(z;x),
\]

\[
\begin{aligned}
D_{u,\eta}(x)=\inf_{\sigma>0}\sup_{w\ge0}
\bigg[&\beta\sigma-ux+
\frac{\beta\sigma}{\sigma^2+w}
-\frac{x(1-u^2)(\sigma+u)}{(\sigma+u)^2+w}\\
&-\frac\eta2\log(\sigma^2+w)\bigg],
\end{aligned}
\tag{1}
\]

and the necessary relative-error lower rate

\[
R_{u,\eta}(\kappa,\beta)=2\pi\left[
\max_{0\le x\le\kappa}(2\sqrt x+S_\eta(x))
-\sup_{x\ge\beta}(2\sqrt x+D_{u,\eta}(x))
\right].
\tag{2}
\]

For \(\eta=0\), these definitions agree with the fixed-order phase and contour envelope in the heat-window note. Then

\[
\boxed{R_{u,\eta}(\kappa,\beta)<0}
\tag{3}
\]

for every parameter choice above. In particular the supremum over all such heat parameters and protection scales is at most zero. The statement is pointwise strict; no uniform negative margin as \(\beta\downarrow\kappa\) is claimed.

Thus the established contour-rate formula cannot furnish a positive exponential obstruction anywhere in \(0<\kappa\le1/4\), including near the current feasible endpoint and at κ = 0.1. This is an exact analytic conclusion, independent of the finite scans.

## Source calculus

Write \(d=1-u^2>0\). For \(0\le x\le\beta\), the positive saddle \(z_x\) is characterized by

\[
g_x(z_x)=\eta,
\qquad g_x(z)=\beta(z-z^{-1})+\frac{xdz}{(z+u)^2}.
\tag{4}
\]

It is unique because

\[
g_x'(z)=\beta(1+z^{-2})+\frac{xd(u-z)}{(z+u)^3}
\ge\beta+\frac{\beta-x}{z^2}>0.
\tag{5}
\]

For \(z\le u\), the second term before the bound is nonnegative; for \(z>u\), use \(dz^2(z-u)\le(z+u)^3\). The phase tends to infinity at both positive endpoints, so this saddle realizes \(S_\eta(x)\). It varies smoothly up to \(x=\beta\).

The envelope derivative is

\[
S_\eta'(x)=-F_u(z_x),\qquad
F_u'(z)=-\frac d{(z+u)^2}<0.
\tag{6}
\]

As \(x\) increases, \(z_x\) decreases, so \(F_u(z_x)\) increases. Consequently \(S_\eta\) is concave. Define

\[
A_\eta(x)=2\sqrt x+S_\eta(x).
\]

It is strictly concave for positive \(x\). Also

\[
D_{u,\eta}(x)\ge S_\eta(x),
\tag{7}
\]

because the supremum in (1) includes \(w=0\). In particular, the exterior supremum in (2) is at least \(A_\eta(\beta)\).

At zero energy,

\[
z_0=\frac{\eta+\sqrt{\eta^2+4\beta^2}}{2\beta}\ge1,
\qquad S_\eta(0)\le2\beta,
\tag{8}
\]

where the last inequality evaluates the infimum at \(z=1\). Since \(F_u>0\), \(S_\eta(x)\le S_\eta(0)\) for positive \(x\), and therefore

\[
\max_{0\le x\le\kappa}A_\eta(x)
\le S_\eta(0)+2\sqrt\kappa
\le S_\eta(0)+1.
\tag{9}
\]

## Moderate heat parameter

Suppose \(u\ge1/5\). We prove the uniform bound

\[
F_u(z_\beta)<\frac43.
\tag{10}
\]

Increasing \(\eta\) increases \(z_\beta\), by (4)–(5), and decreases \(F_u(z_\beta)\). It suffices to treat \(\eta=0\). Let its saddle be \(z_\beta^{(0)}(u)\). It lies in \((0,1)\), since \(g_\beta(1)>0\). At fixed \(z\),

\[
\frac{\partial}{\partial u}\left(\frac{dz}{(z+u)^2}\right)
=-\frac{2z(uz+1)}{(z+u)^3}<0.
\]

Thus \(z_\beta^{(0)}(u)\) increases with \(u\). On \(0<z<1\), both the derivative (6) and the partial derivative

\[
\partial_uF_u(z)=\frac{z^2-1}{(z+u)^2}
\]

are negative. Hence \(F_u(z_\beta^{(0)}(u))\) decreases with \(u\).

At \(u=1/5\), test the rational point \(z=11/17\). Direct exact arithmetic gives

\[
F_{1/5}(11/17)=\frac43,
\]

\[
\frac{g_\beta(11/17)}\beta
=\frac{187}{216}-\frac{168}{187}
=-\frac{1319}{40392}<0.
\tag{11}
\]

Therefore the zero of \(g_\beta\) lies strictly above \(11/17\), proving (10) for every \(u\ge1/5\) and every \(\eta\ge0\).

For every \(0\le x\le\kappa\), (6), monotonicity in \(x\), and (10) imply

\[
\begin{aligned}
A_\eta(\beta)-A_\eta(x)
&>2(\sqrt\beta-\sqrt x)-\frac43(\beta-x)\\
&=(\sqrt\beta-\sqrt x)
 \left[2-\frac43(\sqrt\beta+\sqrt x)\right]>0.
\end{aligned}
\tag{12}
\]

The last factor is positive because \(\sqrt\beta<1\) and \(\sqrt x\le1/2\). The explicit gap on the right decreases with \(x\le1/4\), so (7) yields

\[
\boxed{R_{u,\eta}
\le2\pi\left[2\sqrt\kappa-2\sqrt\beta+
\frac43(\beta-\kappa)\right]<0,
\qquad u\ge\frac15.}
\tag{13}
\]

## Large order parameter

Suppose \(\eta\ge\beta^{3/2}\), allowing any \(0<u<1\). At the test point \(z=\sqrt\beta\),

\[
g_\beta(\sqrt\beta)
=\beta(\sqrt\beta-\beta^{-1/2})
+\frac{\beta d\sqrt\beta}{(\sqrt\beta+u)^2}
\le\beta^{3/2}.
\]

The inequality uses \(d\le1\) and \((\sqrt\beta+u)^2\ge\beta\). Therefore \(z_\beta\ge\sqrt\beta\). If \(z_\beta\le1\), then \(F_u(z_\beta)\le1/z_\beta\le1/\sqrt\beta\); if \(z_\beta\ge1\), then \(F_u(z_\beta)\le1<1/\sqrt\beta\). In both cases,

\[
F_u(z_\beta)\le\frac1{\sqrt\beta}.
\]

Integrating (6) now gives

\[
A_\eta(\beta)-A_\eta(x)
\ge2(\sqrt\beta-\sqrt x)-\frac{\beta-x}{\sqrt\beta}
=\frac{(\sqrt\beta-\sqrt x)^2}{\sqrt\beta}>0.
\]

Consequently

\[
\boxed{R_{u,\eta}\le
-\frac{2\pi(\sqrt\beta-\sqrt\kappa)^2}{\sqrt\beta}<0,
\qquad\eta\ge\beta^{3/2}.}
\tag{14}
\]

This case does not need \(\kappa\le1/4\); it holds for every \(0<\kappa<\beta<1\).

## Circle comparison

It remains to treat \(u\le1/5\) and \(\eta\le\beta^{3/2}\). The necessary lower bound on the exterior *upper envelope* is obtained by testing each vertical contour at a suitable point of a common circle.

For any \(x>0\), choose

\[
\rho\ge\max\left\{z_0,\sqrt{\frac{xd}{\beta}}\right\},
\qquad\rho>u.
\tag{15}
\]

We claim

\[
\boxed{D_{u,\eta}(x)
\ge-ux-\frac{xud}{\rho^2+u^2}-\eta\log\rho.}
\tag{16}
\]

For \(0<\sigma\le\rho\), the line \(\Re z=\sigma\) intersects \(|z|=\rho\) at \(w=\rho^2-\sigma^2\). The real phase there equals

\[
L(\sigma)=\beta\sigma(1+\rho^{-2})-ux
-\frac{xd(\sigma+u)}{\rho^2+2u\sigma+u^2}
-\eta\log\rho.
\]

Its derivative satisfies

\[
\begin{aligned}
L'(\sigma)
&=\beta(1+\rho^{-2})
-\frac{xd(\rho^2-u^2)}{(\rho^2+2u\sigma+u^2)^2}\\
&\ge\beta(1+\rho^{-2})-\frac{xd}{\rho^2}
\ge\frac\beta{\rho^2}>0.
\end{aligned}
\tag{17}
\]

Thus every such vertical line has a phase value at least the limiting value \(L(0)\), which is the right side of (16).

For \(\sigma\ge\rho\), use the real point \(w=0\). The real phase is increasing on \([\rho,\infty)\): its derivative has the sign of

\[
\beta(\sigma-\sigma^{-1})+
\frac{xd\sigma}{(\sigma+u)^2}-\eta\ge0,
\]

because \(\rho\ge z_0\) and \(\beta(z_0-z_0^{-1})=\eta\). At \(\sigma=\rho\), the real phase equals \(L(\rho)\ge L(0)\). This handles every vertical contour. Taking the supremum along it and then the infimum over \(\sigma\) proves (16).

No interchange of infimum and supremum was used. The proof constructs a lower test for each contour separately; this direction is essential because \(D\) is already an upper bound on the actual witness's exterior exponent.

## Weak heat parameter

Take

\[
x=u^{-2}>\beta,
\qquad \rho=\frac{\sqrt d}{u\sqrt\beta}.
\tag{18}
\]

For \(u\le1/5\), \(\rho\ge\sqrt{24}>4\). For \(\eta\le\beta^{3/2}\), \(\eta/\beta\le1\), so (8) gives

\[
z_0\le\frac{1+\sqrt5}{2}<2.
\]

Hence (15) holds. The rational term in (16) is at most \(\beta u\), and \(\log\rho\le\log(1/u)-\tfrac12\log\beta\). Using \(S_\eta(0)\le2\beta\) gives

\[
\begin{aligned}
2\sqrt x+D_{u,\eta}(x)-S_\eta(0)
\ge{}&\frac1u-\beta u-2\beta\\
&-\beta^{3/2}\left(\log\frac1u-\frac12\log\beta\right).
\end{aligned}
\tag{19}
\]

For fixed \(u\le1/5\), the expression subtracted from \(1/u\) increases with \(\beta\in(0,1]\). Indeed its derivative is

\[
u+2+\sqrt\beta\left[
\frac32\log\frac1u-\frac34\log\beta-\frac12\right]>0.
\]

Therefore (19) is at least

\[
\frac1u-u-2-\log\frac1u.
\]

This expression decreases with \(u\), since its derivative is \(-(1-u+u^2)/u^2\). Its value at \(u=1/5\) is

\[
\frac{14}{5}-\log5>1.
\tag{20}
\]

For a purely elementary check of the strict inequality, \(e^{9/5}>5\) follows from the first five positive terms of the exponential series, so \(\log5<9/5\).

Equation (9) bounds the source by \(S_\eta(0)+1\), whereas (19)–(20) bound an exterior value strictly above that. Thus

\[
\boxed{R_{u,\eta}
\le2\pi\left(\log5-\frac95\right)<0,
\qquad u\le\frac15,\quad\eta\le\beta^{3/2}.}
\tag{21}
\]

The three cases (13), (14), and (21) cover every \(0<u<1\) and every \(\eta\ge0\), proving the theorem.

## Scope of the limitation

The theorem proves that the specific analytic lower rate (2) is never positive for \(\kappa\le1/4\). It applies uniformly to the protected-scale choice, the heat parameter, and the growing-order parameter in that formula. It explains why nearby scans gave only modest improvements and supplies a stopping criterion for optimization of this particular formula in the range of greatest interest.

The theorem is **not** a no-go result for the actual heat witness itself. The denominator rate in (2) uses an exterior contour *upper bound*. A sharper treatment of oscillatory cancellation could lower the true denominator exponent below that envelope, strengthening the actual dual ratio. Nor does a negative exponential lower bound exclude a subtler obstruction at rate zero. The proof does not establish that a repair exists, that κ = 0.1 is feasible, or that the golden-ratio construction endpoint is optimal.

A constructive signed-shell repair is also not ruled out: the source and shell may cancel under a larger family of functionals. Conversely, this result does not prove such a cancellation can be made exponentially accurate. The next useful target must therefore change the exterior estimate or the functional family, or directly control the constructed relative error; it need not spend further effort optimizing (2) below κ = 1/4.

All inequalities in this note are analytic or exact rational comparisons. No new numerical scan, finite matrix, or asymptotic extrapolation is used.

The subsequent [actual-ratio theorem](heat-tail-lower.md), using an exact contributing contour and an exterior absolute-value lower bound, strengthens this envelope limitation to the prescribed single heat-window family itself throughout κ ≤ 1/4 at fixed parameters. The distinction between an envelope argument and an actual denominator argument remains essential to the proof.
