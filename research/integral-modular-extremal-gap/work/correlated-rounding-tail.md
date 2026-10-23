# Correlated rounding and tail dependence

Date: 2026-10-23. Status: exact multiplicity rounding requires global tail dependence. Any unbiased floor-or-ceiling law supported on exactly modular outcomes determines every finite block from its arbitrarily remote complement. Its dependence on the tail cannot decay when any input multiplicity is fractional. Summable total minority probability rules out every unbiased correlated law. The full binary crossing achievement set is never convex; under an additional support-count thermal bound, two physical observations exhibit an explicit missing midpoint. These statements do not rule out a specially coordinated rounding of the actual canonical target and do not change the physical gap bracket.

The [entry](../ENTRY.md) was read in full. This note develops the globally dependent opening left by [independent rounding rigidity](independent-rounding-rigidity.md). It uses the [finite-Jordan-part modular rigidity lemma](integrality-transfer.md#finite-repair-obstruction), rather than a density reserve or a finite-dimensional approximation to the crossing equations. The finite-family [dependent purification theorem](dependent-cell-purification.md) does not claim the all-order multiplicity rounding considered here. New deductions await separate review.

## Fixed support and unbiased law

Fix $a>0$ and $g>0$. Let the actual positive-real canonical modular input be

$$
\mu=\sum_{i\ge1}d_i\delta_{(E_i,J_i)},
\qquad E_i\ge\max(g,|J_i|),\quad J_i\in\mathbb Z,
\tag{1}
$$

with distinct weight pairs, local finiteness, and $\sum_i d_i e^{-tE_i}<\infty$ for every $t>0$. Write $d_i=n_i+\delta_i$, with $n_i\in\mathbb Z_{\ge0}$ and $0\le\delta_i<1$. Coordinates with $\delta_i=0$ are fixed and may be omitted from the random index set.

Let $Q$ be any probability law on binary configurations $X=(X_i)$ satisfying

$$
Q(X_i=1)=\delta_i.
\tag{2}
$$

There is no independence assumption. Its rounded primary measure is

$$
\mu_X=\sum_i(n_i+X_i)\delta_{(E_i,J_i)}.
\tag{3}
$$

Marginal unbiasedness alone gives

$$
\mathbb E_Q\int e^{-tE}\,d\mu_X
=\sum_i d_i e^{-tE_i}<\infty.
\tag{4}
$$

Consequently all-temperature thermal summability holds on one probability-one event, by first taking positive rational $t$ and then using monotonicity. Local finiteness and the support bound hold automatically. Thus correlations are needed for crossing, not for these elementary admissibility properties.

Use the full physical crossing column

$$
K_i(\tau)=\sqrt y\,e^{-2\pi E_i y+2\pi iJ_i x}
-\sqrt{y_S}\,e^{-2\pi E_i y_S+2\pi iJ_i x_S},
\qquad -1/\tau=x_S+iy_S,
\tag{5}
$$

and the complete vacuum quartet

$$
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0}.
\tag{6}
$$

The exact event $\mathcal A$ is the set of thermally summable configurations satisfying

$$
C_a+\sum_i(n_i+X_i)K_i=0.
\tag{7}
$$

It is measurable: impose the equalities on a countable dense set of physical points and use continuity. All sums converge uniformly on compact subsets on the thermal event. The mean equation follows from the exact modularity of (1), but that equation alone gives no pathwise cancellation.

## A finite block is determined by its complement

Two different configurations in $\mathcal A$ cannot differ at finitely many indices. Their difference would be a nonzero finite signed primary measure whose reduced transform is homogeneous modular, contradicting finite-variation rigidity.

This uniqueness has an explicit observation form. For any finite set $F=\{i_1,\ldots,i_m\}$, the columns $(K_i)_{i\in F}$ are linearly independent over $\mathbb R$. Otherwise their finite signed linear combination would give the same forbidden homogeneous measure. Hence one can choose $m$ real physical evaluation coordinates $\ell_1,\ldots,\ell_m$ such that

