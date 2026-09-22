# Direct field of the weighted row profile

Date: 2026-09-23. The new weighted ordinary-plus-square-root profile, at degree \(L=\lfloor18a/25\rfloor\), has a complete shaped-band direct-field upper rate below \(266777719/51975000<5.15\). After its one-window scalar thermal correction, the upper rate is below \(4847/900<5.39\). These estimates include the actual source, every input and output spin, and the entire arithmetic kernel series. No finite field center is substituted from a previous profile.

Both rates remain above \(\pi\). Consequently this estimate does not close the existing resolvent route to the sufficient remote energy budget. The limitation is identified below as a limitation of the displayed absolute-term certificate, not a lower bound for the actual field or an obstruction to every contour argument.

## Profile and exact kernel cancellation

Use the actual continuous vacuum deletion and reserve from [weighted row cost](weighted-row-cost.md), with

\[
\kappa=\frac1{10},\quad b=\kappa a,\quad C=\frac a4,\quad
\alpha=\frac{2001}{10000},\quad v=\frac{2499}{10000},
\quad m=\frac9{40},\quad h=\frac{249}{10000},
\]
\[
a\ge100,\qquad \theta=\frac{18}{25},\quad
L=\lfloor\theta a\rfloor,\quad N=L+1.
\tag{1}
\]

For each input spin \(|J|\le b\), put \(j=J/a\) and

\[
I_J=(a\alpha_j,av_j),\qquad
\alpha_j=\alpha+\frac54j^2,\quad v_j=v+j^2,
\quad m_j=m+\frac98j^2,\quad h_j=h-\frac18j^2.
\]

The physical measures are \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\) for nonzero J. Let \(n=-\mathbf1_{0<E\le b}q_a^{\rm vac}\). Suppose r is any ordinary, Hilbert output supported on these row intervals, zero on other rows, such that

\[
\int E^k(n+r)_J\,d\omega_J=0\quad(0\le k\le L),
\qquad \langle g_C,n+r\rangle=0,
\qquad |r|\le B_a H_a.
\tag{2}
\]

The scalar constant equation is a finite ordinary-mass equation, not a Hilbert test at zero. The scalar square-root row is \(g_C(E,J)=\mathbf1_{J=0}\sqrt E\). We consider two choices of r:

* The attained weighted output in [weighted rank cost](weighted-rank-cost.md), with \(B_a=\mathcal B^+_{a,L}\).
* That output plus the scalar correction in [weighted thermal dual](weighted-thermal-dual.md), with \(B_a=\widehat B_a:=\mathcal B^+_{a,L}+|\mathfrak d_a|K_a^{\rm pr}/B_a^{\rm pr}\), at scales where the proved probe pairing \(B_a^{\rm pr}\) is positive.

The second correction stays inside the scalar interval \(I_0\), preserves (2), and adds the single common all-spin thermal equation. Angular corrections are not included here.

Set \(f=n+r\). The canonical kernel, recorded in [row kernel residual](row-kernel-residual.md), (3), is

\[
R=Q+12g_C\otimes g_C,\qquad
Q_{sJ}(e,E)=2\mathbf1_{sJ\ne0}Z_{s,J}(1/2)+K_{sJ}(e,E),
\]
\[
K_{sJ}(e,E)=2\sum_{q\ge1}\frac{S(s,J;q)}q
\left[
\cos\frac{2\pi\sqrt{(e+s)(E+J)}}q
\cos\frac{2\pi\sqrt{(e-s)(E-J)}}q-1
\right].
\tag{3}
\]

The input row masses in (2) remove the continued central term exactly. The g equation removes the scalar rank term exactly. Thus

\[
R_Cf=K_Cf.
\tag{4}
\]

An estimate proportional to e below applies to this remaining intact-bracket kernel and hence to the direct field (4). It is not an estimate for the uncanceled rank kernel \(12\sqrt{eE}\). No such cancellations are asserted for \(P_C^{-1}f\).

## Uniform kernel ellipse

Write \(E=a(m_j+h_jt)\). On the parameter-six ellipse let

\[
t=A_6\cos u+iB_6\sin u,\qquad
A_6=\frac{37}{12},\quad B_6=\frac{35}{12}.
\]

For either choice of sign, the normalized argument \(E/a\pm j\) has center \(p=m_j\pm j\) and half-width \(h_j\). Uniformly,

\[
p\ge p_0:=\frac{109}{800},\quad 0<h_j\le h,
\qquad |E/a\pm j|
\le\frac{189}{800}+hA_6+\frac1{10}<\frac{21}{50}.
\tag{5}
\]

