# Heat saddle and shifted contour

Date: 2026-09-22. This note continues [the heat window](../work/heat-window.md) after the independent verification of [the contour-family limitation](heat-family-limit.md). It proves a stronger exterior upper bound by an exact contour deformation. The fixed-order saddle geometry is also determined, but an asymptotic contribution from the complex saddles is not asserted. No numerical parameter scan is used. The full argument passed [independent review](../work/heat-saddle-review.md).

## Result and scope

Put \(t=2\pi a\), \(d=1-u^2\), with \(0<u<1\), \(0<\beta<1\) in the application considered here. Retain either the fixed order \(\nu=32\), denoted by \(\eta=0\), or the growing integer order \(\nu=\lceil t\eta\rceil\), with fixed \(\eta>0\). Define

\[
\Psi_{u,\eta}(z;x)=\beta(z+z^{-1})-ux-\frac{xd}{z+u}-\eta\log z.
\tag{1}
\]

The logarithm in this notation describes a real exponential rate; the exact integrand below has an integer power and no logarithmic branch cut. Define

\[
C_\eta(x)=\inf_{0<\rho<u}\Psi_{u,\eta}(\rho;x),
\qquad
L_\eta(x)=-u(x+\beta)+\ell_\eta,
\tag{2}
\]

where

\[
\ell_\eta=\sup_{q\ge u^2}\left[-\frac{\beta u}{q}-\frac\eta2\log q\right]
=\begin{cases}
0,&\eta=0,\\
-\dfrac\eta2\left[1+\log\dfrac{2\beta u}{\eta}\right],
 &0<\eta\le2\beta/u,\\
-\beta/u-\eta\log u,&\eta\ge2\beta/u.
\end{cases}
\tag{3}
\]

Let \(D_{u,\eta}\) be the original positive-vertical-contour envelope from the heat-window note. Then a new valid unnormalized phase envelope for both heat transforms is

\[
\boxed{\Gamma_{u,\eta}(x)=
\min\left\{D_{u,\eta}(x),\ \max\{C_\eta(x),L_\eta(x)\}\right\}.}
\tag{4}
\]

For fixed order and sufficiently large \(x\), \(C_0(x)=\Phi_u(x)<-u(x+\beta)\), and hence

\[
\Gamma_{u,0}(x)\le-u(x+\beta),
\tag{5}
\]

The normalized witness uses this envelope minus its threshold-normalization phase, specified below. The improvement in (5) is over the old \(D_{u,0}(x)=-ux+O(x^{-1})\). This proves the proposed improvement of \(u\beta\) in the unnormalized exponential rate, without assuming that a saddle is accessible.

The new rate still cannot give a positive exponential obstruction when \(0<\kappa\le1/4\). More strongly, in two of the three parameter regions used for that limitation, the actual unsigned thermal-dual ratio has a strictly negative upper exponential rate. The remaining region requires control of the oscillatory contribution itself, not another direct absolute bound on a vertical contour.

## Exact deformation

The minus heat transform is exactly

\[
I_\nu(t,x)=\frac{1+u}{2\pi i}
\int_{\Re z=\sigma>0}
\frac{\exp\{t[\beta(z+z^{-1})-ux-xd/(z+u)]\}}
{z^{\nu+1}(z+u)}\,dz.
\tag{6}
\]

Its only finite singularities are \(0\) and \(-u\). Fix \(0<\delta<u\) and write \(v=u-\delta\). Shifting the line to \(\Re z=-v\) crosses only \(0\), so

\[
I_\nu(t,x)=A_\nu(t,x)+J_\nu(t,x),
\tag{7}
\]

where \(A_\nu\) is \((1+u)\) times the residue at zero and \(J_\nu\) is the integral over the shifted upward-oriented line with the normalization in (6).

This is an ordinary residue identity for the exact integer-order integrand. On the connecting horizontal segments at height \(\pm T\), the rational prefactor is \(O(T^{-\nu-2})\), and the exponential stays bounded for fixed \(t,x,\sigma,\delta\). The horizontal integrals therefore vanish as \(T\to\infty\). The estimates are uniform for \(x\) in a fixed compact interval. No branch or singularity at \(-u\) is crossed.

### Circle contribution

Evaluate the residue on \(|z|=\rho<u\). With \(c=\cos\theta\),