$$
M_F=\bigl(\ell_r[K_{i_s}]\bigr)_{r,s=1}^m
\tag{8}
$$

is invertible. A coordinate is the real or imaginary part, or a real phase of an evaluation, at a point in the upper half-plane. The rows can be selected successively from any dense physical sample set.

On $\mathcal A$ the finite string is recovered by

$$
X_F=-M_F^{-1}
\left(\ell_r\left[C_a+\sum_i n_iK_i+
\sum_{i\notin F}X_iK_i\right]\right)_{r=1}^m.
\tag{9}
$$

The complete vacuum, integer baseline, and entire outside spectrum remain in this formula. Its right side is measurable with respect to the outside coordinates because the series converges almost surely. No unobserved tail has been set to zero.

## Persistent information at arbitrary distance

Suppose now that $Q(\mathcal A)=1$. Enumerate the variable coordinates and let $\mathscr F_N=\sigma(X_i:i>N)$, completed under $Q$. For every fixed $i$ and every $N\ge i$, apply (9) to the prefix $F=\{1,\ldots,N\}$. It follows that $X_i$ is $\mathscr F_N$-measurable modulo null sets. Thus every coordinate is measurable from the completed tail field

$$
\mathscr T=\bigcap_{N\ge1}\mathscr F_N.
\tag{10}
$$

Equivalently, reverse martingale convergence identifies $X_i$ with its conditional expectation on the usual tail field, up to completion. Since all coordinates generate the whole configuration, its full information is already contained in its tail.

**Tail theorem.** A law supported on exact modular floor-or-ceiling roundings and having trivial tail field is deterministic. In particular, it cannot be unbiased for a nonintegral input.

Indeed, a binary variable measurable with respect to a trivial field is constant almost surely. Equation (2) then forces every $\delta_i$ to be zero or one. The variable coordinates were precisely those with $0<\delta_i<1$, so any such coordinate contradicts triviality.

There is a quantitative version that does not assume stationarity. For $N\ge i$, define the dependence coefficient between bit $i$ and its remote tail by

$$
\alpha_i(N)=\sup_{A\in\sigma(X_i),\ B\in\mathscr F_N}
|Q(A\cap B)-Q(A)Q(B)|.
\tag{11}
$$

The event $A=\{X_i=1\}$ has a representative in $\mathscr F_N$. Choosing that representative as $B$ gives

$$
\boxed{\alpha_i(N)\ge\delta_i(1-\delta_i)
\qquad(N\ge i).}
\tag{12}
$$

Likewise its conditional entropy is zero and its mutual information with every remote tail is

$$
H_Q(X_i\mid\mathscr F_N)=0,
\qquad
I_Q(X_i;\mathscr F_N)
=-\delta_i\log\delta_i-(1-\delta_i)\log(1-\delta_i).
\tag{13}
$$

Every finite block has the analogous identity $I_Q(X_F;\mathscr F_N)=H_Q(X_F)$ once $N\ge\max F$. Internal correlations can make this block entropy small, so the formula is not an extensive entropy lower bound without additional hypotheses.

Consequently a correlated rounding scheme whose fixed-prefix dependence on the remote tail tends to zero cannot be almost surely exact for a nonintegral input. Finite-range dependence is one example: sufficiently distant coordinates are then independent of a fixed finite prefix, contradicting (12). The obstruction concerns actual dependence of the full law, not just a covariance of selected low-order physical moments.

This theorem assumes $Q(\mathcal A)=1$. It does not assert that every tail-trivial correlated law assigns probability zero to $\mathcal A$; an individual exact configuration could be an atom of such a law. The stronger zero-probability statement for independent unbiased rounding uses additional product structure, as in the preceding note.

## Summable minority cost and deterministic restrictions

For every variable coordinate set

