# Full kernel recovery in the even sector

The missing nonzero-spin arithmetic constants in the actual parity-even initializer admit a coercive boundary reconstruction with an explicit residual error bound. This gives a justified finite-block access mechanism without dropping those constants or assuming a numerical value for the unspecified constant in the arithmetic tail estimate. No arithmetic block, actual boundary vector, or mixed-sign certificate has yet been computed by this mechanism.

The source is the accepted continuation and Fourier calculation in [Appendix A](../input/paper/appendices/A-canonical-completion.tex), especially `eq:canonical-fourier-integral`, `eq:canonical-threshold-calculation`, `eq:canonical-bessel-transform`, and `eq:canonical-selberg-zeta`. The distinction between $Q$ and $R$ is fixed by [Section 3](../input/paper/sections/03-local-repair.tex), `eq:repair-R-kernel`.

## Exact decomposition

Write $Z_{j,J}=\mathcal Z_{j,J}(1/2)$ and, for $n\ge1$, set

$$
b_n=Z_{n,1}+Z_{n,-1}.
\tag{N1}
$$

Use the physical seeds $(\widehat E',J')=(1,\pm1)$, with their average completion

$$
P^+(\tau)=\frac{\mathcal P_{1,1}(\tau)+\mathcal P_{1,-1}(\tau)}2
=G(\tau)+H(\tau),
\qquad
H(\tau)=2\sqrt y\sum_{n\ge1}b_nK_0(2\pi ny)\cos(2\pi nx).
\tag{N2}
$$

Here $\tau=x+iy$. All the terms in $G$ are explicitly known from an absolutely convergent subtraction. For $m\ge1$, $d\in\mathbb Z$ with $(m,d)=1$, choose $\alpha d\equiv1\pmod m$ and define

$$
z=\tau+d/m,\qquad p=\frac{\sqrt y}{m|z|},\qquad
w=-\frac{2\pi i}{m^2z}.
$$

For $m=1$ the phase below is $1$. Then

$$
G(\tau)=\sqrt y\,e^{-2\pi y}\cos(2\pi x)+2\sqrt y
+\operatorname{Re}\sum_{m\ge1}\sum_{(m,d)=1}
p\,e^{2\pi i\alpha/m}\bigl(e^w-1\bigr).
\tag{N3}
$$

To obtain (N3), in the nonidentity coset sum write $t=x+d/m$. Its physical $(1,1)$ exponential is

$$
\exp\!\left[-\frac{2\pi(y+it)}{m^2(t^2+y^2)}\right]
=\exp\!\left[-\frac{2\pi i}{m^2(t+iy)}\right]=e^w.
$$

Subtract $1$ in this exponential, as in the appendix's zeroth-order Fourier split. The remaining zeroth-order scalar coefficient is exactly $2\sqrt y$, since $c_1=c_{-1}=2$. The nonzero zeroth-order coefficients give (N2): averaging the two seed columns first gives $b_n\sqrt yK_0$ in each signed Fourier mode, and combining the $n$ and $-n$ modes gives $2b_n\sqrt yK_0\cos$. Thus the factor $2$ in (N2) is fixed.

The subtraction in (N3), including its derivatives on a compact subset of the upper half-plane, is absolutely convergent. For example, $\operatorname{Re}w\le0$ and $|e^w-1|\le|w|$ give a summand bound $2\pi\sqrt y/(m^3|z|^2)$. Summing over $d$ leaves $O(m^{-2})$ uniformly on the unit arc. The derivative estimate below is also explicit.

Only $H$ solves the homogeneous equation

$$
-y^2(\partial_x^2+\partial_y^2)H=\tfrac14H.
\tag{N4}
$$

Neither $G$ nor $P^+$ is asserted to satisfy (N4). The arithmetic bound in Appendix A gives $b_n=O(\sqrt n)$, so the series for $H$ and its derivatives converge exponentially on the fundamental domain and have finite Dirichlet energy.

## Boundary forcing

Let

$$
\mathcal F=\{(x,y):|x|\le\tfrac12,\ y\ge h(x)\},\qquad
h(x)=\sqrt{1-x^2},\qquad
\mathcal A=\{(x,h(x)):|x|\le\tfrac12\}.
$$

