# Frozen-prefix capacity experiment

The bounded rescue experiment does **not** produce a positive $151$-equation extension or exclude one. It certifies a strict positive real tail above $28$ that preserves all $150$ old full-$S$ equations and removes

\[
\theta=0.4694366314765797740623258031470184768559\ldots
\]

of the specified unfitted residual at $z_*=5/64+i$. Every frozen integer atom, the unit pin at energy $6$, purity, and the thermal cap are preserved. The observed thermal transport is approximately $1.98M$, nearly the maximum allowed between two capped positive tails. Thus this witness establishes a concrete capacity lower bound, but supplies no improvement in inherited transport cost and no indefinitely reusable extension policy.

The [certificate](capacity-generation3-certificate.json), [exact support input](capacity-active-generation3.csv), and [real-weight enclosure](capacity-generation3-tail.csv) define the witness. The [continuum reduction](dual.md) separately proves that the cap follows from the retained anchor, and gives a rigorous framework for upper capacity certificates and a strict-capacity continuation criterion. Its current candidate dual fails; no continuum exclusion is established.

## Certified witness

The source is the immutable [stage-3 integer prefix](../prefix-sequence/stage03-prefix.csv) at $a=30$, gap $6$, and cutoff $28$, together with its [old real tail](../prefix-sequence/stage03-tail.csv). It has $28$ integer parity rows and $276$ old real-tail parity columns. A row at $J>0$ represents equal weights at both signs; a scalar row is counted once. The [manifest](../prefix-sequence/stage04-sample.json) contains the old $150$ observations followed by $z_*$.

The new certified tail has $338$ positive parity columns, minimum energy $1793/64=28+1/64$, and maximum energy $120$. All its energies are strictly above the frozen cutoff and satisfy $E\ge |J|$. Its spins are integral, so exact $T$ invariance persists. Parity makes the imaginary part of each full-$S$ equation zero identically; every old real equation is imposed exactly.

| Quantity | Certified interval, displayed approximately |
| --- | --- |
| Old residual at $z_*$ | $-5.47756209384\times10^{70}$ |
| New residual at $z_*$ | $-2.90619379581\times10^{70}$ |
| New vacuum-relative residual at $z_*$ | $-4.00105659108\times10^{-12}$ |
| Removed fraction $1-R_{\rm new}(z_*)/R_{\rm old}(z_*)$ | $0.469436631477$ |
| Thermal transport divided by $M$ | $1.980000000000000792\ldots$ |
| Direct full-cap slack | $5.86739132121\times10^{139}$ |
| Old-equation crossing reserve radius | $1.30539410949\times10^{-22}$ |
| Old-equation plus cap reserve radius | $1.61794475569\times10^{-25}$ |
| Largest relative exact basis correction | $5.11926053335\times10^{-11}$ |

The residual after correction still rigorously excludes zero. The reserve radius controls the $150$ retained equations and the cap; it is not a radius for the unfitted $151$st equation. The tail weights remain real, so this is not an integer spectrum in the target class.

## Exact construction

Use the same normalization as [the preceding sequence](../prefix-sequence/README.md). For each sample, let $m_i=\min(\operatorname{Im}z_i,\operatorname{Im}Sz_i)$, and set

\[
\lambda_i=e^{-60\pi/m_i},\qquad
C(E,J)=\exp\!\left(2\pi\sqrt{30}\,[\sqrt{E+J}+\sqrt{E-J}]\right).
\]

If $k_i(E,J)$ denotes the full real parity crossing kernel, the matrix entries are $A_{ij}=\lambda_iC_jk_i(E_j,J_j)$. The right-hand side $b$ includes the actual vacuum and every frozen integer contribution. No vacuum-only moment surrogate is used.

[certify.py](certify.py) chooses $150$ basis columns using the saved positive support weights as column scales. On every remaining column, it interprets the saved `scaled_weight_guess` as an **exact rational number** $u_j$. It then defines the basis coefficients analytically by

