# A complete Fourier potential certificate

Date: 2026-10-23. Status: finite trigonometric potentials give a complete certificate family for fixed-charge integer infeasibility, with the full physical domain, exact vacuum budget and infinite thermal tail retained. Positive convolution preserves the physical increment inequality exactly. A quantitative approximation theorem, rational coefficient perturbation and a finite verification format are supplied. This removes the need to store an entire finite-group distance table; it does not establish favorable asymptotic degree, coefficient precision or search complexity, and does not improve the gap bracket.

The [entry](../ENTRY.md) was read in full. The starting point is [periodic-cut completeness](periodic-cut-completeness.md). The [finite graph construction](finite-periodic-cut-graph.md) established one effective representation; its [resolution barrier](periodic-graph-resolution.md) concerns that representation. Here a periodic potential is verified by its increments, with no integer configuration oracle in the verification step. The related [lattice gauge note](periodic-lattice-gauge.md) records an alternative implicit representation and restrictions on simpler analytic subclasses. These new deductions await separate review.

## Physical increment condition

Fix a finite physical response vector and its complete vacuum source,

$$
k(E,J)=(A_1[K_{E,J}],\ldots,A_m[K_{E,J}]),
\qquad b=-A[C_a],
\qquad
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0}.
\tag{1}
$$

The allowed domain is $\Omega_g=\{E\ge\max(g,|J|),\ J\in\mathbb Z\}$. Choose a hotter positive cost

$$
h(E)=e^{-2\pi E/Y}-Y e^{-2\pi YE}>0,
\qquad
B=Y e^{2\pi aY}(1-e^{-2\pi Y})^2
-e^{2\pi a/Y}(1-e^{-2\pi/Y})^2>0,
\tag{2}
$$

such that $k/h\to0$ uniformly on the spin cone. In particular,

$$
M:=\sup_{\Omega_g}\frac{\|k(E,J)\|_\infty}{h(E)}<\infty.
\tag{3}
$$

Every integer modular candidate obeys $\int k\,d\mu=b$ and $\int h\,d\mu=B$. Neither vacuum null factor has been dropped.

Let $p:\mathbb R^m\to\mathbb R$ be a continuous $R\mathbb Z^m$-periodic function. It need not be nonnegative or subadditive. Suppose

$$
\boxed{
p(t+k(E,J))-p(t)\le h(E)
\quad\text{for every }t\in\mathbb R^m, (E,J)\in\Omega_g.
}
\tag{4}
$$

Then every integer candidate satisfies

$$
\boxed{p(t+b)-p(t)\le B\quad\text{for every }t.}
\tag{5}
$$

Indeed, order a finite collection of unit primary copies and telescope the potential along their partial response sums. Each increment is bounded by the corresponding cost through (4). For an infinite counting measure, enumerate its unit copies; (3) makes the response sum absolutely convergent and the total cost is finite. Continuity permits passage to the limit. Thus

$$
p(b)-p(0)>B
\tag{6}
$$

is already a sufficient source certificate. A different base point may be used, but is not needed for completeness below. The requirement that (4) hold for every phase $t$ is essential; checking it only at $t=0$ does not justify telescoping.

## The associated nonsmooth cut

Define the translation oscillation

$$
\Psi_p(x)=\max_{t\in\mathbb R^m/R\mathbb Z^m}
\bigl[p(t+x)-p(t)\bigr].
\tag{7}
$$

This is a nonnegative continuous periodic subadditive function with $\Psi_p(0)=0$. Nonnegativity follows because the Haar average of the maximized difference is zero. Subadditivity follows by splitting an increment by $x+y$ into successive increments by $y$ and $x$. If $p$ is $L_p$-Lipschitz in the infinity norm, so is $\Psi_p$. Equation (4) is exactly the physical majorant $\Psi_p(k)\le h$.

A nonnegative subadditive function $\Pi$ differentiable at zero with $\Pi(0)=0$ must vanish identically. Differentiability at its minimum gives $\Pi(u)=o(\|u\|)$, while

$$
0\le\Pi(x)\le n\Pi(x/n)\longrightarrow0.
\tag{8}
$$

Hence a nonzero trigonometric polynomial cannot itself be such a cut. The potential construction avoids this restriction: $p$ is smooth, but its maximized increment generally is not. For smooth $p$ the one-sided directional derivative is

$$
\lim_{s\downarrow0}\frac{\Psi_p(su)}s
=\max_t\nabla p(t)\cdot u.
\tag{9}
$$

If $p$ is nonconstant, this support function is nonzero in some direction, so $\Psi_p$ is not differentiable at its minimum. The necessary cusp is produced by maximization, without requiring a nonsmooth formula for $p$.

## Positive convolution preserves the exact majorant

