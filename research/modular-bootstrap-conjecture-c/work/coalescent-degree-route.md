# Sub-square-root seed degree in a coalescing packet

Date: 12 September 2026.

This note extends the fixed-offset comparison of [the fixed-seed argument](coalescent-comparison-route.md) to one positive odd seed of degree $n_i(a)=o(\sqrt a)$ per rapidity magnitude. The number of packets, their central rapidity, and their distinct scaled offsets remain fixed. Every quadratic coefficient may depend arbitrarily on $a$ and on the chosen degrees.

The proof retains the same positive Gaussian comparison. Root-product estimates replace fixed-degree amplitude expansions, and logarithmic derivatives control the operator iterates. The resulting normalized moments converge to the same limits. A finite positive reserve then corrects the finite-$a$ moments exactly.

This is an obstruction for the stated functional family, not a proof of Conjecture C or a modular-spectrum counterexample. No other degree, separation, or packet-count regime is claimed.

## Family and statement

Use

$$
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad
x^2=E+J,\qquad y^2=E-J.
\tag{1}
$$

Fix $r\geq1$, $U\geq0$, and distinct real offsets $v_1,\ldots,v_r$. For $U=0$, require $0\leq v_1<\cdots<v_r$. Set

$$
u_i(a)=U+\frac{v_i}{\sqrt a},\qquad
n_i(a)\in\{1,3,5,\ldots\},\qquad
N(a)=\max_i(n_i(a)+1),
\qquad
\frac{N(a)}{\sqrt a}\longrightarrow0.
\tag{2}
$$

For $U>0$, the rapidities are distinct positive magnitudes for sufficiently large $a$. For $U=0$, they are distinct nonnegative magnitudes. No continuity, monotonicity, or other regularity is assumed for the degree functions.

Define

$$
\begin{aligned}
F_{n,u}(x,y)&=-e^{-t_u}L_n(2t_u),\\
t_u&=\pi(e^{-u}x^2+e^uy^2)
=2\pi(E\cosh u-J\sinh u),\\
K_i&=\frac{F_{n_i,u_i}+F_{n_i,-u_i}}2.
\end{aligned}
\tag{3}
$$

Here $L_n$ is the ordinary Laguerre polynomial. With Fourier convention $e^{-2\pi i(x\xi+y\eta)}$, these odd-degree reciprocal pairs are Fourier-odd. The spin symmetry belongs to the functional; no parity symmetry is imposed on the spectrum.

The exact projected multiplier is

$$
\mathscr L=\frac12\left[
x^2y^2+\frac{\partial_x^2\partial_y^2}{16\pi^4}
+a(x^2+y^2)-\frac a{4\pi^2}(\partial_x^2+\partial_y^2)
+2a^2
\right].
\tag{4}
$$

It commutes with Fourier transform and equals the odd projection of multiplication by $\Delta^2-J^2$ on Fourier-odd kernels. All kernels are even entire functions of $x,y$, so their evaluations at real $(E,J)$, including the vacuum rows, are defined by continuation in the squared momenta.

Retain the complete four-null vacuum action

$$
\mathcal V(H)=H(-a,0)-H(1-a,1)-H(1-a,-1)+H(2-a,0).
\tag{5}
$$

Consider

$$
\mathcal K=\sum_{i=1}^r
(\gamma_i\mathscr L^2+\alpha_i\mathscr L+\beta_i)K_i,
\qquad
\gamma_i,\alpha_i,\beta_i\in\mathbb R.
\tag{6}
$$

**Theorem.** Fix the data and degree functions in (2), and fix $\delta>0$. There exists $a_0$ such that, for every $a\geq a_0$, every real coefficient choice in (6), and every $g\leq(2-\delta)a$, the two conditions

$$
\mathcal V(\mathcal K)>0
\tag{7}
$$

and

$$
\mathcal K(E,J)\geq0
\quad\text{for every}\quad
J\in\mathbb Z,\quad E+a>|J|,\quad E+a\geq g
\tag{8}
$$

cannot both hold.

The threshold may depend on the degree functions through their convergence in (2), but not on the coefficients. At each fixed $a$, the degrees and coefficients are finite. Each functional is a finite polynomial times positive-temperature exponentials, so its action on a convergent torus spectrum is ordinarily convergent. No interchange of a large-$a$ limit with a spectral sum is used.

## Root and logarithmic-derivative estimate

