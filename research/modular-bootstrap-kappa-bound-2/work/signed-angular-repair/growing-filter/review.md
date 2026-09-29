# Independent growing-filter review

Date: 2026-09-29. Reviewer: root, independent of the author. Status: PASS for [the uniform theorem](REPORT.md).

The conditional-density ratio has the stated factor eight. Writing each vacuum difference as twice a half-angle difference times its corresponding sum, and using the positive correlation of two increasing functions, reduces the estimate to the ratio of two gamma integrals. This gives \(S_t(j)/C_t(j)\ge8\pi^4j/t\), with no degree dependence. Consequently negative vacuum density is confined to the interval where the filter is bounded by its value at zero.

The separate cases \(n=1\) and \(n\ge2\) establish the uniform lower bound on the filter over \(2\le J\le5/2\). On the positive rectangle the two vacuum differences each have the stated exponential lower bound. The rectangle's area, the half-density comparison, and the half-filter comparison give the denominator 128. The negative contribution is bounded by the full crossed continuum term. The resulting positive-to-negative ratio is at least \(e^{8\pi A-3\pi}/(4096A)>1\) for every \(A\ge1\), which verifies the claimed uniform strict sign.

The root replay of `verify.py` at 160 digits passed and matched `verification.json` byte for byte. These finite checks verify normalization; the analytic comparison proves all real parameters and arbitrary degree growth. Positive mixtures with finite vacuum cost inherit the sign. Signed mixtures do not. No uniform repair-cost comparison follows by dividing by a coefficient that may shrink with degree, and no κ bound changes.
