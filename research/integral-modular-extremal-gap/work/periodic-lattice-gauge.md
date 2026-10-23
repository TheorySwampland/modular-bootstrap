# Periodic lattice gauge and thermal slack

Date: 2026-10-23. Status: a finite physical shortcut dictionary has an exact compressed representation as an asymmetric polyhedral-gauge distance to a lifted lattice. Source exclusion is a bounded lattice-point exclusion problem. A separate theorem bounds ordinary periodized convex gauges by the positive-real optimum plus a rank and asymmetry correction. Scalar two-slope cuts with the raw hotter thermal majorant are automatically satisfied whenever the real class is nonempty and its budget is at least the largest unit-primary cost. No improved gap bound or efficient complete search is obtained.

The [entry](../ENTRY.md) was read in full. This note complements the main [Fourier potential certificate](compressed-periodic-cut.md). It uses the physical response vector $k$, source $b$, positive cost $h$, full vacuum budget $B$ and torus period $R$ from [periodic-cut completeness](periodic-cut-completeness.md). The dictionary approximation is a variant of the [finite graph construction](finite-periodic-cut-graph.md); the real optimum is that of [integer cost proximity](integer-cost-proximity.md). All new deductions await separate review.

## An implicit finite dictionary

Fix $\lambda>0$ and choose a complete thermal tail cutoff where $\lambda\|k\|_\infty\le h$. Cover the remaining finite spin and energy core by cells $I_\ell$. Let $x_\ell$ be a physical representative of each cell and choose real response representatives $v_\ell\in\mathbb R^m$, errors $\epsilon_\ell$, and positive costs $c_\ell$ satisfying

$$
\sup_{x\in I_\ell}\|k(x)-v_\ell\|_\infty\le\epsilon_\ell,
\qquad
c_\ell+\lambda\epsilon_\ell\le\inf_{x\in I_\ell}h(x).
\tag{1}
$$

No common rational grid is needed. Write $V=(v_1,\ldots,v_s)$ and define

$$
\pi_D(x)=\min_{n\in\mathbb Z_{\ge0}^s}
\left[c\cdot n+\lambda d_R(x-Vn)\right].
\tag{2}
$$

This is nonnegative, periodic, $\lambda$-Lipschitz and subadditive. Its empty word bounds it by $M_0=\lambda R/2$, so every minimizing word has $n_\ell\le M_0/c_\ell$. The minimum therefore ranges over finitely many relevant words. The one-shortcut bound and (1), together with the full tail condition, prove $\pi_D(k)\le h$ on every physical primary.

For the complete cost-distance envelope $\Pi$ with the same $k,h,R,\lambda$, put

$$
c_*:=\min_\ell c_\ell,
\qquad
\rho:=\max_\ell\bigl[h(x_\ell)-c_\ell
+\lambda\|k(x_\ell)-v_\ell\|_\infty\bigr].
$$

Exactly as in the graph proof,

$$
\boxed{0\le\Pi(x)-\pi_D(x)\le M_0\rho/c_*.}
\tag{3}
$$

For the lower inequality, apply the physical majorant, Lipschitz continuity and subadditivity of $\pi_D$ to every physical word. For the upper inequality, replace each shortcut in a minimizing word by its physical representative; at most $M_0/c_*$ replacements occur and each costs at most $\rho$. Core refinement makes $\rho\to0$ while $c_*$ stays bounded below by half the positive core minimum. Thus finite dictionaries retain completeness, but evaluating (2) is still an integer optimization problem.

## Exact lifted polyhedral gauge

In $\mathbb R^{m+s}$ define the full lattice

$$
\Lambda=\{(Rz+Vn,n):z\in\mathbb Z^m,\ n\in\mathbb Z^s\}.
\tag{4}
$$

It is a shear of $R\mathbb Z^m\times\mathbb Z^s$ and has determinant $R^m$, even when $V$ has irrational entries. Choose $P>M_0$ and the coercive asymmetric polyhedral gauge

$$
F(r,u)=\lambda\|r\|_\infty
+\sum_{\ell=1}^s\left[c_\ell(-u_\ell)_++P(u_\ell)_+\right].
\tag{5}
$$

Then

$$
\boxed{\pi_D(x)=\min_{\ell\in\Lambda}F((x,0)-\ell).}
\tag{6}
$$

