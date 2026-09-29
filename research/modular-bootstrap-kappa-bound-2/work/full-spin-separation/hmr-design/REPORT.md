# Finite-charge HMR completion diagnostic

Date: 2026-09-29. This bounded experiment evaluates the exact finite-charge HMR kernels at \(A=100\), \(c=2401\), then compares their action with the explicit endpoint pair in [the design report](../design/REPORT.md). The two sampled requirements for a positive thermal completion coefficient are incompatible by approximately \(22452.77\) natural-log units. This is an **uncertified finite-charge numerical diagnostic**, not a new gap theorem or a certified exclusion of this candidate.

The refined computation took about 328 seconds; the first computation took about 167 seconds. No further kernel runs were used. The sign pattern and large ratio conflict are recorded below together with the observed quadrature differences.

## Exact input and finite-charge scope

The [sampler](sample.py) uses all rational data from [round 21](../../upper-bound-audit/source/round-21.md), in the normalization of the [audited family](../../upper-bound-audit/REPORT.md): all six shape centers and widths, the six strengths, three strength scalings, their ceiling prescription, the common \(\gamma=113703/10^7\), both complementary channels, and all three positive family weights.

At this chosen charge the exact ceilings are

\[
(m_{i1},\ldots,m_{i6})=(1,1,1,1,1,1),\qquad M_i=6
\quad(i=1,2,3).
\]

Hence the three kernel families coincide, despite their distinct positive external weights. The two auxiliary dimensions are \(d_0=318.125\), \(d_1=319.625\). The family weights are retained in the saved record; their sum cancels exactly when dividing the common action by its complete vacuum action. This finite-charge ceiling vector lies outside the narrow asymptotic strength boxes. In particular, the existence of an all-large-charge positivity theorem supplies no sign guarantee for this particular charge.

For each channel, the five \({}_3F_2\) functions are evaluated numerically with their exact parameters from the [Barnes record](../../upper-bound-audit/barnes/PROOF.md). No large-parameter replacement \({}_3F_2\approx1\) is made. The \(\widetilde\alpha\) kernel is mixed with the beta kernel using \(8\gamma d_k\). The common scale is \(X(d_0)\), with the factor \(X(d_k)/X(d_0)\) retained in the other channel.

The branch and gamma normalization were independently checked against the [archived HMR formulas](../../upper-bound-audit/source/hmr-1905.01319v2.html); see [kernel-review.md](kernel-review.md). In particular, the upper-plane square root is \(\sqrt z\sqrt{z-1}\), which is negative on the negative-real boundary used to obtain \(Q\). Replacing it by the principal square root of \(z(z-1)\) there would reverse the real-kernel sign.

## Contour implementation

The sampler implements the exact finite-contour identity in [swapping.md](../../upper-bound-audit/swapping.md):

\[
\begin{aligned}
\omega_k(F_\Delta)={}&[1+(-1)^k\cos(2\pi(\Delta-c/8))]
\int_{z_0}^{1}Q_k(z)f_\Delta(z)\,dz\\
&-\int_0^{z_0}Q_k(1-z)f_\Delta(z)\,dz
+\operatorname{Re}\int_\Gamma R_k(z)f_\Delta(z)\,dz.
\end{aligned}
\]

Both real integrals use thermal coordinate \(u=K(1-z)/K(z)\), with the exact theta-function Jacobian. This resolves saddles exponentially close to \(z=1\) better than a uniform real-\(z\) grid. The complex arc is the lambda image of \(\tau=x+iu_0\), \(0\le x\le1\), using

\[
\frac{dz}{d\tau}=\pi i z(1-z)\theta_3(\tau)^4.
\]

Primary actions use \(z_0=0.1067\); the vacuum uses \(z_0=0.8933\). Each corresponding \(u_0\) exceeds one half, so both arcs remain on the upper \(z\)-plane sheet. Choosing a separate vacuum contour avoids artificial exponentially large cancellation associated with the primary contour.

The complete vacuum is evaluated with \((1-e^{2\pi i\tau})^2\), retaining \(F_0-2F_1+F_2\) exactly. The common cosine factor is unchanged by these integer dimension shifts. Intended complementary-channel zeros are also set exactly: if twice \(\Delta-c/8\) is an integer, the cosine is assigned its exact sign. This prevents a tiny floating cosine residual from contaminating a channel-zero sample by the exponentially larger other channel.

Two quadrature settings were run:

| Record | Decimal working precision | Gauss order per real panel | Complex-arc order |
| --- | ---: | ---: | ---: |
| [First output](sample-20.json) | 60 | 20 | 60 |
| [Refined output](sample-28.json) | 70 | 28 | 84 |

The refinement also split the small-\(u\) real panels more finely to resolve the tail saddles, and added the high-energy samples. Both runs truncate the first real integral at \(u=0.03\). The second real integral ends at \(u=u_0+20\) for primaries and \(u=24\) for the vacuum. No rigorous quadrature or omitted-tail enclosure was computed. Working precision is therefore not an accuracy certificate.

## Computed action

Write \(\Omega=\omega_0+\omega_1\), and normalize

\[
H(E)=\frac{\Omega(F_{E+2A})}{\Omega(F_{\rm vac})}.
\]

The refined complete vacuum is positive, with

