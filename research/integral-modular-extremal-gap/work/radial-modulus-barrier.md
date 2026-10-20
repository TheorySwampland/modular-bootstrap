# A contour-independent radial majorant barrier

The reference-root modulus majorant used in [radial-contour-source.md](radial-contour-source.md) cannot prove the critical cap for the remaining windows near \(\beta\), regardless of the shape of the separating contour. Every contour in the class below has majorant supremum at least

$$
7.57534098265\ldots>4\pi\sqrt\beta
\qquad\text{for every }\gamma\in[.358,.36].
\tag{1}
$$

This is a limitation of that specific upper-bound method. It is not a lower bound for the actual signed response, and it does not exclude a sharper estimate using the actual Padé denominator. In fact, at \(\gamma=\beta\) the raw residual vanishes exactly by polynomial reproduction. The discrepancy identifies cancellation that this modulus majorant discards.

The [entry](../ENTRY.md) was read in full. The inputs are the actual reference-root comparison and source exponent in [radial-contour-source.md](radial-contour-source.md). The exact signed meromorphic identity remains available in [radial-ratio-residue.md](radial-ratio-residue.md). No numerical sweep or previous certificate is used here.

## Majorant and contour

Keep

$$
\begin{gathered}
\beta=\frac9{25},\quad \kappa=\frac3{20},\quad
c=\frac{51}{200},\quad d=\frac1{40},\quad
p_0=\frac{21}{5},\\
\lambda=\frac{227}{1000},\qquad
\rho=\frac1{10000},\qquad
g_0=\operatorname{arcosh}p_0,\\
R_0=4\pi\left[\sqrt\kappa+
\sqrt{\beta(\beta-\kappa)}\right].
\end{gathered}
\tag{2}
$$

For \(\zeta\notin[-1,1]\), write

$$
g(\zeta)=\log\left|\zeta+\sqrt{\zeta^2-1}\right|,
\qquad
A(\zeta)=\frac{|p_0-\zeta|}{2p_0},
\tag{3}
$$

where the conformal-map branch is chosen to have modulus greater than one. The accepted reference-root bound is

$$
\begin{aligned}
M_\zeta(p)
&=\max\left\{A(\zeta),\frac{|p-\zeta|}{p+p_0}\right\},\\
\mathcal V(\zeta)
&=\frac2\pi\int_0^{\pi/2}
\log M_\zeta\left(\frac{p_0+1}{\sin^2\theta}-1\right)\,d\theta .
\end{aligned}
\tag{4}
$$

Its resulting normalized source exponent is

$$
\begin{aligned}
\mathfrak M_\gamma(\zeta)
={}&R_0+
4\pi\left[
\operatorname{Re}\sqrt{\gamma(\gamma-c-d\zeta)}
-\operatorname{Re}\sqrt{\beta(\beta-c-d\zeta)}
\right]\\
&+(\lambda+2\rho)[g_0-g(\zeta)]
+\lambda\mathcal V(\zeta)+\rho\log A(\zeta).
\end{aligned}
\tag{5}
$$

Consider any continuous contour that has a real intersection \(r_0\in(1,p_0)\) and a branch from that intersection escaping to infinity. The branch may be curved and may depend on \(\gamma\). This class contains the vertical and parabolic separating contours used so far, as well as their continuous shape adaptations. A contour estimate obtained by taking the absolute value pointwise must control the supremum of (5) over this branch.

## A forced crossing

Set

$$
\varepsilon=\frac1{10}.
\tag{6}
$$

There is a point \(\zeta_*\) on the contour at which all three inequalities hold:

$$
\begin{aligned}
g(\zeta_*)&\le\operatorname{arcosh}(p_0+\varepsilon),\\
A(\zeta_*)&\ge\frac{\varepsilon}{2p_0}=\frac1{84},\\
\mathcal V(\zeta_*)&\ge
\mathcal U(p_0+\varepsilon),
\end{aligned}
\tag{7}
$$

where the untruncated reference potential is

$$
\mathcal U(t)
=\frac2\pi\int_0^{\pi/2}
\log\frac{|p(\theta)-t|}{p(\theta)+p_0}\,d\theta,
\qquad
p(\theta)=\frac{p_0+1}{\sin^2\theta}-1.
\tag{8}
$$

There are only two cases. If \(r_0\le p_0-\varepsilon\), take \(\zeta_*=r_0\). For every \(p\ge p_0\),

$$
p-r_0\ge p-p_0+\varepsilon
\ge|p-(p_0+\varepsilon)|,
\tag{9}
$$

so (4) gives the last inequality in (7). The other two follow directly from the real location of \(r_0\).

If \(r_0>p_0-\varepsilon\), the branch starts inside the disk \(|\zeta-p_0|<\varepsilon\) and must cross its boundary on escaping to infinity. Take a crossing point \(\zeta_*\). For \(p\ge p_0\),

$$
|p-\zeta_*|\ge|p-(p_0+\varepsilon)|.
\tag{10}
$$

Indeed, among points on this circle, the distance from a real \(p\ge p_0\) is minimized at its right real intersection. Thus (4) again gives the potential inequality, and \(A(\zeta_*)=1/84\).

The conformal-coordinate bound follows from the focal-distance identity

$$
2\cosh g(\zeta_*)
=|\zeta_*-1|+|\zeta_*+1|
\le 2(p_0+\varepsilon).
\tag{11}
$$

This uses both distances to the interval endpoints and remains valid when the crossing point is nonreal.

## Explicit reference potential

