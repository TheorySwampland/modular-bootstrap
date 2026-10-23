# Independent rounding and modular rigidity

Date: 2026-10-23. Status: independent unbiased floor-or-ceiling rounding of any nonintegral positive-real modular spectrum has probability zero of producing an exact modular spectrum at the same charge. The conclusion includes fractional parts tending arbitrarily rapidly to zero or one. A finite physical observation matrix gives an exponential probability bound below its explicit resolution scale. Growing finite modular approximation tests have success probability tending to zero. Correlated constructions and singular limits of conditioned laws remain open; no sharp asymptotic gap bound changes.

The [entry](../ENTRY.md) was read in full. This note uses the finite-variation rigidity lemma in [integrality transfer](integrality-transfer.md#finite-repair-obstruction). The result concerns a proposed constructive use of the finite integer hierarchy: sample integer multiplicities whose expectation is an actual real modular spectrum, then increase the number and accuracy of the crossing checks. No assumption of a continuous input or of a density reserve is made. New deductions await separate review.

## Random spectrum

Fix a charge parameter $a>0$ and a positive shifted gap $g>0$. Let

$$
\mu=\sum_{i\in I}d_i\delta_{(E_i,J_i)},
\qquad E_i\ge\max(g,|J_i|),\quad J_i\in\mathbb Z,
\tag{1}
$$

be the primary measure of an admissible positive-real modular spectrum. Distinct weight pairs are merged, so the points $(E_i,J_i)$ are distinct. Local finiteness makes the index set countable, and the hypothesis includes

$$
\sum_i d_i e^{-tE_i}<\infty\qquad(t>0).
\tag{2}
$$

Write $d_i=n_i+\delta_i$, where $n_i\in\mathbb Z_{\ge0}$ and $0\le\delta_i<1$. Independently choose Bernoulli variables $X_i$ with parameter $\delta_i$, and put

$$
D_i=n_i+X_i,\qquad \mu_X=\sum_iD_i\delta_{(E_i,J_i)}.
\tag{3}
$$

Zero multiplicities are omitted. Every sample has integral multiplicities and the original support bound. Moreover, for each $t>0$,

$$
\mathbb E\int e^{-tE}\,d\mu_X
=\sum_i d_i e^{-tE_i}<\infty.
\tag{4}
$$

Thus the rounded spectrum is thermally summable almost surely at every positive rational $t$, hence at every positive real $t$ by monotonicity. Its local finiteness follows already from that of the original distinct support. All these properties hold on one event of probability one.

The complete vacuum remains fixed. For the full crossing column

$$
K_{E,J}(\tau)=\sqrt{\operatorname{Im}\tau}\,
e^{-2\pi E\operatorname{Im}\tau+2\pi iJ\operatorname{Re}\tau}
-\sqrt{\operatorname{Im}(-1/\tau)}\,
e^{-2\pi E\operatorname{Im}(-1/\tau)+2\pi iJ\operatorname{Re}(-1/\tau)},
\tag{5}
$$

the sampled residual is

$$
R_X(\tau)=C_a(\tau)+\sum_iD_iK_{E_i,J_i}(\tau)
=\sum_i(X_i-\delta_i)K_{E_i,J_i}(\tau).
\tag{6}
$$

Both vacuum null factors are contained in $C_a$, and the last equality uses the exact modularity of the real input. The sums converge absolutely almost surely on compact subsets of the upper half-plane. In particular, $\mathbb E R_X(\tau)=0$. Integer spins preserve $T$ invariance.

## Zero probability of exact crossing

**Theorem.** If at least one multiplicity $d_i$ is nonintegral, then

$$
\boxed{\mathbb P\{\mu_X\text{ obeys exact }S\text{ crossing with vacuum }C_a\}=0.}
\tag{7}
$$

Let $\mathcal A$ denote the event in (7), intersected with the probability-one thermal summability event. It is measurable: impose crossing first on a countable dense subset of the upper half-plane, then use continuity. Two different points of $\mathcal A$ cannot differ in only finitely many coordinates. Their spectra would have a nonzero finite signed difference, supported above $g$, whose reduced transform is homogeneous modular. The finite-variation rigidity lemma forces that difference to vanish. Distinct support points make this impossible.

The remaining argument treats rare rounding choices explicitly. Ignore coordinates with $\delta_i=0$. Define

$$
r_i=\min(\delta_i,1-\delta_i)\in(0,1/2].
\tag{8}
$$

Call the less probable choice at coordinate $i$ its rare value, choosing either one consistently when $r_i=1/2$. Let $b_i\in\{n_i,n_i+1\}$ be the other, common rounded multiplicity. Then

$$
|b_i-d_i|=r_i.
\tag{9}
$$

If $\sum_i r_i<\infty$, only finitely many rare choices occur almost surely. Consequently

$$
\|\mu_X-\mu\|_{\mathrm{TV}}
\le\sum_i r_i+\#\{i:\text{the rare choice occurs}\}<\infty
\tag{10}
$$

almost surely. On $\mathcal A$, the difference is homogeneous modular, so finite-variation rigidity gives $\mu_X=\mu$. This cannot hold when the input has a nonintegral multiplicity. Hence $\mathbb P(\mathcal A)=0$ in this case.

For the remaining case, choose any finite set $F$ of nonintegral coordinates and condition on every coordinate outside $F$. Among the $2^{|F|}$ possible strings inside $F$, at most one can belong to $\mathcal A$: two successful strings would differ in finitely many coordinates. Independence therefore gives

$$
\mathbb P(\mathcal A\mid X_{I\setminus F})
\le\prod_{i\in F}\max(\delta_i,1-\delta_i)
=\prod_{i\in F}(1-r_i)
\tag{11}
$$

for almost every outside configuration. Integrating proves the explicit bound

$$
\boxed{\mathbb P(\mathcal A)
\le\prod_{i\in F}(1-r_i)
\le\exp\left(-\sum_{i\in F}r_i\right).}
\tag{12}
$$

When $\sum_i r_i=\infty$, the right side tends to zero along increasing finite sets. Together with the summable case, this proves (7). $\square$

No uniform lower bound on the rounding probabilities was used. The two cases are needed: a proof assuming all fractions stay away from zero would leave a possible sparse-fraction escape, while the finite-variation argument closes the summable case.

The same zero-probability conclusion holds for every probability law absolutely continuous with respect to this product rounding law. This follows immediately from (7). In particular, reweighting by an integrable nonnegative density, or conditioning on any event of positive product probability, cannot give positive probability to exact crossing. A limit of increasingly conditioned laws can become singular with respect to the product law; the theorem does not exclude that possibility. Arbitrary dependent couplings are not covered.

## Finite physical resolution

The bound (12) has a finite-observation version with a stated conditioning price. Fix $F=\{i_1,\ldots,i_m\}$. The real functions $K_{E_i,J_i}$, $i\in F$, are linearly independent as complex-valued functions on the physical upper half-plane. Otherwise a nonzero finite signed primary measure would have identically zero crossing, contradicting finite-variation rigidity. Hence there are $m$ real observation functionals $\ell_1,\ldots,\ell_m$, each taking the real or imaginary part of an evaluation at a physical point, for which

$$
M_F=\bigl(\ell_r[K_{E_{i_s},J_{i_s}}]\bigr)_{r,s=1}^m
\quad\text{is invertible}.
\tag{13}
$$

One can select the rows successively: if all physical real and imaginary evaluations lay in the span of fewer than $m$ selected rows, their common null vector would give the forbidden linear relation. Evaluations from any fixed dense set suffice by continuity.

Let $\mathcal E_F(\epsilon)$ be the event that all these full crossing observations have absolute value at most $\epsilon$. The observation includes the complete vacuum and every retained primary; it may use the full random measure or any finite truncation containing $F$. If

$$
0\le\epsilon<\frac1{2\|M_F^{-1}\|_{\infty\to\infty}},
\tag{13a}
$$

then

$$
\boxed{\mathbb P(\mathcal E_F(\epsilon))
\le\prod_{i\in F}(1-r_i)
\le e^{-\sum_{i\in F}r_i}.}
\tag{13b}
$$

Indeed, condition on all choices outside $F$. If two distinct strings $x,x'\in\{0,1\}^m$ both pass, their residual difference is $M_F(x-x')$. Thus

