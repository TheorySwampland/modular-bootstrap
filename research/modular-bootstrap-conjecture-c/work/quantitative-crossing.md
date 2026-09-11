# Quantitative crossing from linearly many derivative orders

Date: 11 September 2026. Scope: the [authoritative Conjecture C](../input/source/notes/conjectures/conjectures.tex), the exact coefficient convention in [the elliptic basis](elliptic-basis.md), and the positive thermal normalization in [crossing completeness](crossing-completeness.md).

## Result

One coercive thermal equality bounds the complexified reduced partition function on an explicit domain around the elliptic point. If every forbidden elliptic coefficient through total order $D$ vanishes exactly, the $ST$ crossing defect is bounded by $C e^{\Lambda c}q^{D+1}$ on that domain, with explicit $q<1$ at each fixed interior point. Thus a sufficiently large fixed $D/c$ gives exponentially small **absolute** crossing error there, uniformly over the entire physical spin domain.

A concrete consequence is the following conditional approximation theorem. Fix $\varepsilon>0$, impose a gap $g\geq(1/12+\varepsilon)c$, and impose exact thermal crossing at $y=1/2$. For sufficiently large $c$, exact elliptic constraints through $D\geq\lceil4c\rceil$ imply

$$
\left|F(6i/5)-F(5i/6)\right|
\leq C_* e^{-0.13c},
\qquad
C_*=2\sqrt2\left[(1+e^{-\pi})^2+4\right].
\tag{1}
$$

The derivative-order coefficient $4$ is conservative; the explicit estimate gives a threshold approximately $3.6343007008$. Here $D$ counts total derivative order, and the number of imposed mixed coefficients grows quadratically in $D$.

This is an approximation theorem for a positive spectral relaxation. It neither constructs nor proves the existence of an exclusion functional. It does not prove Conjecture C, and it does not turn a finite truncation into an exactly modular spectrum.

## Assumption and thermal mass

Fix $c>1$ and set

$$
a=\frac{c-1}{12},\qquad
r=\frac{\sqrt3}{2},\qquad
\rho=-\frac12+ir,\qquad
\gamma\tau=ST\tau=-\frac1{\tau+1}.
\tag{2}
$$

Let $\mu$ be a positive locally finite measure supported on

$$
\Delta\geq g,\qquad J\in\mathbb Z,\qquad |J|\leq\Delta.
\tag{3}
$$

Write $h=(\Delta+J)/2$ and $\bar h=(\Delta-J)/2$, so both weights are nonnegative. The vacuum has coefficient one. Boundary points in (3) use the nondegenerate reduced block, as in the closed-domain relaxation in [crossing completeness](crossing-completeness.md). Integer multiplicities, discreteness and strict chiral exclusion are unnecessary for this estimate.

For a fixed $0<y<r$, define

$$
\begin{aligned}
M(y)&=\int e^{-2\pi y\Delta}\,d\mu,\\
v(s)&=(1-e^{-2\pi s})^2,\\
k_y&=2\pi(1/y-y),\\
\delta_g&=1-y^{-1}e^{-k_y(g-a)}.
\end{aligned}
\tag{4}
$$

Assume $g>a+\log(1/y)/k_y$, and impose the positive thermal equality

$$
\int\left[
\sqrt y\,e^{-2\pi y(\Delta-a)}
-y^{-1/2}e^{-2\pi(\Delta-a)/y}
\right]d\mu
=y^{-1/2}e^{2\pi a/y}v(1/y)
-\sqrt y\,e^{2\pi ay}v(y).
\tag{5}
$$

The integral is finite and its primary kernel is positive on the support. Its lower bound by $\delta_g\sqrt y\,e^{2\pi ay}e^{-2\pi y\Delta}$ proves

$$
M(y)\leq\mathcal M_c:=
\frac{
y^{-1}e^{2\pi a(1/y-y)}v(1/y)-v(y)
}{\delta_g}.
\tag{6}
$$

