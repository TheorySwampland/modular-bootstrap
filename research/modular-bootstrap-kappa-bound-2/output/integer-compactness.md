# Integer spectrum compactness

This is a direct construction criterion for the [full target spectrum class](../input/problem.md). It uses neither a canonical modular completion nor an inverse repair operator. For every fixed positive shifted gap, approximate full crossing on increasingly many points has enough coercivity to prevent loss of spectral mass at any positive temperature. Integer multiplicities survive the resulting limit.

The criterion does **not** construct its finite approximants. It does not improve the current κ interval. The finite-central-charge attainment statement below does not imply attainment at the asymptotic endpoint κ₍*₎.

A subsequent [local crossing criterion](../work/uniform-crossing-control/local-criterion.md), with [independent review](../work/uniform-crossing-control/review.md), strengthens the approximation requirement: one fixed thermal cap and crossing samples dense in any open patch of their common convergence region suffice. Analytic continuation and positivity recover all-temperature convergence of the limit. The globally dense hierarchy below remains valid and gives direct thermal control of the approximants themselves, which the local criterion need not provide.

## Definition

Write E for the problem's shifted energy \(\widehat E\), never for cylinder energy. Fix \(a>0\), \(b>0\), and put

\[
X_b=\{(E,J)\in[b,\infty)\times\mathbb Z:E\ge |J|\}.
\]

An integer counting measure on this space may have repeated atoms, combined as positive integer multiplicities. Define

\[
\begin{aligned}
g_z(E,J)&=\sqrt y\,e^{-2\pi yE+2\pi ixJ},\qquad z=x+iy,\\
V_a(z)&=\sqrt y\,e^{2\pi ay}|1-e^{2\pi iz}|^2,\\
F_{a,\mu}(z)&=V_a(z)+\int g_z\,d\mu,\\
R_{a,\mu}(z)&=F_{a,\mu}(z)-F_{a,\mu}(-1/z),\\
P_\mu(s)&=\int e^{-2\pi sE}\,d\mu.
\end{aligned}
\tag{1}
\]

The reduced function is \(F=\sqrt y|\eta(z)|^2 Z\). Its prefactor is modular invariant. An integer spin makes T invariance automatic, including the vacuum. The measure need not be invariant under \(J\mapsto-J\).

Choose once and for all an enumeration \(z_1,z_2,\ldots\) of a countable dense subset of \(\mathbb H\) containing \(it\) for every integer \(t\ge2\); \(\mathbb Q+i\mathbb Q_{>0}\) is one choice. Order has no mathematical significance, but it is fixed independently of approximation accuracy.

## Two-temperature estimate

For \(t>1\), put

\[
\begin{aligned}
q_b(t)&=t\exp[-2\pi(t-t^{-1})b],\\
D_a(t)&=V_a(it)-V_a(i/t).
\end{aligned}
\]

For every \(b>0\), \(q_b(t)<1\) for all sufficiently large t. Also \(D_a(t)>0\): the function \(\sqrt y e^{2\pi ay}(1-e^{-2\pi y})^2\) is strictly increasing on \(y>0\).

If \(\mu\ge0\) is supported in \(X_b\), its two displayed thermal sums are finite, and \(|R_{a,\mu}(it)|\le\eta\), then

\[
\boxed{P_\mu(1/t)\le
M_{a,b,t}(\eta):=
\frac{\sqrt t\,[D_a(t)+\eta]}{1-q_b(t)}}
\qquad(q_b(t)<1).
\tag{2}
\]

Indeed, \(tP_\mu(t)\le q_b(t)P_\mu(1/t)\), and the exact residual identity reads

\[
t^{-1/2}P_\mu(1/t)-t^{1/2}P_\mu(t)
=D_a(t)-R_{a,\mu}(it).
\]

Both sides here are real even without parity. Combining the two relations proves (2). Integrality is not used in this step.

For \(s>1/t\), positivity immediately gives

