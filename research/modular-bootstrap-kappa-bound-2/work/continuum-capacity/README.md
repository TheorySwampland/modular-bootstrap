# Continuum capacity diagnostic

This bounded experiment certifies a **60.0689789% correction** of the next unfitted full $S$-crossing residual, improving the previous 46.9436631% witness. It preserves all 28 integer prefix rows below cutoff $28$ and all 150 old full crossing equations. The additional observation is $z_*=5/64+i$. Neither a full 151-equation continuation nor a continuum exclusion has been established.

The final tail has 442 positive real parity columns, with energies from $1793/64$ to $120$. At 2048-bit precision the analytic verifier proves

| Quantity | Certified bound |
| --- | --- |
| Correction fraction $\theta$ | $0.6006897890378766795366752778326785578521\ \pm 8.17\,10^{-41}$ |
| Unfitted physical residual $R(z_*)$ | $(-2.187247,-2.187246)\,10^{70}$ |
| Unfitted relative residual | $(-3.011258,-3.011257)\,10^{-12}$ |
| Thermal cap slack | $>5.86739\,10^{139}$ |
| Weighted total variation divided by $M$ | $(1.9997999,1.9998001)$ |
| Old-row crossing reserve radius | $>6.58202\,10^{-22}$ |
| Old-row-plus-cap reserve radius | $>1.61794\,10^{-25}$ |

The full intervals are authoritative in [partial-certificate.json](partial-certificate.json). The physical residual remains large. The relative residual uses the larger of the two vacuum terms as denominator; it does not measure an absolute crossing error.

The movement cost is $\int e^{-\pi E}|d\nu-d\nu_0|$, including all changed atom locations, relative to the original stage-3 tail. Its value is almost $2M$, so this witness does **not** establish a low-cost inherited-residual correction or a summable continuation schedule. Convex mixtures with the original tail give proportionally smaller positive correction and movement, but not the same 60.07% correction at arbitrarily small cost.

## Fixed problem

The source is the exact integer prefix and analytic positive tail of [prefix-sequence stage 3](../prefix-sequence/README.md). Its prefix has the unit pin $(E,J,d)=(6,0,1)$, $a=30$, and gap $6$. The [151-point manifest](../prefix-sequence/stage04-sample.json) contains all 150 old points followed by $z_*$. All tail atoms in this experiment have rational energy $E>28$, integer spin $0\leq J\leq E$, and a positive real total parity weight. For $J>0$, half that total weight is assigned to each sign of $J$.

Write $k_i(E,J)$ for the full physical parity crossing kernel and use the exact positive row factor

