# Independent sequence audit

The independent audit passes for the three certified stages at $a=30$, exact gap $6$, and cutoffs $26,27,28$. The fourth selected square support fails. This review covers the final [proof note](README.md), [sequence.py](sequence.py), [failure.py](failure.py), both additional diagnostic scripts, the complete inherited input from `frozen25`, and the regenerated stage data. No mathematical correction remains open.

## Exact construction

The input prefix and real tail are bound to the four immutable `frozen25` hashes in the verifier. Each accepted stage retains every earlier sample, appends one new point, and includes every frozen integer contribution in the new analytic right-hand side. The active matrix $A$ and reserve matrix $B$ are independently invertible Arb matrices with the full current row count. No equation is dropped during the high-precision certification.

The exact starting tail is $u_0=A^{-1}b>0$. Setting

\[
u=u_0-\varepsilon A^{-1}B\mathbf1
\]

and inserting reserve coefficients $\varepsilon\mathbf1$ preserves all current equations. The verified relative change is below $1\%$. The decimal $\varepsilon$ is selected with interval-checked adjustment loops; the preliminary floating logarithm is not the final positivity test.

Every active atom in $H<E\le H+1$ has a certified unique positive floor of its exact per-sign physical weight. With $d$ the removed total pair weight divided by its Cardy factor, the final reserve is

\[
v=\varepsilon\mathbf1+B^{-1}A_{\mathrm{low}}d>0.
\]

This proves exact sampled crossing by algebra. An interval residual containing zero is a supplementary check, not the existence argument. For nonzero spin, total pair weight is divided by two before flooring; both signs then receive the same integer. Overlapping active and reserve support points are combined correctly. The reserve lies strictly above $H+1$, so it cannot overlap the newly frozen layer.

The old integer prefix is preserved as an exact list, including the unit scalar pin $(E,J,d)=(6,0,1)$. The new prefix has no duplicate parity points, and the residual real tail has support strictly above the new cutoff. All spins are integers and every point satisfies $E\ge |J|$. Parity makes the imaginary parts of the full complex crossing equations vanish identically. These finite candidates have exact $T$ invariance and absolute thermal convergence, but only their listed $S$ equations have been imposed.

## Cap and radius

Every accepted candidate obeys the same cap on $P(1/2)=\sum d e^{-\pi E}$,

\[
M=\frac{\sqrt2\,[V(2i)-V(i/2)]}{1-2e^{-18\pi}}.
\]

The denominator follows from the exact $2i$ equation and $E\ge6$. Direct interval evaluation of the entire prefix plus real tail proves positive slack exceeding $5.8673\times10^{139}$ in every accepted stage. This is a common upper cap, not a claim that all stages have identical thermal values.

For any current invertible crossing matrix $C$, positive coefficient vector $w$, and normalized thermal row $t$, the augmented inverse is

\[
\begin{pmatrix}C&0\\t^T&1\end{pmatrix}^{-1}
=\begin{pmatrix}C^{-1}&0\\-t^TC^{-1}&1\end{pmatrix}.
\]

Consequently `metrics()` correctly takes half the minimum coefficient divided by its inverse-row $\ell^1$ bound, together with half the normalized slack divided by $1+\|t^TC^{-1}\|_1$. This controls simultaneous perturbations of every current normalized crossing coordinate and the independent normalized cap coordinate. Each new matrix is checked afresh; no earlier radius is reused for an added row.

The saved reserve radius uses the final corrected $v$ and final slack. The rounding-budget comparison is therefore a posteriori. Positivity of $v$ is already verified directly. The prepared candidate also obeys the cap: its thermal value differs from the final value by at most the recorded rounding total variation, far smaller than final slack.

## Cost and scope

The verifier distinguishes replacement of the inherited tail, insertion of a fresh reserve, and flooring with its exact correction. The replacement total variation is an observed cost of the chosen new solution, not an optimal repair cost. Ratios of the inherited residual to a sufficient local radius do not establish infeasibility or a necessary repair cost.

