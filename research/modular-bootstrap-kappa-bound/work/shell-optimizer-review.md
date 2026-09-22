# Physical shell optimizer review

**Verdict: accepted after one correction to the KKT converse.** The reviewed [optimizer note](../output/shell-optimizer.md) gives valid fixed-a convex characterizations of the actual compact shell problem under its stated inherited Schur-operator, threshold-row, and reserve hypotheses. The review read the complete note, rederived its duals independently, and checked equations (1)–(20). It applies the Markdown style skill. No discretized physical operator, asymptotic optimizer value, improved κ, or complete spectrum was computed or certified.

## Corrected converse

The initial version of (7) used only \(\langle y,r\rangle=\varepsilon_R\) in its claimed converse. That was insufficient without identifying the candidate's objective value: when \(\varepsilon_R=0\), zero multipliers would then satisfy the displayed equations even for a nonoptimal feasible candidate. The corrected condition

\[
I(y)\le1,\qquad \langle y,r\rangle=\|r/H\|_\infty
\]

is exactly the Hilbert subgradient condition for the extended relative norm. Together with threshold feasibility, energy feasibility, stationarity, and complementary slackness, it proves the converse. The corrected version was reread before acceptance.

## Dual and multiplier

Let \(f(r)=\|r/H\|_\infty\), interpreted as an extended convex functional on \(\mathcal H\). Its conjugate is the indicator of \(I(y)\le1\), because the support function of the unit box is \(I(y)=\int H|y|\). Thus the normal and subgradient calculations use actual Hilbert dual variables, without assuming that the box has interior in \(\mathcal H\).

The support criterion gives the fixed-radius dual (5) by homogeneity. For attainment, the two-scalar value function is finite on \(\rho'>(d')^2/q_\zeta\): bounded output approximation followed by a fixed bounded threshold correction converges to the least-energy threshold seed. A supporting plane therefore exists at every strict-radius point. Its energy slope is nonpositive, and the continuous quadratic sum rule yields the stated Hilbert subgradient. This justifies an attained maximum in (5), including the case of an inactive energy constraint. If the optimal amplitude exceeds the threshold-only amplitude, the energy multiplier is positive and strict convexity gives uniqueness.

For fixed reserve, introducing the equations \(r-S\eta=g\) and \(\langle\zeta,\eta\rangle=\delta\) into the half-energy Lagrangian gives

\[
\inf_\eta\left\{\frac12\langle\eta,S\eta\rangle
+\langle Sy-\xi\zeta,\eta\rangle\right\}
=-\frac12\|S^{1/2}y-\xi S^{-1/2}\zeta\|^2.
\]

The box infimum contributes \(-\varepsilon I(y)\), proving the signs and factors in (11). Optimizing homogeneous scale in the exact support criterion proves equality of values even at an extremal threshold. A finite scalar multiplier is guaranteed in the open threshold interval, but need not exist at its endpoint. Both endpoint counterexamples in the note correctly exhibit nonattainment; neither invalidates the corresponding value identity or primal existence assertion.

The added reserve-search bridge after (10) is also valid. Convexity follows by mixing feasible output-amplitude pairs, and monotonicity follows from inclusion of the boxes. At the left endpoint, minimizers for decreasing amplitudes lie in one weakly compact box; their weak limits prove right-continuity. The threshold-only energy gives the lower limit \(\delta^2/(2q_\zeta)\), while bounded, exactly threshold-feasible approximations give the matching upper limit as the amplitude tends to infinity. Therefore the stated minimum over reserve amplitudes is attained and characterizes \(\varepsilon_R\). This supports an outer monotone budget search without asserting an a-uniform computational rate.

## Projection and obstacle

Expanding the metric projection objective in (13) gives the half-energy objective minus \(\xi\langle u,r\rangle\), up to a constant. The center is therefore \(g+\xi\zeta\), with the full \(T=S^{-1}\) metric. Subtracting two projection inequalities yields

\[
(\xi-\xi')\langle u,r_\xi-r_{\xi'}\rangle
\ge\|r_\xi-r_{\xi'}\|_T^2,
\]

which proves monotonicity and the Lipschitz constant \(q_\zeta\) in (14). Comparison with the least-energy extremal-threshold output gives convergence of the threshold values and of the quadratic energies. Weak compactness followed by equality of the limiting Hilbert norms gives the claimed strong endpoint convergence.

The iteration (15) is an ordinary Hilbert projection applied after a gradient step. Its contraction factor is bounded by the spectral norm of \(I-\tau T\); the stated interval and factor are correct. This does not identify the metric projection with a single pointwise clipping operation, and supplies no uniform conditioning estimate as a grows.

Expanding the square in (11) shows that the maximizing scalar is

\[
\xi=\frac{\delta+\langle y,\zeta\rangle}{q_\zeta}.
\]

Substitution gives (16), including its constant term. The rank-one subtraction \(S_\perp\) is positive semidefinite and has kernel \(\operatorname{span}\{u\}\), by Cauchy–Schwarz in the S metric. Formula (17) reconstructs both \(r=g+S\eta\) and \(\langle\zeta,\eta\rangle=\delta\) exactly. Its obstacle inclusion is equivalent to the box support equality.

## Certificate and correction

Expanding the square in (18), and using \(S\eta=r-g\) and \(\langle\zeta,\eta\rangle=\delta\), leaves exactly the primal half-energy minus the displayed dual objective. Both remaining terms are nonnegative. More explicitly, if \(r_*\) is the unique fixed-reserve minimizer and G is the displayed gap, then

\[
\frac12\|r-r_*\|_T^2\le G.
\]

This follows from the constrained first-order inequality for the strictly convex quadratic objective. The certificate concerns continuous operator and pointwise bounds, as the note states.

For (19), \(\langle u,H\operatorname{sgn}(u)/I(u)\rangle=1\); the reserve estimate follows by the triangle inequality. Equation (20) is the triangle inequality in the T norm. Among all directions satisfying \(\langle u,p\rangle=1\), Cauchy–Schwarz in that metric gives \(\langle p,Tp\rangle\ge1/q_\zeta\), attained by \(p=\zeta/q_\zeta\). Both correction costs are therefore exact statements about the stated operator, not claims of asymptotically cheap repair.

## Saturation and scope

The nonzero-threshold example (9) checks exactly: the threshold is \(-1/8\), the energy is \(1/24\), the dual normalization is one, and the dual value is \(5/6-1/3=1/2\). The pointwise nearest-box lower bound excludes every smaller amplitude. The unique optimizer is unsaturated on half the interval despite strict threshold-energy feasibility, a positive energy multiplier, and an attained dual.

Accordingly, the full saturation conclusion from [the finite-moment model](../output/shell-extrapolation-model.md) does not transfer by convexity alone. Its analytic dual has a null zero set; the actual physical dual has no proved analogous property. The accepted result is an exact operator characterization and certificate framework. Estimating its values at the required exponential scale, controlling all physical modes, and completing the positive-integer spectrum remain separate research obligations.
