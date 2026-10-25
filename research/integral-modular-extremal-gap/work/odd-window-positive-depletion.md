# Positive depletion matching an actual odd-window block

A positive head above the proposed gap can match any fixed number of consecutive actual odd windows, without matching their compact and Hankel summands separately or imposing ordinary mass conservation. The base order may be fixed or may grow as $n_a/a\to c$ for any fixed $c>0$. For a block of at least two windows, the construction necessarily uses both additions and depletion of the canonical density on allowed warm strips.

The result is uniform over all changed integer-spin rows. The final density retains at least half of the canonical density throughout the allowed annulus, the prescribed scalar unit remains at the gap, and the raw source variation has a strict reserve margin. The number of matched modes is fixed: this does not establish feasibility for a linearly growing number of independent moments or bound the complete inverse correction.

The [entry](../ENTRY.md) was reread in full. The exact window is from [joint Bessel and cutoff order](joint-window-order.md), and the canonical row measure is from [positive quadrature above a shaped gap](shaped-positive-quadrature-gap.md). The elementary coefficient-ratio estimate used below is proved by the positive-series mean and variance identities in [the augmented Bessel gap obstruction](bessel-order-gap-obstruction.md). The present construction keeps the actual odd combination intact. These deductions await independent review.

## Fixed geometry and moment block

Set

$$
\kappa=.15,\quad b=.27,\quad\beta=.36,\quad
D=\kappa a,\quad B=\beta a,\quad d=\sqrt\kappa,\quad
\eta=\frac1{200},\quad
S_a=\Omega_{ba}\cap\{|J|\le2D\}.
\tag{OWD-1}
$$

For $j=|J|/a$, use the shaped coordinate $E/a=x_j(v)=v^2+j^2/(4v^2)$ and write $d\mu_{a,J}=w_{a,J}(v)dv$ for the positive leading canonical measure. The cleared portion is $v\le d$; the source ends at $v=\sqrt b$. Every source energy is below $53a/150<B$.

Fix $N\ge1$. Either take a fixed admitted base order $n_a=n\ge32$, or take integers $n_a\ge32$ with $n_a/a\to c>0$. The $N$ actual functions to be matched are

$$
u_{n_a+r,B}=H_{-n_a-r}(B,\cdot)-H_{n_a+r+1}(B,\cdot),
\qquad 0\le r<N.
\tag{OWD-2}
$$

On the source these are exactly the compact-minus-Hankel windows. Dividing each by its nonzero unit-origin normalizer gives the same moment equations for $U_{n_a+r,B}$.

Choose fixed strip centers $v_i=d+\eta+i\eta/(N+1)$, $1\le i\le N$, and let $I_{a,i}=[v_i-a^{-1},v_i+a^{-1}]$. For sufficiently large $a$ these strips are disjoint, lie above the gap, and lie inside every changed source row. They remain a fixed distance from every physical row opening.

## Uniform warm reserve

Put $K_a(E)=H_{n_a+1}(B,E)>0$. For nonnegative orders, the positive-series coefficient estimate gives

$$
0<\frac{H_{m+1}(B,ax)}{H_m(B,ax)}
\le\sqrt{\frac\beta{\beta-x}},
\qquad
\frac{H_{m+1}(B,ax)}{H_m(B,ax)}
\longrightarrow q_c(x):=
\frac{4\pi\beta}{c+\sqrt{c^2+16\pi^2\beta(\beta-x)}}
\tag{OWD-3}
$$

when $m/a\to c\ge0$. Convergence is uniform on compact intervals below $\beta$. These statements follow from the coefficient mean bounds $r-1/2\le\mathbb E L\le r$; no Bessel saddle expansion is needed.

The canonical logarithmic derivative is at least $2A_a=4\pi a+O(1)$. Also $(d+2\eta)^2<.16$ and $\beta>2(.16)$. For all physical $v\le d+2\eta$, the negative contribution from $K_a$ is bounded using (OWD-3). With $u=j^2/(4v^4)\in[0,1]$, its ratio to $4\pi a$ has square at most
$\beta v^2(1-u)^2/[\beta-v^2(1+u)]\le.288$.
The last expression decreases with $u$ and increases with $v$ in this range. Hence, uniformly in every changed row,

$$
\partial_v\log\bigl(w_{a,J}(v)K_a(a x_j(v))\bigr)
\ge\frac{4\pi}{3}a
\quad\text{for all sufficiently large }a.
\tag{OWD-4}
$$

Thus the weighted mass in each warm strip exceeds the weighted mass of the entire cleared portion by an exponential factor. More precisely, with
$W_{a,J,i}=\int_{I_{a,i}}K_a\,d\mu_{a,J}$,

$$
\frac{\int_{v\le d}K_a\,d\mu_{a,J}}{W_{a,J,i}}
\le C e^{-\delta_0 a}
\tag{OWD-5}
$$

for a fixed $\delta_0>0$. This follows by integrating (OWD-4) to bound the cold integral by its endpoint density divided by $(4\pi/3)a$, and bounding the strip integral from below by its width times its minimum density. A row whose cleared portion is empty has zero numerator. The estimate therefore remains uniform when an integer row approaches its opening.

## Exact finite correction

For the moment matrix, divide its $i$th column by $W_{a,J,i}$. The adjacent-order limit (OWD-3), the identity $H_{-m}=(1-x/\beta)^mH_m$, and the shrinking strip width give

$$
-\frac{\int_{I_{a,i}}u_{n_a+r,B}\,d\mu_{a,J}}
{W_{a,J,i}}
\longrightarrow F_r(q_i),\qquad
F_r(q)=
\begin{cases}
q^r-q^{-2n-r-1},&n_a=n\text{ fixed},\\
q^r,&n_a/a\to c>0,
\end{cases}
\tag{OWD-6}
$$