On the unit arc $\mathcal A$, put $D=x\partial_x+y\partial_y$. The outward Euclidean normal derivative is $\partial_n=-D$. The function $P^+$ is even in $x$ and modular. Since inversion followed by $x\mapsto-x$ reflects the radius across the unit circle, these two symmetries give

$$
D(G+H)=0\quad\text{on }\mathcal A,
\qquad \partial_nH=f:=DG.
\tag{N5}
$$

Periodicity cancels the vertical-edge terms in Green's identity. The forcing in (N5) contains no unknown arithmetic coefficient. Its direct and threshold terms are

$$
f_{\rm direct}=\sqrt y\,e^{-2\pi y}
\left[(\tfrac12-2\pi y)\cos(2\pi x)-2\pi x\sin(2\pi x)\right],
\qquad f_{\rm threshold}=\sqrt y.
\tag{N6}
$$

For a summand of (N3), its radial derivative is

$$
D\!\left[p e^{2\pi i\alpha/m}(e^w-1)\right]
=p e^{2\pi i\alpha/m}
\left[
\left(\tfrac12-\operatorname{Re}\frac{\tau}{z}\right)(e^w-1)
-\frac{\tau}{z}\,w e^w
\right].
\tag{N7}
$$

The rank correction $R-Q=12g\otimes g$ is zero for the two input seeds used here, because $g_{\pm1}=0$. It therefore adds nothing to (N3) or (N6). When the recovered constants are inserted into the actual operator, the scalar rank term remains the separately known $12g\otimes g$; it must still be included there.

## Coercivity

Let $V$ be the finite-energy space on $\mathcal F$ with periodic vertical traces and zero horizontal average for every $y\ge1$. It may be restricted to even functions. Write

$$
E(u)=\int_{\mathcal F}|\nabla u|^2\,dx\,dy,
\qquad
N(u)=\int_{\mathcal F}|u|^2\,\frac{dx\,dy}{y^2},
\qquad \delta=1-\frac{\sqrt3}{2}.
$$

The restriction to $V$ is essential: this is not a coercivity statement for arbitrary automorphic functions. Both $H$ and every finite series of the form (N2) lie in $V$.

On the upper rectangle $y\ge1$, horizontal Poincaré gives

$$
N_{\rm upper}(u)\le\frac1{4\pi^2}E_{{\rm upper},x}(u).
$$

Let $T_1=\int_{-1/2}^{1/2}|u(x,1)|^2dx$. Vertical integration over $1\le y\le2$ gives

$$
T_1\le2\int_{[ -1/2,1/2]\times[1,2]}(|u|^2+|u_y|^2)\,dx\,dy
\le\frac{2}{4\pi^2}E_{[1,2],x}+2E_{[1,2],y}.
$$

On the lower strip $h(x)\le y\le1$, use

$$
|u(x,y)|^2\le2|u(x,1)|^2+2\delta\int_{h(x)}^1|u_y(x,t)|^2dt,
\qquad y^{-2}\le\tfrac43.
$$

Consequently

$$
N_{\rm lower}\le\frac{8\delta}{3}T_1+\frac{8\delta^2}{3}E_{{\rm lower},y}.
$$

Combining these bounds, and comparing the coefficients of the three energy terms, proves

$$
N(u)\le\frac{16\delta}{3}E(u),
\qquad
a(u,u):=E(u)-\tfrac14N(u)\ge\alpha E(u),
\qquad
\alpha=1-\frac{4\delta}{3}=\frac{2\sqrt3-1}{3}>0.
\tag{N8}
$$

In particular, a periodic, cusp-decaying eigenfunction at $1/4$ with homogeneous Neumann data on the arc is zero. No external numerical spectral-gap theorem is needed. The same estimate makes the weak problem $a(H,v)=\int_{\mathcal A}fv\,ds$ coercive on $V$. The accepted continuation supplies the solution (N2), so uniqueness identifies the reconstructed solution with that continuation.

## Residual certificate

The same vertical estimate, now evaluated at $y=h(x)$, and $ds=dx/h(x)\le2dx/\sqrt3$ imply

