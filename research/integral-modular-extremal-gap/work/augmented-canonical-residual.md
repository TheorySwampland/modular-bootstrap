# Augmented canonical solve and residual moment bound

The source-truncated canonical response can be obtained from one positive augmented system whose threshold capacity has zero exponential rate. This removes the explicit division by an exponentially small capacity and the affine scalar input from the solve. For any approximate solution of this same full system, its certified dual residual norm controls the weighted positive-moment error directly through the full positive form.

At \(\kappa=.15\), \(\beta=.36\), a dual residual of rate strictly below \(4.084641695546\ldots\) gives a moment error strictly below the physical cap. Equivalently, after normalizing by the canonical scale \(e^{R_0a}\), a residual decay exponent strictly larger than \(1.134564005230\ldots\) suffices. No such residual or positive-moment cap has been certified here.

The [entry](../ENTRY.md) was reread in full. The source polynomial and actual comparison density are [canonical source truncation](canonical-source-truncation.md) and [canonical deficit polynomial](canonical-deficit-polynomial.md). The admitted optimized window, full threshold representer, and minimum anchor are [threshold Schur representer](threshold-schur-representer.md) and [minimum-energy anchor](minimum-energy-anchor.md). A fully finite evaluator for the dual residual norm is supplied by [certified augmented residual](certified-augmented-residual.md). Every operator in this note retains the full arithmetic kernel and scalar rank term.

## Capacity at its natural scale

Put \(I=\Omega_D\), \(D=\kappa a\), and \(P=P_I=I+R_I\). Use the admitted order-\(32\) unit-origin window \(U_D\), with

$$
(I+R)U_D=-c,\qquad
W=\mathbf1_{I^c}U_D,\qquad
s_D=e^{4\pi D},\qquad
\overline W=s_DW.
\tag{1}
$$

The first identity is a convergent column-pairing identity; \(U_D\) itself is not a scalar Hilbert vector at zero. Its exterior tail is an admitted form vector. Define

$$
\begin{aligned}
r_D&=R_{I,I^c}\overline W,
&q_D&=Q(\overline W),\\
\overline h&=-P^{-1}r_D,
&\overline{\mathfrak c}_D
&=q_D-\langle r_D,P^{-1}r_D\rangle
=s_D^2\mathfrak c_D.
\end{aligned}
\tag{2}
$$

The optimized tail estimates, full physical kernel bound, and intrinsic capacity theorem give

$$
0<\overline{\mathfrak c}_D\le q_D
\le\operatorname{poly}(D),
\qquad
\overline{\mathfrak c}_D=e^{o(D)},
\qquad
\langle\overline h,P\overline h\rangle\le q_D.
\tag{3}
$$

In particular, scaling has removed the rate \(-8\pi D\) from the capacity. It does not by itself supply a finite numerical lower bound for the scaled capacity.

On \(\mathcal H_I\oplus\mathbb R\), introduce the actual augmented operator

$$
\mathbb A_D=
\begin{pmatrix}
P&r_D\\
r_D^*&q_D
\end{pmatrix},
\qquad
\left\langle(y,d),\mathbb A_D(y,d)\right\rangle
=Q\bigl(y+d\overline W\bigr).
\tag{4}
$$

Here \(y\) is extended by zero from \(I\). The Schur complement is \(\overline{\mathfrak c}_D>0\), so \(\mathbb A_D\) is strictly positive and invertible for each fixed \(D\). The polynomial tail of \(\overline W\) has sufficient weighted variation to justify all form identities by exterior truncation.

## The same canonical response

Let \(H_a=\Pi_{\lceil5a\rceil}|_I\) be the exact positive source polynomial from the source-truncation note. Keep the prescribed protected integer \(M_a\) and \(g=(D,0)\). Set

$$
b_a=H_a+M_aR_{Ig},
\qquad
\ell_a=s_D\left[M_a-\langle U_D|_I,b_a\rangle\right].
\tag{5}
$$

The inner product notation in the second expression means its absolutely convergent integral. The source polynomial is \(O(E^2)\) on the scalar row, and \(R_{Ig}=O(\sqrt E)\), so it never assigns a Hilbert norm to \(U_D|_I\).

