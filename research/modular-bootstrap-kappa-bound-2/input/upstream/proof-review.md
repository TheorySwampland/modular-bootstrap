# Assembled proof: dependencies, hypotheses and uniformity

26 September 2026. This pass reads the assembled Appendices A--D and F
against the statements and applications in Sections 2--6. It checks the
manuscript itself rather than treating the earlier source-audit verdicts or
a successful compilation as a proof review. The exact pre-review text is
recoverable from the [revision record](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/paper/revisions/2026-09-26-assembled-proof-review/README.md).

After the local corrections below, this pass found no unresolved dependency,
hypothesis or uniformity mismatch in the stated analytic theorem chain.
The theorem statements, construction rules, sufficient kappa range and
claimed asymptotic precision are unchanged. This is a manuscript review,
not a formal verification or a new independent research audit. The standard
analytic and design theorems remain external inputs. It does not certify an
effective algorithm, a numerical parameter threshold or an executed atom table.

## Corrections made

| ID | Location | Finding and resolution | Effect on conclusions |
| --- | --- | --- | --- |
| R1 | F.3, auxiliary designs in “Dependence on the atom selector” | The text invoked an integral bound with a degree-squared denominator, stronger than the elementary bound actually derived in C.1. Use `eq:moment-integral-variation` directly: the auxiliary functional is at least `c M (d+1)^(-4) Var p`, with `d=k^2`. Moving the allowed positions costs `M D_d h=O(k^3)`. The exponential cell weight gives `M/k^11 -> infinity`, so Kane still supplies exactly M unit nodes on the original inset. | The two selectors, degree-k matching, O(M/k^2) auxiliary CDF error and order-1/c separation are unchanged. No extra Markov inequality is required. |
| R2 | F.4, proof of initial moment-form stability | Replace the displayed `(k+1)^(-2)` factor by `(k+1)^(-3)` and refer to C.1's proved integral bound on the upper quarter. | Only a polynomial prefactor changes. Both strict exponential margins remain positive, the relative form error still has the stated `a^C exp(-eta a D)` form, and no parameter range or final error order changes. |
| R3 | F.4, scalar multiplier | The multiplier minus g(d) has compact support on the nonnegative spectral half-line. State explicitly that the Jacobi operators are nonnegative and that the functions are extended continuously with compact support to the real line before applying the functional-calculus argument. | The same strong inverse limit and scalar constant follow. No quantitative inverse-a rate is added. |
| R4 | F.4, `eq:entropy-small-spin-trial-bound` | A missing backslash caused `qquad` to print as mathematical letters. Restore the spacing command. | Typographical only; labels and equation numbers remain unchanged. |

The stronger polynomial inequalities in R1--R2 are not asserted to be
false. They were unnecessary extra inputs at these locations. The revised
proof uses only the inequalities established in this paper.

## Dependency order

| Input | Output | Interface checked |
| --- | --- | --- |
| Canonical Poincare continuation | A.1 | The same continuation is used for the Fourier measure and scalar threshold. Local seed-energy subtraction precedes finite-seed integration. |
| A.1 | A.2 | Fixed-spin thermal measures and fixed-height convergence are established before the joint arithmetic bound; the latter is not used to prove its own starting convergence. |
| A.1--A.2 | A.3, B.1 | The kernel has the scalar-origin factor and integrable nonzero-spin edges needed for thermal Fubini and the tested positivity identity. |
| Spatial pre-trace formula and A | B.1--B.2 | The spatial constant is +6 and the energy rank-one term is +12. Scalar tests vanish at zero. Positivity on a larger band precedes the separated-interval propagation used for strict positivity. |
| B.2 and kernel mapping estimates | B.3--B.4 | The Hilbert inverse is supplemented by a finite-total-variation estimate; scalar L2 is not used as a substitute for L1. The threshold anchor is then constructed on the actual [2B,3B] interval. |
| B.3--B.4 and full-cell moments | B.5 | The complete exterior bound includes both the induced kernel response and the direct anchor density. No estimate of the correcting seed alone is substituted for the exterior density. |
| Elementary polynomial estimates and Kane | C | Positive representation, inward positivity, exact M-unit designs and compact lex selection are proved before D invokes them. C assumes a finite moment inequality; it does not assume the original signed cell is pointwise positive. |
| A, B, C | D.1--D.6 | Initial and conditional tail moment inequalities, endpoint existence, full repair bounds and thermal comparison are obtained without assuming that the infinite recursion exists. |
| D.1--D.6 | Section 5 | Finite-prefix induction establishes every step; the schedule and protection give finite-band stabilization; absolute thermal summation then supplies the modular limit and exact gaps. |
| Completed Section 5 limit, A--C | D.7 | Positivity of the limit is used only for the subsequent near-extremal comparison. D.7 is not an input to the gap or convergence theorem. |
| C, D and Section 5 | F.1--F.3 | Moment transfer, sharp boundary estimates and selector comparison use already constructed positive packets and the all-history density bound. The entropy results are not inputs to existence. |
| C endpoint lemma, D initial estimates, explicit reference analysis | F.4 | Integer endpoint multiplicities are obtained from real capacities, with uniform spin and actual-spectrum tail bounds supplied before summing fixed-spin limits or restoring Gaussian tails. |

The main apparent backward references do not create a circular argument:
D cites Section 5's notation and target invariant, but D.5 assumes only an
admissible finite prefix. Section 5 proves that hypothesis inductively.
D.7 and all of F are downstream consequences of that limit.

## Domains and quantitative checks