Indeed, a lattice vector with some negative integer $n_\ell$ has gauge cost at least $P>M_0$, whereas $n=0$ and a nearest $Rz$ have cost at most $M_0$. Every minimizer therefore has $n\ge0$. The remaining objective is exactly (2).

The gauge has a linear extended formulation using a variable for the infinity norm and positive and negative parts of each $u_\ell$. It need not be expanded into all facets or all lattice residue classes. At the source, (6) exceeds $B$ exactly when the shifted gauge ball

$$
\{w:F((b,0)-w)\le B\}
\tag{7}
$$

contains no point of $\Lambda$. Equivalently, no nonnegative integer $n$, integer $z$ and real $t\ge0$ satisfy

$$
c\cdot n+\lambda t\le B,
\qquad
-t\le b_j-(Vn)_j-Rz_j\le t\quad(1\le j\le m).
\tag{8}
$$

The cost bounds every $n_\ell$, and (8) then bounds every $z_j$. For rational data, finite integer branching with rational linear infeasibility checks gives a complete proof format. With source uncertainty, the sufficient test $\pi_D(\widetilde b)-\lambda\epsilon_b>B_+$ retains the actual source. The representation avoids storing a distance for every reachable state, but its branching tree can be enormous. Rational representatives may still have the large common denominator required by the graph resolution theorem; only their storage format has changed.

## A dual split and its scalar limitation

The dual lattice is

$$
\Lambda^*=\{(p,q-V^Tp):p=u/R, u\in\mathbb Z^m, q\in\mathbb Z^s\}.
\tag{9}
$$

For $\ell=(p,v)$ its support value on the gauge unit ball is

$$
D_+(\ell)=\max\left(
\frac{\|p\|_1}{\lambda},
\max_j\frac{v_j}{P},
\max_j\frac{-v_j}{c_j}\right),
\qquad D_-(\ell)=D_+(-\ell).
\tag{10}
$$

This follows by assigning the gauge budget to the block with largest reward per unit cost. For $p\ne0$, both values are positive. The lattice-free interval test

$$
B D_+<\{p\cdot b\},
\qquad B D_-<1-\{p\cdot b\}
\tag{11}
$$

excludes lattice points from (7), since its image under $\ell$ is the interval $[p\cdot b-BD_+,p\cdot b+BD_-]$, which contains no integer.

The corresponding explicitly evaluable cut is the directed circle distance

$$
\psi(x)=\min\left(
\frac{\{p\cdot x\}}{D_+},
\frac{1-\{p\cdot x\}}{D_-}\right).
\tag{12}
$$

At an integer phase the first term is zero. The gauge support inequality gives $\psi\le\pi_D$, and $D_\pm\ge\|p\|_1/\lambda$ gives its Lipschitz bound $\lambda$. Thus it inherits the complete physical majorant. However this simple subclass has a strong obstruction with the raw hotter cost.

**Scalar obstruction.** Let $q(E,J)$ be any continuous real response on each physical energy row with $q(E,J)\to0$ as $E\to\infty$. Let

$$
\psi_0(q)=\min\left(\frac{\{q\}}{D_+},\frac{1-\{q\}}{D_-}\right),
\qquad D_\pm>0,
\qquad H=\sup_{\Omega_g}h.
\tag{13}
$$

Suppose $\psi_0(q)\le h$ everywhere and a positive-real candidate has source $b_q=\int q\,d\mu$, cost $B=\int h\,d\mu$, and absolutely convergent response. If $B\ge H$, then necessarily $\psi_0(b_q)\le B$.

The maximum of $\psi_0$ is $M=1/(D_++D_-)$. If $M\le H$, the conclusion follows from $\psi_0\le H\le B$. If $M>H$, the sublevel set $\{\psi_0\le H\}$ consists of disjoint intervals

$$
[n-HD_-,n+HD_+],\qquad n\in\mathbb Z.
\tag{14}
$$

Every energy-row path tending to zero stays in the central interval. On that interval $\psi_0$ equals the real-line convex homogeneous gauge

$$
g(q)=\max(q/D_+,-q/D_-).
\tag{15}
$$

Hence $\psi_0(b_q)\le g(b_q)\le\int g(q)\,d\mu=\int\psi_0(q)\,d\mu\le B$. This proof permits arbitrary asymmetric slopes and arbitrary charge-dependent response coefficients.

For the complete hotter thermal cost at $g=\kappa a$, $0<\kappa<1$, the established uniform bound is

