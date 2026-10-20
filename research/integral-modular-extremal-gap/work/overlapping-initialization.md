# Overlapping initialization and movable integer nodes

Small overlapping bands do not remove the operator needed to protect a previously processed region. They do, however, localize the proved shaped-column exponent when the new source lies in a thin outer annulus. This note gives the exact protection algebra, an annular schedule, and its error exponent. It also states an alternative exact-modularity criterion based on moving the energies of one fixed integer spectrum. That criterion tests the actual crossing residual in its node Jacobian Gram norm; it does not use the band inverse.

The [entry](../ENTRY.md) was reread in full. The inputs are the accepted positive completion operator, the [complete shaped column estimate](shaped-inverse.md), and the [logarithmic-margin moment reserve](boost-initialization.md). No improvement of the asymptotic gap follows here: neither shell subdivision nor the current finite-degree input reserve establishes the final all-accuracy condition below.

## Exact protection algebra

Let $D$ be the already processed region and $C$ a new region, disjoint from $D$. Compress the positive operator $P=I+R$ to their union and write

$$
P_{D\cup C}=\begin{pmatrix}A&B\\B^*&D_0\end{pmatrix},
\qquad A=P_D,
\qquad S_C=D_0-B^*A^{-1}B.
\tag{1}
$$

For a Hilbert-space density target $\nu$ on $C$, the seed producing change zero on $D$ and $\nu$ on $C$ is exactly

$$
f=\binom{-A^{-1}B}{I}S_C^{-1}\nu,
\qquad
\langle f,Pf\rangle=\langle\nu,S_C^{-1}\nu\rangle.
\tag{2}
$$

This follows by block multiplication. For finite-measure targets, including integer atoms, the same block equations use the accepted measure inverse: direct atoms are retained, and the inverse corrections are integrable densities. The Hilbert quadratic form in (2) is not assigned directly to an atomic target.

Thus the new conditional kernel is

$$
R^D_{CC}=R_{CC}-R_{CD}P_D^{-1}R_{DC},
\tag{3}
$$

not the independent kernel on $C$. In particular, with $K=P_D^{-1/2}R_{DC}P_C^{-1/2}$,

$$
S_C=P_C^{1/2}(I-K^*K)P_C^{1/2}.
\tag{4}
$$

A bound $\|K\|\le r<1$ would bound the conditional inverse by $(1-r^2)^{-1}\|P_C^{-1}\|$. Positivity alone supplies no fixed separation from one.

Elimination is associative. For an unfrozen region $X$,

$$
P^{D\cup C}_{XX}
=P^D_{XX}-P^D_{XC}(P^D_{CC})^{-1}P^D_{CX}.
\tag{5}
$$

Thus successive exact protection is one factorization of the union inverse. Multiplying separate worst inverse bounds at each step would also be incorrect; the exact Schur identity is the appropriate accounting.

There is a useful minimum-energy interpretation for density targets. If a larger containing band includes an unfrozen high reserve, minimizing $\langle w,Pw\rangle$ subject to $(Pw)|_{D\cup C}=(0,\nu)$ still gives a minimizer supported in $D\cup C$. Indeed the multiplier equation is $w=\mathbf1_{D\cup C}\lambda$, followed by (1). Allowing arbitrary extra seed support therefore cannot lower this energy for the **same prescribed target**. A high reserve can help by changing the feasible target or its correlations; this observation does not rule out that mechanism.

The threshold anchor preserves this algebra. If $(P\theta)|_{D\cup C}=0$ and $t(\theta)=1$, then $\langle f,P\theta\rangle=0$, so

$$
Q(f-t(f)\theta)=Q(f)+|t(f)|^2Q(\theta).
\tag{6}
$$

The complete shaped-column estimate already includes both terms and the direct anchor density.

## Annular localization

For the shaped bands $\Omega_B=\{\sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\}$, let

$$
\tau_j(B)=B+\frac{j^2}{4B},\qquad 0\le j\le2B.
$$

Every point in $\Omega_{B+h}\setminus\Omega_B$ has depth

