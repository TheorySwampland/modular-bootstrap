# Integer cost proximity and real thermal slack

Date: 2026-10-23. Status: the capped positive-real response problem has an exact finite-dimensional convex description and an optimal representation using at most as many atoms as response coordinates. Flooring those weights gives a same-budget integer approximation and a quantitative upper bound on every Lipschitz subadditive cut. Every actual positive-real modular spectrum has strict cost slack for a finite colder observation vector. No uniform lower estimate for that slack in a growing family, new gap bound, or exact modular integer construction is supplied.

The [entry](../ENTRY.md) was read in full. This note connects the [complete periodic cut](periodic-cut-completeness.md) and its [finite graph realization](finite-periodic-cut-graph.md) to the positive-real relaxation. It retains the exact hotter thermal cost, the continuous physical energy domain, all integer spins and the full vacuum. The finite rounding below approximates only the selected responses; it is not the independent all-spectrum rounding ruled out earlier. New deductions await separate review.

## Compact normalized column body

Fix $a>0$, $g>0$, a finite real physical response vector $k:\Omega_g\to\mathbb R^m$, and the hotter positive crossing cost

$$
h(E)=e^{-2\pi E/Y}-Y e^{-2\pi YE}>0,
\qquad
\Omega_g=\{E\ge\max(g,|J|),\ J\in\mathbb Z\}.
\tag{1}
$$

Choose $Y$ as in the completeness theorem, so that

$$
\frac{k(E,J)}{h(E)}\longrightarrow0
\quad(E\to\infty)
\tag{2}
$$

uniformly on the spin cone. Let $b=-A[C_a]$ denote the exact vector vacuum source and let

$$
B=Y e^{2\pi aY}(1-e^{-2\pi Y})^2
-e^{2\pi a/Y}(1-e^{-2\pi/Y})^2
\tag{3}
$$

be the complete $h$ budget. In this note the comparison with an actual positive-real candidate assumes $B>0$.

Define the normalized column set and its convex hull by

$$
\mathcal V=\{k(x)/h(x):x\in\Omega_g\}\cup\{0\},
\qquad \mathcal C=\operatorname{conv}\mathcal V.
\tag{4}
$$

The set $\mathcal V$ is compact. On each bounded energy region there are finitely many rows, and the response is continuous. Every escaping sequence has normalized response tending to zero by (2). Hence $\mathcal C$ is a compact convex set containing zero.

For $H\ge0$, the image of all positive real measures of cost at most $H$ is exactly

$$
\boxed{
\left\{\int k\,d\nu:\nu\ge0,\ \int h\,d\nu\le H\right\}
=H\mathcal C.
}
\tag{5}
$$

The measures in (5) need only the displayed thermal integrability, as in the finite integer relaxation. To see the inclusion from left to right when $H>0$, push forward $h\,d\nu/H$ by $k/h$, and put its missing probability at zero. Its barycenter is $\int k/H$. Conversely, a finite convex representation of any point of $\mathcal C$ becomes a finite positive real measure by assigning weight $Hp_i/h(x_i)$ to each nonzero-column point $x_i$. Any weight on the added zero is discarded. This preserves the response and does not exceed the cost. The case $H=0$ is immediate.

## An optimal finite real design

For $b$ belonging to some $H\mathcal C$, define the least real cost

$$
H_{\mathbb R}(b)=\inf\left\{\int h\,d\nu:
\nu\ge0,\ \int k\,d\nu=b\right\}
=\inf\{H\ge0:b\in H\mathcal C\}.
\tag{6}
$$

If $b\ne0$, compactness makes this infimum positive and attained. If $b=0$, the empty measure has optimal cost zero.

**Finite-design theorem.** An optimal measure in (6) can be chosen in the form

$$
\nu_* =\sum_{i=1}^s d_i\delta_{x_i},
\qquad d_i>0,\quad s\le m,
\quad\sum_i d_i k(x_i)=b,
\quad\sum_i d_i h(x_i)=H_{\mathbb R}(b).
\tag{7}
$$

