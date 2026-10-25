# Research log

## 2026-10-20: initial exploration

The root `ENTRY.md` and both input documents were read in full. The working tree was initially clean at `5803a1d`. The cited prior research summaries were consulted as research records, with their assumptions retained. No input file, repository instruction, or other research unit was modified. The task is the full sharp limsup problem, not optimization of a particular sufficient construction.

Parallel routes investigated universal upper bounds, integrality transfer, and charge-changing constructions. The root route developed uniform approximate crossing. Many standard proposals were already covered by the cited prior work; those were treated as inherited obstacles rather than new results. Independent review was kept minimal as required by the entry.

New record:

* [Compact charge window and finite repair obstruction](integrality-transfer.md): a finite integral approximation criterion with charge varying inside a compact window; impossibility of positivity-preserving finite repair of arbitrary discrete real spectra.
* [Relative crossing](relative-crossing.md): uniform exponentially small relative crossing on a two-dimensional patch for positive finite integral spectra with gap slope tending to $1/8$, above the exact universal bound.
* [Logarithmic derivative barrier](upper-bound.md): exact integral finite-jet feasibility through order $(\log a)/40$, uniform in sufficiently large real $a$.
* [Reduced-Hecke normal form and vacuum charge lift](construction-route.md): no new charge from finite signed reduced-Hecke combinations; a distinct conditional charge-lift route with a necessary denominator cost.

The relative-crossing constants were checked with exact rational arithmetic: the nonzero translate exponent is below $0.506$, $1.485-\sqrt2>0.07$, and the resulting exponent exceeds $0.4$. Proofs are analytic; no claim is made that exponentially many rounded nodes were enumerated. The new deductions await separate independent review.

Targeted literature searches found the cited HMR analytic bound and the 2026 numerical primal work, but supplied no matching theorem used in this batch. The input hierarchy remains authoritative; search absence is not taken as a proof of open status. A primary source consulted for the Hecke formula is linked in its note.

The exact objective remains unresolved, and the goal stays active. In particular, there is no newly constructed member of $\mathcal U_c$ and no improvement to the unconditional interval $1/12<\gamma_{\mathbb Z}\le0.116837$.

## 2026-10-20: linear-order synthesis

The initial record was committed as `f922c11`. Combining the relative-crossing construction with the derivative route exposed a stronger mechanism: the positive reference approximates the S-vacuum exponentially well on a fixed complex temperature neighborhood. Cauchy's formula preserves this small moment error through linear degree, avoiding the Gaussian approximation error that restricted the first proof to logarithmic degree.

The [moment-reserve theorem](moment-reserve.md) supplies a positive correction on integer spin rows. Carving a constant thermal density and replacing it by a positive Gauss–Legendre rule leaves explicit movable anchors. Its inverse moment matrix costs only $e^{O(N)}$. The [linear-order theorem](linear-jet.md) uses these anchors to absorb the moment discrepancy, then rounds a finite positive quadrature to integer multiplicities and restores the exact moments with exponentially small energy shifts.

At $\kappa=1/2$, the resulting finite spectra satisfy all total-order S derivatives through $\lfloor a/50\rfloor$, with exact unit scalar gap, positivity, integer spins, uncensored support and cutoff $4a$. This gives a full self-dual-jet obstruction at order proportional to $c$, stronger than the initial logarithmic result. For every fixed $\kappa<1$, a positive proportionality constant follows by choosing smaller neighborhoods and core parameters. The gap slope $1/8$ in the explicit case is still excluded for exact modular spectra.

A Cauchy remainder argument also gives the same spectra relative crossing error at most $e^{-a/100}$ on $|x|,|y-1|\le10^{-5}$. This combines exact linear-order jets and a whole-patch exponential estimate in one construction, rather than two separate examples.

The root integration checked the interfaces between the complex error, normalized versus unnormalized thermal reserve, Gaussian anchor, and fixed-spin energy-shift Jacobian. The executed [rational constant check](verify-constant.py) establishes a cutoff error exponent above $0.44$, a reserve and frame loss below $0.249$, inverse-Jacobian loss below $0.12$, and rounding error exponent above $9.24$. Local documentation links and whitespace were checked. These checks do not constitute independent review of the new analytic proofs, and no finite positive spectrum was numerically enumerated.

The strongest bound on $\gamma_{\mathbb Z}$ is unchanged. The next substantial progress must supply an exactly modular infinite spectrum at a better slope or a sharper universal exclusion; further finite feasibility alone cannot substitute for either requirement. The compact charge-window criterion and signed-vacuum lift remain concrete unresolved construction targets.

## 2026-10-20: universal exclusion and exact modular operation

The preceding synthesis was committed as `a7848bd` and synchronized with the remote. The entry was reread in full after continuation. This batch directed the three routes toward an actual universal improvement, an infinite signed-vacuum completion, and exact smoothing of a given admissible real spectrum.

The [improved upper theorem](upper-improvement.md) proves $\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le0.11683581$, improving $0.116837$ by $1.19\times10^{-6}$. New rational scales, contour boundary, mixing parameter, and endpoint weights fit inside the inherited global strength boxes after scaling. The changed primary damping stays above $1/(2\cdot10^6)$, the mixed-real coefficient stays above $17/64$, and all endpoint donor margins exceed $1.8\times10^{-10}$. The [scalar interval script](upper-improvement.py) returned `PASS` at 130 decimal digits and recorded its full output and imported-source hashes in [JSON](upper-improvement.json). The accepted global covers were not repeated. Their explicit hypotheses, the HMR kernel premise, the complete vacuum sign, the real pieces, the endpoint layers, and the exact unbounded high-primary formula are tracked in the new proof. No effective overall charge threshold is claimed.

The [vacuum-lift theorem](vacuum-lift.md) constructs an exact modular signed-polar bridge with source $V_{a+\delta}-MV_a$ and a positive integral uncensored remainder with a prescribed unit scalar gap. For fixed sufficiently small $\kappa>0$ and $\log M=o(a)$, the choice $\delta=\log(4M)/(\pi\sqrt{2\kappa})$ is sufficient. The key comparison is uniform all-spin domination of the old leading reference by the new one. The signed initialization adds only $\log(1+M)$ to the accepted strict exponential error estimates; the infinite tail has no growing $M$ loss. Combining with a rational input proves leading-slope transfer in this small-gap interval. It neither supplies denominator control for arbitrary real spectra nor improves the already realized lower interval.

The [smoothing theorem](asymptotic-transfer.md) proves that the sign-averaged Lorentz action on the complete numerator measure commutes with modularity. Its direct proof uses the hyperbolic wave equation and analytic continuation in the boost parameter; it does not assume a Fourier transform of the imaginary vacuum. Bounded averaging makes positive-gap primary spectra continuous, preserves uncensored support and all-temperature convergence, and loses at most the factor $e^{-2T}$ in the shifted gap. A zero threshold atom, if present, remains an atom. The vacuum is altered. A new canonical vacuum at charge $a+o(a)$ dominates the leading polar S-density away from polynomially thin spin-edge strips, but the leading correction is negative at the edges. The actual smoothed primary reserve might compensate it; the required quantitative edge and infinite integerization estimates remain missing.

Integration checked the concrete changed interfaces and corrected the smoothing statement for a possible zero atom. The primary large-spin source was consulted for the precise scope of its fixed-charge shrinking-window theorem; no charge-uniform estimate was inferred. These integration checks are not a separate independent review. Only this research unit was modified, and no input or repository instruction was changed.

The sharp determination is still unresolved. The stronger one-sided upper bound is the current progress on the main objective. The remaining useful construction targets are higher-gap signed completion, quantitative edge control for the smoothed input, or an all-accuracy compact-charge hierarchy. Further finite-jet feasibility and scalar fine tuning alone are unlikely to close the upper–lower gap.

## 2026-10-20: stronger angular estimate and tail completion

The preceding batch was committed and synchronized as `5ec67a1`. The entry was reread in full, and the worktree was clean at the start of this continuation. The previous goal turn made substantive progress through a universal exclusion and exact modular operations; the sharp objective remains unchanged.

The [new angular theorem](upper-next.md) improves the universal bound to $\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le0.11674782$. The main change is a full-domain primary angular estimate $S<33/20$, replacing $S<1.9$ for the same shape family and independent strength box. The executed Arb cover accepted 819,423 rectangles, with zero pending, and retained the accepted infinite Fourier-tail enclosure. A separate exact-rational check verified the recorded leaf bounds, partition geometry, and source hashes. The compressed rectangle stream is retained as evidence. This was a targeted check of the new cover, not a repeat of the accepted analytic proof.

The larger scale $L_3=1.236$ requires the real derivative estimate $M^+\ge r+z/160$ in place of $z/96$, and a modified endpoint-layer width. The [full-box scalar certificate](upper-next.json) passed at 130 decimal digits. The [proof](upper-next.md) carries those altered constants through the complete vacuum, primary contour, real integrals, endpoint donors, and exact high-dimension channel formula. It retains the same accepted HMR kernel premise and supplies no effective overall charge threshold. The reduction from the previous bound is $0.00008799$; exploratory sampled extrema are explicitly excluded from the proof.

The [edge analysis](edge-transfer.md) first identified the precise pointwise-positivity demand after Lorentz smoothing: its edge coefficient is dominated by original twist proportional to spin, rather than bounded twist, and the required comparison is one-sided and exponentially accurate. The known fixed-twist theorem cannot establish that comparison, even with sparse charges or slowly shrinking boost width.

The subsequent [boost-tail moment theorem](boost-tail-reserve.md) bypasses the pointwise demand. If $A>ae^{2T}$, the new vacuum's rate is uniformly larger than the boosted old rate. On each sufficiently high cell, the source's weighted polynomial inequality costs only powers of the degree. It therefore supplies the positive variation reserve through degree $O(a+E)$, including spin-edge cells with a thin negative region, and a movable endpoint of integer mass. The proof covers the full canonical correction, finite compact repairs, and an added positive boosted input. A compatible complete-repair tail envelope is identified. The remaining issue is controlled finite initialization; a large finite repair can push the eventual threshold farther out.

The [quantitative lower-bound interface](quantitative-lower.md) proves a separate full tail-transfer theorem with the spin-dependent reference envelope. Any finite exponential constant in the accepted short-cell error estimate suffices, because the tail degree is chosen afterward. This removes the need for the upstream numerical constant $373000$, while the accepted signed unit-weight theorem supplies integerization. The $\kappa=0.142351$ conclusion remains conditional on the quantitative shaped initialization. An unspecified extra $e^{CB}$ loss changes its leading exponent and cannot be hidden in a large-charge threshold; the recorded numerical margin is far too small for that inference.

The [actual-input reserve](input-reserve.md) is uniform over arbitrary admissible real spectra with a fixed positive proportional gap. On $a\le E\le9a$, each row $|J|\le a/2$ has a thermal moment interior through degree $\lfloor2a/5\rfloor$, and the joint moment version reaches bidegree $\lfloor a/5\rfloor$. The proof uses the exact input's self-dual thermal cap, complex modular comparison, Fourier extraction, and explicit positive Gaussian anchors. Its row coordinate is consistently the raw $E/a$: the $30^N$ inverse correction and $9^N$ tail loss leave a positive rate margin $0.509524788\ldots$. It also gives an ordinary-polynomial variation reserve. The full modular response of the resulting long-band designs is still unbounded by the required estimate; the note records the precise correlated residual target and a stronger sufficient kernel approximation test. Neither the source's short initial band estimate nor its unit-width tail estimate is applied outside its scope.

A fresh cross-field search examined [finite-rank Lee–Yang/Fourier-quasicrystal constructions](quasicrystal-route.md), including the October 2026 classification preprint. The direct ansatz is excluded by fixed-charge growth: every admissible spectrum has $\limsup_{R\to\infty}R^{-1}\log\sum_{E\le R^2}d=4\pi\sqrt a$, whereas those positive measures are tempered. The note proves this elementary growth statement and keeps the separate imaginary-root obstruction restricted to its square-system hypotheses. This does not exclude auxiliary use of such algebraic systems or change a gap bound.

The main quantitative progress is the new upper bound. The construction results narrow the unresolved step to finite initialization, rather than leaving spin-edge pointwise positivity as a necessary obstacle. The lower slope is unchanged, and neither an extremal sequence nor equality of the integral and real asymptotic slopes has been proved.

Root integration checked the altered proof interfaces, the raw energy and scaled spin coordinates in the input reserve, and the distinction between a finite moment representation and a modular completion. The input-reserve exponent margins passed an exact rational Taylor check; ten local Markdown link sets and the batch whitespace check passed. The accepted continuous-domain proofs and already passed new angular/scalar certificates were not rerun. These checks do not constitute an independent review of the analytic construction deductions.

## 2026-10-20: quantitative initialization closure

The preceding batch was committed and synchronized as `e2c7612`. The entry was reread in full after continuation and again after context restoration. The new work targeted the remaining shaped initialization, the full response of integer designs, and a different upper-functional shape family. The main sharp objective remains unchanged.

The [shaped-inverse theorem](shaped-inverse.md), with the [directional propagation lemma](shaped-propagation.md), closes the quantitative premise left in the earlier lower-bound interface. For every $q>4\pi$, a sufficiently thin complex ellipse followed by a sufficiently long fixed observation interval suppresses the accepted inverse's unspecified finite exponential constant. The scalar differential operator $2E\partial_E-1$ removes the square-root term before complex polynomial propagation, so it introduces only polynomial losses and does not double the directional coefficient.

The new threshold anchor uses every old spin row over its full observation interval. Its normalization is positive by the scalar response at the origin. A Schur-complement energy identity controls the full completed anchor, including the direct seed density. A local analytic approximation turns exterior integral control into a uniform all-spin pointwise estimate with loss $e^{O_M(B/\log B)}$. The normalized input response and the completed anchor have reciprocal normalization factors, which cancel in their product. The argument never reapplies a worst inverse norm after that cancellation.

The actual anchor differs from the upstream fixed-$10^{16}$ anchor, but the shaped band and exact ordinary-measure identities are unchanged. Its observation parameter is chosen once, before the large-charge limit. The new loss is $e^{o(a)}$, which fits inside the retained finite initialization certificate's strictly negative rates. In particular, its complete nonraw rate is less than $-2.3994\times10^{-9}$. The finite multiplier, gauge, and inclusion certificates are unchanged and were not rerun.

Combining this initialization with the accepted source's canonical estimates and the [previous tail-transfer theorem](quantitative-lower.md) proves exact integral spectra with shifted gap $\kappa a$ for every fixed $0<\kappa\le0.142351$ and all sufficiently large real $a$. Hence the lower bound is now

$$
 \gamma_{\mathbb Z}\ge\frac{1.142351}{12}
 =0.095195916666\ldots.
$$

The earlier additional shaped-initialization premise has been discharged by a new derivation. The proof remains relative to the explicitly accepted v2 source; the new analytic bridge has not received a separate independent review, and it gives no effective charge threshold. This is a numerical lower bound on the full integral class, not only on a finite approximation.

The [quantitative signed lift](quantitative-lift.md) extends the earlier closure theorem to the same range $\kappa\le0.142351$. All signed-source initialization costs gain only $\log(1+m)=o(a)$, while the reference remains between one half and one times the new vacuum reference. Thus the infinite tail has no growing amplification loss. The result preserves rational-input gaps in this range at sublinear charge cost, but does not supply common-denominator control for arbitrary real spectra or equality of the two asymptotic slopes.

Root integration read the new propagation and complete-anchor arguments, checked the changed scalar and support interfaces, and derived the signed-source corollary. No separate foundation audit was added. The upper bound at this batch remains $0.11674782$ while the new shape certificate is in progress. The sharp constant and a matching spectral sequence remain unresolved.

## 2026-10-20: new shape and correlated initialization

The quantitative lower-bound closure was committed and synchronized as `f364116`. The completed new [five-shape upper theorem](upper-shape.md) now proves $\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le0.11657991$, an improvement of $0.00016791$ over the preceding bound and $0.00025709$ over the accepted $0.116837$ benchmark. This changes the multiplier centers and widths, rather than only tuning scales in the old family.

The new primary, vacuum, and mixed-real continuous covers accepted 2,703,677 rational rectangles, 114,551 rational rectangles, and 102 real intervals respectively, with zero pending regions. Each angular leaf includes the exact Fourier-tail bound. The first primary pass reached its five-million-node limit with pending rectangles; it was resumed only on those rectangles after replacing the expanded real denominator by its exact sum-of-squares form, with separate rigorous $E_4$ and $D$ tails. The completed record preserves both producer hashes and the original driver. The compressed primary rectangle archive is approximately 84 MiB and is retained as certificate evidence.

The full rounding-box scalar certificate passed at 130 decimal digits. It checks primary and vacuum signs, roots, nomes, positive damping, and every endpoint donor. The new real derivative bound $M^+\ge r+z/480$ is carried into the endpoint-layer width. The complete-vacuum saddle rate exceeds $0.086$, its negative real piece stays below $0.07$, and each weighted donor margin exceeds $2.6\times10^{-8}$. The all-dimension proof retains the accepted HMR positive-kernel premise, Barnes estimate, and absolute swapping theorem. It includes all real dimensions in the unbounded high-primary region and all sufficiently large real charges, without an effective charge threshold.

The search also produced a useful variational formulation: at fixed prospective vacuum saddle, stationarity, angular damping and mixed-real positivity are linear constraints on a positive measure over shape parameters. The reflected stationary identity converts the vacuum root to the candidate gap. A generic cusp calculation gives positive total gain for sufficiently small three-scale endpoint cycles, so those cycles are not a generic additional barrier to optimizing the shape measure. A sampled dictionary LP missed a narrow angular peak; its record is retained as an unsuccessful numerical candidate, not as evidence for the bound.

The [boost initialization refinement](boost-initialization.md) proves that $A-ae^{2T}=D\log a$ supplies the raw moment reserve on every cell above a fixed proportional gap. It retains the increasing Cardy weight inside the polynomial estimate. The note records the precise normalized budget for a complete finite repair and shows that a remote continuous anchor need not be frozen by a large protecting cutoff. It also improves the actual-input row reserve to a band ending arbitrarily close to $4a/3$, with a smaller degree and central-spin range, and proves stability under exponentially narrow smoothing. This isolates the missing transfer step as a controlled finite replacement, rather than an uncontrolled raw tail threshold.

The [correlated design theorem](input-response.md) uses the actual input's thermal Gram matrix. Midpoint quantile rounding followed by small motions of those same unit atoms matches all half-thermal polynomial moments through degree $\lfloor a/5\rfloor$. A primitive test basis makes the Jacobian exactly the Gram square root and avoids an unnecessary inverse-derivative loss. Individual motions are at most a polynomial times $e^{-14.1169712768a}$; aggregate transport has rate $11.7910702831$. Anchoring the primitives at the upper endpoint and adjusting their targets removes the integer-row-mass hypothesis: each row count may be rounded to the nearest integer, and the bounded mass defects leave these rates unchanged. The finite band may enlarge by the exponentially small motion. The complete response estimate retains the inverse, direct anchor and mass-defect threshold term. At cutoff $10a$, it would close if their combined exponential coefficient were below $1.0344873338$ per cutoff, which remains unproved.

The [deflation calculation](deflation.md) shows that exact matching of near-null inverse modes and one threshold-response function removes that unknown loss. There are at most $O(a^2)$ such modes, but the polynomial reserve alone cannot be extended to arbitrary analytic functions; a counterexample makes that logical limit explicit. A Bessel/Chebyshev coefficient calculation also excludes the proposed uniform raw-kernel polynomial approximation at degree $0.4a$. This does not exclude cancellation in the complete response or correlated choices.

The [shaped energy sharpness result](shaped-sharpness.md) proves that the directional coefficient $4\pi$ is optimal for the actual inverse-column and full nonraw-seed energy norms when the coefficient must work on every bounded normalized input domain. The scalar negative-energy column has a positive first-denominator lower bound, and zero-band anchors are exactly orthogonal to the inverse part in the positive energy form. The conclusion is explicitly not a lower bound for the physical exterior response on the particular initialization chart. The note records a source-dependent convex quadratic objective that keeps the clearing-plus-compensation correlations before taking a norm, providing a distinct target beyond the harmonic-envelope mechanism.

Root integration read the new proofs and certificate summaries, checked their changed interfaces, proposed and integrated the arbitrary-mass extension, and clarified the primitive-basis span, the separate raw response and the now-proved shaped-column premise. Local links and staged whitespace were checked. No duplicate continuous cover or additional independent review was run. The numerical bracket now reads

$$
0.095195916666\ldots\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}\le0.11657991.
$$

The sharp determination remains unresolved. The lower construction's harmonic-envelope ceiling and the upper shape optimization leave a substantial gap. The most useful next targets are sharper complete-column behavior or a different initialization mechanism on the lower side, and the positive-measure variational problem on the upper side.

## 2026-10-20: actual-input augmented reserve

The preceding bound and auxiliary batch was committed and synchronized as `90b8e46`. The entry was reread in full for the new continuation and after context restoration. Work continued on the sharp constant, with the prior numerical bracket retained while a larger upper family was being certified.

The [source-energy dual](source-energy-dual.md) gives an attained optimization and an exact nonnegative residual identity for the compensation box. A nonexceptional optimal row saturates the permitted amplitude between finitely many analytic switching points. The switching equations and sign inequalities certify its global optimality within that box. A dual obstruction here concerns the chosen source-energy budget, not every modular spectrum.

The [explicit spinning source](source-energy.md) gives a different concrete trial at $\kappa=3/20$, $\beta=9/25$, with compensation on $[a/4,7a/20]$ and degree $\lfloor a/3\rfloor$. Its amplitude has a strictly certified exponential margin. Exact row moments remove both continued arithmetic constants and the scalar rank term from its leading source field, and a factorial denominator-tail estimate makes that field explicit. The omitted MWK remainder, unit atom and six anchors have complete root-energy rates below $6.014884$, below the target $12\pi/5$. The leading transported source's inverse energy is still unproved. A focused [ellipse calculation](source-ellipse.md) shows that even the improved transport-degree ceiling and optimized rowwise Bernstein envelope fail at the scalar source endpoint; actual cross-spin quadratic cancellation is still needed. The constant checker passed, including rational strict-margin checks. The anchor parameter is fixed before each asymptotic estimate; no fixed-anchor endpoint estimate is inferred by sending $q$ down to $4\pi$.

The new [joint reserve](joint-reserve.md) puts a linearly growing joint moment family in a narrow band arbitrarily close above $E=a$. It uses local complex chiral-temperature comparison, energy Chernoff tails and a tensor anchor frame. It avoids the full-period Fourier projection that limits the preceding separate-row argument. The theorem applies to the actual real input and forces quadratically many distinct weight pairs in the narrow band. It supplies no per-row reserve or automatic control of Kloosterman spin factors.

A more substantial extension is the [fixed-family augmented reserve](augmented-reserve.md). The [oscillatory crossing identity](spectral-input.md) first proves exact Fourier crossing on Gaussian tests with cosine modulation by entire continuation from chiral thermal crossing. All pairings converge ordinarily. Fourier row extraction retains an essential exterior vacuum integral. At small temperature its actual-reference Gram error has rate $\pi a/(2y)$; the scalar rank contribution is included using a convergent fractional thermal derivative.

For a fixed finite analytic feature family, a nonzero determinant of row jets has definite parity and exponential type. A bounded-half-plane Jensen argument prevents its exponential decay along every large positive radius. Polynomial derivative bounds turn a common nondecay sequence into a reference Gram lower bound on finite distant intervals. There the reference thermal rate is $2\pi a/y$, which dominates the comparison error. Chernoff tails place the resulting actual-input reserve in a finite energy band. This includes the full near-null and threshold-response features, and their derivative family after the scalar singularity is removed.

Quantile rounding followed by a finite Newton correction then gives exact integer designs for compatible finite feature moments. On a diagonal sequence of reservoirs at $E\simeq R^2$, individual energy movements are at most $e^{-4\pi\sqrt aR+o(R)}$ and aggregate transport is at most $e^{o(R)}$. Energy motions cannot correct row-constant relations that disagree with the chosen integer counts. The theorem is at fixed charge, cutoff and feature dimension: no bound on the first usable reservoir, or uniform control as those parameters grow, is supplied.

The [overlapping-band analysis](overlapping-initialization.md) records exact Schur protection and a thin-annulus exponent $q\sqrt{(B+h)h}+o(B)$. Raw shell subdivision does not supply an initialization margin. A separate all-accuracy node theorem identifies a uniform source-specific Newton decrement and curvature criterion. A high-reservoir cascade would converge if its signed-tail coefficients obey $\limsup\log(1+D_n)/C_n<2\pi$, together with stabilized integer counts of uniformly subexponential growth. The fixed-family reservoir theorem does not yet prove that rate or automatic row-mass compatibility.

The [angular note](angular-upper.md) proves a no-parity mixed-temperature cap with explicit gap suppression, an exact two-endpoint positivity reduction for a Laplacian lift, and obstructions to finite rational-angle-only functionals and to improving the row threshold by modular reparametrization plus absolute bounds. Mixed-temperature universality itself is attributed to the existing primary literature. A pair of independent thermal responses $F,G$ gives the concrete new search interface $F+EG'+(E^2-J^2)G''$, beyond the single-seed filter restriction.

Root integration read the new proofs and their changed interfaces, derived the narrow joint reserve, and updated the earlier deflation status to distinguish the new distant finite design from a controlled proportional-cutoff initialization. These deductions remain unreviewed in the sense specified by the entry; no additional independent audit was commissioned. The new finite reservoir result changes the available construction mechanism, but the sharp lower sequence, infinite completion estimate and equality of integral and real slopes remain unresolved.

## 2026-10-20: finite-row compatibility

The preceding augmented-reserve batch was committed and synchronized as `1bff818`. A further [finite-row enlargement theorem](feature-compatibility.md) removes one of its remaining finite-dimensional conditions: for the full near-null eigenfunction extensions and threshold response, energy derivatives become linearly independent on a suitable finite enlarged set of spin rows. The original cutoff and spectral threshold remain fixed; the argument does not shrink the near-null space to make this true.

Finite-measure duality first gives the threshold identity $z_C=c-Rz_C$ without treating the threshold functional as Hilbert-bounded. The actual kernel obeys the exact differential relation $D_J^{\rm out}R=D_j^{\rm in}R$, with $D_J=(E^2-J^2)\partial_E^2+E\partial_E$. If a feature combination were row-constant on every integer row, applying this operator to its compact source would give a finite measure plus finitely many cutoff derivatives of atoms, with zero threshold and zero induced response. No completion of a divergent scalar measure is used: the differentiated source is finite at the scalar origin, and the atom derivatives follow by differentiating ordinary completed unit seeds.

The resulting compact direct spectral distribution would itself be modular. Its two-temperature Laplace transform is entire. Squaring its $S$ identity and fixing one temperature makes an entire function decay as the other complex temperature tends to infinity, so Liouville's theorem forces it to vanish. The cutoff differential equation then makes the original source zero. This proves global derivative independence; a descending sequence of finite-dimensional relation spaces selects finitely many spin rows that already detects every direction.

The distant integer-design theorem therefore matches any fixed near-null and threshold-response target, including a preceding lower-band defect, while choosing each reservoir row count to be a nearest integer. No ordinary row-mass moments are imposed. The same exponentially small individual node-motion bound survives. The number of extra rows and the first reservoir energy remain uncontrolled, and no complete-response convergence estimate for an infinite cascade follows. The main numerical bracket is unchanged by this theorem.

Root and construction derived the differential and compact-distribution bridge together, read the resulting proof, and updated the affected result and reserve interfaces. This is a new analytic deduction pending independent review, not a claim to have completed integralization of an arbitrary real modular spectrum.

## 2026-10-20: positive-measure upper bound

The finite-row compatibility batch was committed and synchronized as `2b59c36`. The new [fifteen-atom measure](upper-measure.md) has now completed every continuous-domain certificate. It proves

$$
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\mu(v_*)<0.11648080,
$$

where the certified elliptic-ratio interval is

$$
0.11648079842159410620548856
<\mu(v_*)<
0.11648079842159410620602935.
$$

The displayed rational upper coefficient improves the preceding $0.11657991$ by $0.00009911$, and the accepted $0.116837$ benchmark by $0.00035620$. It retains the same published HMR kernel-positivity premise. The lower endpoint remains $1.142351/12$; no matching extremal sequence or sharp value is supplied.

The [strict-measure theorem](upper-measure.md) proves that every strictly feasible positive measure on a compact positive-width shape set is approximable by finite rational atomic measures without losing its full angular, real or vacuum constraints. The logarithmic angular kernel is upper semicontinuous, including value $-\infty$ at a complex shape zero, so weak convergence and compactness preserve uniform strict upper margins. The simple vacuum root persists. A positive three-scale endpoint cycle then supplies finite excluding functionals for every coefficient above $\mu(v_*)$. This is a closure theorem for a sufficient functional family, not an optimality theorem for modular spectra.

The [terminal primary metadata](upper-measure-primary-fast3.json) records 13,411,111 visited nodes and 6,705,556 accepted rational rectangles, with zero pending regions and largest upper endpoint below $2.043999992151<511/250$. The vacuum cover accepted 118,048 rectangles, and the mixed-real cover accepted 148 closed intervals with $P>1/50$, also with zero pending regions. Every angular leaf retains the infinite Fourier tail and independent $0.1\%$ strength box.

The original primary producer reached 12 million nodes with 23 pending rectangles. Its 5,999,989 accepted leaves were preserved. Three continuations handled only the saved pending sets, using a midpoint mean-value enclosure of the finite Fourier numerator that retains cancellations before interval multiplication. The infinite tails, positive real denominator, logarithm estimate and strict target were unchanged. A further radial-derivative enclosure was explored on a few pending boxes but was not needed for the completed cover. All provenance and segment hashes are retained. The original 194,069,407-byte gzip stream is stored as four ordered byte parts; its [index](upper-measure-primary.rectangle.index.json) preserves both the compressed and decompressed hashes.

The fixed three-scale [scalar certificate](upper-measure-scalar.json) passed at 130 decimal digits, enclosing every rounded-strength box. It gives the separate concrete threshold $0.11648086$, endpoint donor margins above $2.6727\times10^{-8}$, positive vacuum phase above $0.0877984$, and negative real-vacuum phase below $0.068311$. The limiting threshold uses successively closer finite scales and mixing parameters, not a claim that this single fixed family excludes exactly at $\mu(v_*)$. The full proof covers the complete vacuum and every real primary dimension, including the unbounded high-primary region, with no effective charge threshold.

The measure formulation also exposes a finite-grid dual obstruction: an atom matching a sampled complex zero has angular cost $-\infty$. A finite dual supported at such samples cannot price the full continuous shape domain. The [continuum trial](upper-measure-continuum.md) records explicit uniform-segment, arcsine and circle potentials; none supplied a stronger feasible bound. These unsuccessful candidates and the exploratory search remain separate from the completed certificates.

Root integration read the new proof and changed numerical interfaces, inspected the terminal certificate records and archive index, and updated the main result. Previously accepted continuous covers were not replayed, and no optional independent audit was added. The sharp problem remains open. The most useful construction target is now quantitative control of the enlarged-row distant designs and their complete infinite correction, or a source-energy compensator beyond the present envelope ceiling. The upper side retains the continuous positive-measure problem and the independent spin-dependent functional route.

## 2026-10-20: two-row observation and the cascade rate

The preceding upper-bound batch was committed and synchronized as `54d4710`. The entry was reread in full for this continuation and after context restoration. The numerical bracket remains unchanged while the construction and functional mechanisms are developed further.

The [endpoint theorem](endpoint-reserve.md) reduces the distant reserve's output row set to exactly $J=0,1$, independently of the protecting cutoff. An exact cosine transmutation expresses the denominator-one response as a compact frequency distribution. Its distinct upper source endpoints lie above every higher-denominator frequency, internal difference frequency and arithmetic or scalar finite-rank contribution. Row zero recovers every symmetric source-spin germ; a row-one Volterra equation with nonzero diagonal recovers every antisymmetric germ. Analytic continuation then proves derivative independence of the full near-null and threshold feature family on these two rows. The earlier compact-distribution argument remains a separate general proof of finite-row compatibility.

The [quantitative source theorem](quantitative-reservoir.md) proves that derivatives through order $O(C)$ at the upper source endpoint control a normalized source with an $e^{O(C)}$ loss. It handles the scalar infinite reference mass directly, and uses the finite-measure threshold inverse rather than an invalid Hilbert bound. At integer $C$, upper endpoint spacing is at least $\pi/(2C^{3/2})$, and the antisymmetric coefficient is at least $j/(2C)$. The resulting endpoint coefficient frame has loss $e^{O(C\log C)}$. This is not yet a finite-window Gram bound: frequency localization is nonlocal, and uniform cancellation and remainder estimates on the actual distant interval remain necessary.

A narrow-cell identity gives one source-specific cancellation. For a single inverse eigenmode, a mass-balanced rounding change of cell width $\ell$ suppresses its order-$k$ endpoint target by $(\ell/C)^k$. Comparing the corresponding endpoint oscillation produces $(\ell v_jR)^k/k!$. It therefore suggests a small-cell route to cancelling radius losses. A general near-null combination is acted on by $P_C$ before its low-band evaluation, however, and endpoint flatness need not survive that action. The note records this exact distinction without asserting a joint whitened estimate.

The [cascade theorem](reservoir-cascade.md) supplies a necessary rate, rather than only another sufficient norm criterion. A nonzero limiting physical crossing jet forces every exactly modular signed completion above cutoff $C_n$ to have $\log D_n\ge2\pi C_n-O(\sqrt{C_n}+\log C_n)$. The proof allows moving integer nodes and a compact varying charge window. Conversely, the preceding subcritical-rate criterion still yields modularity under these freedoms. A physical jet evaluated on a reservoir at energy $R^2$ is exponentially small in $R^2$, so a fixed nonzero defect requires transport or mass $e^{(2\pi-o(1))R^2}$ there.

An actual-input counterexample makes the missing implication explicit. Choose a nonmodular quantile-rounded integer spectrum, retain its prefix through $C_n$, and use arbitrarily distant designs to cancel each finite near-null and threshold family. The resulting positive measures have uniform thermal bounds and converge to that nonmodular spectrum. Their complete modular repairs are not controlled. Thus finite response matching and compactness cannot replace the missing complete-response estimate; comparing an old correction with a later cutoff also leaves the fresh correction unpaid.

Root integration read the new derivations and updated the reserve and result interfaces. No previously accepted numerical certificate was rerun and no additional independent audit was commissioned. The strongest constructive advance in this batch is the explicit two-row observation and its uniform endpoint jet bound. The first usable real reservoir, its complete growing-cutoff response, and the sharp spectral sequence remain open.

## 2026-10-20: actual source-energy exclusion and a functional floor

The two-row and cascade-rate batch was committed and synchronized as `1cc3967`. The following developments preserve the numerical bracket while changing which construction and functional candidates remain viable.

The [Bessel-window witness](correlated-energy.md) rejects the full box-admissible ordinary Legendre transport family at $\kappa=.15$, $\beta=.36$. Its all-spin modular null function has compressed energy at most $\operatorname{poly}(B)e^{-8\pi B}$. The low source overlap has rate $3.798221663\ldots$, while a smaller Bernstein ellipse bounds every permitted transported partial projection by a strictly smaller rate. The finite rational checker proves a deficit greater than $.052392a$. Energy Cauchy–Schwarz then gives inverse root-energy rate at least $8.322115084\ldots$. The exact relation $Ru=(P-I)u$, the smaller ordinary source norm, and the already controlled MWK remainder and unit atom transfer this lower bound to the full initialized source. The positive threshold-anchor term cannot cancel it. The available sufficient cap is only $7.539822369\ldots$.

This is an actual quadratic-energy exclusion of a candidate family, not the earlier failure of an envelope estimate. The same witness does not exclude the full compensator box: its capacity peaks at $E/a=9/34$ and has an exponential surplus $0.470753221\ldots$. A bounded-width scalar bump cancels the exact dual projection with relative amplitude $e^{-(0.470753221\ldots+o(1))a}$. Matching the remaining dangerous directions simultaneously is still necessary.

The [finite arithmetic reduction](correlated-schur.md) confines all continued Kloosterman-zeta constants to a positive Schur matrix of dimension $O(B)$. Its complementary operator is coercive and contains only the absolutely convergent cosine kernel, without assuming that deleting the finite-rank term leaves the full operator invertible. The complete energy retains the Schur correction and threshold-anchor square. An exact set of $O(B)$ extra response moments removes the Schur correction; it does not control the complementary inverse. The [row-coupling example](row-coupling.md) proves that the actual kernel regenerates ordinary row mass and the scalar square-root moment despite any finite list of matched half-energy moments, so that sector cannot simply be omitted.

On the upper side, the [one-point real dual](measure-dual.md) gives a universal floor for the positive-shape measure proof class. At the reflected vacuum point, the exact stationary relation gives

$$
P_\nu(1-v)=\frac{2-3v+\pi^2/[2K(v)^2]-72vN}{1-v}.
$$

The real-positivity inequality therefore has a globally constant positive dual pricing gap, independently of the shape rectangle. It excludes every $v\ge v_{\rm real}$, where $3v_{\rm real}-2=\pi^2/[2K(v_{\rm real})^2]$. The new standalone 256-bit Arb calculation encloses $v_{\rm real}$ near $0.9073695540971772063950773$ and its reflected coefficient near $0.1149103416726964458899523$. Every strict positive-shape candidate has a coefficient above this value. The result is a method floor, supplies no spectrum, and does not alter either spectral endpoint.

The [continuous angular dual](measure-dual-potential.md) has the exact form of a positive logarithmic source plus a harmonic remainder. Regular curves produce continuous potentials. Global positivity reduces to the outer shape boundary and pushed-forward source curves, equivalently a Dirichlet Green-potential obstacle. A local Poisson–Jensen estimate forbids smoothing a fixed grid-dual weight into arbitrarily short arcs while retaining a bounded pricing gap. An inverse-$j$ circle construction supplies explicit potential columns and costs, but no nonzero circle certificate has been obtained. If primal and dual optima are both attained and the primal is finitely atomic, each interior atom requires a whole flat pricing component. Fixed relative-strength boxes add further potential sources and cannot reuse the unmodified curve test.

The new rational source checker and scalar Arb certificate passed; they do not test the analytic deductions. Root read the new proofs, changed source status and numerical interfaces. The sampled curvature/real LP remains exploratory and is not used by either theorem. No previous large cover was rerun. The current lower and upper bounds remain $1.142351/12$ and $0.11648080$, and the sharp constant remains undetermined.

## 2026-10-20: weighted compensation and movable physical jets

The actual source-energy exclusion and positive-measure floor were committed and synchronized as `30f0fa4`. Two constructive successors now address the identified source dependence more directly.

The [weighted window transport](window-transport.md) uses the exact response $q_J(E)=-(RF_B)_J(E)$, rather than an ordinary monomial kernel. The global modular-null identity and exponentially small exterior window show that this weight is uniformly positive on $[.26a,.27a]$ and close to the interior Bessel window. A weighted Legendre reproducing kernel transports the full signed MWK clearing measure minus the unit atom into that interval. It matches $\lfloor a/10\rfloor+1$ weighted moments per source spin row and cancels the exact inverse-energy test $\langle F_B,R\nu_w\rangle=0$.

The spin-dependent entropy gain is minimized at scalar spin, so one scalar phase calculation controls the whole transport box. Its strict exponent margin is $0.086692490456\ldots$; the exact rational checker proves a margin above $0.0851$. This removes the particular obstruction that ruled out ordinary transport. The higher weighted moments have not been identified with all near-null tests, and ordinary row masses no longer vanish. Thus the remaining inverse energy, finite arithmetic sector and threshold anchor stay in the problem.

The [permanent movable-node cascade](movable-cascade.md) works directly with physical crossing jets. Adding a new block of constraints costs its actual defect in the Schur Gram remaining after the earlier constraints are preserved. A frame-based Newton step controls its nonlinear curvature. Summability of these correction norms yields an exactly modular integral limit while earlier nodes remain movable indefinitely. At one fixed configuration, square summability of the orthogonal source innovations is equivalent to a finite supremum $\sup_N b_N^{\mathsf T}G_N^{-1}b_N$, and the exact numerator is the cumulative rounding discrepancy paired with the derivative of the projected physical kernel. The infinite theorem is conditional on these source and curvature estimates; full finite rank is insufficient.

There is a quantitative actual-input initialization of that criterion. For any fixed $0<\kappa\le1/2$, choose $\eta\le\min(.01,\kappa/100)$ and the joint reserve's degree $N(a)$. Global cumulative rounding of the actual input has an exponentially small normalized physical jet defect. On its integer nodes near $E=a$, the joint moment reserve gives a scaled derivative Gram at least $e^{-10\eta a}$. The polynomial movement slack $(e^2-j^2)/(16e_+^2)$ preserves the spin edge. A Newton correction of size at most $e^{-\pi\kappa a}$ then solves every crossing Taylor jet through total order $\lfloor N(a)/2\rfloor-2$. The whole output spectrum is integral and thermally summable, and its gap lower bound is preserved; floor rounding can increase the gap. Higher inherited innovations at the same fixed charge remain uncontrolled, so no exact modular output is asserted by this initialization alone.

The [independent thermal-pair theorem](spin-functional.md) also clarifies the angular route. Weighted Fourier interchange for the accepted HMR contours gives the exact complete-vacuum action as minus the primary response integrated against the positive four-term vacuum weight. Concavity of $\log\sinh(c\sqrt u)$ makes this weight decrease with spin magnitude, and its weighted angular second moment is at most $E^2/2$. Positivity at the two allowed integer-spin endpoints therefore makes the exterior angular integral nonnegative for $E\ge3$.

For finitely many fixed HMR shapes, the reflected contour bounds the remaining interior contribution by the constituent vacuum rate minus an explicit square-distance deficit. Thus an independent signed pair cannot improve the best reflected gap while retaining its largest constituent vacuum exponential rate. Every finite-order saddle cancellation is covered. Exponentially flat charge-dependent cancellation, charge-growing families and other contour interfaces remain outside the conclusion. This method restriction supplies no new spectral bound.

Root read the three new derivations and the finite weighted-transport checker; the exact checker passed in the producing task. The numerical bracket is unchanged. The next constructive estimates concern simultaneous dangerous-mode control or the inherited physical-jet innovations, rather than ordinary polynomial matching or a remote finite-rank argument alone.

## 2026-10-20: removal of the mixed-real positivity condition

The weighted compensation and physical-jet batch was committed and synchronized as `b6f87c7`. The real-dual floor then prompted a closer examination of which real-contour estimates are actually needed. The resulting [replacement theorem](real-phase-relaxation.md) removes the entire $P_\nu>0$ condition from the sufficient measure theorem.

The accepted finite-contour formula has first-real coefficient $1+(-1)^k\cos(2\pi(\Delta-c/8))\ge0$. Its exact period one makes this coefficient identical at vacuum dimensions $0,1,2$. Their combined integrand is therefore the positive base integrand times $(1-e^{-2\pi t})^2$. This proves nonnegativity for the complete vacuum separately in both actual channels and every finite scale family. The first real integral can be discarded in a lower bound, even if its phase has an interior maximum. Its previous absolute upper envelope was unnecessary.

For the negative primary term, primary angular damping supplies $M'(z)<0$ and $M(0+)=r$. Hence $M^-(z)\le rH(z)$, where $H(z)=1-4(1-z)K(z)^2/\pi^2$ obeys $0<H(z)<z$. The scalar condition $rH(1-v)<\mu(v)$ supplies a stable neighborhood of the reflected saddle in which the negative-primary phase increases to an endpoint strictly below the arc phase. A direct negative-primary envelope can replace that scalar condition. The whole negative-vacuum envelope remains a substantive global requirement; local saddle signs alone are insufficient.

Endpoint layers also need only a lower bound. Discarding the positive first-real term leaves an arc and a negative real term with rate at most $E_i+3\epsilon$. Thus the same positive donor cycle dominates the uncertain family's possible negative part, without an upper bound on its positive part. Upward donors use the low-primary saddle, downward donors use a positive real probe, and the high-primary exact formula retains both complementary cosine channels. The argument therefore covers every real primary dimension, including the unbounded range, and retains the accepted swapping and Barnes premises.

The new measure theorem requires strict primary and vacuum angular damping, the scalar primary condition or direct negative-primary envelopes, the direct negative-vacuum envelope, and the same favorable kernel mixing interval. Finite rational approximation, integer ceiling powers and sufficiently close positive scales preserve these strict conditions. It yields the same reflected coefficient formula $\gamma_{\mathbb R}\le\mu(v)$ for any measure meeting the enlarged interface.

The floor $0.11491034167\ldots$ remains a proved obstruction to the narrower $P$-positive class. It is not a floor of this enlarged theorem. Even retaining the optional weaker condition $M^+\ge r$ would lead to a different unique-root restriction, but that condition too is absent from the replacement theorem. No new feasible measure or improved numerical bound is claimed. The next upper search should remove the old whole-real positivity constraints while retaining the actual angular and negative-vacuum obligations. The independent-pair rate obstruction also needs its full-response contour hypothesis checked separately for newly admitted shapes.

Root read the complete replacement proof and its changed references, including the exact finite-contour sign and one-sided endpoint comparison. No numerical cover was run or replayed for this deduction. All new analytic results in this continuation remain pending independent review, and the sharp integral slope is still undetermined.

## 2026-10-20: growing null family and full radial sampling

The real-phase replacement was committed and synchronized as `c262f3a`. This continuation develops its enlarged upper search and several construction mechanisms. The established spectral bracket remains unchanged until any new angular certificates finish.

The [growing-window construction](window-energy.md) cancels an explicit family of genuine all-spin null windows, compressed to the same shaped domain at $B=.36a$. It uses parameters $B+m$, $0\le m\le\lfloor\log(a)/100\rfloor$, instead of asserting that weighted polynomial moments are themselves null directions. Their target ratios converge uniformly to $e^{mp(x)}$ with relative error $O((\log a)^2/a)$. A quantitative polynomial Gram estimate on the transformed interval $[15,22]$ controls the growing family. Additional endpoint-layer features impose any fixed number of ordinary half-energy moments at only polynomial cost. The complete augmented Gram inverse is at most $C_La$.

The resulting compensator includes the full signed MWK low source and unit atom, lies in $[.26a,.27a]$, and retains the box margin $.469509337589\ldots a$. Ordinary row mass and the scalar square-root moment again vanish, removing the continued arithmetic and scalar rank terms from the direct source field. The inverse still has its finite Schur sector and threshold-anchor square. The note records the exact objective and a source-norm rate, without inferring a higher gap from the matched projections. The subsidiary [derivative calculation](window-derivative.md) proves the fixed derivative alternative and identifies the endpoint Dirac mass that prevents unbounded derivative order for the fixed seed.

The [finite-window observation theorem](endpoint-gram.md) closes the earlier passage from endpoint coefficients to a specified real reservoir interval. For fixed relative width and integer cutoff $C$, every radius $R\ge A(C+2)^P$ has a normalized two-row response and derivative Gram lower bound $e^{-O(C\log((C+2)R))}$. A finite-order frequency multiplier isolates one upper endpoint. A Laurent-polynomial coefficient estimate gives its signal, and explicit convolution tails include the entire original function outside the observed interval. This proves an estimate for the unfiltered physical response, even modulo row constants. The first observation radius is polynomial, but the worst inverse logarithm still costs $O(C\log C)$ and does not fit the current linear cascade budget.

The [radial physical sampling theorem](physical-innovation.md) supplies a different, all-order estimate. Odd thermal jets span exactly the odd Laguerre, Fourier-anti-invariant radial space. Fourier symmetry controls the weighted derivative norm; exponentially dense distinct nodes then give compactness. A hypothetical unsampled limit would be analytic in a strip and have more critical zeros than a nonzero bounded strip function permits. This proves a finite frame constant independent of jet order when the energy mesh is at most $Ce^{-c\sqrt E}$ with $c>\sqrt2\pi$, and movement weights dominate the $E^4dE$ cell masses.

That theorem controls the actual bounded-CDF quantile source and any compact nonnegative-energy signed source, including a threshold atom. It gives finite all-order radial linearized energy under its mesh hypothesis. It does not supply an effective small Newton decrement, full spin-sensitive control, or nonlinear convergence. A lower continuous tail density forces distinct-node density after rowwise rounding, whereas large multiplicities on sparse support do not. For an actual input at fixed $a\ge4$, any fixed positive boost width supplies scalar density with exact $\sqrt E$ rate $4\pi\sqrt a\,e^T$, and its scalar quantiles meet both sampling hypotheses. The boost changes the polar vacuum; the common-vacuum condition remains essential when converting a source estimate into a physical defect.

The [finite-annihilator theorem](exponential-spectrum.md) gives a separate exact restriction on admissible support at $c>25$. No nonzero finite exponential polynomial with polynomial coefficients and real linear frequencies can vanish on all primary momenta. Translated-Gaussian Fourier covariance follows directly from physical modularity and thermal summability. The uniquely leading imaginary vacuum contribution in a narrow Gaussian cannot cancel the bounded real spectrum or nonzero real translations. An anisotropic Gaussian and conjugate polynomial factor extend the argument to polynomial coefficients. Finite unions of affine lattices, finite algebraic supports and finitely many spin rows are therefore excluded, without a temperedness assumption.

The same note gives exact de Branges sampling with arbitrary positive integer masses, integer spin, arbitrary gap and Cardy exponential growth. Its lattice support is ruled out by the new theorem, so the sampling construction is an explicit failed modular seed. Adding the finite imaginary polar form to an abstract sampling metric does not establish ordinary Fourier covariance.

Root read the new derivations and their changed interfaces. The new exact growing-family constant checker passed in the producing task; it verifies the finite numerical inequalities, not the analytic theorems. Previously accepted certificates were not rerun, and no separate independent review was added. The upper search and tests of the remaining source energy continue separately. All new analytic deductions remain pending independent review.

## 2026-10-20: an actual obstruction to the growing transport

The preceding analytic batch was committed and synchronized as `e2bf863`. A new [lower-window test](window-family-obstruction.md) resolves the energy question for its explicit logarithmic family: that transport fails the actual inverse-energy criterion. The exact matching and positivity-slack statements survive.

Compress a null window of fixed scale $\gamma a$, $.27<\gamma<.36$, to the unchanged domain at $.36a$. Its entire discarded part is oscillatory, giving energy at most a polynomial times $e^{-8\pi\gamma a}$. Its low-source overlap, including the full MWK remainder and prescribed unit atom, has positive leading rate $\Phi_\gamma(.15)$. For every transport with the previously proved pointwise envelope, the transported contribution has a strictly smaller rate, since $f_\gamma-f_{.36}$ decreases between the source and target. This argument needs neither signs of Gram coefficients nor a cancellation assumption across spin rows.

Energy Cauchy–Schwarz gives root-energy rate at least $4\pi[\sqrt{.15}+\sqrt{\gamma(\gamma-.15)}]$. Taking the supremum over fixed $\gamma\uparrow.36$ yields $8.322115084238\ldots$, exceeding the cap $7.539822368615\ldots$. The compression operator, compensator and threshold anchor stay fixed throughout; the nonnegative anchor square cannot cancel the bulk lower bound. The fixed derivative alternatives share the excluded envelope.

An independent extra small-shift window proves a complementary inverse norm rate at least $4.523893421169\ldots$, above the previously proposed sufficient rate $2.959307989923\ldots$. Thus that uniform estimate is false as well. These obstructions do not rule out the full compensation box: every individually cap-violating lower window has a scalar capacity surplus above $.25a$. The remaining constructive direction must use this capacity simultaneously across genuinely different macroscopic scales. The earlier linear-degree weighted polynomial transport has a larger exponential envelope and is not automatically excluded by this argument.

The ancillary [endpoint residual formula](window-endpoint.md) computes the nonzero Laplace factor left by any fixed ordinary half-moment block. It includes exact dual-window corrections and a quantitative error for growing thermal degree. Its actual-source application requires additional endpoint coefficient and spin-sign estimates; the simpler lower-window obstruction does not use it.

Root read both new derivations, the finite rational checker and the changed status links. The checker passed in the producing task; it certifies the displayed numerical gaps, not the analytic theorem. No old certificate was rerun. The established spectral bracket is unchanged, and the new deductions remain pending independent review.

## 2026-10-20: finite macroscopic cancellation and its residual

The lower-window obstruction was committed and synchronized as `6c0f478`. A follow-up [finite macroscopic theorem](macroscopic-window.md) gives exact simultaneous cancellation for every fixed finite set of distinct scales in $[.3,.36]$, all used source spins, the full MWK source and unit atom, and any fixed ordinary half-moment order. It uses the physical-width target $E=.26a+u$, $0<u<1$. After normalization, the thermal features converge to distinct exponentials in $u$, and the ordinary features to polynomials. Their limiting Gram is positive definite, uniformly over the spin rows. The target box retains exponent margin greater than $a/4$.

This explicit finite-family construction nevertheless fails the actual energy criterion. Normalize its aggregate transported density by the summed minimum-scale source column. Its negative part is exponentially negligible, and every other source column has a strict exponential deficit. The resulting profile converges uniformly to the limiting Gram's cardinal function. Its entire Laplace transform equals one at the smallest selected scale and zero at the other selected scales, but cannot vanish throughout an interval of unlisted scales.

When the smallest selected scale is below $.36$, an unlisted scale arbitrarily close to $.36$ sees a transported overlap exponentially larger than its direct low-source overlap. Energy Cauchy–Schwarz gives root rate strictly above $8.322115084238\ldots$. The singleton scale $.36$ instead falls under the previous lower-window argument and retains that same non-strict lower rate. Both exceed the sufficient cap. This conclusion concerns the explicit fixed Gram construction, not every compensator with those finite cancellations. Growth in the number of scales or changes to the profile with charge still require new uniform estimates.

Root read the new derivation. It uses the preceding exact constant certificate and no additional numerical assumptions or heavy computation. The sharp spectral objective remains open.

## 2026-10-20: certified upper bound in the enlarged class

The macroscopic-window batch was committed and synchronized as `660f8c4`. The [enlarged upper search](upper-relaxed.md) now has a complete certificate and proves

$$
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le
0.1164205426634657176865\ldots<0.11642055.
$$

The final exact input has twenty-six positive rational atoms and SHA-256 `e471086ac4d5002c68f555e6cf4f98aad91c2e50cf410ed2f708bdc1e01236f5`. Its total mass is $0.001228637502$. Searches on the full and reduced primary radius, an expanded small-$J$ dictionary, narrow shapes down to $B=50$, failed continuous challenges, and unsuccessful pruning are preserved separately. Only the frozen rational input enters the certificate.

The 256-bit Arb scalar calculation encloses the vacuum root, reflected coefficient, both nomes, mixing value and contour height. The whole negative-vacuum phase is covered by six accepted real cells with zero pending cells and a strict gap above $0.01356762$. The new analytic envelope uses exact endpoint maxima of each real shape polynomial and a monotone elliptic correction. The scalar primary margin exceeds $0.1095272$. The exact diagnostic $P_\nu(1-v)<-0.15826242$ proves that this input lies outside the old whole-real-positive class.

The primary angular certificate is complete after four pending-only segments: 2,753,033 visited nodes and 1,376,517 accepted rectangles, with zero pending rectangles. It proves the independent-strength net bound $\sum_lu_l(G_l-48)<399/200$ for all $0<r\le6841133/10^9$ and all angles. Its largest upper endpoint is below $1.994999991104$. Centered numerator evaluation retains the exact infinite Fourier tail and the separate-tail positive real denominator.

The vacuum calculation initially used the wider interval $[.138,.1383]$ and raw threshold $3/2$. Its pending-only continuation used the weaker sufficient threshold $2$, preserving all earlier stronger leaves. The expensive remaining radial region was unnecessary: the limiting theorem needs only a strict neighborhood of the certified nome. Two exact restrictions of the pending stack give the final interval $[.1381288076,.1381288077]$, which strictly contains $0.1381288076547125269896\ldots$. Every earlier stream remains intact, and prior bounds are used on their intersections with the smaller domain.

The final vacuum segment required 105 new nodes and 56 accepted rectangles, with zero pending rectangles. Forty-seven leaves used the original cached raw enclosure and nine used the centered fallback; no correlated derivative enclosure entered the proof. The complete archived vacuum chain contains 542,015 accepted records, including records outside the final domain, so that cumulative number is not presented as a partition count of the final neighborhood. Both angular certificates cover independent strength variations of $0.1\%$. Their sufficient damping margins are $1/200$ and $48(.999N)>0.0589$.

The strict vacuum neighborhood may be narrow because no effective charge threshold is claimed. Sufficiently small fixed positive scale separations and eventual ceiling errors lie inside it. The complete negative-vacuum envelope and scalar conditions persist on a possibly smaller strength neighborhood within the certified angular box. The real-phase replacement, local three-scale donor cycle, both complementary channels and accepted swapping theorem then exclude every real primary dimension above the target, including the unbounded region. Taking the limiting coefficient gives the new bound under the retained HMR premises.

Root read the new analytic interface, scalar record, enclosure implementations and their changed continuation paths, final zero-pending records, and full-dimension argument. Source versions, exact rational restrictions, stronger and weaker thresholds, stream ancestry and reproduction commands are preserved. Old accepted bounds were not replayed. All cover processes have stopped; the new analytic deductions remain pending independent review. The sharp constant, matching spectral sequence and equality of integral and real slopes remain unresolved.

## 2026-10-20: Gaussian composition and a failed external claim

The enlarged upper certificate was committed and synchronized as `249e4d1`. A fresh literature search found [Tierz, arXiv:2512.00361v1](https://arxiv.org/html/2512.00361v1), which claims a BTZ no-go result. The new [kernel calculation](gauss-kernel.md) records three exact failures in that proposed derivation before any numerical argument is used: the stated cusp formula has a pole at a parameter where the integral is absolutely bounded by one; the stated width-three finite sum has modulus $\sqrt3$, not $3$; and $ST^nS$ has only a boundary fixed point.

For the normalization $\chi_p(\tau)=e^{2\pi i\tau p^2}/\eta(\tau)$, ordinary $S$ and $T^n$ composition gives

$$
K_n(p,q)=\sqrt{\frac2n}\,e^{i\pi/4-\pi in/12}
\left[e^{-2\pi i(p-q)^2/n}+e^{-2\pi i(p+q)^2/n}\right],
\qquad n>0.
$$

The calculation uses an explicit Gaussian regulator. Its analytic continuation to the two vacuum momenta stays entire and introduces no extra Mordell remainder. This fixes the relevant ordinary Virasoro kernel without making a claim about other character theories or every possible no-go argument. The external proof cannot replace the current bound or contradict the accepted construction on the strength of its stated identities. No existing certificate was rerun, and the spectral bracket is unchanged.

The [chiral arithmetic obstruction](fourier-interpolation.md) independently rules out the standard square-root interpolation supports. The reduced Gaussian partition function extends holomorphically to two independent upper-half-plane variables. Physical modular covariance extends there by analytic uniqueness, and a right low-temperature limit extracts the full left vacuum because every nonvacuum right weight is positive.

If a finite exponential polynomial vanishes on all left weights, multiplying by $e^{2\pi ih}-1$ adds both vacuum weights to its zero set. The resulting finite translation relation conjugates to a relation among $\mathsf S\mathsf T_b\mathsf S$ images. After right-vacuum extraction, each distinct nonzero real shift has a unique boundary pole at $z=1/b$, with size $y^{-1/2}e^{\pi a/(b^2y)}$, while every other term stays bounded. No finite nontrivial relation is possible. The argument also applies to right weights and positive real multiplicities.

This excludes finite unions of chiral arithmetic progressions with arbitrary real spacings, tensor square-root grids, and rationally spaced radial square-root shells subject to integer spin. It is distinct from the earlier finite linear-frequency momentum-annihilator theorem. A shared perturbed tensor grid with $x_n^2=n+\delta_n$ and $|\delta_n|<1/4$ requires $\delta_m=\delta_n$ for occupied pairs; an injective perturbation leaves only spin zero, while finitely many perturbation values again give the excluded arithmetic support. Irregular coupled nodes with infinitely many repeated values, and arbitrary irrational radial spacings, remain outside these exclusions.

Root read the complete new support proof. It establishes a restriction on candidate constructions, not a new gap bound, and remains pending independent review. No numerical process or old certificate was needed.

## 2026-10-20: physical source cost of correlated rounding

The support and Gaussian-kernel batch was committed and synchronized as `7a4f10a`. The new [complete-column identity](correlated-reservoir.md) proves that the exterior repair, including the actual direct threshold anchor, has first physical radial response exactly opposite to its input. With $\psi(E)=(1-4\pi E)e^{-2\pi E}$ and $b=\int\psi\,d\delta$, this gives

$$
\|\mathcal T_C\delta\|_\beta
\ge \frac{|b|}{4\pi C-1}e^{(2\pi-\beta)C},
\qquad 0<\beta<2\pi,
$$

for every sufficiently large protecting cutoff. The bound retains all actual source correlation and signed cancellations. It does not use a worst inverse singular value.

The complete column is analytic in input energy in the thermal measure norm away from the scalar origin and spin edge. The proof uses the finite-measure identity for the inverse density rather than an invalid scalar $L^2\to L^1$ embedding. Differentiating the physical identity forces the same exponential lower bound for the column curvature, with numerator $|\psi''(E)|$.

Unit-mass centroid quadrature does give the exact full-response upper estimate $\frac12\sum_i V_i\sup_{I_i}\|\partial_E^2K_C\|_\beta$. An ordinary density lower bound $m$ on an interval of length $L$ reduces it to $L/(8m)$ times the curvature bound. This is a valid correlated gain at a fixed stage. The physical lower bound explains why its curvature cannot stay uniformly mild as a fixed low-energy cell is protected farther and farther outward.

For a positive modular input with shifted gap $g>5/(4\pi)$, the function $\psi$ is strictly concave on the entire primary support. Rounding every consecutive unit-mass cell to its centroid preserves the gap, integrality and thermal convergence, but every nonpoint cell gives a strictly positive first radial defect. Their sum is a fixed $b>0$ whenever the input has nonintegral multiplicities. Every exactly modular completion of these frozen prefixes therefore has a full signed tail with the displayed growing thermal norm. Under the aggregate Cardy envelope, its coefficient satisfies $\log D_C\ge2\pi C-O(\sqrt C+\log C)$.

An evolving prefix must instead make each fixed physical defect decay at the temperature-dependent exponential rate recorded in the note. Permanently moving earlier integer nodes and rounding an evolving corrected measure remain viable mechanisms; finite nonphysical feature matching alone does not supply that decay. Root read the complete new derivation. No numerical computation or old-certificate replay was needed, and the new result remains pending independent review.

## 2026-10-20: a global floor for the enlarged angular method

The [global primary-angular dual](upper-global.md) supplies a necessary condition for every nonzero compact positive shape measure, with unrestricted real $J$ and $B>0$. It uses stationarity and the weak primary angular inequality alone; neither $P$-positivity nor a vacuum condition enters. Every feasible candidate has

$$
\mu(v)>0.11503853318673867387868310979254677436\ldots,
$$

and the infimum over feasible-candidate limits is at least that number. This is a method floor, not a lower bound on $\gamma_{\mathbb Z}$ or $\gamma_{\mathbb R}$. The physical upper certificate remains unchanged at $0.11642055$.

The witness integrates the angular inequality against the finite positive density proportional to $(1-\cos(\phi/2))/(1-\cos\phi)$. Its exact total cost is $L=r/[\pi(1+r)^2]$. After angular normalization, the two logarithmic terms must remain together: their separated source measure has infinite mass at zero, but their difference has a finite ordinary integral. This avoids the earlier finite-logarithmic-source obstruction.

For $W_a(q)=D(q)^2(j(q)-a)(j(q)-\bar a)$, a boundary identity expresses that integral as minus its real logarithmic radial derivative plus the Poisson contributions of all interior zeros. Positivity of the full $qj(q)$ coefficients gives a uniform majorant on $|q|\le1/20000$, proves univalence there, and bounds the remaining analytic function below by $3341/3401$. Exterior and interior shapes then satisfy the same global pricing inequality; no cusp substitution or finite shape grid is used.

Combining pricing and stationarity gives

$$
\kappa(v)b_v+
\bigl[\kappa(v)+2(h_t-E_2(t))-48L(v)\bigr]N
\le2L(v).
$$

For $.9\le v<1$, the mass coefficient is strictly larger than $13/20$. Since $N>0$, necessity is the strict scalar inequality $\kappa(v)b_v<2L(v)$. Its left side increases and its right side decreases. The unique equality root is enclosed between $.9064542698934443329312335009705685379353$ and $.9064542698934443329312335009705685379354$.

The new 256-bit [scalar driver](upper-global-scalar.py) and [PASS record](upper-global-scalar.json) certify those endpoint signs, the nome range, the rational series constants and the reflected coefficient. They import no old angular cover or shape-search output. Root read the full proof, driver and record; the producing task ran the certificate once, and no replay or additional independent review was added. The new analytic necessity theorem remains pending independent review. More flexible renormalized boundary weights may improve its floor; a matching feasible measure and the sharp spectral constant remain open.

The ancillary [continuum-family analysis](upper-global-continuum.md) gives an exact local curvature formula for a real-pole potential and proves a uniform cost greater than $56/25$ for $v\ge0.894$. This excludes the useful differentiable circle and Cauchy-line limits, including compact approximations whose first two derivatives converge away from the potential boundary. A vertical arcsine potential changes the local response, but its formally optimal thin-segment limit has a neighboring angular cost asymptotic to a positive constant divided by the segment scale. Nondegenerate arcsine parameters and other singular regimes are not excluded. Root read the complete ancillary derivation; its sharper decimal threshold remains exploratory.

## 2026-10-20: all radial orders in a finite angular band

The new [spinning innovation theorem](spinning-innovation.md) extends the radial source estimate to every fixed angular degree $2d$, with no cutoff on radial Laguerre order. A degree-$2\ell$ harmonic coefficient is a radial Fourier eigenfunction in dimension $4\ell+2$. Plancherel gives an exact weighted second-derivative identity, and Hardy inequalities identify the harmonic norm with the monomial-in-spin coefficient norm. A Vandermonde matrix on $d+1$ fixed integer rows then supplies the tail sampling estimate. Compactness and the same strip zero-count threshold $c>\sqrt2\pi$ give a finite frame constant independent of radial order.

The actual cumulative-rounding source is summed over every spin row. Its row primitives vanish below the physical edge, so distributional integration by parts retains possible edge atoms without an extra omitted boundary term. The elementary bound $\sum_{|J|\le E}|J|^j|H_J(E)|\le(2E+1)E^j$ gives the source factor

$$
C_H(g_*)=\frac4{g_*}+\frac2{g_*^2}+\frac1{3g_*^3}.
$$

The resulting all-radial source energy is finite in each fixed angular band. Compact nonnegative-energy defects, including a threshold atom, also have finite norm. Negative-energy polar sources are not covered.

For the actual input at fixed $a\ge4$, the row extractor in the variable-temperature modular identity has modulus one. Its fixed-row reference saddle and proportional-window mass estimate therefore apply to every fixed integer $J$, without the unrelated near-$a$ reserve restriction $|J|\le a/2$. After any fixed positive Lorentz smoothing, the ordinary density on each such row has $\sqrt E$ exponent $4\pi\sqrt a\,e^T$. Any finite set of rows meets the mesh and movement-weight hypotheses at a sufficiently high common threshold. Those thresholds and the frame constant need not be uniform in $d$.

There is a precise obstruction to uniform ambient constants. The Fourier-odd function

$$
F_{\rm null}(E,J)=e^{-2\pi E}\sin(2\pi J)
+2^{-1/2}e^{-\pi E}\sin(\pi J)
$$

and its energy derivative vanish identically on every integer-spin row. Angular projection preserves Fourier parity and retains a fixed nonzero low harmonic, while its derivative samples decay exponentially. Finite Hermite approximation puts these projections in the relevant completion of the physical test space. Even using all nodes, the best ambient constants therefore satisfy $\liminf d^{-1}\log K_d\ge2\operatorname{arsinh}(1)$. The actual integer-row source annihilates the same trace null, so the conclusion does not disprove an all-angular source inequality. It identifies the required quotient and the cancellation that a separate ambient norm estimate loses.

Root read the complete new argument, including all-row source summation, availability at a fixed charge, and the trace-null approximation. No old certificate was rerun. Canonical-vacuum restoration, effective Newton smallness, and nonlinear convergence remain unproved; the spectral bracket is unchanged. The new analytic deductions remain pending independent review.

## 2026-10-20: a continuous signed-window dual reduction

The global angular floor, complete-source cost and finite-angular sampling batch was committed and synchronized as `137ff21`. The new [continuum-window reduction](window-continuum.md) treats any finite signed family of true Bessel windows with scales $\gamma_i\in[.3,.36]$, allowing both its dimension and coefficients to grow with charge. Its coefficient cost is

$$
\mathcal T_a=\sum_i|c_i|e^{-4\pi\gamma_i a}.
$$

Uniform oscillatory-tail bounds give $\sqrt{Q(G_c)}\le\operatorname{poly}(a)\mathcal T_a$ and $|q_c-V_c|\le\operatorname{poly}(a)\mathcal T_a\sqrt E$. The leading low-source pairing and the actual box support function reduce to one-dimensional integrals after summing the known physical spin weights. Their signed surplus $\mathcal D_a$ gives an exact finite-charge lower bound on the infimum of the complete source energy. Every omitted error has root rate below the sufficient cap $4\pi\sqrt{.36}=7.539822368615\ldots$. There is no separate family-size loss beyond $\mathcal T_a$.

A sharper inverse-free variant uses the signed discarded sum itself: $\mathcal K_a=N_c+\sqrt{C_R}L_c$, with $N_c$ its exterior $L^2$ norm and $L_c$ its weighted exterior absolute integral. This can retain cancellations discarded by the coefficient triangle bound. The replacement error divided by $\mathcal K_a$ still has only polynomial growth. Both costs concern the full fixed-anchor energy and the complete target box, not a finite set of matched projections.

The [analytic approximation theorem](window-continuum-analytic.md) provides a continuous verification route. The exact entire interior formulas have a Bernstein-ellipse bound controlled by $\mathcal T_a$, uniformly in coefficient conditioning. The ellipse maximum is explicit. Source degree $\lceil1.52a\rceil$ at logarithmic ellipse parameter $2$ and target degree $\lceil.64a\rceil$ at parameter $3$ give weighted remainder rates below $7.506$ and $7.485$. An explicit positive-Bessel prefactor replaces the asymptotic polynomial at finite charge. Certified node errors and the remaining weighted polynomial integrals are separate obligations.

The note also derives an exact parameter-grid contour formula. Its two adjacent-order Bessel normalizations produce two different polynomial filters; replacing their ratio by its leading asymptotic inside an exponentially cancelling sum is unjustified. This retained formula is a possible route to an asymptotic filter estimate. If the sharper signed-tail cost is used for certification, the interpolation degree must also absorb the factor $\mathcal T_a/\mathcal K_a$.

These deductions reduce a whole-box method obstruction to explicit one-dimensional calculations. They do not yet prove such an obstruction: a strict certified asymptotic surplus is required. The chosen target band is $[.26a,.27a]$; no conclusion is asserted for larger or different support. Root read both new derivations and the exploratory pilot source. The established spectral bracket is unchanged, and the analytic deductions remain pending independent review.

The true-window pilot first tested six cases at $a=40,80$ with scales in $[.3,.36]$; none had positive computed surplus. At $a=160$ with scales in $[.33,.36]$, degree $38$ gave positive surplus and score $a^{-1}\log((|I|-C_{\bar h})/\mathcal T_a)=7.561853$, while degree $51$ lost more through coefficient cost and scored only $7.268194$. The target capacity uses an enlarged entropy-only box on every physical spin row.

One focused scaling calculation retained the degree ratio $38/160$ and used $a=320$, degree $76$, and 300-digit arithmetic. It finished in about 449 seconds on one CPU and gave positive surplus, $a^{-1}\log(C_{\bar h}/|I|)=-0.2052818362$, and score $7.5810342074$. The linear-system residual is about $1.81\times10^{-238}$, its entropy-weighted target-node residual about $2.82\times10^{-167}$, and the source-point coefficient cancellation consumes about 68 decimal digits. Full working-precision coefficients and exact reproduction arguments are preserved.

These residuals measure the interpolation solve only. Floating Gauss nodes and finite quadrature do not certify either continuous weighted integral. The two positive scores, although above the asymptotic cap, do not remove the polynomial energy factors or prove a limiting exponent. The next focused step is a uniform asymptotic filter estimate together with the recorded continuous certificate, or a larger-support primal construction. Root inspected the terminal scaling record; no numerical job remains active, and no replay was added.

## 2026-10-20: uniform spin reserve and the complete trace quotient

The preceding continuum-window batch was committed and synchronized as `65dfc2e`. The ninth continuation reread the entry and treated the earlier turn as substantive progress. The new [uniform-row theorem](uniform-row.md) removes the nonuniform onset in the fixed-spin density estimate. It extracts a row on the shifted angular line with unequal positive chiral temperatures $p,q$. The common factor $e^{\pi(p-q)J}$ must be retained in both reference and error. At the exact row saddle, their exponential separation is

$$
\frac{3\pi a}{4}(p^{-1}+q^{-1})-4\pi a(p+q)>c\sqrt X
$$

uniformly on every closed cone $|J|/X\le\theta<1$. Positive Chernoff estimates then prove uniform proportional-window Cardy mass, without assuming that the original input has a density.

For any fixed boost width $T>0$, the source of an output near the spin edge lies in the strict cone $|J|/e\le\operatorname{sech}(2T)<1$. The positive boosted density consequently has the uniform lower rate $2\pi\sqrt a\,e^T(\sqrt{E+J}+\sqrt{E-J})$, with arbitrarily small error in units of $\sqrt E$, on every integer row and arbitrarily close to its edge. The provisional restriction $T>0.308176\ldots$ from an unshifted absolute estimate was removed before integration; no fixed boost-width loss remains. The onset threshold still depends on the input and on $T$.

The companion [trace-quotient theorem](trace-quotient.md) proves the full all-angular source condition. Differentiating the canonical $Q$-completion identity removes both the continued arithmetic term and the input-independent scalar threshold coefficient. The exact reproducer gives

$$
\|f_E\|_\infty\le\frac{4\pi^4}{3}\sqrt{B(f)/42},
\qquad
\|f_{EE}\|_\infty\le\frac{32\pi^8}{135}\sqrt{2B(f)/35},
$$

where $B(f)=\sum_J\int_{|J|}^\infty(1+E)^8|f_E|^2dE$. This norm removes precisely the physical row-trace nulls. Compactness in that norm and a half-strip zero-count argument give a finite frame constant whenever the distinct-node mesh exponent exceeds $\sqrt2\pi$ and each cell has adequate aggregate movement weight. The proof has no angular or radial truncation.

The actual bounded-CDF rounding source obeys

$$
|\sigma(f)|^2\le
\left[\frac1{3(1+g)^6}-\frac1{7(1+g)^7}\right]B(f).
$$

For boosted quantiles, the uniform all-spin density supplies the frame assumptions. Near the spin edge, a cell of width $h=e^{-c\sqrt E}$ contains enough nodes in its upper half that their combined squared movement slack dominates the weighted Lebesgue cell mass. No lower bound on an individual first quantile's slack is assumed. This proves a finite full-source norm on explicit actual nodes at every fixed $a\ge4$ and every fixed $T>0$.

Normalizing the usable node weights within each cell gives both frame bounds. The adjoint derivative operator has a right inverse of norm at most $\sqrt K$. The uniform curvature bound gives a quadratic nonlinear remainder at most $L\|u\|_2^2/8$, where $L=(32\pi^8/135)\sqrt{2/35}$. A contraction therefore solves all physical equations simultaneously whenever the actual defect has dual norm at most $r/(2\sqrt K)$, with $r=\min(1/2,1/(L\sqrt K))$. Integer counts, gap, uncensored support and thermal convergence are preserved; analytic uniqueness turns vanishing full crossing germ into exact modularity. The radius is positive but non-effective, and the actual defect has not been shown to meet it.

The [polar trace theorem](polar-trace.md) identifies a stronger limitation on using this chart for vacuum restoration. Odd Laguerre physical tests satisfy $B(f_n)\le8\pi4^9(n+10)^{10}$, while $f_n(-b)=\exp[4\sqrt{\pi bn}+O_b(\log n)]$. For $A>ae^{2T}$, the canonical-minus-boosted vacuum has a uniquely leading atom at $-A$ and is unbounded in the quotient dual. Bounded-CDF rounding error and every continuous physical initialization cannot cancel that divergence. Canonical restoration in this regime must change the infinite background or use a different norm. The transformed-vacuum rounding defect remains continuous by exact cancellation against its own modular primary input.

Root read the complete four analytic derivations, including the shifted contour, the node frame, the local contraction and the polar test. No old certificate or numerical job was needed. The new deductions remain pending independent review. The principal spectral bracket and the integral-versus-real question are unchanged.

## 2026-10-20: actual physical means and correlated cell rounding

The [physical rounding theorem](physical-rounding.md) changes the unit-cell coordinate from energy to $u(E)=(1-4\pi E)e^{-2\pi E}$. Its mean preserves the first physical crossing coefficient exactly and differs from the centroid by at most a variance-order amount. On $E\ge2/\pi$, the third coefficient is a strictly convex function of $u$, so every nontrivial cell has the same negative third-coefficient error. Frozen physical-mean prefixes therefore retain the exponential tail obstruction at the next coefficient.

For two ordered cells in one row, matching both coefficients is possible exactly when their summed Jensen defect does not exceed the convex spread available before either node hits its outside endpoint. This gives an explicit necessary and sufficient margin condition. With a comparable ordinary density in the $u$ coordinate, pairing cells a fixed number of indices apart supplies that margin while keeping every node within its original cell.

The complete inverse-plus-anchor response has an exact Peano representation: the pair error is the Jensen defect times the difference of two probability averages of $F''/G''$, where $G$ is the third coefficient as a function of the first. The resulting block bound gains the inverse square of the density. It controls the whole signed exterior response, including the anchor, without replacing it by finitely many selected features.

The fifth physical coefficient forces exponential growth of the derivative of this curvature ratio at generic fixed input points. Separately, a compact signed energy measure annihilating every odd radial physical coefficient has an entire Laplace transform satisfying $L(y)=y^{-1}L(1/y)$, hence is zero by Liouville's theorem. Compactness then gives a finite positive residual floor for replacing a fixed nonintegral block by a fixed number of confined unit nodes. Infinite local moment matching inside each frozen block is excluded; coordination across blocks or an evolving input is not.

Root read the full derivation. These are constructive finite-block statements and precise local obstructions, not an infinite integerization theorem. No numerical computation was required, and no independent review was added.

## 2026-10-20: two-harmonic angular pricing and positive mass

The new [angular equilibrium theorem](angular-equilibrium.md) improves the necessary floor for the enlarged positive-shape multiplier class to

$$
\inf\mu\ge0.11603952442390553587357316379850371447\ldots>0.11603952.
$$

The positive weight is $(1-\cos\phi)^{-1}+(11/16)\cos\phi+(3/16)\cos2\phi$. Its exact dual cost is $17L/30$. Full modular bounds for the first two logarithmic Fourier moments hold both inside and outside the image curve of the small nome circle. Exact positive-coefficient majorants retain the entire $j$-series, show the favorable sign $h_t-E_2(t)>2t$, and give a global mass coefficient greater than $1/500$ for $v\ge899/1000$.

The [concentration theorem](angular-equilibrium-concentration.md) adds a positive localized Poisson weight with width parameters $h=1/8$, $\rho=7/8$, and $\sigma=63/64$. The difference of its two Poisson averages cancels the singular normalization logarithm. A full modular distortion bound, extended to the interior by the harmonic maximum principle, proves total shape mass $N>1/32000$ uniformly over all compact supports, even as they vary toward the real axis or infinity.

Together these give $\kappa(v)b_v+1/16000000<(17/15)L(v)$. The new standalone 256-bit [scalar driver](angular-equilibrium-scalar.py) ran once and produced its [PASS record](angular-equilibrium-scalar.json), enclosing the unique critical root and the displayed coefficient. Its rational constants include all infinite-series and concentration errors. Root read the proof notes, source and output; no earlier certificate or cover was replayed. This is a method floor only, leaving about $0.00038102$ between it and the achieved upper coefficient. It proves neither a physical lower bound nor sharpness of the multiplier family. The analytic deductions remain pending independent review.

## 2026-10-20: the window pilot's adjacent-order cancellation

The [window filter analysis](window-filter.md), with its [normalization derivation](window-filter-normalization.md), identifies the cancellation missed by separate-order saddle estimates. At three target points of the saved $a=320$ pilot, the two normalized order sums have a common much larger rate; subtracting them gains between $0.4615a$ and $0.4963a$ in the logarithm. At the source endpoint the gain is only about $0.00390a$. An $O(1/a)$ replacement of their separate normalizations is therefore insufficient.

An exact double-contour representation retains both denominators, packages the coefficients into one polynomial, and factors the adjacent-order determinant by a Christoffel–Darboux identity. Its absolute coefficient cost is uniformly comparable to $a^{-3}e^{4\pi B_0}\|P\|_{e^{4\pi h},1}$. Fixed-polynomial powers now supply a scalable family with explicit finite phase and norm formulas. The joint stationary equations force the second contour variable to be $\pm1$; a conditional positive-saddle expansion retains the determinant zero and has prefactor $a^{-2}$.

A different common-filter construction imposes the origin zero only after summation. Its positive-Laurent repeated-root branch has complete contour dominance but cannot improve the source-to-target exponential separation of the largest single window, and is rigorously ruled out for the current band. Larger roots and complex-root polynomials remain possible. No specific exact family has yet passed the full source-versus-capacity inequalities.

The new [diagnostic script](window-filter-diagnostic.py) reevaluated only the saved full-precision coefficients; it did not repeat interpolation or scan another charge. The [record](window-filter-diagnostic.json) confirms the quoted cancellation, agreement of two evaluation orders below $5\times10^{-135}$ relative error, and a negative Newton log-gap diagnostic incompatible with a positive-real-root model if certified. This is high-precision floating arithmetic, not an interval or asymptotic certificate. Root read the two proof notes, driver and output. No computation remains active and the spectral bracket is unchanged.


## 2026-10-20: quantile phases on spin hyperbolas

The all-spin density, trace-quotient correction, polar obstruction, physical rounding, angular-equilibrium and window-filter batch was committed and synchronized as `74d20b0`. The new [hyperbola interpolation note](hyperbola-interpolation.md) develops a separate canonical-reference interface. Subtracting that reference before passing to rapidity gives a derivative of a bounded cumulative function, hence a tempered residual even though each raw Cardy measure has superexponential rapidity growth.

The primitive Dirichlet heat kernel contracts the cumulative bound and intertwines with the shifted hyperbolic Laplacian. With polynomial bounds on the row discrepancies, the heat evolution has controlled hyperbolic growth and preserves modularity by uniqueness. With merely subexponential spin bounds, only the sufficient local-limit test is proved. The distinction is retained because removing a large reference prefix can make the row constants too large for the polynomial hypothesis.

Under the explicit derivative integrability condition on the smooth rapidity density, quantile rounding noise has a smooth Fourier transform. A bounded sine phase in the cumulative count therefore inserts a finite collection of genuine common Maass cusp columns as exact spectral delta masses, preserving positive unit atoms and integer spin. Degenerate cusp frequencies retain their full coefficient vectors; simple spectrum is not assumed.

The remaining continuous coefficient must obey $R_J^{\rm sp}(t)=\tau_{it}(|J|)A(t)$, with $A=R_1^{\rm sp}$. In rapidity this is the exact staircase identity $W_J=\sum_{d\mid |J|}T_{\log(|J|/d^2)}W_1$. The scalar scattering equation uses the same Eisenstein amplitude and gives the endpoint constraint $D_0(\{0\})=\pi A(0)/4$. These are coupled exact equations, not consequences of matching a finite set of moments.

When the reference measures on nonzero rows are locally smooth and the selected cusp family is finite, taking atomic parts rigorously forces the divisor towers $E_J=\tfrac12[(J/d)^2e^u+d^2e^{-u}]$ from every row-one rapidity atom. The continuous part separately forces the reference rows to satisfy the same divisor relation up to the selected finite cusp correction. A proposed scalar light-atom exclusion needs a further inversion step that is not justified here. The natural scalar theta kernel is rapidly decreasing, but only exponentially in rapidity; its pairing with either raw Cardy component diverges. Its action is well defined only on the combined bounded-CDF residual. The note retains the exact tower constraint and explains why separating this scalar pairing into positive atoms and a smooth subtraction would be invalid.

Root read the full initial derivation and the focused addendum. The primary-source Fourier normalizations are cited in the note. No new numerical computation or independent review was added. The phase compatibility equation, scalar identity and convergence remain unsolved; the main spectral bracket is unchanged.

## 2026-10-20: global polynomial angular pricing

The preceding batch was committed and synchronized as `15874eb`. The new [variational angular theorem](angular-variational.md) replaces separate harmonic penalties by the maximum of one harmonic polynomial. It proves global pricing for every shape, including the interior of the modular image curve, while retaining the complete modular series. The resulting kernel positivity and pricing ceiling are two ordinary polynomial inequalities on the full interval $[-1,1]$.

Two small exploratory LPs at degrees 12 and 24 supplied rationalized candidates. The selected degree-24 witness has angular cost ratio $0.462822114479722\ldots$ and complete modular penalty below $0.003150521$. Its [new certificate](angular-variational-certificate-24.json) is `PASS`: 14 exact Bernstein intervals prove kernel positivity, 11 prove the pricing ceiling, and 256-bit scalar intervals prove the positive mass coefficient and critical root. There are no pending intervals. The certificate retains a conservative common rational-floor field from the degree-12 witness; its actual degree-24 root enclosure proves the stronger result

$$
\inf\mu\ge0.11630185114931976782573772148994937115\ldots>0.11630185.
$$

This is a floor for the enlarged positive-shape multiplier method. The certified physical upper coefficient remains $0.1164205426634657\ldots$, leaving approximately $0.00011869$ between the method floor and achieved coefficient. It is not a physical spectral lower bound or a proof that the multiplier method is optimal.

The companion [variational structure](angular-variational-structure.md) gives finite-degree dual optimality conditions, proves that regular pricing and kernel contact sets are disjoint, and supplies an attained ideal positive-measure relaxation. That relaxation does not establish approximation by finite polynomials with the full modular error. Root read both proof notes, the search and certificate producers, and the selected complete certificate. The producing agent ran the new certificates; no earlier angular cover or passed certificate was replayed.

## 2026-10-20: saddle branch and wider compensation

The [quadratic filter geometry](window-saddle-geometry.md) supplies a rigorous pruning criterion for actual dominant positive saddles. If every active conjugate quadratic has source logarithmic slope in $[0,2]$, its tangent is a global lower support with nonpositive normalized intercept. A source reaching the energy cap then leaves scalar target capacity with a strictly larger rate, by more than $0.254a$. An exact auxiliary-angle identity and conservative full-product-contour inequalities identify the dominance requirements. An unsuccessful bounded phase LP is recorded only as a diagnostic; it is not used to exclude the remaining parameter class.

The constructive [wider-band transport](window-saddle.md) changes the compensator support to $[.23a,.28a]$. The same actual-window weighted Legendre formula now matches $\lfloor.18a\rfloor+1$ weighted moments in every source row, includes the full MWK clearing source and unit atom, and cancels the actual $\beta$-window projection exactly. Its amplitude is at most a polynomial times $e^{-.04255148258\ldots a}H_a$. The new exact-rational [constant checker](window-saddle-check.py) passed, including the strict margin $>.0425a$ and saddle-branch surplus.

This increases the available linear weighted-moment degree from $.10a$ to $.18a$ while retaining a positive amplitude reserve. The full inverse energy, arithmetic contribution and threshold anchor remain uncontrolled. No higher-gap initialization or asymptotic separator is proved. Root read the complete notes and checker; no additional charge sweep or old calculation was run.

## 2026-10-20: finite cusp incompatibility of the canonical reference

The [MWK reference theorem](hyperbola-reference.md) resolves one previously open interface in the finite cusp phase ansatz. At a fixed prime spin $p$, the reference difference between row $p$ and the two rapidity translates of row one is asymptotic to

$$
-\frac{k_-^2}{2}(1-p^{-2})e^{-u}
\exp(k_+e^{u/2}),
\qquad k_\pm=\pi\sqrt{2p}\bigl(\sqrt a\pm\sqrt{a-2}\bigr).
$$

The leading diagonal vacuum terms cancel in this difference. The two mixed null seeds leave the displayed nonzero term, and the entire higher-denominator remainder has a strictly smaller exponential rate. A finite cusp cosine correction cannot reproduce it, regardless of how its finite size depends on charge. The obstruction survives every finite sum of compact uncensored seed repairs.

Thus the finite cusp phase construction with the canonical MWK reference is excluded before scalar inversion. An infinite cusp extension may change the atomic decomposition and remains open; the invalid positive scalar-tower separation is not used. Root read the complete derivation. No computation or independent review was needed, and the physical spectral bracket remains unchanged.

## 2026-10-20: canonical positive background in the trace dual

The [infinite edge construction](canonical-background.md) supplies the noncompact background change required by the polar trace obstruction. For the accepted estimate range $a\ge100$, restore the canonical charge $A>ae^{2T}$ at the signed modular level. Write $\gamma=2\pi\sqrt A$, choose $\max(2\pi e^T\sqrt a,\gamma/\sqrt2)<\beta<\gamma$, and put $\Delta=\gamma-\beta$.

In every sufficiently high row, the possibly negative edge lies inside a band of width $h_j=H_Ne^{-\Delta\sqrt{2j}}$. A polynomial moment inequality gives an interior positive moment vector. Smooth positive replacement matching square-root moments through degree $2N$ retains an explicit baseline density and therefore energy moments through degree $N$. Its total variation is bounded by $C_Nj^{-1/2}e^{(\beta-\Delta/2)\sqrt{2j}}$. The exact leading exponent $\gamma$ is retained consistently in both lower and upper estimates.

Choose $(N+3/2)\Delta>\beta$ and $s>2N+4$. The differentiated canonical reproducer bounds the $(N+1)$st energy derivative by the full physical trace norm $B_s^{1/2}$, independently of crossing order. Taylor cancellation then bounds the infinite edge defect by a convergent tail of $j^{-1/2}e^{-[(N+3/2)\Delta-\beta]\sqrt{2j}}$. That norm tends to zero as the starting spin increases. The positive replacement retains ordinary density exponent $S_*=(\gamma+\beta)/\sqrt2>2\sqrt2\pi$, supplying the all-row mesh and movement reserve.

A finite positive initialization imposes the desired gap and removes scalar threshold mass. Its finite source is continuous but uncontrolled in size. The resulting background has canonical polar data, positivity and all-temperature convergence, with its full modular defect now in the physical trace dual. This bypasses the previous membership obstruction by changing infinitely much primary background; it does not prove exact modularity. The positive-gap antichain lemma also rules out replacing this redistribution by an additive nonnegative same-vacuum modular reserve.

Root read the complete proof and requested two scope corrections: use the accepted $a\ge100$ global-estimate range, and state the stronger density inequality needed to choose $\sqrt2\pi<c<S_*/2$. Both are incorporated. No numerical calculation was required. The source-dependent comparison with the local correction radius, including the finite prefix as the boost narrows, remains unproved.

## 2026-10-20: a finite full-order frame certificate

The [quantitative trace theorem](quantitative-trace.md) replaces the non-effective polynomial-weight frame constant by a finite integral-operator certificate. On a finite energy band it estimates the least singular value of the fixed-point residual and actual node samples, with explicit canonical-kernel denominator tails and approximation errors. Compactness and analytic uniqueness prove a positive bound at sufficiently large cutoff. Dovetailing cutoff and resolution gives a terminating search when actual finite node data and macro-mesh bounds are certified. This controls the whole physical trace space, not only a finite jet Gram.

The resulting bound supplies an explicit sufficient Newton radius. Unit-mass centroid rounding has full physical source norm at most $L_s/2$ times the total cell variance; the high-energy variance has an explicit exponentially decaying bound, leaving finite cell data. Conversely, if the normalized usable cells begin at $L_0$, the first physical thermal jet forces $K\ge c_s e^{4\pi L_0}/(1+L_0)^{s+3}$. An increasingly remote reservoir cannot absorb a fixed low-energy defect at small cost merely because its raw multiplicity is large.

The reproducer also controls every fixed energy derivative in a sufficiently strong polynomial norm. With the exponential weight $(1+E)^s e^{\rho\sqrt E}$, all derivative orders are bounded. One-sided local interpolation improves the weighted cell-error estimate, proving a qualitative all-order frame whenever $c>\sqrt2\pi$ and $2c+\rho<S$, where $S$ is the density exponent. The finite certificate is proved for polynomial weights and the smaller direct exponential range; its extension to the larger range needs an additional output buffer and is explicitly left open.

Root read the complete proof and the final weighted-norm extension. No numerical operator certificate was computed, because the needed actual canonical background and source comparison are not yet supplied. The principal bracket remains

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<0.11642055.
$$

The sharp slope and equality of the integral and real slopes remain unresolved. The new analytic deductions await separate independent review; the next constructive target is the finite low-energy source relative to its own correction frame.

## 2026-10-20: compact smoothing at the original charge

The preceding batch was committed and synchronized as `ac4fa42`. The new [Gevrey boost argument](gevrey-boost.md) changes the order of operations: subtract the canonical vacuum completion before applying the compact Lorentz average. An explicit radius-one Narain theta subtraction removes the residual scalar threshold and makes the difference square-integrable on the modular surface.

At imaginary boost time, absolute thermal bounds give an $L^2$ norm at most $Cq^{-M}e^{C_a/q}$, where $q=\cos(2\theta)$ and $|\theta|<\pi/4$. Optimizing near that strip boundary bounds each automorphic spectral block by $\operatorname{poly}(R)e^{-\pi R/2+C_a\sqrt R}$. An explicit compact positive bump of Gevrey order $3/2$ has Fourier decay $e^{-c(TR)^{2/3}}$ and suppresses the remaining root-frequency growth.

The [row inversion theorem](cusp-localization.md) compensates the exact $e^{\pi r/2}$ normalization of Maass and Eisenstein Fourier coefficients. It includes both cusp parities, repeated eigenvalues, finite exceptional modes, the continuous spectral origin, and the scalar Mellin inversion. Direct compact-boost formulas fix the scalar threshold and low-energy behavior. The actual smoothed residual has nonzero-row rapidity numerators bounded by $C(1+E)$ and scalar ordinary density bounded by $C(1+E)^{-1/2}$.

Consequently $R_a+\mathcal L_w(\nu-R_a)$ is an exact signed canonical background at the original charge, with the original MWK tail plus a polynomial remainder. It does not need the earlier charge increase $A>ae^{2T}$. Positivity and gap are separate: the high-spin edge replacement and finite prefix still have to change that signed measure. The fixed-input polynomial constant can grow as $\operatorname{poly}(T^{-1})e^{C_a/T^2}$, so narrowing the boost does not prove uniform initialization smallness.

Root derived the complex-boost and Gevrey argument and read the full spectral inversion proof. Primary references supply the spectral conventions and standard special-function estimates; the cancellation and physical-measure identification are recorded derivations. No new numerical computation was needed.

## 2026-10-20: an actual prefix with fixed rounded tail

The [canonical initialization theorem](canonical-initialization.md) replaces each exceptional finite row prefix by a positive multiple of the actual admissible input on that row. The multiple preserves the signed background's total prefix mass. This gives a positive approximate spectrum with the original gap and a compact, row-mass-zero initialization discrepancy.

A centered actual-input Gram matrix corrects a chosen finite physical family. Its exact source energy is $b^{\mathsf T}G^{-1}b$; a Christoffel leverage bound controls positivity. The remaining all-order source is at most the unmatched original source plus $\sqrt{\tau-\operatorname{tr}G}\sqrt{b^{\mathsf T}G^{-1}b}$. A transport formula for the compact discrepancy retains cancellations that total variation would lose.

All these finite corrections preserve each row's mass. Their cumulative-floor quantizations therefore have precisely the same tail nodes and fractional phases. The tail frame can be fixed before the finite correction, removing a dependence that obscured earlier initialization estimates. The actual Gram conditioning and source energy can still deteriorate with the matched dimension.

The same-charge polynomial residual permits $\gamma/\sqrt2<\beta<5\gamma/7$. Matching only mass and first energy at high-spin edges then gives a summable full source in the fixed polynomial space $\mathcal H_8^*$. A positive approximate canonical background retaining the original input gap follows. The note states the complete nonlinear continuation inequality; it has not been proved for these backgrounds. Root read the full derivation and incorporated the now-proved Gevrey prerequisite without changing that unresolved status.

## 2026-10-20: an anisotropic source and capacity comparison

The [anisotropic trace theorem](source-frame.md) retains the complete chiral Cardy action in the derivative weight. From the accepted shaped inverse, the squared continuous observation constant outside $\Omega_{\kappa A}$ has exponent

$$
k(\kappa,\theta)
=4\pi\sqrt\kappa\bigl(\sqrt{4\kappa+\theta^2}-\theta\bigr).
$$

The differentiated reproducer gives a uniform complex-energy radius $R<\theta^2A/4$. High-order local interpolation transfers the continuous observation exponent to actual integer-node clusters, assuming their movement capacities dominate the weighted cells throughout the shaped exterior. This uses fixed interpolation order, chosen after the parameters; no angular or physical derivative order enters the frame loss.

Actual cumulative-floor rounding has dual norm at most $e^{-\pi\theta\sqrt{2\kappa}A+o(A)}$. Under the uniform cluster hypothesis, pure rounding lies inside the simultaneous nonlinear radius when $\kappa<(1+4\sqrt2)\theta^2/32$. This is compatible with the limiting same-charge edge reserve near the established lower parameter. It is not a new lower bound: eventual fixed-charge density does not supply clusters beginning at $\kappa A$, and the full finite initialization and edge source still have to fit the same radius.

A separate finite-source interpolation estimate retains the actual CDF coefficients and raw cluster capacities. It bounds the linear control norm by $D+\sqrt K\,\epsilon$, with $D^2=\sum |b_k|^2/A_k$, and states a sufficient nonlinear condition for this actual source. The fixed tail phases from canonical initialization make those capacities stable during centered finite reweighting. Root read the complete proof, including the upper-frame bound and all stated conditional hypotheses. No numerical calculation was added.

## 2026-10-20: local synthesis by infinitely many cusp modes

The final part of [cusp localization](cusp-localization.md) gives a concrete mechanism outside the finite cusp exclusion. A physical atom's canonical completion has an explicit pure-cusp component with spectral coefficient $\overline{\rho_n(j)}\pi\cos(r_nv)/(r_n\sinh\pi r_n)$. Its inverse measure retains that atom. Removing the Eisenstein component adds only a locally $H^s$, $s<1/2$, density on every nonzero-spin row, and the scalar row is identically zero.

On sufficiently short windows in finitely many rows, the induced kernel has operator norm below one. A Hilbert–Schmidt Neumann equation therefore prescribes any finite signed target measure exactly on those windows, including positive integral atoms. Small atomic moves have a locally Hölder-continuous companion for every exponent below $1/2$. The outside continuum can have either sign and the scalar continuum is untouched; neither global positivity nor a complete integral spectrum is constructed.

## 2026-10-20: the wider transport's actual meromorphic remainder

The [wide energy theorem](wide-energy.md), with its [full overlap derivation](wide-window-overlap.md), reduces every genuine compressed-window test of the wider weighted transport to a one-dimensional Legendre remainder. All source rows, the MWK remainder, and the unit atom are retained. The complete normalized kernel-replacement error has exponent below $6.571$, leaving a strict margin below the energy cap $7.539822\ldots$.

The target interval has exact mirror coordinates $t(\kappa)=-21/5$ and $t(\beta)=21/5$. The finite-parameter denominator has actual simple zeros $E_m(B)=B+j_{34,m}^2/(16\pi^2B)+O(B^{-2})$, so their scaled poles are only $O(a^{-2})$ beyond that mirror. The exact Legendre simple-pole formula shows no exponential attenuation after source extrapolation.

A nearby genuine-window parameter can make one ratio residue nonzero with the expected exponential size. Its isolated contribution has normalized rate $8.322115\ldots$. More structurally, the first parameter-logarithmic derivative has residues $-40+O(a^{-2})$ at every fixed turning-point zero, so any fixed finite collection contributes with one parity sign. The other poles and analytic remainder may still cancel these contributions. No full energy lower bound or higher-gap initializer follows. Root read both proofs; no numerical pilot or additional review was run.

## 2026-10-20: a stronger universal upper bound from an arc

The [positive arc theorem](angular-contact.md) proves

$$
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le0.11638060126284143032178686505968149\ldots<0.11638061.
$$

It pushes the explicit gapped cosine equilibrium density through $j(pe^{i\theta})$. The exact potential inequality and monotonicity of its Poisson convolution control every primary radius and angle. Removing $0\le\theta<10^{-8}$ gives compact positive-width shape support. The exact stationary strength is bounded without evaluating a quadrature.

The complete modular correction uses the first four positive $j$ coefficients and rational infinite-series bounds. A separate modular transformation and Poisson estimate prove the full vacuum angular inequality, discarding the negative weight term directly with the retained mass. An endpoint shape envelope controls the entire negative-vacuum interval. The selected exact parameters are $v=8967/10000$, arc parameter $321/100$, and relative nome radius $999/1000$.

The new [256-bit scalar certificate](angular-contact-arc-scalar.json) is `PASS`: primary net angular bound $<1.983570$, vacuum raw angular bound $<1.633516$, negative-vacuum gap $>0.00873354$, and scalar primary margin $>0.1095$. The driver ran once in about $0.0024$ seconds. Its angular domains and infinite Fourier tails are analytic; no angular grid or finite root quadrature appears in the proof.

Strictness permits finite positive rational atomic approximations with nearby simple stationary roots. The retained enlarged sufficient theorem supplies integer ceiling powers and the complete three-scale exclusion, including every real primary dimension. The limiting coefficient gives the bound above. No effective charge threshold or explicit finite approximant is asserted. The published HMR positivity premise remains an accepted input.

Before the arc proof closed, a bounded 146-column contact-guided search found a separate 29-atom candidate with coefficient $0.116408310939\ldots$. Its scalar certificate passed, but its primary cover reached its configured 600000-rectangle limit after approximately $426.6$ seconds, leaving 27 pending rectangles and 299987 accepted leaves. That incomplete stream and its metadata are preserved. It was not extended, no vacuum cover was launched, and this fallback is not used in the stronger bound. All computations are terminal.

Root read the complete new geometry and upper-bound notes, scalar producer, and PASS record. The new bound improves the preceding stated coefficient by $0.00003994$ and the accepted source coefficient by $0.00045639$. It remains approximately $0.00007875$ above the established multiplier-method floor. The physical lower endpoint is unchanged:

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<0.11638061.
$$

The sharp slope remains unresolved. The same-charge construction, fixed-tail finite initialization, anisotropic actual-source criterion, infinite-cusp local interpolation, and wider-window energy reduction are the constructive continuation points. Their recorded gaps concern the complete source, usable capacity onset, or global companion positivity; none is silently promoted to an exact integral spectrum. The new analytic deductions await separate independent review.

## 2026-10-20: exact edge completion and a uniform onset

The [new completion](gap-preserving-smoothing.md) removes the infinite edge defect exactly. Matching row mass and first energy moment lets the second input derivative of the canonical kernel control the entire induced density by $C\varepsilon E^2$. The summed error is thermally convergent, has no threshold atom, and is absorbed by the exponential positive edge reserve. Complete bounded-band repair then clears a smaller gap or prescribes the actual positive boosted prefix. In the latter case the actual input cancels from the source, leaving the canonical boost difference and the small edge response.

The [charge-adapted kernel](onset-comparison.md) is an infinite convolution of uniform laws with widths $Da/(N+n)^2$, $N=\lceil Da/T\rceil$. Its variance is of order $T^3/a$. Its square-root Fourier decay dominates the actual spectral block bound, giving a polynomial residual constant at most $\operatorname{poly}(a,T^{-1})e^{Ca/T}$, uniformly over admissible inputs with a fixed proportional gap. Exact edge completion and gap repair retain positive-tail onset $O(a/T^2)$. All remaining negativity is confined to a uniform finite intermediate band.

Weighted curvature at the actual correction nodes improves the conditional nonlinear criterion to

$$
\frac12k(\lambda,\theta)<\pi\theta\sqrt{2\kappa},
\qquad
k(\lambda,\theta)=4\pi\sqrt\lambda
\left(\sqrt{4\lambda+\theta^2}-\theta\right).
$$

If usable capacities begin at the shaped cutoff itself, this becomes
$\kappa<(1+2\sqrt2)\theta^2/8$. Higher fixed edge-moment order permits $\theta$ arbitrarily close to one. The coefficient $0.478553\ldots$ covers the presently allowed real-gap range, but the required near-gap capacities and the complete initialization source remain unproved.

The same note gives an actual-source obstruction: a nonnegligible low cumulative-floor error can exceed the full raw movement capacity of a late-only correction chart. Root's [boosted-prefix ceiling](boost-prefix.md) is stronger for an immutable actual prefix. Exact differentiation of the four boosted vacuum atoms gives

$$
\Delta W_a\ge3\pi^2a^2m_2W_a.
$$

An actual-input thermal tail bound shows that a positive canonical completion agreeing with the boost through $E\le ba$, for fixed $b>1$, must have

$$
m_2\le C_{\kappa,b}a^{-2}
\exp\!\left[-2\pi(\sqrt b-1)^2a
+4\pi(e^T-1)\sqrt b\,a\right].
$$

Thus $T\to0$ and $m_2=e^{-o(a)}$ preclude extending that unchanged prefix to the late positivity onset. This does not exclude reweighting in the earlier finite band. Root read the complete new construction and onset notes; no old computation was rerun.

## 2026-10-20: a complete wide-window obstruction and a rational successor

The [local zero theorem](wide-zero.md) proves that all window zeros in $|E-B|\le2B/3$ are real, simple, above $B$, and have uniformly positive parameter velocities. A Bessel Weyl quotient has a strictly larger imaginary derivative than the rational perturbation throughout that disk. Its real monotonicity and Riccati identity give simplicity and velocity. A polynomially separated Bernstein ellipse then bounds the logarithmic derivative polynomially after all interior poles are subtracted. The entire window also has nonreal zeros outside this disk, so global real-rootedness is explicitly excluded.

The [meromorphic application](wide-meromorphic.md) now controls the full actual wider transport, including every relevant pole, the analytic remainder, the signed MWK source, and the unit atom. The poles contribute with one parity sign; the analytic remainder has a strictly smaller exponential rate. The actual first derivative-window pairing therefore has exact rate $\Phi_\beta(\kappa)$, giving complete root-energy lower rate

$$
8.32211508423\ldots>7.53982236861\ldots .
$$

This closes the earlier cancellation gap and rejects the specific degree-$.18a$ weighted Legendre compensator on $[.23a,.28a]$. Root's [target-band inequality](transport-band.md) separately proves that moving a fixed polynomial target interval cannot attenuate its isolated pole enough: the actual amplitude constraint leaves an excess greater than $.41964$. A full all-band exclusion is not asserted.

There is also a new explicit rational transport. Dividing the actual window weight by the product of its first $\lfloor.23a\rfloor$ turning-point factors exactly cancels those pole directions and the original window. Its box margin is greater than $.0403a$. The remaining-pole response has an exact product ratio and an explicit limiting potential. Its complete inverse energy and threshold anchor have not been bounded below the required cap. Root read both new proofs and their scope; no numerical pilot or independent review was added.

## 2026-10-20: global cusp and scalar obstructions

The [global cusp analysis](cusp-globalization.md) first proves a polynomially weighted $L^2$ tail bound and all-temperature convergence for finite physical seeds. That bound does not imply positivity. Exact mean coefficients of $1/|\zeta(1+2ir)|^2$ are obtained on the boundary line by mean-square Dirichlet approximation. For every nonzero finite positive atomic seed, fresh-prime ratios propagate a positive logarithmic Poisson coefficient densely along the spin-one rapidity axis. Its pure-cusp continuous companion is therefore essentially unbounded below on every open interval.

A compact $L^2$ correction seed has bounded induced Eisenstein response and cannot cancel those spikes outside its support. Hence a locally bounded canonical density cannot globalize the finite-window Neumann interpolation by finitely many such stages. Finite compact scalar completions also cannot cancel the spikes. Coordinated infinite or non-$L^2$ corrections are not excluded.

The scalar analysis gives a separate exact obstruction. For a smooth vacuum-free modular function with no scalar threshold, the stated $C^1$ origin regularity, and an integrable second scalar cumulative primitive, Mellin scattering reconstructs an ordinary continuous density. It excludes scalar atoms. Consequently an already modular cell rounding with matched mass and first moment and summable mass-weighted squared cell lengths cannot replace a continuous scalar row by integer atoms. General node motion is outside this restriction. Root read the proof and corrected one omitted plus sign in its displayed Abel asymptotic.

## 2026-10-20: two-harmonic bound and matched ideal dual

The [two-harmonic positive arc](arc-two-harmonic.md) proves

$$
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(8971/10000)
=0.11632637249961993203469110717706085\ldots
<0.11632638.
$$

Its external field has a negative second harmonic. A quartic equilibrium density remains positive; its angular maximum moves away from zero. An exact envelope derivative controls every primary radius despite the negative coefficient. The vacuum estimate discards that harmonic only where its contribution has the correct sign. The full modular correction, positive endpoint removal, negative-vacuum ray, scalar primary margin, and HMR mixing condition are retained.

The new [256-bit scalar record](arc-two-harmonic-scalar.json) is `PASS`, with primary net cost below $1.994954$, vacuum raw cost below $1.968009$, and negative-vacuum gap above $.00600553$. Its own run took about $.002$ seconds and used rational infinite-series majorants. No angular grid, shape quadrature, or old certificate replay enters the proof. Strict compact support permits finite positive rational approximation and the retained all-dimension exclusion. The published HMR positive-kernel premise remains an accepted input.

The [equilibrium-variation note](arc-variation.md) separately solves an ideal conformal primary problem by matching a positive half-angle equilibrium arc with an explicit continuous angular dual. The whole-radius Poisson lemma and global shape price give matching inequalities. Its [directed scalar record](arc-variation-scalar.json), status `PASS_IDEAL_MODEL_ONLY`, encloses the ideal threshold

$$
\mu_{\rm ideal}=0.11631462121087598273746967337365669\ldots .
$$

This ideal problem omits the modular corrections and other contour requirements. Its threshold is not used as a spectral bound or as a floor for the full modular method. The separate small floating search is preserved only as a diagnostic. The ideal scalar run took about $.229$ seconds.

Root read the complete actual and ideal proofs, both scalar producers, and both executed records. The actual bound improves the preceding stated coefficient by $.00005423$ and the accepted source coefficient by $.00051062$. All numerical jobs are terminal. The current physical bracket is

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11632638.
$$

The sharp constant remains unresolved, and the goal remains active. The next constructive tasks are the complete energy of the rational pole-canceling transport and positive finite-band preconditioning before the uniform tail onset. Any cusp continuation must overcome the new global sign obstruction. The ideal upper-model solution identifies a different remaining modular comparison, but does not supply a matching spectrum. The new analytic deductions await separate independent review.

## 2026-10-20: the half-angle equilibrium in the full modular theorem

The [half-angle construction](half-angle.md) now includes the complete modular correction, a fixed radial offset, and a positive central cut. It proves

$$
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(179433/200000)
=0.1163175542180640336907874\ldots<0.11631756.
$$

The explicit elliptic density decreases away from its center, so the cut preserves the whole-radius primary inequality. The [new vacuum proof](half-angle-vacuum.md) uses the periodic curvature inequality for $1-\cos(\theta/2)$ and the exact radial Poisson derivative. It controls the simultaneous change of radius and angle. An averaged logarithmic root distance replaces the deteriorating minimum-distance bound in the negative-vacuum comparison.

The new [256-bit scalar record](half-angle-scalar.json) is `PASS`, with primary net cost below $1.998916$, vacuum raw cost below $1.646236$, and negative-vacuum phase gap above $.01796304$. The stationary Poisson integral uses an exact finite-radius third-kind elliptic integral. The full infinite-series corrections have rational geometric majorants. The successful computation took about $.0014$ seconds; one earlier failed parameter instance is retained separately. No angular grid, shape quadrature, old certificate replay, or explicit finite quadrature at the small cut is used. Strict compact support supplies finite positive rational approximations and the retained all-dimension exclusion theorem.

Root read the two complete analytic proofs, scalar producer, and executed record. The result retains the published HMR kernel premise and has no effective charge threshold. It improves the preceding stated coefficient by $.00000882$ and the accepted source coefficient by $.00051944$. The ideal matched value $.11631462121087598\ldots$ remains a separate ideal-model result, not a physical bound or a floor for the full method. The sharp spectral constant remains unresolved.

## 2026-10-20: actual thermal reserve and distributed preconditioning

The [thermal-mean note](thermal-mean-rounding.md) gives the actual unit-cell quantization a positive bounded Peano kernel. It proves a common-sign third-jet defect for every nontrivial cell above $7/(4\pi)$, so freezing that rounding cannot produce modularity.

There is nevertheless an automatic finite correction. The actual input's normalized primary thermal law in $((E-a)/\sqrt a,J/\sqrt a)$ converges to the centered Gaussian with covariance $\pi^{-1}I_2$. Exact first-moment normalization and an exponential tilt exclude hidden mass escape on the cold side. The same limit holds for the integer nodes. Their actual derivative Gram on a fixed box near the self-dual saddle is at least $c_de^{-4\pi\sqrt a}$ at each fixed degree, whereas the actual source is at most $\operatorname{poly}_d(a)e^{-2\pi g}$. A finite nonlinear correction therefore solves every chosen fixed full jet block at the same charge and original gap. This independently recovers a finite-block property already implied by the earlier linear-order movable-cascade theorem; the new result is the Gaussian law and the actual reserve in the narrower $O(\sqrt a)$ band. It gives neither all-order modularity nor asymptotic integrality transfer.

The [annular preconditioning theorem](annular-preconditioning.md) shows that canonical restoration cannot preserve any fixed annulus $La\le E\le Ua$, $1\le L<U$, when a vanishing boost has subexponential variance. Exact convexity gives a thermal excess at least $2\pi^2a^2m_2W_a(y)/y^2$, while the actual input's mass outside the saddle annulus has exponentially small weight. The required variance bound has exponent $-\pi(\sqrt U-\sqrt L)^2/(\sqrt U+\sqrt L)$. At each fixed charge, hot asymptotics further exclude retaining any fixed positive fraction of a nontrivial boost globally.

A positive thinning construction uses precisely that annular reserve. It restores any fixed set of radial temperatures, retaining $1-O(a^2m_2)$ of the actual measure when $T\le1/a$ and $a^2m_2\to0$. Root's extension spaces temperatures in a fixed compact subset of $(0,1)$ and chooses disjoint annuli of width $O(a/k)$ around their saddles. The normalized off-diagonal row sum is at most $Ce^{-ca/k^2}$, with no factor $k$. Thus $k\le c_*\sqrt a$ exact radial equations can be restored with the same relative cost. Full angular data and the unbounded-tail restoration remain separate. Root read the complete proofs; no numerical experiment was needed.

## 2026-10-20: explicit infinite scalar and Eisenstein synthesis

The [infinite scalar note](infinite-spectrum.md) gives a convergent finite-part square-divisor operator on tempered combined discrepancies. Its multiplier $2^{ir}\zeta(2ir)$ conjugates scalar scattering to reflection. The counterterm and endpoint term are part of the limit; the raw Cardy pieces are never transformed independently.

A subtracted Narain theta kernel is Schwartz in log radius and realizes every even tempered primitive-radius distribution as a modular Eisenstein correction. The induced nonzero-spin row is a finite divisor-translate sum. The scalar row and its threshold obey a full thermal identity, preventing a hidden threshold assumption. Separately, every finite-energy compression of the scattering involution has norm strictly below one: compactness plus analytic continuation excludes a compactly supported eigenvector. This supplies an explicit extension for arbitrary admissible low-energy scalar data.

The extension has a smooth tail and does not itself solve atomicity or positivity. The candidate-level interface now fixes the Eisenstein correction from the actual scalar atoms and asks for one compatible infinite cusp expansion on all nonzero rows, with local finiteness, integer physical multiplicities, gap, and joint thermal convergence imposed on the resulting measures. No admissible new spectrum is supplied. Root read the full note and the author corrected omitted additive signs in two displayed formulas.

## 2026-10-20: rational obstruction and complete finite augmentation

The [complete rational energy calculation](rational-energy.md) rejects the previously proposed turning-point denominator. Two fixed-energy zeros near the scalar origin have opposite residues, but their weighted sum is strictly negative. The [origin-contour theorem](rational-pole.md) controls every other pole and the entire remainder on a larger ellipse. The full actual source, including all spins, the MWK remainder, and the unit atom, therefore has root-energy lower rate $8.23785928593\ldots>7.53982236861\ldots$. The normalized anchor has a nonnegative orthogonal contribution and cannot remove the obstruction.

Root proposed separating the fixed low-energy source, whose full column cost is below the available energy cap, and then cancelling all finite exceptional zeros together. The completed candidate does this. The Bessel quotient has a strictly positive Pick kernel, while its rational zero equation has a degree-33 Bezoutian. Common polynomial zeros are explicitly excluded. The confluent rank bound gives at most 66 nonreal zeros, including multiplicity. Their entire conjugate product and the two exact origin factors increase the denominator degree by at most 68.

The actual transport integrates only over $E>2$; the remaining low block is retained in the full source and has complete root-norm rate below $4.524$. Factor ratios cost only polynomial factors, so the corrected transport retains the established amplitude margin greater than $.0403a$. It cancels every finite nonreal and origin pole, as well as the original linear turning-point family. No iteration through isolated complex pairs is required.

The infinite real resolvent and normalized anchor remain unbounded from above at the required rate. The far-real-pole response scale $8.15605023122\ldots$ is above the cap, but it is not a lower bound for their aggregate: distant velocities can have either sign and must be combined with the entire remainder. The corrected candidate is preserved with that precise gap. No higher construction parameter or spectral lower bound is claimed.

Root read the complete energy note and origin-contour companion, including the global finite-pole count and the corrected source definition. The authors fixed the omitted additive sign in the actual-overlap error formula. No previous numerical certificate was rerun.

## 2026-10-20: a global operator alternative

The [global preconditioner note](global-preconditioner.md) records why leading positive-temperature pressure alone does not distinguish positive proportional gaps; this reuses the established thermal positivity argument. It then specifies a different construction problem: a positive Markov kernel supported on the modular spin congruence, commuting with the Fourier and phase operators, and admitting an analytic polar action that fixes the four signed vacuum evaluations. Such a kernel would provide a canonical positive background directly, subject to its gap and thermal-reserve conditions.

A positive rank-one kernel built from an even self-dual lattice comb commutes with the modular generators as a distribution, but has neither the Markov nor polar-domain property. It prevents an unsupported classification of all positive commutants as boost mixtures. No nontrivial kernel meeting the full interface is constructed, and exact integral design would remain necessary even if one were found. Root read the complete note.

The current bracket is

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11631756.
$$

The sharp constant and equality of the integral and real slopes remain unresolved. This batch advances the actual upper bound, positive distributed calibration, the actual fixed-block integer repair, and the precise exceptional-pole correction. The next main comparisons concern the complete real resolvent, positive canonical restoration with a changing unbounded tail, and all-order control of the actual source. The new analytic deductions await separate independent review.

All thirteen changed files passed the local link and whitespace checks. The new upper record is `PASS` and its producer hash matches the preserved script. No numerical process remains running.

## 2026-10-20: the complete infinite real resolvent

The [global real-zero theorem](real-zero.md) closes the missing aggregate comparison for the corrected rational prefix. The Bessel window has an entire genus-zero product. Its parameter derivative has a normally convergent regularized pole expansion, and the exact rational Legendre projection removes every regularizing constant and every captured pole. There is no entire remainder.

The proof controls all positive real-zero velocities and counts, including arbitrarily distant zeros. Beyond $E=3B$, the velocities are negative and their projected contributions have a common positive sign. A fixed distant pole has a strictly larger exponential rate than the entire bounded signed part. An absolute summable bound then controls the whole infinite tail, and its limiting rate is attained.

The [complete actual-energy calculation](real-resolvent.md) transfers this sign and rate to the full MWK source, all spins, the unit atom, the fixed small source, and the actual kernel. The normalized derivative-window pairing has exact rate $8.15605023122\ldots$, and the complete root energy is at least that rate. The anchor adds a nonnegative term. This rejects the corrected prefix construction against the available cap $7.53982236861\ldots$. It supersedes the previous batch's explicitly unresolved aggregate status; it does not exclude arbitrary compensators or change the spectral lower bound.

There is a concrete admissible successor outside that sign argument. Capturing the additional real-zero indices $a\le n\le1.01a$ keeps box margin greater than $.01916a$ and lowers the complete derivative-test absolute envelope by at least $.008a$. Its signed aggregate and full inverse energy remain open. The note formulates root selection as a density allocation with $0\le\chi\le1$, retaining source and target potential constraints.

One bounded [LP pilot](real-allocation-pilot.json), with its [producer](real-allocation-pilot.py), tested four prescribed initial prefixes and 150 additional allocation cells. Its sampled maxima range from $7.954498879867$ to $8.121052460334$, above the energy cap. The record separately gives the slightly smaller far-tail rates. The allocations have no continuous supremum certificate, full source/target certificate, or signed aggregate calculation. No optimality or impossibility conclusion is drawn from them. Root read both analytic proofs and the diagnostic producer; no old certificate was replayed.

## 2026-10-20: full-crossing restriction on positive preconditioning

The [tail preconditioning note](tail-preconditioning.md) proves that every vacuum-free modular primary measure of finite total variation is zero. Independent-temperature continuation gives a Fourier-invariant finite momentum lift. Its Fourier transform is a bounded continuous density, whereas integer spin supports it on a null union of hyperbolas. This forces zero. An exact canonical reference ratio whose entire remaining discrepancy is integrable must consequently reproduce that reference globally, including its low band and threshold. A viable positive correction must retain a nonintegrable tail, even if it is small relative to Cardy growth.

The actual boosted density has a uniform bulk angular entropy governed by $B=ae^{2T_*}$. Comparing narrow angular counting regions shows that an energy-only positive multiplier can reach a canonical target only at $A=B$. This statement allows arbitrary measurable multipliers and does not assume thinning. The boost's extreme polar coefficient is at most $1/2$, so genuine thinning cannot reach $A\ge B$; energy-only thinning cannot reach any canonical charge. The matched-charge exception with added mass remains open and has sublinear charge cost when $T_*\to0$.

For general spin-dependent reweighting under a thermally admissible envelope, the note gives an exact necessary and sufficient capacity inequality for every finite real combination of angular crossing kernels. Weak-* compactness turns those finite constraints into full modularity if all inequalities hold. No actual envelope is proved feasible. This identifies the remaining positive comparison without replacing it by a signed norm estimate.

The [local preconditioner theorem](local-preconditioner.md) solves a separate operator class. Fourier commutation forces every $C^3$ coefficient of a local second-order generator to be a degree-at-most-two polynomial. Phase commutation and positivity then give $L=c\mathcal B^2+\beta\mathcal B$. A differentiable analytic polar action fixing the vacuum forces both constants to vanish. The classification includes compatible conservative Doob transforms; boost diffusion also fails the analytic Gaussian domain directly. A compact, possibly signed or distributional, common-rapidity convolution fixing the vacuum has trivial separately even compression. General nonlocal kernels are not classified. Root read both complete notes.

## 2026-10-20: actual pair source and an exact radial identity

The [thermal pair obstruction](thermal-pair-obstruction.md) retains the actual positive Peano source of thermal-mean rounding. Initially coincident pairs preserving their first thermal moment have only quadratic third-jet response. Correcting defect $b>0$ above energy $L$ requires physical $\ell^2$ displacement at least $\sqrt b\,e^{\pi L}/\operatorname{poly}(L)$. A low actual cell of variance $e^{-o(a)}$ yields the corresponding exponential large-charge obstruction. The existence of such a cell is an explicit input condition, not a consequence asserted from modularity. Separated pairs retain a linear response, and general Newton shifts or other norms remain open.

The companion [radial Bernstein identity](radial-bernstein.md) proves $\int E^3|f''|^2=4\pi^2\int E^3|f'|^2$ for every finite odd radial combination. A tail mesh below $1/2$ gives a uniform sampling estimate with a compact-prefix observation, subject to movement capacity. The possible finite-dimensional kernel is not removed. Summing the available CDF bounds over all spins is logarithmically divergent in this norm, so it does not supply a new full source theorem. Root read both proofs and restored a missing additive sign in the displayed sampling estimate.

## 2026-10-20: fixed angular degree and a parity sector

The [integer-spin quadrature theorem](spin-integer-obstruction.md) makes the complete vacuum angular measure an exact positive quadrature on at most $d+1$ allowed integer spins for every fixed degree $d$ in $J^2$. It holds uniformly throughout $E\ge\kappa a$ once $a$ is sufficiently large. The proof keeps both null factors, establishes a uniform Gaussian moment limit even for unbounded $E/a$, rounds fixed positive quadrature nodes to integer spins, and solves the nearby Vandermonde system. The functional coefficients may depend arbitrarily on $a,E$. No growing-degree bound follows; explicit degree-$O(E)$ examples violate the angular implication.

The [parity construction](parity-functional.md) instead uses the cusp-$1/2$ crossing equation. Its response $F(E)+(-1)^JG(E)$ has exact exterior cone $F\ge|G|$ and a complete vacuum identity with the parity null sum retained. The strict inequality $\inf_{E\ge g}F(E)/|G(E)|>-V_F/V_G$ is necessary and sufficient for a favorable coupling. The reflected-contour analysis limits a possible gain to an exponentially small relative window under its stated regular finite-family assumptions; it does not determine the window's sign or exclude exponential tuning.

A separate Weil identity prohibits simultaneous global $S$ oddness and $T$ invariance, but the note explicitly retains representations in the physical $T$ quotient and coupled sectors. Root read both notes. No upper-bound scan or new numerical certificate was run, and the coefficient $.11631756$ is unchanged.

## 2026-10-20: arbitrary-gap atomic homogeneous construction

The [atomic scattering note](atomic-scattering.md) supplies an infinite-dimensional family of actual vacuum-free modular spectra with any prescribed finite positive gap. Every spin is integral, every atom is uncensored, the scalar threshold is absent, and the measure is purely atomic and locally finite across all rows. Its complete total variation below energy $H$ is $O(H\log^2 H)$ at fixed construction parameters, so it has absolute thermal convergence. The coefficients are signed real algebraic numbers.

The construction begins with a finite Fourier-fixed periodic vector, a prescribed initial zero block, and one reciprocal-square moment condition. The fixed eigenspace has quadratically growing dimension while the zero block costs only linearly many constraints. Möbius inversion gives an infinite radius measure and a normally convergent subtracted Narain theta series. Poisson summation produces exact scalar weights $a_n+(T/n)(\varphi*a)_n$ at $E=n^2/(2T^2)$. The reciprocal light towers and remaining continuum cancel inside convergent thermal sums, including the threshold. The nonzero-spin atoms are explicit and inherit the same gap.

The map is injective, and the finite parameter dimensions are unbounded. Repeated nonzero scalar coefficients along suitable prime multiples show that the second cumulative primitive is not integrable. This identifies the failed hypothesis of the earlier scalar atom obstruction and also distinguishes polynomial variation growth from finite total mass.

Root supplied a narrow arithmetic limitation. At square modulus, a rational Fourier-fixed vector is invariant under every unit action by cyclotomic Galois conjugation. Its expansion in divisibility indicators pairs each divisor with its complement. Vanishing through the square-root index forces every coefficient to vanish. The scalar-weight formula is triangular, so for $g>1/2$ no common nonzero normalization can make every scalar weight rational or integral. This does not classify general integral homogeneous spectra.

The result establishes simultaneous atomicity and full spin compatibility, but its signs are unavoidable and a positive continuum cannot absorb its negative atoms. No admissible positive integral spectrum is obtained. Root read the complete proof, including convergence, exact scalar cancellation, total variation, nontriviality and the arithmetic limitation. The elementary source references for the reciprocal-square identity and primes in a progression were checked.

The current physical bracket remains

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11631756.
$$

The sharp constant, a matching exact integral sequence, and equality of the integral and real slopes remain unresolved. This batch closes the complete prefix-resolvent calculation and introduces a fully atomic homogeneous mechanism. The next constructive comparisons concern a nonprefix or globally optimized finite initializer, full angular positive capacity under a changing tail, and simultaneous sign and arithmetic control beyond the new homogeneous family. The new analytic deductions await separate independent review. The exploration goal remains active.

All thirteen changed files passed the targeted local-link, whitespace, display-delimiter, Python syntax and diagnostic-record checks. The first ad hoc validation invocation misparsed added blank lines and two mathematical expressions as file issues; correcting the checker resolved those reports without changing the files. No previous certificate was replayed, and every research worker has finished this batch.

## 2026-10-20: coupled integer tail with polynomial variation

The [coupled-tail theorem](coupled-integer-tail.md) strengthens the previous signed atomic construction in an arithmetic direction. Two same-charge finite initializations satisfying the accepted reserve can share their exponentially large integer packets in every tail cell. Equal integer masses are obtained by paired movable endpoints. A signed-moment decomposition then uses one identical common unit-node design and two small residual designs. A fallback to independent designs remains polynomially bounded when the common packet is not yet affordable.

The normalized cell reserve is polynomial in cell position and moment degree at fixed charge. This uses the action variation within one cell, which is bounded by $O(\sqrt a)$, instead of comparing different spin rows by a crude Cardy bound. The complete difference repair splits into a physical raw kernel and a moment-suppressed inverse/anchor term. Splitting the input cells at energy proportional to $\sqrt e$ closes the polynomial difference estimate at output energy $e$; using the raw estimate at every earlier cell would not close it.

The resulting homogeneous difference is nonzero, purely atomic, has integer weights, no threshold or vacuum, uncensored support and polynomial total variation after summing all spins. Its negative atoms are dominated at their exact locations by the jointly constructed positive base. Actual examples use protected scalar multiplicities one and two at the same $b=\kappa a$ in the established initialization range. They give any prescribed absolute gap as $a$ increases, with no improvement of the proportional gap.

The theorem retains finite initialization as a premise. It does not remove a full unwanted low prefix, act on an independently supplied spectrum, or furnish a higher-gap positive initializer. A separate primitive-weight estimate shows why bounded Fourier-comb coefficients cannot provide the same integer mechanism. Root read the new proof and the relevant accepted repair and integer-design interfaces. The final note makes the nominal schedule, union collars, common cutoff and noncircular polynomial induction explicit.

## 2026-10-20: positive real resolvent and an actual Padé transport

The [resolvent theorem](resolvent-orthogonality.md) proves that all actual positive-real window-zero residues have exactly one sign change. An explicit rational velocity function has uniformly bounded derivative, so the residue sequence factors as $(p-q_a)h_a(p)$ with strictly positive bounded weights. The full genus-zero logarithmic derivative is therefore one positive Stieltjes transform times a linear factor, plus finite rational terms. The infinite real spectrum is retained and no entire remainder is omitted.

A weighted Frobenius–Padé system has a unique denominator whose zeros lie to the right of the physical target. Its error has an exact positive-square integral representation for the actual noncompact, infinite-mass discrete measure. The existing ordinary Legendre transport implements this weighted system at degree $m+O(1)$, with $m$ further error coefficients removed. The finite proof is supplied directly; compact fixed-measure asymptotic theorems are not applied to the varying discrete measure.

The companion [transport theorem](frobenius-transport.md) proves box feasibility at $m=\lfloor a/5\rfloor$, with strict margin greater than $.00022a$. A rational Chebyshev competitor controls the entire derivative error. Including all spins, the actual MWK source, unit atom, fixed low block and physical-kernel replacement gives the complete normalized derivative-pairing upper rate

$$
7.74572221647\ldots .
$$

This remains above the cap $7.53982236861\ldots$ and is not an upper bound for the full inverse energy or anchor. Sharper denominator-root potentials could permit more degree, and the positive quadratic error offers a separate quantitative target. The continuous Taylor–Padé proxy's rate $7.5146\ldots$ is explicitly separated from the actual construction. Root read both proofs and checked the cited primary-source scope. No numerical scan or older certificate was run.

## 2026-10-20: simultaneous actual radial frame and source

The [actual radial sampling theorem](actual-radial-sampling.md) combines the exact weighted Bernstein identity with the fixed-charge shrinking-twist-window theorem of Pal, Qiao and van Rees. Actual high-spin nodes occur in intervals of width $X^{-\gamma}$, $\gamma<1/4$, with enough multiplicity and cone slack to supply the normalized movement weights. This uses growing spins and does not assert a dense scalar row or a charge-uniform onset.

The resulting tail frame has only a finite-dimensional kernel. Reconstruction of the completed radial tests into $L^2$, and Fourier antisymmetry, show that a nonzero completed derivative cannot vanish on an entire tail. Finitely many admissible spare-node shifts therefore separate the kernel. They can have arbitrarily small source cost, although their inverse constant can deteriorate.

Independent row phases in integer rounding give a complete radial CDF source with squared norm at most $1/(2g)+1/(8g^2)$ for some realization. The cluster reserve holds for every phase, so the bounded source and full radial frame exist simultaneously for the same rounded input. No boost or polar restoration is used.

The note gives an explicit $C^{1,1/2}$ nonlinear chart and a sufficient inequality comparing the actual source with the inverse and Hölder constants. That inequality remains unproved. A late normalized reserve has an exponentially large inverse lower bound, so qualitative finiteness cannot supply it. Full angular crossing also remains outside this radial theorem. Root read the complete argument and corrected the external attribution to Pal–Qiao–van Rees.

## 2026-10-20: positive capacity and a compact negative part

For each fixed target $100\le A<ae^{2T_*}$, the [positive-capacity note](positive-capacity.md) constructs a bounded signed multiplier of the actual boost. It represents the full canonical crossing budget, equals one on a prescribed finite prefix, is positive eventually and decays uniformly across spins. A compact-moment-cone argument supplies the previously unstated upper bound on the chosen edge replacement. All possible negativity is confined to a compact annulus.

A common positive envelope is equivalent to a one-sided comparison between positive test mass on that annulus and the positive part of the signed representative, with an error controlled by the test's weighted negative part. This is the remaining uniform inequality; the existence of a bounded signed representative does not prove it.

For every fixed finite angular family, a compact actual Gram correction gives exact positive calibration at relative cost $O(m_2)$ for sufficiently small width. At fixed admissible width, finite cone separation also gives positive compact-density realizations, without a common bound. The near-identity width threshold must deteriorate along a rich family exhaustion: otherwise a canonical limit would retain a uniform positive fraction of a nontrivial boost, contradicting its hot growth. The original atomic input can also be the singular limit of finite smooth calibrations. Root read the complete note; no all-family positive estimate is claimed.

## 2026-10-20: nonlocal positive-kernel restriction

The [spin-preserving classification](spin-preserving-preconditioner.md) treats a Feller Markov kernel on all real momentum space, with exact quadratic-spin preservation, separate parity and Fourier commutation. The quadratic commutator gives dilation covariance, and hyperbolic coordinates reduce the kernel to a positive one-dimensional wave equation. Its solutions are translation/reflection mixtures. Feller continuity across the null cone identifies one common even boost law. Protecting a positive gap forces compact support, and compatible canonical vacuum fixation forces the identity on physical even tests.

The [spin-jump theorem](spin-jump-preconditioner.md) covers finitely many smooth invertible jumps satisfying the explicit Schwartz-domain condition. Their finite Fresnel sums are entire in reciprocal modular time; integer-time commutation extends to continuous time and forces exact spin preservation. A second version assumes a bistochastic kernel and forward and reverse exponential moments. Neither result covers every positive operator. Arithmetic Hecke-type selections defined only on the physical spin rows and kernels outside the stated domains or moment hypotheses remain open. Root read both complete proofs; these are method restrictions, with no new spectral bound.

## 2026-10-20: exact finite-family positive witness

The [Gaussian parity theorem](gaussian-parity-envelope.md) constructs a positive finite primary witness for every fixed finite thermal/parity evaluation and derivative space. Centered Laplace moments converge to positive Gaussian quadrature blocks; the exact finite interpolation system then has positive weights at $E=a/t^2+O(\sqrt a)$, using only spins zero and one. The complete vacuum null factors and self-dual temperatures are retained. Injectivity makes the vacuum action strictly negative for every nonzero cone-positive kernel above $\kappa a$, $\kappa<1$.

Thus the exact parity coupling ratio satisfies $q_a(\kappa a)/R_a<1$, even with arbitrary charge-dependent coefficients and exponentially precise cancellations. This closes the fixed Gaussian family's previously undecided exponentially balanced window.

The [rational-cusp theorem](rational-cusp-witness.md) extends the nonpositive-vacuum conclusion to a fixed finite network of rational cusp evaluations, including exchanges between distinct residue characters. Positive finite residue vectors, uniform lifting to a common modulus and a matrix $I+O(e^{-ca})$ give exact moments at $E=a/t^2\ge a$. Its integer spins remain in a fixed finite range. Sine equations are included by spin symmetry.

These witnesses match only their specified finite equations. They are neither full modular spectra nor integral spectral constructions. Moving or coalescing temperatures, growing family size, degree or cusp denominator, and non-evaluation contour families remain outside the stated results. Root read both notes and checked their elementary primary references. No new upper search was run.

The current physical bracket remains

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11631756.
$$

This batch makes concrete progress on integer coupling, the actual whole-spectrum compensator and radial source control. It does not determine the sharp constant or prove equality of the integral and real slopes. The most direct next tasks are compatible Padé denominator/error estimates and full inverse control, positive finite-band initialization or exact-support surgery beyond the old reserve range, and the all-angular one-sided capacity estimate. All new analytic deductions await separate independent review. The exploration goal remains active.

The nine new notes and two updated records passed the applicable targeted local-link, whitespace and display-delimiter checks. Previously passed checks on three frozen notes were reused; the other new-note markup and root's changed links were checked directly. No old numerical certificate was replayed. All research workers have frozen this batch.

## 2026-10-20: actual Padé error below the pairing benchmark

This continuation treated the previous batch as substantive progress and concentrated the quantitative lower route on the two outstanding Padé estimates. They now fit at $m=\lfloor .227a\rfloor$, with the actual infinite discrete measure retained.

The new [sampling theorem](resolvent-sampling.md) proves a uniform norm comparison for every polynomial of the required growing degree. The actual square-root window poles have bounded lattice discrepancy and uniform separation; the latter uses the explicit coefficient phase, including its apparent quotient exception. A normal-family and Jensen argument gives a uniform band-limited sampling inequality despite the finite initial hole. Rational functions with the reference denominator have exponentially small Fourier tails, so the comparison transfers to their exact point values.

A stronger version uses an orthonormal rational basis with arbitrary lower imaginary poles. Exponentially weighted Fourier convolution gives a uniform tail bound for every varying denominator whose real roots are at or below the target endpoint. This includes the actual interpolation polynomial $W$ and the full positive quadratic-error denominator. No limiting continuous approximation of the discrete measure is assumed.

The [denominator theorem](pade-root-potential.md) brackets the actual Padé roots between two positive orthogonality problems on the same discrete support. A Möbius substitution removes the degree dependence from the upper reference weight. Sampling gives the required Bernstein–Markov inequality, hence its arcsine zero limit and actual root-potential lower bound

$$
G_+(4.2,-1)=.254126630557\ldots .
$$

The corresponding box margin at degree $.227a$ is at least $.000892060869\ldots a+o(a)$. The transformed support endpoint and the entire infinite atom tail remain explicit.

Independently, the [square-error theorem](pade-error-rate.md) improves the exact positive error integral. Its finite trial polynomial is governed by the Green potential of the actual target error zeros. A monotone-weight comparison to Jacobi zeros, two exact finite-degree root moments and a Hermite remainder of known sign give their average Green lower bound $g_*=1.72444376355\ldots$. Thus the endpoint error has rate at most $-2(.227)g_*$. Including the full source, low block, unit atom and physical-kernel replacement gives

$$
\limsup\frac1a\log\!\left(
e^{4\pi\beta a}|\langle\dot G,h\rangle|
\right)
\le7.5392176156\ldots
<4\pi\sqrt\beta=7.5398223686\ldots .
$$

The new [rational interval checker](pade-error-check.py) passed. This is an upper bound for the exponentially rescaled actual pairing, not for the exact unit-energy quotient: the inherited derivative-window energy estimate is only an upper bound. The note makes this normalization limitation explicit and writes the complete inverse-plus-anchor problem as a Hilbert-valued projection error and an exact dual supremum. Uniform physical-kernel replacement is already subcritical, but a reverse comparison from window coefficients to energy and a completeness result remain missing. Higher fixed-denominator window derivatives have simultaneous simple-pole numerators, which suggests a block approximation problem; repeated poles are not intrinsically required.

No higher-gap initializer follows yet. Root wrote the sampling argument and read the new root and error deductions; these are research derivations pending separate independent review.

## 2026-10-20: prescribed integer packet and negative-companion cost

The [prescribed-tail theorem](prescribed-tail.md) resolves exact negative-atom overlap in the future canonical tail under a cell-capacity hypothesis. Subtracting the requested integral packet from the current moment functional leaves the signed-functional unit-node theorem applicable when the original variation reserve exceeds its mass. The combined cell still matches every moment and its integer mass; its full inverse and direct anchor repair therefore has exactly the original summable budget.

For a packet count bounded by $e^{sa+o(a)}\operatorname{poly}(E)$, a charge-uniform sufficient onset is $E\ge\lambda a$ with $s<2\pi\sqrt{2\lambda}$. The stronger row-dependent action criterion identifies a central-spin cone immediately above the desired gap at the original prefix exponent. The old fixed-charge polynomial difference theorem supplies no bound on the charge dependence of its coefficient, so that hypothesis remains explicit.

A separate aggregate obstruction uses homogeneous modularity and the sign of $(E-\kappa a)e^{-\beta E}$. If the correction deletes the whole prefix below $\kappa a$, has lowest energy $\delta a$, and postpones all additional negative atoms until $\lambda a>\kappa a$, its variation exponent must satisfy

$$
s-\sigma\ge2\pi(\lambda-\kappa)\sqrt{\delta/\lambda}.
$$

For the actual canonical prefix, a scalar cell just below the cutoff gives $\sigma=4\pi\sqrt\kappa$. At source-scale cost, negative companions therefore cannot skip any fixed interval above the new gap. Postponing them until the generic all-row sufficient onset has an additional quantified cost; favorable central-spin placement remains consistent with the bound. The finite interval of positivity and the complete response exponent are still the constructive obstruction. Root read the note; no changed gap slope is claimed.

## 2026-10-20: full angular corridor obstruction

The [corridor barrier](corridor-frame-barrier.md) constructs exact separately even Fourier-odd Gaussian packets, concentrated in both momentum coordinates near a growing radius. Their scalar-row trace norm grows polynomially, whereas every derivative observation on an eventual proper high-spin cone is exponentially small, even with arbitrary thermally summable weights. Finite physical tests approximate these packets with a common Gaussian majorant.

Consequently the genuine near-edge Pal–Qiao–van Rees reserve cannot frame the full discrete-spin trace norm. Arbitrary finite bulk initialization and deletion of a fixed finite jet space do not remove the obstruction. This is not an ambient function that vanishes on all physical spin rows: the scalar trace is explicitly nonzero.

The same trace norm gives a deterministic all-angular bounded-CDF source estimate. A radial companion calculation quantifies the inverse loss after deleting low Laguerre jets and retaining finitely many earlier energy observations. Neither argument proves that the actual source excites its badly observed directions. A source-aware estimate or unbounded bulk reserve is therefore still possible. Root read the new note; the already proved radial frame is unaffected.

## 2026-10-20: arithmetic rational-cover restriction

The [rational-cover theorem](rational-cover-preconditioner.md) derives a Hecke normal form from universal modular preservation, rather than assuming that form. Smooth quotient bump functions separate distinct rational evaluation cosets, forcing every finite constant-coefficient operator to contain complete double cosets. The canonical upper-triangular spectral extension is positive precisely when its reduced Hecke coefficients are nonnegative. Comparing its mass on spin one and spin zero then forces any Markov extension to be the identity.

The complete spin-one null terms independently rule out changing a chosen seed's canonical charge, even with signed coefficients and an added thermally absolute cone-supported homogeneous correction. Any change left in that case is supplied entirely by the separate homogeneous correction.

The companion [normalization theorem](hecke-markov-normalization.md) tests all fixed spin-dependent probabilities on the two prime Hecke branches. An Eisenstein eigenfunction's scalar and first two nonzero coefficients determine probabilities that depend incompatibly on its spectral parameter. Thus no such fixed Markov rule preserves every smooth modular function. The Eisenstein diagnostics are not members of the physical spectral class; the note does not assert failure on every individual admissible seed.

Energy-dependent weights, extra branches and seed-dependent nonlinear redistribution remain outside these statements. Both notes passed their targeted checks and were frozen; root read them without commissioning an additional independent review.

## 2026-10-20: growing integer-spin certificate and radial dual

The upper route moved to a genuinely growing polynomial space. The [integer-spin hierarchy](integer-spin-hierarchy.md) imposes Gaussian Fourier oddness and the complete vacuum by exact coefficient equations. It combines exact half-line sum-of-squares certificates for finitely many integer-spin rows with an Archimedean two-variable certificate on the compactified continuous tail, including the boundary at infinite energy. Every feasible point is a whole-energy, whole-spin certificate.

The hierarchy captures every polynomial functional whose leading angular homogeneous form is strictly positive, at some finite row cutoff and tail degree; no charge-uniform degree bound or completeness for a vanishing leading form is claimed. One elementary central-factorial seed was investigated symbolically. Its Fourier projection fails on an explicit unbounded sequence $J\asymp\sqrt E$. The [script](angular-factorial-probe.py) and [record](angular-factorial-probe.json) preserve that failed pilot, not a sampled positivity certificate.

The [radial companion](growing-jet-variational.md) gives the exact growing-order primal and matching moment dual, with explicit complete-vacuum moments and a checked conic interior condition. Dropping only the Fourier constraint yields a sharp sign threshold at the smallest Gaussian-quadrature node. Its continuum logarithmic-energy problem is solved by an explicit elliptic endpoint curve and positive equilibrium density.

The smallest actual zero still requires an edge transfer argument; weak zero-measure convergence is insufficient. Even a successful transfer would describe only the raw moment relaxation, not the constrained modular functional. No stronger upper coefficient was constructed. The new files passed their targeted checks; old upper certificates were not rerun.

## 2026-10-20: one-sided atomic sampling and analytic saturation

The [new sampling theorem](one-sided-sampling.md) gives a genuine all-family inequality for the actual input:

$$
\nu(f_-)\le C
\left(\int|q_a||f|\,d\beta\right)^{1/2}
\left(\int Hf_-\,d\beta\right)^{1/2}.
$$

The fixed-cutoff canonical completion is cleared of its low band and threshold, retaining the direct anchor. It represents every physical point evaluation by the positive exterior and yields a uniform local analytic radius. Analytic propagation transfers almost the full canonical tail exponent back to spin edges. The boost has a strictly larger lower exponent, so a one-sided negative-peak estimate decays faster than the actual input's cell counting rate. This justifies the entire atomic sum over all energies and spins, rather than using local convergence alone. A sufficiently slow strictly decaying envelope $H$ is allowed.

The estimate remains Hölder. It does not imply the linear capacity inequality. If no common positive envelope exists, the normalized capacity witnesses have a nonzero rowwise analytic subsequential limit, nonnegative on the boosted support and zero at every original input level. At least one fixed row contains infinitely many double zeros. Its normalization survives on the compact negative annulus.

Positive canonical-weighted mass may escape to infinity, so the proof does not identify a limiting signed budget or evaluate the limiting function at the polar vacuum. The saturation pattern itself remains possible within the present argument; gap or charge slack has not been shown to exclude it. Constants are fixed-input constants, without charge-uniform control. Root read the new argument, and the worker froze the file after its targeted whitespace check.

The physical bracket remains

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11631756.
$$

This batch supplies compatible actual Padé box and rescaled-pairing estimates, a uniform discrete sampling bridge, exact prescribed-node capacity with a negative-companion delay bound, and a new all-angular Hölder estimate. It also identifies the bulk-observation obstruction and a concrete growing upper-certificate problem. The sharp slope and equality of the integral and real slopes remain unresolved. The most direct continuation is the complete Padé inverse and anchor in their actual norm, followed by a row-dependent finite-capacity initialization or exclusion of the analytic saturation pattern. All new analytic deductions await separate independent review. The exploration goal remains active.

The ten new analytic notes, two new scripts, one symbolic-pilot record and two updated records passed their applicable targeted checks. Worker checks on frozen files were reused. Root checked its new sampling note and the one-sided note's markup and links, the changed record links, and the tracked whitespace diff; no previous numerical certificate was replayed. The new exact rational constant check passed once, and the failed symbolic pilot remains clearly marked as such. All research workers have frozen this batch.

## 2026-10-20: exact derivative energy normalization

This continuation treated the preceding batch as substantive progress and targeted the actual energy denominator and full inverse interface. The new [derivative-window theorem](derivative-window-energy.md) closes the former:

$$
Q(\dot G_\beta)=\exp[-8\pi\beta a+o(a)].
$$

The proof first derives the sharp upper rate $\limsup B^{-1}\log\|P_B^{-1}\|\le8\pi$ from the accepted directional propagation theorem. The physical low-domain action is at most $B$. At the scalar origin, the two negative-ray banks isolate the explicit square-root coefficient; Cauchy control of the remaining entire function retains its zero and makes the reference measure integrable. This gives a Hilbert bound for the full response, including the rank correction, without substituting an analytic-column bound for an operator estimate.

A genuine derivative window has interior norm of zero exponential rate and the already proved discarded-tail energy upper rate. Combining these facts gives the matching denominator. The same argument controls the energy Gram of every fixed derivative span of the stated orders with subexponential condition number. It gives no growing-span estimate.

Consequently the previous actual Padé pairing rate $7.5392176156\ldots$ is also an upper rate for its exact unit-energy derivative observable, strictly below $4\pi\sqrt\beta=7.5398223686\ldots$. The complete inverse and normalized anchor are still unbounded by this argument. The earlier square-error note now links this additional normalization theorem. Root read the proof; no old interval certificate was rerun.

## 2026-10-20: resolvent Hilbert space and angular energy

The [resolvent energy-space note](resolvent-energy-space.md) constructs an exact entire Cauchy Hilbert space from the actual positive discrete measure. Its reproducing kernel and norming weights are explicit. The latter are $1/(h_n|\mathcal A'(p_n)|^2)$, so the positive Stieltjes residues are not themselves sampling weights for entire responses.

The actual positive-zero product gives a nonzero square-integrable function at the critical bandwidth that vanishes at every resolvent node. Its decay follows from a lower count of the exceptional window zeros and the exact Bessel formula. Thus the strict-bandwidth sampling theorem does not extend to the full critical function class, and critical bandwidth alone does not identify modular inverse responses with the Cauchy space.

A stronger full-spin obstruction is explicit. Put $\sigma=\delta_4-2\delta_9+\delta_{16}$ in row zero and $-\sigma$ in row one. This source annihilates every radial datum, every ordinary row mass and the scalar square-root moment. Nevertheless the scalar kernel response has leading term

$$
-16\pi^2\frac{\zeta(2)-1}{\zeta(3)}\,e,
$$

so its actual inverse energy is strictly positive. The exact inverse-response kernel must therefore be controlled on the relevant spin-resolved source class; a universal radial comparison remains false after those elementary moment conditions. This does not decide the particular compensated MWK source. Root read the new note and reused its passed targeted checks.

## 2026-10-20: positive path with a mixed polar source

The [mixed-polar theorem](mixed-polar-positivity.md) strengthens the all-angular negative-value sampling estimate from exponent $1/2$ to $2/3$. Signed rapidity gives two-sided neighborhoods even at a spin edge. A negative value persists over a length proportional to its square root under the actual curvature bound, and the larger boosted tail exponent makes the resulting estimate summable over every original level and spin.

The full capacity theorem then gives, for every $0<\theta\le1$, a positive absolutely continuous spectrum for

$$
v_\theta=(1-\theta)v_a+\theta\mathcal L_wv_a,
\qquad
\frac{\theta}{2}\le h_\theta
\le\frac{3\theta}{2}
+K(1-\theta)^{3/2}\theta^{-1/2}.
$$

Every angular crossing equation, integer spin and the boosted positive gap are retained. The polar total-variation error is at most $8\theta$. Positivity and one suitable radial crossing equation bound every thermal sum uniformly as $\theta\downarrow0$. Subsequence limits therefore restore a canonical positive measure, but the diverging density cap allows concentration and does not prove canonical smoothing.

An integral realization of the same path with a common positive gap would have an integral canonical limit by uniform local count bounds. Such finite integer initialization has not been established. Nor has a permitted canonical charge change been shown to supply the positive mixed-polar direction. The attempted boost-generator argument cannot simply be paired with the saturated analytic limit, because the available tail decay is below the input growth rate. Root read the complete proof; the fixed-input constants are not asserted uniform in charge.

## 2026-10-20: cumulative restriction on upward transport

The [monotone-transport theorem](monotone-transport.md) concerns exact spectra themselves rather than universal operators. A homogeneous thermally summable signed energy measure with positive support gap cannot have a nonzero cumulative function of one sign. Its hot transform would have a polynomial lower bound, while modular symmetry equates it to an exponentially small cold transform.

Thus two same-vacuum spectra with positive shifted gaps cannot have one cumulative energy count dominate the other unless their energy marginals coincide. A positive coupling that only moves energy upward must preserve energy almost everywhere. Improving a gap through redistribution requires compensating cumulative crossings; spin changes at fixed energy are outside this obstruction. The proof does not assume finite total mass or integrality. Root read the new note, whose targeted checks passed.

## 2026-10-20: inverse-weighted actual rounding covariance

The [actual covariance theorem](source-covariance.md) replaces a worst-frame source estimate by the exact expected correction cost. For common row phases, the source covariance is the Brownian-bridge kernel of the actual fractional cumulative masses. Its Fourier factorization retains cancellation along the whole row. Independent unit-cell sampling gives a different covariance, localized inside each actual unit cell.

A deterministic reserve is constructed from whole unit quantile cells inside disjoint actual PQR energy windows. The reserved nodes and finite kernel-separating surgery are frozen before randomizing the remaining cells. The correcting Gram and nonlinear chart are therefore fixed. The reserve's aggregate CDF bias is at most one before surgery, with a radial source norm at most $1/(\sqrt2 R)$.

For this actual construction,

$$
\mathbb E\|A^\dagger b\|_2^2
=\lim_m\left[
(b_m^{\rm res})^{\mathsf T}G_m^{-1}b_m^{\rm res}
+\operatorname{tr}(G_m^{-1}C_m)\right].
$$

Each random-cell contribution is bounded by its energy variance times the maximum observed derivative leverage. A density floor $\rho$ on the entire unit cell gives the sharper variance bound $1/(12\rho^2)$. If the displayed expected cost is below one quarter of the squared nonlinear radius, some realization admits an exact all-radial correction. Smallness of this source-weighted quantity, especially its finite earlier cells and reserve bias, remains unproved.

The note also proves an actual-source obstruction to merely postponing the normalized reserve. Above the stated positive gap, every nonintegral input has a fractional plateau or non-Dirac unit cell with strictly positive variance for the first radial test. Its inverse-weighted expected cost then grows at least as $e^{4\pi R}/\operatorname{poly}(R)$ for a late reserve with the stated observation budget. A correlated exceptional phase or larger movement capacities are not excluded. The exact Schur-projected covariance formula retains both mean bias and cross terms and is distinguished from nonlinear initialization or probabilistic conditioning. Root read the complete note; its targeted whitespace check passed.

## 2026-10-20: one Padé transport for a window continuum

The [growing-block transport](window-block-transport.md) adds a common finite-degree determinant and turning-point factors to the actual Padé denominator. In a balanced two-component Bessel basis, every fixed-denominator parameter derivative is a rational combination of the window and its first derivative. The common determinant is exactly the previously known zero-velocity polynomial. Clearing its powers and the turning-point poles gives one ordinary projection whose error for every order $k\le K=\lfloor10^{-4}a\rfloor$ is the same positive Padé error multiplied by an explicit rational coefficient.

The degree accounting is exact: with $m=\lfloor .227a\rfloor$, the projection degree is $m+2K+O(1)$. The extra box cost leaves margin greater than $.00037a$. A fixed small source fraction $E\le10^{-3}a$ is retained and bounded in the complete augmented norm at rate below five; it is not discarded from the physical source.

The physical seed has fixed finite smoothness at its moving edge, so derivatives whose order grows with charge cannot be treated as genuine Hilbert vectors. Instead the high-order identity is used only for the entire interior formula on source and target. Its balanced system is holomorphic on a parameter disk of radius proportional to $a$, with exponential growth bounded there. Cauchy estimates show that truncation after $K$ terms is superexponentially accurate for every physical parameter shift of size $o(a)$. The associated coefficient sum has subexponential size.

This proves, for the same modified compensator, the actual unit-energy pairing rate at most $7.5392176156\ldots$ uniformly over $\gamma\in[\beta-\delta_a,\beta]$ for every $\delta_a\to0$. It also controls the stated fixed derivative spans. Growing signed combinations still require the exact quantity $\mathbf I_a^*\mathsf G_a^\dagger\mathbf I_a$; diagonal energy bounds do not control it. The whole energy-only window subspace is itself proper in the spin-resolved Hilbert space. Further angular tests or a special projection estimate for this source are therefore necessary even if that Gram problem is solved. The normalized anchor remains separate. Root read the new construction; no old numerical scan or certificate was replayed.

## 2026-10-20: exact integral prefix synthesis on an auxiliary base

The [central-packet theorem](central-packet.md) constructs a genuine integer homogeneous correction whose restriction to $\Omega_{\kappa a}$ is exactly the negative of a prescribed canonical-rate integer prefix. Every additional signed atom lies strictly outside that shaped band, hence in its central-spin cone immediately above the cutoff.

The complete shaped column, including the inverse and direct normalized anchor, bounds the prefix's exterior coefficient at rate

$$
s_q=4\pi\sqrt{\kappa(1+\chi^2\kappa)},
\qquad \chi=q/(4\pi)>1.
$$

The bound follows from an all-spin two-variable maximization, with a safe enlarged source domain. It is an upper bound on this completion, not a necessary cost. Every fixed $q>4\pi$ is allowed, so these rates approach $4\pi\sqrt{\kappa(1+\kappa)}$ from above.

A sufficiently larger auxiliary charge supplies strict capacity over this coefficient. Its accepted initializer starts below the prescribed prefix, and other common low atoms are explicitly retained. Forced-node designs include the original prefix at its exact locations. A localized common-packet lemma places all residual difference nodes outside the shaped boundary, and repair cutoffs containing the whole shaped band keep that restriction exact.

The coupled tail now has a charge-uniform coefficient estimate. A polynomial bootstrap exponent $\lceil\sqrt A\rceil$ absorbs the normalized cell-reserve loss. Splitting raw repair at cell front $\sqrt e$ closes the induction from its initial scaled front; complete nonraw and anchor terms remain exponentially summable. Thus

$$
|\eta_a|(\{E\le H\})
\le e^{s_q a+o(a)}(1+H)^{\sqrt A+O(1)},
$$

and the degree growth costs only $o(a)$ at scaled energies and fixed temperatures. Negative atoms are dominated at their actual locations by the auxiliary base.

The two positive auxiliary spectra still have common low atoms. Their difference supplies the prescribed homogeneous surgery, but neither becomes a higher-gap spectrum by that fact. The original base has smaller action at the shaped boundary, and positivity in the intervening finite action band remains unproved. A separate exact anisotropic $S$ comparison shows that the stated fixed-parameter, fixed-degree absolute-variation tests cannot exclude companions in the favorable cone at source-scale cost. It proves no capacity there. Root read the complete note; the worker's whitespace check passed.

## 2026-10-20: admissible Gaussian–eta transfer from a new source

The upper route found the 2026 primary source [OpenAI, Chapter 1](https://cdn.openai.com/pdf/ten-proofs-oai.pdf), whose high-dimensional sign-uncertainty theorem has an exact Gaussian Mellin construction. The new [transfer note](mellin-transfer-obstruction.md) first identifies why its raw Schwartz profile cannot be inserted into the present imaginary vacuum: a remote positive dilation interval makes its origin Taylor coefficients grow faster than any geometric rate, and Fourier oddness then excludes every positive exponential radial moment. The canonical Bessel-vacuum pairing consequently diverges.

The same source has an exact signed compound-Poisson Gaussian representation whose total variation has every exponential moment. This permits an alternative transfer by the exact Virasoro character factor $D_c(q)=\prod_{m\ge1}(1-q^m)^{2(c-1)}$. The new Gaussian–eta integral is defined for every real $c>1$ and retains the four vacuum terms.

The full-spectrum interchange is proved, not inferred from Schwartz decay. Canonical modularity bounds the dressed thermal partition function polynomially at both ends. A temperature displacement of order $\beta^2$ bounds each required primary moment without losing the eta cancellation of hot growth. The absolute summed integrand is at most a fixed power of $\beta$ or $\beta^{-1}$, hence integrable against the signed measure's total variation. Symmetry of that measure and oddness of the differential multiplier then give the exact complete crossing identity.

Primary nonnegativity on the full unbounded interval and a positive vacuum action remain open for this concrete dressed family. Formal joint critical-point equations show that a regular real vacuum saddle would have a negative cubic multiplier; this is a diagnostic, not a sign theorem, because dominance, contour deformation and competing contributions remain unproved.

The helper's [positive dimension descent](dimension-descent.md) gives a separate exact polynomial mechanism. A Gamma average maps an odd generalized-Laguerre polynomial in dimension $2n+2$ to an odd ordinary-Laguerre polynomial in dimension two and preserves exterior positivity. Its complete vacuum is a shifted Gamma expectation. The high-dimensional theorem does not by itself determine that sign or provide an appropriate polynomial family.

Root read both notes. Their new-only link and format checks and one exact cubic identity passed. No old upper certificate, parameter scan or gap coefficient was changed.

The physical bracket remains

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11631756.
$$

This batch proves actual energy normalization and a nearby-window continuum estimate, an exact integer prefix correction with controlled shaped support and charge dependence, an all-angular positive mixed-polar path, and an admissible new upper-functional transfer. It also identifies the angular complement and replaces a worst-frame source estimate by an exact covariance quantity. None supplies the positive higher-gap finite initialization or the matching universal bound required to determine the sharp constant.

The most direct next tasks are the actual spin-resolved inverse and anchor for the Padé source, original-base capacity for the synthesized integer packets, and the two signs of the dressed Gaussian–eta family. The source-aware rounding route now has a precise inverse-weighted covariance and reserve-bias target. All new analytic deductions await separate independent review. The exploration goal remains active.

All nine new analytic notes and the three updated records passed their applicable targeted checks. Worker checks on five frozen notes were reused; root checked the other four notes' markup and whitespace, the new and changed local links, and the tracked diff. The two new symbolic identities passed once. No old certificate or numerical parameter scan was replayed. Every research worker has frozen this batch.

## 2026-10-20: actual energy of a lower macroscopic window

The preceding batch is classified as **progress**: it established actual derivative normalization, a nearby-window continuum, an integral prefix correction on an auxiliary base, and an admissible upper-functional transfer. The sharp physical slope remained undetermined. Lacia reread the entry in full and reactivated the six research directions, concentrating on the missing angular energy, original-base capacity, source covariance after finite initialization, and the new functional's signs.

The [macroscopic energy theorem](macroscopic-window-energy.md) proves

$$
Q_{\beta a}(G_{\gamma,a})
=\exp[-8\pi\gamma a+O(\log a)]
$$

uniformly for $\gamma$ in every compact subset of $(0,\beta)$. The proof uses positivity on both sides of a shaped row boundary, followed by local analytic approximation and a polynomial endpoint estimate. Boundary offsets from integer spins of size $O(\sqrt a)$ form a fine mesh of a fixed energy interval. Their oscillatory phases cannot all vanish, giving a matching lower bound without a sharp local inverse estimate.

For $\kappa=.15$, $\beta=.36$ and the target $[.23a,.28a]$, every individual window with $\gamma\in[.15,.28]$ has actual normalized response at most rate $7.5134926554$, below the cap $7.5398223686$. This holds for every full-box compensator. At $\gamma=.24$, the low source exceeds the entire target capacity and therefore survives every such compensator, but its rate $6.7138061666$ is too small to violate the cap. The exact rational inequalities, rather than the displayed decimals, prove the strict comparisons. A source-only cap violation requires $\gamma>.300537$, above the target. The remaining larger-scale test requires its actual signed projection.

The complete source, low block, unit atom and positive anchor coordinate remain present. An individual observable bound does not control the inverse Gram of a family or the whole energy. Root read the new proof; no previous certificate or scan was replayed.

## 2026-10-20: canonical charge change beyond a common boost

The [charge-direction theorem](canonical-charge-direction.md) excludes a common finite signed boost kernel from sending $v_a$ to any nonzero multiple of $v_A$ when $A>a$. The scalar imaginary trace is a two-atom rapidity measure. Its first Fourier zero is not a zero of the new-charge trace, giving both nonexistence and a positive total-variation separation. Compact distribution kernels and bounded compatible multipliers are excluded by the same zero. The compatibility of the polar continuation is explicit.

Actual hot radial crossing tests separately prove that $b_A$ and $b_A-b_a$ are unbounded in the canonical sampling norm $\mathcal N_a(f)=\int|f|\,d|\xi_a|$. Their budget-to-norm ratio grows like $\exp[2\pi(A-a)/y]$ as $y\downarrow0$. Thus an upward charge shift cannot be justified by a small bounded perturbation of the existing mixed-polar construction, and no canonical new-charge measure is dominated by a fixed multiple of the old canonical magnitude.

These are restrictions on the chosen operator and norm. The same tests are nonnegative on the physical positive-gap support and have positive new-charge budgets, so they do not obstruct a general positive canonical capacity construction. Such a construction must allow enough thermal growth and a primary transformation beyond common rapidity convolution. Root read the complete scoped note and reused its targeted whitespace check.

## 2026-10-20: actual signs for positive dilation and the signed source

The [positive-dilation theorem](positive-dilation-obstruction.md) analyzes the dressed Gaussian–eta integral for a fixed compact nonzero nonnegative dilation law and every nonzero fixed odd differential polynomial. Its unique vacuum saddle satisfies $1<z_v<\pi/3$ and $\beta_v>2\pi$. The eta reflection identifies a primary at

$$
\gamma_{\mathrm{ref}}
=\frac{1+(\beta_v/2\pi)^2}{12}>\frac16
$$

whose action has the opposite sign to the complete vacuum. The primary-to-vacuum ratio is a negative positive-prefactor multiple of $\exp(-c\beta_v/6)$. Its small magnitude does not remove the exact sign violation.

This is an actual asymptotic sign theorem. A positive exponential tilt gives a centered Gaussian limit, while strict phase concavity and both thermal endpoint estimates justify the full integral. The vacuum amplitude retains the two null factors. If the odd multiplier vanishes to even order at the vacuum saddle, its local Gaussian derivative changes both signs together and the opposition persists. An odd-order zero forces a negative primary at a nearby fixed slope. Thus no fixed positive dilation law and fixed odd multiplier produce a useful whole-tail-positive functional at a threshold slope at or below $1/6$. Signed laws and charge-dependent families remain outside the theorem.

The [signed-source calculation](source-dilation-tilt.md) treats the actual shell from the cited source separately. For small fixed source parameter, its real dressed-vacuum saddle lies in the transition interval and has positive curvature. Its temperature is $\log(1/\epsilon)+\log\log(1/\epsilon)+O(1)$. At the resonant frequency $2\pi/B$, however, the negative shell dominates the distant positive shell in the tilted characteristic modulus. That modulus is at least $\exp(c\kappa/B^2)>1$, so the tilted measure is not a probability law.

Positive curvature at the saddle therefore does not license the positive-law proof for this source. The eta carrier might still damp the signed transform; its combined sign remains open. Root read both notes in full and reused their new-note format and link checks. No numerical scan or physical bound changed.

## 2026-10-20: exact original-base envelope and persistent moment defect

The [original-capacity theorem](original-capacity.md) uses the whole actual canonical prefix between $\delta a$ and $\kappa a$. Its cell masses attain the canonical action at every interior macroscopic energy and spin. For the optimistic absolute-column coefficient $4\pi$ and cutoff $B=ba$, the exact envelope rate is

$$
4\pi M_{\delta,\kappa}(b),\qquad
M_{\delta,\kappa}(b)
=\max_{\delta/2\le x\le\kappa}
\left[
\sqrt x+\sqrt{(b-x)(b-\max\{0,\delta-x\})}
\right].
$$

For $\delta>1/8$, $M_{\delta,\kappa}(b)-\sqrt b$ is strictly increasing for $b\ge\kappa$. The proof retains the nonscalar stationary branch; enlarging the cutoff increases the complete-column cost faster than its new boundary reserve. Thus the smallest cutoff is optimal even before taking a fixed available coefficient $q>4\pi$. A constrained cubic classifies the scalar and nonscalar maxima. At $\delta=.142351,\ \kappa=.15$, the worst source approaches the lower energy endpoint with $|J|/a\simeq.064137$ and leaves an exponent deficit about $.331564$.

This is a sharp statement about the positive envelope, including the complete inverse and direct normalized anchor. It is not a necessary cost for the actual signed repair. Any original-base proof using this comparison needs an exponential saving over the envelope, or sufficiently precise output localization; polynomial reserve refinements and a larger cutoff do not supply it.

A separate theorem excludes exact preservation of the original tail-cell moments. Assume bounded cell width, absolute packet variation summable against every Boltzmann weight, and moment order satisfying $\liminf m_C\log m_C/L_C>0$. Taylor cancellation then makes the homogeneous scalar Laplace transform analytic in a disk about zero. Exact positive-gap modularity makes that transform exponentially flat, hence identically zero, contradicting a nonempty deleted low prefix with only negative masses.

This remains an obstruction after arbitrary changes in finitely many cells. More quantitatively, successful surgery must have divergent exponentially weighted sums of the retained moment defects at every radius in that analytic disk. The accepted coupled construction avoids the restriction by matching its evolving continuum functionals, whose difference moments do not vanish. It does not preserve the original cell moments. Root read the complete note and reused its whitespace check; a concrete scope wording correction retained the negative-prefix hypothesis. No independent recheck of unchanged results was added.

## 2026-10-20: genuine angular null window and the same Padé compensation

The [angular window](angular-null-window.md) comes from a compact radial Bessel seed in rotated momentum coordinates:

$$
E=(u^2+v^2)/2,\qquad J=uv,\qquad
G_B=u^2v^2\partial_u^4\partial_v^4h_B,\qquad
V_B=G_B-\mathcal FG_B.
$$

Both coordinate marginals of $G_B$ vanish by integration by parts. Thus both $G_B$ and its Fourier transform vanish on $J=0$, while $V_B$ is separately even, spin-even and Fourier odd. Its restriction is genuinely angular.

The accepted compact-column completion has a tempered momentum lift, including its modular constant and threshold atom. Exact physical modularity makes that lift annihilate every Fourier-odd polynomial Gaussian. Hermite density yields its Fourier invariance, giving the full corrected-kernel null identity for Schwartz tests. A weighted smooth approximation of the $C^{23}$ angular seed then proves the identity for this actual window. This supplies the domain argument; Fourier oddness alone was not treated as sufficient.

The explicit differential formula has a factor $J^2$ throughout and fixed Bessel orders only. Its exterior has amplitude $\operatorname{poly}(B)e^{-4\pi B}$ and sufficient polynomial decay at every spin edge. Pairing the discarded tail with the positive form gives the energy upper bound. At fixed $(E,J)=(2,1)$ the interior leading polynomial is nonzero, so its Hilbert norm is at least $cB$. The accepted shaped inverse rate supplies the matching lower bound:

$$
Q_{\Omega_B}(\mathbf1_{\Omega_B}V_B)
=\exp[-8\pi B+o(B)].
$$

The untransported source has a nonvanishing central-spin Gaussian average, with actual unit-energy response rate $8.3221150842$. The signs of its two polynomial Gaussian moments are opposite near the endpoint, so their Fourier-odd difference does not cancel. This diagnostic includes all source spins, the full MWK remainder and the scalar unit atom.

An early suggestion that scalar-row vanishing might evade the current compensator was corrected during the derivation: that compensator is defined in every source spin row. The [angular module theorem](angular-module-transport.md) proves the positive result. In the existing two-component Bessel basis, the new angular coefficient row has $t^8U_J$ polynomial of degree at most $43$. The already available turning-point factors and spare orthogonality remove it with exactly the same Padé error; no new compensator, denominator degree or box loss is needed.

More generally, a coefficient row $U_J=t^{-r}T_J$ is covered if $r\le K$ and $\deg T_J-r\le K+33$, with the stated size bounds. Genuine nullness, exterior decay and energy normalization remain separate requirements. For the explicit angular window all of them are proved, giving

$$
\limsup_{a\to\infty}\frac1a\log
\frac{|\langle G_a^{\rm ang},h_a^{\rm B}\rangle|}
{\sqrt{Q(G_a^{\rm ang})}}
\le7.53921761558\ldots
<7.53982236861\ldots .
$$

The full low block, unit atom, MWK remainder and actual-kernel replacement are retained. This extends the existing compensator to a genuine angular direction; it does not control growing combinations, the complete inverse or the source-dependent threshold anchor. Root read both new notes, reused their targeted checks, and requested one concrete missing plus sign in the displayed derivative recurrence be restored. The worker's new symbolic recurrence check also passed once.

## 2026-10-20: actual covariance through nonlinear physical initialization

The [initialized-covariance theorem](initialized-covariance.md) starts with one actual positive canonical input of gap at least $\kappa a$. It freezes whole unit cells meeting a band near energy $a$, uses their raw movement capacity, and randomizes the remaining original cells independently. The correcting Gram is deterministic. The existing quantitative reserve theorem applies to every such unit representative and solves all physical jets through a degree proportional to $a$.

The new all-angular trace estimate controls both the first and second energy derivatives uniformly. The complete nonlinear source after this solve has the exact form

$$
r=Pb+e,\qquad
\|e\|_{\mathcal H_8^*}\le e^{-3\pi\kappa a},
\qquad R_0r=R_0Pb=R_0e=0.
$$

Here $P$ is the fixed linear Schur residualization for the actual reserve. The potentially large number of bulk units cancels against their small whitened curvature; the Taylor remainder itself depends on squared displacement and has no multiplicity factor. These estimates hold uniformly over every original-cell realization, rather than only in expectation.

The linear initialized covariance is exactly $PCP^*$, with the original cell covariance and deterministic reserve bias retained. The full observation chart changes by an explicitly exponentially small operator norm. For any finite future physical list, the actual moved inverse-Schur mean-square correction cost lies between

$$
\frac{(\sqrt{\mathcal D_{\rm lin}}-q_a\Lambda)_+}{1+t}
\quad\text{and}\quad
\frac{\sqrt{\mathcal D_{\rm lin}}+q_a\Lambda}{1-t},
\qquad
t=c_*\varepsilon\Lambda<1,
$$

after taking its square root. The comparison uses the actual moving Gram; it does not replace a random inverse by an inverse expectation.

An optional independent PQR tail reserve can be kept in the same coordinates. A one-sided Sobolev estimate makes its normalized observation map bounded in the all-angular trace norm. A common reduction of its scales preserves its radial lower frame throughout the finite initialization. That radial lower bound does not become an angular frame.

The remaining target is the actual all-order size of $\mathcal D_{\rm lin}$ and the inverse comparison $\Lambda$. A large oblique projection or inverse Gram can amplify the small trace-norm remainder. Thus the result proves quantitative covariance after finite physical initialization, not exact all-order canonical integerization. Root read the complete proof and reused its whitespace check.

The physical bracket is unchanged:

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11631756.
$$

This batch extends actual energy control to a genuine angular direction and a lower macroscopic window interval, and carries actual rounding covariance through a nonlinear physical solve. It also quantifies the original-base envelope deficit, proves the need for persistent tail moment feedback, and settles the sign failure of the fixed positive-dilation branch. None supplies the complete higher-gap initialization or matching universal bound.

The next quantitative target is a source-specific estimate for growing angular and radial combinations, including their energy Gram and the threshold coordinate. For rounding, it is the future inverse-Schur covariance after the new initialization. The signed Gaussian–eta branch remains open, but any sign proof must control the signed transform together with its carrier. Original-base packet synthesis needs signed or localized savings over the optimized envelope and cannot freeze all original tail moments. All new analytic deductions await separate independent review. The exploration goal remains active.

All eight new notes and both updated records passed their applicable targeted checks. Existing worker checks were reused; root checked the three notes without prior markup checks, the changed records' math delimiters, all new and changed local links, and whitespace. The new symbolic angular recurrence passed once. No old numerical certificate or parameter scan was replayed. Every worker has frozen this batch, with no continuing computation.

## 2026-10-20: growing angular energy and conditional threshold reduction

The nineteenth batch began by rereading the complete entry and classifying the preceding batch as progress, with no physical bound improvement. The six existing routes continued on actual source estimates and the remaining finite initialization. Existing numerical certificates and unchanged calculations were not replayed.

The [growing angular Gram theorem](growing-angular-gram.md) constructs genuine full-kernel null vectors by applying harmonic creation operators of degree \(4m\) to a radial Bessel seed of order \(\nu=8M+32\), for \(1\le m\le M\). The explicit normalization uses a shell at \(R_*=10^4(M+1)^2\). A uniform difference estimate for adjacent modified Bessel functions gives

$$
2^{-L}\left(1-\frac{\partial_E}{2\pi}\right)^L
\frac{f_{\nu,B}-Hf_{\nu,B}}{d_\nu}
=e^{-2\pi E}\left[
L+1-4\pi E+
O\!\left(\frac{(\nu+L+E+1)^3}{B}\right)
\right].
$$

The estimate is uniform under \((\nu+L+E+1)^2/B\le\epsilon_0\). On the chosen shell its relative error is \(O(M^4/B)\). Actual integer-spin nodes satisfy \(J/E=\cos(2\theta_J)\); their angular Voronoi cells are bounded by a constant times the true reference weights. A trigonometric derivative estimate gives a sampled Gram lower bound for \(E\ge64\pi^2M^2\). This retains all row weights and their integrable edge singularities.

Consequently every combination has Hilbert norm at least \(e^{-O(M^2)}\) times its coefficient norm. The full corrected null identity and exterior Bessel tails give the matching energy upper bound, while the accepted inverse rate gives its lower bound. For every \(M\to\infty\), \(M=o(B^{1/4})\), all eigenvalues of the actual energy Gram are

$$
\exp[-8\pi B+o(B)].
$$

The explicit choice \(M=\lfloor B^{1/5}\rfloor\) is permitted. This is a simultaneous Gram statement, not a collection of diagonal estimates.

The [growing source theorem](growing-angular-source.md) uses exact adjacent-order recurrences to place every mode in the existing Bessel module. A common pole order \(12M\), polynomial degree at most \(22M+32\), and coefficient cost \(e^{O(M\log B)}\) fit the unchanged turning-point budget \(K=\lfloor10^{-4}a\rfloor\). The same rowwise Padé identity therefore controls every source coordinate uniformly. The full signed MWK measure, all source spins, unit atom, low block and actual-kernel error are retained. Contracting with the actual Gram proves

$$
\limsup_{a\to\infty}\frac1a
\log\sqrt{\mathsf I_a^*\mathsf E_B^{-1}\mathsf I_a}
\le7.53921761558\ldots
<7.53982236861\ldots .
$$

Thus the unchanged compensator controls this entire growing angular projection. Its energy-orthogonal complement is still unbounded by the present argument.

Root's [threshold-source reduction](threshold-source-reduction.md) removes one separate obligation from that same candidate. The single normalized Bessel difference
\(U_B=(f_{32,B}-Hf_{32,B})/d_{32}\)
is Hankel odd and has \(U_B(0)=1\). It is not in the scalar Hilbert space, but finite-measure completion and weighted odd-Laguerre approximation give its exact threshold identity. For
\(v=P_{\Omega_B}^{-1}(R\nu)_{\Omega_B}\),

$$
z_\nu
=-\int U_B\,d\nu
-\int_{\Omega_B^c}U_B R(\nu-v\,d\omega)\,d\omega.
$$

On successive exterior shells, positivity gives
\(\|Rv\|_{L^2(L<E<2L)}\le C L^{3/2}\sqrt{Q(v)}\).
The actual all-spin mass bound and the order-32 Bessel tail then yield

$$
|z_\nu|
\le\left|\int U_B\,d\nu\right|
+\operatorname{poly}(B)e^{-4\pi B}
 \left(\|\nu\|_{\mathrm{TV}}+\sqrt{Q(v)}\right).
$$

This uses the inverse-only energy, so no small feedback coefficient or absorption step is needed. The interior \(U_B\) coefficient row has degree \(33\) in the same two-Bessel module. The existing transport bounds its actual source pairing at rate \(R_{\mathrm P}-4\pi\beta\), with \(R_{\mathrm P}=7.53921761558\ldots\); its low block is directly below \(5\) after rescaling.

For every fixed \(q>4\pi\), choose the normalized remote anchor with its fixed multiplier \(M(q)\). The complete source energy then obeys

$$
\limsup\frac1a\log\sqrt{\mathcal J_{a,q}}
\le
\max\left\{
\limsup\frac1a\log\sqrt{Q(v_a)},R_{\mathrm P}
\right\}
+(q-4\pi)\beta.
$$

Thus any strict full inverse-only margin below the cap implies a strict complete margin by choosing \(q\) and then its fixed anchor. The anchor is not an independent missing source estimate for this compensator. Conversely, complete energy control trivially implies inverse-only control. The same physical window proves \(Q(\theta)\ge\operatorname{poly}_M(B)^{-1}e^{8\pi B}\) for every fixed-\(M\) unit anchor in this family; its large normalization is offset by source correlations, not removed.

The helper's [generic response estimate](generic-response-projection.md) supplies a complementary interface. On the actual augmented unit-energy sphere, replacing the transported weight by its raw Bessel value costs rate below \(6.869\). A direct zero-free ellipse estimate for the remaining rational residual still has best majorant \(8.32211508423\ldots\), above the cap. This is a limitation of that coefficient-majorant argument; it is not an actual inverse-energy obstruction. Pole-residue correlations or a different approximation remain possible. The critical Cauchy-space sampling-null direction from the preceding batch was not silently removed.

Root read the complete new proofs to integrate their conclusions. Their existing worker format and link checks were reused. The new threshold note passed its own delimiter, local-link and whitespace check. One missing plus sign in its main displayed inequality was corrected before that check. No additional independent mathematical review was commissioned.

## 2026-10-20: surviving actual cell after physical initialization

The [residual-cell theorem](residual-cell-direction.md) starts with the same actual canonical input and original unit cells as the preceding covariance initialization. It retains the raw near-\(a\) bulk and every available bounded-scale tail unit.

For a specified non-Dirac cell with distinct atoms \(x,y\) of probabilities \(p,q>0\), finite odd-Laguerre Hermite interpolation constructs a physical radial test \(f\) with \(f(x)-f(y)=1\) and zero derivative at every fixed bulk node. Independence of these finite interpolation functionals follows because a compact radial distribution annihilating all Fourier-odd tests would be Fourier fixed, hence both compactly supported and entire, and therefore zero.

If all later correcting reservoirs lie above \(R\), uniform thermal control of the actual nodes gives

$$
\sum_{\mathrm{tail}}s_i^2|f'(E_i)|^2
\le C_{f,\beta}(1+R)^{2D}e^{-(4\pi-\beta)R}.
$$

The old Schur projection converges to \(f\), while the actual cell variance stays at least \(pq/4\). Hence the projected covariance cost diverges at the reciprocal exponential rate. Large tail multiplicities are already included in the thermal bound. Separated positive-probability subevents give the corresponding linear statement for a continuous cell.

A separate nonlinear argument fixes every other cell outcome and compares the two actual initialized branches. Interpolation at both limiting bulk-only configurations yields a test whose residual difference tends to one and whose actual moved bulk and tail derivative response tends to zero. At least one branch, and the weighted paired average, has the same exponentially diverging correction cost. This statement does not pass through an uncontrolled inverse comparison of the small trace-norm remainder.

The same note also treats the existing normalized-tail onset without sending it to infinity. A compact radial annulus packet, modulated at frequency \(O(a^{3/2}/\delta)\), and its Fourier-odd projection separate an actual cell's two energies. Repeated integration by parts makes its response on the raw near-\(a\) bulk exponentially small. Plancherel gives explicit bounds
\(\mathsf S_{\rm all}(f)\le C_\kappa a^7\delta^{-3}\)
and
\(\|f\|_8\le C_\kappa a^{25/2}\delta^{-15/2}\).
The complete projected covariance-to-response ratio is at least

$$
c_\kappa pq\,\frac{\delta^3}{a^7},
$$

when the stated exponential initialization errors are small relative to these actual probabilities and separation. The note retains the exact nonlinear remainder and moving-chart terms. For polynomially bounded \(p,q,\delta\), the remaining correction cost is polynomially significant even though the initialization remainder is exponentially small.

These conclusions restrict independent-cell continuation with a fixed finite bulk and receding reservoirs. They do not exclude coordinated cell choices, repair using all earlier cells, an expanding bulk, or a useful polynomial upper bound. The all-order source-to-radius estimate remains missing. Root read the complete note and reused its whitespace check; no old computation was rerun.

## 2026-10-20: coherent clearing with a shared threshold anchor

The [shared-anchor theorem](shared-anchor-cancellation.md) gives an exact cancellation before an absolute prefix estimate is taken. Fix the final band \(D\) and its complete unit threshold anchor \(\mathcal A_D\), and use that same anchor for each earlier local repair \(\mathcal T_C^D\), with \(C\subset D\). If \(\mathcal Q_D=I-\mathcal T_D r_D\) is the final clearing projection, ordinary-measure inverse uniqueness gives

$$
\mathcal Q_D\mathcal T_C^D=0.
$$

Every direct anchor term is included. Therefore, even when each local residual depends on the entire evolving continuum history,

$$
\mathcal Q_D\left(F_0+\sum_i\mathcal T_{C_i}^D\nu_i\right)
=\mathcal Q_DF_0.
$$

The finite shared-anchor policy is available in the original positive construction: its extra fixed exponential cost is absorbed by increasing the already free short-cell degree multiplier. It does not retrofit arbitrary previously completed tail nodes. With prescribed new band measure \(\sigma\), the final candidate is exactly
\(\mathcal Q_DF_0+\mathcal T_D\sigma\),
independently of all earlier integer atomic designs.

This cancels the finite integerization history with zero error. It does not prove positivity of the coherent cleared initializer, control the exact negative companions on the original base, or by itself save the previously quantified exponent deficit \(0.331564\). That remaining signed continuum estimate is now isolated from the already canceled discrete history. Root read the complete note and reused its targeted whitespace check.

## 2026-10-20: positive moment capacity of a macroscopic block

The [macroscopic evacuation theorem](macroscopic-evacuation.md) works with the actual scalar atoms of an accepted canonical integer spectrum on \([\delta a,Ha]\). Their preserved cell masses have the canonical action \(4\pi\sqrt{E/a}\,a\). If a positive replacement supported above \(\kappa a\) matches square-root moments through degree \(k_a\), then

$$
\limsup_{a\to\infty}\frac{k_a}{a}
\le4\pi(\sqrt H-\sqrt\kappa).
$$

The separating polynomial is
\((u/\sqrt a-\sqrt\kappa)(\sqrt H-u/\sqrt a)^{2n}\).
It is nonnegative on the proposed new support. Above the degree threshold, its old canonical integral is negative because the dominant weighted cell lies below \(\kappa a\). This is an exact positive-moment obstruction, including positive real replacements and support above \(Ha\), not a failure of an inverse estimate.

A second positive polynomial shows that pooling an entire shaped annulus does not increase the leading capacity of an \(o(a)\) collar near its inner boundary when sufficiently many moments are retained. The collar's forced packet mass remains at most \(\exp[4\pi\sqrt\kappa\,a+o(a)]\), uniformly over its physical spin rows. The larger outer mass is separated by the polynomial and cannot be treated as available capacity at an inner node.

For \(\delta=.142351,\ \kappa=.15,\ H=.1725\), the evacuation degree ceiling is \(0.3522712896\ldots a\). The complete-column absolute Bernstein certificate at cutoff \(Ha\) is incompatible with this ceiling even under the best possible total-variation correlation. Deleting the actual prefix forces residual variation rate at least \(\sigma=4\pi\sqrt\kappa\). With \(C_{\rm cap}=4\pi(\sqrt H-\sqrt\kappa)\), the most favorable normalized certificate has exponent at least

$$
G(\theta)-C_{\rm cap}(1+\theta),
$$

where \(G\) is the explicit complete-column ellipse action with optimistic coefficient \(4\pi\). Five elementary ranges give \(G(\theta)/(1+\theta)>.360>.353>C_{\rm cap}\). The estimate includes both the inverse and direct threshold anchor. Its rigorous ellipse domain is \(0<\theta<\operatorname{arcosh}(c/d)\), so that the scalar input square root stays on the proved principal sheet. Larger-sheet estimates are not assumed.

The positive degree ceiling is an actual measure obstruction. The later exponent comparison is only an obstruction to that fixed-block absolute certificate; it is not a lower bound for a signed completed column. A different block plan, actual signed cancellation, or a different approximation estimate remains possible. Root read the original derivation and the changed correlated-variation comparison. A concrete missing plus sign in the ellipse parameterization was restored by the helper before its final markup check.

## 2026-10-20: capacity with the target thermal envelope

The [target-charge envelope theorem](charge-envelope-capacity.md) changes the sampling norm from the old canonical charge \(a\) to a signed canonical representative at \(A>a\). Filling its compact support holes by a positive measure gives an equivalent norm with full support on the allowed cone; its eventual positive tail retains charge \(A\).

Derivative propagation gives decay at every strict rate below \(2\pi\sqrt A\). Consequently the original actual input, its boosts with \(|t|<\tfrac12\log(A/a)\), and each fixed Lorentz-generator derivative are compact sampling functionals. An even boost within that strict window has the complete angular source estimate

$$
|b_{\widetilde w}(f)-b_a(f)|
\le C_{A,t_0}m_2(\widetilde w)\mathcal N_A(f).
$$

This controls the smoothing source uniformly over finite physical tests. It does not make \(b_A-b_a\) small.

If bounded positive capacity at \(A\) fails, normalize the bad tests to have unit positive pairing with the compact negative part of the signed representative. Their negative envelope mass tends to zero, and they have a nonzero analytic limit \(F\ge0\) on the whole allowed cone. A smaller boost of the actual input detects every such limit with a uniformly positive budget. The infinite sum defining that boost budget is only asserted to be smooth; analyticity is used on one original atom's orbit, not assumed for the entire sum.

A common-prefix family of lower-charge signed representatives makes every budget at \(s<A\) compact. Explicit domination through the thin spin-edge replacement permits the left Abel limit

$$
\lim_{s\uparrow A}b_s^{\rm ext}(F)
=\int F\,d\xi_A
=\ell-e_\infty\le0,
$$

where \(\ell\) is the limiting target budget and \(e_\infty\ge0\) is the escaped positive target-weighted mass. If this is strictly negative, the same \(F\) excludes every positive canonical spectrum with the prescribed gap for all \(s<A\) sufficiently close to \(A\). That interval need not reach the original input charge \(a\).

If the displayed value is zero, both losses vanish. Scheffé convergence on the positive tail and compact convergence on the negative band then give convergence in the complete envelope norm to an attained nonnegative zero-budget test. The smaller-boost witness remains positive in this case, but that fact alone does not contradict the target zero budget.

The exact remaining capacity condition is a linear modulus. For tests normalized by negative-band pairing \(L(f)=1\), with positive-tail pairing \(P(f)\le2\), one needs

$$
(1-P(f))_+
\le C\int f_-\,d\omega_A
$$

when the right side is sufficiently small. The note proves that this is necessary and sufficient for bounded positive canonical capacity. Replacing the signed representative by \(\xi_A-r\omega_A\), \(0<r<1\), gives the corresponding condition for a canonical density bounded above and below by positive multiples of \(\omega_A\). Neither version is established. Root read the full note and reused its whitespace check; no generic finite feasibility statement was substituted for the missing quantitative condition.

## 2026-10-20: global eta damping and the actual signed-family sign

The [local carrier theorem](eta-carrier-resonance.md) first resolves the explicit resonance left in the preceding batch. For the signed source law with fixed sufficiently small \(\epsilon\), the complete vacuum's Mellin carrier has an analytic saddle exponent \(k\), with \(k''(z_v)=1/\kappa_v\) and \(\kappa_v\asymp\epsilon\log(1/\epsilon)\). Uniform complex steepest descent on \(|\zeta-z_v|\le\rho\epsilon\) yields the actual carrier asymptotic. Its damping dominates the negative-shell loss and gives joint rate at most

$$
-\frac{t^2}{8\kappa_v}
\qquad(|t|\le\rho\epsilon).
$$

This covers the problematic fixed resonance \(t=2\pi/B\), not only frequencies of order \(c^{-1/2}\). The note itself remains explicitly local.

The new [eta angular envelope](eta-angular-envelope.md) supplies a global estimate:

$$
\left|\prod_{n\ge1}(1-e^{-n\beta})\right|^2
<\frac{|\beta|}{\operatorname{Re}\beta}
\qquad(\operatorname{Re}\beta>0).
$$

Its constant is sharp along the positive cold ray. The proof reduces an arbitrary point by the eta modular transformation, estimates the product on the standard fundamental domain, and treats the remaining inversion case with elementary strict inequalities. Applying the same bound at \(4\pi^2/\beta\) supplies a complementary global hot-region estimate.

The [actual signed-family theorem](signed-eta-sign.md) fixes \(\epsilon=1/100\), \(B=10^6\), \(Q=e^{-3750}\), and \(U=201/200\). It proves

$$
1.0037<z_v<1.0038,\qquad9<\beta_v<10
$$

for the unique vacuum saddle in that interval. The negative shell's tilted density is bounded by \(49/50\) times an explicit gamma density. Its Fourier loss is

$$
D_\Gamma(t)
=\frac{t\theta}{2}
+\frac{\alpha}{2}\log\cos\theta,\qquad
\theta=\arctan(t/\alpha),\quad\alpha=z_v+1.
$$

Rotating the carrier's beta contour by \(-\theta\) and using the global eta estimate gives strict joint damping in three complete angular sectors. The near-zero sector has a negative quadratic rate; the middle sector has a fixed negative margin; the large sector has rate at most \(-D_\Gamma/500\). The prefactors have only polynomial frequency growth, while \(D_\Gamma\) grows linearly at infinity. The exact inverse-transform contour and all its tails are therefore controlled.

Including the full vacuum null factor, the resulting asymptotic is

$$
\frac{V_{c,p}}{2\pi^{c/2}}
=\frac{a_v(\beta_v)p(z_v)}
       {\sqrt{1+m''(z_v)\kappa_v}}
e^{c[m(z_v)+k_v]}(1+o(1)).
$$

Thus the actual complete vacuum sign is the sign of \(p(z_v)\), for every fixed polynomial nonzero there.

A second tilt gives a separate actual primary sign. At \(z_t=-U\), the positive remote density is at least \(e^{1250}/2\), while the entire negative shell has tilted mass below \(5000\). The elementary interval Fourier bound
\(\int_B^{B+1}(1-\cos tu)\,du\ge\min(t^2,1)/30\)
gives global damping for the signed transform itself. The positive primary carrier has uniformly bounded normalized derivative \(L^1\) norms, supplying integrable frequency decay. Its actual saddle at

$$
\beta_t=2\pi e^{-2m'(U)},\qquad
\gamma_t=\frac{\mathcal A(\beta_t)+U}{2\beta_t}>1
$$

then gives the sign of \(F_{c,p}(\gamma_t c)\) as the sign of \(p(-U)\). This slope is extremely large but finite and fixed before \(c\to\infty\); no effective onset or uniform positive halfline is claimed.

For the original cubic \(p_0(z)=2z(1-z^2)\), these actual signs are

$$
V_{c,p_0}<0,\qquad
F_{c,p_0}(\gamma_t c)>0.
$$

Reversing the overall sign therefore also fails whole-primary-halfline positivity whenever the proposed threshold slope is below \(\gamma_t\), including every target at or below \(1/6\). This is a complete restriction on the specified original law and polynomial, not on every signed law.

There is a constructive successor. For \(r=2009/2000=1.0045\), the shifted odd cubic
\(p_r(z)=2z(r^2-z^2)\)
has both a positive complete vacuum and a positive action at the same explicit high-energy slope, because \(z_v<r<U\). The full crossing identity and absolute spectral interchange remain valid. Positivity throughout the required primary halfline is still unproved; these two sign evaluations are not a new physical bound.

Root read all three new proofs. The worker corrected the concrete missing plus sign in the local carrier expansion and ran one fresh exact rational/Taylor check for the global scalar margins, which passed. Its local-link, delimiter and whitespace checks also passed; an initial naive delimiter counter was corrected to distinguish the LaTeX `\\[4pt]` line break from a display delimiter. No content defect or old numerical scan was involved.

## 2026-10-20: nineteenth-batch continuation

The physical bracket remains

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11631756.
$$

The batch proves growing angular source control in the actual energy Gram and reduces the threshold coordinate to a strict full inverse-only bound. It also identifies surviving actual-cell costs, exact shared-anchor cancellation, a new macroscopic positive-moment restriction, and the critical target-charge capacity alternative. The upper route now has a globally justified sign failure for its original signed cubic and an explicit shifted candidate with the two evaluated signs corrected.

The most direct quantitative lower target is the full inverse-only complement of the controlled angular span, including growing radial combinations or angular order proportional to charge. A strict margin there would close the threshold anchor by the new reduction. The general critical Cauchy-space identification remains invalid without resolving its sample-null component; the direct ellipse majorant is also insufficient. Original-base surgery can instead estimate the coherent cleared initializer after exact shared-anchor cancellation, with actual signed-column cancellation rather than an absolute prefix bound.

For integerization, the next step must exploit joint choices or additional movable cells to control the remaining inverse-Schur cost, while retaining the actual nonlinear chart. Moving every later reservoir away from a fixed bulk is now excluded under the stated hypotheses. For the new charge envelope, the precise task is its finite-band linear capacity modulus or the attained zero-budget alternative. For the shifted cubic, it is the complete primary halfline, especially the reflected and intermediate saddle regimes, rather than another vacuum-only calculation.

Matching universal exclusion and an exact admissible extremal sequence are still absent, and equality of the integral and real slopes remains unproved. All new analytic deductions await separate independent review. The exploration goal remains active.

All eleven new notes were read for integration. Existing worker checks were reused; root checked the new threshold note, the three other notes without recorded delimiter/link checks, and only the added content in the two result records. Their new and changed local links and math delimiters passed. One fresh exact scalar check supports the signed-family contour margins. The workers have frozen the batch, with no continuing computation; no old certificate or parameter scan was replayed.

## 2026-10-20: exact shaped-cutoff flow

The new [cutoff-flow theorem](shaped-cutoff-flow.md) replaces a selected-mode estimate by an exact representation of the full inverse-only source energy. Its useful geometric identity is

\[
\tau_J(b)=b+\frac{J^2}{4b},\qquad
\frac{d\tau_J(b)}{\sqrt{\tau_J(b)^2-J^2}}=\frac{db}{b},
\qquad |J|<2b.
\]

Thus the moving shaped boundary carries the same logarithmic measure on every active integer row. A new row starts with zero measure; its apparent energy-edge singularity cancels exactly against the boundary velocity.

For the actual full kernel, let

\[
K_b(x,y)=R(x,y)-\langle R_{\Omega_b,x},P_b^{-1}R_{\Omega_b,y}\rangle,
\quad h_b=K_b\nu,
\quad F_b^2=\langle R\nu,P_b^{-1}R\nu\rangle_{\Omega_b}.
\]

The source \(\nu\) is held fixed throughout the cutoff evolution and may lie outside an intermediate band. The exact finite-shell Schur complement is \(I+K_b|_{S\times S}>0\). Its block inverse proves

\[
\partial_bK_b(x,y)
=-\frac1b\sum_{|J|<2b}K_b(x,x_J(b))K_b(x_J(b),y),
\]

\[
\boxed{F_B^2=\int_0^B\sum_{|J|<2b}|h_b(x_J(b))|^2\,\frac{db}{b}.}
\]

Here \(x_J(b)=(\tau_J(b),J)\). The scalar kernel bound gives \(F_b^2=O(b)\) at zero, so there is no missing initial energy. No Hilbert norm is assigned to an atomic source. The identity includes all arithmetic, angular and scalar-rank contributions.

The ordinary-measure threshold response obeys

\[
\partial_bz_b=-\frac1b\sum_{|J|<2b}\zeta_b(x_J(b))h_b(x_J(b)).
\]

The integral converges, but \(\zeta_b(x_0(b))\to-1\), so the threshold coefficient is not in the boundary \(L^2(db/b)\) space at zero. The existing unit-origin window reduction remains necessary for the useful asymptotic anchor estimate; an unrestricted Cauchy–Schwarz shortcut would be invalid.

For an initial continuum \(\rho\), moving-band clearing instead evolves its remaining numerator \(r_b\) by the same signed equation \(\partial_br_b=-\sum_JK_br_b/b\), with \(r_0=\rho\) and threshold derivative of the opposite sign. With a shared final anchor, the complete cleared exterior is \(r_b+z_b\mathcal A_D^{\rm num}\), including the direct anchor density. Positivity of the operator does not make this flow entrywise positive. The full source-specific upper bound for the boundary integral remains open.

## 2026-10-20: a joint radial and angular span

The [joint Gram theorem](radial-angular-gram.md) adds growing radial excitation to every angular block. For fixed \(0<\eta<1/4\), take

\[
M=\lfloor B^\eta\rfloor,\qquad N\to\infty,\qquad N=o(\log B).
\]

The family has \((M+1)(N+1)\) genuine full-kernel null traces, including purely radial vectors. Harmonic creation \(H_{4m}(a^\dagger)\) and even powers of the radial creator preserve Fourier oddness; the angular-zero block has an exact origin subtraction before invoking the null identity.

An exact normal-order formula expresses every radial profile through the previously controlled Bessel jets. On an actual integer-spin shell \(E\asymp M^2\), normalized radial profiles differ from the selected monomials by \(B^{-\delta+o(1)}\). Their polynomial Gram has lower bound \(e^{-CN}=B^{-o(1)}\), so this error is smaller than its least singular scale. Combining that comparison with the actual angular sampling theorem and the sharp shaped inverse proves

\[
e^{-8\pi B-o(B)}\|c\|^2
\le c^*\mathsf E_Bc
\le e^{-8\pi B+o(B)}\|c\|^2.
\]

The complete source estimate for the unchanged compensator transfers through an explicit two-Bessel module with pole order \(12D\), coefficient degree at most \(22D+32\), and coefficient cost \(e^{O(D\log B)}\), where \(D=M+N+2\). Its full projection on this actual Gram has root-energy rate at most \(7.53921761558\ldots\), below \(7.53982236861\ldots\). Growing radial order here remains sublogarithmic; the result is not a completeness theorem for the full inverse complement.

## 2026-10-20: actual macroscopic cancellation on a parabolic contour

The [radial ratio theorem](radial-ratio-residue.md) derives an exact residue expansion for \(\widetilde v_{\gamma a}/\widetilde v_{\beta a}\), with no entire remainder. One constant subtraction makes the series absolutely convergent, and the actual projected series is also absolutely convergent. Residues obey a uniform envelope of order

\[
a^{-1}e^{4\pi(\beta-\gamma)a}\sqrt{1+p_{j,a}},
\]

but change sign infinitely often. A finite polynomial cannot turn them into a positive resolvent measure. The exact signed ratio therefore requires its own contour estimate.

The [new contour source theorem](radial-contour-source.md) supplies one for

\[
\zeta(y)=\frac72-\frac{y^2}{5}+iy,
\qquad x(y)=\frac{137}{400}-\frac{y^2}{200}+\frac{iy}{40}.
\]

This contour separates the target from the positive poles. A resultant modulo \(3\) proves that its normalized denominator characteristic avoids all exceptional zeros on the complete unbounded curve. The smaller numerator Bessel type gives exponential decay at both ends. Exact Christoffel–Darboux projection, comparison with the actual upper Padé roots, and their established discrete root limit retain the full signed compensator.

The new [Arb computation](radial-contour-bound.py), with its [saved result](radial-contour-bound.json), uses \(96\)-bit balls, a signed upper Darboux rule with \(512\) subintervals, and \(4000\) closed intervals covering \(0\le y\le20\). It bounds the compact exponent by \(7.534335749881\); an analytic decreasing tail starts with upper bound \(7.421101175237\). Every interval is compared with the rational claimed bound \(7.536\).

After the two actual-to-raw replacements, both below rate \(6.869\), and the retained low block below rate \(5\), the actual energy theorem gives

\[
\limsup_{a\to\infty}\frac1a\log
\sup_{\gamma\in[.28,.3006]}
\frac{|\langle G_{\gamma,a},h_a^{\rm B}\rangle|}
{\sqrt{Q_B(G_{\gamma,a})}}
\le7.536<4\pi\sqrt{.36}.
\]

Every source spin row, the full MWK remainder, the unit atom, and physical-edge integrability are retained. At \(\gamma=.3006\), the raw source rate is \(7.54066003447\ldots\), strictly above the cap. Thus the new theorem proves actual compensator cancellation for an otherwise cap-violating macroscopic window. It does not estimate arbitrary combinations of the continuum, or fixed scales throughout \((.3006,.36)\). The prior shrinking window near \(.36\) remains a separate result.

## 2026-10-20: coupled collapse of every unit cell

The [cell-collapse theorem](cell-collapse-homotopy.md) gives an all-angular mechanism that uses every original cell simultaneously. For actual unit cells with centroid \(m_i\), centered variable \(Z_i\), variance \(v_i\), and fixed admissible translation scales \(s_i\), set

\[
Y_i(t,E)=m_i+(1-t)Z_i+s_i u_i(t).
\]

Let \(V=\sum_i v_i\), \(M=\sum_i s_i^2v_i\), and suppose the actual centroid derivative operator has a bounded right inverse of norm at most \(\sqrt K\) on the complete physical trace quotient. If \(L\) is the uniform second-derivative constant, sufficient conditions are

\[
r=\sqrt KLV\le1,\qquad
\sqrt KL(\sqrt M+s_*^2r)<\frac12.
\]

The collapse source has norm at most \(L(1-t)V\), since its first centered cell moment is zero. Its moving derivative operator stays within the stated right-inverse margin. The resulting coupled differential equation preserves the exact physical source at zero throughout, and has total scaled path length at most \(r\). At \(t=1\), all cells are unit atoms. Positivity, integer spins, the canonical vacuum, the gap lower bound, and thermal tightness are retained.

Every finite full-angular future Schur velocity is bounded by \(4KL^2(1-t)^2V^2\), independently of the feature count. This is a source and Gram evaluated along the same actual positive path. It does not use independent rounding followed by a later fixed reservoir.

A conditional corollary starts with an actual positive canonical density satisfying a uniform all-row Cardy lower bound from the proportional gap. It gives

\[
V_A\le e^{-q\sqrt{2\kappa}A+o(A)},\qquad
K_A\le e^{k(\kappa,\theta)A+o(A)},
\]

\[
k(\kappa,\theta)=4\pi\sqrt\kappa
\bigl(\sqrt{4\kappa+\theta^2}-\theta\bigr),
\qquad 2\pi\theta<q.
\]

The required comparison holds in the limiting range \(\kappa<(1+2\sqrt2)/8\) if the density is available for every fixed \(q<2\pi\). This explicitly assumes a canonical density from the desired gap; the available eventual or changed-vacuum density does not establish that input. No new spectral existence bound follows.

The companion [dependent purification](dependent-cell-purification.md) gives a separate finite-family construction. For \(m\) selected full-angular features, correlated kernel pushing leaves at most \(m\) mixed actual cells, preserves their original marginals in expectation, and preserves the selected moments pathwise before the final sampling. The selected covariance is exactly the expected exceptional-cell covariance. A deterministic continuous-hull argument improves the count to \(m-1\). Fluctuation of the conditional mean for omitted features remains uncontrolled.

## 2026-10-20: critical charge contact and three-row observation

The [critical contact theorem](critical-charge-contact.md) analyzes the attained zero-budget limit of the preceding capacity reduction. Its exact canonical charge curve has the form \(b_s(F)=P(s)+H(s)\). The leading full four-vacuum product has every charge derivative nonnegative; its contribution is \(P\). The denominator-\(m\ge2\) remainder and fixed complete repair give \(H\), holomorphic through the target charge \(A\).

The one-sided derivative at \(A\) lies in \(\mathbb R\cup\{+\infty\}\). It is finite exactly when the first critical leading-tail moment \(\int S Fp_A\,d\omega\) is finite. A positive or infinite derivative at the attained zero makes the budget negative immediately below \(A\), excluding positive prescribed-gap canonical spectra there. A surviving endpoint may still have a finite first moment and nonpositive derivative. If the derivative is zero, even a divergent second moment permits positive double contact on the left. An explicit three-radial-test example illustrates double contact for a large gap; it is not claimed compatible with the actual input gap.

Individual subcritical polar evaluations also become compact. The proof uses the uncorrected entire kernel \(Q\), a fixed complete low-band repair, and its full threshold anchor. It continues each row into

\[
\operatorname{Re}z>|j|-A+\frac{(\operatorname{Im}z)^2}{4A},
\]

avoiding the optional scalar square root in the corrected kernel \(R\). All smaller-boost vacuum points lie strictly inside these domains. The positive actual-input witness then forces a normalized nearly nonnegative capacity test to have a fixed positive trace on at least one of the physical rows \(J=0,\pm1\), on any fixed allowed interval. Scalar blindness alone is not excluded. Neither this observation nor the critical-moment condition proves the linear capacity modulus.

## 2026-10-20: both signs beyond every finite reservoir

The [eventual domination theorem](eventual-domination.md) applies to a real homogeneous modular correction with zero threshold, positive energy gap and absolute thermal convergence. Its scalar energy pushforward \(\mu\) obeys

\[
L(\beta)=\frac{2\pi}{\beta}L(4\pi^2/\beta).
\]

All fixed derivatives of \(L\) are exponentially flat at zero. If one Jordan part were compactly supported in \([d,R]\), monotone convergence would give equality of every moment of the two parts, bounded by \(MR^n\). The other part would then also be supported in \([d,R]\), and polynomial density would force \(\mu=0\). A nonzero scalar correction therefore has both signs at arbitrarily high energies.

The actual coherent gap deletion removes the old protected unit atom, so its scalar difference is nonzero even if the initial continuum has small signed spin-edge collars. No complete anchor or compensator can confine all decreases to a finite reservoir and make the correction nonnegative afterward. Distinct scalar anchor profiles likewise cannot eventually dominate one another. This concerns their difference, not positivity of the total corrected spectrum, and supplies no quantitative lower size for its distant decreases. A two-temperature crossing test gives a local boundary-column version.

## 2026-10-20: a negative primary and a positive-average obstruction

The [shifted-cubic calculation](shifted-cubic-primary.md) first closes the previous candidate \(r=1.0045\). At the fixed tilt \(u_*=251/250=1.004\), the remote signed-law density is at least \(e^{250}/2\), which yields strict global damping. The actual primary at

\[
\beta_*=2\pi e^{-2m'(u_*)},\qquad
\gamma_*=\frac{\mathcal A(\beta_*)+u_*}{2\beta_*}>1
\]

has sign \(p_r(-u_*)<0\). This slope is finite and fixed before \(c\to\infty\), although extremely large. Continuous remote tilts give the necessary condition \(p(u)\le0\) for every \(u>u_d=1.00375+10^{-6}\log600000\). The refined vacuum bracket is \(1.00373<z_v<1.00374\), leaving a narrow shifted-cubic interval below \(u_d<1.003764\) before the next argument.

The [reflected resonance](reflected-eta-resonance.md) explains why the earlier point-primary contour cannot simply be reused. At the actual reflected slope and fixed frequency \(t_B=2\pi/10^6\), the joint signed transform and eta carrier has positive exponential modulus increment greater than \(.03t_B^2\). The remote shell is almost exactly resonant, while the reflected carrier's inverse curvature is too small. This is an actual carrier estimate with controlled local deformation, but it does not decide the oscillatory primary integral's sign.

The [Gamma-average obstruction](gamma-average-obstruction.md) uses a different carrier. For positive fixed \(a,g\), the identity

\[
\int_{gc}^\infty(\Delta-gc)^{ac-1}F_{c,p}(\Delta)\,d\Delta
=\Gamma(ac)2\pi^{c/2}\int p(\partial_s)
[e^s\beta^{-ac}\mathcal D(\beta)^{2(c-1)}e^{-gc\beta}]\,d\nu_c(s)
\]

is exact and absolutely convergent. A negative value forces an actual negative primary above \(gc\). After modular transformation, the carrier has the cold phase

\[
q\log\frac\beta{2\pi}-\frac\beta{12}-\frac h\beta+2L(\beta),
\qquad g=\frac1{12}+\frac h{4\pi^2}.
\]

The [global gamma envelope](gamma-eta-envelope.md) proves complete frequency damping for \(3/4<q<31/40\), \(0\le h\le1/2500\), and the actual negative-shell parameter. Its proof uses a modular eta-height bound for the hot part, six exact rational exponential comparisons in the intermediate part, and a quadratic eta-product estimate on the cold part. The rotating amplitude is controlled after splitting off a fixed part of the charge exponent; this includes the unbounded frequency tail.

For the fixed law with \(\epsilon=.01\), choose \(g_*=1/12+10^{-5}\), and a positive gamma shape that keeps the real saddle at \(-z_v\). The actual average's sign is \(p(-z_v)\), opposite the complete vacuum for any odd polynomial nonzero there. Even-order zeros preserve opposite Gaussian signs; odd-order zeros are defeated by a small fixed variation of the positive gamma shape. Therefore every fixed nonzero odd polynomial for this specified law fails to have a positive vacuum and nonnegative action on \(\Delta\ge g_*c\) for all large real \(c\).

This excludes the remaining fixed shifted-cubic window for thresholds below \(g_*\), but not every threshold below \(1/6\), other signed laws, or charge-dependent multipliers. The average does not locate its negative primary. Since \(g_*\) is below the already established physical lower bound, this is a method clarification, not a competitive spectral upper bound. A continuation toward the relevant \(.1163\) threshold requires a larger-support gamma envelope or a different functional architecture.

## 2026-10-20: twentieth-batch continuation

The physical bracket remains

\[
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<0.11631756.
\]

This batch adds a full cutoff-flow identity, a growing joint radial-angular energy Gram, and actual compensator cancellation past the raw-source cap threshold. The direct quantitative target remains the full source energy, including the unproved macroscopic interval and combinations. The threshold coordinate has already been conditionally reduced to that estimate.

The all-cell homotopy supplies a concrete conditional integerization mechanism, but its positive canonical initializer or actual variance-frame input remains missing. Critical capacity contact is constrained further without being excluded. Original-base clearing must control infinitely many signed exterior changes against a positive reserve; eventual monotone improvement is unavailable.

The fixed signed-law cubic candidate is excluded, and the positive-average theorem closes every fixed odd multiplier near \(1/12\). The upper branch is pursuing a separate larger-support average relevant to the present upper coefficient; that continuation is not part of the theorem just recorded. The full sharp determination and equality of integral and real slopes remain open.

Root read every new analytic note and the new Arb producer/result for integration. Existing worker checks were reused. Root checked delimiters and local links only for the new cutoff note and the four notes with no prior such record. The new Arb contour certificate and the upper branch's fresh rational scalar checks passed; no old numerical certificate or parameter scan was replayed. The analytic deductions await separate independent review.

## 2026-10-20: the fixed signed-law obstruction reaches one eighth

The larger-support continuation is now closed. The [one-eighth Gamma obstruction](eighth-gamma-obstruction.md) proves that for the same fixed signed law with \(\epsilon=.01\), every fixed nonzero real odd polynomial has, for every sufficiently large real \(c\), either a negative complete-vacuum action or a negative actual primary action at some \(\Delta>c/8\). Consequently the family cannot supply a positive-vacuum, nonnegative-primary certificate when \(\limsup\Delta_*(c)/c<1/8\); the exact halfline beginning at \(c/8\) is also excluded. This reaches \(7/60\) and the currently competitive range near \(.1163\), beyond the scope of the preceding small-support theorem.

The exact positive average has weight \((\Delta-c/8)^{ac-1}\), with

\[
h=\frac{\pi^2}{6},\qquad
a=\frac{\beta_v}{12}-\frac h{\beta_v}>0,\qquad
q=a+\frac{1-z_v}{2}\in(.584,.587).
\]

The [new envelope proof](eighth-gamma-envelope.md) keeps the inverse-temperature term in the radial optimization. For the full real eta maximum \(K(H)\), its exact derivative gives

\[
K(h\cos^2\theta)+q\log\sec\theta-K(h)
\le \sqrt{q^2+h/3}\log\sec\theta.
\]

The coefficient is below \(.945\), whereas the signed-source damping supplies \(0.49(z_v+1)>.98\). The modular eta-height estimate controls the hot region while retaining its inverse-temperature term. Two elementary interval comparisons cover the intermediate region; the cold region uses a quadratic eta-product difference near zero angle and a product bound at larger angle. The resulting total phase excess is at most \(-\theta^2/100\) near zero, at most \(-11/20000\) outside that neighborhood, and at most \(-|t|/200\) for \(|t|\ge z_v+1\).

The smaller \(q\) requires a new amplitude estimate. Splitting off \(8\) units of the central-charge exponent leaves the hot power \(x^{8q-11/2}\), integrable because its exponent is greater than \(-1\). A trial lower bound for the rotated maximum cancels the remaining angular power. This proves a uniform normalized carrier bound \(C\sqrt c\,e^{-c\ell(t)}\) on the entire inverse contour, including its unbounded tail. The positive average's actual leading sign is \(p(-z_v)\), opposite to the complete vacuum. Even-order polynomial zeros retain opposite Gaussian signs; odd-order zeros admit a nearby fixed positive Gamma shape with a negative average.

The new proof does not locate the negative primary, decide the reflected point-primary sign, or exclude other fixed laws, charge-dependent multipliers, or growing degree. It does close the entire fixed-polynomial continuation of this specified law in the threshold range relevant to improving the physical upper bound. The bracket for \(\gamma_{\mathbb Z}\) remains unchanged.

Only the two new proofs and their explicit scalar comparisons were checked in this continuation. Root read both proofs for integration and reused the worker's successful formatting and local-link check. The added result and log passages passed delimiter, local-link, and whitespace checks. No earlier certificate was replayed. These analytic deductions await separate independent review.

## 2026-10-20: growing macroscopic Gram and a complete spectral reduction

The [macroscopic grid theorem](macroscopic-window-gram.md) controls the actual energy Gram of a growing family of genuine windows. On a fixed compact scale interval inside $(0,\beta)$, choose the grid through the boundary frequency $s=\sqrt{\gamma/(\beta-\gamma)}$, with $s_j=j/N$, $N\to\infty$ and $N=o(a^{2/5})$. The normalized windows have Gram bounds

\[
ca^{-4}I\le G_a\le Ca^CI.
\]

The proof uses an observation interval of length $N$ in the boundary displacement, integer-spin samples with mesh $O(\sqrt{N/a})$, and the actual jump energy. The accumulated oscillatory approximation error is $O(N^{5/2}/a)$. Analytic continuation and polynomial endpoint observation transfer the boundary frame to the positive energy form. Combining this Gram with the accepted individual source estimates bounds the entire grid span over $\gamma\in[.15,.3006]$ by root-energy rate $7.536$, below $4\pi\sqrt{.36}$. The grid does not cover arbitrary continuum combinations, coalescing scale derivatives, or the remaining macroscopic interval.

The [modulus barrier](radial-modulus-barrier.md) explains why a mere contour change cannot extend the existing reference-root estimate to the endpoint. Every separating contour meets a point where its $\beta$ majorant is at least $7.9481197776$. A uniform comparison then gives majorant at least $7.5753409827$ throughout $\gamma\in[.358,.36]$, above the required cap. At the endpoint the true residual is exactly zero, so this is a barrier to that majorant and not an actual source lower bound.

The [complete boundary frame](full-boundary-frame.md) supplies an exact Volterra factorization of the full positive form using the screened kernel and measure $db/b$. Applying its inverse triangular factor to any ordinary boundary packet basis gives a complete energy basis. The separately even Fourier-odd Schwartz traces with zero origin value are dense in the band Hilbert space; the scalar distribution requires a subtraction at zero. Completeness by itself does not estimate the screened kernel.

A finite-rank approximation gives a more useful reduction. The arithmetic matrix and scalar square-root coordinate are retained exactly, while output-energy Taylor degree $O(B)$ approximates the cosine part with Hilbert–Schmidt error below $1/4$ and rank $O(B^2)$. Thus, for $B=\beta a$,

\[
\operatorname{rank}\Pi_a=O(a^2),
\qquad
\Pi_a=\mathbf1_{(0,e^{-a}]}(P_{\Omega_{\beta a}}).
\]

For the actual transported source $h_a$, the complementary inverse root-energy rate is at most $4\pi\sqrt{.28}+1/2<4\pi\sqrt{.36}$. Only the projection onto this small-eigenvalue block remains to be bounded. No identification with the controlled window grid or radial-angular span is asserted. Compactness also prevents a complete uniformly stable Hilbert frame from having uniformly tiny relative energy.

The [angular bandwidth calculation](angular-source-bandwidth.md) retains the exact MWK null factors and integer-spin sum. Uniformly for $x$ in positive compact intervals and $m\le T\sqrt a$,

\[
C_{a,m}(x)=(-1)^m
\left[\exp\left(-\frac{2m^2}{\pi a\sqrt x}\right)+O_T(a^{-1})\right].
\]

The raw source therefore has angular scale $\sqrt a$. The earlier $a^\eta$, $\eta<1/4$, family cannot be treated as exhausting that source. This does not determine the compensated source or its small-spectral-block projection.

## 2026-10-20: exact physical sampling of every energy response

The [complete response interpolation](response-interpolation.md) extends the exact residue mechanism to every actual kernel response. Write $R=Q+12g\otimes g$ and $\psi_{J,f}=(Qf)_J$. Its entire growth has critical Bessel type $4\pi\sqrt B$ but only a linear polynomial prefactor. On the established Bessel circles, $\psi_{J,f}/v_B=O(R^{-61/2})$. The outer Cauchy integral vanishes, giving an exact real-zero expansion with no entire remainder.

Finite exceptional principal parts remain, including a possible origin pole on nonzero-spin rows. Regularized sample kernels give arbitrary fixed polynomial tail decay. If the source annihilates the finite reproduced coordinates, the complete response identity is

\[
\int Rf\,d\nu
=\sum_{J,n}c_{J,n}(Rf)_J(E_n)
+12M(f)\left[\int\sqrt E\,d\nu_0-\sum_n c_{0,n}\sqrt{E_n}\right].
\]

The scalar deficit includes the sample term; matching the ordinary square-root moment alone would not remove it. The current compensator is not asserted to annihilate these coordinates.

For every physical sample beyond the shaped boundary, extending the input by zero to the larger band whose boundary passes through that sample gives only polynomial energy cost. The first real zeros on nonscalar rows can still lie inside the shaped boundary and retain the directional exponential factor. A weighted absolute sum of the signed sample coefficients therefore supplies an inverse-free sufficient bound covering every mode, once the finite and scalar coordinates vanish. Neither that sum nor a stronger correlated sample estimate is proved at the required rate. General physical sample values cannot be chosen independently.

## 2026-10-20: weighted all-cell collapse without finite total variance

The [weighted collapse theorem](weighted-cell-collapse.md) replaces total variance by the exact Peano action of the original ordered unit cells. For each cell,

\[
P_i(x)=\int(E-x)_+\,d\mu_i(E)-(m_i-x)_+\ge0,
\qquad
\sum_iP_i(x)\le x(2\lfloor x\rfloor+1).
\]

The derivative envelopes in the anisotropic trace norm decay exponentially above the proportional gap, so the weighted sums $B_k=\sum_i\int P_i\ell_k$ are finite even if ordinary total variance is infinite. The exact collapse-force kernel integrates to $P_i$ in collapse time. Its force and Lipschitz coefficient are consequently integrable; finite force at the initial instant is unnecessary.

With the actual centroid right-inverse norm at most $\sqrt K$, the sufficient conditions are $r=2\sqrt K B_2\le1$ and $\sqrt K(D_3+s_*^2L_2^*r)<1/2$. The resulting absolutely continuous path preserves every crossing identity, positivity, integer spin, the canonical vacuum and the gap lower bound, and ends in unit atoms. A time change bounds every actual finite Schur velocity by the same $16KB_2^2$ squared cost.

Local curvature also improves the endpoint theorem for bounded-CDF rounding. If $K\le e^{kA+o(A)}$, both constructions allow

\[
k<2\pi\theta\sqrt{2\kappa},
\qquad
\kappa<\frac{1+2\sqrt2}{8}\theta^2
\]

after inserting the accepted shaped observation exponent. A condition on actual mass in finitely many separated subintervals of each shaped macrocell supplies the centroid frame using complete original unit cells; it needs neither a continuous density nor finite total variance. That mass condition remains unproved for an arbitrary real modular input. The known near-edge corridors do not alone supply full-angular motion capacity.

## 2026-10-20: quantitative negative budget and full-spin cap

The [thermal excursion theorem](thermal-excursion.md) uses a cubic odd thermal weight whose sign changes exactly at the desired shifted gap. For the complete coherent density change, including the inverse and direct anchor, its exterior integral is the negative of the deleted-prefix budget plus any nonnegative inserted-atom budget. The deleted budget has rate $4\pi\sqrt\kappa-2\pi\kappa$, while the available weighted canonical reserve has rate $2\pi$. Hence the actual relative negative excursion is at least

\[
\exp[-2\pi(1-\sqrt\kappa)^2a+o(a)].
\]

At $\kappa=.15$ the exponent is $-2.3587286921$. This is still exponentially smaller than reserve exhaustion. Under putative final positivity, nearly all of the forced minimum weighted decrease lies in any fixed enlargement of $(u-1)^2+(v-1)^2\le2(1-\sqrt\kappa)^2$, where $u=\sqrt{(E+J)/a}$ and $v=\sqrt{(E-J)/a}$. In particular it cannot all be postponed above $(2-\sqrt\kappa)^2a$.

The same identity gives an exact complete-field squared-norm criterion involving a one-sided positive-response bound. A source-energy lower bound is insufficient unless it transfers to that actual exterior norm. The [complete density cap](complete-density-cap.md) provides the general thermal comparison:

\[
\tau_{\rm spin}(\lambda,\xi)=
\begin{cases}
2\pi\sqrt{(1+\lambda)^2-\xi^2},
&\sqrt{\lambda^2-\xi^2}\le1,\\
2\pi(\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}),
&\sqrt{\lambda^2-\xi^2}\ge1.
\end{cases}
\]

A peak of the actual complete numerator exceeding this exponent forces a quantitative negative excursion elsewhere. Finite-band analyticity converts peaks to local mass with polynomial loss; parity symmetrization and a signed row inequality cover non-parity-symmetric inputs. At $\lambda=.15,\xi=0$, the cap exceeds the canonical reserve rate by $2.3587286921$. An unsigned peak only at reserve scale therefore does not prove negativity. Using this general cap in the squared-norm criterion supplies no stronger conclusion; that criterion needs a better one-sided actual-response estimate.

## 2026-10-20: a complete-vacuum Fourier projection

After the fixed signed-law obstruction, the upper route explored a different polynomial architecture. The [vacuum-null projection](vacuum-null-projection.md) starts with

\[
Q_R(u)=(b-u)[(u+A)(u+A-\delta)(u+A-2\delta)]^2
v_N(u)^{\mathsf T}Rv_N(u),
\qquad R\succeq0,
\]

where $A=2\pi a$ and $\delta=2\pi$. Then $P_R=TQ_R-Q_R$ is exactly Fourier odd, and all three direct vacuum evaluations of $Q_R$ vanish. Imaginary Hankel evaluation expresses the complete vacuum as $\operatorname{tr}[(bM_0-M_1)R]$, with a strictly positive weight given by the second finite difference of $I_0$. Its entries are finite Laguerre sums. The lowest generalized eigenvector is a positive-vacuum candidate when $b$ exceeds the lowest Rayleigh value.

The actual whole-primary condition $P_R(u)\ge0$ on $u\ge b$ has an exact sum-of-squares formulation with matrices of size $N+4$. The stronger sufficient condition $TQ_R\ge0$ on that halfline is optional. Requiring $TQ_R\ge0$ on the entire positive axis is impossible: evaluation back at $-A$ would integrate a nonzero nonnegative function against a strictly positive $I_0$ kernel, contradicting the prescribed zero. The natural entrywise-positive Laguerre-product cone is likewise empty for every nonzero positive semidefinite mixture; its top Jacobi coefficient conflicts with the positive vector of Laguerre evaluations at $-A$.

A new finite diagnostic at $a=10$, $N=20$, $b=.4A$ gave Rayleigh ratios approximately $.271894416195$ and $.378535856119$ for the first two states. This verifies only the numerical vacuum direction. A restricted sampled diagonal-mixture problem returned numerical infeasibility. The follow-up constructed the full $21$-by-$21$ sampled polynomial matrix at 200 decimal digits, but the floating-point `CLARABEL` solve failed and returned no candidate. Neither computation certifies feasibility or infeasibility on the complete halfline. No wider scan or old certificate replay followed. The simultaneous primary sign, including its large-charge behavior, remains the substantive open requirement.

## 2026-10-20: positive angular capacity and a bounded low scalar defect

The [Narain capacity theorem](narain-capacity.md) proves the original-gap linear modulus on all scalar-blind physical crossing tests. Average the positive one-boson theta measure over a smooth compact radius interval with $R_0^2/2>g$. Every nonzero-spin state then lies above the prescribed gap. The average splits as $\Theta=H+\kappa$, where $H$ is an absolutely continuous measure on the original exterior, dominated by $C\omega_A$, and $\kappa$ is a finite positive scalar measure below $g$ retaining the exact unit threshold atom.

The radius change of variables gives numerator at most $C_\chi d(|J|)$ on a nonzero-spin row, including the integrable physical edge. Its scalar numerator grows only polynomially. Each row has a positive observation interval, so analytic propagation from that interval controls the compact negative band of the accepted signed canonical representative. In the notation of the note,

\[
L(f)\le C\mathcal N_A(f)^{1-\alpha}
\left(\int |f|\,dH\right)^\alpha,
\qquad
\int |f|\,dH\le\int|f_0|\,d\kappa+C\varepsilon(f).
\]

When the canonical budget is negative, $\mathcal N_A(f)\le2L(f)+2\varepsilon(f)$. This turns the Hölder observation into a linear estimate

\[
b_A(f)\ge-M\left[\int f_-\,d\omega_A+\int|f_0|\,d\kappa\right].
\]

The second term vanishes on the whole scalar-blind subspace. Applying the same argument after subtracting any fixed reserve $r\omega_A$, $0<r<1$, and using product weak-* separation gives an exact full-space signed solution

\[
r\omega_A\le\eta_r\le(r+M_r)\omega_A,
\qquad
|\rho_r|\le M_r\kappa_r,
\qquad
\int f\,d(\eta_r+\rho_r)=b_A(f).
\]

Only $\rho_r$ can be signed, and it lies entirely on the scalar band $[0,g)$. Its possible threshold atom is included. The exterior measure $\eta_r$ alone solves all scalar-blind equations. Nearly nonnegative bad tests normalized on the negative band satisfy the stronger signed observation $\kappa(f_0)\le-c<0$ and have a quantitative nonzero trace on every fixed scalar interval. Thus full capacity's remaining obstruction is a concrete negative low-scalar budget.

The note also proves full positive canonical absolute continuity after an uncontrolled gap decrease. Fill the missing finite band with ordinary $dE$, including the scalar row, and let the allowed gap decrease to zero. Failed capacity at every gap would give a bounded analytic limit nonnegative on the entire physical cone. The uncorrected scalar completion proves $|f(z,0)-f(0,0)|\le Cz\mathcal N_A(f)$, preserving positivity at the threshold. A uniform exponentially summable theta-lattice bound passes the homogeneous identity to the limit; positive theta observation in every row forces that limit to vanish, contradicting its compact negative-band normalization.

Hence some strictly positive smaller gap has a canonical positive absolutely continuous measure with a two-sided density reserve. Neither the gap nor the density constants have useful asymptotic control. This result does not preserve a proportional gap or establish integerization. Removing the bounded low-scalar defect at a useful gap is the next positive-capacity target.

## 2026-10-20: twenty-first-batch continuation

The physical bracket remains

\[
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<.11631756.
\]

The full inverse obstruction is concentrated in an $O(a^2)$-dimensional small-eigenvalue block. The growing macroscopic grid and the existing radial-angular span have controlled energy, but their relation to that block is unproved. Exact response interpolation provides a complete alternative through signed physical samples, finite poles and a scalar deficit. The reference-root modulus barrier identifies cancellation that any successful endpoint estimate must retain.

Positive initialization at the original gap is now solved for every scalar-blind angular test and reduced in the full space to a bounded low scalar defect. Integerization has a weighted all-cell path without finite total variance, but still needs the actual input's quantitative full-angular motion frame. These statements have complementary scope; no implication between their unproved quantitative premises is claimed.

For coherent original-base surgery, the forced negative budget and its finite macroscopic location are quantitative, while the full-spin cap explains why unsigned response size at reserve scale is insufficient. The upper route has a complete-vacuum polynomial generator and an exact whole-halfline positivity condition, with no feasible improved certificate. The sharp slope, a matching sequence and equality of integral and real slopes remain unresolved.

Root read the new proofs for integration and the archived upper pilot producer and failure record. Existing worker checks were reused; root supplied missing delimiter and local-link checks for the new weighted-cell and Narain notes and checked the added summary passages. The archived upper solve was not rerun, and no previous numerical certificate or parameter scan was replayed. These analytic deductions await separate independent review.

## 2026-10-20: complete finite matrix and critical propagation

The [polynomial response model](polynomial-response-model.md) preserves the full continued arithmetic matrix, every active spin row, and the scalar square-root rank coordinate. Total cosine degree $N$ gives an explicitly symmetric polynomial kernel with ordinary-measure source error, including atoms and the scalar origin. For $N=\lceil tB\rceil$, its operator error has rate

$$
I(t)=2t\log\frac{t}{4\pi e}.
$$

The finite Galerkin space contains the complete truncated range. Its omitted coupling has norm $O(e^{-I(t)B})$, so its positive Schur correction has norm $O(e^{-2I(t)B})$. This quadratic loss permits $N=\lceil41B\rceil$, since $I(41)>4\pi$, even though the full smallest-eigenvalue scale is $e^{-8\pi B}$.

For the actual signed source, the finite vector depends only on ordinary moments through degree $N$ on every row and its scalar square-root moment. If $F_B(\nu)=\|P_B^{-1/2}R\nu\|$, and $\mathcal E_{B,N}^2=\mathbf b^*M^{-1}\mathbf b$ is the exact finite compression, then

$$
\max(0,\mathcal E_{B,N}-\epsilon)
\le F_B(\nu)
\le(1-\vartheta)^{-1/2}\mathcal E_{B,N}+\epsilon,
$$

where $\vartheta\to0$ exponentially and, at $B=.36a$, the actual source error has root-energy rate at most

$$
4\pi\sqrt{.28}-.36\,[I(41)-4\pi]
=5.78458008824\ldots.
$$

A second truncation $N'=\lceil46B\rceil$ satisfies $I(46)>8\pi$ and encloses the exact finite matrix by explicit positive polynomial matrices with exponentially vanishing relative error. Their entries use elementary reference moments and the full specified arithmetic zeta values. Thus the required strict full inverse bound is equivalent to the finite positive contraction's strict rate bound. No estimate of that contraction is supplied; the existing rational transport reproduces different weighted coordinates.

The [critical propagation theorem](critical-response-propagation.md) proves the exact directional coefficient $4\pi$, with a fixed polynomial prefactor and no inverse exponential prefactor. On a nonzero row, $H(z)=(Rf)_J(\tau_J+z^2)$ is entire of type $4\pi\sqrt B$. Multiplication by $e^{i4\pi\sqrt Bz}$ and division by a sufficiently high power of $z+i\sqrt{B+1}$ permits a direct half-plane maximum-modulus argument from the polynomial exterior energy bound.

For the scalar row, the operator $\mathcal A=2E\partial_E-1$ kills the rank term exactly. Its exterior derivative bound follows from Taylor approximation and Markov's inequality; critical propagation applies to $\mathcal A(Rf)_0$. An exact integral reconstructs the full square-root branch without a divergent endpoint. The final bound retains the scalar rank term and both banks of its cut.

This gives explicit small-eigenvector jets and an exponentially small layer next to the shaped boundary. It does not place the entire small spectral block in the transported rational span. A space of dimension about $.65B$ made from a high sinc power times polynomials satisfies the same critical type, scalar origin condition and exterior smallness, while weighted equioscillation obstructs the current numerator degree on a retained source interval. A second analytic example hides a unit scalar square-root coefficient behind an exponentially small full exterior sum. Neither example is asserted to be an actual response or eigenvector; they specify why further operator-source information is necessary.

## 2026-10-20: angular bandwidth and a fixed radial endpoint interval

The [larger angular Gram theorem](large-angular-gram.md) changes the growing window normalization to the shell $R_*=M\log B$ and common order $\nu=8M+32$. Positive gamma-integral bounds for $I_\nu$ and its adjacent difference work even when $M^2/B$ grows. Actual integer-spin interpolation has condition cost $e^{O(M)}$, which is sufficient at the exponential scale. Hence for

$$
\sqrt B\le M,\qquad M\log B=o(B),
$$

the complete energy Gram obeys

$$
e^{-8\pi B-o(B)}I\le G_{B,M}\le e^{-8\pi B+o(B)}I.
$$

The exact Bessel module still fits the unchanged turning-point budget and has subexponential coefficient cost. Every signed or complex combination therefore retains full source rate $R_{\rm P}=7.53921761558\ldots<4\pi\sqrt{.36}$. Projection of these vectors into the actual block $\Pi_a=\mathbf1_{(0,e^{-a}]}(P_{\Omega_{.36a}})$ preserves independence and the same energy and source rates. The concrete choice $M\asymp a^{2/3}$ now includes and exceeds the raw source's $\sqrt a$ angular bandwidth. It does not exhaust the $O(a^2)$-dimensional small spectral block.

The [fixed radial interval](fixed-radial-window.md) upgrades the previous shrinking endpoint neighborhood to an explicit constant width $\delta_0>0$. A balanced two-component Bessel system has coefficient growth at most $10^{14}e^{8|\Delta|}$ on a fixed macroscopic parameter disk. The existing $K=\lfloor10^{-4}a\rfloor$ exactly reproduced Taylor coefficients pay for the displacement $\Delta=4\pi(\gamma-\beta)a$. The chosen $\delta_0$ is extremely small, but independent of charge.

Writing $\eta=4\pi\sqrt\beta-R_{\rm P}>0$, the unchanged compensator has complete source rate at most $R_{\rm P}+\eta/4$ uniformly for $\beta-\delta_0\le\gamma\le\beta$. The normalization includes the endpoint; the discarded physical tail and actual-weight replacement retain their separate strict margins. Combining with the existing macroscopic Gram gives the same rate for unrestricted combinations on the prescribed $N=o(a^{2/5})$ grids in every fixed compact interval inside $[\beta-\delta_0,\beta)$.

The [signed radial phase](radial-signed-phase.md) provides a different representation for the middle interval. The full window and its Hankel companion have a strictly positive exact Wronskian. Their increasing phase places every real zero at $\pi(j-\tfrac12)$, and the true ratio residue is a positive amplitude times

$$
\frac{\sin(\theta_\gamma-\theta_\beta)}{\theta_\beta'}.
$$

After the existing turning-point cancellation, Poisson summation gives an absolutely convergent fixed-charge series of paired Hankel integrals. Each pair vanishes at $\gamma=\beta$ before estimating it. The large-charge phase includes the actual Padé logarithmic derivative, the Legendre decay, the turning factor and the full signed source coefficient. No uniform alias estimate or exponential cancellation bound for the remaining interval is proved.

## 2026-10-20: the scalar cut in complete response interpolation

The [scalar branch interpolation](scalar-branch-interpolation.md) factors the original window as a fixed finite exceptional polynomial times the product over its real zeros,

$$
\Pi_B(E)=\prod_{n\ge1}(1-E/E_n).
$$

The exact response interpolation then has only polynomial finite coordinates. A fixed regularization degree, for example $L=70$, makes its real-zero series absolutely convergent and removes the outer contour at the critical type.

For the scalar square root, the negative cut contributes the positive measure

$$
d\mu_B(t)=\frac{\sqrt t}{\pi\Pi_B(-t)}\,dt,\qquad
G_B(E)=\int_0^\infty\frac{d\mu_B(t)}{E+t},\qquad
S_B(E)=\Pi_B(E)G_B(E).
$$

If the finite polynomial coordinates are reproduced, the full response pairing is exactly its physical-sample sum minus

$$
12M(f)\,s_B(\nu),\qquad
s_B(\nu)=\int S_B(E)\,d\nu_0(E).
$$

Polynomial division removes the regularization-dependent cut terms, so this scalar coordinate is independent of $L$. It is not the ordinary square-root moment. The finite zero factors can be incorporated algebraically into a transport denominator, without asserting the amplitude box or any source rate for an arbitrary modification.

The zero asymptotics give $\sum E_n^{-1}=2\pi+O(B^{-1})$ and $\sum E_n^{-2}=O(B^{-1})$. Uniform negative-axis product bounds control every fixed moment of $\mu_B$, including its inverse first moment. The measures converge in the needed weighted $L^1$ sense to

$$
\frac1\pi\sqrt t\,e^{-2\pi t}\,dt.
$$

For fixed positive $E$,

$$
S_B(E)\longrightarrow
\frac{e^{-2\pi E}}{\pi\sqrt2}
-\sqrt E\,\operatorname{erfc}\sqrt{2\pi E}.
$$

At macroscopic $E=ax<B=\beta a$, its product action is $4\pi(\sqrt{\beta(\beta-x)}-\beta)$ and $G_B(ax)\sim m_\infty/(ax)$. This identifies the exact scalar correction and its scale. The signed physical-sample contraction still requires a new estimate.

## 2026-10-20: integer collapse in the actual sampled source range

The [source-range theorem](source-range-collapse.md) completes the physical test space in the actual centroid observation seminorm

$$
\|f\|_{\rm obs}^2=\sum_i s_i^2|\partial_E f(m_i,J_i)|^2.
$$

No ambient lower frame or bounded ambient upper observation operator is assumed. The source's squared dual norm is the increasing limit of the actual finite Gram costs. A target inconsistent with a finite null direction has infinite cost; taking a pseudoinverse does not erase it.

The positive actual Peano operator $\mathcal C_2$ satisfies $b\otimes b\le B_2\mathcal C_2$, where $b=Q_c-\nu$ is the exact centroid discrepancy. Its relative inverse-Gram trace gives

$$
\beta^2:=\|b\|_{\rm obs,*}^2\le B_2T_2(0).
$$

Finite $\beta$ and the local curvature cost $\kappa(r)$ with $2\beta\le r\le1$ and $\beta\kappa(r)<1/4$ yield an exact positive canonical integer endpoint with total scaled motion at most $2\beta$.

For a full path, translated Peano leverages give $\Xi(r)=\sqrt{B_2T_2(r)}$ and a third-derivative trace retaining the per-cell factors $s_i^2B_{3,i}$. The sufficient conditions are

$$
2\Xi(r)\le r\le1,\qquad
\sqrt{T_3(r)}+\kappa(r)r<\frac12.
$$

A contraction at every time and comparison by the integrable actual force produce an absolutely continuous canonical collapse. This avoids an unsupported regularity claim for a varying ambient inverse and needs no fourth derivative. After a common time change, every finite actual angular Schur velocity cost is at most $16B_2T_2(r)$. The needed relative traces are not established for arbitrary canonical input.

A correlated radius average of Narain measures also collapses exactly to a single integral Narain spectrum while remaining modular. All lattice labels share the same radius motion, and differentiation gives

$$
\sum_{n,w}\left[(E^2-J^2)f''(E,J)+Ef'(E,J)\right]=0.
$$

This is exact source cancellation without a full frame, not a finite-$\ell^2$ bounded-scale control. Using it inside a canonical spectrum requires a dominated high Narain block and tracks its low scalar part explicitly. It does not remove that scalar part or integerize the rest of the measure.

## 2026-10-20: a rank-one scalar defect and radius compatibility

The [scalar radius reduction](scalar-radius-lift.md) strengthens the positive-capacity result at the original gap. The homogeneous measure $C=E^{-1/2}dE$ has no threshold atom. Combining Narain observation, scalar analytic propagation and the constant-function modular identity gives a linear capacity bound with just the low scalar functional $\kappa_0=1_{(0,g)}C$.

Thus the full canonical solution can be written

$$
\widehat\eta+c\kappa_0,\qquad
r\omega_A\le\widehat\eta\le(r+M)\omega_A,
$$

with no threshold defect. Subtracting $cC$ produces the exactly canonical, gapped candidate

$$
\widehat\eta-c\,1_{[g,\infty)}C.
$$

All nonzero-spin rows remain positive. If $c\le0$, so does the scalar row. For $c>0$, the only remaining condition is $d\widehat\eta_0/dE\ge cE^{-1/2}$. Adding the same homogeneous $C$ before subtraction leaves this final candidate unchanged.

The note also gives exact compatibility for a signed radius lift. On an isolated primitive-energy interval, the low scalar density determines its primitive measure by finite Möbius inversion and determines the threshold coefficient by its total mass. Its first radius moment is likewise fixed by that low trace, so a positive rank-one radius coefficient cannot be freely balanced.

For a dilated signed profile $a_L(R)=L^{-1}q(R/L)$ with first moment $\int s q(s)\,ds=0$, Poisson summation makes the complete exterior scalar response smaller than every fixed inverse power of $L$; the nonzero-spin and momentum parts are exponentially small relative to the envelope. A separate zeroth moment can prescribe the threshold. The associated low scalar packet concentrates at energy $L^{-2}$ and has rapidly decaying higher moments. These are lifts of their corresponding compatible traces, not a construction for an arbitrary capacity-selected defect. A canonical solution with that trace and reserve, or the explicit scalar density inequality above, remains to be proved at a useful proportional gap.

## 2026-10-20: finite-annulus positivity and signed detector limits

The [annulus completion theorem](annulus-positive-completion.md) retains the full screened Schur operator $S=I+K_D$ on $X=\Omega_C\setminus\Omega_D$. If $\zeta$ is its threshold covector, the minimum-energy unit anchor is built from $h=S^{-1}\zeta$, with normalization $\gamma=\langle\zeta,h\rangle$. Its complete annulus response is $\zeta/\gamma$, including the direct seed.

Threshold-free responses are exactly $h^\perp$, because

$$
T=S-\frac{\zeta\otimes\zeta}{\gamma}\ge0,\qquad
\ker T=\mathbb Rh,\qquad\operatorname{Ran}T=h^\perp.
$$

If $h$ has both signs, every actual annulus field can be raised pointwise to any prescribed floor. An explicit nonnegative response gives energy at most

$$
\frac{\|(\text{floor}-r_0)_+\|^2}{\alpha\chi},
\qquad S\ge\alpha I,\qquad
\chi=\frac{\min(\|h_+\|^2,\|h_-\|^2)}{\|h\|^2}.
$$

An obstacle problem characterizes the least energy. If $h$ has one sign, the corresponding sign of $\langle h,r_0-\text{floor}\rangle$ is necessary and sufficient, including equality. For the coherently cleared actual source, $\langle h,r_0\rangle$ equals minus the threshold of its larger-band ordinary inverse. The sign balance, useful asymptotic cost, initial exterior reserve and sufficient cell floor are still unproved.

The [signed thermal test theorem](thermal-test-cancellation.md) closes a possible detector shortcut. In a fixed separated finite collection of tilted thermal tests, positivity at each test's own integer-spin canonical saddle forces its negative coefficient's vacuum cost to be exponentially dominated by the positive costs. This remains valid for arbitrary charge-dependent magnitudes and signs. A growing family is also excluded when its separation and size obey $c_*ad_a^2-\log n_a\to+\infty$. Coalescence on the complementary scale is necessary to escape this argument, not sufficient for success.

At one fixed common rational-cusp temperature, angular positivity forces a nonnegative finite Fourier polynomial and bounds every cusp coefficient by its ordinary-cusp coefficient. The smaller nonzero-cusp vacuum exponents cannot cancel that ordinary leading term. A finite family consisting only of nonzero cusp characters has zero spin average, so global positivity makes it identically zero. The theorem does not cover unrestricted signed mixed-temperature cusp families or growing derivative families obtained by thermal coalescence.

## 2026-10-20: an actual primary obstruction for translated Laguerre generators

The [translated vacuum calculation](translated-laguerre-vacuum.md) studies the exact generator

$$
Q_A(u)=(b-u)C_A(u)^2L_N(u-\tau A)^2,\qquad
P_A=TQ_A-Q_A,\qquad N/A\to\rho>0.
$$

The full positive vacuum weight retains its three exact null zeros and complete second difference. Its two possible saddle locations solve

$$
x^2-(\tau+1+4\rho)x+\tau=0.
$$

The lower saddle dominates exactly for fixed $\tau>1$. For fixed $\tau<1$, the upper saddle gives a Rayleigh limit above $A$. At $\tau=1$, both full amplitudes remain; their explicit ratio still makes the Rayleigh limit exceed $A$.

The [actual primary calculation](translated-laguerre-primary.md) closes the apparently favorable case. For $\tau\ge1$ and $\limsup b/A<1$,

$$
P_A\!\left(A+\frac{4N}{\tau+1}\right)<0
$$

for every sufficiently large $A$. A two-variable generating-function integral has one globally dominant nondegenerate coefficient saddle. At the reflected energy its centered second cumulant is negative, so the six exact null zeros produce a leading negative sixth moment. The direct term $-Q_A$ is exponentially smaller, including when the reflected point lies in the Laguerre oscillatory band. The sign persists uniformly for $\tau_A\to1$.

A separate [fixed-band obstruction](laguerre-band-obstruction.md) allows arbitrary coefficient cancellation and positive semidefinite mixtures in $\operatorname{span}\{L_n,\ldots,L_{n+J}\}$ for fixed $J$ and $n/A$ in a positive compact interval. Exact finite-jet normalization and uniform tail localization give complete vacuum Rayleigh quotient $A+4n+O(\sqrt A)$. These results rule out the specified functional families, not the physical spectrum class or the unrestricted positive semidefinite hierarchy. No numerical search was run in this batch.

## 2026-10-20: scalar cancellation by an allowed integer gap multiplicity

The [integer multiplicity theorem](scalar-multiplicity-cancellation.md) uses the original problem's freedom to choose the gap state's positive integer multiplicity. Multiply the actual transport denominator by $E\mathcal P_\Lambda$ and increase its projection degree by 140. After factoring $v_B=C_BEH_B\Pi_B$, the new residual denominator has the form

$$
P_a(E)=\mathcal P_\Lambda(E)^2W_a(E),
$$

where every root of $W_a$ lies at or above $B$. Thus $P_a$ is positive on the retained source and target, and nonnegative on the negative cut. The raw transport reproduces all 70 finite interpolation coordinates; the fixed augmentation preserves its established exponential box and derivative-window budgets.

Polynomial division gives the exact scalar residual

$$
r_a(E)=\frac{\Pi_B(E)}{P_a(E)}
\int_0^\infty P_a(-u)\left[
\frac1{E+u}-\mathsf P_n\!\left(\frac1{E+u}\right)(E)
\right]d\mu_B(u).
$$

The ordinary Legendre residual in brackets is strictly positive: the pole lies to the left of the source point, and that point lies to the left of the target interval. Its exact Christoffel–Darboux numerator is $P_{n+1}(v)Q_n(q)-P_n(v)Q_{n+1}(q)>0$ for $1<v<q$. Hence $r_a(E)>0$ on $\epsilon_0a\le E\le g$.

Choose

$$
M_*=\frac{\int_{\epsilon_0a<E\le g}r_a(E)\,d\mu^{\rm MWK}_0(E)}{r_a(g)},
\qquad M=\text{nearest positive integer to }M_*.
$$

The retained source's exact scalar coordinate then has absolute value at most $r_a(g)/2$. Positive integral comparison, the increasing endpoint source phase and a unit-length interval below $g$ prove

$$
M_*=\exp[(4\pi\sqrt\kappa+o(1))a].
$$

The Legendre decay on the negative cut absorbs the growing product $W_a(-u)$ uniformly, so only fixed moments of $\mu_B$ are needed. The explicit endpoint residual rate is

$$
R_{\rm cut}
=f_\beta(\kappa)+.2271\log\frac{\beta}{\beta-\kappa}
+.2272\,[h(\kappa)-h(0)]
=-1.150644651957\ldots,
$$

where $f_\beta(x)=4\pi(\sqrt{\beta(\beta-x)}-\beta)$ and $h(x)=\operatorname{arcosh}((.255-x)/.025)$. The full augmented scalar coefficient is recovered from the two branch banks at $E=-1$. Its accepted bound with $q_*=4\pi+10^{-6}$ gives rounded scalar cost at most

$$
q_*\beta+R_{\rm cut}
=3.373249129213\ldots
<4\pi\sqrt\beta.
$$

This includes the threshold coordinate in the normalized complete response. The low source block is still separate, with rate below $5$; the actual-to-raw error remains below $6.869$, and the fixed anchor term below $4.524$. The new $M\delta_g$ fits the same leading Cardy envelope and must be kept as part of the leading source, not treated as the previous unit-atom remainder.

The retained raw interpolation now has vanishing finite coordinates and a scalar term below the cap. Its signed infinite physical-sample sum is not bounded. Thus the scalar obstacle is removed for this variant without claiming a full inverse bound, positive initialization or improved gap.

## 2026-10-20: twenty-second-batch continuation

The physical bracket remains

$$
\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<.11631756.
$$

There are now two complete finite-or-sampled formulations of the full inverse problem: a positive matrix contraction in ordinary actual source moments, and a physical-sample expansion whose finite and scalar coordinates can be controlled by the modified integer-multiplicity transport. The remaining source contractions require genuine signed correlation estimates. Exact critical propagation and the larger angular span do not by themselves provide them. The fixed radial endpoint interval leaves a middle macroscopic interval and arbitrary combinations unresolved.

On the separate positivity route, full capacity is reduced to a threshold-free rank-one scalar defect and one explicit exterior scalar inequality. On the integrality route, actual source and curvature inverse-Gram costs replace the ambient onto-frame hypothesis. Neither route yet supplies the useful quantitative hypotheses for the other. Finite-annulus signed completion and exact correlated Narain collapse are additional mechanisms with their remaining threshold, reserve and compatibility requirements stated.

The upper exploration excludes the translated growing Laguerre rank-one family by an actual negative primary value, while leaving the unrestricted positive semidefinite hierarchy open. The sharp slope, a matching admissible sequence and equality of the integral and real slopes remain unresolved.

Root read the new derivations for integration and reused the workers' targeted checks. New-file delimiter, tag and local-link checks were supplied where missing, and the added summary passages were checked. Three concrete missing plus signs in newly written displays were corrected. No old numerical certificate, archived solver failure or parameter scan was replayed, and no additional independent mathematical review was commissioned. The new analytic deductions await separate review.

## 2026-10-21: complete-source interior and relative finite model

The twenty-third batch continued the seven complementary branches after rereading the entry. The lower construction target remains $\kappa=.15$, with final shaped cutoff $B=.36a$ and cap $4\pi\sqrt{.36}=7.53982236862\ldots$.

The [interior source bound](interior-source-bound.md) applies to the actual modified source of [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md), including its Cardy-sized integer gap multiplicity. On a smaller shaped domain $\Omega_{ba}$ containing its support, critical propagation and the full source envelope give

$$
\limsup_{a\to\infty}a^{-1}\log \mathcal F_{ba}(\nu_a)
\le4\pi\max\{F_b(.15),F_b(.23)\},
\qquad
F_b(x)=\sqrt x+\sqrt{b(b-x)}.
$$

The spin optimization, MWK remainder and scalar origin are included. At $b=.281$ the rate is at most $7.53096693650$, leaving strict margin $.00885543$. The estimate remains strict for $.28\le b<.281508910279\ldots$. The exact cutoff flow now isolates the remaining task:

$$
\mathcal F_{.36a}(\nu_a)^2
=\mathcal F_{.281a}(\nu_a)^2+
\int_{.281a}^{.36a}
\sum_{|J|<2t}|K_t\nu_a(\tau_J(t),J)|^2\,\frac{dt}{t}.
$$

The screened collar response is not bounded by the original compensator box. No positivity of individual kernel entries is assumed.

The [relative cosine model](relative-cosine-model.md) removes the smallest-eigenvalue loss from the previous finite approximation. Using $f=Pf-Rf$, actual propagation gives high-moment bounds directly in $\sqrt{Q(f)}$. Total cosine degree $N=\lceil35B\rceil$ then yields

$$
(1-\epsilon)P\le P_N\le(1+\epsilon)P,
\qquad
\epsilon\le e^{-1.7026670164B+o(B)}.
$$

All arithmetic and scalar rank terms are retained exactly. For the modified source at $B=.36a$, the additive inverse root-energy approximation error has rate $-5.8636780916$. The finite matrix dimension is at most $18.144a^2+O(a)$. This improves the exact finite reduction; it does not yet bound the matrix source contraction.

The [denominator-separation obstruction](kernel-denominator-separation.md) is an actual-kernel result. A fixed Fourier-odd Laguerre trace restricted to $\Omega_B$ has energy at most $\operatorname{poly}(B)e^{-4\pi B}$, while its complete $R-R_1$ response at a fixed scalar energy stays nonzero. A separate comparison for the higher denominators therefore needs at least $e^{2\pi B}/\operatorname{poly}(B)$. Smaller exponential type and ordinary dilation contraction cannot supply a polynomial actual-energy comparison.

## 2026-10-21: physical sample norm

The new sampling branch proved two complementary identities. The [physical Bessel estimate](physical-sample-bessel.md) gives, for $p>3$, $|J|\le\eta B<B$, and exterior nodes $E_n\ge\tau_J$,

$$
\sum_{J,n}
\left(\frac B{E_n}\right)^p
\frac{E_{n+1}-E_n}{\sqrt{E_n^2-J^2}}
|(Rf)_J(E_n)|^2
\le CB^5Q_B(f).
$$

The proof uses continuous exterior energy observation, the actual zero spacings and local polynomial approximation. On a fixed macroscopic node block the dual weighted square norm and absolute coefficient sum differ only by powers of $B$. Thus this estimate alone does not add an exponential Padé gain. Interior nonscalar samples and the full infinite signed coefficient sum remain separate.

For scalar atomic samples, [arithmetic cosine sampling](arithmetic-cosine-sampling.md) subtracts the scalar rank term explicitly and writes the remaining map as

$$
(Tu)(t)=\sum_{m\ge1}\frac{\varphi(m)}m\,u(t/m),
\qquad
(T^{-1}h)(t)=\sum_{m\ge1}b_mh(t/m),
\qquad
b_m=\frac1m\prod_{p\mid m}(1-p).
$$

Both maps are bounded independently of the upper endpoint in the weighted output norm with density $t^{-2r}dt/t$, $1<r<2$. The full arithmetic sum does not automatically create exponential attenuation in that norm. This does not identify that norm with inverse energy or settle cross-row cancellations.

## 2026-10-21: actual positive correction and annulus cost

The [scalar positive correction](scalar-positive-correction.md) solves a low scalar integral equation and tunes a positive seed just above the new gap so its total seed mass is exactly zero. The homogeneous correction has scalar density at least $\tfrac34E^{-1/2}dE$ above $\delta\le10^{-3}$ and angular numerator at most $8B_0\delta^{3/2}E$ in absolute value, where $B_0=4\pi^4/3$. A fixed complete repair clears its angular leakage below the original gap. Consequently the capacity output with coefficient $c>0$ and reserve $r>0$ becomes positive for

$$
0<\delta<
\min\left\{10^{-3},\,g/2,\,
\left(\frac{3r}{8cK_{A,g,L}}\right)^{2/3}\right\}.
$$

The original nonzero-spin gaps are preserved. A genuine modular counterexample shows that scalar positivity cannot be inferred from an arbitrary capacity representation; a radial crossing test supplies a nonzero fixed-gap correction cost. The construction gives quantitative small-gap positivity, not a proportional large-charge scalar gap.

The [annulus threshold budget](annulus-threshold-budget.md) identifies the actual threshold mode with the larger band's threshold column. Unit-origin Bessel windows approximate it in Schur energy. At $(\kappa,\beta)=(.15,.36)$, the smallest Schur eigenvalue has upper exponential rate $-1.88495559$, and positive-cone coercivity, hence the existing $\alpha\chi$, has upper rate $-6.91036135$.

For the enlarged old clearing source, an allowed large integer multiplicity and a fixed positive canonical floor, the full signed window pairing has favorable rate $4.26897488425$. Including the canonical $+6$ threshold normalization, its actual null budget has that sign if its inverse-only rate is strictly below $8.79286830542$. General propagation reaches equality. This source is different from the rationally compensated source; the latter's inner-band or Padé bounds are not substituted.

The [monotone annulus theorem](annulus-monotone-cost.md) concerns actual everywhere nonnegative changes of the complete annulus numerator. A local mass at scaled point $(\lambda,\xi)$ forces the full propagation action $4\pi\sqrt{\beta^2-\beta\lambda+\xi^2/4}$. A canonical-order scalar deficit near the inner boundary, times $e^{-\delta a}$, forces root-energy rate at least $8.32211508-\delta$. A strict cap margin therefore requires $\delta>.78229272$. The current initializer's actual deficit is not established; a correction that reduces existing positive density is outside this monotone obstruction.

The [thermal degree obstruction](thermal-degree-obstruction.md) uses an exact positive representation of the complete vacuum cost. Scalar self-dual jets of degree $o(a)$ cannot improve the cold exponent. An explicit interval at $\kappa=.15$ gives the necessary degree $N\ge(1.90733118-o(1))a$ for reaching canonical reserve. General angular jets and linear or larger degrees remain open.

## 2026-10-21: an actual canonical source family

The [canonical source family](canonical-source-family.md) makes the source-range hypotheses quantitative on actual nonintegral discrete spectra. During a successful accepted integer-tail construction, a prescribed integer packet of mass $m<\mathfrak b-\tfrac12$ can be subtracted from a design functional with polynomial reserve $\mathfrak b$; the residual still admits a unit-weight design. Restoring the packet keeps all matched moments. Sub-Cardy packets therefore plant a literal full derivative frame in the high tail without assuming a framed endpoint in advance.

Move one isolated pilot atom and use that reserve frame to correct its entire crossing defect. This produces exact integer canonical spectra $Q(\pm\varepsilon)$ with unchanged gap. Their half-mixture has two genuine half-weight pilot atoms. Sorting the actual unit cells, including all crossings and coincidences, gives

$$
\sum_i\operatorname{Var}(\mu_i)
+\sum_i(m_i-x_i)^2\le C_A\varepsilon^2.
$$

The actual centroid frame is stable, and the source and curvature bounds are

$$
\beta=\Theta_A(\varepsilon^2),\qquad
B_2T_2=\Theta_A(\varepsilon^4),\qquad
T_3=O_A(\varepsilon^4),\qquad
r=O_A(\varepsilon^2).
$$

A physical concavity test proves the source is nonzero and its quadratic order is sharp. The complete source-range collapse applies, with every finite actual angular correction cost $O_A(\varepsilon^4)$. The constants are finite at fixed charge in the existing initialization regime; this is not a transfer theorem for arbitrary near-optimal real input.

## 2026-10-21: scalar vacuum-null cone

The [scalar vacuum-null cone](scalar-vacuum-null-cone.md) imposes only the complete vacuum equality on a Fourier projection generator. Two positive semidefinite blocks represent every generator nonpositive on the primary half-line; two more blocks express the projected polynomial's entire primary sign. The generator cone decomposes into isotropic squares and balanced rank-one pairs. This removes the earlier unnecessary three individual vacuum zeros but does not prove feasibility of the full physical system.

The [smooth null root family](smooth-null-root-family.md) has two exact finite-charge null branches and a proved global concentration regime with positive projected vacuum. Its whole-primary sign remains unresolved. It supplies no additional gap bound.

## 2026-10-21: improved actual Padé margin

The [new zero comparison](pade-szego-rate.md) sharpens the error of the original actual Padé denominator without changing its compensator. Its target weight has logarithmic derivative at most $C_0+(m+1)/(p_0-x)$, with $p_0=21/5$. Comparison with $(p_0-x)^{-r}$, $r=m+O(1)$, and one endpoint Christoffel transform reduces the actual zero sum to the explicit Bernstein–Szegő polynomial

$$
\operatorname{Re}\left[e^{in\theta}(1-qe^{-i\theta})^r\right],
\qquad q=p_0-\sqrt{p_0^2-1}.
$$

Its monotone phase has derivative $n-r/2+(r/2)P_q(\theta)$. Thus the comparison zero measure tends to three quarters arcsine plus one quarter Poisson-weighted arcsine. Its logarithmic gain satisfies $g_{\rm Sz}=1.7627563765\ldots$, yielding

$$
R_{\rm Sz}
=4\pi\left[\sqrt{.15}+\sqrt{.36(.36-.15)}\right]
-2(.227)g_{\rm Sz}
<7.521824.
$$

The [new constant certificate](pade-szego-bound.py) used 96-bit Arb arithmetic, 4096 midpoint cells and an explicit second-derivative remainder. It proves the strict margin $4\pi\sqrt{.36}-R_{\rm Sz}>.01799$. No earlier numerical certificate was replayed.

This bounds the complete derivative-source observable for the original unit-atom source and its original module augmentation. The full signed MWK measure, all spin rows and retained small-source errors are included. The established growing angular span and its small-spectral projection inherit $R_{\rm Sz}$ directly, as does every shrinking radial neighborhood of $\beta$. Reusing the fixed-interval recipe with the new margin defines a positive width $\delta_{\rm Sz}$ and gives rate $R_{\rm Sz}+\eta_{\rm Sz}/4<7.526324$ on that interval and its accepted growing macroscopic grid spans. Neither the full inverse nor the modified large-integer-atom source receives these bounds automatically.

The companion [radial transfer cut](radial-transfer-cut.md) retains the exact paired finite-cut contribution, whose projected divided difference involves the actual Padé square error and a positive target orthogonal-polynomial square. A nonpolynomial entire wave remains. It has infinitely many genuine residues at the base spectral zeros after multiplication by the logarithmic derivative, so projection cannot discard it. Separate polynomial approximation of the normalized backward coefficient in the current module fails with a strict exponential margin on $.3006<\gamma\le.3598$. This does not rule out paired cancellation in the complete source and gives no energy lower bound for that source.

## 2026-10-21: compensated physical upper bound

The [compensated half-angle theorem](half-angle-compensation.md) produces the batch's change to the physical bracket. The positive equilibrium density for

$$
V_h(\phi)=Q[1-\cos(\phi/2)-h(1-\cos\phi)]
$$

remains decreasing on its support. Its cosine contribution absorbs the exact first angular harmonic of the complete modular correction, including both discriminant and root-map terms. A direct radial comparison controls the whole primary disk; the remaining modular series starts at the second nome power. The modified field also has a favorable sign in the complete vacuum comparison.

The sole new directed instance is

$$
v=\frac{89717}{100000},\qquad
m=\frac{7789}{25000},\qquad
h=\frac{11}{40000},\qquad
\rho=\frac{999999}{1000000},\qquad
\varepsilon=10^{-20}.
$$

Its [256-bit scalar record](half-angle-compensation-scalar.json), generated by the [new producer](half-angle-compensation-scalar.py), has status `PASS`. The full primary net angular cost is below $1.999603308131$; the vacuum raw cost is below $1.648575644028$; the entire negative-vacuum gap exceeds $.0179559007967$; and the scalar negative-primary margin exceeds $.109476201738$. Exact rational majorants retain every infinite modular series tail. No parameter scan, angular grid or shape quadrature was used.

Strict full inequalities survive finite positive rational approximation and a nearby independent strength box. The accepted HMR two-channel construction and three-scale donor argument cover the low-primary region, every endpoint layer and the entire unbounded high-primary half-line. The complete vacuum null combination and fixed-charge swapping remain explicit. Retaining the published positive-kernel premise gives

$$
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu\left(\frac{89717}{100000}\right)
=.11631687581776559769487\ldots<.11631688.
$$

An effective charge threshold and a single finite rational approximant attaining the limiting coefficient are not asserted. The new proof supplies finite families arbitrarily close to that coefficient.

## 2026-10-21: twenty-third-batch continuation

The current bracket is

$$
\boxed{\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<.11631688.}
$$

The upper construction improves the previous stated coefficient by $.00000068$. The lower endpoint is unchanged. The sharp value, a matching integral sequence and equality of the real and integral slopes remain unresolved.

The next lower-side target is the actual complete-source correlation: the screened outer collar for the modified large-atom source, or the finite positive-matrix contraction in its ordinary moments. The original unit-atom Padé source has a substantially improved controlled-family margin, but its middle radial transfer still includes the entire wave. Natural sample square norms and isolated arithmetic terms do not remove these missing correlations. On the positive completion route, nonmonotone use of existing annulus mass remains available after the monotone cost obstruction. On the integrality route, the new canonical family supplies a concrete local model, while an arbitrary near-optimal input estimate remains missing.

Root read the new derivations for integration and reused the workers' targeted checks. Missing new-file delimiter, tag, link and whitespace checks were supplied for the scalar correction, canonical family and two Padé notes. Concrete missing plus signs in newly written displays were corrected. The summary additions received a targeted formatting and link check. No old certificate, archived solver failure or parameter scan was replayed. The new analytic deductions await separate independent review.

## 2026-10-21: modified source module and actual collar

The [augmented source module](augmented-source-module.md) connects the large-integer-atom scalar-cut construction to the genuine Bessel module. Multiplying its denominator by the fixed factor $E\mathcal P_\Lambda$ and increasing the projection degree by $140$ preserves the exact module residual. The existing positive Padé square error therefore gives the full modified-source derivative rate $R_{\rm Sz}<7.521824$, including the allowed Cardy-size multiplicity, complete MWK source and retained low block. The growing angular span, its projection to the small spectral block, and every shrinking radial neighborhood inherit that rate. This does not give a fixed radial interval or the full inverse.

The [collar conditioning theorem](collar-conditioning.md) proves the sharp exponent

$$
\log\|S_{C,B}^{-1}\|
=8\pi\sqrt{B(B-C)}+o(B),
\qquad C/B\in(0,1)\ \text{fixed},
$$

for the actual Schur complement on $\Omega_B\setminus\Omega_C$. Its exact screened-source pairing separates the global null overlap from a controlled interior remainder. Taking $C=.28a$, below which the complete modified source is supported, gives interior rate $7.513492655368<R_{\rm Sz}$. A Chebyshev comparison for the actual angular collar Gram then transfers $R_{\rm Sz}$ to the entire growing angular collar span. The complement of that span remains uncontrolled.

The [relative collar stability theorem](relative-collar-stability.md) proves that the finite cosine model survives inner elimination without a smallest-eigenvalue penalty. If its relative form error is $\epsilon$ and its source error is $\eta$, the screened source error is bounded in the exact Schur dual norm by

$$
\frac{\eta+\epsilon F_C}{\sqrt{1-\epsilon^2}},
\qquad
(1-\epsilon)S\le S_N\le(1+\epsilon)S.
$$

For the existing modified source with $C=.281a$ and $N=\lceil35B\rceil$, this error has rate at most $6.91800681059$, strictly below $7.53982236862$. The remaining finite Schur contraction is equivalent to the complete-source cap, but its required strict bound is not proved.

## 2026-10-21: exterior sample and diagonal obstruction

The [shifted response interpolation](shifted-response-sampling.md) replaces the row denominator by $\Pi_J(E)=\Pi_B(E-J^2/(4B))$. Every resulting node lies strictly outside the shaped band. The complete kernel has an exact interpolation identity, retaining its arithmetic part, all finite coordinates and the scalar branch cut. A directly defined raw rational transport reproduces the finite coordinates. It is distinct from the earlier actual-window transport.

The [shifted box theorem](shifted-transport-box.md) proves that this new transport has a uniform all-spin margin. The shifted canonical phase gain dominates the loss in the shifted Padé root potential:

$$
\eta_j(.227,.2272)\ge\eta_0(.227,.2272)+12j^2,
\qquad
\eta_0(.227,.2272)>.0004693.
$$

It follows that $|w_J|\le e^{-.0004a}H_{a,J}$ for all sufficiently large $a$, uniformly on every used row. Keeping the original scalar denominator preserves its multiplicity choice and retained low cutoff; the omitted low source is still present.

For the actual raw scalar source, a positive comparison between the cut residual and each right-pole residual proves $M_*-M_\lambda>0$. A uniformly occupied fixed interval of the cut measure strengthens this to the entire infinite sequence:

$$
M-M_\lambda
=\exp[(4\pi\sqrt\kappa+o(1))a],
\qquad \lambda>B.
$$

Thus the cut-cancelling integer multiplicity does not reduce the leading exponent of any nonzero individual sample coefficient. Its remaining sign is exactly $(-1)^N\operatorname{sgn}(P(\lambda)/\Pi_B'(\lambda))$. This is a statement about the directly defined raw transport, not a sign transfer to the older actual-window coefficients.

The supporting [uniform derivative theorem](window-derivative-bound.md) bounds $|\Pi_B'(E_n)|$ by a fixed polynomial in $B,p_n$ times $e^{-4\pi B}$, for all indices simultaneously. It uses the exact normalized product and bounded discrepancy $u_n=n+O(1)$, with no zero-separation or exceptional-factor lower assumption. Combining it with actual discrete rational sampling and an exact exterior Christoffel constraint gives the [diagonal cost obstruction](diagonal-sampling-obstruction.md):

$$
\liminf a^{-1}\log\left(\sum_k\frac{|d_k|^2}{w_k}\right)^{1/2}
\ge 7.89759675383\ldots>7.53982236861\ldots.
$$

The scalar contribution alone defeats that natural diagonal Bessel criterion. This is not a lower bound for the actual inverse energy. A successful estimate must retain the signed correlations of the physical sample responses or change the transport/source.

## 2026-10-21: paired radial evolution

The [paired radial equation](radial-paired-evolution.md) evolves the actual two-component Bessel branch with a regularized divided-difference operator. Its projected error starts with exactly the actual Padé error and receives one scalar boundary forcing coefficient. The polynomial block is not invariant: a nonzero two-step degree-raising cycle creates that coefficient.

The unchanged Taylor module in fact reproduces through order $K+1$. The first turning injection, at order $K+2$, is an explicit divided difference at $p_0$, with the previously derived positive orthogonal-polynomial square. Its scale coefficient has rate $10^{-4}\log((\beta-\gamma)/\beta)$. An equivalent paired Padé representation puts the actual error inside the finite-cut density while retaining the entire projection residual. Neither formulation bounds that entire term or the later boundary forcing. No new macroscopic interval or complete-energy rate is claimed from these identities.

## 2026-10-21: actual annulus reservoir

The [annulus reservoir theorem](annulus-reservoir-geometry.md) uses the known small-band initializer with its complete remote anchor. Its exterior error rate can be made arbitrarily close to $R_0=4\pi\sqrt{.15(1+.15)}=5.21920570077\ldots$. Therefore every compact physical interior region of shaped radius greater than $.1725a$ retains its canonical density. All fixed tilted-window saddles lie in that actual positive reservoir.

The full annulus has a strict surplus for each individual fixed tilted test, including after a fixed canonical floor is reserved. Those inequalities do not construct a common removal measure. A donor pool confined near the original scalar saddle is insufficient: unless the demand is already suppressed by at least $e^{-.09756484191\ldots a}$ relative to canonical order, it cannot support a threshold-free repair below the final energy cap, even with arbitrary further positive additions. The moving nonzero-spin reservoirs are outside that restriction.

The [one-sided removal theorem](annulus-one-sided-removal.md) gives a different actual-response obstruction. Two exact Bessel windows have an increasing ratio, so a suitable linear combination pairs with lower additions and upper removals with the same sign. For demand rate $s$ and a local removal cap of rate $H$, it forces root-energy rate at least

$$
\min\{s,2s-H\}+4\pi\sqrt{\beta(\beta-\kappa)}.
$$

A spread or separated demand retains the stronger first term $s$. At canonical order both give $8.32211508423\ldots$, above the reserve cap. The contact estimate allows a further exponent loss when removal is concentrated in an exponentially short interval. The actual zero threshold is essential in both arguments.

The [scalar redistribution](scalar-annulus-redistribution.md) constructs an explicit escape from the one-sided sign pattern for the actual initializer deficit. It fills that deficit, removes a fraction of the positive scalar reservoir at $x_1=.36/1.36$, and adds a fraction at $x_2=.30$. Both exact window moments at cutoffs $.36a$ and $.40a$ vanish. The deletion fraction has upper rate $-.11848193156+\eta$, and the upper addition fraction has upper rate $-.12595644478+\eta$, where $\eta>0$ is the freely chosen small initializer loss. The scalar floor holds throughout the enlarged band. Ordinary inversion and a complete remote anchor realize this prescribed response with zero threshold; the first vanished moment controls the anchor's additional energy cost. The full signed inverse energy, spinning deficits and new exterior positivity remain unresolved.

The final addition records a conditional obstruction for that explicit response. If its actual deficit mass and its mass within $g+o(a)$ have the same rate $s$, a small fixed tilted window forces inverse root-energy rate at least $s+4\pi\sqrt{\beta(\beta-\kappa)}$, despite both exact radial cancellations. The upper positive lobe contributes with the deficit's sign. The proof retains the inverse threshold term and extends to the complete remote anchor. The present deficit upper bound does not establish this lower-mass hypothesis.

## 2026-10-21: primary caustic of a scalar-null family

The [smooth-null primary theorem](smooth-null-primary-caustic.md) rejects both exact vacuum-null branches of the preceding smooth root family for every sufficiently large fixed $s$. A full Cartesian contour estimate isolates a nondegenerate Airy caustic at the actual drifting center $v=Ay_A$, with $3/2<\lim y_A<2$. Its coefficient is positive and does not vanish under the scalar-null equation. On a negative Airy interval of width comparable to $A^{1/3}$, the transform dominates the direct compensating term by an exponential factor and the complete primary response is negative.

The former positive-vacuum result remains valid; it cannot provide an upper-gap functional in this parameter regime. Arbitrary positive semidefinite mixtures, other root distributions and joint limits with varying $s$ remain outside the obstruction.

## 2026-10-21: actual coupled Padé limit

The [coupled potential theorem](pade-coupled-potential.md) determines both actual empirical zero limits. For the target interval $F=[-1,1]$ and spectral half-line $E=[4.2,\infty)$, they satisfy

$$
\nu=\mathcal B_E\tau,\qquad
\tau=\frac34\omega_F+\frac14\mathcal B_F\nu,
\qquad
\tau=\frac34\sum_{k\ge0}4^{-k}(\mathcal B_F\mathcal B_E)^k\omega_F.
$$

The forward relation follows from an exact continuous constrained norm, the actual varying-denominator sampling comparison and a positive integral-ratio bound. It gives a finite-charge formula for the normalized actual denominator potential with $O(1)$ error. The reverse relation follows from reciprocal-polynomial Bernstein–Szegő phases, finite pole insertion/deletion and Christoffel interlacing; its actual cumulative-distribution error is $O(1/m)$. The resulting contraction has factor $1/4$ and prevents spectral mass from escaping to infinity.

This also determines the actual off-spectrum logarithmic derivative and exact endpoint Padé error exponent. For the original unit-atom source and its original module, the genuine derivative quotient has an actual limit

$$
R_{\rm act}=8.32211508423\ldots-.454\int G\,d\tau,
\qquad
7.51716<R_{\rm act}<7.519653.
$$

The new [96-bit Arb certificate](pade-coupled-bound.py) uses a positive lower Darboux sum and midpoint remainders with explicit second-derivative bounds. Its upper source rate is below $7.5196522208378$, leaving margin greater than $.02016$. No older certificate was repeated.

The root's [module corollary](augmented-source-module.md#coupled-potential-improvement) carries this upper rate to the large-integer-atom modified source: the same positive endpoint comparison and full multiplicity bound apply, while all replacement errors are smaller. It gives an upper bound, not the original source's exact signed limit. Since the collar interior subtraction at $C=.28a$ has rate $7.513492655368<7.51716$, the entire stated growing angular collar span inherits the same improved upper rate. No full collar or middle-radial conclusion is added.

## 2026-10-21: homogeneous scalar ceiling

The [scalar-gap theorem](scalar-gap-obstruction.md) proves that a nonzero nonnegative scalar row of a positive-gap, zero-threshold homogeneous modular correction must have scalar gap below $g_*=.0840221347457977$. Arbitrary signed angular rows are permitted. Boundedness of the modular function and scalar positivity give scalar cumulative growth $O(\sqrt E)$, which justifies the convergent radius-theta identity and its differentiated sum rule. Its one sign change and the complete radius identity exclude both gaps above $g_*$ and equality.

An independent complete-column calculation retains the direct term, every scalar threshold coefficient and the added constant direction. The deterministic correction $S_g=C-\operatorname{Repair}_g[C|_{(0,g]}]$ has scalar density at least $\tfrac12E^{-1/2}$ above some $L_g\le e^{C'g}$, but must have finite negative scalar mass between $g$ and that tail. For $g\ge.283601853927\ldots$,

$$
\|S_{g,0}^-\|_{\rm TV}
\ge\frac{\pi}{6\sqrt2}
\frac{e^{2\sqrt2\pi\sqrt g}-1}{2\sqrt2\pi\sqrt g}.
$$

This is only exponential in $\sqrt g$; it is not an exponential-in-charge obstruction to canonical reserve. The route now explicitly requires absorbing signed scalar response as well as angular response. The capacity coefficient-to-reserve ratio remains unbounded. The homogeneous ceiling does not apply directly to a canonical polar vacuum, whose scalar pairing generally diverges.

## 2026-10-21: quantitative arbitrary-input packet bridge

The [convex packet bridge](convex-packet-bridge.md) begins with an arbitrary real canonical input $\nu$ and a constructed integer reference $Q_0$. Literal singleton unit cells extracted from $(1-t)\nu+tQ_0$ supply actual controls and make $T_3=0$. Every actual centroid has gap at least $g-tL_*(g)$, and its source obeys the universal bound $B_2\le B_{\rm hi}(g)+tC_{\rm low}(g)$ without assuming finite ordinary variance.

Repeated equal-scale atoms allow a large Hilbert control radius while their individual physical movements remain tiny. Local polynomial interpolation bounds curvature directly in the observed norm. Including the required dilution rate $4\pi\sqrt\kappa$, the actual packet survival, the realized full frame and the nonlinear movement budget yields

$$
\sqrt b\left(2-\sqrt{4b+\theta^2}\right)
>\sqrt\kappa\left(2-\frac{\theta}{\sqrt2}\right).
$$

Its exact optimum is $\kappa_{\rm bridge}=.072234674613026\ldots$, at $b=.248464232247812\ldots$, $\theta=.411146729600347\ldots$. Even this best envelope falls below the established integral construction parameter $.142351$. It is a limit of the proved bridge estimates, not a spectral no-go.

At fixed charge, the bridge has a separate actual obstruction: a nonintegral input's physical Jensen source approaches a positive limit as $t\downarrow0$, while bounded movements of atoms extracted only from $tQ_0$ have effect $O(t)$. The reference-only dual cost is at least $ct^{-1/2}$. Additional input control capacity or a better full-angular source estimate is needed for a slope transfer.

## 2026-10-21: full modular equilibrium

The [exact theta background](theta-background-field.md) removes a loss in the earlier sufficient primary estimate. In the complete phase, the multiplier's discriminant contribution cancels the corresponding base term exactly. The remaining first theta factor is the exact field $D_a(\phi)=\log[(1+a)/|1+ae^{i\phi/2}|]$. A Green representation of its negative-radius Riesz measure proves the Poisson comparison for every inner radius; monotonicity and an explicit third coefficient moment cover the outer radial interval.

The [full equilibrium construction](full-modular-equilibrium.md) then solves for a positive density compensating every root-map harmonic. Its linear equation has analytic-norm contraction below $.000976$. The solution is positive and decreasing, and the complete field is globally convex in the line coordinate. A finite polynomial Neumann sum encloses the infinite solution with norm error below $2.141071\times10^{-13}$, using exact positive modular-series tail bounds.

The sole directed parameter choice was

$$
v=\frac{89718}{100000},\qquad
m=\frac{7789}{25000},\qquad
\rho=\frac{999999}{1000000},\qquad
\varepsilon=10^{-20}.
$$

Its new [256-bit record](full-modular-equilibrium-scalar.json), generated once by [the self-contained producer](full-modular-equilibrium-scalar.py), has status `PASS`. The complete direct primary budget is below $1.998684986171$, the full vacuum raw angular cost is below $1.654770888026$, and the entire negative-vacuum gap exceeds $.01793502681835$. The scalar negative-primary margin exceeds $.1094751467951$, and the mixing parameter is below $1/85$.

The exact stationary strength, fixed central cut, positive support width, and all strict real-phase conditions are retained. Finite positive rational approximation preserves the complete direct-phase inequalities and a nearby independent strength box. The accepted HMR two-channel and three-strength construction covers the low-primary interval, endpoint layers and entire unbounded high-primary region, with the full vacuum combination and fixed-charge swapping. Retaining the published positive-kernel premise gives

$$
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu\left(\frac{89718}{100000}\right)
=.11631551898674606755499\ldots<.11631552.
$$

No angular grid, shape quadrature, parameter scan or older certificate execution was used. The construction is feasible, not proved optimal.

## 2026-10-21: twenty-fourth-batch continuation

The current bracket is

$$
\boxed{\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<.11631552.}
$$

The upper endpoint improves by $.00000136$ at the stated precision. The lower endpoint, matching-sequence requirement and integral-versus-real comparison remain unresolved.

The new actual coupled denominator potential supplies a concrete input to the signed radial problem, and its improved endpoint rate transfers to the modified source and growing collar family. The most direct remaining lower-side questions are the entire paired wave, the complementary collar contraction and the signed physical sample covariance. The diagonal sample norm and the present arbitrary-input reference bridge now have explicit quantitative obstructions. The annulus route must use more than two radial moments or a narrow scalar donor, while the capacity route must pay for signed scalar compensation.

Root read each new derivation once for integration and reused the workers' targeted checks. The primary calculation's ambiguous folded-angle notation was corrected before its final integration; its record and producer were unchanged. The root added only the coupled-potential corollary for the modified module and the integrated summaries. Missing new-file delimiter, duplicate-tag, local-link and whitespace checks were supplied for the module, scalar obstruction, convex bridge and three shifted-sampling notes; the summary additions received a local-link check. No independent proof review or old certificate replay was commissioned. The new deductions await separate independent review.

## 2026-10-21: scalar multiplicity and full-spin derivative

The [large-multiplicity theorem](large-multiplicity-derivative.md) closes the possible derivative cancellation for the modified source. A bounded zero-count discrepancy gives a constant-prefactor comparison of the window product, and the common Legendre $n^{-1/2}$ prefactor cancels in the scalar residual ratio. The increasing endpoint phase then sharpens the selected integer multiplicity to

$$
M\asymp a^{-1}e^{4\pi\sqrt\kappa a}.
$$

The exact leading MWK density occupies order $\sqrt a$ comparable spin rows. The radial derivative residual has the same sign and weight on all of them, so the scalar atom is only $O(a^{-1/2})$ of the full positive derivative source. Physical intervals of lengths between one and two control the signed MWK remainder without discarding spin-edge singularities. The exact modified-source derivative rate is therefore $R_{\rm act}$, with $7.51716<R_{\rm act}<7.519653$. The existing growing-span upper estimates remain valid; no full inverse conclusion follows.

## 2026-10-21: negative cost of a modular mean

The [signed mean theorem](signed-mean-cost.md) uses the exact fundamental-domain width near $y=\sqrt3/2$ to force thermal variation of a homogeneous gap-$g$ measure with modular integral $I$. An actual radial crossing kernel, positive on the whole support, forces a fixed fraction of that variation into its negative part. Integrating the response envelope over all integer spin rows, including their singular edges, gives

$$
B_g^-\ge C_*|I|g^{3/2}e^{\pi\sqrt3 g}
\qquad(g\ge1),
$$

with an explicit universal constant. The complete scalar correction has $I=\pi/(3\sqrt2)$, so even its one-sided full response norm must grow exponentially in $g$. The previous scalar-only lower bound was exponential in $\sqrt g$ and did not reveal this cost. A Cardy reserve can itself be exponentially large; its ability to pay remains open.

The same note identifies a normalization issue in the capacity route. Adding $tH_g$ to the positive representation and $t$ to its scalar coefficient leaves the actual candidate and reserve unchanged. Raw $c/r$ therefore has no bound over all representations. An invariant deficit estimate, normalized selection, or separately constructed mean-zero correction is required.

## 2026-10-21: actual input centroid capacity

The [input-centroid note](input-centroid-capacity.md) proves a canonical obstruction to an assumed exponential mesh. A compact lexicographic degree-$k$ unit-weight selector has at most $k+2$ distinct nodes. The accepted construction therefore gives actual canonical integral endpoints with only $O(a+L)$ distinct energies in each fixed-row unit band. Planting one different atom through the accepted moment reserve and taking an irrational convex mixture produces a genuinely nonintegral canonical input with the same sparse support and a nonzero Jensen collapse source. Its actual centroids have polynomial holes.

The result does not disprove a weighted observation frame. Multiplicity remains large, and the precise Peano lower bound across an input gap $(u,v)$ is $\tfrac12r(1-r)(v-u)^2$, retaining the fractional cumulative mass $r$. The note derives a larger full-angular analytic radius in the interior, of order $\min\{\rho,\sqrt{a\rho}\}$, and states explicit local polynomial Gram inequalities with a summable Taylor-error condition that suffice for the actual derivative frame. Those inequalities, the actual source cost and nonlinear correction remain the missing universal-input estimates.

## 2026-10-21: signed scalar spectral window

The [signed Mellin calculation](scalar-signed-mellin.md) retains the actual cut-cancelling multiplicity and every exterior sample. Complex-power interpolation gives the exact signed Mellin sum as a compact-source moment plus a negative-axis branch integral. The Legendre remainder is a positive Laplace transform, so its complex modulus is bounded by the residual at the real part of the argument. Contour rotation then controls the entire branch integral without growing-order moment estimates.

For the actual sample measure, the safe rates are $6.65$ on $|r|\le a$ and $7.412$ on $|r|\le1.9a$, uniformly for Mellin real parts in $[0,1/2]$. The [normalized Eisenstein feature](low-eisenstein-sampling.md) is $E^{-ir}+K(r)E^{ir}$ with $|K(r)|=1$, retaining the full scalar rank correction. The actual inverse norm of the source truncated to either spectral window obeys the same rate. The latter window leaves margin greater than $.1278$ below the cap and uses all sample cross terms.

The untruncated atomic Mellin transform has positive mean-square size. A global unweighted spectral $L^2$ bound is therefore unavailable; the physical high-frequency tail needs an estimate in the actual band dual norm. Nonscalar sample rows are another unresolved contribution.

## 2026-10-21: modified source radial interval

The [modified radial note](modified-radial-contour.md) transfers the existing absolute contour estimate to the fixed large-multiplicity source, with its actual dual-column transport and finite denominator augmentation. It proves uniform individual-window rate at most $7.536$ on $[.28,.3006]$. The projection surplus increases by at least $71$, so the old contour tail remains integrable; the Cardy-size atom fits its absolute endpoint envelope.

The same note retains a complete Taylor remainder to prove rate at most $7.519654$ on $[\beta-\delta,\beta]$, with the explicit fixed $\delta=e^{-13000}/(320000\pi)>0$. The endpoint energy normalization is uniform by combining the existing fixed-compact and shrinking-neighborhood estimates. These are single-window results, not bounds for arbitrary combinations or the full inverse. The finite Schur exploration obtained no new source contraction and produced no redundant note.

## 2026-10-21: exact integer-spin angular constraint

The [angular moment note](angular-window-moment.md) separates the entire Hankel transform on a real interval where the compact window vanishes, then applies Fourier uniqueness. At the Fourier endpoint the integer-spin phase equals one. Exact cancellation of every tilted window therefore forces zero ordinary mass, zero parabolic-depth moment, and an explicit quadratic-depth/spin moment.

For a nonzero actual scalar deficit on $(.15a,.18a)$, an angular donor at energy $.36a/1.36$ with spins up to $.1501853a$, and an upper positive scalar cell at $.30a$, the first two moments bound the donor and addition masses by the deficit mass. The zero-tilt window then has strict action gap $.68733682\ldots$, excluding exact continuum cancellation by this entire three-region class. No lower rate for the deficit is required. The theorem assumes compact support separated from the physical spin edge and exact cancellation; no stability estimate converts it into an inverse-energy lower bound. The full exterior and remote-anchor terms remain in the completion identity.

## 2026-10-21: common angular capacity

The [common angular reservoir](common-angular-reservoir.md) supplies one positive donor profile on a fixed energy slice whose moving spin saddle matches every relevant fixed cold tilt at leading exponential order. The reverse triangle inequality for two-dimensional Minkowski proper time proves the simultaneous action identity. The actual integer-row realization fits the known initializer's canonical reservoir with uniform margin at least $.44853540198$ for canonical scalar demand.

For the worst known initializer-deficit envelope, the same profile retains margin $.09626411237-\eta$ and largest donor mass rate $6.34686241065+\eta$, below the inverse cap. Its Gaussian central limit matches the actual microscopic tilted windows with relative error $O(a^{-1})$; an exact zero-tilt normalization retains the Bessel prefactors and bounded energy profile. This does not reach the required relative exponential accuracy, whose canonical zero-tilt exponent is $.78229271562\ldots$. The exact angular moment obstruction remains compatible with these leading approximations.

## 2026-10-21: actual failure of the Padé compensator

The [turning coefficient](radial-turning-coefficient.md) now proves that the first unreproduced radial Taylor coefficient has a large complete-source exponent. Interlacing of actual Padé denominator zeros with actual spectral nodes gives uniform logarithmic integrability at the spectral edge. The edge potential extends there, and the edge Padé error has rate zero. The leading endpoint injection therefore retains only the edge transfer gain, approximately half of the source-side Padé-square gain.

At order $K+2$, its complete coefficient has exact rate

$$
R_{\rm jet}
=R_0-J_{\rm edge}-.0001\log(\beta-\kappa)>7.8849.
$$

The target-square contribution is smaller by at least $.71$ in exponent. The remaining polynomial and source-side Padé terms have rates below $7.522$. The endpoint source prefactor is determined by full-spin concentration, and its normalized logarithmic derivative tends to zero. The modified large atom is $O(a^{-1/2})$ of that leading integral. Fixed augmentation preserves the first pole and the orthogonality budget, so the same exact coefficient rate holds for both current sources.

The [real-window theorem](radial-window-obstruction.md) uses an analytic Taylor truncation of degree $\lceil a\rceil$ with remainder rate below $4.46$. An endpoint Markov inequality bounds the coefficient by the polynomial's complete real-interval norm with exponent loss below $.003424$. Conversion to the actual window energy costs less than $.000013$, and the actual-source replacement error stays below $6.869$. Therefore, for both the original unit-atom module and the present large-integer-atom modification,

$$
\liminf_{a\to\infty}\frac1a\log
\sup_{\beta-10^{-6}\le\gamma\le\beta}
\frac{|\langle G_{\gamma,a},h_a\rangle|}
{\sqrt{Q_{\beta a}(G_{\gamma,a})}}
>7.88>7.53982236861\ldots .
$$

This is an actual inverse-norm obstruction, retaining the complete signed source and every Taylor cancellation. The maximizing scale can depend on charge. It rejects these compensators from the required full estimate, while preserving their earlier derivative, angular-span and extremely small fixed-neighborhood upper bounds. It does not reject optimization over other compensators, improve a universal gap bound, or alter the established integral lower construction.

## 2026-10-21: full modular radial price

The [interior sweep](radial-balayage-interface.md) preserves mass, complete stationary reward and every outer primary angular increment. Its inner-circle change is an explicit Green-kernel difference with no fixed favorable sign. The [exterior sweep](exterior-balayage.md) preserves all inner angular phases; its inward approximation gains the exact stationary jump $2\pi g(0)$. It retains an outer Green defect, and a central cut must be ordered after the radial choice to preserve the jump.

The [full modular adjoint](full-modular-adjoint.md) gives a stronger necessary condition without asserting a favorable primal radial sweep. For $t\le1/20000$ and $.30\le m\le.32$, its exact analytic contraction is below $1/140$. The resulting positive price lies between $24/25$ and $26/25$ of the ideal price. A global cap proves interior pricing, and an exact modular inversion with a positive infinite-series estimate covers every nonreal root in $|w|\le1/2000$.

The complete odd-theta background is retained in $c(t,m)$, yielding

$$
\kappa b+[\kappa-M(t,m)-48c(t,m)]N\le2c(t,m).
$$

The boundary Poisson contribution is integrated before its limit. A conditional exact primal-dual identity is also recorded. The mass-coefficient equation and a matching complete-background, all-radius feasible primal remain unproved; no numerical solve, parameter scan or certificate execution was performed. The physical upper bound stays $.11631552$.

## 2026-10-21: twenty-fifth-batch continuation

The physical bracket remains

$$
\boxed{\frac{1.142351}{12}\le\gamma_{\mathbb Z}
\le\gamma_{\mathbb R}<.11631552.}
$$

The principal change in direction is the actual failure of the current Padé source, including its scalar-cut modification. Improving the estimate for that same source cannot close the desired inverse cap. A successor must suppress the spectral-edge turning injection, match the full dangerous response family by another mechanism, or optimize a different finite initialization.

Other useful interfaces survive: the growing scalar Eisenstein window has a strict complete-form bound; the modular angular adjoint covers a full root disk; actual centroid capacity is reduced to weighted moment matrices; and the common angular reservoir has ample leading capacity but lacks exponential matching. Signed mean and exact angular-moment theorems identify costs that a new repair must retain.

Root read each new derivation once for integration and reused the workers' minimal checks. Three missing mathematical plus signs in new displays were corrected during integration, without changing their intended formulas or constants. Root added the full-spin multiplicity theorem, successor status links, and the integrated result and log. New-note format and local-link checks were used; no independent proof review or old certificate replay was commissioned. The new analytic deductions await separate independent review.

## 2026-10-21: location of the Padé failure

The [collar obstruction](pade-collar-obstruction.md) propagates the actual radial lower bound through the already established operator identities. The complete inner norm at $.281a$ has rate below $7.531$, so the screened outer collar retains lower rate at least $7.8814$. The relative finite Schur error has rate below $6.919$, hence its actual finite contraction has square-root lower rate at least $7.8814$, or squared rate at least $15.7628$.

The full source Hilbert norm has upper rate $T_*=4\pi\sqrt{.28}$. At spectral threshold $e^{-2.46a}$, the complementary inverse norm has rate at most $T_*+1.23=7.8794983\ldots$, strictly smaller than the obstruction. The finite $O(a^2)$-dimensional block below that threshold therefore retains the failure. A source-coupled actual eigenvector has eigenvalue rate at most $-2(7.8814-T_*)<-2.4638$. Energy-orthogonal projection also places a large component outside the controlled angular span.

These are statements about the complete operator and the actual source, not test-class counterexamples. A successful deformation must cancel a response of rate at least $7.8814$ in the inverse metric; this does not imply a comparable ordinary mass or pointwise reserve cost. The exact collar and finite-matrix formulations remain useful coordinates for a new compensator.

## 2026-10-21: degree retuning obstruction

The [actual transport tradeoff](transport-degree-tradeoff.md) derives a necessary target-box inequality from a positive, atom-free spin-one endpoint integral. Root location first places every admitted linear Padé degree inside the coupled-potential range. The actual coupled law then gives $\lambda+2\rho<.232$. Compatibility with the derivative cap additionally requires $\lambda>.220$ and $\rho<.005093$.

The [radial degree theorem](radial-degree-obstruction.md) excludes that entire remaining range, including sublinear turning multiplicity. The complete first unreproduced coefficient has rate greater than $7.875$; the endpoint polynomial estimate loses less than $.157$, while the actual-column replacement stays below $6.91$. Both the original and modified source have a real-interval lower rate greater than $7.71$, above the cap. All fixed linear degree retunings retaining the actual box and exact orthogonality budget therefore fail. A successor needs a different denominator or projection mechanism, source modification, or geometry.

## 2026-10-21: complete theta matching

The [complete contact theorem](complete-theta-contact.md) constructs a strictly positive measure for the full odd theta product through a Fredholm equation with norm below $1/180$. Its weighted line curvature exceeds $49A/50$, proving the entire reference-circle obstacle. The [calibration theorem](full-modular-calibration.md) proves the exact reciprocity derivative $c'=-M'n$, the strict monotonicity $(\kappa-M-48c)'>1$, and a unique mass-canceling $m_*\in(.305,.315)$ throughout the specified $(t,\kappa)$ rectangle. Thus the limiting contact primal and the continuous root-disk dual have the same primary threshold.

Root's [complete radial comparison](complete-theta-radius.md) closes the remaining radius gap for that limiting measure. The alternating higher odd-factor cut charges have a strictly positive sum; Green's formula yields an exact complete-background Poisson inequality. Every factor increases with radius. The complete root-map third moment gives outer cost below $1/60$, and an odd Fourier divisor-sum inequality covers the reflected contour. The strict primary threshold therefore holds throughout $0<r\le1/128$. No old producer was rerun; the new coarse bounds use exact rational arithmetic.

This does not yet give a new physical exclusion. The positive central cut and inward displacement must preserve the integrated stationary reward and strict damping, and the vacuum and real-phase conditions must hold at the matched threshold. Its scalar value has not been evaluated. The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631552$.

## 2026-10-21: twenty-sixth-batch pause

Owner requested continued work until the weekly quota reached about one percent, followed by finishing the current natural batch, pausing the goal and checking all subagents. The quota reached one percent while this batch was being integrated. No further branch was opened.

All four worker derivations were read once for integration, and their existing minimal checks were reused. Root added the collar localization and complete radial comparison, updated the result and continuation state, and checked only new formatting and links. The analytic deductions remain pending independent review. This batch closes with the two active research parents and their helpers finished; the remaining team is completed or interrupted, with no active computation reported.

The most direct continuation on the upper side is the complete contact measure's physical transfer and scalar threshold. On the constructive side, the now-excluded two-degree Padé family should be replaced rather than estimated again. The actual small-spectral block and signed sample covariance give precise coordinates for designing its replacement; the input-centroid capacity and flexible angular-reservoir routes remain distinct alternatives.

## 2026-10-22: complete theta physical realization

Owner resumed the goal after the preceding quota pause. The entry was reread in full, and all seven research directions continued in one new batch.

The [complete theta physical theorem](complete-theta-physical.md) closes the physical-transfer gap of the preceding contact construction. The full Fredholm problem is solved at the displaced radius itself, so inward displacement has no separate primary penalty. The [cut calculation](complete-theta-displacement.md) retains the exact integrated stationary Poisson reward, with error uniform as the root circle approaches contact. The [vacuum calculation](complete-theta-vacuum.md) keeps every odd theta factor, the total seam jump, the complete modular root map and the vacuum null combination.

One fixed new instance, with $v=897187/10^6$, $m=7789/25000$, $\rho=1-10^{-8}$ and cut $10^{-24}$, passed all fifteen directed certificate conditions. The complete primary budget is below $1.999539366081$, the vacuum angular cost is below $1.660083547983$, and the infinite density error is below $2.157871\times10^{-13}$. Its [producer](complete-theta-physical-scalar.py) and [record](complete-theta-physical-scalar.json) are retained. No parameter scan, shape quadrature, angular grid or old certificate execution was used. Finite positive approximation, a nearby independent strength box, all primary ranges and fixed-charge swapping give

$$
\boxed{\frac{1.142351}{12}\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le .11631456918089351213084\ldots<.11631457.}
$$

Root's [contact variation](complete-contact-variation.md) proves exact differentiation of the complete equilibrium, including the moving support. Its contact capacity has derivative $-2qn'/(1-48n)^2$, with $n'>0$, and quadratic loss away from the unique calibrated arc. Root's [global shape adjoint](global-shape-adjoint.md) removes the earlier root-disk restriction: Rouché's theorem sends every sufficiently large complex shape to that disk, while the remaining compact shape region has a direct positive pricing surplus. The full primary dual therefore covers every nonreal shape in the stated mixture class and localizes near-saturating mass near the contact arc. This does not prove optimality over every physical functional or supply a matching spectral sequence.

## 2026-10-22: full-box spectral capacity

The [spectral initialization theorem](box-spectral-initialization.md) replaces the failed fixed-source estimate by synthesis in the entire compensation box. The actual finite eigenvector identity removes all small-eigenvalue denominators from the matching constraints. For the weighted target Gram $G$ and source vector $\mathbf t$, its Riesz cost $\mathcal K=\mathbf t^{\mathsf T}G^\dagger\mathbf t$ gives the least required box amplitude up to polynomial factors. A negative cost exponent would give complete inverse root-energy rate at most $7.149498306$, including the relative continuum error and integer multiplicity rounding. No estimate of that exponent is claimed.

The same note gives an exact finite convex source optimization and its whole-box dual. Every optimal finite moment vector has a realization by at most $3.78a^2+O(a)$ switches, avoiding a grid that must resolve tiny eigenvalues. With the uniform inner and relative collar estimates, a strict finite cap is equivalent to a strict continuum cap for this box.

The [weighted polynomial theorem](weighted-box-capacity.md) determines the related ordinary module $q_\beta p$ completely at the exponential level. Its threshold is $\lambda_*=.213700864123925\ldots$: smaller fixed degree rates have an exponentially small box realization on all source rows; larger rates have an explicit spin-one polynomial separator. A single 65-digit interval calculation with a binomial-series tail gives $.213700864123925<\lambda_*<.213700864123927$. Its [source](weighted-box-capacity-check.py) was preserved without rerunning it. The equality case and the connection to the actual dangerous spectral subspace remain open.

## 2026-10-22: complete finite spectral window

The [complete sampling theorem](complete-spectral-window.md) proves actual truncated inverse norm at most $e^{7.487a}$ on the spectral window $|r|,r_\ell\le2.4a$ for the new shifted raw transport. Every source spin, scalar scattering term, Eisenstein component and cusp component is retained. The imaginary-axis canonical product absorbs the growing interpolation factors and allows the exact quarter-turn rate $\pi|r|/2$. The [nonzero-spin argument](nonscalar-spectral-sampling.md) controls the physical branch cut and obtains polynomial coefficient bounds from positivity of the full energy, without importing unbounded cusp estimates.

The [atomic scattering calculation](scattering-atomic-tail.md) proves that the full scalar scattering combination still has positive Gaussian mean square at each fixed charge. Its cross term tends to zero; a positive Sobolev weight restores integrability only by requiring a band-test norm not controlled by the physical energy. The full high-frequency physical dual tail remains the missing estimate. This result neither invokes the previously excluded actual-window source nor claims that the shifted raw source has small full inverse energy.

## 2026-10-22: actual variance transport and signed packet

The [variance transport](block-variance-transport.md) uses actual ordered input cells to preserve moments through degree two with arbitrarily small downward motion. Fixed-row Cardy growth permits each finite block to be extended until that motion is below the chosen tolerance; purity and thermal convergence survive. Its exact all-angular remainder is third order. Shrinking the downward tolerance returns the original centroid defect on every fixed physical test, so this preprocessing does not solve modular integerization. A fractional-outlier block in an actual canonical input also gives a sharp obstruction to universal third-moment matching, even with unrestricted node support.

The [eta packet](eta-packet-correction.md) gives an explicit homogeneous signed correction with zero mean, zero threshold and one unit of positive scalar mass on a narrow initial interval. Compact smoothing converts the high-order distributions from odd eta powers into ordinary measures, and every derivative and fold is controlled in the full reference measure. At $T=1/4$ and gap ratio $.01$, its normalized all-spin response is exponentially below the canonical reference by margin $.135984884944$. An actual edge-positive reserve is still required to pay its negative part, and the packet does not repair an arbitrary capacity-selected deficit. The construction supplies a concrete signed perturbation without a band inverse.

## 2026-10-22: edge-deflated candidate

The [edge Hermite theorem](edge-hermite-pade.md) supplies two actual discrete interpolation mechanisms. Fixed-type interpolation removes the endpoint term but leaves its target Cauchy square. Taylor deflation instead preserves the full target conditions for $(p-p_0)^{-H}d\mu_a$ and removes both extra turning terms through order $K+H+1$, with explicit enlarged projection budget. Its first remaining injection is recorded exactly.

The [new candidate](edge-deflated-budget.md) chooses $(\lambda,\rho,\eta)=(.223,.0001,.001)$. Its actual box has margin greater than $.0048$ and its complete derivative rate is below $7.538542$. A captured-node trial polynomial controls the transformed measure without importing the old coupled zero distribution; its mass itself has logarithm $2H\log a+O(H)$ and concentrates at the first actual node.

Root requested evaluation of the first postponed complete coefficient before accepting a continuation based only on those local gains. A regular-denominator comparison for the original discrete norm, followed by endpoint and exterior polynomial evaluation, gives a lower bound for the actual product $e_H(p_0)|Q(p_0)/Q(-p_0)|$. The first postponed coefficient consequently has lower rate greater than $7.7102$; the complete real-window supremum has lower rate greater than $7.67$, above the cap. The entire wave, full signed MWK source, chosen large atom, low block and physical replacement error are all retained. This excludes the concrete candidate, not every Hermite density or modified transport.

## 2026-10-22: continuous repair and complete lattice remainder

The [continuous-spin construction](continuous-window-repair.md) matches both actual tilted-window components through one common fourth-order hyperbolic operator. Its retarded adjoint and a depth cutoff produce an ordinary signed donor density. At depth ratio $.7$, the whole density budget is below the least canonical reserve by $.010242952037$ in exponent, even for the worst known initializer envelope before a sufficiently small fixed anchor loss. This settles a genuine two-component issue before integer sampling.

The [positive-profile alias theorem](integer-spin-alias.md) proves a donor-side first-alias cost and its best depth split. Positive smoothing preserves a lower bound for that donor contribution. During integration, the parent and root retained the aliases of the smoothed positive source as well and restricted every claimed lower obstruction to its actual scope. The [complete transform](integer-window-transform.md) gives the exact two-channel lattice conditions and the complete Poisson remainder. Its example has donor upper bound $7.506271$ but source-side current majorant $7.902115085$, so the full estimate remains open; the latter number is not a lower bound for the signed error.

An exact radial cosine operator realizes an integer-row transfer in the first channel, leaving a commutator in the second. It provides another route to lattice realization without quadrature. Neither this transfer nor exact continuous window matching yet bounds the actual full inverse energy or supplies a modular spectrum.

## 2026-10-22: twenty-seventh-batch continuation

The new physical bracket is $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631457$. The sharp constant, a matching extremal sequence and equality of the integral and real slopes remain undetermined. The goal remains active after this natural batch.

Each new derivation was read once for integration, and the workers' minimal checks were reused. Root supplied the contact variation and global shape price, corrected two local mathematical-delimiter or multiplication-spacing typos, added successor links and updated the result and log. New formatting and local links were checked. No independent proof review, old certificate replay or archived search was commissioned. All seven parent branches and their helpers finished this batch; the analytic deductions remain pending independent review.

The most concrete lower-bound continuation is the actual full-box spectral Gram cost or the high-frequency physical dual of the distinct shifted raw source. A direct complete-window test should accompany any new source before local approximation gains are treated as evidence for a full inverse cap. The continuous repair's integer-row two-channel operator, actual-input movement capacity and the new mean-zero scalar packet remain separate alternatives. On the upper side, the complete primary shape problem is now matched at fixed parameters; the full scalar threshold and functionals outside that shape-mixture class are the next distinct questions.

## 2026-10-22: complete method threshold

The [scalar threshold theorem](complete-theta-threshold.md) establishes the unique threshold of the complete shape-mixture method, with
$ .1163142947920<\mu_*<.1163143057243 $. The [nome derivative](complete-theta-nome-variation.md) proves strict monotonicity and continuation of exclusion through every larger vacuum parameter. The [uniform physical limit](complete-theta-limit-transfer.md) approaches the threshold with strict complete vacuum and real-phase margins. Thus the physical bracket improves to

$$
\boxed{1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431.}
$$

The interval for $\mu_*$ is a method optimum, not a spectral lower bound. Root's [polynomial price](polynomial-modular-price.md) extends the obstruction to real roots and arbitrary real polynomials in $j$, without a charge-uniform degree bound, under the same phase and stationary hypotheses. It includes holomorphic modular scalar multipliers with finite cusp pole order and the stated univariate sum-of-squares representations.

The [directed record](complete-theta-threshold-scalar.json) has nine passing conditions. There were two invocations: the first encoded the intended decimal $.89719$ with an incorrect denominator and stopped without a certificate; its [source and error record](complete-theta-threshold-input-error.json) are preserved. The corrected [producer](complete-theta-threshold-scalar.py) evaluated the original fixed center once. The arc, derivative cover and truncation design did not change. No parameter scan or old certificate was executed.

## 2026-10-22: exact integer-row repair

The [integer window repair](integer-window-repair.md) removes the preceding lattice-design gap. Half-integer Bessel formulas give the exact two-channel annihilator $K^{98}R^{65}$. Its causal inverse is an explicit locally finite measure array; its fixed convolution order costs only a polynomial times $e^{4\pi\,\mathrm{distance}}$. A depth cutoff fills the actual bounded scalar deficit without smoothing or padding below its finite gap, and leaves an ordinary signed donor on the known reserve slab. Its exponent margin is $.010242952037$, with the protected scalar atom unchanged.

The [finite radial extension](finite-radial-window-jet.md) uses $K^{98+3\ell}R^{65+2\ell}$ for every prescribed fixed jet order. The same exponent survives. The complete inverse and remote threshold anchor realize the band response, but the useful inverse-energy rate, exterior positivity and other spinning deficits remain open. Neither note constructs an integral atomic spectrum or proves a growing-order budget.

## 2026-10-22: specified source and remote spectral reduction

The [specified shifted source](specified-shifted-source.md) fixes every optional row factor. Its [tilted contour estimate](tilted-spectral-shell.md) controls all scalar, spinning, Eisenstein and cusp components through $3a$ by $e^{7.479a}$. The [growing sample moment](growing-sample-moment.md) supplies a $10^{-5}a$-order absolute moment bounded by $e^{8.323a}$. The [remote heat theorem](remote-heat-tail.md) retains both the induced response and exterior atomic leakage and makes a sufficiently remote smooth high-frequency tail arbitrarily small in the actual inverse metric. A further filtered-tail estimate reduces the remaining source to an explicit finite weighted interval $(3a,Ca]$, with error at most $3e^{-Aa}$ for any prescribed $A>0$ and suitable fixed $C$.

The separate [radial decomposition](shifted-radial-residual.md) and [complete source identity](shifted-window-source.md) prevent importing the old Padé failure into this candidate. Its zeroth window already has a translated-product residual and target-weight mismatch. Two positive origin-pole components survive the full-spin first variation with rate above $7.5596$, but the other terms and finite physical shifts remain uncontrolled. The actual-to-raw error is below $6.68$. No complete upper or lower bound for this candidate is claimed.

## 2026-10-22: input capacity and delayed signed response

The [thermal velocity theorem](thermal-velocity-capacity.md) distributes polynomial velocities over actual unit nodes. One thermal frame controls both the source and nonlinear curvature, giving a universal linear moment order independent of the input gap ratio, while preserving the gap and moving nodes by at most $e^{-6a-2\pi g}$. Any prescribed sublinear order also admits a shrinking relative thermal band. These are finite-order statements at each charge.

The [Jacobi estimate](jacobi-packet-budget.md) improves the original normalized eta packet into the useful gap range, but its forced near-gap spin-one negative packet limits amplification. The [delayed response](delayed-eta-response.md) cancels a Fourier prefix, makes a macroscopic scalar prefix positive, and subtracts a narrower boost of the same form to cancel the mean. Root supplied the shaped-radius strengthening of its support condition. At gap ratio $.15$, all negative response can be placed beyond shaped radius $.175A$. Its complete normalized cost has no $A\log A$ loss, but affordable amplification and coverage up to the starting gap remain unproved.

## 2026-10-22: physical-box diagnostic and elliptic constraint

The [fixed-charge experiment](scalar-box-probe.md), retained in [source form](scalar-box-probe.py), tests an actual ten-dimensional scalar space at $a=16$. It removes continued arithmetic constants by exact constraints and bounds the complete omitted MWK tail. A continuous piecewise target density has numerical projected log-size $5.51773$, and the zero compensator has $5.88960$. Neither produces separating evidence in this space. No interval eigensystem or quadrature certificate, full-operator conclusion or asymptotic extrapolation is claimed. The [growing-order Bessel theorem](bessel-order-multiplier.md) separately shows that the natural domain repair restores box capacity and loses the old polynomial separator.

A fresh discovery branch supplied the [elliptic parity balance](elliptic-parity-imbalance.md) and [Laguerre moment system](elliptic-laguerre-constraint.md). The exact forbidden elliptic jets, at all orders, are equivalent to modularity. Through degree $a$, truncation at $E=16a$ has raw absolute tail smaller than $e^{-6.16a}$ up to its explicit prefactor. The resulting positive row-moment relaxation is distinguished from actual integer-node feasibility; neither has been decided at a new gap.

## 2026-10-22: twenty-eighth-batch continuation

All eight research branches and their helpers completed this batch. New derivations and valid calculation sources were read once for integration, with worker checks reused. Root added the polynomial price and support observation, corrected local TeX-spacing errors, and integrated the result and log. Only new or edited formatting and links were checked; no independent proof review or old producer replay was commissioned. The new analytic deductions await independent review.

The goal remains active. The most direct construction tasks are the exact integer-row repair's full inverse energy, the specified sample source's finite weighted middle interval, and affordable cost for the delayed signed response. The complete theta method is now optimized within its stated class; further substantial upper progress requires a different functional class. The sharp spectral constant and a matching sequence remain unresolved.

## 2026-10-22: actual causal energy criterion

The [causal energy theorem](causal-deficit-energy.md) removes an operator uncertainty from the exact integer-row repair. For every fixed radial-jet order, a strict full inverse cap is equivalent to a strict cap for the actual positive deficit moment $\mathcal M_a=\int e^{4\pi\sqrt{C(C-E)}}\,d\mu_a$. The [sourcewise comparison](causal-window-comparison.md) retains every causal translation atom and donor row. Propagation and inverse-column weights cancel in the upper estimate; any fixed smaller genuine window sees the positive source more strongly than its deeper donor, providing the lower estimate. The fixed coefficient $q>4\pi$ is retained before taking the asymptotic limit.

The complete threshold anchor is exactly orthogonal in energy to the band inverse. The original initializer's Hilbert part has a smaller rate and cannot cancel a contribution at the larger cap; its raw protected atom remains separate. The [local mass formulation](scalar-deficit-rate.md) identifies the actual sign-resolved estimate still needed. At $E=.15a$, the deficit mass rate must be below $4.08464169555$. The current $5.21920570078$ error envelope is an upper bound, not evidence that this condition fails.

The [linear-order extension](linear-radial-window-jet.md) goes beyond the fixed-order comparison. Exact Green coefficients, their factorial entropy, the growing operator norm, and the enlarged donor slab prove reserve feasibility for $\ell=\lfloor\rho a\rfloor$, $0<\rho\le10^{-4}$, with margin greater than $.00320105-\eta$. The true $\gamma=.35$ window still has source-donor action gap greater than $.01198$ in that interval. Its lower energy bound is conditional on the actual deficit mass; the endpoint-moment equivalence is not extrapolated uniformly to linear order.

## 2026-10-22: normalized delayed-response obstruction

The [delayed eta normalization](delayed-eta-normalization.md) identifies an actual negative-packet obstruction throughout the preceding family’s certified starting-gap interval. Root suggested testing the whole allowed interval rather than only the illustrative start $.149A$. The first surviving Faber coefficient is positive, the next is negative, and the full angular derivative has a positive termwise comparison with the scalar profile. A Jacobi-root product then quantifies the growth from the endpoint normalization interval to the isolated negative row.

For width $1/4$, window degree $4d+2$, and the minimal cancellation prefix, the normalized negative mass has rate at least $5.22911625412$ where the actual canonical-order reservoir has rate $5.36308620791$. Thus the largest affordable input amplification rate is at most $.13396995380$. This prevents using this family to pay the known deficit envelope or add a canonical-order scalar floor. It does not assert that the actual deficit attains its upper envelope, or exclude different window degrees, widths, prefixes or combinations.

## 2026-10-22: finite elliptic feasibility and thermal cost

The [finite elliptic realization](finite-elliptic-integral-realization.md) proves exact positive-integer feasibility for any finite forbidden ST jet set at any charge and any prescribed gap, with an optional protected unit atom. A finite positive zero circuit and a derivative-spanning set of energy nodes absorb integer rounding exactly. Its unbounded thermal mass explicitly prevents a modular compactness conclusion. The same note gives a finite-band pure-holomorphic sign obstruction and the exact minimal degree $2\lfloor R\rfloor$ in a sufficiently thin mixed-jet positivity band.

A targeted follow-up evaluates the [single-order thermal cost](elliptic-single-order-cost.md) for the pair $(n,0),(0,n)$ with $n$ proportional to $a$. The complete vacuum source and explicit positive-integer two-row realizations give matching cost exponents. For every shifted gap ratio at most $1/2$, optimizing the order yields $b/2+b^2/(2s)$, at least $\pi/\sqrt3$ below the universal hot-thermal cap. This concrete witness family therefore cannot exclude the current gap range; it does not decide mixed jets or different-order combinations.

The [elliptic turning-band estimate](elliptic-turning-band.md) also gives a quantitative construction interface: on a band near $E=2N/b$, lower degrees through $N-\sqrt N$ and their energy derivatives are superpolynomially small, while all degrees through $N$ have polynomial upper bounds. The actual new-block lower frame remains a separate requirement.

## 2026-10-22: Hermitian multiplier price

Root’s [Hermitian modular price](hermitian-modular-price.md) represents the logarithm of $\sum_\ell|p_\ell(j)|^2$ as the potential of a positive shape measure with exact degree mass. Its continuous part is the projective-curvature density; common polynomial zeros give its atoms. A local absolute-integrability bound handles the quadratic angular price pole. This proves the same calibrated obstruction for this nonholomorphic class, positive Gram determinants, and their positive products, without uniform degree or rank assumptions along a charge sequence.

The exact surplus decomposition gives a strictly positive extra cost for a nonconstant projective polynomial map and an explicit coefficient lower bound on that cost. General positive functions with signed logarithmic curvature and different kernel laws remain outside the theorem. No numerical calculation or earlier certificate is executed for this result.

## 2026-10-22: meromorphic capacity and its residue ledger

The [inverse-factor variation](meromorphic-capacity-variation.md) gives exact capacity $2c+\varepsilon s(A)>2c$ at the reference circle. Its signed analytic contact response is absorbed into a positive numerator, and the obstacle inequality includes the soft edge. Inward displacement, a sufficiently small central cut and finite positive rational approximation preserve a strict one-circle gain. The balanced rational multiplier is admissible on the original defining paths and retains fixed-charge swapping.

The [meromorphic kernel theorem](meromorphic-kernel-residue.md) records every oriented residue and the crossed term introduced by a legal evaluation correction. It proves a genuine large-charge negative primary window for a sufficiently near-cusp inverse pair without numerator roots, using the whole real contribution and a dominant growing-order residue saddle. This does not exclude the compact inverse shapes in the contact variation or a designed corrected family. No improved physical upper bound follows.

The same variation note proves exact cancellation of the apparent benefit of $\exp[-\lambda C(\operatorname{Im}j)^2]$: it equals one on the original paths, and its Cauchy–Pompeiu area term restores the unchanged functional. Both new upper notes were read once for integration; only their new formatting and links were checked. No numerical producer, scan or old certificate was executed.

## 2026-10-22: actual root profile and the complete 3.4a window

The [adaptive angle estimate](adaptive-spectral-angle.md) reaches $3.25a$ and identifies a strict obstruction to extending the same root-support absolute envelope to $3.4a$. The [actual two-moment argument](pade-complex-moment.md) reaches $3.3a$. The final [paired root-profile theorem](pade-root-profile.md) uses more of the actual Padé distribution and crosses that envelope limitation: the complete continuous and cusp spectral window through $3.4a$, and its added shell, have inverse norm at most $e^{7.5396a}$.

One new [100-bit Arb calculation](pade-root-profile-certificate.py), preserved with its [output](pade-root-profile-certificate.json), certifies the fixed-angle contour profile below $5.0822$. The 1024 midpoint nodes include an analytic error for the possible derivative switch; 802 dyadic intervals include Lipschitz errors and exact coverage. There are 1603 center evaluations and maximum depth 15. The outward frequency rate is below $7.539496442566$, leaving room for the actual-root $o(a)$ and polynomial costs. The unbounded contour tail and all spin losses are bounded analytically. No old producer or spectral scan was run.

The complete remote heat reduction remains valid, so the unresolved weighted middle interval now begins at $3.4a$. It can still be wide. Neither the full inverse cap nor failure of the candidate is inferred from this finite-window result.

## 2026-10-22: actual capacity in a narrow hot band

The [hot local-capacity theorem](hot-local-capacity.md) proves fixed-width mass on individual integer-spin rows directly from complex-temperature modularity, rather than inferring it from a joint reserve. An explicit sinc minorant yields mass in every width-six window, and separated windows supply a growing polynomial Gram matrix with an explicit exponential condition bound. The matrix persists after cumulative node movements bounded by one.

The distributed thermal velocity repairs fresh local rounding with movements at most $e^{-11\sqrt{aR}}$ and preserves the chosen growing crossing block. A crossing-only inherited-source norm bounded by $e^{-\lambda R+\sqrt{aR}}$ would yield a convergent all-order integerization on disjoint bands. The new result proves the reserve, actual source estimate for fresh cells, and nonlinear movement cost. The inherited higher-jet estimate remains unproved; all-order equality of every original thermal moment is explicitly excluded as the intended target.

## 2026-10-22: complete finite-shift source ledger

The [finite-shift pole reduction](finite-shift-pole-reduction.md) keeps every determinant principal part and the complete turning cut. For each fixed genuine scale jet, its direct Padé and whole target-projection errors have full-spin rates below $7.522$ and $7.39$, respectively. The actual scalar square factor clears its finite poles; its prescribed large atom, scalar-cut rounding, low block and threshold remain in the [complete ledger](finite-shift-source-ledger.md). Bounded physical shifts have a superexponentially small cut, but that estimate is not promoted to the entire physical shift range.

The [translation stability theorem](translated-pade-stability.md) proves the actual finite-charge target-zero law within $O(1/m)$ in Wasserstein distance, with a strong contraction of the coupled balayage map. It bounds positive origin row weights by $Ce^{9.19\delta}$ and controls their full physical spin tail through the actual MWK entropy. This does not settle cancellation against the remaining complex determinant poles.

Two independent gaps are retained: the turning cut at shifts proportional to $a$, and the integrated finite-column separation with a scale-uniform remainder. A Gamma-weighted signed $I/J$ transform cancels the competing exponential factors exactly in a proxy, even when the turning power is retained through a Laguerre factor. The actual Padé shift dependence, finite cut, integer spin and full non-Gaussian source do not yet separate in that way. No candidate failure, full inverse cap or denominator retuning is claimed.

## 2026-10-22: twenty-ninth-batch continuation

The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The batch provides a complete causal energy criterion, a certified larger spectral window, actual hot-band correction capacity, and quantified limitations or extensions of the other concrete methods. It does not determine the sharp constant or supply a matching spectral sequence.

All eight branches and their helpers completed their assigned work. New derivations and the one new certificate producer were read once for integration; worker checks were reused. Root added the Hermitian price, contributed the start-retuning and source-scope observations, corrected two local TeX errors in a new contour note, and updated the result and log. The checks concern new or edited formatting, local links and recorded interval coverage, with no independent proof review or replay of earlier producers. New analytic deductions remain pending independent review.

The goal remains active. The strongest next construction targets are the actual sign-resolved deficit moment, the specified source's weighted middle spectrum or complete spin-and-cut transform, and the inherited crossing innovation in the proved hot-band frame. On the upper side, compact inverse factors with a complete residue comparison are a genuine extension beyond the now-bounded Hermitian polynomial class. These are unresolved mathematical tasks rather than presumed consequences of finite matching.

## 2026-10-22: curved repair and screened canonical deficit

The [curved reservoir](curved-window-reservoir.md) uses a common front of canonical height $.26470588235a$. Its exact proper-time comparison makes the scalar source path the worst action, giving reserve margin $.11848193157$ for every source spin. The [edge-collar extension](curved-window-edge-collar.md) then repairs the actual annular deficit on all integer rows with $E-|J|\ge a^{-L}$, for any fixed $L>0$. The causal delay and final stencil range preserve that collar exactly. Gap, protected atom, vacuum, threshold and both fixed-scale tilted-window channels are retained. The thinner edge region and full inverse cap remain open.

The [screened vacuum formula](screened-vacuum-deficit.md) expresses the specified initializer by four complete vacuum columns and its protected gap column. It retains the direct anchor density and the full arithmetic inverse. Removing only the nonleading MWK source changes the scalar weighted positive deficit moment with rate below $6.54$, compared with the $7.539822$ cap. Root requested the direct synthesis with the curved repair; the resulting all-spin corollary proves the same comparison on every fixed polynomial collar. The strict actual and canonical-source moment caps are equivalent. The sign-resolved leading response is still unestimated, and a positive Schur quadratic form does not make the anchored kernel pointwise positive.

## 2026-10-22: joint elliptic obstruction and boundary capacity

The [row-projection obstruction](elliptic-row-projection-obstruction.md) proves exact old polynomial spans and a physical protected residual of size $e^{-N\log N/2+O(N)}$ on a narrow turning band. The [joint angular-phase obstruction](elliptic-angular-phase-obstruction.md) goes further: one explicit forbidden mixed-jet combination is exponentially small on every fixed closed interior cone even when all rows use one global old projection. Actual Cardy mass cannot offset this loss. Escaping it requires donors reaching $E-|J|=O(a^{1/3}N^{2/3})$. This is a necessary scale for the stated frame, not a universal integerization obstruction.

The [boundary-capacity theorem](boundary-capacity.md) supplies actual occupied width-twelve windows uniformly down to a fixed distance $D_0(a)$ from the light cone. Inward rows and independently frozen node weights produce a low-degree polynomial frame, stable under bounded previous label motions. Fresh local rounding is repaired with movements at most $e^{-8\sqrt{aR}}$. The conditional high-degree frame remains separate. The same note proves that any fixed compact nonzero energy-aggregate change has inherited crossing norm at least $e^{-N\log N-O(N)}$ at $R\asymp N^2$, including an actual positive integral intermediate with any prescribed earlier finite jets restored. Separate old-block estimates cannot meet the proposed hot budget; cancellations between evolving blocks remain open.

## 2026-10-22: flat causal window and complete scalar identity

The [causal eta window](causal-eta-window.md) constructs an exactly flat positive scalar prefix at gap ratio $.15$, with zero mean and threshold. The full scalar differential inverse avoids the former endpoint-normalization lobe cost, and the first negative angular input fits the known source envelope with margin $.08853031$.

A different exact obstruction covers every even window of that same Faber form. Its complete scalar row obeys a positive weighted moment identity. The actual later scalar dilation operator has exponentially small first adjoint and a vanishing second adjoint on the relevant support, so these later terms and all same-form mean corrections are included. Against a canonical-order scalar reserve, amplification is limited to rate $4.66373565563$, below the current source envelope and even a canonical scalar floor at $.15$. Different forms and delay parameters remain possible; an upper deficit envelope is not an attained negative-part rate.

## 2026-10-22: integrated pole and scale-uniform remainder

The [integrated origin column](integrated-origin-column.md) retains every actual spin and row Padé weight. At $H=B-t\sqrt a$, the opposing origin residues have coefficient ratio greater than $13.52$, giving a nonzero negative combined column at rate $R_{\rm origin}>7.559623$. A uniform two-amplitude formula also proves positivity at $H=B$ and at least one sign change at $B-H=(\log a)/(4\pi)+O(1)$. This is an isolated integrated column, not a complete-source lower bound.

The [macroscopic Bessel calculation](macroscopic-pole-bessel.md) supplies explicit nonzero coefficients at every nonreal determinant pole, retains vanishing branch prefactors, and keeps both outgoing waves at the real Stokes-boundary pole. Its exact complex source moment and relative-error requirement remain unproved. The [shrinking-scale reduction](shrinking-scale-pole-reduction.md) bounds the entire remainder uniformly over all physical shifts by $e^{-\rho a\log a+O(a)}$, and the cut on logarithmic shifts by $e^{-(\rho/2)a\log a+O(a)}$. The actual scalar row and direct/target errors retain rate below $7.522$. Only the complete integrated determinant sum and the larger-shift nonscalar cut remain in this scale-uniform ledger.

## 2026-10-22: endpoint-complete turning transform

The [turning-cut distribution](turning-cut-distribution.md) combines the ordinary jump with all finite endpoint poles in a causal Bessel distribution. It gives an exact real-parameter convolution and Laplace formula in which the actual Padé polynomials act as finite differential operators. The exact Legendre remainder is a positive Laplace mixture that shifts only the oscillatory Bessel parameter.

The [spin transform](turning-cut-spin-transform.md) closes the signed nonleading MWK cut below rate $7.17$ using the physical spin-shift geometry. Its leading source has an exact chiral product and finite-endpoint integer Poisson formula, including all aliases. The actual Legendre mixture can prevent cancellation of the two Bessel exponentials. Even without that mixture, an actual growing Padé differential operator has positive transform cost at the specified point $s=10$. Neither fact is an actual cut lower bound. Uniform inversion with the real shift frozen, or a justified complex-shift continuation of the exact coefficient system, remains necessary for the leading source.

## 2026-10-22: compact inverse pole and crossing orbit

The [compact phase theorem](compact-pole-phase.md) extends the inverse-shape capacity gain for $A=744+i$ to all required primary radii, reflected angles and finite positive-width numerators. It also bounds the entire positive-real contribution at the cusp rate. The [compact residue theorem](compact-pole-residue.md), however, proves a negative complementary primary action somewhere in $[Cr_C+2,Cr_C+8]$ for each sufficiently large charge and sufficiently small fixed inverse strength. The actual vacuum contour is separated from every pole by more than $.00355$; its crossed right-pole residues and complete vacuum null factor remain present.

The one new [prescribed orbit producer](compact-pole-residue.py) and [directed record](compact-pole-residue.json) use 256-bit ball arithmetic. An initial execution halted because the coarse vacuum-height interval contained poles. The completed evaluation used the actual previously fixed parameter interval, with identical shape and no retuning, and explicitly records the failed coarse condition. No old contact solver, scan or certificate was replayed. Root read the new source and record and checked their recorded hash once.

Root's [crossing-orbit constraint](residue-orbit-constraint.md) classifies finite raw jets modulo legal crossing evaluations. For the real upper-half-plane ledger the invariant is the mirror-pair winding sum, rather than its difference. An orbit with nonzero sum cannot be deleted. Every binary relocation of each whole complementary principal part retains a dominant orbit and a negative primary window. The exact common numerator contribution cancels in the orbit comparison, so the directed affine lower estimates yield the stated gap without being misused as true phase upper bounds. Arbitrary charge-dependent jet splitting and combinations of meromorphic families remain open.

## 2026-10-22: thirtieth-batch continuation

The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The batch supplies an all-spin curved repair, a canonical-source reduction for its actual deficit moment, boundary-row capacity, a joint frame obstruction, an exact turning transform and concrete limits on two functional families. It does not determine the sharp constant or construct a matching sequence.

All eight branches completed the batch. New derivations and the new directed calculation were read once for integration, reusing worker checks. Root corrected one missing plus sign in the new angular-phase definition, developed the residue-orbit theorem, requested the all-spin screened-source corollary, and updated the result and log. Checks were confined to new or edited formatting, local links and the new calculation's recorded hash; no independent proof review or old-producer replay was commissioned. New analytic deductions remain pending independent review.

The goal remains active. The most focused construction targets are the actual screened canonical deficit moment, the complete signed pole/cut transform or weighted middle spectrum of the specified source, and a correlated inherited-source bound or protected high-degree matrix using the moving edge reserve. The compact inverse upper route now needs more than whole-residue transfer: general crossing-jet splitting or different combined functional families must retain complete primary and vacuum signs. These are remaining mathematical requirements, not consequences of finite matching.

## 2026-10-22: arbitrary compact-pole jet order

Root's [crossing-jet order barrier](crossing-jet-order-barrier.md) extends the preceding binary residue relocation result to arbitrary finite jets on the same six poles. After absorbing the analytic character factor and using $t=-i\tau$, a legal jet is exactly $e^{-2\pi tx}P(x)-t^{-1}e^{-2\pi x/t}\mathcal T_tP(x)$, where $\mathcal T_t$ is a finite Laguerre involution. The corrected mirror pair retains the polynomial invariant $U+\mathcal T_{1/t}V=P_0$.

The new helper [finite exponential-polynomial lemma](finite-exponential-polynomial-one-sided-observability.md) recovers all Newton coefficients from finitely many samples with only $e^{O(N)}$ loss. A positive discrete Bernoulli convolution annihilates every exponential mode and its polynomial derivatives. This converts primary nonnegativity into a coefficient bound for the entire corrected residue sum, including arbitrary cancellations. Recovering the near-vertical orbit invariant costs at most $N K^N(1+x_0/N)^N$; its colder left representative avoids an additional positive charge exponent.

For sufficiently small fixed inverse strength, the raw invariant has a strict exponential gap over the whole positive-real contribution. Coarse analytic bounds from the already recorded pole enclosures give the explicit admissible fraction $\alpha=10^{-5}$. Thus jets of order at most $\lfloor\alpha C\rfloor-1$, with unrestricted charge-dependent coefficients, still leave a negative primary action somewhere in an interval of length $O(\alpha C)$ above the cusp threshold. Any fixed multiple of the original pole order also fails once the inverse strength is sufficiently small. Higher orders, new evaluation points and changed kernels remain outside this theorem. No old calculation was rerun.

## 2026-10-22: mixed-kernel cancellation and its degree

The [mixed HMR construction](mixed-kernel-pole-cancellation.md) provides an exact escape from scalar multiplication: Hermite interpolation of the ratio of two different kernel rows cancels the dangerous near-vertical mirror pair at finite parameter. For every fixed pole order, the new real kernel is strictly positive on the whole real interval at sufficiently large charge, and fixed-charge swapping holds. The proof uses a positive Cauchy representation of the selected algebraic inverse branch, compact Barnes convergence and the retained global HMR positivity premise. The other four upper poles remain.

The [degree analysis](mixed-kernel-degree.md) retains the cost of this construction. Its numerator has degree $2m-1$, so keeping the inverse-only balance would destroy vertical integrability. The maximal safe balance changes the cusp degree by only a fixed amount and reverses channel parity; each complementary channel uses its own actual interpolation parameter. In the Barnes-limit model the normalized residual tends to $1/j$, and positive padding would dominate exponentially when $m$ grows with charge. Neither fixed-order convergence nor that model settles the exact joint regime $m\asymp C$. The full remaining pole signs and vacuum action remain required. No numerical execution or previous producer replay occurred.

## 2026-10-22: coherent frame obstruction and source alignment

The [coherent turning obstruction](elliptic-coherent-turning-obstruction.md) uses binomially weighted physical Laguerre jets to realize a Hermite coherent state. Its forbidden projection has response and energy velocity exponentially small throughout the outer turning band, including both spin edges. Actual Cardy mass leaves a protected Gram upper bound $e^{-c_*N+O_a(\sqrt N)}$, with $c_*=4/(3+\sqrt3)-2\log(3/2)>0$. A uniform affordable frame needs a more inward radial reserve or an estimate matched to the actual source.

Root requested the source-specific comparison before treating this as an obstruction to the construction. The [coherent alignment theorem](elliptic-coherent-source-alignment.md) proves that fixed or sublinear compact sources decay at the stronger rate $(\sqrt3/2)^N$ up to the stated errors. A prefix below $N/(20b)$ has exponent $a_{\rm in}\approx .02122$, larger than the outer response exponent $a_{\rm out}\approx .0171846$. An exact scalar-row asymptotic supplies a matching lower response and bounded relative curvature on actual occupied windows. Thus this mode has affordable one-channel capacity for the compact source; its small singular value alone does not decide the full problem.

The [total transport source](transport-source.md) controls the whole current row CDF rather than separately bounding old frozen blocks. Its weighted norm gives $e^{o(\sqrt N)}$ bounds for the full physical coefficient vector. Actual fresh updates of degree $M=o(\sqrt R)$ have total transport at most a polynomial times $e^{70M}$ and preserve that norm. A hybrid schedule $N_s=6\cdot64^s$ keeps unprocessed cells real, puts all earlier changes inside the next low prefix, and bounds the complete inherited coherent source. Fresh donor rounding shares the small outer response. The resulting nonlinear correction of this single physical channel has polynomial total transport and exponentially small node movements.

The complete protected cost is still the exact old/new inverse-Gram expression recorded there. Fresh prefix integerization can reintroduce old defects, and another old counterterm can reduce the effective response. Neither the one-channel comparison nor the unweighted CDF estimate bounds that full source-dependent Schur cost. This limitation is retained explicitly.

## 2026-10-22: exact spin-edge obstruction and threshold capacity

The [actual edge trace](actual-spin-edge.md) has an explicit chiral-kernel formula, with the complete arithmetic source, inverse-induced density and original anchor retained. Its sign is not established. A negative trace gives an integrable inverse-square-root ordinary deficit. The [edge window obstruction](edge-window-obstruction.md) proves that a response separately canceling the entire channel cannot fill such a trace using canonical-bounded removal. For every compact causal cutoff preserving the trace, the atomic propagation polynomial has zero line sums; a positive edge coefficient therefore forces a negative interior singular sheet. The initialized interior density cannot absorb it, and the correction has infinite Hilbert norm.

This conditional obstruction does not extend to unrestricted full tilted-window matching: at the edge the compact and entire components have a coupled endpoint condition, with equal endpoint powers. A different edge transfer could use that coupling. The actual moment of a strip of width $e^{-\chi a}$ is below the cap for $\chi>.63664233+2\eta$, but small energy demand does not cure the pointwise singularity. The full-MWK versus canonical-screened positive-moment comparison now extends to the entire annulus, including every measurable edge subset, by integrability of the physical reference volume.

The [threshold Schur representer](threshold-schur-representer.md) gives the exact negative Riesz representer of threshold on band-zero seeds. Its intrinsic capacity satisfies $\mathfrak c_D=e^{-8\pi D+o(D)}$, and reciprocal capacity is the least energy of a unit-threshold anchor in the admitted energy space. The original fixed anchor retains its proper $q>4\pi$ bounds, rather than an unjustified endpoint equality. For the actual canonical source, its threshold coefficient is a positive term of attained rate $R_0-4\pi\kappa$ plus a Schur remainder bounded at the same rate. Their cancellation and the full initialized density sign remain unresolved.

## 2026-10-22: three-form scalar control

The [three-form theorem](three-form-scalar-control.md) changes the homogeneous correction space. Three Faber forms at the same leading scalar energy and consecutive delays synthesize an odd effective profile from individually even windows. Their odd differential parts obey a finite Bézout identity with polynomial coefficient bounds. After the physical normalization factors are included, the conversion costs only $O(A^2)$ in the natural scaled derivative norm.

The construction keeps the base even causal onset and applies the higher-order synthesis only to a smooth donor-region perturbation. This preserves the exact flat prefix, gap and threshold. A narrow mean correction imposes zero mean. An explicit perturbation has nonzero complete old scalar-test moment, because all its later scalar inputs lie beyond that test's support. Thus the preceding one-form complete identity cannot be applied to finite combinations of distinct forms. The complete scalar and spinning reserve costs and the mean coefficient still need a quantitative bound. A separate leading-input-only moment price is recorded with its limited scope.

## 2026-10-22: finite Padé motion and actual sector noncancellation

The [finite-degree root-motion theorem](finite-pade-root-motion.md) differentiates the exact coupled orthogonality problem. A second-kind Stieltjes representation and a target-root variance bound give a genuine finite-dimensional contraction and $-.1<x_j'(r)\le0$ throughout the physical shift range. Material derivatives retain the entire error factor $W_rI_r/Q_r$. This supplies phase information that does not follow from a Wasserstein estimate of the limiting roots.

The [complex-weight theorem](complex-pade-pole-weight.md) proves a bounded complex potential error for the actual denominator, using a Hardy-space norm comparison and Harnack's inequality. Its two-sided product formula yields the full-shift envelope $Ce^{9.19\delta}$ and an additive integrated Bessel error. The [sector integration](sector-integrated-pole.md) then combines actual derivative bounds, a quantitative half-Gamma sector estimate, uniform integer-spin Riemann sums and endpoint energy-phase alignment. For every nonreal determinant pole with $0<|\arg u|\le\pi/3$, it proves $|\mathcal L_{u,a}|\ge .1\mathcal V_{u,a}$, a relative $O(a^{-1/2})$ expansion and actual rate $R(u)>7.559623$.

These are complete integrated columns in that sector, not a lower bound for the whole source. The near-Stokes and real-pole columns, and cancellation with the entire cut, remain. One sentence in the preceding shrinking-scale note was corrected from numerator degree $m-1$ to the actual degree $m$; its existing outer bound already used $(CR)^m$, so no estimate changed or was rerun.

## 2026-10-22: actual vertical inversion of the turning cut

The [paired Padé contour](paired-pade-contour.md) identifies the complete $Q/A$ coefficient with the actual Padé error on the physical diagonal and records the exact off-diagonal transform correction. Its positive quadrature formula puts every numerator zero to the right of a denominator zero, allowing the same Gaussian root-product bound for both growing operators. A virtual-point estimate retains a positive whole-error contour gain without dropping the finite endpoints.

The [vertical cut bound](vertical-cut-bound.md) completes a uniform inversion estimate for the unchanged candidate. Even-dimensional Gaussian deformation controls every fixed Laurent component of the endpoint distribution with the actual degree-$m$ polynomial. The exact Legendre average, rotated base contour, growing turning factor and complete large-frequency/large-tilt regions are all included. Combining the uniform exponential estimate with arbitrary fixed-order Fourier decay makes the entire Bromwich integral integrable with arbitrarily small rate loss.

At $\Re s=30$, the compact-frequency reserve is $c_Q-c_L-c_V=.142926\ldots$; retaining $.135$ after inversion and summing the exact integer MWK density gives normalized cut rate at most $8.1871150843<8.19$. Every fixed genuine scale jet and the finite endpoint distributions are covered. The signed nonleading cut is already below $7.17$. The new bound is above the required $7.539822$ cap, so it is neither a cap certificate nor an actual lower obstruction. Additional paired cancellation remains possible.

## 2026-10-22: thirty-first-batch continuation

The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. This batch strengthens the legal-jet obstruction, provides a new mixed-kernel mechanism, identifies source alignment despite a global frame loss, escapes the one-form scalar identity, and closes actual sector integration and full cut inversion estimates. The sharp constant and matching spectral sequence remain unresolved.

All eight branches and the root's finite-dimensional helper finished the batch. New derivations were read once for integration and worker checks were reused. Root developed the exact Laguerre jet invariant, the explicit order barrier and its application, requested the coherent total-source comparison, corrected the one identified numerator-degree sentence, and updated the result and log. Checks concern new or edited markup, local links and whitespace; no independent proof review, old producer replay or new numerical scan was commissioned. The new analytic deductions remain pending independent review.

The goal remains active. The next construction requirements are the actual canonical deficit and edge-trace signs, a full protected inverse-source estimate for the hybrid integerization, and the complete three-form reserve. For the specified shifted candidate, the untreated pole sector and the signed pole/cut combination remain more informative than further isolated derivative matching. On the upper side, orders beyond the proved pole-supported jet budget, new evaluation support, or a controlled growing-order mixed-kernel construction require complete vacuum and primary signs. No partial matching or method obstruction is treated as a determination of the spectral constant.

## 2026-10-22: positive real-temperature repair cost

The [exact thermal ratio](real-temperature-vacuum-ratio.md) retains the full vacuum null factors and proves $-V_a(t)/\phi_x(t)\ge(1-e^{-2\pi})^2e^{2\pi\Delta}$ whenever $a\ge x=\Delta-a>1/(4\pi)$. It is uniform for every $0<t<1$, with no endpoint cutoff or polynomial loss. Integration covers arbitrary positive charge-dependent Borel measures whenever the actions are finite.

Root's [compact-family application](real-temperature-repair-obstruction.md) combines this cost with an upper bound for the complete raw vacuum. All three right-pole residues, the full vacuum contour and the remaining real path are retained. Fixed isolating circles followed by a sufficiently small inverse strength control growing-order vacuum residues without requiring their sign. The full numerator cancels in the comparison between the two near-vertical pole rates, leaving a strict gap greater than $.02$ from the real-temperature price. After the saddle and contour losses, $|\Omega(F_{\rm vac})|/[e^{2\pi\Delta_C}(-\Omega(F_{\Delta_C}))]\le e^{-.01C}$.

Every positive real-temperature mixture repairing the negative primary therefore makes the complete vacuum action negative. This is a method obstruction for the physical contact-derived compact inverse family. Signed real evaluations, higher real derivatives, simultaneous arbitrary complex jets and changed kernels remain outside it. No numerical calculation or previous producer was replayed.

## 2026-10-22: actual growing-order mixed kernel

The [finite-parameter ratio](finite-parameter-kernel-ratio.md) reduces the exact alpha/beta combination to one analytic hypergeometric quotient in the algebraic inverse coordinate. Globally this quotient has a positive-real pole approaching $j=1728$ and a genuine branch point there, so the limiting complete Bernstein representation is not an exact finite-parameter identity. On the fixed compact domain needed for interpolation, however, its real reflection and derivative convergence are uniform.

The [joint Hermite theorem](joint-hermite-kernel.md) deforms the actual interpolation contour to $|j-744|=800$, crossing only the negative cut $[-56,0]$. The cut jump is positive and comparable to $x^{1/3}$. Its normalization is comparable to $553537^{-m}m^{-4/3}$ uniformly in large $d$, whereas the outer error is $O(639999^{-m})$. This proves positivity for every real $j\ge1728$ and hence for the whole real kernel, with $d,m$ independently large. It includes the physical regime $m\asymp C$.

The same exact decomposition shows that the normalized mixed kernel converges locally with derivatives to the beta kernel times $1/j$, or $s/j$ under the maximal safe balance. Separate actual interpolation parameters and the relative complementary normalization remain in the proof. The degree is exactly $2m-1$, so the full swapping price remains. The proposed extensive local phase gain therefore vanishes even in the joint limit. The four unselected growing-order poles and complete vacuum action remain outside this local theorem; no physical upper improvement is claimed.

## 2026-10-22: actual old-source capacity

The [centroid budget](centroid-old-source-budget.md) compares the actual first thermal coordinate lost by centroid rounding with the exact nonlinear response of the available donor pool. Its lower bound uses measured cell variances and retains the full known old offset. Its capacity upper bound uses the actual donor thermal mass and permitted movement, allowing all rows to coordinate.

The [third-coordinate budget](old-thermal-source-capacity.md) imports the established thermal-mean Peano source and extends the old pair obstruction to arbitrary bounded donor movements. Preserving the first coordinate exactly can still leave a third-coordinate defect beyond the entire hot pool's capacity. Under a separately justified Cardy reserve estimate, the necessary variance scale is $\exp[-2\pi(1-\rho)R+4\pi\sqrt{aR}+2\pi h]$. Fixed-charge tails and $a\asymp R$ are distinguished; for the latter the exponential suppression requires $a/R<(1-\rho)^2/4$.

No generic variance floor is assumed, and a modular thermal cap is not silently applied to a nonmodular current approximation. These are actual source-dependent rejection tests for specified updates. Correlated prefix rounding, nearer reserves and a full protected inverse-source estimate remain available directions.

## 2026-10-22: full-window edge regularity

The [full-window edge theorem](full-window-edge-regularity.md) removes the separate-channel hypothesis from the preceding conditional edge obstruction. At the interior tilt where one physical row first enters the compact component, its $(n+1)$st derivative exposes that row's ordinary density. Every other row contributes an $L^2$ term there, including stationary outer-boundary pullbacks, while the coupled entire contribution is analytic. Full-window cancellation and finite band Hilbert norm therefore force ordinary $L^2$ edge density.

A positive fill of a negative actual initializer trace has inverse-square-root ordinary density and violates this condition. The result applies to parity-even repairs; symmetrizing a positivity repair of the parity-even initializer preserves the required properties. It is still conditional on the actual trace sign, including after an anchor change. If band-window moments are allowed to be nonzero, the note identifies the opposite tilt singularity required of the exterior response. It does not exclude that unrestricted coupling or assert a full inverse-energy lower bound.

## 2026-10-22: complete three-form reserve budget

The [three-form budget](three-form-reserve-budget.md) supplies a complete scalar and spinning calculation for one regular candidate. Taking the effective profile in the image of $\partial_t^2-1$ cancels the mean separately in each form, without estimating ratios of modular integrals. The explicit mean-zero flat completion ends below the donor control and leaves a central window void.

The actual complete spin-$L+1$ row then has an isolated negative packet. The leading differential coefficient fixes its sign throughout a microscopic interval, while all other first or later inputs are absent there. Scalar and angular positivity eliminate the unrestricted relative control amplitude and give $t\le\mathfrak B/\mathfrak I+\mathfrak M\mathfrak R/(\mathfrak I\mathfrak N)$, using actual reserve integrals. Under the stated reserve bounds the respective rates are at most $4.66373566$ and $3.90406840$, so this candidate cannot improve the earlier amplitude ceiling.

The comparison does not presume the current source envelope is attained. The mean condition, complete first-tail operator and exact reserve inequality are retained for other profiles or completions. No higher gap or universal obstruction to three-form repair is asserted.

## 2026-10-22: real-pole removal and complete finite-pole separation

The [real determinant identity](removable-real-determinant-pole.md) shows that the model's real macroscopic pole is removable exactly. The finite rational part of the Stieltjes decomposition equals the common Bessel coefficient-row slope at the zero-velocity point. Clearing the Padé denominator before evaluating the residue proves cancellation even at a positive spectral or Padé collision. Genuine positive spectral principal parts remain in $Z$ in the identity $Y+Z=P V/\Pi$.

The [near-Stokes moment theorem](near-stokes-moment-jet.md) supplies a nonzero finite moment jet for every remaining nonreal pole. The normalized exact Laplace family is bounded on a fixed half-plane and uniformly nonzero at one negative evaluation. Jensen's formula and compactness bound the possible zero order at the physical moment. A triangular all-orders Bessel expansion converts these moments into compact nonzero polynomial amplitudes with only polynomial normalization loss, including the full shift tails and signed MWK remainder.

The [finite-family theorem](finite-pole-family-separation.md) then separates every surviving column, including the combined origin pair, on a fixed finite genuine-scale grid. The growing linear slopes are real; finite-charge corrections do not introduce an unresolved fast imaginary frequency. Conjugate blocks have distinct fixed quadratic phases. Oversampling within each block and ordering the real slopes give an inverse cost $e^{O(\sqrt a)}$ for the actual columns. The complete pole sum has rate at least $R_{\rm origin}>7.559623$. The full turning cut remains outside this lower bound and can still cancel it.

## 2026-10-22: joint signed contour and finite spectral packet

The [joint contour](joint-pole-cut-contour.md) puts all surviving determinant principal parts and the endpoint-complete cut on a common base-coordinate contour for all physical rows. The complete signed MWK source is summed before any absolute value is taken. The physical identity turns that contour into one of the whole actual Padé error. If a deformation crosses a positive spectral node, its residue is exactly the prescribed exterior sample contribution, including at a determinant collision.

The [finite spectral packet](joint-spectral-packet.md) retains those residues and proves a new uniform derivative lower bound at every actual positive zero using the accepted zero separation and a normalized product at height one. The genuine-window-to-product derivative ratio is therefore only polynomial on the far oscillatory ray. Actual degree surplus then gives an absolute full-spin tail rate $C_\infty-.0001\log R$, uniformly also on bounded moving-scale grids.

Choosing a sufficiently large fixed $R$ makes the omitted tail arbitrarily small on the exponential scale. The complete fixed-jet diagnostic becomes an explicit signed packet of $O_R(a)$ nodes per row plus an error below $7.522$. Every packet coefficient retains its actual denominator and complete signed source. Its signed contraction has no cap or nonvanishing bound yet. The separate finite-pole lower rate and cut upper rate cannot decide this remaining joint term.

## 2026-10-22: a compact physical face and total source cost

The [compact-face theorem](compact-physical-face.md) constructs positive exposing and flat cardinal tests in an actual finite self-dual S block. A broad Gaussian polynomial, its anti-Hankel projection, quantitative odd-Laguerre truncation and exact flat interpolation give order at most $C(s+1)^2(1+R)^3(1+g^{-1})^2\log^2((s+1)B)$, where $s$ and the minimum spacing are those of the actual compact input support.

If a fractional aggregate energy weight has been fully integerized and all changes stay in the compact interval, positivity prevents exact preservation of this block. The same tests compare the complete source with all actual compact donor observations and lower-bound the full least squared inverse-source cost, including old defects and the range condition for a singular Gram matrix. The bound is independent of donor multiplicity; unchanged original support contributes zero to the exposing observations.

The note gives an actual canonical equal-mixture example with aggregate first weight $3/2$, while explicitly observing that either constituent is already an integral spectrum with the same gap. Thus this is an obstruction to a specified compact replacement step, not to equality of the integral and real slopes. The support-dependent degree is generally much larger than $N\asymp R$, and a moving-tail schedule can enlarge its region. No same-order conversion to the elliptic ST block is asserted.

## 2026-10-22: minimum-energy anchor and compact realization

The [minimum-energy anchor](minimum-energy-anchor.md) realizes the threshold capacity with a decaying seed whose modular completion converges in every thermal norm. A compact-band representation of its complete exterior residual gives a pointwise bound $e^{4\pi D+o(D)}$ after the polynomial output factor. The same anchor can be estimated with every fixed $q>4\pi$, so the actual initializer attains the endpoint error rate $R_0=4\pi\sqrt{\kappa(1+\kappa)}$ without changing anchor as $q$ decreases. Its vacuum, threshold and protected band atom are exact.

Truncation at $L_D=D e^D$, clearing the same band and actual threshold renormalization produce a compact approximation. The resulting all-spin positive-moment difference has rate at most $6.57438638$, below the $7.53982237$ cap. Thus the unresolved cap question is equivalent for these two explicit anchor families. The remaining absolute moment envelope is $8.67438638$, and the full-versus-leading-source difference is below $6.534$; the actual canonical source's sign is still needed.

The [kernel sign theorem](minimum-anchor-kernel-sign.md) proves that every exterior row of the actual symmetric anchored kernel has both signs, including continuous physical-edge limits. Its null vectors are the exact odd-Laguerre windows of orders one, three and five. One positive null tail forces a negative row part, and a strictly convex ratio of the other two yields a nonnegative tangent test forcing a positive part. The proof retains the complete arithmetic kernel. Positive quadratic energy therefore cannot be promoted to an order-preserving source repair.

## 2026-10-22: thirty-second-batch continuation

The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. This batch closes actual growing-order mixed-kernel control, rules out positive real-temperature repair of the raw compact family, and gives a legal endpoint-cost threshold anchor with a compact realization. It also supplies complete finite-pole separation, an exact joint spectral-packet reduction, actual old-source capacity tests, a quantitative compact physical face, full-window edge regularity and the complete spinning budget of one three-form candidate. None determines the sharp constant or supplies a matching spectral sequence.

All eight branches and the root's scalar helper completed the batch. New derivations were read once for integration and worker checks were reused. Root derived the full raw-vacuum comparison and the positive-temperature repair obstruction, kept the actual source and correction scopes explicit, and updated the result and log. The identified new-file equation-formatting typos were corrected. Checks were confined to new or edited markup, links and whitespace; no old producer replay, parameter scan or independent proof review was commissioned. New analytic deductions remain pending separate review.

The goal remains active. The most focused continuation is the actual signed spectral packet or a direct complete inverse estimate, the canonical deficit and edge signs for the minimum-energy anchor, and correlated prefix control of old equations at the intended degree. General three-form control needs a profile that satisfies its complete scalar and spinning reserve inequality. On the upper side, signed evaluations or genuinely different coupled kernels must be assessed through the full primary half-line and complete vacuum; local phase improvement alone remains insufficient. These are remaining mathematical requirements, not conclusions from finite matching or method obstructions.

## 2026-10-23: signed-temperature primary budget

The [exact two-temperature calculation](vacuum-neutral-temperature-pair.md) constructs a signed correction with one high-energy zero and a complete vacuum response that is neutral or positive according to its fixed multiplier. It retains both crossing terms and vacuum null factors, and controls the transition and unbounded tail uniformly. The [feasibility interface](signed-thermal-feasibility.md) expresses the exact allowed amplitude interval and a sufficient comparison covering the complete primary half-line.

Root's [actual compact-family obstruction](signed-temperature-pair-obstruction.md) proves that this fixed-pair escape is unaffordable. Theta products and the actual bounded numerator give a global real-phase cap of $.13-\pi/(3t_2)$ at $\mu_2=(1+t_2^{-2})/12$. The [exact HMR integral transfer](signed-thermal-tail.md) proves the corresponding whole-integral upper bound with both open endpoints, actual rounded multiplicities and unequal channels retained. Repairing the raw negative primary forces a negative correction of rate at least $.15-\pi/(3t_2)$ on a window of length $7m$.

A positive discrete convolution annihilates the entire three-pole residue ledger exactly, including every degree-$(m-1)$ factor. Averaging leaves a negative full primary action, independent of far-residue competition. The theorem covers arbitrary real charge-dependent amplitudes, fixed temperatures and a fixed positive relative multiplier, including a positive vacuum correction. It does not cover temperatures moving with charge, additional positive components or general signed measures. No old numerical calculation was replayed.

## 2026-10-23: compact leading-source spectral packet

The [source Stieltjes identity](spectral-source-stieltjes.md) represents the sign-normalized source transform, divided by its Legendre second-kind factor, as an explicit positive Cauchy transform for the leading MWK source. It also controls the full integrated source on central rows and on the specified high-spin row, retaining the physical edge in total variation. The [exact nodal phase](discrete-packet-phase.md) cancels the universal product-derivative alternation against the genuine Bessel phase. The actual Padé nodal values still contribute linearly many sign changes; the central moving-window sine has only $O(\sqrt a)$.

The [whole-packet remainder theorem](spectral-packet-remainder.md) bounds the complete signed MWK remainder below $7.349$. The [compact packet reduction](compact-spectral-packet.md) gives the stronger bound $7.160802<7.17$, using a near/far split with the actual degree margin. It also removes a sufficiently small fixed spectral neighborhood of the turning point. Together with the far-tail estimate, the full diagnostic is the actual positive-leading-source packet on a fixed compact spectral interval plus an error below $7.522$, uniformly for fixed jets and bounded moving-window grids.

The [divided-difference identity](spectral-divided-difference.md) retains the complete contraction as an integral against $Q^2$ and its positive orthogonality measure, with the canonical multiplier fixed at the actual roots. All source/target contours and endpoint contributions remain. A concrete physical high-spin multiplier has more than $.240a$ zeros inside the retained interval, exceeding $m\sim.227a$, so global order-$m$ convexity cannot sign all its divided differences. This does not settle the one prescribed root tuple or the complete spin sum. Those are the remaining signed estimates.

## 2026-10-23: correlated prefix preservation

The [adjacent total-source theorem](adjacent-total-source-control.md) converts a measured local CDF discrepancy into a nonlinear correction of the whole requested germ. It retains both old defects and new innovations, bounds the full actual inverse-Gram cost by an explicit feasible control, and includes curvature and total transport. Its new premise is the localization and CDF budget of the actual total source, rather than a fresh-cell surrogate.

The [correlated prefix sweep](correlated-prefix-sweep.md) supplies an all-spin tiling, including the physical edge strip, with occupied controls belonging to their own patch and used once. At fixed charge and a front $L\gtrsim K^2$, it integerizes a prefix or tail while preserving the entire supplied degree-$K$ block exactly. Weighted-CDF increments and squared repair movements have explicit summable bounds when $K_n/\sqrt{L_n}\to0$. It does not raise the solved order or justify the earlier linear-degree schedule. The [separated thermal control](separated-thermal-control.md) additionally gives an exact two-group nonlinear correction of the first and third radial coordinates, including a nonzero first-coordinate source.

## 2026-10-23: full annulus edge completion

The [hybrid reservoir](hybrid-edge-reservoir.md) repairs the remaining exponential collar with the original curved front. A direct positive fill covers width $e^{-.8a}$ on every edge and the polynomial collar on high-spin rows. A sharper edge-source proper-time estimate leaves donor margins greater than $.1898$ away from the edge and $.1089$ near it, including both density-conversion losses.

The [complete hybrid lift](hybrid-edge-completion.md) gives a legal ordinary modular correction attaining the canonical floor on the entire actual annulus. It preserves the gap, vacuum, protected atom and threshold. Its nonzero band-window profile is canceled by the actual infinite exterior response; no artificial compact turn-on is assigned to the exterior. The complete inverse-and-anchor rate is at most the maximum of $6.346863$ and the actual all-spin deficit moment rate. The direct positive edge part is already strictly subcap.

The actual moment cap remains a premise. Under it, the exterior has the required error envelope, which alone is not pointwise edge positivity. The note identifies the accepted local edge-cell integer mechanism and explicitly leaves the global annulus-to-integer schedule unfinished. The preceding zero-window regularity obstruction is therefore respected rather than bypassed by dropping a channel.

## 2026-10-23: finite profile of the canonical deficit

The [canonical source truncation](canonical-source-truncation.md) retains the exact positive vacuum-null coefficients through total chiral degree $\lceil5a\rceil$. Passing its tail through the unchanged full inverse and minimum anchor changes the weighted moment only below rate $6.439$. Its threshold moments can all be obtained from the same affine threshold solve.

The [canonical deficit polynomial](canonical-deficit-polynomial.md) then uses three full-band solves and finite output moments to produce explicit signed row polynomials, with one retained scalar square-root term. Source degree $5a$, direct density degree $8a$ and output cosine order $10a$ give a complete weighted positive-part comparison error at most $6.533301$, below the cap $7.539822$. The continued arithmetic constant, convergent arithmetic coefficients, scalar rank and protected column remain. The actual cap is therefore equivalent to the cap of this finite profile. Its full-inverse coefficients and attained sign intervals have not been computed.

## 2026-10-23: exact first-row angular cancellation

The [angular-cancellation design](angular-cancellation-budget.md) correlates three delayed forms so that their first angular coefficients agree. An exact three-term recurrence supplies an even-polynomial relation canceling the entire first-input spin row. The normalized control retains a positive complete old scalar moment, zero mean term by term, the gap and the flat prefix, with only polynomial conversion cost.

The remaining first-tail block has an actual negative packet for every real value of its free Fourier coefficient, including unbounded choices. An invariant positive combination of the next two edge coefficients fixes that obstruction; lower derivative terms and later inputs are controlled. The exact coupled reserve budget still limits the amplitude rate to $4.66373566$ under the stated actual donor bounds. The extension covers bounded-degree polynomial seed modifications, while arbitrary smooth or growing-complexity profiles and other completions remain open. The source upper envelope is not presumed to be attained.

## 2026-10-23: thirty-third-batch continuation

The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. This batch supplies a correlated prefix-preservation theorem, full annulus edge completion with its actual moment premise, an equivalent finite canonical-deficit profile, and a compact positive-leading-source spectral packet. It also constructs exact first-row angular cancellation and proves the remaining budget obstruction for the stated profile class, while ruling out the fixed signed two-temperature repair of the raw compact functional. The sharp constant and matching sequence remain unresolved.

All eight branches and the root's scalar helper completed the batch. New notes were read once for integration, with truncated tool output recovered only where necessary, and worker checks were reused. Root derived the global thermal phase cap and the exact whole-residue averaging obstruction, coordinated the actual source and endpoint interfaces, and updated the result and log. Identified new-file formatting errors were corrected. Checks were restricted to new or edited markup, links and whitespace; no old producer replay, parameter scan or independent proof review was commissioned. New analytic deductions remain pending separate review.

The goal remains active. The next substantive targets are actual full-inverse coefficient information for the finite canonical profile, a global annulus-to-integer repair schedule, the order-raising step after correlated prefix preservation, and the signed compact leading-source packet. The angular recurrence may support a larger controlled tail cancellation, but isolated first-row cancellation is insufficient. On the upper side, further work must genuinely enlarge the corrected functional class and retain its full primary and vacuum budget.

Owner requested continuation until the weekly quota reaches about one percent, followed by completion of the current natural batch, a goal pause and a check of every subagent. The first successful read-only account query returned ten percent remaining. That threshold has not yet been reached; quota will be checked at natural batch boundaries. This resource condition does not alter the mathematical objective or its unresolved status.

## 2026-10-23: finite signed temperature budget

Root's [finite signed-temperature theorem](finite-temperature-repair-obstruction.md) excludes arbitrary real coefficients on any fixed finite temperature set as a repair of the raw compact inverse family. The coefficients may grow or cancel arbitrarily with charge. A positive low-primary repair forces large positive vacuum-normalized weight, while the complete corrected vacuum condition forces almost as much negative weight. At the primary saddle of the largest negative coefficient, all other fixed temperatures are exponentially suppressed. Its negative rate exceeds the actual complete real-integral cap, and a positive convolution annihilates every raw residue exactly.

The [scalar triple and grid theorem](temperature-triple-diagonal-dominance.md) supplies an exact negative interval for every nonzero positive-negative-positive triple with nonnegative correction vacuum. Its general grid estimate retains the adverse window shift and quantifies the shrinking separation required for diagonal dominance. The moving-grid statement is scalar only; no uniform raw-functional conclusion is inferred from it.

The separate [compact moving-pair theorem](moving-temperature-repair-obstruction.md) treats arbitrary charge-dependent temperatures inside a fixed compact subinterval of $(0,1)$, with no separation lower bound. The [exact normalized derivative calculation](coalescing-temperature-ratio.md) cancels the small separation from the low-to-far response ratio, including super-exponential coalescence. A fixed displacement of the far test costs only a factor $C^{-1}$ and leaves the strict exponential comparison. The exact residue averaging proves failure of the whole-primary repair. Endpoint temperatures, larger moving grids and additional arbitrary complex jets remain outside these results.

## 2026-10-23: global annulus integer transfer

The [annulus-floor transfer](annulus-floor-integer-transfer.md) closes the global integerization premise left by the hybrid completion. A least-front schedule uses a rectangular cutoff containing the entire shaped gap and all previous processed cells. The accepted edge-cell moment inequality needs only a canonical lower floor minus the exterior error envelope. It therefore supplies positive exact unit-weight designs even when the original exterior density has signed edge traces.

A fixed large linear degree pays the finite annulus upper mass, complete inverse and direct anchor cost. The resulting tail errors are summable, preserve the lower invariant, and leave all earlier atoms unchanged. Every bounded region stabilizes, and absolute thermal convergence passes modularity to the positive integral limit. The protected scalar gap and zero threshold remain exact.

The remaining premise is the same actual all-spin deficit cap with a fixed positive floor fraction. If proved, it would give shifted gap $.15a$ and $\gamma_{\mathbb Z}\ge23/240$. It is not proved here, so the unconditional bracket is unchanged. Exterior pointwise positivity is not a separate premise of the new integer-transfer theorem.

## 2026-10-23: finite canonical residual certificate

The [augmented canonical solve](augmented-canonical-residual.md) represents the same actual full-inverse and minimum-anchor response by one scaled positive system. Its capacity has zero exponential rate after scaling. The exact dual residual bounds the entire weighted positive-moment error with multiplier rate at most $3.455180674$; a residual rate below $4.0846416955$, or relative gain greater than $1.1345640052$ from the canonical source scale, suffices for subcap error.

The [finite certificate](certified-augmented-residual.md) supplies an explicit cosine-kernel Hilbert–Schmidt remainder, a finite matrix coercivity test, and a source-specific inverse quadratic form controlling the actual residual. Compact window identities and a Bessel/divisor tail avoid an infinite exterior arithmetic oracle. A successful test contains no unknown inverse constant. Continued arithmetic values at $1/2$ still need certified enclosures, and no actual residual, matrix or positive moment was computed. The fixed-charge termination statement does not establish an asymptotic cap.

## 2026-10-23: complete spectral spin cutoff

The [root-moment estimate](packet-spin-cutoff.md) first bounds the entire leading packet above $|J|=.136a$ below rate $7.531$. The stronger [actual constrained-norm theorem](spectral-constrained-norm.md) controls every physical node and the prescribed positive-square tuple integral without assuming separated roots or a sign for its multiplier. Combining it with the exact Legendre decay gives the [complete cutoff](packet-constrained-spin-cutoff.md): all $|J|\ge.118a$ and all positive spectral nodes have absolute rate below $7.522$.

The known $.14a$ divided-difference convexity counterexample is therefore subcap. With the previously controlled spectral tails and full MWK remainder, the complete diagnostic reduces to the actual positive-leading-source packet at $0<|J|<.118a$ on a fixed spectral interval, plus a subcap error. Its signed contraction remains unresolved. The [Gaussian spin identity](gaussian-spin-packet.md) retains actual integer spins and Padé deformation, but its frozen theta factor supplies only constant attenuation. The remaining scalar-weight deformation is explicit and unestimated; no physical lower bound follows from the separate discrete-norm identity.

## 2026-10-23: localized order raising and growing angular control

The [colder-donor order-raising theorem](compact-source-radial-order-raising.md) uses an exact nonlinear flow on actual occupied integer groups. A positive moment determinant and a monic Chebyshev source estimate control its top response column throughout the path, preserving all old row moments exactly. Its CDF and transport estimates allow linear source width when the colder reserve is accessible. The actual source representation, edge access and repeated consumption of quadratic radial room remain explicit obstacles to a global cascade.

The [analytic old-defect identity](analytic-old-defect.md) retains the entire accumulated CDF discrepancy. Vanishing old radial jets suppresses the radial defect exponentially on compact temperature intervals, but extraction of the next coefficient loses that compact factor. Exact invariance of the inverse-Schur cost under coordinate changes explains why normalization alone does not provide order raising.

The [growing angular filter](growing-angular-filter.md) cancels $R$ first inputs using $2R+1$ holomorphic forms and derivative overhead $16R+14$. It retains zero mean, the gap, the flat prefix and a positive complete old scalar moment. Filter and moment normalization actions are explicit, and every internal prescribed pair has an exact common-order kernel multiplier. The complete uncontrolled Fourier tail and high profile derivatives remain unproved reserve costs. This construction does not yet beat the earlier affordable amplitude or change the gap bound.

## 2026-10-23: thirty-fourth-batch pause

The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The sharp constant, matching extremal sequence and integral-versus-real equality remain unresolved. The strongest constructive reduction now needs the actual canonical deficit cap with a fixed positive floor; the global integer-transfer step is supplied. A concrete full-inverse residual certificate and a smaller low-spin spectral packet are the principal next calculation targets.

All eight research branches, their current helpers, and the root's scalar helper finished and froze this batch. The complete agent tree was checked, including older nested helpers; no subagent remained running. New notes were read once for integration, recovering only truncated output where needed. Worker checks were reused. Root corrected a thermal-transform wording ambiguity and new-file formatting, updated the result and log, and restricted checks to new or edited text, links and whitespace. No old producer replay, numerical parameter scan or independent proof audit was commissioned. New analytic deductions remain pending separate review.

Owner's resource stop condition was reached during this batch. Read-only weekly-quota observations went from eight percent after batch 33 to three, then two, then zero; the display passed the requested approximately one-percent point between observations while the parallel batch was active. Further research was stopped, and only current-batch saving, integration and submission were completed. The goal is to be paused after that submission. No next batch has been launched. Resumption should begin from the actual residual/arithmetic calculation, the remaining low-spin signed packet, or the explicit localization and reserve gaps above; no previously checked unchanged material needs to be replayed.

## 2026-10-23: nonlinear counting mechanism

The active goal resumed after the entry was changed to recommend against further constant tightening within the existing methods. Root reread the full entry, authoritative problem, input authority, current result, and the latest log. The physical target remains the sharp slope with matching exclusion and construction. Three branches explored arithmetic nonlinearities, global atomic information, and full modular positive kernels. An initially suggested compactness route duplicated the existing compact-window theorem and was redirected; a chiral arithmetic-support idea was also already covered and was not recorded as new work.

The [exterior-power theorem](exterior-power-integrality.md) gives an exact discrete integrality hierarchy at a fixed temperature, with rational spin tilts detecting individual weight pairs. Its new large-charge obstruction shows that all hot unfiltered coefficients remain positive through exponentially large orders in the real class. Exact cold detection, polarized crossing, and the spin-resolved long-time plateau clarify what additional resolution is needed.

Root's [general-measure Fermi theorem](fermi-measure-hierarchy.md) removes the prior atomicity assumption: nonnegative coefficients force an entire generating function, and Stieltjes inversion of its logarithmic derivative forces locally finite positive integer masses. The criterion can be imposed row by row at one base temperature. Every nonintegral measure has infinitely many negative coefficients. The existing modular thermal compactness argument then gives an exact finite nonlinear feasibility hierarchy with real multiplicity variables. The illustrative continuum coefficients were calculated with exact rational arithmetic through order eight; its first negative coefficient is $e_4=-1/5760$.

Root's [localized counting theorem](localized-counting-hierarchy.md) replaces growing nonlinear degree by growing spectral localization. For $0\le f\le1$, integer counting implies $(S_f-k)^2+k-Q_f\ge0$, where $S_f=\int f$ and $Q_f=\int f^2$. All Bernstein interval filters on all integer-spin rows make these degree-two constraints sufficient for atomic integrality. The corresponding compact-window hierarchy allows at most $4N$ real-weighted atoms at level $N$. A chord bound gives an explicit three-functional exclusion target: bound $S_f$ between $L,U$, lower-bound $Q_f-(L+U-2k)S_f$ by $B$, and prove $B>k(k+1)-LU$. Full vacuum terms, swappability, all spin rows, and unbounded primary energies remain in that target.

The [local atomic separator](local-atomic-separation.md) supplies a finite physical realization of arithmetic detection. Binomial filters and a transition guard isolate a fractional row atom, exact residue projection controls the angular selection, and a weighted tail bound retains every high-energy alias. The first raw thermal sample gives a candidate cap. At proportional energy and fixed isolation/fractional-distance scales, sufficient costs are $O(a^5)$ samples with accuracy $e^{-O(a^4)}$. No numerical extremal spectrum was tested; converting the detector into a slope bound needs uniform modular moment information.

The [contractive kernel theorem](contractive-modular-kernel.md) reconstructs positive row measures from the full thermal/angular Gram kernel and shift contraction. Additional row contraction supplies uncensored support, and exact S-crossing gives the complete affine vacuum matrix. A dense exponential-filter argument recovers the exact spectral gap from matrices whose temperatures stay in any fixed compact interval. Quantitative rank and conditioning are unresolved. This is a positive-measure interface, not an extra integrality constraint or a claim that cross-chiral evaluation matrices are positive.

## 2026-10-23: thirty-fifth-batch continuation

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The new mechanism is an exact nonlinear arithmetic hierarchy, including a finite three-functional exclusion interface. It has not yet produced an asymptotic certificate or an admissible higher-gap sequence. The sharp constant and integral-versus-real comparison remain unresolved.

All three research branches and their helpers completed. New notes were read once for integration; no old numerical producer, unchanged proof, or interval certificate was replayed. Checks were restricted to the new derivations' elementary illustrative arithmetic, new or edited Markdown links, and whitespace. The new conclusions remain pending independent review. The goal remains active.

The next substantive target is to choose a localized filter and obtain uniform modular bounds for the three observables in the counting certificate, with an absolute error small enough to see its fractional count. Merely evaluating a fractional real candidate, adding ordinary Gram determinants, or applying hot low-order replicas cannot supply that conclusion. The complete finite hierarchy is also available for a new constructive approach, but its all-level feasibility must be proved within a bounded charge window before that window is moved to infinity.

## 2026-10-23: quantitative modular count certificate

The full entry was reread, and the clean worktree at `de684e2` confirmed the preceding batch as progress. Three branches pursued actual moment control for the new arithmetic mechanism. The [contact stability theorem](modular-contact-count-stability.md) now converts a nonnegative modular response with vacuum budget $B$ into absolute count error $C_0B$ and transition uncertainty $C_1B$. Finite physical Hermite interpolation matches both value and slope at each contact; explicit curvature, compact-core, full-spin tail, and matrix-conditioning constants retain the whole primary domain. A generic value-only match incurs a sharp square-root loss in cluster mass. The exact interpolation removes that loss, but its exponential high-contact coefficient price and the exposing budget remain. The accepted low-jet integer witness independently prevents a certificate confined to its solved derivative block.

The [positive crossing filter theorem](positive-crossing-count-filter.md) obtains explicit full-domain first/third/fifth-jet moment bounds for a natural exact-count family. It proves $Q/S=O(a^{-1})$ while $S$ is exponentially large, uniformly for arbitrary positive temperature mixtures in a fixed compact range, arbitrary coalescence at the self-dual point, and common rescaling. Every shifted quadratic counting test is therefore automatic in that cone. This is an actual modular-spectrum estimate, with all vacuum null terms retained.

The [thermal filter-variance theorem](thermal-filter-variance.md) gives a second actual-spectrum obstruction: fixed scaled temperature, small linear polynomial degree, and bounded gap normalization force transition variance at least $(\max p)e^{15a}$ in every central row. An amplitude-preserving positive approximation transfers the accepted moment reserve; polynomial extrapolation controls the filter's core tail even when its intended transition is elsewhere. The result includes tiny amplitudes and residue masks with a central row. Higher resolution, different thermal scales, and nonpolynomial signed localization remain open.

Root's [charge-tuning theorem](charge-tuning-count.md) treats the limsup issue. Fixed finite vacuum evaluation/jet predictions are exponential-polynomial vectors with zero constant offset. Their values modulo one converge, on every translated fixed-width charge window, to Haar measure on a torus containing the origin. Thus finitely many such predictions approach integers simultaneously at arbitrarily large sparse charges. A general offset yields an exact affine congruence criterion. A full-rank pure-exponential family reaches exponentially shrinking targets, using a uniform higher-derivative bound and an absolutely summable torus bump. This theorem does not construct spectra at the selected charges or exclude adaptive functionals.

A fourth branch addressed the remaining affine-congruence possibility. The [finite count rigidity theorem](finite-count-affine-rigidity.md) proves that an exact discrete-valued response on an open row interval must vanish, even with charge-dependent finite evaluation or jet coefficients. The three vacuum spin rows then force the complete source to vanish. Correct Fourier residue coordinates and honest sharp subtraction cannot create a fractional offset. At the explicit parity cusp $(1+i)/2$, normalization produces an apparent halfinteger source, but the retained transition uncertainty has a lower bound tending to $1/2$, exceeding the strongest signed quadratic demand $1/4$. Approximate and spectrum-specific relations remain outside the obstruction.

## 2026-10-23: thirty-sixth-batch continuation

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. This batch supplies a complete conditional modular count certificate and exact restrictions on several natural ways to realize it. No favorable asymptotic exposing budget, admissible improved-gap sequence, or matching sharp constant has been obtained. The integral-versus-real comparison remains unresolved.

All four research branches and their helpers completed. New notes were read once for integration, with only the root's charge-tuning argument recovered again after a context interruption. Root derived that argument, connected the finite-count obstruction to its affine-offset criterion, and updated the result and log. Checks were restricted to new or edited markup, local links, and whitespace; no old producer, parameter scan, or independent proof review was commissioned. New analytic deductions remain pending separate review. The goal remains active.

The next substantive arithmetic target is a signed localized response whose full exposing, interpolation, and thermal-tail cost is smaller than a fractional margin that persists along favorable sparse charge sequences. Approximate relations forced by an exposed spectral contact set could supply such a margin; a coordinate normalization by itself cannot. Growing count families and all-level nonlinear feasibility in fixed bounded charge windows remain distinct possible directions. The exact finite hierarchy still provides no automatic passage from increasing-charge finite data to a single admissible spectrum.

## 2026-10-23: periodic and joint integer cut

Root reread the full entry and confirmed the clean synchronized worktree at `e43d22e`. The preceding turn was substantive progress. Three branches explored joint count geometry, an adaptive arithmetic margin, and a constructive escape from finite designs. The broad actual-input design, compactness, and movable-node literature already developed in this unit was used to avoid reproducing those interfaces.

Root's [periodic modular cut](periodic-modular-count-cut.md) imports periodic subadditivity from integer group relaxations while deriving its countable thermal extension directly. For the exact source fractional part $r$, the two-slope cost $\pi_r$ is pointwise below the normalized scalar rounding variance. The strict example has two masses $3/2$ at response values $1/10,9/10$: mean $3/2$, variance $27/100>1/4$, but periodic cost $3/5<1$. These values were checked with exact rational arithmetic. A second physical response majorizing $\pi_r(q)$ excludes integer spectra if its complete vacuum budget is below one. Finite exponential-polynomial branch intervals and either exact two-branch tail inequalities or an explicit thermal tail bound retain all spins and unbounded energies. Small responses remaining in the central branches give no real-versus-integer separation, extending the parity normalization obstruction.

The [joint lattice theorem](joint-lattice-count.md) derives the optimal integer-rounding profile $\delta_Q$, its lattice-quadratic dual and its complete modular majorant certificate. Correlated marking can cancel a common uncertainty. An exact rank-six example passes every optimal scalar quadratic integer projection but fails the joint profile. The root's stronger scalar periodic cut also detects it, and that limitation is retained explicitly. Integer Hermite contact data, interpolation conditioning, local curvature, the compact core and the complete tail all remain in the majorant cost. Trace normalization shows that changing the quadratic metric alone cannot recover a fixed margin from a fixed response vector at sparse favorable charges.

The [adaptive count margin](adaptive-count-margin.md) turns an integer polynomial relation into a uniform arithmetic target. Predictions $(T,\sqrt2T)$ cannot both lie within $1/(8T)$ of integers, while Pell solutions attain the same order along sparse charges. The contact criterion therefore succeeds if both full error-plus-transition budgets beat the inverse-count scale. A vacuum-augmented physical Hermite interpolation theorem supplies arbitrary finite source and contact values, without a favorable conditioning estimate. The note also proves exact invariance of the count interval under adding a multiple of the exposer and gives its optimal bounded-moment convex-slice formulation. It distinguishes an attainable nominal source from a useful arithmetic margin.

The constructive branch instead found an [independent rounding obstruction](independent-rounding-rigidity.md). For every nonintegral real modular input, unbiased independent rounding has zero probability of exact modularity. Finite-variation rigidity handles summable minority probabilities; uniqueness of a successful finite string conditional on its complement handles divergent ones. A finite physical observation matrix retains the actual resolution scale and gives the product probability bound, with a relative-entropy consequence for conditioning. Sparse random charge selection cannot help under conditional independence. The result leaves globally dependent constructions and singular conditioned limits open and does not imply strict inequality of the spectral slopes.

## 2026-10-23: thirty-seventh-batch continuation

The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. This batch replaces the scalar quadratic exclusion target by a strictly stronger periodic cut, adds joint lattice geometry, and identifies an algebraic accuracy scale that can survive sparse-charge recurrence. It does not supply a favorable asymptotic modular majorant or an improved admissible spectral sequence. The sharp constant and the integral-versus-real comparison remain unresolved.

All three research branches and their helpers completed. Root read each new note once for integration, corrected one duplicated equation label, and connected the scalar periodic and joint certificates without overstating their relative strength. Checks were restricted to the new exact illustrative arithmetic, new or edited local links, equation-label uniqueness, and whitespace. No old numerical producer, parameter scan, or independent proof audit was run. New deductions await separate review; the goal remains active.

The next substantive target is an actual signed modular response with small integrated periodic cost, or a coupled count relation with its entire exposing and interpolation budget below the inverse-count scale. The same response remaining near zero cannot work. On the constructive side, successful finite fits would need coherent correlation or singular conditioning across all levels within a fixed bounded charge window; independent multiplicity sampling cannot replace that step. The established finite interpolation and sampling facts alone do not resolve either objective.

## 2026-10-23: complete finite periodic certificate

Root reread the entry in full and confirmed the clean synchronized worktree at `921a03e`. The previous turn was substantive progress. Three branches pursued an actual periodic-certificate family, complete integer duality, and global correlated multiplicity rounding. Root developed a finite implementation of the dual certificate once its positive thermal cost was identified.

The [periodic completeness theorem](periodic-cut-completeness.md) introduces an actual hotter imaginary-axis crossing cost $h_Y$, with exact complete vacuum budget $B_Y$. Every fixed finite physical response vector $k$ can be chosen colder, so $k/h_Y\to0$ on the whole spin cone. Integer measures of bounded cost have a compact response image, even when infinitely many atoms remain. A missing target is separated by a Lipschitz periodic cost-distance envelope. The existing compact-window hierarchy makes this a complete fixed-charge infeasibility mechanism, and robustness supplies finite fixed-cut covers of empty compact charge windows. Root's initial nonperiodic distance-to-semigroup observation is retained as a contrast: a zero-cost periodic cut cannot separate the vacuum because its zero set generates a torus subgroup containing the full vacuum quartet.

Root's [finite periodic graph](finite-periodic-cut-graph.md) replaces the envelope's configuration infimum by a finite shortest-path representation. Compact physical cells map to rational torus increments; each positive edge cost pays the entire cell's response error. The same hotter response bounds every omitted tail column. The graph cut is continuous and subadditive, and its uniform error relative to the complete envelope is bounded by the per-edge error times $\lambda R/(2c_*)$. The minimum core cost and the source enclosure are retained explicitly. Every strict envelope certificate is therefore realized by a finite graph. A ten-vertex arithmetic example was checked with exact fractions, including all shortest distances and group subadditivity. No physical large-charge graph was computed.

The actual-family branch instead found [exact integer witnesses](integer-cusp-witness.md) for fixed rational-cusp evaluation networks up to $\kappa=1$, and separately fixed thermal/parity jets for $\kappa<1$. Existing positive witnesses are rounded in residue-periodic packets, then corrected by exponentially small energy movements. Exact nonlinear residue periodicity prevents forbidden denominator couplings; the normalized derivative matrix and Hessian remain bounded. The thermal/parity construction preserves equal-count pairs and uses fixed Gaussian derivative blocks. These finite witnesses are not modular spectra, but they defeat every valid arithmetic postprocessing of the specified fixed spaces, including charge-dependent coefficients and cut profiles.

Its helper supplied a growing-class [periodic polynomial barrier](periodic-polynomial-reserve.md). A polynomial vanishing at every integer in the response amplitude range transfers the actual moment reserve to periodic cost. Degree times integer amplitude range must exceed the stated linear resolution budget to escape; an additional signed-mass lemma closes arbitrarily small amplitudes. The assertion concerns actual positive-real spectra and explicitly distinguishes thermal observables from crossing responses.

The [correlated rounding theorem](correlated-rounding-tail.md) shows that an unbiased exact floor-or-ceiling law would determine every finite choice from every arbitrarily remote tail. Persistent dependence and mutual information are quantified; finite-range and asymptotically mixing schemes cannot be almost surely exact. Summable minority probabilities exclude all unbiased couplings, and deterministic success needs both Jordan masses infinite. The complete binary response set is nonconvex by the finite-negative-part rigidity lemma. Under an extra support-count thermal assumption, two physical observations quantify an exposed missing midpoint; no claim is made that this midpoint is the canonical target. Global coordinated rounding and support movement remain open.

## 2026-10-23: thirty-eighth-batch continuation

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The main new result is completeness and finite realization of periodic integer exclusion, not a new physical gap certificate. The sharp slope, matching sequence and integral-versus-real comparison remain unresolved. Exact fixed-family integer witnesses show why the missing asymptotic step must use moving or growing physical information, rather than a more elaborate arithmetic test on the same fixed observations.

All three branches and their helpers completed. Root read each new note once for integration, corrected one malformed math spacing command, and updated the result and log. Checks were restricted to the new finite graph's exact illustrative arithmetic, new or edited links, within-file equation labels, and whitespace. Worker checks were reused; no old producer, parameter scan or independent proof audit was run. The new deductions await separate review and the goal remains active.

The next substantive target is an explicit growing response family with a controlled periodic graph budget, including its hotter vacuum cost, response quantization, minimum edge cost and source precision. The completeness result alone gives no favorable growth rate. Alternatively, a canonical-specific coordinated construction must establish all-level feasibility inside a fixed bounded charge window; neither generic binary convexity nor finite-range correlation can replace that requirement. The established quantitative interfaces remain available, but no asymptotic conclusion is inferred from finite fits.

## 2026-10-23: growing observation and graph resolution

Root reread the full entry and confirmed the clean synchronized worktree at `3165024`. The previous turn was substantive progress. Three branches pursued growing cusp observations, the asymptotic cost of the periodic graph, and a canonical-specific globally coordinated construction. Root developed the comparison with a finite positive-real cost problem.

The [growing cusp witness](growing-cusp-integer-witness.md) quantifies the observation regime in which arithmetic exclusion remains impossible. The exact integer packet construction persists when $a\delta^2/[Q\log(2NLQ)]\to\infty$ and the denominator least common multiple is at most $a/2$. Full vacuum targets, the protected gap, every selected sine equation and physical spin support remain exact. Residue character orthogonality controls the Hessian uniformly while the rounded residual is exponentially small. The concrete condition $\rho+2\eta<1$ permits growing denominator scale $a^\rho$ and temperature count $a^\eta$. It is a complexity obstruction, not a new physical lower sequence or a sharp boundary for possible exclusion.

The [graph resolution theorem](periodic-graph-resolution.md) follows the actual continuous row response from a nonzero grid lift to zero at infinite energy. A half-grid crossing bounds its projected group order, and the empty-path bound then forces more than $B/H$ reachable states in any strict graph certificate when a real modular candidate exists. The complete thermal ratio obeys the sharp all-temperature lower scale $(1-e^{-2\pi})^2e^{2\pi(1+\kappa)a}/\kappa$. The proof retains the vanishing self-dual factors before division and covers arbitrarily coalescing or unbounded temperatures and positive mixtures. A boundary-layer formula characterizes the best normalization, while a fixed observation-height constraint increases the rate. The conclusion counts reachable states, not every vertex of the ambient tensor grid, and does not rule out compressed or analytic cut representations.

Root's [integer cost proximity](integer-cost-proximity.md) gives the exact compact normalized-column body for the finite real problem. Its optimal cost is attained with at most $m$ physical atoms. Flooring those weights stays within budget and leaves only an $m$-column response error; retaining its cost saving bounds every Lipschitz subadditive cut by the real optimum plus $m\sup(\lambda\|k\|-h)_+$. The actual modular tail proves strict real cost slack via relative interior of its normalized response barycenter. No uniform relative slack follows from that qualitative argument. The result identifies a source-dependent resolution requirement without claiming that a small finite response error constructs a modular integer spectrum.

The [canonical finite fractional defect](canonical-finite-fractional-defect.md) makes the earlier binary-rounding obstruction canonical-specific. Moving every planted reserve packet as a group preserves the full derivative Gram; choosing its multiplicity divisible by $M$ makes a rational mixture of two integer deformations have only two fractional pilot coefficients. All floor-or-ceiling replacements then fail by finite-variation rigidity, despite actual integer endpoints on the same merged support and gap. Any successful endpoint replacement changes infinitely many integral tail coefficients in both Jordan directions. Fractional distance and thermal error may be arbitrarily small. The construction stays within the accepted initialization regime and supplies no larger gap.

## 2026-10-23: thirty-ninth-batch continuation

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The new results locate a growing observation regime still admitting exact integer witnesses, an exponential representation cost for the complete periodic graph, and a finite-response comparison with strict real cost slack. The canonical example rules out a universal transfer confined to rounding fractional multiplicities. The sharp slope, matching sequence and integral-versus-real comparison remain unresolved.

All three branches and their helpers completed. Root read each new note once for integration and updated the result and log. Checks were restricted to new or edited local links, within-file equation labels, and whitespace; worker checks were reused. No old producer, parameter scan, illustrative numerical computation, or independent proof review was added. New deductions await separate review and the goal remains active.

The next substantive arithmetic target is a family beyond growing-cusp saturation, using an implicit or compressed cut rather than assuming the complete finite graph is inexpensive. Its actual real cost slack, tail resolution and full vacuum budget must remain visible. A constructive alternative must coordinate integer tail mass itself or move the support, since a canonical input with only two fractional atoms already defeats every binary rounding choice. Neither mechanism currently establishes the required universal exclusion or improved admissible sequence.

## 2026-10-23: Fourier potential and integer tail surgery

Root reread the full entry and confirmed the clean synchronized worktree at commit 18a874c. The previous turn was substantive progress. Three branches pursued compressed periodic certificates, exact continuous integer semigroups for arbitrary finite physical observations, and actual integer-tail surgery. Root solved the two-temperature integer cost problem to test analytic compression against the complete physical budget. No old initialization or upper-bound constant was retuned.

The [Fourier potential theorem](compressed-periodic-cut.md) replaces the explicit finite-group table by a finite trigonometric potential. Its increment must be bounded by the physical cost at every phase and every allowed primary, and its vacuum increment must exceed the full source budget. Unit-copy telescoping includes infinite spectra through absolute thermal convergence. Positive convolution preserves the increment inequality exactly, avoiding an unsummable error per primary. A squared Fejér kernel gives error at most $3\lambda Rm/(2N)$ for the induced cut; gradient-norm coefficient rounding supplies a strict physical margin. Full phase and compact-energy interval verification plus a hotter tail bound give finite certificates with rational potential coefficients. This family is complete at fixed charge. At fixed frequencies and physical responses, coefficient search is linear. The induced cut retains a necessary cusp through maximization even though the potential is smooth. No favorable asymptotic degree, precision or phase-cover estimate follows.

Its separate [lattice gauge note](periodic-lattice-gauge.md) gives an exact finite-dictionary representation as distance to a sheared lattice under an asymmetric polyhedral gauge. This compresses storage but retains bounded integer branching at the source. It also rules out every scalar two-slope cut with the raw hotter majorant when the real candidate exists and $B\ge\sup h$. The actual continuous row path to zero confines the response to the central gauge branch whenever the profile maximum exceeds the unit cost; otherwise the profile is too small to exceed the full budget. A higher-dimensional convex-gauge bound limits its improvement over the real optimum by $r(1+A)\sup h/2$. These restrictions do not cover arbitrary Fourier potentials or signed residual costs.

Root's [two-temperature integer cost](two-temperature-integer-cost.md) computes an exact compressed arithmetic test. Above an explicit cutoff, $h_Y$ is a strictly concave function $F$ of $h_Z$ for fixed $Y>Z>1$. Packing unit response values yields the exact minimum $\lfloor b/h_Z(g)\rfloor h_Y(g)+F(\{b/h_Z(g)\}h_Z(g))$, including all infinite configurations. A finite interpolation realizes every higher cost while keeping the colder moment exact. The periodic concave arch left after subtracting the supporting real cost has an exact physical majorant and the full difference of vacuum budgets. It generally has an unbounded derivative at the integer phases, so it is not represented by the earlier Lipschitz graph approximation. The two-equation real gap boundary is $aYZ+O(1)$; its exact integer boundary differs by at most $O(e^{-2\pi(Y+Z)a})$. This supplies an exact finite-relaxation optimum and a quantified arithmetic displacement, without producing a modular spectrum or an improved physical bound.

The [continuous integer semigroup](continuous-integer-semigroup.md) proves a stronger finite-response interior property. The cited fixed-charge large-spin theorem supplies arbitrarily many distinct support points in every sufficiently large spin row. Real exponential-polynomial zero counting and the reversible recurrence in integer spin make actual modular support a uniqueness set for every finite physical evaluation and jet span, including irrational angles. The normalized vacuum source is therefore in the full relative interior of its real cost body, and actual interior energy derivatives span the response space. A fixed integer reserve packet corrects a floored finite optimal design by bounded energy motion, with explicit inverse, curvature, inset and thermal-cost conditions. It gives $H_{\mathbb Z}^{\rm fin}(tb)=tH_{\mathbb R}(b)+O(1)$ along every sufficiently large real source multiple, and an explicit unscaled reserve criterion. The scaling changes vacuum multiplicity rather than central charge. The qualitative large-spin theorem supplies no quantitative radius or conditioning adequate for the original growing-charge problem.

The [integer-tail surgery](global-integer-tail-surgery.md) handles the complete physical span locally. An actual input with a literal integer control frame admits any finite positive block replacement whose complete source lies in the specified contraction radius. Coefficients may be irrational and block mass may change. The weighted point-evaluation estimate makes the sufficient source bound explicit. Applying it to a planted pilot coefficient gives exact canonical spectra with exactly one fractional multiplicity and an integer tail, strengthening the prior rational-mixture example. Every sufficiently small finite pilot coefficient vector is attainable. The available integer endpoint requires infinite changes in both signed tail directions. A separate thermal bound applies even to unrestricted positive tail replacements and limits their onset for every nonzero finite block source; its one-pilot large-charge consequence is $\limsup R/a\le(1+\sqrt{1+p})^2$ under the stated coefficient scaling. This is a restriction on repair location, not on the primary gap.

## 2026-10-23: fortieth-batch continuation

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The main new mechanism is a complete analytic certificate family with linear coefficient search and full physical verification. Exact finite integer cost and source-ray saturation sharpen the comparison with real relaxation. Local coefficient surgery supplies genuine globally compensated canonical examples, including one irrational multiplicity, while preserving its all-order frame premise. The sharp slope, matching sequence and integral-versus-real comparison remain unresolved.

All three research branches and their helpers completed. Root read the new notes once for integration, including only the later-added linear-search paragraph separately, derived the two-temperature note, and updated the result and log. The scoped markup check covered five new notes and two updated records, with 130 within-file unique equation tags and 38 local links. A surgery helper additionally commissioned a narrow algebra check of the thermal-ratio and onset formulas; no broader independent proof review was commissioned by root. No old producer or parameter scan was run. The complete new deductions await separate review; the goal remains active.

The next substantive arithmetic task is to control a growing Fourier-potential family outside the known integer-witness regimes, retaining its phase cover, thermal tail, coefficient precision and source margin. Completeness does not by itself make such a family efficient or strong. A constructive alternative is to use a small permitted loss of proportional gap to install actual integer control before the thermal onset bound, then repair the complete source and the remaining fractional tail. Neither the extra physical interval nor the known moment reserve currently proves that capacity. The source-ray theorem cannot replace this vacuum-one, all-level step.

## 2026-10-23: Fourier direction and actual gap-loss reserve

Root reread the full entry and confirmed the clean synchronized worktree at commit 4c4a1b9. The previous goal turn was substantive progress. Three branches pursued the actual resolution of Fourier potentials, quantitative vacuum-one interior for a growing nonrational observation family, and a positive reserve mechanism after allowing a loss of gap. Root developed a complete matrix representation of the potential's phase inequality. No prior numerical constant was retuned.

The [Fourier direction theorem](fourier-potential-resolution.md) improves a coefficient-count estimate to a count of primitive unoriented directions. Positive Haar projection isolates a whole ray of harmonics while preserving its physical increment inequality. Every fractional contribution from an optimal real design is attained along the same continuous energy row at a later physical point. The resulting bound retains the actual fractional coefficients and later thermal costs, with coarse form $\Psi_p(b)\le H_{\mathbb R}(b)+rD\sup h$. Exponential direction requirements follow only under a quantitative relative real-slack premise. Arbitrarily high harmonics or large coefficients on a few directions do not remove that condition.

The same note gives a positive scalar correction: floor the one-atom real optimum and realize its remaining scalar response at a later energy on that row. The exact finite integer source costs at most the real optimum plus one unit-cost bound. A separate concave-arch argument shows that a single harmonic, like every scalar concave arch, is already valid for the real class when its full budget is at least the maximum unit cost. These statements retain signed scalar responses, all allowed spins and the complete tail.

There is also an explicit sparse certificate, rather than only a resolution obstruction. For the actual two-temperature pair, subtract its real supporting slope and bound its residual concave arch below by a sine. A low harmonic approximates the supporting linear cost and a high harmonic supplies the fractional correction. Every physical increment is then majorized analytically, and the source exceeds the complete hotter vacuum budget whenever that sine margin exceeds the real slack. At each nonintegral real boundary of this finite pair, two harmonic pairs suffice and one cannot. The high index may grow exponentially but has a short binary encoding when the fractional count stays away from the integers. The note explicitly distinguishes this finite relaxed boundary from an actual full positive-real modular spectrum at that large gap.

Root's [Fourier matrix theorem](fourier-potential-matrix.md) replaces phase subdivision by an explicit tensor Gram matrix. The coefficient at each index difference is divided by the number of index pairs realizing it, giving the phase polynomial exactly as a matrix quadratic form. A positive Toeplitz form and a bounded shift error show that every uniform relative phase margin yields a positive matrix after finite dilation. One sufficient isotropic index length is $8\sum\|n\|_1/\delta$. The matrix is affine in potential coefficients. A scalar hotter-tail bound and compact energy-row eigenvalue enclosures verify the entire physical domain without a phase grid. Completeness follows from the strict Fourier-potential theorem; individual canonical dilations are not asserted to be monotone. Matrix dimension can be large, and the construction may lose the compactness of the explicit two-harmonic analytic certificate.

The [quantitative angular interior](physical-interior-large-charge.md) supplies a new actual large-charge integer witness regime. Positive Cesàro spin quadrature treats arbitrary real angles, with explicit character separation, spin length and Gram conditioning. Packets centered at $a/t_j^2+1$ have separated Gaussian height profiles; a unit-circle margin suppresses every reflected coupling, and nonzero angular vacuum targets have their full null factors and explicit suppression. The resulting real design stays positive. Rounding counts and moving energies solves every selected complex equation exactly, with controlled Hessian and exponentially small motion. A protected unit at $\kappa a$ survives for $\kappa\le1$.

The angular construction fills a normalized source cube of radius $c/r$ by exact integer witnesses and gives exponentially small cost relative to a strictly hotter complete thermal budget. This proves quantitative interior and near-full cost slack for a concrete growing family, without assuming an actual full real modular input. Compact grids with $a^\rho$ angles per height and $a^\sigma$ heights work for independently chosen $\rho,\sigma<1/2$; no denominator least common multiple is used. Its scope differs from the earlier growing rational-cusp theorem. Including the hotter thermal point as another block yields exact equality of that cost if desired. The finite witnesses themselves rule out every arithmetic exclusion using only these equations and cost; the slack estimate does not strengthen that existence conclusion.

The [gap-loss reserve theorem](gap-loss-integer-reserve.md) supplies a positive all-level planting interface on an arbitrary actual discrete input. The norm $\Lambda_\nu(P)=\sup_F|P(F)|/\nu(|F|)$ is exactly the minimum bounded relative coefficient change cancelling a prescribed packet's full source. Hahn–Banach therefore installs an integer packet at unit strength when this norm is below one, preserving positivity, the original donor support, discreteness, all thermal sums and the unit vacuum. The packet may itself be an infinite thermally convergent integer frame. Every finite restriction has finite norm by actual-support uniqueness, but the uniform all-level bound remains unproved.

That note also separates two costs of the new band. A finite packet can complete a bounded derivative frame exactly when the old tail has closed range with finite-dimensional kernel and the permitted band evaluations detect that kernel; it cannot repair an essential lower-frame failure. Independently, exact positive thermal crossing implies that a unit inserted at least $\varepsilon a$ below the old gap forces cumulative deficits with exponential rate at least $2\pi\varepsilon$. This one-sided count deficit is compatible with bounded relative reweighting of an enormous original spectrum, but excludes ordinary bounded-discrepancy rounding as a free planting operation. A conditional transfer first installs the packet, then rounds only the donor part, preserving the old gap in its full source estimate before applying a quantitative all-order contraction.

## 2026-10-23: forty-first-batch continuation

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. This batch gives an explicit sparse analytic integer certificate and a complete matrix verification language, while identifying how real slack limits sparse Fourier directions. It also proves quantitative vacuum-one integer saturation for a growing arbitrary-angle family and a positivity-preserving packet-planting criterion for actual real input. None of these results supplies a matching fully modular sequence or a new universal asymptotic bound. The sharp slope and the integral-versus-real comparison remain unresolved.

All three branches and their helpers completed. Root read each worker note once for integration, derived the matrix note, and updated the result and log. The scoped check covered four new notes and two updated records, with 129 within-file unique equation tags and 24 local links. Verification was restricted to new or edited markup and links; no independent proof audit, old producer or parameter scan was commissioned. New deductions await separate review. The goal remains active.

The next arithmetic target must leave the now quantified growing witness regimes, or exploit a different physical cost geometry. Sparse harmonics can be effective at small real slack, but not merely because their indices are large. The matrix formulation gives a concrete semidefinite search language while retaining its possible size losses. On the constructive side, the next task is an actual all-level planting estimate and a compatible tail control bound; finite interior, a newly permitted bounded band, and a small quantile-rounding source do not separately prove them. Neither direction should be replaced by another decimal refinement of the established upper or initialization method.

## 2026-10-23: uniform thermal transfer and critical observation

Root reread the full entry and confirmed the clean synchronized worktree at bcab438. The previous goal turn was substantive progress. This batch pursued an actual all-level planting example, critical angular and thermal collisions, and the missing temperature-uniform comparison of integer and real two-equation boundaries. A fourth branch returned to the actual canonical deficit calculation. Owner then requested a natural wind-down, commit and push of the research unit, and goal pause after every subagent had stopped. No new research branch was started after that instruction.

The [uniform two-temperature theorem](two-temperature-integer-boundary.md) proves that every real solution at gap $g\ge\kappa a$, $0<\kappa<1$, has an exact finite integer two-equation witness after at most $[\pi c_a(1-e^{-2\pi})^2]^{-1}e^{-2\pi(1+\kappa)a}$ gap loss, with $c_a\to1$. This holds simultaneously for all $Y>Z>1$, including arbitrary coalescence, approach to one, and unbounded temperatures. A uniform logarithmic derivative estimate makes it inexpensive to lower the gap until the cold real count becomes an integer. The monotone hotter-to-colder response ratio leaves enough hotter budget, and continuous splitting of the cold response restores exact equality. There is no inverse temperature-separation factor. The number of primaries may be large and is not uniformly bounded.

The same note resolves the fixed-pair fractional phase. If $D$ is the real count at the relaxed boundary, $p=Z/Y$, and $A_p(t)=(t^p-pt)/(1-p)$, the optimal gap loss is $Z[\{D\}-A_p^{-1}(\{D\})+o(1)]/(2\pi D)$. The error is absolute and uniform in phase at fixed temperatures. The phase changes by order one across the exponentially small energy displacement; the limiting profile has different approaches to its two integer endpoints. No relative asymptotic is asserted for phases approaching an endpoint faster than the error. These are exact finite-relaxation results, not a full modular spectrum or a new physical gap bound.

The [critical angular theorem](critical-angular-integer-witness.md) retains the angular vacuum source at $x=\xi/\sqrt a$ and the coupling of heights $y=t+u/\sqrt a$. At fixed $0<t<1$, the normalized source is the Fourier–Laplace moment vector of independent Gaussians with variance $1/(\pi t^3)$. A uniformly positive finite quadrature supplies the real design; its exact finite-charge correction uses the full vacuum quartet before integer rounding. Bounded energy movements of size $O(e^{-4\pi a/t+C\sqrt a})$ restore the exact equations. A unit scalar fixes any gap $\kappa a$ with $0<\kappa<t^{-2}$, while the other packets have energy $a/t^2+O(\sqrt a)$ and spin $O(\sqrt a)$.

For a fixed grid, Newton–Hermite divided differences in $u$ and $\xi^2$ remove every separation denominator. Cauchy contours control the exact finite-charge errors uniformly through arbitrary collisions, including exponentially close nodes and fixed confluent jets. Compactness of the Gaussian Gram supplies a positive lower bound independent of the configuration. A separate self-dual theorem treats fixed noncolliding critical paths and explicitly retains both primary terms when their sizes coincide. A strictly hotter complete thermal cost remains exponentially below its source budget. The observation count and derivative order stay fixed in the collision theorem; all-level modularity is not inferred.

The [actual support norm construction](actual-support-planting-norm.md) turns the preceding planting interface into a concrete all-level example. In an accepted canonical integer construction, sufficiently late microcells carry prescribed Chebyshev value nodes with integer multiplicities. The actual polynomial-variation reserve pays for those nodes without changing the cell moments or mass. A fixed-charge continuous exterior estimate grows at most exponentially in its cutoff, while interpolation degree $O_a(\sqrt B)$ absorbs the analytic remainder. This yields $\|F\|_{\mathcal H}\le C Q(|F|)$ for all finite physical evaluations and jets at once, hence finite $\Lambda_Q(P)$ for every finite packet.

With protected first-level multiplicity two, continuity gives $\Lambda_Q(\delta_{(x,0)})\le1/2+CD_1(g-x)<1$ sufficiently close below the old gap. Hahn–Banach therefore produces an actual positive real modular spectrum with one new unit first-level atom and bounded changes of the original coefficients. The remaining coefficients need not be integers. The cutoff and constants may depend badly on charge, and the example belongs to the established initialization range. It does not transfer an arbitrary higher-gap real input. A complementary infinite-packet calculation shows infinite norm whenever scalar counts grow as $n^{-\beta}e^{\sigma\sqrt n}$ with $\sigma>4\pi\sqrt a$, or at equality with $\beta<1/4$. No finite-packet infinite-norm example on an actual admissible support was obtained.

The actual-deficit branch obtained no new sign or asymptotic cap. It identified a limited computational case: for $a=3$, $D=.45$, the complete input band is scalar and the annulus output rows are $0,\pm1,\pm2$. All its arithmetic coefficients reduce to explicit Ramanujan zeta ratios. The retained [small-band script](canonical-deficit-small-band.py) is an **unexecuted diagnostic draft**. Its kernel is Taylor-truncated before matrix inversion; the displayed kernel remainder alone does not enclose the inverse error, and its sampled sign search is not a root certificate. Root made those limitations explicit and checked Python syntax without importing dependencies or running the computation. No JSON result or numerical evidence was produced. Larger input bands still need the continued nonzero-spin arithmetic coefficients and full inverse control.

## 2026-10-23: forty-second-batch wind-down

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The batch rules out a leading integrality loss from every moving two-temperature pair, extends finite integer feasibility through critical collisions, and gives an actual all-level support-norm example. It does not determine the sharp slope, provide a matching fully modular sequence, or resolve the integral-versus-real slope comparison.

All four branches and their helpers completed. Root read each completed new proof once for integration, checked the specific value-sampling interfaces, corrected a missing plus sign in the critical-point definition, and updated the result and log. Scoped checks passed for the three new notes and two changed records: 93 within-file unique equation tags, 19 new local links, balanced display delimiters, whitespace and final newlines. The diagnostic draft passed Python syntax parsing; its numerical computation was not executed. No independent proof audit or old constant scan was commissioned. The new deductions await separate review. Research is suspended at Owner's explicit request; the operational goal is to be paused after committing and pushing this batch with no subagent running.

The substantive continuation target remains a useful charge-uniform planting and integerization theorem on higher-gap input, or an asymptotic exclusion outside the now covered observation regimes. The actual canonical deficit cap remains undecided; the unexecuted small-band diagnostic cannot answer it. Growing critical grids, growing jet order and further thermal boundary regimes are distinct unresolved arithmetic directions. No continuation is authorized while the goal is paused.

## 2026-10-23: forty-third exploration batch

Owner resumed the research and then specified the resource limit: continue until approximately 2% of the weekly quota remains, taper the parallel work as appropriate, and pause only after all subagents stop and relevant changes are committed and pushed. The preceding suspension is therefore superseded. Root reread the entry and resumed two focused branches, later adding one arithmetic-neutral initialization route. A read-only account rate-limit query supplies the actual weekly remaining percentage; it was 13% at the beginning of this batch and 12% at the latest check. No usage estimate from model-token totals is substituted for that quota.

The [quantitative value reserve](quantitative-value-reserve.md) closes the charge-uniform onset missing from the earlier fixed-charge support-norm example. The accepted polynomial reserve already holds from every proportional cutoff in the successful canonical construction. At $\beta=.15$, a literal Chebyshev value grid with $\theta=.5$, mesh parameter $.1$, and multiplicity amplification $e^{2.4a}$ is paid for inside each original integer moment cell. It gives $\|F\|_{\mathcal H}\le e^{(-1.37318\ldots+o(1))a}V_a(|F|)$ for all physical evaluations and jets at once. Hahn–Banach can act on this selected grid alone; its coefficient changes need not involve the rest of the actual spectrum.

Root separately derived [uniform integer packet surgery](uniform-integer-packet-surgery.md). A derivative grid beginning at $.15a$, with mesh parameter $.05$ and squared-weight amplification $e^{1.6a}$, has right-inverse exponent $.2268123\ldots$. The actual local curvature and movement scales give a full Banach contraction criterion for signed source norm $e^{-\sigma a+o(a)}$. For example, finite integer packet changes above $a/20$ of total variation at most $e^{a/5}$, or $e^{2a/5}$ for scalar packets, are repaired by exact unit-atom movements while the rest of the prefix remains fixed. The literal raw reserve pays for all multiplicities; no hypothetical dense support is assumed.

Combining these results yields the stronger [two-grid integer theorem](two-grid-integer-surgery.md). Prepare both labeled packets simultaneously in the canonical construction. For any finite signed integer packet of total variation at most $e^{1.3a}$, with removals confined to available unselected copies, the value grid first cancels its complete source by a relative coefficient change tending to zero. Round only those changed value-grid coefficients. There is at most one rounding error of size $1/2$ per distinct value location, whose shell count is polynomial times $e^{.1\sqrt{aE}}$, independently of the exponentially larger multiplicities. Summing the physical evaluation bound gives a genuinely infinite but absolutely convergent source of norm $e^{(-.8216\ldots+o(1))a}$. The untouched derivative grid then repairs it inside its uniform contraction ball. The final spectrum has exact positive integer multiplicities, local finiteness, all-temperature convergence, full $S,T$ invariance and the original single vacuum.

This combined theorem allows positive packets anywhere in the physical cone, even at $(E,J)=(0,0)$. Root corrected an initial statement excluding that threshold: the authoritative class permits it, and $F(0,0)=-\int_0^\infty F'(E,0)dE$ is bounded in the same Hilbert norm. Such a primary has dimension $a$ and shifted gap zero; it is not a second vacuum. The theorem is an actual all-level integer modification of a prepared canonical spectrum, rather than a finite-observation witness or a real tail with unrounded coefficients. It remains within the established initialization regime and does not transfer an arbitrary higher-gap input.

The same branch obtained an actual obstruction to the naive complete-band evacuation. A scalar cell immediately below $\lambda a$ has $e^{4\pi\sqrt\lambda\,a+o(a)}$ integer units. Moving every old atom below $\lambda a$ to energy at least $\lambda a$, while preserving row counts, makes every contribution to a fixed hot thermal test have the same sign. Dividing by its exact physical Hilbert norm and optimizing the temperature gives the piecewise exponent $m(\lambda,\theta)$ in the value-reserve note. At $\lambda=.15$ and $0<\theta\le1$ it exceeds $2.35$. Thus zeroth-moment cancellation does not put that complete source into the uniform small correction ball. A signed higher-tail redistribution or a source-specific inverse is not excluded. The $e^{1.3a}$ packet theorem cannot remove the whole band with count exponent greater than $4.86$.

The small-band branch executed and then certified the earlier diagnostic. Its [new certificate](canonical-deficit-small-band.md) uses the entire shaped input band at $a=3$, $D=.45$, where no nonzero spin row occurs. A 512-bit Arb positive-form computation with 33 pivots proves the full coercivity bound $P_I>.0299I$ after its Hilbert–Schmidt kernel remainder. It encloses the exponentially small capacity, source, and complete anchor division, rather than treating a kernel tail as an inverse error. The full-MWK scalar source has exact Ramanujan coefficients and retains the $+6$ threshold adjustment. Its actual half-canonical floor deficit is greater than $123000$ on $E\in[.549,.551]$, yielding an actual all-spin deficit-moment lower witness greater than $6.1\times10^6$.

The actual scalar density remains positive on that witness interval. A separate certified statement gives negative spin-one density for the denominator-one canonical comparison at $E=1$ and $1.001$; it is not a claim about actual full-MWK spinning density. The earlier numerical positive-part quadrature is retained as explicitly uncertified comparison data. The [producer](canonical-deficit-small-band.py), [initial record](canonical-deficit-small-band.initial.json), and [interval record](canonical-deficit-small-band.certified.json) distinguish these scopes. No larger-charge parameter scan was performed, and no asymptotic cap or new gap follows from one small-charge certificate.

An additional route is exploring affine row-neutral compact seeds. The full vacuum's spin-one polar masses must be included in that neutrality: the compensator needs total masses one in each of rows $\pm1$, scalar mass $-2$, and zero scalar square-root moment, including the protected atom. These conditions cancel both the continued arithmetic constants and the actual scalar threshold. A constrained collocation pilot at $a=4$, $D=.6$, $C=1.44$ is in progress. It is not included as a certified construction in this batch; continuous residual, annulus, and exterior estimates remain to be established. The route also retains the known thin odd-spin edge issue and does not infer exterior pointwise positivity from Cardy growth.

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. Root read the four new proof notes once for integration, corrected two missing spacing-command backslashes in the combined note, and updated the result. Scoped checks passed for 78 within-file unique equation tags, 24 local links, displays, whitespace and final newlines in the four notes, together with producer syntax and both JSON records. The completed branches also performed their scoped checks; the small-band certificate was executed once in its final form. No independent proof audit or old-constant refinement was commissioned. Research remains active under Owner's quota instruction, with the arithmetic-neutral route continuing toward a concrete error-controlled candidate.

## 2026-10-23: forty-fourth exploration batch

The new [affine-neutral source](affine-neutral-seed.md) makes the full continued arithmetic matrix disappear algebraically, including the vacuum's two nonzero-spin null terms. The physical compact seed, including its protected unit atom, has scalar mass $-2$, mass one in each row $\pm1$, zero mass in other rows, and zero scalar square-root moment. Its threshold is exactly $6$, cancelling the vacuum's $-6$. Requiring the complete vacuum-plus-seed row moments of orders one and two to vanish additionally makes the arithmetic remainder decay as $M^{-5}$. These are constraints on the entire source and on its exact correction, rather than cancellation only in a right-hand side before an unconstrained inverse.

At $a=4$, $D=.6$, $C=1.44$, the retained literal seed uses polynomial profiles in $u=\sqrt{E-|J|}$ on rows $0,\pm1,\pm2$. Its 32 interior values and cubic annulus coefficients are interpreted as exact binary rational data, then projected onto the exact affine moment targets by small interval solves. The source is an ordinary finite signed measure. The polynomial representation and endpoint weights keep the scalar origin and the physical spin openings explicit.

The [continuous neutral inverse](neutral-seed-inverse.md) is now certified for this actual operator. A scalar weight $E^{-1/2}$ in the physical $L^2$ measure makes every row-mass and square-root constraint bounded. The finite cosine kernel has degree 40 and denominator cutoff 1200. All 122 Arb LDL pivots of the positive finite bilinear form pass at 4096 bits, and explicit Taylor and arithmetic tails give the full right-inverse norm below $11181$. A separate 64-subinterval Bernstein certificate bounds its entire annulus response gain below $50001$. The infinite-dimensional complement is included; neither a sampled singular value nor an unspecified inverse constant is used.

The [profile producer](affine-neutral-seed-profile.py) contracts the same interval kernel with the literal source and its exact affine projection. The full continuous interior residual norm is below $.078564$. The annulus floor is certified at every point, not just at the discovery nodes: before correction its smallest excess over $\rho_4^{(1)}/20$ is greater than $1264686$. The exact neutral inverse removes the whole residual and leaves final excess greater than $1260757$ on every annulus row. Thus the completed signed modular initializer has no continuum in $\Omega_{.6}$, retains its protected unit scalar, has zero scalar threshold, and has a positive floor on all of $\Omega_{1.44}\setminus\Omega_{.6}$. The full exterior and integral completion at this finite charge are not established; it is not a claimed element of $\mathcal U_{49}$.

The source data, discovery [LP producer](affine-neutral-seed-pilot.py), [pilot record](affine-neutral-seed-pilot.json), [literal coefficient file](affine-neutral-seed-pilot.npz), inverse producer and interval outputs are retained. The profile record hashes the exact seed, inverse certificate and full-precision kernel export. Reproduction regenerates the approximately 6.2 MB kernel matrix in a temporary directory; that intermediate is not required in the unit. The final interval inverse and profile certificates were executed by the developing branches, not rerun as a separate audit.

The [general neutral propagation theorem](neutral-seed-propagation.md) removes the qualitative inverse assumption at all larger cutoffs. At fixed $C/D=\rho>1$ and $D\ge1$, it supplies explicit bounds $\|\mathcal R_D\|\le\Lambda_\rho(D)=e^{L_\rho D+O_\rho(\log D)}$, total variation at most $\sqrt{6\rho D}\Lambda_\rho(D)\|r\|$, and annulus response at most $J_\rho(D)\Lambda_\rho(D)^2\|r\|$, with $J_\rho$ polynomial. The proof uses the real polynomial kernel bound, entire continuation in the scalar coordinate $\sqrt E$, fixed-width annulus observation intervals for every interior spin row, and an explicit Taylor–Legendre propagation inequality. A degree-two Jacobi projection estimate prevents inverse-width losses when a new outer spin row opens. Its constants are generous and are not claimed to fit the physical Cardy budget.

Root derived the [neutral exterior estimate](neutral-seed-tail.md). The regular physical kernel satisfies $|H(E,j;E',J)|\le36\pi\sqrt{EE'}$. The denominator-one vacuum term is exactly the full leading canonical density, and all other vacuum denominators have at most half its exponential action. For seed variation $V$ and absolute half-energy moment $M_{1/2}$, the exact all-spin bound is $|r-\rho^{(1)}|\le36\pi\sqrt E M_{1/2}+4(\zeta(2)-1)A^2\cosh(A/2)$, where $A=2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})$. Outside $\Omega_{\beta a}$, $A\ge4\pi\sqrt\beta\,a$ and $M_{1/2}\le\sqrt{2\beta a}V$. A strict compact-seed variation rate below $4\pi\sqrt\beta$ therefore pays the full canonical exterior envelope uniformly over every output energy and spin. The same variation bound supplies the compact annulus's cell-mass upper budget, so the existing global integer transfer applies once an exact empty interior and fixed positive annulus floor are supplied. At $\kappa=.15,\beta=.36$, an unbounded family satisfying these conditions would imply $\gamma_{\mathbb Z}\ge23/240$. The unbounded family remains unproved.

For the certified $a=4$ seed, the projected source has $V<1.377421\times10^9$ and the implicit exact correction adds less than $900\sqrt6$ in variation. Thus $V_*<1.378\times10^9$ for the actual corrected seed, and the new exterior estimate applies to it directly. Its error is eventually small relative to the canonical reference at this fixed charge. This does not remove the finite startup problem, does not assert pointwise positivity in the thin odd-spin edge layers, and does not turn one finite value of $a^{-1}\log V$ into an asymptotic rate.

A separate full-spectrum calculation sharpens the old infinite-packet norm obstruction. The [fixed-spin thermal theorem](fixed-spin-packet-capacity.md) proves $Q_J(y)\sim\sqrt{y/(2a)}e^{2\pi a/y}$ at every fixed charge and spin, with a Gaussian extension uniform for bounded $Jy^{3/2}$. Exact Fourier projection isolates the major cusp $|x|\le\sqrt3y$; every other fundamental-domain image has height at most $1/(4y)$ and is exponentially smaller. The full vacuum quartet remains in the derivation. The needed general context was checked against the primary Pal–Sun abstract, but the canonical normalization and proof are written out rather than imported as a short-window Tauberian claim.

Consequently a critical scalar packet with counts $\lceil A n^{-p}e^{4\pi\sqrt{an}}\rceil$ can be contained in a positive modular spectrum only if $p\ge1$, and $A\le1/2$ at $p=1$. The full planting norm on any actual reference is infinite when $p<1$, and at least $2A$ when $p=1$. To obtain the norm statement, a hypothetical bounded relative correction gives a homogeneous modular signed spectrum with no vacuum; its fixed-spin thermal coefficient is only $O(y^{-1})$, which cannot absorb the packet-to-reference divergence. This improves the earlier spin-summed critical-power obstruction $p<1/4$ and retains all angular information needed for exact spin projection. It is a fixed-charge capacity statement, not a gap bound.

The complementary [infinite inclusion theorem](infinite-packet-inclusion.md) uses the actual canonical integer recursion directly. Scalar null factors give a uniform density lower bound $c_K e^{4\pi\sqrt{aE}}$ from $E\ge Ka$, and the accepted variation inequality gives raw scalar cell reserve $c_KL^{-1}(a+L)^{-4}e^{4\pi\sqrt{aL}}$. This pays any prescribed unit-spaced scalar packet at coefficient $q\sqrt a$, $q<4\pi$, with arbitrary fixed polynomial power and subexponential amplitude in charge. It also pays critical coefficient $4\pi\sqrt a$ when $p>5$ and $A_a=o(a^{p-5})$, including any fixed amplitude. Integer-mass endpoint choices avoid the prescribed locations; all cell moments and masses remain unchanged, so the entire infinite packet is retained in an actual integral modular spectrum with the old gap and unit vacuum. The sufficient power $5$ is not a sharp boundary. The remaining critical-power range and the primary-gap problem are unresolved.

During this batch Owner added a local 01:00 deadline and requested more parallelism while retaining the earlier quota and shutdown order. At local 23:09 the read-only quota query showed 10%; at 23:15 it showed 9%. Root increased parallel work on distinct tasks: a fixed cubic $a=8$ successor with adaptive continuous constraints, an independent richer annulus representation at that same charge, an actual finite exterior startup obstruction, a sharp asymptotic source-control route, and growing critical observation order. The general inverse and a later finite $a=8$ inverse calculation support those routes. No charge grid or old decimal-constant refinement was commissioned. Overall wind-down is planned at approximately 3% remaining or local 00:40, whichever arrives first, to finish stopping agents, committing, pushing and pausing before the requested limit.

The completed [exterior startup calculation](neutral-exterior-startup.md) also identifies a real limitation of the same $a=4$ initializer. For each of rows $\pm3$ and every allowed first endpoint $V\in[3.5,4]$, the nonnegative polynomial $(1-\sqrt{E-3})^{4096}$ has a certified moment in $(-35654.463,-35473.316)$. The finite source moment is $-35563.88976946\ldots$; its complete arithmetic and Taylor moment error is below $.486$, the unknown exact inverse correction contributes uncertainty below $90.088$, and the endpoint error is below $10^{-2169}$. Thus an unmodified positive replacement matching degree $4096$ or higher is impossible on that first absent row, regardless of endpoint. A compensator must supply more than $35473.316$ in the witness moment on each row. The result does not exclude lower-degree designs, other startups, or the large-charge criterion. No lower-degree scan was commissioned.

The physical bracket is unchanged. The completed batch now supplies an actual exact finite-charge annulus, a computable neutral inverse, a source-dependent exterior budget, a certified startup obstruction, and paired fixed-spin infinite-packet capacity results. Root read each new proof once for integration and kept finite certification separate from the still missing asymptotic family. Research continues under Owner's quota and time limit; no completion of the sharp-gap objective is claimed.

## 2026-10-24: forty-fifth exploration batch

The next fixed-charge construction separates polynomial representation from continuous certification. At $a=8$, $D=6/5$, $C=72/25$, the compact source has rows $0,\pm1,\ldots,\pm5$, while the interior contains only rows $0,\pm1,\pm2$. The original cubic annulus model has $120$ coefficients and $115$ finite equations, leaving five free directions. Adaptive constraints produce a candidate with a certified whole-annulus floor, but its complete residual norm remains below only $1.7583283\times10^7$. That source is preserved as a diagnostic; the available uniform correction estimate does not certify its final annulus positivity.

The [degree-six annulus model](neutral-rich-annulus.md) adds eighteen directions without changing the full vacuum, protected unit or nineteen exact affine constraints. It has $138$ coefficients and the same $115$ discovery equations. Literal floating data are interpreted as exact binary rational numbers, and elementary polynomial integration projects them onto the exact row moments and scalar square-root condition. Its source variation is below $2.946304\times10^{18}$. The retained raw pilot, adaptive record, independent source budget and stationary-point diagnostic distinguish discovery data from continuous certificates; no charge grid was run.

The [shared profile producer](neutral-a8-profile.md) uses $4096$-bit Arb, cosine degree $100$ and denominator cutoff $1200$. Exact Ramanujan ratios handle every scalar-index arithmetic entry; interval Kloosterman sums and the actual contracted signed source moments bound the remaining denominator tail. The complete polynomial field is bounded on every annulus row by Bernstein coefficients, with midpoint square-root expansions at the spinning edges. Exact squared-polynomial integration and norm bounds enclose the entire interior residual. The degree-six source has full residual norm below $398826.786$ and annulus excess above $\rho_8^{(1)}/20$ greater than $1.52097849749\times10^{14}$.

The separate [charge-eight neutral inverse](neutral-seed-inverse-a8.md) includes all new spin rows and the infinite-dimensional complement. It uses cosine degree $88$, a $622$-dimensional full-band basis, a $355$-dimensional interior range and $8896$-bit internal arithmetic. Arithmetic midpoint radii are bounded explicitly as a full operator perturbation. All $355$ interval pivots pass at squared singular target $3\times10^{-15}$; the full remainder is below $4.84223\times10^{-10}$. The actual right-inverse norm is below $18420266$. Six continuous annulus Bernstein comparisons, followed by the complete output perturbation bound, give actual gain below $100895719$.

Applying that exact inverse to the degree-six source clears the entire interior and leaves annulus excess greater than $1.1185\times10^{14}$. The correction variation is below $2.47268\times10^{13}$, and the corrected compact source has variation below $2.946329\times10^{18}$. The single protected atom at shifted energy $1.2$, the zero scalar threshold and every affine moment survive. This is a second exact finite-charge signed modular initializer, alongside $a=4$. Its full exterior integer startup is not established, and the two finite variation values are not an asymptotic estimate. The inverse ran once in its final form on one thread, for about twenty-one minutes with observed memory below $1.3$ GB. Its final JSON includes the literal source, profile and arithmetic-cache hashes; an obsolete partial record was removed with `trash` after the final record absorbed it.

Root extended [neutral exterior control](neutral-seed-tail.md) with a necessary variation scale. Integrating the exact cleared scalar equation on $[\kappa a-1,\kappa a]$ gives $V_a\ge c_{\kappa,\beta}a^{-1}e^{4\pi\sqrt\kappa\,a}$: the leading complete vacuum mass has that rate, the higher-denominator vacuum has half that rate, and the integrated physical compact-source response is at most a fixed multiple of $V_a$. Thus the proposed exact family must have variation rate at least $4.866934411\ldots$ and strictly below the sufficient exterior cap $7.539822369\ldots$. This does not show the lower rate is attainable.

The [explicit scalable donor](neutral-source-variation.md) supplies complete row neutrality through $N=\lfloor a\rfloor$ and scalar square-root neutrality at variation rate at most $2\log25<6.438$. Second-kind Chebyshev reproducers at the two imaginary scalar vacuum arguments and the real null-row argument include every polar term and the protected atom. The actual continuous density vanishes at its donor endpoints. Its full arithmetic tail above the fixed denominator cutoff $20$ has rate at most $2+4\log2<4.773$. A separate construction imposes the original degree-two constraints on all rows using outer collars at polynomial variation cost; those collars have a genuine full-null canonical floor. That projection introduces an interior response and does not preserve an existing empty band. Conversely, growing complete neutrality of order $N/a\to\lambda$ forces variation rate at least $\lambda\operatorname{arcosh}(1+2/\beta)$, excluding $\lambda\ge2.936535\ldots$ under the required strict cap.

The follow-up [donor residual calculation](neutral-donor-residual.md) prevents a misleading interpretation of its small retained Chebyshev coefficients. Exact Chebyshev–Bessel coefficients and a complex ellipse estimate give complete compact-source field rate at most $4.111826$ throughout the inner shaped band. The complete vacuum still has the larger rate $4\pi\sqrt{.15}$, so the actual interior residual has exactly that rate both uniformly and in the weighted inverse norm. The proof retains the high-denominator arithmetic tail, both null rows, all output spins and the singular scalar-origin weight. The small partial reproducing sum does not bound the omitted complex vacuum evaluation by the same rate.

Root then derived a [bulk annulus obstruction](neutral-donor-annulus.md) for that exact donor. The Christoffel–Darboux formula isolates its leading oscillation on the fixed scalar interval $E/a\in[.161,.17]$. The two polar interpolation roots differ by $O(a^{-1})$, but their leading amplitude ratio has modulus strictly below one, so no sparse charge sequence cancels the oscillation. Its actual variation rate and negative scalar mass rate are $v_0=2\log|\zeta|=6.29922415\ldots$. The complete induced field on that interval has rate at most $4\pi\sqrt{.17}<v_0$, so the negative mass survives in the full modular signed density. Any homogeneous neutral compact correction making the interval nonnegative must itself have variation rate at least $v_0$. The result excludes a smaller perturbative repair of this donor, while allowing a leading-order redesign that cancels part of the original source and changes the final variation.

On the arithmetic side, the [linear critical-grid theorem](linear-critical-grid-witness.md) extends exact integer feasibility to $p$ thermal and $q$ positive angular critical nodes with $p+2q\le\eta a$ at any fixed base height $0<t<1$, bounded scaled extent and gap ratio $\kappa<t^{-2}$. It permits every collision and Newton–Hermite limit. An exact positive periodized vacuum density gives the source; symmetric-polynomial inversion bounds the growing confluent coefficient map without node separation; a polynomial reserve on actual integer spin rows supplies the finite-charge Gram bound. The full source and reflected errors remain exponentially small after all growing divided differences. An explicit triangular energy derivative controls the final integer rounding repair. The witness has $O(a^3)$ support pairs, a protected unit scalar and exponentially small energy movements. This is a finite-observation obstruction to arithmetic exclusion, not a full modular spectrum. The self-dual endpoint and larger regimes remain separate tasks.

Root read every new proof once for integration, corrected the missing plus sign in the critical-point formula and several mathematical spacing transcriptions, and upgraded the richer source record after the actual inverse completed. Developing branches performed their scoped artifact checks; the root checks concern integration, references and saved certificate dependencies rather than an independent proof audit. The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The weekly quota moved from $7\%$ to $6\%$ during this work. Research remains active under Owner's approximately $2\%$ quota limit and local 01:00 deadline, with work on the self-dual endpoint, the annulus cone and source-specific correction cost continuing.

The completed batch contains $31$ scoped files: eight Python producers, nine JSON records, three literal coefficient archives and eleven Markdown records. Integration checks passed for $148$ within-file unique equation tags, $79$ local references, display delimiters, whitespace and final newlines. Every producer parsed and every JSON record decoded. The literal cubic and richer-source hashes, richer profile hash and shared inverse/profile arithmetic-cache hash agree. No old certificate was rerun and no independent audit was commissioned. The remaining live branches are excluded from this completed batch.

## 2026-10-24: forty-sixth exploration batch

The [thermal self-dual theorem](self-dual-critical-grid.md) removes the missing reflected margin at height one by changing the matching problem. The positive periodized density is matched to the exact $S$-vacuum transform at the original temperatures and their precise reciprocals. These form one confluent multiset of at most $2p$ nodes, even through reciprocal coincidences. Its exact polynomial reserve permits $p\le\eta a$, protected gap $\kappa a$ for any fixed $\kappa<1$, positive integer multiplicities and exponentially small final energy movements. Since the constraints are thermal, the whole finite witness can use $O(a)$ scalar primaries. Both primary terms and both vacuum null factors are retained.

The general angular endpoint initially lacked a uniform frame for the original grid together with its rationally reflected grid. The new [reflected-grid interpolation proof](self-dual-grid-frame.md) closes that step and extends the result to an entire fixed small physical rectangle around $i$. In physical coordinates $v=y-1,x$, let $P(v)$ and $Q(x)$ be the original thermal and angular jet polynomials. Clearing the exact $S$ denominators gives $P_R,Q_R$. The two products $A=QQ_R$, $B=PP_R$ annihilate both jet schemes, have total degrees at most $3\deg Q$ and $3\deg P$, and have uniform nonzero bounds on the corresponding faces of a fixed small bidisc. No factor divides by a node separation.

An explicit determinant of polynomial divided differences gives a double-Cauchy interpolant of degree at most $3(\deg P+\deg Q)-2$. An elementary identity reduces its error to analytic multiples of $A,B$ by two ordinary Cauchy formulas. Its scaled coefficient sum is bounded by $256^{\deg P+\deg Q}$ times the analytic norm. This is the needed uniform control through arbitrary collisions and exact relations. A brief primary-source search located the Cauchy–Weil background in [Berenstein–Yger, Section 2](https://www.math.u-bordeaux.fr/~ayger/ehren.pdf); the final lemma is proved directly and does not assume a multivariate residue or resultant estimate.

The analytic dual estimate transfers to low Taylor coefficients of the actual primary feature. A degree-$\lfloor\varepsilon a\rfloor$ energy quadrature on actual integer spin rows then gives a full finite-charge Gram bound. Its analytic Taylor remainder is paid by choosing a sufficiently small physical bidisc before the fixed order-to-charge ratio. The physical energy Jacobian is the exact invertible multiplier $-2\pi y$ on the reflected jet space, so the same frame controls integer rounding repair. Consequently every colliding Cartesian thermal/angular grid in that fixed rectangle, with $p+2q\le\eta a$, has an exact finite integer witness with protected gap $\kappa a$, $O(a^3)$ support pairs and exponentially small movements. Bounded critical coordinates are only a corollary; the allowed critical extent can grow as $\sqrt a$. No all-level fixed-charge limit is obtained, and the physical bracket does not change.

The [neutral annulus cone](neutral-annulus-cone.md) gives the exact continuous feasibility criterion missing from interior surjectivity. Use the original positive completed band operator, its Schur complement, and the band-preserving lift. After lifting, every row-moment and square-root constraint is a bounded annulus functional. The scalar mass is justified by the interior equation and the actual $O(\sqrt E)$ scalar-output behavior, rather than by treating the scalar constant as a Hilbert vector. The resulting inverse constraint modes span a finite-dimensional space whose orthogonal complement is precisely the neutral annulus response range.

A uniformly positive homogeneous barrier exists exactly when that mode space contains no nonzero nonnegative function. For an affine initializer, uniform strict excess over a prescribed floor is equivalent to a strictly positive intrinsic budget against every nonzero nonnegative mode. Finite-dimensional convex separation and continuous nonnegative bumps prove both directions, followed by the exact lift. Positive definiteness ensures inversion but supplies no sign for these modes. An analytic scalar Neumann-series example excludes nonnegative nonzero homogeneous barriers for $C\le1/(4\pi)$; those bands also cannot contain the required spin-one affine source. The useful large-cutoff mode signs remain unresolved.

The [source-specific donor obstruction](neutral-donor-inverse-cost.md) supplies an actual inverse loss. Pair the explicit full residual with the unit-origin order-$32$ Bessel window at $D=.15a$. The complete canonical pairing has fixed sign and rate $R_0-4\pi\kappa$, where $R_0=4\pi\sqrt{\kappa(1+\kappa)}$. Energy-dependent Chebyshev–Bessel estimates bound the donor's absolute weighted pairing by rate $\log25$, strictly smaller; the full vacuum remainder is smaller as well. Thus the actual residual retains the canonical pairing, without an undetermined inverse Schur remainder. Exact neutrality forces any compact repair to carry that pairing through the exterior window tail of size $e^{-4\pi\kappa a}$. Its variation and weighted source norm must have rate at least $R_0=5.2192057\ldots$, forcing inverse amplification rate at least $.35227\ldots$. This is below both the stronger annulus-repair lower rate $6.299224\ldots$ and the sufficient exterior cap $7.539822\ldots$.

The same note derives the intrinsic affine budget directly from polar inverse prices: it is minus the real sum of all four vacuum prices and the protected unit price. In the threshold direction this is $6+t(P_C^{-1}\rho_{\rm MWK})-\zeta_C(D)$. The protected atom price decays exponentially at the proposed cutoffs, so the full-vacuum inverse pairing remains decisive. Its known decomposition still allows a Schur remainder of the same exponential order as the explicit term; no definite sign is inferred.

The separate [window price collapse](neutral-window-price-collapse.md) rules out a tempting way to generate more positive modes. Every admitted odd Bessel or tilted thermal window, after the exact exterior response is eliminated, equals its value at zero times the same inverse threshold mode. Zero-origin windows give zero. Thus changing order, cutoff or tilt cannot repair the sign of that mode or generate another row-moment direction. The derivation pairs ordinary inverse columns including their direct atom and never applies an inverse to the non-Hilbert scalar constant. Other constraint directions and the large-cutoff positive cone remain open.

Root read the completed notes once for integration and developed the polynomial-generator interpolation route with its branch. No new numerical scan or independent proof audit was commissioned. The exact $a=8$ certificate from the preceding batch remains unchanged. The result summary now distinguishes the completed self-dual frame, the exact feasibility cone, the necessary source-specific inverse cost and the unresolved asymptotic signs. The weekly quota was $5\%$ at local 00:24. A final focused check of finite exterior integer startup for the charge-eight initializer is continuing under a local 00:45 hard stop; all other completed branches have stopped. The overall task will be paused before Owner's 01:00 deadline after stopping any remaining branch and committing and pushing the final related changes.

The seven-file completed batch passed its scoped integration check: $91$ within-file unique equation tags, $34$ local references, balanced display delimiters, whitespace and final newlines. Only the five new proof notes and the two changed records were included. No old certificate or proof was rechecked.

## 2026-10-24: forty-seventh-batch wind-down

The last focused branch established [actual exterior moment positivity at charge eight](neutral-a8-startup-moment.md), retaining the exact corrected seed bound $V_*<2.946329\times10^{18}$ and every vacuum denominator. On rows $|J|\le5$, the entire exterior has canonical numerator ratio above $.0852801$ and full relative error below $1.145\times10^{-5}$, hence is pointwise positive. On each first opening cell of every row $|J|=j\ge6$, write $E=j+u^2$ and use the positive increasing measure weight $W_j(u)=2e^{2\pi\sqrt8\sqrt{2j+u^2}}\sinh(2\pi\sqrt6u)/(2\pi\sqrt6u\sqrt{2j+u^2})$. The exact numerator is bounded below by $(c_0u^2-\epsilon_j)w_j$, with $c_0>39.468$ and $\epsilon_j\le\epsilon_6<3.887\times10^{-6}$.

The branch first obtained a low-degree reserve from Markov's inequality. Root supplied the stronger Gauss–Legendre argument: a $41$-node rule integrates every nonnegative degree-$80$ polynomial and its product with $u$ exactly. Its smallest node is at least $h/(41\cdot42)$ by the endpoint derivative bound for the Legendre polynomial. Jensen's inequality then bounds the second moment from below, and monotone-weight covariance preserves the bound for $W_j$. Every allowed first-cell endpoint with $h^2\in[1/2,1]$ has signed margin greater than $2.7684\times10^{-6}$ and variation reserve greater than $1.8789\times10^{12}$. Integer-mass endpoints exist in that interval; the accepted unit-design theorem requires reserve only greater than $1/2$, so each original cell admits a positive degree-$80$ integer moment replacement with inset. The full continuum after that first cell is pointwise positive as well.

Root further proved a growing-degree extension without another computation. Both terms of $j^4\epsilon_j$ decrease for $j\ge6$. Taking $n_j=\lfloor41j/6\rfloor$ and $k_j=2n_j-2$ therefore preserves at least $(6/j)^4$ times the degree-$80$ signed margin. The resulting raw reserve is bounded below by a constant times $e^{8\pi\sqrt j}/j^{17/2}$, increasing from a value above $10^{12}$. Thus every original opening row admits a positive unit design at a degree growing linearly with spin, starting at degree $80$.

This does not complete integerization. Earlier complete modular repairs must fit the explicit moment margin on every later cell. The accepted generic repair estimate contains an inverse factor $e^{C_1C_L}$, and its finite startup constants have not been paid by the new degree schedule. Positivity of the original cells does not bound the sum of those later corrections. The note records that exact missing inequality, rather than treating a large raw reserve as a complete error budget. A $256$-bit elementary interval record certifies the strict initial constants and hashes the actual charge-eight inverse; no inverse rerun or charge scan was performed.

All subagents and helpers have completed and stopped; the final live-agent check found no running child. Root read the new proof once, integrated the degree extension and updated the result. The task remains mathematically unresolved: $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$, with no matching sequence or equality theorem. The strongest new constructive evidence is the exact charge-eight neutral initializer and its original growing-degree exterior moment reserve. The main remaining construction problem is a charge-uniform positive annulus and total-variation budget after exact correction, or a decisive inverse-cone obstruction; the finite integer startup has its separate cumulative-repair requirement. On the arithmetic side, a fixed physical rectangle around $i$ now admits linearly growing colliding grid witnesses, so a useful exclusion must exceed that covered information regime or control a genuinely all-level limit.

Owner's later local 01:00 deadline governs this wind-down. The read-only weekly quota query still showed $4\%$ at local 00:50, so the earlier approximate $2\%$ target was not reached before final synchronization. No claim of quota exhaustion is made. After the stopped-agent check, the related final changes are to be committed and pushed, then the operational goal is to be paused before 01:00. Further research requires Owner to resume it.

The final five-file scope passed $17$ unique equation tags, eight local references, display and whitespace checks, Python syntax parsing, JSON decoding and the inverse dependency hash. The reference checker was adjusted to ignore mathematical function notation before checking Markdown links; this was a checker false positive, not a broken research reference. No numerical certificate was rerun. All three new startup artifacts and the two updated records are included in the final commit scope.

## 2026-10-25: forty-eighth exploration batch

Owner cleared the preceding paused goal and started a new active exploration goal for the same unit. Root reread `ENTRY.md` in full, checked the current clean worktree and accepted problem, and resumed from commit `2380850`. The preceding turn made progress by finishing and synchronizing the prior batch; the old local deadline had already been met. The renewed exploration has no new token or time limit. Following the entry's direction, three distinct routes investigated the full neutral source optimization, new inverse constraint information, and the actual all-level limitation of the finite integer witnesses. No old certificate was rerun or independently audited.

Root proved the [universal compact-source variation obstruction](neutral-universal-variation.md). Every affine-neutral source clearing the shaped interior at $D=\kappa a$, with compact support in $\Omega_{\beta a}$, has final total-variation rate at least $4\pi\sqrt{\kappa(1+\kappa)}$. The proof subtracts an explicit physical affine reference of variation eight and applies the unit-origin window identity to the resulting homogeneous neutral measure. Its interior pairing is dominated with a fixed sign by the complete vacuum saddle at $E/a=\kappa/(1+\kappa)$, while its exterior window has scale $e^{-4\pi\kappa a}$. A refined weighted estimate keeps the entire higher-denominator vacuum below the main saddle for every fixed $\kappa>0$. All physical spin rows and the integrable scalar origin are included. The window is never paired with the exponentially growing vacuum over the infinite exterior. The theorem concerns the final source after donor-correction cancellation and assumes no annulus positivity. Therefore the strict sufficient exterior budget requires $\beta>\kappa(1+\kappa)$; at the proposed ratios the necessary rate is $5.2192057\ldots$, below the still-unproved sufficient cap $7.5398223\ldots$.

The [complete variation criterion](neutral-source-minimization.md) replaces separate donor, inverse and annulus budgets by one exact problem. Its primal is the total variation of the final compact source, constrained to an empty interior, prescribed affine moments, protected integer atom and positive annulus floor. It attains its minimum in ordinary finite measures whenever feasible. Weak-* separation and the accepted ordinary inverse give an exact dual with $w\ge0$ on the annulus and $\|w+H_C^*w+L^*\eta\|_\infty\le1$. The finite-rank continued arithmetic and scalar completion terms cancel into the multipliers, so the final dual contains only the convergent regular kernel and the complete vacuum quartet. It retains every cancellation in the final seed, rather than adding two large variation norms.

The same note closes the measure-to-density interface. At any smaller fixed positive canonical floor, smooth positive response atoms on their actual spin rows and restore the finitely many inverse moments with small interior bumps paid from the freed floor. The ordinary inverse's correction kernel maps the mass-bounded weak-* approximation to $L^1$ convergence. Thus the total variation increases by an arbitrarily small amount, the interior remains exactly empty, and the protected atom has exactly its prescribed integer multiplicity. Scalar-origin compactification is handled without assigning a Hilbert norm to the scalar constant, and singleton outer rows are excluded from the measure problem. No uniform smoothing resolution is asserted or needed for the existential construction. A strict subcap upper bound for the whole dual is therefore equivalent, up to floor reduction, to the needed initializer family. Such an upper bound remains unproved.

The [square-root inverse price](neutral-cone-asymptotic.md) gives a constraint direction independent of all projected odd thermal windows. For $g_J(E)=\mathbf1_{J=0}\sqrt E$, the full inverse capacity $t_C=\langle g,P_C^{-1}g\rangle$ is continuous, strictly increasing and diverges at least as $C/\log^2C$. A scalar Gaussian trial has exact all-denominator quadratic form; elementary totient averaging cancels its constant $12$ and gives the required small energy before truncation to the actual band. This lower bound is for the full all-spin inverse, even though the trial uses one row. Rank-one congruence then proves that $12$ is the smallest scalar completion coefficient giving positivity uniformly in the cutoff. There is a unique $C_*\in(1/(4\pi),1/4)$ at which the uncompleted canonical operator develops its one negative direction.

The square-root inverse price has scalar-origin coefficient $1-12t_C$ but positive scalar square-root pairing $t_C$. It therefore has both scalar signs for every $C>C_*$. Analytic continuation and the threshold price's nonzero origin value make these two price directions independent on every annulus. The sign regions have not been localized to a fixed fraction of the growing outer cutoff. Thus this supplies new actual mode information, but does not decide the useful annulus cone or its affine budgets.

The [vacuum-transform matching ceiling](integer-all-level-limit.md) identifies a concrete obstruction to continuing the current sufficient finite-witness system. Its exact inverse Laplace density is a positive second difference of $I_0$ functions, with positive mass arbitrarily near zero and both vacuum null factors retained. An explicit Chebyshev polynomial nonnegative above the proposed gap has a negative target moment after the entire unbounded tail is bounded. For fixed $0<\kappa<1$, matching derivatives through $2\lceil\lambda_\kappa a\rceil+1$, with $\lambda_\kappa=\pi\sqrt{(\kappa+8/\kappa)/\kappa}$, is therefore impossible even for positive real measures. The same separator gives an exponential lower bound on the normalized analytic target defect. Exact zeroth and first moments already give fixed-charge tightness, so the unchanged system becomes finitely infeasible before an all-level limit can exist. Genuine crossing still allows a nonzero homogeneous term $H(y)=y^{-1}H(1/y)$; constructing that term with positive integral spectral data remains open.

Root read each new derivation once for integration, restored an omitted additive sign in the tail estimate, and corrected the result summary's ambiguous reference to the charge-four negative startup moment after the separate charge-eight positive result. The source and charge-eight certificates themselves were unchanged. Inline math formatting in the variation note was repaired by its branch. The four new notes passed scoped checks for $81$ within-file unique equation tags, $27$ local references, math delimiters, final newlines and whitespace; the tracked diff passed `git diff --check`. No numerical producer was required for these analytic results.

The bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. Neither a matching sequence nor equality of the real and integral slopes has been proved. The next constructive target is a strict upper bound for the full arithmetic-free variation dual, or a feasible primal family with the same cap. The arithmetic continuation must permit a nonzero homogeneous correction instead of driving the auxiliary vacuum-transform defect to zero at all orders. All branches in this batch have finished; the exploration goal remains active.

## 2026-10-25: forty-ninth exploration batch

The preceding goal turn made progress by deriving and synchronizing the complete neutral variation problem, new inverse-price information and the finite vacuum-transform ceiling. This batch continued from clean commit `88f55eb`, with the entry reread in full. Three branches pursued the positive-annulus dual, localization of the new inverse price and a homogeneous correction for actual integral spectra. Root separately reconsidered which compact-source constraints the exterior argument actually needs. No unchanged numerical certificate was rerun.

The resulting [one-threshold variation theorem](threshold-source-variation.md) enlarges the construction class substantially. The accepted full physical kernel, including continued coefficients and the scalar rank completion, has a bound polynomial in source energy with only a logarithmic cutoff factor. The full vacuum's continued contribution is uniformly $O(\sqrt E)$ in the output spin. Therefore the same all-energy exterior envelope follows from a strict final-source variation rate below $4\pi\sqrt\beta$ whenever the compact source has only its actual threshold fixed to $t(\chi)=6$. Row-by-row mass neutrality and scalar square-root neutrality are sufficient auxiliary choices, but are unnecessary for this exterior estimate. The complete vacuum threshold remains $-6$, the vacuum coefficient remains one, and all other vacuum denominators stay in the error bound.

The enlarged compact-measure problem attains its minimum when feasible. Its exact dual has $w\ge0$ on the annulus and $\|w+R_C^*w+\eta c\|_\infty\le1$, with one scalar multiplier. The objective includes the protected integer atom, full MWK density, desired floor and threshold target. The earlier measure-to-density argument applies with one moment repair and arbitrarily small variation loss after a fixed floor reduction. Unbudgeted strict feasibility reduces to one moment against the actual threshold inverse price $\zeta_C$: both signs on the annulus permit any scalar target; a one-sided sign imposes the corresponding strict floor inequality. The larger problem is no longer arithmetic-free, but it avoids the growing affine constraint family. Its required subcap upper bound remains unproved. At $.15,.36$, a successful family would still imply $\gamma_{\mathbb Z}\ge23/240$ through the accepted integer transfer.

The [positive-annulus obstruction](neutral-dual-bound.md) applies directly to this larger class. For $\kappa<b<\min(\beta,\kappa/(1-\kappa))$, it proves final-source variation rate at least $4\pi\sqrt{b(1+b)}$. The exact test $aqU_{ba}-\partial_bU_{ba}$ combines an odd window with its cutoff derivative. Choosing $q$ between the vacuum-action derivative and the annulus-action derivative makes the test negative at the actual interior vacuum saddle and positive on the cold annulus. Clipping near the turning point and at the infinite tail costs only $e^{-4\pi ba+o(a)}$ in the full source pairing. The complete compact vacuum pairing has a definite leading sign, with every higher denominator exponentially smaller. The uncut source pairing is exactly the polynomial threshold term; the exponentially growing full vacuum is never paired with the noncompact window.

At the endpoint this gives $4\pi\sqrt\kappa/(1-\kappa)$ whenever $\beta\ge\kappa/(1-\kappa)$. In all cases, a strict exterior cap requires $\beta>\kappa/(1-\kappa)^2$. At the proposed ratios the necessary variation rate is $5.7258051896\ldots$, versus the sufficient cap $7.539822369\ldots$, and the necessary outer cutoff is $\beta>60/289$. The available interval remains nonempty. This is an obstruction to the compact-source budget method, not a new universal primary-gap upper bound. A helper also found a weaker thin odd-spin annulus obstruction; it does not improve the retained bound.

The [explicit scalar null seed](neutral-price-localization.md) gives a different structural result. Its Mellin transform is $2^{-q}\zeta(-2q)q^2[\Gamma(q)-\Gamma(-q)]$, and its real-space expression is an elementary arithmetic sum plus a square-root counterterm. Poisson summation cancels that counterterm exactly; a derivative bound of order $(N!)^{3/2}$ yields the tail $O(e^{-cE^{1/3}})$. Its ordinary mass vanishes, its square-root moment is nonzero, and its completed modular measure vanishes on every physical spin row, including the threshold. The accepted scalar scattering identity supplies the zero scalar quadratic form, and positivity under compact exhaustion extends it to the full operator.

Truncating that null seed proves $t_C=\langle g,P_C^{-1}g\rangle\ge e^{c'C^{1/3}}$, excluding a polynomial capacity upper bound. Adding a multiple of the full decaying seed changes the square-root moment without changing the spectrum, ordinary row masses or threshold, with only polynomial variation cost relative to a compact input. This operation loses compact support. Neither exponential-in-$C$ growth nor a matching capacity upper bound is proved, and the desired inverse-price signs on a macroscopic annulus remain unlocated. The result explains why some compact inverse constraints can be expensive even when they are removable by a harmless noncompact tail.

The [homogeneous scalar compensation theorem](homogeneous-transform-repair.md) treats differences of two actual integral modular spectra with the same charge. It uses [Perlmutter's equation (3.18)](https://arxiv.org/html/2610.31413v1#S3.SS3) as an explicit external premise, not as a newly accepted unconditional theorem for the problem's entire class. If the first scalar difference is positive at $g$, no scalar coefficient is negative before $B>g$, and the signed cumulative count beyond that band is bounded by $K(1+E)^P$, the new moving-Mellin-line argument gives $g\le C_\Gamma[P+3+\log(16(P+3)2^PKg^P)/\log(B/g)]^2$. It chooses the line from the actual counting constants and does not assume the paper's separate fixed-line non-cancellation hypothesis.

A fixed proportional positive band consequently forces $K\ge g^{-P}e^{c\sqrt g}$ at fixed $P$. With charge-polynomial $K$, fixed $P$ and $g=\kappa a$, a negative scalar level must instead occur within $O(\sqrt a\log a)$. The existing coupled-tail construction supplies neither uniform $P,K$ nor that positive band, so it is not contradicted. The paper's separate statistical and exceptional-gap assumptions are not promoted to a gap bound here; its explicit qualification concerning known large exact degeneracies is recorded. Root consulted the primary source to confirm the formula used in this new application.

Root read the four new derivations once for integration and restored two omitted additive signs in the window note. The result summary now distinguishes the enlarged one-threshold problem, the sufficient arithmetic-free subclass, the necessary annulus cost and the remaining upper-bound problem. The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. No matching sequence or sharp value has been obtained. All branches and helpers have completed, and the exploration goal remains active.

Scoped checks passed for $84$ within-file unique equation tags and $22$ local references in the four new notes, together with math delimiters, whitespace and final newlines. The result and research-log links resolve, and `git diff --check` passed. These analytic additions required no numerical producer. The six related files form this batch's commit scope.

## 2026-10-25: fiftieth exploration batch

The preceding turn made progress by deriving and synchronizing the one-threshold compact-source criterion, positive-annulus cost and explicit null seed. This batch began from clean commit `9b0d3b3`, with `ENTRY.md` reread in full. The team pursued the actual positive-response budget, threshold-price information and a genuine local integer limit. A fourth route examined whether growing window order supplies a qualitatively stronger positivity obstruction. Root developed a further self-dual jet compactness theorem from the local-limit result. No unchanged numerical certificate was rerun.

The [fixed-ratio compact anchor](compact-threshold-variation.md) removes a concrete support obstacle. For every fixed $C/D=\rho>2$, an actual unit-threshold density can be supported in $\Omega_C$, have zero complete response on $\Omega_D$, and have $Q(\theta_D)=\mathfrak c_D^{-1}(1+o(1))$, where $\mathfrak c_D=e^{-8\pi D+o(D)}$ is the intrinsic capacity. Its variation rate is at most $8\pi+\eta$ for any prescribed fixed $\eta>0$, or $8\pi$ under a diagonal parameter choice. The proof uses Bessel order $n=\lfloor\epsilon D\rfloor$. Its part beyond the target band gains exponent $\epsilon\log(\rho-1)/2-\epsilon^2/(8\pi)>0$ over the intrinsic scale. Exact interior elimination and energy Cauchy--Schwarz make the truncated threshold and energy relatively accurate, rather than merely small in an unrelated norm.

The anchor's near-turning quotient pays $F(\epsilon)=\epsilon[1+\log(2\pi/\epsilon)]+\epsilon^2/(8\pi)$ in ordinary variation. Root highlighted this term during development; the final proof retains it explicitly. The scalar-origin mass is controlled through the exact inverse equation and the kernel's integrable square-root output, not by applying a scalar constant as a Hilbert functional. The near and interior components may cancel in quadratic energy, so their separate variation estimate uses the interior Schur identity before normalization. No sign of the resulting annulus response is claimed.

Combining that anchor with the actual full-vacuum inverse gives the [compact signed initializer](threshold-dual-control.md). It is defined directly as $\mathcal I_D(\delta_D-\rho_a^{\rm MWK}d\omega)+(6-t(\mathcal I_D(\delta_D-\rho_a^{\rm MWK}d\omega)))\theta_Dd\omega$. The full interior is exactly empty except for its protected unit scalar, the completed threshold is zero, the original vacuum coefficient is one, and the source lies in $\Omega_{.36a}$. At fixed $\epsilon=.01$, its source variation rate is at most $7.1153264606\ldots$, below $4\pi\sqrt{.36}=7.5398223686\ldots$. This is an actual growing-charge signed family, not an unproved minimum or a sum of independently optimized constructions.

Its density root-energy rate is smaller, at most $R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}=5.2192057008\ldots$. The interior density and the band-preserving anchor are exactly orthogonal in the full quadratic form. The threshold coefficient has rate at most $R_\kappa-4\pi\kappa$, so its multiplication by the intrinsic-energy anchor stays within the same energy rate. All vacuum denominators and the continued contribution are retained; the protected atom is never given a Hilbert norm.

Along the explicit sequence $a_N=2000N/3$, every nonempty annulus row has at least inverse-polynomial length. The direct annulus density is an entire Bessel quotient on each row phase, and its full sum with the induced field has a polynomial observation bound from positivity. Local polynomial approximation of degree $O(a/\log a)$ turns this into a pointwise bound with energy exponent $R_\kappa$, including the direct term and both sides of its cutoffs. Consequently the canonical error envelope holds on the entire exterior of $\Omega_{\gamma a}$ for every fixed $\gamma>\kappa(1+\kappa)=.1725$. The remaining macroscopic positivity issue is the inner annulus from $.15a$ to that radius. The usual thin spin-edge interpretation remains an error-envelope and moment statement, not pointwise positivity at a canonical zero. No admissible improved-gap spectrum follows yet.

The [growing-order window calculation](annulus-window-separation.md) clarifies why the same localization device does not automatically strengthen the positivity obstruction. At Bessel order $n=\lambda a$, the true turning-point tail changes at leading exponential order. Relative to that tail, the cold vacuum action strictly decreases with $\lambda$, while its saddle moves outward. With one sign-compatible cutoff derivative, the best limiting variation lower bound is exactly the earlier fixed-order value. A separate large-energy calculation proves that an order-$r$ cutoff derivative requires $r\le n-2$ for the absolute all-spin weighted pairing. Thus a genuinely growing differential polynomial must also raise its base order and account for both costs. General simultaneous growth is not evaluated; no cap violation is inferred.

The threshold-price branch did not obtain an annulus sign theorem. Its exploration of the Eisenstein spectral-zero interpretation confirms that an admissible full null gauge does not change the remaining threshold budget or physical response. Positive spectral Gram structure and positive Schur forms alone do not imply a pointwise sign for the actual inverse price. No generic obstruction note was added in place of a missing modular-kernel estimate; the unresolved sign and affine budget are retained in the result.

The [local integral limit theorem](integer-homogeneous-limit.md) proves that increasingly accurate finite integer fits to genuine crossing on a fixed neighborhood of $i$, plus one suitable off-self-dual thermal observation, are equivalent to an admissible spectrum somewhere in a compact charge window. The observation supplies a uniform cap at a temperature below one. Vague convergence preserves integer counts on bounded physical bands, and the cap passes crossing to the limit locally. Positivity then eliminates any positive thermal convergence abscissa: that boundary would be singular for a positive Laplace transform, but local reciprocity continues through it. All-temperature convergence and full modularity follow. The proof supplies the needed positive-Laplace singularity argument directly and allows a nonzero homogeneous term.

Root's stronger [self-dual jet theorem](integer-jet-compactness.md) removes even the extra thermal sample when the uniform shifted gap exceeds $1/(4\pi)$. The generating function for the thermal restriction in $y=(1+z)/(1-z)$ identifies every odd Laguerre moment as a finite combination of genuine crossing jets. Its first moment bounds the tilted count. The Laguerre Jacobi matrix puts all degree-$n$ roots below $4n$, so on $u\ge8n$ an odd polynomial gives $-L_n(u)\ge u^n/(2^nn!)$; on the bounded part, its coefficient series is at most $e^{6n}$. The complete polar vacuum coefficients are bounded by $C_K2^n$. These facts give $\limsup_N\int u^n d\lambda_N\le B_Kn!1000^n$ for every fixed odd $n$, where $u=4\pi E$ and $d\lambda_N=e^{-2\pi E}d\mu_N$.

Higher odd moments make every fixed energy-spin jet uniformly integrable. The integer vague limit therefore satisfies all crossing jets exactly. Its factorial moment bound supplies a true analytic neighborhood below temperature one; only the limit, not the approximating sequence, is asserted to have that exponential moment. The preceding continuation lemma completes the proof. Conversely, truncating an admissible spectrum approximates every finite jet block. Thus the approximate mixed jet hierarchy at $i$ is an exact existence criterion in each sufficiently large compact charge window relevant to any slope above $1/12$.

The essential unresolved quantifier is unchanged: all finite orders must be feasible inside one bounded charge window before the windows move to infinity. Existing witnesses solve only a fixed small linear order relative to charge; allowing their charge to diverge with the order gives no such compact limit. In the local-sample version, the single thermal cap itself grows exponentially with charge. In either version, the unscaled positive-gap counting measures escape every bounded energy band, and normalizing their masses loses the integer counting-measure argument. The new closure theorem does not manufacture the missing all-level feasible data. If a chosen compact window admits no spectrum at the required gap, some finite approximate self-dual jet level must be infeasible, without a bound here on its order.

Root read the new branch derivations once for integration, wrote the additional jet theorem, repaired a literal missing backslash in the preceding one-threshold note, and updated the result's current construction and arithmetic targets. The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The central unresolved construction requirement is now the inner-annulus positivity of the actual compact signed family, or a budget-preserving replacement; the new local hierarchy isolates its separate all-order feasibility problem. All branches have finished. The read-only quota query showed $85\%$ remaining, and the exploration goal remains active.

The five new proof notes passed scoped checks for $111$ within-file unique equation tags, $23$ local references including the TeX input, math delimiters, whitespace and final newlines. The updated result and new log references resolve. The tracked diff passed `git diff --check`; no numerical producer was needed. The five notes, the one-threshold notation repair, result and log form the eight-file commit scope.

## 2026-10-25: fifty-first exploration batch

The preceding turn made progress by constructing a budgeted compact signed family and closing the local integer-limit mechanism. This batch started from clean commit `3cd4598`, with the entry reread in full. Four branches pursued the actual inner-annulus sign, signed positive repair, the genuinely joint window order, and integer-jet feasibility. Root investigated the intrinsic minimum profile and its compact realization. The important change in direction is that the preceding signed family's inner positivity is now disproved, rather than merely unproved. No unchanged numerical certificate was rerun.

Root proved the [exact nested threshold capacity identity](intrinsic-initialization.md). Use the same admitted unit-origin window to form the two intrinsic representers $\eta_D,\eta_C$. Their difference is supported in $\Omega_C$, clears $\Omega_D$, and is orthogonal in the full positive form to $\eta_C$. Its finite-annulus response identifies it with the ordinary Schur lift. Thus $\Gamma_{D,C}=\langle\zeta_D,S^{-1}\zeta_D\rangle=\mathfrak c_D-\mathfrak c_C$ exactly. The compact minimum anchor is $(\eta_C-\eta_D)/\Gamma_{D,C}$, with direct annulus density $\zeta_C/\Gamma_{D,C}$, complete annulus response $\zeta_D/\Gamma_{D,C}$, and exterior response $(\zeta_D-\zeta_C)/\Gamma_{D,C}$. The scalar-origin constants cancel in its inner density. This identifies the actual compact anchor without choosing a remote observation or a growing-order window.

Normalized price propagation bounds $\zeta_B$ subexponentially on its whole physical band. A scalar Taylor approximation of degree $O(B)$, followed by Markov's inequality on the real square-root coordinate, retains the zero of $\zeta_B+1$ at the origin without assuming a sharp bound on the other square-root branch. Integrating the price difference gives anchor variation at most $e^{8\pi D+o(D)}$ for every fixed $C/D>1$. The earlier explicit growing-order construction remains valid at $C/D>2$, but that restriction is now known to belong to its tail estimate, not to compact anchoring itself.

The intrinsic full-vacuum initializer is $q^*=q_0+\tau\theta_D^*$, where $q_0=-P_D^{-1}(\rho_a^{\rm MWK}+R\delta_D)$, $\tau=6-t(\delta_D+q_0d\omega)$, and $\theta_D^*=-\eta_D/\mathfrak c_D$. Every admitted correction with the same band response and threshold satisfies the exact Pythagorean identity $Q(q^*+v)=Q(q^*)+Q(v)$. The protected atom is not assigned a Hilbert norm. The compact minimum has excess energy $\tau^2\mathfrak c_C/(\mathfrak c_D\Gamma_{D,C})$. More strongly, its annulus response differs from the intrinsic one by exactly $\tau\mathfrak c_C\zeta_D/(\mathfrak c_D\Gamma_{D,C})$. At $.15,.36$, its $L^2$ difference has upper rate $R_\kappa-8\pi(\beta-\kappa)<0$. The resulting actual compact family has source variation rate at most $R_\kappa+4\pi\kappa$, below the exterior cap, and density root-energy rate at most $R_\kappa$.

The sign branch proved the [actual negative-collar theorem](intrinsic-annulus-sign.md). The removed turning and infinite tail of the sign-compatible cutoff-derivative window has full quadratic energy at most $e^{-8\pi ba+o(a)}$. Pairing it with the actual density correction by positive-form Cauchy--Schwarz replaces the earlier source-variation estimate by the complete density energy. A nonnegative annulus therefore requires root-energy rate at least $4\pi\sqrt{b(1+b)}$ for each $\kappa<b<\min(\beta,\kappa/(1-\kappa))$. At the target ratios the necessary rate is $5.7258051896\ldots$, strictly above the actual intrinsic and compact initializers' $R_\kappa=5.2192057007\ldots$.

For those actual low-energy initializers, the compact vacuum pairing dominates the removed-tail error with a fixed negative sign. The protected unit atom has a nonnegative test value, strengthening the conclusion for the continuum. Its negative ordinary mass and negative-part physical $L^2$ norm have exact rate $R_\kappa$ in every sufficiently small fixed energy collar outside the shaped band. The proof sums every integer spin and retains every vacuum denominator. A local observation bound follows directly from the positive form even for the noncompact intrinsic source, so no sparse-charge or pointwise estimate is needed. The witness approaches the scalar gap macroscopically, but a fixed negative spin and a prescribed shrinking collar are not asserted.

This also settles the actual weighted deficit for these specified families. The propagation weight is largest at the inner scalar boundary, and the negative witness can approach that boundary after taking the charge limit. The resulting exact rate of $\int_X e^{4\pi\sqrt{C(\tau_J(C)-E)}}(\varepsilon\rho_a^{(1)}-r_a)_+d\omega$, for any fixed $0\le\varepsilon<1$, is $R_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}=8.6743863738\ldots$. It exceeds the proposed $7.5398223686\ldots$ fill reserve. This is an attained failure of that deficit cap for the intrinsic initializer and its compact versions, not merely a large generic upper estimate. It is not asserted for a different initializer without the same energy hypotheses.

Together with the intrinsic energy decomposition, the positivity lower bound forces any successful correction itself to have root-energy rate at least $5.7258051896\ldots$. Changing a nearly minimum-energy anchor cannot provide it. This required larger energy remains below the exterior reserve, so a leading signed redistribution is still possible in principle. The precise remaining problem is its construction and complete cost, rather than the sign of the unchanged initial family.

The [joint-order window note](joint-window-order.md) supplies exact algebra for a broader potential test family. Every order-$r$ cutoff derivative is a binomial mixture of Bessel orders from $n-r$ to $n+r$. Nonnegative filters cannot improve the cold-to-turning contrast of the lowest retained order. Signed repeated factors have turning values given by generalized Laguerre polynomials, so actual large-order cancellation exists, but a turning zero does not bound a norm on the complete oscillatory tail. A separate radial-and-angular saddle calculation yields a root-distribution-independent curvature obstruction for filters whose real roots all lie to the right of the active positive contour symbol. At outer cutoff $.36$, no one dominant positive real saddle in that branch can place the vacuum inside $E/a\le.15$. The symbolic comparison is $22/13<(1+\sqrt2)^2$. General complex or competing saddles remain unresolved; no full-dual bound or gap exclusion follows.

The positive-repair branch obtained no admissible repair. Separate clipped fills and thin-shell iteration exceed the available budget under their current complete estimates; the older endpoint-window reservoir comparison is not new progress and was not repackaged. A formal continuous-spin algebra does give simultaneous annihilation at two cutoffs. In physical variables, put $A_{C,\alpha}=C(\partial_E^2-\partial_J^2-4\pi^2)-(E\partial_E+J\partial_J+\alpha)\partial_E$. The actual channel parameters are $\alpha=n+2$ and $\alpha=1-n$. The identities $\partial_EA_{C,\alpha}=A_{C,\alpha+1}\partial_E$ and $A_{s,\alpha+2}A_{t,\alpha}-A_{t,\alpha+2}A_{s,\alpha}=8\pi^2(t-s)\partial_E$ show that $A_{s,\alpha+1}A_{s,\alpha+2}A_{t,\alpha}$ annihilates both cutoff families for one fixed channel. At one cutoff the two channels share $A_{C,2-n}A_{C,n+2}=A_{C,n+3}A_{C,1-n}$.

These are formal differential identities, not a physical finite-measure construction: adjoint spin derivatives generate derivatives of spin delta measures. The existing integer-row filters do not commute; the explicit test gives $[K_s,K_t]E^2=t^{-2}-s^{-2}$. Their naive product therefore supplies no simultaneous-cancellation proof. A common integer-row operator, its physical donor realization and a useful inverse-energy estimate remain missing. No standalone positive-repair note was added.

The integer branch also found no all-order feasibility theorem. Its retained new result is [exact finite-jet thermal escape](finite-jet-thermal-escape.md), which rules out a proposed uniform way to compile nonlocal data. At fixed charge and order $N$, take an available integer witness with an inset movable energy frame. An added scalar packet at energy $R$ and multiplicity $\lfloor e^{2\pi R}R^{-N-2}\rfloor$ changes every selected genuine mixed jet by $O(R^{-2})$. Independent response coordinates and the inverse function theorem restore those jets by vanishing movements of old integer atoms. The protected gap, vacuum and integer multiplicities survive, but the transform diverges at every fixed temperature below one. The same sequence works for all such temperatures. Thus finite moments and Taylor approximation need a separate global tail-sign argument to control a hot functional. The fixed-order result is compatible with the earlier all-level compactness theorem, which obtains a hot neighborhood only for its limit. A first-and-third-jet movement budget and a known adjacent-Laguerre barrier were not retained as new artifacts.

Root read the new branch proofs once for integration and updated the preceding compact-anchor and initializer notes to distinguish their valid estimates from the now-disproved positivity target. The result now records the actual failure, the exact intrinsic comparison and the larger signed-repair requirement. The physical bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$, with no matching sequence or sharp value. All branches have completed. The read-only weekly quota query showed $77\%$ remaining; the exploration goal remains active.

The four new notes passed scoped checks for $78$ within-file unique equation tags, $23$ local references, math delimiters, whitespace and final newlines. The result and the two updated scope notes have valid local references, and `git diff --check` passed. No numerical producer was required. These four notes, two scope updates, result and log form the eight-file commit scope.

## 2026-10-25: fifty-second exploration batch

The preceding turn made progress by settling the actual minimum initializer's annulus sign negatively and identifying its exact capacity structure. This batch began at clean commit ef3113a, with the entry reread in full. Research moved to leading signed redistribution, cutoff families outside the small-anchor perturbation, and a global tail mechanism for the integer jet hierarchy. The previous goal turn is classified as progress. No unchanged certificate was rerun, and no independent audit was commissioned.

The [actual signed-repair theorem](actual-signed-annulus-repair.md) converts the negative collar into an attained obstruction to monotone filling. The untilted cold weight $K_a=e^{4\pi C}(-U_C)$ below $E=C$ has actual negative moment of exact rate $H_*=8.6743863738\ldots$. For every threshold-zero, inner-band-preserving correction, its signed $K_a$ moment is bounded by its root energy up to a subexponential factor, or by its source variation when compact. A response that only raises the annulus must therefore have both costs at least $H_*$. The initial compact source has a smaller cost, so the final source variation also exceeds the $7.5398223686\ldots$ reserve. This applies to the explicit monotone fills of the finite-annulus completion theorem.

Every affordable repair must instead remove positive continuum of weighted mass with rate at least $H_*$. There is enough actual positive mass for one necessary balance: a fixed scalar cell at $E/a=\beta/(1+\beta)$ has positive cold moment of exact rate $R_\beta=8.7928683054\ldots>H_*$. For any fixed floor $\varepsilon\rho_a^{(1)}$, put $f=r-\varepsilon\rho_a^{(1)}$, add $f_-$, and deplete a fraction $\lambda=(\int K_af_-)/(\int_BK_af_+)$ of $f_+$ on that cell. The resulting explicit response attains the floor and has zero $K_a$ moment. The fraction has rate $-.1184819315\ldots$, and its ordinary donor removal has rate $6.3468624106\ldots$, below the reserve. Exact compatibility $\langle\zeta_C,y\rangle=0$ and the variation of its complete inverse lift remain open.

The [positive-cone theorem](positive-cone-coercivity.md) shows that optimizing a uniform cone-coercivity constant cannot by itself certify the actual deficit cost. A positive cold-window ray gives $c_+(D,C)\le\exp[-8\pi\sqrt{\beta(\beta-\kappa)}a+o(a)]$, so the best ordinary deficit-over-coercivity bound still has rate at least $H_*$. This is not an optimum lower bound: that ray has positive actual source pairing and is inactive in the obstacle minimization. The inverse compatibility mode is exactly $h=S^{-1}\zeta_D=\zeta_C|_X$. When the stated sign assumption gives an obstacle minimizer, its nonnegative contact source satisfies $w=(-F)_+$, $F=f+(T-1)(-F)_+$. The final annulus seed is $w$ plus one multiple of $\zeta_C$. A source-sensitive estimate remains available.

The [concentration construction](response-concentration.md) prevents confusing density energy with source variation. At each charge of the actual sparse compact initializer, a narrow positive scalar spike and a smooth donor can be balanced exactly against the threshold price inside an already positive outer collar. Their inverse source increases variation by at most one, while its energy diverges as the reciprocal width. The exterior change has a width-independent polynomial envelope, and the original negative inner collar is unchanged. Thus arbitrarily large density energy can be bought cheaply without accomplishing the required response change.

The same note proves a necessary bound that survives concentration. For every decomposition $\chi=\alpha+f\,d\omega$, with $\alpha$ an ordinary finite signed measure in $\Omega_{\beta a}$ and $f$ an admitted form density, annulus positivity requires $\|\alpha\|_{\rm TV}+\sqrt{Q(f)}$ to have rate at least $R_{\rm pos}=4\pi\sqrt\kappa/(1-\kappa)$. Apply the small window tail separately by the physical kernel bound and by form Cauchy--Schwarz. The constants are uniform over the decomposition, permitting its infimum. Boundary atoms need no Hilbert norm. For the cheap spike, putting the direct response in $\alpha$ and its regular inverse-kernel remainder in $f$ keeps this quantity small and detects that the annulus remains negative.

Root proved the [threshold-constrained cutoff flow](constrained-cutoff-flow.md). With one protected atom fixed, the capacity difference gives $\mathfrak c'_B=-B^{-1}\sum_J\zeta_B(x_J(B))^2$. Holding the threshold fixed changes the screened kernel to $\widehat K_B=K_B-\zeta_B\otimes\zeta_B/\mathfrak c_B$. Its finite shell inverse is $S^{-1}+\zeta_C\otimes\zeta_C/\mathfrak c_C$. The actual initialized energy obeys $\mathcal J'(B)=B^{-1}\sum_J|r_B(x_J(B))|^2$, with matching complete kernel and profile flows. These use the exterior boundary trace and include every spin-row birth without a point mass.

Nested minimum vectors have orthogonal increments. A signed cutoff measure of total mass one therefore has exact energy $\mathcal J(D)+\int H(B)^2d\mathcal J(B)$, where $H$ is its cumulative mass above the cutoff. This retains cancellation between coefficients before squaring. A compact cold-window test inside the cleared band also proves the attained rate $\sqrt{\mathcal J(ba)}=\exp[4\pi\sqrt{b(1+b)}a+o(a)]$ for the fixed-atom family. A fixed macroscopic increment inherits the larger endpoint's rate. These identities do not make the kernel evolution entrywise positive.

The [nested-mixture theorem](nested-cutoff-mixture.md) excludes a fixed finite list of distinct macroscopic cutoffs at any coefficient size. Use the same protected atom and outer support. Each profile has a nonnegative test just above its own cutoff with an attained negative pairing. Higher-cutoff continua vanish there and lower-cutoff pairings have strictly smaller rates. A largest positive coefficient dominates; the sum-one condition bounds every opposing coefficient relative to it even for faster-than-exponential growth. The final annulus is negative at all sufficiently large charges, uniformly over the coefficients. The note also gives compact nested projection identities with capacity denominator $\mathfrak c_B-\mathfrak c_{\rm outer}$.

The [ordinary boundary derivative](cutoff-derivative-cost.md) treats a different dense regime. A thin-shell Schur identity gives $\partial_B(p_Bd\omega)=-B^{-1}\sum_Jr_B(x_J(B))\mathsf k_{B,C,x_J(B)}$, where each actual anchored column has a direct boundary atom and a regular inverse/threshold part. Difference quotients converge weakly with bounded variation, but cannot converge in total variation to a nonzero atom; their Hilbert energy grows as $J_C'(B)/h$. The instantaneous derivative is taken away from row births and above the protected atom, whose unit weight remains fixed.

At a boundary input, the regular column's root energy is subexponential uniformly on each fixed macroscopic cutoff interval below the outer support. A dense cutoff mixture consequently admits a measure/form decomposition bounded by the initial root energy plus a subexponential factor times $\mathcal A(H)=\int |H(B)|B^{-1}\sum_J|r_B(x_J(B))|\,dB$. The mixed obstruction requires $\mathcal A$ to have rate at least $R_{\rm pos}$. When all cutoffs lie below $b_1a<3a/17$, it forces $\int|H|\,dB$ to have rate at least $R_{\rm pos}-R(b_1)>0$. Thus a pair $p_B+(t/h)(p_{B+h}-p_B)$ fails for subexponential $t$ in that range regardless of how small $h$ is, even though its individual coefficients and Hilbert energy can diverge arbitrarily fast.

For a derivative based at $B/a\to.15$, the required strength rate is at least $.5065994888\ldots$. The current triangle variation estimate would then have rate at least $R_{\rm pos}+4\pi\kappa=7.6107607817\ldots$ on its right-hand side, above the reserve. This is a failure of that sufficient estimate, not an actual variation lower bound; correlations among the regular source terms remain open. The exact derivative also requires all boundary-atom signs and its remaining continuum to be nonnegative, neither of which has been established.

The [simultaneous-cutoff moment theorem](cutoff-window-moment.md) restricts exact common filters. At integer spin the Fourier endpoint phase is one, and its derivatives are triangular in energy and squared-spin moments. Distinct or confluent cutoff data of total multiplicity $N$ force all $\int E^pJ^{2q}d\mu$ with $p+q\le N-1$ to vanish. On at most $N$ absolute-spin rows, their finite polynomial relation continues the induction to all orders and forces the compact even response to be zero. Cancellation through cutoff derivative order $\ell$ therefore requires at least $\ell+2$ such rows. Cancellation on a cutoff interval or at all radial orders is impossible for a nonzero compact even response. Full-window extraction requires physical-edge separation; direct entire-channel cancellation allows edge support. Growing finite designs and controlled nonzero pairings remain open.

The integer branch found the missing global sign in [positive Laguerre truncation](positive-laguerre-truncation.md). For fixed $0<t<1$, the geometric odd sum $P_{N,z}=-\sum_{n\le N,\ n\ {\rm odd}}z^nL_n$, $z=(1-t)/(1+t)$, is nonnegative on every $u=4\pi E\ge u_0>1$ for sufficiently large odd $N$. On $u\le4N$, the exact generating thermal kernel is positive and the omitted series is uniformly small. The bound $|e^{-u/2}L_n(u)|\le1$ is proved from a normalized Hermite translation. Above $4N$, all retained odd polynomial roots lie to the left, so the tail sign is exact.

The complete vacuum budget is at most $C_te^{2\pi a/t}$. The integer primary cutoff $E\le N/\pi$ consequently has a uniform $t$-thermal cap. The discarded self-dual tail has moment bound $C_te^{2\pi a/t}(4N)^ke^{-2(1-t)N}$ for $k\le\eta N$, with any fixed $\eta<(1-t)^2/4$. The proof retains global primary positivity and makes no hot-cap claim for the uncut witness, consistently with the previous thermal-escape example.

The [finite-jet accuracy theorem](finite-jet-modular-accuracy.md) uses a coefficientwise majorant for the actual mixed crossing column to bound its low Taylor polynomial using only those moments. The cutoff's hot cap bounds its high Taylor remainder. A finite chain of complex polydiscs propagates the resulting error $Ce^{Aa-cN}$ to any fixed compact moduli region. Positivity, integral multiplicities, the lower gap and the unit vacuum survive truncation. Raw derivative errors at most $\varepsilon\le1$ give instead $Ce^{Aa}(\varepsilon^{\alpha_K}+e^{-cN})$; composing the factorial-normalized thermal Taylor polynomial with $(1+z)/(1-z)$ bounds the weighted Laguerre error independently of $N$.

A strict globally primary-positive functional of norm $\Lambda_a$ on that fixed region and vacuum margin $m_a$ excludes exact jets when $C\Lambda_ae^{Aa-cN}<m_a$. Linear order suffices if $\log(\Lambda_a/m_a)=O(a)$. This supplies a quantitative bridge, without assigning those contour and norm hypotheses to the current upper certificate or constructing all-level feasible data. Separate report-only adjacent-Laguerre estimates constrain a tail's starting energy when it must repair two successive odd residuals; their role in a complete cascade remains unresolved.

One new fixed-charge odd-Laguerre linear-programming pilot used $a=16$ and degree $63$. Its floating output appeared to exceed the variation cap, but direct 90-digit evaluation found a negative primary response. A positive odd-mode repair destroyed the vacuum objective. It yielded no usable functional or asymptotic evidence; the pilot remained in the temporary directory.

Root read each new branch derivation once for integration and updated the monotone-cost and completion notes to distinguish valid feasibility identities from the actual cost obstruction. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. No matching sequence, sharp constant, or equality of slopes is proved. The read-only weekly quota query showed $67\%$ remaining; the exploration goal remains active.

All branches and helpers have finished. The nine new notes passed scoped checks for $199$ within-file unique equation tags, $44$ local references, math delimiters, whitespace and final newlines. The new integration references resolve. The nine notes, two updated scope notes, result and log form the thirteen-file commit scope; the only new numerical pilot failed and is not part of the proof artifacts.

## 2026-10-25: fifty-third exploration batch

The preceding goal turn made progress by proving the monotone-repair obstruction, deriving exact cutoff flow, and obtaining a globally positive finite-jet truncation. This batch began at clean commit 778df47 with the entry reread in full. Research pursued actual signed redistribution, source-sensitive contact control, physical common filters and integer completion beyond compact accuracy. The previous turn is classified as progress. No unchanged certificate was rerun and no independent audit was commissioned.

The [window-family theorem](window-family-redistribution.md) extends the actual cold moment to every $\kappa<b\le\beta$. With $R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}$, the negative floor-deficit moment has exact rate $H(b)=R_\kappa+4\pi\sqrt{b(b-\kappa)}$, whereas the signed moment is eventually positive with rate $R(b)=4\pi\sqrt{b(1+b)}$. The full odd identity retains the original vacuum, threshold, protected atom and all source-tail terms. The inequality $H(b)>R(b)$ holds for $\kappa<b<\kappa(1+\kappa)/(1-3\kappa)$. It proves that the positive ordinary mass and positive-part physical $L^2$ norm, as well as their negative counterparts, have exact rate $R_\kappa$ in every sufficiently small fixed inner collar.

Comparing two different windows settles the preceding warm-donor candidate negatively. For any response $y=f_- -z$ with $0\le z\le f_+$ and depletion confined above $sa$, $s>\kappa$, the normalized donor moment at an interior cutoff is exponentially smaller than its required deficit moment whenever the outer moment has affordable cost. Letting that interior cutoff approach $\beta$ forces lift root-energy and compact source-variation rate at least $H(\beta)=8.6743863738\ldots$. This includes dense all-spin warm donors. For the explicitly outer-window-balanced response, its nonzero raw-lift threshold is itself controlled by its energy, so the raw inverse has the same obstruction. The previous canonical floor and single-window cancellation identities remain valid; the inverse-cost target is now disproved for that class.

Root proved a broader [local depletion necessity](local-redistribution-necessity.md), allowing arbitrary extra positive additions, final annulus atoms, and any admitted decomposition of the correction into a compact ordinary measure plus a form density. At $b=.3$, the actual positive cold moment has rate $H=7.8849354636\ldots$, the signed moment has rate $V=7.8476959333\ldots$, and the proposed cost cap is $T=7.5398223686\ldots$, with exact $H>V>T$. After positive repair, retained original positive response plus extra addition is a positive measure whose cold moment has rate $V$. Hence the retained original fraction is at most $e^{-(H-V)a+o(a)}$. Removing the exponentially smaller contribution outside any fixed collar shows that the removed positive ordinary mass and its physical $L^2$ norm both have exact rate $R_\kappa$ there. Thus arbitrary further positive packets cannot rescue a strategy that leaves the leading cold positive continuum untouched. No fixed spin or prescribed shrinking collar is asserted.

The [buffered threshold projection](buffered-threshold-projection.md) removes an independent compatibility target. A raw compact lift $\xi$ of a response with zero outer cold-window moment obeys $|t(\xi)|\le e^{-4\pi C+o(a)}\sqrt{Q(\xi)}$. Subtracting $t(\xi)$ times the compact minimum anchor gives threshold zero, with exact energy $Q(\xi)-t(\xi)^2/\Gamma_{D,C}$. Its relative energy change is exponentially small. Its annulus response change is at most $e^{-4\pi(C-D)+o(a)}\sqrt{Q(\xi)}$, and its added variation has rate at most the raw root-energy rate minus $4\pi(\beta-2\kappa)$. A buffer $e^{5a}$ preserves the desired floor whenever the raw lift fits the strict energy cap. This does not lower an expensive raw lift; the warm-donor family still fails.

The [source-sensitive contact theorem](source-sensitive-contact-band.md) constructs a real repair on an intermediate annulus $A=\Omega_B\setminus\Omega_D$. The restricted threshold-neutral obstacle inverse is exactly $S_{D,B}^{-1}+\zeta_B\otimes\zeta_B/(\mathfrak c_B-\mathfrak c_C)$. For the actual fixed-atom source its quadratic form is the energy increment between the two compact minimum initializers. Coercive obstacle minimization therefore attains any fixed canonical floor on $A$ with root-energy rate at most $R(b)$, $B=ba$. This is below the reserve for $b<.2810249675\ldots$, without any threshold-price sign hypothesis. The remaining warm annulus is uncontrolled. Equivalently, localization of a full-obstacle contact source to such an $A$ would give the desired energy estimate.

A focused integration deduction closed a further interface in [energy-only integer transfer](energy-floor-integer-transfer.md). An admitted ordinary compact density repair with a full-annulus positive canonical floor and strict exterior root-energy cap already gives an exact positive integral spectrum at shifted gap $.15a$. Local form observation bounds the annular ordinary mass by $e^{G_{\rm cap}a+o(a)}$. This replaces the old pointwise bounded-region upper envelope only in the short-cell variation estimate, with a harmless polynomial loss. The exterior energy estimate supplies the same complete canonical error envelope. The existing endpoint choice, positive moment design, protecting cutoffs, summable complete tails and thermal stabilization then apply unchanged. An ordinary finite-source realization is still required, but a separate exponential source-variation cap is not. This removes that unnecessary obligation from the contact-localization route; full-annulus positivity remains missing.

The [causal cutoff-control note](cutoff-control-sign.md) gives a conditional finite-charge obstruction to dense signed mixtures. The cumulative cutoff control $F$ produces every physical annulus point through $y_j(B)=F(B)v_j(B)+\int^B L_j(B,s)F(s)\,ds$. Positivity is an exact scalar interval constraint at each cutoff. If the actual all-spin boundary vector has both signs with a strict margin throughout a compact starting region, Gronwall forces every positive zero-history control to remain zero. A normalized mixture supported there must then have a quantitative negative excursion, regardless of density or coefficient strength. The actual sign hypothesis has not been established. A separate exact density identity shows that the single moment $\int\lambda_Bd\mu=0$ cancels the entire outer direct source; no positive control satisfying it and the cost budget is known. Older affine-neutral numerical pilots omit continued constants that do not cancel for this family and were not reused.

The [row-moment projection](hybrid-row-moment-projection.md) starts from the actual causal repair of the deficit in $.15a<E<.15001a$. Its donor has a strict actual canonical reserve. An outer shaped collar imposes $\lfloor a/50\rfloor$ ordinary energy moments in every occupied row and the scalar square-root moment. The added projection's complete inverse-and-anchor root-energy rate is below $7.49$, so it is an affordable perturbation. The resulting moment cancellation suppresses the full arithmetic denominator tail after the actual ordinary inverse below any fixed exponent, by choosing a sufficiently large fixed denominator cutoff after its finite growth constant. The finite low-denominator field still passes through the unchanged full inverse and remains uncontrolled. The note repairs only its stated core and donor regions. The added projection's energy is not its source variation, and a smaller-energy perturbation cannot cure the original causal response's already larger leading cost.

The [approximate common filter](approximate-cutoff-filter.md) supplies a physical finite-measure product that exactly cancels two channels at one cutoff and analytically suppresses those at a second. Including the causal source inverse cancels the apparent factorial gain. The stated absolute analytic certificate has a gain ceiling below the required deficit-to-reserve difference; this limits the estimate, not the operator. A different exact row elimination introduces an energy operator with a more promising frozen scalar inverse. Its entire Laplace symbol has exactly one positive growth pole, strictly below either original Klein--Gordon rate. Subtracting that pole and an explicit massless atom train gives a causal signed-measure inverse with sharp variation growth. For the actual varying endpoint maps only a sufficiently large-weight inverse is proved. Shifted delta measures are not small perturbations in total variation; a useful varying-coefficient bound, the next elimination inverse and compact donor boundary terms remain unresolved.

The integer branch proved [moving-temperature Laguerre truncation](moving-temperature-laguerre-truncation.md). The exact alternating partial sum has a positive Hermite-square expansion. A block in the turning region, controlled by the primary uniform Airy expansion, dominates the ordinary-sum remainder. Combining this with the earlier geometric proof gives global primary positivity uniformly for $N^{-1/2}\le t\le t_*<1$, at polynomial cost. At $t=\sqrt{\pi a/N}$ the discarded self-dual tail obeys
$\int_{u>4N}u^ke^{-u/2}d\mu\le C_\eta N\sqrt{N/a}(4N)^ke^{-2N+4\sqrt{\pi aN}}$
for sufficiently large odd $N\ge\pi a/t_*^2$ and $k\le\eta N$, $\eta<(1-t_*)^2/4$. This reaches the Cardy exponential scale from linear order through fixed-charge arbitrarily high order. It neither caps the original uncut hot tail nor constructs a completion.

The [integer cutoff collar](integer-cutoff-collar.md) uses the resulting count bound and integrality to choose an empty closed collar near $E=N/\pi$. Its width is at least $c_Ca e^{-[4\sqrt{\pi C}+2\pi\ell]a+o(a)}$ for $N/a\to C$. For each fixed $p>0$, choosing $C$ sufficiently large makes the compact crossing defect $o(\delta^p)$. There is still no lower occupied-frame or inverse bound. At fixed charge, the established scalar local Cardy capacity forces an exact positive tail above a frozen cutoff to carry first-jet mass at least $c_{a,g}e^{-2\pi R+4\pi\sqrt{aR}}$; its onset is not asserted uniform in growing charge. This necessary scale matches the new finite-witness upper scale, without guaranteeing the actual residual leaves that budget.

The same note shows why positive-coefficient Laguerre budgets alone cannot detect a single forbidden integer atom. Every odd vacuum budget is at least $A_{a,1}$ and every unit response has absolute value at most one. Subtracting any packet with at most $\lfloor A_{a,1}\rfloor$ copies leaves every such cone budget nonnegative, regardless of energy, spin or maximum order. A signed cancellation, saturated-core comparison or other nonlinear integer observable remains necessary. The separate adaptive-contact branch found no new uniform reserve theorem and wrote no duplicate note.

Root read each new branch derivation once for integration and updated the earlier signed-repair scope to record its actual cost failure. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$; the sharp value, matching sequence and equality of slopes remain unresolved. The read-only quota query showed $90\%$ remaining at the latest observation. The exploration goal remains active.

All branches and helpers have finished. The ten new notes passed scoped checks for $191$ within-file unique equation tags, $57$ local references, math delimiters, whitespace and final newlines. Added integration references resolve, and `git diff --check` passed. No numerical producer was needed. The ten notes, earlier signed-repair scope update, result and log form the thirteen-file commit scope.

## 2026-10-25: fifty-fourth exploration batch

The preceding goal turn made progress through actual local-depletion constraints, intermediate contact repair, an energy-only integer-transfer bridge and a Cardy-scale jet truncation. This batch began at clean commit ac8e3e1, with the entry reread in full. Research pursued the full nonnegative annulus, complete arithmetic access, physical cutoff elimination and actual integer controllers. The previous turn is classified as progress. No unchanged certificate was rerun and no independent audit was commissioned.

The [nonnegative-annulus transfer](nonnegative-annulus-integer-transfer.md) removes the fixed positive floor from the global integerization interface. A finite nonnegative ordinary annulus measure is rounded row by row to unit midquantiles. Its cumulative discrepancy and endpoint mass defect are each at most $1/2$, independently of its total mass. Integration by parts therefore bounds the complete inverse-and-anchor error by the variation of its actual input column. Uniform complex-input bounds, including the short spin rows and scalar row, give limiting propagation action $4\pi\sqrt{\beta(\beta-\kappa)}=3.4551806730\ldots$, below $T=4\pi\sqrt\beta=7.5398223686\ldots$. The resulting integer prefix is protected while the existing tail schedule restarts at $\Omega_C$. A complete canonical exterior error envelope, the empty inner band, threshold zero and protected unit remain required. No quantitative annulus-mass cap or positive floor is needed. For admitted compact density repairs, full-annulus nonnegativity and strict root-energy rate below $T$ now suffice. The earlier energy-floor and contact notes were updated only to record this stronger scope.

Root proved a [canonical-strip obstruction](canonical-strip-obstruction.md). Exact canonical replacement on $A=\Omega_{.3a}\setminus\Omega_{.15a}$ has an ordinary compact density realization of root-energy rate $G=(\pi/5)(2\sqrt{15}+3\sqrt2)<T$. Nevertheless, no positive completion of the remaining annulus can have mixed ordinary-measure/form source rate at most $T$. Actual cold probes at $.305a$ and $.31a$ force outer positive moments to carry the ratio of the missing inner canonical mass, incompatible with their support above $.3a$. Exact rational inequalities supply the needed strict action separations. In the stated actual realization, both positive and negative ordinary masses and physical $L^2$ norms have exact rate $G$ in every sufficiently small fixed collar above $.3a$. Its weighted floor deficit again exceeds the cap. Thus manual canonical replacement moves the leading signed collar outward. A signed two-window inequality quantifies the noncanonical inner correlation that a successful positive profile must retain.

The [warm Schur identity](warm-contact-energy-accounting.md) writes the remaining contact problem exactly. Eliminating the intermediate annulus gives the larger-cutoff obstacle operator, and its actual forcing is the larger-band minimum initializer. Retained inner continuum $p_A\ge0$ contributes through $T_{YA}T_A^{-1}p_A$. Complete replacement by any fixed canonical fraction less than one has attained root-energy rate $R(b)$; an actual obstacle repair saves precisely the retained profile's inverse energy. A repair with strictly smaller rate must preserve almost all of that inverse energy. Canonical fraction one is the separate case addressed by the root obstruction.

The [actual warm-contact estimate](actual-warm-contact-mass.md) proves relative localization without a sign assumption on the screened kernel. Full-column observation bounds that kernel subexponentially. If $M$ is the nonnegative contact-source mass and $F$ the lift root energy, then $F^2+(1-\varepsilon)\int\rho_a^{(1)}w\le e^{R_\kappa a+o(a)}M$. The necessary positivity energy forces contact-mass lower rate $2R_{\rm pos}-R_\kappa=6.2324046784\ldots$, and $\|w\|_\infty\le e^{o(a)}M$. Above any fixed shaped cutoff $b>\kappa(1+\kappa)$, the mass fraction is at most $e^{-[4\pi\sqrt b-R_\kappa]a/3+o(a)}$. An exponentially thin edge-layer split retains all canonical zeros. This supplies neither an upper bound for $M$ nor the absolute warm-contact cost needed for an affordable full obstacle.

The [positive shaped quadrature theorem](shaped-positive-quadrature-gap.md) supplies an all-spin nonnegative band target. In the coordinate $v=(\sqrt{E+J}+\sqrt{E-J})/(2\sqrt a)$, the exact canonical weight has logarithmic slope at least $4\pi a+o(a)$. Monotone-weight comparison with a truncated exponential gives Gaussian nodes above the inner band for $n=\lfloor\alpha a\rfloor$, $\alpha<\pi(\sqrt\beta-\sqrt\kappa)=.6682219893\ldots$, while matching all row moments through degree $2n-1$. A scalar Jacobi-matrix limit proves the opposite strict range impossible for any positive representing measure supported above the proposed gap; equality is unresolved. The construction can also retain a fixed canonical floor and the unit gap atom. This is a positive moment design, not a completed spectrum.

The [actual quadrature source](positive-quadrature-source.md) retains every spin and the full MWK density, inverse, repaired threshold and exterior anchor. The entire-band MWK remainder has complete nonraw root-energy rate at most $q\beta+2\pi^2/q$, approaching $4\pi\beta+\pi/2=6.0946897479\ldots<T$ as fixed $q\downarrow4\pi$. Its raw exterior term, the protected atom and the threshold anchor are also below the reserve. The unresolved terms are the actual inverse-and-threshold quadrature error and the uniform raw full-spin exterior error. Canonical quadrature discrepancy has total variation of exact rate $T$ and contains atoms, so neither a strict variation cap nor a density-only energy criterion applies. Positive Bessel-series arguments also cannot simply replace the actual cold window, whose compact term changes high coefficient signs. No Gaussian initializer or obstruction for its complete inverse is claimed.

The [full even-kernel recovery](full-kernel-neumann-recovery.md) obtains the continued arithmetic constants from an exact Neumann problem on the modular fundamental domain. After separating an explicitly convergent known Poincare forcing, only the $K_0$ Fourier series remains in the eigenfunction. Elementary vertical trace and Poincare estimates give coercivity constant $(2\sqrt3-1)/3$ on the relevant zero-average cusp space. Boundary residual bounds then certify the solution and each finite coefficient block, with explicit forcing truncation errors. Signed Selberg divisor relations recover all required even entries, and a separately certified compact coercivity margin propagates these errors through the full inverse. Coefficient extraction has exponential conditioning and the present forcing tail bound is slow. No block or actual boundary sign was computed. The [boundary transport theorem](boundary-transport-rate.md) separately proves exact integrated unsigned boundary rate $R(b_2)$ over every fixed cutoff interval $[b_1a,b_2a]$. It supplies no individual boundary sign; the complete odd identity annihilates each full threshold-zero boundary column, and its truncated tail is not negligible at the boundary.

The [varying cutoff inverse](varying-cutoff-inverse.md) makes the first scalar elimination physically useful. The actual moving atom part is inverted first by a weighted contraction. Its continuous remainder smooths signed measures, so coefficient differences are compared only after that smoothing; no shifted-delta total-variation perturbation is assumed. A causal local inverse construction then gives actual finite-measure action $\int(p_*+\epsilon)\,dE$ on the stated cold scalar region and sufficiently small scaled spins, below the original Klein--Gordon action. Cutoff separation is fixed, and the allowed spin interval may shrink with the slack. Arbitrary signed input measures are covered.

The [second cutoff elimination](second-cutoff-elimination.md) has an exact identity coefficient on the scalar row. At nonzero spin its actual second inverse exists with some finite exponential weight; its sharp varying action is unresolved. The principal frozen combined inverse has a conjugate growing pole pair and pays their common rate instead of a sum of the two individual inverse rates. A three-component finite-range formulation places common-cutoff defects in a boundary slab. These remain vector defects: eliminating auxiliary components restores tails and does not provide a compact scalar donor. Physical boundary coupling, complete source cost and a positive cold depletion are still missing.

The [mixed compact-source estimate](compact-jet-source.md) proves that an ordinary signed source in a fixed physical band $0<g\le E\le R$, annihilating genuine mixed jets through $N$, has physical dual norm at most $C\|\sigma\|_{\rm TV}e^{-c\sqrt N/\log(N+2)}$. Rowwise analytic approximation, integer-spin interpolation, Fourier-odd broad Gaussians and Hermite truncation avoid assuming an ambient representative norm. Approximate matching retains an explicit low-block residual. Given an actual canonical integer reference and its tail correction radius, sufficiently accurate finite head matching therefore yields an exact replacement retaining the chosen higher-gap head. No such head or charge-uniform constants are constructed. The [radial Bargmann estimate](radial-bargmann-source.md) gives a complementary explicit coefficient decay $\operatorname{poly}(n,a)e^{\chi^2\pi\theta^2a/2-\chi\theta\sqrt{2\pi an}}$. The actual unmatched low tails remain in the source bound, and generic Cardy variation defeats this sufficient estimate for $\theta<1$.

The [signed collar-resolution theorem](signed-collar-resolution.md) allows arbitrary signed mixed-jet coefficients and arbitrary overshoot in the empty collar. Chebyshev extrapolation shows that resolving a step to error $\epsilon$ outside radius $\delta$ requires degree of order $\delta^{-1}\log(1/\epsilon)$. Consequently linear jet order cannot exploit only the earlier exponentially narrow guaranteed collar at the absolute precision needed to count one atom. This does not bound the largest actual collar or a detector adapted to occupied nodes.

The [integer circuit reserve](integer-jet-circuit-reserve.md) provides literal occupied controllers for all orders. A positive integer grid on commensurate energies and integer spins has a tensor Vandermonde energy Jacobian with explicit exponential conditioning. Small energy movements can prescribe the next complete odd crossing block while preserving every lower mixed jet. The accepted canonical cell reserve plants every order's grid simultaneously, and a finite witness with an old occupied frame can be joined to such a tail while restoring its old jets. Fixed-charge Cardy counting forces these grids to energies of order $N^2/a$, making the high-order response radius quadratically small. Fitting inherited next-block defects into that radius remains unproved. Exact signed circuits require literal removable copies; they are not automatically positive additions.

Root read each new branch derivation once for integration. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The sharp value, matching sequence and equality of slopes remain unresolved. The immediate constructive target is now an affordable full nonnegative annulus or a complete signed quadrature-error estimate, with the actual noncanonical profile constraint retained. The read-only quota query showed $71\%$ remaining at the latest observation. The exploration goal remains active.

All branches and helpers have finished. The fourteen new notes passed scoped checks for $246$ within-file unique equation tags, $56$ local references, math delimiters, whitespace and final newlines. Added integration references resolve, and `git diff --check` passed. No numerical producer was needed. The fourteen notes, two earlier scope updates, result and log form the eighteen-file commit scope.

## 2026-10-25: fifty-fifth exploration batch

The preceding goal turn made progress by removing the annulus-floor condition, constructing a positive shaped quadrature target, deriving a physical first cutoff inverse and preparing actual integer controllers. This batch began at clean commit 9220eef with the entry reread in full. The previous turn is classified as progress. Research targeted the actual full obstacle, complete quadrature error, coupled cutoff propagation, arithmetic recovery and all-level integer transport. No unchanged certificate was rerun and no independent audit was commissioned.

The [obstacle boundary-energy flow](obstacle-boundary-energy-flow.md) changes the remaining full-annulus target into an exact signed cost integral. Hold the outer Hilbert space and threshold constraint fixed while enlarging the constrained annulus to $\Omega_B$. Its actual restricted minimum satisfies
$\mathcal E_a'(B)=B^{-1}\sum_{|J|<2B}[g_B(\tau_J(B),J)_-]^2$.
A two-sided sliver estimate includes the readjustment of every old contact point, without assuming differentiability of the contact set. One-sided formulas cover spin-row openings. Nested minimum-energy projections give $Q(\eta_{B_2}-\eta_{B_1})\le\mathcal E_a(B_2)-\mathcal E_a(B_1)$. A finite boundary-cost integral through $C$ therefore constructs a strong energy and ordinary-measure limit that is an admitted full nonnegative repair, with minimum energy equal to that integral. A strict root-energy cap invokes integer transfer directly, without a separate full-dual attainment assumption. The required asymptotic integral estimate remains open.

The same flow has attained initial rate $R(b)=4\pi\sqrt{b(1+b)}$ for every fixed $\kappa<b\le\kappa/(1-\kappa)$. Actual restricted minimizers can have exponentially small relative contact mass in a warm subannulus while adding its constraints changes the minimum energy at the entire leading rate. The separate [canonical-penalty cone obstruction](canonical-penalty-cone-obstruction.md) explains a related failure of a generic bootstrap. A normalized positive cold window obeys both the actual canonical-moment penalty and the available relative warm concentration bounds, yet makes the best weakened capacity estimate exceed the reserve. Its actual signed-source pairing is positive, so it is inactive in the true obstacle. The full signed pairing cannot be replaced by those weaker bounds.

The [raw quadrature theorem](positive-quadrature-raw-tail.md) proves the complete raw exterior estimate for every degree ratio in $[.65,.66]$. Positive Peano kernels give two complementary bounds: total kernel mass from a Laguerre trial polynomial, and a weighted small-input bound before any complex differentiation. Together they handle the rational spinning phase near its apparent origin pole. Every arithmetic denominator retains a summable $m^{-2}$ factor; row mass and the scalar first shaped-radius moment cancel the continued constants and scalar rank term exactly. The resulting raw field is at most $e^{-a/20}H^\xi$ throughout the unbounded shaped exterior, including every spin edge. This is actual cancellation despite source variation of the reserve's full exponent.

The nonraw half of the same design is settled negatively in [the all-spin Gaussian obstruction](all-spin-gaussian-inverse-obstruction.md). First, [the scalar theorem](actual-scalar-gaussian-window.md) derives the exact canonical-weight Gaussian resolvent asymptotic using a regular soft/hard endpoint Riemann--Hilbert construction. The exact null-factor prefactor and inactive finite endpoint are included. The actual order-$32$ window retains $Hf-f$, with a nonzero leading factor at its dominant complex saddle. The [contour lemma](gaussian-cold-saddle-contour.md) proves strict concavity on the conformal circle, isolates the conjugate maximum and bounds the appended inactive portion below it. Its finite interval calculation is recorded in [the contour producer](verify-gaussian-cold-saddle-contour.py). The action is $G=8.1014197206354\ldots>T=7.5398223686\ldots$.

The full-spin proof controls the same contour uniformly on small scaled spins. Its phase decreases with squared spin, and the rows $J=O(\sqrt a)$ supply a nonzero complex Gaussian factor. The remaining spin rows have absolute action below the reserve, using positive Gaussian weights, the explicit linear-field equilibrium zero distribution and Markov--Stieltjes inequalities. The difference between the physical window and its entire continuation above the cold cutoff has only the source-variation rate $T$ and is retained. Root suggested a second actual window to remove the sparse-charge issue: cutoffs $C$ and $C-1$ multiply the dominant saddle by two noncollinear complex factors. The floor in $n=\lfloor.66a\rfloor$ adds only a bounded nonzero factor. Their maximum therefore has rate $G$ at every sufficiently large real charge. The global odd identity, applied to the exact threshold-free inverse source, gives
$\liminf_{a\to\infty}a^{-1}\log\mathcal E_C(\sigma_a)\ge G$.
The full MWK remainder, protected unit and threshold anchors are subleading and cannot cancel it. This excludes the strict nonraw-budget criterion for this fixed degree schedule even on sparse charge families. Other schedules, subband quadrature, positive moment designs and exterior estimates using further cancellation remain open. The previous source-reduction note was updated only to record these new scopes.

An independent [scalar numerical diagnostic](positive-quadrature-cold-pilot.md) evaluated the actual Gaussian rule and both window terms at $a=50,100,150$, with $n/a=.66$. Its signed rates were approximately $8.10532,8.08566,8.11067$, with a sign change and no cancellation by the compact term. Increased precision and integration resolution at two charges gave stable values. The [record](positive-quadrature-cold-pilot.json) includes nodes, weights, separate signed errors and the [producer](positive-quadrature-cold-pilot.py) hash. This is explicitly an uncertified diagnostic, not an input to the analytic saddle theorem or a standalone inverse certificate.

The [actual coupled cutoff inverse](combined-cutoff-inverse.md) closes the sharp first/second coefficient interface on the small-spin cold region. Exact reflection identifies the second pivot with a translated first inverse at opposite spin. The reduced atomic block has a strict feedback contraction. Its continuous part smooths measures before any moving-atom comparison, so a screened local inverse construction gives one shared weight $\int(p_*+\epsilon)\,dE$ for the actual two-component inverse. Fixed finite compositions multiply constants rather than repeatedly adding the propagation action. Explicit ordered coefficients give a monic row-degree-four common free-wave operator. Acting on the actual signed cold source and propagating to $.28a$ costs at most $6.541803<T$ in this auxiliary/coefficient norm.

That bound is not the cost of a complete modular repair. The common annihilator retains the original Klein--Gordon channel poles, and its inverse has not been priced by the smaller elimination rate. The full Bessel channels require their higher multiplicities as well. Cutting an auxiliary vector potential creates all its constraint components; scalar elimination can restore tails. The note keeps these distinctions explicit rather than assigning the coefficient bound to an unconstructed physical response.

The [compact boundary-control note](compact-boundary-control.md) supplies exact finite controls for the frozen growing conjugate pair. Two ordinary energy bumps work uniformly as the two energy poles coalesce; three consecutive integer rows can instead realize any pair target by depletion alone, using a positive quadratic relation for their shared row root. Restricting the controls to the actual positive donor set and filling its small negative patches first preserves nonnegativity while solving the exact moments. Their finite-pair cost fits a scalar canonical reserve at $.21a$. Infinitely many imaginary compatibility conditions still prevent claiming a compact potential or full scalar donor. A further source-specific calculation splits the complete odd-window identity before taking absolute values: the signed collar source $-r_a$ below $da$, $d\le.1725$, has moment upper rate $R_\kappa+h_c(d)$ for $c=.35,.36$, strictly better than $R_\kappa+h_c(\kappa)$. Threshold six, the protected atom, horizontal parts of the inner band and the infinite response tail are retained. This coupled gain has not been transferred to the separate original channel residues.

The [radial-gap transfer](radial-gap-canonical-tail-transfer.md) broadens the nonnegative-annulus bridge. Any finite positive head in $\Omega_{\beta a}$, including arbitrary real atomic weights, can be rounded while preserving $E\ge\kappa a$. The shaped interior need not be empty and no protected unit is needed. Root's radial geometry bound gives complete rounding action $4\pi(\beta-\kappa/2)$; thus a supplied canonical exterior suffices whenever $\kappa\le\beta$ and $\beta-\kappa/2<\sqrt\beta$. The actual arbitrary-input canonical splice remains missing. Its completion kernel is not an idempotent reconstruction, and an atomic input cannot be assigned finite ordinary-density energy without an additional construction. Equality of the full real and integral slopes is not inferred.

The [actual narrow-boost cost](actual-atom-boost-cost.md) proves that one proposed global shortcut has an actual obstruction. Accepted canonical integer spectra contain critical-rate scalar packets at every sufficiently late integer energy, uniformly in charge. A packet near $n\asymp T^{-1/p}$, $p>5$, remains inside a boost-sized interval, while the entire boosted MWK subtraction there is smaller than one quarter of its mass. The complete restored residual therefore forces a polynomial-density constant with logarithm at least of order $\sqrt a\,T^{-1/(2p)}$. Every admitted finite-energy source realizing that residual has the same leading lower rate by local positive-form observation. Exponentially narrow compact boost support consequently has superexponential global cost on actual integer inputs. The observation energy is exponentially larger than charge, so local truncation, a different splice, or a larger support with small variance is not excluded.

The [unit-copy grid theorem](unit-copy-jet-reserve.md) improves actual finite controller availability. Exponentially increasing grid multiplicities are unnecessary: one occupied copy at every grid point gives the same tensor energy Jacobian with only an additional exponential inverse factor. Polynomial packet mass permits simultaneous canonical planting for every order at $E_N=Ra+vN$, with explicit complete mixed-block radius $e^{-2\pi Ra-O(N)}$. The earlier quadratic onset remains valid for its particular exponentially weighted packets. Comparing the actual moving-temperature tail coefficients with the new late-controller radius still does not certify a graft: the leading thermal factors cancel, leaving the Cardy factor and conditioning loss.

The [finite-transport rigidity theorem](finite-transport-rigidity.md) gives a stronger all-level conclusion. A compact atomic head change plus paired tail movements with finite total radial displacement cannot change the thermal energy measure of two discrete spectra with the same complete vacuum and exact modularity. The paired circle lift is a tempered distribution; its Fourier transform is continuous under the transport hypothesis. Thermal reciprocity makes it Fourier invariant, while its discrete-circle support is singular, forcing zero. An exponential-transport variant also follows from analyticity at zero inverse temperature. Polynomially many unit-copy controllers with exponentially shrinking movements therefore cannot complete a genuine higher-gap head through every order, regardless of inherited correlations or moving those sparse packets farther outward. A larger donor family subject to the same exponential movement envelope needs a quadratic energy scale by actual Cardy counting. A successful construction must leave this finite-transport setup.

The [compact-head gap obstruction](compact-head-gap-obstruction.md) gives a source-aligned finite-order statement. For an actual reference with a protected unit at $\kappa_0a$, an odd thermal test of order at most $Ka$ is nonnegative on $[\kappa_1a,\beta a]$ and negative on the entire old head below $\beta a$. A Chebyshev polynomial suppresses its positive contribution against the old count, whose bound retains the full vacuum. A scaled Fourier-odd Gaussian projection, linear-order Laguerre truncation and a first-jet sign adjustment make it a genuine crossing test with trace norm at most $e^{Ca}$. Every positive higher-gap replacement head therefore has source separation and some normalized low Laguerre residual at least $ce^{-Ca}$, independent of its mass. This excludes arbitrarily high exact compact-head matching, without comparing the lower bound to an actual canonical tail repair radius or excluding a changed tail.

The [Niebur arithmetic recovery](niebur-arithmetic-recovery.md) replaces the previous slow geometric forcing sum by explicit eigenfunction seeds and a factorially bounded Bessel-order tail. Reciprocity moves each desired continued coefficient to the first output harmonic, avoiding an exponentially small higher-harmonic divisor. Even orders use the Neumann energy certificate; odd orders use a Dirichlet maximum principle. Arb Chebyshev interpolation on a fixed complex ellipse encloses the entire arc residual. The first [record](niebur-arithmetic-recovery-n1.json) certifies $7.2985989489727687982808007<b_1<7.2985989489727780488887261$, with total error below $4.626\times10^{-15}$ including the infinite order tail. Candidate construction and residual certification are separate; the latter does not assume an accurate linear solve.

The [complete Niebur kernel expansion](full-kernel-niebur-expansion.md) gives a further exact use of these coefficients. The even nonzero-spin kernel is a separable Chebyshev series with a factorial compact tail, retaining its continued constant and every cosine denominator. Its scalar and rank terms remain separate. The same formula continues to the paired polar spin-one vacuum columns, with an explicit polar cutoff in its tail bound. The arithmetic run for bare $b_n$ uses alternating parity; it does not yet provide all the even Niebur coefficients required by this full physical-kernel expansion. No compact inverse or actual boundary-sign result is claimed.

The planned $b_1,\ldots,b_4$ recovery used a larger fixed trial dimension. Its candidate construction failed before producing an interval: some narrow-ball $K_0$ evaluations used for normalization enclosed zero, making the candidate matrix nonfinite. The earlier valid $b_1$ certificate is unaffected. The larger block was left unfinished, and the producer was restored to its successful one-input path. This numerical failure is not evidence about a physical sign or spectral obstruction.

Root read each new branch derivation once for integration and incorporated the paired-window strengthening needed by the problem's sparse-charge quantifier. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$. The sharp value, matching sequence and equality of slopes remain unresolved. The next constructive targets are the actual negative-boundary energy integral, full signed original-channel cancellation with compact physical control, and a different positive head or early canonical splice. The new arithmetic representation makes a complete finite-kernel calculation more concrete, but its first certified coefficient is not that calculation. The latest read-only quota observation showed $53\%$ remaining. The exploration goal remains active.

All branches and helpers have finished. The sixteen new notes passed scoped checks for $287$ within-file unique equation tags, $73$ local references, math delimiters, whitespace and final newlines. Added integration references resolve; all three new Python producers compile, both numerical JSON records parse, and the scalar pilot's recorded producer hash matches. The successful arithmetic record retains its stated input, truncation parameters and twenty-one order contributions. `git diff --check` passed. Completed numerical runs and unchanged certificates were not replayed. The twenty-one new files, earlier quadrature scope update, result and log form the twenty-four-file commit scope.


## 2026-10-25: fifty-sixth exploration batch

The preceding goal turn made progress through the actual negative-boundary energy law, an all-spin Gaussian inverse obstruction, complete Niebur kernel access and finite radial-transport rigidity. This batch began at clean commit e5732dc with the entry reread in full. The previous turn is classified as progress. Work pursued actual post-transition obstacle estimates, a physical full-kernel computation, full Bessel-channel propagation, different positive heads and tail operations outside the finite-transport setup. No unchanged certificate was rerun and no independent audit was commissioned.

The [canonical comparison theorem](canonical-comparison-obstacle-envelope.md) changes the actual restricted-obstacle upper bound after the saddle enters the allowed annulus. Prescribing the canonical continuum on $\Omega_{ba}\setminus\Omega_{\kappa a}$ cancels the canonical forcing there. The leading inverse action becomes the endpoint $H_\kappa(b)=4\pi[\sqrt\kappa+\sqrt{b(b-\kappa)}]$ for $b>\kappa/(1-\kappa)$, while the complete remainder retains its separate bound $2\pi\sqrt b+4\pi b$. Their maximum $G_\kappa(b)$ is strictly below the old clearing rate $R_b$. At the fixed cutoff $b=.3$, the actual restricted minimum is below the reserve. This is an upper bound for a new comparison mechanism, not a claim that its rate is attained or that an exactly canonical strip has an affordable outer completion.

The same theorem proves the exact identity $\mathcal C_a(B)=\mathcal E_a(B)+\|p_B-\rho_a^{(1)}\|_{T_A^{-1}}^2+2\int\rho_a^{(1)}w_B$. It gives actual relative canonical alignment in inverse norm, leading inverse-energy retention and an absolute canonical contact moment. Root supplied the edge-absorption step converting this to absolute contact-mass and supremum rate $2G_\kappa(b)-4\pi\sqrt\kappa$. Every physical edge is retained; no positive density lower bound is imposed at its zero.

Root then suggested using positive-form observation on the complete analytic warm response. The resulting argument proves $\sup_Y|P\eta_B|\le\operatorname{poly}(a)\sqrt{Q(\eta_B)}$, with $Y=\Omega_C\setminus\Omega_B$. The exact price coefficient is bounded by $\alpha_B^2\le\gamma Q(\eta_B)/(\Gamma\delta)$, and the full analytic branch extends across the outer support with an exponentially smaller exterior price correction. Unit right-interval observations and polynomial approximation therefore cover even arbitrarily short top rows. The frozen warm negative set beyond shaped radius $sa$ lies in an exponentially thin physical-edge layer when $4\pi\sqrt s>G_\kappa(b)$; its negative $L^2$ rate is at most $(5G_\kappa(b)-4\pi\sqrt s)/4$. At the initial transition the warm crossover is $\kappa/(1-\kappa)^2$. These are fixed-cutoff response estimates, not an energy bound for repairing that remaining set or a bound uniform as $B\uparrow C$.

The [delayed threshold-transport obstruction](delayed-threshold-transport.md) excludes another inexpensive candidate. Keep the actual interior inverse fixed, allow any real coefficient of the original threshold anchor, and add any admitted signed mixture of anchors whose cutoffs lie beyond a fixed macroscopic delay. Later anchors vanish on the first collar. Two nonnegative physical tests there, one untilted and one differentiated, impose incompatible upper and lower bounds on the remaining original-price coefficient. The exclusion is independent of coefficient size and energy. It does not cover new cutoffs accumulating at the original gap or a changed inverse source.

The [all-even Niebur calculation](physical-niebur-coefficient.md) certifies all 153 coefficients $a_k^+(n)$ for $n=1,2,4$ and orders zero through fifty. A positive-real Tricomi-$U$ formula and monotone endpoint enclosure resolve the earlier integer-order $K$ normalization failure. The new producer uses 64 trial modes, 192 residual samples, 140 decimal digits and one thread. Its candidate solve is separate from the full Neumann residual certificate. The resulting complete nonzero-spin kernel errors, with coefficient serialization and factorial tails, are below $2.082\times10^{-34}$ on the outer physical band and $5.312\times10^{-25}$ for the outer paired polar source. The old bare-$b_1$ producer and certificate were not replayed.

The [finite physical compiler](physical-finite-kernel.md) supplies the missing scalar and mixed Ramanujan blocks, separate rank term, four MWK polar columns, protected scalar unit and exact threshold anchor. At $a=17/5$, $D=B=.51$, $C=1.224$, normalized row coordinates avoid the almost degenerate spin-one interval. Interval LDL tests retain all 102 and 153 positive pivots and certify both actual compressed inverses. The compact capacity is positive, approximately $2.6053475941563\times10^{-8}$, with complete threshold and inverse error propagation. The actual exterior regular traces are $v_0(D)=84962501.1159415\ldots>0$ and $v_{\pm1}(D)=-9536620.09470638\ldots<0$. This proves the mixed-sign hypothesis locally at one finite charge; neither a neighborhood width nor a uniform large-charge sign theorem was computed.

At root's suggestion, the same saved trace intervals were used for the initial actual obstacle cost. They give $\mathcal E_a'(D+)=2v_1(D)^2/D$ and $J_C'(D+)=(v_0(D)^2+2v_1(D)^2)/D$, with ratio $0.02457857352965934947682740\pm9\times10^{-27}$. Thus the actual positivity-only initial cost is about $2.45786\%$ of full clearing. No inverse rerun was needed. The coefficient calculation took about $37.83$ seconds and the physical calculation about $1.83$ seconds. The final producer also emits this derived flux; its saved primitive fields were unchanged when that derived field was added.

Root wrote the [finite-moment obstacle certificate](finite-moment-obstacle-certificate.md). A finite-rank screened approximation reduces the continuous contact density to finitely many moment equations, with the identity operator exact. A trial vector and its moment residual, together with full screened-kernel and source errors, yield direct inner and warm sign tests and an upper bound for the energy of the exact admitted lift. A separate finite coercivity test gives distance to the true zero-floor minimizer and enclosures of its incoming boundary flux. The proof does not assume stable contact intervals. Neither a bare-kernel error nor finite sampled signs replace the complete interval conditions. This provides a concrete next calculation, not a new asymptotic certificate.

A [positive three-node replacement](positive-window-moment-replacement.md) changes only $\Omega_{.27a}$ on the old spin rows, preserving the canonical outer annulus. It matches ordinary row mass and the actual windows at $C,C+1$ exactly with positive weights above the gap. Its source variation has a strict raw exterior margin. The next window nevertheless detects a fixed positive weighted variance on every changed row. A zero-origin second window difference, retaining the short $C$ to $C+2$ sliver, proves actual inverse-part lower rate $4\pi\sqrt{\beta(1+\beta)}=8.7928683\ldots>T$ at every sufficiently large charge. This excludes that explicit finite-mode design, not general positive head interpolation.

The [cold-tilted subband rule](cold-tilted-subband-quadrature.md) gives a different concrete candidate. Its Gaussian measure is the exact canonical measure times the positive transform $Hf_{32,.7a}$ on the same strict subband. With $n=\lfloor a/20\rfloor$, a uniform logarithmic-derivative comparison proves that every node lies strictly above the proposed gap. Dividing by the transform preserves positive weights and exact generalized moments. The source variation has rate at most $4\pi\sqrt{.27}<T$, and the canonical outer annulus is retained. The exact full inverse error is a Gaussian error of the actual inverse column divided by the transform; its nonraw bound remains open. The new construction does not tune the excluded all-band Gaussian schedule.

The [counting-discrepancy rigidity theorem](counting-discrepancy-rigidity.md) gives a further actual tail compatibility condition. A nonzero energy atom $m_*$ at $E_*$ in a same-vacuum modular difference forces $\limsup_{X\to\infty}|H(X)|X^{-1/4}\ge c|m_*|E_*^{-3/4}$. When this limsup is finite it supplies the tempered distribution class; a shrinking-annulus test and a uniform two-term Bessel bound then isolate the atom. Infinite limsup already satisfies the conclusion. Thus bounded aggregate phase carries on any fixed finite spin set fail even when radial transport diverges. The theorem also excludes bounded aggregate discrepancy between a nonatomic exact modular reference and an exact discrete integerization. Dense full-spin carriers can escape the necessary scale but still lack a signed mixed-moment completion and startup positivity budget.

The [tiny-variance splice obstruction](actual-variance-splice-cost.md) concerns actual planted integer packets at energy $ba=O(a)$ beyond the splice cutoff. An even positive boost with shrinking support and standard deviation $e^{-sa+o(a)}$ retains most of a critical-rate packet inside an interval of logarithmic width proportional to that deviation. The full restored canonical terms and the required target mass there are exponentially smaller. Positive-form observation forces every admitted ordinary-source repair, including the full anchor, to have root-energy rate at least $4\pi\sqrt b+s/2>T$ for $b>\beta$. A sublinear change of vacuum charge does not help. This excludes a broad-support, tiny-variance escape at proportional energy; direct tail replacement without that ordinary-source budget remains open.


The [four-channel resolvent](four-channel-resolvent.md) moves beyond the earlier coefficient-only inverse. The two full radial Bessel channels conjugate to one inverse-square potential. Duhamel and the ordinary integer-row causal inverse construct actual signed measure Green operators, whose gauge difference is explicit. Across two cutoffs the signed sum of four Green maps is unconditional on the stated compact radial region; identifying it with a common scalar-generator inverse still requires the specified difference-inverse domains. The actual signed cold source reaches $E=.28a$ with potential rate at most $6.577007<T$, keeping original KG growth once rather than adding four actions.

An exact retarded Dirichlet-wave representation then retains proper-time spin displacement in that bound. The reached donor cone stays uniformly away from physical spin edges, and its canonical action exceeds the potential action by at least $.0724916$. Elementary cone geometry also keeps these potentials outside the protected inner shaped band through the donor slab, for a sufficiently small cold source collar. The resulting estimate is a canonical-weighted $L^2$ potential bound, not pointwise positivity of a completed donor. The principal-mode coefficient is an exact target-dependent combination of the original entire and compact Fourier-channel moments. The known coupled physical-window estimate does not yet bound that frequency combination. Cutting individual component potentials gives ordinary compact responses but leaves a difference-inverse tail in their scalar coupling. The note records the exact compact coupling equations and distinguishes the known one-cutoff finite-range filter from the unresolved two-cutoff problem. Full modular inverse energy remains a separate obligation even after finite-window cancellation.

Root read every new branch derivation and both producers once for integration. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$; the sharp value, matching sequence and equality of slopes remain unresolved. The strongest next targets are the actual post-transition boundary integral, the complete inverse of the concrete cold-tilted positive head, and compact scalar coupling of the now affordable full-channel potentials. The exact finite kernel supplies actual signs rather than a threshold-only proxy, but its one-charge certificate does not settle their asymptotic behavior. The latest read-only quota observation showed $36\%$ remaining. The exploration goal remains active.

All branches and helpers have finished. The ten new notes passed scoped checks for $201$ within-file unique equation tags, $56$ local references, math delimiters, whitespace and final newlines. All $23$ added integration references resolve. Both new Python producers compile and both JSON records parse; the coefficient record contains the complete $153$ even-order entries, and the physical record retains the stated case, $102/153$ pivot counts, opposite boundary signs and derived flux. `git diff --check` passed. Neither completed numerical producer nor an unchanged certificate was replayed. The fourteen new files, result and log form the sixteen-file commit scope.

## 2026-10-25: fifty-seventh exploration batch

The preceding goal turn made progress through actual finite boundary signs, the post-transition canonical comparison, and full Bessel-channel potentials. This batch began at clean commit c223963 with the entry reread in full. The previous turn is classified as progress. The team pursued actual continuous contact and full-annulus positivity, a source-sensitive continuation mechanism, a different full-window positive design, finite turning-point controls, actual-donor transport and finite radial controller conditioning. No independent audit was commissioned and no unchanged certificate was replayed.

The main constructive result is the [actual positive annulus repair](physical-obstacle-profile.md) at $a=17/5$, $D=.51$, $C=1.224$. The new [screened model](physical-obstacle-model.md) exports 154 row features for the complete physical kernel and source after inner elimination and threshold projection. It retains the full MWK quartet, protected scalar unit, scalar rank term, all arithmetic coefficients and exact physical measures. The accepted coefficient and inverse-coercivity records are read-only inputs. The resulting uniform source error is below $2.619\times10^{-17}$ and full obstacle-kernel error below $4.982\times10^{-24}$.

Four continuous finite-model solves at $B=.65,.85,1.05,1.18$ find the same contact interval on $J=\pm1$, with no scalar or spin-two contact. The interval is $1.00019607843137\ldots\le E\le1.01298847332584\ldots$, or shaped radius $.51$ to $.58734231501209\ldots$. The computed repair energy remains $1.54447773497\times10^{13}$ while the finite full-clearing energy grows from $7.3177\times10^{16}$ to $3.0094\times10^{24}$. These four profiles are explicitly diagnostics of the finite model; no enclosure of the physical minimizer or interval-in-cutoff plateau is inferred.

A single additional buffered candidate at $B=.65$ produces an actual ordinary repair. Its exact dyadic switching coefficients are saved. Complete polynomial root isolation includes every real root, and interval moment integration retains the root enclosures and both signed-spin measure factors. The positive-part residual is below $1.645\times10^{-38}$. With buffer $10^{-8}$ and the complete physical comparison error, the actual continuum is above $9.9999999623\times10^{-9}$ on the constrained region and above $9.3796776750\times10^6$ on the entire rest of the annulus. The exact admitted lift preserves the zero inner continuum, protected unit and threshold. Its actual repair energy is below $1.5444777349706761\times10^{13}$, without a coercivity or contact-stability assumption for the minimizer.

The [saved-data energy addendum](physical-obstacle-initial-energy.py) recovers the baseline density energy from the saved screened-source polynomial and source Gram integrals, with no new inverse or old certificate run. It gives $Q(p_D)=362899032281755.953722369\pm4.31\times10^{-10}$. Exact orthogonality to the threshold-free repair gives total energy below $378343809631462.715$ and root energy below $19451061.915264748$. At the same charge, actual price evaluations certify that $h=\zeta_C|_X$ has a negative scalar value and a positive spin-one value; the full compatibility pairing is $\langle h,f\rangle=-50184.90321791878\pm3.29\times10^{-12}$. These price signs are distinct from the earlier signs of the initialized continuum. No exterior integer completion or charge-uniform estimate follows from this one-charge certificate.

The [actual obstacle plateau theorem](edge-driven-obstacle-plateau.md) gives an analytic continuation mechanism. If a fixed entry cutoff has upper root-energy rate $H<4\pi\sqrt{b_0}=S_0$, every later fixed cutoff below $\beta$ has relative energy increase at most $e^{-(S_0-H)a/2+o(a)}$. Uniform complete-response observation confines negative boundary values to exponentially short intervals after spin rows open. The exact relation $\tau_J(B)-|J|=(B-|J|/2)^2/B$, followed by the boundary-energy law and a first-doubling contradiction, bounds the whole interval of cutoffs. The complete source stabilizes in relative energy norm with exponent $-(S_0-H)/4$. At $\kappa=.15$ an entry must lie beyond $\kappa/(1-\kappa)^2$; the current canonical comparator stays strictly above the required action and cannot supply it. The limit at $C$ remains separate.

Root wrote the [full threshold-bracket certificate](threshold-bracket-annulus-repair.md). Any two full-annulus positive ordinary candidates with opposite threshold errors have an exact convex combination preserving positivity and restoring threshold zero, at energy no greater than the larger endpoint energy. A nonsingular Schur obstacle with one real multiplier generates a continuous nonincreasing scalar residual. Its tails have slopes given by the squared Schur distances of $h$ and $-h$ from the positive cone, so actual mixed signs give a finite bracket. Buffered finite-moment residuals certify both endpoints without solving the singular projected operator or an exact scalar root. This supplies a full-endpoint computational mechanism; the new physical repair happened to succeed by localized contact and did not require this bracket solve. No asymptotically affordable bracket is yet available.

The fixed [cold-tilted positive head](cold-tilted-subband-quadrature.md) is now excluded by its [actual inverse obstruction](cold-tilted-inverse-obstruction.md). The exact spin-coupled derivative bound puts every node above $.472$, and uniform regular orthogonal-polynomial asymptotics plus the Markov--Stieltjes inequalities bound its reweighted atom by the local canonical exponential mass. A probe at $p=.285$ has its scalar saddle below $.471$. The full zero-origin window difference detects a missed canonical moment with one sign on every sufficiently large charge, including all changed spins. Both its direct tail and its raw-response tail are retained. The actual inverse part has lower rate $4\pi\sqrt{p(1+p)}=7.604731\ldots>T$, so the threshold anchor cannot repair the budget. The same argument applies to any positive head excluding that saddle while retaining its local canonical mass envelope. An affordable successor must retain colder allowed mass or create an exponential excess somewhere on its remaining support; no parameter scan of the failed rule was undertaken.

A genuinely different [Bessel-order Chebyshev construction](bessel-order-chebyshev-quadrature.md) is positive and exact for the actual full window. The bi-infinite coefficient Toeplitz matrix of $\exp(Az+b/z)$ factors into two totally nonnegative Poisson matrices. A factorial Vandermonde minor makes every relevant product minor strictly positive. Derivative shifts and column reversal then prove the extended complete Chebyshev property of $\{1,H_{-M},\ldots,H_M\}$. Generalized Gaussian quadrature gives $M+1$ positive nodes matching ordinary mass and both terms of every actual window through the stated order. Root pointed out that negative orders should be included rather than treating the compact term as a polynomial. This also gives an extensive family of admissible cutoff derivatives under $n-r\ge32$ and $n+r+1\le M$. The exact allowed-interval moment-cone criterion is stated, but its useful growing-order feasibility and complete inverse cost remain open.

The [turning-point analysis](turning-continuation.md) resolves the proposed bare noncompact Green continuation. An exact finite Riemann/image kernel gives the physical sampled traces, including all Fourier aliases. The minus response density has a generic $p^{-n-1/2}$ singularity at $p=R^2=0$. Smooth source data need 32 singular jets cancelled for ordinary integrability and 33 for local Hilbert admissibility. For a nonzero leading trace used directly as a modular source, the identity part of the quadratic energy diverges one cutoff power faster than the bounded kernel contribution. High-jet statements keep their source-regularity qualification; the leading trace is already an ordinary pairing. A Green potential still requires a separate map to the modular source.

The same calculation supplies a constructive finite-trace alternative. At a fixed row-Fourier angle there are at most two growing aliases. Cancelling the first two sampled jets gives a two-by-two system; entire dependence removes both merging-endpoint denominators through an interpolation-remainder estimate. Every growing-channel moment is then bounded by a polynomial times source variation. Two ordinary bumps with radial support in $(h,2h)$ realize those two conditions independently on each reached row. Their available absolute trace price has rate $8.674386>T$, so the calculation proves realizability but not affordability for the actual signed cold source. Actual signed trace cancellation, all required admissibility jets, a compatible exterior continuation and the complete modular lift remain unresolved.

The [actual boost endpoint theorem](actual-boost-endpoint-transport.md) gives an immediate full-family donor estimate for any actual real input. Uniform Lorentz averaging obeys $|\sigma_{\rm pol}(f)|\le2T\int\sqrt{E^2-J^2}|\partial_Ef|\,d\beta$, with all vacuum terms and spin edges retained. This controls velocity amplitude without a late onset or canonical density floor. Literal inverse transport has bounded velocity but divergent integrated spatial Lipschitz norm and collapses its continuous donor to the original real atoms. An actual small fractional pilot below an old integer gap remains a noninteger isolated component under bounded row-preserving mass transport. The example changes its input gap and is not an extremal-slope obstruction. A separate fixed-$a>2$ odd-Laguerre diagnostic excludes raw finite-$p$ donor frames for polar restoration when $p>1$. The useful remaining interface is crossing-null redistribution that changes component counts while retaining donor capacity.

The [physical Laguerre quadrature frame](physical-laguerre-quadrature-frame.md) supplies polynomial finite radial conditioning. The exact odd derivative Gram, a fixed-cutoff Hankel observability bound and Hardy's inequality give $c_{u_0}/[64(N+1)^2]$. Shifted Gauss--Laguerre quadrature represents this integral exactly with polynomial physical sampling weights. Installed integer groups then have a polynomial nonlinear motion radius and an explicit finite compact-head source budget. Root identified an additional occupancy restriction: even one arbitrarily large fixed-cutoff grid has order $\sqrt N$ nodes in a fixed finite band and cannot fit its finite actual count. The final note retains this restriction, the simultaneous-grid accumulation problem, and the dependence of $c_{u_0}$ on a moving cutoff. Full mixed control, charge-uniform conditioning and all-level completion remain open. The attempted full-spin signed-source extension yielded no new startup budget and was not written as a separate artifact.

Root read every new derivation and all four producers once for integration. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$; the sharp value, matching sequence and integral-versus-real equality remain unresolved. The strongest next targets are an asymptotic counterpart of the actual contact localization, an affordable strict entry or full-threshold bracket, and the allowed-gap/full-inverse analysis of the new full-window positive design. The latest read-only quota observation showed $19\%$ remaining. All branches and helpers are finished; no research job remains running. The exploration goal remains active.

All sixteen new files passed the single scoped root check: nine Markdown notes contain 137 within-file unique equation tags and 44 local references; all 22 added integration references resolve. Math delimiters, whitespace and final newlines passed. The four new Python files compile without execution, and the three new JSON records parse. Metadata retains the 154-feature model, four explicitly diagnostic profiles, the exact dyadic buffered candidate, positive whole-annulus margins, opposite actual price signs and the total-energy bound. `git diff --check` passed. No numerical producer or unchanged certificate was replayed during this check. The sixteen new files, result and log form the eighteen-file commit scope.

## 2026-10-25: fifty-eighth exploration batch

The preceding batch produced an actual finite positive annulus, a conditional energy plateau and exact positive full-window quadrature. This batch began at clean commit 69445e1 with the entry reread in full; the previous turn is classified as progress. Four focused branches investigated the actual asymptotic entry forcing, necessary canonical redistribution, the allowed-gap cone of the new Bessel design and signed turning traces. No independent audit, parameter scan or numerical certificate replay was commissioned. Owner subsequently specified that exploration should continue until weekly quota reaches approximately one percent, then finish the natural batch, pause the goal and check for running subagents.

The [homogeneous canonical reduction](homogeneous-canonical-obstacle-reduction.md) gives an exact equivalence for the proposed entry cutoff. The reduced problem retains the complete physical operator, inner elimination, threshold projection, scalar rank and all arithmetic coefficients, while its forcing contains only the canonical density and no atom. Differences of the actual and reduced minimum initializers transfer every retained nonnegative annulus profile exactly. A source-sensitive column action bounds this transfer at root rate $L(b)=4\pi\sqrt{b(b+1/4)}$. The complete MWK remainder, protected column and exact threshold anchor are retained. At $b=1/4$, $L(b)=\pi\sqrt2<R_{\rm pos}<2\pi$, so the actual strict entry estimate holds if and only if it holds in the homogeneous canonical problem. Projection contraction also bounds the difference of their minimizers at this lower rate. Source homogeneity is useful analytically but is not interpreted as multiplying a physical unit vacuum.

The [canonical-floor obstruction](canonical-floor-entry-obstruction.md) fixes the price of keeping every canonical particle in that entry problem. At $D=.15a$, $B=.25a$ and $C=.36a$, the minimum over retained profiles $p\ge\rho_a^{(1)}$ has attained root-energy rate $\pi(2\sqrt{15}+\sqrt{10})/5=6.853852\ldots>2\pi$. A difference of two exact soft windows, normalized to vanish at $D$, is nonpositive on the whole annulus. The finite-charge ratio monotonicity remains valid through the smaller turning point. Its inner canonical integral has a leading all-spin endpoint asymptotic with $r=D-u$ and $J=\sqrt a\,v$; the region $E>D$ inside the shaped inner band contributes at leading order and is included. The coefficient $c^{-1/2}/(A_\kappa-c)$ has the required strict order for $\kappa=.15>1/9$. Full removed-tail energy bounds and the actual signed window identity give the lower bound, and the existing canonical comparator attains it. Every candidate below this rate must both add and remove canonical mass, each of lower ordinary-mass rate $4\pi\sqrt\kappa$ in a fixed cold subannulus. The same test has positive pairing with the zero-floor forcing, so no zero-floor entry obstruction is claimed.

The [Bessel-order gap obstruction](bessel-order-gap-obstruction.md) constrains the augmented positive design before its inverse can be estimated. The exact order recurrence decomposes the matched span into adjacent positive Bessel weights times polynomial spaces. Hence gap feasibility forces two weighted polynomial Gaussian node conditions. An elementary positive-series law gives its mean within one half of the quadratic saddle and controls the logarithmic derivative without an external varying-order asymptotic. A squared Laguerre polynomial times $E/a-\kappa$ then separates the scalar canonical source through $.27a$ from every positive target supported on $[.15a,.36a]$ whenever $M/a$ exceeds $\pi(12\sqrt{15}-10\sqrt6)/125=.5524403402\ldots$. Exponential-tail estimates retain the finite interval, and a monotone density ratio transfers the Rayleigh inequality to the actual weight. The protected gap unit pairs to zero. The result concerns the separate Bessel orders, not merely the actual odd-window differences; its equality case, lower orders and a different scalar source remain open.

Root explored a possible full-inverse estimate from the same exact two-weight module. Matching the augmented moments gives a weighted polynomial approximation bound for a complete inverse column, but the column's directional exponential growth, scalar rank behavior at the origin and short high-spin distance from the cutoff were not controlled with enough degree. The new allowed-gap ceiling removes the initially contemplated large-order regime. No inverse bound or positive-gap construction is recorded from this attempt. The next window direction is to work directly in the physical odd-window span instead of imposing its two terms separately.

The signed turning-trace branch found no new affordable cancellation. The actual physical-window identity controls a compact moment minus an entire-channel contribution; it does not separately force the first two sampled compact traces to vanish. The plus channel also carries a different radial weight, so the old modular identity cannot simply be reused there. Two fixed warm radial donor profiles lead to a two-by-two Laurent-polynomial trace matrix. A finite-row exact control would require divisibility by its determinant; a bounded inverse on the Fourier circle generally has infinitely many row coefficients and does not establish that finite-row condition. Neither the actual divisibility nor its energy budget was proved. This focused failed attempt is retained here rather than promoted to a separate result.

Root read each of the three new derivations once for integration. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$; the sharp value, matching sequence and equality of slopes remain unresolved. The two principal next targets are a positive profile with both canonical depletion and addition in the reduced entry problem, and positivity in the physical odd-window moment cone. The latest read-only quota observation showed nine percent remaining; the goal remains active under Owner's updated one-percent stopping instruction. All four branches completed this batch. Three are being assigned the focused next batch while root archives the current result.

The three new notes passed one scoped check covering 51 within-file unique equation tags, 15 local references, math delimiters, whitespace and final newlines. All eight added integration references resolve, and `git diff --check` passed. No unchanged proof or numerical certificate was replayed. The three notes, result and log form the five-file commit scope.

## 2026-10-25: fifty-ninth exploration batch

This batch continued from clean commit 3b9ada8 after the preceding three-note reduction and obstruction batch was pushed. The entry was reread in full after the intervening context recovery; the previous turn is classified as progress. Three branches pursued reduced canonical redistribution, the physical odd-window cone and a broader nonnegative window dual. Root pursued the separate outer-endpoint problem. No helper, parameter scan or numerical certificate replay was commissioned. Owner's instruction is to continue until weekly quota is approximately one percent, finish the natural batch, pause the goal and check every subagent.

Root's [edge-layer endpoint completion](edge-layer-endpoint-completion.md) closes that endpoint conditional on a strict entry rate below $2\pi$ at $B=a/4$. The actual plateau is frozen at one fixed $b<\beta$ sufficiently close to $\beta$, where the complete incoming error has rate $H<2\pi<T$. Remaining negativity is confined to physical-edge layers of thickness $e^{-(4\pi\sqrt b-H)a+o(a)}$. Its ordinary mass has rate at most $3H/2-2\pi\sqrt b$, and its $L^2$ norm at most $5H/4-\pi\sqrt b$. Full inverse columns near these edges have directional action $4\pi(\beta-b)$, rather than the larger scalar action.

The fill generally has a nonzero threshold $q$. The signed donor $-q\rho_a^{(1)}\zeta_C\mathbf1_Z/\int_Z\rho_a^{(1)}\zeta_C^2$ cancels it exactly. The Schur identity $\langle\zeta_C,S_{B,C}\zeta_C\rangle=\mathfrak c_B-\mathfrak c_C$, together with the polynomial upper operator norm, supplies a lower price-square capacity without controlling its sign. A slightly thicker physical-edge layer can be removed while retaining that capacity, and the canonical density dominates the frozen error on the remaining donor region. The donor is exponentially small relative to this positive density. Its full inverse and the edge fill both have strictly smaller root-energy rate than $H$ as the fixed collar is chosen close to $C$. The completed source changes no earlier regular continuum, has exact zero threshold and preserves the protected unit. Thus the actual entry bound alone would now imply a full positive compact initializer within the ordinary integer-transfer reserve. The endpoint is no longer an additional open condition on this route. The entry bound itself is not proved.

The [cold-window polynomial obstruction](cold-window-polynomial-obstruction.md) records a focused failed comparator. A normalized cold window at $.16a$ takes values in $[0,1]$ on the constrained annulus. Multiplying the canonical profile by $(1-tW)^2$, $t>2$, creates both canonical additions and depletion while retaining positivity. Nevertheless, every fixed-degree polynomial deformation $P_a(W)$ with $P_a(0)=1$ has root-energy lower rate $\Lambda=6.853852\ldots>2\pi$; subexponential coefficients attain that rate. The all-spin endpoint transforms of its finitely many deformation terms are analytic at a point where the removed-head transform has a pole. A finite exact evaluation matrix therefore supplies charge-dependent test coefficients annihilating the entire proposed deformation. This avoids multiplying an asymptotic error by uncontrolled polynomial coefficients and excludes arbitrary charge dependence at fixed degree. The test is signed and family-specific, so no unrestricted zero-floor lower bound is inferred.

The [positive odd-window depletion](odd-window-positive-depletion.md) supplies a complementary construction. For any fixed block width $N$, the actual odd windows can be matched exactly on every changed spin row by a positive head above $.15a$, with the protected scalar unit. The base order may be fixed, or may have any fixed positive linear ratio to charge. The construction clears the cold band and changes the canonical density on $N$ small allowed warm strips. A uniform positive logarithmic slope makes the strips exponentially better weighted donors than the cold band. Exact adjacent-order ratios reduce the normalized moment matrix to a Vandermonde matrix or a positive hyperbolic-sine kernel, so the exact correction is uniformly solvable at fixed $N$. All relative changes are exponentially small and the final density retains at least half its canonical value.

For $N\ge2$, the scalar cold moment ratio lies strictly below every warm-strip ratio. Positive additions alone cannot match it, while the sign of the first moment forces at least one positive addition. Thus genuine canonical depletion occurs in this exact positive design. The raw total-variation upper rate is $4\pi\sqrt{.15}+.14<T$. The augmented Bessel ceiling therefore cannot be interpreted as a ceiling on the largest individual actual-window order. The number of modes here stays fixed; a linear block width, full inverse and threshold costs, and a modular initializer are not established. A direct attempt to transfer the earlier squared-polynomial separator into the odd span failed because odd projection replaces its second term by a differential polynomial; a small term can change signs at the original polynomial zeros. No positivity is inferred from that projection.

The [separated soft-window dual theorem](separated-soft-window-dual.md) controls the true dual norm for a larger exclusion family. A nonnegative signed combination of the actual hard-cold windows, whose physical cutoffs remain separated by $a^{1/2+\epsilon}$ in a fixed compact scaled interval, has dual root-energy upper rate $R_{\rm pos}<2\pi$. It allows arbitrary coefficient growth and $O(a^{1/2-\epsilon})$ modes. Each scalar turning jump has polynomial size. Full positive-form observation controls the two neighboring interval norms, and analytic polynomial endpoint estimates recover the jump from those norms. This bounds the actual quadratic energy below by a polynomial multiple of the largest coefficient, so cancellations of omitted tails do not invalidate the normalization.

For a negative coefficient above the saddle transition, nonnegativity of the test at its allowed scalar canonical saddle forces a positive term there. Strong concavity gives a source-action loss at least proportional to the squared cutoff separation. The resulting factor $e^{-c a^{2\epsilon}}$ controls the sum of all such negative coefficients against the positive source pairing. The remaining adverse terms have rate at most $R_{\rm pos}$; fixed two-window pairs below the transition approach that ceiling. Continuous measures, closer cutoff clusters and arbitrary turning-layer flattening remain unproved. This is not an upper bound for the unrestricted obstacle energy.

Root read the three new branch derivations once for integration and completed the endpoint derivation. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$; the sharp value, matching sequence and equality of slopes remain unresolved. The principal constructive target is now solely the reduced strict entry estimate, with the outer endpoint available conditionally. Positive physical-window matching has a fixed-width construction but lacks a useful growing-width inverse bound. The latest quota observation showed two percent remaining. The three branches are frozen for this batch; one branch is assigned one final bounded attempt to quantify a genuinely growing odd-window block while root archives this batch, under Owner's one-percent stopping instruction.

The four new notes passed one scoped root check covering 56 within-file unique equation tags, 21 local references, math delimiters, whitespace and final newlines. All eleven added integration references resolve, and `git diff --check` passed. No unchanged proof or numerical certificate was replayed. The four notes, result and log form the six-file commit scope.

## 2026-10-25: sixtieth exploration batch

This final bounded batch began after clean commit 6f06e05 was pushed. The entry had been reread in full during the continuing exploration, and the previous batch is classified as progress. Weekly quota still showed two percent, above Owner's approximately one-percent stopping line. Two tightly scoped attempts were assigned: quantify a genuinely growing number of positive odd-window matches, and determine whether the cold-window polynomial obstruction has an explicit growing-degree extension. No helper, numerical scan or unchanged certificate replay was commissioned.

The [growing odd-window construction](growing-odd-window-depletion.md) proves an explicit unbounded-width result. At fixed base order 32, any $N(a)$ with $N(a)^2\log(N(a)+1)=o(\log a)$ is allowed; one example is $\lfloor\sqrt{\log a}/\log\log a\rfloor$. The common warm strips remain separated and uniformly away from every changed row opening. Keeping the first $N$ terms in the positive hyperbolic-sine Cauchy–Binet determinant gives a lower bound $e^{-C N^2\log(N+1)}$; cofactor estimates bound the leading inverse by the reciprocal scale. The exact Bessel mean estimate controls all adjacent-ratio products through the growing order and the strip-averaging error, giving matrix error at most $a^{-1}e^{CN}$. Consequently the exact full odd-window matrix has inverse norm $a^{o(1)}$, uniformly over integer spins.

The exponential warm reserve dominates that loss. The exact positive head retains at least half canonical density, the protected scalar unit, genuine canonical additions and depletion, and raw variation upper rate $4\pi\sqrt{.15}+.14<T$. Both terms of each physical odd window are kept. This is a quantified all-spin growing family, rather than a diagonal choice of an unspecified onset. The proved count is still below logarithmic order, and no complete inverse, threshold or exterior energy estimate is inferred.

The [quantitative cold-window obstruction](growing-cold-window-polynomial-obstruction.md) closes the second attempt in the same explicit degree regime $N(a)^2\log(N(a)+1)=o(\log a)$. A positive Laplace representation of the shifted endpoint transforms gives an Andréief determinant. Restricting its ordered integration variables to separated fixed cells produces a lower determinant bound $e^{-C N^2\log(N+1)}$ and a reciprocal interpolation bound. A Chebyshev coefficient of order $O(N^2\log N)$ detects the removed-head transform's positive pole before the shifted transforms' negative singularities. This yields a quantitative separator without assuming a sign for the augmented determinant.

The actual endpoint moments differ uniformly from those transforms by at most $O(a^{-1/4})$ for powers through $\sqrt{\log a}$. Logarithmic endpoint boxes, the Gaussian spin Riemann sum and the fixed-order Bessel Taylor remainder give this error with room. Replacing the limiting interpolation system by its exact finite-charge counterpart retains a signed functional of norm at most four and pairing at least $a^{-o(1)}$. It annihilates every deformation term before multiplication by the polynomial coefficients, so even arbitrary charge-dependent coefficients cannot evade the lower rate $\Lambda$. Subexponential coefficients retain the matching upper rate. This quantifies failure of the specified polynomial family; unrestricted positive redistribution and faster degree growth remain open.

Root read both new derivations once for integration. The main bracket remains $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<.11631431$; the sharp value, matching sequence and equality of slopes remain unresolved. The strongest constructive continuation is the reduced canonical entry estimate below $2\pi$: the full outer endpoint is now supplied conditionally. The explicit growing odd-window design offers an actual positive profile with depletion and inexpensive raw variation, but still needs a complete inverse bound. The matching degree-range obstruction rules out only the separate concentrated-window polynomial family.

At 2026-10-25 10:17 UTC, the read-only weekly quota observation reached one percent remaining. Owner's stopping condition is met. All live subagents, including every listed descendant, report completed status; none remains running. No new exploration is being started. This natural batch is being archived and synchronized, after which the active goal will be paused as Owner requested.

The two new notes passed one scoped root check covering 18 within-file unique equation tags, six local references, math delimiters, whitespace and final newlines. All seven added integration references resolve, and `git diff --check` passed. No numerical producer or unchanged certificate was replayed. The two notes, result and log form the four-file commit scope.
