# A continuum-window dual without an inverse calculation

Growing signed combinations of the genuine Bessel windows admit a one-dimensional dual reduction that retains the full source, all target spin rows, and the actual modular operator. The family size and its coefficient conditioning enter one explicit weighted $\ell^1$ cost. All omitted arithmetic, source, and switching-function corrections have root-energy rates strictly below the initialization cap.

A sufficiently strong separator for this reduced dual would therefore exclude every compensator in the specified box. Failure to find such a separator does not prove feasibility or provide an inverse-energy upper bound.

## Exact setup

Keep

$$
 \kappa=\frac3{20},\qquad \beta=\frac9{25},
 \qquad B=\beta a,\qquad b=\kappa a,\qquad
 P=I+R_{\Omega_B}.
 \tag{1}
$$

Fix $\kappa<s<z<\beta$. The target may contain **every** physical integer-spin row in the energy band $sa\le E\le za$; more generally, let $T$ be any subset of that band. Put $h=H_a/4$ on $T$. The narrow geometry examined below is $s=13/50$, $z=27/100$. A conclusion for that box does not exclude a compensator supported on a different or larger band.

For any finite list, which may grow with $a$,

$$
 \gamma_i\in[3/10,\beta],\qquad c_i\in\mathbb R,
 \qquad 1\le i\le N(a),
 \tag{2}
$$

define

$$
 V_c(E)=\sum_i c_i v_{\gamma_i a}(E),\qquad
 G_c=\mathbf1_{\Omega_B}(V_c)_J,\qquad q_c=-RG_c,
 \qquad
 \mathcal T_a(c)=\sum_i|c_i|e^{-4\pi\gamma_i a}.
 \tag{3}
$$

Here $v_B$ is the actual fixed-order, origin-vanishing Hankel-odd Bessel window, with seed order $32$. Each term is a genuine all-spin null function before compression. The weights in $\mathcal T_a$ are indispensable; a small sampled target residual alone says nothing about this dual's energy cost.

Let $\mu_L^{(1)}$ be the positive denominator-one MWK source on $0<E\le b$. Its exact row numerator is

$$
 \rho^{(1)}_{a,J}(E)=2D_a(E+J)D_a(E-J),\qquad
 D_a(u)=\cosh(2\pi\sqrt{au})
             -\cosh(2\pi\sqrt{(a-2)u}).
 \tag{4}
$$

The reduced signed surplus is

$$
 \mathcal D_a(c)=
 \left|\int V_c\,d\mu_L^{(1)}\right|
      -\int_T h\,|V_c|\,d\omega.
 \tag{5}
$$

Both integrands depend on energy alone apart from their known source and box weights. Summing those weights over the physical spins reduces (5) to energy integrals. No continued Kloosterman-zeta value or discretized inverse is needed.

## Uniform tail cost

There are nonnegative functions $A(a),B(a)$ and constants $C,m,a_0$, depending only on the fixed geometry, the accepted kernel bound, and seed order, such that

$$
 A(a)+B(a)\le Ca^m\quad(a\ge a_0),
 \tag{6}
$$

and **for every** list (2), regardless of its length or coefficient sizes,

$$
 \sqrt{Q(G_c)}\le A(a)\mathcal T_a(c),
 \qquad
 |q_c(E,J)-V_c(E)|
 \le B(a)\mathcal T_a(c)\sqrt E
 \quad(0\le E\le za).
 \tag{7}
$$

One can take $A$ and $B$ from uniform bounds on the individual discarded tails

$$
 W_\gamma=\mathbf1_{\Omega_B^c}V_{\gamma a},
 \quad
 L_\gamma=\sum_J\int_{\Omega_B^c}(1+E)
                              |v_{\gamma a}(E)|\,d\omega_J,
 \quad
 N_\gamma^2=\sum_J\int_{\Omega_B^c}|v_{\gamma a}(E)|^2\,d\omega_J.
 \tag{8}
$$

Specifically, the accepted polynomial kernel bound gives a fixed $C_R$ with

