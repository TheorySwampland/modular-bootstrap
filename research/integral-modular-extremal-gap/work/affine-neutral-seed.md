# An affine-neutral initializer at fixed charge

Date: 2026-10-23. Status: a continuous interval certificate gives an exact modular signed initializer at $a=4$, with the unit scalar atom at $D=.6$, no other positive-energy measure in $\Omega_D$, zero scalar threshold, and a positive floor on the entire annulus $\Omega_{1.44}\setminus\Omega_{.6}$. Every continued $\mathcal Z_{j,J}(1/2)$ coefficient cancels algebraically in the complete vacuum-plus-seed source. This is a finite-charge initializer. The exterior, integral completion at this charge, and any uniform large-charge estimate remain unresolved, so the physical asymptotic bracket is unchanged.

The [entry](../ENTRY.md) was reread in full. The accepted canonical completion is [Section 3](../input/paper/sections/03-local-repair.tex). The continuous correction and its certified bounds are supplied by [the neutral inverse](neutral-seed-inverse.md). The [annulus completion](annulus-positive-completion.md), [canonical source family](canonical-source-family.md), and [source energy](source-energy.md) were consulted to distinguish this mechanism from cancellation only in the right-hand side of an unconstrained full inverse. New deductions remain pending separate review.

## Complete source neutrality

Let $H$ be the absolutely convergent part of the canonical kernel:

$$
H_{j,J}(e,E)=2\sum_{m\ge1}\frac{S(j,J;m)}m
\left[
\cos\!\left(\frac{2\pi}{m}\sqrt{(e+j)(E+J)}\right)
\cos\!\left(\frac{2\pi}{m}\sqrt{(e-j)(E-J)}\right)-1
\right].
\tag{1}
$$

The entire cosine series defines (1) at the negative polar energies as well. Write the complete vacuum quartet as

$$
v_a=\delta_{(-a,0)}-\delta_{(1-a,1)}
-\delta_{(1-a,-1)}+\delta_{(2-a,0)}.
\tag{2}
$$

The positive-energy seed is

$$
\chi=\delta_{(D,0)}+f\,d\omega,
\qquad \operatorname{supp}f\subset\Omega_C,
\qquad \sigma=v_a+\chi.
\tag{3}
$$

Impose the affine conditions

$$
\int E^k\,d\sigma_J(E)=0
\quad(J\in\mathbb Z,\ k=0,1,2),
\qquad
m_g(\chi)=\sqrt D+\int\sqrt E\,f_0(E)\frac{dE}{E}=0.
\tag{4}
$$

Only finitely many rows occur in this compact source. Its row masses make every continued term $2\mathbf1_{jJ\ne0}\mathcal Z_{j,J}(1/2)$ vanish for every output row, including rows outside the seed band. The last condition removes the added scalar rank term $12g\otimes g$ in the accepted positive completion.

These conditions are affine in the positive-energy seed. Setting its nonzero-row masses to zero would leave the two negative vacuum null masses in (2). The required seed masses are instead

$$
m_0(\chi)=-2,\qquad m_1(\chi)=m_{-1}(\chi)=1,
\qquad m_J(\chi)=0\quad(|J|\ge2).
\tag{5}
$$

Thus the seed threshold is exactly

$$
t(\chi)=-m_0(\chi)+2m_1(\chi)+2m_{-1}(\chi)=6,
\tag{6}
$$

which cancels the full vacuum threshold $-6$. Consequently the exact completed positive-energy measure is

$$
\delta_{(D,0)}+\bigl[f+H\sigma\bigr]d\omega,
\tag{7}
$$

with no threshold atom. The direct vacuum remains precisely the unit canonical vacuum (2). Formula (7) is an exact modular signed measure before positivity is considered; it is not a modified vacuum or a truncated modular equation.

The second and third conditions in (4) improve the ordinary arithmetic tail. The order-$m^{-2}$ and order-$m^{-4}$ cosine coefficients are polynomials of input energy of degree at most one and two, respectively. They vanish after integration against each row of $\sigma$. The entire source field therefore starts at cosine order three on every arithmetic denominator.

## A literal finite seed

Fix

$$
a=4,\qquad D=\frac35,\qquad C=\frac{36}{25},
\qquad \tau_j(b)=b+\frac{j^2}{4b}.
\tag{8}
$$

The seed is parity even and uses only rows $0,\pm1,\pm2$. On each piece use $u=\sqrt{E-|J|}$ and write

$$
f_0(E)=E p_0(u),\qquad
f_{\pm j}(E)=\sqrt{E+j}\,p_j(u)\quad(j=1,2).
\tag{9}
$$