Consequently both sides of $F(iy)=F(i/y)$ converge, and (5) is exactly that thermal crossing equation. This formulation does not begin with a difference of divergent sums.

For $\gamma_0=1/12+\varepsilon$ and $g\geq\gamma_0c$, one has $\delta_g\geq1/2$ whenever

$$
c\geq c_0(y,\varepsilon):=
\max\left\{2,\,
\frac{\log(2/y)/k_y-1/12}{\varepsilon}\right\}.
\tag{7}
$$

In this range,

$$
\mathcal M_c\leq \frac2y e^{2\pi a(1/y-y)}.
\tag{8}
$$

All subsequent constants are independent of $\mu$, spin, dimension and $c\geq c_0$. The fixed positive margin controls the onset (7); no uniform lower bound on nonzero twist is assumed. Unlike the stronger bounds in [thermal control](thermal-control.md), this argument uses only the single equality (5).

## Complex domain and uniform bound

Use independent variables $\tau$ in the upper half-plane and $\sigma$ in the lower half-plane, and write

$$
\begin{aligned}
Y&=\frac{\tau-\sigma}{2i},\\
F(\tau,\sigma)
&=\sqrt Y\,e^{-\pi ia\tau+\pi ia\sigma}
\left[
(1-e^{2\pi i\tau})(1-e^{-2\pi i\sigma})
+\int e^{2\pi i\tau h-2\pi i\sigma\bar h}\,d\mu
\right].
\end{aligned}
\tag{9}
$$

The square root is the holomorphic branch on $\operatorname{Re}Y>0$. Physical values mean $\sigma=\bar\tau$. The finite moment $M(y)$ and $h,\bar h\geq0$ give locally normal convergence whenever $\operatorname{Im}\tau>y$ and $-\operatorname{Im}\sigma>y$. Polynomial factors arising from derivatives are absorbed by the strict damping margin on each compact subset.

Choose a fixed $y\leq t<r$, and define the crossing lens

$$
\begin{aligned}
\mathcal D_t
&=\{\tau:\operatorname{Im}\tau>t,\quad
\operatorname{Im}\gamma\tau>t\}\\
&=\left\{\operatorname{Im}\tau>t,\quad
\left|\tau+1-\frac{i}{2t}\right|<\frac1{2t}\right\}.
\end{aligned}
\tag{10}
$$

It contains $\rho$, and $\gamma\mathcal D_t=\mathcal D_t+1$. Both $\tau$ and $\gamma\tau$ have heights strictly between $t$ and $1/t$. Define the reflected domain $\mathcal D_t^-=\{\bar\tau:\tau\in\mathcal D_t\}$. On $\mathcal D_t\times\mathcal D_t^-$, both $F(\tau,\sigma)$ and $F(\gamma\tau,\gamma\sigma)$ are holomorphic.

The containing disks in (10) imply $|Y|\leq1/t$. The same bound holds for the transformed pair because their disks have the same radii and are translated by the same real number. If $u=\operatorname{Im}\tau$ and $v=-\operatorname{Im}\sigma$, the vacuum term therefore has absolute value at most

$$
\frac1{\sqrt t}(1+e^{-2\pi t})^2e^{2\pi a/t}.
\tag{11}
$$

For the primary term, set $m=\min(u,v)$ and $b=\max(u,v)$. Positivity and the full spin condition give

$$
\begin{aligned}
e^{\pi a(u+v)}
\int e^{-2\pi(uh+v\bar h)}\,d\mu
&\leq M(y)e^{\pi a(m+b)-2\pi g(m-y)}\\
&\leq \mathcal M_c
e^{\pi a(t+1/t)-2\pi g(t-y)}.
\end{aligned}
\tag{12}
$$

The second inequality uses $g>a/2$, which follows from the assumed gap. The exponent is decreasing in $m$ and increasing in $b$, so $m=t$ and $b=1/t$ give the bound. This step allows arbitrarily large spin and allows one chiral weight to approach or equal zero.

