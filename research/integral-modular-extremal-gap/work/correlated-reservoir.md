# Physical cost of the complete correlated repair

The complete exterior repair obeys an exact physical crossing identity. A nonzero low-band physical defect forces its thermal total variation to grow exponentially when the protecting cutoff recedes. This applies to the actual correlated source and includes the inverse and the direct threshold anchor. It does not arise from taking a worst singular value of the feature Gram.

There is also an exact full-response gain from unit-mass centroid quadrature: its error is bounded by cell variances times the curvature of the complete repair column. However, for centroid rounding of a fixed exactly modular input with sufficiently large positive gap, every nontrivial cell has the same sign of first radial crossing error. Frozen prefixes of that rounding therefore cannot have a vanishing complete tail. The physical identity also gives an exponential lower bound for the full-column curvature itself, explaining why a microscopic variance gain cannot be combined with a uniformly mild curvature bound as the cutoff tends to infinity.

The [entry](../ENTRY.md) was read in full. The complete repair is the accepted finite-measure construction in [Section 3](../input/paper/sections/03-local-repair.tex) and [Appendix B](../input/paper/appendices/B-inversion-repair.tex). The relevant earlier convergence distinction is [reservoir cascade](reservoir-cascade.md). The results below are new deductions and have not received separate independent review. They rule out a particular fixed-input rounding strategy; they do not rule out revising earlier nodes or rounding an evolving corrected measure, and they give no new bound on $\gamma_{\mathbb Z}$.

## Complete exterior column

Fix a rectangular protecting cutoff $C>0$. Let $\mathcal I_C$ be the accepted inverse on finite signed measures in the band, and let $\mathcal A_C$ be the actual normalized threshold anchor. Its spectral measure is

$$
\mu_{\mathcal A_C}=\delta_{(0,0)}+A_C^{\rm out},
\qquad
\operatorname{supp}A_C^{\rm out}\subset\{E>C\}.
\tag{1}
$$

The measure $A_C^{\rm out}$ includes the direct remote anchor seed as well as its induced density. For a finite signed band measure $\delta$, put

$$
w=\mathcal I_C\delta,
\qquad
\mathcal T_C\delta
=\bigl[(Rw)d\omega\bigr]_{E>C}
-t(w)A_C^{\rm out}.
\tag{2}
$$

The completed correction $\mathscr C[w]-t(w)\mathcal A_C$ is exactly modular and has spectral measure

$$
\delta+\mathcal T_C\delta.
\tag{3}
$$

In particular it has neither a vacuum change nor a scalar threshold atom. For a physical input point $x=(E,J)$ with $0<E<C$, define the complete exterior column

$$
K_C(E,J)=\mathcal T_C\delta_{(E,J)}.
\tag{4}
$$

These are measures on the entire unprocessed exterior, not values of a finite feature vector. Their signed total masses need not be finite, but their thermal total variations are finite. For $\beta>0$, write

$$
\|\lambda\|_\beta
=\sum_{j\in\mathbb Z}\int_{e>C}e^{-\beta e}\,d|\lambda_j|(e).
\tag{5}
$$

The resulting space of signed or complex measures is a Banach space. The accepted compact-input kernel and anchor estimates imply $\|K_C(E,J)\|_\beta<\infty$ for every fixed $C,E,J,\beta$.

## Exact physical identity

On the imaginary axis put $y=e^s$. The derivative at $s=0$ of the $S$-crossing difference of one reduced primary is

$$
\psi(E)
=2\left(\frac12-2\pi E\right)e^{-2\pi E}
=(1-4\pi E)e^{-2\pi E}.
\tag{6}
$$

There is no spin dependence at this first radial derivative. Exact modularity of (3), differentiated at $s=0$, gives

$$
\boxed{\qquad
\int\psi(e)\,d(\mathcal T_C\delta)(e,j)
=-\int\psi(E)\,d\delta(E,J).
\qquad}
\tag{7}
$$

All integrals are ordinary thermal integrals. One may differentiate the partition sums near $y=1$ because their energy moments are dominated by a slightly smaller positive Boltzmann exponent. The anchor is essential to this formula: an uncancelled scalar threshold coefficient would contribute its own nonzero value $\psi(0)=1$.

Let $0<\beta<2\pi$ and put $d_\beta=2\pi-\beta$. If

$$
C\ge C_\beta:=\frac1{d_\beta}+\frac1{4\pi},
\tag{8}
$$

then $(4\pi e-1)e^{-d_\beta e}$ decreases for $e\ge C$. Thus (7) implies the actual-source lower bound

$$
\boxed{\quad
\|\mathcal T_C\delta\|_\beta
\ge
\frac{|b(\delta)|}{4\pi C-1}
e^{(2\pi-\beta)C},
\qquad
b(\delta)=\int\psi\,d\delta.
\quad}
\tag{9}
$$

