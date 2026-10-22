# The complete price for a Hermitian polynomial multiplier

A positive Hermitian polynomial norm in the modular invariant obeys the same complete primary price as a holomorphic polynomial. Its logarithm is the potential of a positive measure of shapes, including a continuous part. Consequently finite sums of squared holomorphic polynomials, positive Gram determinants, and products of these expressions do not improve the calibrated threshold through this phase interface. A nonconstant projective polynomial map incurs an additional strictly positive price.

This extends [the polynomial price](polynomial-modular-price.md) to a specified nonholomorphic class. It does not classify arbitrary positive nonholomorphic multipliers or positive semidefinite functionals. The [entry](../ENTRY.md) was read in full. The proof uses the established [global shape price](global-shape-adjoint.md), introduces no numerical producer, and does not replay an earlier certificate.

## Statement

Fix the complete price parameters

$$
0<t\le\frac1{20000},\qquad \frac3{10}\le m\le\frac8{25},
\qquad K=K_{t,m},\quad M=M(t,m),\quad c=c(t,m).
\tag{1}
$$

Let $p=(p_1,\ldots,p_r)$ be a nonzero vector of complex polynomials and set

$$
F(z)=\sum_{\ell=1}^r|p_\ell(z)|^2,
\qquad D=\max_\ell\deg p_\ell,
\qquad z_0=j(t),\qquad F(z_0)>0.
\tag{2}
$$

The degree is that of the actual vector after discarding identically zero components. In particular a displayed positive semidefinite Gram matrix need not have its nominal highest degree present after factorization.

For $\alpha>0$, use the even angular increment and actual radial derivative

$$
\begin{aligned}
\Omega_F(\phi)
&=\frac\alpha2\log
\frac{F(j(te^{i\phi}))F(j(te^{-i\phi}))}{F(j(t))^2},\\
L_F&=\alpha t\frac{d}{dt}\log F(j(t)),
\qquad N=\alpha D,\qquad R_F=L_F-\kappa N.
\end{aligned}
\tag{3}
$$

If $F(\overline z)=F(z)$, the first line is simply $\alpha\log[F(j(te^{i\phi}))/F(j(t))]$. In general (3) is the even part of that phase. A pointwise bound on the full phase also bounds its even part. The even formulation is needed for a well-defined pairing with the quadratic pole of $K$.

Then

$$
\boxed{\int\Omega_F(\phi)K(\phi)\,\frac{d\phi}{2\pi}
\ge L_F-MN.}
\tag{4}
$$

Suppose the candidate has the same complete background and stationary interface,

$$
\mathcal E_F(\phi)
 :=\Omega_F(\phi)-(2+48N)\mathcal B_t(\phi)\le0,
\qquad R_F=\kappa b.
\tag{5}
$$

Integration against the positive price gives

$$
\boxed{\kappa b+(\kappa-M-48c)N\le2c.}
\tag{6}
$$

At calibration, this is exactly $\kappa b\le2c$. The result is conditional on (5), including its degree-dependent background. It does not assert that every displayed multiplier produces a physical kernel or obeys the required contour and swapping identities.

## Positive shape measure

Factor out the monic greatest common divisor,

$$
p_\ell(z)=g(z)v_\ell(z),\qquad
V(z)=\sum_\ell|v_\ell(z)|^2>0\quad(z\in\mathbb C).
\tag{7}
$$

Write $d_0=\deg g$ and $d=D-d_0$. The polynomial vector $v$ has no common zero. With planar area measure $dA$, define

$$
\begin{aligned}
\mu&=\sum_{g(A)=0}\operatorname{mult}_A(g)\,\delta_A+\mu_{\mathrm{ac}},\\
\frac{d\mu_{\mathrm{ac}}}{dA}(A)
&=\frac1\pi\frac{
 V(A)\sum_\ell|v_\ell'(A)|^2
 -\left|\sum_\ell v_\ell'(A)\overline{v_\ell(A)}\right|^2
}{V(A)^2}\\
&=\frac1\pi\frac{
 \sum_{i<j}|v_i(A)v_j'(A)-v_j(A)v_i'(A)|^2
}{V(A)^2}.
\end{aligned}
\tag{8}
$$

This is a nonnegative measure. Direct differentiation gives the distributional identity