\[
\Re\Psi_{u,\eta}(\rho e^{i\theta};x)
=\beta(\rho+\rho^{-1})c-ux
-\frac{xd(u+\rho c)}{u^2+\rho^2+2u\rho c}-\eta\log\rho.
\]

Its derivative with respect to \(c\) is

\[
\beta(\rho+\rho^{-1})
+\frac{xd\rho(u^2-\rho^2)}{(u^2+\rho^2+2u\rho c)^2}>0.
\tag{8}
\]

Thus the unique angular maximum is the positive real point, and

\[
|A_\nu(t,x)|\le
\frac{1+u}{u-\rho}\rho^{-\nu}
\exp\{t[\beta(\rho+\rho^{-1})-xF_u(\rho)]\},
\quad F_u(\rho)=\frac{u\rho+1}{\rho+u}.
\tag{9}
\]

For growing order the residual rounding factor \(\rho^{-(\nu-t\eta)}\) is bounded at each fixed radius. Taking the infimum over radii gives the rate \(C_\eta\).

This one-dimensional infimum is explicit up to a unique root. Indeed

\[
g_x(\rho)=\beta(\rho-\rho^{-1})+
\frac{xd\rho}{(\rho+u)^2}
\]

is strictly increasing on \((0,u)\), since

\[
g_x'(\rho)=\beta(1+\rho^{-2})+
\frac{xd(u-\rho)}{(\rho+u)^3}>0.
\]

Also \(g_x(0+)=-\infty\) and \(g_x(u)=d(x-4\beta)/(4u)\). Therefore

\[
C_\eta(x)=
\begin{cases}
\beta(u+u^{-1})-\dfrac{x(1+u^2)}{2u}-\eta\log u,
 &x\le4\beta+4u\eta/d,\\
\Psi_{u,\eta}(\rho_x;x),
 &x>4\beta+4u\eta/d,
\end{cases}
\tag{10}
\]

where the second branch has the unique \(\rho_x\in(0,u)\) satisfying \(g_x(\rho_x)=\eta\). In the first branch the infimum is the limit \(\rho\uparrow u\); it does not mean that the circle through the singularity is used. In particular, at \(\eta=0\), the second branch is precisely the usual positive-saddle action \(\Phi_u(x)\) for \(x>4\beta\).

### Shifted-line contribution

On \(z=-v+iy\), with \(q=|z|^2=v^2+y^2\),

\[
\begin{aligned}
\Re\Psi_{u,\eta}(z;x)
={}&-\beta v-ux-\frac{\beta v}{q}
-\frac{xd\delta}{\delta^2+y^2}-\frac\eta2\log q\\
\le{}&-\beta v-ux+
\sup_{q\ge v^2}\left[-\frac{\beta v}{q}-\frac\eta2\log q\right].
\end{aligned}
\tag{11}
\]

Letting \(\delta\downarrow0\) gives (2)–(3). A uniform bound, rather than only an iterated pointwise limit, is available. Set \(\delta=1/t\) for \(t\) sufficiently large. The scalar supremum on the right of (11) is locally Lipschitz as a function of \(v\) near the fixed positive value \(u\), as is clear from its explicit two-branch expression. Replacing \(v\) by \(u\) therefore changes the exponent by \(O(1)\).

For growing order, after including \(-t\eta\log|z|\) in the phase, the remaining powers are bounded by a fixed multiple of \(|z|^{-1}|z+u|^{-1}\). The same assertion holds for fixed order, with a constant depending on \(\nu,u\), because \(|z|\ge v\ge u/2\). Moreover,

\[
\int_{\mathbb R}\frac{dy}{\sqrt{v^2+y^2}\sqrt{\delta^2+y^2}}
\le\frac2v\left[\operatorname{arsinh}(v/\delta)+1\right]
=O_u(1+\log t).
\]

Consequently

\[
\boxed{|J_\nu(t,x)|\le C_{\beta,u,\eta,\nu_0}
(1+\log t)e^{tL_\eta(x)},\qquad x\ge0.}
\tag{12}
\]

Here \(\nu_0\) denotes the fixed order in the fixed-order case; the growing-order constant is uniform in the rounding error and in the adjacent order. The contour itself depends on \(t\), but the residue identity remains exact at each \(t\).