\[
\begin{aligned}
\mu\{E\le L\}&\le e^{2\pi L/t}M_{a,b,t}(\eta),\\
\int_{E>L}e^{-2\pi sE}\,d\mu
&\le M_{a,b,t}(\eta)e^{-2\pi(s-1/t)L}.
\end{aligned}
\tag{3}
\]

Taking t arbitrarily large controls every positive s. A bound at a single fixed temperature, by itself, would not suffice for this conclusion.

## Finite approximation theorem

The following statements are equivalent.

1. There is a spectrum \(Z\in\mathcal U_{12a+1}\) with exact shifted gap b.
2. For every integer \(n\ge1\), there is a finite nonnegative integer counting measure \(\mu_n\) on \(X_b\), with at least one atom at E=b, such that

   \[
   \max_{1\le j\le n}|R_{a,\mu_n}(z_j)|\le 1/n.
   \tag{4}
   \]

The finite measures in (2) need not be nested, need not have the same number of atoms, and need not obey an independent thermal-tail hypothesis. Their energies can be arbitrary real numbers. The crossing sample set ranges over the full upper half-plane; imaginary-axis samples alone give a weaker theorem.

### Necessity

Truncate the exact primary measure at a sufficiently large finite energy L, retaining its first level. Local finiteness gives an integer finite measure. At each of finitely many points \(z_j\) and \(-1/z_j\), the omitted sum tends absolutely to zero by thermal convergence. Choose L large enough to make all n residuals at most 1/n. This choice is allowed to depend on n, a, b, and the exact spectrum; necessity does not assert a fixed rate for L.

### Compactness

Fix an integer t with \(q_b(t)<1\). The point it has a fixed index in the enumeration. For all sufficiently large n, (4) and (2) give \(P_{\mu_n}(1/t)\le M_{a,b,t}(1)\). Discarding finitely many n never affects a subsequential limit.

Equation (3) gives a uniform bound on the number of atoms in each compact energy interval, counted with multiplicity. Only finitely many spins occur there. On each compact interval, expand multiplicities into unit atoms; a bounded number of points in a compact space admits a convergent subsequence, allowing points to leave the interval through its boundary. An exhaustion and diagonal extraction therefore produce a locally finite counting-measure limit \(\mu\) on \(X_b\). Equivalently, use vague convergence on the locally compact space \(X_b\). Every limit atom has positive integer multiplicity; bounded local counts exclude a diffuse component. Atom collisions add integer weights.

The first-level condition survives. The set \(\{(b,J):J\in\mathbb Z,|J|\le b\}\) is finite. Pass to a subsequence with a fixed spin \(J_0\) carrying a unit atom at E=b, and extract the nonnegative integer remainder after removing that atom. The limit consequently contains \(\delta_{(b,J_0)}\).

### Thermal convergence and full modularity

Let s>0. Choose an integer t so large that \(1/t<s\) and \(q_b(t)<1\). The second bound in (3) makes the thermal tails uniformly small as L tends to infinity. Vague convergence on the truncated part and this tail bound show convergence of the full thermal transform. They also give \(P_\mu(s)<\infty\), hence the target convergence for every positive temperature.

The same estimate proves locally uniform convergence of \(\int g_z\,d\mu_n\) to \(\int g_z\,d\mu\) on \(\mathbb H\). On a compact set, y has a positive lower bound s and a finite upper bound Y, so the tail is at most \(\sqrt Y\) times the thermal tail in (3). On a fixed compact part of \(X_b\), the kernels depend continuously on z and the atom coordinates, uniformly on compact z sets; finitely many atom trajectories then give uniform convergence. Smooth cutoffs in E avoid an atom exactly on a truncation boundary.

At each \(z_j\), (4) now implies \(R_{a,\mu}(z_j)=0\). Continuity and density imply full S invariance. Integer spin gives T invariance. Local finiteness, positive integer multiplicities, purity, unique vacuum, and exact gap b have all survived. Division by \(\sqrt y|\eta(z)|^2\) yields the required Z. No assertion about OPE or higher genus is involved.

## Consequence for finite obstruction

