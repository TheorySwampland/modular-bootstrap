# Quantitative value reserve and band evacuation cost

A specially prepared canonical integer spectrum has an exponentially strong all-level value reserve beginning at energy \(0.15a\). At every sufficiently large charge, it permits any positive finite packet of total multiplicity at most \(e^{1.3a}\) to be planted by bounded relative changes of the old tail coefficients. Its locations may lie anywhere in the physical cone, including arbitrarily far below the original first level. This coefficient step retains the canonical unit vacuum and full modularity, but its changed tail coefficients are real. The subsequent [two-grid construction](two-grid-integer-surgery.md) rounds only the distinct changed locations and uses a separately paid derivative reserve to obtain an integer final spectrum with the same packet budget.

The same estimate does not pay for evacuating the entire old band below \(0.15a\). There are exponentially more units in that band. More substantially, preserving each row's count while moving all its low atoms upward leaves a one-sign thermal defect. In the weight range relevant to the derivative-frame correction, its physical Hilbert dual norm is exponentially large. This is an obstruction to that uniform small-ball argument, not an impossibility theorem for raising the gap or integerizing a real spectrum.

The [entry](../ENTRY.md) was reread in full. The construction uses the established initialization, the charge-uniform estimates (9)–(10) in [quantitative lower](quantitative-lower.md), the exact packet lemma in [canonical source family](canonical-source-family.md), and the physical analytic and exterior observation estimates in [source frame](source-frame.md). The value interpolation and fixed-charge actual-support construction are recorded in [actual support planting norm](actual-support-planting-norm.md); the exact relative-coefficient criterion is in [gap-loss integer reserve](gap-loss-integer-reserve.md). No helper was started for this batch.

## Charge-uniform packet budget

Fix \(0<\kappa\le0.142351\), and use its successful canonical initialization at first shifted energy \(g=\kappa a\). Let \(\beta>\kappa\), \(B=\beta a\), \(0<\theta<2\), \(u>0\), and write

$$
\begin{aligned}
S_J(E)&=\sqrt{E+J}+\sqrt{E-J},\\
W_J(E)&=(1+E)^s e^{2\pi\theta\sqrt a S_J(E)},\qquad s>6,\\
\|F\|_{\mathcal H_{a,\theta}}^2
&=\sum_J\int_{|J|}^\infty W_J(E)|F'(E,J)|^2dE,\\
k(\beta,\theta)&=4\pi\sqrt\beta
\left(\sqrt{4\beta+\theta^2}-\theta\right).
\end{aligned}
\tag{1}
$$

All finite real physical crossing evaluations and jets are included in \(F\). The parameter \(\theta<2\) is permitted here: value sampling is being paid for, rather than a derivative movement frame. The physical norm and analytic estimates themselves allow every fixed positive \(\theta\).

For each accepted original tail cell \(I_0\) at left energy \(L\ge\kappa a\), retain its row-dependent minimum action in the proof of quantitative lower (9)–(10). It gives

$$
\mathfrak b_{I_0}\ge
c(a+L+2)^{-d}
\exp\!\left[2\pi\sqrt a\inf_{E\in I_0}S_J(E)\right]
\tag{2}
$$

for fixed finite \(c,d>0\), uniformly in large \(a\), in the row, and in the cell. The moment degree is \(\lceil A(a+L)\rceil\), with \(A\) fixed before the final charge limit. The same exponential lower rate holds for the integer cell mass. This follows by taking \(p=1\) in the reference estimate and its weighted polynomial argument. All remaining losses are powers of \(a+L\). Unlike a general fixed-background tail theorem, this established canonical initialization therefore has the required uniform onset.

Fit every complete design cell starting above \(B\) to microcells of lengths comparable to \(h_I=e^{-u\sqrt{aL_I}}\). Choose \(N+1\) interior Chebyshev–Gauss value nodes per microcell, with fixed \(N\). Write \(W_I=\int_IW_J(E)dE\) and \(A_N=4(N+1)^3\). Plant at each such node the literal integer multiplicity

$$
m_I=\left\lceil e^{ra}A_N\frac{\sqrt{W_I}}{h_I}\right\rceil.
\tag{3}
$$

The total count in one original cell is bounded by a fixed polynomial in \(a+L,N\), times

$$
\exp\!\left[
ra+\pi\theta\sqrt a\sup_{I_0}S_J
+\frac32u\sqrt{aL}\right]
+\exp[u\sqrt{aL}].
\tag{4}
$$

The first term comes from \(O(h^{-1})\) microcells, \(N+1\) nodes per cell, and \(\sqrt{W_I}/h_I\asymp\sqrt{W_J(L)}h_I^{-1/2}\). The second term includes every ceiling loss. Since \(S_J(L)\ge\sqrt{2L}\) and the oscillation of \(S_J\) on a bounded cell is \(O(1)\), the action oscillation costs only \(e^{O(\sqrt a)}\). Thus (3) is below half the available reserve in every cell at \(L\ge B\), for all sufficiently large \(a\), whenever

$$
0<r<r_{\max}:=
\left[\pi\sqrt2(2-\theta)-\frac32u\right]\sqrt\beta,
\qquad u<2\pi\sqrt2.
\tag{5}
$$

