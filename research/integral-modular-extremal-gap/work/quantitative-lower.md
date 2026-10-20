# Quantitative lower-bound interface

The accepted v2 paper supplies enough to remove the separate integer-design and explicit tail-constant premises from the upstream $\kappa=0.142351$ argument. The numerical constant $373000$ is unnecessary for an asymptotic existence theorem: any finite exponential constant in the complete short-cell repair bound suffices. The theorem below proves this statement with the stronger, spin-dependent envelope used by the upstream initialization.

This tail theorem alone does **not** establish the numerical lower bound. It localizes the additional work to the shaped initialization's complex-column estimate, including its anchor and exponential coefficient close to $4\pi$. The subsequent [shaped-inverse theorem](shaped-inverse.md) supplies that work by moving the fixed remote observation and anchor interval, and thereby closes the numerical lower theorem relative to the accepted v2 source. The new proof has not received an independent review. The final section below records why merely substituting a generic finite inverse bound into the earlier fixed-operator estimate would not have sufficed.

The [entry](../ENTRY.md) was read in full. The source hierarchy is that of [the input record](../input/README.md). The accepted inputs used here are the paper's [canonical completion](../input/paper/appendices/A-canonical-completion.tex), [complete repair](../input/paper/appendices/B-inversion-repair.tex), [integer moment theorem](../input/paper/appendices/C-integer-moments.tex), and [vacuum reference](../input/paper/appendices/D-global-estimates.tex). The conditional numerical argument is the cited [upstream report](../../modular-bootstrap-kappa-bound-2/input/upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/report.md). This note derives a transfer theorem from those accepted results; it is not an independent audit of them.

## Tail transfer theorem

Write $e=\widehat E$, $a=(c-1)/12$, and

$$
\begin{aligned}
 A_{a,j}(e)&=2\pi\sqrt a\bigl(\sqrt{e+j}+\sqrt{e-j}\bigr),\\
 H_{a,j}^{\epsilon}(e)&=\epsilon(a+e+1)^{-10}e^{A_{a,j}(e)},\\
 \rho^{(1)}_{a,j}(e)&=2D_a(e+j)D_a(e-j),\\
 D_a(z)&=\cosh(2\pi\sqrt{az})-\cosh(2\pi\sqrt{(a-2)z}).
\end{aligned}
$$

Densities here are with respect to $d\omega_j=de/\sqrt{e^2-j^2}$ on $e>|j|$.

**Theorem.** There are constants $A>0$ and $\epsilon>0$, depending only on the accepted local repair and polynomial constants, with the following property. Fix any $\kappa>0$. For every sufficiently large real $a$, suppose an exactly modular initialized function $F_0$ has the prescribed multiplicity-one vacuum, a single unit scalar atom at $b=\kappa a$, no other atom, zero continuum on $0<e\le b$, and a continuous signed spectral density above $b$ satisfying

$$
 |\rho_{0,j}(e)-\rho^{(1)}_{a,j}(e)|
 \le\tfrac12 H_{a,j}^{\epsilon}(e),
 \qquad e>b,\quad e>|j|.
 \tag{1}
$$

Then the accepted rectangular repair constructs an element of $\mathcal U_{12a+1}$ with exact first shifted energy $b$. All later atoms have energy strictly greater than $b$. The statement also permits any fixed finite positive integral first-level measure, with the corresponding unchanged protected atoms.

Neither $373000$ nor any other numerical upper bound on the exponential tail constant is required. The threshold in $a$ may depend on $\kappa$, and no bound uniform as $\kappa\downarrow0$ is claimed.

### Reference estimate

For $x=2\pi\sqrt{az}$ and $y=2\pi\sqrt{(a-2)z}$,

$$
 D_a(z)=\frac{e^x}{2}
 (1-e^{-(x-y)})(1-e^{-(x+y)}).
$$

Using $1-e^{-t}\ge t/(1+t)$ for $t\ge0$ and $x^2-y^2=8\pi^2z$ gives

$$
 D_a(z)\ge\frac{4\pi^2z}{(1+x-y)(1+x+y)}e^x.
$$

For $0\le z\le2e$ and $a\ge100$, the denominator is at most $C(a+e+1)^2$. Consequently

