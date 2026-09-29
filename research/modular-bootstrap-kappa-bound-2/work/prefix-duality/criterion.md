# Fixed prefix completion with one thermal cap

This note supplies three finite-stage tools for the [integer-prefix hierarchy](../transport-lift/prefix-reduction.md): an exact closed-tail separation theorem with a computable all-spin support function; an exact treatment of the strict cutoff; and a quantitative, constructive sufficient criterion for extending a chosen integer prefix while keeping finitely many crossing equations exact. It also identifies the two ways a formal interior argument can fail: nonattainment at the cutoff and a vanishing stability margin. No all-depth existence or new κ interval follows from these finite-stage results.

## Setup

Fix \(a,b>0\), a cutoff \(H\ge b\), and \(0<s<1\). Let \(I\) be a finite integer measure on \(b\le E\le H\), with integer spin, \(E\ge|J|\), and a retained unit gap atom at \(E=b\). Write

\[
P_I(s)=\int e^{-2\pi sE}\,dI,\qquad B=M-P_I(s).
\]

The remaining cap is \(B\). If \(B<0\), the prefix is infeasible. If \(B=0\), the only admissible tail is zero, so all residuals must already vanish. Below assume \(B>0\).

Choose \(n\) physical crossing points \(z_j=x_j+iy_j\), with \(Sz_j=x'_j+iy'_j\), satisfying the **strict** inequalities