$$
1\le\|x-x'\|_\infty
\le\|M_F^{-1}\|_{\infty\to\infty}\,2\epsilon<1,
\tag{13c}
$$

a contradiction. At most one string passes, and its product probability is at most the right side of (13b). No cutoff tail has been discarded in comparing the two strings: their outside contributions are identical. For a finite truncation those contributions are simply the retained outside terms.

The observation points and inverse matrix are part of this statement. No charge-uniform lower bound for the resolution scale (13a) is asserted. It may be very small for high-energy or nearly coincident support points. The theorem does not identify a fixed finite test that makes a proposed gap impossible; it bounds the fraction of independent rounding samples that can pass once the selected multiplicities are physically resolved.

There is also a direct information cost. If a law $Q$ is absolutely continuous relative to the product law $P$ and is supported on $\mathcal E_F(\epsilon)$, then

$$
D(Q\|P)\ge\log\frac1{P(\mathcal E_F(\epsilon))}
\ge\sum_{i\in F}-\log(1-r_i)
\ge\sum_{i\in F}r_i.
\tag{13d}
$$

For the first inequality, write $h=dQ/dP$ on the event and apply Jensen's inequality to $h\log h$ with normalized measure $P(\cdot\mid\mathcal E_F)$. Thus resolving an unbounded total minority weight requires unbounded relative entropy in any successful conditioning scheme. This statement permits singular infinite-level limits; it does not rule them out.

