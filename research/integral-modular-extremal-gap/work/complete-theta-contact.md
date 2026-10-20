# Positive contact measure for the complete theta background

Date: 2026-10-21. Status: a positive primal measure matching the full modular adjoint on its contact arc, with a proved obstacle inequality on the entire reference circle. The construction uses the complete odd theta product. It does not yet prove the primary condition at every radius, or the vacuum and real-phase conditions of a physical exclusion.

Subsequent result in this batch: [complete-theta-radius.md](complete-theta-radius.md) proves the limiting measure's primary condition at every required radius and reflected angle. The admissible positive-width, vacuum and real-phase interfaces remain open.

The parameters are uniformly
\[
0<t\le T:=\frac1{20000},\qquad
\frac3{10}\le m\le\frac8{25},\qquad
r=\sqrt t,\quad A=\frac r{(1+r)^2}.
\tag{1}
\]
No parameter scan, numerical execution, or earlier certificate replay is used.

## Complete field

Put \(u=x^2\), \(x=\sin(\phi/2)\), and
\[
\mathcal B_t(\phi)=
\sum_{\substack{j\ge1\\j\ {\rm odd}}}
B_j(u),\qquad
B_j(u)=-\frac12\log[1-2A_j C_j(u)],
\]
\[
A_j=\frac{r^j}{(1+r^j)^2},\qquad
C_j(u)=1-\cos(j\arcsin\sqrt u).
\tag{2}
\]
Thus the argument of every odd theta factor is its actual angle \(j\phi/2\). In particular \(B_1=D_r\), while the other factors have not been folded separately.

Use the equilibrium operator
\[
(\mathcal E_m V)(u)=
\sum_{j\ge1}2jv_j
\sum_{\ell=0}^{j-1}
\frac{\binom{2\ell}{\ell}}{4^\ell}
m^\ell u^{j-1-\ell},
\qquad V(u)=\sum_{j\ge1}v_ju^j.
\tag{3}
\]
For an analytic density factor \(f\), let
\[
\eta_f(x)=\frac{\sqrt{m-x^2}}{\pi}f(x^2),\qquad
n(f)=\int_0^{\sqrt m}\eta_f(x)\,dx,
\]
\[
M_l(f)=\int_0^{\sqrt m}T_l(1-2x^2)\eta_f(x)\,dx,\qquad
a_k(f)=2\sum_{l\ge1}b_{kl}t^lM_l(f),
\tag{4}
\]
where \(-\log F(q,w)=\sum b_{kl}q^kw^l\) is the complete analytic root map. With \(D_k(u)=1-T_k(1-2u)\), the exact equation is
\[
\boxed{
(I+\mathcal T_m)f=f_{\mathcal B},\qquad
f_{\mathcal B}=\mathcal E_m\mathcal B_t,\qquad
\mathcal T_m f=
\sum_{k\ge1}a_k(f)t^k\mathcal E_mD_k.
}
\tag{5}
\]
This is the primal counterpart of the [full modular adjoint](full-modular-adjoint.md). The measure is supported on the circle of root nome radius \(t\), with full line density \(\eta_f\) and positive-half mass \(n=n(f)\).

## Uniform inversion

Work in \(\|f\|_U=\sum|f_j|U^j\), with \(U=1/2\), and put
\(\zeta=2+\sqrt3\), so \(11/3<\zeta<4\). The same moment and Chebyshev estimates as in [full-modular-equilibrium.md](full-modular-equilibrium.md) give
\[
|M_l(f)|\le\frac m4\|f\|_U,\qquad
\|\mathcal E_mD_k\|_U
\le\frac{4k^2\zeta^{k-1}}{1-m/U}.
\tag{6}
\]
Here a coarse bound suffices for the whole parameter rectangle. The coefficientwise majorant is
\[
A_{\rm c}(q,w)=
\frac{100(100q)(100w)}
{(1-100q)(1-100w)}.
\tag{7}
\]
At \(q\le4T\), \(w\le T\), all its derivatives \((q\partial_q)^iA_{\rm c}\), \(0\le i\le2\), are below \(1/90\). Indeed the largest is
\[
100M_2(1/50)M_0(1/200)<\frac1{90},
\quad
M_0(s)=\frac s{1-s},\quad
M_2(s)=\frac{s(1+s)}{(1-s)^3}.
\]
Positivity of the logarithmic series then implies
\[
L_{20}(4T,T)
:=\sum_{k,l\ge1}k^2b_{kl}(4T)^kT^l
<\frac1{89}+\frac1{89^2}=\frac{90}{7921}.
\tag{8}
\]
Consequently
\[
\boxed{
\|\mathcal T_m\|
\le\frac{2m}{(1-m/U)\zeta}L_{20}(\zeta t,t)
<\frac{16}{33}\frac{90}{7921}
=\frac{1440}{261393}<\frac1{180}.
}
\tag{9}
\]
Thus (5) has a unique analytic solution, represented by a convergent Neumann series.