$$
 c(e^2-j^2)(a+e+1)^{-4}e^{A_{a,j}(e)}
 \le\rho^{(1)}_{a,j}(e)
 \le2e^{A_{a,j}(e)}.
 \tag{2}
$$

This retains the exact spin-edge zero while keeping the full spin-dependent exponential action. The constants in (2) are absolute.

### Weighted polynomial estimate

Let $X=[u_-,u_+]\subset[0,\infty)$ have length $d$, let $p\ge0$ be a polynomial of degree at most $k$, and let $w$ be nonnegative and nondecreasing. The paper's unweighted inequality is

$$
 \int_Xu^2p(u)\,du
 \ge\frac{cd^2}{(k+1)^6}\int_Xp(u)\,du.
 \tag{3}
$$

It implies the same inequality with $p$ replaced by $wp$:

$$
 \int_Xu^2w(u)p(u)\,du
 \ge\frac{cd^2}{(k+1)^6}\int_Xw(u)p(u)\,du.
 \tag{4}
$$

Indeed, for the probability measure proportional to $p(u)du$, the functions $u^2$ and $w(u)$ are increasing. Their covariance is nonnegative, because twice the covariance is the integral of

$$
 (u^2-v^2)(w(u)-w(v))
$$

against the product probability measure. Therefore the weighted expectation of $u^2$ is no smaller than the unweighted one. This proves (4), including a cell that begins at the spin threshold. The zero-polynomial case is immediate.

### Integer replacement

Start the fronts at $f_{0,j}=\max\{b,|j|\}$. Always select the row with least front $L$, choose the endpoint in $[L+1/2,L+1]$, and use

$$
 k=\lceil A(a+L)\rceil,\qquad C_L=L+2
 \tag{5}
$$

for the moment degree and the rectangular repair cutoff. Ties may be settled by $0,-1,+1,-2,+2,\ldots$.

Assume the current unprocessed density satisfies the invariant

$$
 |\rho_j(e)-\rho^{(1)}_{a,j}(e)|\le H_{a,j}^{\epsilon}(e).
 \tag{6}
$$

For a candidate cell $(L,V]$, put $u=\sqrt{e-|j|}$, $X=[u_-,u_+]$, and $Q=a+L+2$. For large enough $a$, $L\ge b\ge1$, and

$$
 \frac1{4\sqrt{L+1}}\le d\le1.
 \tag{7}
$$

The ordinary measure in this coordinate satisfies, by (2),

$$
 \frac{d\mu^u}{du}
 \ge c\sqrt L\,Q^{-4}u^2w(u)
      -C\epsilon L^{-1/2}Q^{-10}w(u),
 \qquad w(u)=e^{A_{a,j}(|j|+u^2)}.
 \tag{8}
$$

Here $w$ is increasing. Apply (4), then (7), to a nonnegative polynomial $p$ on $X$. Since $k+1\le DQ$ with $D=A+2$, its positive coefficient in (8) is at least

$$
 cD^{-6}L^{-1/2}Q^{-10}\int_Xwp.
$$

Choose $\epsilon>0$ sufficiently small, after $A$ has been fixed, that the negative coefficient in (8) is at most half this amount. We obtain

$$
 \Lambda(p)\ge
 cL^{-1/2}Q^{-4}(k+1)^{-6}\int_Xwp.
 \tag{9}
$$

The accepted variation inequality gives

$$
 \int_Xp\ge\frac{cd}{(k+1)^4}\operatorname{Var}_Xp.
$$

Also $w(u)\ge e^{2\pi\sqrt{2aL}}$ on $X$. Therefore

$$
 \Lambda(p)\ge
 \frac{cD^{-10}e^{2\pi\sqrt{2aL}}}
 {(L+1)(a+L+2)^{14}}\operatorname{Var}_Xp.
 \tag{10}
$$

For each fixed $\kappa>0$, the coefficient in (10) tends to infinity uniformly over $L\ge\kappa a$. One direct check is to differentiate its logarithm in $L$; the derivative is at least

$$
 \frac{\pi\sqrt{2aL}-15}{L}>0
$$

