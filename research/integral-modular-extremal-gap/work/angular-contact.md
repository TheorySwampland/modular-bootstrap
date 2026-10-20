# A stronger upper bound from an equilibrium arc

Date: 2026-10-20. Status: complete analytic construction and directed scalar certificate within the accepted HMR premise and the enlarged sufficient theorem of [real-phase-relaxation.md](real-phase-relaxation.md); independent review remains outstanding.

The new construction proves

\[
\boxed{\displaystyle
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le
\frac1{12}\left[
1+\frac{K(1-8967/10000)^2}{K(8967/10000)^2}
\right]
=0.11638060126284143032178686505968149\ldots
<0.11638061.}
\tag{1}
\]

This improves the previously certified coefficient \(0.11642054266346\ldots\). Integrality is unused, so the same exclusion bounds the relaxed real-multiplicity problem. It is an actual sufficient upper bound, rather than a lower bound on the multiplier method. It does not determine the sharp value of \(\gamma_{\mathbb Z}\).

The decisive object is a positive continuous measure of complex roots. Its logarithmic potential has an exact global angular majorant. Removing a tiny central interval makes its support compact with \(B>0\), after which the existing finite approximation theorem supplies rational finite multipliers. No angular grid or finite quadrature is used to establish (1).

The complete derivation is in [angular-contact-geometry.md](angular-contact-geometry.md). Every numerical hypothesis in that derivation is proved by the new [scalar driver](angular-contact-arc-scalar.py), with its [PASS record](angular-contact-arc-scalar.json).

## Construction

Set

\[
v=\frac{8967}{10000},\qquad
a=\frac{321}{100},\qquad
\rho=\frac{999}{1000},\qquad
\varepsilon=10^{-8},
\]

\[
t=\exp\!\left[-2\pi\frac{K(v)}{K(1-v)}\right],
\qquad p=\rho t,\qquad
\theta_a=2\arcsin(a^{-1/2}).
\tag{2}
\]

On \(0\le\theta\le\theta_a\), take the probability density

\[
d\omega_a(\theta)=
\frac{2a}{\pi}\cos(\theta/2)
\sqrt{a^{-1}-\sin^2(\theta/2)}\,d\theta.
\tag{3}
\]

Map it to shapes by

\[
A(\theta)=j(pe^{i\theta}),\qquad
(J,B)=(\operatorname{Re}A,|\operatorname{Im}A|),
\]

and retain only \(\theta\in[\varepsilon,\theta_a]\). If \(f_v\) is the stationary shape reward, define the strength exactly by

\[
N_*=
\frac{\kappa b}
{\displaystyle\int_{\varepsilon}^{\theta_a}
\kappa f_v(A(\theta))\,d\omega_a(\theta)},
\qquad
\nu=N_*A_\#(\omega_a|_{[\varepsilon,\theta_a]}),
\tag{4}
\]

where

\[
\kappa=\frac{4(2v-1)K(1-v)^2}{\pi^2},
\qquad
b=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\]

The denominator in (4) is positive. Equation (4) therefore gives a positive measure satisfying the vacuum stationary equation exactly. Its actual mass is \(N=N_*(1-\delta_\varepsilon)\), where

\[
0\le\delta_\varepsilon<\frac65\varepsilon.
\]

The density in (3) is the gapped cosine equilibrium density, familiar from the Gross–Witten–Wadia model; in the normalization of Russo's equation (19), set the deformation to zero and the coupling to \(2/a\). The proof here derives the potential identity and all subsequent estimates directly, so it does not assume any matrix-model asymptotics. See [Russo, *Phases of unitary matrix models and lattice QCD2*, §2.1.1](https://arxiv.org/pdf/2010.02950).

## Global angular mechanism

Let \(U\) be the potential of the full even root measure of mass \(2N_*\), and put \(\lambda=aN_*\). The exact equilibrium identity gives

\[
U(\phi)-U(0)\le\lambda(1-\cos\phi).
\]

Its deficit is even and increasing with angular distance from zero. Poisson convolution preserves this property, yielding the stronger normalized statement

