# Fixed-charge spectral swapping for the transported HMR pair

Date: 2026-09-29. Scope: the target class in [the problem](../../input/problem.md), or a positive thermally \(S\)-invariant measure supported on nonnegative dimensions, with the same complete Virasoro vacuum and thermal convergence. This note proves fixed-charge absolute interchange. It does not assume or establish the large-charge signs of the functional.

## Statement

Fix (c>1), nonnegative integers (m_l), positive (B_l), real (J_l), and channel (k\in\{0,1\}). Put

\[
M=\sum_lm_l,\qquad d=c/8+3M+3k/2,\qquad
b(z)=[z(1-z)]^{-2M}\prod_l[(j(z)-J_l)^2+B_l^2]^{m_l},
\]

\[
j(z)=256\frac{[1-z(1-z)]^3}{z^2(1-z)^2},\qquad
(Q,R)=b(z)[256z(1-z)]^{-k}(Q_d^{\beta}+\lambda Q_d^{\widetilde\alpha},R_d^{\beta}+\lambda R_d^{\widetilde\alpha}),
\]

where \(\lambda\) is any fixed real number. The imported HMR pair is exactly the one defined by equations (112)–(118) and (123) of [HMR v2](https://arxiv.org/html/1905.01319v2). Their regularized hypergeometric formulas, local analyticity, gluing equation, and functional representation are the only imported kernel facts used here.

For

\[
f_\Delta(z)=[256z(1-z)]^{-c/12}\frac{e^{2\pi i\tau(z)(\Delta-(c-1)/12)}}{\eta(\tau(z))^2},
\qquad \tau(z)=i\frac{K(1-z)}{K(z)},
\]

define \(F_\Delta=f_\Delta-f_\Delta\circ(1-z)\) and the complete vacuum \(F_{\rm vac}=F_0-2F_1+F_2\). Then

\[
\omega(F)=\int_{1/2}^1Q(z)F(z)\,dz+
\frac12\int_{1/2}^{1/2+i\infty}R(z)F(z)\,dz
\]

is absolutely interchangeable with the physical spectral sum, including the complete vacuum. In particular modular crossing implies

\[
\omega(F_{\rm vac})+\sum_\alpha d_\alpha\omega(F_{\Delta_\alpha})=0.
\]

Constants in this statement may depend on fixed \(c\), the fixed kernel, and the fixed spectrum. No bound uniform in any of them is required for this implication.

## Thermal majorant

Write \(\mathcal Z(\tau)=Z(\tau,-\tau)\) for the analytic thermal continuation. All state coefficients in its \(q\) expansion are nonnegative, including the complete vacuum: its descendant factor is \(\prod_{n\ge2}(1-q^n)^{-2}\). Consequently, for \(\tau=x+iy\),

\[
|\chi_{\rm vac}(\tau)|+\sum_\alpha d_\alpha|\chi_{\Delta_\alpha}(\tau)|\le\mathcal Z(iy).
\tag{1}
\]

Thermal convergence makes the right side finite. Low-temperature positivity gives a fixed \(C_Z<\infty\) such that

\[
\mathcal Z(iy)\le C_Ze^{\pi cy/6}\quad(y\ge1).
\]

Indeed each nonnegative state dimension suppresses its contribution after the common vacuum exponential has been removed. Thermal \(S\) crossing, first on the imaginary axis and then by analytic continuation, therefore yields

\[
\mathcal Z(iy)\le C_Ze^{\pi c/(6y)}\quad(0<y\le1).
\tag{2}
\]

The target hypotheses imply the required analytic continuation directly from locally uniform convergence; integer spin and multiplicity play no role in this lemma.

## Kernel endpoint

The five regularized hypergeometric factors in HMR's formulas are analytic and equal to their nonzero constant term plus \(O(z^{-2})\) as \(z\to\infty\), because their argument is \(-1/[4z(z-1)]\). At fixed \(d>0\), all normalizing gamma factors are finite. The explicit rational prefactors therefore give

\[
R_d^\beta(z)=O(z^{-2}),\qquad R_d^{\widetilde\alpha}(z)=O(z^{-2}).
\]

Since \(s=z(1-z)\sim-z^2\), \(j(z)\sim256z^2\), and the polynomial degree is \(2M\), the factor \(b\) tends to a finite constant at infinity. It follows that

\[
R(z)=O(|z|^{-2-2k}).
\tag{3}
\]

Let \(Tz=z/(z-1)\). The identities \(s(Tz)=-s(z)/(1-z)^3\) and \(j(Tz)=j(z)\) transform HMR covariance into

\[
R(z)=-(-1)^k(1-z)^{c/4-2}Q(Tz).
\tag{4}
\]

Applying (4) at \(Tz\), with \(0<z<1\), and using (3) proves

\[
Q(z)=O((1-z)^{c/4+2k})\qquad(z\uparrow1).
\tag{5}
\]

Possible cancellation of the leading coefficient only improves these estimates. Multiplication by the same symmetric real factor preserves HMR's boundary gluing equation \(Q(z)+Q(1-z)+\operatorname{Re}R(z+i0)=0\), so the transported pair is a well-defined crossing functional. The sign \((-1)^k\) occurs in covariance, not as a change to this gluing equation.

## Real endpoint

Set \(z=1-\epsilon\), \(\epsilon\downarrow0\). The elliptic cusp expansion is

\[
\frac\pi{t(z)}=\log\frac{16}{\epsilon}+O(\epsilon\log(1/\epsilon)),\qquad t(z)=\operatorname{Im}\tau(z).
\]

Equations (1)–(2) then imply

\[
|256s|^{-c/12}\mathcal Z(it(z))=O(\epsilon^{-c/4}).
\tag{6}
\]

The crossed thermal argument is \(i/t(z)\), with the same bound, either by the low-temperature estimate or by thermal crossing itself. Thus the absolute sum of the real-contour integrands is \(O(\epsilon^{2k})\) by (5). This is integrable for both channels. The constants remain finite at every fixed charge even when \(M\) was chosen as a charge-dependent integer before fixing that charge.

## Vertical endpoint

Set \(z=1/2+iT\). Schwarz symmetry and \(\tau(1-z)=-1/\tau(z)\) imply \(|\tau(z)|=1\). On the branch starting at \(\tau(1/2)=i\), the limit as \(T\to\infty\) is the cusp \(1\). Put

\[
w=\frac1{1-\tau(z)}=\frac12+iV.
\]

The first equality and \(|\tau|=1\) give the second, and exactly

\[
\frac1{\operatorname{Im}\tau}=V+\frac1{4V}.
\tag{7}
\]

The modular lambda transformation is \(\lambda(w)=1/[1-z]\). Its ordinary cusp expansion \(\lambda(w)=16e^{\pi iw}(1+O(e^{\pi iw}))\) therefore yields

\[
e^{\pi V}=16|1-z|(1+O(|z|^{-1})).
\tag{8}
\]

Because \(|s|=T^2+1/4=|1-z|^2\), (7)–(8) imply

\[
|256s|^{-c/12}e^{\pi c/[6\operatorname{Im}\tau(z)]}=O(1).
\tag{9}
\]

In fact the expression tends to one. The same statement holds for the crossed argument \(-1/\tau\), whose imaginary part equals \(\operatorname{Im}\tau\) on the unit circle. Combining (1)–(3) and (9) gives an absolute spectral integrand bounded by

\[
C_{c,Z,Q,R}(1+T)^{-2-2k}.
\tag{10}
\]

This is integrable. It is stronger than the logarithmically enlarged vertical majorant quoted in the upstream report. Compact contour portions have a positive minimum imaginary part and cause no difficulty.

Dominated convergence/Tonelli applied to these absolute majorants proves the statement. The proof also applies to a positive thermal measure in place of the discrete sum. It gives no information about the sign of any individual action.

## Finite-contour consequence

For every fixed \(z_0\in(0,1)\), the same real endpoint argument and compact thermal convergence justify spectral interchange in the finite formula reported upstream:

\[
\begin{aligned}
\omega(F_\Delta)={}&[1+(-1)^k\cos(2\pi(\Delta-c/8))]\int_{z_0}^1Q(z)f_\Delta(z)\,dz\\
&-\int_0^{z_0}Q(1-z)f_\Delta(z)\,dz+
\operatorname{Re}\int_\Gamma R(z)f_\Delta(z)\,dz.
\end{aligned}
\]

Here \(\Gamma\) may be any compact arc in the upper \(z\) half-plane from \(z_0\) to \(Tz_0\). If \(t(z_0)>1/2\), it may in particular be the image of \(\tau=x+it(z_0)\), \(0\le x\le1\): this horizontal segment lies above the semicircle with diameter \([0,1]\), in the ideal triangle mapped by modular lambda to the upper \(z\) half-plane. Without this restriction, that horizontal image need not remain on the required sheet. The actual primary and vacuum nome domains in round 21 satisfy \(t>1/2\). The prefactor's absolute value is at most two; the second real endpoint is again bounded by \(O(z^{2k})\); the arc is compact. The identity itself follows by HMR gluing and deformation of the vertical contour, then by (4) and

\[
f_\Delta(Tz+i0)=e^{2\pi i(\Delta-c/8)}(1-z)^{c/4}f_\Delta(z),\qquad0<z<1.
\]

For that deformation, each fixed individual character at the large closing arc has at most \(O(|z|^{-(c-1)/6}\log|z|)\) growth, so (3) makes the arc vanish for \(c>1\). No (T) invariance of the thermal partition function is used; the displayed phase is the individual-character continuation identity. Large-charge sign and saddle estimates are separate obligations.
