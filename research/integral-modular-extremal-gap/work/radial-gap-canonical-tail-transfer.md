# Integer transfer with a radial gap and an arbitrary finite head

A positive finite head can be integerized without imposing a shaped empty band or a canonical density floor on that head. The actual radial support condition $E\ge\kappa a$ is retained. If the completed spectrum already has the required canonical exterior beyond $\Omega_{\beta a}$, the strict cutoff condition is

$$
\boxed{\qquad
\kappa\le\beta,
\qquad
\beta-\frac\kappa2<\sqrt\beta.
\qquad}
\tag{RGT-1}
$$

Every finite positive measure in the head is allowed, including arbitrarily large real or irrational atomic weights. The proof uses bounded cumulative rounding discrepancy rather than its mass. It does not construct the canonical exterior for an arbitrary positive real modular input. Thus no equality of the full real and integer gap slopes follows.

The [entry](../ENTRY.md) was reread in full. The complete inverse column, input analyticity and protected-prefix tail schedule are accepted from [nonnegative-annulus integer transfer](nonnegative-annulus-integer-transfer.md), abbreviated NAI. The new step is the radial support geometry below; the shaped band need not be empty below its outer boundary. This deduction awaits independent review.

## Statement

Fix $\kappa>0$ and $\beta$ satisfying (RGT-1), and put $g_a=\kappa a$, $C_a=\beta a$. Define

$$
b(E,J)=\frac{E+\sqrt{E^2-J^2}}2,
\qquad
\Omega_C=\{(E,J):E\ge|J|,\ J\in\mathbb Z,\ b(E,J)\le C\}.
\tag{RGT-2}
$$

Suppose an unbounded charge family has an exactly modular completion $F_a$ with the original unit canonical vacuum, zero scalar threshold, and these primary data:

* On $\Omega_{C_a}$, its measure is a finite nonnegative Borel measure $\mu_a$, supported on $E\ge g_a$.
* On $\Omega_{C_a}^c$, it has an ordinary density $r_a\,d\omega$, with the canonical exterior estimate

$$
\begin{aligned}
|r_a(E,J)-\rho_a^{(1)}(E,J)|
&\le\tfrac14H_{a,J}^{\xi}(E),\\
H_{a,J}^{\xi}(E)
&=\xi(a+E+1)^{-10}e^{A_{a,J}(E)},\\
A_{a,J}(E)
&=2\pi\sqrt a\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr),
\end{aligned}
\tag{RGT-3}
$$

for each fixed sufficiently small $\xi>0$ and all sufficiently large charges in the family. The vacuum, measure and completed modular function use the same normalization as NAI. In particular all thermal sums converge. No pointwise positivity is assumed at exterior spin edges, where the canonical leading numerator vanishes.

Then every sufficiently large charge in that family admits a positive discrete integral modular spectrum with that same vacuum, zero threshold, and shifted primary gap at least $g_a$. No unit atom at the lower endpoint is required. No upper rate for $\mu_a(\Omega_{C_a})$ is required, and no lower density bound, integer row mass or ordinary density hypothesis is imposed on $\mu_a$.

The explicit cutoff range is

$$
\kappa\le\beta<\beta_+(\kappa),
\qquad
\beta_+(\kappa)=\frac{1+\kappa+\sqrt{1+2\kappa}}2.
\tag{RGT-4}
$$

It is nonempty for $0<\kappa<4$. The condition is sufficient, not a necessary restriction on canonical-tail transfer.

## Finite head replacement

Only the rows $|J|\le2C_a$ meet $\Omega_{C_a}$. On row $J$, put $j=|J|$ and

$$
L_J=\max\{j,g_a\},
\qquad
V_J=C_a+\frac{J^2}{4C_a},
\qquad
u=\sqrt{E-j}.
\tag{RGT-5}
$$

Rows with $L_J>V_J$ are empty. A nonempty row is contained in $[L_J,V_J]$, and its $u$ interval has length at most $\sqrt{C_a}$. The equality rows $j=2C_a$ can contain boundary atoms and are included.

If the row mass is $m_J$, replace it by $N_J=\lfloor m_J+1/2\rfloor$ unit atoms at its midpoint quantiles $1/2,3/2,\ldots,N_J-1/2$. A quantile belongs to the closed support of the original finite measure. Hence all new atoms obey $E\ge g_a$, including when a whole row is atomic or the original first multiplicity is smaller than one. If $N_J=0$, the row is removed. Let $Q_a$ be the resulting finite integral measure and set $\nu_a=Q_a-\mu_a$.

For every continuously differentiable row test $G_J$,

$$
\left|\int G_J\,d\nu_{a,J}\right|
\le\frac12\left(
|G_J(u_{J,+})|
+\int_{u_{J,-}}^{u_{J,+}}|G'_J(u)|\,du
\right).
\tag{RGT-6}
$$

This is exactly NAI's cumulative-discrepancy estimate. Its endpoint term includes the nonzero row mass defect. It also holds for a zero-length interval, where only that term remains. Neither the number of original atoms nor their coefficients occur on the right.

## Radial inverse-column cost

Use the full shaped inverse and complete zero-band threshold anchor on $\Omega_{C_a}$. Write $\mathcal K_{C_a}(x,z)$ for the exterior numerator of the completed repair whose band response is $\delta_z$. NAI's estimate gives, for every fixed $q>4\pi$,

