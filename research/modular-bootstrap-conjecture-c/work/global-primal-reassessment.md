# Global primal reassessment

Date: 12 September 2026. Scope: the full spectrum class in [ENTRY.md](../ENTRY.md). Conjecture C remains unresolved. This note gives an exact finite-feasibility formulation that retains the strict exclusion of chiral primaries, and a large-central-charge test showing why finite modular jets cannot supply its missing uniformity. It neither constructs a fully modular high-gap spectrum nor excludes one.

The initial independent proposal was to use the two-variable holomorphic continuation of the positive character sum. The [rotating investigation](rotating-route.md) and [infinite-completion obstruction](infinite-completion-route.md) already establish the direct consequences of that continuation. The reassessment below therefore addresses the actual compactness quantifier instead of extending those arguments or the Narain compensation family.

## Result

For a fixed proposed gap above the coercive thermal threshold, membership of the strict integer torus class is equivalent to feasibility of a sequence of integer problems **with one previously chosen schedule of unequal-temperature bounds**. Each level has finitely many constraints and seeks a spectrum with finite support. Its support size, energy range, spin range and integer multiplicities remain unbounded; this is not a bounded finite-dimensional search. The schedule may depend on the desired exact spectrum; it must not be chosen anew at each truncation order.

The extra bounds have an explicit unit-atom test. They prevent a primary of bounded total dimension from approaching either chiral boundary. Conversely, every exact strict spectrum satisfies a suitable schedule, without a uniform twist gap.

The large-gap hypothesis and any fixed complete mixed modular jet do not force these bounds uniformly. At every fixed jet order and sufficiently large central charge, an existing positive integer witness can be changed to include a unit primary at

\[
(h,\bar h)=(m+t,t),\qquad
m=\left\lceil(1/12+\varepsilon)c\right\rceil,
\]

with arbitrary \(0<t\leq1\), while retaining every equation in that mixed jet exactly. Its gap is \(m+2t\), with a fixed positive margin over \(c/12\). The limit \(t\downarrow0\) has a boundary atom. These witnesses are finite character sums and fail full modularity.

This extends the boundary diagnostic to a genuine large-gap finite relaxation. It does not establish nonclosure of the exact high-gap torus class: that stronger assertion remains unproved.

The modular reconstruction and integer compactness mechanisms are prior results, not additional crossing information supplied here. The added deductions are the quantitative unit-atom evaluation test, its exact shared-schedule formulation using finite-support approximate witnesses, and the high-gap boundary insertion at fixed derivative order. In particular, the schedule criterion reformulates the missing uniformity; it does not prove that uniformity. The boundary insertion tests a proposed closure inference and is not a new route to solving larger modular truncations.

## Boundary evaluation

Write

\[
a=\frac{c-1}{12},\qquad
h=\frac{\Delta+J}{2},\qquad
\bar h=\frac{\Delta-J}{2}.
\]

For a positive primary counting measure \(\mu\), a fixed \(y>0\), and \(Y>y\), define the two raw primary masses

\[
\begin{aligned}
B_+(Y)&=\int e^{-2\pi(yh+Y\bar h)}\,d\mu,\\
B_-(Y)&=\int e^{-2\pi(Yh+y\bar h)}\,d\mu.
\end{aligned}
\tag{1}
\]

The prescribed vacuum is omitted from these masses. They are evaluations of the convergent two-variable primary sum, with its known exponential and eta factors removed.

**Unit-atom test.** Suppose every nonzero atom has integer mass, and, for one finite \(L\),

\[
B_\pm(Y)\leq\frac12e^{-2\pi yL}.
\tag{2}
\]

Every supported pair with \(\Delta\leq L\) then satisfies

\[
\min(h,\bar h)\geq
\frac{\log2}{2\pi(Y-y)}.
\tag{3}
\]

Indeed, its contribution to \(B_+(Y)\) is at least

\[
e^{-2\pi[y\Delta+(Y-y)\bar h]}
\geq e^{-2\pi[yL+(Y-y)\bar h]}.
\]

Comparison with (2) proves the bound on \(\bar h\); the other mass proves the bound on \(h\). The unit lower bound on a nonzero multiplicity gives this quantitative atom statement.

For any fixed strict spectrum with \(M(y)=\int e^{-2\pi y\Delta}\,d\mu<\infty\), dominated convergence gives

\[
B_+(Y)\longrightarrow0,
\qquad B_-(Y)\longrightarrow0,
\qquad Y\longrightarrow\infty.
\tag{4}
\]

