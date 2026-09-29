# Independent compactness review

## Scope

This review read [ENTRY.md](../ENTRY.md), the full [target problem](../input/problem.md), and [Integer spectrum compactness](../output/integer-compactness.md). It checked the target class, both directions of the approximation theorem, mass escape, integrality, the pinned first level, full modularity without parity, and the parameter consequences. No external theorem beyond elementary measure compactness is required.

**Verdict:** the theorem and its stated consequences are valid as written. No correction is required. The positive lower gap and arbitrarily large thermal sampling parameters are essential premises. This is an existence criterion, not a proof that the required approximants exist.

## Thermal estimate

For positive measures supported on \(E\ge b>0\),

\[
P(t)\le e^{-2\pi(t-t^{-1})b}P(1/t).
\]

The exact residual identity gives

\[
\frac{1-q_b(t)}{\sqrt t}P(1/t)
\le D_a(t)-R(it)\le D_a(t)+|R(it)|.
\]

At \(it\), all kernels and vacuum terms are real. No parity assumption is used. The vacuum factor has logarithmic derivative

\[
\frac1{2y}+2\pi a+\frac{4\pi}{e^{2\pi y}-1}>0,
\]

so \(D_a(t)>0\). Also \(q_b(t)\to0\) as \(t\to\infty\), however small the fixed positive gap.

Each fixed integer \(t\) has a finite sample index. All sufficiently late approximants therefore obey its thermal bound. A single index after which every \(t\) is controlled is unnecessary: each convergence claim fixes one positive temperature and then one suitable anchor. Every subsequence eventually retains that bound.

## Limit measure

The space \(X_b\) is locally compact and metrizable. Each compact energy range has finitely many spins. A single thermal bound supplies a uniform measure bound on every compact subset, giving a vaguely convergent subsequence by exhaustion. The same subsequence works for all temperatures because those bounds already hold eventually along the original sequence.

Integer counting measures are closed under this convergence with bounded local counts. For a relatively compact ball whose boundary has zero limit mass, its mass is a limit of bounded integers and is therefore an integer. Shrinking such balls around a point of positive support shows that the point has atom mass at least one. Finite local mass excludes a diffuse part and infinitely many such atoms in a compact neighborhood. A sufficiently small ball isolating an atom shows its mass is an integer. Accumulation only at unbounded energy is allowed by the target class.

A distinguished unit atom at \(E=b\) cannot disappear. Only finitely many spins satisfy \(|J|\le b\); fix one along a subsequence and subtract that atom before taking a limit. The remainder stays nonnegative and integral. Restoring the distinguished atom proves the exact gap. This is stronger than trying to infer survival from weak convergence on the closed first-level set alone.

The pure cone is closed. Reconstructing

\[
h=\frac{a+E+J}{2},\qquad \bar h=\frac{a+E-J}{2}
\]

gives \(h,\bar h\ge a/2>0\), exactly the target condition. The vacuum coefficient remains one, and no primary turns into a vacuum representation.

## Thermal convergence and modularity

For \(s>0\), select an anchor with \(1/t<s\). Its exponentially decaying upper bound on the \(s\)-temperature tail rules out hidden thermal contributions from mass escaping to infinite energy. Vague convergence alone would not suffice. Increasing compactly supported positive cutoffs show that the limit thermal transform is finite before passing to the full transform.

For a compact \(z\)-set, both \(z\) and \(Sz\) range over compact subsets of the upper half-plane. The same estimates uniformly control their tails. The truncated kernel family is continuous and uniformly equicontinuous, with uniformly bounded local measure masses; its integrals converge uniformly. Smooth energy cutoffs avoid atoms on truncation boundaries.

Each sampled residual thus converges to zero. The limit residual is continuous and vanishes on a dense subset of the full upper half-plane, hence vanishes everywhere. Integer spin and the periodic vacuum factor give \(T\) invariance. The factor \(\sqrt y|\eta(z)|^2\) is invariant under both generators, so division gives the required full modular partition function. No parity or imaginary-axis-only shortcut appears.

The exact-to-finite implication also holds: thermal convergence at the finitely many temperatures in \(z_j,Sz_j\) makes truncation errors arbitrarily small while retaining the first level. The original necessity argument does not claim a fixed cutoff rate.

## Parameter consequence

If gaps \(b_n\to b>0\), a common lower gap \(b/2\) supplies compactness. A distinguished atom has bounded spin and energy tending to \(b\), so the subtraction argument preserves it. Every compact set strictly below \(b\) eventually has zero measure, excluding a lower limiting gap. This proves relative closedness.

For a direct check of boundedness, suppose gaps \(b_n\to\infty\). Fix \(b_0>0\), \(u>1\), and an integer \(T>u\) with \(q_{b_0}(T)<1\). The common bound \(P_n(1/T)\le M_{a,b_0,T}(0)=M\) gives

\[
0<D_a(u)\le u^{-1/2}P_n(1/u)
\le u^{-1/2}M e^{-2\pi(1/u-1/T)b_n}\longrightarrow0,
\]

a contradiction. This verifies boundedness without relying on an empty limiting spectrum. A nonempty gap set has positive supremum; boundedness and relative closedness imply attainment.

For \(a_n\to a>0\), vacuum functions converge uniformly on compact sets and \(D_{a_n}(T)\) stays bounded. The shifted pure cone is independent of \(a\). Thus graph closedness holds. Approximating any real \(a\ge A\) by rationals in that half-line proves the dense-\(a\) reduction, including \(a=A\).

Neither graph closedness nor the finite-\(a\) maximum proves asymptotic endpoint attainment without a common threshold. The abstract gap family in the reviewed document correctly demonstrates this distinction, and no interval structure is assumed for the finite-\(a\) feasible set.

## Counterexample attempt

* Multiplicity escaping to infinity cannot leave a hidden contribution at positive temperature because a strictly hotter thermal anchor bounds it exponentially.
* Fractional or diffuse limits cannot arise from unit atoms under the local count bound. They would be a genuine concern for positive real weights.
* Alternating first-level spins cannot remove the gap atom because only finitely many spins occur there.
* A fixed anchor could leave hotter temperatures uncontrolled; the specified enumeration supplies unbounded anchors.
* Imaginary-axis sampling would not prove full crossing; the specified samples are dense in the full upper half-plane.
* Increasing \(a\) with approximation order evades fixed-parameter compactness; the theorem explicitly warns against that inference.
* Non-parity spectra have complex off-axis residuals. Those are treated as complex; real-valued manipulations occur only on the imaginary axis.

None invalidates a stated claim.

## Next construction

[Finite grid criterion](finite-grid.md) gives an explicit bounded-integer feasibility hierarchy, with cutoff, energy rounding, exact gap pinning, and a certified rational MILP formulation. This is a direct construction or obstruction route independent of the old repair framework. The original objective still requires solving every stage at each fixed \(a\), with a large-\(a\) threshold independent of stage.