This inequality includes all cancellation inside the complete inverse and anchor. Cancellation in the signed exterior cannot lower its absolute thermal norm below the displayed physical cost. In particular, increasing a remote reservoir radius or changing the finite feature basis cannot reduce the right side while $b(\delta)$ stays fixed.

The same conclusion applies without introducing a repair operator. If an exactly modular spectrum has vacuum $V_a$, a prescribed positive integer prefix $Q_C$ supported through $C$, and a signed unprocessed tail $\lambda_C$, define

$$
b_C=v_1(a)+\int\psi\,dQ_C,
\tag{10}
$$

where $v_1(a)$ is the first radial crossing coefficient of the vacuum. Exact modularity gives $\int\psi\,d\lambda_C=-b_C$, and therefore

$$
\|\lambda_C\|_\beta
\ge\frac{|b_C|}{4\pi C-1}e^{(2\pi-\beta)C}.
\tag{11}
$$

If the charge varies, its actual vacuum coefficient must be used in (10). A compensating polar change can change $b_C$; it is not absent from this accounting.

## Differentiation of the full column

Fix an input row $J$ and a compact interval $I$ strictly inside $|J|<E<C$, with $E>0$. For every $\beta>0$, the map

$$
E\longmapsto K_C(E,J)
\tag{12}
$$

is analytic locally in the thermal Banach norm (5). The restriction away from the scalar origin fixes the analytic branch of the scalar $\sqrt E$ term. The protecting cutoff and anchor are held fixed throughout this differentiation.

Here are sufficient bounds for the interchange. The low-band kernel column is analytic in $E$ as a vector in $\mathcal H_C$, and as a finite measure after multiplication by $d\omega$. On a fixed small complex neighborhood of $I$, retain the denominator subtraction and use its $m^{-2}$ convergence. The scalar output vanishes at least as $\sqrt e$, so both the Hilbert and finite-measure bounds are integrable at its origin. Applying the fixed bounded inverse gives

$$
u_E=P_C^{-1}(R_{\cdot,J}(\cdot,E))_{\le C}
\tag{13}
$$

analytically in $\mathcal H_C$. To pass to finite measures, use

$$
u_E\,d\omega
=[R_{\cdot,J}(\cdot,E)d\omega]_{\le C}
-(R_Cu_E)d\omega.
\tag{14}
$$

The map $f\mapsto(R_Cf)d\omega$ is bounded from $\mathcal H_C$ to finite measures by the accepted weighted kernel bound. Equation (14), rather than an invalid $L^2\to L^1$ embedding at the scalar origin, proves analytic dependence in total variation. Consequently $t(u_Ed\omega)$ is analytic as well.

On the exterior, the locally complexified input column and its fixed-order derivatives have an integrable majorant of the form

$$
K_I(1+e)^m e^{K_I\sqrt e}\,d\omega_j(e).
\tag{15}
$$

This follows directly from the cosine series with input in a fixed compact complex neighborhood; the arithmetic constant has no input-energy derivative. Summing the majorant against $e^{-\beta e}$ over $|j|<e$ is finite. The integrable spin-edge singularities may be summed after integration over unit energy intervals. The terms obtained by applying $R$ to (14) have the accepted compact-source bound, and the complete fixed anchor has finite thermal norm. These facts establish the local Banach analyticity claimed in (12).

For $0<\beta<2\pi$, the functional $\lambda\mapsto\int\psi\,d\lambda$ is continuous in that Banach norm. We may therefore differentiate (7) under the exterior integral any fixed number of times:

$$
\int\psi(e)\,d\bigl(\partial_E^kK_C(E,J)\bigr)(e,j)
=-\psi^{(k)}(E),
\qquad k\ge0.
\tag{16}
$$

In particular, (8) gives

$$
\boxed{\quad
\|\partial_E^2K_C(E,J)\|_\beta
\ge
\frac{|\psi''(E)|}{4\pi C-1}
e^{(2\pi-\beta)C}.
\quad}
\tag{17}
$$

At a fixed positive input energy with $\psi''(E)\ne0$, the curvature of the complete exterior column necessarily grows at this rate as $C\to\infty$. A polynomial curvature estimate uniform in the protecting cutoff would contradict exact modularity. This is a lower bound on the whole inverse-and-anchor column, not on an isolated raw kernel term.

## The exact centroid gain

Let $\mu_i$ be a positive unit-mass measure in one row, supported on a compact interval $I_i\subset(|J_i|,C)$ away from zero. Its centroid and variance are

$$
m_i=\int E\,d\mu_i(E),
\qquad
V_i=\int(E-m_i)^2d\mu_i(E).
\tag{18}
$$

