# Research result

The sharp constant $\gamma_{\mathbb Z}$ is not determined. The current bracket, using the accepted source theorem and the improved upper bound derived in this unit, is

$$
\boxed{\frac1{12}<\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le0.11674782.}
$$

The upper bound improves the accepted $0.116837$ by $8.918\times10^{-5}$ and retains its published HMR kernel premise. An exact signed-vacuum completion gives rational-to-integer transfer in a fixed small-gap interval, without improving the known lower slope. The boost construction now has the moment reserve needed for eventual tail integerization; connecting it to the desired gap remains unproved. New analytic deductions have recorded derivations; only the new angular cover received a separate geometry check, not a review of every new proof.

## Baseline

The authoritative [problem statement](../input/59-integral-modular-extremal-gap.md) asks for a universal asymptotic upper bound and a matching sequence in the complete integral uncensored spectral class. It permits sparse central charges and requires neither exact attainment at finite charge nor an ordinary large-charge limit. The central charge is per chirality: $c_L=c_R=c$, and $a=(c-1)/12$.

The adopted [source theorem](../input/paper/sections/02-setup.tex) gives $\Delta_1=(1+\kappa)a$ for every fixed sufficiently small positive $\kappa$ and all sufficiently large real $c$. This proves the strict lower bound $\gamma_{\mathbb Z}>1/12$. Its sufficient interval is not the globally optimal interval and does not specify a numerical endpoint without additional estimates.

The cited [upper-bound report](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/REPORT.md) proves $\Delta_1<0.116837c$ at every sufficiently large real charge in a larger positive thermal class. Its published HMR kernel-positivity input is explicitly retained. Since that theorem does not require integral multiplicities, it applies to both classes in the displayed bracket.

The earlier quantitative construction gives the additional **conditional** bound

$$
\gamma_{\mathbb Z}\ge\frac{1.142351}{12}
=0.09519591666\ldots
$$

originally under its P1–P4 analytic and integer-design premises; see the cited [reference assessment](../../modular-bootstrap-kappa-bound-2/input/reference-assessment.md). The [new tail-transfer theorem](../work/quantitative-lower.md) removes the separate integer-design and numerical tail-constant assumptions using the accepted v2 paper. The quantitative shaped initialization still remains a premise, so this number has not become an unconditional lower bound. The number $0.142351$ is a feasible shifted-gap parameter under those premises, not a universal upper bound or the solution of this problem. The harmonic-envelope ceiling near $0.142356$ only limits that sufficient criterion.

## Improved universal upper bound

The [new exclusion theorem](../work/upper-next.md) proves that every admissible spectrum at every sufficiently large real charge satisfies

$$
\Delta_1<\frac{11674782}{10^8}c.
$$

The new [primary angular certificate](../work/upper-primary-165.json) improves the full-domain bound from $1.9$ to $1.65$. All 819,423 rational rectangles passed with none pending; a separate exact partition check verified coverage. The unchanged Fourier-tail enclosure handles the infinite series. This stronger estimate permits a larger multiplier scale. The [scalar interval certificate](../work/upper-next.json), produced by [this script](../work/upper-next.py), checks the full rounded-strength boxes, primary and vacuum signs, endpoint-cycle margins, damping, and continuous real-vacuum enclosure. The real-piece derivative bound is adjusted to the new scale; the accepted vacuum angular, real-domain, Barnes, and swapping inputs retain their stated scopes. The proof includes the complete vacuum and all real primary dimensions, including the unbounded high-dimension region.

The preceding [scalar-only improvement](../work/upper-improvement.md) established $0.11683581$. The stronger angular estimate gives the additional reduction $0.00008799$. Sampled angular extrema are stored separately and are not used as proofs.

Integrality is not needed for this exclusion, so it applies to $\gamma_{\mathbb R}$ as well. No effective charge threshold or matching construction is supplied. The improvement is a bound on the requested full class, not only on the sufficient range of the source construction.

## Exact criterion for a sparse-charge construction

The [compact charge-window theorem](../work/integrality-transfer.md) reduces a limsup lower bound to finite integral crossing systems. At each outer scale, the central charge may vary within a fixed compact interval while the absolute crossing error tends to zero on an increasing dense sample set. Positive shifted gap and sampled thermal crossing supply all-temperature caps automatically. Integer compactness then gives an exactly modular spectrum at a limiting charge inside that interval.