Thus the complex crossing defect

$$
G(\tau,\sigma)=F(\tau,\sigma)-F(\gamma\tau,\gamma\sigma)
\tag{13}
$$

satisfies

$$
\sup_{\mathcal D_t\times\mathcal D_t^-}|G|
\leq\mathcal B_c:=
\frac2{\sqrt t}
\left[
(1+e^{-2\pi t})^2e^{2\pi a/t}
+\mathcal M_c e^{\pi a(t+1/t)-2\pi g(t-y)}
\right].
\tag{14}
$$

The choice $t=y$ is valid. Holomorphy is required only in the interior, whose heights are strictly greater than $y$; the finite boundary moment bounds the supremum as that boundary is approached. No strict inequality $t>y$ is needed.

For $c\geq c_0$ and $g\geq\gamma_0c$, a convenient explicit exponential form is

$$
\begin{aligned}
\mathcal B_c&\leq C(y,t)e^{\Lambda(y,t,\gamma_0)c},\\
C(y,t)&=\frac2{\sqrt t}
\left[(1+e^{-2\pi t})^2+\frac2y\right],\\
\Lambda(y,t,\gamma_0)
&=\max\left\{
\frac{\pi}{6t},\quad
\frac{\pi}{12}(t+1/t)
+\frac{\pi}{6}(1/y-y)
-2\pi\gamma_0(t-y)
\right\}.
\end{aligned}
\tag{15}
$$

## From finite elliptic data to a remainder

The coordinates and invariant multiplier from [the exact basis](elliptic-basis.md) are

$$
w=\frac{\tau-\rho}{\tau-\bar\rho},\qquad
z=\frac{\sigma-\bar\rho}{\sigma-\rho},\qquad
\mathcal H(w,z)=(1-wz)^{-1/2}F(\tau,\sigma).
\tag{16}
$$

With $\omega=e^{2\pi i/3}$, the simultaneous action is $(w,z)\mapsto(\omega^2w,\omega z)$. Suppose

$$
[w^pz^q]\mathcal H=0
\quad\text{whenever}\quad
p+q\leq D,\qquad p-q\not\equiv0\pmod3.
\tag{17}
$$

Then $\mathcal H(w,z)-\mathcal H(\omega^2w,\omega z)$ has no term of total degree at most $D$. The multiplier in (16) is invariant and nonzero at the origin, so $G$ vanishes to total order at least $D+1$ at $(\rho,\bar\rho)$. Any holomorphic coordinate change centered there preserves this total vanishing order.

The propagation from $\rho$ to other points in the lens can be made explicit without repeated overlapping-disk estimates. Put

$$
\begin{aligned}
d_t&=\sqrt{1-t^2},&
z_\pm&=-1\pm d_t+it,&
\theta_t&=2\arccos t,\\
u_t(\tau)&=-\frac{\tau-z_-}{\tau-z_+},&
Q_t(\tau)&=u_t(\tau)^{\pi/\theta_t},&
\psi_t(\tau)&=
\frac{Q_t(\tau)-Q_t(\rho)}
{Q_t(\tau)-\overline{Q_t(\rho)}}.
\end{aligned}
\tag{18}
$$

The Möbius map $u_t$ sends the lens onto the wedge $0<\arg u<\theta_t$. The power in (18) uses that wedge branch, maps to the upper half-plane, and makes $\psi_t$ a conformal map to the unit disk with $\psi_t(\rho)=0$. Define the lower-half-plane map by

$$
\psi_t^-(\sigma)=\overline{\psi_t(\bar\sigma)}.
\tag{19}
$$

In these coordinates, $G$ is a bounded holomorphic function on a bidisk with a zero of total order at least $D+1$. The elementary multivariable Schwarz estimate gives the exact bound

