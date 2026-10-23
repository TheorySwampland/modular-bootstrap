# A richer affine-neutral annulus at charge eight

Date: 2026-10-23. Status: the degree-six annulus model at $a=8$ now gives an exact continuous signed modular initializer. The certified charge-eight neutral inverse removes its entire interior residual while retaining a positive floor on the complete annulus and a compact-source variation below $2.946329\times10^{18}$. The source remains exactly neutral in row moments through degree two and in the scalar square-root moment. Finite exterior startup and integral completion remain unproved; no asymptotic construction or gap improvement is claimed.

The [entry](../ENTRY.md) was read in full. This is a different annulus representation at the same charge as the [cubic pilot](affine-neutral-seed-a8-pilot.py). The accepted [charge-four seed](affine-neutral-seed.md) is unchanged. The present files are owned by this branch; no charge grid was run.

## Representation and exact seed

Fix

$$
a=8,\qquad D=\frac65,\qquad C=\frac{72}{25},
\qquad \tau_j(b)=b+\frac{j^2}{4b}.
\tag{1}
$$

The parity-even compact seed has a protected unit scalar at $(D,0)$ and densities only on rows $0,\pm1,\ldots,\pm5$ inside $\Omega_C$. In $u=\sqrt{E-j}$, write

$$
f_0(E)=E p_0(u),\qquad
f_{\pm j}(E)=\sqrt{E+j}\,p_j(u)\quad(j>0).
\tag{2}
$$

Rows zero, one and two have an interior piece $j\le E\le\tau_j(D)$ and an annulus piece $\tau_j(D)\le E\le\tau_j(C)$. Rows three through five have only their annulus piece $j\le E\le\tau_j(C)$. Each interior polynomial has degree at most 31, and each annulus polynomial has degree at most six.

The [literal coefficient file](neutral-rich-annulus.npz) defines the raw seed. Its stored binary floating values are interpreted as exact rational numbers. On an interior piece, interpolate the 32 stored values of $f$ after dividing by the factor in (2), at the recorded $u$ nodes. On an annulus piece use its seven recorded Chebyshev coefficients on the exact interval in (1). The scalar source scale is also stored literally. This definition is independent of a solver rerun.

Project the annulus polynomials affinely, exactly as in the [standalone budget producer](neutral-rich-annulus-budget.py). Add a polynomial of degree at most three on scalar annulus row zero so that its complete continuum moments are

$$
\left(\int f_0d\omega_0,\int\sqrt E f_0d\omega_0,
\int Ef_0d\omega_0,\int E^2f_0d\omega_0\right)
=\left(-3,-\sqrt{6/5},\frac{64}{5},-\frac{2536}{25}\right).
\tag{3}
$$

On annulus row one add a polynomial of degree at most two so that the continuum moments of orders zero, one and two are $(1,-7,49)$. Impose $(0,0,0)$ on rows two through five by the same degree-two adjustment. The negative rows use the same profile. These small systems are defined by elementary exact polynomial integrals in $u$; the Arb producer encloses their solutions and verifies every target.

For the full source

$$
\sigma=v_8+\delta_{(D,0)}+f\,d\omega,
\qquad
v_8=\delta_{(-8,0)}-\delta_{(-7,1)}-\delta_{(-7,-1)}
+\delta_{(-6,0)},
\tag{4}
$$

the construction gives

$$
\int E^k\,d\sigma_J(E)=0\quad(k=0,1,2),
\qquad \sqrt D+\int\sqrt E f_0d\omega_0=0.
\tag{5}
$$

All continued arithmetic constants in the complete canonical source cancel by its row masses. The scalar rank term vanishes, and the seed threshold $6$ cancels the vacuum threshold $-6$. Its completed positive-energy signed measure is therefore exactly

$$
\delta_{(D,0)}+[f+H\sigma]d\omega,
\tag{6}
$$

with the ordinary convergent kernel $H$ of the charge-four note. Exact modular completion in (6) is separate from positivity and from making the density vanish throughout the interior.

## Additional annulus freedom

The finite discovery system uses 32 interior collocation conditions on each of rows zero, one and two, together with the 19 affine moment conditions. It therefore has 115 equality rows. The three interior pieces supply 96 coefficients and the six degree-six annulus pieces supply 42, for 138 coefficients and 23 free directions after elimination.

