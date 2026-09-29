# HMR kernel normalization review

Date: 2026-09-29. This is a bounded formula and branch review for the finite-charge sampler. The source is the [archived HMR HTML](../../upper-bound-audit/source/hmr-1905.01319v2.html), equations (113), (116)–(118), and (121)–(123), with the five ordinary hypergeometric rows cross-checked against the [Barnes record](../../upper-bound-audit/barnes/PROOF.md). No large-charge approximation, contour convergence claim, or gap certificate is reviewed here.

**Verdict: PASS**, provided the second kernel is identified as \(\widetilde\alpha\) and each channel retains its own positive normalization \(X(d_k)\) before summation.

## Regularization and common prefactor

Write \(d=\Delta_\phi>0\), \(w=z(z-1)\), \(q=-1/(4w)\), and

\[
r(z)=\sqrt z\,\sqrt{z-1}.
\]

Let \(H_i\) denote the ordinary, unregularized \({}_3F_2\), with common argument \(q\) and the following parameters:

| Row | Numerator parameter | Denominator parameter |
| --- | --- | --- |
| \(H_1\) | \(-1/2,3/2,2d+3/2\) | \(d+1,d+2\) |
| \(H_2\) | \(1/2,5/2,2d+5/2\) | \(d+2,d+3\) |
| \(H_3\) | \(-1/2,-1/2,2d+3/2\) | \(d+2,d+2\) |
| \(H_4\) | \(1/2,1/2,2d+5/2\) | \(d+3,d+3\) |
| \(H_5\) | \(3/2,3/2,2d+7/2\) | \(d+4,d+4\) |

HMR uses the regularized function \({}_3\widetilde F_2(a;b;q)={}_3F_2(a;b;q)/[\Gamma(b_1)\Gamma(b_2)]\). Its equation (118) defines

\[
\kappa(d)=\frac{\Gamma(4d+4)}{2^{8d+5}\Gamma(d+1)^2}.
\]

Consequently the proposed common factor is exactly

\[
X(d)=\frac{\kappa(d)}{\Gamma(d+1)\Gamma(d+2)},\qquad
\log X(d)=\log\Gamma(4d+4)-(8d+5)\log2
-3\log\Gamma(d+1)-\log\Gamma(d+2).
\tag{1}
\]

Dividing the archived formulas by (1) and applying the gamma recurrence gives

\[
\frac{R_d^\beta(z)}{X(d)}
=-\frac{2z-1}{r(z)^3}
\left[H_1+\frac{9H_2}{16w(d+1)(d+2)}\right],
\tag{2}
\]

and

\[
\begin{aligned}
\frac{R_d^{\widetilde\alpha}(z)}{X(d)}
={}&\frac{2(z-2)(z+1)}{(2z-1)r(z)^3}\left[
\frac{H_3}{d+1}
+\frac{(2d+3)(2d+5)H_4}{16w(d+1)(d+2)^2}\right.\\
&\left.\hspace{33mm}
-\frac{3(4d+5)H_5}{256w^2(d+1)(d+2)^2(d+3)^2}
\right].
\end{aligned}
\tag{3}
\]

All five denominator factors, both overall rational prefactors, and the minus sign on the last term agree with HMR. In particular, (3) is the kernel of \(\widetilde\alpha\), not the canonically normalized \(\alpha\). HMR equation (121) states

\[
\widetilde\alpha_d=\alpha_d-h(d)\beta_d,
\qquad
h(d)=\frac32 H(d+1/2)-\frac12H(d)-\log2,
\tag{4}
\]

where \(H(x)\) is the generalized harmonic number. Thus a sampler requiring \(\alpha_d\) must add \(h(d)R_d^\beta\), and likewise for its real kernel. A sampler intentionally using \(\widetilde\alpha_d\) needs no correction.

## Branch and real kernel

Use the principal square root separately on \(z\) and \(z-1\) for \(\operatorname{Im}z>0\). Their product is analytic and has

\[
r(z)^2=z(z-1),\qquad
r(x+i0)=
\begin{cases}
-\sqrt{x(x-1)},&x<0,\\
i\sqrt{x(1-x)},&0<x<1,\\
\sqrt{x(x-1)},&x>1.
\end{cases}
\tag{5}
\]

For example, on the vertical contour \(z=1/2+iy\), \(y>0\), one has \(r(z)=i\sqrt{1/4+y^2}\). Equation (5) follows directly by adding half of the two principal arguments. On the negative real boundary, each square root tends to a positive imaginary value, so their product is negative real. Replacing this product by the principal square root of \(w\) would choose the wrong sign there and reverse both kernels (2) and (3).

For either \(\omega=\beta\) or \(\widetilde\alpha\), the archive gives

