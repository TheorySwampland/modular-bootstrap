# Independent bounded-design review

Date: 2026-09-29. Reviewer: `/root/upper_bound_audit/heat_filter/moving_endpoint`. Reviewed [design-search.py](design-search.py), its [near-grid record](design-near.json), [broad-grid record](design-broad.json), [mixed-degree record](design-mixed.json), and the subsequent [Arb dual verifier](design-dual.py). This is a review of the finite numerical design and its independently certified finite-basis obstruction. It does not convert sampled positivity into a global modular certificate.

**Formula verdict: pass.** The Fourier atom formula, complete vacuum, exact integer-spin null test, coefficient normalization, row sign, and max-min linear-program orientation are correct. Selected independent calculations at 120 decimal digits agree with the implementation. The numerical search correctly reports its limited scope.

**Interval-certificate verdict: pass.** The exact seven-node bases at degrees \(2,3,5\), and the combined 28-node basis at degrees \(1,2,3,5\), admit no signed functional with negative complete vacuum and nonnegative primary coefficients even on the recorded finite physical support at \(A=100\). The positive square-system dual witnesses remove the coefficient-box assumption. Both [near-grid certificates](design-dual-near.json) and the [mixed certificate](design-dual-mixed.json) were independently replayed at 512 bits. This conclusion concerns exactly these bases and this charge.

## Fourier and vacuum audit

The script stores \(\ell_0=L/\pi=(1+r^2)^{-1}\) and \(b_0=b/\pi=\ell_0/(2m)\) as exact rational numbers. Its Laurent factor

\[
\tfrac14z^{-2}-c_kz^{-1}+(c_k^2+\tfrac12)-c_kz+\tfrac14z^2,
\qquad c_k=\cos(\pi b_0(2k+1)),
\]

is exactly \(((z+z^{-1})/2-c_k)^2\). Convolution therefore produces the product filter's correct finite Fourier measure.

At atom \(k\), put \(D_k=(r\ell_0)^2+(kb_0)^2\). The script's variables are

\[
\alpha_k=\pi\frac{r\ell_0}{D_k},\qquad
\texttt{phase}_k=\frac{kb_0}{D_k},\qquad
R_k=D_k^{-1/2}.
\]

The physical phase is \(\pi\,\texttt{phase}_k\). These agree with the real and imaginary parts of \(\pi^2/(t+i\theta_k)\) and with \(\pi/|t+i\theta_k|\). Using `cospi` on the rational phase is therefore correctly normalized.

The vacuum factors are precisely

\[
e^{8A\alpha_k}|1-e^{-4\alpha_k+4i\beta_k}|^2
-\tfrac12e^{2A\alpha_k}|1+e^{-\alpha_k+i\beta_k}|^2.
\]

The script includes both descendant factors, the cusp factor \(1/2\), and the signed angular weights. Its original vacuum correction vanishes because the product filter has roots at \(J=\pm1\).

Each column is divided by its positive complete vacuum \(K_i\). Thus a coefficient \(b_i\) in the numerical matrix corresponds to the physical coefficient \(a_i=b_i/K_i\), and \(\sum_i b_i=-1\) fixes the complete vacuum to \(-1\). The positivity assertion on each numerical vacuum is a guard for the tested parameters; the script does not prove a universal positivity statement at arbitrary degree or parameter.

## Exact null and period

Write the reduced rational \(b_0=u/v\). An integer period of \(\cos(\pi b_0J)\) must satisfy \(b_0T\in2\mathbb Z\). Its least positive value is

\[
T=\frac{2v}{\gcd(u,2)},
\]

which is exactly the numerator of the reduced fraction \(2/b_0\). The script's `period` is therefore correct.

For any integer root \(j_0\),

\[
\cos(\pi b_0J)=\cos(\pi b_0j_0)
\iff \frac{b_0(J-j_0)}2\in\mathbb Z
\ \text{or}\ \frac{b_0(J+j_0)}2\in\mathbb Z.
\]

