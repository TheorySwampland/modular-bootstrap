# Modular contact count stability

Date: 2026-10-23. Status: a quantitative conditional exclusion theorem is proved. A nonnegative modular response with a finite contact set controls the absolute error of a localized count and its transition uncertainty. Exact first-derivative interpolation removes the generic square-root loss from a large cluster mass. The required interpolating response can always be constructed from finitely many physical modular evaluations; its conditioning and the exposing budget remain explicit costs. No asymptotic slope is excluded here.

The [entry](../ENTRY.md) was read in full. The [localized quadratic criterion](localized-counting-hierarchy.md) gives the arithmetic inequality used below. The [contractive kernel](contractive-modular-kernel.md) supplies a positive Borel spectral measure without assuming atoms. The present note supplies a finite modular mechanism for forcing the localized data, with full spin and tail control. It does not assume closeness to a preselected real spectrum.

## Two-response certificate

Fix $a>0$ and a proposed shifted gap $g>0$. Let

$$
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\}.
$$

Use the complete reduced crossing column and vacuum

$$
\begin{aligned}
K_{E,J}(\tau)&=\Phi_{E,J}(\tau)-\Phi_{E,J}(-1/\tau),\\
\Phi_{E,J}(x+iy)&=\sqrt y\,e^{-2\pi yE+2\pi ixJ},\\
C_a(\tau)&=\sqrt y\,V_a(\tau)-\sqrt{y_S}\,V_a(-1/\tau),\\
V_a(x+iy)&=e^{2\pi ay}|1-e^{-2\pi y+2\pi ix}|^2,\qquad y_S=\operatorname{Im}(-1/\tau).
\end{aligned}
\tag{1}
$$

A real functional can combine real and imaginary parts of physical evaluations. Let $A_0,A_1$ be swappable real crossing functionals, and put

$$
W(E,J)=A_0[K_{E,J}],\quad q(E,J)=A_1[K_{E,J}],
\qquad B=-A_0[C_a],\quad d=-A_1[C_a].
\tag{2}
$$

Suppose $W\ge0$ on all of $\Omega_g$. Let $f:\Omega_g\to[0,1]$ be a thermally integrable filter. Suppose the global pointwise estimates

$$
|q-f|\le C_0W,\qquad f(1-f)\le C_1W
\tag{3}
$$

hold, with explicit finite constants $C_0,C_1\ge0$.

For every positive exactly modular measure $\mu$ on $\Omega_g$, the complete crossing equation gives

$$
\int W\,d\mu=B,\qquad \int q\,d\mu=d.
$$

If $B<0$, positivity alone excludes $\mu$. For $B\ge0$, define the localized count and transition uncertainty

$$
S=\int f\,d\mu,\qquad U=\int f(1-f)\,d\mu.
$$

Then

$$
\boxed{|S-d|\le C_0B,\qquad 0\le U\le C_1B.}
\tag{4}
$$

These are absolute errors. No factor involving the total cluster multiplicity or the total thermal mass occurs in (4).

For an integer counting measure, the localized quadratic inequality says

$$
\{S\}(1-\{S\})\le U.
\tag{5}
$$

Write $\rho=\operatorname{dist}(d,\mathbb Z)\in[0,1/2]$ and

$$
r=(\rho-C_0B)_+.
$$

Distance from the integers is 1-Lipschitz, so (4) implies $\operatorname{dist}(S,\mathbb Z)\ge r$. Since $u(1-u)$ increases on $[0,1/2]$, (5) gives the necessary condition

$$
\boxed{r(1-r)\le C_1B.}
\tag{6}
$$

Consequently

$$
\boxed{
C_0B<\rho\quad\text{and}\quad
(\rho-C_0B)(1-\rho+C_0B)>C_1B
}
\tag{7}
$$

exclude every integral spectrum at the proposed charge and gap. A simple sufficient version is

$$
C_0B\le\rho/2,\qquad C_1B<\rho/4.
\tag{8}
$$

The scalar $d$ can be very large; its distance $\rho$ and the absolute errors in (4) are the relevant quantities. Equations (3) and (7) replace full near-extremal spectral stability by two actual modular responses and two pointwise comparisons on the entire primary domain.

### Finite residual robustness

Suppose instead that the two tested crossing equations have absolute errors at most $\delta_0$ and $\delta_1$. Then