There are five pieces: the interior and annulus pieces on rows zero and one, and the annulus piece on row two. The interior polynomials have degree at most $31$, and the annulus polynomials have degree at most three. The scalar factor in (9) makes the seed an ordinary finite measure at zero.

The [literal coefficient data](affine-neutral-seed-pilot.npz) define the seed as follows. On an interior piece interpolate the 32 recorded nodal values after dividing by the corresponding factor in (9), using the recorded energies and $u=\sqrt{E-j}$. On an annulus piece use the four recorded Chebyshev coefficients on the exact interval determined by (8). Every stored binary floating value is interpreted as its exact rational value. The scalar source scale is also a recorded literal value. This gives a finite, exact mathematical seed independent of the numerical solver that found it.

Apply the following exact affine projection to its annulus polynomials. On row zero add a polynomial of degree at most three so that the continuum moments are

$$
\left(\int f_0d\omega_0,
\int\sqrt E f_0d\omega_0,
\int E f_0d\omega_0,
\int E^2f_0d\omega_0\right)
=\left(-3,-\sqrt D,\frac{27}{5},-\frac{509}{25}\right).
\tag{10}
$$

On row one add a polynomial of degree at most two in $u$ so that its continuum moments of orders $0,1,2$ are $(1,-3,9)$. On row two impose $(0,0,0)$ in the same way. Use the same polynomials on the negative rows. The protected atom is already included in (10)'s targets. These conditions are exactly (4), not approximate moment requirements.

All entries of these small projection systems are elementary interval integrals of polynomials. For example, scalar moments are $2\int u p_0du$, $2\int u^2p_0du$, $2\int u^3p_0du$, and $2\int u^5p_0du$. Nonzero-row moments are $2\int(j+u^2)^k p_jdu$. The defining matrices are nonsingular; their interval solves are included in the certificate. The displayed 100-digit coefficients in the [pilot record](affine-neutral-seed-pilot.json) are numerical presentations of this exact projection, not replacements for its definition.

The [pilot producer](affine-neutral-seed-pilot.py) found the raw coefficients by a finite linear program. Its sampled floor was $\rho_a^{(1)}/20+.01\rho_a^{(1)}(D,0)$. Restricting the annulus profiles to cubics avoids the between-point oscillation observed in the first unrestricted nodal trial. The certificate below uses the retained literal coefficients and the exact projection, rather than the solver's feasibility status or the sampled floor.

## Full remainder bound

Set

$$
T_K(z)=\frac{z^{2K+2}}{(2K+2)!}
\left(1-\frac{z^2}{(2K+3)(2K+4)}\right)^{-1},
\tag{11}
$$

whenever the denominator is positive. This bounds the positive cosine-series tail. The identity $\cos u\cos v=[\cos(u+v)+\cos(u-v)]/2$ and Cauchy–Schwarz give the physical bound $|u\pm v|\le4\pi\sqrt{|E|e}$ for both the positive seed and the polar quartet.

Let $V_+$ be the total variation of the positive-energy compact seed, including the unit atom, and let

$$
M_3=\int |E|^3d|\sigma|(E,J).
\tag{12}
$$

For a source satisfying (4), the arithmetic denominators above $M$ obey

$$
\boxed{
|\operatorname{Tail}_M H\sigma(e,j)|
\le
\frac{(4\pi)^6e^3M_3}{1800M^5}
\cosh\!\left(\frac{4\pi\sqrt{ae}}{M+1}\right).
}
\tag{13}
$$

Indeed, subtract the cosine coefficients through degree four before integrating; they vanish by the exact row moments. The sixth-order remainder is at most $|u\pm v|^6\cosh(|u\pm v|)/(6!m^6)$. Use $|S(j,J;m)|\le m$ and $\sum_{m>M}m^{-6}\le(5M^5)^{-1}$. No continued arithmetic value or unproved cancellation in the denominator sum enters this estimate.

The total error from truncating the source field at cosine order $K$ and arithmetic cutoff $M$ is bounded by (13) plus

$$
2\zeta(2K+2)
\left[4T_K(4\pi\sqrt{ae})
+V_+T_K(4\pi\sqrt{\tau_2(C)e})\right].
\tag{14}
$$

The four polar atoms and the positive compact source have separate energy maxima in (14). Combining them under the polar maximum would be a much weaker estimate. The denominator-one floor keeps its complete null factors; its degree-$K$ Taylor remainder is bounded by $8T_K(4\pi\sqrt{ae})$.

## Continuous certificate

The [profile certificate producer](affine-neutral-seed-profile.py) uses 4096-bit Arb arithmetic, $K=40$, $M=1200$, and the interval kernel matrix exported by [the inverse producer](neutral-seed-inverse.py). It reconstructs the literal seed and performs the affine projection in interval arithmetic. All complete source moments through order two contain their exact target; those zero coordinates are then set to zero algebraically when forming the field.

