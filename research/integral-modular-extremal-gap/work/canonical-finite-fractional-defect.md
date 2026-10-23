# Canonical spectrum with a finite fractional defect

Date: 2026-10-23. Status: actual positive-real canonical spectra are constructed with exactly two nonintegral multiplicities and every other multiplicity integral. No floor-or-ceiling replacement is exactly modular, even with arbitrary global coordination. Nevertheless two exact integral canonical spectra with the same gap are available on their merged support. Passing to those endpoints requires changing infinitely many already-integral tail multiplicities. No sharp gap bound changes.

The [entry](../ENTRY.md) was read in full. This construction modifies the framed integer family in [canonical source family](canonical-source-family.md) by making every moving reserve packet divisible by a fixed integer. The obstruction then follows from [finite-Jordan-part modular rigidity](integrality-transfer.md#finite-repair-obstruction). The new deductions await separate review.

## Statement

Fix a sufficiently large charge in the regime where the accepted canonical initialization and integer tail succeed. Keep the prescribed positive shifted gap $g$ and its protected scalar atom. For every integer $M\ge2$ and $r\in\{1,\ldots,M-1\}$, there are an integer reference $Q_0$, two exact integer canonical deformations $Q_+,Q_-$, and a positive-real canonical spectrum
$$
\nu=\theta Q_++(1-\theta)Q_-,
\qquad \theta=r/M,
\tag{1}
$$
whose only nonintegral multiplicities are $\theta$ and $1-\theta$ at two distinct scalar energies $x+\varepsilon,x-\varepsilon>g$.

Every floor-or-ceiling choice for $\nu$ fails exact modularity. Both $Q_+$ and $Q_-$ are supported on the support of $\nu$ and have the same exact gap, but they are not floor-or-ceiling choices. They change integral multiplicities at infinitely many tail locations.

All spectra are discrete, locally finite, uncensored, and absolutely thermally summable at every positive temperature. They share the same unit canonical vacuum, with both null factors retained. The parameter $\varepsilon$ can be arbitrarily small at fixed charge and $M$. The constants and reserve onset may depend on both; no uniform new large-charge estimate is asserted.

## Divisible packet planting

Use the planting lemma of the canonical-source-family note. On an accepted tail design cell, the moment functional has integer mass $N_I$ and reserve
$$
\Lambda_I(p)\ge\mathfrak b_I\operatorname{Var}_I p
\qquad(p\ge0).
\tag{2}
$$
Any prescribed packet of integer mass $m_I<N_I$ can be included while preserving all matched moments if $\mathfrak b_I-m_I>1/2$. The remaining functional has a positive unit-weight design. The accepted infinite construction uses those same moments, cell supports and masses, so it remains applicable.

Index the separated microcell clusters in the full-frame construction by $c$. Let $h_c$ be the local energy scale and $w_c=W_{I'_c}/n$ its required observation weight. Here $W_{I'}$ is the integral of the accepted anisotropic weight, and $n$ is the fixed number of cluster sites per microcell. Plant
$$
m_c=M\left\lceil\frac{w_c}{M c_n^2h_c^2}\right\rceil
\tag{3}
$$
coincident unit copies at the chosen interior cluster point. Since $w_c>0$, this is a positive multiple of $M$, and
$$
\frac{w_c}{c_n^2h_c^2}\le m_c
<\frac{w_c}{c_n^2h_c^2}+M.
\tag{4}
$$
Divisibility adds fewer than $M$ copies per cluster. The accepted packet estimate has a sub-Cardy ceiling term counting these clusters. Multiplying that term by fixed $M$ preserves its strict exponent margin. Moving the onset farther out makes the complete packet smaller than half the available reserve in every tail cell. The planting lemma supplies the residual integer nodes, which are kept fixed.

Plant an additional unit pilot at a scalar energy $x>g$ below the moving reserve. Its finite cost is allowed by the same lemma. Local finiteness gives a small interval around $x$ containing no other distinct frozen level. Place the reserve sufficiently far above this interval that no permitted motion enters it. Other copies at $x$, if present, are frozen. The gap atom is frozen as well.

## Group motion and the full frame

Move all $m_c$ copies of group $c$ together by $s_cu_c$, with
$$
s_c=\frac{\sqrt{w_c}}{m_c}.
\tag{5}
$$
For a physical test $f$, the derivative operator is
$$
Au(f)=\sum_cm_cs_cu_cf'(x_c,J_c)
=\sum_c\sqrt{w_c}\,u_cf'(x_c,J_c).
\tag{6}
$$
Its Gram is exactly the cluster Gram in the accepted full-frame theorem. Hence
$$
\|f\|_{\mathcal H}^2
\le K\sum_cw_c|f'(x_c,J_c)|^2,
\qquad
\sum_cw_c|f'(x_c,J_c)|^2\le U\|f\|_{\mathcal H}^2,
\tag{7}
$$
and $A$ has a right inverse $R$ of norm at most $\sqrt K$. One coordinate per group suffices.

The original inset is preserved because
$$
s_c^2=\frac{w_c}{m_c^2}
\le\frac{w_c}{m_c}\le c_n^2h_c^2.
\tag{8}
$$
Choose $c_nh_c$ inside the original one-eighth boundary inset and at most $1/8$. Then $\|u\|_2\le1$ keeps every group inside its permitted interval.

Let $L_2$ be the accepted uniform bound on second energy-derivative evaluation throughout the allowed motions, and put
$$
A_*^2=\sup_c\frac{w_c}{m_c}<\infty.
$$
The full nonlinear remainder satisfies
$$
\|N(u)\|_{\mathcal H^*}
\le\frac{L_2}{2}\sum_cm_cs_c^2u_c^2
\le\frac{L_2A_*^2}{2}\|u\|_2^2,
\tag{9}
$$
and, on a radius-$\rho$ ball,
$$
\|N(u)-N(v)\|_{\mathcal H^*}
\le L_2A_*^2\rho\|u-v\|_2.
\tag{10}
$$
The factor $m_c$ is retained in the actual second-order source. The grouped motion has not discarded its multiplicity cost.

Move the pilot from $x$ to $x+t$. Its complete physical source obeys
$$
b_t=\delta_{(x+t,0)}-\delta_{(x,0)},
\qquad
\|b_t\|_{\mathcal H^*}\le D|t|
\tag{11}
$$
on a fixed small pilot interval. The full crossing equation is $b_t+Au+N(u)=0$. For $|t|\le\varepsilon$, set $\rho=2\sqrt K D\varepsilon$. If
$$
\rho\le1,\qquad \sqrt K L_2A_*^2\rho<\frac12,
\tag{12}
$$
the map $u\mapsto-Rb_t-RN(u)$ contracts this ball into itself. It gives an exact integer canonical deformation $Q(t)$.

All physical crossing equations are solved simultaneously by the accepted complete source-space right inverse. The vacuum is unchanged because the correction is homogeneous. The protected atom and insets preserve the gap and uncensored support. Bounded energy motions preserve local finiteness and every thermal sum. The linear source series converges by the upper frame bound and Cauchy–Schwarz, while (9) controls the nonlinear series.

Take $Q_\pm=Q(\pm\varepsilon)$ with sufficiently small positive $\varepsilon$. Their two pilot locations are isolated from all other contributions.

## Exactly two fractional coefficients

In (1), each frozen contribution remains integral. A moving group of multiplicity $m_c=Mk_c$ contributes
$$
\theta m_c=rk_c,\qquad
(1-\theta)m_c=(M-r)k_c
\tag{13}
$$
at its two branch locations, both integers. Any coincidences add integers. Only the unit pilot has fractional branch weights. Therefore there is a positive integer counting measure $\nu_{\mathbb Z}$ such that
$$
\boxed{\nu=\nu_{\mathbb Z}
+\theta\delta_{(x+\varepsilon,0)}
+(1-\theta)\delta_{(x-\varepsilon,0)}.}
\tag{14}
$$
The entire measure is exactly canonical by convexity and the common unit vacuum. The background $\nu_{\mathbb Z}$ alone is not asserted modular.

The total nearest-integer fractional distance is
$$
\sum_i\operatorname{dist}(d_i,\mathbb Z)
=2\min(\theta,1-\theta).
\tag{15}
$$
Choosing $r=1$ and large fixed $M$ makes this arbitrarily small. Thus the summable-minority obstruction in [correlated rounding](correlated-rounding-tail.md) has actual canonical examples, rather than only abstract coefficient data.

## No floor-or-ceiling solution

A floor-or-ceiling operation fixes every integral coefficient, so it can alter only the two pilot weights in (14). Each resulting integer measure $\widehat\nu$ differs from $\nu$ by a nonzero finite signed measure supported above $g$.

If $\widehat\nu$ had the same canonical modular vacuum, this difference would be homogeneous modular. Finite-variation rigidity would force it to vanish, contradicting the fractional pilot coefficients. Hence
$$
\boxed{\text{No floor-or-ceiling choice for }\nu\text{ is exactly modular.}}
\tag{16}
$$
There are only four possible pilot choices. No probability law, correlation or singular conditioning on those choices can change the conclusion. More generally, any operation confined to finitely many multiplicity changes fails by the same argument.

The two integer endpoints nevertheless provide successful support-preserving replacements once integral coefficients may change. Their support is contained in the merged support of $\nu$ and their exact gap remains $g$.

Those changes are necessarily global. Each nonzero homogeneous difference $Q_\pm-\nu$ has infinite positive and negative Jordan mass by the stronger rigidity lemma. The pilot has finite mass, so infinitely many integral tail weights must change in both directions. The successful operation is an integer-to-integer tail transfer, not a selection of how to round the two fractional numbers.

## Closeness and scope

At fixed charge and $M$, let $\varepsilon\downarrow0$. The contraction gives $u(\pm\varepsilon)\to0$. Every atom returns to its reference location, all shifts are uniformly bounded, and the original spectrum supplies a common thermal dominating sum. Consequently
$$
P_{Q(\pm\varepsilon)}(\tau)\longrightarrow P_{Q_0}(\tau),
\qquad
P_\nu(\tau)\longrightarrow P_{Q_0}(\tau)
\tag{17}
$$
locally uniformly on the physical upper half-plane. This is convergence of thermal transforms, not total variation of the primary measures.

For $0<\theta<1/2$, nearest-integer rounding has the nonzero complete residual
$$
\theta\bigl(K_{x-\varepsilon,0}-K_{x+\varepsilon,0}\bigr).
\tag{18}
$$
Finite-column independence makes it nonzero for every $\varepsilon>0$, although it tends to zero locally uniformly. Arbitrarily small fractional distance and thermal error therefore do not make the restricted rounding operation exact.

The canonical vacuum and large charge do not guarantee that the fractional part of an actual real spectrum belongs to its binary crossing achievement set. The present example identifies a canonical target for which it does not, strengthening the earlier missing-midpoint example that was not asserted canonical.

The available successful endpoints rely on an already constructed integer reference. For an arbitrary near-optimal real spectrum, no such reference or exact global transfer is known. The construction proves neither equality of the two asymptotic slopes nor an improved gap sequence. It shows that a universal transfer must permit changes of already-integral tail multiplicities, support motion, or a different spectrum, rather than merely round the fractional coefficients.