Indeed, finite-dimensional convex reduction gives a representation of $b/H_{\mathbb R}$ by at most $m+1$ points of $\mathcal V$. Positive weight on the added zero would lower the total cost after discarding it, contradicting optimality. Thus (7) initially holds with at most $m+1$ physical points.

If there are more than $m$ points, choose a nonzero real relation $\sum_i u_i k(x_i)=0$. Choose its sign so that $\sum_i u_i h(x_i)\le0$. This choice has at least one negative coordinate: otherwise positivity of $h$ would make that cost variation positive. Move $d_i$ to $d_i+t u_i$ until the first weight becomes zero, keeping all weights nonnegative. The response is unchanged and the cost does not increase. Optimality forces the cost to stay equal, so deleting the zero weight gives the asserted support bound. Iteration handles a redundant response vector as well.

This finite real design is only a representation of the selected observations and one optimized cost. It need not match any other modular equation, and it does not inherit the original spectrum's individual locations or weights.

## Same-budget integer proximity

Floor the weights in (7):

$$
\nu_0=\sum_{i=1}^s\lfloor d_i\rfloor\delta_{x_i},
\qquad t_i=\{d_i\}\in[0,1).
\tag{8}
$$

This is a finite positive integer counting measure after zero weights are omitted. It has

$$
\int h\,d\nu_0=H_{\mathbb R}(b)-\sum_i t_i h(x_i),
\qquad
b-\int k\,d\nu_0=\sum_i t_i k(x_i).
\tag{9}
$$

Let

$$
K=\sup_{x\in\Omega_g}\|k(x)\|_\infty<\infty.
$$

Then

$$
\boxed{
\int h\,d\nu_0\le H_{\mathbb R}(b),
\qquad
\left\|b-\int k\,d\nu_0\right\|_\infty\le mK.
}
\tag{10}
$$

More precisely, the residual is a sum of at most $m$ segments $[0,k(x_i)]$, with the simultaneous cost saving in (9). If $\mathcal C_H^{\mathbb Z}$ is the compact integer response image at cost at most $H$, equations (5)–(10) give

$$
\sup_{b\in H\mathcal C}
\operatorname{dist}_\infty(b,\mathcal C_H^{\mathbb Z})\le mK.
\tag{11}
$$

This is an absolute response error, not a relative residual. The estimate does not make the error vanish at a fixed charge as the number of tested equations increases. In particular it does not bypass the compact-window all-level requirement.

## Constraint on every Lipschitz cut

Let $\Pi:\mathbb R^m\to\mathbb R_{\ge0}$ be subadditive, satisfy $\Pi(0)=0$, be $\lambda$-Lipschitz in the infinity norm, and obey the full pointwise majorant

$$
\Pi(k(x))\le h(x)\quad(x\in\Omega_g).
\tag{12}
$$

Periodicity may be imposed, but is not needed for the next bound. Applying subadditivity to the integer measure (8), then using the residual in (9), gives

$$
\begin{aligned}
\Pi(b)
&\le\int h\,d\nu_0+\lambda\left\|\sum_i t_i k(x_i)\right\|_\infty\\
&\le H_{\mathbb R}(b)+
\sum_i t_i\bigl(\lambda\|k(x_i)\|_\infty-h(x_i)\bigr).
\end{aligned}
\tag{13}
$$

Define the compactly supported excess envelope

$$
R_\lambda=\sup_{x\in\Omega_g}
\bigl(\lambda\|k(x)\|_\infty-h(x)\bigr)_+.
\tag{14}
$$

It is finite, and the positive part vanishes beyond a finite energy by (2). Every such cut therefore satisfies

$$
\boxed{\Pi(b)\le H_{\mathbb R}(b)+mR_\lambda.}
\tag{15}
$$

If a positive-real modular candidate exists, put

$$
\Delta=B-H_{\mathbb R}(b)\ge0.
\tag{16}
$$

A strict integral exclusion $\Pi(b)>B$ requires

$$
\boxed{mR_\lambda>\Delta.}
\tag{17}
$$

