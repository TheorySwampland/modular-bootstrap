# Row cost refinement review

Date: 2026-09-23. The root agent read the full theorem and its constants. A separate full-note audit by review_thermal passed without a mathematical correction.

The audit independently differentiated both extrapolation factors, proved the joint-source phase bounds at degrees at most a/2, retained the actual vacuum numerator factors at the scalar origin and spin edges, and rederived both Legendre density conversions. The finite constant C_row, separate scalar reserve gap, independent degree D, ordinary-versus-Hilbert convention, support, dimension count, and direct-rank versus inverse-response distinction all passed.

The reviewer independently replayed [the checker](../output/verify-row-cost-refinement.py) through uv with its output directed to a temporary file. All 36 exact Fraction comparisons passed, and the replay JSON agreed completely with [the saved certificate](../output/row-cost-refinement-certificate.json). No source coefficient, moment integral or inverse field was numerically evaluated. The arithmetic certificate validates finite constants; the source and interpolation arguments remain analytic.

The final [theorem](../output/row-cost-refinement.md), checker and certificate were promoted together. Relative links and the reproduction path were adjusted, the canonical checker was rerun to regenerate its certificate and hash, and file formatting was checked. The result applies to the fixed narrow shell alpha=9/40, v=6/25. A wider-shell calculation is a separate theorem and is not included in this review.
