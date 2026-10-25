# Actual source reduction for positive shaped quadrature

The exact canonical measure admits positive row quadrature above the proposed shaped gap, with a degree proportional to the charge. This supplies a positive band target for every integer spin. It does not yet supply an affordable modular initializer: the quadrature discrepancy must be estimated against the actual inverse, and its raw exterior response also needs cancellation.

The subsequent [raw-tail theorem](positive-quadrature-raw-tail.md) proves the required full-spin raw cancellation for every fixed degree ratio in $[.65,.66]$. At the schedule $n=\lfloor.66a\rfloor$, the [all-spin Gaussian inverse obstruction](all-spin-gaussian-inverse-obstruction.md) proves that the actual complete nonraw cost has lower limiting rate at least $8.1014197206\ldots$, above the reserve. Two actual windows remove oscillatory zeros, so this failure of the strict nonraw-budget criterion holds on every unbounded charge family for that schedule. The reduction formulas below remain valid. Other degree schedules, quadrature on a smaller subband, and exterior estimates using additional cancellation are not excluded.

The full MWK remainder on the entire outer shaped band, the protected unit atom, and the threshold anchor already have strict margins below the exterior reserve. Thus the unresolved source is precisely the positive canonical quadrature discrepancy. Its total variation has the reserve's exponent, so a strict source-variation estimate cannot close this version of the construction.

The [entry](../ENTRY.md) was reread in full. The positive quadrature theorem is [shaped positive quadrature](shaped-positive-quadrature-gap.md). The accepted full inverse and anchor are from [shaped inversion](shaped-inverse.md), and the source seminorm and MWK remainder estimate are from [source energy](source-energy.md). This is a new reduction, not a new initializer or gap bound; it awaits independent review.

## Positive target

Fix

$$
\kappa=.15,\qquad \beta=.36,\qquad D=\kappa a,\qquad C=\beta a,
\qquad T=4\pi\sqrt\beta.
\tag{PQS-1}
$$

Write $\mu_a^{(1)}=\rho_a^{(1)}\mathbf1_{\Omega_C}d\omega$ for the exact positive denominator-one measure. On row $J$, put $j=J/a$ and

$$
v=\frac{\sqrt{E+J}+\sqrt{E-J}}{2\sqrt a},\qquad
\frac Ea=v^2+\frac{j^2}{4v^2},\qquad
d\omega_J=\frac{2\,dv}{v}.
\tag{PQS-2}
$$

For any fixed

$$
0<\alpha<\pi(\sqrt\beta-\sqrt\kappa)
=.6682219893\ldots,
\tag{PQS-3}
$$

take $n=\lfloor\alpha a\rfloor$ and use the positive $n$-point Gaussian rule of each nonempty canonical row. Denote their sum by $Q_a$. The cited quadrature theorem proves, uniformly in all the integer rows, that these nodes lie outside $\Omega_D$ for all sufficiently large $a$. Their $v$-moments through degree $2n-1$ agree exactly with those of $\mu_a^{(1)}$. Rows already outside the inner shaped band need no separate gap constraint. There are finitely many rows and atoms at each charge.

The target positive-energy measure in $\Omega_C$ is therefore

$$
\lambda_a=Q_a+\delta_{(D,0)}.
\tag{PQS-4}
$$

The protected atom has multiplicity one, and every other target atom has shifted energy strictly greater than $D$. No canonical density floor is asserted. A positive ordinary band measure is the appropriate target for [nonnegative annulus integer transfer](nonnegative-annulus-integer-transfer.md), once its full exterior hypothesis has been proved.

## Exact inverse source

Define the two ordinary signed measures

$$
\sigma_a=Q_a-\mu_a^{(1)},\qquad
\mu_a^{\rm rem}=(\rho_a^{\rm MWK}-\rho_a^{(1)})
\mathbf1_{\Omega_C}d\omega,
\qquad
\nu_a=\sigma_a-\mu_a^{\rm rem}+\delta_{(D,0)}.
\tag{PQS-5}
$$

All are actual finite measures at each charge. In particular, this definition retains the exact MWK density and every spin row, rather than replacing the full source by its leading exponential action.