$$
0\le\tau_j(B+h)-E\le h.
\tag{7}
$$

For $j\le2B$, use $E\ge\tau_j(B)$ and

$$
\tau_j(B+h)-\tau_j(B)
=h\left(1-\frac{j^2}{4B(B+h)}\right)\le h.
$$

For newly opened rows $2B<j\le2(B+h)$, use $E\ge j$ and

$$
\tau_j(B+h)-j
=\frac{[2(B+h)-j]^2}{4(B+h)}
\le\frac{h^2}{B+h}\le h.
$$

Applying the complete shaped-column estimate at cutoff $B+h$ therefore gives nonraw exterior cost

$$
\operatorname{poly}(B,E)
\exp\!\left[q\sqrt{(B+h)h}+o(B)\right],
\qquad q>4\pi,
\tag{8}
$$

per unit of residual total variation. It preserves the entire old region exactly. The inverse is still the union inverse, but a boundary-local source does not pay its deepest-column exponent $qB$. For fixed $h$, (8) is subexponential in $B$.

If a residual matches moments through degree $k$ in the square-root energy coordinate on a cell of bounded annular depth, a fixed Bernstein ellipse gives

$$
\operatorname{poly}(B,E)\,\|\nu\|_{\rm TV}\,
\rho^{-k}\exp\!\left[C_\rho\sqrt B+o(B)\right]
\tag{9}
$$

for its nonraw exterior response, with fixed $\rho>1$. The analytic input depth on that ellipse remains bounded. The raw cosine kernel has the usual analytic bound $\operatorname{poly}(B,E)e^{C_\rho\sqrt E}$ and receives the same $\rho^{-k}$ factor. Consequently the normalized complete response above the outer shape is bounded by

$$
\operatorname{poly}(a,B)\,\|\nu\|_{\rm TV}\rho^{-k}
\left[e^{-c\sqrt{AB}}
+e^{-4\pi\sqrt{A(B+O(1))}+C_\rho\sqrt B+o(B)}\right],
\tag{10}
$$

for sufficiently large charge $A$, with a fixed $c>0$. These estimates include the threshold anchor. They are conditional on the stated moment cancellation; they are not estimates for simply deleting a positive shell.

## A protecting schedule

Choose $B_0$ with $2B_0\in\mathbb Z$ and let $B_n=B_0+n$. Suppose initially the processed fronts are exactly $\tau_j(B_0)$ in the old rows, with finitely many prescribed integer atoms there. In batch $n$, process every row $|J|\le2(B_n+1)$ and choose its new endpoint in

$$
V_J\in[\tau_{|J|}(B_n+3/2),\tau_{|J|}(B_n+2)].
\tag{11}
$$

Use the complete shaped repair on $\Omega_{B_n+2}$ for each cell in that batch. Each repair is zero on every other part of that shape, so it protects all previously chosen integer atoms, including those chosen earlier in the batch. The far normalization anchor is continuous and remains part of the controlled unprocessed error.

The front invariant is

$$
\tau_j(B_n)\le f_{n,j}\le\tau_j(B_n+1)
\quad(j\le2B_n),
\tag{12}
$$

with unprocessed front $j$ in the new rows. It is preserved by (11). For old rows, the square-root coordinate of the shaped boundary is

$$
u_B(j)=\sqrt{\tau_j(B)-j}
=\frac{2B-j}{2\sqrt B},
\qquad
\frac1{2\sqrt B}\le\partial_Bu_B(j)\le\frac1{\sqrt B}.
\tag{13}
$$

Thus every candidate cell has square-root length between fixed positive multiples of $B_n^{-1/2}$. The same is true for the newly opened integer-spin rows: their distance from the outer opening in (11) is at least one. All source points have bounded depth in $\Omega_{B_n+2}$. The weighted moment proof from the logarithmic-margin theorem therefore applies with the same polynomial losses as on width-one energy cells. The endpoint interval in (11) has a fixed fraction of this square-root length, giving the movable integer-mass endpoint whenever the required current moment invariant holds.