Replace it by the unit atom at $m_i$, and put $\delta_i=\delta_{(m_i,J_i)}-\mu_i$. This discrepancy has zero mass and zero first energy moment. Taylor's formula in the thermal Banach space, using (12), proves for any finite collection of cells

$$
\boxed{\quad
\left\|\mathcal T_C\sum_i\delta_i\right\|_\beta
\le\frac12\sum_i V_i
\sup_{E\in I_i}\|\partial_E^2K_C(E,J_i)\|_\beta.
\quad}
\tag{19}
$$

This is a complete signed-tail estimate. It retains the actual source correlation and includes the same anchor as (7). No norm is assigned to the atomic discrepancy in a Hilbert space.

For example, suppose a row interval of length $L$ has integer total mass and an actual ordinary density at least $m>0$. Partition it into consecutive unit-mass cells. Their lengths $\ell_i$ satisfy $\ell_i\le m^{-1}$, and a probability measure on an interval of length $\ell_i$ has variance at most $\ell_i^2/4$. Thus

$$
\sum_iV_i\le\frac{L}{4m},
\qquad
\left\|\mathcal T_C\sum_i\delta_i\right\|_\beta
\le\frac{L}{8m}
\sup_{E\in I}\|\partial_E^2K_C(E,J)\|_\beta.
\tag{20}
$$

The factor $m^{-1}$ is a real gain over a mass-balanced transport bound of order $L$. At a finite stage it can replace a worst Gram estimate if both the actual lower density and the complete-column curvature are known. For example, $m\ge e^{s_C}$ and curvature at most $\operatorname{poly}(C)e^{k_C}$ give the full-tail upper bound $\operatorname{poly}(C)e^{k_C-s_C}$. Neither input bound can be inferred from the size of a positive reference measure alone.

Equation (17) supplies the complementary lower constraint. For a fixed old cell, its complete curvature cannot remain mild as the protecting cutoff moves outward. A small but fixed variance does not pay that indefinitely. Boundary-local cells are different: if their input energies move with $C$, the factor $|\psi''(E)|$ itself contains their Boltzmann suppression. The distinction is consistent with the existing [annular repair estimates](overlapping-initialization.md).

## Centroid rounding of the actual modular input

Let $\nu$ be a positive exactly modular real input, with one fixed vacuum and shifted gap

$$
g>\frac5{4\pi}.
\tag{21}
$$

Suppose each row is partitioned into consecutive unit-mass measures $\mu_{J,i}$, and round every cell to its centroid. For the asymptotic actual input with $a>2$, the needed partitions exist: the fixed-row thermal asymptotic in [physical innovation](physical-innovation.md), equations (43)–(44), forces infinite total mass in each fixed row. Each unit-mass slice nevertheless has bounded support by local finiteness and unbounded cumulative mass. A finite row of integer mass would work in the same way.

Define the resulting measure

$$
Q=\sum_{J,i}\delta_{(m_{J,i},J)}.
\tag{22}
$$

It is positive, integral, uncensored, and retains gap at least $g$. Convexity of the Boltzmann function gives the useful actual-input bound

$$
\int e^{-\beta E}dQ
=\sum_{J,i}e^{-\beta m_{J,i}}
\le\sum_{J,i}\int e^{-\beta E}d\mu_{J,i}
=\int e^{-\beta E}d\nu,
\qquad \beta>0.
\tag{23}
$$

Thus $Q$ is locally finite and has all-temperature convergence. The input's canonical cap also supplies the usual fixed-charge subexponential counting bound for $Q$. This part of the construction requires no input density and applies to the original atomic real spectrum.

But its physical crossing error has a definite sign. Direct differentiation gives

$$
\psi''(E)=2(2\pi)^2\left(\frac52-2\pi E\right)e^{-2\pi E}<0
\qquad(E\ge g).
\tag{24}
$$

Strict concavity therefore gives

$$
b_{J,i}:=\psi(m_{J,i})-\int\psi(E)d\mu_{J,i}(E)\ge0,
\tag{25}
$$

with equality exactly for a point-mass cell. More quantitatively, on a cell contained in $[L,U]$,

$$
b_{J,i}\ge
\frac12\min_{L\le E\le U}[-\psi''(E)]V_{J,i}
\ge4\pi^2\left(2\pi L-\frac52\right)e^{-2\pi U}V_{J,i}.
\tag{26}
$$

All spins have the same sign. The sum of these errors converges, since (23) and the thermal convergence of $\nu$ control the absolute first radial derivative. If at least one cell is nontrivial, then

$$
b:=\sum_{J,i}b_{J,i}>0.
\tag{27}
$$

Exact modularity of $\nu$ says that its vacuum coefficient plus $\int\psi d\nu$ is zero. Hence the first physical crossing coefficient of the integer $Q$ is exactly $b$, and $Q$ with the original vacuum is nonmodular. For an atomic input, all unit cells are point masses precisely when every original multiplicity is already integral. Thus nonintegral actual input is not converted to an exact modular integer spectrum by this centroid rule.