\[
\sigma_j:=\min(y_j,y'_j)>s.
\tag{1}
\]

With \(k_j=\sqrt{y_j}e^{-2\pi y_jE+2\pi ix_jJ}-\sqrt{y'_j}e^{-2\pi y'_jE+2\pi ix'_jJ}\), put

\[
k=(\operatorname{Re}k_1,\operatorname{Im}k_1,\ldots,\operatorname{Re}k_n,\operatorname{Im}k_n),
\quad f(E,J)=e^{2\pi sE}k(E,J)\in\mathbb R^m,
\quad m=2n.
\tag{2}
\]

Redundant coordinates may be discarded. Define the desired tail vector

\[
r=-(R_{a,I}(z_1),\ldots,R_{a,I}(z_n))_{\mathbb R}\in\mathbb R^m.
\tag{3}
\]

Thus \(\rho\ge0\) completes these sampled equations exactly if \(\int k\,d\rho=r\) and \(P_\rho(s)\le B\). No parity is imposed.

Let

\[
D_H^>=\{(E,J):E>H,\ E\ge|J|,\ J\in\mathbb Z\},
\qquad D_H^\ge=\{(E,J):E\ge H,\ E\ge|J|,\ J\in\mathbb Z\}.
\]

## Compact tail body

**Theorem.** The exact sampled vectors of strict tails and their closure are

\[
\mathcal C_H^>(B)=B\operatorname{conv}\bigl(\{0\}\cup f(D_H^>)\bigr),
\tag{4}
\]

\[
\overline{\mathcal C_H^>(B)}
=\mathcal C_H^\ge(B)
=B\operatorname{conv}\bigl(\{0\}\cup f(D_H^\ge)\bigr).
\tag{5}
\]

The set in (5) is compact and is precisely the feasible set when real tail mass at \(E=H\) is allowed. Every point in either actual feasible set has a finite atomic representative. In general, (4) is not closed.

**Proof.** Weight the tail by \(d\eta=e^{-2\pi sE}d\rho\). Its total mass is at most \(B\), and its crossing vector is \(\int f\,d\eta\). Complete \(\eta/B\) to a probability measure by assigning unused mass to the generator 0. The finite-dimensional barycenter fact proved in the prefix-reduction note puts its expectation in the actual convex hull. Conversely, a finite convex combination produces a finite positive real tail by undoing the exponential weight; its zero-generator coefficient is unused cap.

The bound

\[
|f_j^{\mathbb C}(E,J)|
\le \sqrt{y_j}e^{-2\pi(y_j-s)E}
+\sqrt{y'_j}e^{-2\pi(y'_j-s)E}
\tag{6}
\]

makes \(f\to0\) uniformly in spin as \(E\to\infty\). Bounded-energy sublevels of \(D_H^\ge\) are compact. Therefore \(\{0\}\cup f(D_H^\ge)\) is compact, and so is its finite-dimensional convex hull. Every boundary point \((H,J)\) is approachable from \(E>H\) with the same spin, proving (5). Escape to infinity causes only a zero crossing contribution, already realized by unused cap. It creates no missing point under a cap inequality. ∎

A real boundary atom at \(E=H\) must not be silently absorbed into the fixed integer prefix. Equation (5) is a deliberate relaxation of that integrality condition.

The relative-interior inclusion

\[
\operatorname{ri}\mathcal C_H^\ge(B)\subseteq\mathcal C_H^>(B)
\tag{7}
\]

is useful: any convex set contains the relative interior of its closure. It also follows by placing a small simplex around the point in its affine hull, approximating the simplex vertices by points of (4), and preserving the enclosing property.

## Exact dual and all-domain evaluation

For \(\lambda\in\mathbb R^m\), define

\[
h_H(\lambda)=\max\left(0,\sup_{D_H^\ge}\lambda\cdot f\right)
=\max\left(0,\sup_{D_H^>}\lambda\cdot f\right).
\tag{8}
\]

Compact convex separation gives the exact closed-tail criterion

\[
\boxed{r\in\mathcal C_H^\ge(B)
\iff \lambda\cdot r\le B h_H(\lambda)\quad\text{for every }\lambda.}
\tag{9}
\]

A **strict** violation excludes both strict and closed tails, all energies, and all integer spins. Failure of a finite-grid LP alone gives no such conclusion.

The support function in (8) is effectively approximable with explicit truncation and mesh errors. Write \(\lambda=(u_1,v_1,\ldots,u_n,v_n)\), \(\gamma_j=u_j-iv_j\), and

\[
U_\lambda(L)=\sum_j|\gamma_j|\left[
\sqrt{y_j}e^{-2\pi(y_j-s)L}
+\sqrt{y'_j}e^{-2\pi(y'_j-s)L}\right].
\tag{10}
\]

Then \(|\lambda\cdot f(E,J)|\le U_\lambda(E)\). Every point with \(E>L\), including every spin with \(|J|>L\), is controlled by \(U_\lambda(L)\). On each remaining spin row,

\[
\left|\partial_E(\lambda\cdot f)\right|\le D_\lambda(H),
\]

\[
D_\lambda(H)=2\pi\sum_j|\gamma_j|\left[
(y_j-s)\sqrt{y_j}e^{-2\pi(y_j-s)H}
+(y'_j-s)\sqrt{y'_j}e^{-2\pi(y'_j-s)H}\right].
\tag{11}
\]

Choose \(L\ge H\). For each integer \(|J|\le\lfloor L\rfloor\), cover \([\max(H,|J|),L]\) by a finite grid whose maximum distance from a grid point is \(\delta\). Evaluate \(\lambda\cdot f\) with rigorous intervals at these points, and let \(q_{\rm grid}\) be the largest upper endpoint. Then

\[
\boxed{h_H(\lambda)\le
\max\{0,\ U_\lambda(L),\ q_{\rm grid}+\delta D_\lambda(H)\}.}
\tag{12}
\]

Grid values also give lower bounds. Letting \(L\to\infty\), \(\delta\to0\), and evaluation precision increase computes the support function to arbitrary accuracy for computable input parameters. Thus every strict separator in (9) admits an explicit finite verification after sufficiently accurate parameter and functional approximations. A nonpositive proposed bound can instead be replaced by a sufficiently small positive bound while retaining a strict separating gap. Exact zero-contact or boundary nonattainment requires the next section, not a finite positive-tolerance grid claim.

## Stable obstruction

The same functional supplies a quantitative forbidden neighborhood of a prefix. Suppose a rigorous upper bound \(q\ge h_H(\lambda)\), \(q\ge0\), gives a strict gap

\[
G=\lambda\cdot r-Bq>0.
\tag{12a}
\]

For a perturbed source and remaining cap \((r+\delta r,B+\delta B)\), the same all-domain functional still excludes completion whenever

\[
|\lambda\cdot\delta r|+q|\delta B|<G.
\tag{12b}
\]

Indeed the new separating gap is at least \(G-|\lambda\cdot\delta r|-q|\delta B|\). The prefix-energy bounds below make this an explicit excluded box in continuous prefix coordinates. If the cap becomes negative, exclusion is already immediate. This stability statement is for a fixed tail domain and sample set; moving the cutoff or samples requires updating their support bound.

## Strict cutoff and facial reduction

Closed-tail feasibility need not imply strict-tail feasibility, even for one real thermal equation. For \(z=2i\), \(s=1/4\), and \(H=1\), the scalar weighted kernel, independent of spin, is

\[
f(E)=\sqrt2e^{-7\pi E/2}-\frac1{\sqrt2}e^{-\pi E/2}.
\tag{13}
\]

Its unique minimum occurs at \(E_*=(\log14)/(3\pi)<1\). It is strictly increasing and negative on \([1,\infty)\), tending to zero. Hence

\[
\mathcal C_1^>(B)=(Bf(1),0],\qquad
\mathcal C_1^\ge(B)=[Bf(1),0].
\tag{14}
\]

The source \(r=Bf(1)\) obeys every ordinary support inequality (9), but is impossible with a strict tail. Equality forces all weighted mass \(B\) to sit at \(E=1\); it can be distributed among allowed spins at that energy. Equivalently, \(k(E)-f(1)e^{-\pi E/2}>0\) for every \(E>1\), so equality cannot be integrated against a nonzero strict tail. Conversely every \(r\in(Bf(1),0)\) has a one-atom strict completion: choose \(E>1\) with \(f(E)\le r/B\), then use weighted mass \(r/f(E)\le B\). This is an explicit one-equation sufficient completion criterion.

There is an exact finite-dimensional alternative covering all boundary cases. Normalize \(p=r/B\) and start with the **actual** generator set \(S_0=\{0\}\cup f(D_H^>)\). At stage \(q\), let \(K_q=\overline{\operatorname{conv}(S_q)}\), working in its affine hull.

* If \(p\notin K_q\), separate \(p\) from \(K_q\); strict-tail feasibility is impossible.
* If \(p\in\operatorname{ri}K_q\), then \(p\in\operatorname{conv}(S_q)\), so a finite strict tail exists.
* Otherwise choose a supporting hyperplane through \(p\) that is proper in the current affine hull, and restrict \(S_{q+1}\) to the actual generators lying on that hyperplane.

Every representing probability measure must lie on the contact hyperplane, because a one-sided affine functional has zero mean difference only if that difference vanishes almost surely. Thus this reduction preserves feasibility. The affine dimension decreases at every boundary step; after at most \(m\) reductions the procedure accepts or separates. An empty surviving generator set means rejection. Crucially, the generator set is restricted before taking its closure again: retaining a boundary point that exists only in the old closure would invalidate the test.

This is an exact mathematical alternative, not an algorithm for deciding equality to transcendental contact sets. Its purpose is to distinguish ordinary strict separation from boundary-only obstructions such as (14).

## Finite reserve stability

The next result gives a usable **sufficient extension test**, rather than only a dual obstruction. It is conditional on explicitly displayed reserve atoms whose matrix and positive weights can be verified.

Suppose a candidate completion contains finitely many reserve atoms \(p_\ell=(E_\ell,J_\ell)\) beyond the protected cutoff, with weighted masses

\[
c_\ell=d_\ell e^{-2\pi sE_\ell}>0.
\]

All other tail mass is held fixed. Unused cap \(c_0>0\), when available, is another reserve variable with generator 0. Form the augmented columns

\[
Q_\ell=\binom{f(p_\ell)}{1},\qquad Q_0=\binom0{1}.
\tag{15}
\]

The last coordinate tracks the cap exactly, including unused cap. Let \(Q\) collect the chosen columns, and let \(c\) collect their positive weights. Work in the effective coordinate space if exact linear redundancies were removed.

**Theorem.** Suppose \(Q\) has full row rank and \(R\) is a right inverse, \(QR=\mathrm{Id}\). If the required augmented reserve output changes by \(v\), and

\[
\boxed{|(Rv)_\ell|<c_\ell\quad\text{for every reserve variable},}
\tag{16}
\]

then replacing \(c\) by \(c+Rv\) yields a positive real-tail completion with the perturbed sampled source and cap. Every reserve atom stays at its original energy and spin; any zero generator remains unused cap.

**Proof.** Positivity follows from (16), and \(Q(c+Rv)=Qc+v\) gives every crossing equation and the cap identity. Multiplication by \(e^{2\pi sE_\ell}\) recovers the new positive physical multiplicities. ∎

For any chosen norm, define

\[
\eta=\min_\ell\frac{c_\ell}{\|R_{\ell,\cdot}\|_*}.
\tag{17}
\]

Interpret \(c_\ell/0=+\infty\) for any zero row of the right inverse. Then \(\|v\|<\eta\) is sufficient. A more accurate componentwise test uses known bounds \(|v_i|\le\varepsilon_i\): it is enough that

\[
\sum_i|R_{\ell i}|\varepsilon_i<c_\ell\quad\text{for every }\ell.
\tag{18}
\]

These inequalities can be checked by interval arithmetic from a finite proposed reserve. They do not require computing the global support function. Exact input weights need not be available in closed form: a verified linear solve enclosing a strictly positive coefficient vector and a verified nonsingular minor can certify the same open condition. The theorem is sufficient, and may fail even at a feasible source because the chosen reserve is too small or poorly conditioned.

## Controlled prefix perturbation

If only prefix energies change, keep their integer multiplicities \(n_i\) and spins fixed. Let \(|\delta E_i|\le r_i\), and assume the perturbed points remain pure and in the protected interval; a gap pin intended to remain exact must be fixed or moved to its explicitly prescribed new gap. The required reserve perturbation is

\[
v=\binom{-A(I_{\rm new}-I)}{-P_{I_{\rm new}-I}(s)}.
\tag{19}
\]

For the complex crossing row \(j\), define

\[
L_j(t)=2\pi\left[y_j^{3/2}e^{-2\pi y_jt}+(y'_j)^{3/2}e^{-2\pi y'_jt}\right].
\]

Then

\[
|v_j^{\mathbb C}|\le\sum_i n_i r_i L_j(E_i-r_i),
\quad
|v_{\rm cap}|\le2\pi s\sum_i n_i r_i e^{-2\pi s(E_i-r_i)}.
\tag{20}
\]

This follows from the mean-value bound on \(\partial_Ek_j\) and the derivative of the thermal weight. The large integer multiplicities appear explicitly: a small energy displacement need not be a small source perturbation. Analogous explicit errors from changing \(a\), the prescribed gap, or prefix multiplicities can be inserted in (18); no continuity assertion alone replaces the quantitative margin.

## Sufficient integer-prefix extension

Suppose a fixed finite sample system has a feasible real completion \(I+\rho\), and choose a larger cutoff \(H'>H\). Split

\[
\rho=\sigma+\tau,\qquad
\sigma=\rho|_{H<E\le H'},\quad \tau=\rho|_{E>H'}.
\]

Apply cumulative downward rounding, from the prefix-reduction note, to \(\sigma\), producing an integer \(\widetilde\sigma\) supported in the same layer. Keep the old prefix \(I\) exactly. Choose positive reserve atoms in \(\tau\), all strictly above \(H'\), and optionally unused cap, satisfying the rank condition (15). All nonreserve mass in \(\tau\) remains fixed.

The augmented correction required after rounding is exactly

\[
v=\binom{A(\sigma-\widetilde\sigma)}{P_{\sigma-\widetilde\sigma}(s)}.
\tag{21}
\]

The second component is nonnegative under downward rounding. With

\[
S_t(H)=\sum_{J\in\mathbb Z}e^{-2\pi t\max(H,|J|)}
=(2\lfloor H\rfloor+1)e^{-2\pi tH}
+\frac{2e^{-2\pi t(\lfloor H\rfloor+1)}}{1-e^{-2\pi t}},
\]

the rigorous componentwise bounds are

\[
|v_j^{\mathbb C}|\le\sqrt{y_j}S_{y_j}(H)+\sqrt{y'_j}S_{y'_j}(H),
\quad 0\le v_{\rm cap}\le S_s(H).
\tag{22}
\]

Thus **(18) with the errors in (22) is a sufficient certificate that the chosen integer prefix extends from \(H\) to \(H'\), while preserving every fitted crossing equation exactly and retaining the same total cap**. Use (21) directly when its actual error is smaller than the uniform bound. The new prefix is \(I+\widetilde\sigma\), the new tail remains strictly above \(H'\), and the unit gap atom is unchanged.

This establishes a concrete alternative to merely rounding and accepting residual error. It does not prove that an appropriate high-energy reserve exists, that its rank and margins persist as the sample set grows, or that a greedy prefix choice admits every later extension. Those are additional requirements for a complete extension algorithm.

## Margin loss and the algorithmic limit

A fixed cap cannot furnish a cutoff-independent Euclidean interior radius. From (6),

\[
\sup_{r\in\mathcal C_H^\ge(B)}|r_j^{\mathbb C}|
\le B\left[\sqrt{y_j}e^{-2\pi(y_j-s)H}
+\sqrt{y'_j}e^{-2\pi(y'_j-s)H}\right]\longrightarrow0.
\tag{23}
\]

Consequently every absolute interior radius tends to zero as \(H\to\infty\), even before the number of samples increases. Equation (22) also decreases, but a useful comparison with a reserve margin is an additional quantitative theorem; rank alone does not supply it. Direction-dependent normalization may improve this comparison, yet cannot be omitted from its proof.

For a fixed nonredundant finite sample system with computable data, there is a concrete two-sided search strategy away from boundary cases:

* Search for a strict dual gap using (12), which certifies infeasibility of the closed and strict tail alike.
* Search for finite reserve atoms with energies strictly above the cutoff, strictly positive weights, and a certified margin (18). Rational energy grids are dense within each spin row, so strict positive-margin configurations survive sufficiently fine approximations and can in principle be found by exhaustive refinement.

The first search terminates for an exterior source. The second can certify a displayed robust completion; for an interior source in the effective output space, finite generating sets with a positive rank-spanning reserve exist by finite-dimensional convex geometry. Boundary sources, cap saturation without a usable reserve, and badly shrinking margins are not covered by these termination claims. The result is a finite-stage certification method, not an all-stage constructive solution.

## Anchor at the cap temperature

The strict inequality (1) matters. If one sample or its S image has height exactly \(s\), the weighted kernel need not vanish at infinity. For example, at \(s=1/2\), \(z=2i\),

\[
e^{\pi E}k_{2i}(E,J)=\sqrt2e^{-3\pi E}-\frac1{\sqrt2}
\longrightarrow-\frac1{\sqrt2}.
\tag{24}
\]

In this one-coordinate example the closure target \(r=-B/\sqrt2\) is impossible for every actual tail of cap at most \(B>0\): the first term in (24) has strictly positive integral for a nonzero finite-energy weighted measure. Yet weighted mass \(B\) concentrated at energies tending to infinity approaches that target. A sequence of weighted mass escaping to infinity can therefore leave a nonzero crossing vector. Unused cap, whose generator is zero, does not realize this limit. More generally, when every sample and its S image has height at least \(s\), the weighted generator image is bounded and the closure is \(B\operatorname{conv}(\{0\}\cup\overline{f(D_H^>)})\). Nonzero asymptotic generators must be included and may be unattainable by actual tails. Heights below \(s\) can instead make the weighted image unbounded; no compact-body assertion is made there. Off-axis boundary-height samples can also retain spin-dependent phases.

All strict global dual inequalities remain valid when proved pointwise over actual atoms, but the simple compact-body formula with only the added zero generator and the decaying oracle (10) cannot be used unchanged. A numerical thermal anchor at \(2i\) together with a cap at \(s=1/2\) is exactly this boundary case. One can use strictly local samples for the compact criterion, choose a slightly hotter cap with smaller \(s\), or treat the nonzero asymptotic generator explicitly.

## Evidence status

The convex geometry, strict-cutoff example, global support bounds, and reserve correction were independently reviewed; details are retained in [the review note](review.md). The arguments use only the stated measure, positivity, purity, thermal-cap, and finite-sample hypotheses. They do not use inherited assumptions P1–P4, and do not claim that an integer prefix at \(\kappa=1/5\), or at any new parameter, admits an unbounded sequence of certified extensions.
