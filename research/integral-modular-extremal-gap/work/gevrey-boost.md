# Compact Gevrey smoothing of the vacuum-free residual

Subtracting the canonical vacuum completion before applying a compact Lorentz boost exposes a cancellation that is lost by bounding the two spectra separately. After one explicit scalar-threshold subtraction, the residual is square-integrable on the modular surface. Its complex boost has a controlled singularity at the edge of its analytic strip. The spectral theorem then gives exponential decay of its automorphic spectral coefficients, up to a root-frequency error. A compact Gevrey boost suppresses that error.

The resulting spectral estimate is proved below. The companion [cusp localization note](cusp-localization.md) converts it to polynomial bounds for the actual boosted residual density, including the scalar row and both cusp parities. Their combination gives a signed canonical background at the **original** charge, with the ordinary MWK tail plus a polynomial residual. Positivity and initialization are addressed separately in [canonical initialization](canonical-initialization.md). This note alone does not produce an integral spectrum or improve the spectral gap.

The [entry](../ENTRY.md) was read in full. The canonical completion and its thermal estimates are accepted inputs from [the supplied paper](../input/README.md); the exact Lorentz operation was proved in [asymptotic transfer](asymptotic-transfer.md). The standard modular-surface spectral resolution, including the constant, both cusp parities, and the continuous Eisenstein spectrum, is used in the normalization of [Benjamin et al., Section 2.1](https://arxiv.org/html/2107.10744v3#S2.SS1). The complex-boost bound and Gevrey deduction here are new arguments.

## A square-integrable residual

Fix an admissible real primary measure $\nu$ at $a\ge100$, with positive shifted gap $g$. Let

$$
F_\nu=v_a+\mathcal P_\nu,\qquad
M_a=v_a+\mathcal P_{R_a},
\qquad
\mathcal P_\sigma(x,y)=
\sqrt y\sum_J e^{2\pi iJx}\int e^{-2\pi yE}\,d\sigma_J(E).
\tag{1}
$$

Both full functions are exactly modular. The canonical primary measure $R_a$ is signed, with absolute thermal convergence and a finite scalar threshold atom. Set

$$
D=F_\nu-M_a=\mathcal P_{\nu-R_a},
\qquad
c=(\nu-R_a)_0(\{0\})=-R_{a,0}(\{0\}).
\tag{2}
$$

The canonical scalar ordinary density is bounded near $E=0$ after its threshold atom is removed. This follows directly from its convergent entire cosine-series expansion: the energy-independent term is zero in the scalar row, and the remaining numerator is $O_a(E)$ relative to $dE/E$. The actual input has no primary mass below $g$. Therefore

$$
D(x,y)=c\sqrt y+O_a(y^{-1/2})
\qquad(y\to\infty),
\tag{3}
$$

uniformly in $x$. Every nonzero-spin row is exponentially suppressed there.

Use the reduced radius-one Narain theta function

$$
\Theta_1(x,y)=
\sqrt y\sum_{m,n\in\mathbb Z}
\exp[-\pi y(m^2+n^2)+2\pi i mnx].
\tag{4}
$$

Its primary coordinates are $E=(m^2+n^2)/2$ and $J=mn$. The theta function is modular by two-dimensional Poisson summation, has one atom at $(0,0)$, and all its other atoms have $E\ge1/2$. Thus

$$
H=D-c\Theta_1=\mathcal P_\sigma,\qquad
\sigma=\nu-R_a-c\,\mu_{\Theta_1},
\tag{5}
$$

is exactly modular and belongs to $L^2(\Gamma\backslash\mathbb H,dx\,dy/y^2)$. Its spectral measure has no atom at the scalar origin. For some $e_0>0$, only a bounded scalar ordinary density occurs on $0<E<e_0$.

The subtraction in (5) is an exact modular subtraction, not an assertion that the raw positive and negative Cardy measures are separately tempered in rapidity. All subsequent integrals start from thermally convergent measures.

## Complex Lorentz time

For a physical state $(E,J)$, $E\ge|J|$, define

$$
E_z^\pm=E\cosh(2z)\pm\sqrt{E^2-J^2}\sinh(2z),
\tag{6}
$$

and

$$
(\mathcal L_z\mathcal P_\sigma)(x,y)
=\frac{\sqrt y}{2}
\sum_J e^{2\pi iJx}\int
\left(e^{-2\pi yE_z^+}+e^{-2\pi yE_z^-}\right)d\sigma_J(E).
\tag{7}
$$

For $z=t+i\theta$ with $|\theta|<\pi/4$,

$$
\operatorname{Re}E_z^\pm
=\cos(2\theta)E_t^\pm
\ge \cos(2\theta)e^{-2|t|}E.
\tag{8}
$$

Absolute thermal convergence therefore makes (7) holomorphic on this strip, locally uniformly in $(x,y)$. At $z=i\theta$, put $q=\cos(2\theta)>0$. Then

$$
|\mathcal L_{i\theta}H(x,y)|
\le\sqrt y\,P_{|\sigma|}(qy),
\qquad
P_{|\sigma|}(s)=\sum_J\int e^{-2\pi sE}\,d|\sigma_J|(E).
\tag{9}
$$

The relevant bound is an $L^2$ bound on the full modular surface, not just a pointwise estimate at a fixed temperature.

### Thermal majorant

There are finite constants $C,C_a,p$, depending on the fixed input, such that

$$
P_{|\sigma|}(s)\le C s^{-p}\exp(C_a/s),
\qquad0<s\le1.
\tag{10}
$$

For the positive actual input, radial modularity gives

$$
P_\nu(s)\le s^{-1}
\left[e^{2\pi a/s}+P_\nu(1)\right],
\qquad0<s\le1.
\tag{11}
$$

The radial vacuum is nonnegative and has been dropped in obtaining this upper bound. The accepted canonical density estimate has at most a polynomial prefactor times $e^{4\pi\sqrt{aE}}$; summing the integer spins and integrating its Gaussian-completed square gives (10) for $|R_a|$. The theta contribution has only polynomial thermal growth. These three bounds prove (10).

Split $|\sigma|$ into its scalar part on $(0,e_0)$ and its remaining part on $E\ge e_0$. The first part has a bounded density. For $y\ge y_0=\sqrt3/2$, the second part obeys

$$
P_{|\sigma|,\ge e_0}(qy)
\le e^{-\pi qye_0}P_{|\sigma|}(qy/2)
\le Cq^{-p}e^{C_a'/q}e^{-\pi qye_0}.
\tag{12}
$$

In the last inequality use monotonicity of the absolute thermal sum and $y\ge y_0$; enlarge the constant when the argument exceeds one. Equations (9)–(12) imply

$$
|\mathcal L_{i\theta}H(x,y)|
\le \frac{C}{q\sqrt y}
+Cq^{-p}e^{C_a'/q}\sqrt y\,e^{-\pi qye_0}.
\tag{13}
$$

Integrating its square over the containing strip $|x|\le1/2$, $y\ge y_0$, gives

$$
\boxed{
\|\mathcal L_{i\theta}H\|_2
\le Cq^{-M}\exp(C_a'/q)
}
\qquad(|\theta|<\pi/4)
\tag{14}
$$

for some fixed finite $M$. The low-energy term uses $\int_{y_0}^\infty y^{-3}dy<\infty$; the high-energy term uses $\int_{y_0}^\infty y^{-1}e^{-2\pi qe_0y}dy=O(1+|\log q|)$. The constants are not uniform in the input charge or gap.

The same majorants on compact subsets of the time strip prove holomorphy with values in $L^2$. In particular, the origin threshold is canceled for **every** complex time, since the zero state in (6) remains zero. Without (5), the uncanceled $\sqrt y$ term would invalidate the $L^2$ step.

## Spectral block decay

Use the positive Laplacian

$$
\Delta_{\mathbb H}=-y^2(\partial_x^2+\partial_y^2).
$$

The exact boost equation is

$$
\partial_t^2\mathcal L_t H
=-4(\Delta_{\mathbb H}-1/4)\mathcal L_tH,
\qquad
\mathcal L_0H=H,\quad
\partial_t\mathcal L_tH|_{t=0}=0.
\tag{15}
$$

For real time, the already established modular boost and the $L^2$ wave uniqueness theorem identify (7) with

$$
\mathcal L_tH=
\cos\!\left(2t\sqrt{\Delta_{\mathbb H}-1/4}\right)H.
\tag{16}
$$

For the constant mode, the square root is interpreted as $i/2$, so its multiplier is $\cosh t$. Any subthreshold discrete mode can be treated by the same finite low-frequency convention. No assumption about simplicity of the cusp spectrum is needed.

Let $\Pi_{[R,R+1]}$ be the spectral projection onto parameters $r\in[R,R+1]$, where the Laplace eigenvalue is $1/4+r^2$, and write

$$
B_R=\|\Pi_{[R,R+1]}H\|_2.
\tag{17}
$$

The projection includes the full continuous spectral mass and all cusp multiplicities in that block. On a bounded spectral interval, the projection of (16) is entire in $t$. The identity theorem for the $L^2$-holomorphic direct boost consequently gives

$$
\|\Pi_{[R,R+1]}\mathcal L_{i\theta}H\|_2
\ge\cosh(2R\theta)B_R
\qquad(0<\theta<\pi/4).
\tag{18}
$$

Put $\theta=\pi/4-\varepsilon$. Since
$q=\sin(2\varepsilon)$ is comparable to $\varepsilon$,
(14) and (18) give

$$
B_R\le C\varepsilon^{-M}
\exp\!\left[-\frac{\pi R}{2}
+2\varepsilon R+\frac{C_a''}{\varepsilon}\right].
\tag{19}
$$

Choose $\varepsilon$ proportional to $R^{-1/2}$ for large $R$ and absorb bounded low-frequency blocks into the constant. This proves

$$
\boxed{
B_R\le C(1+R)^M
\exp\!\left[-\frac{\pi R}{2}+C_a'''\sqrt R\right].
}
\tag{20}
$$

This is a Hilbert-space block estimate. It avoids extracting a single row-one coefficient and therefore remains valid for degenerate Laplace eigenvalues. Both parity subspaces are included. For the Eisenstein component it bounds its $L^2$ coefficient norm on every unit interval; no unsupported pointwise estimate of that coefficient is required.

## A compact Gevrey probability density

Fix $T>0$ and choose the explicit even bump

$$
w_T(t)=Z_T^{-1}
\begin{cases}
\exp\!\left[-(1-t^2/T^2)^{-2}\right],&|t|<T,\\
0,&|t|\ge T,
\end{cases}
\qquad \int w_T(t)\,dt=1.
\tag{21}
$$

It is nonnegative and has Gevrey order $3/2$. One direct derivative estimate is

$$
\|w_T^{(n)}\|_1
\le C A^nT^{-n}(n!)^{3/2}.
\tag{22}
$$

To obtain it, use a complex Cauchy circle whose radius is a sufficiently small fixed multiple of the distance to the support boundary. On that circle the real part of the exponent in (21) stays below $-c d^{-2}$, where $d$ is the scaled boundary distance. Cauchy's inequality bounds the $n$th derivative by $n!C^n d^{-n}e^{-c d^{-2}}$. Maximizing in $d$ gives an extra factor $C^n n^{n/2}$, bounded by $C'^n(n!)^{1/2}$. Interior points are covered by one fixed complex neighborhood. Rescaling and normalizing give (22).

Let

$$
\widehat w_T(\xi)=\int_{\mathbb R}w_T(t)e^{i\xi t}\,dt.
$$

Repeated integration by parts in (22), optimized at $n$ proportional to $(T|\xi|)^{2/3}$, proves

$$
\boxed{
|\widehat w_T(\xi)|
\le C\exp[-c(T|\xi|)^{2/3}].
}
\tag{23}
$$

Every endpoint term vanishes because the bump is flat at its support endpoints. Arbitrarily many fixed derivatives in the dual rapidity variable can be included by multiplying the right side by a power of $|\xi|$.

The averaged boost

$$
\mathcal L_{w_T}H=\int w_T(t)\mathcal L_tH\,dt
\tag{24}
$$

has multiplier $\widehat w_T(2r)$ on the principal spectrum, since $w_T$ is even. Combining (20) and (23) shows that, for every fixed $k$,

$$
\boxed{
\sum_{R\ge1}(1+R)^k e^{\pi R/2}
\|\Pi_{[R,R+1]}\mathcal L_{w_T}H\|_2<\infty.
}
\tag{25}
$$

Indeed $-c(TR)^{2/3}+C_a\sqrt R$ tends to minus infinity faster than a negative fixed multiple of $R^{2/3}$. Equation (25) supplies exactly the exponential factor needed to compensate the $e^{\pi r/2}$ normalization of Maass and Eisenstein Fourier coefficients. The companion note performs that inversion with polynomial coefficient bounds.

This argument requires a compact bump of order strictly less than two. Mere smoothness with unspecified Fourier decay would not establish (25). A Gaussian has better Fourier decay but unbounded Lorentz support, so it would not preserve a positive lower gap of the boosted input.

## Fixed charge and nonuniform constants

Adding the explicit Narain term back gives

$$
\mathcal L_{w_T}D
=\mathcal L_{w_T}H+c\mathcal L_{w_T}\Theta_1.
\tag{26}
$$

The second term is a positive or negative fixed multiple of an explicit compact average of Narain theta functions. Its nonzero-spin rapidity densities are finite divisor sums of translates of $w_T$; its scalar positive-energy density is polynomially bounded and the threshold atom is unchanged. This provides a direct treatment of the threshold and continuous-spectrum origin.

Consequently the signed spectrum

$$
\boxed{
v_a+\zeta_T
=M_a+\mathcal L_{w_T}(F_\nu-M_a),
\qquad
\zeta_T=R_a+\mathcal L_{w_T}(\nu-R_a),
}
\tag{27}
$$

is exactly modular with the original canonical vacuum. The boost acts only on the already vacuum-free difference. No comparison between $a$ and $ae^{2T}$ is needed, and no new polar vacuum is introduced. Absolute thermal convergence follows directly from compact real Lorentz support.

The polynomial density bound obtained after (25) is not uniform as $T\downarrow0$. For example, maximizing

$$
C_a\sqrt R-cT^{2/3}R^{2/3}
$$

gives a bound of size $C_a'T^{-2}$. Thus the resulting polynomial-density constant can be bounded by a polynomial in $T^{-1}$ times $\exp(C_a'T^{-2})$ for fixed input. This is a sufficient bound, not a lower bound or an optimal dependence. It allows the positivity onset and later frame constants to become very large as the boost narrows.

The improvement is therefore structural: the actual same-vacuum residual can be smoothed at fixed charge, with a polynomial spectral remainder. It does not establish that a finite low-energy initialization is small enough for nonlinear integer correction. That comparison must retain the actual input and the finite-prefix source.
