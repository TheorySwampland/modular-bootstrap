# Radial balayage for the full modular kernel

Date: 2026-10-21. Status: exact identities for changing the radial support of the root measure. Interior balayage preserves the complete stationary reward and every exterior primary angular increment. Its effect on an interior primary circle is an explicit Green function difference, which has no universal favorable sign. Consequently the identity does not establish a new spectral bound or reduce the physical optimization to one circle.

The present upper bound remains the one in [full-modular-equilibrium.md](full-modular-equilibrium.md). The point of this note is to expose the missing condition in a proposed radial reduction while retaining the entire modular root map.

## Univalent cusp disk

Write
\[
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n,
\qquad
F(q,w)=1-\sum_{k,l\ge1}c_{k+l-1}q^kw^l.
\tag{1}
\]
The exact factorization is
\[
j(q)-j(w)=\frac{w-q}{qw}F(q,w).
\tag{2}
\]
All the statements below hold in the fixed disk
\[
|q|,|w|\le r_*:=\frac1{2000}.
\tag{3}
\]

For completeness, a coarse analytic bound proves that this disk is univalent without numerical sampling. On \(|q|=r=1/100\),
\[
\sum_{n\ge1}\sigma_3(n)r^n
\le \frac{r(1+4r+r^2)}{(1-r)^5}<\frac1{80},
\]
so \(|E_4(q)|<4\). Also
\[
\log\prod_{n\ge1}(1-r^n)^{-24}
\le\frac{24r}{(1-r)^2}<\frac14.
\]
Using \(e^x\le(1-x)^{-1}\) for \(0\le x<1\), the identity \(qj(q)=E_4(q)^3\prod_{n\ge1}(1-q^n)^{-24}\) gives
\[
|qj(q)|<\frac{256}{3}<100.
\]
Cauchy's coefficient bound therefore yields
\[
|c_n|\le100\,100^{n+1}\qquad(n\ge1).
\tag{4}
\]
It follows that
\[
|1-F(q,w)|
\le\sum_{n\ge1}n|c_n|r_*^{n+1}
\le100\frac{(100r_*)^2}{(1-100r_*)^2}
=\frac{100}{361}<1.
\tag{5}
\]
Thus \(F\) has an analytic logarithm on the product disk. Equation (2) proves injectivity of \(j\), with its simple pole at zero understood as the value infinity on the sphere. In particular no additional modular preimage occurs within (3).

## Interior sweep

Fix
\[
0<|w|<p<t<r_*.
\tag{6}
\]
The positive harmonic measure of \(w\) on the circle \(|\zeta|=p\) is
\[
d\omega_{p,w}(\theta)=
\frac{p^2-|w|^2}{|pe^{i\theta}-w|^2}
\frac{d\theta}{2\pi}.
\tag{7}
\]
It has mass one. Replacing \(\delta_w\) by this measure is the interior balayage considered here. Applying the same operation to \(\delta_{\bar w}\) preserves conjugation symmetry and positivity.

