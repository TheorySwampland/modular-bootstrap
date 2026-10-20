# Macroscopic radial source control by a meromorphic contour

The unchanged rational compensator suppresses the complete actual response of every genuine radial window in the fixed interval

$$
\frac7{25}\le\gamma\le\gamma_*:=\frac{1503}{5000}=.3006.
\tag{1}
$$

More precisely, let \(B=\beta a\), \(\beta=9/25\), and \(G_{\gamma,a}=\mathbf1_{\Omega_B}V_{\gamma a}\). Then

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\gamma\in[7/25,\gamma_*]}
\frac{|\langle G_{\gamma,a},h_a^{\mathrm B}\rangle|}
     {\sqrt{Q_B(G_{\gamma,a})}}
\le7.536
<4\pi\sqrt\beta
=7.53982236861\ldots .
}
\tag{2}
$$

This is an actual-energy estimate for the full signed MWK source, all physical spin rows, the unit atom, and the retained low block. It extends the earlier interval ending at \(\gamma=7/25\).

At the upper endpoint in (1), the uncanceled source alone has normalized rate \(7.54066003447\ldots\), above the cap. Thus (2) proves cancellation by the actual compensator for a macroscopic window whose raw source violates the cap. No estimate for the full inverse norm, or for arbitrary combinations of the windows in (1), is asserted.

The [entry](../ENTRY.md) was read in full. The new analytic input is the exact meromorphic ratio and its parabolic-contour bound in [radial-ratio-residue.md](radial-ratio-residue.md). The actual denominator comparison and reference-root limit are from [pade-root-potential.md](pade-root-potential.md). The complete actual-to-raw response interface is in [generic-response-projection.md](generic-response-projection.md), and the actual energy normalization is in [macroscopic-window-energy.md](macroscopic-window-energy.md). The scalar contour inequality below is certified by the new [Arb script](radial-contour-bound.py) and its [output](radial-contour-bound.json).

## Fixed source and projection

Keep the established parameters

$$
\begin{gathered}
\kappa=\frac3{20},\quad \beta=\frac9{25},\quad
s=\frac{23}{100},\quad z=\frac7{25},\quad
c=\frac{51}{200},\quad d=\frac1{40},\\
\xi(x)=\frac{x-c}{d},\qquad p_0=\frac{21}{5},
\qquad g_\kappa=\operatorname{arcosh}p_0,\\
m=\lfloor\lambda a\rfloor,\quad \lambda=.227,\qquad
K=\lfloor\rho a\rfloor,\quad \rho=.0001,\\
D_a=L_a\,\mathcal P_\Lambda(t)t^KQ_{m,a},\qquad
n=m+k_a+2K+68,\qquad k_a=\deg L_a\le68,\\
t=E/B-1,\qquad \Lambda=4\pi B.
\end{gathered}
\tag{3}
$$

In particular \(n\ge\deg D_a\), and \(n/a\to\lambda+2\rho=.2272\). The full source is

$$
\begin{gathered}
\sigma_a=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
          -\delta_{(\kappa a,0)},\qquad
\epsilon_0=10^{-3},\\
\sigma_{>,a}=\mathbf1_{E>\epsilon_0a}\sigma_a,\qquad
\sigma_{\le,a}=\sigma_a-\sigma_{>,a},\\
\nu_a^{\mathrm B}=-\sigma_a+w^{\mathrm B}d\omega,\qquad
h_a^{\mathrm B}=(R\nu_a^{\mathrm B})_{\Omega_B}.
\end{gathered}
\tag{4}
$$

The compensator \(w^{\mathrm B}\), its support \(sa<E<za\), and its box bound are unchanged. Write \(\Pi_n\) for ordinary Legendre projection on \([-1,1]\), and set

$$
\mathscr L_aF=F-\frac{\Pi_n(D_aF)}{D_a},\qquad
\mathcal R_{\gamma,a}(\xi)
=\frac{\widetilde v_{\gamma a}(a(c+d\xi))}
       {\widetilde v_{\beta a}(a(c+d\xi))}.
