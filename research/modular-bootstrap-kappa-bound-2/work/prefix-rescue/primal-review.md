# Partial capacity certificate review

The [partial witness certificate](capacity-generation3-certificate.json) passes independent review. It preserves the exact frozen integer prefix through energy $28$, has a strictly positive real tail, and satisfies all $150$ old sampled equations exactly. It corrects approximately $46.94\%$ of the new residual. The $151$st equation remains unsatisfied.

The reviewed [certifier](certify.py) SHA-256 is `b8c09c1d33826d9a7114097c20a2acc8b8baeb893bdb27dfcc153324c39bd778`. The reviewed certificate SHA-256 is `ad28e2a05f26b2143b60586f5a3dd075de2638c4d98b89ba9017639db45ec364`.

The final [experiment note](README.md) was also checked for scope. It correctly separates the certified partial witness from floating discovery diagnostics, the failed candidate dual, and the unresolved full continuation problem.

## Exact definition

The certifier loads the immutable stage-3 prefix and verifies the preceding source/data bindings. It checks that the new manifest consists of precisely the old observations followed by $5/64+i$. The capacity mode then removes that last row from the exact solve. All $150$ old rows, including the $2i$ anchor, remain.

The [active input](capacity-active-generation3.csv) contains $338$ distinct parity points with exact rational energies and strictly positive rational scaled-weight guesses. Of these, $150$ pivot columns form a square analytic matrix $A_B$. The other $188$ scaled weights are fixed to their exact rational CSV values. The remaining coefficients are defined by

\[
u_B=A_B^{-1}\left(b-A_Fu_F\right).
\]

Arb verifies the inverse and strict positivity of every solved coefficient. The fixed coefficients are positive by exact rational checks. Thus the displayed formula proves the existence of an exact positive solution of every retained row. Residual balls containing zero provide an additional check; they are not the existence argument.

The physical total parity weight is $C_j u_j$, with the same positive Cardy factor used by the prior verifier. Each nonzero spin receives half the total weight. All support points satisfy $E>28$ and $E\ge |J|$, and all spins are integers. The minimum tail energy is $1793/64$ and the maximum is $120$. The fixed prefix, including its unit scalar at energy $6$, is used unchanged throughout. Its integer multiplicities are never solved for or rounded by this certifier.

Parity makes the imaginary parts of the complex sampled crossing equations vanish identically. Integer spin gives exact $T$ invariance, and the finite support gives absolute thermal convergence. These observations do not supply unsampled $S$ equations or integer multiplicities for the real tail.

## Actual improvement

At $z_*=5/64+i$, independent evaluation of the before and after candidates gives

\[
\begin{aligned}
R_0(z_*)&\approx-5.47756209384335962787\times10^{70},\\
R_1(z_*)&\approx-2.90619379580573173735\times10^{70},\\
\rho:=1-R_1(z_*)/R_0(z_*)&\approx0.469436631476579774062325803147.
\end{aligned}
\]

Both residual intervals are strictly negative. In particular,

\[
0.46943663147657<\rho<0.46943663147659<1.
\]

This is an attained correction fraction and hence a lower bound on the corresponding continuum capacity. It is not an optimum, an upper bound, or an exclusion. The separate floating discovery capacity is not substituted for this exact witness value.

## Cap and cost

Direct Arb evaluation includes the entire unchanged prefix and the new real tail. It verifies the same shared cap as before, with slack exceeding $5.8673\times10^{139}$. The independent [anchor argument](dual.md) also makes this cap automatic for any positive strict tail solving $2i$.

The reported reserve neighborhood uses only the $150$ solved columns, while the other positive coefficients remain fixed. The augmented inverse-row calculation correctly includes the final unused thermal cap. Its radius is approximately $1.61794475569\times10^{-25}$ in the stated normalized old crossing/cap coordinates. It supplies no radius for the additional $151$st row.

The measured weighted total variation from the previous tail is

\[
\frac{\operatorname{TV}_{1/2}(\nu_1-\nu_0)}M
=1.98000000000000079203\ldots.
\]

This is the cost of this particular exact witness. It is not a lower bound on the cost of achieving the same correction, and it is not cap consumption. Both endpoint tails remain capped; their net thermal change is small even when their weighted total variation is large.

For $0\le t\le1$, the convex mixture $(1-t)\nu_0+t\nu_1$ preserves every old equation and the prefix, has correction fraction $t\rho$, and has weighted total variation exactly $t\operatorname{TV}_{1/2}(\nu_1-\nu_0)$. Thus arbitrarily small positive-cost partial improvements are already available by interpolation. An inconclusive small-budget LP cannot rule them out; a comparable correction or a complete correction at small cost remains unproved.

## Independent replay

The frozen certifier was replayed at $2,304$ bits in a system temporary directory, with bytecode generation disabled. All nine recorded source/data bindings matched the frozen files. The selected basis indices were identical, the exact support agreed, every one of the $338$ saved real-weight balls overlapped the higher-precision replay, and all displayed scalar interval bounds agreed.

A separate $768$-bit calculation parsed the exact prefix and both tail enclosures directly and rebuilt the vacuum and physical crossing kernels without importing a repository implementation. It checked all $150$ old equations, strict tail positivity and purity, the unchanged unit pin, both nonzero new-point residuals, the correction fraction, the full cap slack, and the weighted total variation. Its independently obtained correction per normalized variation is approximately $0.2370892078164543365053$, consistent with the convex interpolation above.

No mathematical discrepancy was found. This is a positive real-tail partial repair at a fixed finite observation set. It supplies neither a fully fitted fourth stage, a larger frozen integer prefix, an all-stage construction, nor a new bound on $\kappa_*$.
