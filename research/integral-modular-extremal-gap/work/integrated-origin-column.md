# Integrated origin column at a moving genuine scale

The two real origin determinant poles have a nonzero combined contribution after the complete physical spin sum. On the genuine scale
\[
H=B-t\sqrt a,\qquad 0<t_0\le t\le T<\infty,
\]
their paired residue is dominated by its second Bessel branch. The two surviving coefficients have opposite signs, but the larger one exceeds the smaller by a factor greater than \(13.52\), uniformly after integration. The combined normalized column has exponential rate \(R_{\rm origin}>7.559623\), together with the common factor \(e^{8\pi t\sqrt a}\).

This is a statement about the complete real origin pair of the specified source. It does not discard the other determinant poles or the turning cut and therefore is not, by itself, an obstruction for the complete source.

The [entry](../ENTRY.md) was read in full. The source is [the specified shifted member](specified-shifted-source.md). We use the exact principal-part coefficient in [the finite-shift reduction](finite-shift-pole-reduction.md), the fixed-energy expansion in [the shifted radial residual](shifted-radial-residual.md), and the actual positive-weight and full-spin estimates in [translated Padé stability](translated-pade-stability.md). In particular, the Padé denominator and target interpolation polynomial below are the actual discrete ones.

## Positive amplitude

Keep the established constants
\[
\begin{gathered}
\beta=.36,\quad \kappa=.15,\quad c=.255,\quad d=.025,
\quad B=\beta a,\quad \Lambda=4\pi B,\\
\lambda=.227,\quad \rho=.0001,\quad \nu=.2272,
\quad p_0=4.2,\quad p_L=-10.2,\quad A_L=\sqrt{\beta/d},\\
\delta_J=\frac{J^2}{4B},\quad r_J=\frac{\delta_J}{ad},
\quad \xi(E)=\frac{E/a-c}{d}.
\end{gathered}
\tag{1}
\]
Let \(\zeta_{-,a},\zeta_{+,a}\) be the two real determinant zeros near the nonzero origin zeros. Define
\[
y_\pm=\frac{9\pm\sqrt{33}}2,\qquad
z_\pm=\frac{y_\pm}{4\pi},\qquad
c_\pm=-\frac{3(y_\pm+4)}{2(2y_\pm-9)},
\qquad A(y)=\frac{11}{4}y(y^2-9y+12).
\tag{2}
\]
Thus \(\zeta_{i,a}=z_i+O(a^{-1})\), \(A'(y_-)<0<A'(y_+)\), and \(c_->0>c_+\).

For a real shift \(\delta=ad r\), let
\[
q_{i,a,r}=\frac{\zeta_{i,a}+\delta-ac}{ad}.
\]
Retain the exact positive row weight
\[
\mathscr H_{i,a,r}(E)
=\frac{\Pi_B(E-\delta)}{|P_\delta(E)|}
|P_\delta(\zeta_{i,a}+\delta)e_r(q_{i,a,r})|
\mathcal K_N(q_{i,a,r},\xi(E)).
\tag{3}
\]
All factors in (3) have the sign stated in the stability note. In particular, \(e_r(q_{i,a,r})<0\), while \(P_\delta(\zeta_i+\delta)/P_\delta(E)>0\).

Use the exact positive leading MWK measure \(d\mu^{(1)}_{a,J}\), including its vacuum null factors, to define
\[
\boxed{
\mathcal A_a
=e^\Lambda\sum_{J\ne0}
\int \mathscr H_{-,a,r_J}(E)e^{2\pi\delta_J}
\,d\mu^{(1),>}_{a,J}(E)>0.
}
\tag{4}
\]
This retains all physical shifts and all actual row Padé weights. No limiting shift density is substituted in (4).