$$
 \sqrt{Q(W_\gamma)}
 \le N_\gamma+\sqrt{C_R}L_\gamma,
 \qquad
 |(RW_\gamma)_J(E)|
 \le C_R(1+\log(2+za))L_\gamma\sqrt E.
 \tag{9}
$$

The suprema over $\gamma\in[3/10,\beta]$ of the right sides of (9), multiplied by $e^{4\pi\gamma a}$, give valid choices for $A(a),B(a)$.

To justify uniformity, the whole discarded domain has $E\ge\beta a\ge\gamma a$, so every tail is in the oscillatory Bessel region. The fixed-order entire quotient estimates used in [the original window proof](correlated-energy.md) are uniform on this compact range of $\gamma$ and give

$$
 L_\gamma+N_\gamma
 \le Ca^m e^{-4\pi\gamma a}.
 \tag{10}
$$

The exact null identity gives $Q(G_\gamma)=Q(W_\gamma)$ and $q_\gamma=v_{\gamma a}+RW_\gamma$. Apply the triangle inequality in the positive energy seminorm, and then the ordinary triangle inequality to the pointwise correction. This proves (7). There is no factor depending separately on $N(a)$: all growth is already included in $\mathcal T_a(c)$.

## Finite-charge support-function inequality

Let

$$
 M_{\rm low}(a)=\int\sqrt E\,d\mu_L^{(1)},\qquad
 M_{\rm box}(a)=\int_T h\sqrt E\,d\omega,
 \tag{11}
$$

and let

$$
 E_{\rm rest}(a)=
 \|P^{-1/2}R_\Omega\mu_L^{\rm rem}\|
       +\|P^{-1/2}R_\Omega\delta_{(b,0)}\|,
 \quad
 \mu_L^{\rm rem}=\mu_L^{\rm MWK}-\mu_L^{(1)}.
 \tag{12}
$$

For every nonzero coefficient list, the actual fixed-anchor source energy satisfies

$$
 \boxed{
 \inf_{|w|\le h}\sqrt{\mathcal J_B(w)}
 \ge
 \left[
 \frac{\mathcal D_a(c)}{A(a)\mathcal T_a(c)}
 -\frac{B(a)}{A(a)}
                  (M_{\rm low}(a)+M_{\rm box}(a))
 -E_{\rm rest}(a)
 \right]_+.
 }
 \tag{13}
$$

Equivalently, before division, a positive margin is

$$
 \mathcal D_a(c)
 -B(a)\mathcal T_a(c)(M_{\rm low}+M_{\rm box})
 -A(a)\mathcal T_a(c)E_{\rm rest}.
 \tag{14}
$$

This is a finite-$a$ inequality with the actual support function of the full box, not a sampled-point condition.

For a direct proof, replace $c$ by $-c$ if necessary so that its leading-source pairing is nonnegative. For

$$
 \nu_w=-\mu_L^{(1)}-\mu_L^{\rm rem}
                  +\delta_{(b,0)}+w\,d\omega,
 \tag{15}
$$

kernel symmetry bounds $|\langle G_c,R_\Omega\nu_w\rangle|$ below by (14): the box contributes at most $\int h|V_c|$, the two replacements of $q_c$ by $V_c$ cost the two moments in (11), and energy Cauchy–Schwarz bounds the remaining source terms by $\sqrt{Q(G_c)}E_{\rm rest}$. Finally,

$$
 |\langle G_c,R_\Omega\nu_w\rangle|
 \le\sqrt{Q(G_c)}\,
                   \|P^{-1/2}R_\Omega\nu_w\|
 \le A(a)\mathcal T_a(c)\sqrt{\mathcal J_B(w)}.
 \tag{16}
$$

This argument also covers a formally nonzero coefficient list whose compressed sum vanishes: then (14) cannot be positive.

To avoid needing a lower bound on $A$ in rate comparisons, choose a common polynomial majorant $P_*(a)\ge\max\{A(a),B(a),1\}$ in (7). Formula (13) remains valid in the simpler form