The separately recorded necessary estimate is valid. Both changing tails lie above $H$, and every newly chosen point has $m=\min(y,\operatorname{Im}Sz)>1/2$, so

\[
\operatorname{TV}_{1/2}(\eta)\ge
\frac{|R_{\mathrm{old}}(z)|e^{2\pi(m-1/2)H}}
{\sqrt y+\sqrt{\operatorname{Im}Sz}}.
\]

It applies to arbitrary signed repairs preserving the old prefix. For these artifacts its normalized lower bound is only of order $10^{-57}$ or $10^{-58}$; it does not certify exhaustion of the cap or reserve.

| Stage | New cutoff | Exact sample count | New integer parity row | Total integer parity row | Final reserve radius, approximately | Observed inherited TV divided by $M$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 26 | 148 | 3 | 15 | $4.66767\times10^{-28}$ | $1.78297\times10^{-13}$ |
| 2 | 27 | 149 | 6 | 21 | $4.83970\times10^{-26}$ | $2.63765\times10^{-12}$ |
| 3 | 28 | 150 | 7 | 28 | $2.09849\times10^{-28}$ | $7.91095\times10^{-9}$ |

The normalized rounding budget divided by the final reserve radius is below $10^{-123}$, $2.578\times10^{-129}$, and $8.345\times10^{-129}$, respectively. These are finite-stage estimates. They give no uniform reserve bound or all-stage extension theorem.

## Independent replay

All three stages were replayed at 2,304 bits in a system temporary directory. Every frozen-prefix CSV was byte-identical, all tail support points matched, every stored real-weight ball overlapped its higher-precision replay, and the certificate diagnostics agreed. The complete saved selection was separately reproduced. A further 768-bit audit of every available pool point proved that selections 1–4 are strict unique maxima of the relative absolute residual: runner-up/selected ratios are below $0.854$, $0.962$, $0.968$, and $0.814$.

The initial verifier trusted saved selection diagnostics. The final implementation binds the selected point to the appended sample, freshly evaluates the preceding candidate there, and checks containment in both saved residual enclosures. All three stages also passed a second 2,304-bit replay after this strengthening.

Final sealing additionally enforces source-hash binding and uniqueness of frozen parity points. These checks passed on every regenerated accepted state. Their exact prefix bytes, real-tail enclosures, and quantitative diagnostics agree with the higher-precision replay. All recorded artifact hashes and previous-stage links were checked against the frozen files, including the refreshed fourth-stage diagnostics. The reviewed `sequence.py` SHA-256 is `f1b4b9c6277dcb1704221272fcf72d6361c29c09fd6f80e8791e044f0942184e`.

An independent 2,304-bit solve of the fourth saved square support found exactly 93 strictly positive and 58 strictly negative coefficients, with no uncertain sign. Every saved negative-coefficient enclosure contains the higher-precision replay. For example, the coefficient at $(E,J)=(113/4,7)$ is approximately $-0.01644160150486168655$. Invertibility excludes a positive solution on this particular support only. It does not exclude other supports on the full finite grid, arbitrary real-energy tails, or a continuation of the frozen prefix by another policy.

The additional [numerical diagnosis](diagnose.py) and [rational dual probe](dual_probe.py) were read separately. The phase-I optimum and solver status are floating-point diagnostics. Reading the saved exact rational coefficients in `stage04-dual.csv`, an independent 1,024-bit evaluation reproduces positive source $0.13985829\ldots$, positive generator $3.76525995\ldots\times10^{-15}$ at $(147/4,19)$ on the quarter grid, and positive generator $0.27718318\ldots$ at $(225/8,0)$ off that grid. Both atoms satisfy the strict tail and purity constraints. Since the candidate has zero cap coefficient, these positive generators invalidate it as a separator for both the exact finite grid and the continuum. This rejects one candidate functional; it establishes neither primal feasibility nor nonexistence of another separator.

The third accepted candidate still fails crossing at the fourth selected point. Its tail remains real weighted. Thus the result is a compatible finite sequence of integer prefixes with positive real tails, and changes neither the existence result for the target class nor any bound on $\kappa_*$.