$$
\int W\,d\mu\le B+\delta_0=:B_+,\qquad
\left|\int q\,d\mu-d\right|\le\delta_1,
$$

so

$$
|S-d|\le C_0B_++\delta_1,\qquad U\le C_1B_+.
\tag{9}
$$

If $B_+<0$, the first inequality is already impossible. Otherwise replace $C_0B$ and $C_1B$ in (6) by $C_0B_++\delta_1$ and $C_1B_+$. For a finite evaluation functional $A_1=\sum_\ell\alpha_\ell\mathcal E_\ell$, a uniform physical crossing error $\epsilon$ gives $\delta_1\le\|\alpha\|_1\epsilon$. This records the actual amplification cost of imperfect modular data.

## Exposer hypothesis

Here is a sufficient, constructive way to obtain (3). Assume $W$ has precisely the finite zero set

$$
\mathcal C=\{(E_i,J_i):1\le i\le m\}\subset\Omega_g.
\tag{10}
$$

Choose disjoint rowwise neighborhoods $|E-E_i|\le r_i$ around the contacts. A neighborhood is restricted to the allowed side when the contact lies on the gap or uncensored boundary. Assume

$$
W(E,J_i)\ge b_i(E-E_i)^2
\quad\text{in the }i\text{-th neighborhood},\qquad b_i>0.
\tag{11}
$$

Simple boundary zeros also satisfy such a lower bound on a bounded one-sided neighborhood. Higher-order interior zeros require correspondingly higher interpolation and are not covered by (11).

Choose $R$ larger than every contact neighborhood. On the compact remaining region assume

$$
W(E,J)\ge b_0>0,
\qquad (E,J)\in\Omega_g,\ E\le R,
\quad(E,J)\notin\bigcup_i\mathcal N_i.
\tag{12}
$$

Only finitely many spin rows meet this region. Continuity and the exact finite zero set imply existence of $b_0$; an application must supply its lower bound.

Finally assume a uniform full-spin tail floor

$$
\boxed{W(E,J)\ge b_\infty e^{-2\pi t_\infty E}
\quad(E\ge R,\ (E,J)\in\Omega_g),\qquad
b_\infty>0,\quad0<t_\infty<1.}
\tag{13}
$$

This is a substantive tail hypothesis. It is not inferred from positivity at finitely many sampled energies or spins. The strict inequality $t_\infty<1$ permits interpolation inside a nonempty physical thermal lens below.

## Modular Hermite interpolation

Assign arbitrary real values $v_i$ and slopes $w_i$ at the finitely many contacts. For every nonempty open set $\mathcal O\subset\mathbb H$, there is a finite real physical-evaluation functional $A_1$ such that

$$
q(E_i,J_i)=v_i,\qquad
\partial_Eq(E_i,J_i)=w_i,
\quad 1\le i\le m.
\tag{14}
$$

All evaluation points can be chosen in $\mathcal O$. At most $2m$ real evaluation coordinates are needed; each coordinate is either a real or an imaginary part at one physical point. The same statement holds for any finite prescribed number of energy derivatives.

### Finite-column independence

Suppose a real linear combination of these crossing columns and their energy derivatives vanishes on $\mathcal O$. The combination is real analytic in $\tau$, so it vanishes on all of $\mathbb H$. Thus

$$
F(\tau)=\sqrt y\sum_{i,k}c_{ik}(-2\pi y)^k
 e^{-2\pi E_i y}e^{2\pi iJ_i x}
\tag{15}
$$

is invariant under $S$. It is $T$-invariant because all $J_i$ are integers. Its primary energies are strictly positive, so at the cusp at infinity it is bounded by a polynomial in $y$ times $e^{-2\pi g y}$.

Fix any rational $p/q$. An integral modular matrix maps $p/q+iy$ to $r/q+i/(q^2y)$ for an integer $r$. Invariance and the square-root factor give, for the numerator $P_F=F/\sqrt y$,

$$
P_F(p/q,y)=\frac1{qy}P_F(r/q,1/(q^2y)).
\tag{16}
$$

The right side is exponentially flat as $y\downarrow0$. The left side is a finite exponential polynomial in $y$ and extends analytically through zero. It must therefore vanish identically. This holds for every rational $p/q$, hence, by continuity in $x$, $P_F(x,y)=0$ everywhere. Fourier uniqueness isolates each spin row, and independence of confluent exponentials on that row gives every $c_{ik}=0$.