Testing the exact rational denominator against one implements this condition without losing nulls to floating-point trigonometry. Its zero test correctly covers the prescribed odd roots and their periodic repetitions. Even spins have zero direct term separately through the parity indicator. The complete coefficient is invariant under \(J\mapsto-J\), so sampling nonnegative spins loses no separate negative-spin branch.

## Linear-program orientation

The signed-log evaluation includes each angular-weight magnitude once and its sign once. Its ordinary term has sign \(-1\), while its second-cusp term has sign \((-1)^J/2\), matching the exact crossing convention.

Each matrix row is divided by a positive scale derived from the largest absolute column coefficient in that row. This preserves that row's nonnegativity condition, although it changes the numerical meaning of a common margin. The decision vector is \((b_1,\ldots,b_n,\delta)\), with constraints

\[
\delta-M_a b\le0\quad\text{for every sampled row }a,
\qquad \sum_i b_i=-1,
\qquad |b_i|\le B.
\]

Minimizing \(-\delta\) is exactly the desired maximization of the smallest normalized sampled primary coefficient at fixed negative vacuum. The recorded `max_min_margin` has the correct sign. Coefficient bounds apply to the vacuum-normalized coefficients \(b_i\), not directly to the unnormalized \(a_i\).

The signed-log summation and final row normalization still use binary floating point. Cancellation and loss of very small columns are therefore possible. The selected multiprecision checks are useful diagnostics, but do not certify all rows or optimization optimality. The current field `matrix_zero_entry_count` correctly counts all zero stored entries, including exact zeros, cancellation to zero, and exponentiation underflow. Earlier records used the narrower name `matrix_underflow_count`; the field does not distinguish those mechanisms.

## Independent calculation

An independent read-only check reconstructed the weights by a \((4m+1)\)-point discrete Fourier transform of the trigonometric polynomial, then evaluated the primary and complete vacuum directly at complex \(z=t+i\theta\). It did not reuse the script's expanded \(\alpha\), phase, or descendant-factor formula. The cases were

| Degree \(m\) | Parameter \(r\) | Exact integer period |
| --- | --- | --- |
| 2 | 0.97 | 19409 |
| 3 | 0.985 | 236427 |
| 5 | 1 | 40 |
| 2 | 0.1 | 202 |

At \(A=100\), the comparison included \(E=80.38\) at scalar, first null, last prescribed null, and first omitted odd spin, and \(E=1000,J=997\). All relative primary discrepancies were below \(2\times10^{-116}\); complete-vacuum discrepancies were below \(4\times10^{-117}\). Exact congruence tests also matched the scripted null test at small spins and translated nulls. The check exited zero at 120 decimal digits with `INDEPENDENT_FORMULA_CHECK_PASS`.

The stored near-grid runs at degrees \(2,3,5\), each with seven parameters and coefficient bound ten, give numerical optimal margins approximately \(-0.90536\), \(-0.82413\), and \(-0.73820\). Their selected multiprecision active rows agree. The broad-grid runs have a fitted margin \(5.8\) but fail the held-out test with score \(-10\), also reproduced by selected multiprecision evaluation. The mixed near-grid run on degrees \(1,2,3,5\), with coefficient bound one thousand, has sampled margin approximately \(-0.27078\) and held-out minimum approximately \(-0.53429\).

These observations identify failures of the reported candidates and an unfavorable bounded search. Floating-point optimal margins alone are not rigorous infeasibility certificates for the bounded grid or for any larger family.

## Certified dual bound

The independent dual inequality is valid. For any exact nonnegative weights \(\lambda_a\) with \(\sum_a\lambda_a=1\), put

\[
q_i=\sum_a\lambda_aM_{ai},\qquad
v=\frac1n\sum_iq_i.
\]

Any feasible margin obeys

\[
\delta\le q\cdot b
=-v+\sum_i(q_i-v)b_i
\le-v+B\sum_i|q_i-v|.
\]