The size of $b$ may be extremely small at large charge. It is nevertheless a fixed positive number when that charge and input have been fixed. Its smallness is not convergence as the processing cutoff tends to infinity.

## Forced cost of a frozen centroid prefix

Keep the same vacuum and prescribe the prefix $Q_C=Q|_{E\le C}$ of (22). Since $\psi(E)<0$ throughout its support,

$$
b_C=v_1(a)+\int\psi\,dQ_C
=b-\int_{E>C}\psi\,dQ\ge b.
\tag{28}
$$

Any exactly modular intermediate spectrum with that prefix and an uncensored signed unprocessed tail $\lambda_C$ must therefore obey, for every fixed $0<\beta<2\pi$ and all $C\ge C_\beta$,

$$
\boxed{\quad
\|\lambda_C\|_\beta
\ge\frac{b}{4\pi C-1}e^{(2\pi-\beta)C}.
\quad}
\tag{29}
$$

This is a lower bound for the whole signed unprocessed tail, including any remaining original input, reservoir correction, and continuous anchor. It rules out absolute thermal convergence of those tails on every neighborhood below the self-dual temperature. A schedule which merely moves their supports farther out cannot change the conclusion.

If one instead isolates the repair $\mathcal T_C\delta_C$ of

$$
\delta_C=Q|_{E\le C}-\nu|_{E\le C},
$$

then $b(\delta_C)\to b$ by thermal convergence. Equation (9) gives the same lower bound with $b/2$ for all sufficiently large $C$. This distinguishes the correction alone from the full unprocessed measure in (29).

Under the aggregate variation envelope used in [reservoir cascade](reservoir-cascade.md),

$$
|\lambda_C|((C,X])
\le K D_C(1+X)^p e^{c\sqrt X},\qquad X>C,
\tag{30}
$$

Stieltjes integration by parts bounds $|\int\psi d\lambda_C|$ by a constant times $D_C(1+C)^{p+1}e^{-2\pi C+c\sqrt C}$. Thus the explicit source witness (27) forces

$$
\boxed{\quad
\log D_C\ge2\pi C-c\sqrt C-(p+1)\log(1+C)+\log b-O(1).
\quad}
\tag{31}
$$

The critical coefficient $2\pi$ is reached regardless of how favorable a finite feature Gram or local cell-variance estimate appears. This does not assert that every correlated integer choice has this cost; it concerns the fixed centroid choice whose nonzero physical defect was proved above.

## Necessary correlation for a moving construction

For an evolving source or prefix, the numerator in (9) or (11) must also evolve. For every $\beta\in(0,2\pi)$ at which the complete tail is required to tend to zero in thermal variation, a necessary condition is

$$
|b_C|
\le(4\pi C-1)e^{-(2\pi-\beta)C}\|\lambda_C\|_\beta
=o\!\left(Ce^{-(2\pi-\beta)C}\right).
\tag{32}
$$

If absolute tail convergence is required at all positive temperatures, (32) is required for every $\beta<2\pi$. A near-self-dual convergence argument needs it only at the temperatures used in that argument. Under (30) with $\log D_C\le dC+o(C)$ and $d<2\pi$, the same calculation instead gives the necessary rate

$$
|b_C|\le e^{-(2\pi-d-o(1))C}.
\tag{33}
$$

Higher fixed physical crossing coefficients have kernels $p(E,J)e^{-2\pi E}$. The same argument adds a polynomial factor in $C$ to (32), without changing its exponential rate. Matching finitely many nonphysical repair features does not supply these physical residual estimates.

Permanently movable earlier nodes remain a possible mechanism: they may supply compensating signed contributions and reduce the actual $b_C$. Rounding the evolving corrected measure also differs from rounding the fixed original input; the cellwise Jensen errors in (25) then no longer sum to the fixed number (27) relative to the original spectrum. Neither possibility is excluded by this note. Their complete physical residual, including any vacuum change, is the quantity that must be bounded.

The existing actual-density result after a fixed positive Lorentz smoothing is eventual at fixed charge and row, with no uniform onset at $E\asymp a$ or at the desired gap. It also comes with a changed polar vacuum; [physical innovation](physical-innovation.md), equations (45)–(47), keeps that distinction explicit. It therefore does not establish the finite-stage density and complete-curvature bounds needed in (20) for a same-vacuum initialization.

The new result is the exact full-column identity (7), its differentiated obstruction (17), and the resulting actual-input centroid witness (27)–(31). The source-dependent upper estimate (19) is useful for a finite stage, but it does not bypass the physical cost of a frozen nonzero defect. A successful use of source correlation must reduce that defect through actual node or vacuum changes, rather than infer modular convergence from the size of a finite endpoint-feature match.
