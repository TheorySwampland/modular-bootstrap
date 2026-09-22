# A growing angular family after weighted thermal matching

Date: 2026-09-23. The weighted interpolation bound transfers the actual-source degree-\(\lfloor0.72a\rfloor\) construction to any integer-sized family \(R(a)\ge1\) satisfying \(R(a)^2\log a=o(a)\) of raised-order angular equations. In particular \(R(a)=\lfloor\sqrt a/\log a\rfloor\) is allowed. The combined relative reserve-cost rate remains strictly below \(-1/20\). This note combines the uniform residual estimate in [weighted thermal dual](weighted-thermal-dual.md) with the signed matrix argument in [weighted angular matrix](weighted-angular-matrix.md), while proving the extended growth regime and checking the changed degree and source target explicitly.

The angular correction has zero complete energy pushforward and no scalar component. It therefore preserves the already imposed fixed thermal equation, every other defined energy-only pairing, every ordinary row moment through degree L and \(g_C\). The angular windows change with \(a\); no cancellation of every fixed-order angular window, full inverse-energy bound, or spectral-feasibility conclusion is asserted.

## Actual profile and growing row

Use the benchmark and actual source of weighted thermal dual. In particular
\[
\kappa=\frac1{10},\quad C=\frac a4,\quad
\theta=\frac{18}{25},\quad L=\lfloor\theta a\rfloor,\quad N=L+1,
\]
\[
\alpha=\frac{2001}{10000},\quad v_+=\frac{2499}{10000},\quad
m=\frac{\alpha+v_+}{2}=\frac9{40},\quad
I=(l,u)=(\alpha a,v_+a),\quad d=u-l,\quad
K=N+1,\quad
\sigma=\frac{4\pi}{\sqrt{v_+}+\sqrt\alpha}.
\tag{1}
\]
Let \(r_a\) be any attained reserve-weighted ordinary-plus-\(g_C\) profile from [weighted rank cost](weighted-rank-cost.md) at degree L. Let \(t_a^{\rm th}\) be the scalar thermal augmentation of weighted thermal dual, write \(U_J(E)=\mathbf1_{\Omega_C}(E,J)v_{32,C}(E)\) for its fixed thermal test, and set
\[
f_a=n_a+r_a+t_a^{\rm th}.
\]
Thus the actual \(f_a\) satisfies all ordinary degree-L equations, the scalar rank equation and the fixed order-32 thermal equation, and
\[
\limsup a^{-1}\log\|(r_a+t_a^{\rm th})/H_a\|_\infty<-\frac1{20}.
\tag{2}
\]
Its nonzero-spin part is the new saturated optimizer, not a Legendre density.

Let \(R=R(a)\) be any integer-valued function satisfying
\[
R\ge1,\qquad R^2\log a=o(a),\qquad \nu=64+8R,\qquad
v=v_{\nu,C},
\]
\[
\Psi_{\nu,J}=J^4v^{(4)}+6EJ^2v^{(3)}+9J^2v'',\qquad
\mathsf D_J=\frac14-E\partial_E+(J^2-E^2)\partial_E^2,
\]
\[
W_{r,J}=\mathsf D_J^r\Psi_{\nu,J},\qquad
U_r=\mathbf1_{\Omega_C}W_r,\qquad
d_r=\langle U_r,f_a\rangle,\quad 0\le r<R.
\tag{3}
\]
All scalar components vanish, so \(d_r=\langle U_r,n_a+r_a\rangle\) exactly. The global closure argument in weighted angular matrix, equation (29), applies at the stated growing \(\nu\) and establishes the global modular-null identity for \(W_r\). Their restrictions \(U_r\) are legitimate compact Hilbert tests; the restriction itself is not asserted to remain globally null. The derivative order is at most \(2R+4<\nu\), so no compact-seed cutoff distribution occurs in the formulas below. This is the raised-order family, not an unrestricted tower at fixed \(\nu=64\).