The cubic representation has only five free directions under the same equality count. The additional 18 directions here alter the annulus profile while respecting the same affine source constraints after exact projection. They are not extra vacuum or threshold parameters.

The [discovery producer](neutral-rich-annulus.py) uses 512-bit elimination of the literal floating equality matrix, followed by a finite linear program minimizing the largest source coefficient magnitude at its nodal evaluation points. The annulus floor imposed on the samples is $\rho_8^{(1)}/20+.01\rho_8^{(1)}(D,0)$. All kernel images of the full vacuum and protected atom are included. Source integration uses 128 Gaussian nodes per piece, and the arithmetic cutoff is 1200. Denominators through 31 are evaluated directly; the remaining finite sum uses a cosine expansion through order 14. This arithmetic is a discovery approximation, not an interval enclosure of the full field.

Three solves use 390, 396 and 399 annulus inequalities. Their finite equality matrices are unchanged; the added inequalities target observed low annulus points. The final retained coefficient magnitude is $14.263157973678654$ in the recorded source normalization. The exact affine projection is applied before every reported profile scan.

## Certified source budget

The [budget record](neutral-rich-annulus-budget.json) uses 4096-bit Arb arithmetic and Bernstein bounds on the exact projected source polynomials. It certifies

$$
V_+<2.946304\times10^{18},\qquad
\int E\,d|\chi|(E,J)<6.220376\times10^{18},
\tag{7}
$$

$$
\int |E|^3\,d|\sigma|(E,J)<5.607021\times10^{19},
\qquad
\frac{\log V_+}{8}<5.315886.
\tag{8}
$$

Here $V_+$ includes the protected atom and all parity multiplicities, while the third absolute moment includes the polar quartet as well. The stored seed hash is recorded in the certificate, so the budget belongs to this literal seed and its prescribed projection.

The finite-charge rate in (8) is below $4\pi\sqrt{.36}=7.539822\ldots$, the exterior comparison rate identified for a uniformly controlled family. One value at $a=8$ does not prove a uniform large-charge total-variation estimate, nor does it certify a positive exterior at this charge.

## Continuous profile certificate

The [shared profile producer](neutral-a8-profile.py), applied to this literal degree-six seed, gives the retained [interval certificate](neutral-rich-annulus-profile.json). Its [method note](neutral-a8-profile.md) specifies the recurrence, parity convention, arithmetic bounds and weighted residual calculation. It uses 4096-bit Arb arithmetic, cosine degree 100 and arithmetic cutoff 1200. Zero-index arithmetic sums use their exact Ramanujan zeta ratios. For the other rows, interval Kloosterman sums and the source's actual signed moments bound the omitted denominator tail. The exact affine moments of orders zero through two are set to zero algebraically after verification.

The producer contracts the source moments with the bivariate cosine polynomial, encloses both infinite cosine and arithmetic tails, and expands each nonzero-row square-root factor around the center of its actual band. Bernstein coefficients on 64 subdivisions certify the entire annulus, including endpoints, with the following conservative excesses over $\rho_8^{(1)}/20$:

| Row | Certified continuous excess |
| --- | ---: |
| $0$ | $3.1731987\times10^{14}$ |
| $\pm1$ | $3.4830897\times10^{14}$ |
| $\pm2$ | $1.5209784\times10^{14}$ |
| $\pm3$ | $2.8166856\times10^{14}$ |
| $\pm4$ | $4.6471800\times10^{16}$ |
| $\pm5$ | $9.3545986\times10^{17}$ |

Let $r=(f+H\sigma)|_{\Omega_D}$ be the actual interior residual. In the neutral inverse norm,

$$
\|r\|_I^2=\int_0^D|r_0(E)|^2\frac{dE}{E^{3/2}}
+2\sum_{j=1}^2\int_j^{\tau_j(D)}|r_j(E)|^2
\frac{dE}{\sqrt{E^2-j^2}},
\tag{9}
$$

the same certificate gives

$$
\boxed{\|r\|_I<398827,\qquad
f+H\sigma\ge\rho_8^{(1)}/20+1.5209784\times10^{14}
\quad\text{on }\Omega_C\setminus\Omega_D.}
\tag{10}
$$