for large $a$, while its value at $L=\kappa a$ tends to infinity. Thus every cell has the variation reserve required by the paper's unit-weight theorem.

Equation (9) with $p=1$ proves positive total mass already at $V=L+1/2$. On the movable endpoint interval, $u^2=e-|j|\ge1/2$, so (8) is pointwise positive for large $a$, and its integral tends uniformly to infinity. The cumulative mass is continuous and strictly increasing there, with increment exceeding one. Hence a positive integer-mass endpoint exists. The accepted unit-weight theorem supplies exactly that integer number of nodes in a positive inset of the cell, preserving all moments through degree $k$. Every node lies strictly above $L$.

### Repair budget

The accepted equation `inverse-tail-moment-bound` gives finite constants $C_0,C_1,C_2$ such that, for the moment residual $\nu$,

$$
 |r_{C_L,j}[\nu](e)|
 \le C_0\|\nu\|_{\rm TV}\sqrt{C_L}\,2^{-k}
 e^{C_1C_L}\sqrt e\,e^{C_2\sqrt e},
 \qquad e>C_L,\quad e>|j|.
 \tag{11}
$$

This is the **complete** exterior density, including the direct scalar anchor. Its constants do not depend on the degree, cell, output spin or output energy.

The upper estimate in (2) and invariant (6) imply

$$
 \|\nu\|_{\rm TV}
 \le C L^{-1/2}e^{4\pi\sqrt{a(L+1)}}.
 \tag{12}
$$

The cell reference measure has mass at most $CL^{-1/2}$, including a spin-opening cell; the positive atomic replacement has total mass no larger than the total variation of the old cell. This proves (12) without using any property of the chosen nodes beyond their matched mass.

Since $A_{a,j}(e)\ge2\pi\sqrt{2ae}$, for large $a$ the supremum over $e>C_L$ of

$$
 (a+e+1)^{10}\sqrt e\,
 e^{C_2\sqrt e-A_{a,j}(e)}
$$

is at most $C(a+1)^{10}$. Thus the logarithm of (11) relative to $H^\epsilon$ is bounded by

$$
 C_*(a+L)-A\log2\,(a+L)+\log(1/\epsilon),
 \tag{13}
$$

with $C_*$ independent of $A$ and $\epsilon$. Choose $A$ sufficiently large first, then choose $\epsilon$ as above, and finally increase the threshold on $a$. Equation (13) is then at most

$$
 -4\log(2+L)-\log64,
$$

uniformly over $L\ge\kappa a$. Each full correction therefore has budget

$$
 |r_{C_L,j}[\nu](e)|
 \le\frac{(2+L)^{-4}}{64}H_{a,j}^{\epsilon}(e).
 \tag{14}
$$

The order of choices avoids circularity. The term $\log(1/\epsilon)$ is a fixed additive cost after $A$ and $\epsilon$ are chosen; it is absorbed only by the final large-$a$ threshold.

### Limit

The least-front order makes $L$ nondecreasing. Every earlier endpoint is at most $L+1$, so the cutoff $L+2$ protects all existing atoms and every already processed cell. Each step advances its selected front by at least $1/2$. At most $2(2q+1)$ cells have left endpoint in $[q,q+1)$, and hence the sum of (14) is less than $1/32$. Initial error $H^\epsilon/2$ and all later errors remain below $H^\epsilon$, closing the invariant.

Every bounded energy band is exhausted after finitely many steps. Only finitely many integer nodes enter it, and all later updates preserve them. Local finiteness and positive integral multiplicity follow.

For each fixed $a$, (12) has the form $\operatorname{poly}(L)e^{O_a(\sqrt L)}$, so the direct residuals are summable with every Boltzmann factor $e^{-\beta L}$. The exterior contributions are summable by (14), because $H^\epsilon d\omega$ has finite thermal mass above $b>0$ after summing all spins. Thus the complete modular updates converge absolutely on upper-half-plane compact sets and in every thermal spectral norm, exactly as in the paper's global-limit argument. The limit remains $S,T$ invariant, retains its single vacuum, and has a nonempty integral spectrum. The protected unit scalar at $b$ remains the first atom. This proves the theorem.

## Application to the numerical initialization