For every real \(t\ge p_0\), the integral in (8) is elementary:

$$
\boxed{
\mathcal U(t)
=\log(t+1)
-2\log\left(\sqrt{p_0+1}+\sqrt{2p_0}\right).
}
\tag{12}
$$

To see this, multiply numerator and denominator inside the logarithm by \(\sin^2\theta\). For the numerator, the arcsine logarithmic potential on its support gives

$$
\frac2\pi\int_0^{\pi/2}
\log|(p_0+1)-(t+1)\sin^2\theta|\,d\theta
=\log\frac{t+1}{4},
\qquad t\ge p_0.
\tag{13}
$$

For the positive denominator, the corresponding integral is

$$
\frac2\pi\int_0^{\pi/2}
\log[(p_0+1)+(p_0-1)\sin^2\theta]\,d\theta
=2\log\frac{\sqrt{p_0+1}+\sqrt{2p_0}}2.
\tag{14}
$$

These identities also follow by factoring the quadratic expression after \(e^{2i\theta}\) substitution and averaging its logarithm on the unit circle. Subtraction gives (12).

At \(\gamma=\beta\), the action difference in (5) is zero. Applying (7) and (12) therefore yields the contour-independent bound

$$
\boxed{
\sup_{\zeta\in\mathcal C}\mathfrak M_\beta(\zeta)
\ge C_0,
}
\tag{15}
$$

where

$$
\begin{aligned}
C_0={}&R_0+
(\lambda+2\rho)
\left[\operatorname{arcosh}p_0-
\operatorname{arcosh}(p_0+\varepsilon)\right]\\
&+\lambda\left[
\log(p_0+\varepsilon+1)
-2\log(\sqrt{p_0+1}+\sqrt{2p_0})
\right]
+\rho\log\frac{\varepsilon}{2p_0}\\
={}&7.94811977760\ldots .
\end{aligned}
\tag{16}
$$

The argument is a pointwise lower bound on the proposed majorant at a forced contour location. It does not lower-bound the contour integral before taking absolute values.

## A fixed interval near the endpoint

The same forced point gives a uniform obstruction on a fixed \(\gamma\)-interval. Set \(x_*=c+d\zeta_*\). In the real-crossing case,

$$
.28<x_*\le .3575.
\tag{17}
$$

In the circular-crossing case,

$$
|x_*-\beta|=d\varepsilon=\frac1{400}.
\tag{18}
$$

Consequently, for every \(\gamma\in[\beta-.002,\beta]\),

$$
|\gamma+\beta-x_*|\le .44.
\tag{19}
$$

Choose the square roots of \(\gamma(\gamma-x_*)\) and \(\beta(\beta-x_*)\) with nonnegative real part and imaginary parts of the same sign. This choice does not alter their real parts. For these two roots \(u,v\), one has \(\operatorname{Re}(u\overline v)\ge0\), and hence

$$
|u-v|^2\le |u-v|\,|u+v|
=|u^2-v^2|
=(\beta-\gamma)|\gamma+\beta-x_*|.
\tag{20}
$$

Equations (19) and (20) imply

$$
\operatorname{Re}\sqrt{\gamma(\gamma-x_*)}
-\operatorname{Re}\sqrt{\beta(\beta-x_*)}
\ge-\sqrt{.44(\beta-\gamma)}.
\tag{21}
$$

Combining this with the same rational-factor bounds as in (15) gives

$$
\boxed{
\begin{aligned}
\sup_{\zeta\in\mathcal C}\mathfrak M_\gamma(\zeta)
&\ge C_0-4\pi\sqrt{.44(\beta-\gamma)}\\
&\ge C_0-4\pi\sqrt{.00088}\\
&=7.57534098265\ldots>4\pi\sqrt\beta,
\qquad .358\le\gamma\le .36.
\end{aligned}
}
\tag{22}
$$

The strict comparison has ample elementary margin and does not require the displayed decimal precision. For example, \(R_0>8.322\), \(\operatorname{arcosh}(4.3)-\operatorname{arcosh}(4.2)<.025\), \(\mathcal U(4.3)>-1.624\), and \(\log84<4.44\) give \(C_0>7.947\). Also \(4\pi\sqrt{.00088}<.373\) and \(4\pi\sqrt\beta<7.54\). Thus the lower bound in (22) exceeds \(7.574>7.54\) using only these coarse rational bounds. The logarithmic comparisons follow directly from the positive exponential series.

## Reproduction and scope

The actual raw ratio at the endpoint is exactly

$$
\mathcal R_{\beta,a}\equiv1.
\tag{23}
$$

Since the fixed transport satisfies \(n\ge\deg D_a\),

$$
\mathscr L_a\mathcal R_{\beta,a}
=1-\frac{\Pi_nD_a}{D_a}=0.
\tag{24}
$$

Thus the endpoint itself has exact cancellation, while the continuous modulus majorant has the positive barrier (15). For every strict \(\gamma<\beta\), the genuine ratio has the full signed real residue sequence described in the companion note; the contour must still separate those poles. Equation (22) shows that adapting the contour shape alone, while keeping the present reference-root majorant and pointwise modulus estimate, cannot prove the cap throughout a fixed neighborhood below \(\beta\).

This leaves two distinct possibilities: improve the estimate for the actual Padé denominator beyond the reference-root majorant, or preserve the signed spectral or reproduction cancellation before estimating its size. The result proves no obstruction to either possibility, no lower bound on an actual window response, and no statement about the full inverse energy.
