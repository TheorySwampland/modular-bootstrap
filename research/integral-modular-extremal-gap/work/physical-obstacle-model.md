# Screened physical obstacle model

This artifact supplies the complete finite-charge model for a continuous obstacle computation at

\[
a=\frac{17}{5},\qquad D=\frac{51}{100},\qquad C=\frac{153}{125}.
\]

The code [physical-obstacle-model.py](physical-obstacle-model.py) writes [physical-obstacle-model.json](physical-obstacle-model.json). It reads the accepted all-even coefficient enclosure [physical-niebur-coefficient.json](physical-niebur-coefficient.json) and the complete physical-kernel certificate [physical-finite-kernel.json](physical-finite-kernel.json). The accepted coefficient, coercivity, and boundary certificates are not recomputed. The new calculation consists of screened finite solves, exact shell moments, whole-row polynomial bounds, and propagation of the accepted physical-kernel error.

The export does not itself certify a contact set or a KKT residual. It provides the finite matrix, source, capacity, and uniform physical-model error needed by that computation. It makes no large-charge or integral-gap conclusion.

## Domain and basis

Let \(X=\Omega_C\setminus\Omega_D\), with the two signed rows at each nonzero spin combined by symmetry. Put

\[
\delta_{T,j}=\frac{(T-j/2)^2}{T},\qquad
w_j=\frac{E-j}{\delta_{C,j}}.
\]

The row domain, measure, and finite basis are

| Row | Energy interval | Measure | Basis |
| --- | --- | --- | --- |
| \(0\) | \([D,C]\) | \(dE/E\) | \(1,\sqrt{E/C},(E/C)^1,\ldots,(E/C)^{50}\) |
| \(1\) | \([1+\delta_{D,1},1+\delta_{C,1}]\) | \(2dE/\sqrt{E^2-1}\) | \(1,w_1,\ldots,w_1^{50}\) |
| \(2\) | \([2,2+\delta_{C,2}]\) | \(2dE/\sqrt{E^2-4}\) | \(1,w_2,\ldots,w_2^{50}\) |

Thus the exported basis \(\Psi\) has dimension 154, row offsets \((0,52,103)\), and row sizes \((52,51,51)\). The threshold vector is \(c=(-1,2,4)\) by row. Every basis function has absolute value at most one on its row. The row masses are

\[
m_0=\log(C/D),\quad m_1=2\log(C/D),\quad m_2=2\log C.
\]

The scalar constant is absent from the 153-dimensional complete-kernel basis \(\Phi_C\), because it is not square integrable at the scalar origin on \(\Omega_C\). It is added only after restricting to \(X\). Let \(\iota\) denote this zero-padding operation. The exact shell Gram matrix \(G_X\) is exported under `gram_X`.

## Finite screened solve

Let \(M\) and \(b\) be the exact midpoint coefficients of the order-50, \(C\)-normalized complete physical kernel and source. Their physical uncertainty is carried separately below. Let \(L\) be the restriction matrix such that \(\Phi_C|_{\Omega_D}=L\Phi_D\), and let \(G_D,G_C\) and \(q_D,q_C\) be the exact basis Gram matrices and threshold moments. In particular,

\[
M_D=L^TML,\quad b_D=L^Tb,\quad B=ML,
\]

\[
u_D=(I+M_DG_D)^{-1}b_D,\qquad
v_D=(I+M_DG_D)^{-1}M_Dq_D,
\]

\[
V=(I+M_DG_D)^{-1}B^T,\qquad
z_C=(I+MG_C)^{-1}Mq_C.
\]

The screened kernel and regular source on \(X\) have coefficient representations

\[
\widehat K_D=M-BG_DV,\qquad
\widehat s_D=b-BG_Du_D.
\]

The two screened threshold prices are

\[
\widehat\zeta_D=c-\iota(Bq_D-BG_Dv_D),\qquad
\widehat\zeta_C=c-\iota(z_C).
\]

The finite capacity, threshold, and multiplier are

\[
\widehat\Gamma=9\log(C/D)+32\log C+q_D^Tv_D-q_C^Tz_C,
\]

\[
\widehat\tau=7+q_D^Tu_D,\qquad
\widehat\lambda=\widehat\tau/\widehat\Gamma.
\]

With \(t=\widehat\zeta_D\) and \(h=\widehat\zeta_C\), the exported obstacle source and matrix are

\[
\widehat f=\iota(\widehat s_D)+\widehat\lambda t,
\qquad
H=\iota(\widehat K_D)-\frac{tt^T}{\widehat\Gamma}.
\]