\[
P_sU(\phi)-P_sU(0)\le\lambda s(1-\cos\phi),
\qquad 0\le s\le1.
\tag{5}
\]

For roots on \(|q|=p\), take \(s=\min(r'^2/p,p/r'^2)\). The normalized cusp angular kernel is bounded on every radius by

\[
G_{\rm cusp}(r',x)\le
\frac{4aN_*}{A_0},
\qquad
A_0=\frac{\sqrt p}{(1+\sqrt p)^2}.
\tag{6}
\]

The worst radial prefactor is attained at \(r'=\sqrt p\). The removed central density has a nonnegative angular increment, so removal preserves this upper bound.

The exact factorization

\[
j(q)-j(w)=\frac{w-q}{qw}
\left[1-qw\sum_{n\ge1}c_n\sum_{k=0}^{n-1}q^kw^{n-1-k}\right]
\]

transfers (6) to the full modular shape. Positive coefficient majorants, including the infinite tail, bound the correction by \(3N\) throughout \(0<r'\le1/128\). Consequently

\[
G_\nu-48N
\le
N_*\left[\frac{4a}{A_0}-45(1-\delta_\varepsilon)\right]
<1.983570<2.
\tag{7}
\]

The vacuum contour is controlled separately by the modular transformation \(\tau\mapsto-1/\tau\). Its transformed nome lies outside the root circle. Poisson monotonicity then controls both the radial and angular change of the same equilibrium potential. Full discriminant and root-map corrections, together with the endpoint-removal error, give

\[
G_\nu^{\rm vacuum}<1.633516<2.
\tag{8}
\]

This is a bound on the raw kernel; the mass subtraction only helps. The negative modular-weight term is discarded directly with the retained mass \(N\). Thus removing the central interval does not require adding back the negative contribution of the removed mass.

Equation (8) first holds at the exact vacuum radius. Compact support with \(B>0\) and the strict margin extend it to a closed neighborhood of that radius. The coarse height interval \(31/50<y<16/25\) supplies constants; the actual neighborhood is chosen small enough to retain \(p<t_y\).

## Scalar and real-phase certificate

The stationary integral is bounded without quadrature. The exact Poisson reward is

\[
i_\rho=
\frac{a(1+\rho)}{2\rho}
\left[
\sqrt{(1-\rho)^2+\frac{4\rho}{a}}-(1-\rho)
\right]-1.
\]

The full modular map satisfies \(|H_t-1|\le22t\), and the removed stationary reward is at most \(2000\delta_\varepsilon\). Therefore

\[
N_*\le
\frac{\kappa b}
{i_\rho-\kappa-22t-2000(6\varepsilon/5)}
<0.001062517688<\frac{1063}{10^6}.
\tag{9}
\]

The scalar record uses the last rational bound uniformly. Its directed endpoints are:

| Quantity | Certified bound |
|---|---:|
| Primary net angular kernel, all \(0<r'\le1/128\) | \(<1.983569955\) |
| Vacuum raw angular kernel | \(<1.633515530\) |
| Entire negative-vacuum phase gap | \(>0.00873354735\) |
| Scalar negative-primary margin | \(>0.10953412160\) |
| HMR mixing value \(G_0(v)\) | \(<0.011066117<1/85\) |
| Vacuum height \(K(1-v)/K(v)\) | \(0.62973582965724\ldots\) |
| Reflected coefficient | \(<0.11638061\) |

For the real-phase estimate, all roots have \(J>0\), \(|A|<22800\), and \(|A-j_v|>20\), where \(j_v=j(t)\). Quasiconvexity of the exact real shape polynomial gives \(H_A(s)<32\) on \(0\le s\le1/4\). The zero-mass regularized negative-vacuum phase is increasing by Jensen's inequality for \(K\). These facts give the global bound

\[
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
\ge
-\frac14\log v+
N\left[2\log20-2\log v+4\log(1-v)-16\log2-\log32\right]
>0.00873354735
\tag{10}
\]

for every \(0\le z\le v\). This uses no subdivision or sample of the real interval.

All coefficient estimates include their infinite tails. At \(|q|=1/100\), the driver proves \(|E_4|<4\) and \(|D/q|>7/10\), hence \(c_n<100\cdot100^{n+1}\). It combines that bound with the exact first four \(j\)-coefficients. The remaining sums are rational geometric moments. Elliptic quantities use 256-bit Arb with an arithmetic-geometric-mean enclosure.

The driver was executed once and returned `PASS` in approximately \(0.0024\) seconds:

```sh
uv run --with python-flint python research/integral-modular-extremal-gap/work/angular-contact-arc-scalar.py
```

The driver SHA-256 is `22e7241e41c90c5cfd3459be31d69256134abbe9052ded27cc14e4676ebd538c`; the record SHA-256 is `e7b08e45815ba41f6184858b106b613ec56c18b14a2012ee5663a0901b85db11`. No earlier certificate was replayed.

## Finite multiplier

After endpoint removal, the shape support is compact and has positive minimum width. The joint upper-semicontinuity approximation lemma in [upper-measure.md](upper-measure.md) therefore preserves the strict angular margins under sufficiently fine positive rational atomic approximation. The real phases and stationary equation are continuous under that approximation, and the simple nearby vacuum root persists. The scalar negative-primary condition and the HMR mixing condition are strict as well.

The enlarged sufficient theorem thus supplies finite rational multipliers, integer ceiling powers, and the existing three-scale exclusion. Their reflected coefficients tend to the coefficient in (1), which proves the non-strict bound there. The stated rational \(0.11638061\) is strictly larger and is available to a sufficiently fine finite approximation.

This step establishes existence of finite multipliers; it does not claim that the exploratory 168-node quadrature is feasible. That quadrature leaves narrow angular peaks and fails the primary condition. Its failure illustrates why a pointwise quadrature diagnostic cannot replace the uniform approximation theorem.

## Retained finite candidate

A separate bounded contact-guided search supplied a 29-atom candidate before the analytic arc closed the argument. It used the degree-24 dual pricing angles, a fixed collection of radial offsets in the conformal root coordinate, and the old 26 atoms as additional columns. Six bounded cut iterations retained the full primary, vacuum, and negative-vacuum constraints. The dictionary had 146 columns; no broad shape scan was performed.

The rounded [exact candidate](angular-contact-candidate.json) has integer \(J,B\), rational strengths, and reflected coefficient \(0.116408310939007973\ldots\). Its new [scalar certificate](angular-contact-scalar.json) is complete, including a six-cell negative-vacuum proof with gap greater than \(0.0135359\).

Its separate primary cover was stopped at the configured node limit, with no extension once the stronger analytic arc proof passed:

| Item | Terminal value |
|---|---:|
| Evaluated rectangles | \(600000\) |
| Accepted rectangles | \(299987\) |
| Pending rectangles | \(27\) |
| Elapsed time | \(426.585\) seconds |
| Complete angular certificate | No |

The [metadata](angular-contact-primary.json) and [accepted rectangle stream](angular-contact-primary.rectangle.jsonl.gz) preserve this unfinished fallback. The decompressed stream SHA-256 is `502d6dac9ca5a1bd638944c2287fe2d58d9801c04bb1c442b9b914cf07218315`. No vacuum cover was launched, and this finite candidate is not used in (1).

The search and its finite-continuum diagnostic remain in [angular-contact-search.py](angular-contact-search.py), [angular-contact-search.json](angular-contact-search.json), [angular-contact-freeze.py](angular-contact-freeze.py), [angular-contact-continuum.py](angular-contact-continuum.py), and [angular-contact-continuum.json](angular-contact-continuum.json).

## Consequence

The remaining gap between the certified sufficient coefficient and the previously proved multiplier-method floor \(0.116301851149\ldots\) is approximately \(7.8751\times10^{-5}\). That comparison concerns the multiplier method; it is not a lower-and-upper spectral bracket.

The substantive change is the availability of a positive measure with a global analytic angular bound and a controlled full modular transfer. The next optimization can vary the equilibrium external field or arc geometry while retaining this proof mechanism. Further optimization is not needed for the bound (1).
