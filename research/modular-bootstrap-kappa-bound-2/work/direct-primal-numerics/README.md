# Finite integer primal diagnostic

At \(\kappa=1/5\), two explicit finite integer candidate spectra have been constructed, for \(a=30\) and \(a=30.125=241/8\). Each has a scalar primary of multiplicity one at the exact requested gap \(\widehat E=\kappa a\), and passes **18 specified full-\(S\) crossing equations with absolute reduced-partition residual below \(10^{-18}\)**, certified by Arb interval arithmetic. Each candidate also has an independently certified crossing failure larger than \(10^{115}\) at an unfitted off-axis point. These are finite-sample witnesses, not members of \(\mathcal U_c\), and give no improvement of the known \(\kappa\) existence range.

The calculation is a direct primal search, with no MWK source or repair operator. Its useful result is that positive integer finite feasibility can be verified concretely at a parameter above the inherited construction bound, while the full modular constraint remains a major obstruction.

## Result

| Quantity | \(a=30\) | \(a=241/8\) |
| --- | ---: | ---: |
| Exact finite gap \(\widehat E_1\) | \(6\) | \(241/40=6.025\) |
| Fitted real crossing equations | 18 | 18 |
| Candidate real-weight columns | 55,502 | 55,502 |
| Active bulk columns | 18 | 18 |
| Distinct signed-spin primary points, including pin | 36 | 36 |
| Active bulk minimum energy | 37.5 | 36.5 |
| Active bulk maximum energy | 820 | 824 |
| Active maximum absolute spin | 97 | 98 |
| Largest saved per-spin integer multiplicity | 865 decimal digits | 869 decimal digits |
| Certified maximum fitted absolute residual | \(<7.006\times10^{-19}\) | \(<6.695\times10^{-19}\) |
| Certified residual at \(\tau=1/2+6i/5\) | \(>10^{115}\) in magnitude | \(>10^{115}\) in magnitude |

The spectra use equal multiplicities at opposite spins. This parity ansatz is an additional restriction used for the search; parity is not required by the target. It makes imaginary crossing residuals identically zero. Each nonzero-spin column records an equal **per-sign integer** multiplicity for two separate primary points.

The saved exact candidates are [the \(a=30\) CSV](a-30_0-integer.csv) and [the \(a=241/8\) CSV](a-30_125-integer.csv). The corresponding interval certificates are [the first certificate](a-30_0-arb-certificate.json) and [the second certificate](a-30_125-arb-certificate.json). Certificates include SHA-256 digests of the exact CSV files and the rational sample coordinates.

## Sample and normalization

The fitted imaginary-axis heights are

\[
y\in\{1.08,1.2,1.45,1.8,2.3,3,4.2,6\}.
\]

The off-axis points are

\[
(x,y)\in\{1/8,1/4\}\times\{1.2,1.8,2.5,3.5\},
\quad (3/8,2.5),\quad (1/2,3.5).
\]

All these decimal coordinates mean exact rational numbers. The verifier independently fixes this 18-point manifest and checks that it matches the diagnostic report. No fitted point lies on the parity ansatz's tautological unit semicircle.

For the primary reduced transform, the scalar basis is

\[
\phi_\tau(E,0)=\sqrt y\,e^{-2\pi yE},
\]

and a nonzero-spin pair with total real weight \(d\) contributes

\[
d\sqrt y\,e^{-2\pi yE}\cos(2\pi xJ).
\]

Thus the LP total pair coefficient is split into \(d/2\) for each sign before integer rounding. The full reduced vacuum is

\[
F_a^{\rm vac}(x+iy)=\sqrt y\,e^{2\pi ay}
\left(1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y}\right).
\]

The residual certified here is \(R(\tau)=F(\tau)-F(-1/\tau)\), including this unique vacuum and the unit gap scalar. It is an **absolute** residual of the reduced partition function, not merely a double-precision row-scaled residual.

For the LP, the multiplicity variable is divided by the Cardy reference weight

\[
d_0(E)=e^{4\pi\sqrt{aE}},
\]