$$
r_i=\min(\delta_i,1-\delta_i),
$$

and choose its more probable floor-or-ceiling value as the common value, resolving a tie in either fixed way. Under any law satisfying (2), the expected total number of choices different from the common value is $\sum_i r_i$. If this sum is finite, only finitely many such choices occur almost surely; independence is unnecessary. The resulting signed difference from the input has

$$
\|\mu_X-\mu\|_{\mathrm{TV}}
\le\sum_i r_i+\#\{\text{choices different from the common value}\}<\infty.
\tag{14}
$$

Finite-variation rigidity then gives

$$
\boxed{\sum_i r_i<\infty\quad\Longrightarrow\quad
Q(\mathcal A)=0}
\tag{15}
$$

for every unbiased correlated law when the input is nonintegral. This strengthens the summable case of independent rounding to arbitrary dependence.

There is also a deterministic necessary condition. For any thermally summable exact rounding different from the input, the homogeneous signed measure $\mu_X-\mu$ must have infinite positive and negative total mass. Its Jordan masses are exactly

$$
\boxed{
\sum_{i:X_i=1}(1-\delta_i)=\infty,
\qquad
\sum_{i:X_i=0}\delta_i=\infty.
}
\tag{16}
$$

These follow from the stronger rigidity lemma that either finite Jordan part forces a positive-gap homogeneous modular measure to vanish. Thus no deterministic floor-or-ceiling rounding is exact if $\sum_i\delta_i<\infty$, or if $\sum_i(1-\delta_i)<\infty$ over the variable coordinates. In particular, finitely many fractional multiplicities cannot be fixed by floor-or-ceiling changes confined to those multiplicities. These are restrictions on this prescribed rounding operation, not on all possible integer spectra at the same charge.

## Binary achievement set

The convexity idea behind a Lyapunov or scalar tail-dominance argument encounters a separate obstruction. For a fixed set of distinct allowed primaries, define the thermally admissible binary achievement set

$$
\mathcal S=\left\{\sum_iX_iK_i:
X_i\in\{0,1\},\quad\sum_iX_ie^{-tE_i}<\infty\text{ for all }t>0\right\}.
\tag{17}
$$

Both $0$ and each individual $K_i$ belong to $\mathcal S$. But for every $0<t<1$,

$$
\boxed{tK_i\notin\mathcal S.}
\tag{18}
$$

If $tK_i=\sum_jX_jK_j$, the signed measure $\sum_jX_j\delta_{(E_j,J_j)}-t\delta_{(E_i,J_i)}$ would be homogeneous modular, with finite negative Jordan part. Rigidity would make it zero, which is impossible for a fractional coefficient at a distinct support point. Thus the complete binary crossing achievement set is never convex, regardless of how many tail columns are available.

Equation (18) uses only thermal summability of the particular proposed binary sum. It does not require uniform summability of every binary choice. It rules out a universal convexification theorem that would turn every fractional coefficient vector into a binary one. It does not say that the actual canonical fractional target $\sum_i\delta_iK_i$ is missing from $\mathcal S$; that target generally has infinitely many nonzero fractional coefficients of both rounding signs.

### A gap seen by two physical observations

A stronger explicit separation is available under the additional hypothesis

$$
\sum_i e^{-tE_i}<\infty\qquad(t>0).
\tag{19}
$$

This is thermal summability of the distinct support counted with unit weight. It follows, for example, from a positive uniform lower bound on the input multiplicities. It is not implied by the weighted summability of an arbitrary real input whose positive multiplicities may approach zero.

Under (19), every binary choice is thermally summable, the series converges uniformly on compact physical sets uniformly in those choices, and $\mathcal S$ is a compact continuous image of the binary product space. The analogous fractional image is its closed convex hull.

Fix one index $i$ and choose a real physical evaluation $G$ such that

$$
a_i=G(K_i)>0.
$$

A generic second phased physical evaluation $L$ gives