There are $O(B_n)$ row cells per batch. Taking per-cell normalized error budgets $c(1+B_n)^{-4}$ makes their sum finite. The degree choice $k=K(a+B_n)$ pays (10) whenever $\log(2+\|\nu\|_{\rm TV})=O(a+B_n)$; the canonical input cap and a maintained reference envelope supply this mass bound. Every bounded energy region is eventually processed. At fixed charge, the sharper thermal bound is $\operatorname{poly}(B_n)e^{O_a(\sqrt{B_n})}$, so the usual thermal limit applies.

This is an exact schedule after a suitable initialized prefix. It does not create that prefix. Its advantage is that a boundary-local correlated residual has subexponential nonraw propagation even though the whole old region is protected.

## Why raw gap clearing does not follow

Consider a scalar source shell at energy $b$ and an outer cutoff $B=b+h$. Even a thin shell of the vacuum reference has source action $4\pi\sqrt{ab}$. The directional estimate adds $q\sqrt{Bh}$, while the exterior reference supplies $4\pi\sqrt{aB}$. The normalized action is therefore

$$
4\pi\sqrt{ab}+q\sqrt{Bh}-4\pi\sqrt{aB}.
\tag{14}
$$

For $h=o(B)$ and $B\asymp a$, the positive square-root term dominates the negative $O(h)$ action difference. Thus an arbitrarily small annular buffer does not produce an exponential margin for raw deletion.

For a fixed final target of zero on the whole forbidden band, the Schur identity (5) also shows that subdividing exact elimination is the same union solve, if the same threshold convention is used. It cannot remove the known absolute-value deficit by ordering alone. A valid extension must use a suppressed or correlated source residual, exploit actual-input freedom in the target, or prove a different nonlinear contraction.

## A direct movable-node criterion

Here is an exact alternative that does not freeze a prefix or invoke $P_C^{-1}$. Fix a charge $A$ and a positive integral starting spectrum

$$
Q_0=\sum_{i=1}^{\infty}\delta_{(E_i,J_i)},
$$

where repeated nodes encode integer multiplicity. Assume it is locally finite and thermally summable at every positive temperature. Fix $g_*>0$ and require $E_i>\max\{g_*,|J_i|\}$. Choose

$$
s_i=\frac12\min\{1,E_i-g_*,E_i-|J_i|\}>0.
\tag{15}
$$

Let $\mathcal D(Q)$ be the $S$-crossing defect of the reduced function with vacuum $v_A$ and primary spectrum $Q$. Enumerate independent real Taylor coefficients of this real-analytic defect near $\tau=i$, sufficient to determine its germ. Write $D_N(Q)\in\mathbb R^N$ for the first $N$ coefficients and $d_N(E,J)$ for the coefficient vector contributed by one primary. Relations identically imposed by crossing parity are omitted.

Define the derivative columns, Gram matrix, and whitened columns at the fixed starting spectrum by

$$
a_{N,i}=s_i\partial_Ed_N(E_i,J_i),
\qquad G_N=\sum_i a_{N,i}a_{N,i}^{\mathsf T},
\qquad u_{N,i}=G_N^{-1/2}a_{N,i}.
\tag{16}
$$

For each finite $N$ these sums converge by thermal summability. Whenever $G_N$ is positive definite, $\sum_i u_{N,i}u_{N,i}^{\mathsf T}=I$.

**Theorem 3.** Suppose there exist constants $0<\varepsilon\le1/4$ and $M<\infty$, independent of $N$, such that

$$
\|G_N^{-1/2}D_N(Q_0)\|\le\varepsilon,
\qquad M\varepsilon\le\frac14,
\tag{17}
$$

and

$$
\sup_i\ \sup_{|t|\le2\varepsilon s_i}
\left\|G_N^{-1/2}s_i^2
\partial_E^2d_N(E_i+t,J_i)\right\|\le M
\tag{18}
$$

for every $N$, with $G_N$ positive definite. Then there is an exactly modular positive integral spectrum at the same charge, with shifted gap at least $g_*$, obtained by moving the existing unit nodes. No new nodes or multiplicities are needed.

