# Correlated rounding and integer energy motion

At \(a=30\), gap \(b=6\), every floor-or-ceiling rounding of a saved 147-column positive real tail can be corrected by moving its integer degeneracy blocks through less than \(1.000001\times10^{-145}\) in energy. For each of the \(2^{147}\) rounding choices, a unique nearby entirely integer finite spectrum satisfies all 147 saved full \(S\)-crossing observations exactly. The old integer prefix, exact unit gap pin, purity, and thermal cap are retained.

This is a finite constructive result. Every candidate in the certified boxes still fails one specified unfitted crossing equation by more than \(9.6349\times10^{73}\). There is no full modular spectrum or fixed-\(a\), all-accuracy theorem here.

The improvement comes from the actual set of rounding residuals. Its image under the energy correction map is about fourteen orders smaller than the generic inverse-norm bound applied even to the particular floor residual. Independent randomization is unnecessary for this finite example: all rounding patterns work. The companion [cell analysis](cell-bias.md) proves why a different tempting mechanism, sign-definite higher-moment local quadrature without a crossing-only correction, cannot finish exact modularity.

## Fixed input and integer output

The immutable input is the positive real continuation in [prefix continuation](../prefix-continuation/README.md):

* `../prefix-continuation/stage147-active.csv`, SHA-256 `664e9fb0a3d401dc5eba07227a298226dfc6463d1515cfe2d62bd23cb6dcd8f6`;
* `../prefix-continuation/stage147-sample.json`, SHA-256 `7ff46e0e18f468f4f238fe246dfa183a49965de8746043d31d558c4f8d7e4859`;
* `../prefix-numerics/frozen24-prefix.csv`, SHA-256 `562257e31058b1d913cfe99a70c7c5e57f639b8dbb2291aeb8d90b589899b3cf`.

The floating coefficient column is ignored. The exact 147-equation real system is rebuilt at 2,048-bit Arb precision. Every exact per-sign coefficient is strictly between two consecutive integers, and its floor is certified uniquely. The minimum floor exceeds \(2.0375\times10^{145}\).

The nine old prefix rows remain fixed. The tail has 147 parity rows, or 286 signed support points. Each tail row retains its integer spin, and opposite signs retain equal integer multiplicities. The tail's initial distance from both the protected prefix cutoff and the purity boundary is at least \(3/4\). Its energy moves are far smaller than that margin. The scalar unit atom at \(E=6\) is untouched.

[integer-motion.csv](integer-motion.csv) records the floor multiplicities, rational base energies, and a displayed outward displacement enclosure. The floor spectrum's energies are defined as the unique exact sampled root in the smaller cube whose exact dyadic radius is stored as `exact_energy_box_radius_rational` in [the certificate](motion-certificate.json). Any subset of the per-sign floors may instead be increased by one; that same certified cube contains a unique root for each such pattern. The CSV's coarse displayed balls are enclosures only, and no additional uniqueness claim is made on their entire displayed width.

## Residual shape

Use the same fixed sample scaling as the original continuation. Let \(K_j\in\mathbb R^{147}\) be the column of the scaled full crossing kernel at \((E_j,J_j)\), with total physical pair weight one. The exact real tail has weights \(w_j\), and let

\[
g_j=\begin{cases}1,&J_j=0,\\2,&J_j>0,\end{cases}
\qquad
N_j=g_j\lfloor w_j/g_j\rfloor,
\qquad
\delta_j=w_j-N_j\in(0,g_j).
\tag{1}
\]

For independent choices \(\epsilon_j\in\{0,1\}\), the new total multiplicity is \(N_j+g_j\epsilon_j\). At the original energies its residual is exactly

\[
r_\epsilon=K(g\epsilon-\delta).
\tag{2}
\]

Consequently, all rounding residuals lie in the particular zonotope

\[
\mathcal Z=K\operatorname{diag}(g_j)[-1,1]^{147}.
\tag{3}
\]

Let \(J\) be the energy Jacobian of the floor candidate. Its column is

\[
J_j=N_j\partial_EK(E_j,J_j).
\tag{4}
\]

The certificate solves for \(J^{-1}\) with Arb and takes its entrywise exact dyadic midpoint as the fixed real preconditioner \(B\). Define