## Finite approximation probability

Choose a dense sequence $(\tau_j)_{j\ge1}$ in the upper half-plane, and a deterministic cutoff sequence $L_N\to\infty$. At level $N$, retain the independently rounded atoms with $E_i\le L_N$, and declare success when

$$
\left|C_a(\tau_j)+
\sum_{E_i\le L_N}D_iK_{E_i,J_i}(\tau_j)\right|
\le\epsilon_N,
\qquad 1\le j\le N,
\tag{14}
$$

where $\epsilon_N\to0$. Let $\mathcal A_N$ be this event.

**Corollary.** Under the nonintegrality hypothesis of the theorem,

$$
\boxed{\mathbb P(\mathcal A_N)\longrightarrow0.}
\tag{15}
$$

To prove it, couple all levels using one infinite Bernoulli array. On the probability-one thermal event, every fixed sampled transform of the truncated rounded measure converges to that of $\mu_X$. If (14) holds for infinitely many $N$, it therefore forces exact crossing at every fixed $\tau_j$. Hence $\limsup_N\mathcal A_N\subset\mathcal A$ up to a null set. Since the probability of a limsup of events is at least the limsup of their probabilities, (7) implies (15).

The marginal probability at each level is unchanged if an algorithm redraws all finitely many Bernoulli variables independently for that level. Thus the same conclusion applies to separate finite randomized trials at increasing resolution. The cutoff need not be monotone, and no rate of its divergence is assumed.

This corollary does not assert that any particular finite test is infeasible or that its success probability vanishes at a known rate. It does not rule out finding increasingly rare successful finite samples. Such a construction must still meet the fixed bounded charge-window compactness criterion, rather than let charge escape as accuracy increases.

## Crossing covariance

For any finite set of physical samples, independence gives the exact covariance

$$
\mathbb E\bigl[R_X(\tau_j)\overline{R_X(\tau_k)}\bigr]
=\sum_i\delta_i(1-\delta_i)
K_{E_i,J_i}(\tau_j)\overline{K_{E_i,J_i}(\tau_k)}.
\tag{16}
$$

The series converges absolutely. Indeed, $\delta_i(1-\delta_i)\le d_i$, and products of finitely many thermal columns are bounded by a finite sum of exponentially decaying weights with positive exponents. Equation (2) then applies. The same argument establishes convergence in $L^2$ of (6).

Equation (16) identifies the fluctuations that a correlated design would have to remove. Unbiasedness preserves all crossing equations only in expectation; it supplies no cancellation between independent rounding errors. The probability-zero statement is stronger than the presence of a nonzero variance at one sample, because it controls the complete infinite modular system, including rounding probabilities with no quantitative lower bound.

## Random choice of charge

Suppose a measurable family $a\mapsto\mu_a$ of real modular inputs is available, with a measurable enumeration of its weight pairs and multiplicities. Let $\lambda$ be any probability law for the charge, supported on parameters where $\mu_a$ is nonintegral and has positive shifted gap. First choose $a$ with law $\lambda$, then independently round its multiplicities as in (3), conditionally on that charge. The resulting joint law satisfies

$$
\mathbb P\{\mu_{a,X}\text{ is exactly modular at }a\}
=\int\mathbb P\{\mu_{a,X}\text{ is exactly modular at }a\mid a\}\,d\lambda(a)=0.
\tag{17}
$$

This is simply the fixed-charge theorem followed by integration; no uniform estimate in $a$ is needed. The charge law may be continuous, discrete, or concentrated on a chosen sparse sequence. Thus favorable charge sampling alone cannot turn independent rounding into an exact construction. A charge chosen jointly with the entire rounding outcome can have a different conditional law and is not covered. Nor is a family already containing integral modular inputs an application of the nonintegrality hypothesis.

## Constructive implication

The [actual-input reserve](input-reserve.md) already makes finite polynomial moment vectors lie in the interior of an integer-design problem, even for a discrete real input. Its [correlated realization](input-response.md) and the later distant-donor constructions address how to coordinate movements. The theorem above explains why independent multiplicity rounding cannot replace that coordination while preserving exact modularity at fixed charge.

Possible constructions remain: alter atom positions, make globally dependent rounding choices, condition on an increasing crossing system, change charge inside a fixed compact window, or introduce a signed intermediate spectrum with a controlled infinite repair. The present result establishes no obstruction to those operations. It separates a valid expectation identity from an almost-sure exact construction and leaves the original asymptotic equality question unresolved.