$$
|G(\tau,\sigma)|
\leq\mathcal B_c
\left[
\max\left\{|\psi_t(\tau)|,\,
|\psi_t^-(\sigma)|\right\}
\right]^{D+1}.
\tag{20}
$$

To check this last step, write a bidisk point as $(\xi,\eta)$ and let $q=\max(|\xi|,|\eta|)>0$. Restrict the transformed function to $(\lambda\xi/q,\lambda\eta/q)$ for $|\lambda|<1$. This one-variable function is bounded by $\mathcal B_c$ and vanishes to order at least $D+1$, so evaluation at $\lambda=q$ gives (20). The origin case is immediate.

For a physical compact set $K\Subset\mathcal D_t$, put $q_K=\sup_{\tau\in K}|\psi_t(\tau)|<1$. Equations (15) and (20) give

$$
\sup_{\tau\in K}|F(\tau)-F(\gamma\tau)|
\leq C(y,t)e^{\Lambda c}q_K^{D+1}.
\tag{21}
$$

In particular, any fixed

$$
\kappa>\frac{\Lambda(y,t,\gamma_0)}{\log(1/q_K)}
\tag{22}
$$

makes $D\geq\kappa c$ sufficient for exponentially small absolute defect, with exponent at most $-[\kappa\log(1/q_K)-\Lambda]c$. At $K=\{\rho\}$ the defect is identically zero and (22) is unnecessary.

## Explicit thermal consequence

For $t<s<1/t$, take $\tau=-1+is$. Integer spin supplies $T$ periodicity, and $\gamma\tau=i/s$. Hence

$$
|F(is)-F(i/s)|
\leq C(y,t)e^{\Lambda c}q_s^{D+1},
\qquad
q_s=|\psi_t(-1+is)|.
\tag{23}
$$

This is a nontrivial thermal crossing estimate when $s\ne1$. It controls only the indicated interior range; it assumes no thermal convergence below the anchor $y$.

Choose $y=t=1/2$ and $s=6/5$. Then

$$
\Lambda=\frac{11\pi}{24},\qquad
\theta_t=\frac{2\pi}{3}.
\tag{24}
$$

The conformal-map quantities simplify to

$$
\begin{aligned}
A&=(1+\sqrt3)^{3/2},&
z_*&=\frac7{5\sqrt3},\\
S_*&=\frac{z_*(3-z_*^2)}{(1+z_*^2)^{3/2}},&
q_s^2&=\frac{1+A^2-2AS_*}{1+A^2+2AS_*}.
\end{aligned}
\tag{25}
$$

Indeed, $u_t(\rho)=(1+\sqrt3)e^{i\pi/3}$, so $Q_t(\rho)=iA$. The thermal point has $|u_t|=1$ and $Q_t(-1+6i/5)=e^{3i\arctan z_*}$. The triple-angle identity for the sine gives (25).

The standalone [rational interval checker](quantitative-crossing-check.py) certifies

$$
\begin{aligned}
q_s&<\frac{27}{40}=0.675,\\
\Lambda&<\frac{36}{25}=1.44,\\
4\log(40/27)-1.44&>\frac{13}{100}.
\end{aligned}
\tag{26}
$$

For orientation, its outward-rounded intervals give

$$
\begin{aligned}
q_s&=0.67287457137230142949\ldots,\\
\frac{\Lambda}{\log(1/q_s)}
&=3.63430070082830455742\ldots.
\end{aligned}
\tag{27}
$$

Equations (23) and (26) prove (1), with the explicit sufficiently-large-$c$ condition

$$
c\geq
\max\left\{2,\,
\frac{\log4/(3\pi)-1/12}{\varepsilon}\right\}.
\tag{28}
$$

This is an absolute bound on the reduced partition-function defect. If instead it is divided by the larger thermal vacuum contribution, its exponential rate improves by $\pi\max(s,1/s)/6$: at fixed $s$, that vacuum has size equal to a fixed positive prefactor times $e^{\pi\max(s,1/s)c/6}$. Relative-error and absolute-error derivative thresholds are consequently different; (1) uses the stronger absolute criterion.