The crossing columns and derivatives are therefore linearly independent, including at coincident energies on different spin rows. Their real and imaginary evaluation coordinates span the finite dual space. Select a basis of those coordinates in $\mathcal O$ and solve the resulting square linear system to obtain (14). This is only a finite-support argument for interpolation, not an estimate on the inverse matrix.

### Lens and explicit conditioning

Choose a nonempty open set with compact closure inside

$$
\mathcal L_{t_\infty}
=\{\tau=x+iy:\ y>t_\infty,\quad y/|\tau|^2>t_\infty\}.
\tag{17}
$$

This lens contains $i$ when $t_\infty<1$. Choose the interpolation points there. Let

$$
t_q=\min_\ell\{y_\ell,y_{S,\ell}\}>t_\infty.
$$

Write the square interpolation matrix as $M$, its target vector as $v$, and its coefficient vector as $\alpha=M^{-1}v$. Then the finite-evaluation bounds give, uniformly for every physical spin,

$$
\begin{aligned}
|q(E,J)|&\le Q_0e^{-2\pi t_q E},\\
|\partial_E^2q(E,J)|&\le Q_2e^{-2\pi t_q E}\le Q_2,\\
Q_0&=\sum_\ell|\alpha_\ell|(\sqrt{y_\ell}+\sqrt{y_{S,\ell}}),\\
Q_2&=(2\pi)^2\sum_\ell|\alpha_\ell|
(y_\ell^{5/2}+y_{S,\ell}^{5/2}).
\end{aligned}
\tag{18}
$$

For example,

$$
\|\alpha\|_1\le\sqrt{2m}\,\sigma_{\min}(M)^{-1}\|v\|_2.
\tag{19}
$$

All quantities in (18)–(19) come from one finite interpolation solve. There is no unnamed infinite-dimensional inverse constant. A small singular value can nevertheless make the certificate prohibitively expensive.

## Explicit bounded contact filter

Partition the contact set into selected and unselected contacts. The selected ones will contribute one unit of filter value; the others will contribute zero. On a row with no selected contact, set $f=0$.

On each row with selected contacts choose $\lambda>0$, an integer $r\ge1$, and put

$$
w=e^{-\lambda E},\qquad w_i=e^{-\lambda E_i},\qquad
0<w\le L\le1,
$$

where $L=e^{-\lambda\max(g,|J|)}$. Write $A$ and $D$ for the selected and unselected contact indices on that row. Define

$$
N(w)=w^{2r}\prod_{j\in D}(w-w_j)^2,
\qquad H(w)=\prod_{i\in A}(w-w_i)^2,
\qquad
f(E,J)=\frac{N(w)}{N(w)+H(w)}.
\tag{20}
$$

The denominator is positive on $[0,L]$. Thus $0\le f\le1$, and

$$
f(E_i,J_i)=\begin{cases}1&i\text{ selected},\\0&i\text{ unselected},\end{cases}
\qquad \partial_Ef(E_i,J_i)=0.
\tag{21}
$$

It also has the exact uncertainty identity

$$
f(1-f)=
\frac{w^{2r}\prod_{i\in A\cup D}(w-w_i)^2}{[N(w)+H(w)]^2}.
\tag{22}
$$

The filter therefore vanishes to second order in its transition uncertainty at every contact, including the unselected ones.

Here are explicit conservative constants. Let $n_A=|A|$, $n_D=|D|$, and

$$
\delta=\min\left(\min_iw_i,\ \min_{i\ne j}|w_i-w_j|\right)>0,
$$

with the second minimum omitted for one contact. Set

$$
D_*=
\min\left\{(\delta/3)^{2n_A},\ (2\delta/3)^{2(r+n_D)}\right\}.
\tag{23}
$$

Away from the $\delta/3$ neighborhoods of selected contacts, $H\ge(\delta/3)^{2n_A}$. Within such a neighborhood, every factor of $N$ is at least the corresponding $2\delta/3$ power. Hence $N+H\ge D_*$ globally. In particular,

$$
f(E,J)\le C_{f,J}e^{-2r\lambda E},\qquad
C_{f,J}=L^{2n_D}/D_*.
\tag{24}
$$

Choose $2r\lambda\ge2\pi t_\infty$. Taking the maximum of $C_{f,J}$ over selected rows gives a full-spin bound