$$
\frac1{4\pi}\Delta\log F=\mu.
\tag{9}
$$

The continuous density is smooth and bounded on each compact set. It is $O(|A|^{-4})$ at infinity: the leading terms of $v\wedge v'$ cancel, so its degree is at most $2d-2$, while $V(A)^2$ has growth $|A|^{4d}$. For $d=0$, the density is zero. In particular its first absolute moment and logarithmic moment are finite.

On a circle of radius $R$,

$$
\log V(z)=2d\log R+\log\|v_d\|^2+O(R^{-1}),
\qquad
\partial_R\log V(z)=\frac{2d}{R}+O(R^{-2}).
\tag{10}
$$

Integrating (9) over expanding disks proves

$$
\mu_{\mathrm{ac}}(\mathbb C)=d,
\qquad \mu(\mathbb C)=D.
\tag{11}
$$

The logarithmic potential has the same Laplacian and the same logarithmic growth as $\log F$. Their difference is an entire harmonic function tending to a constant at infinity, hence is constant. Thus

$$
\boxed{\log F(z)=C+2\int_{\mathbb C}\log|z-A|\,d\mu(A).}
\tag{12}
$$

One can verify the asserted behavior at infinity directly by splitting the potential into $|A|\le|z|/2$, the annulus $|z|/2<|A|<2|z|$, and its exterior. The finite first moment controls the first part, and the $O(|A|^{-4})$ density controls the logarithmic singularity and both remaining parts. The finite atomic part has the usual polynomial potential asymptotic. This also establishes (12) without imposing an unproved representation assumption on $F$.

## The singular price pairing

For a complex shape $A$, including a real one distinct from $z_0$, put

$$
\begin{aligned}
\mathcal A_t(\phi;A)
&=\log|j(te^{i\phi})-A|
 +\log|j(te^{i\phi})-\overline A|
 -2\log|z_0-A|,\\