$$
\mathcal K_{C_a}(x,z)=R(x,z)+\mathcal N_{C_a}(x,z),
\qquad
|\mathcal N_{C_a}(x,z)|
\le\operatorname{poly}(a,E_x)
e^{q\sqrt{C_a^2-C_aE+J^2/4}+o(a)}
\tag{RGT-7}
$$

on real physical inputs $z=(E,J)\in\Omega_{C_a}$, together with its stated complex continuation. This is the full completed column, including the direct anchor density.

For inputs in the actual head, $g_a\le E\le2C_a$ and $|J|\le E$. Therefore

$$
\begin{aligned}
0\le C_a^2-C_aE+J^2/4
&\le(C_a-E/2)^2\\
&\le(C_a-g_a/2)^2.
\end{aligned}
\tag{RGT-8}
$$

This bound retains the radial gap. In particular, no requirement that $\Omega_{g_a}$ be empty has been used. The worst continuous geometry is the spin edge at $E=|J|=g_a$; integer-spin sampling can only reduce the maximum.

Continue $u$ to its fixed-radius complex circle. As in NAI, the energy changes by $O(\sqrt a)$, so the square-root exponent in (RGT-7) increases by at most $O(a^{3/4})$. Cauchy's estimate consequently gives the same bound for the first input-$u$ derivative. The scalar row is separated from zero by $g_a>0$; nonzero-spin edge columns are even entire in $u$. The raw kernel and its derivative have the slower output bound $\operatorname{poly}(a,E_x)e^{c\sqrt{E_x}}$, with fixed $c$.

Apply (RGT-6) to these complete columns and sum the $O(a)$ rows. The exact threshold-free repair with band response $\nu_a$ has exterior numerator $e_a$ satisfying

$$
|e_a(E,J)|
\le\operatorname{poly}(a,E)
\left[
e^{q(\beta-\kappa/2)a+o(a)}+e^{c\sqrt E}
\right].
\tag{RGT-9}
$$

Outside $\Omega_{C_a}$, the canonical action obeys $A_{a,J}(E)\ge4\pi\sqrt\beta\,a$. Its increase with output energy absorbs every polynomial and the slower raw-kernel term. Choose

$$
4\pi<q<\frac{4\pi\sqrt\beta}{\beta-\kappa/2},
\tag{RGT-10}
$$

which is possible precisely because of the strict inequality in (RGT-1). Then

$$
\limsup_{a\to\infty}\frac1a\log
\sup_{\Omega_{C_a}^c}\frac{|e_a|}{H_{a,J}^{\xi}}
\le q(\beta-\kappa/2)-4\pi\sqrt\beta<0.
\tag{RGT-11}
$$

The repair thus replaces the entire head by $Q_a$, keeps zero measure on $E<g_a$, and improves the exterior invariant from (RGT-3) to $|r_a+e_a-\rho_a^{(1)}|\le H^\xi/2$ for sufficiently large charge. No source-variation bound has been substituted for the complete column estimate.

## Protected tail limit

Apply NAI's least-front integer tail schedule starting at $\Omega_{C_a}$. Its protecting rectangular cutoff contains the entire finite integral head and all previously processed cells. Since $C_a\ge g_a$, every exterior point and every future cell has energy at least $g_a$; the smaller radial gap is therefore protected throughout.

The schedule uses only the canonical exterior error invariant and the finiteness of the protected head. Its positive unit-weight cell design, all-spin estimates, summable complete errors, local stabilization and thermal convergence apply unchanged. Choose the fixed cell-degree coefficient, then the small $\xi$, and finally the charge threshold, as in NAI. The infinite stabilized limit has positive integer multiplicities, finitely many primaries below each finite energy, all-temperature convergence and exact $S,T$ modularity. Its nonempty canonical tail ensures a nonempty primary spectrum. The vacuum and scalar threshold stay unchanged.

## Scope of a splice consequence

Under the stated hypotheses along an unbounded charge family, the resulting physical gap $\Delta_1\ge(1+\kappa)a$ implies $\gamma_{\mathbb Z}\ge(1+\kappa)/12$. More generally, if actual positive real inputs with asymptotic shifted gap $\kappa a$ can be replaced by completions satisfying (RGT-2)--(RGT-3), with radial gap loss $o(a)$ and a fixed admissible cutoff ratio, the same slope transfers by first fixing any smaller radial ratio and then taking its limit. The head may be changed in the replacement; exact agreement with the original real coefficients is unnecessary. Such a replacement is an additional construction, not a consequence of radial modularity or positivity established here.

Two tempting shortcuts do not supply it. The [positive spatial kernel](../input/paper/appendices/B-inversion-repair.tex) has spectral multiplier $h_{1/2}(r)=\pi/[r\sinh(\pi r)]$, so the canonical completion is not an idempotent reconstruction of an arbitrary modular input. Its compact-seed formula cannot simply be summed over an exponentially growing spectrum and rearranged as a head-minus-tail identity. Also, a finite positive-form energy source has locally $L^2$ physical response by [shaped inversion, equation (7)](shaped-inverse.md); an atomic input cannot itself be such a response on a band containing one of its atoms. A small automorphic $L^2$ norm therefore does not by itself give the required source energy.

The actual arbitrary-input canonical splice remains open. The theorem above settles the subsequent integer transfer under an earlier canonical exterior and keeps the full radial gap, without imposing a shaped gap, a positive head floor, controlled head multiplicities or a protected first atom.
