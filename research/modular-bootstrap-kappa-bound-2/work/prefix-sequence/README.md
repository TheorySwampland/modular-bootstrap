# Finite prefix sequence

Three successive extensions of the certified [frozen25 prefix](../prefix-continuation/frozen25-prefix.csv) are proved at $a=30$ and exact gap $6$. They retain every earlier integer atom, increase the frozen cutoff to $26,27,28$, and increase the exact full-$S$ sample count to $148,149,150$. Each has a strictly positive analytic real tail and satisfies the same thermal cap. The fourth selected support fails positivity. Its numerical LP and candidate dual reveal a concrete conditioning and grid-resolution problem, without excluding another extension of the frozen prefix.

The useful trend is the cost of replacing the inherited tail: its thermal total variation grows by approximately $4.4\times10^4$ over these three stages, while flooring and correcting the new integer layer is much cheaper. This is the observed cost of this policy, not a bound on optimal cost. The experiment supplies neither an indefinitely reusable extension theorem nor a new conclusion about $\kappa_*$.

## Certified result

All counts below use parity rows: one row with $J>0$ represents both spins $\pm J$, with equal per-sign multiplicities. The scalar row is counted once. The unit scalar pin $(E,J,d)=(6,0,1)$ and all twelve initial integer rows remain unchanged. Thus purity, integral spin, exact $T$ invariance, and the exact gap persist. Tail multiplicities are positive real numbers, not integers.

| Stage | Added observation $(x,y)$ | Frozen cutoff | Exact full-$S$ equation | Integer parity row | Real-tail parity column | Least tail energy | Final reserve radius |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | $(1/16,57/64)$ | $26$ | $148$ | $15$ | $277$ | $105/4$ | $4.66767\times10^{-28}$ |
| 2 | $(15/128,57/64)$ | $27$ | $149$ | $21$ | $275$ | $109/4$ | $4.83970\times10^{-26}$ |
| 3 | $(7/64,65/64)$ | $28$ | $150$ | $28$ | $276$ | $113/4$ | $2.09849\times10^{-28}$ |

Each tail has maximum energy $120$; its maximum absolute spin is respectively $25,27,30$. The exact support, integer prefix, interval-enclosed real tail, and all quantitative estimates are bound by the [stage 1 certificate](stage01-certificate.json), [stage 2 certificate](stage02-certificate.json), and [stage 3 certificate](stage03-certificate.json). The CSV balls enclose the analytic solution defined below. Their decimal midpoints are not substituted as exact coefficients.

The common cap is

\[
P(1/2)=\sum d_{E,J}e^{-\pi E}\le M,
\qquad
M=\frac{\sqrt2\,[V(2i)-V(i/2)]}{1-2e^{-18\pi}},
\]

where $V(x+iy)=\sqrt y\,e^{60\pi y}|1-e^{2\pi i(x+iy)}|^2$. It follows from the retained exact $2i$ equation, positivity, and $E\ge6$. Direct Arb evaluation of the complete prefix and tail also proves positive cap slack exceeding $5.8673\times10^{139}$ for every accepted stage; $M\approx1.06216\times10^{164}$. The thermal anchor is used directly, including its transformed height $1/2$. No assertion requiring all observations to have heights strictly above $1/2$ is applied to this anchor.

The third candidate fails at the fourth selected point $5/64+i$:

\[
R(5/64+i)\approx-5.47756\times10^{70},
\qquad
\frac{R(5/64+i)}{\max(V(5/64+i),V(S(5/64+i)))}
\approx-7.54115\times10^{-12}.
\]

Both intervals exclude zero in the saved [selection](stage04-selection.json). Thus these are finite sampled solutions, not fully modular spectra; the small relative error is still a large absolute failure.

## Policy

At stage $k$, set the old cutoff $H=24+k$. Append the worst unfitted point from the dyadic pool

\[
G_\ell=\left\{\left(\frac{i}{8\,2^\ell},\frac78+\frac{j}{4\,2^\ell}\right):1\le i,j<2^\ell\right\},
\qquad \ell=4+\left\lfloor\frac{k-1}{8}\right\rfloor.
\]