The root argument of [the growing-seed single-packet proof](even-packet-route.md#growing-seed-degree) applies on all compact neighborhoods used here. We record the needed estimates and their derivation.

The monic polynomial $(-1)^n n!L_n(z)$ is the characteristic polynomial of the Jacobi matrix with diagonal $2k+1$ and off-diagonal $k+1$, indexed by $0\leq k<n$. This follows by comparing its determinant recurrence with the monic Laguerre recurrence. The matrix is $BB^{\mathsf T}$, where $B$ is lower bidiagonal with diagonal $\sqrt{k+1}$ and lower entry $\sqrt{k}$ in row $k$. Thus its eigenvalues, the Laguerre roots $\rho_j$, are positive. The absolute row sums and trace give

$$
0<\rho_j<4n,\qquad
\sum_{j=1}^n\rho_j=n^2.
\tag{9}
$$

Let $z$ be real with $|z|\geq c_0a$, where $c_0>0$ is fixed. For sufficiently large $a$ under (2), a positive $z$ lies beyond every root and $|\rho_j/z|\leq1/2$. The product formula gives

$$
L_n(z)=\frac{(-1)^nz^n}{n!}\prod_{j=1}^n(1-\rho_j/z),
\qquad
\left|\log\prod_{j=1}^n(1-\rho_j/z)\right|
\leq C\frac{n^2}{a}.
\tag{10}
$$

Every factor in the product is positive in the positive and negative argument regions considered. In particular, since $n^2/a=o(1)$, the product is $1+O(n^2/a)$, uniformly there.

For the operator estimates put $q=e^{-u}$, $p=x^2/a$, $s=y^2/a$, and

$$
z=2\pi a(qp+q^{-1}s).
\tag{11}
$$

Work on compact $(p,s,q)$ sets on which $q>0$ and $|qp+q^{-1}s|$ has a positive lower bound. These include the vacuum neighborhoods, both branch neighborhoods of the primary center, and the compact scaled displacements used later.

For a positive-order multi-index $\kappa$ of order $k$, differentiating the logarithm of the root product gives

$$
\partial_p^{\kappa_1}\partial_s^{\kappa_2}\log|L_n(z)|
=(-1)^{k-1}(k-1)!
(\partial_pz)^{\kappa_1}(\partial_sz)^{\kappa_2}
\sum_{j=1}^n(z-\rho_j)^{-k}.
\tag{12}
$$

Each numerator factor has size $O(a)$, while each denominator is bounded away from zero by a multiple of $a$. Hence every fixed positive-order logarithmic derivative is $O(n)$.

For $\phi=L_n(z)$ and fixed multi-indices $\gamma,\kappa$, the logarithmic-derivative expansion of $(\partial^\gamma\phi)/\phi$ is a finite sum of products of at most $|\gamma|$ logarithmic derivatives. Applying further coordinate derivatives changes their derivative orders but does not increase the number of factors. Therefore

$$
\partial^\kappa\left(\frac{\partial^\gamma\phi}{\phi}\right)
=O_{\gamma,\kappa}(N^{|\gamma|}).
\tag{13}
$$

The constants are uniform in the stated compact sets and do not depend on the degree. This controls growing amplitudes without assuming uniformly bounded derivatives of the amplitude itself.

## Uniform iterate estimate

The exact conjugation of (4) by the squeezed Gaussian has the form

$$
\widetilde{\mathscr L}
=a^2\ell_q+a(D_q+b_q)+B_2+a^{-1}B_3+a^{-2}B_4,
\tag{14}
$$

where $B_j$ has differential order at most $j$ and uniformly bounded coefficients and required derivatives on compact sets. The explicit leading terms are

$$
\begin{aligned}
\ell_q(p,s)&=ps+\frac{1-q^2}{2}p+\frac{1-q^{-2}}2s+1,\\
D_q&=\frac1\pi\left[
p(q-q^{-1}s)\partial_p+s(q^{-1}-qp)\partial_s
\right],\\
b_q&=\frac{q(1-p)+q^{-1}(1-s)}{4\pi}.
\end{aligned}
\tag{15}
$$

For example, the conjugate of $\partial_x^2/(4\pi^2)$ is exactly

$$
aq^2p-\frac q{2\pi}
-\frac{2q}{\pi}p\partial_p
+\frac1{2\pi^2a}\partial_p
+\frac p{\pi^2a}\partial_p^2.
\tag{16}
$$

Its reciprocal $y$ counterpart and (4) give (14), including the differential-order bounds.

For one branch define

$$
R_q=\frac{\mathscr LF_{n,u}}{F_{n,u}},\qquad
S_q=\frac{\mathscr L^2F_{n,u}}{F_{n,u}}-R_q^2.
\tag{17}
$$

Equations (13)–(16) bound the first-ratio remainder and each required fixed coordinate derivative by

$$
C\left(aN+N^2+\frac{N^3}{a}+\frac{N^4}{a^2}\right).
\tag{18}
$$

Because $N/a\to0$, this is $O(aN)$. Thus

$$
R_q=a^2\ell_q+O(aN),\qquad
\partial^\kappa(R_q-a^2\ell_q)=O_\kappa(aN).
\tag{19}
$$

The exact commutator identity is

$$
S_q=\frac{[\widetilde{\mathscr L},R_q]\phi}{\phi}.
\tag{20}
$$

The multiplication terms commute. The first-order term contributes

$$
aD_qR_q=a^3D_q\ell_q+O(a^2N).
\tag{21}
$$

For a term $a^{2-j}B_j$ with $j=2,3,4$, at least one derivative in its commutator falls on $R_q$. Equation (19) bounds every required derivative of $R_q$ by $O(a^2)$; at most $j-1$ derivatives remain on $\phi$. Its contribution is therefore at most

$$
O(a^{4-j}N^{j-1})
=O\left(a^2N(N/a)^{j-2}\right)
=O(a^2N).
\tag{22}
$$

This proves the uniform estimate

$$
S_q=a^3D_q\ell_q+O(a^2N).
\tag{23}
$$

The argument is algebraic and does not assume that $S_q$ is positive. It also shows $R_q=O(a^2)$ and $\mathscr L^2F_{n,u}/F_{n,u}=O(a^4)$ on these neighborhoods.

## Complete vacuum normalization and variance

Define the exact quantities

$$
V_{i,m}=\mathcal V(\mathscr L^mK_i),\quad
W_i=-V_{i,0},\quad
R_i^{\rm v}=\frac{V_{i,1}}{V_{i,0}},\quad
S_i^{\rm v}=\frac{V_{i,2}}{V_{i,0}}-(R_i^{\rm v})^2.
\tag{24}
$$

Put

$$
H_i=\cosh u_i,\qquad b_i=4\pi aH_i,\qquad
D(u)=(1-e^{-2\pi e^{-u}})(1-e^{-2\pi e^u}).
\tag{25}
$$

The polynomial amplitude at the base vacuum row is $-L_{n_i}(-b_i)<0$. The other null rows change its argument by $4\pi e^{-u_i}$, $4\pi e^{u_i}$, or their sum. From the root product, each corresponding polynomial-amplitude ratio is

$$
\exp O(n_i/a)=1+O(n_i/a).
\tag{26}
$$

Their Gaussian ratios are respectively $e^{-2\pi e^{-u_i}}$, $e^{-2\pi e^{u_i}}$, and their product. Factoring the base row, the full vacuum mass is therefore

$$
W_i=e^{2\pi aH_i}L_{n_i}(-b_i)
[D(u_i)+O(n_i/a)]>0.
\tag{27}
$$

Reciprocal branches have exactly equal complete vacuum actions, including all iterates: coordinate exchange commutes with $\mathscr L$ and swaps the two middle null rows. Thus (27) has no symmetrization factor $1/2$.

Equation (10) gives the equivalent leading-monomial normalization

$$
W_i=
\frac{b_i^{n_i}}{n_i!}e^{2\pi aH_i}
[D(u_i)+O(N^2/a)]>0.
\tag{28}
$$

The error here is $O(N^2/a)$, not the fixed-degree $O(a^{-1})$. Positivity follows because $D(u_i)$ has a positive compact lower bound and $N^2/a\to0$.

In scaled coordinates the four vacuum locations are

$$
(-1,-1),\quad(-1+2/a,-1),\quad
(-1,-1+2/a),\quad(-1+2/a,-1+2/a).
\tag{29}
$$

The normalized signed branch contributions have bounded total variation by (26)–(27). The first ratios at any two such rows differ by $O(a+N)=O(a)$: their scaled separation is $O(a^{-1})$, and (19) bounds the derivative by $O(a^2+aN)$.

At the base point,

$$
\ell_q(-1,-1)=\lambda(u):=1+\cosh(2u),\qquad
(D_q\ell_q)(-1,-1)=\frac{4\cosh^3u}{\pi}.
\tag{30}
$$

Thus each null row has intrinsic variance $4a^3H_i^3/\pi+O(a^2N)$ by (23). For signed weights $\theta_\rho$ with sum one, the exact variance identity is

$$
S_i^{\rm v}
=\sum_\rho\theta_\rho S_\rho
+\sum_\rho\theta_\rho(R_\rho-R_i^{\rm v})^2.
\tag{31}
$$

The second term is $O(a^2)$, since the weights have bounded total variation and the first-ratio spread is $O(a)$. Consequently

$$
R_i^{\rm v}=a^2\lambda(u_i)+O(aN),\qquad
S_i^{\rm v}=\frac{4H_i^3}{\pi}a^3+O(a^2N).
\tag{32}
$$

No positive-measure interpretation of the signed null weights is used.

## Local normalization and polynomial ratio

Set

$$
H=\cosh U,\quad S=\sinh U,\quad
C=\cosh(2U),\quad T=\sinh(2U),
\tag{33}
$$

and write the primary coordinates as

$$
E=aC+\sqrt aX,\qquad J=aT+\sqrt aY.
\tag{34}
$$

For $U>0$, also set

$$
Z=HY-SX,\qquad W=HX-SY,
\qquad X=HW+SZ,\quad Y=SW+HZ.
\tag{35}
$$

The coordinate $W$ is distinct from the mass $W_i$. Use the exact positive common amplitude

$$
A_a(E,J)=
\begin{cases}
\displaystyle\frac{e^{-4\pi aH-2\pi\sqrt aW}}{2D(U)},&U>0,\\[6pt]
\displaystyle\frac{e^{-4\pi a-2\pi\sqrt aX}}{D(0)},&U=0.
\end{cases}
\tag{36}
$$

At every actual label define the exact normalized rows

$$
\begin{aligned}
f_{i,a}&=\frac{K_i}{W_iA_a},\\
g_{i,a}&=\frac{\mathscr LK_i-R_i^{\rm v}K_i}
{a^{3/2}W_iA_a},\\
h_{i,a}&=\frac{\mathscr L^2K_i-2R_i^{\rm v}\mathscr LK_i
+(R_i^{\rm v})^2K_i}{a^3W_iA_a}.
\end{aligned}
\tag{37}
$$

For the primary branch that survives at $U>0$, and for both branches at $U=0$, let $z_{i,\sigma}=2t_{i,\sigma}>0$ be the Laguerre argument. Uniformly on compact $(X,Y)$ sets,

$$
\frac{z_{i,\sigma}}{b_i}=1+O(a^{-1/2}).
\tag{38}
$$

For odd $n_i$, both $-L_{n_i}(z_{i,\sigma})$ and $L_{n_i}(-b_i)$ are positive. Their exact root-product ratio satisfies

$$
\begin{aligned}
\log\frac{-L_{n_i}(z_{i,\sigma})}{L_{n_i}(-b_i)}
&=n_i\log(z_{i,\sigma}/b_i)\\
&\quad+\sum_j\left[
\log(1-\rho_j/z_{i,\sigma})-\log(1+\rho_j/b_i)
\right]\\
&=O\left(\frac N{\sqrt a}+\frac{N^2}{a}\right).
\end{aligned}
\tag{39}
$$

Define

$$
\varepsilon_a=\frac N{\sqrt a}+\frac{N^2}{a}\longrightarrow0.
\tag{40}
$$

The polynomial-amplitude ratio is $1+O(\varepsilon_a)$. This is the only leading-amplitude comparison needed. In particular, factors such as $a^{n_i}$ and $n_i!$ cancel within each packet, and do not leave an uncontrolled coefficient or an $n_i\log a$ term.

## Positive-rapidity branch and row

Suppose $U>0$. The reciprocal-to-dominant Gaussian ratio is

$$
\exp[-4\pi J\sinh u_i]
=\exp[-8\pi aHS^2+O(\sqrt a)].
\tag{41}
$$

The two positive Laguerre arguments are both fixed positive multiples of $a$ on the compact coordinate set, with a bounded ratio. Equation (10) bounds their polynomial ratio by

$$
\exp[O(N)+O(N^2/a)].
\tag{42}
$$

Hence the reciprocal branch weight is $O(e^{-\kappa a})$ for some $\kappa>0$, after increasing $a_0$. This remains true for the required iterates: the local estimates give normalized first and second iterates $O(a^2)$ and $O(a^4)$, independent of the growing degree. Thus the exponential is not compared against an unspecified growing polynomial degree.

The exponent identity is

$$
\begin{aligned}
&E\cosh u_i-J\sinh u_i+a\cosh u_i\\
&\qquad=2aH+\sqrt aW+Hv_i^2-v_iZ+O(a^{-1/2}).
\end{aligned}
\tag{43}
$$

Combining (27), (36), (39), and (41)–(43) gives

$$
f_{i,a}=f_i+O(\varepsilon_a),\qquad
f_i=e^{2\pi v_iZ-2\pi Hv_i^2}.
\tag{44}
$$

The primary factor $1/2$ is retained in (36), while the complete vacuum has none.

For $e=E/a$ and $j=J/a$ the symbol is

$$
\ell_u(e,j)=e^2-j^2+(1-\cosh2u)e+\sinh2u\,j+1.
\tag{45}
$$

At $(e,j,u)=(C,T,U)$, its value is $\lambda(U)$, its $e$ and $j$ derivatives are $2H^2$ and $-2HS$, and its $u$ derivative is zero. Since $\lambda'(U)=2T$, the Taylor expansion and (19), (32) give

$$
\frac{R_i-R_i^{\rm v}}{a^{3/2}}
=2H(W-2Sv_i)+O(N/\sqrt a),
\qquad R_i=\frac{\mathscr LK_i}{K_i}.
\tag{46}
$$

At the canonical point $(p,s,q)=(e^{2U},e^{-2U},e^{-U})$, the vector field $D_q$ vanishes. The compact displacements and the rapidity shift are $O(a^{-1/2})$, so (23) gives $S_{\rm dom}=O(a^{5/2}+a^2N)$. The reciprocal branch contributes at most $O(a^4e^{-\kappa a})$ to the symmetrized variance, including its first-ratio spread. Thus, with $S_i=\mathscr L^2K_i/K_i-R_i^2$,

$$
\frac{S_i}{a^3}
=O\left(a^{-1/2}+\frac Na+ae^{-\kappa a}\right)=o(1).
\tag{47}
$$

The exact centered identity

$$
h_{i,a}=f_{i,a}\left[
\left(\frac{R_i-R_i^{\rm v}}{a^{3/2}}\right)^2+\frac{S_i}{a^3}
\right]
\tag{48}
$$

then proves the uniform compact limits

$$
\begin{aligned}
g_{i,a}&=g_i+O(\varepsilon_a),&
g_i&=2H(W-2Sv_i)f_i,\\
h_{i,a}&=h_i+O(\varepsilon_a),&
h_i&=4H^2(W-2Sv_i)^2f_i.
\end{aligned}
\tag{49}
$$

## Zero-rapidity mixture and row

Let $U=0$. Then $E=a+\sqrt aX$, $J=\sqrt aY$, and $u_i=v_i/\sqrt a$. Both reciprocal branches survive. Their exponent expansions are

$$
E\cosh u_i\mp J\sinh u_i+a\cosh u_i
=2a+\sqrt aX+v_i^2\mp v_iY+O(a^{-1/2}).
\tag{50}
$$

Equation (39) applies to both. The symmetrized sum therefore gives

$$
f_{i,a}=f_i+O(\varepsilon_a),\qquad
f_i=e^{-2\pi v_i^2}\cosh(2\pi v_iY).
\tag{51}
$$

The normalization in (36) has no factor $1/2$, since both branches together produce the hyperbolic cosine.

Expanding (45) at $(e,j,u)=(1,0,0)$ gives the same centered first limit for either branch:

$$
\frac{R_{\sigma}-R_i^{\rm v}}{a^{3/2}}
=2X+O(N/\sqrt a).
\tag{52}
$$

Each branch has intrinsic variance $O(a^{5/2}+a^2N)$ by (23), because $D_q$ vanishes at $(p,s,q)=(1,1,1)$. To control the mixture, note that the two symbols differ by

$$
\ell_{u_i}(e,j)-\ell_{-u_i}(e,j)
=2\sinh(2u_i)j=O(a^{-1}).
\tag{53}
$$

Their actual first-ratio spread is therefore $O(aN)$ by (19). The two branch kernels are positive eventually, since their arguments are beyond all positive roots. For their positive normalized weights $\theta_\sigma$, the exact mixture formula is

$$
S_i=\sum_\sigma\theta_\sigma S_\sigma
+\sum_\sigma\theta_\sigma(R_\sigma-R_i)^2.
\tag{54}
$$

It follows that

$$
\frac{S_i}{a^3}
=O\left(a^{-1/2}+\frac Na+\frac{N^2}{a}\right)=o(1).
\tag{55}
$$

The term $N^2/a$ must be retained here. Combining (48), (51), (52), and (55) gives

$$
\begin{aligned}
g_{i,a}&=g_i+O(\varepsilon_a),&g_i&=2Xf_i,\\
h_{i,a}&=h_i+O(\varepsilon_a),&h_i&=4X^2f_i.
\end{aligned}
\tag{56}
$$

Thus both rapidity cases retain precisely the limiting rows of the fixed-seed comparison.

## Limiting positive comparison

For $U>0$, choose independent centered Gaussians $Z,\xi$ with

$$
\operatorname{Var}Z=\frac H\pi,\qquad
\operatorname{Var}\xi=\tau^2,\qquad
0<\tau^2<\frac1{\pi H},
\qquad W=\frac SHZ+\xi.
\tag{57}
$$

Let $\mu$ denote their induced measure on $(Z,W)$. It has positive density everywhere. Multiplying by $f_i$ is a normalized exponential tilt. Under the tilted measure,

$$
\mathbb E_iZ=2Hv_i,\qquad
\mathbb E_iW=2Sv_i,\qquad
\operatorname{Var}_iW=\frac{S^2}{\pi H}+\tau^2.
\tag{58}
$$

Consequently

$$
\int f_i\,d\mu=1,\qquad
\int g_i\,d\mu=0,\qquad
\int h_i\,d\mu=m=\frac{4HS^2}{\pi}+4H^2\tau^2.
\tag{59}
$$

The limiting full-vacuum variance is

$$
B=\frac{4H^3}{\pi},\qquad
B-m=4H^2\left(\frac1{\pi H}-\tau^2\right)>0.
\tag{60}
$$

For $U=0$, take independent centered Gaussians with $\operatorname{Var}Y=1/\pi$ and $\operatorname{Var}X=\tau^2$, where $0<\tau^2<1/\pi$. The functions (51), (56) satisfy

$$
\int f_i\,d\mu=1,\qquad
\int g_i\,d\mu=0,\qquad
\int h_i\,d\mu=4\tau^2<\frac4\pi=B.
\tag{61}
$$

All these functions are absolutely integrable. The measure, its strict second margin, and the finite support constructed next depend only on the fixed offsets, central rapidity, and chosen variance; they do not depend on the growing degrees.

## Finite positive reserve

Set

$$
F=(f_1,\ldots,f_r,g_1,\ldots,g_r),\qquad
b=(1,\ldots,1,0,\ldots,0).
\tag{62}
$$

These $2r$ functions are independent. At $U>0$, a linear relation first gives, by comparing coefficients of $W$, a relation among exponentials $e^{2\pi v_iZ}$. Their distinct exponents give an invertible Vandermonde matrix. The coefficients of the $g_i$ vanish, and then those of the $f_i$ vanish. At $U=0$, compare coefficients of $X$ and use the independence of $\cosh(2\pi v_iY)$; their even derivatives at zero give a Vandermonde matrix in the distinct $v_i^2$, including $v_i=0$.

The following construction is the [positive finite moment lemma](coalescent-comparison-route.md#positive-finite-moment-lemma), recalled here to specify exactly what survives under growing degrees.

Choose $2r$ reserve nodes $q_j$ with independent $F(q_j)$ columns, and small disjoint neighborhoods $B_j$ such that

$$
M=\left[\int_{B_j}F\,d\mu\right]_{j=1}^{2r}
\tag{63}
$$

is invertible. Continuity and positive Gaussian density permit this. For a compact set $K_R$ containing these neighborhoods define

$$
\begin{aligned}
c&=M^{-1}\left[
\int_{K_R^c}F\,d\mu-\epsilon\sum_{j=1}^{2r}F(q_j)
\right],\\
\rho&=\mathbf1_{K_R}\mu+
\sum_{j=1}^{2r}c_j\mathbf1_{B_j}\mu.
\end{aligned}
\tag{64}
$$

Choose a fixed $\epsilon>0$ small enough, then $R$ large enough. Absolute integrability makes $\|c\|_\infty<1/2$, so $\rho\geq0$. The measure

$$
\rho+\epsilon\sum_{j=1}^{2r}\delta_{q_j}
\tag{65}
$$

matches $F$ exactly. Its $h_i$ moments differ from the Gaussian moments by the tail, the bounded-neighborhood corrections, and the small reserve contributions. These can be made smaller than half the fixed margin in (60) or (61).

Apply compact finite-dimensional convexity to $\rho$ for the $3r$ functions $(F,h_1,\ldots,h_r)$. Its normalized moment vector lies in the convex hull of their compact image. Eliminating affine dependencies gives a representation by at most $3r+1$ positive atoms. Preserve the explicit $2r$ reserve atoms separately. We obtain at most $5r+1$ nodes with positive weights $w_\ell$ such that

$$
\sum_\ell w_\ell F(q_\ell)=b,\qquad
\sum_\ell w_\ell h_i(q_\ell)<B,
\tag{66}
$$

with a fixed positive slack and an invertible reserve block whose weights are at least $\epsilon$. If atoms coincide, they may be retained as labeled contributions or combined. No separate probability normalization is required.

## Integer spin and exact finite-$a$ correction

Convert the finite nodes to fixed $(X_\ell,Y_\ell)$ by (35) when needed. Choose actual labels

$$
E_\ell(a)=aC+\sqrt aX_\ell,\qquad
J_\ell(a)=\operatorname{round}(aT+\sqrt aY_\ell).
\tag{67}
$$

Their actual scaled coordinate is $Y_{\ell,a}=Y_\ell+O(a^{-1/2})$. Evaluate the amplitude (36) and all exact rows (37) at the actual label. At $U>0$, using the unrounded amplitude instead would leave the factor

$$
\exp[2\pi S(J_\ell-aT-\sqrt aY_\ell)],
\tag{68}
$$

which need not tend to one. Actual-label evaluation removes this factor before the normalized comparison.

All nodes remain in a fixed compact scaled set. Equations (44), (49), (51), (56), and (32) imply

$$
\begin{aligned}
F_a(z_\ell(a))&=F(q_\ell)+O(\varepsilon_a),\\
h_{i,a}(z_\ell(a))&=h_i(q_\ell)+O(\varepsilon_a),\\
S_i^{\rm v}/a^3&=B+O(a^{-1/2}+N/a),
\end{aligned}
\tag{69}
$$

where $F_a=(f_{1,a},\ldots,f_{r,a},g_{1,a},\ldots,g_{r,a})$. The rounding displacement contributes $O(a^{-1/2})$, which is included in $O(\varepsilon_a)$.

Let $M_a$ contain the actual $F_a$ columns at the reserve nodes. It converges to an invertible matrix, so $M_a^{-1}$ is bounded for large $a$. Keep every other weight fixed and correct the reserve weights by

$$
\Delta w=M_a^{-1}\left[
b-\sum_\ell w_\ell F_a(z_\ell(a))
\right].
\tag{70}
$$

The correction is $O(\varepsilon_a)=o(1)$. It need not be $O(a^{-1/2})$. Since the reserve weights were at least the fixed $\epsilon>0$, every corrected weight remains positive. Both moment equalities are now exact:

$$
\sum_\ell w_{\ell,a}f_{i,a}(z_\ell)=1,\qquad
\sum_\ell w_{\ell,a}g_{i,a}(z_\ell)=0.
\tag{71}
$$

The finite second moments change by $o(1)$. Their fixed strict margin and (69) give

$$
\sum_\ell w_{\ell,a}h_{i,a}(z_\ell)
<\frac{S_i^{\rm v}}{a^3}.
\tag{72}
$$

Thus convergence alone is sufficient for exact matching and strict second comparison.

The physical labels satisfy

$$
E_\ell-|J_\ell|\geq ae^{-2U}-O(\sqrt a)>0,\qquad
\Delta_\ell=a+E_\ell\geq2a-O(\sqrt a).
\tag{73}
$$

They have integer spins and obey (8) for every $g\leq(2-\delta)a$ once $a$ is sufficiently large. Their branch arguments are positive multiples of $a$, while the largest roots are $O(N)=o(\sqrt a)$, so every comparison primary kernel is positive. The mass $W_i$, amplitude $A_a$, and corrected weights are also positive.

## Coefficient isolation and exact cancellation

If (8) holds, every quadratic leading coefficient satisfies $\gamma_i\geq0$. To see this, first fix $a$; every seed degree and coefficient is then finite, and all magnitudes are distinct.

For $u_i>0$, take the allowed integer-spin ray

$$
J=j\to\infty,\qquad E=j\coth u_i.
\tag{74}
$$

The dominant exponent for magnitude $u_k$ is

$$
2\pi(E\cosh u_k-J\sinh u_k)
=\frac{2\pi j}{\sinh u_i}\cosh(u_k-u_i),
\tag{75}
$$

uniquely minimized at $k=i$. The reciprocal branch uses $\cosh(u_k+u_i)$. Exponential isolation dominates all polynomial degrees and coefficient magnitudes at this fixed $a$, even though those quantities vary without bound along the large-$a$ sequence.

Within the isolated packet, the leading term of $\mathscr L^2K_i$ is the positive odd-seed leading term multiplied by $(E^2-J^2)^2$. In (4), differentiating the Gaussian gives the same highest-degree $x^2y^2$ factor as multiplication; terms differentiating its polynomial amplitude have lower ray degree. Thus a negative nonzero $\gamma_i$ violates (8). A packet with $u_i=0$ is instead isolated by $J=0$, $E\to\infty$, because every other magnitude has $\cosh u_k>1$. This proves the required sign without a uniform degree bound in the ray limit.

Set

$$
\nu_\ell=\frac{w_{\ell,a}}{A_a(z_\ell)}>0.
\tag{76}
$$

The exact definitions (37) and matches (71)–(72) give

$$
\begin{aligned}
\sum_\ell\nu_\ell K_i(z_\ell)&=W_i=-V_{i,0},\\
\sum_\ell\nu_\ell\mathscr LK_i(z_\ell)&=W_iR_i^{\rm v}=-V_{i,1},\\
\sum_\ell\nu_\ell\mathscr L^2K_i(z_\ell)
&<W_i[(R_i^{\rm v})^2+S_i^{\rm v}]=-V_{i,2}.
\end{aligned}
\tag{77}
$$

The real weights are coefficients of primary sign tests, not spectral multiplicities. Since $\gamma_i\geq0$, summing (77) with the coefficients of (6) yields

$$
0\leq\sum_\ell\nu_\ell\mathcal K(z_\ell)
\leq-\mathcal V(\mathcal K).
\tag{78}
$$

The second inequality is strict if some $\gamma_i>0$. If they all vanish, it is an equality and still excludes (7). All $\alpha_i,\beta_i$ terms cancel exactly, so no asymptotic error is multiplied by an uncontrolled signed coefficient. This proves the theorem.

## Scope and verification

The result covers only (2): fixed finite packet count, fixed central rapidity, distinct fixed offsets, and one positive odd seed of degree $o(\sqrt a)$ at each magnitude. It treats arbitrary real quadratic coefficients and the complete integer-spin sign domain. It does not cover other degree scales, changing offsets, growing packet count, several independently signed seeds at one magnitude, or higher iteration polynomials.

For each fixed $0<\epsilon<1/12$, the target $(1/12+\epsilon)c$ has ratio to $a$ tending to $1+12\epsilon<2$, so the theorem excludes this family as a witness for that target at sufficiently large central charge. This is a restriction on a functional family; it neither establishes the Conjecture C upper bound for the full torus spectrum class nor supplies a counterexample.

Before this note was written, an independent bounded review accepted the full-null error, the zero-rapidity mixture estimate, and fixed-$a$ coefficient localization. The logarithmic-derivative and commutator estimates are explicitly derived above rather than inferred from fixed-degree polynomial bounds. The fixed-seed proof remains unchanged; its fixed-degree error bounds are not reused unchanged for growing degrees.

An independent complete-artifact review accepted this proof on 12 September 2026 without a requested correction. It checked the root-product and logarithmic-derivative bounds, commutator powers, complete null weights, both rapidity limits, growing-degree branch dominance, actual-rounded normalization, finite reserve correction, and arbitrary-coefficient cancellation. A separate operator audit agreed with the derivative and commutator estimates. The accepted scope is exactly the theorem above. All 78 equation tags, display-block separation, and Markdown bullet style were checked. This artifact is frozen after that review.