The positive-energy source variation and the absolute third moment are certified below

$$
V_+<1.377421\times10^9,
\qquad M_3<5.393938\times10^9.
\tag{15}
$$

The density field through order 40 is a polynomial in $E$ on each output row. In $u$, the scalar direct seed is polynomial; on the other rows the factor $\sqrt{2j+u^2}$ is enclosed by a degree-60 binomial expansion with its explicit alternating-series remainder. Bernstein coefficients on 64 subdivisions bound the complete row profile between observation points. Equations (13)–(14) retain the infinite arithmetic and cosine tails.

Let $r=(f+H\sigma)|_{\Omega_D}$ be the actual continuous interior residual. Its norm is the one used by the neutral inverse:

$$
\|r\|_I^2=
\int_0^D|r_0(E)|^2\frac{dE}{E^{3/2}}
+2\int_1^{\tau_1(D)}|r_1(E)|^2
\frac{dE}{\sqrt{E^2-1}}.
\tag{16}
$$

At the scalar origin, $r_0=O(E)$. The certificate bounds $r_0/E$ before integrating the singular weight. Its actual result is

$$
\boxed{\|r\|_I<0.078564.}
\tag{17}
$$

Before the exact interior correction, the complete annulus excess over the full floor $\rho_a^{(1)}/20$ has the following uniform lower bounds. These cover endpoints by continuous limits and use parity for the negative rows.

| Row | Certified excess on the entire row interval |
| --- | ---: |
| $J=0$ | $391954912.0651$ |
| $J=\pm1$ | $1264686.2110$ |
| $J=\pm2$ | $2824612305.1167$ |

The large last-row Taylor error is retained in these figures: it is less than $4.59\times10^6$, well below that row's excess. The certificate does not replace it by the much smaller arithmetic tail alone.

The [continuous neutral inverse](neutral-seed-inverse.md) supplies a compact density correction $q$, supported in $\Omega_C$, with all homogeneous constraints in (4), such that

$$
(q+Hq)|_{\Omega_D}=-r,
\qquad \|q\|\le11181\|r\|_I,
\qquad
\|(q+Hq)|_{\Omega_C\setminus\Omega_D}\|_\infty
\le50001\|r\|_I.
\tag{18}
$$

Consequently $\chi_* =\delta_{(D,0)}+(f+q)d\omega$ is an exact finite-band initializer. Its threshold and all affine moments remain exact, its protected atom is unchanged, and its continuous numerator is zero throughout $\Omega_D$. On the entire annulus,

$$
\boxed{
f+q+H(v_a+\chi_*)
\ge\frac1{20}\rho_a^{(1)}+1260757.
}
\tag{19}
$$

The sharper recorded final excess is $1260757.94765\ldots$. This is an existence statement for the continuous corrected seed through the explicitly defined bounded right inverse; no finite collocation residual is identified with exact modularity.

## Reproduction and remaining scope

The retained [certificate record](affine-neutral-seed-profile.json) contains the exact seed-file hash and the hashes of the inverse certificate and exported interval kernel. The export is about 6.2 MB and is regenerated in a temporary directory rather than retained in the unit. From the repository root, the complete certificate commands are:

```sh
uv run --with python-flint python research/integral-modular-extremal-gap/work/neutral-seed-inverse.py --export-kernel /tmp/neutral-inverse-kernel-matrix.json --output /tmp/neutral-seed-inverse.json
uv run --with numpy --with python-flint python research/integral-modular-extremal-gap/work/affine-neutral-seed-profile.py --kernel /tmp/neutral-inverse-kernel-matrix.json --inverse /tmp/neutral-seed-inverse.json --output /tmp/affine-neutral-seed-profile.json
```

The LP producer is a discovery tool. Certification uses the retained literal coefficient file and the exact affine projection, and does not require rerunning that optimizer.

Outside $\Omega_C$, the completed density remains the full canonical vacuum field plus the induced compact-seed field. No positive pointwise exterior is established. In particular, compact uncensored seeds have only polynomial induced growth and cannot remove the known exponentially thin negative odd-spin vacuum edge layers at arbitrarily high spin. The accepted moment-based tail mechanism is a possible continuation, but its finite startup and complete exterior budget have not been verified for this initializer.

Thus (19) supplies an actual feasible finite-charge annulus under the new affine-neutral mechanism. It does not supply a member of $\mathcal U_{49}$, an integral completion, a uniform result as $a\to\infty$, or an improved value of $\gamma_{\mathbb Z}$. The next issue is whether the same constrained source construction has a controlled exterior and inverse cost when the charge and the number of interior spin rows grow.