Dropping the \(\beta/z\) term in (11) would give the weaker line rate \(-u(x+\beta)-\eta\log u\). Keeping it gives (3). In particular \(\ell_\eta\ge-\beta u\) by testing \(q=1\), which is allowed because \(u<1\).

## Full witness and exterior integration

The plus-transform rate is no larger than the infimum of the minus phase over all positive real points. To see this without assuming a unique global saddle, for \(z\ge1\) compare the plus and minus phases at the same point; for \(0<z<1\) compare the plus phase at \(1/z\) with the minus phase at \(z\). The former comparison uses \(F_u(z)\le1\); the latter gives an additional \(2\eta\log z\le0\). Thus

\[
P_\eta(x):=\inf_{z>0}\Psi_{1/u,\eta}(z;x)
\le\inf_{z>0}\Psi_{u,\eta}(z;x)
\le C_\eta(x),D_{u,\eta}(x).
\tag{13}
\]

The plus phase has its largest real part at the real point of every positive vertical line. It therefore admits the contour bound \(P_\eta\). Combining (7), (9), (12), and the old bound proves (4) for each transform and hence for their normalized adjacent-order difference. The known threshold normalizations subtract

\[
N_\eta=\begin{cases}2\beta,&\eta=0,\\S_\eta(0),&\eta>0,\end{cases}
\]

from the rate; they otherwise cost only polynomial factors.

The contour optimizations cause no failure of uniformity. The slopes of the affine functions defining \(C_\eta\) lie between \(-1/u\) and \(-(1+u^2)/(2u)\); finite collections of radii approximate its infimum uniformly on each compact \(x\)-interval. Combine such a finite cover with (12) and the old contour cover. For tails, any one fixed radius in (9), together with (12), gives an estimate of the form \(\operatorname{poly}(a)e^{t(A-ux)}\), uniformly for \(x\ge0\). This is integrable against the critical vacuum weight, including the full polynomial all-spin measure bound. The operations defining \(\Gamma\) preserve the property that \(\Gamma(x)+ux\) is nonincreasing. Therefore the exterior supremum below is attained in \([\beta,1/u^2]\).

Now impose the inherited range \(0<\kappa<\beta<1\). The exact source rate remains unchanged. The improved necessary relative-error lower bound is

\[
R^{\rm shift}_{u,\eta}(\kappa,\beta)=2\pi\left[
\max_{0\le x\le\kappa}\{2\sqrt x+S_\eta(x)\}
-\sup_{x\ge\beta}\{2\sqrt x+\Gamma_{u,\eta}(x)\}
\right],
\tag{14}
\]

with \(S_0=\Phi_u\). Equation (14) uses a proved exterior upper bound; equality with the true exterior exponential rate is not asserted.

## Fixed-order saddle geometry

Set \(\eta=0\), \(\lambda=x/\beta\). The stationary equation is

\[
(z^2-1)(z+u)^2+\lambda d z^2=0.
\tag{15}
\]

For every \(x>0\) it has exactly one positive root \(p\in(0,1)\) and exactly one root \(-q\in(-u,0)\). The positive-root equation is

\[
\lambda=\frac{(1-p^2)(p+u)^2}{dp^2},
\]

whose right side decreases strictly from infinity to zero. On \(0<q<u\), the corresponding expression \((1-q^2)(u-q)^2/(dq^2)\) also decreases strictly from infinity to zero. At the same \(q\), the positive expression is larger, hence \(p>q\).

The remaining two roots are real in \((-1,-u)\) below the turning point and form a conjugate pair above it. Writing \(z=-y\), \(u<y<1\), their equation is

\[
\lambda=\frac{(1-y^2)(y-u)^2}{dy^2}.
\]

This function vanishes at both endpoints and has its unique maximum at \(y^3=u\). Thus

\[
\boxed{z_c=-u^{1/3},\qquad
\lambda_c=\frac{(1-u^{2/3})^3}{1-u^2}
=\frac{(1-u^{2/3})^2}{1+u^{2/3}+u^{4/3}}<1.}
\tag{16}
\]

If \(s=u^{1/3}\), the local splitting above the turning point is

\[
z=-s\pm i\sqrt{\frac{d}{3(1-s^2)}}\sqrt{\lambda-\lambda_c}
+O(\lambda-\lambda_c).
\tag{17}
\]