The same comparison makes the packet smaller than the cell mass. Uniformity at arbitrarily large \(L\) follows because the strict \(\sqrt{aL}\) margin dominates all logarithmic factors, with its smallest charge-scale value at \(L=B\). The packet lemma leaves all matched moments and the total cell mass unchanged. Therefore the original full canonical recursion, thermal convergence, and every protected earlier atom remain valid. Denote the resulting integer spectrum by \(Q_a\), and the literal selected value packet (3) by \(V_a\). It is a submeasure of \(Q_a|_{E\ge B}\); no other tail atoms are needed in its value estimate.

## All-level domination and finite planting

The complete shaped exterior observation estimate yields \(K_a\le\exp[(k(\beta,\theta)+o(1))a]\). To account for complete-cell boundaries, the union of sampled cells contains every energy above \(B+C_0\). Apply the shaped estimate at \((\beta+\epsilon)a\), with fixed \(\epsilon>0\), then use continuity of \(k\) and let \(\epsilon\downarrow0\) in the limiting exponent. The grid and spectrum do not depend on this auxiliary \(\epsilon\).

The value interpolation proof gives a derivative error whose squared weighted sum has exponent at most \(-(2Nu-4\pi\theta)\sqrt\beta\,a+o(a)\). The analytic radius can be any fixed fraction of \(\theta^2a/4\); its constants and fixed-order interpolation losses are subexponential. Choose the fixed integer \(N\) so that

$$
(2Nu-4\pi\theta)\sqrt\beta>k(\beta,\theta).
\tag{6}
$$

This absorbs the remainder uniformly over the full physical space. The scaling \(e^{ra}\) in (3) then gives

$$
\boxed{
\|F\|_{\mathcal H_{a,\theta}}
\le \exp\!\left[
\left(\frac{k(\beta,\theta)}2-r+o(1)\right)a
\right]V_a(|F|).
}
\tag{7}
$$

Every quantity on the right is evaluated on actual integer nodes and their actual multiplicities. No jet order appears in the constant. Both the complete direct anchor and the scalar threshold cancellation are inherited from the shaped observation theorem.