Let $P_C=I+R_{\Omega_C}$, and use the same fixed remote anchor $\theta_C$ and normalization $I_C$ as in shaped inversion. Put

$$
f_\nu=P_C^{-1}(R\nu_a)_{\Omega_C},\qquad
z_\nu=t(\nu_a-f_\nu d\omega),\qquad
\chi_a=\nu_a-f_\nu d\omega+(6-z_\nu)\theta_Cd\omega.
\tag{PQS-6}
$$

The full modular completion of this ordinary seed has source threshold $6$ and exact prescribed positive-energy band measure (PQS-4). Its exterior correction to the original MWK density is exactly

$$
(R\nu_a)_J(E)-(Rf_\nu)_J(E)
 +(6-z_\nu)\mathcal A^{\rm num}_{C,J}(E).
\tag{PQS-7}
$$

Here $\mathcal A_C^{\rm num}$ includes the direct remote-anchor density. The formula therefore does not omit a direct seed, threshold correction, or exterior anchor interval.

Moment matching gives zero ordinary mass on every row of $\sigma_a$. Its scalar first $v$-moment also vanishes. Consequently the continued arithmetic constant in the raw kernel and the scalar rank term cancel exactly for this discrepancy, and $t(\sigma_a)=0$. This does **not** imply $z_{\sigma_a}=0$: the inverse contribution to the repaired threshold must still be retained.

Nor does $v$-moment matching automatically cancel every ordinary energy moment on a nonzero spin row. Equation (PQS-2) makes $E$ a rational function of $v$ there. An estimate for only the scalar cosine kernel is insufficient for the raw full-spin term in (PQS-7).

## The entire MWK remainder is affordable

Use the complete nonraw seminorm

$$
\mathcal E_C(\nu)^2
=Q_C\bigl(P_C^{-1}(R\nu)_{\Omega_C}\bigr)
 +|z_\nu|^2Q(\theta_C).
\tag{PQS-8}
$$

It satisfies the triangle inequality. For a fixed $q>4\pi$, the accepted column and normalized-anchor bounds give

$$
\mathcal E_C(\nu)
\le\operatorname{poly}(a)e^{o(a)}
\sum_J\int_{\Omega_C}
e^{q\sqrt{C^2-CE+J^2/4}}\,d|\nu_J|(E).
\tag{PQS-9}
$$

The accepted remainder estimate is
$|\rho^{\rm rem}_{a,J}(E)|\le\operatorname{poly}(a,E)e^{2\pi\sqrt{aE}}$,
including its integrable scalar-origin version. On the whole shaped band, $x=E/a$ and $j=J/a$ obey $|j|\le x\le2\beta$. Thus

$$
\sqrt{\beta^2-\beta x+j^2/4}\le\beta-x/2,
\qquad
\limsup a^{-1}\log\mathcal E_C(\mu_a^{\rm rem})
\le\max_{0\le x\le2\beta}
\{2\pi\sqrt x+q(\beta-x/2)\}.
\tag{PQS-10}
$$

For $q$ fixed sufficiently close to $4\pi$, the maximizing point is $x=(2\pi/q)^2<2\beta$, and the bound becomes

$$
q\beta+\frac{2\pi^2}{q}
\longrightarrow 4\pi\beta+\frac\pi2
=6.0946897479\ldots<T.
\tag{PQS-11}
$$

Choose one such $q$ and its associated anchor once. There is no need to pass to a limiting anchor. The remainder's ordinary variation has upper rate $2\pi\sqrt{2\beta}<T$, so its raw exterior term is also affordable by the physical full-kernel estimate. The protected atom and the six extra anchors have the already available bounds

$$
\limsup a^{-1}\log\mathcal E_C(\delta_{(D,0)})
\le q\sqrt{\beta(\beta-\kappa)}<T,
\qquad
\limsup a^{-1}\log\bigl(6\sqrt{Q(\theta_C)}\bigr)
\le q\beta<T.
\tag{PQS-12}
$$

The subtraction of the full-band remainder therefore does not create a new cost bottleneck.

## The remaining pair of estimates

The canonical quadrature discrepancy needs both a strict nonraw margin

$$
\limsup_{a\to\infty}a^{-1}\log\mathcal E_C(\sigma_a)<T
\tag{PQS-13}
$$