Here the lower center occurs at \(|j|=1/10\), because \(m+9j^2/8-|j|\) decreases on that interval. All these ellipses lie in the right half-plane.

For completeness, if \(p>h_1>0\), put \(d_0=p-\sqrt{p^2-h_1^2}\). Direct maximization on the ellipse gives

\[
\max_u\left|\operatorname{Im}\sqrt{p+h_1(A_6\cos u+iB_6\sin u)}\right|
=\frac{B_6h_1}{\sqrt{2(p+\sqrt{p^2-h_1^2})}},
\tag{6}
\]

provided \(A_6h_1/(p+\sqrt{p^2-h_1^2})\le1\). One way to verify this is to set \(D=B_6^2d_0/2\). The inequality \(|\operatorname{Im}\sqrt z|^2\le D\) is equivalent to \((\operatorname{Im}z)^2\le4D(\operatorname{Re}z+D)\). The difference is a nonnegative quadratic in \(\cos u\), with its zero at \(-A_6d_0/h_1\); the displayed condition places that point in \([-1,1]\).

In the present range,

\[
p_0^2-h^2>(13/100)^2,\quad
2(p_0+13/100)>(18/25)^2,
\quad A_6h<p_0+13/100.
\]

Consequently (6) is applicable and its right side is smaller than \(B_6h/(18/25)\).

For a physical output \(z=(e,s)\in\Omega_C\), shaped geometry gives
\(\sqrt{e+s}+\sqrt{e-s}\le2\sqrt C=\sqrt a\). The sum of the absolute values of the imaginary parts of the two cosine arguments in (3) is therefore at most \(\mu_6a/q\), where

\[
\mu_6=\frac{2\pi B_6h}{18/25}
<\frac{913}{1440}<\delta_6:=\frac{16}{25}.
\tag{7}
\]

The output spin s is unrestricted within \(\Omega_C\); it need not be a source spin.

Use \(|\cos z-1|\le|z|^2e^{|\operatorname{Im}z|}/2\), \(|\cos z|\le e^{|\operatorname{Im}z|}\), and the intact product bracket. Its modulus on the ellipse is at most

\[
\frac{4\pi^2e(21a/50)}{q^2}e^{\mu_6a/q}.
\]

Since \(|S(s,J;q)|\le q\) and \(\sum q^{-2}=\pi^2/6\), the full series converges normally there and obeys

\[
\boxed{
\sup_{t\in\mathcal E_6}|K_{sJ}(e,a(m_j+h_jt))|
\le e\,\mathfrak M_a,\qquad
\mathfrak M_a=\frac{4\pi^4}{3}\frac{21a}{50}e^{\delta_6a}.
}
\tag{8}
\]

On the real physical source one also has

\[
|K_{sJ}(e,E)|\le C_0eE\le C_0eb,
\qquad C_0=\frac{8\pi^4}{3}.
\tag{9}
\]

Every estimate retains e at the scalar output origin. The complex kernel is analytic in its input energy because the cosines use their entire even series, and the bracket sum converges normally.

## A finite bound for the actual direct field

Keep the common weighted chord parameters from the two cost theorems:

\[
c_*=\frac{1249}{5000},\quad
A_*=2\pi(\sqrt\alpha+\sqrt{c_*}),\quad
s_*=2\pi(\sqrt{c_*}-\sqrt\alpha)<\frac13,\quad A=as_*,
\]
\[
R_0=\frac{1250+\sqrt{1500499}}{249},\quad
S_0=\frac{4\pi}{\sqrt{10}},\quad
\Delta_*=A_*-S_0-s_*/R_0.
\tag{10}
\]

Apply the weighted interpolation polynomial in [weighted thermal dual](weighted-thermal-dual.md), (5)–(9), to the input-energy kernel in (8), separately for each row and fixed output z. Denote its degree-\(N-1=L\) interpolant by \(p_{z,J}(E)\). Its nodes lie inside the physical shell, while every source coordinate lies outside the ellipse. The source interpolation formula used here is the exterior contour formula, not an infinite series evaluated beyond its convergence ellipse.

Exact moment matching gives

\[
(R_Cf)(z)=
\sum_J\int K_{sJ}(e,E)n_J(E)d\omega_J
-\sum_J\int p_{z,J}(E)n_J(E)d\omega_J
+\sum_J\int_{I_J}[K_{sJ}(e,E)-p_{z,J}(E)]r_J(E)d\omega_J.
\tag{11}
\]

