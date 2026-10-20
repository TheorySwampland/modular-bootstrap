# Research result

The sharp constant $\gamma_{\mathbb Z}$ is not determined. The current unconditional bracket, using the source theorem and the accepted prior upper-bound argument, is

$$
\boxed{\frac1{12}<\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le0.116837.}
$$

No new exactly modular infinite spectrum or sharper universal upper bound has been obtained in this unit. The new deductions below concern how to approach the extremal problem and how much approximate crossing can fail to establish. Their derivations are recorded; they have not received a separate independent proof review.

## Baseline

The authoritative [problem statement](../input/59-integral-modular-extremal-gap.md) asks for a universal asymptotic upper bound and a matching sequence in the complete integral uncensored spectral class. It permits sparse central charges and requires neither exact attainment at finite charge nor an ordinary large-charge limit. The central charge is per chirality: $c_L=c_R=c$, and $a=(c-1)/12$.

The adopted [source theorem](../input/paper/sections/02-setup.tex) gives $\Delta_1=(1+\kappa)a$ for every fixed sufficiently small positive $\kappa$ and all sufficiently large real $c$. This proves the strict lower bound $\gamma_{\mathbb Z}>1/12$. Its sufficient interval is not the globally optimal interval and does not specify a numerical endpoint without additional estimates.

The cited [upper-bound report](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/REPORT.md) proves $\Delta_1<0.116837c$ at every sufficiently large real charge in a larger positive thermal class. Its published HMR kernel-positivity input is explicitly retained. Since that theorem does not require integral multiplicities, it applies to both classes in the displayed bracket.

The earlier quantitative construction gives the additional **conditional** bound

$$
\gamma_{\mathbb Z}\ge\frac{1.142351}{12}
=0.09519591666\ldots
$$

under its P1–P4 analytic and integer-design premises; see the cited [reference assessment](../../modular-bootstrap-kappa-bound-2/input/reference-assessment.md). The number $0.142351$ is a feasible shifted-gap parameter under those premises, not a universal upper bound or the solution of this problem. The harmonic-envelope ceiling near $0.142356$ only limits that sufficient criterion.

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

The [Gaussian cubature theorem](../work/upper-bound.md) gives a complementary exact result: for every fixed $0<\kappa<1$ and every sufficiently large real $a$, finite positive integer spectra with exact shifted gap $\kappa a$ can satisfy every full two-variable S-crossing derivative through every order $N\le(\log a)/40$. The threshold in $a$ is uniform across that range. Integer spins, uncensored support and the exact gap are retained. These spectra still fail full modular invariance.

This improves the earlier fixed-order obstruction, whose charge threshold could depend arbitrarily on the chosen order. It does not establish feasibility at unbounded derivative order at one fixed charge.

## Charge-changing operation

The [reduced-Hecke normal form](../work/construction-route.md) rules out generating a new vacuum charge by a finite signed combination of reduced-function Hecke transforms of admissible seeds. The unique censored spin-$n$ vacuum signature forces cancellation separately at each seed charge and each Hecke index. The conclusion holds without positivity of the combining coefficients and covers finite compositions.

The same note isolates a different possible mechanism: complete the prescribed signed vacuum source $V_{a+\delta}-MV_a$ with a positive integral remainder above the desired gap. Such a completion would turn a common-denominator rational spectrum into an integral one at shifted charge. The necessary exact inequality

$$
M<e^{2\pi\delta}\frac{a+\delta+r}{a+r},
\qquad r=\frac1{4\pi}+\frac2{e^{2\pi}-1},
$$

shows that negligible relative charge cost requires $\log M=o(a)$. A completion with the needed gap is not constructed. Nor is common-denominator rational approximation of arbitrary real modular spectra established.

## Remaining objective

The required matching upper bound and exact spectral sequence remain missing. The integral-versus-real slope question is also unresolved. Finite data at increasing charge, relative residuals, and obstructions to one repair norm do not close either question.

The constructive next target is an all-accuracy integral hierarchy in one bounded charge window at a slope above the existing lower baseline, or a positive completion theorem for the specified signed vacuum difference. On the upper side, improvement requires a functional that is positive over the complete uncensored spectrum and whose spectral interchange is justified; finite derivative feasibility must be respected. The [research log](../work/research-log.md) records the current batch and its continuation state.