**Proof.** For $z\in\mathbb R^N$, move node $i$ to

$$
E_i(z)=E_i+s_i(u_{N,i}\cdot z)
$$

and set $F_N(z)=G_N^{-1/2}D_N(Q_z)$. Then $DF_N(0)=I$. For vectors $v,w$, (18) and Cauchy–Schwarz give

$$
\|D^2F_N(z)[v,w]\|
\le M\sum_i|u_{N,i}\cdot v|\,|u_{N,i}\cdot w|
\le M\|v\|\,\|w\|,
\qquad \|z\|\le2\varepsilon.
\tag{19}
$$

The map $z\mapsto-F_N(0)-[F_N(z)-F_N(0)-z]$ sends the ball of radius $2\varepsilon$ into itself and has Lipschitz constant at most $2M\varepsilon\le1/2$. Hence it has a fixed point $z_N$ with $F_N(z_N)=0$.

Put $x_{N,i}=u_{N,i}\cdot z_N$. The exact frame identity gives

$$
\sum_i x_{N,i}^2=\|z_N\|^2\le4\varepsilon^2.
\tag{20}
$$

Pass to a coordinatewise convergent subsequence of these bounded $\ell^2$ vectors. Every limiting energy $E_i+s_ix_i$ remains strictly above $g_*$ and $|J_i|$, by (15), and moves by less than one. Consequently local finiteness is preserved and every thermal sum is dominated by a fixed multiple of the starting thermal sum. All derivatives of every finite crossing jet are likewise dominated after a slightly smaller Boltzmann weight. Each fixed crossing coefficient therefore vanishes in the limit. Real-analytic uniqueness gives $S$ invariance on the upper half-plane; integer spins give $T$ invariance. This proves the theorem. $\square$

The first condition in (17) is source-dependent. Equivalently, it tests

$$
\sup_{c\ne0}
\frac{|c\cdot D_N(Q_0)|}
{\left[\sum_i s_i^2|c\cdot\partial_Ed_N(E_i,J_i)|^2\right]^{1/2}}
\le\varepsilon.
\tag{21}
$$

It does not require a uniformly bounded inverse for arbitrary defects. Its denominator measures the available response to moving the actual integer nodes. Equation (18) is the corresponding normalized curvature test.

## Relation to the actual input

Rowwise quantile rounding of an exact real input produces a locally finite integer $Q_0$ with the required thermal summability. Exponentially small initial upward shifts can place its nodes strictly inside the purity and desired-gap margins. The initial crossing defect is the crossing transform of the rounding error, plus any explicitly chosen vacuum change.

For a scalar test function $f_J(E)=c\cdot d_N(E,J)$ and a row with unbounded total mass, midpoint rounding gives

$$
\left|\int f_J\,d(Q_0-\mu)_J\right|
\le\frac12\operatorname{Var}f_J,
\tag{22}
$$

with vanishing boundary terms at infinite energy. Rows of finite mass have the bounded endpoint-mass term stated in [input response](input-response.md). Combining these errors with (21) is one concrete way to test the direct Newton route.

The existing input-reserve and quantile-Gram arguments control only finitely many thermal-polynomial directions, with degree proportional to $a$. They do not prove the bounds (17)–(18) uniformly for all crossing jets at one fixed charge. A crude smallest-eigenvalue estimate is also poorly suited to this target: the full energy-derivative map into a fixed analytic function norm is compact, because its columns have summable thermal squares. The point of (21) is to retain the actual residual correlation instead of demanding a bounded inverse on that entire analytic space.

The new quantitative target is therefore explicit: establish a uniform small Newton decrement and normalized curvature for one correlated integer rounding, or a weaker scale-dependent variant with a proved convergent node schedule. This differs from merely restating the complete band-inverse bound, but it remains unproved for arbitrary extremal real input. The annular schedule likewise requires already feasible correlated residuals.

## A hot-reserve cascade and its convergence rate

A cascade can leave a high reserve unfrozen while processing a lower band. Its convergence need not be proved by summing every update in every thermal norm. It suffices to converge near the self-dual point, provided the eventual positive integer node counts already give all-temperature convergence.