There is no physical-window cutoff defect in (11): the kernel itself is entire in the input energy. Some row shells do cross E=C, and they remain in every integral.

The actual-source total variation satisfies \(T_n\le3300ab^2e^{S_0a}\). Each row shell has reference mass below \(3/10\), and the same companion proof established

\[
H_{a,J}(a(m_j+h_jt))e^{-At}\le\epsilon_0a^{-10}e^{6a}.
\]

Write \(m_a=2\lfloor a/10\rfloor+1\). Applying the two interpolation estimates, the coupled source phase with degree N, and (8)–(9), define

\[
D_n=C_0b\,3300ab^2e^{S_0a},
\]
\[
D_p=3520a^2m_a\mathfrak M_a(R_0/6)^N
\exp\{S_0a+A(1/6+1/R_0)\},
\]
\[
D_r=\frac{24}{5}\epsilon_0m_a a^{-10}B_a
\mathfrak M_a6^{-N}\exp\{6a+A/6\}.
\tag{12}
\]

The source estimate is the actual vacuum bound \(|n_J(E)|\le1100aE e^{2\pi aS(E/a,J/a)}\). Thus the scalar numerator E cancels \(dE/E\) before integration; the scalar source origin is included. The degree-N phase estimate is legitimate because \(N\le a\) for every \(a\ge100\).

The constants in (12) are \(32\cdot110=3520\) for the exterior interpolant, and \(16\cdot(3/10)=24/5\) for the shell remainder. Equation (11) proves the finite, whole-field bound

\[
\boxed{|(R_Cf)_s(e)|\le e(D_n+D_p+D_r),\qquad
\|R_Cf\|_{\mathcal H_C}
\le\sqrt{24}\,C^{3/2}(D_n+D_p+D_r).}
\tag{13}
\]

The norm conversion uses \(\sum_s\int_{\Omega_C}e^2d\omega_s\le24C^3\). It includes every physical output row and is integrable through scalar e=0. The field has not been replaced by a finite-denominator or truncated-source center.

## Certified rates

For the ordinary-plus-g profile, \(\lim a^{-1}\log B_a=b_\theta:=\theta\log R_0-\Delta_*\). Equation (13) gives the upper rate

\[
\max\{S_0,T_p,T_r\},\qquad
T_p=S_0+\delta_6+\theta\log(R_0/6)+s_*(1/R_0+1/6),
\quad T_r=T_p+6-A_*.
\tag{14}
\]

Using the same exact comparisons as the weighted thermal theorem,
\(S_0<4(22/7)(3163/10000)\), \(R_0>99/10\), \(\log(R_0/6)<13/25\), and \(A_*>2(157/50)(9470/10000)\), gives

\[
\boxed{
\limsup a^{-1}\log\|R_C(n+r)\|
<\chi_{\rm base}:=\frac{266777719}{51975000}<\frac{103}{20}.
}
\tag{15}
\]

The profile including the scalar thermal correction instead has \(\limsup a^{-1}\log\widehat B_a<-1/20\). Its source and source-interpolant terms are unchanged. Its shell-remainder rate is less than

\[
6+\delta_6-\frac1{20}-\theta\log6+\frac{s_*}{6}
<6+\frac{16}{25}-\frac1{20}-\frac{18}{25}\frac74+\frac1{18}
=\frac{4847}{900}.
\]

Here \(\log6>7/4\) follows from \(e<11/4\) and \((11/4)^7<6^4\). Both source bounds are smaller. Consequently

\[
\boxed{
\limsup a^{-1}\log\|R_C(n+r+t)\|
<\chi_{\rm thermal}:=\frac{4847}{900}<\frac{539}{100}.
}
\tag{16}
\]

The weaker rate in (16) reflects the available uniform reserve bound on the changed profile; it does not compare the actual two fields or imply the correction increases either field. The direct-field argument uses the ordinary and g equations in (2), together with the new reserve bound. It does not yet extract further cancellation from the added thermal equation itself.

## Norm and the unresolved energy estimate

The input norm is already below the required reference scale. Directly,

\[
\|n\|\le1100\sqrt3\,ab^{3/2}e^{S_0a},\qquad
\|r\|\le\sqrt{3m_a/10}\,B_a\epsilon_0a^{-10}e^{2\pi a}.
\tag{17}
\]