No positive infimum of \(h\) or \(\bar h\) is required: the integrable dominating function is \(e^{-2\pi y\Delta}\). Therefore, for every integer \(L\), some finite \(Y_L>y\) satisfies (2). The sequence \(Y_L\) can be made nondecreasing by replacing each entry by the maximum of the preceding entries.

## Exact finite-feasibility criterion

Fix \(c>1\), \(0<y<1\), and a proposed gap

\[
g>a+h_y,
\qquad
h_y=\frac{\log(1/y)}{2\pi(1/y-y)}.
\tag{5}
\]

This restriction includes every fixed-margin conjecture-violating gap at sufficiently large \(c\). Use the thermal kernel

\[
H_y(E)=\sqrt y\,e^{-2\pi yE}
-y^{-1/2}e^{-2\pi E/y},
\qquad E=\Delta-a.
\]

Let

\[
V(t)=\sqrt t\,e^{2\pi at}(1-e^{-2\pi t})^2,
\qquad C_y=V(1/y)-V(y)>0.
\]

For \(\Delta\geq g\),

\[
H_y(\Delta-a)\geq\beta_g e^{-2\pi y\Delta},
\quad
\beta_g=\sqrt y\,e^{2\pi ay}
\left[1-y^{-1}e^{-2\pi(1/y-y)(g-a)}\right]>0.
\tag{6}
\]

Choose once and for all the polynomial basis for the full mixed \(S\)-jet at \(i\) in [finite-jet-route.md](finite-jet-route.md). Its rows of total degree at most \(N\) are indexed by \(p,q\geq0\), \(p+q\) odd, \(p+q\leq N\). Write their fixed vacuum and primary actions as \(v_{pq}\) and \(k_{pq}(\Delta,J)\). At fixed \(c\), each primary action is a polynomial in \((\Delta,J)\) times \(e^{-2\pi\Delta}\), up to a fixed nonzero normalization. No spin-reflection symmetry is imposed.

**Theorem.** The following are equivalent.

1. There exists \(Z\in\mathcal T_c\) with gap at least \(g\).
2. There exists one sequence of finite numbers \(Y_L>y\), indexed by integers \(L\geq\lceil g\rceil\), such that for every integer \(N\geq1\) there is a finite positive integer counting measure \(\mu_N\) supported on

    \[
    \Delta\geq g,\qquad J\in\mathbb Z,\qquad |J|<\Delta,
    \]

    with the prescribed unit vacuum, satisfying all of the following finite conditions:

    \[
    \left|v_{pq}+\int k_{pq}\,d\mu_N\right|\leq\frac1N
    \quad(p+q\text{ odd},\ p+q\leq N),
    \tag{7}
    \]

    \[
    \left|\int H_y(\Delta-a)\,d\mu_N-C_y\right|
    \leq\frac1N,
    \tag{8}
    \]

    \[
    B_{+,N}(Y_L),\ B_{-,N}(Y_L)
    \leq\frac12e^{-2\pi yL}
    \quad(\lceil g\rceil\leq L\leq N).
    \tag{9}
    \]

Condition (9) is empty when its integer index interval is empty. Every measure in condition 2 has finite primary support; neither exact infinite crossing nor an infinite list of evaluation inequalities is imposed at one finite stage.

**Necessity.** Start from the exact spectrum. By (4), choose \(Y_L\) satisfying (2) for each \(L\). Truncate the primary spectrum at a sufficiently large dimension cutoff. Positivity preserves every upper bound (9). All fixed jet kernels and \(H_y\) are absolutely integrable in the exact spectrum, so a sufficiently large cutoff gives (7) and (8) for the finitely many rows at that stage. Local finiteness makes the retained list finite. No deformation or rounding is needed.

**Sufficiency, integer compactness.** Equations (6) and (8) give

\[
\int e^{-2\pi y\Delta}\,d\mu_N
\leq\frac{C_y+1}{\beta_g}.
\tag{10}
\]

This bounds the mass on every compact subset of the closed physical support domain. A subsequence converges vaguely to a positive locally finite measure \(\mu\). Integer counting measures remain integer counting measures under such locally bounded vague limits, as proved in [construction-route.md](construction-route.md). In particular, the limit has only finitely many primary pairs below any fixed dimension.

The damping difference \(1-y>0\) gives a uniformly vanishing tail for each fixed polynomial jet kernel. Thus (7) passes to the limit, and every mixed \(S\)-jet equation holds exactly. Lower semicontinuity gives \(M(y)<\infty\).