**Theorem 4.** Fix a charge $A$ and a gap $g_*>0$. Suppose exactly modular spectra $F_n$ have the same single vacuum and decompositions

$$
F_n=V_A+\sqrt y\int e^{-2\pi yE+2\pi ixJ}
d(Q_n+\lambda_n)(E,J),
\tag{23}
$$

where $C_n\to\infty$ and the following conditions hold.

* $Q_n$ is a positive integral measure on $g_*\le E\le C_n$, has integer spins and $E\ge|J|$, and its restrictions to earlier processed bands are unchanged.
* For fixed constants $C,p,c$ independent of $n$, its aggregate count obeys $Q_n(E\le X)\le C(1+X)^p e^{c\sqrt X}$.
* The signed unprocessed measure $\lambda_n$ is supported on $E>C_n$, is uncensored, and obeys

$$
|\lambda_n|(C_n<E\le X)
\le C(1+X)^p(1+D_n)e^{c\sqrt X},
\qquad X\ge C_n,
\tag{24}
$$

with

$$
d:=\limsup_{n\to\infty}\frac{\log(1+D_n)}{C_n}<2\pi.
\tag{25}
$$

Then the stabilized integer spectrum $Q_\infty$ is exactly modular at the same charge, retains gap at least $g_*$, and converges thermally at every positive temperature.

**Proof.** The stabilized restrictions and the uniform count bound define a locally finite positive integral measure $Q_\infty$. The same subexponential count bound proves convergence of its partition sum at every positive temperature.

For every fixed $\beta>d$, integration by parts in the aggregate count estimate (24) gives

$$
\int_{E>C_n}e^{-\beta E}d|\lambda_n|
\le\exp[-(\beta-d-o(1))C_n].
\tag{26}
$$

The polynomial factor and $c\sqrt{C_n}$ are sublinear in $C_n$. Thus $F_n$ converges uniformly to the partition function of $Q_\infty$ on compact sets with $2\pi\operatorname{Im}\tau>d$. Choose a small open neighborhood $U$ of $i$ on which both $2\pi\operatorname{Im}\tau>d$ and $2\pi\operatorname{Im}(-1/\tau)>d$. Such a neighborhood exists by (25). Passing the exact modular identity to the limit on $U$ proves $S$ invariance there. All-temperature convergence makes the limiting function real analytic throughout the upper half-plane, so uniqueness extends that identity everywhere. Integer spins supply $T$ invariance. $\square$

The number $2\pi$ is the exact limit of this particular two-sided temperature argument: for every physical $\tau=x+iy$,

$$
\min\{y,y/(x^2+y^2)\}\le1,
\tag{27}
$$

with equality only at $i$. A bound $D_n=e^{o(C_n)}$ is sufficient but stronger than necessary. Conversely, an unspecified finite exponential coefficient in (24) does not prove this convergence argument.

For a concrete geometric cascade, take $C_{n+1}=\lceil K C_n\rceil$, with one fixed $K$ larger than the hot-reserve and direct-anchor support ratios. At stage $n$, integerize only the prefix through $C_n$; high integer nodes used for compensation may move until their energy enters a later prefix. Their direct support and a remote continuous anchor need not be included in the current protecting band. The next cutoff eventually includes every such support. If the selected positive integer replacements are uniformly controlled by the original quantile counts, the second condition of Theorem 4 is available independently of the intermediate signed errors.

What this schedule needs is a complete response coefficient satisfying (25) at the **current** processed cutoff $C_n$. A large high-energy Gram reserve is not enough by itself. For example, an observability loss $e^{c_0C_n\log(U_n/C_n)}$ with reservoir scale $U_n$ must be included in $d$ and compared with $2\pi$. If $U_n/C_n$ grows, that estimate may fail (25) even though the reservoir contains many more states. Correlated quadratic response, or a sharper observability estimate, must pay this explicit rate. This criterion is compatible with unfrozen high-node motion and gives a precise convergence target for that route; it does not yet produce the required sequence.
