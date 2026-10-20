# Exact flow of the shaped cutoff

The full inverse-only source energy has an exact boundary representation on the shaped domain. Each active integer-spin row contributes the same measure \(db/b\), even when the row begins at its physical spin edge. The resulting positive square integral includes every mode of the actual operator. It can therefore be used without assuming completeness of a selected Bessel family or a generic interpolation theorem.

The same calculation gives the evolution of the complete screened kernel, the actual threshold response, and a coherently cleared initial continuum. It does not give a small upper bound for these responses. In particular, it does not close the inverse complement or improve the established primary gap.

The [entry](../ENTRY.md) was read in full. The only operator inputs are the accepted symmetric full kernel, positive invertible band operator, ordinary-measure inverse, and scalar-origin estimates used in [shaped-inverse.md](shaped-inverse.md). The threshold coefficient is the one in the accepted completion. All continued arithmetic and scalar rank terms remain present. This is a new analytic deduction awaiting independent review.

## Coordinate and measure

For \(b>0\), use

\[
\begin{aligned}
\Omega_b
&=\{(E,J):E>0,\ E\ge |J|,\
 \sqrt{E+J}+\sqrt{E-J}\le2\sqrt b\},\\
\tau_J(b)&=b+\frac{J^2}{4b},\qquad
x_J(b)=(\tau_J(b),J),\\
\mathcal A(b)&=\{J\in\mathbb Z:|J|<2b\},\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}.
\end{aligned}
\tag{1}
\]

The scalar convention is \(d\omega_0=dE/E\). A nonzero row begins at \(b=|J|/2\), with zero reference measure at that single point. The branch \(b>|J|/2\) parametrizes its physical interval monotonically. Direct calculation gives