h_t(A)&=2\operatorname{Re}\frac{t j'(t)}{z_0-A}-\kappa.
\end{aligned}
\tag{13}
$$

Real reflection of $j$ and (12) give

$$
\Omega_F(\phi)=\alpha\int\mathcal A_t(\phi;A)\,d\mu(A),
\qquad
L_F=2\alpha\operatorname{Re}
\int\frac{t j'(t)}{z_0-A}\,d\mu(A).
\tag{14}
$$

There is no atom at $A=z_0$, because $F(z_0)>0$. The derivative integral is absolutely convergent near $z_0$: the density is bounded and $|A-z_0|^{-1}$ is locally integrable in two real dimensions. The tail is also absolutely integrable.

An additional local estimate justifies exchanging the shape and angular integrals despite the pole of $K$. For $|\phi|$ small, set $r=|A-z_0|$. The two points $j(te^{\pm i\phi})$ have opposite first variations and a bounded second variation. Outside $r\le C_0|\phi|$, Taylor expansion of the logarithm gives

$$
|\mathcal A_t(\phi;A)|
\le C_1\phi^2(r^{-1}+r^{-2})
\qquad(C_0|\phi|<r<1).
\tag{15}
$$

Integrating this against the bounded local density costs at most $C_2\phi^2(1+|\log|\phi||)$. On $r\le C_0|\phi|$, rescale $A-z_0=|\phi|u$. The three logarithmic scale terms cancel. Local integrability of $|\log|u-u_0||$ gives an $O(\phi^2)$ bound for the integral of the absolute value. Away from $z_0$, the continuous density and finite atomic part give an $O(\phi^2)$ bound. Therefore

$$
\int|\mathcal A_t(\phi;A)|\,d\mu(A)
\le C_F\phi^2(1+|\log|\phi||).
\tag{16}
$$

Here $C_F$ may depend on this fixed polynomial vector. This is sufficient because $K(\phi)=O(\phi^{-2})$ at zero. At a nonzero angle, logarithmic zeros are integrable against the price; its arc endpoints cause no additional divergence. Hence the double integral in (14) is absolutely integrable. No uniform separation of random or deterministic zeros from $z_0$ has been assumed.

The global shape inequality, including its [real-root extension](polynomial-modular-price.md), is

$$
\int\mathcal A_t(\phi;A)K(\phi)\,\frac{d\phi}{2\pi}
\ge h_t(A)+\kappa-M.
\tag{17}
$$

Integrating (17) against $\alpha\mu$ and using (11), (14), and (16) proves (4).

## A strict cost for projective variation

Define the nonnegative shape surplus

$$
s(A)=\int\mathcal A_t(\phi;A)K(\phi)\,\frac{d\phi}{2\pi}
 -h_t(A)-\kappa+M.
\tag{18}
$$

At calibration and under (5), there is an exact decomposition

$$
\boxed{2c-\kappa b
=\alpha\int s(A)\,d\mu(A)
 +\int[-\mathcal E_F(\phi)]K(\phi)\,\frac{d\phi}{2\pi}.}
\tag{19}
$$

The compact-shape estimate in the global adjoint gives

$$
2c-\kappa b
\ge\alpha\left(\frac{161}{125}+M\right)
\mu\{A:|A-744|\le3000\}.
\tag{20}
$$

If some $v_i v_j'-v_j v_i'$ is not identically zero, the continuous part of this disk mass is strictly positive. If every such polynomial vanishes, all ratios $v_i/v_j$ are constant where defined. Since the vector has no common zero, it is then constant. Thus every genuinely nonconstant projective map $z\mapsto[p_1(z):\cdots:p_r(z)]$ pays a positive additional cost at fixed parameters. This does not give a uniform penalty for sequences approaching proportional components.

The disk mass also has an elementary coefficient lower bound. For $0<R\le3000$, expand about $744$,

$$
v_\ell(744+w)=\sum_k a_{\ell k}w^k,
\quad
v_i v_j'-v_j v_i'=\sum_k b_{ij,k}w^k,
\quad
B_R=\sum_\ell\left(\sum_k|a_{\ell k}|R^k\right)^2.
\tag{21}
$$

Then $V\le B_R$ on that disk, and angular orthogonality gives

$$
\boxed{\mu_{\mathrm{ac}}\{|A-744|\le R\}
\ge\frac1{B_R^2}
\sum_{i<j}\sum_k\frac{|b_{ij,k}|^2R^{2k+2}}{k+1}.}
\tag{22}
$$

Together, (20) and (22) provide an explicit penalty for a specified Hermitian polynomial vector. They require no root finding or numerical quadrature.

## Gram determinant and varying charge

For a positive semidefinite matrix $H$ and the monomial vector $u(z)$, the expression $u(z)^*Hu(z)$ has the form (2) after a matrix square-root factorization. A polynomial matrix $A(z)$ also satisfies the Cauchy–Binet identity

$$
\det[A(z)^*A(z)]
=\sum_I|\det A_I(z)|^2.
\tag{23}
$$

Whenever its value at $z_0$ is nonzero, (4) applies with $D$ equal to the largest degree of an actual nonzero minor. Products of positive powers of these expressions add their shape measures and use total mass $N=\sum_j\alpha_jD_j$. No matrix rank or coefficient bound is needed at fixed charge.

For a charge-dependent family, (6) remains exact at each charge, with arbitrarily growing degree, rank, coefficient size, or local density. The constant $C_F$ in (16) need not be uniform across charges. If instead the actual interface is approximate,

$$
\mathcal E_{F_a}(\phi)\le\varepsilon_a(1-\cos\phi),
\qquad |R_{F_a}-\kappa_a b_a|\le\eta_a,
\tag{24}
$$

the established price moment bound yields

$$
\kappa_a b_a+(\kappa_a-M_a-48c_a)N_a
\le2c_a+\eta_a+\frac{78}{125}\varepsilon_a.
\tag{25}
$$

At exact calibration, vanishing $\varepsilon_a+\eta_a$ recovers the same limiting threshold without compactness of the polynomial coefficients or shape measures.

The positive measure in (8) is the controlling feature. General positive polynomials in $z$ and $\overline z$ need not have subharmonic logarithm and are not covered. Meromorphic denominators can introduce negative charges and contour residues, while a different kernel law can change the phase interface. Those possible extensions need their own physical positivity and swapping analysis. The present result rules out a natural Hermitian polynomial extension of the existing method; it neither improves the numerical gap bracket nor determines the sharp spectral constant.
