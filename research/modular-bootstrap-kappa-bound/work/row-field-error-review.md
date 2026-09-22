# Review of the finite row-field error certificate

Date: 2026-09-23. **PASS.** The finite-error formulas, complete implementation, saved 512-bit certificate, and independent 1024-bit replay have all passed review. No mathematical or implementation correction remains outstanding.

## Analytic check

The reviewed route is the exact source-only denominator tail and the denominator-one source-replacement error in [row field evaluation](../output/row-field-evaluation.md), equations (17), (35)–(39), (36a), and (42a). The finite criterion concerns the error relative to the exact, unevaluated center \(V_{1,D}\). It does not include an assumed numerical integration error or estimate the value of that center.

The actual continuous source has no theta or threshold atom. The inherited vacuum remainder constant 512 applies on every nonzero physical row by (V6), and at every positive scalar source energy by the normal-series estimate (V2), whose constant \(1280/3\) is smaller than 512. The continued source term vanishes only on the scalar row; its uncertainty on nonzero rows remains covered by that remainder estimate.

The canonical real bracket obeys

\[
|1-\cos A\cos B|
\le\frac{A^2+B^2}{2}
=\frac{4\pi^2}{q^2}(eE+jJ)
\le\frac{8\pi^2eE}{q^2}.
\]

After the canonical factor 2, \(|S(j,J;q)|/q\le1\), and the bound of the finite denominator sum by \(\zeta(2)=\pi^2/6\), this gives

\[
|K_D(e,E)|\le\frac{8\pi^4}{3}eE.
\]

The projection reproduces constants, hence \(W_D=K_D-\Pi_JK_D\). On the source and shell \(t,E\le U=6a/25\), so

\[
|W_D(t)|\le\frac{8\pi^4}{3}eU[1+\Lambda_J(t)].
\]

The source exponential must remain combined with the exterior Legendre factor when taking the endpoint maximum. Its monotonicity gives

\[
\sum_J\int[1+\Lambda_J(t)]\,d\tau_J(t)
\le\overline T_a[1+\mathfrak B_a],
\qquad
\overline T_a=1536ab^2e^{2\pi\sqrt{ab}}.
\]

Here \(\overline T_a\) is the explicit bound, not the smaller exact mass \(T_a=\sum_J\int d\tau_J\). The latter replacement would require a different argument.

The energy-coordinate derivative test is valid because \(L/a\le1/4\) and

\[
\frac{\pi}{\sqrt x}>9,\qquad
\frac{L/a}{\sqrt{(\alpha-x)(v-x)}}<2
\quad(0<x\le1/10).
\]

For the scalar square-root coordinate, \((2L+1)/a\le0.26\), the denominator in the logarithmic derivative of \(\rho_s\) exceeds \(0.157\), and \(2\pi>6\). Thus the endpoint factors in \(\mathfrak B_a\) are valid for both degree choices. These checks cover their dependence on the source point; substituting a uniform extrapolation constant too early would be a different and weaker bound.

The full-band weighted estimate gives

\[
\|e\|_{\mathcal H_C}^2
\le2C\int_{\Omega_C}e\,d\omega
\le24C^3.
\]

Consequently the source-replacement error has the explicit norm bound

\[
E_{\rm source}
=\frac{8\pi^4}{3}U\sqrt{24C^3}\,
\overline T_a(1+\mathfrak B_a).
\]

This retains the vanishing factor at the scalar output origin. No infinite unweighted scalar mass has been used.

For the tail, put \(p=L+1\). The monotonicity condition

\[
\frac pa\le\frac{7\pi\sqrt{10}}{25}
\]

follows at both prescribed degree choices. It gives the pointwise bound

\[
\mathcal T_D(e)
=33a^3e^{4\pi a/\sqrt{10}}
\frac{[16\pi^2e(U-b)]^p}
{(2p)!(2p-1)D^{2p-1}}.
\]

Since \(p\ge1\), the bound \((e/(2C))^{2p}\le e/(2C)\) gives

\[
E_{\rm tail}=\sqrt{6C}\,\mathcal T_D(2C).
\]

The factor \(33a^3\), the factorial \((2p)!\), the power \(D^{2p-1}\), and the factor \(2p-1\) were independently checked from the source variation bound and the denominator integral test. A separate analytic reviewer independently confirmed these formulas, both monotonicity arguments, and the physical scalar-origin conversion.

## Independent arithmetic check

Before importing or running the author's implementation, the reviewer recomputed the formulas directly in python-flint 0.9.0 / FLINT 3.6.0, with 1024-bit precision and one thread. The calculation used exact rational inputs, exact integer factorials, Arb square roots and exponentials, and the exact expressions for \(\rho_E(1/10)\) and \(\rho_s(\sqrt{1/10})\). No matrix, source moment, or quadrature routine was used.

The independent endpoint factors were

\[
\rho_E(1/10)=35.305008740430603936677438357595\ldots,
\qquad
\rho_s(\sqrt{1/10})=42.632454871591435552999095334534\ldots.
\]

The resulting arithmetic enclosures establish the following convenient strict upper bounds. Every displayed value is normalized by \(e^{\pi a}\).