where $q_i=q_0(x_j(v_i))$ in the fixed-order case and $q_i=q_c(x_j(v_i))$ in the extensive-order case. In both cases the $q_i$ increase strictly with $i$, uniformly for $0\le j\le.3$.

The limiting matrix is invertible. For an extensive base it is a Vandermonde matrix. For a fixed base, put $s_i=\log q_i>0$; after a positive column factor its entries are $\sinh((n+r+1/2)s_i)$. This kernel has positive ordered minors: expand its positive power series and apply Cauchy–Binet to the generalized Vandermonde matrices in $n+r+1/2$ and $s_i$. Compactness in $j$ gives a uniformly bounded inverse for fixed $N$ and fixed base regime. Hence the exact moment matrix is also invertible for all sufficiently large $a$.

Solve for real coefficients $\alpha_{a,J,i}$ by

$$
\sum_{i=1}^N\alpha_{a,J,i}
\int_{I_{a,i}}u_{n_a+r,B}\,d\mu_{a,J}
=\int_{v\le d}u_{n_a+r,B}\,d\mu_{a,J}
-\mathbf1_{J=0}u_{n_a+r,B}(D),\qquad 0\le r<N.
\tag{OWD-7}
$$

For fixed $N$, the absolute cold moment is at most a constant times $\int_{v\le d}K_a\,d\mu_{a,J}$. This follows from the same finite adjacent-order ratios and $H_{-m}=(1-x/\beta)^mH_m$, uniformly on the cold source. The prescribed unit term in the scalar row is exponentially smaller than its cold weighted mass: the latter has the additional canonical factor $e^{4\pi d a+o(a)}$. Equations (OWD-5)–(OWD-7) therefore give

$$
\max_{J,i}|\alpha_{a,J,i}|\le e^{-\delta a}
\tag{OWD-8}
$$

for some $\delta>0$ and all sufficiently large $a$. Constants and the onset may depend on $N$ and the chosen base-order regime.

The resulting positive head is

$$
Q_a=
\mu_a^{(1)}|_{S_a\setminus\Omega_D}
+\sum_{J,i}\alpha_{a,J,i}\,
\mu_{a,J}|_{I_{a,i}}
+\delta_{(D,0)}.
\tag{OWD-9}
$$

Although individual corrections are signed, the final density on every strip is $(1+\alpha_{a,J,i})\rho_a^{(1)}\ge\rho_a^{(1)}/2$. Elsewhere in the allowed part of $S_a$ it remains canonical. Adding the unchanged canonical measure on $\Omega_B\setminus S_a$ supplies the same floor throughout the full allowed annulus. The only support at the first scalar energy is the prescribed unit. For $\sigma_a=Q_a-\mu_a^{(1)}|_{S_a}$, (OWD-7) is exactly

$$
\int U_{n_a+r,B}(E)\,d\sigma_{a,J}(E)=0
\quad\text{on every changed row and for }0\le r<N.
\tag{OWD-10}
$$

No ordinary row-mass equation or separate $H_m$ equation was imposed.

## Depletion and raw cost

For $N\ge2$, the scalar coefficients in (OWD-7) contain both signs. The cold weighted canonical measure concentrates at $v=d$ by (OWD-4). Its ratio of the first two negative window moments tends to $F_1(q(d^2))/F_0(q(d^2))$. Every warm column has a strictly larger limiting ratio. For the extensive base this ratio is $q$, which increases with energy. For the fixed base it is

$$
\frac{\sinh((n+3/2)s)}{\sinh((n+1/2)s)},
\qquad s=\log q>0,
\tag{OWD-11}
$$

which increases because $t\coth t$ increases on $t>0$. The unit term is negligible in this ratio. Nonnegative coefficients could only produce a ratio within the warm-column range, so at least one coefficient is negative. Since the first target moment is negative and every warm first moment is negative, at least one coefficient is positive as well. The construction thus includes actual canonical depletion, while preserving positivity of the final head.

There is also a uniform raw variation margin. The cold endpoint has canonical density at most $e^{4\pi d a+o(a)}$. For a strip point, $x_j(v)-x_j(d)<.008$ and $x_j(v)<.31$. The exact logarithmic derivative bound in (OWD-3) therefore gives

$$
\frac{K_a(a x_j(d))}{\inf_{v\in I_{a,i}}K_a(a x_j(v))}
\le e^{.14a+o(a)},\qquad
\limsup_{a\to\infty}\frac1a\log\|\sigma_a\|_{\mathrm{TV}}
\le4\pi\sqrt\kappa+.14<4\pi\sqrt\beta.
\tag{OWD-12}
$$

To obtain the second bound, use the normalized inverse of the finite moment matrix to bound each correction mass by its cold weighted moment divided by the minimum strip value of $K_a$. Equation (OWD-4) bounds that cold weighted moment by the endpoint density times $K_a(a x_j(d))$ and a polynomial factor. Summing the fixed number of strips and the $O(a)$ changed rows adds no exponential cost. The removed cold canonical mass and the unit also satisfy (OWD-12).

This gives a concrete positive, depleted head with exact actual odd-window cancellations and inexpensive raw variation. Arbitrarily large linear base order is compatible with any fixed block width, so the augmented Bessel ceiling cannot be interpreted as a ceiling on the largest individual actual-window order. A linearly growing block width, the complete inverse and threshold cost, and full ordinary exterior positivity remain unproved. No admissible modular initializer or new primary-gap bound follows from the present construction.