$$
\|u\|_{L^2(\mathcal A,ds)}^2
\le\frac4{\sqrt3}T_1+\frac{4\delta}{\sqrt3}E_{{\rm lower},y}
\le\frac8{\sqrt3}E(u).
\tag{N9}
$$

For any finite candidate

$$
H_N=2\sqrt y\sum_{n=1}^N\widehat b_n K_0(2\pi ny)\cos(2\pi nx),
\qquad
\rho=D(G+H_N)\big|_{\mathcal A},
$$

the error $e=H-H_N$ satisfies the homogeneous differential equation, is in $V$, and has outward normal derivative $\rho$. Green's identity, (N8), and (N9) therefore give

$$
\sqrt{E(e)}\le\frac{\sqrt{8/\sqrt3}}{\alpha}\,
\|\rho\|_{L^2(\mathcal A,ds)}.
\tag{N10}
$$

This is an a posteriori bound. It uses neither a guessed tail constant for $b_n$ nor a stable-inversion assumption for a finite moment system.

For any $Y\ge1$, the vertical trace estimate on $[Y,Y+1]$ gives $\|e(\cdot,Y)\|_{L^2_x}^2\le2E(e)$. Fourier orthogonality in (N2), including its factor $2$, yields

$$
|b_n-\widehat b_n|
\le
\frac{\sqrt{8/\sqrt3}}{\alpha\sqrt Y K_0(2\pi nY)}
\|\rho\|_{L^2(\mathcal A,ds)},
\tag{N11}
$$

where $\widehat b_n=0$ for $n>N$. The exponential coefficient-extraction factor in (N11) is a real conditioning cost and must be retained. It is not removed by coercivity. A least-squares fit of the known forcing by the arc derivatives of the finite $K_0$ basis is one possible candidate generator; its certificate is (N10)–(N11), not the fit alone. The accepted polynomial bound on $b_n$ ensures that truncations of the exact series have arc residual tending to zero, so the finite trial family can in principle achieve arbitrarily small residual.

## Forcing truncation

An explicit, although slow, modulus-tail bound follows directly from (N7). Set $a_0=\sqrt3/2$. On the unit arc, $|\tau|=1$, $|z|\ge a_0$, $\operatorname{Re}w\le0$, and

$$
\left|D[p(e^w-1)]\right|
\le\frac{2\pi\sqrt y}{m^3}
\left(\tfrac12+\frac2{a_0}\right)\frac1{(x+d/m)^2+y^2}.
$$

Bounding the primitive $d$ sum by the full integer sum and using

$$
\sum_{d\in\mathbb Z}\frac1{(x+d/m)^2+y^2}
\le\frac{\pi m}{y}\coth(\pi my)
$$

gives the uniform estimate

$$
\sup_{\mathcal A}|f-f_{m\le M}|
\le\frac{C_*}{M},
\qquad
C_*=
\frac{2\pi^2}{\sqrt{a_0}}
\left(\tfrac12+\frac2{a_0}\right)\coth(\pi a_0).
\tag{N12}
$$

For an integer $L\ge1$, also truncate $|d|\le mL$. If $|d|>mL$, then $|x+d/m|\ge |d|/(2m)$, and the derivative bound is at most $8\pi(1/2+2/a_0)/(m d^2)$. Summing both tails in $d$, then all $m$, proves

$$
\sup_{\mathcal A}|f-f_{M,L}|
\le\frac{C_*}{M}+\frac{C_\dagger}{L},
\qquad
C_\dagger=\frac{8\pi^3}{3}\left(\tfrac12+\frac2{a_0}\right).
\tag{N12a}
$$

Here $f_{M,L}$ contains the exact direct and threshold terms and the finite sum over $m\le M$, $|d|\le mL$, $(m,d)=1$. This contributes at most $\sqrt{\pi/3}(C_*/M+C_\dagger/L)$ to the residual norm, since the arc length is $\pi/3$. Thus the forcing evaluation has an explicit finite truncation certificate. These slow bounds, the $K_0$ extraction factor, and the desired precision of the subsequent physical inverse may make a direct implementation expensive; no efficiency claim is made.

## Operator normalization

For positive integers $j,J$, the signed Selberg identity at $s=1/2$ gives