$$
\frac BH\ge\frac{(1-e^{-2\pi})^2}{\kappa}
e^{2\pi(1+\kappa)a}.
\tag{16}
$$

Therefore no depth-one split of the lifted model can separate an integer candidate from an existing positive-real candidate at sufficiently large charge. Genuine multiple splits, more complicated periodic profiles, or a different nonnegative physical cost are necessary. The [two-temperature integer cost](two-temperature-integer-cost.md) subtracts a real supporting cost and uses a nonlinear arch profile, so this raw-cost two-slope obstruction does not apply to it.

## A convex gauge bound in arbitrary dimension

Let $G$ be any finite coercive convex gauge on $\mathbb R^d$, $K=\{G\le1\}$, and $\Lambda$ any full lattice. Put

$$
\pi(x)=\min_{\ell\in\Lambda}G(x-\ell),
\qquad A=\sup_{x\ne0}\frac{G(-x)}{G(x)}<\infty.
\tag{17}
$$

Assume the same physical row continuity toward zero and $\pi(k)\le h\le H$. Let

$$
S=\Lambda\cap H(K-K),
\qquad \Gamma=\operatorname{span}_{\mathbb Z}S,
\qquad W=\operatorname{span}_{\mathbb R}S,
\qquad r=\dim W.
\tag{18}
$$

Every minimizing lattice lift of every physical column belongs to $\Gamma$. To see this, the physical row path to zero lies in the component containing zero of the locally finite union $\bigcup_{\ell\in\Lambda}(\ell+HK)$. Two such translates intersect exactly when their label difference lies in $H(K-K)$. A compact row path meets only finitely many translates, so its connectedness puts every translate it meets in the graph component of the zero translate. Its labels belong to $\Gamma$.

Choose independent $s_1,\ldots,s_r\in S$ spanning $W$. Rounding a real coefficient of $s_i$ either downward or upward, whichever costs less in $G$, gives the covering bound

$$
\sup_{w\in W}\inf_{\gamma\in\sum_i\mathbb Zs_i}G(w-\gamma)
\le C_S:=\sum_{i=1}^r
\frac{G(s_i)G(-s_i)}{G(s_i)+G(-s_i)}.
\tag{19}
$$

For one coefficient, the worst rounding cost is the maximum over $t\in[0,1]$ of $\min(tG(s_i),(1-t)G(-s_i))$, which is exactly the displayed summand. Subadditivity of $G$ adds these bounds.

For any finite positive-real design $b=\sum_j d_j k_j$ of cost $C=\sum_jd_jh_j$, choose minimizing lifts $\ell_j\in\Gamma$ and errors $e_j=k_j-\ell_j$. Then $G(\sum_jd_je_j)\le C$, while $\sum_jd_j\ell_j\in W$. Equation (19) gives $\pi(b)\le C+C_S$. Using an optimal finite real design from the proximity theorem proves

$$
\boxed{\pi(b)\le H_{\mathbb R}(b)+C_S
\le H_{\mathbb R}(b)+\frac{r(1+A)}2H.}
\tag{20}
$$

Indeed, $s_i\in H(K-K)$ implies $G(\pm s_i)\le(1+A)H$, and the harmonic expression in (19) is at most $(1+A)H/2$. For a symmetric gauge, $A=1$ and the correction is at most $rH$. If $r=0$, there is no correction and the cut is already valid for the positive-real optimum.

Thus a strict cut in the presence of real slack $\Delta=B-H_{\mathbb R}(b)$ requires

$$
\Delta<C_S\le\frac{r(1+A)}2H.
\tag{21}
$$

Under the additional estimate $\Delta\ge e^{-o(a)}B$, (16) forces $r(1+A)\ge e^{2\pi(1+\kappa)a-o(a)}$. This last asymptotic conclusion is conditional: the earlier strict-slack theorem alone does not supply that quantitative estimate. It constrains ordinary convex-gauge quotient cuts, not arbitrary periodic cuts or Fourier potentials.

The lifted shortcut gauge in (5) can escape through dimension and large asymmetry; its asymmetry is at least $P/c_*$. Hence the bound does not contradict the complete lifted representation. It identifies a cost of restricting that representation to a small, nearly symmetric convex body. Neither this restriction nor the scalar obstruction applies to every nonsmooth periodic function, and neither settles the asymptotic gap.
