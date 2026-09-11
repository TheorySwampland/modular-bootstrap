# Numerical elliptic truncation witness

Date: 11 September 2026. This is one numerical illustration of the [integer construction](analytic-route.md#integer-witness-for-the-second-order-truncation), not a modular-invariant torus spectrum or a counterexample to Conjecture C.

## Reproduction

From the repository root:

    UV_CACHE_DIR=/private/tmp/uv-cache-lacia uv run --no-project python research/modular-bootstrap-conjecture-c/work/elliptic-witness.py

The [script](elliptic-witness.py) uses only Python's standard-library decimal module at 90 decimal digits, with a recorded high-precision literal for \(\pi\). It writes [elliptic-witness.json](elliptic-witness.json), which retains the full numerical output and exact integer multiplicities as strings. The optional argument below changes the destination:

    --output <path>

## Experiment

Set \(c_L=c_R=13\). At \(u=10,s=1\), evaluate the smooth multiplicity map from the analytic construction, round its two values to integers, and solve for \(u,s\) with those integer targets held fixed. Two Newton updates using an analytic Jacobian reduce the maximum relative multiplicity residual from approximately \(3.18\times10^{-25}\) to \(7.18\times10^{-89}\).

The spectrum includes one vacuum and these three primary pairs:

| Spin | Dimension, abbreviated | Exact multiplicity |
| --- | --- | --- |
| \(0\) | \(10-4.97567927921\times10^{-26}\) | \(529084950704529041070727\) |
| \(+1\) | \(11+9.36957488223\times10^{-27}\) | \(49436576977952389901693841\) |
| \(-1\) | The same dimension as spin \(+1\) | \(49436576977952389901693841\) |

All chiral weights are positive. The adjustment in \(s\) is approximately \(5.91263676743\times10^{-26}\). Multiplicity is exact; each dimension displayed or stored is a finite-precision approximation.

## Residual

Using the notation \(A,B,\beta_0,a,y_0\) of the analytic note, put \(K_0=\sqrt{y_0}e^{\beta_0a}\). Residuals are recomputed from the integer multiplicities and final dimensions, without reusing the smooth weights that solved the two moment equations:

| Normalized derivative | Residual |
| --- | --- |
| \(F_x/(2\pi iK_0A)\) | \(0\) |
| \(F_y/(2\pi K_0A)\) | \(-1.29042\times10^{-87}\) |
| \(F_{xy}/(-(2\pi)^2iK_0B)\) | \(0\) |
| \((F_{yy}-F_{xx})/((2\pi)^2K_0B)\) | \(1.14955\times10^{-86}\) |

The first and third vanish algebraically because the spin \(+1,-1\) pair has equal dimension and multiplicity. The other entries are numerical residuals. The script checks that their magnitudes are below \(10^{-75}\).

Thermal crossing fails conspicuously for the same reduced partition function:

$$
F(0,2)\approx405524.767644,\qquad
F(0,1/2)\approx1.78443280030\times10^{12},
$$

$$
\frac{F(0,2)-F(0,1/2)}
{\max\{|F(0,2)|,|F(0,1/2)|\}}
\approx-0.999999772743.
$$

This confirms the intended distinction between satisfying the complete second-order elliptic constraint and satisfying full modular invariance. Small floating-point residuals do not certify an exact root. The analytic inverse-function argument separately proves exact integer witnesses at sufficiently large dimensions; this run is not an interval certification that this particular numerical point is an exact witness.