For an exterior point, and also at \(g\) by the continuous exterior limit, define

$$
G_D(x)=s_DU_D(x)+R_{x,I^c}\overline W.
\tag{6}
$$

The unit-origin identity at \(g\), where \(c_0=-1\), rewrites the scalar right-hand side exactly as

$$
\boxed{
\ell_a=-s_D\langle U_D|_I,H_a\rangle+M_aG_D(g).
}
\tag{7}
$$

This avoids evaluating the small difference \(1-\langle U_D|_I,R_{Ig}\rangle\). The two terms in (7) are explicit window and source integrals. The optimized-window source bound gives the canonical rate \(R_0=4\pi\sqrt{\kappa(1+\kappa)}\) for the first term, and the protected term has rate at most \(4\pi\sqrt\kappa<R_0\). No inverse coefficient occurs in (7).

Solve the single full augmented system

$$
\boxed{
\mathbb A_D\binom{y_a}{d_a}=\binom{b_a}{\ell_a}.
}
\tag{8}
$$

Its exact exterior comparison density is

$$
\boxed{
r_N(x)=\rho_a^{(1)}(x)+M_aR(x,g)
-R_{xI}y_a-d_aG_D(x).
}
\tag{9}
$$

To verify that this is the same minimum-anchor response, put \(u=P^{-1}b_a\), \(\tau_N=t(P^{-1}H_a\,d\omega)\), and \(\zeta_g=-1-t(P^{-1}R_{Ig}\,d\omega)\). Pairing (1) with \(u\) gives
\[
\ell_a-\langle r_D,u\rangle
=s_D\bigl(M_a+t(u\,d\omega)\bigr)
=s_D(\tau_N-M_a\zeta_g).
\]
Block elimination in (8) therefore yields

$$
d_a=\frac{s_D(\tau_N-M_a\zeta_g)}
{\overline{\mathfrak c}_D},
\qquad
y_a=u+d_a\overline h,
\qquad
G_D+R_{\cdot I}\overline h=-s_D\zeta_D.
\tag{10}
$$

Substitution in (9) recovers exactly
\[
\rho_a^{(1)}-R_{\cdot I}P^{-1}H_a
+\frac{\zeta_D}{\mathfrak c_D}(\tau_N-M_a\zeta_g)
+M_aK_D(\cdot,g).
\]
Thus no anchor, protected column, arithmetic term, or direct exterior density has changed. The symbol \(d_a\) in (8) is the scaled coefficient; it is \(s_D^{-1}\) times the unscaled coefficient used in the polynomial-profile note.

## Exact residual identity

For an approximate pair \((\widetilde y_a,\widetilde d_a)\), form its residual in the actual operator,

$$
z_a=\binom{e_a}{s_a}
=\binom{b_a}{\ell_a}
-\mathbb A_D\binom{\widetilde y_a}{\widetilde d_a},
\qquad
\rho_a^{\rm res}=\sqrt{\langle z_a,\mathbb A_D^{-1}z_a\rangle}.
\tag{11}
$$

The residual includes any certified error in the right-hand side, kernel evaluation, tail truncation, and numerical representation. A residual for an unchecked finite compression is not sufficient.

The error vector \((\Delta y,\Delta d)=(y_a-\widetilde y_a,d_a-\widetilde d_a)\) satisfies the exact identities

$$
\boxed{
\begin{aligned}
Q(\Delta y+\Delta d\,\overline W)
&=(\rho_a^{\rm res})^2,\\
(\rho_a^{\rm res})^2
&=\langle e_a,P^{-1}e_a\rangle
+\frac{|s_a+\langle\overline h,e_a\rangle|^2}
{\overline{\mathfrak c}_D}.
\end{aligned}
}
\tag{12}
$$

The second line identifies the source-dependent scalar residual that matters; bounding \(s_a\) alone would omit its coupling to the full-band error. The companion finite matrix certificate bounds the left side directly and therefore does not require a separate subtraction formula for the capacity.

For a conditioning interpretation only, suppose \(P\ge\lambda_D I\) has been certified. Block inversion and (3) imply