\[
u_B=A_B^{-1}(b-A_Fu_F).
\]

Arb proves that the basis is invertible and every resulting coefficient is strictly positive. The exact physical total pair weights are $C_ju_j$. This identity proves all old equations exactly. The independently checked residual intervals containing zero are supplementary; they are not the existence argument. The tail CSV contains interval enclosures of these analytic weights, not exact decimal-center replacements.

The same full thermal cap is checked directly:

\[
P(1/2)\le M,
\qquad
M=\frac{\sqrt2\,[V(2i)-V(i/2)]}{1-2e^{-18\pi}},
\qquad M\approx1.06215874135\times10^{164}.
\]

The [anchor argument](dual.md) proves a stronger uniform cap for every positive tail above $28$ satisfying the retained $2i$ equation. The final direct interval check agrees with that argument. Cap slack is not the same as a budget for total variation: large positive and negative transport can nearly cancel thermally.

For the positive basis vector $u_B$, normalized thermal row $t_j=C_je^{-\pi E_j}/M$, and unused normalized cap $\sigma>0$, the augmented inverse is

\[
\begin{pmatrix}A_B&0\\t^T&1\end{pmatrix}^{-1}
=\begin{pmatrix}A_B^{-1}&0\\-t^TA_B^{-1}&1\end{pmatrix}.
\]

Half the minimum positive-coordinate to inverse-row-$\ell^1$ ratio gives the reported reserve radius. Its perturbation coordinates are the $150$ normalized crossing right-hand sides and an independent cap coordinate divided by $M$. All other coefficients stay fixed. This is a genuine local positivity and cap certificate for the old observation fiber.

## Bounded discovery

The initial pool contains all $276$ old tail columns, the failed earlier square support, and four off-grid energy layers $225/8,227/8,229/8,231/8$ with spins $0,\ldots,28$. It has $476$ distinct atoms and includes the previously informative scalar $(225/8,0)$.

Arb eliminates the old $150$ equations. Its independent variables are relative changes of existing weights and nonnegative new-column weights. Each new column is scaled so that its largest influence on an old dependent coordinate is at most one. In these coordinates the largest initial new-row response is only $3.35019\times10^{-8}$ of the required correction. The large cancellations remain a numerical obstacle even on this small pool.

Two margin LP attempts, including one with matrix ingestion scaled by $10^8$ to retain smaller entries, returned inconclusive statuses. One GLPK rationalized-LP attempt reached its time limit; it supplied no certificate. The successful reformulation maximizes the fraction of the new residual removed while preserving the old positive fiber. It keeps explicit artificial variable bounds, and its floating optimum is used only for discovery.

Three column-generation rounds each add $24$ positively priced atoms from a prescribed bounded mesh. The mesh includes real energies just above $28$, eighth-offset and quarter-unit energies through approximately $64$, integer energies through $128$, and allowed integer spins through $70$. Each round selects columns using the current dual direction and old-coordinate influence. This is a finite pricing mesh, not a continuum coverage certificate.

| Generation | Pool column count | Floating correction capacity |
| --- | --- | --- |
| 0 | $476$ | $0.3076619441$ |
| 1 | $500$ | $0.4052686532$ |
| 2 | $524$ | $0.4326920119$ |
| 3 | $548$ | $0.4741784156$ |

These four numbers are numerical diagnostics, not rigorous capacity bounds. At the last stage, mixing the proposed change with $1\%$ of the old tail leaves a positivity margin. The subsequent exact basis reconstruction proves the smaller fraction $0.469436631476\ldots$. The active input is saved, so repeating the floating search is unnecessary for the certificate.

Four artificial upper bounds are active in the capacity LP. Raising them from $10^{10}$ to $10^{12}$ at generation 1 changes the numerical capacity by less than $4\times10^{-10}$, but this does not remove them mathematically or establish optimality. No artificial variable bound is used in the exact feasibility certificate or in a claimed continuum separator.