Repeating this construction in windows whose lower endpoints tend to infinity gives the required spectral sequence. This relaxes the older fixed-charge and all-large-real-charge targets. However, allowing the charge to escape to infinity while accuracy improves does not satisfy the criterion. No all-accuracy feasible window is constructed here.

The same note proves that every nonzero finite-band local modular repair has infinite positive and negative exterior continuous mass. Adding finitely many nontrivial repairs to an arbitrary discrete positive real spectrum therefore cannot yield a positive spectrum. This is an obstruction to a specific integerization mechanism, not evidence that $\gamma_{\mathbb Z}<\gamma_{\mathbb R}$.

## Relative crossing obstruction

The [uniform relative-error theorem](../work/relative-crossing.md) constructs, for every sufficiently large real $a$, a finite positive integer spectrum with exact shifted gap $a/2$, integer spins and uncensored support, such that

$$
\sup_{|x|,|y-1|\le1/100}
\frac{|F(x+iy)-F(-1/(x+iy))|}
{\widehat V_a(x+iy)+\widehat V_a(-1/(x+iy))}
\le e^{-2a/5}.
$$

Here $F$ is the reduced character sum and $\widehat V_a$ its reduced vacuum. The gap slope tends to $1/8$, which exceeds the rigorous universal bound for exactly modular spectra. The proof uses the positive periodized S-vacuum density, removes the low and high tails, and cumulatively rounds each integer spin row to unit atoms. Thus even exponentially accurate relative crossing on a whole fixed open patch, and therefore crossing to every algebraic relative order in $1/c$, does not establish a lower bound on $\gamma_{\mathbb Z}$.

## Growing derivative order

The [linear-order theorem](../work/linear-jet.md) shows that at every sufficiently large real $a$, finite positive integer spectra with exact shifted gap $a/2$ satisfy every full two-variable S-crossing derivative of total order at most

$$
N=\lfloor a/50\rfloor=\left\lfloor\frac{c-1}{600}\right\rfloor.
$$

The unit vacuum, integer spins, uncensored support, exact unit scalar at the gap, and a finite cutoff $E\le4a$ are all retained. There are $O(a^2)$ distinct primary weight pairs. The functions are exactly $T$ invariant and have gap slope tending to $1/8$, but they are not fully $S$ invariant. Thus these linearly many derivative orders, even with exact integrality, fail to exclude a slope above the rigorous universal bound.

The same spectra also have relative crossing error at most $e^{-a/100}$ on the fixed patch $|x|,|y-1|\le10^{-5}$. Thus exact linear-order derivatives and exponentially accurate crossing on a whole patch can hold simultaneously at this excluded slope.

More generally, for each fixed $0<\kappa<1$, some $\epsilon(\kappa)>0$ allows the same construction with exact shifted gap $\kappa a$ and every derivative order $N\le\epsilon(\kappa)a$. An upper bound improving on slope $1/6$ using only the full self-dual jet must therefore use derivative order at least proportional to central charge. No optimal proportionality constant is claimed.

The proof first bounds the periodized S-vacuum error on a fixed **complex** temperature neighborhood. The [positive moment reserve](../work/moment-reserve.md) then corrects a linearly growing moment family while preserving positive Gaussian anchors. Positive quadrature makes the remaining spectrum finite; integer rounding followed by exponentially small energy shifts restores the moments exactly. The [constant checker](../work/verify-constant.py), run with `uv`, verifies the strict numerical margins using rational arithmetic and elementary Taylor bounds; it does not verify the analytic proof.

The earlier [Gaussian cubature theorem](../work/upper-bound.md) proves the weaker explicit range $N\le(\log a)/40$ by a different argument. Both extend the inherited fixed-order obstruction. Neither establishes feasibility at unbounded derivative order at one fixed charge, as an exact modular construction would require.

## Charge-changing operation

The [reduced-Hecke normal form](../work/construction-route.md) rules out generating a new vacuum charge by a finite signed combination of reduced-function Hecke transforms of admissible seeds. The unique censored spin-$n$ vacuum signature forces cancellation separately at each seed charge and each Hecke index. The conclusion holds without positivity of the combining coefficients and covers finite compositions.

The same note identifies a different mechanism: complete the prescribed signed vacuum source $V_{a+\delta}-MV_a$ with a positive integral remainder above the desired gap. The necessary exact inequality

$$
M<e^{2\pi\delta}\frac{a+\delta+r}{a+r},
\qquad r=\frac1{4\pi}+\frac2{e^{2\pi}-1},
$$

shows that negligible relative charge cost requires $\log M=o(a)$.