Indeed \(\lambda''(-s)=-6(1-s^2)/d\). The sum of all four roots is \(-2u\), so the complex roots satisfy

\[
\boxed{\Re z_{\rm cpx}=-u-\frac{p-q}{2}<-u.}
\tag{18}
\]

In particular, throughout the whole exterior \(x\ge\beta\), the pair is already complex and lies strictly to the left of the pole \(-u\). The original positive vertical contour does not pass through it.

At any saddle, eliminating \(x\) by (15) gives the useful action identity

\[
\Psi_{u,0}(z;x)=\beta(2z+u-u/z^2)-ux.
\tag{19}
\]

Let \(L=\sqrt{xd/\beta}\). Direct substitution in the stationary equation gives for the upper complex root

\[
z=-u+iL-\frac{i}{2L}-\frac{u}{L^2}
+\frac{i(12u^2-1)}{8L^3}+O(L^{-4}),
\]

and consequently

\[
\Re\Psi_{u,0}(z;x)
=-u(x+\beta)-\frac{\beta^2u}{dx}+O(x^{-2}).
\tag{20}
\]

This validates the proposed leading action, but is not an asymptotic evaluation of the integral. There is also an exact inequality throughout the complex branch. Put

\[
G(x)=\Re\Psi_{u,0}(z_{\rm cpx}(x);x)+u(x+\beta).
\]

Stationarity and (18) imply

\[
G'(x)=-d\frac{\Re z_{\rm cpx}+u}{|z_{\rm cpx}+u|^2}>0.
\]

Since \(G(x)\to0\) by (20),

\[
\boxed{\Re\Psi_{u,0}(z_{\rm cpx};x)<-u(x+\beta)
\quad(x>\beta\lambda_c).}
\tag{21}
\]

The positive action and the complex-pair real action cross exactly once, at an \(x>\beta\). Their derivative difference is strictly ordered: the positive action has slope \(-F_u(p)<-u\), whereas the complex real action has slope greater than \(-u\). At \(x=\beta\), the positive action exceeds \(\beta p>0\), while the complex action is below \(-2u\beta\). At infinity their leading slopes are \(-1/u\) and \(-u\), respectively. These facts prove the unique crossing.

The positive action meets the simpler line \(-u(x+\beta)\) earlier, when

\[
p^2(p+u)=u/2.
\tag{22}
\]

For \(x>4\beta\), the residue circle in (9) can pass through \(p<u\); its angular maximum is strict and its quadratic term is nondegenerate. Ordinary local saddle integration on that circle gives the residue at zero its positive-saddle exponential rate. This proves accessibility for that residue saddle. It does not prove accessibility of the conjugate pair for \(J_\nu\), nor determine its interference factor.

## The shifted envelope still has a limitation

For every

\[
0<\kappa\le1/4,\qquad \kappa<\beta<1,
\qquad 0<u<1,\qquad\eta\ge0,
\]

one still has

\[
\boxed{R^{\rm shift}_{u,\eta}(\kappa,\beta)<0.}
\tag{23}
\]

The first two legs of [the previous proof](heat-family-limit.md) apply unchanged. At \(x=\beta\), both \(D_{u,\eta}(\beta)\) and \(C_\eta(\beta)\) are at least the unique positive-real minimum \(S_\eta(\beta)\), so \(\Gamma_{u,\eta}(\beta)\ge S_\eta(\beta)\). Thus the old bounds using only the value at \(\beta\) remain valid for \(u\ge1/5\) or \(\eta\ge\beta^{3/2}\).

For the remaining region \(u\le1/5\), \(\eta\le\beta^{3/2}\), take the same exterior point \(x=u^{-2}\). The old circle lemma gives

\[
2\sqrt x+D_{u,\eta}(x)-S_\eta(0)
\ge14/5-\log5>1.
\]

For the shifted candidate, (3), tested at \(q=1\), and \(S_\eta(0)\le2\beta\) give

\[
\begin{aligned}
2\sqrt x+\max\{C_\eta(x),L_\eta(x)\}-S_\eta(0)
&\ge\frac1u-2\beta u-2\beta\\
&\ge\frac{13}{5}>1.
\end{aligned}
\tag{24}
\]

Both envelopes are therefore larger than the source maximum at this same \(x\), since that maximum is at most \(S_\eta(0)+2\sqrt\kappa\le S_\eta(0)+1\). Taking their minimum preserves the strict inequality. This proves (23). It remains a limitation of this explicitly constructed upper envelope.