\[
\sqrt{\tau_J(b)^2-J^2}=b-\frac{J^2}{4b},
\qquad
\frac{\tau_J'(b)}
 {\sqrt{\tau_J(b)^2-J^2}}=\frac1b.
\tag{2}
\]

For \(J\ne0\), this is also the rapidity identity
\(E=|J|\cosh r,\ r=\log(2b/|J|),\ d\omega_J=dr\).
Consequently, whenever the integral is absolutely convergent,

\[
\boxed{
\int_{\Omega_B}f\,d\omega
=\int_0^B\frac{db}{b}
 \sum_{J\in\mathcal A(b)}f(x_J(b)).
}
\tag{3}
\]

There is no extra weight at a new spin row. Although \(\tau_J'\) vanishes and the energy density diverges at its birth, their ratio has the finite right-hand limit in (2). The row count is \(O(1+b)\).

## Complete screened kernel

Write

\[
P_b=I+R_{\Omega_b},\qquad
r_{b,x}=R(\,\cdot\,,x)|_{\Omega_b}.
\tag{4}
\]

The symbol \(R\) denotes the full accepted kernel. For physical positive-energy points \(x,y\), define

\[
\boxed{
K_b(x,y)
=R(x,y)-\langle r_{b,x},P_b^{-1}r_{b,y}\rangle_{\Omega_b}.
}
\tag{5}
\]

This definition uses the actual inverse. It is not the arithmetic-free cosine kernel, and \(K_b\) need not be a positive kernel. Symmetry of \(R\) and \(P_b^{-1}\) makes \(K_b\) symmetric.

Fix a finite signed measure \(\nu\) of bounded uncensored support and no origin atom. The support may lie outside an intermediate domain \(\Omega_b\). Set

\[
\begin{aligned}
g(x)&=(R\nu)(x),\\
v_b&=P_b^{-1}g|_{\Omega_b},\\
h_b(x)&=g(x)-R(v_b\,d\omega)(x)
       =\int K_b(x,y)\,d\nu(y),\\
F_b^2&=\langle g|_{\Omega_b},
                 P_b^{-1}g|_{\Omega_b}\rangle.
\end{aligned}
\tag{6}
\]

The integrals in (5)–(6) converge by the accepted finite-measure mapping estimates. On the interior band, \(h_b=v_b\) as Hilbert vectors, with the continuous kernel representative supplying boundary values. The ordinary inverse gives finite total variation for \(v_b\,d\omega\), including the scalar row.

The exact flow is, for almost every \(b>0\),

\[
\boxed{
\partial_bK_b(x,y)
=-\frac1b\sum_{J\in\mathcal A(b)}
 K_b(x,x_J(b))K_b(x_J(b),y),
}
\tag{7}
\]

\[
\boxed{
\partial_bh_b(x)
=-\frac1b\sum_{J\in\mathcal A(b)}
 K_b(x,x_J(b))h_b(x_J(b)),
}
\tag{8}
\]

and

\[
\boxed{
\frac{dF_b^2}{db}
=\frac1b\sum_{J\in\mathcal A(b)}|h_b(x_J(b))|^2.
}
\tag{9}
\]

These derivatives hold for fixed external arguments \(x,y\). Differentiating a boundary value \(h_b(x_J(b))\) would also require its ordinary energy derivative. On compact \(b\)-intervals separated from zero, the displayed functions are absolutely continuous; a row birth can change their derivatives but does not produce a jump.

In particular, for any finite set of external points, the matrix \(K_b\) decreases in the positive-semidefinite order. This is not entrywise monotonicity. Neither (7) nor (8) supplies a positivity-preserving flow.

## Finite enlargement identity

A Schur calculation proves the statements without differentiating an unbounded moving-domain operator. Let \(0<b<c\), let \(S=\Omega_c\setminus\Omega_b\), and regard all shell kernels below as operators on \(L^2(S,d\omega)\). Define

\[
\mathscr S_{b,c}=I_S+K_b|_{S\times S}.
\tag{10}
\]

The block decomposition of \(P_c\) has diagonal block \(P_b\), off-diagonal block \(R_{\Omega_b,S}\), and shell block \(I_S+R_{S,S}\). Thus \(\mathscr S_{b,c}\) is its exact positive invertible Schur complement. For the fixed source in (6), put

\[
y_{b,c}=\mathscr S_{b,c}^{-1}h_b|_S.
\tag{11}
\]

Block elimination gives

\[
\begin{aligned}
v_c|_S&=y_{b,c},\\
v_c|_{\Omega_b}
&=v_b-P_b^{-1}R_{\Omega_b,S}y_{b,c},\\
F_c^2-F_b^2
&=\langle h_b|_S,\mathscr S_{b,c}^{-1}h_b|_S\rangle_S.
\end{aligned}
\tag{12}
\]

The corresponding exterior formulas are

\[
\begin{aligned}
K_c(x,y)
&=K_b(x,y)
 -\langle K_b(\,\cdot\,,x)|_S,
       \mathscr S_{b,c}^{-1}K_b(\,\cdot\,,y)|_S\rangle_S,\\
h_c(x)
&=h_b(x)
 -\langle K_b(\,\cdot\,,x)|_S,y_{b,c}\rangle_S.
\end{aligned}
\tag{13}
\]

On a fixed compact interval \(b\in[b_0,b_1]\), \(b_0>0\), only finitely many rows occur. Kernel columns and their inverse pairings are uniformly bounded at all their physical endpoints. The shell measure is \(O(c-b)\), including a row born within the shell. Hence

\[
\|K_b|_{S\times S}\|=O(c-b),
\qquad
\mathscr S_{b,c}^{-1}=I_S+O(c-b).
\tag{14}
\]

The remainder contributed to each quadratic shell integral by (14) is \(O((c-b)^2)\). Applying (3) to the leading term proves (7)–(9) away from the finite row-birth set. The same estimates prove absolute continuity across that set.

Uniform boundedness of the inverse on this compact interval follows by extending into \(\Omega_{b_1}\): positivity and the fixed upper-domain coercivity give a common positive lower bound for every compressed \(P_b\). Thus (14) has not assumed an unproved uniform inverse as \(b\to\infty\).

## Boundary representation of the full energy

For \(0<b<1/2\), only the scalar row is present. On compact source support the accepted full scalar column has size \(O(\sqrt E)\) at output \(E=0\); its rank term is included. Thus

\[
\|g\|_{L^2((0,b),dE/E)}^2=O(b),
\qquad
\|R_{\Omega_b}\|=O(b).
\tag{15}
\]

The second estimate follows from the full two-scalar kernel bound \(O(\sqrt{EE'})\) and its Hilbert–Schmidt integral. Consequently \(P_b^{-1}\) is bounded for small \(b\), \(F_b^2=O(b)\), and \(F_b\to0\). The same bounds give \(h_b(x_0(b))=O(\sqrt b)\).

Integrating (9) therefore yields

\[
\boxed{
F_B^2
=\int_0^B\frac{db}{b}
 \sum_{J\in\mathcal A(b)}
 \left|\int K_b(x_J(b),y)\,d\nu(y)\right|^2.
}
\tag{16}
\]

The identity holds for the actual signed finite measure, including its atoms. No Hilbert norm is assigned to an atomic source. A scalar MWK density extending to zero is allowed because it has finite total variation and the accepted column integrability.

Equivalently,

\[
F_B^2
=\iint [R(x,y)-K_B(x,y)]\,d\nu(x)\,d\nu(y).
\tag{17}
\]

Equation (13) also proves (17) directly. The boundary formula records a positive factorization of this source quadratic form; it does not factor \(R\) itself as a positive kernel.

Writing
\(\eta_J(b)=h_b(x_J(b))\), equations (7)–(8) have the exact integral form

\[
\begin{aligned}
K_b(x,y)
&=R(x,y)
 -\int_0^b\frac{ds}{s}
  \sum_{L\in\mathcal A(s)}
  K_s(x,x_L(s))K_s(x_L(s),y),\\
\eta_J(b)
&=g(x_J(b))
 -\int_0^b\frac{ds}{s}
  \sum_{L\in\mathcal A(s)}
  K_s(x_J(b),x_L(s))\eta_L(s).
\end{aligned}
\tag{18}
\]

The near-zero bounds justify both integrals. These are Volterra equations for the actual screened boundary response. Their kernels may be large; the representation alone gives no favorable numerical condition estimate.

## Threshold response

Let \(c_J\) be the accepted threshold coefficients,

\[
c_0=-1,\qquad c_J=2d(|J|)\quad(J\ne0),
\tag{19}
\]

and define, using ordinary finite-measure pairings,

\[
\begin{aligned}
\zeta_b(x)
&=c_{J_x}-t(P_b^{-1}r_{b,x}\,d\omega),\\
z_b(\nu)&=t(\nu)-t(v_b\,d\omega).
\end{aligned}
\tag{20}
\]

The finite enlargement formula for the threshold is

\[
\begin{aligned}
z_c(\nu)-z_b(\nu)
&=-\langle\zeta_b|_S,y_{b,c}\rangle_S,\\
\zeta_c(x)-\zeta_b(x)
&=-\langle\zeta_b|_S,
      \mathscr S_{b,c}^{-1}K_b(\,\cdot\,,x)|_S\rangle_S.
\end{aligned}
\tag{21}
\]

For example, the first line follows by applying \(t\) to the two lines for \(v_c\) in (12). Its shell coefficient is
\(c_J-t(P_b^{-1}r_{b,x}d\omega)=\zeta_b(x)\).
All terms have finite variation, so this calculation does not treat \(t\) as a bounded Hilbert functional.

Taking the shell limit gives

\[
\begin{aligned}
\partial_bz_b(\nu)
&=-\frac1b\sum_{J\in\mathcal A(b)}
 \zeta_b(x_J(b))h_b(x_J(b)),\\
\partial_b\zeta_b(x)
&=-\frac1b\sum_{J\in\mathcal A(b)}
 \zeta_b(x_J(b))K_b(x_J(b),x).
\end{aligned}
\tag{22}
\]

As \(b\downarrow0\), \(t(v_b\,d\omega)=O(\sqrt b)\), and
\(\zeta_b(x_0(b))=-1+o(1)\). Thus

\[
\boxed{
z_B(\nu)
=t(\nu)-\int_0^B\frac{db}{b}
 \sum_{J\in\mathcal A(b)}
 \zeta_b(x_J(b))h_b(x_J(b)).
}
\tag{23}
\]

The integral is absolutely convergent at zero because \(h_b(x_0(b))=O(\sqrt b)\). However,

\[
\int_0^{b_0}
 |\zeta_b(x_0(b))|^2\,\frac{db}{b}
=\infty.
\tag{24}
\]

It would therefore be incorrect to apply unweighted Cauchy–Schwarz to (23) on the entire interval and declare the threshold bounded by \(F_B\). On any interval \([b_0,B]\) with \(b_0>0\), the ordinary Cauchy–Schwarz estimate is valid. The separate [unit-origin window argument](threshold-source-reduction.md) is still the useful way to obtain the uniform asymptotic threshold reduction.

For a fixed normalized final anchor with energy \(q_\theta\), the full initialization energy is exactly

\[
\begin{aligned}
\mathcal J_B(\nu)
={}&\int_0^B\frac{db}{b}
 \sum_{J\in\mathcal A(b)}|h_b(x_J(b))|^2\\
&+q_\theta\left|
6-t(\nu)+\int_0^B\frac{db}{b}
 \sum_{J\in\mathcal A(b)}
 \zeta_b(x_J(b))h_b(x_J(b))
\right|^2.
\end{aligned}
\tag{25}
\]

This is the unchanged inverse-plus-anchor objective, including the threshold contribution. It introduces no new choice of anchor.

## Coherent clearing of a continuum

There is a closely related identity for the [shared-anchor clearing operation](shared-anchor-cancellation.md). Suppose the positive-energy part of an initial modular function \(F_0\) is \(\rho\,d\omega\) on the finite domains under consideration, with a locally continuous numerator, integrable scalar origin, and the accepted square-root bound there. The original canonical continuum is an example. Fix a final band \(\Omega_D\) and its complete anchor \(\mathcal A_D\), which has zero positive-energy measure on that band and threshold one.

For \(b\le D\), define

\[
\begin{aligned}
\nu_b&=\rho\,\mathbf1_{\Omega_b}\,d\omega,\\
v_b&=P_b^{-1}(R\nu_b)|_{\Omega_b},\\
h_b(x)&=R(\nu_b-v_b\,d\omega)(x),\\
r_b(x)&=\rho(x)-h_b(x),\\
z_b&=t(\nu_b)-t(v_b\,d\omega).
\end{aligned}
\tag{26}
\]

Here \(h_b\) has a moving source, unlike (6). On the band,

\[
r_b=P_b^{-1}\rho|_{\Omega_b}.
\tag{27}
\]

Indeed, \(R_{\Omega_b}=P_b-I\), so
\(v_b=\rho-P_b^{-1}\rho\), and the inverse equation gives \(h_b=v_b\) there.
Differentiating the moving source contributes
\(\rho(x_J(b))K_b(x,x_J(b))/b\); combining it with (8) proves

\[
\boxed{
\begin{aligned}
\partial_b r_b(x)
&=-\frac1b\sum_{J\in\mathcal A(b)}
 K_b(x,x_J(b))r_b(x_J(b)),\\
\partial_b z_b
&=\frac1b\sum_{J\in\mathcal A(b)}
 \zeta_b(x_J(b))r_b(x_J(b)).
\end{aligned}
}
\tag{28}
\]

The initial values are \(r_0=\rho\) and \(z_0=0\). The same finite-shell elimination as (12) proves (28) without a formal interchange of nonintegrable threshold operations.

For
\[
G_b=F_0-\mathcal T_b^{\,D}\nu_b,
\tag{29}
\]
the spectrum is zero in \(\Omega_b\), the original vacuum and threshold are retained, and the exterior continuous numerator is exactly

\[
\boxed{r_b+z_b\mathcal A_D^{\rm num}.}
\tag{30}
\]

The complete anchor numerator in (30) includes its direct seed density. Since the anchor vanishes in \(\Omega_D\), it does not modify any boundary value entering (28). If a prescribed integral measure is subsequently inserted, its complete response must still be added as in the shared-anchor theorem.

Equation (28) is therefore a signed evolution for the coherent initializer that survives cancellation of the earlier integerization history. Positivity of \(P_b\) gives no entrywise sign for \(K_b\), and no comparison theorem for (28) has been proved here.

## Remaining estimate

Fix the current charge-dependent source from [window-block-transport.md](window-block-transport.md),

\[
\nu_a=-\mu^{\rm MWK}_{0<E\le\kappa a}
      +\delta_{(\kappa a,0)}
      +w^{\rm B}\,d\omega,
\qquad
\kappa=.15,\quad B=\beta a,\quad\beta=.36.
\tag{31}
\]

During the cutoff integral (16), this entire \(\nu_a\), including the compensator constructed for the final \(B\), is held fixed. It is not rebuilt with \(b\) in place of \(B\). Its support may be outside an early \(\Omega_b\), which was explicitly allowed in (6).

The exact unresolved inverse-only condition can now be written

\[
\limsup_{a\to\infty}\frac1{2a}
\log\left[
\int_0^{\beta a}\frac{db}{b}
\sum_{|J|<2b}
\left|\int K_b(x_J(b),y)\,d\nu_a(y)\right|^2
\right]
<4\pi\sqrt\beta.
\tag{32}
\]

By [threshold-source-reduction.md](threshold-source-reduction.md), any strict margin in (32) also gives a strict complete energy margin after the permitted fixed-anchor choice. Formula (32) is equivalent to the full inverse estimate, not a sufficient estimate on a selected finite span. Establishing it still requires control of the actual signed boundary response.