The [signed-vacuum completion theorem](../work/vacuum-lift.md) now constructs this bridge for every fixed sufficiently small $\kappa>0$. For positive integers $M$ with $\log M=o(a)$, take

$$
\delta=\frac{\log(4M)}{\pi\sqrt{2\kappa}},\qquad A=a+\delta,\qquad B=\kappa A.
$$

At every sufficiently large real $a$, an exactly modular function has polar part $V_A-MV_a$, exactly one scalar at shifted energy $B$, and a positive integer locally finite remainder strictly above $B$. It is thermally summable at every positive temperature. The proof compares the two positive leading reference densities uniformly up to the spin edges and carries the signed source through the accepted infinite recursion; its additional cost is only $\log(1+M)=o(a)$ in the initialization estimates.

Adding this function to $M$ times a rational admissible spectrum with common denominator $M$ cancels the old vacuum and gives one new vacuum. In the small-gap interval, a suitable choice of $B$ preserves the original gap at charge cost $o(a)$, hence preserves the leading slope. The bridge itself has a signed polar part and is not an admissible partition function before cancellation. The source already realizes integral spectra in this interval, so this closure result does not improve the lower bound. The gap-preserving completion at extremal slopes and common-denominator control for arbitrary real spectra remain unproved.

## Exact smoothing and its remaining gap

The [Lorentz smoothing theorem](../work/asymptotic-transfer.md) supplies an exactly modular positive operation on a full admissible spectrum. Averaging the energy maps

$$
E\longmapsto E\cosh(2t)\pm\sqrt{E^2-J^2}\sinh(2t)
$$

over bounded $|t|\le T$ preserves integer spin and uncensored primary support and loses at most a factor $e^{-2T}$ in the shifted gap. With positive gap and a density in $t$, it creates continuous positive spin-row measures. Modularity follows from the hyperbolic wave equation for the full reduced character sum, including its transformed vacuum.

The vacuum becomes a compact signed polar measure. A canonical vacuum at charge $a+o(a)$ dominates its leading S-density outside a thin spin-edge region, but the desired correction has negative leading density at the edges. The [edge analysis](../work/edge-transfer.md) shows that pointwise compensation would need growing-twist information with one-sided exponential accuracy; fixed-twist asymptotics do not supply it.

Pointwise positivity is unnecessary for the accepted moment recursion. The [eventual tail theorem](../work/boost-tail-reserve.md) proves that for every fixed $A>ae^{2T}$, the full signed correction restoring the vacuum has a positive reserve against every nonnegative polynomial of degree $O(a+E)$ on all sufficiently high unit cells, uniformly in spin, including spin-edge cells. The larger vacuum's exponential rate exceeds that of the boosted old source, and the polynomial localization cost cannot resolve the exponentially thin negative edge layer. The theorem also supplies the movable integer-mass endpoint and a compatible tail-error envelope. Adding the positive boosted input only improves the reserve.

The remaining issue is finite initialization between the desired gap and the eventual tail threshold. That threshold may grow when the charge change shrinks, and a new finite repair may push it farther out. Neither a gap-preserving initialization at sublinear charge cost nor a matching extremal construction is established.

The [actual-input reserve theorem](../work/input-reserve.md) supplies part of that initialization: every admissible real spectrum with a proportional shifted gap has a quantitatively interior thermal moment vector on $a\le E\le9a$, separately in every spin row $|J|\le a/2$, through degree $\lfloor2a/5\rfloor$. It also gives an ordinary polynomial variation reserve for the input measure and a joint energy/spin version through bidegree $\lfloor a/5\rfloor$. No continuous input density is assumed. The missing estimate is the complete modular response of these long-band integer designs, including the inverse and threshold anchor; the note specifies a sufficient kernel approximation inequality without asserting it.

## Remaining objective

The required matching upper bound and exact spectral sequence remain missing. The integral-versus-real slope question is also unresolved. Finite data at increasing charge, relative residuals, and obstructions to one repair norm do not close either question.

The constructive next target is a finite initialization that preserves a higher input gap and joins the proved tail regime. The quantitative shaped-inverse estimate is also the remaining condition for the numerical lower benchmark. An all-accuracy integral hierarchy in one bounded charge window would suffice for a new lower sequence. On the upper side, the new angular certificate has already improved the exclusion; optimizing the multiplier shapes is more promising than only tuning the last decimal of the present parameters. The [research log](../work/research-log.md) records the current batch and its continuation state.