$$
F=L-\frac{L(K_i)}{a_i}G,
\qquad F(K_i)=0,\quad F(K_j)\ne0\quad(j\ne i).
\tag{20}
$$

Here is a direct existence argument. For each $j\ne i$, the forbidden equality is $L(K_j-G(K_j)K_i/a_i)=0$. The function in parentheses is nonzero by finite-column independence. Writing $L(H)=\operatorname{Re}(e^{i\theta}H(\tau))$, its zero set has empty interior in any open physical $(\tau,\theta)$ parameter box by real analyticity. A countable union of these closed zero sets cannot cover the box. Thus a choice avoiding all of them exists. This argument supplies no favorable quantitative conditioning bound.

Put

$$
b_j=\mathbf1_{F(K_j)>0}\quad(j\ne i),\qquad
z=\sum_{j\ne i}b_jK_j,
\qquad m=z+\frac12K_i.
\tag{21}
$$

The two endpoints $z,z+K_i$ lie in $\mathcal S$. For any binary sum $S=\sum_jX_jK_j$,

$$
F(m-S)=\sum_{j\ne i}|F(K_j)|\,|X_j-b_j|\ge0.
\tag{22}
$$

Equality fixes every bit except $i$, so the exposed maximal face of $\mathcal S$ consists exactly of those two endpoints. Its midpoint $m$ is missing.

The missing midpoint has a finite-observation margin. Choose a finite set $I_0\ni i$, containing another index if necessary, so that

$$
T_G=\sum_{j\notin I_0}|G(K_j)|<\frac{a_i}{2},
\qquad
\eta=\min_{j\in I_0\setminus\{i\}}|F(K_j)|>0.
\tag{23}
$$

If the first deficit in (22) is less than $\eta$, every bit in $I_0\setminus\{i\}$ agrees with $b_j$. The remaining discrepancy in $G$ is the half-column term, of absolute value $a_i/2$, plus a tail bounded by $T_G$. Therefore every $S\in\mathcal S$ satisfies

$$
\boxed{|F(S-m)|\ge\eta
\quad\text{or}\quad
|G(S-m)|\ge\frac{a_i}{2}-T_G.}
\tag{24}
$$

Only two real physical observations are used; $F$ is a linear combination of $L$ and $G$. All tail terms have been retained in $T_G$. The constants depend on the actual support and the chosen observations, and no charge-uniform lower bound is asserted. For a single-column support the same conclusion follows from $G$ alone.

The target $m$ is an explicit fractional crossing vector. It is not asserted to be the crossing target of a canonical modular spectrum with one vacuum. The result shows why arbitrary finite-dimensional convex range or tail-mass arguments cannot establish a universal support-preserving rounding theorem. A constructive argument must use the special canonical target, rather than only its membership in the convexified range.

## Constructive implication

Global correlation remains possible in principle. For example, choosing between already available integral modular spectra with one common random variable produces an unbiased exactly modular ensemble for their mixture. Such a mixture need not be a floor-or-ceiling coupling on its merged support, and it supplies no construction beyond those existing endpoints. Its persistent tail information is consistent with the theorem.

The new restrictions concern what a genuine support-preserving construction would need. A nonintegral input cannot be handled by a universally convex binary achievement set, by a law with summable total minority probability, or by an almost-sure exact law whose dependence on remote tails vanishes. Any successful law of the stated kind must coordinate infinitely many upward and downward changes and carry its finite choices in every remote tail. A deterministic solution can meet this requirement, so the theorem does not prove nonexistence.

The remaining question is membership of the actual canonical target in the nonconvex achievement set, or a construction that moves the spectral support and leaves this binary problem. The established finite integer designs, low-order covariance control, and large multiplicities do not decide that membership. No equality of $\gamma_{\mathbb Z}$ and $\gamma_{\mathbb R}$, improved lower sequence, or new upper bound follows here.