| \(a\) | Profile | \(L\) | \(D\) | \(E_{\rm source}/e^{\pi a}\) | \(E_{\rm tail}/e^{\pi a}\) | \((E_{\rm source}+E_{\rm tail})/e^{\pi a}\) |
| --- | --- | --- | --- | --- | --- | --- |
| 400 | Energy coordinate | 100 | 256 | \(1.9240\times10^{-25}\) | \(2.7270\times10^{-80}\) | \(1.9240\times10^{-25}\) |
| 400 | Scalar square-root coordinate | 50 | 2048 | \(1.2969\times10^{-15}\) | \(3.0696\times10^{-25}\) | \(1.2969\times10^{-15}\) |
| 512 | Energy coordinate | 128 | 256 | \(1.8251\times10^{-37}\) | \(4.6597\times10^{-104}\) | \(1.8251\times10^{-37}\) |
| 512 | Scalar square-root coordinate | 64 | 2048 | \(2.4069\times10^{-25}\) | \(1.2485\times10^{-33}\) | \(2.4069\times10^{-25}\) |

All four exact Arb comparisons with \(1/100\) passed. The table is a readable outward rounding of computed enclosures, not a statement of the actual signed field values.

## Implementation check

The complete [verifier](../output/verify-row-field-error.py) was read independently. It uses rational constants constructed by exact integer division into Arb, resolves the maximum of the two scalar-variant projection bounds by disjoint interval comparison, retains \(p=L+1\), and evaluates the exact factorial and denominator powers. The implemented \(\sqrt{24}\,C\sqrt C\) equals the required \(\sqrt{24C^3}\). No binary floating-point value enters a mathematical bound.

The script explicitly checks the physical shell and the finite endpoint-monotonicity premises, requires pinned python-flint and FLINT versions, sets one thread, checks dependency hashes, and makes strict comparisons using the complete Arb balls. The output distinguishes the two error objects and records that the center, inverse response, and finite energy were not evaluated. Its source-mass variable is correctly an explicit upper bound.

The saved implementation is analytically consistent. The complete [finite-error report](../output/row-field-error.md) was also checked: its parameter table, normalization, outward short bounds, actual-source correlation, and ordinary-versus-square-root scope agree with the proof and program.

## Frozen artifact and replay

The reviewed file hashes are:

| Artifact | SHA-256 |
| --- | --- |
| [Analytic field note](../output/row-field-evaluation.md) | 71b59234beb81f2a3e77fbc724851d2c73c8f4d047e2327b22fc8aa7746f6f5c |
| [Verifier](../output/verify-row-field-error.py) | d8763f02b153b3379f4cc68988c00f4e2fccb391b94525f231063c193e0868a8 |
| [512-bit certificate](../output/row-field-error-certificate.json) | 767f8b27d573491dfb81abbc56cdc7eb362067f32c48fd89fb6f241689a3e53e |
| [Finite-error report](../output/row-field-error.md) | d4892cc1e9d21aee77a71c7b6ab902e12025fa32fb52b065e6a89481555b9211 |

After canonical promotion, the reviewer ran the saved verifier at 1024-bit precision, replaying the regenerated 512-bit certificate:

~~~sh
uv run --no-project --with python-flint==0.9.0 python -B \
  research/modular-bootstrap-kappa-bound/output/verify-row-field-error.py \
  --bits 1024 \
  --replay research/modular-bootstrap-kappa-bound/output/row-field-error-certificate.json \
  --output /tmp/row-field-error-review-canonical-1024-20260923.json
~~~

The canonical replay passed every dependency hash, the six recorded bound comparisons for each profile, all strict finite checks, and the \(1/100\) budget. Its complete case records agree exactly with the prior 1024-bit replay; the canonical 512-bit balls contain all twelve normalized and unnormalized replay bounds. It reported

\[
\begin{aligned}
(E_{\rm source}+E_{\rm tail})e^{-\pi a}
&=1.923972754208889223430317867799\ldots\times10^{-25}
&&\text{(ordinary)},\\
&=1.296876500160407908206818209798\ldots\times10^{-15}
&&\text{(square-root)}.
\end{aligned}
\]

These are values of the explicit analytical bound expressions.

A second check independently recomputed the formulas without importing the verifier. It used normalized exponentials from the start, \(\sqrt{24C^3}\) for the source norm factor, and exact integer factorials and cutoff powers. For each profile, the saved 512-bit balls contain the independently calculated 1024-bit balls for all six expressions: normalized and unnormalized tail, source, and total. All six expressions also overlap their saved-verifier 1024-bit replay enclosures. Both short comparisons with \(2\times10^{-25}\) and \(2\times10^{-15}\), respectively, passed.

The certificate metadata were separately inspected: both runs use the pinned library versions and one thread; integral, matrix, and finite Kloosterman evaluation counts are zero; the center and inverse remain unevaluated; continued central source uncertainty is included; and the ordinary case does not claim the full \(\mathcal R_C\) error.

## Scope

For the energy-coordinate profile this certificate controls the regular kernel \(\mathcal Q_CF\); the uncanceled scalar rank term must still be included to obtain \(\mathcal R_CF\). For the scalar square-root profile the rank overlap vanishes exactly, so \(\mathcal R_CF=\mathcal Q_CF\).

The proof establishes a finite error budget for evaluating the actual-source direct field through its denominator-one center. It supplies neither the center's signed value, nor finite full-inverse energy, nor the true threshold equation, nor a completed admissible spectrum. The asymptotic inverse exponent cannot be substituted for an explicit finite coercivity constant.