For every bounded dimension range, choose an integer \(L\) strictly above it. For all \(N\geq L\), (9) and the unit-atom test keep each supported pair with \(\Delta\leq L\) at least the fixed distance (3) from both boundaries. Vague convergence therefore cannot create a boundary atom in that bounded range. Since the range was arbitrary, the limiting nonvacuum support is strictly \(h,\bar h>0\). This step uses one fixed \(Y_L\) along the subsequence, not a varying sequence \(Y_{L,N}\).

**Sufficiency, full modularity.** The one-moment reconstruction argument in [crossing-completeness.md](crossing-completeness.md) works at the order-two point \(i\) with the damping requirement \(y<1\). Here are the necessary changes explicitly.

Let \(\sigma\leq y<1\) be the thermal abscissa of convergence. Positivity and \(|J|\leq\Delta\) give a real analytic spectral sum above height \(\sigma\). Every exact mixed jet gives local \(S\) invariance at \(i\). If \(\sigma>0\), the common domain of the original and transformed sums is

\[
\left\{x+it:t>\sigma,\quad
x^2+\left(t-\frac1{2\sigma}\right)^2
<\frac1{4\sigma^2}\right\}.
\tag{11}
\]

It is connected and contains \(i\). The real analytic identity theorem extends \(S\) crossing throughout (11), in particular to \(it\) for \(\sigma<t<1/\sigma\). Thermal crossing then expresses \(M(t)\) through the convergent \(M(1/t)\) and explicit vacuum factors, analytically continuing it across \(t=\sigma\). Positivity rules out continuation across a positive abscissa by the Taylor/Tonelli argument written in the cited completeness note. Hence \(\sigma=0\).

All-temperature convergence follows, and real analytic continuation gives \(S\) invariance on the whole upper half-plane. Integer spin gives \(T\) invariance. The vacuum has stayed fixed with coefficient one; \(g>0\) prevents a primary from reaching the identity. These facts establish every defining condition of \(\mathcal T_c\), proving the theorem.

The exact quantifier order in condition 2 is

\[
\exists\,(Y_L)_{L\geq\lceil g\rceil}
\quad\forall N\quad\exists\mu_N.
\tag{12}
\]

Replacing it by \(\forall N\,\exists(Y_{L,N})\,\exists\mu_N\) would remove the control: every finite strictly nonchiral spectrum obeys its own sufficiently cold evaluation bounds. The theorem neither supplies a common schedule for all candidate exact spectra nor asserts that the large-gap condition forces one for a preselected approximating sequence. It is a criterion for the original class, not a derivation of those missing uniform bounds.

## High-gap boundary test

Fix a derivative order \(D\geq0\) and \(0<\varepsilon<1/12\). The [fixed-jet theorem](finite-jet-route.md) constructs, at every sufficiently large real \(c\), a finite positive integer spectrum with gap at least

\[
2a-a^{2/3},\qquad a=(c-1)/12,
\]

matching the full mixed \(S\)-jet through order \(D\). More strongly, its normalized thermal measure matches every polynomial moment of total degree at most \(D\) of the stated continuous reference measure.

The construction reserves \(M=\binom{D+2}{2}\) anchor atoms with normalized thermal weights comparable to \(a^{-K}\), where \(K>D/6+1\) is fixed. In the centered coordinates

\[
X=\frac{E-a}{\sqrt a},\qquad
Y=\frac J{\sqrt a},\qquad E=\Delta-a,
\]

the anchor energy-adjustment map has inverse Jacobian norm \(O_D(a^K)\) and second derivative norm \(O_D(a^{-K})\) on a fixed small displacement ball. These bounds also hold when centered at its final exact integer solution, whose existing displacement is exponentially small.

Now set

\[
m=\left\lceil(1/12+\varepsilon)c\right\rceil
\]

and append one atom of unit multiplicity at

\[
(\Delta,J)=(m+2t,m),\qquad 0\leq t\leq1.
\tag{13}
\]

The reference normalization is \(N_a=e^{2\pi a}(1-r)^2\), with \(r=e^{-2\pi}\). The atom's normalized thermal mass is exactly

\[
\frac{e^{-2\pi(m+2t-a)}}{N_a}
=\frac{e^{-2\pi(m+2t)}}{(1-r)^2}.
\tag{14}
\]

Its centered coordinates are \(O_\varepsilon(\sqrt a)\), uniformly in \(0\leq t\leq1\). Therefore its vector of polynomial moment contributions through degree \(D\) has norm

\[
O_{D,\varepsilon}\left(a^{D/2}e^{-2\pi m}\right).
\tag{15}
\]

The same anchor contraction argument used for integer rounding now cancels (15) exactly by further energy displacements