The cited matrix theorem states its completed bound for \(R=\lfloor a^{1/4}\rfloor\). The broader quantifier in (3) is proved here from its uniform ingredients, not inferred from that narrower statement. The required consequences are
\[
\frac{R^2}{a}\longrightarrow0,\qquad
\frac Ra\longrightarrow0,\qquad
R\log a=o(a),\qquad R^2\log a=o(a).
\]
For example \(R\le\sqrt a/\log a\) gives \(R^2\log a/a\le1/\log a\). No monotonicity or divergence of R is needed. Constants in the estimates below are independent of the chosen function R; their eventual onset can depend on it. The global closure is applied separately at each fixed a and finite R, so no uniform approximation onset or exchange of a growing family with a closure limit is required.

## Uniform continuation and source bound

We record the uniform bounds that permit the transfer. They follow from exact identities rather than a fixed-order asymptotic with a changing constant. Write
\[
\chi=\frac{4071}{10000},\quad
B_6=\pi(\sqrt\chi-1),\quad
S_0=\frac{4\pi}{\sqrt{10}},\quad
S=S_0+\pi(\sqrt{3/5}-1).
\]
The angular recurrence in weighted angular matrix, equations (8)–(8a), has the form
\[
W_{r,J}=\sum_{p,t}c^{(r)}_{p,t}J^{2p}E^t
v^{(t+2p)},\qquad
\sum_{p,t}|c^{(r)}_{p,t}|
\le16\,18^r(r!)^2,
\]
\[
t+2p\le2r+4.
\tag{4}
\]
Let \(\widetilde W_{r,J}\) be its entire continuation from \(E<C\).

For \(X=1-4E/a\), exact differentiation shifts the nonnegative P and Q orders by one and introduces a factor \(-2\pi\). Every order required here is at most \(\nu+2R+6=O(R)\), and no P index becomes negative because the derivative order is less than \(\nu\). On the row ellipse of parameter 6, \(|X|\le\chi\) and \(|E|<a/3\). The positive entire series imply
\[
|P_\ell(X)|\le\chi^{\ell/2}e^{\pi a\sqrt\chi},\qquad
|Q_\ell(X)|\le\chi^{-\ell/2}e^{\pi a\sqrt\chi}.
\]
The exact positive normalizer formula in weighted angular matrix, equations (32)–(33), gives
\[
d_\ell(\pi a)=
\frac{(\ell+1/2)e^{\pi a}}{\sqrt{2\pi}(\pi a)^{3/2}}
\left[1+O\left(\frac{(\ell+1)^2}{a}\right)\right]
\]
for \(\ell=\nu,\nu+1\), uniformly because \(\nu+1\le73R\) and \(R^2/a\to0\). Its lower bracket is eventually positive, so no subtraction of separate approximate Bessel values is used.

Combining these facts with (4), physical \(|J|\le a/10\), and powers of E yields a constant \(C_1\), independent of \(a,r,J\), such that
\[
\boxed{
\max_{\substack{r<R,\ |J|\le a/10\\\text{row ellipse }6}}
|\widetilde W_{r,J}|
\le e^{B_6a+C_1R\log a}.
}
\tag{5}
\]
Every factorial, coefficient, order shift and polynomial factor is absorbed by \(C_1R\log a\), which is \(o(a)\).

Above C, the difference between the physical window and its entire continuation consists only of the compact P terms. On the shaped shells \(-99/2500\le X<0\); the identity
\[
P_\ell(X)=(-1)^\ell(-X)^{\ell/2}J_\ell(\pi a\sqrt{-X})
\]
and \(|J_\ell|\le1\) give, with the same uniform normalization and coefficient estimates,
\[
\boxed{
\max_{\substack{r<R,\ |J|\le a/10\\E\in I_J,\ E>C}}
|W_{r,J}-\widetilde W_{r,J}|
\le e^{-\pi a+C_1R\log a}.
}
\tag{6}
\]
The restriction \(2R+4<\nu\) ensures these are ordinary functions across the cutoff, with no omitted distributional term.