\[
\log\bigl(\Omega(F_{\rm vac})/X(d_0)\bigr)
\simeq291.9721629966.
\]

Selected refined values are:

| \(E\) | Sign of \(H(E)\) | \(\log|H(E)|\) |
| ---: | :---: | ---: |
| 80.38 | + | −1589.395936729 |
| 100 | − | −1780.935130278 |
| 200 | + | −2680.892952275 |
| 1000 | + | −5850.813339566 |
| 10000 | + | −18018.031861550 |
| 81812.02 | + | −51119.841030210 |
| 82219.625 | + | −51373.435698366 |

Twenty nearby gap samples are included in the saved output, together with the three pieces of each complementary channel. The observed negative action at \(E=100\) is another reason not to identify this finite-charge diagnostic with the all-large-charge positive thermal functional used in the theorem.

The two quadrature settings agree in sign at all 26 common samples. Their complete-vacuum logarithms differ by about \(0.00126261636\). The **unnormalized** action logarithm at \(E=100\) changes by less than \(9\times10^{-20}\); its normalized difference is essentially the common vacuum-normalization change. At \(E=80.38\), the unnormalized logarithmic change is about \(1.04\times10^{-8}\). The largest normalized logarithmic change among common samples is about \(0.08113\), at \(E=10000\). Thus the recorded output must not be read as a uniformly high-accuracy table.

The new tail points have no second quadrature-order evaluation. As an independent normalization diagnostic, [compare.py](compare.py) compares them with the fixed-charge local Bessel model derived in [tail-repair.md](../tail-repair.md), using \(D_k=8A+4k+2\) and retaining both complementary channels. At the decisive point \(E=82219.625\), the logarithmic difference is approximately \(8.84\times10^{-5}\). The corresponding warm-endpoint samples have differences near \(0.108\), and are less well resolved. These comparisons are asymptotic diagnostics, not certified finite-energy remainder estimates.

## Completion coefficient conflict

Use the exact endpoint pair from [the design report](../design/REPORT.md), with cold endpoint \(r_c=0.1\), warm endpoint \(r_w=0.15\), normalized vacuum \(-1\), and

\[
F(E,J)=\frac{-a_c(E,J)+\epsilon a_w(E,J)}{1-\epsilon},
\qquad
\epsilon=640\frac{K_w}{K_c}
\exp[(d_w-t_c)100A].
\]

Here \(a_r=\mathcal A_r/K_r\), \(d_w=\pi r_w\), and \(t_c=\pi r_c/(1+r_c^2)\). At \(A=100\), \(\log\epsilon\simeq-6643.945293424\). Its nonnegativity on the entire physical band \(80.38\le E\le10000\) is proved separately in the linked report; its negative tail is also explicit.

The comparison uses the exact endpoint formula in logarithmic arithmetic. At the sampled point \((E,J)=(100,0)\),

\[
F>0,\qquad \log F\simeq-23825.824898981,
\qquad H<0.
\]

Thus nonnegativity of \(F+\lambda H\) there requires, numerically,

\[
\log\lambda\le-22044.889768702.
\tag{1}
\]

The large-energy scale was selected from the exact fixed-charge tail normalization. For \(r_c=0.1\), the channel-one ratio saddle is near \(8\pi^2(A+3/4)/t_c^2\). The nearby value \(E=82219.625\) belongs to \(A+5/8+\mathbb Z\), where channel zero vanishes exactly. At this energy and \(J=3\),

\[
F<0,\qquad \log|F|\simeq-50965.557413748,
\qquad H>0.
\]

The same nonnegativity requirement now gives

\[
\log\lambda\ge407.878284617.
\tag{2}
\]

The difference between (2) and (1) is approximately

\[
\boxed{22452.768053320.}
\]

Common vacuum normalization cancels from this difference. The numerical conflict is therefore far larger than the observed vacuum normalization change, the matched action differences, and the local tail-model discrepancy. Nevertheless, without interval control of the exact integrals, it remains a numerical necessary-condition conflict for this selected finite-charge pair. It is not a proof that every angular separator fails thermal completion, or a universal obstruction to improving κ.

## Reproduction and boundary

The [comparison output](comparison.json) records every common quadrature comparison, the endpoint pair at each sampled energy and spins zero and three, the local Bessel comparisons, and the most restrictive sampled upper and lower requirements on \(\lambda\). The script prints output only.

From the repository root:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/hmr-design/sample.py --A 100 --order 20 --digits 60 --legacy-grid
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/hmr-design/sample.py --A 100 --order 28 --digits 70
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/hmr-design/compare.py
```

The first saved run predates the added tail samples and fine small-\(u\) panels; `--legacy-grid` restores its real-panel placement for reproducing its common samples. A replay with that flag also prints the subsequently added tail samples, which were absent from the original first output. The actual original stdout files were preserved.

The exact kernel formulas, square-root branch, channel normalization, complete vacuum, finite-contour identity, and fixed-charge asymptotic constants have separate analytic checks. The numerical integrals and their finite truncations do not have interval error certificates. No sufficiently-large charge threshold is inferred from \(A=100\), no all-energy or all-spin sign is inferred from the HMR samples, and no κ bound is changed.

The independent [diagnostic review](review.md) passes the formula implementation and comparison logic, replays the saved-output comparison, and retains all of these numerical limitations.