\[
\max_i|\delta_i(t)|
\leq C_{D,\varepsilon}
a^{K+D/2}e^{-2\pi m},
\tag{16}
\]

uniformly in \(0\leq t\leq1\). The Jacobian bound times (15) tends to zero, and the product of the inverse Jacobian bound and the Hessian bound stays bounded; these are the required contraction estimates. Spins and integer multiplicities are held fixed. Uniqueness in the common contraction ball, or the implicit function theorem, makes the correction continuous in \(t\), including \(t=0\).

For sufficiently large \(c\),

\[
m+2<2a-a^{2/3}.
\]

The moved anchors remain above the original lower support floor, since they originally lie at dimensions at least \(2a\) up to an exponentially small displacement. All other original atoms are unchanged. Hence the added atom is the unique lowest labeled term, with

\[
\Delta_1=m+2t>(1/12+\varepsilon)c
\qquad(0<t\leq1).
\tag{17}
\]

For each \(t>0\), every nonvacuum chiral weight is strictly positive, and the complete mixed jet through degree \(D\) holds exactly. There are at most \(2\binom{D+2}{2}+1\) labeled primary terms. At \(t=0\), the designated atom lies on the chiral boundary while the same finite equations continue to hold.

For a fixed \(y>0\), any finite \(Y>y\), and an integer \(L>m\), this family's designated contribution satisfies

\[
B_+(Y)\geq e^{-2\pi[ym+(y+Y)t]}.
\]

It violates the boundary test \(B_+(Y)\leq\tfrac12e^{-2\pi yL}\) whenever

\[
0<t<
\frac{y(L-m)+\log2/(2\pi)}{y+Y},
\tag{18}
\]

and one can additionally require \(m+2t\leq L\). Thus a fixed unequal-temperature test actually excludes members of a positive integer high-gap family that passes every row of the chosen finite mixed jet. High gap and that jet cannot force uniform boundary control even at fixed sufficiently large \(c\).

The derivative order \(D\) is fixed throughout this construction. The argument supplies no uniform central-charge threshold or inverse-Jacobian estimate for arbitrary increasing \(D\), and no all-order limit at a common fixed \(c\). At fixed \(c\), it does not produce the whole hierarchy in (12), nor does it impose (8). Its purpose is to test the proposed inference from high gap and finite mixed crossing to boundary control, not to assert nonclosure under every condition of the exact feasibility theorem.

Every member still fails full \(S\) invariance. At fixed \(c\), a finite primary sum has reduced thermal behavior \(O(\sqrt t)\) as the temperature height \(t\downarrow0\), whereas its transformed prescribed vacuum grows exponentially like \(t^{-1/2}e^{2\pi a/t}\). No member is a counterexample to C.

## Consequence

The earlier small-central-charge modular boundary example alone does not decide the high-gap closure question. The present test removes the simpler hope that merely imposing a conjecture-violating gap on a finite mixed-jet approximation forces its twist coordinates away from zero. It does not remove the need to analyze exact full modular spectra at large central charge.

The remaining global primal question is concrete: for an unbounded sequence of \(c\) and one fixed \(\varepsilon>0\), can the finite integer problems above be solved with \(g>(1/12+\varepsilon)c\) and a schedule \(Y_L\) chosen once at each \(c\)? A positive answer would give fully admissible counterexamples by the theorem. For every \(\varepsilon>0\), excluding every such schedule at all sufficiently large \(c\) would prove C; exclusion for only one fixed \(\varepsilon\) gives the weaker bound \(\limsup G_{\mathrm{torus}}(c)/c\leq1/12+\varepsilon\). Neither direction has been established.

No OPE consequence, multiplication of a chiral state into a chiral algebra, separate modularity of a vacuum row, or uniform twist gap was used. The endpoint is a fully quantified feasibility criterion and a failed closure shortcut, rather than a claim that the main obstruction has disappeared.

## Review

An independent reviewer accepted both results. The review checked the appended atom's normalization, polynomial residual, anchor contraction, continuous boundary limit, support gap and integer multiplicities; it also checked thermal coercivity with residuals, passage of each fixed jet, the connected \(S\)-overlap domain, positivity at the thermal abscissa, finite-truncation necessity, the shared schedule and strictness of the limiting support. The reviewer emphasized that the criterion reformulates the missing uniformity and does not derive it from the high-gap hypothesis. The distinction between finitely many constraints and a bounded finite-dimensional search was added after review.

A second independent complete reading accepted both arguments and corrected the final consequence to state the necessary universal quantifier over \(\varepsilon>0\). The corrected statement distinguishes a proof of C from a bound at only one fixed positive margin.
