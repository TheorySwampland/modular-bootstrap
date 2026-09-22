# Finite error budget for the row direct field

Date: 2026-09-23. At \(a=400\), explicit bounds for the arithmetic-denominator tail and the complete actual-source replacement error fit \(0.01e^{\pi a}\) for both row constructions. The finite-denominator field serving as the center has not been evaluated. This certifies its approximation error, not the size of the direct field itself.

The analytical input is [row-field-evaluation.md](row-field-evaluation.md), equations (17), (20), (35)–(39), and (42a). The [verifier](verify-row-field-error.py) uses only exact integer and Arb elementary arithmetic. No new source integral, matrix, Kloosterman sum, or field coefficient is computed.

## Finite bound

Put
\[
a=400,\qquad b=40,\qquad C=100,\qquad U=96,\qquad p=L+1.
\]
The two cases are

| Construction | L | Scalar interpolation | Denominator cutoff D | Error object |
| --- | ---: | --- | ---: | --- |
| Ordinary energy rows | 100 | Degree 100 in E | 256 | \(\mathcal Q_CF-V_{1,D}\) |
| Scalar square-root variant | 50 | Degree 101 in \(\sqrt E\) | 2048 | \(\mathcal R_CF-V_{1,D}\) |

Here F is the actual source plus its actual-source row interpolant. The exact center \(V_{1,D}\) uses the denominator-one source and denominators \(q\le D\), with the correlated source-minus-projection expression retained. The ordinary case excludes the scalar rank term. The square-root variant has that term identically zero and therefore covers the full direct continuum kernel \(\mathcal R_C\). Neither object is the inverse response \(\mathcal R_CP_C^{-1}F\).

The pointwise tail expression is
\[
\mathcal T_D(e)=33a^3e^{4\pi\sqrt{1/10}\,a}
\frac{[16\pi^2e(U-b)]^p}
{(2p)!(2p-1)D^{2p-1}}.
\]
The complete Hilbert tail and source-error bounds used in this certificate are
\[
T_H=\sqrt{6C}\,\mathcal T_D(2C),
\]
\[
E_H=
\frac{8\pi^4}{3}\,U\sqrt{24}\,C^{3/2}
\left[1536ab^2e^{2\pi\sqrt{ab}}\right](1+\mathfrak B_a).
\tag{1}
\]
The bracketed quantity is an explicit upper bound for the source-remainder mass, not its exact mass.

With the exact exterior factors \(\rho_E,\rho_s\) of the analytical note, the endpoint factor is
\[
\mathfrak B_a=
\begin{cases}
(L+1)^2\rho_E(1/10)^L,&\text{ordinary},\\
\max\{(L+1)^2\rho_E(1/10)^L,\,
(2L+2)^2\rho_s(\sqrt{1/10})^{2L+1}\},&\text{square-root}.
\end{cases}
\tag{2}
\]
Their values are approximately \(35.3050087404\) and \(42.6324548716\), respectively. The verifier checks the endpoint monotonicity margins, strict shell geometry, and the dominating term in (2) using full interval comparisons.

The analytic enclosure gives
\[
\|\mathcal Q_CF-V_{1,D}\|_{\mathcal H_C}\le T_H+E_H
\tag{3}
\]
in the ordinary case, and the identical inequality with \(\mathcal R_C\) in the square-root case. The Hilbert conversions in (1) retain the output-energy vanishing at the scalar origin; they do not integrate a uniform constant against the infinite scalar reference mass.

## Arithmetic result

The following figures are rounded representations of outward bound balls, normalized by \(e^{\pi a}\).

| Construction | Tail bound | Actual-source error bound | Combined bound |
| --- | ---: | ---: | ---: |
| Ordinary | \(2.72693\times10^{-80}\) | \(1.92397275421\times10^{-25}\) | \(<2\times10^{-25}\) |
| Square-root | \(3.06959\times10^{-25}\) | \(1.29687649985\times10^{-15}\) | \(<2\times10^{-15}\) |

Both complete bound balls lie strictly below \(1/100\). Thus the certified error upper bound is strictly less than \(0.01e^{\pi a}\) in each case. The bound balls enclose analytical upper-bound expressions; their lower endpoints are not lower bounds for the unknown actual error.

The source uncertainty in (1) includes the nonzero-spin continued central contribution inside the actual vacuum numerator. Row mass cancellation removes the direct kernel's central action, but does not remove this source uncertainty. Increasing the finite denominator cutoff or numerical precision alone does not provide arbitrary-accuracy evaluation of the actual-source field.

There is no evaluated center \(\widehat V_{1,D}\) in this computation. A later numerical approximation to that center would require its own certified error, added to (3). In particular, the small error above does not show that \(V_{1,D}\), \(\mathcal Q_CF\), or \(\mathcal R_CF\) is small.

The scale \(e^{\pi a}\) is only a reference budget here. No inverse bound is used in the arithmetic, and the much larger available general finite inverse bound does not convert this comparison into a finite energy certificate. The true threshold and full spectrum construction are also outside its scope.

## Reproduction and dependency

The calculation uses Python-FLINT 0.9.0, FLINT 3.6.0, one thread, and 512-bit precision. Every analytical dependency is pinned by SHA-256; the certificate also records the verifier hash, parameters, complete bound balls, endpoint checks, and zero counts for new integrals and matrix operations.

Run from the repository root:

```sh
uv run --no-project --with python-flint==0.9.0 python -B \
  research/modular-bootstrap-kappa-bound/output/verify-row-field-error.py
```

For an independent precision replay:

```sh
uv run --no-project --with python-flint==0.9.0 python -B \
  research/modular-bootstrap-kappa-bound/output/verify-row-field-error.py \
  --bits 1024 \
  --replay research/modular-bootstrap-kappa-bound/output/row-field-error-certificate.json \
  --output /tmp/row-field-error-replay.json
```

The analytical formula, saved 512-bit certificate, complete implementation, and report passed [independent review](../work/row-field-error-review.md). A 1024-bit replay and a separate 1024-bit formula evaluation agreed with the saved bound balls. All dependency hashes and finite parameters were checked; no mathematical or implementation correction remains outstanding.
