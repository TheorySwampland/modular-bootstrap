# Independent review of two signed temperature pairs

Date: 2026-09-29. Reviewer: `raw_review`. Reviewed the full [proof](two-signed.md) and its defining kernel against the [parity identity](../angular-obstruction/parity/REPORT.md).

**Verdict: pass.** Every stated opposite-sign combination at two distinct positive temperature pairs has a negative integer-spin tail in the strict pure cone. The proof covers different polynomial degrees and coefficients, including positive constant polynomials, and every finite dimension gap. No rate-ordering, cancellation, or quantifier defect was found.

## Proof check

* Applying `p(-D)` gives the physical multiplier `p(J)` and the displayed transformed kernel. A real nonzero polynomial nonnegative on all signed odd integers has even degree and positive leading coefficient; degree zero is allowed.
* On the even-spin axis, the physical term vanishes identically. Each individual kernel has a positive leading slow-cusp coefficient, since the polynomial degree is even. If either coordinate of the positively weighted pair is smaller than the corresponding coordinate of the negatively weighted pair, the latter's negative slow-cusp term is uniquely slowest in the appropriate axis orientation. Its ordinary-S term decays four times as fast. Thus componentwise ordering of the plus pair above the minus pair is necessary for eventual positivity.
* Under that ordering, distinctness makes both inequalities `t_+ > t_-` and `d_+ < d_-` strict on the proposed odd-spin ray. Choosing a positive slope outside the at most two excluded values makes every transformed leading coefficient nonzero and positive. The physical multipliers also have positive leading coefficients as the odd spin tends to negative infinity.
* The slowest rate is exactly the minimum of the two negative-term rates `t_-` and `d_+`. Every positive term has strictly larger rate. If these negative rates coincide, their coefficients add with the same sign; unequal polynomial degrees select a negative coefficient of highest degree and cannot reverse the sign.
* Each ray uses integer spin and has both shifted weights strictly positive. Its energy tends to infinity. Parameter dependence on central charge is harmless because the proof fixes the proposed functional before taking the primary-energy tail. No uniform tail threshold in the parameters is claimed or needed.

The unfiltered corollary for at most two arbitrary real coefficients is also correct at `c >= 13`: positive coefficients have positive vacuum side, negative coefficients have a negative even-spin tail, opposite coefficients are covered above, and coincident temperatures reduce to a single constant multiple. For filtered positive mixtures, any invocation of the separate radial theorem must retain that theorem's hypotheses, in particular a common odd root for the general polynomial version.

This review is analytic; no finite numerical sample is used to establish the global statement. The result obstructs the specified dual certificate family and makes no claim that its test labels constitute a modular spectrum.
