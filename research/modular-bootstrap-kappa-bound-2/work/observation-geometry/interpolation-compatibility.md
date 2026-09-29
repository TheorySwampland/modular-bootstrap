# Compatible jet and interpolation constants

## Result

For the actual nearby-shell discrepancy, the [Laguerre lift](jet-frame.md) permits an explicit choice of jet order proportional to the cutoff and an exponentially small change on one fixed two-dimensional patch. This remains true after the crossing-only projection, which avoids matching the primary transform to a fixed noninteger seed.

Thus the exponential inverse cost of the previous sampled frame is not intrinsic to this particular residual. The estimates below close the local inverse-versus-interpolation comparison with concrete constants. They do not control the residual already present when the next derivative is introduced. That separate obligation prevents interpreting this result as a growing-prefix construction.

## Complex neighborhood

Write \(\lambda=2\pi\), and complexify the two real variables near the self-dual point:

\[
|x|\le R,\qquad |y-1|\le R,\qquad R=\frac1{16}.
\tag{1}
\]

Set

\[
D=x^2+y^2,\qquad X=-x/D,\qquad Y=y/D.
\]

On this closed polydisk,

\[
\begin{aligned}
|D-1|&\le\frac{17}{128},&
|D|&\ge\frac{111}{128},\\
|Y-1|&\le\frac3{37},&
|X|&\le\frac8{111}.
\end{aligned}
\tag{2}
\]

Consequently

\[
\operatorname{Re}y-|\operatorname{Im}x|
\ge\frac78,\qquad
\operatorname{Re}Y-|\operatorname{Im}X|
\ge\frac{94}{111}>\frac56.
\tag{3}
\]

Both square roots have their analytic branches near one. Also

\[
|y|,|Y|\le\frac{40}{37},\qquad
\operatorname{Re}y,\operatorname{Re}Y\ge\frac{34}{37}.
\tag{4}
\]

These inequalities control the complexified physical kernel

\[
k_{x,y}(E,J)=
\sqrt y\,e^{-\lambda yE+\lambda ixJ}
-\sqrt Y\,e^{-\lambda YE+\lambda iXJ}.
\tag{5}
\]

In particular, the modular image is controlled on the same complex neighborhood; no periodicity of the residual is assumed.

## Analytic size of one operation

Let \(\xi\) be the actual rounding discrepancy in the shell \((H-\ell,H]\). Suppose that in each of its \(S\) affected integer-spin sectors the cumulative discrepancy has absolute value at most \(q_0\). Every affected spin satisfies \(|J|\le H\). Let \(\eta\) be a same-spin tail density supported above \(H\), with

\[
|\eta_J(E)|\le B
\quad\text{for every affected }J\text{ and }E>H.
\tag{6}
\]

The density can be the crossing-only projected lift. Define the operation's crossing change

\[
\mathcal R(x,y)=\int k_{x,y}\,d(\xi-\eta).
\tag{7}
\]

The measure \(\xi-\eta\) has all-temperature convergence for the Laguerre lift, so this function is well-defined on (1) irrespective of whether an unrelated source measure converges outside its cap domain.

For one image with complex height \(t\), integration by parts in a fixed spin sector gives

\[
\left|\int e^{-\lambda tE}\,d\xi_J(E)\right|
\le q_0\frac{|t|}{\operatorname{Re}t}
e^{-\lambda\operatorname{Re}t(H-\ell)}.
\tag{8}
\]

The terminal fractional shell mass is included by extending the cumulative discrepancy constantly above \(H\). Its angular phase has absolute value at most \(e^{\lambda|\operatorname{Im}x|H}\), or the corresponding bound with \(X\).

Using (2)–(4), each square-root times height-ratio factor is less than \(5/4\), and \(\lambda\max(|y|,|Y|)<7\). The two shell contributions are therefore bounded by

\[
3q_0e^{7\ell}e^{-5\pi H/3}.
\tag{9}
\]

For the density, direct integration and (4) bound each image by

\[
B\frac{\sqrt{|t|}}{\lambda\operatorname{Re}t}
e^{-\lambda(\operatorname{Re}t-|\operatorname{Im}x|)H}.
\]

The two numerical prefactors sum to less than one. Summing all affected spin sectors proves the explicit analytic bound

\[
\boxed{
\sup_{(1)}|\mathcal R|
\le M_H:=S\bigl(B+3q_0e^{7\ell}\bigr)e^{-5\pi H/3}.
}
\tag{10}
\]

This estimate is on the change produced by the operation, not on the full source residual.

## Jet remainder