\tag{5}
$$

Both numerator and denominator in (5) are their exact entire interior formulas. On the actual source and open target they coincide with the interior values of the genuine windows, including at the lower endpoint \(\gamma=z\) of (1).

## Exact contour for the signed projection

Use the upward-oriented parabola

$$
\mathcal C:\quad
\zeta(y)=\frac72-\frac{y^2}{5}+iy,\qquad
x(y)=c+d\zeta(y)
=\frac{137}{400}-\frac{y^2}{200}+\frac{iy}{40},
\qquad -\infty<y<\infty .
\tag{6}
$$

Its real-axis intersection is strictly between the target endpoint \(1\) and the first positive pole \(p_0\). The polynomial \(L_a\) cancels every finite exceptional pole of \(\mathcal R_{\gamma,a}\). All remaining poles lie on \((p_0,\infty)\), to the right of this contour.

Let \(Q_n^{\mathrm{Leg}}\) denote the Legendre function of the second kind, normalized by

$$
Q_n^{\mathrm{Leg}}(\zeta)
=\frac12\int_{-1}^1\frac{P_n(u)}{\zeta-u}\,du .
\tag{7}
$$

The exact Christoffel--Darboux identity, polynomial division by \(D_a\), and the full residue expansion give

$$
\boxed{
\begin{aligned}
\mathscr L_a\mathcal R_{\gamma,a}(\xi)
={}&
\frac{n+1}{2\pi iD_a(\xi)}
\int_{\mathcal C}
D_a(\zeta)\mathcal R_{\gamma,a}(\zeta)\\
&\quad\times
\frac{
P_{n+1}(\xi)Q_n^{\mathrm{Leg}}(\zeta)
-P_n(\xi)Q_{n+1}^{\mathrm{Leg}}(\zeta)}
{\zeta-\xi}\,d\zeta .
\end{aligned}}
\tag{8}
$$

This is an identity for the actual signed projection. The right region is closed clockwise, which fixes the sign in (8). For example, the residual of \(1/(\xi-p)\), \(p>p_0\), is the negative of the corresponding bracket divided by \(p-\xi\).

Here is the convergence justification. The companion ratio note proves an exact Mittag--Leffler expansion with no entire remainder and an absolutely convergent projected residue sum. Alternatively, close (6) with the large circles used in that note. On those circles, at each fixed \(a\), the ratio is bounded, \(D_a\) has degree at most \(n-K\), and \(Q_n^{\mathrm{Leg}}(\zeta)=O_a(\zeta^{-n-1})\). The outer integral tends to zero. The genuine lower-type ratio decays exponentially in \(a|y|\) on the ends of (6), so the contour integral is absolutely convergent. Finite exceptional principal parts and constants are annihilated because \(n\ge\deg D_a\).

Define the exterior conformal coordinate

$$
\varphi(\zeta)=\zeta+\sqrt{\zeta^2-1},\qquad
|\varphi(\zeta)|>1,\qquad
g(\zeta)=\log|\varphi(\zeta)|
=\operatorname{Re}\operatorname{arcosh}\zeta .
\tag{9}
$$

The square root is the branch asymptotic to \(\zeta\) at infinity. Only its modulus is used. For real \(u>1\), \(|P_j(-u)|\le\varphi(u)^j\). There is also an elementary uniform bound on (6),

$$
|Q_j^{\mathrm{Leg}}(\zeta)|
\le
\frac{2|\varphi(\zeta)|^{-j}}
{|\sqrt{\zeta^2-1}|\,[1-|\varphi(\zeta)|^{-1}]}
\qquad(j\ge1).
\tag{10}
$$