The full-spin estimate from the stability note gives
\[
\mathscr H_{i,a,r}(E)\le C e^{9.19\delta}\mathscr H_{i,a,0}(E),
\qquad q_\kappa=\frac{2\pi\beta}{\kappa^{3/2}}>38.935.
\tag{5}
\]
For each fixed shift band \(0<D_1\le\delta_J\le D_2\), there is also a two-sided comparison with the unshifted weight and a positive central spin mass of order \(\sqrt a\). Consequently
\[
\lim_{a\to\infty}\frac1a\log\mathcal A_a=R_{\rm origin},
\tag{6}
\]
where the exact established rate is
\[
\begin{aligned}
R_{\rm origin}
={}&4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}]\\
&+2\lambda\int\log
\frac{A_L-\sqrt{p_0-u}}
{\sqrt{2p_0}+\sqrt{p_0-u}}\,d\tau(u)\\
&+\nu[\operatorname{arcosh}p_0-\operatorname{arcosh}(-p_L)]
+\rho\log\frac\beta{\beta-\kappa}
>7.559623.
\end{aligned}
\tag{7}
\]
Here \(\tau\) is the actual coupled target-zero limit. The lower bound in (6) uses any fixed nonempty shift band and the positive endpoint source interval. The upper bound uses (5) and the summable Gaussian envelope. Thus (6) does not rely on extrapolating the central weak limit to large shifts.

## Ratio of the two actual weights

Define
\[
\omega
=-\frac\rho\beta
-\frac\lambda d\int
\frac{d\tau(u)}{A_L[A_L-\sqrt{p_0-u}]}
+\frac\nu{d\sqrt{p_L^2-1}},
\qquad \Delta z=z_+-z_-=\frac{\sqrt{33}}{4\pi}.
\tag{8}
\]
Then, for every fixed \(D\),
\[
\boxed{
\frac{\mathscr H_{+,a,r}(E)}{\mathscr H_{-,a,r}(E)}
=e^{\omega\Delta z}[1+o(1)]
}
\tag{9}
\]
uniformly for \(0\le\delta\le D\) and every retained source energy \(\epsilon_0a\le E\le\kappa a\).