Suppose \(\eta\) restores all mixed crossing derivatives through total order \(d\) at \(i\). This holds for both the unprojected and projected Laguerre lifts. The Taylor coefficients of \(\mathcal R\) through total degree \(d\) then vanish.

On the smaller fixed polydisk

\[
|x|\le r,\qquad |y-1|\le r,\qquad
r=\frac1{64},\qquad \theta=r/R=\frac14,
\tag{11}
\]

the Cauchy coefficient estimate gives

\[
\begin{aligned}
|\mathcal R(x,y)|
&\le M_H\sum_{n=d+1}^\infty(n+1)\theta^n\\
&=
M_H\theta^{d+1}
\frac{(d+2)-(d+1)\theta}{(1-\theta)^2}.
\end{aligned}
\tag{12}
\]

Therefore

\[
\boxed{
\sup_{(11)}|\mathcal R|
\le \frac49(d+2)\,4^{-d}\,
S\bigl(B+3q_0e^{7\ell}\bigr)e^{-5\pi H/3}.
}
\tag{13}
\]

This is an absolute full-crossing estimate on a fixed two-dimensional patch. There is no division by a vacuum factor.

For the crossing-only projected lift, [the density bound](jet-frame.md#crossing-only-projection) supplies

\[
B=
\sqrt{S(d+2)}\,
2\lambda q_0(d+2)
\exp\!\left[
\lambda\ell+2\sqrt{2\lambda(d+1)\ell}
\right].
\tag{14}
\]

Thus a polynomial number of spins changes only the polynomial prefactor. For fixed shell width, the density cost is \(e^{O(\sqrt d)}\), while interpolation supplies \(4^{-d}\).

## One concrete compatible choice

Take \(s=1/2\), \(\ell=q_0=1\), integer \(H\ge10^6\), and

\[
d=H,\qquad S\le2H+1,\qquad
\rho_H=e^{8\sqrt H}.
\tag{15}
\]

A density reserve of at least \(\rho_H\) in each affected spin sector throughout \(E>H\) dominates the projected correction (14). Indeed,

\[
\log B
\le\log(4\pi)
+\tfrac12\log(2H+1)
+\tfrac32\log(H+2)
+2\pi+4\sqrt{\pi(H+1)}
<13+2\log H+7.1\sqrt H
<8\sqrt H.
\tag{16}
\]

The last inequality holds at \(10^6\) and its right-minus-left derivative is positive thereafter. The generous cutoff makes the elementary comparison explicit; no optimization is intended.

The operation has exactly zero thermal change at \(s=1/2\), and its signed correction cost obeys

\[
\|\eta\|_{1/2}
\le\frac{3H}{\pi}
e^{8\sqrt H-\pi H}.
\tag{17}
\]

Its crossing change on (11) satisfies the conservative bound

\[
\boxed{
\sup_{(11)}|\mathcal R|
\le16H^2
\exp\!\left[
8\sqrt H-\left(\frac{5\pi}3+\log4\right)H
\right].
}
\tag{18}
\]

For (18), use \(B\le\rho_H\), \(3e^7\le\rho_H\), \(S\le3H\), and \(H+2\le3H\) in (13). The density and interpolation constants are simultaneously compatible. In particular, the required correction cost is summable along integer cutoffs.

The reserve is an actual positivity premise: the original positive real tail must dominate the projected signed density. Its own thermal cost is at most the right-hand side of (17) if it is taken to be the constant density \(\rho_H\) on these sectors. Neither a finite sample solution nor a thermal cap alone establishes that this reserve can be placed inside the vacuum-feasible fiber.

## Why this does not yet iterate

At a stage whose source has residual \(R_{\rm old}\), the result controls

\[
R_{\rm new}-R_{\rm old}=\mathcal R.
\]

It preserves the derivatives the source already satisfies and makes the change on a fixed patch very small. When the required order increases, the old source can already have nonzero derivatives at the newly required orders. Those values must be canceled in addition to the new shell discrepancy.

The small right-hand side of (18) does not make \(R_{\rm old}\) small to arbitrary accuracy, and a summable series of small changes need not converge to zero. The explicit off-center formulas in the Laguerre note record the inherited errors but do not bound a correction of their aggregate by the same nearby-shell estimate.

Thus this calculation resolves the local compatibility of jet order, density cost, and analytic interpolation for the actual rounding flux. It does not resolve the additional premise needed for a growing-prefix construction: controlled inherited residuals in the vacuum-feasible fiber. The [geometry-independent residual family](universal-residual.md) and [instantiated vacuum-fiber example](vacuum-fiber.md) show why that premise cannot simply be inferred from finite old observations and a cap.
