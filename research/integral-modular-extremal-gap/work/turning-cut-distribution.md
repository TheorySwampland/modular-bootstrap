# Exact distribution of the shifted turning cut

The actual turning-cut term admits a causal distribution formula that includes its finite endpoint poles. Its coefficient has no positive spectral or Padé pole in the cut variable. At the base scale, the coefficient separates into two fixed analytic functions of the distance to the base turning point, multiplied by the actual row Padé polynomials.

The exact Legendre remainder kernel is a positive Laplace mixture. Retaining that kernel shifts only the oscillatory Bessel transform parameter. Therefore the elementary cancellation of the two exponential Bessel factors requires an additional argument for the specified source.

The [entry](../ENTRY.md) was read in full. The source and all denominators remain those of [specified-shifted-source.md](specified-shifted-source.md). This note refines the cut in [finite-shift-pole-reduction.md](finite-shift-pole-reduction.md) and [the complete source ledger](finite-shift-source-ledger.md); it does not change their remaining determinant-pole sum. No full leading-MWK cut bound or actual-candidate obstruction is asserted here.

## Exact jump

Use the base scale \(B=\beta a\), \(\Lambda=4\pi B\), and write
\[
E'=w-\delta,\qquad q=\frac{w/a-c}{d},\qquad r=\frac{\delta}{ad}.
\tag{1}
\]
The target scale is \(H\), with \(\lambda_H=4\pi H\). It is enough initially to take \(H<B+\delta\), near \(B\). Define
\[
f(E')=V_B^I(E'),\qquad g(E')=V_B^K(E'),\qquad
\mathscr W_B=f\,\partial_\Lambda g-g\,\partial_\Lambda f,
\tag{2}
\]
where the base derivative holds \(E'\) fixed.

The exact transfer is
\[
\frac{V_H^I(w)}{f(E')}=a_{H,\delta}+b_{H,\delta}r_{1,r}(q),
\qquad
b_{H,\delta}
=\frac{f(E')V_H^K(w)-g(E')V_H^I(w)}{\mathscr W_B(E')}.
\tag{3}
\]
Let \(e_r=r_{1,r}-r_{1,r}^{\mathrm P}\), and keep the actual rational model
\[
Y_{H,\delta}=P_\delta U_\delta
(a_{H,\delta}+b_{H,\delta}r_{1,r}^{\mathrm P}).
\tag{4}
\]

For \(H<w<B+\delta\), define the jump as the lower boundary value minus the upper boundary value. The integer-order \(K\)-series gives
\[
\begin{aligned}
\Delta b_{H,\delta}
&=\pi i\,\frac{f(w-\delta)V_H^I(w)}
{\mathscr W_B(w-\delta)},\\
\Delta a_{H,\delta}&=-r_{1,r}\Delta b_{H,\delta}.
\end{aligned}
\tag{5}
\]
The continuation \(V_H^I(w)\) in this interval is its entire \(J\)-branch value. Thus the actual jump is
\[
\boxed{
\Delta Y_{H,\delta}(q)
=-\pi i\,\mathcal A_\delta(w)V_H^I(w),
\qquad
\mathcal A_\delta(w)
=\frac{P_\delta(w)U_\delta(w)}
{\mathscr W_B(w-\delta)}
\left[
\partial_\Lambda f(w-\delta)
-f(w-\delta)r_{1,r}^{\mathrm P}(q)
\right].
}
\tag{6}
\]
Equivalently, \(\mathcal A_\delta=P_\delta U_\delta f e_r/\mathscr W_B\) wherever the quotient notation is regular.

The logarithmic part of \(Y_{H,\delta}\) is
\[
\frac12\mathcal A_\delta(w)V_H^I(w)
\log\frac{B+\delta-w}{H-w}.
\tag{7}
\]
It is essential also to retain the finite principal part at \(w=H\). Equation (6) alone describes only the bulk jump.

The normalization of (5)–(7) follows from the finite principal part and logarithmic term in [DLMF 10.31.1](https://dlmf.nist.gov/10.31.E1). The Bessel series used below is [DLMF 10.2.2](https://dlmf.nist.gov/10.2.E2).

## Endpoint as a causal distribution

For \(\Re\alpha>0\), put
\[
\Phi_\alpha(u)=\frac{u_+^{\alpha-1}}{\Gamma(\alpha)}.
\]
Extend this family by distributional differentiation, so that
\(\partial_u\Phi_\alpha=\Phi_{\alpha-1}\) and
\(\Phi_{-k}=\delta_0^{(k)}\) for every nonnegative integer \(k\).

For an integer \(n\ge0\) and \(\chi>0\), define the causal distribution
\[
\mathcal D_{n,\chi}
=\sum_{k=0}^{\infty}\frac{(-\chi)^k}{k!}\Phi_{k-n}.
\tag{8}
\]
Its concrete endpoint-plus-regular formula is
\[
\boxed{
\mathcal D_{n,\chi}(u)
=
\sum_{k=0}^{n}\frac{(-\chi)^k}{k!}\delta_0^{(n-k)}(u)
+(-1)^{n+1}\chi^{(n+1)/2}
u_+^{-(n+1)/2}J_{n+1}(2\sqrt{\chi u}).
}
\tag{9}
\]
The regular expression has a finite limit at \(u=0+\). Formula (9), obtained directly from the \(J\)-series, also defines (8) without requiring a separate convergence convention for its distribution series.

For \(s>0\),
\[
\boxed{
\mathcal L[\mathcal D_{n,\chi}](s)
=s^n e^{-\chi/s}.
}
\tag{10}
\]
Indeed, each Riesz term has transform \(s^{n-k}\), and the resulting exponential series is absolutely convergent. Alternatively one can integrate the regular part in (9) and add its finite delta-derivative polynomial.

Now put
\[
\chi_H=4\pi^2H,\qquad
C_H=\frac{\lambda_H^{33}}{I_{33}(\lambda_H)-I_{34}(\lambda_H)},
\tag{11}
\]
and use the exact coefficient polynomials
\[
\begin{aligned}
A_H(\tau)&=1-\alpha_H\tau^{33},\\
N_H(\tau)&=\alpha_H-\tau^{33}
-\frac{66\alpha_H}{\lambda_H}\tau^{32}.
\end{aligned}
\tag{12}
\]
The cut-plus-endpoint distribution of the full second solution \(V_H^K(H+u)\) is
\[
\boxed{
\mathcal M_H(u)
=C_H\left[
\frac{N_H(u/H)}{2^{34}\chi_H^{33}}\,
\mathcal D_{32,\chi_H}(u)
+\frac{\lambda_H A_H(u/H)}{2^{35}\chi_H^{34}}\,
\mathcal D_{33,\chi_H}(u)
\right].
}
\tag{13}
\]
Multiplication of a delta derivative by either polynomial in (13) is ordinary distribution multiplication. In particular, those products are not replaced by their values at zero.

Here is a direct sign and normalization check. For a positive integer \(n\), the principal part at \(u=0\) of
\[
\frac{K_n(2\sqrt{-\chi u})}{(2\sqrt{-\chi u})^n}
\]
is
\[
\frac{(-1)^n}{2^{n+1}\chi^n}
\sum_{k=0}^{n-1}
\frac{(n-k-1)!\,\chi^k}{k!}\,u^{-(n-k)}.
\tag{14}
\]
A term \(\delta_0^{(h)}\) paired with \((v-u)^{-1}\) produces
\((-1)^h h!v^{-h-1}\). Thus (14), together with its bulk jump divided by \(2\pi i\), is exactly the distribution
\[
-\frac{1}{2^{n+1}\chi^n}\mathcal D_{n-1,\chi}.
\tag{15}
\]
The two minus signs in the \(K\)-branch row,
\[
V_H^K=C_H\left[
-N_H\frac{K_{33}}{y_H^{33}}
-\lambda_H A_H\frac{K_{34}}{y_H^{34}}
\right],
\]
then give (13).

Its regular part is exactly
\[
\boxed{
(\mathcal M_H)_{\mathrm{reg}}(u)
=\frac12V_H^I(H+u),\qquad u>0.
}
\tag{16}
\]
The endpoint part has derivative order at most \(33\). This distribution records the principal part and discontinuity; it does not assert an unsubtracted Cauchy representation at infinity for the polynomially growing full window.

The transform of the actual second-solution distribution is explicit:
\[
\boxed{
\begin{aligned}
\widehat{\mathcal M}_H(s)
=C_H\Bigg\{&
\frac{N_H(-\partial_s/H)}
{2^{34}\chi_H^{33}}
\left[s^{32}e^{-\chi_H/s}\right]\\
&+\frac{\lambda_H A_H(-\partial_s/H)}
{2^{35}\chi_H^{34}}
\left[s^{33}e^{-\chi_H/s}\right]
\Bigg\}.
\end{aligned}
}
\tag{17}
\]
It is \(e^{-\chi_H/s}\) times a fixed Laurent polynomial in \(s\), with powers between \(-34\) and \(33\), multiplied by \(C_H\). All finite endpoint contributions are already in (17).

## Actual finite-cut functional

Let
\[
p_H=\frac{H/a-c}{d},\qquad L_{H,\delta}=B+\delta-H,
\]
and retain the exact projected Cauchy kernel
\[
\mathcal K_N(q,\xi)
=\frac1{\xi-q}
-\Pi_N\!\left[(\,\cdot-q)^{-1}\right](\xi).
\tag{18}
\]
For every nonzero physical row, \(\delta>0\), and \(H\) sufficiently near \(B\), its complete turning-cut residual is
\[
\boxed{
\mathscr C_{H,\delta}(E)
=
-\frac{\Pi_B(E-\delta)}{ad\,P_\delta(E)}
\left\langle
\mathcal M_H(u),
\mathbf1_{[0,L_{H,\delta}]}(u)
\mathcal A_\delta(H+u)
\mathcal K_N\!\left(p_H+\frac{u}{ad},\xi(E)\right)
\right\rangle .
}
\tag{19}
\]
The indicator is identically one in a neighborhood of \(u=0\), where the distribution is singular. At the positive upper endpoint it simply truncates the ordinary regular part. This specifies the convention without assigning a half-weight to the delta terms.

For \(H=B\), \(u=\delta-t\), and (16) gives the bulk part
\[
-\frac{\Pi_B(E-\delta)}{2ad\,P_\delta(E)}
\int_0^\delta
\mathcal A_\delta(B+u)
V_B^I(B+u)
\mathcal K_N\!\left(p_0+\frac{u}{ad},\xi(E)\right)\,du .
\tag{20}
\]
The endpoint derivatives in (13) supply exactly the finite terms missing from this ordinary integral.

To prove (19), split the contour into its two boundary values and the small circle around \(w=H\). Equations (6), (14), and (15) give its lower endpoint and bulk. At the base endpoint \(w=B+\delta\), the reciprocal base Wronskian has a zero of order \(35\):
\[
\mathscr W_B(B-t)^{-1}
=
-\frac{2(4\chi_B)^{34}}
{B C_B^2\Lambda}\,
\frac{t^{35}}{\mathcal P_\Lambda(-t/B)}.
\tag{21}
\]
The base \(K\)-branch and its one base-scale derivative have principal parts of order at most \(34\) and \(35\). The extra turning factor \(t^K\) therefore removes the base endpoint principal part. The logarithmic jump density vanishes there to order at least \(K+35\).

For a fixed genuine scale jet,
\[
\boxed{
\mathscr C_{j,\delta}(E)
=
\left.
\partial_{\lambda_H}^{\,j}\mathscr C_{H,\delta}(E)
\right|_{H=B}.
}
\tag{22}
\]
The derivative acts on the whole formula (19): on \(\mathcal M_H\), the moving lower turning point, \(L_{H,\delta}\), and the evaluation arguments. This is equivalent to differentiation under a fixed enclosing contour. Differentiating only the bulk \(J\)-density would omit finite endpoint terms.

For each fixed \(j\), the base-endpoint zero in (21) and the factor \(t^K\) still remove all its moving-boundary contributions for sufficiently large \(a\). The target endpoint distribution has order at most \(33+j\). Since a nonzero physical shift satisfies \(\delta_J\ge1/(4B)\), all inverse powers introduced by fixed endpoint derivatives cost only a polynomial in \(a\) on the actual spin range.

The exponential factor at the endpoint is the same as in the bulk action. In (21), \(C_B^{-2}\) contributes \(e^{2\Lambda}\), while the base \(I\)-branch contributes \(e^{-\Lambda+4\pi\sqrt{Bt}}\) and \(\mathcal M_B\) contributes \(e^{-\Lambda}\). Their product has factor
\[
e^{4\pi\sqrt{Bt}}.
\tag{23}
\]
At the lower endpoint \(t=\delta\). Thus keeping the endpoint distributions does not introduce an additional exponential action. The remaining actual Padé and source factors must still be estimated.

## Analytic coefficient without spectral poles

The form of \(\mathcal A_\delta\) in (6) has an important analytic consequence. The exact rational approximation is
\[
r_{1,r}^{\mathrm P}(q)
=\frac1{4\pi a}
\left[
C_a+\frac{J_a(q-r)}{L_a(q-r)}
+(q_a+r-q)\frac{A_{r,a}(q)}{Q_{r,a}(q)}
\right].
\tag{24}
\]
The factors \(Q_{r,a}\) and \(L_a(q-r)\) are canceled by \(P_\delta U_\delta\). The expression
\(\partial_\Lambda f-fr_{1,r}^{\mathrm P}\) contains no actual positive-resolvent pole. Consequently \(\mathcal A_\delta\), as a function of \(w\) at fixed real \(r\), has no spectral or Padé denominator. Its only possible finite denominator is the fixed-degree \(\mathcal P_\Lambda\).

At \(H=B\), set
\[
t=\delta-u,\qquad z=p_0-\frac{t}{ad},\qquad
q=p_0+\frac{u}{ad}.
\]
The exact separation is
\[
\boxed{
\mathcal A_\delta(B+u)
=t^K\left[
F_Q(t)Q_{r,a}(q)+F_A(t)A_{r,a}(q)
\right],
}
\tag{25}
\]
where, with all base functions evaluated at \(B-t\),
\[
\begin{aligned}
F_Q(t)
&=\frac{U}{\mathscr W_B}
\left[
\partial_\Lambda f
-\frac{C_a+J_a(z)/L_a(z)}{4\pi a}f
\right],\\
F_A(t)
&=-\frac{U}{\mathscr W_B}
\frac{q_a-z}{4\pi a}f.
\end{aligned}
\tag{26}
\]
These two functions are independent of the row shift. Every row dependence in (25) is in the actual Padé polynomials and in the relation \(r=\delta/(ad)\).

Both \(F_Q,F_A\) are holomorphic on a fixed macroscopic disk containing the entire physical cut interval. This can be proved without continuing the positive spectral measure. The coefficientwise determinant limit is
\[
\mathcal P_0(\tau)
=(\tau-1)\left[
(1-\alpha_0\tau^{33})^2
+\tau(\alpha_0-\tau^{33})^2
\right],
\qquad \alpha_0=67/65.
\tag{27}
\]
On \(|\tau|\le1/2\), the bracket differs from \(1\) by at most
\[
2\alpha_0\,2^{-33}+\alpha_0^2\,2^{-66}
+\frac12(\alpha_0+2^{-33})^2<.532.
\tag{28}
\]
Thus \(\mathcal P_\Lambda\) is bounded away from zero there for large \(a\). The factor \(L_a\) in (26) is canceled by \(U\). Equations (21), (26), and the entire \(I\)-series show
\[
F_Q,F_A\text{ are holomorphic for }|t|<B/2,
\qquad
F_Q(t),F_A(t)=O(t^{35})\quad(t\to0).
\tag{29}
\]
The whole physical interval \(0\le t\le a/64\) lies strictly inside that disk.

There is also an exact fixed-order Bessel form. Since
\[
\frac{d}{d(y^2)}
\left[\frac{I_n(y)}{y^n}\right]
=\frac12\frac{I_{n+1}(y)}{y^{n+1}},
\tag{30}
\]
the functions in (26) are finite rational-polynomial combinations of
\[
t^{\,\nu/2+35-\nu}I_\nu(2\sqrt{\chi_Bt}),
\qquad \nu=33,34,35,
\tag{31}
\]
with the only common finite denominator \(\mathcal P_\Lambda(-t/B)\). Their additional polynomial coefficients have degrees bounded independently of \(a,m,K\). The factor \(t^K\) in (25) is retained exactly.

This is uniform analyticity in the cut variable \(t\). It does not assert a uniform complex neighborhood for the coefficient dependence of \(Q_{r,a},A_{r,a}\) on \(r\).

## Exact positive transform of the Legendre kernel

For \(q>1\), let \(Q_n^{\mathrm{Leg}}\) denote the usual Legendre function of the second kind, and define
\[
i_n(s)=\frac12\int_{-1}^1e^{sx}P_n(x)\,dx.
\tag{32}
\]
Rodrigues' formula, followed by \(n\) integrations by parts, gives
\[
i_n(s)=\frac{s^n}{2^{n+1}n!}
\int_{-1}^1e^{sx}(1-x^2)^n\,dx>0
\qquad(s>0).
\tag{33}
\]
Hence the defining Cauchy integral implies the exact Laplace formula
\[
Q_n^{\mathrm{Leg}}(q)
=\int_0^\infty e^{-qs}i_n(s)\,ds.
\tag{34}
\]

For a left source point \(\xi=-v<-1\), the exact Christoffel–Darboux identity yields
\[
\boxed{
(-1)^N\mathcal K_N(q,-v)
=
\frac{N+1}{q+v}
\left[
P_{N+1}(v)Q_N^{\mathrm{Leg}}(q)
+P_N(v)Q_{N+1}^{\mathrm{Leg}}(q)
\right]>0.
}
\tag{35}
\]
Combining (34) with \((q+v)^{-1}=\int_0^\infty e^{-(q+v)y}\,dy\) gives
\[
(-1)^N\mathcal K_N\!\left(p_H+\frac{u}{ad},-v\right)
=\int_0^\infty e^{-u\ell/(ad)}\,d\eta_{H,N,v}(\ell),
\tag{36}
\]
where the positive measure has density
\[
\begin{aligned}
d\eta_{H,N,v}(\ell)
={}&(N+1)e^{-p_H\ell}
\int_0^\ell e^{-v(\ell-s)}
\left[
P_{N+1}(v)i_N(s)+P_N(v)i_{N+1}(s)
\right]ds\,d\ell.
\end{aligned}
\tag{37}
\]
Its total mass is \((-1)^N\mathcal K_N(p_H,-v)\). Every fixed moment exists because \(p_H>1\). Therefore the endpoint distributions in (13) may be paired under this integral as well: their derivatives introduce only finite moments of \(\eta\).

This is the actual projection kernel at the specified degree \(N\). No asymptotic approximation or replacement by an endpoint exponential is made in (36).

## Actual Volterra formula and transform requirement

At \(H=B\), expand the actual polynomials only in their evaluation variable:
\[
\begin{aligned}
Q_{r,a}\!\left(p_0+\frac{u}{ad}\right)
&=\sum_{\ell=0}^{m}q_{\ell,a}(r)u^\ell,\\
A_{r,a}\!\left(p_0+\frac{u}{ad}\right)
&=\sum_{\ell=0}^{m}a_{\ell,a}(r)u^\ell.
\end{aligned}
\tag{38}
\]
Their coefficient dependence on \(r\) is retained. Put
\[
f_Q(t)=\mathbf1_{t\ge0}t^KF_Q(t),\qquad
f_A(t)=\mathbf1_{t\ge0}t^KF_A(t),
\]
understood initially on the interval needed for the causal convolution. For \(s\ge0\), define
\[
\mathcal M_{\ell,s}(u)
=u^\ell e^{-su/(ad)}\mathcal M_B(u).
\tag{39}
\]
The exact all-endpoint row cut is then
\[
\boxed{
\begin{aligned}
\mathscr C_{B,\delta}(E)
={}&-\frac{(-1)^N\Pi_B(E-\delta)}{ad\,P_\delta(E)}
\int_0^\infty d\eta_{B,N,v}(s)\\
&\quad\times
\sum_{\ell=0}^{m}
\left[
q_{\ell,a}(r)(f_Q*\mathcal M_{\ell,s})(\delta)
+a_{\ell,a}(r)(f_A*\mathcal M_{\ell,s})(\delta)
\right],
\qquad v=-\xi(E).
\end{aligned}
}
\tag{40}
\]
Convolution is causal and distributional. It evaluates only \(0\le t,u\le\delta\), with \(t+u=\delta\), so (40) includes both finite cut endpoints. At every fixed \(a\), the sum is finite, and the moment bound after (37) justifies the displayed interchange.

The actual all-spin term is obtained by inserting \(\delta=\delta_J=J^2/(4B)\), \(r=r_J\), and integrating (40) against the prescribed complete \(\mu_{a,J}^{>}\). The outer factor \(\Pi_B(E-\delta_J)/P_{\delta_J}(E)\), the coefficients in (38), and the exact MWK integer-spin measure remain in that operation.

There is a useful exact two-parameter formulation. Freeze a real \(r\in[0,5/8]\), independently of the convolution variable \(\Delta\), and define
\[
\begin{aligned}
\mathcal H_{r,a}(\Delta;E)
=\int_0^\infty d\eta_{B,N,v}(s)
\sum_{\ell=0}^{m}\left[
q_{\ell,a}(r)(f_Q*\mathcal M_{\ell,s})(\Delta)
+a_{\ell,a}(r)(f_A*\mathcal M_{\ell,s})(\Delta)
\right].
\end{aligned}
\tag{40a}
\]
Then the actual row is recovered on the diagonal:
\[
\mathscr C_{B,\delta}(E)
=-\frac{(-1)^N\Pi_B(E-\delta)}{ad\,P_\delta(E)}
\mathcal H_{\delta/(ad),a}(\delta;E).
\tag{40b}
\]
No complex continuation in \(r\) is needed to define this frozen-real-\(r\) family.

For an exact Laplace formulation, choose any smooth causal extension of \(f_Q,f_A\) that agrees with them through \(a/64\) and is supported before \(B/2\). Such an extension exists by (29). Its transform is an ordinary finite integral, and
\[
\boxed{
\mathcal L[f_X*\mathcal M_{\ell,s}](q)
=\widehat f_X(q)
(-\partial_q)^\ell
\widehat{\mathcal M}_B\!\left(q+\frac{s}{ad}\right),
\qquad X\in\{Q,A\}.
}
\tag{41}
\]
The inverse transform at every physical \(\delta\le a/64\) is independent of the chosen extension. Formula (41) is exact for the actual analytic cut coefficient. It does not discard a future tail in a full-half-line transform.

Equivalently, the transform of (40a) is
\[
\boxed{
\begin{aligned}
\widehat{\mathcal H}_{r,a}(q;E)
=\int_0^\infty d\eta_{B,N,v}(s)\Bigg\{&
\widehat f_Q(q)\,
Q_{r,a}\!\left(p_0-\frac{\partial_q}{ad}\right)
\left[\widehat{\mathcal M}_B\!\left(q+\frac{s}{ad}\right)\right]\\
&+\widehat f_A(q)\,
A_{r,a}\!\left(p_0-\frac{\partial_q}{ad}\right)
\left[\widehat{\mathcal M}_B\!\left(q+\frac{s}{ad}\right)\right]
\Bigg\}.
\end{aligned}
}
\tag{41a}
\]
The polynomial differential operators act only on the square-bracketed factor. A uniform inverse-transform bound for this family over real \(r\in[0,5/8]\) would apply pointwise on the diagonal (40b). The \(r\)-dependence prevents immediate factorization of the subsequent spin sum, but it does not prevent this uniform real-parameter inversion route.

The simpler full-half-line Bessel block has the known directly derivable transform
\[
\int_0^\infty e^{-qt}
t^{\nu/2+L}I_\nu(2\sqrt{\chi_Bt})\,dt
=
\chi_B^{\nu/2}L!\,
q^{-\nu-L-1}e^{\chi_B/q}
L_L^{(\nu)}(-\chi_B/q),
\tag{42}
\]
for every nonnegative integer \(L\). Thus the growing turning factor leads to Laguerre orders \(L=K+35-\nu\), plus the additional fixed polynomial powers in (31). It cannot be treated as a fixed-degree multiplier.

Even at the level of one unweighted Bessel block, retaining (36) changes the exponential cancellation to
\[
\boxed{
\exp\!\left[
\frac{\chi_B}{q}
-\frac{\chi_B}{q+s/(ad)}
\right].
}
\tag{43}
\]
The Legendre parameter shifts the target \(J\)-distribution alone. For \(s>0\), (43) is greater than one. Multiplication by the actual Padé polynomials introduces the derivatives in (41), rather than restoring a common parameter automatically.

The remaining transform problem is therefore precise: control the signed sum in (40), prove uniform inversion of the frozen-real-\(r\) family (41a), or supply a justified joint analytic continuation for the actual integer-spin sum. Uniform analyticity in \(t\), the exact endpoint distribution, and the positive Legendre mixture have been established here. None of these statements alone supplies a complete leading-MWK cut bound.

## Actual growing-degree transform cost

Even with the Legendre shift set to zero, cancellation of the two exponential Bessel factors does not make the actual Padé differential operator a polynomial prefactor. This can be proved for the unchanged real parameter \(r=0\), acting on either of the causal symbols \(s^n e^{-\chi/s}\), \(n=32,33\), at the fixed transform point \(s=10\).

Put \(\chi=4\pi^2\beta a\), and write the actual denominator as
\[
Q_{0,a}(z)=\prod_{i=1}^{m}(z-\zeta_{i,a}),
\qquad c_{i,a}=\zeta_{i,a}-p_0>0.
\tag{44}
\]
For every \(k\ge0\),
\[
\partial_s^k e^{-\chi/s}
=(-1)^k k!s^{-k}e^{-\chi/s}
L_k^{(-1)}(\chi/s).
\tag{45}
\]
All zeros of \(L_k^{(-1)}\) lie in \([0,4k]\). One way to see this is
\(L_k^{(-1)}(x)=-xL_{k-1}^{(1)}(x)/k\); the finite Laguerre Jacobi matrix has nonnegative spectrum and every Gershgorin row bound is at most \(4k\). Therefore, if \(x=\chi/s>4m\), then for every \(k\le m\),
\[
e^{\chi/s}\partial_s^k e^{-\chi/s}
\ge s^{-k}(x-4m)^k>0.
\tag{46}
\]
Leibniz' rule adds only nonnegative terms when differentiating \(s^n\), so
\[
e^{\chi/s}s^{-n}\partial_s^k
\left[s^n e^{-\chi/s}\right]
\ge s^{-k}(x-4m)^k,
\qquad n=32,33.
\tag{47}
\]

The actual root factorization gives the commuting positive-coefficient operator
\[
(-1)^mQ_{0,a}\!\left(p_0-\frac{\partial_s}{ad}\right)
=\prod_{i=1}^{m}
\left(c_{i,a}+\frac{\partial_s}{ad}\right).
\]
Consequently
\[
\begin{aligned}
&\frac{e^{\chi/s}s^{-n}}{|Q_{0,a}(p_0)|}
(-1)^mQ_{0,a}\!\left(p_0-\frac{\partial_s}{ad}\right)
\left[s^n e^{-\chi/s}\right]\\
&\qquad\ge
\prod_{i=1}^{m}
\left(1+\frac{h_a(s)}{c_{i,a}}\right),
\qquad
h_a(s)=\frac{\chi/s-4m}{ad\,s}.
\end{aligned}
\tag{48}
\]
At \(s=10\), the fixed values \(\beta=.36\), \(d=.025\), \(m/a\le.227\) give \(h_a(10)>2\), and hence
\[
\boxed{
\frac{e^{\chi/10}10^{-n}}{|Q_{0,a}(p_0)|}
\left[
(-1)^mQ_{0,a}\!\left(p_0-\frac{\partial_s}{ad}\right)
\left(s^n e^{-\chi/s}\right)
\right]_{s=10}
\ge
\frac{|Q_{0,a}(p_0-2)|}{|Q_{0,a}(p_0)|}.
}
\tag{49}
\]

The denominator on the right is the actual Padé polynomial. Its edge potential, proved in [the actual turning-coefficient analysis](radial-turning-coefficient.md), gives
\[
\begin{aligned}
\lim_{a\to\infty}\frac1a
\log\frac{|Q_{0,a}(p_0-2)|}{|Q_{0,a}(p_0)|}
&=
2\lambda\int_{-1}^{1}
\log\left(1+\frac{\sqrt2}{\sqrt{p_0-x}}\right)d\tau(x)\\
&\ge
2\lambda\log\left(1+\frac{\sqrt2}{\sqrt{p_0+1}}\right)
>0.21.
\end{aligned}
\tag{50}
\]
Here \(\tau\) is the actual coupled target-zero probability measure. The final strict inequality needs no new numerical computation: \(\sqrt2>7/5\), \(\sqrt{p_0+1}<23/10\), and
\(\log(1+y)\ge2y/(2+y)\) give a lower bound \(1589/7500>0.21\).

Thus the normalized actual growing-degree operator in (49) has an exponential cost even after the displayed Bessel exponentials cancel. This is a transform statement for the individual \(n=32,33\) causal components at \(s=10\). It is not a lower bound for the complete window combination, not a positivity assertion at the physical spin parameter \(q_\kappa\approx38.94\), and not a lower bound for the actual cut or source.