$$
 \boxed{
 \inf_{|w|\le h}\sqrt{\mathcal J_B(w)}
 \ge
 \left[
 \frac{\mathcal D_a(c)}{P_*(a)\mathcal T_a(c)}
       -M_{\rm low}(a)-M_{\rm box}(a)-E_{\rm rest}(a)
 \right]_+.
 }
 \tag{17}
$$

## Strict asymptotic transfer

The all-spin source and box estimates give

$$
 \limsup\frac{\log M_{\rm low}}a\le4\pi\sqrt\kappa,
 \qquad
 \limsup\frac{\log M_{\rm box}}a\le4\pi\sqrt z.
 \tag{18}
$$

The already established fixed-$q$ remainder estimate gives

$$
 \limsup\frac{\log E_{\rm rest}}a\le6.014884.
 \tag{19}
$$

For $z=27/100$, every rate in (18)–(19) is strictly below the required cap $4\pi\sqrt\beta=7.539822368615\ldots$. In particular, the replacement of the true switching function by its Bessel part costs rate at most $4\pi\sqrt{27/100}$.

Therefore, if a growing family has $\mathcal D_a(c)>0$ eventually and

$$
 \liminf_{a\to\infty}\frac1a
 \log\frac{\mathcal D_a(c)}{\mathcal T_a(c)}
 >4\pi\sqrt\beta,
 \tag{20}
$$

then (17) excludes the sufficient energy cap for **every** compensator in this target box. This remains an obstruction to the chosen source-energy initialization, not a universal modular-spectrum separator.

Conversely, the absence of (20) within a chosen window family establishes neither feasibility nor infeasibility. The family need not exhaust the Hilbert-space dual, the $\ell^1$ tail bound can be wasteful, and no primal inverse-energy upper estimate follows from it. A successful construction would still need actual source-dependent quadratic control.

## A sharper signed-tail cost

The coefficient triangle bound may lose cancellations in the discarded oscillatory tail. Those cancellations can also be retained without calculating an inverse or any continued arithmetic entry. For the signed sum itself, define

$$
 L_c=\sum_J\int_{\Omega_B^c}(1+E)|V_c(E)|\,d\omega_J,
 \qquad
 N_c^2=\sum_J\int_{\Omega_B^c}|V_c(E)|^2\,d\omega_J,
 \qquad
 \mathcal K_a(c)=N_c+\sqrt{C_R}L_c.
 \tag{21}
$$

Take $C_R\ge1$ in (9). Then

$$
 \sqrt{Q(G_c)}\le\mathcal K_a(c),\qquad
 |q_c(E,J)-V_c(E)|
 \le C_R(1+\log(2+za))L_c\sqrt E.
 \tag{22}
$$

For every $\mathcal K_a(c)>0$, the same proof as (13) gives

$$
 \boxed{
 \inf_{|w|\le h}\sqrt{\mathcal J_B(w)}
 \ge
 \left[
 \frac{\mathcal D_a(c)}{\mathcal K_a(c)}
 -\sqrt{C_R}(1+\log(2+za))
                    (M_{\rm low}+M_{\rm box})
 -E_{\rm rest}
 \right]_+.
 }
 \tag{23}
$$

We used $L_c/\mathcal K_a(c)\le1/\sqrt{C_R}$. Thus improving the signed-tail cost does not amplify the omitted switching-function correction by an unknown inverse constant.

These quantities are again one-dimensional known integrals. At almost every energy, let

$$
 m_B(E)=
 \sum_{\substack{J\in\mathbb Z,\ |J|\le E\\
       \sqrt{E+J}+\sqrt{E-J}>2\sqrt B}}
                  \frac1{\sqrt{E^2-J^2}}.
 \tag{24}
$$

Then $L_c=\int_B^\infty(1+E)|V_c(E)|m_B(E)\,dE$ and $N_c^2=\int_B^\infty|V_c(E)|^2m_B(E)\,dE$. For $B<E<2B$, the discarded spins are precisely $|J|<2\sqrt{B(E-B)}$; above $2B$, all physical rows are discarded. The fixed-order Bessel decay makes both integrals finite. Spin-edge singularities are handled by integration, not by a pointwise bound on $m_B$.

In particular,