Thus a rigorously negative upper enclosure of the right side excludes simultaneous nonnegative sampled coefficients under the stated coefficient bound and vacuum normalization. The normalized row divisor need only be rigorously positive; it need not actually be the largest column magnitude. Positive row rescaling preserves the nonnegative-sign feasibility question, so using an exact divisor selected from a floating-point maximal column is valid after certifying its positivity.

The implemented verifier satisfies these conditions. It reconstructs rational parameters and energies from their recorded decimal strings, evaluates the complete Fourier and vacuum formulas with Arb enclosures, and proves positivity of every vacuum and selected row normalizer. The raw dual weights are positive exact decimal fractions, normalized by their exact rational sum. The displayed upper-margin balls are strictly negative, proving the coefficient-box version without relying on HiGHS optimality or on the floating-point row values.

There is a stronger verified result when the selected row count equals the basis size. The code solves

\[
M^T\lambda=\mathbf1
\]

using verified Arb matrix arithmetic and encloses every component of the exact solution strictly above zero. Thus for arbitrary real coefficients \(b\),

\[
Mb\ge0,\qquad \sum_i b_i=-1
\quad\Longrightarrow\quad
0\le\lambda^TMb=\mathbf1^Tb=-1,
\]

which is impossible. This certificate requires no bound on \(|b_i|\). Any negative vacuum can be rescaled to \(-1\), so the result excludes every negative-vacuum signed combination of the specified basis that is nonnegative on all the selected rows. It therefore also excludes full-support positivity for that basis. It is not an obstruction for arbitrary angular locations, other degrees, or other charges.

The recorded basis labels reconstruct the intended exact rational nodes. Independently checked record conditions were integer spin, \(E\ge\max(80.38,|J|)\), strictly positive raw weights, and valid selected-normalizer indices. All passed for the three seven-row systems and the mixed 28-row system.

The verifier was replayed with

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/design-dual.py research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/design-near.json research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/design-mixed.json
```

It exited zero at 512-bit precision. Every complete vacuum and row normalizer was positive; every bounded upper-margin ball was negative; and all four exact square-system solutions had strictly positive weight enclosures. The bounded upper margins were approximately \(-0.90535803491\), \(-0.82413059265\), \(-0.73819917758\), and \(-0.27078250398\). These interval results, rather than the selected multiprecision row diagnostics, establish the finite-basis infeasibility claims.

## Final report and broad-candidate check

The completed [design report](design-report.md) passes review against the source and stored records. Its sample counts and margins agree, and every near-grid and mixed optimum is strictly inside its recorded coefficient box. It correctly distinguishes the unrestricted-coefficient obstruction on those exact bases from rejection of the particular broad-grid candidates.

The added positive-margin branch in `design-dual.py` also passes. It interprets the stored coefficients as exact decimal fractions, evaluates each complete coefficient with the previously audited Arb formulas, and divides by a certified positive column magnitude. The column need not be maximal for the sign test. At \((E,J)=(20000,0)\) and \((20000,20000)\), purity and the proposed gap both hold. Independent replay at 512 bits exited zero and enclosed the normalized coefficient strictly below zero for each of \(m=2,3,5\), with values close to \(-10\); each candidate's complete vacuum was enclosed at \(-1\). This certifies rejection of the three stored vectors only.

The broad-grid vectors also have a negative coefficient at the unique smallest endpoint parameter. At fixed even spin, its positive endpoint tail has the slowest decay, so the full combination is eventually negative. This confirms the report's qualitative tail statement, while the interval evaluations supply its explicit physical counterpoints.

An initially overbroad top-level JSON scope label was corrected to distinguish exact finite-basis dual certificates from stored-candidate-only rejection. The corrected label was verified in all three regenerated certificate records. Final verdict: **pass; review frozen**. No additional grid or theorem was introduced.

Only this review file was written; no full search was rerun and no canonical file or commit was changed.