$$
0\le f(E,J)\le C_fe^{-2\pi t_\infty E}.
\tag{25}
$$

Only finitely many rows are selected; the filter is zero on all others. It is thermally integrable against every spectrum in the problem.

For an explicit second derivative bound, put $p=2(r+n_D)$, $q_0=2n_A$, and

$$
\begin{aligned}
D_1&=p/D_*+(p+q_0)/D_*^2,\\
D_2&=p(p-1)/D_*\\
&\quad+[p(p-1)+q_0(q_0-1)+2p(p+q_0)]/D_*^2
+2(p+q_0)^2/D_*^3.
\end{aligned}
\tag{26}
$$

Product differentiation on $[0,L]\subset[0,1]$ bounds $|\partial_wf|\le D_1$ and $|\partial_w^2f|\le D_2$. Therefore

$$
|\partial_E^2f|\le\lambda^2(LD_1+L^2D_2).
\tag{27}
$$

Let $F_2$ be the maximum of these finitely many row bounds, taking zero on unselected rows.

The rational filter is used only inside a pointwise certificate and the universal counting inequality. It need not itself be a modular function or be identified with a finite Fourier quadrature. Every physical spin, including all unselected high-spin rows, is retained in the comparisons below.

## Complete comparison constant

Construct the actual modular response $q$ by (14) with the contact data (21): the selected values are one, all other values are zero, and all slopes are zero.

At contact $i$, Taylor's formula and (11) give

$$
\begin{aligned}
|q-f|&\le\frac{Q_2+F_2}{2}(E-E_i)^2
\le\frac{Q_2+F_2}{2b_i}W,\\
f(1-f)&\le |f-f(E_i,J_i)|
\le\frac{F_2}{2}(E-E_i)^2
\le\frac{F_2}{2b_i}W.
\end{aligned}
\tag{28}
$$

On the compact complement of the contact neighborhoods, (12), $0\le f\le1$, and (18) give

$$
|q-f|\le\frac{Q_0+1}{b_0}W,
\qquad f(1-f)\le\frac1{4b_0}W.
\tag{29}
$$

On the entire unbounded tail, (13), (18), and (25) give

$$
|q-f|\le\frac{Q_0+C_f}{b_\infty}W,
\qquad f(1-f)\le\frac{C_f}{b_\infty}W.
\tag{30}
$$

Consequently valid explicit constants in (3) are

$$
\boxed{
\begin{aligned}
C_0&=\max\left\{
\max_i\frac{Q_2+F_2}{2b_i},\
\frac{Q_0+1}{b_0},\
\frac{Q_0+C_f}{b_\infty}\right\},\\
C_1&=\max\left\{
\max_i\frac{F_2}{2b_i},\
\frac1{4b_0},\
\frac{C_f}{b_\infty}\right\}.
\end{aligned}
}
\tag{31}
$$

This completes the promised constructive reduction: given one exposer with certified contact, compact-core, and tail bounds, finite modular interpolation produces the count response; (31) supplies its error and uncertainty price; and (7) is an explicit arithmetic exclusion test.

The displayed constants are deliberately conservative. An application may directly bound the ratios in (3) more sharply, but the theorem does not depend on numerical optimization of those constants.

## Why contact matching matters

A generic response satisfying only $q(E_i,J_i)=f(E_i,J_i)$ has a linear mismatch near a quadratic zero of $W$. Then a pointwise bound of the form $|q-f|\le CW$ generally fails. If only

$$
|q-f|\le C\sqrt{WH}
$$

is known, with a positive thermal envelope $H$, integration gives

$$
|S-d|\le C\sqrt{B\int H\,d\mu}.
\tag{32}
$$

The dependence on the mass is real, not just an artifact of Cauchy–Schwarz. For a local model $W(E)=(E-E_i)^2$, place mass $M$ at $E_i+\sqrt{B/M}$. Its exposing budget is exactly $B$, whereas a linear count-response mismatch of slope $\ell$ has size $|\ell|\sqrt{BM}$. This is a local positive-measure example, not a modular spectrum. It shows why a bound using only a quadratic budget cannot remove the square-root mass factor without additional contact information.

Exact first-derivative matching in (14) removes this term. Exact value matching is equally essential: a value error $\epsilon$ at a contact of mass $M$ can contribute $\epsilon M$. This is the reason the interpolation is solved in the actual modular response space rather than approximately fitted after normalizing the Cardy mass.