To prove this, vary a real evaluation energy \(z\) in a fixed compact interval containing both origin poles, with the actual row polynomials held fixed. Put \(q=(z+\delta-ac)/(ad)\). The positive-square formula gives, up to a positive factor independent of \(z\),
\[
|P_\delta(z+\delta)e_r(q)|
=(B-z)^K(q_a+r-q)\frac{|W_r(q)|I_r(q)}{|Q_r(q)|},
\quad
I_r(q)=\int\frac{Q_r(p)^2}{(p-q)W_r(p)}\,d\mu_{a,r}(p).
\tag{10}
\]
The omitted factor is \((4\pi a)^{-1}\). Since \(q\) stays strictly to the left of the spectral support,
\[
0<\frac{I_r'(q)}{I_r(q)}\le\frac1{p_0+r-q}.
\tag{11}
\]
Its contribution to the physical derivative \(\partial_z\log(10)\) tends to zero. The fixed factor \(q_a+r-q\) has the same property. The turning factor contributes \(-\rho/\beta+o(1)\).

For the growing polynomial factors, the uniform coupled zero limit gives
\[
\begin{aligned}
\frac1{ad}\frac{W_r'(q)}{W_r(q)}
&\longrightarrow\frac{2\lambda}d\int\frac{d\tau(u)}{p_L-u},\\
\frac1{ad}\frac{Q_r'(q)}{Q_r(q)}
&\longrightarrow-\frac\lambda d\int
\frac{d\tau(u)}{A_L[A_L+\sqrt{p_0-u}]}.
\end{aligned}
\tag{12}
\]
The second line is the Cauchy transform of the balayaged spectral-root measure. Uniformity for bounded physical shifts follows from \(r=O(a^{-1})\), the uniform finite-charge estimate, and the same compactly separated Cauchy kernels. Combining the two lines uses
\[
-\frac2{A_L^2-b^2}+\frac1{A_L(A_L+b)}
=-\frac1{A_L(A_L-b)}.
\tag{13}
\]

Finally, the exact exterior Legendre formula and its uniform asymptotic give
\[
\partial_z\log\mathcal K_N(q,\xi(E))
=\frac\nu{d\sqrt{p_L^2-1}}+o(1).
\tag{14}
\]
The nonexponential bracket and denominator in that formula stay separated from zero uniformly on the retained source interval, so their physical logarithmic derivatives are \(o(1)\). Integrating the sum of (12)–(14) and the turning derivative from \(\zeta_{-,a}\) to \(\zeta_{+,a}\) proves (9).

The full-spin tail estimate (5), applied separately to both weights, now upgrades (9) to
\[
\boxed{
\frac{
 e^\Lambda\sum_{J\ne0}\int
 \mathscr H_{+,a,r_J}(E)e^{2\pi\delta_J}\,d\mu^{(1),>}_{a,J}(E)
}{\mathcal A_a}
\longrightarrow e^{\omega\Delta z}.
}
\tag{15}
\]
Indeed, the normalized tails beyond \(\delta>D\) are at most \(Ce^{-cD}\), with \(c>0\), while the fixed-band lower bound controls the denominator. First take \(a\to\infty\) at fixed \(D\), then \(D\to\infty\). No absolute multiplicative asymptotic for an individual Padé weight is required.

## Moving-scale residue

Write \(V_H^I,V_H^K\) for the exact physical and second Bessel branches, and put
\[
f_i=V_B^I(\zeta_{i,a}),\qquad
g_i=V_B^K(\zeta_{i,a}),\qquad
\mathscr W'_i=\partial_E\mathscr W_\Lambda(\zeta_{i,a}).
\]
The fixed-energy expansion and the displacement of the determinant zero from the physical zero imply
\[
\begin{aligned}
f_i&=-\frac{c_iA'(y_i)}{2\Lambda^4}e^{-y_i/2}[1+O(\Lambda^{-1})],\\
\partial_E V_B^I(\zeta_{i,a})
&=\frac{4\pi A'(y_i)}{\Lambda^2}e^{-y_i/2}[1+O(\Lambda^{-1})],\\
\mathscr W'_i
&=-2g_i\partial_E V_B^I(\zeta_{i,a})[1+O(\Lambda^{-1})],\\
\Pi_B(\zeta_{i,a})&=e^{-y_i/2}[1+O(\Lambda^{-1})].
\end{aligned}
\tag{16}
\]
The actual source pole coefficient, before multiplication by \(\Pi_B(E-\delta)\mathcal K_N/P_\delta(E)\), is exactly
\[
\frac{P_\delta(\zeta_i+\delta)e_r(q_i)f_i}
{ad\,\Pi_B(\zeta_i)\mathscr W'_i}
\left[g_iV_H^I(\zeta_i+\delta)-f_iV_H^K(\zeta_i+\delta)\right].
\tag{17}
\]
For \(H=B-t\sqrt a\), the ordinary fixed-energy second-branch asymptotic gives
\[
\frac{V_H^K(\zeta_i+\delta)}{g_i}
=e^{8\pi t\sqrt a+2\pi\delta}[1+o(1)]
\tag{18}
\]
uniformly for \(t\in[t_0,T]\) and bounded \(\delta\). The branch normalization cancels in this ratio. The physical branch in (17) has only polynomial growth on the same range and is therefore negligible relative to (18), even after the polynomially small factor \(f_i\) is included.

Substitution of (16) into (17) shows that the second-branch part of the source integrand is
\[
-\frac{c_i^2A'(y_i)}{32\pi ad\,\Lambda^6}
\mathscr H_{i,a,r}(E)
 e^{8\pi t\sqrt a+2\pi\delta}[1+o(1)].
\tag{19}
\]
This calculation fixes the relative sign of the two origin columns. Their first energy-derivative residues have the same sign, but the dominant branch at a moving genuine scale has the opposite-sign pair in (19).

The bounded-shift error extends through the complete spin integral. For all physical shifts \(\delta\le a/64\), uniformly in \(t\in[t_0,T]\), the second-branch ratio after removing \(e^{8\pi t\sqrt a}\) is bounded by
\[
C e^{6.5\delta}.
\tag{20}
\]
To obtain (20), use \(E=\zeta_i+\delta\) and the derivative of the real second-branch phase,
\[
\partial_E\left[-4\pi H-4\pi\sqrt{H(H-E)}\right]
=2\pi\sqrt{\frac H{H-E}}<6.5
\tag{21}
\]
for all sufficiently large \(a\). The amplitude ratios are uniformly bounded because \(E/H\le .015625/.36+o(1)\) stays separated from the turning point. The physical branch admits a polynomial prefactor times the same shift envelope, without the growing factor \(e^{8\pi t\sqrt a}\). Its compact fixed-energy cancellations do not create a denominator in the estimate.

Together, (5), (20), and \(q_\kappa>38.935\) give an integrable dominating envelope for the second branch normalized by (4). The physical branch is at most a polynomial in \(a\) times the same unshifted source scale and is suppressed uniformly by \(e^{-8\pi t_0\sqrt a}\). The signed MWK remainder is exponentially smaller: its half-entropy deficit dominates the maximal physical-shift cost \((9.19+6.5)a/64\). Its existing integrated spin-edge bound is used; no pointwise ratio at an edge is assumed.

## Noncancellation after the complete spin sum

Let \(\mathfrak O_a(t)\) denote \(e^\Lambda\) times the full signed MWK source contribution of the two origin principal parts of the rational model, with both Bessel branches in (17). Equations (15)–(20) prove
\[
\boxed{
\mathfrak O_a(t)
=-\frac{e^{8\pi t\sqrt a}\mathcal A_a}
{32\pi ad\,\Lambda^6}
\left[c_-^2A'(y_-)+c_+^2A'(y_+)e^{\omega\Delta z}+o(1)\right],
}
\tag{22}
\]
uniformly for \(t\in[t_0,T]\).

The bracket is strictly positive. Indeed, using only \(-1\le u\le1\) in (8) gives
\[
-.685028<\omega<-.297873,
\tag{23}
\]
with non-strict inequalities acceptable after weakening the displayed decimals. Moreover,
\[
\frac{c_+^2A'(y_+)}{|c_-^2A'(y_-)|}
=\frac{y_+(y_++4)^2}{y_-(y_-+4)^2}
=18.494942\ldots,
\tag{24}
\]
so
\[
13.5223<
\frac{c_+^2A'(y_+)e^{\omega\Delta z}}
{|c_-^2A'(y_-)|}
<16.1405.
\tag{25}
\]
The constants in (23)–(25) are elementary endpoint evaluations, not a numerical approximation to the actual target measure. In particular, the bracket in (22) has a fixed positive lower bound. The combined origin column is negative for all sufficiently large \(a\), uniformly on the displayed moving-scale interval, and
\[
\lim_{a\to\infty}\frac1a\log|\mathfrak O_a(t)|=R_{\rm origin}>7.559623
\tag{26}
\]
uniformly there.

The nonreal and Stokes-boundary determinant columns remain in the complete diagnostic. Their possible cancellation with (22), together with the moving-scale turning-cut remainder, must be controlled before (26) can be used as an actual inverse lower bound. The result here supplies a nonzero integrated origin amplitude and a scale-uniform formula using the actual row weights; it does not supply that remaining separation.

## Base scale and the sign transition

There is also a uniform two-amplitude formula through the base scale. Put \(\eta=e^{\omega\Delta z}\), and define
\[
F(\delta)
=-c_-A(y_-+4\pi\delta)-\eta c_+A(y_++4\pi\delta),
\qquad
\mathcal B_a
=e^\Lambda\sum_{J\ne0}\int
\mathscr H_{-,a,r_J}(E)e^{-2\pi\delta_J}F(\delta_J)
\,d\mu^{(1),>}_{a,J}(E).
\tag{27}
\]
Then \(F(\delta)>0\) for every \(\delta>0\). To check the sign, write \(x=4\pi\delta\), \(\Delta y=\sqrt{33}\), and use
\[
\begin{aligned}
A(y_-+x)&=\frac{11}{4}(y_-+x)x(x-\Delta y),\\
A(y_++x)&=\frac{11}{4}(y_++x)x(x+\Delta y),\\
\frac{\eta|c_+|}{c_-}
&=\eta\frac{y_++4}{y_-+4}>1.47.
\end{aligned}
\tag{28}
\]
For \(0<x\le\Delta y\), the two terms in \(F\) are nonnegative, and the second is positive. For \(x>\Delta y\), both displayed \(A\)-values are positive and the second is larger; the last inequality in (28) finishes the proof.

The same full-spin envelope and any fixed nonempty shift band now give
\[
0<c\le\frac{\mathcal B_a}{\mathcal A_a}\le C<\infty,
\qquad
\lim_{a\to\infty}a^{-1}\log\mathcal B_a=R_{\rm origin}.
\tag{29}
\]
The constants in (29) are independent of \(a\); the ratio need not be asserted to converge.

Let \(h=B-H\), with \(0\le h\le T\sqrt a\), and write
\[
C_0=c_-^2A'(y_-)+\eta c_+^2A'(y_+)>0.
\]
The full paired origin contribution satisfies
\[
\boxed{
\mathfrak O_a^\sharp(h)
=\frac{\mathcal B_a}{16\pi ad\,\Lambda^4}
-\frac{C_0e^{8\pi h}\mathcal A_a}{32\pi ad\,\Lambda^6}
+o\!\left(
\frac{\mathcal B_a}{ad\,\Lambda^4}
+\frac{e^{8\pi h}\mathcal A_a}{ad\,\Lambda^6}
\right),
}
\tag{30}
\]
uniformly throughout this interval. Here \(\mathfrak O_a^\sharp(h)\) uses the same pole contribution as in (22), with \(H=B-h\); thus \(\mathfrak O_a^\sharp(t\sqrt a)=\mathfrak O_a(t)\).

For the first term, substitute
\[
V_H^I(\zeta_i+\delta)
=\frac{e^{-y_i/2-2\pi\delta}}{(4\pi H)^2}
\left[A(y_i+4\pi\delta)+O_D(a^{-1})\right]
\tag{31}
\]
in (17). The ratio \(\Lambda^2/(4\pi H)^2\) is \(1+O_T(a^{-1/2})\), uniformly in the stated interval. Equations (16) and (31) give the signed integrand
\[
-\frac{c_i}{16\pi ad\,\Lambda^4}
\mathscr H_{i,a,r}(E)e^{-2\pi\delta}
 A(y_i+4\pi\delta),
\tag{32}
\]
up to an error smaller by \(o(1)\) after integration. The actual physical energy \(\zeta_i=z_i+O(a^{-1})\) only changes the bounded-shift remainder in (31). Formula (9), followed by the same tail domination, combines (32) into the first term of (30). The second branch gives the second term exactly as before, with \(e^{8\pi h}\) in place of \(e^{8\pi t\sqrt a}\). Polynomial shift envelopes control both errors uniformly before the bounded-shift cutoff is removed.

In particular the complete origin pair is positive at \(H=B\), with exponential rate \(R_{\rm origin}\), and negative when \(B-H=t\sqrt a\) with fixed \(t>0\). More precisely, (29)–(30) and continuity imply at least one sign change at
\[
\boxed{B-H=\frac{\log a}{4\pi}+O(1).}
\tag{33}
\]
To see the bounded width, set \(h=(\log a)/(4\pi)+s\); the ratio of the second leading magnitude in (30) to the first is
\[
\frac{C_0}{2(4\pi\beta)^2}
\frac{\mathcal A_a}{\mathcal B_a}e^{8\pi s}.
\]
It is uniformly below \(1/2\) for a sufficiently negative fixed \(s\), and above \(2\) for a sufficiently positive fixed \(s\). Formula (30) gives the corresponding signs for large \(a\). No uniqueness of the crossing is claimed. This sign transition concerns the actual integrated origin pair and does not establish a zero or a lower bound for the complete radial source, which still contains the other determinant columns and the cut.
