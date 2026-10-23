# Inclusion of a prescribed infinite scalar packet

The established canonical integer construction can include a prescribed infinite scalar packet with any fixed exponential rate strictly below the scalar Cardy rate. It can also include a packet at the critical exponential rate when its polynomial factor is \(n^{-p}\) with \(p>5\). These are literal integer submeasures of an actual modular spectrum, with the original canonical unit vacuum and first gap retained.

The construction is direct. It uses the existing tail moment reserve to prescribe the required nodes before completing each cell's integer design. It does not require a new coefficient correction, a second physical Hilbert norm, or the two-grid rounding mechanism. The critical power \(5\) is a sufficient exponent from the accepted polynomial variation estimate, not a proposed sharp threshold.

The [entry](../ENTRY.md) was reread in full. The accepted construction and density estimates are those of [quantitative lower bound](quantitative-lower.md), with the successful initialization supplied by [shaped inverse](shaped-inverse.md). The prescribed-node step is the exact packet lemma in [canonical source family](canonical-source-family.md). The new deduction retains the scalar row's stronger density and applies that lemma to an entire locally finite infinite packet. No helper or independent audit was used.

## Packet and statement

Fix \(0<\kappa\le0.142351\), a constant \(x_0\ge0\), a real exponent \(p\), and \(A_a>0\). For an integer onset \(R_a\), define

$$
P_a=\sum_{n\ge R_a}
\left\lceil A_a n^{-p}e^{q\sqrt{an}}\right\rceil
\delta_{(n+x_0,0)}.
\tag{1}
$$

Its distinct support is locally finite. At each fixed charge it has finite thermal mass at every positive temperature, since its logarithmic multiplicity is \(O_a(\sqrt n+\log n)\). The ceiling losses also have this property.

**Subcritical inclusion.** Suppose \(0<q<4\pi\), \(p\in\mathbb R\), and \(\log^+A_a=o(a)\). Fix any \(K>\kappa\), and take

$$
R_a=\lceil Ka\rceil+2.
\tag{2}
$$

For every sufficiently large \(a\), an actual positive integer modular spectrum \(Q_a\) exists with unit canonical vacuum, first shifted energy \(\kappa a\), and \(P_a\le Q_a\) as a literal measure.

**Critical inclusion.** The same conclusion holds at \(q=4\pi\) if \(p>5\) and \(A_a=A>0\) is fixed. More generally it is enough that

$$
A_a=o(a^{p-5}).
\tag{3}
$$

At a fixed sufficiently large charge for which the canonical initialization is available, either conclusion also holds with arbitrary finite \(A>0\) after taking the integer onset sufficiently late. In the subcritical statement \(q\sqrt a\) is the exponent coefficient at that fixed charge. The sufficient onset in (2) is uniform in the large-charge family under its displayed amplitude conditions.

## Scalar reserve with exact null factors

The accepted current density in every unprocessed row obeys the invariant

$$
|\rho_{a,J}(E)-\rho^{(1)}_{a,J}(E)|
\le\epsilon(a+E+1)^{-10}
e^{2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})}.
\tag{4}
$$

The density is relative to \(d\omega_J=dE/\sqrt{E^2-J^2}\). In the scalar row,

$$
\rho^{(1)}_{a,0}(E)=2D_a(E)^2,\qquad
D_a(E)=\cosh(2\pi\sqrt{aE})
-\cosh(2\pi\sqrt{(a-2)E}).
\tag{5}
$$

Assume \(a\ge100\) and \(E\ge Ka\). Set \(x=2\pi\sqrt{aE}\), \(y=2\pi\sqrt{(a-2)E}\). The exact identity

$$
D_a(E)=\frac{e^x}{2}
(1-e^{-(x-y)})(1-e^{-(x+y)}),
\qquad
x-y=\frac{4\pi\sqrt E}{\sqrt a+\sqrt{a-2}}
\ge2\pi\sqrt K
\tag{6}
$$

shows that \(\rho^{(1)}_{a,0}(E)\ge c_K e^{4\pi\sqrt{aE}}\), for a fixed \(c_K>0\). Both vacuum null factors have been retained. Equation (4) then gives

$$
\rho_{a,0}(E)\ge\tfrac12c_K e^{4\pi\sqrt{aE}}
\qquad(E\ge Ka)
\tag{7}
$$

at all sufficiently large charges, uniformly throughout the recursion. At fixed charge the same bound holds after increasing the starting energy. This scalar positivity is stronger than the all-spin bound near a spin opening; there is no scalar opening in the energy range under consideration.

Let an accepted scalar design cell have energy interval \([L,V]\), with \(L\ge Ka\) and \(1/2\le V-L\le1\). Its moment coordinate is \(u=\sqrt E\), on an interval \(X\) of length \(d\asymp L^{-1/2}\). Since \(d\omega_0=2du/u\), (7) implies

$$
\frac{d\mu^u}{du}
\ge c_K L^{-1/2}e^{4\pi\sqrt{aL}}.
\tag{8}
$$

The accepted design degree is \(k=\lceil C_{m deg}(a+L)\rceil\), with \(C_{m deg}\) fixed before taking the charge limit. Its polynomial variation estimate is

$$
\int_X f(u)du\ge
\frac{c d}{(k+1)^4}\operatorname{Var}_X f
\quad\text{for every polynomial }f\ge0\text{ on }X
\text{ of degree at most }k.
\tag{9}
$$

Consequently the actual cell moment functional has reserve

