# Finite graph realization of a modular integer cut

Date: 2026-10-23. Status: a finite shortest-path construction produces continuous periodic subadditive cuts with a certified majorant on every physical primary. It approximates the complete cost-distance cut uniformly from below, with an explicit error. Combined with periodic-cut completeness, it gives a terminating search for fixed-charge integral infeasibility when that infeasibility holds and the input is computable. No useful large-charge complexity bound or new physical gap exclusion has been obtained.

The [entry](../ENTRY.md) was read in full. This note makes the [periodic-cut completeness theorem](periodic-cut-completeness.md) finite and reviewable. The [scalar periodic cut](periodic-modular-count-cut.md) supplied the basic arithmetic mechanism; here the cut itself is obtained from a finite graph rather than assumed as an oracle. New deductions await separate review.

## Physical response and positive cost

Fix charge $a>0$ and shifted gap $g>0$. Let

$$
k(E,J)=(A_1[K_{E,J}],\ldots,A_m[K_{E,J}])\in\mathbb R^m,
\qquad b_j=-A_j[C_a],
\tag{1}
$$

where the $A_j$ are finite real physical evaluation or jet functionals. The complete crossing column and vacuum are as in the preceding notes. Every component of $k$ is bounded by a polynomial times $e^{-\beta E}$, uniformly on $E\ge|J|$, for some $\beta>0$.

Choose $Y>1$ such that $2\pi/Y<\beta$ and

$$
d_Y=1-Y e^{-2\pi g(Y-1/Y)}>0.
$$

The positive physical cost is

$$
h(E)=e^{-2\pi E/Y}-Y e^{-2\pi YE}
=-\sqrt Y\,K_{E,J}(iY),
\tag{2}
$$

with the exact bounds

$$
d_Ye^{-\alpha E}\le h(E)\le e^{-\alpha E},
\qquad \alpha=2\pi/Y,
\tag{3}
$$

and complete vacuum budget

$$
B=Y e^{2\pi aY}(1-e^{-2\pi Y})^2
-e^{2\pi a/Y}(1-e^{-2\pi/Y})^2.
\tag{4}
$$

Every modular candidate has $\int k\,d\mu=b$ and $\int h\,d\mu=B$. If $B<0$, positivity already excludes the real class. The arithmetic construction below is relevant when $B\ge0$.

Let $R>0$ be a common period and use the torus distance

$$
d_R(x)=\min_{n\in\mathbb Z^m}\|x-Rn\|_\infty,
\qquad 0\le d_R(x)\le R/2.
\tag{5}
$$

Fix a Lipschitz parameter $\lambda>0$. Choose a finite cutoff $L>g$ such that

$$
\lambda\|k(E,J)\|_\infty\le h(E)
\quad(E>L,\ |J|\le E).
\tag{6}
$$

Such an $L$ exists because $k/h\to0$ uniformly. For example, if $\|k\|_\infty\le C(1+E)^D e^{-\beta E}$, it suffices that $L\ge D/(\beta-\alpha)$ and

$$
\frac{\lambda C}{d_Y}(1+L)^D e^{-(\beta-\alpha)L}\le1.
\tag{7}
$$

This estimate includes every spin row in the infinite tail.

## Finite column cover

The core $E\le L$ has finitely many rows, $|J|\le L$. Cover each allowed row interval by finitely many compact energy cells $I_\ell$, and choose a representative physical point $x_\ell=(E_\ell,J_\ell)$ in each cell. Choose an integer grid denominator $q\ge1$ and grid vectors

$$
v_\ell\in(R/q)\mathbb Z^m.
$$

The real lift $v_\ell$, before reduction modulo $R$, must approximate the actual response. Suppose certified bounds give

$$
\sup_{E\in I_\ell}\|k(E,J_\ell)-v_\ell\|_\infty\le\epsilon_\ell,
\qquad
0<c_\ell\le\inf_{E\in I_\ell}h(E)-\lambda\epsilon_\ell.
\tag{8}
$$

All edge costs $c_\ell$ can be chosen rational. The inequalities are feasible after sufficiently fine energy and response grids because $h$ has a positive core minimum. An explicit lower bound is