### Symmetric constraint variant

The full angular estimate (21) requires all coefficients in (17), including the ones odd under spin reflection. However, the thermal estimate (23) also follows from the symmetrized mixed constraints used by [the exploratory search](elliptic-search.py).

To prove this, replace $\mu$ by its positive reflected average $(\mu+R\mu)/2$, where $R(\Delta,J)=(\Delta,-J)$. This preserves the gap, $M(y)$, the exact thermal equation, and every value $F(is)$. Integer spin makes the elliptic phase $(-1)^J$ unchanged by reflection, while the two Laguerre factors are exchanged. Thus each coefficient of the average is the symmetrized coefficient of the original measure. The odd coefficients vanish, and the assumed symmetrized equations supply all of (17) for the average. Applying (23) to the average proves the same thermal estimate for the original measure.

This argument does not assume parity symmetry of the original spectrum. It can create half-integer multiplicities, which is harmless because the analytic estimate uses positivity rather than multiplicity integrality. Integer spin is still needed. Symmetrized constraints alone do not establish the full angular estimate for the original unsymmetrized spectrum.

## Limitation for Conjecture C

The estimate supplies a quantitative piece of the [completeness argument](crossing-completeness.md): an order proportional to $c$ enforces exponentially accurate crossing on a fixed compact part of the overlap domain. It also explains why a fixed derivative order is inadequate for this particular uniform estimate as $c$ grows.

Several further conclusions remain unproved.

* The exact thermal anchor is part of the hypothesis. Changing the anchor, for example from $1/\sqrt3$ to $1/2$, changes the finite relaxation and cannot be done using a bound proved only at the former anchor.
* No contradiction with the high gap has been obtained from the approximate thermal equations. Their accuracy supplies no vacuum sign separation by itself. Purely thermal gap bounds do not already give the target $1/12$ coefficient.
* The constants deteriorate as the target approaches the boundary of the crossing lens: $q_K$ approaches one, so the sufficient coefficient in (22) diverges. Finite small errors cannot be substituted into the exact identity theorem or the positive-abscissa argument that proves all-temperature convergence from the infinite hierarchy.
* The result gives no upper bound on the order of an exclusion certificate. It controls crossing residuals of spectra assumed feasible for the truncation; it does not prove that those spectra are close, in a topology preserving positivity and integrality, to an exactly modular spectrum.
* The support condition includes the chiral boundary and the proof does not recover integrality. The separate closed-cone and strict-spectrum issues identified in the completeness note therefore remain.

For an actual member of $\mathcal T_c$, all crossing defects already vanish exactly. The use of (20) is to quantify finite positive relaxations and possible approximations to crossing evaluations, not to add a new assumption to the torus class. A remaining route toward C would need a gap-sensitive contradiction stable under the explicit exponentially small errors above, or a finite functional with a proved strict separation margin.

## Verification

The thermal mass estimate, product-domain bound, conformal map, total-order vanishing argument, Schwarz estimate and reflection-averaging corollary were independently checked. The $t=y=1/2$ simplification was checked separately against the explicit map.

The constant check uses only the Python standard library. Every arithmetic operation is rounded outward on the exact rational grid $10^{-80}$. Square roots use integer square-root enclosures; $\pi$ uses the Machin identity with alternating arctangent bounds; logarithms use the positive atanh series with an explicit geometric remainder. There are 180 terms per series. Decimal arithmetic is used only for outward-rounded display, while each assertion compares exact rational endpoints.

From the research-unit root, the check is reproducible with:

~~~sh
uv run --no-project --no-cache work/quantitative-crossing-check.py
~~~

The check passed, including a strictly positive certified decay margin greater than $0.13$. This is an algebraic constant verification, not a spectral construction or a numerical modular certificate.