\[
\beta_0=\|Br_0\|_\infty,
\qquad
\beta_{\mathcal Z}=\|BK\operatorname{diag}(g_j)\|_{\infty\to\infty}.
\tag{5}
\]

These use the actual residual and its physical rounding directions. They do not replace the residual by an arbitrary vector of the same norm. Arb certifies

| Quantity | Certified upper bound |
| --- | ---: |
| Actual floor predictor \(\beta_0\) | \(3.671\times10^{-147}\) |
| Every-rounding predictor \(\beta_{\mathcal Z}\) | \(3.032\times10^{-146}\) |
| Generic estimate \(\|B\|\,\|r_0\|\) | \(5.446\times10^{-132}\) |
| Common outward energy radius | \(1.000001\times10^{-145}\) |
| Uniform nonlinear contraction | \(7.129\times10^{-126}\) |
| Uniform self-map slack in energy | greater than \(6.968\times10^{-146}\) |
| Remaining \(P(1/2)\) cap slack | greater than \(5.8673\times10^{139}\) |

The ratio of the generic estimate to the actual floor predictor is about \(1.484\times10^{15}\). The comparison with \(\beta_{\mathcal Z}\) proves that this is not solely a lucky alignment of one fractional coefficient vector. It identifies favorable residual geometry for this saved finite physical system. It supplies no uniform estimate as the number or placement of observations changes.

## Nonlinear validation

Let \(F_\epsilon(h)\) be the scaled crossing residual after changing every tail energy from \(E_j\) to \(E_j+h_j\), with multiplicities \(N_j+g_j\epsilon_j\). The protected prefix and vacuum remain fixed. Take the nominal radius \(10^{-145}\); Arb's symmetric ball has a slightly larger exact dyadic radius \(r\), and every estimate uses that outward radius.

The validator encloses the energy Jacobian of the floor spectrum throughout \(\|h\|_\infty\le r\). Exponential differences are evaluated with `expm1`, so no small displacement is lost by subtracting two nearly equal exponentials. If \(J_0(h)=DF_0(h)\), then

\[
DF_\epsilon(h)
=J_0(h)+J_0(h)\operatorname{diag}\left({g_j\epsilon_j\over N_j}\right).
\tag{6}
\]

The code bounds

\[
\begin{aligned}
q_0&\ge\sup_{\|h\|_\infty\le r}\|I-BJ_0(h)\|,\\
q_1&\ge\sup_{\|h\|_\infty\le r}
\left\|BJ_0(h)\operatorname{diag}(g_j/N_j)\right\|.
\end{aligned}
\tag{7}
\]

Multiplication of the second matrix's columns by \(\epsilon_j\in\{0,1\}\) cannot increase its row-sum norm. Thus \(q=q_0+q_1\) bounds every pattern's contraction matrix. The ceiling contribution is below \(4.908\times10^{-146}\), and the total satisfies the table's bound. The verified inequalities are

\[
\boxed{q<1,\qquad \beta_{\mathcal Z}+qr<r.}
\tag{8}
\]

The map \(h\mapsto h-BF_\epsilon(h)\) is therefore a contraction from the closed energy cube to itself. Also \(\|I-BJ\|<1\) at its center, so the square matrix \(B\) is invertible. Banach's theorem gives a unique fixed point, and invertibility makes it an exact zero of all 147 original equations. This is an existence certificate for exact real energies, rather than a small numerical residual treated as equality.

The row scale is fixed and nonzero, so a zero of the scaled equations is a zero of the original equations. Parity makes the imaginary crossing equations vanish identically. Every primary remains pure and above the frozen prefix.

## Physical budget

For every point in every certified energy box, positivity and the worst ceiling choice give

\[
P(1/2)
\le P_{\rm prefix}(1/2)
 +e^{\pi r}\sum_j(N_j+g_j)e^{-\pi E_j}
<M_{30,6,2}(0).
\tag{9}
\]

The right-hand side's strict slack is included in the table. The cap itself is approximately \(1.06216\times10^{164}\). The energy-motion cost in the thermal transport metric is bounded by

\[
(e^{\pi r}-1)\sum_j(N_j+g_j)e^{-\pi E_j},
\tag{10}
\]