On the actual source, \(X\in[3/5,1]\), and the same positive-series argument gives
\[
|W_{r,J}(E)|\le
e^{C_1R\log a}
e^{\pi a(\sqrt{1-4E/a}-1)}.
\]
The full actual vacuum obeys \(|n_{a,J}(E)|\le1100aE e^{4\pi\sqrt{aE}}\). The combined exponent increases up to \(E/a=1/10\), since
\[
\frac{d}{dx}\left[4\pi\sqrt x+\pi(\sqrt{1-4x}-1)\right]
=2\pi\left(\frac1{\sqrt x}-\frac1{\sqrt{1-4x}}\right)>0
\]
there. On each row \(\int_{|J|}^{a/10}E\,d\omega_J\le a/10\); the scalar source factor E would cancel its reference denominator, and in this family the scalar test is zero anyway. The finite row count contributes only a polynomial factor. Enlarging \(C_1\) therefore gives
\[
\boxed{
\max_{r<R}|\langle U_r,n_a\rangle|
\le e^{Sa+C_1R\log a}.
}
\tag{7}
\]
This absolute bound includes the full arithmetic source remainder and uses no eventual sign or leading asymptotic constant.

## Transfer to the unknown weighted optimizer

Use the finite weighted interpolation polynomial of weighted thermal dual, equations (5)–(9), with the present N and \(A=as_*\). Here \(s_*,A_*,R_0\) and \(b_\theta=\theta\log R_0-\Delta_*^{\rm wt}\) have exactly the definitions in that note. Its real roots and ellipse bounds hold for every \(a\ge100\), independently of the interpolated function.

For each \(r,J\), interpolate the entire \(\widetilde W_{r,J}\) in the physical row coordinate by a polynomial \(p_{r,J}\) of degree \(N-1=L\). Exact ordinary matching gives
\[
\begin{aligned}
d_r={}&\langle U_r,n_a\rangle
-\sum_J\int p_{r,J}n_{a,J}\,d\omega_J\\
&+\sum_J\int_{I_J}(\widetilde W_{r,J}-p_{r,J})r_{a,J}\,d\omega_J\\
&+\sum_J\int_{I_J\cap\{E>C\}}
(W_{r,J}-\widetilde W_{r,J})r_{a,J}\,d\omega_J.
\end{aligned}
\tag{8}
\]
Every sum here ranges over the actual source rows \(|J|\le a/10\). This is an identity for the new weighted optimizer; it is not the old Legendre source-projection identity.

Insert (5) in the exterior interpolation and reserve-weighted shell-error estimates of weighted thermal dual, equations (14)–(15), and insert (6) in its cutoff estimate (16). The same finite constants apply before replacing the displayed uniform bounds by exponents. Together with (7), this gives
\[
\max_{r<R}|d_r|
\le\exp\{a\max(S,T_{\rm src},T_{\rm sh},T_{\rm cut})
+C_2R\log a\},
\]
\[
T_{\rm src}=S_0+B_6+\theta\log(R_0/6)
+s_*(R_0^{-1}+1/6),\quad
T_{\rm sh}=T_{\rm src}+6-A_*,\quad
T_{\rm cut}=b_\theta+\pi.
\tag{9}
\]
All constants are uniform in the growing row index. The exact rational certificate already proved in that note implies
\[
\boxed{
\max_{r<R}|d_r|
\le e^{\mathcal E a+C_2R\log a},\qquad
\mathcal E=\frac{174761179}{51975000},
}
\tag{10}
\]
eventually in a. In particular the target normalization uses \(\mathcal E\), not the smaller source rate S. No uncomputed residual is assumed to be source-sized.

## The balanced matrix at degree \(0.72a\)

Define the common positive weight and ordinary density
\[
\mathcal W(E)=e^{\sigma(E-l)}[(E-l)(u-E)]^K,\qquad
Z=d^KK!,\qquad
h_a(E)=Z^{-1}\partial_E^N\mathcal W(E)\,\mathbf1_I(E).
\tag{11}
\]
There is no scalar square-root subtraction in this density: the new output has no scalar component, so g is preserved automatically. Endpoint vanishing makes \(h_a\) annihilate every ordinary polynomial through degree L.

Take \(M=R+2\), \(J_*=M\), and the spin pairs \(j_i=i\), \(1\le i\le M\). For coefficients \(c_i\), let
\[
q_{a,\pm i}(E)=\frac{c_i}{2}\sqrt{E^2-i^2}\,h_a(E),
\qquad q_{a,J}=0\quad\text{otherwise}.
\tag{12}
\]
The support condition \(J_*^2<a^2/12500\) holds eventually, so this common interval lies in the protected shaped shell for every selected spin. It need not be contained in each original interval \(I_J\); it is an additional allowed output interval.

