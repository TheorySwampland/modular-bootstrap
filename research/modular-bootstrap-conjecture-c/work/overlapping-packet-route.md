# Coupled quadratic packets and positive comparison

Date: 12 September 2026. This note continues [the single quadratic packet obstruction](even-packet-route.md). It allows several distinct rapidities and independent signed lower iteration coefficients at each rapidity. A single scalar matching label no longer matches the whole family, but a common positive combination of integer-spin labels does.

For a fixed finite set of separated rapidities, the resulting exact comparison excludes every sum of these quadratic packets at target gap slopes below $1/6$, including all sublinear seed degrees and a sufficiently small linear degree range. The coefficients may depend arbitrarily on the central charge. The comparison matches the constant and first-iterate terms exactly; this removes any bound on coefficient sizes or fine tuning.

The proof does not cover coalescing rapidities, several independently signed seeds at one rapidity, growing packet count, or higher iteration degree. It constructs a positive combination of sign tests, whose weights need not be integer multiplicities. It does not construct a modular spectrum, improve the torus gap bound, or resolve Conjecture C.

## Family and theorem

Use

$$
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad
x^2=E+J,\qquad y^2=E-J.
\tag{1}
$$

Fix distinct rapidity magnitudes

$$
0\leq u_1<\cdots<u_r<\infty
\tag{2}
$$

with $r$ finite. At each magnitude choose one positive odd seed degree $n_i$ and the Fourier-odd kernel

$$
K_i(E,J)
=-\frac12\sum_{\sigma=\pm1}
e^{-t_{i,\sigma}}L_{n_i}(2t_{i,\sigma}),
\qquad
t_{i,\sigma}=2\pi(E\cosh u_i+\sigma J\sinh u_i).
\tag{3}
$$

This symmetrization acts on the functional and assumes no parity symmetry of the spectrum. Define the exact projected multiplier

$$
\mathscr L=
\frac12\left[
x^2y^2+\frac{\partial_x^2\partial_y^2}{16\pi^4}
+a(x^2+y^2)-\frac a{4\pi^2}(\partial_x^2+\partial_y^2)
+2a^2
\right].
\tag{4}
$$

On Fourier-odd kernels, (4) is $\Pi_-[(\Delta^2-J^2)\cdot]$. The Fourier convention is $e^{-2\pi i(x\xi+y\eta)}$.

Consider the full real quadratic combination

$$
\mathcal K=\sum_{i=1}^r
\left(\gamma_i\mathscr L^2+\alpha_i\mathscr L+\beta_i\right)K_i,
\qquad \gamma_i,\alpha_i,\beta_i\in\mathbb R.
\tag{5}
$$

All coefficients may depend on $a$ and the seed choices. For any even entire kernel, retain the complete vacuum row

$$
\mathcal V(H)=H(-a,0)-H(1-a,1)-H(1-a,-1)+H(2-a,0).
\tag{6}
$$

Every expression is an ordinarily convergent finite modular functional at fixed $a$: the rapidities are finite, and derivatives contribute only a finite polynomial times a positive-temperature exponential.

**Theorem.** Fix the rapidities (2) and $\delta>0$. There exist $\eta>0$ and $a_0$ such that, for $a\geq a_0$ and

$$
N:=\max_i(n_i+1)\leq\eta a,
\tag{7}
$$

no kernel (5) can have both positive complete vacuum action and nonnegative action throughout

$$
J\in\mathbb Z,\qquad E+a>|J|,\qquad E+a\geq g,
\qquad g\leq(2-\delta)a.
\tag{8}
$$

In particular, the theorem covers $n_i=o(a)$ and any fixed finite number of the specified packets. Since $(1/12+\varepsilon)c/a\to1+12\varepsilon$, it applies to every fixed proposed margin $0<\varepsilon<1/12$. The constant $\eta$ is not optimized; it depends on the fixed rapidity set and the gap margin.

## Exact comparison to construct

Write

$$
V_{i,m}=\mathcal V(\mathscr L^mK_i),\qquad
W_i=-V_{i,0}>0,\qquad
R_i^{\rm v}=\frac{V_{i,1}}{V_{i,0}},\qquad
S_i^{\rm v}=\frac{V_{i,2}}{V_{i,0}}-(R_i^{\rm v})^2.
\tag{9}
$$

