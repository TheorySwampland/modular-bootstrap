# Independent proof review

Review date: 2026-09-29. Reviewer: the separate direct-primal-route/review-primal-obstruction subagent. The reviewer read both complete proofs and did not edit either file.

## Thermal escape

The reviewer checked [thermal-escape.md](thermal-escape.md), including the two-sided thermal estimate, support maximum inequality, Hölder cardinality inequality, neighboring-sample expansion, Chernoff rate, and band count. No algebraic or assumption defect was found.

In particular, the checked neighboring-sample conclusions are

\[
L\ge aT(T-1)+\frac{T(T-1)}{2\pi}\log\frac{T}{T-1}+o(1),
\qquad
M\ge e^{1-2\pi a}T e^{4\pi aT}(1+o(1)).
\]

These are necessary growth conditions for finite spectra with bounded crossing residual at the stated samples, at fixed real a,b>0. They are not finite infeasibility witnesses and do not change the κ interval.

## Moment ceiling

The reviewer checked [moment-ceiling.md](moment-ceiling.md), including the density's positivity and majorant, the diagonal-jet correspondence, both Laguerre remainder norms, the factors \(K_\kappa,L_\kappa\), the explicit a threshold, the tilted mean, the Cauchy–Schwarz separation, and the degree of its polynomial witness. No mathematical defect was found.

The potentially delicate weighted norm was recomputed directly from the Laguerre recurrence:

\[
\sum_{j\ge N}(2j+1)r^{2j}
-2\sum_{j\ge N}(j+1)r^{2j+1}
=r^{2N}\left[\frac{2N}{1+r}+\frac1{(1+r)^2}\right].
\]

The reviewer also checked the threshold corollary: at \(a=\sqrt\kappa d/(8\pi)\), \(N=\lceil d/2\rceil\), so the witness degree is at most d. The explicit sufficient order condition for applying the stated a threshold is

\[
d\ge\frac8\kappa\log\frac{10^4}{\kappa^2}.
\]

Two wording suggestions were incorporated: the corollary now explicitly quantifies over every \(a\ge A_d\), and the final implication explicitly refers to the stronger isolated-S-vacuum matching construction. The review does not claim an obstruction to crossing-only finite jets or to the full integer hierarchy.

## Scope

The parent direct-primal-route subagent separately checked the constants and recurrence before this review. The root agent also reported its own algebra check of both proofs. These checks are corroborating reviews of explicit arguments, not computational existence evidence for the original spectrum class. Neither file determines \(\kappa_*\) or endpoint attainability.