$$
\boxed{
\Lambda_I(f)\ge\mathfrak b_I\operatorname{Var}_X f,
\qquad
\mathfrak b_I\ge
\frac{c_K}{L(a+L+1)^4}
e^{4\pi\sqrt{aL}}.
}
\tag{10}
$$

All constants here are independent of large \(a\), the later cell, and the recursion stage, once \(K\) and the accepted construction parameters are fixed. The cell mass itself is bounded below by \(c_K L^{-1}e^{4\pi\sqrt{aL}}\). The loss \((a+L)^4\) in (10) comes only from the accepted variation inequality, with no use of the weaker all-spin edge estimate.

## Paying for every prescribed node

A cell of energy length at most one contains at most two of the locations \(n+x_0\). Once its left endpoint is sufficiently large compared with fixed \(x_0\), each such \(n\) is comparable with \(L\), and \(n\le L+1\) because \(x_0\ge0\). Thus its prescribed packet mass \(m_I\) satisfies

$$
m_I\le C_{p,x_0}A_a L^{-p}
e^{q\sqrt{a(L+1)}}+2.
\tag{11}
$$

The final constant includes all ceiling losses. Combining (10) and (11), and using \(L\ge Ka\), yields

$$
\frac{m_I}{\mathfrak b_I}
\le C_{K,p,x_0}A_a L^{5-p}
e^{-(4\pi-q)\sqrt{aL}}
+C_K L(a+L+1)^4e^{-4\pi\sqrt{aL}}.
\tag{12}
$$

The bounded factor \(e^{q\sqrt a(\sqrt{L+1}-\sqrt L)}\le e^{q/(2\sqrt K)}\) is included in the constant. For \(q<4\pi\), the first term tends to zero uniformly over \(L\ge Ka\), under \(\log^+A_a=o(a)\), for every fixed \(p\). At \(q=4\pi\), it tends uniformly to zero under (3). The second term tends uniformly to zero in both cases. Comparing with the cell mass instead of its smaller reserve gives the same conclusion, with a weaker polynomial cost.

For every sufficiently large charge, therefore,

$$
m_I<\tfrac12\mathfrak b_I,
\qquad m_I<\tfrac12 M_I,
\tag{13}
$$

in every scalar cell meeting the prescribed packet, where \(M_I\) is its integer total mass. In particular \(\mathfrak b_I-m_I>1/2\). Subtract the prescribed integer packet from the cell functional and apply the exact packet lemma to the residual. It has integer mass \(M_I-m_I\), satisfies the accepted positive polynomial criterion, and admits an interior unit-node representation. Adding the prescribed copies back produces exactly \(M_I\) unit atoms with all original moments unchanged.

The same comparison at fixed \(a\), as \(L\to\infty\), proves the late-onset form of the theorem. The strict exponential slack controls every polynomial for \(q<4\pi\); at criticality the ratio is \(O(A L^{5-p})\), which tends to zero for \(p>5\).

## Endpoint and infinite limit

Prescribed nodes must lie strictly inside their cell. This can be arranged within the existing integer-mass endpoint rule. In the scalar row, the current density is positive on the candidate endpoint interval \([L+1/2,L+1]\), and its integral there grows exponentially at late energy by (7). The cumulative mass is continuous and strictly increasing there, crossing exponentially many integers. Each integer gives a distinct admissible endpoint. At most finitely many, in fact at most two, of those endpoints coincide with the unit-spaced prescribed locations. Choose any of the other integer-mass endpoints.

The initial scalar front \(g=\kappa a\) lies below the packet onset. Every subsequent scalar endpoint can avoid the prescribed locations, so every prescribed node belongs to the strict interior of exactly one processed cell. The offset \(+2\) in (2) ensures that even the first cell containing a prescribed point has left endpoint at least \(Ka\). Other spin rows use the original endpoint rule without change.

The tail recursion processes every bounded energy region after finitely many steps. Each prescribed node is therefore installed at a finite stage and is protected by every later repair. The cell's total mass, moments, and support interval are precisely those used in the accepted repair estimate. Its bound does not depend on how that integer mass was split between prescribed and residual nodes. The same complete correction, including the scalar anchor and threshold cancellation, hence closes the original invariant and converges to a fully modular spectrum.

Every resulting coefficient is a nonnegative integer, and each desired coefficient in (1) is present at its exact location as a submeasure. The original first level at \(\kappa a\) remains untouched, while all prescribed nodes lie strictly above it. Local finiteness follows from finite cell mass and finitely many processed cells in a bounded energy region. All-temperature convergence follows from the unchanged original cell masses and bounded cell lengths. The unchanged canonical initialization and the exact full tail repairs preserve the complete unit vacuum and both modular transformations; integer spins give \(T\) invariance as usual.

## Scope of the critical result

This proves actual inclusion for every strictly subcritical exponential rate, and a partial inclusion result at the critical rate. The companion [fixed-spin capacity theorem](fixed-spin-packet-capacity.md) requires \(p\ge1\) at criticality, and \(A\le1/2\) when \(p=1\). The present construction does not reach all those remaining powers. The exponent \(p>5\) records a specific sufficient budget in the current moment design; it is not a nonexistence boundary.

The result is also an inclusion theorem for a specially constructed spectrum, not a procedure that installs the packet in an independently supplied spectrum. It keeps the established first gap and supplies no larger asymptotic gap. The two-grid mechanism remains useful for finite source surgery where selected old copies must be changed while other prefix data are preserved; it is unnecessary for the direct positive infinite packet here.

Validation consisted of the exact scalar null-factor lower bound, the accepted variation inequality, the uniform count-to-reserve comparison, endpoint availability, and document checks. No numerical experiment or separate audit was performed.