Thus the finite obstacle operator is \(I+\Psi^TH\Psi\), while `matrix_S_correction` supplies the separate screened correction \(\iota(\widehat K_D)\). The one-moment functional uses

\[
\widehat\beta=\langle h,\widehat f\rangle_X=h^TG_X\widehat f.
\]

The principal values are

\[
\widehat\Gamma\simeq2.6053475941563134\times10^{-8},\qquad
\widehat\tau\simeq-3006.4165349119524,
\]

\[
\widehat\lambda\simeq-1.1539406648292228\times10^{11},\qquad
\widehat\beta\simeq-50184.903217918783.
\]

No pointwise sign of \(h=\zeta_C\) is assumed.

## Whole-row envelope

The finite row bounds use Bernstein coefficients over the entire closed row interval. On the scalar row the coordinate is \(x=\sqrt{E/C}\), so the feature powers are \(0,1,2,4,\ldots,100\). On a nonzero row they are \(0,1,\ldots,50\). A quadratic norm is first assembled as a polynomial in that coordinate. Power coefficients are converted to Bernstein coefficients on the exact row interval, followed by four exact dyadic subdivisions. The convex-hull bound on every resulting cell gives a uniform bound; no sampled sign check is used.

The resulting price and screened-column bounds, rounded upward here, are

| Row | \(\sup_X|\widehat\zeta_D|\) | \(\sup_X\|\widehat A_D^{-1}\widehat R_x\|_{L^2(\Omega_D)}\) |
| --- | ---: | ---: |
| \(0\) | \(5.844672\times10^{-4}\) | \(26.322\) |
| \(1\) | \(9.925454\times10^{-5}\) | \(8.185\) |
| \(2\) | \(8.237138\times10^{-5}\) | \(10.130\) |

Here \(\widehat A_D=I+\widehat R_D\). These bounds preserve polynomial cancellation and are much smaller than the sum of the absolute power coefficients.

## Physical error propagation

The accepted certificate supplies the physical operator coercivity lower bounds

\[
\mu_D=10^{-10}-\epsilon_D>0,\qquad
\mu_C=10^{-10}-\epsilon_C>0.
\]

The new \(D\)-restricted midpoint matrix and source can differ from the earlier separately normalized midpoint. The new script adds the exact coefficient-difference norm bounds to \(\epsilon_D\), the source error, and the threshold-source error. This transfers the accepted physical comparison to the chosen common \(C\)-normalized model without rerunning its LDL certificate.

For a physical linear solve \(Au=s\) and the exported finite solution \(\widehat u\),

\[
\|u-\widehat u\|\le
\frac{\|s-\widehat s\|+\|A-\widehat A\|\,\|\widehat u\|}{\mu}.
\]

Coefficient radii and the accepted omitted-order tails give uniform pointwise source errors, row-to-band \(L^2\) errors, and threshold-moment errors. The tail weight on the scalar input row is \(E/C\); its squared integral on \(\Omega_D\) is \((D/C)^2/2\), and its threshold integral has absolute value \(D/C\). On \(\Omega_C\) these become \(1/2\) and \(1\). On nonzero rows the tail weight is one. The row supremum of each retained feature on \(X\) is one, so these tail and coefficient estimates hold uniformly at the scalar endpoint and at a spin threshold.

For example, if \(e_i\) bounds the error in the row-to-\(D\) kernel column, \(R_i\) bounds its finite norm, and \(\eta_u,\eta_v\) bound the two inner solution errors, then

\[
\epsilon_{s,i}\le\epsilon_{b,i}+e_i\|\widehat u_D\|+(R_i+e_i)\eta_u,
\]

\[
\epsilon_{t,i}\le\epsilon_{g,i}+e_i\|\widehat v_D\|+(R_i+e_i)\eta_v.
\]

The analogous calculation on \(\Omega_C\) gives \(\epsilon_{h,i}\). The accepted actual intervals for \(\Gamma\) and \(\tau\) are compared directly with their new finite values. If the resulting errors are \(\delta_\Gamma,\delta_\tau\), then

\[
\Gamma_{\min}=\widehat\Gamma-\delta_\Gamma>0,\qquad
\epsilon_\lambda\le
\frac{\delta_\tau+|\widehat\lambda|\delta_\Gamma}{\Gamma_{\min}}.
\]

For \(T_i\ge\sup|t_i|\),

