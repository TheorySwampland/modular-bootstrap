# Adaptive full crossing diagnostic

At \(a=30\), \(\kappa=1/5\), an explicit finite integer candidate now satisfies **121 specified full-\(S\) equations with absolute reduced-partition residual below \(1.2\times10^{-32}\)**. It also satisfies the exact thermal cap \(P(1/2)<M_{30,6,2}(0)\). On a separate 1,600-point rational grid inside \([0,1/8]\times[7/8,9/8]\), its largest vacuum-relative residual is below \(2.8\times10^{-9}\). These are meaningful improvements over the initial local fit, but the same holdout grid contains absolute errors above \(10^{83}\). The candidate is not a modular spectrum and does not improve a \(\kappa\) bound.

The canonical local data are [the exact integer CSV](adaptivepc121-integer.csv), [the rational sample manifest](adaptivepc121-sample.json), and [the Arb certificate](adaptivepc121-certificate.json). A separate [review](review.md) reconstructs the partition function through independent complex arithmetic, expands the two spin signs separately, and checks the numerical and spectral claims.

## Result

All reported residuals concern \(R(z)=F(z)-F(-1/z)\), including the unique vacuum and a scalar of multiplicity one at the exact finite gap \(E=6\). Imaginary residuals vanish identically because opposite spins have equal integer multiplicities. Parity is a search restriction, not a target requirement.

| Candidate | Fitted equation count | Largest fitted absolute residual | Largest separate-grid vacuum-relative residual |
| --- | ---: | ---: | ---: |
| Initial local fit | 21 | \(<2.4\times10^{-45}\) | \(<0.258\) |
| Intermediate adaptive fit | 56 | \(<3.1\times10^{-37}\) | \(<8.1\times10^{-5}\) |
| Final adaptive fit | 121 | \(<1.2\times10^{-32}\) | \(<2.8\times10^{-9}\) |

The fitted local equations contain the thermal anchor \(z=2i\); every other point is in \([0,1/8]\times[7/8,9/8]\). None lies on the unit semicircle, where this parity ansatz would make crossing tautological. The baseline uses 20 tensor-grid points plus the anchor. The subsequent search first doubles the sampled heights, then inserts separated points with the largest residual on a fixed 800-point selection grid.

The final candidate has 122 CSV rows, representing 236 signed-spin primary points including the unit pin. Its 121 bulk columns have energies between \(93/4\) and \(120\), absolute spin at most 21, and per-sign multiplicities of at most 328 decimal digits. Every state obeys \(E\ge\max\{6,|J|\}\). The CSV SHA-256 is `27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f`.

The separate holdout grid is

\[
x_i=\frac{2i+1}{512},\quad 0\le i<32,
\qquad y_k=\frac{1801+10k}{2048},\quad 0\le k<50.
\]

These 1,600 rational points are disjoint from every fitted point and from the adaptive selection grid, whose nonzero new \(x\) coordinates have the form \((2i+1)/320\). This is deterministic holdout separation, not a statistical independence claim or a bound on the entire rectangle. Vacuum-relative means

\[
\frac{|R(z)|}{\max\{V_{30}(z),V_{30}(-1/z)\}}.
\]

The worst relative point is \(z=63/512+(1831/2048)i\), where

\[
R(z)\approx2.1317186170\times10^{81},\qquad
\frac{|R(z)|}{\max(V(z),V(Sz))}\approx2.7969147535\times10^{-9}.
\]

The largest absolute residual on that grid is approximately \(4.2072941532\times10^{83}\). All fitted residual intervals also exclude zero, so even the finite fitted equations are approximate rather than exact.

A subsequent [uniform interpolation certificate](../local-uniform-certificate/README.md) proves that the same relative error is below 0.000701 everywhere on the full closed rectangle. Its weaker numerical bound covers all points by analyticity and Arb arithmetic; the sharper \(2.8\times10^{-9}\) statement above concerns only the separate finite grid. Neither supplies an all-accuracy sequence.

## Thermal cap

For the full primary measure, including the gap pin, the independent certificate evaluates

\[
\begin{aligned}
P(1/2)&=\sum_\alpha d_\alpha e^{-\pi E_\alpha},\\
M_{30,6,2}(0)&=\frac{\sqrt2[V_{30}(2i)-V_{30}(i/2)]}
{1-2e^{-18\pi}}.
\end{aligned}
\]

Arb proves \(P(1/2)<M_{30,6,2}(0)\), with strict margin approximately \(5.8673913212\times10^{139}\) and ratio

\[
\frac{P(1/2)}{M_{30,6,2}(0)}
\approx0.9999999999999999999999994475975113.
\]

This checks the exact cap used in the [local crossing hierarchy](../uniform-crossing-control/interpolation.md), rather than inferring its zero-tolerance form from a merely small anchor residual. The finite sample sets used here are not the complete Chebyshev grids required by that hierarchy.

## Wider sample extension

A separate [65-point candidate](designed65-integer.csv) retains all 18 original equations and all 13 prior holdout points, adding a wider off-axis grid. Its [certificate](designed65-certificate.json) proves fitted absolute residual below \(3.7\times10^{-15}\). Thus it removes the old certified failure at \(1/2+6i/5\) as a fitted-point defect. It has not removed the general off-axis problem: a separate 980-point grid finds a vacuum-relative residual approximately \(9.6268\times10^{15}\), with absolute residual approximately \(4.4016\times10^{105}\), at \(39/80+(219/200)i\).