The selection score is the vacuum-relative absolute residual shown above. The first four selections use a $225$-point pool. An independent interval audit proves that each is a strict unique maximum among the unfitted pool points. Selection is not a uniform estimate on the whole rectangle. The pool prescription would continue to grow, but its successful use at all stages is unproved.

The discovery tail grid has quarter-unit energies through $\max(40,H+8)$, unit energies thereafter through $\max(100,H+80)$, and even energies thereafter through $\max(400,H+320)$. Retain only $E>H$ and $0\le J\le\min(\lfloor E\rfloor,\max(70,H+45))$. Every original equation is included. A QR-selected square basis preconditions the equations with Arb arithmetic before conversion to double precision. HiGHS dual simplex minimizes the sum of the nonnegative scaled weights, with a $60$-second time limit per call.

The first three saved supports pass an independent exact construction. At the fourth stage the selected support fails, so the experiment stops increasing the observation count and cutoff. Failure analysis consists of one column-normalized retry, one phase-I solve, and one bounded rational-atom probe. These finite searches make no continuum feasibility claim.

## Exact construction

Write $y'_i=\operatorname{Im}Sz_i$, $m_i=\min(y_i,y'_i)$ and use fixed positive row factors and Cardy column factors

\[
\lambda_i=e^{-60\pi/m_i},\qquad
C(E,J)=\exp\!\left(2\pi\sqrt{30}\,[\sqrt{E+J}+\sqrt{E-J}]\right).
\]

The normalized parity kernel is

