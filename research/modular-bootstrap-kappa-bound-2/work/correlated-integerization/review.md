# Independent correlated integerization review

Date: 2026-09-29. Reviewer: `/root/direct_primal_route`, with a separate analytic audit by `/root/direct_primal_route/moment_order`.

The final [finite certificate](README.md), [validator](certify_motion.py), saved CSV and JSON, and [cell-bias proof](cell-bias.md) pass independent review. Two presentation ambiguities found during review were corrected: the exact contraction cube is now identified by its serialized dyadic radius, separately from the wider displayed CSV enclosure; and the cell lemma now explicitly concerns the actual chosen quadrature rule. No unresolved mathematical issue was found.

The conclusion remains finite: all stated rounding patterns have exact roots for the 147 saved equations, and every such root fails the stated unfitted equation. This is not a full modular spectrum or an all-stage existence theorem.

## Higher-precision replay

The reviewer ran the validator at 2,560 bits, with all output in `/tmp/modular-correlated-review.M5nmFY/replay2560`. After the final serialization and transport additions, a second 2,560-bit replay replaced the validator's `build`, `check`, and `vacuum` functions with the independently written complex kernels in `../prefix-numerics/complex_review.py`. That path evaluates complex exponentials, performs S as complex inversion, and expands positive and negative spins separately. It shares the reviewed contraction algebra but independently reconstructs the physical kernels, source system, cap vacuum, and unfitted residual.

The final independent output is `/tmp/modular-correlated-review.M5nmFY/complex2560`, including `independent-audit.json`. All 147 saved integer CSV rows reproduced identically, all support rows were distinct, and the protected inputs and reviewed source files were unchanged during the replay. The final source hashes checked were:

* `certify_motion.py`: `905d92ce9b463719361444c96ed0a408da2eac6a769a67bd2345d84fab704528`;
* independent complex kernel: `45377005fe817b630e829991e95b8c903def2d17d80685af7b97f8723a18208d`;
* saved `integer-motion.csv`: `c5ef3645e25377f69d5c53d0c9720596b1820d409313037c109c1c60f8e44145`.

The replay certified the following conservative bounds:

| Quantity | Verified bound |
| --- | ---: |
| Every-pattern initial predictor | less than \(3.032\times10^{-146}\) |
| Uniform contraction | less than \(7.129\times10^{-126}\) |
| Self-map margin | greater than \(6.968\times10^{-146}\) |
| Remaining \(P(1/2)\) cap margin | greater than \(5.8673\times10^{139}\) |
| Every-root thermal transport | less than \(0.013955\) |
| Floor-root thermal transport | less than \(0.001501\) |
| Unfitted residual | greater than \(9.6349\times10^{73}\) |
| Unfitted residual divided by the larger vacuum value | greater than \(7.1632\times10^{-13}\) |

The exact radius is approximately \(1.00000000224178\times10^{-145}\). Its rational serialization is checked equal to the actual Arb ball radius, so the temporary floating conversion in constructing that serialization does not introduce an unverified approximation. The CSV's `+/- 1.01e-145` display is a wider enclosure and is correctly no longer used to define the uniqueness region.

## Every rounding pattern

The exact real-weight solution is reconstructed from the hashed rational support and manifest; its saved floating coefficient column is unused. The certified per-sign floors are unique and strictly positive. A nonzero-spin parity row has total quantum two, while a scalar row has total quantum one. Consequently there are exactly \(2^{147}\) choices in the claim: opposite spins remain tied within each parity row. The certificate does not assert independent choices at all 286 signed tail support points.

For each row, \(0<\delta_j<g_j\), so both possible discrepancies \(-\delta_j\) and \(g_j-\delta_j\) lie in \([-g_j,g_j]\). The asserted rounding zonotope therefore encloses every actual residual. Multiplying its generators by the fixed real preconditioner and taking the maximum absolute row sum gives a valid simultaneous predictor bound; it does not require enumerating the choices or assuming independent randomization.