## Higher odd factor

The complete background is a small perturbation of its first factor in the norm needed by (5). An explicit bound avoids truncating the theta product.

For odd \(j\), write
\[
\cos(j\arcsin\sqrt u)=\sqrt{1-u}\,P_j(u).
\]
The polynomial \(P_j\) has alternating coefficients. At \(V=3/4\), its absolute coefficient sum satisfies
\[
\|P_j\|_V=P_j(-V)
=\frac{\cosh(j\,\operatorname{arsinh}\sqrt V)}{\sqrt{1+V}}
\le\left(\frac94\right)^j.
\]
Since \(\|\sqrt{1-u}\|_V=3/2\),
\[
\|C_j\|_V\le\frac52\left(\frac94\right)^j.
\tag{10}
\]
Put \(z=9r/4<9/560\). For every odd \(j\ge3\), the logarithmic series gives
\[
\|B_j\|_V
\le\frac{(5/2)z^j}{1-5z^j}.
\tag{11}
\]
For an analytic power series, \(\|V'\|_U\le\|V\|_V/(V-U)\), while (3) gives
\(\|\mathcal E_mV\|_U\le2\|V'\|_U/(1-m/U)\). Therefore
\[
\left\|\sum_{\substack{j\ge3\\j\ {\rm odd}}}
\mathcal E_mB_j\right\|_U
\le\frac{500}{9}\frac{z^3}{(1-z^2)(1-5z^3)}.
\tag{12}
\]
Using \(r^2\le1/20000\) and \((1+r)^2<51/50\), the right side divided by \(A\) is less than \(1/30\). This last bound is an elementary rational inequality after replacing \(z\) by \(9/560\) in the denominators.

Let
\[
f_C=\mathcal E_m[1-\sqrt{1-u}]
=\frac2\pi\Pi(u\mid m)\ge1.
\]
The first-factor estimates already proved in [full-modular-equilibrium.md](full-modular-equilibrium.md), valid under (1), are
\[
\|\mathcal E_m B_1/A\|_U<4,\qquad
\|\mathcal E_m B_1/A-f_C\|_U
<\frac{250}{63}\frac3{697}<\frac3{175}.
\tag{13}
\]
Combining (9), (12), and (13),
\[
\|f_{\mathcal B}/A\|_U<\frac{121}{30},
\qquad
\|f/A\|_U<\frac{726}{179}<\frac{41}{10},
\]
\[
\boxed{
\|f/A-f_C\|_U
<\frac3{175}+\frac1{30}+\frac{121}{5370}
<\frac3{40}.
}
\tag{14}
\]
In particular
\[
f(u)>\frac{37}{40}A>0
\qquad(0\le u\le m).
\tag{15}
\]
This constructs a positive complete-background contact measure, rather than assuming its existence in the matching identity.

## Whole reference circle

The effective line field of this measure is
\[
V_f(x)=\mathcal B_t(2\arcsin x)
-\sum_{k\ge1}a_k(f)t^kD_k(x^2).
\tag{16}
\]
It is strictly convex on \((-1,1)\). Here are uniform bounds that also control the region outside the contact arc. In the following curvature estimates, \(B_j''(x)\) and \(D_k''(x)\) denote derivatives with respect to \(x\) after composing the functions in (2) and (5) with \(u=x^2\).

The first theta factor obeys
\[
(1-x^2)^{3/2}B_1''(x)\ge A.
\]
For every odd \(j\ge3\), direct differentiation of
\(C_j(x^2)=1-\cos(j\arcsin x)\) gives
\[
(1-x^2)^{3/2}|B_j''(x)|\le3j^2r^j.
\]
The denominators \(1-2A_jC_j\) are at least \(1-4r^j\); this proves the displayed constant uniformly under (1). The full higher-odd contribution therefore satisfies
\[
\frac3A\sum_{\substack{j\ge3\\j\ {\rm odd}}}j^2r^j
\le\frac{27(1+r)^2t}{(1-t)^3}<\frac1{600}.
\tag{17}
\]

For the modular correction, the elementary derivative estimate is
\[
(1-x^2)^{3/2}|D_k''(x)|\le6k^2.
\]
At \(q=w=T\), the largest required derivative of (7) is
\[
100M_2(1/200)M_0(1/200)<\frac1{380},
\]
and hence
\[
L_{20}(t,t)<\frac1{379}+\frac1{379^2}.
\]
Using (4) and (14), its relative curvature cost is at most
\[
3m\,\frac{\|f\|_U}{A}L_{20}(t,t)
<3\frac8{25}\frac{41}{10}
\left(\frac1{379}+\frac1{379^2}\right)
<\frac1{90}.
\tag{18}
\]
Together,
\[
\boxed{
(1-x^2)^{3/2}V_f''(x)
>A\left(1-\frac1{600}-\frac1{90}\right)
>\frac{49}{50}A.
}
\tag{19}
\]

Let \(U_f\) be the logarithmic potential of \(\eta_f\). Equation (5) is the soft-edge equilibrium equation, so \(U_f-V_f\) is constant on \(|x|\le\sqrt m\), with zero derivative of the deficit at the endpoint. Outside this interval,
\[
(V_f-U_f)''(x)
=V_f''(x)+\int\frac{\eta_f(s)}{(x-s)^2}\,ds>0.
\]
Thus the deficit is nonnegative and increasing away from the contact arc. Returning to the circle and adding the exact root-map increment proves
\[
\boxed{
\int\mathcal A_w(\phi)\,d\nu_0(w)
\le\mathcal B_t(\phi)
\qquad(-\pi\le\phi\le\pi),
}
\tag{20}
\]
with equality on \(|\phi|\le\theta_m\). Here \(\nu_0\) is the positive-half root measure of (15), and \(\mathcal A_w\) is the full paired increment defined in [full-modular-adjoint.md](full-modular-adjoint.md).

## Matching identity

The measure just constructed supplies the positive contact solution that was conditional in the previous adjoint note. Its density is analytic near the central point, and its total circular potential is analytic there. Radial convolution therefore converges in a twice differentiable norm on a smaller central arc; the analytic root-map part converges as well. This justifies the divided-angular pairing with the adjoint price. The integrated one-sided stationary reward retains the Poisson term at the center.

Let \(R\) be that reward, \(n=\nu_0(\mathbb T)\), and let \(M,c\) be the exact adjoint constant and complete-background price. The proved contact relation and the adjoint now give
\[
\boxed{R=c+(M-\kappa)n.}
\tag{21}
\]
If a parameter satisfies the mass-calibration equation
\[
\kappa-M-48c=0,
\tag{22}
\]
then \(R=c(1-48n)\). Also (4), (14), and \(A<1/140\) give
\[
48n\le12m\|f\|_U
<12\frac8{25}\frac{41}{10}\frac1{140}<1.
\tag{23}
\]
Since \(c>0\), the calibrated reward is strictly positive.

Scaling the contact measure by \(Q=\kappa b/R\), equation (20) proves the complete primary phase is nonpositive at the reference radius whenever
\[
Q(1-48n)\le2,
\quad\hbox{equivalently}\quad
\kappa b\le2c.
\tag{24}
\]
At a calibrated parameter, the necessary adjoint threshold and this one-circle primal threshold therefore match exactly.

The constructed measure is a limiting boundary measure, not yet a finite positive-width multiplier. Controlling its inward displacement and cut at every primary radius, and the full vacuum and real-phase conditions at a proposed threshold, remain necessary for a physical exclusion. Equation (24) proves a matched reference-circle statement only. The established spectral bound \(0.11631552\) is unchanged.

The companion [full-modular-calibration.md](full-modular-calibration.md) proves existence and uniqueness of a solution to (22) for a specified \((t,\kappa)\) box, using the exact identity \(c'=-M'n\). Thus the calibration needed for the reference-circle match is established there without a numerical search.