$$
h_*:=d_Ye^{-\alpha L}>0.
\tag{9}
$$

For instance, with cell radius $\Delta_\ell$, derivative bounds $M_{k,\ell}$ and $M_{h,\ell}$, and a response quantization error $\eta_\ell$, use

$$
\epsilon_\ell=M_{k,\ell}\Delta_\ell+\eta_\ell,
\qquad
c_\ell\le h(E_\ell)-M_{h,\ell}\Delta_\ell-\lambda\epsilon_\ell.
\tag{10}
$$

The finite exponential-polynomial responses have explicit derivative bounds on these compact intervals. Interval enclosures of the representative values can be included in the right side of (10). Refining the cover and the grid makes $c_\ell\ge h_*/2$ possible uniformly.

## Graph and continuous cut

Let

$$
G=(R/q)\mathbb Z^m/R\mathbb Z^m.
$$

This finite group has $q^m$ vertices. For every cell $\ell$, put a directed edge from every $z\in G$ to $z+v_\ell$ with cost $c_\ell$. Let $D(z)$ be the least path cost from zero to $z$, with $D(z)=+\infty$ if it is unreachable. Define

$$
\boxed{\pi_G(x)=\min_{z\in G}\{D(z)+\lambda d_R(x-z)\}.}
\tag{11}
$$

The zero-length path gives $D(0)=0$, so the expression is finite and bounded by $\lambda R/2$. Positive edge costs make the shortest-path problem finite without any restriction on spectral multiplicities.

**Graph theorem.** The function $\pi_G$ is nonnegative, continuous, $R\mathbb Z^m$-periodic, $\lambda$-Lipschitz in the infinity norm, and subadditive. It satisfies

$$
\pi_G(k(E,J))\le h(E)
\quad\text{on the complete }\Omega_g.
\tag{12}
$$

Consequently,

$$
\boxed{\pi_G(b)>B}
\tag{13}
$$

is a valid exclusion certificate for the integral class.

For the proof, concatenating translated paths gives $D(z+z')\le D(z)+D(z')$. The distance $d_R$ is subadditive. Taking the infimum over the two endpoints in (11) proves subadditivity of $\pi_G$; its other regularity properties follow directly from (11). At a core point in cell $\ell$,

$$
\pi_G(k(E,J_\ell))
\le\pi_G(v_\ell)+\lambda\epsilon_\ell
\le c_\ell+\lambda\epsilon_\ell
\le h(E).
\tag{14}
$$

On the tail, the zero-length path and (6) give $\pi_G(k)\le\lambda\|k\|_\infty\le h$. This proves the global majorant (12). For an integer spectrum, subadditivity on finite sums and thermal convergence yield

$$
\pi_G(b)\le\int\pi_G(k)\,d\mu\le\int h\,d\mu=B,
$$

contradicting (13). The proof retains the exact vector source and the complete vacuum cost (4).

No source value was replaced by a nearest grid point. If numerical enclosures give $\|b-\widetilde b\|_\infty\le\epsilon_b$ and $B\le B_+$, it suffices to verify

$$
\pi_G(\widetilde b)-\lambda\epsilon_b>B_+.
\tag{15}
$$

Thus source precision has an explicit price.

## Approximation of the complete cut

For the same $R,\lambda,h,k$, define the cost-distance envelope

$$
\Pi(x)=\inf_{\substack{N\ge0\\ x_1,\ldots,x_N\in\Omega_g}}
\left[\sum_{i=1}^N h(x_i)
+\lambda d_R\left(x-\sum_{i=1}^N k(x_i)\right)\right].
\tag{16}
$$

The infimum includes the empty configuration. This is the complete envelope used in [periodic-cut completeness](periodic-cut-completeness.md). Its variables are actual unit copies, not positive real masses.

Let $c_*:=\min_\ell c_\ell>0$ and

$$
\rho:=\max_\ell\left[
h(x_\ell)-c_\ell
+\lambda\|k(x_\ell)-v_\ell\|_\infty\right].
\tag{17}
$$

Then the finite cut has the uniform certified comparison