The source bound uses \(\int E^2d\omega\le3b^3\), and the shell bound uses its finite reference mass and shaped reserve upper bound \(H\le\epsilon_0a^{-10}e^{2\pi a}\). It applies also with \(r+t\) and \(\widehat B_a\). Thus both complete numerators have upper norm rate below \(2\pi\), and in the second case below \(2\pi-1/20\).

The resolvent identity and transfer are already proved in [mixed energy transfer](mixed-energy-transfer.md), (9), and [row kernel residual](row-kernel-residual.md), (25)–(26):

\[
Q(f)=\|f\|^2-\langle f,R_Cf\rangle
+\langle R_Cf,P_C^{-1}R_Cf\rangle.
\tag{18}
\]

With a valid finite coercivity constant m, its upper bound is \(\|f\|^2+\|f\|\|R_Cf\|+m^{-1}\|R_Cf\|^2\). With only the sharp asymptotic inverse rate \(m^{-1}=e^{(2\pi+o(1))a}\), norm rate z and direct-field rate d would give root-energy rate at most \(\max\{z,\pi+d\}\). Equations (15)–(16) do not make d smaller than \(\pi\), so this sufficient energy argument remains unresolved. The asymptotic inverse rate is not a finite-scale coercivity certificate.

There is a precise limitation of the certificate just used. It bounds the three actual terms of (11) separately. Its direct-source term in (12) has exponent \(S_0=4\pi/\sqrt{10}>\pi\), independently of the shell ellipse parameter. Changing that parameter while retaining this separate absolute source estimate cannot make this particular rate certificate smaller than \(\pi\). A useful improvement must instead control cancellation between the source and its continued interpolation polynomial, the actual signed source transform, or an appropriately weighted remainder.

This is not a lower bound on \(R_Cf\). Nor does it exclude other ellipse methods that retain those cancellations. The old large-field theorem in [scalar field growth](scalar-field-growth.md) concerns a different explicit profile and does not apply to the new weighted optimizer. The ordinary-polynomial uniform-approximation obstruction in [row kernel residual](row-kernel-residual.md), (19)–(23), likewise has its stated unweighted test-space scope; it is not silently promoted to the augmented or weighted problem here.

The conclusions leave the actual inverse threshold, inverse energy, angular correction and complete spectral feasibility separate. No source integration, optimizer coefficient, finite field value, or large matrix computation is used.

## Exact arithmetic and review

The following checks the new elementary constants and the rate comparisons; it does not replace the analytic kernel and interpolation proofs.

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
p0, h, theta = F(109,800), F(249,10000), F(18,25)
assert p0*p0-h*h > F(13,100)**2
assert 2*(p0+F(13,100)) > F(18,25)**2
assert F(37,12)*h < p0+F(13,100)
assert F(189,800)+h*F(37,12)+F(1,10) < F(21,50)
mu = 2*F(22,7)*F(35,12)*h/F(18,25)
assert mu == F(913,1440) < F(16,25)
assert F(11,4)**7 < 6**4
source = 4*F(22,7)*F(3163,10000)
projection = source+F(16,25)+theta*F(13,25)+F(10,297)+F(1,18)
base = projection+6-2*F(157,50)*F(9470,10000)
corrected = 6+F(16,25)-F(1,20)-theta*F(7,4)+F(1,18)
assert projection == F(6600784,1299375)
assert base == F(266777719,51975000) < F(103,20)
assert corrected == F(4847,900) < F(539,100)
assert source < projection < base < corrected
btheta_upper = (theta*F(2297,1000)-2*F(157,50)*F(9470,10000)
                +source+F(10,297))
assert btheta_upper == -F(14724887,51975000) < -F(1,20)
print('PASS: weighted-profile whole-band direct-field upper rates')
PY
```

An independent reviewer first derived the square-root ellipse maximum and checked its full physical output-spin range and intact-kernel normalization. The same reviewer then read (1)–(18) in full, checked the actual-source interpolation and both profile scopes against their canonical premises, and replayed the embedded rational arithmetic. The review passed without a mathematical correction. It specifically checked the central and rank cancellation, every arithmetic denominator, the output-origin factor, finite source/interpolant/shell constants, both certified rates, and the limited meaning of the source-floor statement. No source integral, optimizer coefficient, or field center was evaluated.

The root reviewer separately read (1)–(18) in full and passed the square-root ellipse quadratic, intact-kernel constants, every source and shell factor, scalar-origin norm conversion, both profile scopes, and the stated method limitation. Canonical promotion changes only local links and this review record; the embedded exact arithmetic was replayed at promotion.