The preconditioner consists of exact dyadic midpoints, not unspecified choices inside interval matrix entries. The energy Jacobian column is the total multiplicity times the derivative of the physical pair kernel. Its interval change on the common cube is enclosed using exponential differences. For ceiling choices, multiplying column j by \(1+g_j\epsilon_j/N_j\) gives exactly the new derivative. The separately bounded ceiling increment remains valid after any subset of its columns is selected.

Thus the reported q bounds \(\|I-BDF_\epsilon(h)\|_\infty\) throughout the same closed cube for every pattern. The inequalities \(q<1\) and \(\beta_{\mathcal Z}+qr<r\) prove contraction and self-mapping. The center bound \(\|I-BJ\|<1\) makes the square product BJ invertible and hence makes B invertible. A fixed point is consequently an exact root, with uniqueness inside the certified cube. This is an existence proof for real energies, not an inference from a small floating residual.

The nonzero fixed row scales preserve the zero set of the original equations. Parity cancels the imaginary equations identically, as also checked through the complex kernel path. All 147 saved full-S observations are therefore satisfied.

## Prefix and physical budget

The hashed nine-row integer prefix enters the right-hand side and is never a motion variable. Its scalar unit pin at energy six is unchanged. Every tail coordinate remains strictly above both energy 24 and its absolute spin; the initial minimum margin is \(3/4\), vastly larger than the motion radius. The earlier prefix is itself positive and pure. Thus every root has the exact shifted gap six, positive integer multiplicities, integer spin, local finiteness, and thermal convergence at every positive temperature.

The cap uses the worst ceiling multiplicities and the hottest endpoint of every energy interval, including the full fixed prefix. Its strictly positive margin is valid over the entire cube, not only at the unknown root. The fixed holdout is absent from the manifest, and interval evaluation permits the whole cube and every multiplicity between floor and ceiling. Its positive lower residual therefore applies to every certified root.

The sharper transport addition is also valid. With \(p_\epsilon=-BF_\epsilon(0)\), the fixed-point identity gives \(\|h_\epsilon-p_\epsilon\|_\infty\le qr\). The rowwise zonotope bounds give \(|p_{\epsilon,i}|\le\gamma_i\). Splitting \(e^{\pi(\gamma_i+qr)}-1\) into its predictor and remainder pieces gives the stated all-pattern bound. The floor calculation uses its actual predictor coordinates and floor masses; the shared remainder with ceiling masses is conservative. The replay gives remainder below \(2.379\times10^{-106}\).

The randomization covariance is the ordinary covariance of the fixed linear predictor under independent Bernoulli choices. It is correctly not presented as a distributional statement about the nonlinear exact roots.

## Cell-bias proof

The separate reviewer read the full cell proof and its referenced barycenter rule. Its Hermite remainder, sign, and powers are correct. Polynomial exactness through degree \(2r-1\) applies to the actual selected quadrature; positivity gives the usual Gaussian-node location in the support's convex hull, so the stated upper support endpoint is valid in the derivative lower bound. Summing nonnegative cell deficits retains the contribution from one fixed nontrivial cell.

If the rounded spectrum also crossed exactly, homogeneous thermal crossing and the positive gap would force exponential flatness at hot temperature. The fixed cell instead gives the nonzero polynomial lower bound. The residual sign is \(-\sqrt YD(Y)+Y^{-1/2}D(1/Y)\), yielding the positive \(Y^{-2r-1/2}\) term minus an exponentially decaying term.

Direct integration independently confirms \(\Gamma_C=h^4/90\) for the uniform mass-two cell, and hence the coefficient \(h^4/2160\) and power \(Y^{-9/2}\) for its two-node rule. The all-accuracy statement is justified because underestimation supplies common caps at every positive temperature; a subsequential positive-measure limit has locally uniform transforms, inherits the fixed cell deficit, and would cross by analytic continuation, giving the same contradiction.

The qualifications are essential and correctly stated: this excludes retained sign-definite cell errors, not revised cells, signed or correlated corrections, or arbitrary tail corrections controlled by only one cap. Neither the analytic obstruction nor the finite rounding certificate settles the full fixed-a hierarchy.

Only this review file was added by the principal reviewer in the research unit. Replay output and the replay wrapper were written to system temporary storage. No prior artifact was edited by the reviewers, and no commit or canonical edit was made.
