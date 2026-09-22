# Finite thermal family and actual operator alignment

Date: 2026-09-23. Research continued after d84910d. Every fixed finite family of consecutive value-one thermal windows is now affordable, with a compatible nonquantitative growing family. Fixed-scale completeness supplies a complementary cost-divergence result. Actual full-spin kernel estimates control sublinear output and fixed adjoint sectors. The full inverse energy, true threshold and κ bracket remain unresolved.

## Finite thermal construction

The [thermal correction](../output/three-thermal-correction.md) first handles three windows using derivatives N through N+3 of one positive weight with endpoint order N+3. Eliminating the square-root moment leaves three columns preserving all ordinary moments. An exact alternant integral retains the determinant's first nonzero term at scale a^(-3); no subtraction of unrelated first-order asymptotic errors is used. Local complex uniform Bessel asymptotics provide the differentiated amplitude control required for this step.

Positive hyperbolic-sine power series extend the determinant argument to every fixed p. The Wronskian has a positive Cauchy–Binet expansion, while Gaussian Vandermonde moments determine the normalized determinant's scale a^(-p(p−1)/2). The corresponding minors give normalized inverse norm O(a^(p−1)). The constants and asymptotic onset depend on p.

All pairings w32 through w(31+p) can thus be assigned the same ordinary value −s(a), with s subexponential, retaining ordinary degree floor(.72a), g and combined reserve-cost rate below −1/20. The established angular correction remains compatible for every R² log a=o(a). A diagonal choice of sufficiently large onsets gives some p(a)→∞ at the same rate, with no prescribed lower growth rate. This is a finite number of equations at each a and does not determine the true inverse threshold.

## Fixed-scale completeness

The [completeness theorem](../output/thermal-completeness.md) uses the Volterra operator exp[(λ²/4)J] to map monomials onto the actual interior Bessel seeds. Their closed span is precisely the continuous functions vanishing at the upper endpoint. If a compact signed energy measure with an open gap contained in (0,C) pairs to −s with every value-one thermal window, this density statement and entire continuation of its Hankel transform force the measure to equal −sδ0.

For the physical nonzero ordinary radial source and a fixed compact shell above the gap, each finite window list is feasible on a positive scalar patch. Weak-star compactness proves attainment of the minimum reserve cost; nested feasible sets and the preceding classification then force those costs to diverge as the list grows at fixed a. Allowing the common value to vary, or matching adjacent zero-value windows, gives the same divergence. Extra ordinary or rank constraints can only increase the cost; finite feasibility of those augmented lists is not inferred here.

The result has no quantitative order bound or residual-size estimate. Fixed-a divergence and the large-a diagonal construction have different quantifiers and are compatible. The theorem does not classify noncompact completed corrections or exclude any κ.

## Direct field and adjoint sector

The [sublinear field theorem](../output/sublinear-output-field.md) keeps the complete canonical denominator sum. Ordinary row masses and g cancel its continued central and rank terms. The remaining entire kernel retains an output factor e. Choosing input radius a²/(D+1) and using every ordinary moment yields a rate tending to minus infinity on 0<e≤D(a)=o(a), both pointwise after division by e and in the full physical Hilbert norm. The assumptions cover the fixed and diagonal thermal families and the balanced angular correction. This concerns the direct field R_Cf, not the inverse response.

The [constrained frame theorem](../output/constrained-frame-transfer.md) separately estimates actual adjoint Taylor coefficient rows in the full input spin space. Their input-energy truncations are matched Hilbert polynomials, with the scalar endpoint treated before norm integration. Each fixed finite independent coefficient sector has normalized distance exp[−.72a log a+O(a)] from the ordinary matched space. Raw column estimates also hold for output spins o(a), uniformly in coefficient order. A growing normalized sector additionally requires the actual smallest positive Gram eigenvalue; raw columns can themselves be tiny.

The exact inverse on the matched complement is the inverse of the canonical spectral frame after quotienting by the matched spectral image. This retains the coupling removed by a mere restriction of the positive form. A forward-kernel Gram criterion provides another sufficient estimate, still unevaluated. The actual frame contains both Eisenstein and cusp contributions: a four-row arithmetic packet is invisible to the former, and infinitely many such directions survive every finite matched list. The packet is not asserted asymptotically near-null, but prevents dropping the cusp term from a uniform lower bound.

## Seed comparison and review

The bounded [seed comparison](protected-band-energy.md) checks a proposed small-band correction and identifies it exactly as the existing Schur lift. Retaining the negative block term makes shrinking the protected band unnecessary: B=a/5 already gives root-energy rate below 2π−.28. This does not improve feasibility; the actual annular output is g+Sr, not the reserve-controlled seed r. The zero-shell low seed already has cheap remote energy, and no strict annular improvement is established. The comparison remains in work.

All four canonical notes received independent full written reviews and root reviews. The root review of the frame note cross-checked the archived cusp and scalar features, complete Gram identity, rank correction and arithmetic packet domain. The fixed-p proof uses the published NIST complex uniform asymptotic statement, inspected against the primary formula and its sector qualification. Exact seed-comparison arithmetic was replayed. No growing Gram matrix, actual source quadrature, optimizer root, inverse operator or spectrum was numerically evaluated.

The next bounded tasks quantify p dependence in the thermal construction, seek a finite computable separation certificate from completeness, and examine the screened observations controlling g+Sr. A small linear-spin Cauchy extension is also being investigated, with no inferred normalized inverse consequence. Natural commits preserve reviewed results; they do not complete the research objective.