Let $\Pi$ be any nonnegative periodic subadditive cut with $\Pi(0)=0$, and let $K$ be a nonnegative probability kernel on its torus. Set $p=\Pi*K$. Subadditivity gives

$$
\begin{aligned}
p(t+x)-p(t)
&=\int\bigl[\Pi(t+x-s)-\Pi(t-s)\bigr]K(s)\,ds\\
&\le\Pi(x).
\end{aligned}
\tag{10}
$$

Thus $\Psi_p\le\Pi$ everywhere. If $\varepsilon=\|p-\Pi\|_\infty$, taking $t=0$ also gives

$$
\boxed{0\le\Pi(x)-\Psi_p(x)\le2\varepsilon.}
\tag{11}
$$

In particular, $\Pi(k)\le h$ implies (4) with no additive error per primary. This exact preservation matters: a uniform additive error in a physical increment bound cannot simply be summed over an infinite spectrum whose total unweighted multiplicity is infinite.

## A finite Fourier approximation with explicit rate

For $N\ge2$ on the unit circle, use the Fejér polynomial and its normalized square,

$$
F_N(u)=\frac1N\left(\frac{\sin(\pi Nu)}{\sin(\pi u)}\right)^2,
\qquad
I_N=\int_{-1/2}^{1/2}F_N(u)^2\,du
=\frac{2N^2+1}{3N},
\qquad
J_N=F_N^2/I_N.
\tag{12}
$$

The apparent singularity at zero is removed by continuity. $J_N$ is nonnegative, has integral one, and has Fourier degree at most $2N-2$. The formula for $I_N$ follows by summing the squares of the triangular Fourier coefficients of $F_N$.

Since $F_N(u)\le\min(N,1/(4Nu^2))$ for $|u|\le1/2$, splitting at $|u|=1/(2N)$ gives

$$
\int_{-1/2}^{1/2}|u|F_N(u)^2\,du
\le\frac14+\frac{N^2-1}{4N^2}\le\frac12,
\qquad
\int_{-1/2}^{1/2}|u|J_N(u)\,du\le\frac{3}{4N}.
\tag{13}
$$

Let $K_N$ be the product of these kernels in $m$ coordinates, rescaled to period $R$, and put $p_N=\Pi*K_N$. If $\Pi$ is $\lambda$-Lipschitz, then

$$
\|p_N-\Pi\|_\infty
\le\frac{3\lambda Rm}{4N},
\qquad
\boxed{0\le\Pi-\Psi_{p_N}\le\frac{3\lambda Rm}{2N}.}
\tag{14}
$$

For the first inequality, bound the torus infinity distance of a kernel displacement by the sum of its coordinate distances and use (13). The second is (11). The potential $p_N$ is a finite trigonometric polynomial with frequencies $|n_j|\le2N-2$; convolution also preserves its Lipschitz bound $\operatorname{Lip}(p_N)\le\lambda$.

Suppose the original cut has margin $\Pi(b)-B=\eta>0$. Taking $N>3\lambda Rm/\eta$ ensures

$$
p_N(b)-p_N(0)>B+\eta/2,
\tag{15}
$$

while its physical increment condition is still exact. The number of coefficients can be as large as $(4N-3)^m$. This is an approximation estimate, not an assertion that the required Fourier representation is small.

## Rational coefficient and strict physical margin

Coefficient approximation is controlled in the gradient norm, so its error is charged to the actual thermal cost. If $e=\widetilde p-p$ and

$$
\sup_t\|\nabla e(t)\|_1\le\varepsilon,
\tag{16}
$$

periodicity and the torus geodesic give

$$
|e(t+x)-e(t)|\le\varepsilon d_R(x),
\qquad
d_R(x)=\min_{z\in\mathbb Z^m}\|x-Rz\|_\infty.
\tag{17}
$$

Consequently the physical increment error is at most $\varepsilon M h$, and the source increment error is at most $\varepsilon R/2$. For the Fourier convention $e(t)=\sum_n e_n e^{2\pi i n\cdot t/R}$, a directly checkable bound is

$$
\sup_t\|\nabla e(t)\|_1
\le\frac{2\pi}{R}\sum_n\|n\|_1|e_n|.
\tag{18}
$$

Constant coefficients are irrelevant to every increment. Conjugate symmetry can be retained, or rational sine and cosine coefficients can be used.

Starting with (15), choose $0<\theta<\eta/[4(B+\eta)]$ and replace $p_N$ by $(1-\theta)p_N$. Its source margin remains larger than $\eta/4$, while its physical increments are bounded by $(1-\theta)h$. Approximate its finitely many real sine and cosine coefficients by rationals so accurately that