For any finite signed physical packet \(P\) of total variation \(M\), rowwise integration of \(F'\) gives

$$
\begin{aligned}
|P(F)|&\le\frac{M}{2\pi\theta\sqrt a}
\|F\|_{\mathcal H_{a,\theta}},\\
\Lambda_{V_a}(P)&\le
\frac{M}{2\pi\theta\sqrt a}
\exp\!\left[
\left(\frac{k(\beta,\theta)}2-r+o(1)\right)a
\right].
\end{aligned}
\tag{8}
$$

The first inequality is uniform over the entire positive physical cone: use \(S_J(E)\ge\sqrt{2E}\) and
\(\int_0^\infty e^{-2\pi\theta\sqrt{2aE}}dE=(4\pi^2\theta^2a)^{-1}\).

One explicit choice is

$$
\beta=0.15,\qquad\theta=0.5,\qquad
u=0.1,\qquad r=2.4,\qquad N=100.
\tag{9}
$$

Here \(r_{\max}>2.52\), condition (6) has strict slack, and \(k/2-r<-1.37\). Consequently every positive finite packet of mass \(M\le e^{1.3a}\) has \(\Lambda_{V_a}(P)<1\) for all sufficiently large \(a\). Hahn–Banach produces \(u_a\) only on the literal value grid with \(\|u_a\|_\infty<1\), and

$$
\widetilde Q_a=Q_a+P+u_aV_a
\tag{10}
$$

is positive, discrete, thermally convergent, and exactly modular with the original unit vacuum. Locations may depend on \(a\) without a lower bound proportional to \(a\). The bound also includes the permitted scalar threshold \((0,0)\): its physical evaluation is continuous because \(F(0,0)=-\int_0^\infty F'(E,0)dE\) and the same weighted integral is finite. Inserting that primary gives shifted gap zero, or physical primary dimension \(\Delta=a\); the vacuum remains at shifted energy \(-a\).

The norm estimate also allows removal of a finite subpacket below \(B\), provided its negative part is literally present in \(Q_a\) and the same mass budget holds: reverse the source sign, and the compensating relative change still occurs only in \(V_a\). More generally one can combine such removals and insertions within the total variation budget. This supplies the real-coefficient stage of the two-grid integer surgery. It does not transfer an arbitrary independently supplied higher-gap real spectrum.

## The actual low-band count

Fix \(\kappa<\lambda\le\beta\), and let \(P_a=Q_a|_{\{g\le E<\lambda a\}}\). The scalar tail cells just below \(\lambda a\) have the exact mass exponent

$$
M_{\mathrm{cell}}=
\exp[4\pi\sqrt\lambda\,a+o(a)].
\tag{11}
$$

For a lower bound, take a complete scalar cell inside \([\lambda a-3,\lambda a-1]\), which exists because cell lengths lie between \(1/2\) and one. The reference and invariant estimates bound its mass below by the right side of (11) times a power of \(a^{-1}\). The reference upper bound gives the matching exponential upper rate. Its integer replacement preserves that mass exactly. Thus the low band contains at least this many literal units, independently of the locations chosen in its moment design.

At \(\lambda=0.15\), the exponent is greater than \(4.86\), so the universal mass bound from (8) does not pay for the whole band. This is a limitation of that bound, rather than a proof that its actual planting norm exceeds one.

## One-sign evacuation defect

Consider a finite replacement \(R_a\) that preserves the total count of \(P_a\) in every spin row and moves all those counts to physical energies at least \(\lambda a\). It may use arbitrary new locations and integer multiplicities. Put \(D_a=R_a-P_a\). Its total mass in every row is zero. No other compensating tail change is included in \(D_a\).

For each fixed \(Y>1\), the full thermal crossing test

$$
h_Y(E)=e^{-2\pi E/Y}-Ye^{-2\pi YE}
\tag{12}
$$

is positive and decreasing throughout the relevant support at large charge. Every upward move has the same sign. The scalar cell used in (11) therefore implies

$$
\begin{aligned}
-D_a(h_Y)
&\ge M_{\mathrm{cell}}
\bigl[h_Y(\lambda a-1)-h_Y(\lambda a)\bigr]\\
&\ge\exp\!\left[
\left(4\pi\sqrt\lambda-\frac{2\pi\lambda}{Y}+o(1)\right)a
\right].
\end{aligned}
\tag{13}
$$

All other rows contribute with the same sign. The colder term has been retained and is exponentially smaller for this fixed \(Y>1\). Both the original and replacement packet are finite; no interchange with an infinite proposed reserve occurs.

The physical norm of this test has the exact exponential rate

$$
\|h_Y\|_{\mathcal H_{a,\theta}}
=\exp\!\left[
\left(\frac{\pi\theta^2Y}{2}+o(1)\right)a
\right].
\tag{14}
$$

Indeed, \(S_J(E)\le2\sqrt E\) and row counting reduce the upper bound to a Laplace integral whose exponent is \(4\pi\theta\sqrt{aE}-4\pi E/Y\). Its maximum is \(\pi\theta^2Ya\), at \(E=\theta^2Y^2a/4\). The scalar row gives the matching lower bound. On its saddle window the colder derivative is exponentially negligible. Taking the square root proves (14).

Optimizing (13) divided by (14), over fixed \(Y>1\), gives

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\|D_a\|_{\mathcal H_{a,\theta}^*}
\ge m(\lambda,\theta):=
\begin{cases}
2\pi(2-\theta)\sqrt\lambda,&\theta\le2\sqrt\lambda,\\
4\pi\sqrt\lambda-2\pi\lambda-\pi\theta^2/2,
&\theta\ge2\sqrt\lambda.
\end{cases}}
\tag{15}
$$

In the first case the maximizer is \(Y=2\sqrt\lambda/\theta\). In the second case take \(Y\downarrow1\) after the charge limit. The fact that \(h_1=0\) does not remove this bound: each observation used before that limit has fixed \(Y>1\).

For \(\lambda=0.15\) and every \(0<\theta\le1\), the right side is at least
\(4\pi\sqrt{0.15}-0.3\pi-\pi/2>2.35\).
For \(\theta\le2\sqrt\lambda\), the exponent in (15) equals the exponent of the elementary total-mass-times-evaluation upper estimate. Thus preserving the zeroth moment and replacing values by divided differences gives no exponential improvement in that range. In the remaining derivative-frame range it still leaves an exponentially large actual source.

For comparison, a maximally paid derivative grid starting at \(\beta a\), before its strictly positive mesh loss, has uniform right-inverse exponent

$$
\delta_0(\beta,\theta)
=\frac{k(\beta,\theta)}2
-\pi\sqrt{2\beta}(1-\theta).
\tag{16}
$$

Writing \(c=1-1/\sqrt2\), its unconstrained minimum over \(\theta\ge0\) is
\(\pi\sqrt\beta[4\sqrt\beta\sqrt{1-c^2}-\sqrt2]\).
It is already positive at \(\beta=0.15\), with minimum greater than \(0.08\); its sign changes at \(\beta=1/[4(2\sqrt2-1)]\). A positive mesh cost increases it. The exponentially large source (15) therefore lies outside the uniform Hilbert correction ball supplied by this derivative-grid argument at the proposed cutoff. A sufficient contraction estimate cannot be applied merely because the operation preserves every row's count.

This conclusion concerns the bare upward evacuation followed by that uniform norm bound. A simultaneously designed signed redistribution in the higher tail may cancel (13), and a source-specific inverse may behave better than the uniform frame constant. Preserving several moments would require such signed higher-tail moves: with equal row counts, moving a nonempty old packet strictly upward cannot preserve its first energy moment. Neither option is ruled out here. No new higher-gap spectrum or improvement of the asymptotic gap bound follows.

The derivation retains complete physical thermal tests, actual canonical cell counts, integer packet ceilings, charge-uniform reserve and onset, and the full physical test space. Validation was limited to the analytic derivation, a direct evaluation of the displayed elementary parameter expressions, and document checks. No independent audit was performed.