At the fixed vacuum nome \(t\), the exact stationary reward per conjugate root pair is
\[
h_t(w)=
-\operatorname{Re}\frac{2t j'(t)}{j(w)-j(t)}-\kappa.
\tag{8}
\]
This is the quantity denoted \(\kappa f_v(j(w))\) in [half-angle.md](half-angle.md). The reciprocal in (8) is holomorphic throughout \(|w|<t\), including zero. Hence
\[
h_t(w)=\int_{-\pi}^{\pi}
h_t(pe^{i\theta})\,d\omega_{p,w}(\theta).
\tag{9}
\]
No conformal approximation or omission of the \(H_t-1\) correction is involved.

For a primary nome radius \(q>0\), define the single-root angular increment
\[
K_q(w,\phi)=
\log|j(qe^{i\phi})-j(w)|
-\log|j(q)-j(w)|.
\tag{10}
\]
A conjugate pair contributes \(K_q(w,\phi)+K_q(\bar w,\phi)\). By (2),
\[
\begin{aligned}
K_q(w,\phi)
={}&\log|qe^{i\phi}-w|-\log|q-w|\\
&+\operatorname{Re}\{\log F(qe^{i\phi},w)-\log F(q,w)\}.
\end{aligned}
\tag{11}
\]
The apparent singularity at \(w=0\) has canceled. If \(p<q\le r_*\), (11) is harmonic in \(w\) on a neighborhood of \(|w|\le p\). Therefore
\[
\int K_q(pe^{i\theta},\phi)\,d\omega_{p,w}(\theta)
=K_q(w,\phi)
\qquad(p<q\le r_*).
\tag{12}
\]
The same identity holds at \(q=p\) in the integrable boundary sense. Thus balayage preserves the entire angular kernel on every exterior primary circle, not only on the stationary circle \(q=t\).

The remaining root-independent factors in the complete primary phase depend on the root measure through its mass. Since that mass is preserved, (12) also preserves the complete primary angular phase on this exterior radial range.

## Interior Green defect

For \(q<p\), introduce the disk Green function
\[
G_p(z,w)=
\log\left|\frac{p^2-z\bar w}{p(z-w)}\right|,
\qquad |z|,|w|<p.
\tag{13}
\]
Its boundary value is zero, and it is positive in the disk. The Poisson extension of \(\log|z-pe^{i\theta}|\), considered as boundary data in \(w\), equals
\[
\log\left|\frac{p^2-z\bar w}{p}\right|.
\]
Subtracting the original logarithmic potential gives exactly \(G_p(z,w)\). The analytic root-map term in (11) is harmonic and is still preserved. Consequently
\[
\boxed{\;
\int K_q(pe^{i\theta},\phi)\,d\omega_{p,w}(\theta)
-K_q(w,\phi)
=G_p(qe^{i\phi},w)-G_p(q,w).
\;}
\tag{14}
\]
For a conjugate pair, add the same identity with \(w\) replaced by \(\bar w\). This formula retains every root-map harmonic. The only obstruction to extending (12) inward is the elementary Green kernel (13).

Positivity of \(G_p\) does not give a sign for the difference in (14). For example, take a nonreal \(w=q e^{i\theta_0}\), with \(q<p\) and \(0<\theta_0<\pi/2\). As \(\phi\to\theta_0\), the first Green term tends to \(+\infty\), while \(G_p(q,w)\) stays finite. The original root has a logarithmic zero at this angle and its balayage does not. Thus this radial move can increase the interior angular phase by an arbitrarily large amount. Nearby noncoincident angles give the same conclusion with finite values. For the same conjugate pair at \(\phi=\pi\), both Green values are smaller than at \(\phi=0\), so the paired defect is strictly negative there.

This is a counterexample to universal pointwise domination by interior balayage. It is not a counterexample to a possible global dual theorem, nor does it establish a profitable radial perturbation of the current equilibrium.

## Dual use and boundary limit

For any fixed \(p<t\), (9) and (12) give an exact reduction of root pricing for kernels taken only on \(q\ge p\). More precisely, suppose a linear price is built from the mass, \(h_t\), and a finite signed pairing of the increments \(K_q\) on such exterior circles. Assume its pairings exist so that Fubini applies. The price of an interior root is then the Poisson average of its boundary price on \(|w|=p\). A nonnegative boundary slack therefore extends to every interior root.

This observation does not control a price which also uses the unresolved interior radial constraints (14). Nor can one simply set \(p=t\) in an ordinary bounded harmonic extension argument for (8). The stationary kernel has a boundary pole at \(w=t\). To display its contribution, put
\[
H_t(z)=\frac{1+z}{1-z}
+\frac{2tj'(t)}{j(tz)-j(t)}.
\tag{15}
\]
The apparent singularity at \(z=1\) is removable, and \(H_t\) is analytic on a neighborhood of the closed unit disk when \(t<r_*\). For \(0<\rho<1\),
\[
h_t(\rho t e^{i\theta})
=P_\rho(\theta)-\operatorname{Re}H_t(\rho e^{i\theta})-\kappa,
\tag{16}
\]
where \(P_\rho=(1-\rho^2)/|1-\rho e^{i\theta}|^2\). For a continuous density \(g\) on the circle,
\[
\begin{aligned}
\lim_{\rho\uparrow1}\int h_t(\rho te^{i\theta})g(\theta)\,d\theta
={}&2\pi g(0)\\
&-\int[\operatorname{Re}H_t(e^{i\theta})+\kappa]g(\theta)\,d\theta.
\end{aligned}
\tag{17}
\]
The term \(2\pi g(0)\) is lost if one replaces the interior limit by the pointwise boundary value before integration. For the full even root measure, the physical stationary reward is half of (17), consistently with the mass convention \(2N\) for that measure.

Finally, (7) generally has support on the entire circle. It may leave a smaller chosen dictionary such as roots with nonnegative real \(j\)-coordinate, and it is not itself a finite family with a fixed positive minimum root width. Any use in a physical multiplier construction must address the endpoint cut and finite positive approximation as well as (14). The identities above are exact at the measure level; they do not supply those additional sign conditions.

The companion [exterior-balayage.md](exterior-balayage.md) gives the complementary exterior-root sweep, the jump between the two stationary limits, and the exact exterior inversion remainder for a reference-circle dual price.

The new [full-modular-adjoint.md](full-modular-adjoint.md) constructs a positive price and proves the resulting necessary inequality for every nonreal root in the cusp disk. That dual statement does not require a favorable pointwise sign for either balayage defect, and does not by itself establish a matching physical optimum.
