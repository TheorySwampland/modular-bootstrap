# Independent thermal-tail completion review

Date: 2026-09-29. Reviewer: `/root/upper_bound_audit/heat_filter/moving_endpoint`. Reviewed [the completion note](../tail-repair.md), the exact family and high-primary formula in [the upper-bound audit](../../upper-bound-audit/REPORT.md), its [fixed-charge swapping proof](../../upper-bound-audit/swapping.md), and the [odd-window theorem](REPORT.md).

**Verdict: pass.** The lower thermal tail, the signs and finiteness of \(L\) and \(U\), the completion proposition, and the exponential sufficient comparison are correct under the explicitly retained HMR positive-kernel premise and at a charge beyond the audit's existential threshold. This review does not establish favorable separator coefficients or an effective charge threshold.

## Thermal lower bound

The conversion of the audited threshold to shifted energy is exact. Since \(c=24A+1\) and \(\mu_*=0.116837\),

\[
\mu_*c-2A=0.804088A+0.116837=h_A.
\]

The audited convention is vacuum plus primary action equal to zero. Therefore its strictly positive vacuum action gives

\[
K_H(A)=-\mathcal A_c(F_{\rm vac})<0,
\qquad H_A(E)=\mathcal A_c(F_{E+2A})>0
\quad(E\ge h_A).
\]

The note uses these signs consistently.

For each complementary pair, above both fixed-charge convergence thresholds, the audited formula is

\[
\Omega_i(F_\Delta)=(1+\cos\vartheta)I_{i0}(\Delta)
+(1-\cos\vartheta)I_{i1}(\Delta),
\]

where both integrals have strictly positive real kernels. Its pointwise consequence

\[
\Omega_i(F_\Delta)\ge2\min(I_{i0}(\Delta),I_{i1}(\Delta))
\]

is valid even when one trigonometric coefficient vanishes. The transported factors multiplying the imported kernels are positive on \((0,1)\), and strict kernel positivity follows from the strict interpolation retained in the audit. This is an essential premise, not a consequence of a numerical contour check.

Fix \(\beta>0\). Choose a closed interior interval near \(z=1\) on which \(2\pi t(z)<\beta\). The real character factor is exactly

\[
f_{E+2A}(z)=W_A(z)e^{-2\pi t(z)E},
\qquad
W_A(z)=[256z(1-z)]^{-c/12}\eta(it(z))^{-2}>0.
\]

At the fixed charge, every product \(Q_{ik}W_A\) is continuous and strictly positive on this interval. Let \(c_{ik}>0\) be its integral over that interval. For \(E\ge0\),

\[
I_{ik}(E+2A)\ge c_{ik}e^{-\beta E}.
\]

All weights in the audited final combination are positive. The paired estimate consequently gives a positive multiple of \(e^{-\beta E}\) above a fixed finite energy threshold. On any remaining interval between \(h_A\) and that threshold, continuity and the already established strict positivity of \(H_A\) give a positive minimum of \(e^{\beta E}H_A(E)\). This proves

\[
H_A(E)\ge C_{A,\beta}e^{-\beta E}
\quad(E\ge h_A),\qquad C_{A,\beta}>0.
\]

No interchange of an endpoint limit with the spectrum is used. The chosen interval stays strictly inside \((0,1)\), and all constants are permitted to depend on the fixed charge and \(\beta\). The note correctly does not infer that \(c\ge10^{24}\) alone reaches the audit's common threshold.

## Completion sign

The condition \(2m-1\ge h_A\) ensures that every allowed spin in the band \(g\le E\le h_A\) belongs to the controlled null-spin set. Adding a positive anchor with sufficiently small coefficient preserves the strictly negative complete vacuum and makes the angular coefficient strictly positive on this whole band and on the rest of the controlled set.

The band, with the discrete integer-spin coordinate and purity \(|J|\le E\), is compact. Thus its continuous angular coefficient has a positive minimum \(m_{\rm band}\). The thermal coefficient is continuous and bounded there. This proves

\[
U(F,H)>0,
\]

including \(U=+\infty\) if \(H_A\) is never negative on the band. At a zero of \(H_A\), a ratio with the positive angular numerator cannot approach zero.

For any \(0<\beta<\beta_F\), the absolute angular estimate and the preceding thermal lower bound give

\[
\left(\frac{-F(E,J)}{H_A(E)}\right)_+
\le\frac{C_F}{C_{A,\beta}}
e^{-(\beta_F-\beta)E}
\quad(E\ge h_A).
\]

Consequently \(0\le L(F,H)<\infty\), and the ratio tends uniformly to zero as energy tends to infinity.

If \(L<\lambda<U\), then \(\lambda>0\). For \(E\ge h_A\), the definition of \(L\) gives \(F+\lambda H_A\ge0\). On the lower band, a nonnegative \(H_A\) preserves positive \(F\), while a negative \(H_A\) is controlled by \(\lambda<U\le F/(-H_A)\). These cases exhaust the allowed support. The vacuum is strictly negative because

\[
K_F+\lambda K_H<0
\]

is a sum of two negative terms. Both constituent identities admit absolute spectral interchange at the fixed charge, so their finite linear combination does also. The contradiction claimed in the proposition follows.

The proposed all-large-real-charge implication has the correct quantifier: favorable comparisons must be established at every sufficiently large real charge. Neither the coefficient vector nor \(\lambda\) has to remain fixed with the charge.

## Tail budget

After adding the positive anchor, a negative angular coefficient is still possible only at omitted odd spins. These satisfy \(|J|\ge2m+1\), hence \(E\ge2m+1\) by purity. Therefore the exact uniform upper bound is

\[
L(F,H)\le\frac{C_F}{C_{A,\beta}}
e^{-(\beta_F-\beta)(2m+1)}.
\]

There is no factor of \(1/2\) in this exponent: this estimate divides the angular coefficient by a thermal lower bound pointwise, rather than splitting a Boltzmann factor to estimate a spectral sum.

If \(M_H\) bounds \((-H_A)_+\) on the compact band, then every ratio in the defining set for \(U\) is at least \(m_{\rm band}/M_H\). If \(M_H=0\), the defining set is empty and \(U=+\infty\). Thus both inequalities in the note's equation (8) have the correct direction. For a larger tail cutoff \(R\), the same argument replaces \(2m+1\) by \(\max(R,2m+1)\), supplying the stated reduction to finitely many spin curves once the constants and the bounded-domain signs have been certified.

The final norm-rate comparison also has the stated normalization. Writing \(\delta=\pi-L(r)\sim\pi r^2\), reflection gives

\[
\int_0^{L/2}\log\cot u\,du
=\int_0^{\delta/2}\log\cot u\,du
=\frac\delta2\left(1-\log\frac\delta2\right)+O(\delta^3).
\]

Hence

\[
c_{L(r)}=8r^2\log(1/r)+O(r^2),
\qquad 2t(r)\sim2\pi r.
\]

This comparison concerns only the normalized filter's angular norm. It does not bound the signed separator coefficients or their band margin, so the note correctly leaves \(L<U\) unproved.

Only this review file was written. No numerical experiment was treated as a certificate of the missing coefficient comparison, and no canonical file or commit was changed.
