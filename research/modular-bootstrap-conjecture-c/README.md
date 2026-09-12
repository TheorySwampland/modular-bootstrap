# Conjecture C exploration

The exploration studies the all-spin Virasoro primary gap for the complete discrete integer torus spectrum class specified in [ENTRY.md](ENTRY.md) and the authoritative [source definition](input/source/notes/conjectures/conjectures.tex). Throughout, each chiral central charge is \(c\), so the total central charge is \(2c\).

The target is

\[
\limsup_{c\to\infty}\frac{G_{\mathrm{torus}}(c)}{c}\le\frac1{12}.
\]

## Status

The [reviewed result](output/result.md) records ongoing progress on 2026-09-12. Conjecture C remains unresolved: no complete-class proof or admissible fixed-margin counterexample has been established. The verified literature bound remains stronger than the new radial certificates.

A global reassessment identified excessive investment in restricted functional and compensation families. Their completed results are retained, and further variants are paused. Current priorities are the missing physical upper estimate for the modular remainder and exact integer feasibility with a shared boundary-control schedule. Neither requirement has been proved; the [handoff](output/result.md#remaining-gap-and-next-direction) states the next evidentiary requirements.

## Record

* [Input](input/README.md) contains the fixed statement and source snapshots. It is preserved unchanged.
* [Research log](work/research-log.md) records decisions, progress, and the next unresolved question.
* [Thermal control](work/thermal-control.md) gives the exact first-moment identity, uniform vacuum bound, elliptic absolute-mass asymptotic, and quantified tail estimate.
* [Rotating control](work/rotating-route.md) derives vacuum control under a violating gap at unequal left and right temperatures, a restricted heavy spin-window entropy law, and exact odd derivative constraints without parity or a twist gap.
* [Individual spin law](work/spin-sector-integer-route.md) proves a thermal asymptotic at each integer spin proportional to central charge in a restricted temperature and rapidity domain, and bounds the tested integer corrections there.
* [Extreme spin](work/exterior-transition-route.md) extends the individual-spin law to arbitrary \(|J|/c\to\infty\) at fixed \(0<y<1/2\), retaining the shrinking saddle width; its forced heavy states do not constrain the gap near \(c/12\).
* [Spin window](work/spin-window-route.md) constructs positive integer spectra with asymptotic gap slope \(1/6\) reproducing the full hot rotating vacuum asymptotic, and identifies the domain of direct vacuum saddles; the spectra fail full modularity.
* [Rotating functional](work/rotating-functional-route.md) uses exact integer-spin localization to exclude common positive odd-Laguerre combinations and a single geometric resummation, including growing-order choices.
* [Mixed rotating degree](work/mixed-rotating-route.md) derives independent rapidity-weight constraints and exact projected multiplication, exhibits its failure to preserve primary positivity, and excludes every finite nonnegative combination of the specified atomic iterates by the full vacuum sign.
* [Signed rapidity](work/signed-rapidity-route.md) extends the iterated vacuum obstruction to every squeeze, rejects common signed profiles of odd highest iteration degree, and identifies necessary overlap in the remaining signed constructions.
* [Source audit](work/source-audit.md) verifies the applicable published baseline and identifies the missing steps in stronger claims.
* [Angular route](work/analytic-route.md) proves the finite elliptic derivative obstruction and an exact integer witness for the second-order truncation.
* [Construction route](work/construction-route.md) proves eligibility obstructions for products, standard orbifolds, finite character spans, and fixed-normalization continuum limits.
* [Infinite completion obstruction](work/infinite-completion-route.md) proves that a candidate needs an infinite separate modular orbit and excludes algebraic, ordinary smooth coarse-coordinate, and nonnegative weighted vacuum-image completions.
* [Spinning seed route](work/spinning-seed-route.md) excludes opening a scalar gap above \((c-1)/12\) with any finite signed set of above-threshold seeds in the standard Keller–Maloney completion.
* [Infinite seed route](work/infinite-seed-route.md) constructs an integer atomic theta completion without the required vacuum, proves an obstruction to its finite vacuum repair, and quantifies cancellation required in a specified infinite-seed regularization.
* [Infinite theta route](work/infinite-theta-route.md) gives an exact delayed integer expansion of the vacuum row and bounds increasing-index integral Weil pairings, with a counterexample to overextending the pairing hypothesis.
* [Indefinite theta route](work/indefinite-theta-route.md) constructs a positive integer modular limit beyond those pairing bounds, identifies its surviving oscillator chiral primaries, and derives coefficient-cone and inertia conditions for a different vacuum completion.
* [Oscillator correction](work/oscillator-correction-route.md) tests signed removal of chiral states, proves an invariant weight-four primary for all enhanced \(A_{N-1}\) automorphisms with \(N\geq4\), and constrains connected-singlet row mixing under uniform vacuum projection.
* [Modular vacuum limit](work/modular-vacuum-limit-route.md) exhibits a modular failure of projection continuity, proves persistence of positive chiral mass in fixed finite-dimensional row spaces that omit the isolated vacuum and characterizes chiral collisions in strict gap families.
* [Signed Hecke route](work/hecke-vacuum-route.md) excludes the exact isolated vacuum from every finite homogeneous signed Hecke construction at covering degree at least two, through a general cycle-product row theorem.
* [Infinite modular row correction](work/infinite-cycle-route.md) constructs a normally convergent signed modular function with both exact Virasoro vacuum rows and proves a negative first thermal coefficient; a locally finite final spectral measure is not established.
* [Integer flux](work/integer-flux-route.md) proves that positivity of the primary distribution in the summable metric-collision class automatically supplies local finiteness, integer multiplicities and all-temperature convergence; both exact rows then give an admissible spectrum.
* [Metric-collision positivity](work/metric-collision-positivity-route.md) excludes the isolated vacuum for compact metric curves with an identifying energy band and shows that accumulating disjoint nonzero-charge endpoint spectra can nevertheless telescope to a positive Narain model.
* [Compact row positivity](work/compact-row-positivity-route.md) excludes every small positive scalar perturbation of the compact metric sequence and constructs shear corrections with the exact rows and a larger empty low-energy band.
* [Algebraic collision](work/algebraic-collision-route.md) controls shrinking spectral tests using algebraic separation and exponential transport, proving a negative dimension-\(1/2\) primary test for the specified dyadic shear repair.
* [Background row seed](work/background-row-route.md) gives a nonzero-background rank-two row pair with charge gap above \(1/2\), constructs compact exact \(\theta_M\) seeds for every index, and proves their signed modular completion has both isolated vacuum rows.
* [Background positivity obstruction](work/background-positivity-route.md) proves a negative primary shrinking-test limit \(-4K\) for the optional improved first metric in the exponentially bounded dyadic completion.
* [Mixed row overlap](work/row-overlap-route.md) derives the primary coefficient \(H-K^2\) after level-one row cancellation, quantifies the bilateral seed deficit, and states the local hypotheses needed for infinite sums.
* [Explicit row compensation](work/row-compensation-route.md) constructs four Narain seeds with zero combined chiral rows and positive mixed compensation, then proves that adding this correction to the unreplaced uniform completion still gives a negative primary test.
* [Compensation tower](work/compensation-tower-route.md) proves convergence and zero chiral rows for weighted small-boost towers, but excludes every nontrivial signed tower in that class from being positive or repairing the unreplaced uniform completion.
* [Varying radius](work/varying-radius-route.md) proves exact duality and uniform convergence bounds, then excludes nonnegative escaping towers from repairing a background with a positive empty band; the explicit momentum telescoper has a divergent winding sum.
* [Uniform background obstruction](work/uniform-background-route.md) excludes the unreplaced first metric through an elementary all-index charge classification and another negative primary limit \(-4K\).
* [Mixed evaluation route](work/mixed-evaluation-route.md) proves the \(1/3\) barrier for a fixed thermal evaluation pair plus elliptic derivatives of sublinear order.
* [Exact elliptic basis](work/elliptic-basis.md) derives the allowed Laguerre product space and factorized vacuum row for high-order searches.
* [Fourier product route](work/fourier-product-route.md) expresses the full finite parity-averaged \(S\)-derivative space through rotated Fourier partners, retains the mixed chiral sector, and proves single-product tail restrictions.
* [Fourier quotient](work/fourier-quotient-route.md) expresses the exact null-subtracted vacuum as a positive-weight quotient integral, excludes a positive cone of odd differential words at arbitrary finite degree, and gives a signed cubic finite-gap certificate without a near-C asymptotic estimate.
* [Signed cubic](work/signed-cubic-route.md) determines that family's exact integer-spin threshold and optimized strictly positive-vacuum asymptotic gap coefficient \(2/3\), closing its previously unestimated scale.
* [Fourier experiment](work/fourier-functional-experiment.md) records a bounded search in that space, rejected degree-25 candidates, and independent high-precision sign checks.
* [Linear-order route](work/linear-order-route.md) excludes radial and separable shortcuts at arbitrary finite order and identifies genuinely mixed candidates.
* [Spin coupling](work/spin-coupled-route.md) tests positive angular filters, proves an all-spin canonical energy inequality for one positive vacuum orbit, and identifies the limitation of one resummed orbit generator with a thermal anchor.
* [Angular functional norm](work/angular-norm-route.md) computes the full modular Gram operator for finite angular bandwidth and proves exponentially small Rayleigh quotients as that bandwidth grows on intervals reaching below height one.
* [Fundamental-domain primary positivity](work/cap-positive-functional.md) proves that an ordinary weight positive on the entire physical primary tail must vanish below height one, even with signed height cancellation and an added cold component.
* [Linear-order experiment](work/linear-order-experiment.md) records the mixed-polynomial LP campaign and its numerical and continuum-positivity limitations.
* [Conditioning experiment](work/elliptic-conditioning.md) improves the high-order numerical basis and independently rejects the resulting candidates at 80-digit precision.
* [Fixed-subspace cut experiment](work/elliptic-cut.md) adds the negative points without changing coefficient coordinates and removes the degree-48 trial's apparent positive vacuum action.
* [Crossing completeness](work/crossing-completeness.md) reconstructs global modularity from local crossing and one thermal moment, and proves completeness of the hierarchy for a closed positive-measure relaxation.
* [Global primal reassessment](work/global-primal-reassessment.md) gives an exact shared-schedule criterion preserving strict chiral exclusion, and a high-gap finite-jet family that exposes the missing boundary uniformity; neither result supplies full-class feasibility.
* [Global integer correction](work/global-integer-correction.md) proves cumulative-order rigidity above the threshold, necessary thermal accuracy for bounded energy corrections, and failure of a general Banach inverse in the tested norm. Exact Eisenstein packets also show that convergence in every fixed modular Sobolev norm does not control local spectral variation or preserve coefficient positivity near a continuous threshold reference.
* [Hecke wave constraint](work/hecke-wave-route.md) applies the known cuspidal Hecke–wave operator to ordinary primary measures. Every sufficiently high-gap target must supply an explicit nonzero low-spin cuspidal density; transported integer target measures retain signed integer masses. The condition does not bound the cusp norm or exclude an infinite Maass correction.
* [Fixed finite jet](work/finite-jet-route.md) constructs exact positive integer witnesses for every fixed order of the full mixed \(S\)-jet and proves sharp supremal gap slope \(1/6\) at every fixed order at least three.
* [Growing modular jet](work/growing-jet-route.md) gives a uniform explicit gap-loss bound in a small linear order range and proves sharp integer-relaxation slope \(1/6\) for every sublinear derivative schedule eventually at least three.
* [Linear reference moment](work/linear-jet-moment-route.md) bounds the support floor when every moment of the continuous vacuum reference is fixed at linear order, supplies a real-spin quadrature lower bound, and shows why these localizers do not bound the actual modular jet.
* [Actual odd radial constraint](work/linear-odd-crossing-route.md) excludes nonnegative higher monic odd-Laguerre coefficients with arbitrary first-row tuning for \(g\leq2a\) once \(4\pi a\geq10000\), at every finite degree, and proves a separate necessary sign-change condition for \(a>2\).
* [Signed radial resummation](work/signed-radial-resummation-route.md) constructs a valid moving-temperature cubic certificate with leading gap coefficient \(1/6\), proves restrictions on that polynomial-Gaussian family, and gives a growing-degree primary-sign criterion; the published baseline remains stronger.
* [Linear root floor](work/root-floor-transform-route.md) proves the sharp uniform minimum-root criterion \(R\geq2sd\) for nonnegative inverse-transform coefficients, with an explicit coefficientwise lower bound and a linear-degree primary-sign application.
* [Small simple root](work/small-root-transform-route.md) permits a sign-transition root \(r=2s\) with sufficiently large paired roots, but derives vacuum restrictions and necessary degree and root scales for reaching C through the threshold \(x\geq r\).
* [Growing radial certificate](work/growing-radial-certificate-route.md) controls the full vacuum and primary tail for a positive linear polynomial-degree range, yielding an eventual bound \(\Delta_1\leq(1/6-1/30000)c\); the verified published baseline remains stronger.
* [Radial edge](work/radial-edge-route.md) gives a reviewed proportional-degree certificate with coefficient \(181/1200\), still weaker than the published baseline, and a \(5/7\) limitation on the prescribed root threshold of its fixed repeated-root profiles.
* [Signed quadratic packet](work/even-packet-route.md) excludes arbitrary real quadratic tuning of one squeezed odd-Laguerre seed below slope \(1/6\), for bounded rapidity and sublinear seed degree, including a sufficiently small linear degree range.
* [Coupled quadratic packet](work/overlapping-packet-route.md) extends that obstruction to any fixed finite set of distinct rapidities by an exact common positive comparison, with arbitrary real coefficients and sublinear seed degrees.
* [Coalescent quadratic comparison](work/coalescent-comparison-route.md) and its [degree extension](work/coalescent-degree-route.md) cover odd seeds of degree \(o(\sqrt a)\) at fixed rapidity offsets of order \(a^{-1/2}\), using exact positive mass and first-row matching on integer-spin labels.
* [Quantitative crossing](work/quantitative-crossing.md) bounds finite-order crossing errors on an explicit complex domain, with a rationally verified example at derivative order \(\lceil4c\rceil\).
* [Chiral boundary limit](work/chiral-boundary-limit.md) constructs strict integer finite truncations converging to a modular chiral limit, demonstrating the remaining nonclosure at fixed central charge.
* [Angular integral route](work/angular-integral-route.md) proves a local spin law and a necessary exponential modular-remainder rate for a hypothetical counterexample.
* [Remainder rate](work/remainder-rate-route.md) localizes the full rate to a compact region and expresses a weaker sufficient criterion using an exact scalar norm identity.
* [Scalar positivity](work/scalar-positivity-route.md) strengthens the necessary projected norm rate through a bounded functional with a sign fixed by the spectral gap.
* [Growing scalar functional](work/growing-scalar-route.md) improves that rate with order proportional to \(c\), including the full coefficient cost and an exact transfer from the positive denominator-one orbit.
* [Scalar variational ceiling](work/scalar-variational-route.md) bounds what that denominator-one mechanism can certify and proves equivalence with the exact operator norm on each fixed compact height interval.
* [Physical overlap](work/physical-overlap-route.md) extends that ceiling to the full scalar vacuum completion and constructs a gapped integer comparison spectrum that passes angular positivity but explicitly fails another rational cusp.
* [Rational cusp route](work/rational-cusp-route.md) gives uniform rational-grid and arc estimates, then constructs positive integer spectra satisfying any fixed finite collection of sufficiently hot cusp evaluations exactly.
* [Rational arc model](work/rational-arc-model.md) repairs a finite-denominator density with positive spin packets and reproduces leading profiles on finitely many arcs with integer spectra; both comparison models are explicitly nonmodular.
* [Cusp coupling](work/cusp-coupling-route.md) determines the sharp gap slope of the fixed finite cusp system with the exact thermal derivative and thermal anchors, and excludes every nonnegative additive repair of the specified finite-denominator continuum from attaining absolute thermal precision at sufficiently small fixed height.
* [Moving anchor](work/moving-anchor-route.md) proves that one thermal anchor together with the exact first derivative retains sharp slope \(1/6\) as the anchor approaches the self-dual point at any positive rate, and constructs some growing coalescing collections with the same limit.
* [Scalar crossing route](work/scalar-crossing-route.md) quantifies the negative scalar-density correction required below a violating gap and audits the remaining source assumptions.
* [Integral scalar functional](work/scalar-functional-route.md) proves decay and exact-cancellation obstructions for specified radius and height integral classes, and records a failed Gaussian smoothing attempt.
* [Theta scalar functional](work/theta-functional-route.md) constructs an exact noncompact annihilator, computes its primary action, and proves the ordinary vacuum divergence at \(c\geq7\).
* [Smooth scalar converse](work/hardy-scalar-route.md) identifies a radial Fourier self-dual function and bounds the large-height exponential rate of smooth exact annihilators.
* [Scalar cusp control](work/scalar-cusp-route.md) proves a fixed-central-charge scalar asymptotic and the exact weighted-integrability conditions for ordinary full-scalar action.
* [Integrable scalar converse](work/integrable-scalar-route.md) proves critical obstructions at both height endpoints, excludes vacuum-only subtraction with absolute nonvacuum height interchange at \(c\geq7\) under one cold exponential moment, and proves divergent spectral tails for nonzero real exact annihilators in that moment class with one sign near zero.
* [Theta source audit](work/theta-source-audit.md) gives a weaker-regularity endpoint product bound and distinguishes ordinary scalar identities from subtracted or continued source formulas.
* [Integer transform route](work/integer-transform-route.md) gives an exact quadratic integer floor, tests its modular upper envelopes at long times, and excludes a directly transformed half-unit count through both tail signs and actual spectral divergence; the primary counting measure is also not tempered.
* [Signed integer cusp test](work/integer-cusp-rigidity-test.md) constructs exact modular perturbations with signed integer primary support approaching slope \(1/8\) and arbitrarily large noncuspidal projection, preserving the vacuum and chiral rows; explicit negative coefficients isolate the missing positivity condition.
* [Nonlinear integer constraint](work/nonlinear-source-route.md) proves sharp thermal mass-and-energy and two-temperature inequalities, quantifies their exponentially small correction under a violating gap, and checks selected current primary sources.
* [Newton integer test](work/newton-integer-route.md) characterizes integer thermal measures by an infinite coefficient-sign hierarchy and proves a sharp automatic-positivity range that grows exponentially under a violating gap.
* [Spin-graded integer test](work/graded-integer-route.md) characterizes joint dimension-and-spin integer mass by exterior coefficients, while proving automatic positivity of every fixed spin-modulus projection through subexponential degree under the modular angular law.
* [Individual graded spin](work/graded-spin-saddle-route.md) proves a positive asymptotic for each total-spin exterior coefficient in a compact tilted domain through a controlled growing degree, using the exact mean, mass and variance.
* [Dense exterior saddle](work/dense-exterior-route.md) extends individual and folded coefficient positivity to \(kL/M\leq\vartheta<1/2\) under the stated saddle conditions, doubling the sufficient exponential degree rate while retaining the exact fugacity function and Hessian.
* [Growing spin modulus](work/growing-modulus-route.md) proves exact angular mixing and automatic projected exterior positivity when \(m\leq\eta\sqrt{ak}\) and \(k^2L/M\to0\), including compatible exponential modulus and degree schedules.
* [Sharp third thermal moment](work/third-thermal-moment-route.md) proves the exact capped integer lower boundary for three masses, including countable spectra, and quantifies its correction beyond Cauchy–Schwarz.
* [Numerical illustration](work/elliptic-witness.md) supplies a standard-library Python experiment, saved integer multiplicities, and explicit residuals for an elliptic truncation.
* [Verification](work/verification.md) distinguishes independent proof review, numerical evidence, and source-integrity checks.
* `work/` contains derivations, source checks, and rejected approaches.
* [Result](output/result.md) is the canonical statement of established progress, limitation, and continuation.

## Scope

A positive result must apply to every sufficiently large real \(c\) and every admissible spectrum, without extra parity, twist-gap, sparsity, OPE, or higher-genus hypotheses. A negative result must give a complete admissible sequence at unbounded central charge with a fixed positive excess over \(c/12\). Finite derivative constraints, numerical extrapolation, and continuous spectral densities do not meet either requirement.

No nonidentity chiral primary means each nonvacuum \(h,\bar h>0\); a positive uniform lower bound on twist is an additional condition unless proved from the other assumptions.