$$
\|\mathbb A_D^{-1}\|
\le\lambda_D^{-1}
+\frac{q_D/\lambda_D+1}{\overline{\mathfrak c}_D}.
\tag{13}
$$

Consequently, if \(\lambda_D=e^{-\chi a+o(a)}\), the augmented inverse has exponential norm rate at most \(\chi\). The threshold normalization adds no further exponential conditioning rate. This conditional statement does not assign a numerical value to \(\chi\); a finite residual enclosure is preferable to an unspecified coercivity constant.

## Residual to positive-moment certificate

Let \(X=\Omega_C\setminus\Omega_D\), \(C=\beta a\), and let \(\widetilde r_N\) be (9) with the approximate pair. Keep the same floor in the moment
\[
\mathcal M_a[r]=\int_X w_C(x)
\bigl(\varepsilon\rho_a^{(1)}(x)-r(x)\bigr)_+\,d\omega(x),
\qquad
w_C=e^{4\pi R_C},\quad
R_C=\sqrt{C^2-CE+J^2/4}.
\]
Define the finite computable factor

$$
B_X=
\left(\int_X e^{8\pi R_C(x)}\,d\omega(x)\right)^{1/2}
\left(1+\|R_X\|_{\rm HS}\right)^{1/2}.
\tag{14}
$$

For every compact exterior test \(f\in\mathcal H_X\), positivity of the full form gives
\[
\left|\int_X f(r_N-\widetilde r_N)\,d\omega\right|
=|Q(f,\Delta y+\Delta d\,\overline W)|
\le\sqrt{Q(f)}\,\rho_a^{\rm res}.
\]
The tail in this pairing is justified by the same weighted truncation as in (4). Since \(Q(f)\le(1+\|R_X\|_{\rm HS})\|f\|_2^2\), duality and the 1-Lipschitz property of positive part prove

$$
\boxed{
\begin{aligned}
\|r_N-\widetilde r_N\|_{L^2(X)}
&\le\left(1+\|R_X\|_{\rm HS}\right)^{1/2}
\rho_a^{\rm res},\\
|\mathcal M_a[r_N]-\mathcal M_a[\widetilde r_N]|
&\le B_X\rho_a^{\rm res}.
\end{aligned}
}
\tag{15}
$$

This certificate requires no pointwise continuation estimate and includes all physical spin edges. The annulus measure is finite, and its full kernel has finite Hilbert-Schmidt norm. Both contribute only polynomial factors in the charge. Since \(R_C\le a\sqrt{\beta(\beta-\kappa)}\),

$$
\begin{aligned}
\limsup a^{-1}\log B_X
&\le W_{\beta,\kappa}
=4\pi\sqrt{\beta(\beta-\kappa)}
=3.455180673070\ldots,\\
T_\beta-W_{\beta,\kappa}
&=4.084641695546\ldots,\\
R_0+W_{\beta,\kappa}-T_\beta
&=1.134564005230\ldots .
\end{aligned}
\tag{16}
$$

Thus, for any fixed \(\delta>0\), a certificate
\[
\rho_a^{\rm res}\le
e^{(T_\beta-W_{\beta,\kappa}-\delta)a+o(a)}
\]
makes the residual's moment error strictly subcritical. After normalizing the augmented right-hand side by \(e^{R_0a}\), the sufficient residual decay exponent is \(1.134564005230\ldots+\delta\). If only a Hilbert residual norm and a coercivity exponent \(\chi\) are used in (13), the sufficient normalized decay exponent becomes \(1.134564005230\ldots+\chi/2+\delta\). A directly certified dual residual can be much smaller than this worst-case conversion.

The existing source and full-MWK comparison errors have rate at most \(6.533301<T_\beta\). They can be combined with (15). Any further approximation used to integrate the positive part of \(\widetilde r_N\), including an output polynomial or tail quadrature, must have its own certified enclosure; the old exact-solution output remainder is not automatically an error bound for unchecked approximate coefficients.

The remaining requirement is an actual approximate augmented solution with a certified dual residual, together with a subcritical positive moment for its enclosed output. This note supplies the stable system and the quantitative residual budget. It does not supply those numerical or asymptotic coefficient enclosures, and does not establish the requested gap or deficit cap.