The scalar polynomial-square integral is evaluated exactly after dividing its residual by $E$. Nonzero rows use a polynomial-square integral with a rigorous upper bound for the measure factor. The square-root and complete kernel errors are added in norm by Minkowski's inequality. Thus (9)–(10) are continuous bounds rather than collocation residuals. The certificate records both the literal seed hash and the exact arithmetic-cache hash.

## Exact interior correction

The charge-eight neutral inverse supplies a compact correction $q$ with homogeneous versions of (5), exact interior response $q+Hq=-r$, and annulus gain

$$
\|(q+Hq)|_{\Omega_C\setminus\Omega_D}\|_\infty
\le\Gamma\|r\|_I.
\tag{11}
$$

Any certified $\Gamma\le3.8\times10^8$ is sufficient for this seed. The completed [charge-eight inverse certificate](neutral-seed-inverse-a8.md) now supplies the actual stronger bound $\Gamma<100895719$. Its $355$ interval pivots, full operator perturbation and six continuous annulus comparisons all pass. Applying that inverse to the actual profile residual leaves a continuous annulus excess greater than $1.1185\times10^{14}$ above $\rho_8^{(1)}/20$, while the continuous interior vanishes exactly. The threshold, all affine moments and the protected unit remain unchanged.

For the inverse's source norm, the scalar weight is $w_0(E)=E^{-1/2}$ and the nonzero-row weight is one, with both spin signs included. Cauchy–Schwarz bounds the correction variation by

$$
\|q\,d\omega\|_{\rm TV}\le B_C\|q\|,
\qquad B_C^2=2\sqrt C+2\sum_{j=1}^{5}\log\frac{2C}{j}<11.34,
\qquad B_C<3.368.
\tag{12}
$$

The actual inverse norm is below $18420266$. The interval source application, using the more precise profile constants and embedding factor, gives correction variation below $2.47268\times10^{13}$ and corrected source variation below $2.946329\times10^{18}$. Its final [record](neutral-seed-inverse-a8.json) hashes this literal source, its profile and the shared arithmetic cache. This variation estimate is separate from the annulus gain in (11).

## Discovery diagnostic

The retained [adaptive record](neutral-rich-annulus.json) contains 241-point scans on each piece. A further [stationary-point diagnostic](neutral-rich-annulus-extrema.json), with its [producer](neutral-rich-annulus-extrema.py), used a Chebyshev approximation to locate candidate minima and then minimized the same complete floating source field locally. Its annulus excess above $\rho_8^{(1)}/20$, divided by the source scale $\rho_8^{(1)}(D,0)=3.4830932165414172\times10^{16}$, is:

| Row | Floating refined minimum |
| --- | ---: |
| $0$ | $0.00999317306$ |
| $\pm1$ | $0.01000000000$ |
| $\pm2$ | $0.00461932258$ |
| $\pm3$ | $0.00991317797$ |
| $\pm4$ | $1.33421197384$ |
| $\pm5$ | $26.8721789409$ |

The lowest diagnostic value occurs near $E=2.074112283$ on row two. These values guided the construction but are not used as certified minima. The normalized interior residual scans are at most $8.664\times10^{-11}$; the continuous norm used for correction is instead the interval bound (10).

## Reproduction

The fixed-charge discovery command is

```sh
uv run --with numpy --with scipy --with python-flint python research/integral-modular-extremal-gap/work/neutral-rich-annulus.py
```

The producer restricts BLAS and OpenMP thread pools to one. It maintains a temporary floating arithmetic cache; the literal seed and the exact budget do not depend on that cache. Reproduce the exact source budget without rerunning the optimizer by

```sh
uv run --with numpy --with python-flint python research/integral-modular-extremal-gap/work/neutral-rich-annulus-budget.py
```

Reproduce the full continuous profile certificate with

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run --with numpy --with python-flint python research/integral-modular-extremal-gap/work/neutral-a8-profile.py --seed research/integral-modular-extremal-gap/work/neutral-rich-annulus.npz --annulus-degree 6 --output research/integral-modular-extremal-gap/work/neutral-rich-annulus-profile.json
```

The substantial result is an affine-neutral initializer in a richer annulus space, with exact source conditions, an exactly cleared continuous interior, controlled variation and continuous annulus positivity. This finite-charge exact initializer does not determine the requested asymptotic slope or supply its finite exterior integer completion.