$$
Z_{j,J}+Z_{j,-J}
=\sum_{d\mid\gcd(j,J)}b_{jJ/d^2}.
\tag{N13}
$$

For an input whose two rows $+J$ and $-J$ carry equal densities, the arithmetic coefficient in their combined action is therefore

$$
\left(Q_{j,J}+Q_{j,-J}\right)_{\rm arithmetic}
=2\sum_{d\mid\gcd(j,J)}b_{jJ/d^2}.
\tag{N14}
$$

This convention uses one common density for each pair of signed input rows. If instead the variable denotes their total density, divide (N14) by $2$. The higher cosine terms are still included in full. When either spin is zero, the nonzero-spin arithmetic constant is absent; the scalar threshold is the separate atom specified in the appendix, and $R$ additionally retains its scalar rank term.

A finite positive-spin block $j\le J_{\rm out}$, $J\le J_{\rm in}$ requires only $b_n$ with $n\le J_{\rm out}J_{\rm in}$. Error bounds for its arithmetic entries follow by summing the coefficient bounds in (N11) over the divisors in (N14). This recovers precisely the arithmetic data needed by the parity-even canonical family. It does not separately determine the odd-sector differences $Z_{n,1}-Z_{n,-1}$.

## Compact inverse perturbation

The arithmetic certificate has a direct operator interpretation on the shaped band used in [the cutoff family](cutoff-control-sign.md). For $0<j<2B$, its positive-spin row has measure

$$
m_j(B)=\int_j^{B+j^2/(4B)}\frac{dE}{\sqrt{E^2-j^2}}
=\log\frac{2B}{j}.
\tag{N15}
$$

Rows with $j=2B$ have zero reference measure. Suppose $|b_n-\widehat b_n|\le\delta_n$, and set

$$
e_{jJ}=2\sum_{d\mid\gcd(j,J)}\delta_{jJ/d^2},
\qquad
\epsilon_B^2=\sum_{0<j,J<2B}m_j(B)m_J(B)e_{jJ}^2.
\tag{N16}
$$

Then replacing only the arithmetic coefficients changes the even-sector compressed operator by norm at most $\epsilon_B$. Indeed, this difference acts only on the constant function in each nonzero-spin row. In the orthonormal constant-row basis for the full signed-spin Hilbert norm, its matrix entry is $\sqrt{m_jm_J}$ times the error in (N14). Its spectral norm is bounded by the Frobenius bound (N16). The infinite reference measure of the scalar row causes no difficulty because this arithmetic difference is identically zero whenever either spin is zero.

This connects the Neumann residual to an ordinary inverse certificate. If the approximate full operator $\widehat P_B$ has a certified lower bound $\widehat P_B\ge\mu I$ and $\epsilon_B<\mu$, then $P_B\ge(\mu-\epsilon_B)I$. For $u=P_B^{-1}f$, $\widehat u=\widehat P_B^{-1}\widehat f$, and $\|f-\widehat f\|\le\epsilon_f$,

$$
\|u-\widehat u\|
\le\frac{\epsilon_f+\epsilon_B\|\widehat u\|}{\mu-\epsilon_B}.
\tag{N17}
$$

The same formula admits any additional certified cosine-kernel error by adding its operator norm to $\epsilon_B$. For a fixed nonzero output spin $j$, the error in the exterior arithmetic row functional has norm at most $(\tfrac12\sum_Jm_J(B)e_{jJ}^2)^{1/2}$; the factor $1/2$ comes from using equal densities on both signed input rows. This permits ordinary Cauchy–Schwarz propagation to an exterior density once the full source and the scalar anchor quantities have also been enclosed. No lower bound $\mu$, source enclosure, or anchor enclosure for the actual initializer is supplied here. In particular, accurate arithmetic coefficients alone do not certify the physical inverse.

## Remaining computation

The derivation gives exact access and a residual certificate for the missing even-sector constants. An implementation still has to enclose the forcing and residual, recover the finite arithmetic block to the precision needed by the actual compact inverse, and propagate those errors to the boundary density. No actual vector $v_j(B)$ or sign pattern follows from this note alone. The affine-neutral pilots remain inapplicable to the threshold-only family.