The unpenalized capacity objective makes a costly redistribution: about $0.99M$ leaves the old $(120,0)$ atom, with approximately $0.9362M$ placed at $(78,13)$ and most of the remainder at energies $75$–$77$. A final LP on the same $548$-column pool introduced absolute-value variables and a requested thermal transport budget of $10^{-10}M$. It returned an inconclusive solver status, even though the zero change is feasible. Therefore it establishes neither a cheap correction of comparable size nor a lower bound on repair cost. No further discovery was performed.

Small positive improvements at small cost already follow by convexity. Mixing the certified tail with the old tail using weight $t\in[0,1]$ preserves the prefix, all old equations, positivity, and the cap. It removes fraction $t\theta$ at transport cost $t\operatorname{TV}_{1/2}$. This supplies arbitrarily small positive cost and improvement; it does not give a comparable or complete correction at a small budget.

[search-history.json](search-history.json) records these bounded attempts. It explicitly separates historical floating diagnostics from the exact final proof and does not bind intermediate results to a later source revision. [discover.py](discover.py) remains a discovery script; its solver statuses and pricing outputs never replace Arb verification.

## Continuum scope

The [continuum note](dual.md) proves an exact anchor-normalized probability-moment formulation, a rigorous finite outer approximation including all real energies and integer spins, and an explicit exterior bound above energy $128$. It also proves that closed conditional capacity strictly above one would yield an actual strict finite positive tail satisfying all $151$ equations, using the existing old reserve to correct approximations. Capacity equal to one still has a separate attainment issue.

The [saved generation-3 rational pricing functional](pricing-functional-generation3.csv) has a strictly positive omitted-column response at $(E,J)=(273/8,2)$. Its anchor-exact single-atom witness has functional value about $5.1159\times10^{41}$, far above the prescribed source value about $9.6901\times10^6$. That atom obeys purity, the strict tail cutoff, and the shared cap. Thus this particular direction fails global separation. Artificial LP bounds cannot repair that failure.

The certified partial witness gives an actual continuum capacity lower bound of $0.469436631476\ldots$. Neither this lower bound nor the finite-pool floating optima settle whether the true capacity is below, equal to, or above one. No all-stage continuation, continuum exclusion, or new statement about $\kappa_*$ follows.

## Reproduction

From the repository root, this command writes only to a new temporary directory and prints a JSON summary:

```sh
task_replay=$(mktemp -d)
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 \
    python research/modular-bootstrap-kappa-bound-2/work/prefix-rescue/certify.py \
    --capacity-generation 3 --output-dir "$task_replay"
```

The output is `capacity-generation3-certificate.json` and `capacity-generation3-tail.csv`. At the default $2048$ bits, the tail CSV bytes and all mathematical certificate fields reproduce; omit `elapsed_seconds` when comparing JSON. For a higher-precision replay, add `--precision 2304` and compare overlapping enclosures, support, and exact input definitions instead of requiring identical interval strings. The source and previous artifact hashes are enforced by the frozen input loader or recorded explicitly in the new certificate.

The final [certify.py](certify.py) SHA-256 is `b8c09c1d33826d9a7114097c20a2acc8b8baeb893bdb27dfcc153324c39bd778`. The final [discover.py](discover.py) SHA-256 is `5d13478f7baca6a8f61605e6f6c8dbe41d0e997046f723d360d40894b5c0002c`. The exact pricing-functional SHA-256 is `3b0e6d11f1a2201643c5ce18dca14af26285a1d3b7a2967c3e7be99800c6a3c6`. The local [.gitattributes](.gitattributes) preserves the certificate-bound CSV bytes.

Discovery can be reproduced in a scratch copy with `discover.py --mode capacity --matrix-scale 100000000 --generation <generation>` for generations $0$ through $3$ in order. Its default runs write discovery artifacts beside the script, so they should not be rerun in this frozen directory. GLPK discovery additionally needs `swiglpk==5.0.13`; it is unnecessary for the proof. The [primal review](primal-review.md) and [dual review](dual-review.md) record independent checks of the separate conclusions.