which the certificate records separately from the coordinate displacement. The available margin is the actual saved spectrum's multiplicity and cap, not an invented uniform density reserve. Multiplicities cannot turn negative because they remain fixed positive integers throughout each energy motion.

A substantially sharper transport estimate uses the actual predictors. Let \(p_\epsilon=-BF_\epsilon(0)\) and \(\gamma_i=\sum_j|[BK\operatorname{diag}(g)]_{ij}|\). Then \(|p_{\epsilon,i}|\le\gamma_i\), and the fixed point obeys \(\|h_\epsilon-p_\epsilon\|_\infty\le qr\). Its thermal transport from the corresponding rounded base spectrum is therefore at most

\[
\sum_i(N_i+g_i)e^{-\pi E_i}(e^{\pi\gamma_i}-1)
+e^{\pi\beta_{\mathcal Z}}(e^{\pi qr}-1)
\sum_i(N_i+g_i)e^{-\pi E_i}.
\tag{10a}
\]

This bound is below \(0.013955\) for **every** rounding pattern. For the floor pattern, replacing \(\gamma_i\) in the first term by its actual predictor coordinate gives a bound below \(0.001501\). The nonlinear second term is below \(2.379\times10^{-106}\). These are costs in the \(P(1/2)\) transport metric, not relative errors; they are directly comparable with the remaining cap slack above \(5.8673\times10^{139}\). Thus the small energy preimage also has a small physical thermal cost.

## Randomization diagnostic

If a floor is raised with probability \(\delta_j/g_j\), independently over the columns, then \(\mathbb E r_\epsilon=0\). For \(L=BK\operatorname{diag}(g_j)\), the linear predictor covariance is

\[
\operatorname{Cov}(Br_\epsilon)
=L\operatorname{diag}\left[p_j(1-p_j)\right]L^T,
\qquad p_j=\delta_j/g_j.
\tag{11}
\]

Hence each predictor coordinate has standard deviation at most one half of the corresponding row's Euclidean norm. The maximum of these bounds is below \(1.179\times10^{-146}\). This is a covariance statement for the fixed linear preconditioner, not a claim about the distribution of exact nonlinear roots.

For this finite instance, the stronger deterministic zonotope validation already covers every outcome. Randomization produces no additional existence gain. To use it through all accuracies, one would need corresponding bounds for the changing physical Jacobians and the accumulated inherited residuals; the finite covariance formula does not establish those bounds.

## Remaining crossing error

The fixed rational holdout

\[
z_{\rm test}=\frac{31}{256}+i\frac{359}{384}
\]

is absent from the fitted manifest. Direct interval evaluation permits every energy in the common box and every total multiplicity between its floor and ceiling. It certifies throughout that larger family

\[
R(z_{\rm test})>9.6349\times10^{73},\qquad
{R(z_{\rm test})\over\max(V(z_{\rm test}),V(Sz_{\rm test}))}
>7.1632\times10^{-13}.
\tag{12}
\]

Thus rounding and its nonlinear correction contribute negligibly to this inherited failure. Adding observations and controlling the resulting interpolation error, rather than selecting a better random rounding pattern on this support, is the unresolved step for this candidate.

The finite result proves a useful distinction: a large inverse norm does not by itself describe the cost of actual integer rounding, but favorable rounding directions do not control an unfitted crossing residual. The [sign-definite cell obstruction](cell-bias.md) likewise distinguishes high-order primary approximation from a crossing-only correction. Neither result establishes an all-stage hierarchy at fixed \(a\).

## Reproduction

From the repository root:

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/correlated-integerization/certify_motion.py --output-dir /tmp/modular-correlated-motion-replay
```

The validator defaults to 2,048 bits; `--precision 2304` provides a separate higher-precision replay. It checks immutable input hashes, suppresses imported bytecode writes, and only writes to the requested output directory. The certificate binds the verifier source, supporting immutable source, input data, and integer CSV. The default execution takes about six seconds on the shared environment.

The [independent review](review.md) passed, including a 2,560-bit replay with complex kernels, separately expanded signed spins, an independent vacuum formula, and an independent audit of the cell-bias theorem. The final review verified the exact radius export and both thermal transport bounds.