$$
 \mathcal K_a(c)\le\operatorname{poly}(a)\mathcal T_a(c),
 \tag{25}
$$

but it can be smaller. The pilot below evaluates the simpler $\mathcal T_a$ score only. A failure of that score cannot rule out a separator using (23).

## A linear-size continuous certificate

The separate [analytic certificate](window-continuum-analytic.md) supplies an explicit way to replace sampled target cancellation by a continuous estimate for the **true** window combination. For an energy interval $I=[l,r]$, put

$$
 \Psi_I(\rho)
 =4\pi\sqrt{\beta\left[
      \beta-\frac{l+r}{2}+\frac{r-l}{2}\cosh\rho\right]}.
 \tag{26}
$$

The exact entire interior formulas obey a Bernstein-ellipse bound

$$
 \max_{\mathcal E_{I,\rho}}|V_c(ax)|
 \le K_{I,\rho}(a)\mathcal T_a(c)e^{a\Psi_I(\rho)},
 \tag{27}
$$

where $K_{I,\rho}(a)$ is explicitly given by positive Bessel normalizing differences in that note and is $O(a^{71/2})$, uniformly in the family size and coefficient conditioning. Chebyshev interpolation then gives a uniform remainder bounded by

$$
 \frac{4K_{I,\rho}(a)}{e^\rho-1}\,
 \mathcal T_a(c)e^{a\Psi_I(\rho)-n\rho}.
 \tag{28}
$$

For the source interval $[0,\kappa]$, degree $\lceil1.52a\rceil$ and $\rho=2$ make the source-weighted analytic error have rate below $7.506$. For the target $[.26,.27]$, degree $\lceil.64a\rceil$ and $\rho=3$ give box-weighted error below $7.485$. Both are strictly below the cap. The statement holds for the enlarged entropy-only box used below as well, since its total weight has the same exponential rate as $h$.

The remaining polynomial source integral and weighted absolute-polynomial target integral still require certified quadrature or root subdivision. Enclosed node values also need adequate absolute accuracy; the note gives the explicit node-error budget. Thus this is a scalable verification reduction, not a replacement for those integrations.

If the sharper signed-tail cost $\mathcal K_a$ is used, the error in (28) must be compared with $\mathcal K_a$, not silently with $\mathcal T_a$. The exact extra factor is $\mathcal T_a/\mathcal K_a$. Increasing each verification degree by at least $\rho^{-1}[\log(\mathcal T_a/\mathcal K_a)]_+$ offsets that factor. Linear-size verification still follows whenever this logarithm is $O(a)$; no such restriction is required for the finite formula (28).

The analytic note also gives an exact contour expression for windows on an equally spaced physical $B$ grid. It retains the two different adjacent-order Bessel normalizations, which cannot be replaced by their leading asymptotics inside an exponentially cancelling sum. This is a possible starting point for proving a limiting filter rate.

## Numerical exploration

The numerical exploration is intended to probe the ratio in (20), including its coefficient cost. Any finite quadrature or interpolation calculation is exploratory until the continuous support function, source integration, and asymptotic rate are controlled.

The [pilot script](window-continuum-pilot.py) uses $n+1$ equally spaced scales in a fixed macroscopic interval and solves exactly at the working precision for a combination of

$$
 \phi_i(E)=v_{\gamma_i a}(E)/v_{\gamma_i a}(\kappa a)
 \tag{29}
$$

that equals one at $\kappa a$ and vanishes at $n$ Chebyshev roots across the target. The resulting true-window coefficients are included in the weighted cost $\mathcal T_a$. The source integral uses (4) on every physical source row. The capacity uses the **enlarged** full-spin box

$$
 \bar h_{a,J}(E)
 =\exp\left[2\pi\sqrt a\,
             \bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)\right],
 \tag{30}
$$

which contains the actual box for all sufficiently large $a$. Dropping its polynomial suppression avoids a misleading finite-charge advantage.

The integral is split at integer spin edges and uses the substitution $E=E_{\rm left}+u^2$. Both source and absolute-value target integrals use finite Gauss–Legendre quadrature with floating-point nodes. Window evaluation and the interpolation solve use arbitrary precision. The solve residual certifies neither the continuous capacity nor the quadrature error.