Put \(x_i=(i/M)^2\) and \(\mu_p=\sum_i c_i x_i^p\). Impose \(\mu_0=\mu_1=0\), and solve the exact triangular angular system from weighted angular matrix, equations (19)–(21):
\[
T(\mu_2,\ldots,\mu_{R+1})^{\mathsf T}=-d,\qquad
T_{r,q}=J_*^{2(q+2)}\int_I F_{r,q+2}(E)h_a(E)\,dE
\quad(q\le r).
\tag{13}
\]
Here the \(F_{r,p}\) are the exact signed coefficients of (4). The subsequent Vandermonde solve recovers all \(c_i\). Every product-rule term remains present.

For clarity, all matrix estimates survive both the change from \(\theta=7/10\) to \(18/25\) and the extended regime (3). The largest derivative ratio is \((N+2R+4)/a=\theta+o(1)\); it and the smallest one eventually lie in \([2/3,3/4]\). Since \(\nu/a\to0\), every high derivative index \(k\ge N+2\) also satisfies \(k>\nu+1\) eventually, as required for the exact four-Q identity. In the shifted-Q formula, every order shift has modulus at most \(\nu+2\le74R\). Taylor expansion of the compact-range large-order phase therefore has relative error \(O(R^2/a)=o(1)\), including for bounded or nonmonotone R. The large Debye order is \(N+O(R)\), which is proportional to a, rather than the possibly bounded window order \(\nu\). The ratio of the four unsigned adjacent terms to their positive sum is at most 35 uniformly for \(\nu\ge64\) and \(5/4\le q\le3\). Thus adjacent cancellation does not magnify this error by an R-dependent exponential. The resulting comparison between the growing derivatives and the fixed reference is bounded above and below by \(e^{\pm C_3R}\), uniformly in E and the matrix indices. Relative to
\[
\mathcal I_a=\frac1Z\int_I\mathcal W(E)S_{64,N}(E)\,dE>0,
\qquad S_{64,N}=(-1)^Nv_{64,C}^{(N)},
\]
every matrix entry and reciprocal diagonal entry of \(T/\mathcal I_a\) is bounded by \(e^{C_3'R\log a}\), and the pivots are positive. The coefficient recurrence and product rule still satisfy \(E+N<2a\). Powers of \(J_*=R+2\) and the factorial coefficient bound in (4) have the same \(e^{O(R\log a)}\) bound because \(R<a\) eventually. Dividing by the diagonal bounds the strictly lower triangular part by \(R e^{2C_3'R\log a}\) in infinity norm. Summing its first R powers consequently gives
\[
\boxed{\|(T/\mathcal I_a)^{-1}\|_{\infty\to\infty}
\le e^{C_4R^2\log a}.}
\tag{14}
\]
Thus (10) yields
\[
\|T^{-1}d\|_\infty
\le\mathcal I_a^{-1}
\exp\{\mathcal E a+C_5R^2\log a\}.
\]
This controls arbitrary signed target vectors. A collection of diagonal lower bounds alone would not suffice.

This argument needs no stronger condition such as \(R^3/a=o(1)\): it uses eventual uniform two-sided entry bounds, followed by the exact finite triangular inverse estimate, rather than a first-order perturbative expansion of the full inverse. The logarithmic loss in (14) is precisely why (3) includes \(\log a\).

## Capacity and exact simultaneous cancellation

The finite Rodrigues bound for (11), including its physical scalar numerator factor, is
\[
P_a:=\left\|\frac{E h_a}{H_{a,0}}\right\|_\infty
\le
\frac{u(63a/50)^{10}}{\epsilon_0}\frac{d}{2K}
\exp\left\{-4\pi\sqrt\alpha\,a+\frac{(\sigma d)^2}{8K}\right\}.
\tag{15}
\]
The fixed-order-64 reference \(\mathcal I_a\) has the same midpoint exponential phase as the order-32 reference used in weighted thermal dual. The fixed order changes only its positive smooth amplitude. Its uniform actual four-Q derivative formula, integrated over \(|E-ma|\le1\), therefore proves
\[
\liminf a^{-1}\log(\mathcal I_a/P_a)
\ge\mathcal C_{\rm mid}(18/25)>
\frac{107506447}{31500000}.
\tag{16}
\]
The displayed \(\mathcal C_{\rm mid}\) is precisely equation (20) of weighted thermal dual. Formula (15) has only a different polynomial prefactor from its two-order scalar correction. The strictly positive adjacent amplitude, uniform derivative range and fixed-width integral justify (16); no fixed-order formula is applied to the growing \(\nu\) entries of T.