$$
\boxed{
0\le\Pi(x)-\pi_G(x)
\le\frac{\lambda R}{2c_*}\,\rho
\quad(x\in\mathbb R^m).
}
\tag{18}
$$

For the first inequality, subadditivity, (12) and the Lipschitz bound give

$$
\pi_G(x)\le\sum_i h(x_i)
+\lambda d_R\left(x-\sum_i k(x_i)\right)
$$

for every finite physical configuration. Taking the infimum gives $\pi_G\le\Pi$.

For the reverse bound, choose a minimizing vertex in (11) and one shortest path to it. Its path cost is at most $\pi_G(x)\le\lambda R/2$, so the number of edges is at most $\lambda R/(2c_*)$. Replace each edge by its representative physical unit copy $x_\ell$. The total increase of the cost-distance expression is at most $\rho$ per edge, by the torus triangle inequality and (17). This gives (18). Repeated edges simply become repeated integer primary copies and are permitted.

With $R,\lambda,L$ fixed, refine the energy cover, the response grid, and the representative enclosures. Then $\rho\to0$ while $c_*\ge h_*/2$ eventually. Hence

$$
\pi_G\longrightarrow\Pi\quad\text{uniformly from below in value},
\tag{19}
$$

where monotonicity between successive refinements is not asserted. Any strict complete-envelope exclusion $\Pi(b)>B$ is therefore attained by some finite graph. A successful graph does not require knowing the size of the original strict margin in advance.

## Finite certificate format

A reviewable certificate consists of the physical response vector and its source enclosure, the parameters $Y,R,\lambda,L,q$, the core cell cover and bounds (8), the tail envelope (7), and the rational graph costs and shortest-path table. The graph table can be checked independently of the search:

* The reachable vertex set is closed under every edge increment and contains zero; every listed reachable vertex has a path from zero.
* $D(0)=0$ and every edge obeys $D(z+v_\ell)\le D(z)+c_\ell$.
* Each finite nonzero distance has a predecessor path with exactly that cost.

The edge inequalities make $D$ no larger than any path cost; predecessor paths give the opposite inequality. Positive costs exclude a predecessor cycle. These finite checks establish the exact shortest-path values, and hence the subadditivity used above. Source evaluation then checks (15). They do not replace the analytic core and tail bounds.

The graph may be large: it has $q^m$ vertices, and the core lower cost (9) can be tiny. Equation (18) retains this conditioning loss explicitly. A small coefficient approximation without its path-count factor is insufficient.

As a purely arithmetic illustration, take a one-dimensional torus of period one, ten vertices, increments $1/10$ and $9/10$, each of cost $1/5$, and $\lambda=2$. Then $D(j/10)=\min(j,10-j)/5$ and $\pi_G(t)=2\operatorname{dist}(t,\mathbb Z)$. The two real masses $3/2$ at the two increments have mean $3/2$ and total cost $3/5$, while $\pi_G(3/2)=1$. This recovers the strict scalar separation of the preceding note. It is a finite graph example, not a physical modular certificate.

## Completeness and unresolved scale

The companion theorem shows that if the actual integral class is empty at a fixed charge and positive gap, some finite physical response vector and a sufficiently large torus admit $\Pi(b)>B$. Equation (18) turns that existential cut into a finite graph of the form above. Conversely, every successful graph excludes the actual integral class by (13).

For computable $a,g$ and physical evaluation data, strict inequalities, elementary exponential-polynomial core bounds and the graph data can be enclosed to arbitrary precision. Enumerating finite physical sample families, positive thermal costs, rational torus and Lipschitz parameters, covers and grids therefore gives a semidecision procedure for integral infeasibility: when the class is empty, some finite certificate is eventually found. No termination claim is made when the class is nonempty. The full positive-gap compactness theorem is essential to this completeness statement; a finite observation problem alone does not imply existence of an exact modular spectrum.

This is an effective representation result, not an asymptotic complexity estimate. The response dimension, torus size, Lipschitz constant, energy cutoff, grid denominator and required source precision can all grow without a useful bound. The exact finite integer witnesses for fixed observation families constrain any attempt to keep this complexity fixed while charge grows. Determining a favorable growing family, or constructing its matching spectrum, remains necessary to change the physical bracket.