To prove (10), expand
\[
\frac1{\zeta-u}
=\frac1{\sqrt{\zeta^2-1}}
\left[1+2\sum_{\ell\ge1}\varphi(\zeta)^{-\ell}T_\ell(u)\right].
\]
In (7), terms of degree below \(j\) vanish by Legendre orthogonality; the remaining integrals have absolute value at most \(2\). Summation of the geometric tail gives (10). The contour stays away from the cut and tends to infinity, so all prefactors here cost only fixed powers of \(1+|y|\).

The companion note proves, uniformly for (1) and all real \(y\),

$$
|\mathcal R_{\gamma,a}(\zeta(y))|
\le\operatorname{poly}(a)
\exp\left\{
4\pi a\left[
\beta-\gamma+
\operatorname{Re}\sqrt{\gamma(\gamma-x(y))}
-\operatorname{Re}\sqrt{\beta(\beta-x(y))}
\right]\right\}.
\tag{11}
$$

This estimate includes the complete finite exceptional-zero issue. The limiting denominator characteristic has all its roots on \(|q|=1\), whereas a root on (6) would also solve
\[
2592q^8+1800q^6-5359q^4+1800q^2+2592=0.
\]
Its resultant with the characteristic is nonzero modulo \(3\). Consequently the normalized denominator is uniformly separated from zero on the entire curve; no quotient estimate through an unknown nearby zero is used in (11).

## Actual Padé factor on the contour

Let \(\zeta_{j,a}>p_0\) be the actual Padé roots. The accepted comparison theorem provides upper reference roots \(\zeta^+_{j,a}\), in the same increasing order, with

$$
p_0<\zeta_{j,a}\le\zeta^+_{j,a}.
\tag{12}
$$

For a complex number \(\zeta\) on (6), put

$$
\begin{aligned}
A(\zeta)&=\frac{|p_0-\zeta|}{2p_0},\\
M_\zeta(p)&=
\max\left\{A(\zeta),\frac{|p-\zeta|}{p+p_0}\right\},
\qquad p\ge p_0 .
\end{aligned}
\tag{13}
$$

The function \(M_\zeta(p)\) is nondecreasing. Indeed, if \(\zeta=r+iy\), the logarithmic derivative of the second entry in (13) has the sign of
\[
(p-r)(p_0+r)-y^2.
\]
It is either everywhere negative, or changes sign only from negative to positive. Taking the maximum with its value at \(p_0\) removes the decreasing portion. In particular,