The spin Vandermonde and reserve comparisons in weighted angular matrix give
\[
\left\|\frac{q_a}{H_a}\right\|_\infty
\le\frac12 P_a
\exp\{20M^2/a+M\log(2e^2)\}\|T^{-1}d\|_\infty.
\tag{17}
\]
For \(R\ge1\), \(M=R+2\le3R\), so \(M^2/a=o(1)\), the physical support condition holds eventually, and \(M\log(2e^2)=o(a)\). Together with \(R^2\log a=o(a)\), equations (14)–(17) and the exact rational gap imply
\[
\boxed{
\limsup a^{-1}\log\|q_a/H_a\|_\infty
\le\mathcal E-\mathcal C_{\rm mid}(18/25)
<-\frac{7498453}{148500000}<-\frac1{20}.
}
\tag{18}
\]

By construction \(\langle U_r,f_a+q_a\rangle=0\) for \(0\le r<R\). Each selected spin row separately retains all ordinary degree-L moments. Also
\[
\sum_J q_{a,J}(E)d\omega_J(E)
=h_a(E)\sum_i c_i\,dE=0
\]
because \(\mu_0=0\). Hence every defined energy-only pairing is unchanged, including the fixed order-32 thermal equation. The absence of a scalar component preserves \(g_C\). The output is even, Hilbert at every applicable scale, and has no endpoint atoms. Combining (2) and (18) proves
\[
\boxed{
\begin{gathered}
\int E^k(n_a+r_a+t_a^{\rm th}+q_a)_J\,d\omega_J=0
\quad(0\le k\le L),\\
\langle g_C,n_a+r_a+t_a^{\rm th}+q_a\rangle=0,\qquad
\langle U,n_a+r_a+t_a^{\rm th}+q_a\rangle=0,\\
\langle U_r,n_a+r_a+t_a^{\rm th}+q_a\rangle=0
\quad(0\le r<R(a)),\\
\limsup a^{-1}\log
\|(r_a+t_a^{\rm th}+q_a)/H_a\|_\infty<-\frac1{20}.
\end{gathered}
}
\tag{19}
\]

The solved coefficients are specified by the actual source target and the exact finite matrices; they have not been enumerated numerically. All statements are eventual in a for each chosen integer-valued function R obeying (3). The result does not inherit the old fixed-order-64 angular cancellation, which was proved for a different baseline. It also does not bound the full inverse energy, the threshold response, or the spatial field. The matched family has precisely the order and index set in (3), including when \(R=\lfloor\sqrt a/\log a\rfloor\).

## Review

The matrix theorem was independently reviewed and frozen before this transfer. Two independent researchers then read the present equations (1)–(19) in full, and the root reviewer performed a separate full read. All three reviews passed without mathematical corrections. A further independent component audit checked the changed-degree matrix, reference capacity and exact preservation properties.

The reviews checked the growing-order normalizer, entire and cutoff bounds, the actual weighted source decomposition, scalar invisibility, the signed target normalization, the common density \(p_N/Z\), physical support and row factors, the raised-family index set, and the strict rate gap. Small clarifications bound the ordinary degree, distinguish a global null row from its compact restriction, and define the midpoint and fixed thermal test locally. The unchanged inherited rational certificate and transferred gap were replayed successfully. The final local links, equation sequence, control-character and whitespace checks passed.

Those full reviews covered the initial \(R=\lfloor a^{1/4}\rfloor\) version. The extension to every \(R^2\log a=o(a)\) subsequently passed two independent quantifier audits, an independent full regression of the revised text, an additional written component audit, and the root's complete reread. They checked sequence-independent constants, bounded and nonmonotone R, \(k>\nu+1\), the bounded adjacent-cancellation ratio, the exact triangular inverse without an \(R^3/a\) premise, physical support, and the separation of fixed-scale closure from the growth limit. No additional proof correction was required.

The final link, equation-sequence, control-character, whitespace and exact transferred-gap checks passed. No source approximation, quadrature, parameter scan, matrix evaluation or inverse-energy computation was performed.