\[
\lambda_i C(E,J)\left[\sqrt{y_i}e^{-2\pi y_iE}\cos(2\pi x_iJ)-\sqrt{y'_i}e^{-2\pi y'_iE}\cos(2\pi x'_iJ)\right].
\]

The right-hand side $b$ includes the actual vacuum and every frozen integer contribution. Consequently $Au=b$ is the full sampled crossing system; parity makes its imaginary part zero identically. No isolated vacuum-moment problem replaces it.

[sequence.py](sequence.py) reconstructs the analytic active matrix $A$ and a fresh reserve matrix $B$, with every reserve energy strictly above $H+1$. Arb verifies both inverses and

\[
u_0=A^{-1}b>0.
\]

Choose the largest decimal power $\varepsilon\le10^{-4}$ satisfying the interval inequality

\[
\varepsilon\max_j\left|\frac{(A^{-1}B\mathbf1)_j}{(u_0)_j}\right|<\frac1{100}.
\]

Inserting reserve $\varepsilon\mathbf1$ and replacing the active coefficients by $u=u_0-\varepsilon A^{-1}B\mathbf1$ preserves the equations and positivity. For each active atom in $H<E\le H+1$, the physical per-sign weight is $C_j u_j/c_j$, where $c_j=1$ for $J=0$ and $c_j=2$ otherwise. Its positive integer floor is certified uniquely. If $d_j$ is the removed total physical weight divided by $C_j$, the new reserve is

\[
v=\varepsilon\mathbf1+B^{-1}A_{\mathrm{low}}d>0.
\]

The final identity is exact by this formula. In particular, residual intervals merely containing zero are supplementary checks, not the existence argument. Overlapping active and reserve atoms are combined. The old integer list is retained exactly; its unique parity rows and the support conditions are explicitly asserted. All final real atoms lie strictly above the new cutoff.

For a matrix $D$ of adjustable columns and their positive coefficient vector $w$, define $t_j=C_j e^{-\pi E_j}/M$ and let $\sigma>0$ be the normalized unused cap. The augmented inverse is

\[
\begin{pmatrix}D&0\\t^T&1\end{pmatrix}^{-1}
=\begin{pmatrix}D^{-1}&0\\-t^TD^{-1}&1\end{pmatrix}.
\]

Half the minimum ratio of a positive coordinate $(w,\sigma)$ to the corresponding inverse-row $\ell^1$ bound is a rigorously positive neighborhood radius. Coordinates here are additive perturbations of every normalized crossing right-hand side $\lambda_i b_i^{\mathrm{physical}}$ and the independent cap coordinate divided by $M$. The reported final reserve radius uses $D=B$, the final corrected $v$, and the final cap slack. It is a posteriori; direct positivity of $v$ independently proves the actual rounding step. The prepared candidate also remains capped because its thermal value differs from the final one by at most the recorded rounding total variation, which is much smaller than the final slack.

## Inherited cost

For a signed change of physical parity weights, use

\[
\operatorname{TV}_{1/2}(\eta)=\sum_{E,J}|\eta(E,J)|e^{-\pi E}.
\]

The three changes are measured separately: replacing the preceding tail by $u_0$, inserting the reserve, and flooring the new layer with its exact reserve correction. All figures below are divided by $M$ and are rounded displays of the rigorous intervals in the certificates.

| Stage | Inherited tail replacement | Reserve insertion | Flooring plus correction | Necessary inherited-cost lower bound |
| --- | --- | --- | --- | --- |
| 1 | $1.78297\times10^{-13}$ | $2.64569\times10^{-18}$ | $1.75974\times10^{-163}$ | $1.21993\times10^{-57}$ |
| 2 | $2.63765\times10^{-12}$ | $1.61225\times10^{-17}$ | $5.97085\times10^{-171}$ | $4.87681\times10^{-58}$ |
| 3 | $7.91095\times10^{-9}$ | $5.13031\times10^{-15}$ | $4.49146\times10^{-166}$ | $3.29930\times10^{-58}$ |

The observed inherited replacement is already more than $10^{150}$ times the rounding cost. It grows despite a previous-candidate relative residual of order $10^{-11}$ at each newly added point. The fresh reserve radii vary without a monotone lower bound. These data do not supply summable inherited cost or a stable infinite schedule.

There is also a weak continuum lower bound independent of the chosen repair. For the new point $z=x+iy$, let $y'=\operatorname{Im}Sz$ and $m=\min(y,y')>1/2$. Any signed repair supported strictly above $H$ that removes the old residual obeys

\[
\operatorname{TV}_{1/2}(\eta)\ge
\frac{|R_{\mathrm{old}}(z)|e^{2\pi(m-1/2)H}}{\sqrt y+\sqrt{y'}}.
\]

Indeed, the absolute physical parity kernel is at most $(\sqrt y+\sqrt{y'})e^{-2\pi(m-1/2)H}e^{-\pi E}$ there. The certified lower bounds in the table remain far below the observed costs and do not show cap or reserve exhaustion.

The certificates also compare inherited residuals with sufficient local radii. A ratio above one only means that this sufficient neighborhood test cannot validate that perturbation. It is neither a lower bound on optimal repair cost nor an infeasibility certificate. The normalized flooring budget is less than the final reserve radius by more than $10^{123}$ in every accepted stage; this comparison uses a final-stage radius, as explained above.

## Fourth-stage failure

The saved [fourth support](stage04-active.csv) has $151$ columns. HiGHS reported success, but the [2048-bit support audit](stage04-support-audit.json) and independent $2304$-bit replay prove that its unique exact solution has $93$ positive and $58$ negative coefficients, with no uncertain sign. For example, the normalized coefficient at $(E,J)=(113/4,7)$ is about $-0.0164416$, and at $(43,35)$ about $-9.83854\times10^{11}$. This rigorously excludes a positive solution on that particular square support only.

The [floating diagnostic](stage04-diagnostic.json) explains the discrepancy. On all $16,976$ original grid columns, the original LP vector has full preconditioned residual about $0.05965$. Deleting matrix entries of magnitude at most $10^{-9}$ reduces that residual to about $9.88\times10^{-14}$. There are $2,164,815$ nonzero entries below that threshold, and the returned coefficients amplify their omission. The approximate tail alone has thermal mass about $1.00036M$. These are double-precision diagnostics, not interval certificates.

The bounded retry normalizes each column, adds the relaxed tail constraint $P_{\mathrm{tail}}(1/2)\le M$, and tightens the solver tolerance. This diagnostic constraint omits the fixed prefix contribution; every accepted mathematical certificate instead checks the exact full cap. The retry does not produce a certified support. The phase-I objective is approximately $0.1398583$, with zero cap multiplier. Its output is not an exact separating functional.

[dual_probe.py](dual_probe.py) chooses and saves an explicit [rational functional](stage04-dual.csv) near that floating phase-I dual. The [768-bit probe](stage04-dual-probe.json) proves a positive source value, but also positive values on allowed generators. Two witnesses in the normalized Cardy coordinates are

\[
\begin{aligned}
(E,J)&=(147/4,19):&\quad \lambda\cdot f(E,J)&\approx3.76526\times10^{-15}>0,\\
(E,J)&=(225/8,0):&\quad \lambda\cdot f(E,J)&\approx0.277183>0.
\end{aligned}
\]

The first lies on the original quarter-unit grid; the second is an off-grid allowed atom above $H=28$. Thus this particular candidate functional fails both exact finite-grid and continuum separation. Its robust off-grid failure also illustrates why a grid-only dual would require a continuum check. Nothing here proves that another separator cannot exist. No positive $151$-row continuation and no continuum exclusion for the frozen prefix is established.

## Reproduction

The mathematical verifier is independent of HiGHS discovery. From the repository root, use an existing or new temporary output directory:

```sh
task_replay=$(mktemp -d)
unit=research/modular-bootstrap-kappa-bound-2/work/prefix-sequence
for stage in 1 2 3; do
    uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 \
        python "$unit/sequence.py" --stage "$stage" --output-dir "$task_replay"
done
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 \
    python "$unit/failure.py" --output-dir "$task_replay"
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 \
    python "$unit/dual_probe.py" --output-dir "$task_replay"
```

These commands read the frozen input chain and saved discovery support from this directory, writing only new outputs to the temporary directory. At $2048$ bits, prefix and tail CSV bytes and all mathematical certificate fields reproduce; `elapsed_seconds` is timing metadata. For the accepted-stage higher-precision check, add `--precision 2304`; compare prefix bytes, exact support, overlapping tail balls, and quantitative interval agreement rather than demanding identical higher-precision ball strings. The support audit accepts the same precision option. The dual probe runs at $768$ bits from the saved rational-functional construction.

The optional command `python "$unit/diagnose.py" --output-dir "$task_replay"`, with the same `uv run` dependencies, repeats the two bounded floating LP trials. Their outputs can depend on numerical-library details and are not needed for the exact primal or failed-support proof. The saved `stageNN-search.json` records and the `discovery_scaled_weight` columns are historical support discovery only; exact values are reconstructed by the verifier. `sequence.py --stage <stage> --discover` reruns discovery and writes to this experiment directory, so use it only in a scratch copy. No discovery rerun is necessary for the proof.

Each certificate binds all its active support, reserve, sample, selection, prefix, and tail artifacts, the verifier, the shared numerical kernel, and the preceding input chain. The immutable starting hashes are checked by the verifier. Source binding is enforced when loading accepted states. CSV files retain their original CRLF bytes under the local [.gitattributes](.gitattributes). Current verifier SHA-256 values are:

* [sequence.py](sequence.py): `f1b4b9c6277dcb1704221272fcf72d6361c29c09fd6f80e8791e044f0942184e`.
* [failure.py](failure.py): `a717a068dfc55ac9d05be2cc3f649a9121c66ef54b251c4486d41d9e1fa4f46e`.
* [diagnose.py](diagnose.py): `207e924a3a687b7d04bdcef3d145e7f1aade0a69a849ab5d921ac21a1b3e3732`.
* [dual_probe.py](dual_probe.py): `12a4e47527031238c355eb970175685e233b5aca9d6f68a90a43c6e20f781d02`.

The [independent review](review.md) records the mathematical audit, higher-precision replay, and strict finite-pool maximum checks. The complementary [inherited-jet analysis](../inherited-jet/README.md) studies why rounding control alone need not control a newly observed residual; its separate policy-specific obstruction is not an exclusion of this finite-prefix construction.