and a strict exterior bound for its raw term. One sufficient formulation of the latter, with the canonical reference envelope $H_{a,J}^{\xi}$ from the transfer theorem, is

$$
\sup_{(E,J)\notin\Omega_C}
\frac{|(R\sigma_a)_J(E)|}{H_{a,J}^{\xi}(E)}
\le e^{-\delta a}
\quad\text{for some fixed }\delta>0.
\tag{PQS-14}
$$

Equations (PQS-7)--(PQS-14), the accepted complete exterior estimate, and the smaller canonical action of the exterior MWK remainder would give the full exterior envelope required by nonnegative annulus integer transfer. Positive quadrature weights could then be integerized by that transfer. Thus integrality is downstream of these two analytic estimates.

The inverse part of (PQS-13) has the exact dual formulation

$$
\sqrt{Q_C(P_C^{-1}R\sigma_a)}
=\sup_{Q_C(f)>0}
\frac{|\int (Rf)_J(E)\,d\sigma_{a,J}(E)|}{\sqrt{Q_C(f)}}.
\tag{PQS-15}
$$

The threshold component is a second quadrature error, against the actual normalized function $\zeta_J(E)/\sqrt{I_C}$. Both functions obey the accepted complex shaped bound

$$
\frac{|(Rf)_J(E)|}{\sqrt{Q_C(f)}},\quad
\frac{|\zeta_J(E)|}{\sqrt{I_C}}
\le\operatorname{poly}(a)
e^{q\sqrt C\operatorname{Re}\sqrt{\tau_J-E}}.
\tag{PQS-16}
$$

These are the actual operator and anchor test classes. Applying a worst inverse norm after an estimate for $R\sigma_a$ loses this source-sensitive information and does not establish (PQS-13).

There are two useful distinctions. First, $Q_a$ is atomic and $\mu_a^{(1)}$ is absolutely continuous, while their total masses agree. Therefore

$$
\|\sigma_a\|_{\rm TV}=2\mu_a^{(1)}(\Omega_C),\qquad
\lim a^{-1}\log\|\sigma_a\|_{\rm TV}=T.
\tag{PQS-17}
$$

A strict variation cap is unavailable for this exact replacement. Second, the seed in (PQS-6) contains atoms, so a density-only compact energy criterion cannot be applied to it directly. The mixed raw-plus-nonraw formulation (PQS-13)--(PQS-14) is the relevant interface. Neither observation rules out cancellation in the complete exterior response.

## Scope of the cold-window diagnostic

The actual cold window offers a possible lower test for (PQS-13), but replacing it by its positive Bessel transform changes the test. For fixed window order $m=32$, write $s=1-E/C$. Apart from their common positive normalizer, the two cold terms are

$$
\begin{aligned}
Hf(E)&=(2\pi C)^{m+1}
\sum_{k\ge0}\frac{(4\pi^2C^2s)^k}{k!(m+k+1)!},\\
f(E)&=(2\pi C)^m s^m
\sum_{k\ge0}\frac{(4\pi^2C^2s)^k}{k!(m+k)!}.
\end{aligned}
\tag{PQS-18}
$$

The actual normalized negative window is proportional to $Hf-f$, not to $Hf$ alone. For $k\ge m$, its two coefficients have exact ratio

$$
\frac{[s^k]f}{[s^k]Hf}
=\frac{(m+k+1)!}{(k-m)!(2\pi C)^{2m+1}}.
\tag{PQS-19}
$$

This ratio crosses one for degrees of order $2\pi C$. Hence the positive-series Peano argument for $Hf$ cannot be transferred to the actual window without controlling the compact term. In the shaped-radius coordinate, even scalar energy is $E=av^2$, which introduces a further derivative-sign issue. Weighted Gaussian resolvent estimates and cold-window errors remain promising diagnostics, but no actual inverse-energy upper bound or Gaussian initializer obstruction is proved here.

The established reduction supplies the positive all-spin target and removes the full MWK remainder from its unresolved cost. The later results linked above now establish (PQS-14) in the stated degree range and disprove (PQS-13) for the fixed $.66$ schedule. A different positive moment design, support choice, or estimate for the complete exterior response is still required to obtain an initializer.
