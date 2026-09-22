# Review of the finite scalar rank cost

Date: 2026-09-23. Independent review of [the verifier](../output/verify-scalar-rank-cost.py), [its finite certificate](../output/scalar-rank-cost-certificate.json), [the result report](../output/scalar-rank-cost.md), equations (1)–(4), and the application of [scalar-rank-correction.md](../output/scalar-rank-correction.md), equation (6), passed. Both requested strict reserve budgets are certified at \(a=200\), using the previously certified actual-source scalar Riesz outputs and no new quadrature.

## Applicability

The base output is the exact actual-source Riesz profile in [physical-cost-gram.md](../output/physical-cost-gram.md), equations (34)–(39). The augmented output is the exact actual-source profile with \(s=6\) in [common-moment-cost.md](../output/common-moment-cost.md), equations (13)–(18) and (21)–(22). Both are real Hilbert numerators, vanish outside the open scalar shell \(40<E<42\), and use the same reserve \(H_{200}\), with \(\epsilon_0=(2^{20}66^6)^{-1}\). The saved fields named explicit_profile_upper_bound include the rigorous full-source remainder. They do not merely bound a profile formed from the denominator-one source.

At this scale, \(B=40\), \(C=50\), \(U=42\), \(K=0\), and \(m=1\). The theorem gives

\[
t(E)=-\frac{e_{200}}{A_{200}}H_{200,0}(E)\mathbf1_{(41,42)}(E),
\qquad e_{200}=\langle g_C,n_{200}+r\rangle,
\]

\[
q_0=t,\qquad
q_{\pm1}=-\frac{\sqrt{E^2-1}}{2E}t.
\]

The exact coefficient uses the actual residual and exact positive capacity. Neither is numerically evaluated by the new certificate. Nevertheless, the analytical formula proves exact scalar rank cancellation, and equation (6) bounds its norm using the saved upper bound for the chosen r.

The spin-one shaped boundaries are \(40+1/160\) and \(50+1/200\), so the correction lies strictly in \(\Omega_C\setminus\Omega_B\). It has no endpoint atoms and is Hilbert because its compact support stays away from every spin opening.

The measure identity

\[
q_0\,d\omega_0+q_1\,d\omega_1+q_{-1}\,d\omega_{-1}=0
\]

preserves every energy-only moment. Thus the thirteen adjacent moments remain matched, and the common-moment equation remains fixed in the augmented case. For the separate angular row with \(\Psi_0=0\) and \(\Psi_{-1}=\Psi_1\), the correction instead gives

\[
\langle\Psi,q\rangle=-\int_{41}^{42}t(E)\Psi_1(E)\frac{dE}{E},
\]

which is not constrained to vanish. Neither finite case asserts preservation or completion of that angular condition.

## Dependency and arithmetic

The verifier pins the two input certificate hashes, both inherited verifier hashes, the refined Gram record, the residual record, and the rank theorem. Their current bytes agree with the manifest. The source and augmented parameters, backend versions, dimensions, and cross-record dependency hashes are checked. The theorem is read from its final canonical path; a changed theorem fails its checksum.

The input certificate hashes checked independently are:

* Physical: 264b7a8e31635c27eed648e84df4bdacda2dc0083a80faf1636dfc5bcc506890.
* Common: ddcb32978e480d5bb61211bb38cfffd6ad8486f32693bdca054f5aa8ca9f4725.

The program replays the original and augmented Gram/source calculations, including their analytical actual-source remainder bounds. The augmented replay reuses the saved \(\beta_w\). The integration method is replaced by a hard failure, and the invoked arithmetic routines perform no quadrature. Replayed profile bounds overlap their saved enclosures, and the common Schur complement remains strictly positive.

The subsequent scalar calculation implements exactly

\[
\delta=4\pi(\sqrt{21/100}-\sqrt{1/10}),\qquad
T=C_R\,200^{12}e^{-200\delta},
\qquad 2W^{\rm up}+T,\quad 3W^{\rm up}+T.
\]

The bound fields enclose these analytical upper-bound expressions. Their upper endpoints bound the actual norms; their lower endpoints are not norm lower bounds. Strict Arb comparisons prove the budget claims without selecting a midpoint. Outward serialization retains the working precision and guard digits.

A second independent arithmetic check read only the two saved profile-bound fields and reconstructed the scalar constants with python-flint 0.9.0 at 768 bits and one thread, without importing the new verifier. It found

\[
\delta=1.7847991487985228197\ldots,\qquad
T=2.0033217596576218895\ldots\times10^{-99}.
\]

It independently confirmed both comparisons. A separate 1024-bit replay of the complete verifier from its final canonical path, with FLINT 3.6.0 and one thread, also passed against the regenerated canonical certificate with zero new integrals:

~~~sh
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/verify-scalar-rank-cost.py --bits 1024 --replay research/modular-bootstrap-kappa-bound/output/scalar-rank-cost-certificate.json --output /tmp/scalar-rank-cost-canonical-independent-1024.json
~~~

The checked outward consequences are

\[
\begin{aligned}
\|(r_{\rm base}+q_{\rm base})/H_{200}\|_\infty
&<0.000989682<0.001,\\
\|(r_{\rm common}+q_{\rm common})/H_{200}\|_\infty
&<0.089334<0.09.
\end{aligned}
\]

The respective certified budget margins are approximately \(1.0318151424336\times10^{-5}\) and \(6.6606715193465\times10^{-4}\).

## Verdict

PASS. The accepted canonical verifier has SHA-256 a4bfc3cc2fec0e490b982b295d61e701d3a68456734a68e25d670732c549522f; the accepted canonical 896-bit certificate has SHA-256 c1982881701fbfaa84b14cd72aad2d140e6f65a7da104286545e3f7480289d85. The canonical theorem has SHA-256 08fe7539373d55e9a9b4d96a5d6c59ca8845221a43896a9fc0a1d152a759cd13. Promotion updated paths and the pinned theorem checksum; no correction to the numerical formulas or theorem application was required.

This is a finite reserve certificate for analytically defined exact rank corrections. It does not numerically enumerate their exact coefficients, impose the true inverse threshold, control the complete inverse energy, complete modular repair, or produce a spectrum. In particular, the common-moment target \(s=6\) is not a verified true-threshold value.

The report's tables, exact correction formula, actual-residual qualification and angular scope agree with the certificate and theorem. Its finite-spin caveat refers to asymptotic families restricted to a fixed finite set of spin rows; the cited obstruction supplies no separate energy bound at the single scale \(a=200\).