For sufficiently large $a$ in the range (7), the signs and denominators in (9) are controlled by the full-null estimates in [the growing-seed argument](even-packet-route.md#growing-seed-degree).

We construct $r$ labels $z_j=(E_j,J_j)$ satisfying (8) and positive real weights $\nu_j$ such that, for every packet $i$,

$$
\begin{aligned}
\sum_j\nu_j K_i(z_j)&=-V_{i,0},\\
\sum_j\nu_j(\mathscr LK_i)(z_j)&=-V_{i,1},\\
\sum_j\nu_j(\mathscr L^2K_i)(z_j)&<-V_{i,2}.
\end{aligned}
\tag{10}
$$

The first two identities will be exact. The same weights serve every packet. Their role is to take a positive linear combination of inequalities on allowed primary labels; they are not asserted to be spectral multiplicities.

## Uniform local estimates

For a squeezed branch put $q=e^{-u}$, $p=x^2/a$, and $s=y^2/a$. Its leading conjugated operator and first-order part are

$$
\begin{aligned}
\ell_q(p,s)
&=ps+\frac{1-q^2}{2}p+\frac{1-q^{-2}}2s+1,\\
D_q
&=\frac1\pi\left[
p(q-q^{-1}s)\partial_p+s(q^{-1}-qp)\partial_s
\right].
\end{aligned}
\tag{11}
$$

The root and commutator estimates proved in the preceding note give, on the fixed physical and vacuum neighborhoods used here,

$$
R:=\frac{\mathscr LK}{K}=a^2\ell_q+O(aN),\qquad
S:=\frac{\mathscr L^2K}{K}-R^2
=a^3D_q\ell_q+O(a^2N).
\tag{12}
$$

All required fixed-order derivatives of the first remainder obey the same $O(aN)$ bound in scaled coordinates. These estimates use the root bound $0<\rho<4n$ for Laguerre zeros, and logarithmic-amplitude derivatives of fixed positive order bounded by $O(n)$. They do not replace a growing Laguerre polynomial by its leading monomial.

Let

$$
C_i=\cosh(2u_i),\qquad T_i=\sinh(2u_i),\qquad
H_i=\cosh u_i,\qquad \lambda_i=1+C_i.
$$

At the canonical point

$$
(E,J)=a(C_i,T_i),\qquad
(p,s)=(e^{2u_i},e^{-2u_i}),
\tag{13}
$$

the dominant branch of packet $i$ has

$$
\ell_{e^{-u_i}}=\lambda_i,\qquad
D_{e^{-u_i}}=0,\qquad
(\partial_p+\partial_s)\ell_{e^{-u_i}}=\lambda_i>0.
\tag{14}
$$

For $u_i>0$, its reciprocal branch is smaller by the Gaussian factor with rate

$$
8\pi a\cosh u_i\,\sinh^2u_i>0.
\tag{15}
$$

Polynomial ratios change its logarithm by at most $O(N)$. After choosing $\eta$ sufficiently small relative to the fixed positive rates (15), reciprocal-branch errors remain exponentially small. At $u_i=0$ the two branches agree identically, so no such rate is needed.

The complete vacuum estimates, including all four null terms, are

$$
R_i^{\rm v}=a^2\lambda_i+O(aN),\qquad
S_i^{\rm v}=\frac{4H_i^3}{\pi}a^3+O(a^2N).
\tag{16}
$$

As in the preceding note, the normalized signed vacuum weights have bounded total variation; their first-ratio spread is $O(a)$, contributing only $O(a^2)$ to (16).

## One initial label per packet

Fix the spin of label $i$ to be an actual integer,

$$
J_i=\operatorname{round}(aT_i).
\tag{17}
$$

For $u_i=0$, this is exactly zero. At fixed $J_i$, equations (12)–(14) give

$$
R_{ii}(aC_i)
:=
\frac{(\mathscr LK_i)(aC_i,J_i)}{K_i(aC_i,J_i)}
=a^2\lambda_i+O(aN),
\qquad
\partial_E R_{ii}=a\lambda_i+O(N).
\tag{18}
$$

Choose an interval of width a sufficiently large fixed multiple of $N$ around $aC_i$. For $N/a$ sufficiently small, its endpoint first ratios straddle $R_i^{\rm v}$ and the derivative stays positive. Therefore there is a unique initial energy

$$
E_i^0=aC_i+O(N),\qquad R_{ii}(E_i^0)=R_i^{\rm v}
\tag{19}
$$

in that interval. Its intrinsic primary variance is $O(a^2N)$, because $D_q\ell_q$ vanishes at (13).

All seeds $K_k(E_i,J_i)$ are strictly positive in fixed neighborhoods of these initial labels. Their positive Laguerre arguments are fixed positive multiples of $a$, while $4n_k$ is smaller when $\eta$ is sufficiently small. The labels also satisfy $E_i>|J_i|$: the leading difference is $ae^{-2u_i}$, and the perturbation is $O(N)$. Thus they lie strictly inside the physical domain, with

$$
\Delta_i=a+E_i\geq2a-BN
\tag{20}
$$

for a fixed $B$.

## Positive mass matching

For variable energies near (19), set

$$
A_{ki}(E_i)=\frac{K_k(E_i,J_i)}{W_k},\qquad
B_{ki}(E_i)=\frac{A_{ki}(E_i)}{A_{ii}(E_i)}.
\tag{21}
$$

In particular, $B_{ii}=1$ exactly. For $k\ne i$, the normalized exponent at the initial canonical point gives

$$
\log B_{ki}
=-I_{ki}a+O(N)+O(1),\qquad
I_{ki}=4\pi\cosh u_i\,[\cosh(u_k-u_i)-1]>0.
\tag{22}
$$

To check the normalization, the primary exponent of packet $k$ at label $i$ is $-2\pi a\cosh(2u_i-u_k)$, and its vacuum exponent is $2\pi a\cosh u_k$. Dividing by the corresponding self ratio leaves (22), by

$$
\cosh(2u_i-u_k)+\cosh u_k
=2\cosh u_i\cosh(u_i-u_k).
$$

For growing seeds, the same-packet primary/vacuum amplitude ratio has logarithm $O(n_k)$: the leading coefficients cancel, and every root-factor ratio is bounded above and below by fixed positive constants. Energy displacements $O(N)$ also change the Gaussian comparison by $O(N)$. There is no uncanceled $n_k\log a$ term.

For $r\geq2$, choose $\eta$ smaller than a fixed fraction of the minimum rate in (22), divided by the uniform error constant. For $r=1$ this condition is vacuous and $B=1$ exactly. In either case, for some $\kappa>0$,

$$
B=I+O(e^{-\kappa a}),\qquad
\partial^\gamma B_{ki}=O_\gamma(e^{-\kappa a})
\quad(k\ne i)
\tag{23}
$$

for every fixed derivative order needed in the energy variables. The derivative assertion follows from $\partial_E\log K_k=-2\pi\cosh u_k+O(n_k/a)$ and the corresponding higher logarithmic derivative bounds, applied to the positive seeds.

Solve the finite linear system

$$
d(E)=B(E)^{-1}\mathbf1,\qquad
\nu_i(E)=\frac{d_i(E)}{A_{ii}(E_i)}.
\tag{24}
$$

Equation (23) gives $d_i=1+O(e^{-\kappa a})>0$, so every $\nu_i$ is positive. For all energies in the chosen neighborhood,

$$
\sum_i\nu_i(E)K_k(E_i,J_i)=W_k
\tag{25}
$$

holds exactly. Mass matching is therefore preserved during the next correction.

## Simultaneous first-ratio matching

Write

$$
R_{ki}(E_i)=\frac{(\mathscr LK_k)(E_i,J_i)}{K_k(E_i,J_i)}
$$

and define the remaining normalized residual

$$
F_k(E)=
\sum_i B_{ki}(E_i)d_i(E)
\big[R_{ki}(E_i)-R_k^{\rm v}\big].
\tag{26}
$$

The rows of $Bd$ sum to one, so $F=0$ is precisely the second identity in (10). The same mass identity gives the exact useful rewrite

$$
F_k=(R_{kk}-R_k^{\rm v})
+\sum_{i\ne k}B_{ki}d_i(R_{ki}-R_{kk}).
$$

At $E^0$, each diagonal difference in (26) vanishes by (19), while cross ratios are $O(a^2)$. Hence

$$
F(E^0)=O(a^2e^{-\kappa a}).
\tag{27}
$$

Differentiating (26), using (18) and (23), gives

$$
DF(E^0)
=\operatorname{diag}\big(a\lambda_i+O(N)\big)
+O(a^2e^{-\kappa a}).
\tag{28}
$$

The leading energy directions remain independent. Terms from derivatives of $d$ are exponentially small; their potentially large row differences are only $O(a^2)$.

For sufficiently small $\eta$, the inverse Jacobian has norm $O(a^{-1})$. A polynomial bound $O(a^2)$ on the Hessian is enough for a quantitative inverse-function argument. The Newton map is a contraction on a ball of radius a fixed multiple of $ae^{-\kappa a}$, since the product of that radius, the Hessian bound and the inverse-Jacobian bound tends to zero. Thus there are corrected energies

$$
E_i=E_i^0+O(ae^{-\kappa a})
\tag{29}
$$

for which $F(E)=0$ exactly. The spins remain integers, all weights in (24) remain positive, and every label retains the physical and gap margins in (20).

## Strict second-moment comparison

At the final labels define positive normalized row weights

$$
\pi_{ki}=B_{ki}d_i,\qquad
\sum_i\pi_{ki}=1,\qquad
\sum_i\pi_{ki}R_{ki}=R_k^{\rm v}.
\tag{30}
$$

For packet $k$, let

$$
S_{ki}=
\frac{(\mathscr L^2K_k)(E_i,J_i)}{K_k(E_i,J_i)}
-R_{ki}^2.
$$

Its second-moment variance under the common positive comparison is exactly

$$
S_k^{\rm cmp}
=\sum_i\pi_{ki}S_{ki}
+\sum_i\pi_{ki}(R_{ki}-R_k^{\rm v})^2.
\tag{31}
$$

The self term has $S_{kk}=O(a^2N)$ by (14), (19) and (29). Every cross weight is exponentially small, while $R_{ki}=O(a^2)$ and $S_{ki}=O(a^3)$. Exact first matching also makes the self first-ratio discrepancy exponentially small. Therefore

$$
S_k^{\rm cmp}=O(a^2N)+O(a^4e^{-\kappa a}).
\tag{32}
$$

Combining with (16), and choosing $\eta$ sufficiently small after fixing all constants, gives

$$
S_k^{\rm v}-S_k^{\rm cmp}
\geq\frac4\pi a^3-Ca^2N-Ca^4e^{-\kappa a}>0.
\tag{33}
$$

Equations (25), (26) and (33) prove every identity and inequality in (10). Choose $\eta$ smaller once more so that $B\eta<\delta$ in (20); all comparison labels then lie above the target gap in (8).

## Consequence for arbitrary signed coefficients

Suppose (5) is nonnegative on the full primary domain (8). For a packet with $\gamma_i\ne0$, integer-spin localization at fixed $a$ forces

$$
\gamma_i>0.
\tag{34}
$$

For $u_i>0$, take $J=j\to\infty$ and $E=j\coth u_i$. Its Gaussian exponent uniquely isolates packet $i$ from every other magnitude. The leading term of $\mathscr L^2K_i$ is positive: it is the positive odd-seed leading term multiplied by $(E^2-J^2)^2$. The lower iterations have lower polynomial degree. For $u_i=0$, the scalar sequence $J=0$, $E\to\infty$ isolates the zero-rapidity packet. These tests fix the finite family before taking spin or energy large, so arbitrary coefficient growth with $a$ does not affect the conclusion. If $\gamma_i=0$, no sign condition on it is needed.

Use the common positive weights from (10). The constant and first terms in (5) match their negative vacuum values exactly, and each quadratic term has the required sign by (34). Consequently

$$
0\leq\sum_j\nu_j\mathcal K(z_j)
\leq-\mathcal V(\mathcal K).
\tag{35}
$$

The second inequality is strict if at least one $\gamma_i>0$. Equation (35) rules out $\mathcal V(\mathcal K)>0$ even when all quadratic coefficients vanish. It proves the theorem with no restriction on the signed lower coefficients $\alpha_i,\beta_i$.

## Remaining overlap

The separation rates (22) are positive for the fixed distinct set, but they vanish quadratically when rapidities coalesce:

$$
I_{ki}=2\pi\cosh u_i\,(u_k-u_i)^2
+O((u_k-u_i)^4).
\tag{36}
$$

The proof therefore does not supply a uniform statement at separation of order $a^{-1/2}$ or smaller. The estimate no longer guarantees convergence of the normalized mass matrix to the identity or sufficient uniform smallness of its off-diagonal entries. This is a limitation of the present construction, not an impossibility theorem for overlapping packets.

A confluent basis or a positive comparison with more labels could control that regime, but its exact simultaneous moments and positivity have not been proved here. Likewise, multiple independently signed seed degrees at the same magnitude, a growing number of packets, unbounded rapidity, larger linear seed degree, and higher iteration polynomials remain outside the theorem. A raw ill-conditioned matrix or a sampled sign is not used to draw a conclusion about those cases.

## Verification

The canonical matching points, integer-spin choice, normalized cross exponent, positive mass inversion, coupled first-moment correction and second-moment deficit were independently derived. The sublinear and small-linear seed extension uses the reviewed logarithmic-amplitude and commutator estimates, with the positive own-branch rates included when choosing the degree band. Independent review of the complete artifact accepted the proof; its two scope clarifications for a single packet and for coalescing rapidities are incorporated above.