The [first run](window-continuum-pilot.json) at $a=40,80$, scales $[.3,.36]$, had no positive surplus in the six sampled degrees. The [second run](window-continuum-pilot-high.json), at $a=160$ and scales $[.33,.36]$, gave:

| Degree $n$ | $a^{-1}\log(C_{\bar h}/|I|)$ | Positive surplus | $a^{-1}\log((|I|-C_{\bar h})/\mathcal T_a)$ |
| --- | --- | --- | --- |
| 26 | $0.070867$ | No | — |
| 38 | $-0.148048$ | Yes | $7.561853$ |
| 51 | $-0.385077$ | Yes | $7.268194$ |

Here $I$ is the computed all-spin leading-source pairing and $C_{\bar h}$ the computed enlarged-box capacity. More target zeros improve cancellation but can lose more through the weighted coefficient cost. Degree $38$ is a positive exploratory candidate, with its finite-$a$ score slightly above the asymptotic cap; degree $51$ is weaker.

The single [focused scaling run](window-continuum-pilot-scaling.json) doubled both $a$ and the successful degree, retaining scales $[.33,.36]$:

| Charge $a$ | Degree $n$ | $a^{-1}\log(C_{\bar h}/|I|)$ | $a^{-1}\log((|I|-C_{\bar h})/\mathcal T_a)$ |
| --- | --- | --- | --- |
| 160 | 38 | $-0.148048$ | $7.561853$ |
| 320 | 76 | $-0.205282$ | $7.581034$ |

At $a=320$, the $300$-digit solve had source-point residual $1.82\cdot10^{-238}$ and entropy-weighted zero-node residual less than $2.82\cdot10^{-167}$ relative to the source-point normalization. The coefficient $\ell^1$ sum consumed about $68.05$ decimal digits at that point. These diagnostics support the precision of the interpolation solve; they do not enclose the continuous integrals. The run used source quadrature order $32$ and target order $304$ on each segment and finished in about $449$ seconds on one CPU thread.

The increasing score and decreasing capacity ratio make this a concrete candidate for further certification. They do not establish a limiting exponent: even a rigorously enclosed positive score at one charge would not prove (20), and the polynomial factors in the energy estimate are not removed by quoting its finite-$a$ logarithm. The unresolved step is to control this growing true-window filter uniformly as $a\to\infty$, including its weighted coefficient cost and continuous target capacity. The interpolation certificate above addresses continuous verification at a fixed charge; the exact contour formula in the analytic note preserves the normalizations needed for a rate argument. No exponent in the current gap interval changes on the basis of these pilot calculations.

## Reproduction

Run from the repository root. Each command uses one numerical-library thread and writes a separate output file:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run --with numpy --with mpmath python \
research/integral-modular-extremal-gap/work/window-continuum-pilot.py \
--a 40,80 --ratio 0.08,0.12,0.16 --gamma-lo 0.3 --order 20 --dps 100 \
--output research/integral-modular-extremal-gap/work/window-continuum-pilot.json

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run --with numpy --with mpmath python \
research/integral-modular-extremal-gap/work/window-continuum-pilot.py \
--a 160 --ratio 0.16,0.24,0.32 --gamma-lo 0.33 --order 32 --dps 180 \
--output research/integral-modular-extremal-gap/work/window-continuum-pilot-high.json

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run --with numpy --with mpmath python \
research/integral-modular-extremal-gap/work/window-continuum-pilot.py \
--a 320 --ratio 0.2375 --gamma-lo 0.33 --order 32 --dps 300 \
--output research/integral-modular-extremal-gap/work/window-continuum-pilot-scaling.json
```

The current script retains the scale and normalized-coefficient arrays at the full working precision. The first two saved outputs were produced before that retention change and contain only $35$ significant digits per coefficient; those rounded arrays must not be reused for a cancelling evaluation. The interpolation problem and its parameters fully specify the rerun. The scaling output retains all $300$ digits. None of the commands performs an inverse calculation or constitutes a rigorous numerical certificate.