This wider candidate has 122 signed-spin states, maximum energy 1,472, maximum absolute spin 123, and per-sign multiplicities of up to 1,148 digits. The compact local candidate gives much better control where it was designed to approximate crossing, with far smaller thermal scale. The two grids serve different diagnostic purposes.

## Numerical method

[search.py](search.py) uses the full reduced vacuum

\[
V_a(x+iy)=\sqrt y\,e^{2\pi ay}
\left(1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y}\right)
\]

and a scalar or parity-pair kernel \(\sqrt y\,e^{-2\pi yE}\cos(2\pi xJ)\). For \(J>0\), the LP coefficient is the total pair weight; the integer CSV gives the multiplicity of each separate sign.

The multiplicity variable is divided by the spin-sensitive Cardy reference

\[
d_0(E,J)=\exp\!\left[2\pi\sqrt a
\left(\sqrt{E+J}+\sqrt{E-J}\right)\right].
\]

Rows are initially divided by \(\exp(2\pi a/\min(y,y_S))\), with a further bounded equilibration. The objective minimizes the sum of these normalized weights. At \(x=1/2,y=1.08\), the vacuum target in this normalization is of order \(10^{-19}\), while individual terms can have order-one scale. Ordinary precision therefore selects support only; it cannot certify these cancellations.

The local search uses 17,712 candidate energy-spin columns: a quarter-step energy grid from 6 to 40, integer steps through 100, even energies through 400, and spins through \(\min(\lfloor E\rfloor,70)\). The wider search extends the energy and spin ranges to 2,000 and 140, giving 88,222 columns. Neither finite domain is a tail bound for an exact spectrum.

The ordinary 61-row adaptive LP returned only 59 positive columns, and a 73-row uniform experiment ended with the numerical status `HiGHS Status 0: Not Set`. Neither outcome proves infeasibility. [precondition.py](precondition.py) instead uses pivoted QR to select a square column basis \(B\), forms the complete transform

\[
C=B^{-1}A,\qquad d=B^{-1}b
\]

with 512-bit Arb arithmetic, and solves the transformed LP. This invertible change retains every original equation. No small singular direction is dropped. The transformed coefficient maximum stays below 2.1 in the recorded successful adaptive sequence; the final 121-row value is below 1.59.

For the selected square positive support, an 8,192-bit Arb solve reconstructs every original equation and the unit pin. Every refined weight is certified positive. The actual per-sign weights are then uniquely rounded to positive integers, and [verify.py](verify.py) reevaluates the exact rational coordinates and integer CSV, independently of the LP status or floating-point residual. Its certificate records both input digests. The separate reviewer additionally checks with an independently implemented complex formula.

The absolute rounding error gets worse as the active support reaches lower energy: the minimum bulk energy moves from \(32.25\) in the first local fit to \(23.25\) in the final one. This explains why the fitted absolute residual worsens while the holdout fit improves. The present fixed-grid rounding procedure is not an all-accuracy construction.

## Reproduction

The tested package versions are NumPy 2.5.3, SciPy 1.18.1, and python-flint 0.9.0. Run from the repository root. To replay the two main certificates without modifying their exact spectra:

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/adaptive-crossing/verify.py adaptivepc121 --local --threshold 1e-30
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/adaptive-crossing/verify.py designed65 --threshold 1e-14
```

The baseline certificate is replayed with `verify.py local21 --local --threshold 1e-44`. To regenerate the final support directly from its saved manifest, use `precondition.py --source adaptivepc121 --name <new-name>` with the same `uv run` dependency options. For the wider candidate, use `search.py --name <new-name> --manifest research/modular-bootstrap-kappa-bound-2/work/adaptive-crossing/designed65-sample.json --refine`.

[adapt.py](adapt.py) implements the initial five-point insertions starting at `local41`; [adapt_precondition.py](adapt_precondition.py) continues from `precondition61` through 121 points. Intermediate exact candidates, manifests, summaries, and selection-grid diagnostics are preserved in `history.tar.gz`, with their names and hashes in `history-index.json`. They can be restored into this directory to replay the complete recorded sequence. Large transformed double matrices are regenerable caches and are not retained; pass `--save-matrix` to `precondition.py` when they are useful.

## Remaining gap

This batch produces no full modular spectrum, no all-accuracy sequence at fixed \(a\), no all-real-\(a\) construction, and no new interval in \(\kappa\). Positive integer finite feasibility and a certified thermal cap now coexist with substantially improved local holdout behavior. The decisive missing step is absolute crossing control on an entire open patch at arbitrarily small tolerance. A separate uniform certificate can assess this particular candidate, but the finite observations and the thermal cap alone do not imply the required limit.

The unfitted errors also remain much larger than the unit gap pin's vacuum-relative contribution near \(i\), whose characteristic scale is \(e^{-2\pi(a+6)}\), about \(10^{-98}\). The pin is fully included and resolved in the high-precision fitted equations, but the present holdout diagnostics have essentially no sensitivity to its choice of \(\kappa\). Most of the numerical work concerns a bulk spectrum beginning at \(E=23.25\), far above the pin. The observed convergence must not be interpreted as evidence that this particular gap survives the all-accuracy limit.
