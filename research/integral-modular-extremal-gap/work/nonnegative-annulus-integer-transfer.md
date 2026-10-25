# Integer transfer from a nonnegative annulus

A finite nonnegative annulus can be replaced directly by positive unit atoms, with an exponentially small complete exterior error. The replacement uses rowwise quantile rounding and the sharp analytic inverse-column estimate. Its cost depends on the bounded cumulative rounding discrepancy, not the annulus mass or a positive lower density bound.

Consequently the [energy-only transfer](energy-floor-integer-transfer.md) needs only nonnegativity on the full annulus. A fixed positive canonical floor is unnecessary. Zero intervals created by the full obstacle are allowed: integerize the finite annulus first, protect that entire integer prefix, and then apply the existing high-energy tail schedule. The full-annulus nonnegativity and below-reserve energy bound remain unproved for the proposed repair, so no new unconditional gap follows.

The [entry](../ENTRY.md) was reread in full. The bounded-discrepancy quantile formula is [correlated integer replacement](input-response.md), equations (1)--(2a). The complete analytic inverse-and-anchor column is [shaped inversion](shaped-inverse.md), equation (28), including its complex input domain and every output spin. The infinite schedule is [integer transfer from an annulus floor](annulus-floor-integer-transfer.md), abbreviated AFIT below. No previous constant or certificate is rechecked. This new application awaits independent review.

## Input and conclusion

Fix $D=\kappa a$, $C=\beta a$, with $\kappa=.15$, $\beta=.36$. Let $F_{0,a}$ be an exactly modular ordinary completion with its original vacuum, zero scalar threshold, and precisely the protected unit scalar atom at $D$ on $\Omega_D$. Write $X=\Omega_C\setminus\Omega_D$. Assume its remaining measure on $X$ is a finite nonnegative ordinary measure $\mu_{a,X}$.

Outside $\Omega_C$, assume its continuous numerator obeys, for each fixed sufficiently small $\xi>0$ and all sufficiently large charges,

$$
|r_{0,a}-\rho_a^{(1)}|\le\tfrac14H_{a,J}^{\xi}(E),
\qquad
H_{a,J}^{\xi}(E)=\xi(a+E+1)^{-10}e^{A_{a,J}(E)},
\qquad
A_{a,J}(E)=2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J}).
\tag{NAI-1}
$$

Then every sufficiently large charge satisfying these hypotheses admits a positive discrete integral modular spectrum with the same vacuum, zero threshold, and exact first shifted energy $D=.15a$. The protected multiplicity at $D$ stays one. No quantitative upper rate or positive floor for $\mu_{a,X}$ is required; it need only have finite mass at each charge. All integer spin rows are included.

## Finite rowwise rounding

On a nonempty annulus row, put $j=|J|$ and

$$
L_J=\begin{cases}D+J^2/(4D),&j\le2D,\\j,&j>2D,\end{cases}
\qquad
V_J=C+\frac{J^2}{4C},\qquad
u=\sqrt{E-j}.
\tag{NAI-2}
$$

The row lies in $[L_J,V_J]$, and its $u$ interval has length at most $\sqrt C$. Only $O(a)$ integer rows occur. Keep the protected atom separate. For each row of mass $m_J$, take $N_J=\lfloor m_J+1/2\rfloor$ unit atoms at the midpoint quantiles $1/2,3/2,\ldots,N_J-1/2$ of its measure. These quantiles exist because $N_J-1/2\le m_J$. If $N_J=0$, take no atom.

Let $Q_a$ be the resulting finite positive integral measure on $X$, and let $\nu_a=Q_a-\mu_{a,X}$. On each row, its cumulative discrepancy is bounded by $1/2$, and its mass defect $\delta_J=N_J-m_J$ also has magnitude at most $1/2$. Thus for every continuously differentiable row test $G_J(u)$,

$$
\left|\int G_J\,d\nu_{a,J}\right|
\le\frac12\left(
|G_J(u_{J,+})|+
\int_{u_{J,-}}^{u_{J,+}}|G_J'(u)|\,du
\right).
\tag{NAI-3}
$$