$$
\varepsilon M<\theta/2,
\qquad \varepsilon R/2<\eta/8.
\tag{19}
$$

The resulting rational-coefficient potential $\widetilde p$ then has

$$
\widetilde p(t+k)-\widetilde p(t)
\le(1-\theta/2)h,
\qquad
\widetilde p(b)-\widetilde p(0)>B+\eta/8.
\tag{20}
$$

When $M=0$, the physical vector is zero and its complete vacuum source is zero by the row rigidity used in the completeness theorem, so a strict cut cannot arise. Thus the nontrivial case in this perturbation argument has $M>0$.

## Finite verification and completeness

A certificate specifies the physical responses and vacuum enclosures, $Y,R$, a finite real trigonometric polynomial $p$, and a source increment lower bound larger than the complete upper bound for $B$.

The physical verification includes both the phase torus and the entire primary domain. To make it finite, bound

$$
\|k(E,J)\|_\infty\le C(1+E)^D e^{-\beta E},
\qquad
h(E)\ge d_Y e^{-\alpha E},
\qquad \beta>\alpha=2\pi/Y,
\tag{21}
$$

and obtain a finite bound $L_p$ for $\sup\|\nabla p\|_1$ from its Fourier coefficients. Choose $L$ large enough that

$$
L_p\|k(E,J)\|_\infty\le h(E)
\quad(E>L, |J|\le E).
\tag{22}
$$

For example, the exponential-polynomial tail estimate in the graph construction applies with $\lambda=L_p$. Equation (17), now applied to $p$ itself, proves the increment inequality on every tail row and at every phase.

On the core $E\le L$, only finitely many spin rows occur. The phase variable belongs to the compact box $[0,R]^m$. The strict margin in (20) is at least $\theta h_*/2$, where $h_*=\min_{g\le E\le L}h(E)>0$. Continuity and derivative bounds therefore give a finite interval cover of this combined energy and phase domain certifying (4). The functions being enclosed are explicitly given trigonometric polynomials composed with finite physical exponential-polynomial responses. No list of possible integer spectra or integer configurations is needed to verify these inequalities.

**Completeness theorem.** At fixed positive charge and positive gap, the actual integral modular class is empty if and only if some finite physical response vector, hotter positive thermal cost and finite trigonometric potential satisfy (4) and (6). For computable input and the same computable physical sample enumeration as in the preceding completeness theorem, such certificates can be enumerated with rational potential coefficients and finite core and tail proofs.

The reverse implication is telescoping. For the forward implication, periodic-cut completeness supplies a Lipschitz $\Pi$ with strict source margin. Equations (10)–(20) produce a rational-coefficient finite Fourier potential retaining that margin and acquiring a strict core margin. Equations (21)–(22) and compactness of the remaining domain supply a finite verification. This is again a semidecision for infeasibility, with no termination claim on feasible input.

## Linear search in the potential coefficient

Fix the physical vector, torus period and a finite real sine and cosine basis $\varphi_1,\ldots,\varphi_s$. Write $p=\sum_{\ell=1}^s c_\ell\varphi_\ell$. The potential search is the semi-infinite linear program

$$
\begin{aligned}
\text{maximize }&\sum_\ell c_\ell\bigl[\varphi_\ell(b)-\varphi_\ell(0)\bigr],\\
\text{subject to }&\sum_\ell c_\ell
\bigl[\varphi_\ell(t+k(E,J))-\varphi_\ell(t)\bigr]\le h(E)
\quad(t\in\mathbb T_R^m,\ (E,J)\in\Omega_g).
\end{aligned}
\tag{23}
$$

Both the objective and every constraint are linear in the coefficients. Integrality is supplied by unit-copy telescoping, not by integer optimization inside this coefficient search. Enlarging a nested frequency set gives a hierarchy of these linear problems. A sampled finite linear program may propose coefficients, but sampled feasibility alone does not certify the physical increment condition; the full phase and energy cover and tail bound above remain necessary.

The representation differs materially from a shortest-path table. Its verification is a finite analytic inequality problem over energy and phase, and its certificate stores potential coefficients rather than every reachable group element. Its search can nevertheless be difficult: degree, dimension, coefficient precision, and the core phase cover may all be large. The graph resolution lower bound does not by itself bound these quantities, while the present theorem supplies no economical large-charge choice of them.

The [two-temperature integer cost](two-temperature-integer-cost.md) gives a direct scalar analytic profile after subtracting a real supporting cost. It illustrates why a useful explicit certificate may have a different thermal budget and regularity from the raw hotter-cost family. The Fourier potential theorem instead establishes a complete flexible search language with the original full hotter budget. Producing a uniformly favorable growing family, or a matching modular spectrum, remains necessary to determine the requested asymptotic slope.