\[
\lambda_i=\exp\!\left(-\frac{60\pi}{\min(y_i,y_i')}\right),
\qquad z_i'=Sz_i.
\]

The normalized tail target is $\beta_i=-\lambda_i R_{I_{28}}(z_i)$. With $\nu_0$ the stage-3 tail, the positive new-row deficit is

\[
\delta=\beta_*-\int\lambda_*k_*\,d\nu_0
\in (2.37879236156122,2.37879236156123)\,10^{-12}.
\]

For an old-row-exact tail $\nu$, its correction fraction is

\[
\theta(\nu)=1-\frac{R_{I_{28}+\nu}(z_*)}{R_{I_{28}+\nu_0}(z_*)}.
\]

Thus $\theta=1$ solves the new row. A positive witness with $\theta>1$ could be mixed with $\nu_0$ to solve it while preserving positivity and every old row. A positive witness with $0<\theta<1$ proves only a lower bound on capacity.

## Conditional capacity

The retained $2i$ equation fixes the positive anchor moment

\[
\int q(E)\,d\nu=A,
\quad q(E)=e^{-\pi E}(1-2e^{-3\pi E}),
\quad A=\sqrt2(V(2i)-V(i/2))-P_{I_{28}}(1/2)+2P_{I_{28}}(2).
\]

Consequently $p=q\nu/A$ is a probability measure. The compactified feature is $g_i=A\lambda_i k_i/q$; each nonanchor feature tends uniformly to zero as $E\to\infty$, including all allowed integer spins. The anchor feature is constant. The [previous capacity criterion](../prefix-rescue/dual.md) distinguishes the closed conditional capacity from actual strict finite tails: a strict upper bound below one excludes continuation, while a strict lower bound above one implies a finite continuation using the old positive reserve. Equality at one alone does not settle attainment.

For a rational row functional $\ell$, define $\Phi(E,J)=\ell\cdot g(E,J)$. If $\ell_*>0$ and a rigorous bound $\Phi\leq H$ holds for every pure strict tail atom, then

\[
\theta\leq 1+\frac{H-\ell\cdot\beta}{\ell_*\delta}.
\]

The exact same anchor equation also supplies a uniform strict thermal cap for any positive tail above $28$. The verifier nevertheless checks the full cap directly, including the frozen prefix. Its common cap is

\[
M=\frac{\sqrt2(V(2i)-V(i/2))}{1-2e^{-18\pi}}.
\]

## Bounded discovery

[search.py](search.py) first tested double-precision LP formulations on a prescribed finite mesh. Both an inequality formulation and an explicit feasible primal basis encountered numerical solver failure. Small-entry dropping and subsequent large primal violations make those attempts inconclusive even for the finite LP.

[precise.py](precise.py) instead starts from the previously certified [46.94% partial tail](../prefix-rescue/README.md). It builds the actual kernels at 1024 bits, eliminates the old equations in relative weight coordinates, and applies a bounded revised simplex method on 13,227 actual columns. Its matrix entries are midpoint approximations, so its output is discovery data rather than a rigorous LP optimum. No small matrix entries are dropped. The only finite upper bounds are the exact bounds on removal of an existing positive coefficient; new positive columns have no artificial upper bound.

The prescribed mesh combines $28+k/64$ for $1\leq k\leq8$, odd eighths through $511/8$, quarters through $40$, integer energies through $128$, and the existing support. Every allowed nonnegative integer spin is included up to $\min(\lfloor E\rfloor,70)$. This finite search is not a continuum truncation theorem.

The run used 300 initial Dantzig pivots, a 240-second continuation of the same basis, and one final 180-second continuation with Devex pricing. The last change addressed the relative scaling of existing columns; it did not enlarge the mesh. A final checkpoint and the exact rational active CSV are retained for inspection. Runtime-limited discovery need not reproduce the identical last basis on another machine. The analytic certificate below is deterministic and does not rerun discovery.

## Analytic certificate

[certify.py](certify.py) reads the exact rational scaled coefficients in [precise-active.csv](precise-active.csv). With $C_j=\exp(2\pi\sqrt{30}(\sqrt{E_j+J_j}+\sqrt{E_j-J_j}))$, let $A_{ij}=\lambda_i C_j k_i(E_j,J_j)$. The certificate fixes every nonbasis coefficient $u_F$ to its exact CSV rational and defines the remaining coefficients by

\[
u_B=A_B^{-1}(\beta-A_Fu_F),\qquad w_j=C_j u_j.
\]

Arb proves that the basis is invertible, all $w_j$ are strictly positive, and the total thermal mass is strictly below $M$. The old equations hold by this analytic definition. The displayed CSV intervals enclose these exact real weights; their decimal centers are not the definition. The source and every authoritative input/output CSV are SHA-256 bound in [partial-certificate.json](partial-certificate.json).

The reported reserve is a sufficient neighborhood in the 150 normalized crossing coordinates and the thermal-cap coordinate normalized by $M$. Keeping the nonbasis atoms fixed, if $r_j=\sum_i|(A_B^{-1})_{ji}|$, its crossing part is $\frac12\min_j u_j/r_j$. The cap part also bounds the induced thermal change, and the reported radius is the smaller of the two. It is a radius for the old 150-row fiber, not a certified inverse for the new observation.

## Scalar continuum test

[bound.py](bound.py) implements a separate scalar functional diagnostic. It combines terms with identical exponential rate before taking absolute values. On a compact energy cell it uses Taylor coefficients, the Bernstein range enclosure, and a rigorous exponential remainder. Beyond a chosen energy cutoff it uses a uniform exponential envelope that includes every spin. This avoids coordinatewise interval boxes that erase cancellations among rows.

The supplied [failed-functional.csv](failed-functional.csv) is rigorously rejected by [failed-functional-diagnostic.json](failed-functional-diagnostic.json). The strict pure atom $(E,J)=(1793/64,22)$, given its positive anchor-exact weight $A/q(E)$, has

\[
\Phi(E,J)>1.47368703453545\times10^{52},
\qquad \ell\cdot\beta<0.825959.
\]

That atom already belongs to the discovery mesh. It proves that the bounded Dantzig run did not reach dual feasibility; it is not an omitted-spin or omitted-energy counterexample to a finished LP optimum. The atom itself does not preserve the other old moments, so it does not prove that conditional capacity exceeds one. The test yields no continuum upper bound and excludes neither the frozen prefix nor the target problem.

The final Devex functional is retained separately in [functional.csv](functional.csv). Its [diagnostic](final-functional-diagnostic.json) is also negative: a strict spin-zero atom at $E=32387181728157/1099511627776$ gives a value greater than $4.08847\,10^{40}$ against a source smaller than $0.750117$. The all-spin exterior bound above energy $128$ is negative. The compact part, rather than the exterior, prevents this particular functional from giving a useful upper bound.

## Replay

From the repository root, run the authoritative analytic reconstruction into a temporary directory:

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/continuum-capacity/certify.py --partial --output-dir <temporary-directory>
```

Replay the rejected functional independently:

```sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/continuum-capacity/bound.py --functional research/modular-bootstrap-kappa-bound-2/work/continuum-capacity/failed-functional.csv --scan-energy 128 --scan-spin 64 --critical-limit 24 --try-exclusion --output <temporary-json>
```

For the final functional diagnostic, use `functional.csv` in place of `failed-functional.csv` and omit `--scan-energy 128 --scan-spin 64 --critical-limit 24`; the saved final diagnostic used the default scan.

The scripts print their mathematical status and bind their own source. The authoritative analytic verifier SHA-256 is `ce4f01bddecf320f0eddc4709bd807b1cd5da67522e7a892b19a343232533036`; its exact active-input CSV SHA-256 is `6e070cd2d4478d1713c9e4a58b3289ea39e201e119ac69441ddb93719c3f70ce`. Elapsed times are not mathematical certificate fields. Independent reviews are [review.md](review.md) and [bound-review.md](bound-review.md). The former independently reconstructs the final weights at 3072 bits using complex-exponential kernels and a different positive row normalization.