Since $R_\lambda\le\lambda K$, it also requires $\lambda>\Delta/(mK)$ when $K>0$. An asserted exclusion margin $\eta=\Pi(b)-B>0$ obeys $\eta\le mR_\lambda-\Delta$.

The same bound holds for the complete cost-distance envelope and every finite graph approximating it. A real design of cost $H_0<B$, even if not optimal, already gives the usable necessary condition $mR_\lambda>B-H_0$ by repeating (7)–(13) with a cost-nonincreasing finite reduction of that design.

This identifies the relevant quantity: the actual real cost slack for the selected observations. The vacuum budget alone does not determine the resolution required of an arithmetic cut. Nor is a small relative rounding error a proof that the integer and real feasible sets coincide.

## Strict slack for an actual modular input

For the present hotter cost and finite physical observations, the inequality in (16) is always strict when an actual positive-real modular candidate exists:

$$
\boxed{H_{\mathbb R}(b)<B.}
\tag{18}
$$

Here is a finite-dimensional proof that retains the actual input. Its primary support is unbounded. If it were bounded, local finiteness would make it finite, and the reduced partition function at $iy$ would have at most algebraic behavior as $y\downarrow0$. Its $S$ image has the uncancelled vacuum term $y^{-1/2}e^{2\pi a/y}(1-e^{-2\pi/y})^2$, a contradiction.

Push the probability measure $h\,d\mu/B$ forward by $k/h$. Its compact support $S$ contains zero: choose primary points with energies tending to infinity and use (2). Its barycenter is $y=b/B$.

The barycenter of a probability measure lies in the relative interior of the convex hull of its compact support. To prove this fact, a supporting hyperplane at a relative boundary point would put a nonnegative affine function on the whole support with zero integral. That function would vanish throughout the support, contradicting that the hyperplane is proper in its affine hull.

Since $0\in S$, the affine hull of $\operatorname{conv}S$ is a linear space. If $b\ne0$, relative interior therefore permits $(1+\epsilon)y\in\operatorname{conv}S\subseteq\mathcal C$ for some $\epsilon>0$. Equation (6) gives $H_{\mathbb R}(b)\le B/(1+\epsilon)<B$. If $b=0$, its least cost is zero and $B>0$, so the conclusion is immediate.

The argument gives no uniform lower bound on $\Delta/B$. The support geometry can be poorly conditioned as the response family changes. It proves strict slack for each finite problem, not a charge-uniform reserve for arbitrary growing observations.

## Large-charge reading

For illustration, take a family with fixed minimum physical height $t_*>0$, a fixed jet order, and shifted gap $g=\kappa a$. In a fixed normalization its column bound has the form

$$
K\le C a^D e^{-2\pi t_*\kappa a}
\tag{19}
$$

at sufficiently large charge. With fixed $Y>1/t_*$, the hotter vacuum budget has leading rate $B=e^{2\pi Ya+O(1)}$. If one separately proves a relative cost slack $\Delta\ge e^{-o(a)}B$, and $m,C$ grow subexponentially with the stated column bound retained, then (17) forces

$$
\liminf_{a\to\infty}\frac{\log\lambda}{a}
\ge2\pi(Y+\kappa t_*).
\tag{20}
$$

This is conditional on the relative slack estimate. Equation (18) alone does not supply it. The numerical scale of $\lambda$ also depends on how the response coordinates are normalized: the invariant statement is $m\lambda K>\Delta$, or the sharper (17). Rescaling $k$ changes $K$ and the Lipschitz constant oppositely.

The complete-cut existence proof chooses a cost-distance penalty larger than the vacuum budget divided by a finite integer-image separation. Equation (11) shows why that separation can be very small when a positive-real candidate exists. The finite graph's corresponding path-count and source-precision losses must therefore be retained, as they are in its error theorem.

The new conclusion is proximity and a genuine real cost slack at each finite observation level. It neither rules out very fine periodic cuts nor supplies the growing-family slack estimate needed for an asymptotic result. A controlled large-charge cut, or an all-level exact integer construction, remains necessary to determine the requested slope.
