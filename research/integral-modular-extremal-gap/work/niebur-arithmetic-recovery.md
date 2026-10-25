# Niebur recovery of the continued arithmetic constant

This note gives a finite, rigorously checkable recovery of

$$
b_n=\mathcal Z_{n,1}(1/2)+\mathcal Z_{n,-1}(1/2).
$$

The acceleration replaces the slow geometric forcing sum in [the Neumann recovery note](full-kernel-neumann-recovery.md) by explicit Bessel seeds. A sum over Bessel order then recovers the canonical constant, with a factorial tail bound. The implementation is [niebur-arithmetic-recovery.py](niebur-arithmetic-recovery.py). It computes arithmetic data only; it does not evaluate the actual physical inverse or its boundary vector.

## Niebur normalization

For an integer $n\ge1$ and $s=k+1/2$, use

$$
F_{n,k}(\tau)=\sum_{\gamma\in\Gamma_\infty\backslash\Gamma}
\sqrt{y_\gamma}\,I_k(2\pi n y_\gamma)e^{2\pi i n x_\gamma}.
\tag{NR1}
$$

For $k\ge1$ this is an absolutely convergent Poincaré series. Its eigenvalue under $-y^2\Delta_{\rm Euc}$ is $1/4-k^2$. The Fourier expansion and its normalization are those of [Cogdell–Jorgenson–Smajlović, §3.1.1, equations (15)–(16)](https://people.math.osu.edu/cogdell.1/CJS3-www.pdf). For a positive output index $j$, define

$$
\begin{aligned}
A_{k,j;n}^{+}&=\sum_{c\ge1}\frac{S(j,n;c)}c
J_{2k}\!\left(\frac{4\pi\sqrt{jn}}c\right),\\
A_{k,j;n}^{-}&=\sum_{c\ge1}\frac{S(j,-n;c)}c
I_{2k}\!\left(\frac{4\pi\sqrt{jn}}c\right),\\
a_{k,j;n}^{\rm e}&=A_{k,j;n}^{+}+A_{k,j;n}^{-},
\qquad
a_{k,j;n}^{\rm o}=A_{k,j;n}^{+}-A_{k,j;n}^{-}.
\end{aligned}
\tag{NR2}
$$

Consequently the even and odd parts of (NR1) have nonzero induced terms

$$
H_{n,k}^{\rm e}=2\sqrt y\sum_{j\ge1}a_{k,j;n}^{\rm e}K_k(2\pi jy)\cos(2\pi jx),
\qquad
H_{n,k}^{\rm o}=2\sqrt y\sum_{j\ge1}a_{k,j;n}^{\rm o}K_k(2\pi jy)\sin(2\pi jx).
\tag{NR3}
$$

The known terms are

$$
G_{n,k}^{\rm e}=\sqrt y I_k(2\pi ny)\cos(2\pi nx)+c_{n,k}y^{1/2-k},
\qquad
G_{n,k}^{\rm o}=\sqrt y I_k(2\pi ny)\sin(2\pi nx),
\tag{NR4}
$$

where

$$
c_{n,0}=2d(n),\qquad
c_{n,k}=\frac{\pi^{k+1/2}n^k\sigma_{-2k}(n)}{k\Gamma(k+1/2)\zeta(2k+1)}
\quad(k\ge1).
\tag{NR5}
$$

Here the scalar term belongs only to the even part. Both $G$ and $H$ in this Niebur decomposition satisfy the stated homogeneous differential equation; this differs from the physical-exponential decomposition in the earlier note.

## Canonical continuation at order zero

The $k=0$ term is identified with the accepted continuation in [Appendix A](../input/paper/appendices/A-canonical-completion.tex), not with an unregularized sum $\sum S/c$. Indeed, for $s=1/2+\varepsilon$ and fixed $x=4\pi\sqrt{jn}$,

$$
J_{2\varepsilon}(x/c)
=\frac{(x/2)^{2\varepsilon}}{\Gamma(1+2\varepsilon)}c^{-2\varepsilon}
+O(c^{-2-2\varepsilon}),
$$

and the same leading term holds for $I_{2\varepsilon}$. After multiplication by $S/c$, the remainder is absolutely summable near $\varepsilon=0$. The leading piece is the same analytic factor times the canonical $\mathcal Z_{j,\pm n}(1/2+\varepsilon)$. Its regular limit therefore gives

$$
\begin{aligned}
A_{0,j;n}^{+}&=\mathcal Z_{j,n}(1/2)
+\sum_{c\ge1}\frac{S(j,n;c)}c\,[J_0(x/c)-1],\\
A_{0,j;n}^{-}&=\mathcal Z_{j,-n}(1/2)
+\sum_{c\ge1}\frac{S(j,-n;c)}c\,[I_0(x/c)-1].
\end{aligned}
\tag{NR6}
$$

The sums in (NR6) converge absolutely. The scalar coefficient is likewise obtained from

$$
\frac{2\pi^s n^{s-1/2}}{(2s-1)\Gamma(s)}
\frac{\sigma_{1-2s}(n)}{\zeta(2s)}y^{1-s},
$$

whose limit is $2d(n)\sqrt y$. The vanishing of $1/\zeta(2s)$ cancels $2s-1$; no extra scalar logarithm is introduced. The coercivity from the preceding note excludes an additional cusp eigenfunction at eigenvalue $1/4$ with these data.

## Bessel-order identity

The integer-order generating functions, evaluated at $1$ for $J$ and at $i$ for $I$, give

$$
1=J_0(x)+2\sum_{k\ge1}J_{2k}(x),
\qquad
1=I_0(x)+2\sum_{k\ge1}(-1)^k I_{2k}(x).
\tag{NR7}
$$

Combining (NR6) and (NR7), and using symmetry $\mathcal Z_{1,n}=\mathcal Z_{n,1}$, gives

$$
\boxed{
b_n=a_{0,1;n}^{\rm e}
+2\sum_{k\ge1}
\begin{cases}
a_{k,1;n}^{\rm e},&k\text{ even},\\
a_{k,1;n}^{\rm o},&k\text{ odd}.
\end{cases}}
\tag{NR8}
$$

Every term is the first output harmonic. Thus recovering $b_4$ does not require dividing a fourth harmonic by $K_0(8\pi)$.

The remaining order tail is explicit. Put $x=4\pi\sqrt n$ and $\nu=2(K+1)$. The trivial bound $|S(j,n;c)|\le c$, together with $|J_{2k}(t)|\le I_{2k}(t)$ and $I_{2k}(x/c)\le c^{-2k}I_{2k}(x)$, gives

$$
|\text{tail after order }K|
\le4\sum_{k>K}\zeta(2k)I_{2k}(x).
$$

Termwise comparison of the positive $I$ series gives $I_{\nu+2}(x)/I_\nu(x)\le x^2/[4(\nu+1)(\nu+2)]$. If $r=x^2/[4(\nu+1)(\nu+2)]<1$, then

$$
|\text{tail after order }K|
\le\frac{4\zeta(\nu)I_\nu(x)}{1-r}.
\tag{NR9}
$$

This also justifies the sum interchange underlying (NR8). Individual terms in (NR8) can be large and cancel; arbitrary precision is therefore needed.

## Boundary certificate

Use the full fundamental domain and unit arc of the preceding note. For even $k$, modularity and parity imply $D(G^{\rm e}+H^{\rm e})=0$ on the arc, with $D=x\partial_x+y\partial_y$. For odd $k$, they imply $G^{\rm o}+H^{\rm o}=0$ there. A finite candidate in the basis (NR3) satisfies the differential equation and cusp decay exactly.

For the even $k=0$ candidate, the earlier coercivity and arc trace estimate imply

$$
|a_{0,1;n}^{\rm e}-\widehat a_{0,1;n}^{\rm e}|
\le\frac{\sqrt{8/\sqrt3}\sqrt{\pi/3}}{\alpha K_0(2\pi)}\,\epsilon_0,
\qquad \alpha=(2\sqrt3-1)/3,
\tag{NR10}
$$

where $\epsilon_0$ encloses the supremum of the radial-derivative residual. For even $k\ge2$, the quadratic form is $E+(k^2-1/4)N\ge E$, so (NR10) holds with $\alpha$ replaced by $1$ and $K_0$ by $K_k$.

For odd $k\ge1$, the error solves

$$
\left[-\Delta_{\rm Euc}+(k^2-1/4)y^{-2}\right]e=0.
$$

It vanishes on the vertical sides and at the cusp. The maximum principle bounds its supremum by the arc Dirichlet residual $\epsilon_k$. Integration against $\sin(2\pi x)$ at $y=1$ therefore gives

$$
|a_{k,1;n}^{\rm o}-\widehat a_{k,1;n}^{\rm o}|
\le\frac{2\epsilon_k}{\pi K_k(2\pi)}.
\tag{NR11}
$$

The implementation sums the coefficient errors with weights $1,2,2,\ldots$ and adds (NR9). The linear solve only proposes coefficients; their exact dyadic midpoints define the candidate, and (NR10)–(NR11) provide the certificate independently of that solve.

## Arc residual enclosure

Direct interval evaluation over sizeable arc intervals loses the cancellation between the growing $I$ seed and the finite $K$ candidate. Instead, set $x=(1+t)/4$ on the half arc and interpolate the exact residual at $Q$ Chebyshev roots. Arb evaluates the samples and the discrete cosine transform. If $c_\ell$ are the resulting interval Chebyshev coefficients, the interpolating polynomial has supremum at most $\sum_\ell |c_\ell|$.

The residual is analytic on the Bernstein ellipse of parameter $\rho=2$. On this ellipse,

$$
|\operatorname{Re}x|\le9/16,\quad
|\operatorname{Im}x|\le3/16,\quad
|x|\le\sqrt{90}/16,
\quad
\operatorname{Re}y\ge\sqrt{175}/16,
\quad |y|\le\sqrt{346}/16,
$$

with $y=\sqrt{1-x^2}$. The principal $y$ and $\sqrt y$ branches are analytic there. The script obtains an explicit finite upper bound $M_2$ from

$$
|I_k(z)|\le I_k(|z|),\qquad
|K_k(z)|\le K_k(\operatorname{Re}z),\qquad
|\sin z|,|\cos z|\le e^{|\operatorname{Im}z|},
$$

and the adjacent-order formulas for the derivatives. Negative scalar powers use the lower bound on $|y|$. Chebyshev coefficient decay and interpolation aliasing give

$$
\|r\|_\infty
\le\sum_{\ell=0}^{Q-1}|c_\ell|+4M_2\,2^{-(Q-1)}.
\tag{NR12}
$$

All special-function evaluations, finite sums, and error factors in the certificate use Arb ball arithmetic. In particular, the certificate includes recurrence loss, sampled residual error, and the analytic interpolation tail.

## Numerical status

The first focused run, using 24 trial modes, orders through 20, 80 certification samples, and 120 decimal digits, produced

$$
7.2985989489727687982808007
<b_1<
7.2985989489727780488887261.
\tag{NR13}
$$

Its total analytic error bound is below $4.626\times10^{-15}$, including a Bessel-order tail below $2.409\times10^{-17}$. The complete record is [niebur-arithmetic-recovery-n1.json](niebur-arithmetic-recovery-n1.json). The corresponding combined arithmetic entry is certified by

$$
14.5971978979455375
<\left(Q_{1,1}+Q_{1,-1}\right)_{\rm arithmetic}=2b_1
<14.5971978979455561.
\tag{NR14}
$$

The producer defaults have been restored to the exact successful candidate path: 24-node square collocation, the approximate Arb solve, and exact midpoint candidate coefficients. The default parameters are input $1$, 24 modes, orders through 20, 80 certification samples, and 120 digits. The original successful run used `python-flint 0.9.0` and took approximately 49 seconds. The successful arithmetic path was restored from that run; the old certificate was not rerun. Added configuration switches and an invalid-scale guard do not alter its computations. A fresh reproduction can be run with

```sh
uv run --with python-flint research/integral-modular-extremal-gap/work/niebur-arithmetic-recovery.py --output <certificate.json>
```

The attempted four-input configuration used 48 modes, orders through 30, 128 certification samples, and 120 digits. Square collocation, oversampled least squares, and exact-midpoint candidate systems all failed before producing any coefficient at this configuration. A subsequent focused probe identified the concrete cause: some intermediate-argument $K_0$ scale balls contain zero, although the mathematical values are positive. For example, at $z=2\pi\cdot25\cdot\sqrt3/2$ the library returned a ball contained in $[\pm5.31\times10^{-60}]$, and at index 32 the radius grew to $1.43\times10^{-43}$. Division by such a scale produces nonfinite matrix entries. The largest-argument probe was accurate, so checking only that endpoint had missed the problem. This is a special-function enclosure problem, not evidence of a singular boundary operator.

The 48-mode attempt is not a certified arithmetic block. No values for $b_2,b_3,b_4$ are asserted. Experimental candidate choices remain optional in the producer, and an unusable scale now causes an explicit failure. A possible next implementation change is to enclose positive-real $K_\nu$ values by evaluations at exact argument endpoints and monotonicity; that change has not been implemented or tested here.

For future completion, the positive-spin $\{1,2\}\times\{1,2\}$ combined arithmetic block is exactly

$$
\begin{pmatrix}
2b_1&2b_2\\
2b_2&2(b_4+b_1)
\end{pmatrix}.
\tag{NR15}
$$

Only its upper-left entry is numerically certified in this batch.

Subsequent use in the physical operator must retain the higher cosine kernel, the separate scalar threshold atom, and the scalar rank correction as described in the earlier recovery note.
