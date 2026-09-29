# Independent finite-charge diagnostic review

Date: 2026-09-29. Reviewer: `/root/upper_bound_audit`. **PASS as a numerical diagnostic with the stated limitations.** This review does not certify the quadrature error, its truncated integration tails, or the finite-charge sign of the exact functional.

The [report](REPORT.md), [sampler](sample.py), [comparison script](compare.py), and both saved quadrature records were read. The exact five hypergeometric rows, their gamma ratios, mixing coefficient, transported shape, ceiling rule, and relative channel normalization agree with the existing audit and the [independent kernel review](kernel-review.md).

The real integration variable has absolute Jacobian \(\pi z(1-z)\theta_3^4\); the code uses it with the correct orientation in both real pieces. The second piece evaluates \(Q(1-z)\) with the same character \(f_\Delta(z)\). The upper arc uses the complex Jacobian \(\pi i z(1-z)\theta_3^4\). The separate principal square roots give the required continuation on the negative-real boundary. Integer powers of the transported shape preserve its exact single-valued expression despite intermediate logarithms. The eta product and the small-temperature eta transformation have the correct prefactor. The complete vacuum multiplier retains both descendant subtractions, and its cosine coefficient is common to the three integer-shifted characters.

At \(A=100\), the exact ceilings make the three shape families identical. Dividing by their common complete vacuum therefore cancels their summed positive external weight. The script retains \(X(d_1)/X(d_0)\), so it does not accidentally renormalize the complementary channels separately. Intended half-integer phase values are assigned their exact cosine, which is necessary at the high-energy channel-zero sample.

The comparison script imports a logarithmic endpoint coefficient that already includes division by the endpoint vacuum. Its expression for \(\epsilon\) and its factor \(1/(1-\epsilon)\) consequently reproduce the exact band-positive pair, without dropping or duplicating a vacuum normalization. The orientations are correct: \(F>0,H<0\) gives an upper bound on a positive completion coefficient, while \(F<0,H>0\) gives a lower bound.

The comparison replay succeeded and reproduced

\[
\log\lambda_{\rm lower}=407.87828461740313876\ldots,
\qquad
\log\lambda_{\rm upper}=-22044.889768702425366\ldots,
\]

with their difference \(22452.768053319828505\ldots\). This verifies the processing of the saved outputs and the exact endpoint comparison. It is not an independent integration of the HMR kernel.

The report properly distinguishes working precision from numerical accuracy. It discloses the vacuum normalization change, poorer convergence of some tail samples, the lack of a second quadrature run at the decisive high-energy point, and the absence of interval bounds for all integrations. It also states that this charge is outside the proved narrow strength boxes and that no all-large-real-charge theorem follows. The common vacuum scale cancels from the reported conflict, but this cancellation does not remove the need for an integration-error certificate before promoting it to an exact impossibility result.

Replay from the repository root:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/hmr-design/compare.py
```

No κ bound changes. The diagnostic identifies an expensive negative tail for this concrete pair; it leaves other coefficients, endpoint locations, degrees, and charge-dependent designs open.