## Nonempty hypothesis and remaining price

The analytic exposer hypotheses are not empty. For any fixed $0<t<1$, the elementary thermal crossing response

$$
W_t(E,J)=\sqrt t\,e^{-2\pi tE}
-t^{-1/2}e^{-2\pi E/t}
\tag{33}
$$

has its unique zero at

$$
g_t=\frac{\log(1/t)}{2\pi(1/t-t)}\in(0,1/(4\pi)).
\tag{34}
$$

It is strictly positive for $E>g_t$. On $\Omega_{g_t}$ the only zero is the scalar contact $(g_t,0)$. Its simple boundary zero gives (11) on a bounded one-sided neighborhood, and its positive leading tail gives (13) with $t_\infty=t$. The construction above therefore applies to an explicit genuine modular exposer.

This example does not satisfy the small-budget requirement for a useful large-charge arithmetic exclusion: its complete vacuum budget grows at the cold-vacuum rate. It demonstrates that constructing the filter and a true modular count response is not the remaining existence problem. Finding an exposer with a sufficiently favorable *normalized budget and conditioning* is the unresolved step.

Rescaling $W$ cannot improve the criterion. Under $W\mapsto\lambda W$, one has $B\mapsto\lambda B$ and the constants in (31) scale as $C_i\mapsto C_i/\lambda$. The products $C_iB$ are invariant.

Likewise, finite physical interpolation at a high contact necessarily has a coefficient price. If a selected contact has energy $E_i$ and $q(E_i,J_i)=1$, (18) forces

$$
Q_0\ge e^{2\pi t_qE_i}.
\tag{35}
$$

At $E_i\asymp a$, this is exponential in $a$. Thus a count of Cardy-size mass is not recovered to absolute $O(1)$ accuracy from fixed relative-precision thermal data. Equations (9), (19), and (35) keep that precision cost separate from the absence of a cluster-mass factor in (4).

Finally, a finite-contact exposer cannot have $B=0$ on an actual modular spectrum. In that case positivity would confine the entire primary support to the finite set (10). A finite primary spectrum plus the canonical vacuum is not modular: its numerator is analytic at $y=0$, while the $S$ image of the vacuum grows as $y^{-1}e^{2\pi a/y}$ and dominates its finite positive-energy primary part. This contradiction applies already to the positive-real class. An all-order sharp exposer for a true spectrum must therefore have infinitely many contacts, or arise through a changing sequence whose tail and constants are controlled. No finite-contact exact optimizer is assumed here.

## Research consequence

The new mechanism is an actual two-response arithmetic certificate with complete error bookkeeping. It reduces a local integrality-sensitive exclusion to the scalar quantities $B,d,C_0,C_1$ and the explicit test (7). It does not require identifying all primaries of a near-extremal spectrum, assuming a spin symmetry, dropping the high-energy tail, or replacing exact modularity by a relative vacuum error.

The main unresolved problem is to construct a charge-dependent exposer whose full contact and tail estimates make $C_0B$ and $C_1B$ small while the specified count $d$ stays a definite distance from every integer, uniformly throughout a proposed asymptotic gap range. The finite interpolation theorem alone supplies no such uniform control. For a limsup bound, sporadic fractional counts are insufficient because admissible central charges may form a sparse sequence. No improved numerical bracket or determination of $\gamma_{\mathbb Z}$ is claimed.

The [charge-tuning theorem](charge-tuning-count.md) makes that caveat exact for a fixed finite family of vacuum evaluation or jet functionals: its predicted counts approach integers simultaneously in every sufficiently late fixed-width charge window. Charge-dependent contact interpolation, more and more counts, and an error budget smaller than the remaining fractional distance are outside that fixed-family restriction. The constants in this note must be controlled along whichever such escape is chosen.

There is also a direct finite-information limit inherited from [exact integral crossing jets](linear-jet.md). At gap $3a/2$, its actual finite integer witness solves every self-dual crossing derivative through order $a/50$. Any proposed instance of the present certificate using only that derivative block would apply equally to this witness and cannot yield an arithmetic contradiction, regardless of its filter choice. The same observation applies at each fixed shifted-gap fraction $\kappa<1$ through the source theorem's smaller linear-order range. This uses the existing witness without replaying its construction; a useful certificate must add crossing information beyond it.