**Cutoffs and finite measures.** B treats every actual B>0. Estimates of
the form `C_B <= exp(C B)` are asserted only for B>=2. Small bands use
quadratic-form compression of P_2, not a claim that its inverse compresses
to the inverse on the smaller band. Origin atoms are excluded from the
finite-measure inverse and handled by the anchor. Atoms at Ehat=B and
Ehat=|J|>0 are retained, including a row of zero Hilbert-interval length.
The recursion never needs an origin input to that inverse.

**Moment interval and support.** C and B.5 use moments of the entire
signed cell (L,V]. The closed hull is used for polynomial approximation;
[h,1] restricts only the new atom positions. The residual has zero zeroth
and first square-root moments, so the scalar threshold and rank-one
contributions cancel as required. No inverse power of h enters the
exterior estimates. Adjacent half-open cells assign a shared endpoint
to exactly one cell; later repairs preserve all earlier packets.

**Order of parameters.** D first fixes local constants, ellipse parameters,
R_0, R_init and the universal tail-degree constant, then fixes positive
kappa in the sufficient range and finally takes a large. The fixed-B
case has a separate common threshold uniform in delta in [0,B) and bounded
first-level weight. The growing case uses explicit exponential cutoff
costs, not fixed-B constants evaluated at B=kappa a. The tail inequalities
hold on the whole future range L>=T after one lower bound on a. Neither
the proof nor the theorem requires a to lie on an integer sequence.

**Initial and tail induction.** All initial cells use the same F_0
continuum because their common repair cutoff lies above U+1. Their full
errors sum to at most 1/8. Tail steps are conditional on the current
invariant; the least-front schedule bounds both protected endpoints and
the number of cells in each unit front interval. Together with the initial
1/2 error and the tail sum at most 1/32, this closes the invariant with
strict room to spare. The thermal comparison integrates thresholds before
summing spins and is a fixed-a statement, as required for the limit.

**Fixed-B smooth counting.** F.1 uses fixed T,U and initial weight
exp(O(sqrt(a))). It proves positivity only in the extensive central
cells where positive normalized measures are needed. Elsewhere whole-cell
total variation and integrated spin-edge bounds suffice. Descendant errors
are summed with their exponential suppression and the finite product G,
not multiplied by a growing number of levels. Poisson summation
differentiates the explicit reference, never the evolving cell density.
All kernels and requested inverse-power orders are fixed in this limit.

**Exact BTZ normalization.** The continuous-spin primary integral, the
descendant factor `exp(beta/12) G(beta)` and eta inversion give physical
`c=12a+1` exactly. The kernel transform has positive sign in its exponent
because the smoothing convention is phi(E_s-E). F.2 controls the whole
vertical inversion line using the original-channel product before making
the local saddle expansion. It proves a remainder at each fixed order,
not convergence of the formal inverse-c series or equality of the atomic
thermal transform to a single saddle.

**Sharp windows.** The CDF inequality is applied only to positive current
measures of uniformly bounded normalized density. It includes atoms on
either boundary. Fixed total spin uses parent spin J-ell+m; it is not a
restriction to scalar primaries. The alternative-selector construction
matches exact integer weight and all original moments on the original
inset. Its repair cutoffs protect the common window data; positive-level
descendants of the modified packets cannot re-enter that window. The
manuscript's stated sharp accuracy is retained without promoting it to a
coefficient for the adopted lex selector.

**Positive kappa.** The growing initialization is bounded independently
before F.4 reuses short-cell transfer at higher energy. Near the gap,
the active even/odd capacity forms are nonnegative on the original
interval, so the signed-to-reference form comparison applies; the
companion forms use inward positivity. Integer saturation precedes the
asymptotic interpretation of real capacity. The Laguerre tail estimate
controls the discarded Gram form, and common coercivity is retained in
the multiplier inverse limit. The upper endpoint moves with integer degree
held fixed, retaining the degree-floor term and avoiding an extra parity
constant. Fixed-spin limits are followed by geometric and macroscopic-spin
majorants. The Gaussian argument uses a cumulative bound for all actual
states, rather than only the selected endpoint atoms. High-energy matching
requires a fixed positive margin above U and retains descendants of every
initial packet.

The near-gap error stays o(1) in entropy. The intermediate argument is a
lower bound for the full count and does not identify its full profile or
an exact transition. The fixed-a large-spin limit in D.7 is distinct from
all large-a entropy limits in F. No kappa-to-zero or closing-margin
uniformity has been inferred.

## External inputs and next work

The locally archived Kane v3 statement was checked against C.2: repeated
points and positive atomic representing measures are allowed, the ratio is
the path variation divided by the positive moment, and the sufficient
integer condition is N>K_gamma/2. The archived Huang--Xu pre-trace statement
has the spectral measure and transform hypotheses used in B.1; B computes
its own transform to account for the factor four in the point-pair variable.
The Keller--Maloney continuation remains an explicit analytic input. A.2
derives the needed stronger joint arithmetic bound itself rather than relying
on the older paper's conjectural all-spectrum polynomial estimate.

The manuscript-level review is now recorded separately from the dated
source audits. The remaining required writing is Section 5.4 and Appendix E,
tied to the exact effective prescription used for Section 7's actual
unprescribed-primary table. That table still needs global membership,
complete exact multiplicities and preservation certificates. Exact integer
and equality decisions are not supplied merely by compact lex minimization.
Global first-level ordering remains optional. The adopted sharp coefficient,
a quantitative weighted near-gap inverse-a rate and the full intermediate
profile remain separate research questions; this review adds none of them.