so the kernel column is multiplied by \(d_0(E)\), and the \(\tau\) row is divided by \(e^{2\pi a/m}\), with \(m=\min(\operatorname{Im}\tau,\operatorname{Im}(-1/\tau))\). The envelope identity

\[
4\pi\sqrt{aE}-2\pi mE-\frac{2\pi a}{m}
=-2\pi m\left(\sqrt E-\frac{\sqrt a}{m}\right)^2
\]

prevents overflow in the column coefficients. A second row equilibration preserves the scale of the vacuum crossing term in the selected equations. The grid reaches \(E=1600\), beyond the largest fitted thermal saddle near \(a6^2\), and includes integer spins through \(\min(\lfloor E\rfloor,100)\). This is a finite search domain, not a tail estimate for an actual spectrum.

## Construction and verification

[primal.py](primal.py) solves a nonnegative real-weight linear program with SciPy/HiGHS. It saves active energy-spin nodes and logarithmic multiplicities. The largest multiplicities cannot be stored as double-precision numbers. The first LP residuals, independently reevaluated at 100 decimal digits, are about \(10^{-9}\) relative to the larger vacuum term.

[refine.py](refine.py) keeps the 18 selected bulk nodes and solves their square real-weight system at 1,250 decimal digits, including the unit gap scalar. All refined weights remain positive. It then rounds each actual per-sign multiplicity to the nearest positive integer and writes those full integers to CSV. In the ordinary floating-point LP the pin was invisible: its scaled contributions ranged approximately from \(10^{-104}\) to \(10^{-496}\). The high-precision refinement and final interval certificate account for it explicitly.

[certify.py](certify.py) evaluates the saved integer spectra directly at 4,096-bit precision using Arb balls and exact rational inputs. It checks positivity, integrality, purity, the exact finite gap, the precise 18-point manifest, and \(|R|<10^{-18}\) at each selected point. It separately proves \(|R(1/2+6i/5)|>10^{115}\). Thus correctness of the saved finite witnesses does not depend on trusting the LP status, high-precision linear solve, or nearest-integer error estimate. Arb's interval semantics are described in the [official python-flint documentation](https://python-flint.readthedocs.io/en/stable/arb.html).

A separate review agent inspected the scaling, parity convention, vacuum normalization, exact-input reconstruction, and certificate scope, and independently replayed the verifier. The review found no normalization or scope defect in the finite claim; details are retained in [the review record](review.md).

## Unfitted failure

The finite candidates substantially fail additional equations, including points between fitted thermal heights. For example, at \(\tau=5i\), high-precision evaluation gives residuals about \(10^{7.36}\) and \(10^{7.33}\) times the larger vacuum term. At \(\tau=1/2+6i/5\), these relative failures are approximately \(10^{17.30}\) and \(10^{17.24}\), respectively; the absolute failure is independently enclosed by Arb.

These failures are not caused by rounding to integer multiplicity: the real-weight LP candidates already have essentially the same defects. They show that these 18 observations do not control the crossing function between sample points. The candidate spectra have finite support and therefore cannot obey the full vacuum modular identity in any case.

The compactness equivalence in [integer compactness](../../output/integer-compactness.md) requires an entire sequence with increasingly complete modular observations and controlled absolute residuals. The present calculation supplies two finite instances only. It proves neither that such a sequence exists nor that its required energy range, multiplicity, or numerical conditioning remains manageable.

## Reproduction

The tested environment was Python 3.14.6 with NumPy 2.5.3, SciPy 1.18.1, mpmath 1.4.1, and python-flint 0.9.0. To replay only the certificate without changing the candidates:

```sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/direct-primal-numerics/certify.py
```

To regenerate the diagnostics and candidates:

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with mpmath==1.4.1 python research/modular-bootstrap-kappa-bound-2/work/direct-primal-numerics/primal.py
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with mpmath==1.4.1 python research/modular-bootstrap-kappa-bound-2/work/direct-primal-numerics/refine.py
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/direct-primal-numerics/certify.py
```

LP basis selection can depend on the solver build. The saved CSV files and their interval verification are the authoritative finite witnesses for this batch.