\[
R_d^\omega(z)=-(1-z)^{2d-2}Q_d^\omega(Tz),
\qquad Tz=\frac{z}{z-1}.
\]

Since \(T\) is an involution and \(1-Tx=(1-x)^{-1}\), its inversion on \(0<x<1\) is exactly

\[
\boxed{Q_d^\omega(x)=-(1-x)^{2d-2}R_d^\omega(Tx+i0).}
\tag{6}
\]

Here \(Tx<0\), so (5) is the required branch. The power of \(1-x\) is a positive real power with no phase ambiguity. The same factor \(X(d)\) relates the normalized and unnormalized real kernels.

## Channel normalization

Equations (2)–(3) provide normalized kernels, but \(X(d)\) depends on \(d\). If a prescribed total functional is a sum of channels with fixed coefficients \(a_k\), its kernel is schematically

\[
\Omega=\sum_k a_k\,\Omega_{d_k}
=\sum_k a_k X(d_k)\,\overline\Omega_{d_k},
\tag{7}
\]

where the bar means that the common factor has been divided out. The \(\beta\) and \(\widetilde\alpha\) terms within each channel use the same \(X(d_k)\). Dropping \(X(d_k)\) separately in every channel changes the prescribed linear combination and its cancellations. Positivity of each scale does not justify that change for a signed sum.

A single common positive rescaling is harmless. For example, after choosing a reference channel, evaluate the weights as

\[
a_k\exp\!\left[\log X(d_k)-\log X(d_{\rm ref})\right].
\tag{8}
\]

This computes \(\Omega/X(d_{\rm ref})\) while retaining the exact relative normalization. No particular formula for \(d_k\) or \(a_k\) is assumed in this review.

## Normalization diagnostic

A 65-digit `mpmath` check, executed with `uv run --with mpmath python`, evaluated (2) against the elementary beta kernels in HMR equation (116), at \(d=1/2,3/2\). The tested points were \(z=1/2+0.3i,\ 0.8+0.4i,\ -2+i0,\ 2+i0\), with the transformed real kernel additionally checked at \(x=0.6,0.8\). The maximum errors, divided by \(\max(1,|\text{reference}|)\), were \(8.91\times10^{-66}\) and \(1.57\times10^{-65}\), respectively. A direct comparison of (1) with the gamma quotient at \(d=0.5,1.5,12.3\) agreed to better than \(1.71\times10^{-64}\) in relative error.

These diagnostics check the branch, sign, and normalization against independently simplified source formulas. The exact checks are the gamma recurrence, the square-root boundary calculation, and the involution identity above; no finite sample is treated as a global positivity certificate.

A separate reviewing agent independently checked the archived branch relation, the inversion (6), and the cross-channel normalization (7)–(8), and also recovered both rational beta kernels numerically. It reported no sign or normalization defect in the stated prescription.

## Independent fixed-charge tail normalization

The sampler author independently checked equations (9)–(12) of [the tail-repair note](../tail-repair.md), with all charge, degree, and mixing parameters fixed before the high-energy limit. The check passes.

The constant terms of the exact hypergeometric functions give the mixed base kernel \(-2X_d[1-4\gamma d/(d+1)]z^{-2}\). The transported shape tends to \(65536^M\), so covariance gives

\[
Q_{ik}(1-\epsilon)\sim
2X_{d_{ik}}\left(1-\frac{4\gamma d_{ik}}{d_{ik}+1}\right)
65536^M256^{-k}\epsilon^{c/4+2k}.
\]

Combining \(\epsilon\sim16e^{-\pi/t}\), \(|d\epsilon|\sim16\pi t^{-2}e^{-\pi/t}dt\), and \(\eta(it)^{-2}\sim t e^{\pi/(6t)}\) leaves the prefactor \(32\pi X_{d_{ik}}[1-4\gamma d_{ik}/(d_{ik}+1)]65536^M\), with exponent \(-\pi(4A+2k+1)/t-2\pi Et\). In particular, the integration Jacobian supplies the extra constant in \(D_k=8A+4k+2\).

Finally \(\int_0^\infty t^{-1}e^{-a/t-bt}dt=2K_0(2\sqrt{ab})\) has leading factor \(\sqrt\pi(ab)^{-1/4}\). With \(ab=\pi^2D_kE\), this is exactly \((D_kE)^{-1/4}\), confirming equation (10) without an additional factor of \(\pi\) or two. Maximizing \(-t_rE+2\pi\sqrt{D_kE}\) gives \(E=\pi^2D_k/t_r^2\), as stated. The phase \(E-A-1/8\) gives exact cancellation of channel zero at \(E\in A+5/8+\mathbb Z\).

This is a fixed-charge asymptotic normalization check, not an error bound at a finite sampled energy or a uniform charge limit.