If no exact spectrum exists for fixed a,b>0, then some finite stage n in (4) is infeasible. Thus infeasibility always has a finite, positive-tolerance obstruction among **integer** finite spectra. This is the contrapositive of the theorem, not an algorithm for locating n or solving its mixed discrete and continuous optimization problem. A linear separating functional need not detect such an obstruction, because the integer crossing image is not convex.

Conversely, passing any one finite stage, however accurate, does not prove existence. To invoke the theorem one must fix a and b first and solve every stage. A family with a threshold \(a_0(n,\kappa)\) that grows with n does not provide this.

## Finite-central-charge endpoint

For fixed a>0, let

\[
\mathcal G_a=\{b>0:\exists Z\in\mathcal U_{12a+1},\ \widehat E_1(Z)=b\}.
\]

The same compactness proof applies to exact spectra. It has three consequences.

* \(\mathcal G_a\) is closed relative to \((0,\infty)\). If \(b_n\to b>0\), eventually all measures have gap at least b/2. Extract with that uniform lower gap. A unit atom at \((b_n,J_n)\) has bounded spin; a fixed-spin subsequence converges to a unit atom at E=b. Support below b is absent in the limit.
* If \(\mathcal G_a\) is nonempty, it has a finite largest element. Otherwise gaps could tend to infinity. Uniform compactness using any fixed positive lower gap would give the empty primary measure as a modular limit. This is impossible because the vacuum alone has \(V_a(it)>V_a(i/t)\) for t>1. Finiteness of the supremum and relative closedness then give attainment.
* The graph \(\{(a,b):a>0,b\in\mathcal G_a\}\) is closed within \((0,\infty)^2\). When \(a_n\to a>0\), \(b_n\to b>0\), the vacuum differences \(D_{a_n}(t)\) are uniformly bounded and converge to \(D_a(t)\). Every step above therefore remains valid. The use of shifted coordinates E also makes the pure cone independent of a.

No positive-gap spectrum is assumed to exist at every finite a. These statements apply where \(\mathcal G_a\) is nonempty, and do not claim that \(\mathcal G_a\) is an interval.

There is also a useful reduction of the all-real-a requirement. Fix κ>0 and A>0. If the exact gap κa exists at every rational a≥A, then it exists at every real a≥A: approximate any real a by rationals in that half-line and apply graph closedness to \((a_n,\kappa a_n)\). Any dense subset works in place of the rationals. An arithmetic progression, or a sequence tending only to infinity, is not dense and does not support this argument. Rational κ values with unrelated, unbounded thresholds likewise do not automatically cover irrational κ values.

For an asymptotic endpoint K>0, suppose \(\kappa_m\to K\), and suppose there is a **common** A such that every \(\kappa_m\) is realized with exact gap \(\kappa_m a\) at every real a≥A. For each such fixed a, relative closedness gives an exact Ka spectrum. Thus this stronger uniform-threshold premise implies endpoint attainability. The definition of \(\mathcal P(K)\) in the problem permits \(a_0(\kappa)\to\infty\) as \(\kappa\to K\); it does not supply that premise. The elementary closed family \(\mathcal G_a=(0,K-1/a]\) for a>1/K illustrates the quantifier issue without claiming to be an actual modular spectrum family.

## Research use

The direct route replaces the old inverse and exterior-positivity bottleneck with a precise integer feasibility problem. Its next substantial step is to produce all finite stages at a fixed real a, with a lower threshold independent of stage and an exact atom at b=κa. This is an infinite uniformity problem; a finite derivative jet, a fractional primal solution, or increasing a with the truncation order does not solve it.

The two-temperature estimate was independently found by the root and convex-formulation agents. [Independent review](../work/compactness-review.md) checks the full theorem, its parameter consequences, and possible failures of the limiting argument. The [finite grid criterion](../work/finite-grid.md) converts the theorem into a bounded-integer linear feasibility hierarchy with certified coefficient margins. The proof above is self-contained. External bootstrap literature motivates finite crossing approximation, but no external special-function or completion theorem is a premise of this result.