The endpoint term retains the possibly nonzero mass defect. The estimate is independent of $m_J$, including when that mass is exponentially large. It follows by integration by parts against the actual cumulative discrepancy. No positive density lower bound, minimum row length, or integer row mass is needed.

When the original annulus measure is ordinary density, every new scalar atom lies strictly above $D$: a positive quantile cannot occur at the initial endpoint carrying no annulus mass. More generally the construction preserves the support of a positive measure on $X$, with the protected boundary atom excluded from rounding.

## Complete inverse column and its input derivative

Use the actual shaped ordinary inverse on $\Omega_C$, followed by its complete zero-band threshold anchor. For a physical input $z=(E,J)$ in the band, let $\mathscr K_C[z]$ denote the exact completed repair with band response $\delta_z$, zero threshold, and no vacuum. On exterior output $x=(e,J')\notin\Omega_C$, its numerator is

$$
\mathcal K_C(x,z)=R(x,z)+\mathcal N_C(x,z),
\qquad
|\mathcal N_C(x,z)|
\le\operatorname{poly}(a,e)
\exp\!\left[q\sqrt C\operatorname{Re}\sqrt{\tau_J(C)-E}+o(a)\right],
\tag{NAI-4}
$$

for every fixed $q>4\pi$, with the accepted fixed remote anchor chosen accordingly. This is the full inverse-and-anchor column, including the direct anchor density on every relevant output phase. Its bound holds for the admitted complex input domain as well as real physical input.

For real input in $X$, shaped geometry gives

$$
0\le C(\tau_J(C)-E)\le C(C-D).
\tag{NAI-5}
$$

Continue the input coordinate $u$ to a complex circle of fixed radius one. Since $0\le u\le\sqrt C$, its energy changes by $O(\sqrt a)$. The elementary square-root estimate gives uniformly on that circle

$$
\sqrt C\operatorname{Re}\sqrt{\tau_J(C)-E(u+z)}
\le\sqrt{C(C-D)}+O(a^{3/4}),\qquad |z|=1.
\tag{NAI-6}
$$

The normalized complex inputs remain in one fixed target domain of the propagation theorem. The kernel and inverse column are analytic in $u$ at nonzero-spin edges because the relevant cosine expressions are even entire functions. On the scalar annulus $u\ge\sqrt D$, the circle is separated from the origin; the retained scalar square-root rank term is analytic on the same branch. Consequently Cauchy's estimate applies uniformly, without a lower bound on the physical row length.

It follows that both $\mathcal N_C$ and its first input-$u$ derivative are bounded by
$\operatorname{poly}(a,e)\exp[q\sqrt{C(C-D)}+o(a)]$.
For the raw kernel $R$, the same fixed-radius continuation gives at most
$\operatorname{poly}(a,e)e^{c\sqrt e}$,
with $c$ fixed: the imaginary input square roots stay bounded, the arithmetic contribution is polynomial, and every denominator is retained. This slower output growth is absorbed by the canonical exterior action for large $a$. Output anchor cutoffs do not affect input analyticity; use the complete bound on each output phase and its one-sided limits.

## A small complete exterior error

Integrate the complete column against $\nu_a$. Its ordinary source is the actual band inverse of $\nu_a$ minus that inverse's threshold times the complete anchor. Hence the resulting modular repair has band response exactly $\nu_a$, threshold zero, and exterior numerator
$e_a(x)=\int_X\mathcal K_C(x,z)\,d\nu_a(z)$.
Applying (NAI-3) to its complete row columns and using (NAI-4)--(NAI-6), the $O(a)$ rows and their $O(\sqrt a)$ coordinate lengths give

$$
|e_a(e,J')|
\le\operatorname{poly}(a,e)
\left[
e^{q\sqrt{C(C-D)}+o(a)}+e^{c\sqrt e}
\right]
\qquad((e,J')\notin\Omega_C).
\tag{NAI-7}
$$

The endpoint defects in (NAI-3) are included in this estimate; in particular their scalar-threshold correction has not been discarded. The estimate concerns the complete exterior response, not the variation of the generally much larger signed rounding source.

Choose once and for all

$$
4\pi<q<\frac{4\pi}{\sqrt{\beta-\kappa}}.
\tag{NAI-8}
$$

Such a choice is possible because $\beta-\kappa=.21<1$. On the shaped exterior, $A_{a,J'}(e)\ge4\pi\sqrt\beta\,a$; its growth in $e$ absorbs every output polynomial and the term $e^{c\sqrt e}$. Therefore

$$
\limsup a^{-1}\log
\sup_{\Omega_C^c}\frac{|e_a|}{H^\xi}
\le q\sqrt{\beta(\beta-\kappa)}-4\pi\sqrt\beta<0.
\tag{NAI-9}
$$

The limiting inverse-column cost as $q\downarrow4\pi$ is $3.4551806730\ldots$, strictly below the exterior reserve $7.5398223686\ldots$. The argument only needs the strict interval (NAI-8), not an endpoint estimate for a preselected anchor. More generally, this finite-annulus rounding mechanism has the same strict comparison whenever $0<\kappa<\beta$ and $\beta-\kappa<1$, provided the stated canonical input estimates hold.

Adding this exact repair replaces the entire annulus measure by $Q_a$ and leaves the protected unit and inner empty continuum unchanged. For each fixed $\xi$, equation (NAI-9) is at most $H^\xi/4$ for all sufficiently large charges. The new exterior numerator therefore satisfies

$$
|r_{1,a}-\rho_a^{(1)}|\le\tfrac12H^\xi
\quad\text{outside }\Omega_C.
\tag{NAI-10}
$$

Any continuous remote-anchor density is part of this bounded exterior error. It is not frozen as integer data.

## Integer tail with a protected finite prefix

Now start the AFIT least-front schedule at the boundary of $\Omega_C$, rather than $\Omega_D$. At a current least front $L\ge C$, use the protecting rectangular cutoff
$B=\max\{2C,L+2\}\le2L+2$.
It protects every atom of the already integer finite prefix and every earlier processed cell. Empty intervals or zero rows inside $\Omega_C$ remain unchanged automatically.

Above these new fronts, (NAI-10) supplies the same canonical lower bound with a small signed error used in AFIT's edge-cell moment argument. The upper envelope there is canonical as well. Choose the fixed cell-degree coefficient first, then $\xi$ from that argument, and finally the charge threshold; (NAI-1) and (NAI-9) hold for this chosen $\xi$. Its unit-weight design, summable complete-tail estimate, least-front count, thermal convergence, and local stabilization consequently apply without a floor on the earlier annulus.

At each fixed charge the prefix has finitely many unit atoms, because $\mu_{a,X}$ is finite. Every subsequent source has zero threshold and a complete band response supported only in its current exterior cell. The vacuum, threshold, protected unit at $D$, and integer prefix are therefore retained exactly. The stabilized all-spin limit is the claimed positive discrete integral modular spectrum.

## Energy-only obstacle consequence

Suppose the compact minimum initializer is changed by an admitted compact ordinary density $\eta_a$ with

$$
t(\eta_a\,d\omega)=0,\qquad
(P\eta_a)|_{\Omega_D}=0,\qquad
\limsup a^{-1}\log\sqrt{Q(\eta_a)}<4\pi\sqrt\beta,
\qquad
r_{D,C}+(P\eta_a)|_X\ge0.
\tag{NAI-11}
$$

Local positive-form observation makes its annulus measure finite, and the accepted exterior energy estimate supplies (NAI-1). The theorem therefore applies. Neither a positive canonical floor on $X$ nor a source-variation exponent bound is an additional condition. In particular, the open zero-continuum contact intervals of a zero-floor obstacle minimizer pose no transfer obstruction.

The remaining research task is to construct the full nonnegative annulus with the strict root-energy bound in (NAI-11). The restricted contact estimate and the new source-sensitive warm identities do not yet establish it. If (NAI-11) holds for all sufficiently large real charges, the resulting exact gap implies $\gamma_{\mathbb Z}\ge23/240$; this remains conditional.