## Actual ratio in two parameter regions

There is a stronger conclusion in the first two regions. Let

\[
\mathcal T_a=
\frac{|\langle v_{\beta a,r,\eta},\nu_{\kappa a}\rangle|}
{\displaystyle\sum_J\int_{\Omega_{\beta a}^c}
 |v_{\beta a,r,\eta}(E)|H_{a,J}(E)\,d\omega_J(E)}
\tag{25}
\]

be the actual unsigned dual ratio, with the fixed-order interpretation when \(\eta=0\). Its denominator is the true integral, without replacing the witness by a contour envelope.

For each fixed \(\beta,u,\eta\), the positive-source saddle asymptotic extends throughout \(0<x<\beta/d\), which contains an exterior interval beyond \(\beta\). Indeed the ratio of the positive to negative rational terms in the vertical comparison is bounded uniformly over all \(\sigma>0,w\ge0\) by

\[
\frac{x}{\beta}\frac{d\sigma}{\sigma+u}
\frac{\sigma^2+w}{(\sigma+u)^2+w}
<\frac{xd}{\beta}<1.
\tag{26}
\]

Also \(g_x'(z)\ge\beta+(\beta-xd)/z^2>0\). For \(z\ge u\), use \((z-u)/(z+u)^3\le z^{-2}\); for \(z<u\), the derivative's x-term is positive. Thus the positive saddle is unique and nondegenerate throughout this interval. For \(\eta>0\), the reciprocal comparison \(g_x(z)+g_x(1/z)>0\) proves the same strict dominance of the minus saddle over the plus saddle as in the source proof; its adjacent-order prefactor stays positive. For \(\eta=0\), the fixed-order reciprocal-saddle calculation and its positive adjacent-order factor also apply. Consequently the witness has a nonzero positive leading term on every compact subinterval, including those exterior to \(\beta\), with exponent \(t[S_\eta(x)-N_\eta]\).

The scalar row alone now gives a lower bound on the actual denominator. Integrate over a compact interval around any \(x>\beta\) sufficiently close to \(\beta\), and then let that \(x\downarrow\beta\). Since the source exponent is exact,

\[
\boxed{\limsup_{a\to\infty}\frac1a\log\mathcal T_a
\le2\pi\left[
\max_{0\le x\le\kappa}(2\sqrt x+S_\eta(x))
-2\sqrt\beta-S_\eta(\beta)\right].}
\tag{27}
\]

For \(\kappa\le1/4\), this is strictly negative whenever \(u\ge1/5\), by the first leg of the previous proof. It is also strictly negative whenever \(\eta\ge\beta^{3/2}\); that second conclusion needs only \(0<\kappa<\beta<1\). Thus these regions limit the actual single-window dual test, not merely its estimated denominator.

## Remaining contour question

The open region for the actual-ratio limitation is \(u<1/5\), \(\eta<\beta^{3/2}\). Equation (23) does not settle it. For fixed order, (16)–(21) identify a natural complex pair for the shifted-line integral and its action, but the following points remain necessary for a lower asymptotic:

* Deform the exact shifted line, within its homology class in \(\mathbb C\setminus\{0,-u\}\), to the relevant steepest-descent cycles and prove that the conjugate pair has nonzero coefficients.
* Control any Stokes change as \(x\) varies through the macroscopic interval used in the denominator. The root collision and the equality of real actions are distinct conditions and do not by themselves determine a Stokes multiplier.
* Retain the adjacent-order threshold subtraction. A nonzero leading term for one transform does not alone imply a nonzero leading term for the normalized difference.
* Establish an \(L^1\) lower rate on an energy interval, allowing isolated oscillatory zeros. A pointwise cosine asymptotic without this step does not give the required weighted denominator lower bound.

For growing order, the stationary polynomial additionally contains \(-\eta z(z+u)^2\), and its own saddle-cycle analysis is needed. The exact integer-order deformation and upper envelope above already apply, but fixed-order complex-root accessibility would not automatically prove the growing-order assertion.

The present result therefore gives a strictly stronger valid exterior estimate, a proof that this estimate still falls short in the stated κ range, and a true single-window limitation in two parameter regions. It does not establish feasibility of a repair or exclude a different thermal witness family.