\[
\epsilon_{f,i}\le\epsilon_{s,i}+|\widehat\lambda|\epsilon_{t,i}
+(T_i+\epsilon_{t,i})\epsilon_\lambda.
\]

The screened-kernel error uses the resolvent identity in a form controlled by finite inverse columns. If \(w_i\ge\sup\|\widehat A_D^{-1}\widehat R_x\|\), \(e_{ij}\) bounds the raw physical-kernel error, and \(\delta=\|A_D-\widehat A_D\|\), then

\[
\epsilon_{K,ij}\le e_{ij}+e_iw_j+w_ie_j+\delta w_iw_j
+\frac{(e_i+\delta w_i)(e_j+\delta w_j)}{\mu_D}.
\]

To see the last formula, set \(A=\widehat A+\Delta\), \(r_i=\widehat r_i+e_i\), and \(x_i=\widehat A^{-1}\widehat r_i\). The exact difference of the quadratic resolvent terms is

\[
\langle r_i,A^{-1}r_j\rangle-
\langle\widehat r_i,\widehat A^{-1}\widehat r_j\rangle
=\langle e_i,x_j\rangle+\langle x_i,e_j\rangle
-\langle x_i,\Delta x_j\rangle
+\langle e_i-\Delta x_i,A^{-1}(e_j-\Delta x_j)\rangle.
\]

The full obstacle-kernel error adds the rank-one term

\[
\epsilon_{H,ij}\le\epsilon_{K,ij}
+\frac{\epsilon_{t,i}T_j+T_i\epsilon_{t,j}+\epsilon_{t,i}\epsilon_{t,j}}{\Gamma_{\min}}
+\frac{T_iT_j\delta_\Gamma}{\widehat\Gamma\Gamma_{\min}}.
\]

Finally, writing \(\eta_h^2=\sum_i m_i\epsilon_{h,i}^2\) and \(\eta_f^2=\sum_i m_i\epsilon_{f,i}^2\),

\[
|\beta-\widehat\beta|\le
\eta_h\|\widehat f\|+\|h\|\eta_f+\eta_h\eta_f.
\]

The JSON stores all of these bounds at the working precision. Some convenient upward-rounded bounds are

| Row | Source error \(\epsilon_{f,i}\) | Price error \(\epsilon_{t,i}\) | One-moment price error \(\epsilon_{h,i}\) |
| --- | ---: | ---: | ---: |
| \(0\) | \(2.619\times10^{-17}\) | \(2.551\times10^{-39}\) | \(5.361\times10^{-24}\) |
| \(1\) | \(5.467\times10^{-18}\) | \(8.515\times10^{-39}\) | \(1.541\times10^{-23}\) |
| \(2\) | \(5.842\times10^{-18}\) | \(1.163\times10^{-38}\) | \(2.520\times10^{-23}\) |

Every entry of the full obstacle-kernel error matrix is below \(4.982\times10^{-24}\). The physical moment error is below \(6.306\times10^{-13}\); including decimal serialization, the actual moment enclosure is

\[
\beta\in[-50184.90321791878\;\pm\;3.29\times10^{-12}].
\]

## Export contract

The top-level `matrix_H`, `matrix_S_correction`, `source_f`, `source_screened`, `price_D`, `price_C`, `gram_X`, `capacity_Gamma`, `threshold_tau`, `multiplier_lambda`, and `beta_h_f` contain Arb-readable balls for the exact finite model. Matrices are nested lists and vectors are flat lists. The coefficients are printed with 180 requested digits at a 300-digit working precision.

The separate `actual_error` object contains `source_row`, `kernel_row`, `screened_kernel_row`, `screened_source_row`, `price_D_row`, and `price_C_row`. These are uniform physical-versus-finite error bounds on the complete closed rows. Its `capacity_Gamma`, `threshold_tau`, and `beta_h_f` fields enclose the corresponding actual physical quantities. Its `capacity_error`, `threshold_error`, `multiplier_error`, and `beta_error` fields record the propagated errors.

A consumer selecting exact midpoints of the exported balls must add their radii to its own finite-model certificate. For a row-vector coefficient list the sum of the relevant coefficient radii bounds the added pointwise error. For a kernel row pair the double coefficient-radius sum bounds the added uniform kernel error. This serialization error is intentionally not mixed into the physical uncertainty above.

The model can be regenerated with:

```sh
uv run --with python-flint research/integral-modular-extremal-gap/work/physical-obstacle-model.py
```

The recorded run completed the new solves and error construction in about three seconds. No contact-set or residual result is claimed by that successful export.