$$
\frac{|p-\zeta|}{p+p_0}
\le M_\zeta(p')
\quad(p_0\le p\le p'),\qquad
M_\zeta(p)\le\max\{1,A(\zeta)\}.
\tag{14}
$$

Equations (12)--(14) give a finite-\(a\) bound for the actual denominator:

$$
\boxed{
\left|\frac{Q_{m,a}(\zeta)}{Q_{m,a}(-p_0)}\right|
\le\prod_{j=1}^m M_\zeta(\zeta^+_{j,a}) .
}
\tag{15}
$$

The reference polynomial is ordinary orthogonality for the actual discrete measure \(y^2d\mu_a\), under \(y=(p+1)^{-1}\). Its normalized zero measure converges to the arcsine measure on \([0,5/26]\), in the established range containing \(m/a\to.227\). Therefore, uniformly on every compact part of (6),

$$
\begin{aligned}
\limsup_{a\to\infty}\frac1a
\log\left|\frac{Q_{m,a}(\zeta)}{Q_{m,a}(-p_0)}\right|
&\le\lambda\,\mathcal V(\zeta),\\
\mathcal V(\zeta)
&=\frac2\pi\int_0^{\pi/2}
\log M_\zeta\left(\frac{26}{5\sin^2\theta}-1\right)\,d\theta .
\end{aligned}
\tag{16}
$$

The integrand extends continuously to \(\theta=0\), where its value is \(\log\max\{1,A(\zeta)\}\). Uniformity follows from continuity on the compactified reference interval and compactness of the contour segment. This argument uses the actual discrete root limit, not a continuous replacement of the Padé measure.

The factor \(t^K\) has the exact endpoint ratio

$$
\left|\frac{t(\zeta)}{t(-p_0)}\right|^K
=A(\zeta)^K .
\tag{17}
$$

The factors \(L_a,\mathcal P_\Lambda\) have bounded degree. Their source denominators are uniformly nonzero on the retained source; on (6), their numerators have fixed polynomial growth in \(1+|y|\). They do not change the contour exponential rate.

## Full source exponent

The exact all-spin raw retained-source functional is

$$
\mathcal B_{\gamma,a}
=\sum_J\int
v_{\beta a}(E)\,
\mathscr L_a\mathcal R_{\gamma,a}(\xi(E/a))
\,d\sigma_{>,a,J}(E).
\tag{18}
$$

The ratio and its raw residual are independent of \(J\), but every physical source row remains in this integral. Use the full signed MWK total-variation estimate, including the unit atom, in (8). The source exponent is maximized at \(E=\kappa a\). For clarity, before dividing by the source denominator its varying part is

$$
\Phi_\beta(x)+\frac na g(\xi(x)),\qquad
\Phi_\beta(x)=
4\pi[\sqrt x+\sqrt{\beta(\beta-x)}-\beta].
\tag{19}
$$

This is strictly increasing for \(\epsilon_0\le x\le\kappa\) at the current degree. The terms \(-a^{-1}\log|Q_{m,a}(\xi(x))|\) and \(-K a^{-1}\log|t(\xi(x))|\) are also increasing. The remaining source factors have only polynomial cost. Thus using the endpoint \(-p_0\) in (15)--(17) is valid for the complete retained-source integral, not just a single source atom.

Set

$$
R_0=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
=8.32211508423\ldots .
\tag{20}
$$

Combining (8)--(19), after multiplication by \(e^{4\pi\gamma a}\), gives the following explicit rate on a compact contour segment:

$$
\begin{aligned}
\mathfrak R_\gamma(y)
={}&R_0+
4\pi\left[
\operatorname{Re}\sqrt{\gamma(\gamma-x(y))}
-\operatorname{Re}\sqrt{\beta(\beta-x(y))}
\right]\\
&+(\lambda+2\rho)\,[g_\kappa-g(\zeta(y))]
+\lambda\mathcal V(\zeta(y))
+\rho\log A(\zeta(y)).
\end{aligned}
\tag{21}
$$

There is no normalization of a coefficient sequence in this formula. The factor \(e^{4\pi\gamma a}\) is the genuine window's actual energy normalization, up to polynomial factors.

The function in (21) is nondecreasing in \(\gamma\) throughout (1). For \(y\ne0\), differentiating the real part of \(\sqrt{\gamma(\gamma-x)}\) shows that its derivative is positive when \(2\gamma>\operatorname{Re}x\). Here \(\operatorname{Re}x(y)\le137/400<2(7/25)\). The conclusion at \(y=0\) follows by continuity. It is therefore sufficient to bound (21) at \(\gamma=\gamma_*\).

## Certified compact segment and analytic tail

The integrand in (16) is nonincreasing in \(\theta\), by (13)--(14). Consequently its left-endpoint Darboux sum with \(N_\theta\) equal subintervals is an upper bound for \(\mathcal V\):

$$
\mathcal V(\zeta)\le
\frac1{N_\theta}
\sum_{j=0}^{N_\theta-1}
\log M_\zeta\left(
\frac{26}{5\sin^2(j\pi/(2N_\theta))}-1
\right),
\tag{22}
$$

with the limiting value at \(j=0\). This is an upper integration rule with a known sign, not an uncertified quadrature approximation.

The new Arb computation uses \(96\)-bit balls, \(N_\theta=512\), and \(4000\) closed \(y\)-intervals of width \(1/200\) covering \([0,20]\). Each interval is evaluated by outward ball arithmetic, including the complex square roots and inverse hyperbolic cosine. Every interval bound is tested separately against the rational number \(942/125=7.536\). The largest recorded upper bound is

$$
\sup_{0\le y\le20}\mathfrak R_{\gamma_*}(y)
\le7.534335749881<7.536.
\tag{23}
$$

The maximizing recorded interval is \([4.57,4.575]\). Negative \(y\) gives the same modulus and real-part expressions. The script and output linked above record the exact rational inputs, precision, subdivision counts, and every assertion needed for this one-variable bound. No prior numerical certificate was replayed.

For \(|y|\ge20\), an analytic estimate avoids the reference-root limit altogether. Put \(Y=|y|\) and \(Z=|\zeta(y)|\). Then

$$
Z\ge\frac{Y^2}{5}-\frac72\ge\frac{153}{2},
\qquad
A(\zeta)>1,\qquad
g(\zeta)\ge\log Z .
\tag{24}
$$

The last inequality follows from \(2|\zeta|\le|\varphi|+|\varphi|^{-1}\). Equations (14)--(15) imply the exact elementary denominator bound
\[
|Q_{m,a}(\zeta)/Q_{m,a}(-p_0)|\le A(\zeta)^m .
\]
Since \(A(\zeta)\le(Z+p_0)/(2p_0)\), the total rational contribution in (21), with \(\mathcal V\) replaced by \(\log A\), is at most

$$
C_{\mathrm{rat}}
 =
(\lambda+2\rho)g_\kappa
+(\lambda+\rho)
\log\frac{1+p_0/(153/2)}{2p_0}
-\rho\log(153/2).
\tag{25}
$$

For the Bessel action, writing \(X=\operatorname{Re}x(y)\), direct differentiation gives, when \(X<\gamma_*\),

$$
\operatorname{Re}\sqrt{\beta(\beta-x)}
-\operatorname{Re}\sqrt{\gamma_*(\gamma_*-x)}
\ge
(\sqrt\beta-\sqrt{\gamma_*})\sqrt{\gamma_*-X}.
\tag{26}
$$

Indeed,
\[
\partial_t\operatorname{Re}\sqrt{t(t-x)}
=\frac{\operatorname{Re}\sqrt{t-x}}{2\sqrt t}
 +\frac{\sqrt t}{2}\operatorname{Re}\frac1{\sqrt{t-x}}
\ge\frac{\sqrt{\gamma_*-X}}{2\sqrt t}
\]
for \(\gamma_*\le t\le\beta\). Here \(X=137/400-Y^2/200\). Thus the right side of (26) is at least

$$
c_{\mathrm{tail}}Y,\qquad
c_{\mathrm{tail}}
 =
(\sqrt\beta-\sqrt{\gamma_*})
\sqrt{\frac1{200}-\frac{137/400-\gamma_*}{20^2}}>0 .
\tag{27}
$$

The tail rate is bounded by \(R_0+C_{\mathrm{rat}}-4\pi c_{\mathrm{tail}}Y\). The same Arb script verifies

$$
R_0+C_{\mathrm{rat}}-80\pi c_{\mathrm{tail}}
\le7.421101175237<7.536 .
\tag{28}
$$

The continuing linear decrease in \(Y\) controls all fixed polynomial prefactors, contour length, and the integer-part errors in \(m,K,n\). Equations (23) and (28), with the uniform compact root limit in (16), therefore prove

$$
\boxed{
\sup_{\gamma\in[7/25,\gamma_*]}
e^{4\pi\gamma a}|\mathcal B_{\gamma,a}|
\le \exp[(7.536+o(1))a].
}
\tag{29}
$$

## Return to the actual energy and full source

The previously proved physical energy theorem is uniform on (1):

$$
Q_B(G_{\gamma,a})
=e^{-8\pi\gamma a+O(\log a)}.
\tag{30}
$$

Also
\[
q_{\gamma,J}:=-(RG_{\gamma,a})_J
=v_{\gamma a}+\delta_{\gamma,J},\qquad
|\delta_{\gamma,J}(E)|
\le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\gamma a}
\]
on the source and target. The exact compensator identity first expresses the actual retained pairing as its rowwise residual with \(q_\beta\) as the weight and \(q_\gamma\) as the tested response.

There are two controlled replacements. The actual unit-energy interface in [generic-response-projection.md](generic-response-projection.md) replaces the weight \(q_\beta\) by \(v_\beta\), uniformly on the actual energy sphere, with full signed-source error rate below \(6.869\). Next replace \(q_\gamma\) by \(v_\gamma\) in that raw-weight residual. After actual energy normalization, the direct error has rate at most \(4\pi\sqrt\kappa\). The projected error has rate at most

$$
\Phi_\beta(\kappa)
+(\lambda+2\rho)g_\kappa-f_\beta(z)
=6.66977487199\ldots<6.67,
\quad
f_\beta(x)=4\pi[\sqrt{\beta(\beta-x)}-\beta].
\tag{31}
$$

For (31), use the exact target-to-source denominator ratio \(|D_a(u)/D_a(\xi(x))|\le\operatorname{poly}(a)\), the Legendre kernel bound \(e^{ng(\xi(x))}\), and \(1/v_\beta(au)\le\operatorname{poly}(a)e^{-af_\beta(z)}\) on the target. The source maximum is again \(\kappa\). No discarded tail is analytically continued in either replacement.

The retained low block is still the actual source \(-\sigma_{\le,a}\). Its complete augmented norm has rate below \(5\); energy Cauchy--Schwarz bounds its pairing with \(G_{\gamma,a}/\sqrt{Q_B(G_{\gamma,a})}\) by the same rate. The MWK remainder, every nonzero-spin row, integrable spin edges, and the unit atom remain included in all these bounds. Consequently

$$
\frac{|\langle G_{\gamma,a},h_a^{\mathrm B}\rangle|}
     {\sqrt{Q_B(G_{\gamma,a})}}
\le
\operatorname{poly}(a)e^{4\pi\gamma a}|\mathcal B_{\gamma,a}|
+e^{(6.869+o(1))a}+e^{(5+o(1))a}
\tag{32}
$$

uniformly in (1). Equations (29)--(32) prove (2).

## Cancellation and remaining inverse

The positive leading source theorem for a fixed macroscopic window gives

$$
\lim_{a\to\infty}\frac1a
\log
\frac{\left|\int q_{\gamma_*}\,d\sigma_a\right|}
     {\sqrt{Q_B(G_{\gamma_*,a})}}
=
4\pi\left[\sqrt\kappa+
\sqrt{\gamma_*(\gamma_*-\kappa)}\right]
=7.54066003447\ldots .
\tag{33}
$$

Its strict comparison with the cap can also be checked by rational squaring:
\[
\left(\frac{3872747}{10^7}\right)^2<\frac3{20}
\quad\Longrightarrow\quad
\sqrt\kappa+\sqrt{\gamma_*(\gamma_*-\kappa)}>\sqrt\beta .
\]
The full response in (2) is smaller. The signed target term therefore cancels the leading source to a positive exponential accuracy for this actual window. This conclusion uses the specific meromorphic ratio and the actual Padé root comparison.

The proof does not control fixed macroscopic windows throughout \((.3006,.36)\), except for the previously covered shrinking neighborhood of \(\beta\). It also supplies no Gram estimate for arbitrary linear combinations of the continuum in (1). Those limitations prevent a bound for the full inverse complement.

The threshold coordinate is already reduced to that remaining full inverse-only problem by [threshold-source-reduction.md](threshold-source-reduction.md): any strict full inverse margin permits a fixed remote anchor with a strict complete margin. The present result adds a genuine macroscopic radial interval to the controlled source directions, but does not establish a new discrete integral gap.