The upstream report's equation (7), conditional on its shaped analytic inputs, is

$$
 \sup_{e>b,e>|j|}
 \frac{|\rho_{0,j}(e)-\rho^{\rm MWK}_{a,j}(e)|}
 {H^{\epsilon_0}_{a,j}(e)}\le e^{-\delta a},
 \qquad\delta=10^{-10},
 \tag{15}
$$

for a fixed positive $\epsilon_0$. The accepted paper gives

$$
 |\rho^{\rm MWK}_{a,j}(e)-\rho^{(1)}_{a,j}(e)|
 \le Ca e\,e^{2\pi\sqrt{ae}}.
 \tag{16}
$$

For every fixed $\kappa>0$, dividing (16) by $H^\epsilon$ gives a polynomial factor times

$$
 \exp\bigl[-2\pi(\sqrt2-1)\sqrt{ae}\bigr],
$$

which tends uniformly to zero for $e\ge\kappa a$. Equation (15) remains exponentially small after replacing $\epsilon_0$ by any fixed positive $\epsilon$. Thus (15) implies (1) for the $\epsilon$ selected by the tail theorem.

Accordingly, the numerical lower theorem needs no separate P4 bound with constant $373000$ and no fixed choice $A_{\rm tail}=1500000$. The accepted v2 paper also supplies the P3 moment theorem, including signed functionals, exact integer mass and a positive inset. Its canonical spectral and MWK results supply the qualitative P1 facts used in the transfer.

## Initialization interface

The paper's rectangular inverse has a bound of the form $e^{CB}$ with finite but unspecified $C$. This is sufficient for the tail, because the freely chosen degree $k=A(a+L)$ introduces $2^{-k}$ while the cell's variation reserve grows exponentially in $\sqrt{aL}$. It is not sufficient for the fixed shaped initialization.

The upstream initialization uses $B=\beta a$, $\beta=0.3561546$, and the energy-shaped band

$$
 \Omega_B=\{(e,j):e\ge|j|,\ \sqrt{e+j}+\sqrt{e-j}\le2\sqrt B\}.
$$

Its full nonraw column, including the normalized direct anchor, must satisfy a bound of the form

$$
 \sup_{\rm exterior}\sup_{|\xi|\le\rho}
 \frac{|e^{-q\sqrt B\sqrt{\tau_J-E(\xi)}}\mathcal N_B(E(\xi),J)|}
 {H_{a,j}(e)}
 \le P(a)e^{-4\pi a\sqrt\beta},
 \qquad q=12.56656.
 \tag{17}
$$

The exact shaped ordinary-measure identities and real deep/anchor bounds must also hold. Unlike a multiplicative constant or fixed polynomial, an additional factor $e^{CB}$ in (17) changes the leading normalized exponent by $C\beta$. The certified nonraw margin is only about $2.3994\times10^{-9}$. Even in the simplest case where all other estimates remained unchanged, an uncontrolled extra loss would have to obey

$$
 C\beta<2.3994\times10^{-9},
 \qquad C<6.74\times10^{-9},
$$

to preserve that certificate. Merely knowing $C<\infty$ cannot do this. The real deep and extra-anchor rates likewise use the quantitative coefficient $q_0=12.567$.

There is no freedom analogous to increasing the tail degree while retaining that fixed estimate: the initial multiplier degree, source compensation, and two harmonic-envelope inequalities are already coupled. Establishing the sharp shaped propagation coefficient and the anchor normalization cancellation is therefore a genuinely additional mathematical task. Substituting the accepted qualitative inverse norm directly into (17) does not do it.

The result of this note is precise: the $\kappa=0.142351$ conclusion reduces to the accepted v2 paper, the upstream finite initialization argument, and a suitable quantitative shaped initialization theorem. The separate numerical tail constant and integer-design premise are unnecessary. The [later shaped-inverse proof](shaped-inverse.md) derives the required initialization theorem using a new sufficiently distant fixed anchor, so the combined result establishes $\gamma_{\mathbb Z}\ge1.142351/12$ relative to that accepted source. That closure uses new propagation and normalization arguments beyond the tail theorem proved here, and the new proof has not received an independent review.
