# Rational cusp data and angular positivity

Date: 11 September 2026. Scope: a hypothetical fixed-margin violating family in the [full torus class](../input/statement.md), followed by a separate construction outside that class. This route tests whether accurate information at several rational cusps supplies the missing angular positivity contradiction from [physical-overlap-route.md](physical-overlap-route.md).

## Result

Exact modular crossing and the established all-spin thermal estimate determine the primary angular function at every rational cusp, with an explicit uniform error. On the full rational grid of size \(Q\), at height \(y=\lambda/Q^2\), \(0<\lambda<1\), its normalized Gram matrix satisfies

$$
\|G_y-I\|_{\mathrm{op}}
\leq C_\varepsilon(Q-1)
\exp\left(-\frac{3\pi aQ^2}{2\lambda}\right).
\tag{1}
$$

The estimate is uniform for arbitrary finite \(Q=Q(c)\). A normalized matrix implementing the spectral gap between two heights separated by a fixed fraction obeys the same estimate in the relevant range \(0<\varepsilon<1/12\). Thus these particular growing grids remain well inside the positive cone even after retaining all rational vacuum amplitudes and controlling all spins. Uniform local arc profiles can also be proved, but the limiting Gaussian alone is less accurate than the exact cusp formula.

A complementary exact construction shows that every fixed finite collection of rational-grid crossing equations at sufficiently small fixed heights admits positive integer gapped witnesses. The witnesses have a finite primary spectrum, satisfy the selected crossing equations exactly, and obey all angular positive-definiteness and gap inequalities. They are explicitly nonmodular. This is an obstruction to those finite evaluation tests, not to exact crossing on an arc, growing collections at fixed heights, or a system including additional derivative constraints.

Neither result improves the available upper estimate for the physical remainder rate \(\Gamma_{\mathrm{nc}}\), and neither resolves C.

## Exact rational data with all-spin error

Put

$$
a=\frac{c-1}{12},\qquad
g_0=\left(\frac1{12}+\varepsilon\right)c,\qquad
E_0=g_0-a=\varepsilon c+\frac1{12}.
$$

For a physical spectrum with \(\Delta_\alpha\geq g_0\), define

$$
\begin{aligned}
v_x(y)&=|1-e^{2\pi ix-2\pi y}|^2,\\
K_y(x)&=\sum_\alpha d_\alpha
e^{-2\pi yE_\alpha}e^{2\pi iJ_\alpha x},
\qquad E_\alpha=\Delta_\alpha-a,\\
F(x+iy)&=\sqrt y\,[e^{2\pi ay}v_x(y)+K_y(x)].
\end{aligned}
\tag{2}
$$

The [thermal identity](thermal-control.md) implies a constant \(B_\varepsilon\), independent of sufficiently large \(c\), such that

$$
M(1)=\sum_\alpha d_\alpha e^{-2\pi\Delta_\alpha}
\leq B_\varepsilon.
$$

Consequently, for every \(Y\geq1\) and every real \(\xi\),

$$
|K_Y(\xi)|
\leq B_\varepsilon
\exp[2\pi a-2\pi E_0(Y-1)].
\tag{3}
$$

This sums the full positive measure before taking the angular absolute value. No spin cutoff, parity symmetry or positive twist gap is assumed.

For a reduced rational \(p/q\), choose \(\gamma\in PSL_2(\mathbb Z)\) with bottom row \((q,-p)\) and top-left entry \(r\), so \(rp\equiv-1\pmod q\). Then

$$
\gamma(p/q+iy)=r/q+iY,\qquad Y=\frac1{q^2y}.
$$

Whenever \(Y\geq1\), exact modular invariance and (3) give

$$
\begin{aligned}
K_y(p/q)
&=\frac1{qy}e^{2\pi aY}v_{r/q}(Y)
-e^{2\pi ay}v_{p/q}(y)+\mathcal R_{p/q}(y),\\
|\mathcal R_{p/q}(y)|
&\leq\frac{B_\varepsilon}{qy}
\exp[2\pi a-2\pi E_0(Y-1)].
\end{aligned}
\tag{4}
$$

The remainder need not be real; physical parity is not used. The inverse-residue phase \(r/q\) in the vacuum factor is retained.

## Uniform growing-grid positivity

Let \(Q\geq2\) be an arbitrary integer and take

$$
y=\frac\lambda{Q^2},\qquad 0<\lambda<1.
$$

Every nonzero grid angle \(p/Q\) has reduced denominator \(2\leq q\leq Q\), hence \(Y\geq1/\lambda>1\). At the zero angle, the transformed primary sum is nonnegative. For \(a\geq1\) and \(y\leq1/4\), (4) therefore gives

$$
K_y(0)\geq\frac1{2y}e^{2\pi a/y}.
\tag{5}
$$

Indeed, the transformed vacuum factor is \((1-e^{-2\pi/y})^2\), and the ratio of the subtracted direct vacuum to \(y^{-1}e^{2\pi a/y}\) is at most \(4y e^{-2\pi a(1/y-y)}\). These estimates are uniform over the stated range.

Divide the three terms in (4) by (5), and use \(v_x(t)\leq4\). Their respective upper bounds are

$$
\begin{aligned}
&\frac8q
e^{-2\pi a(1-q^{-2})/y},\\
&8y e^{-2\pi a(1/y-y)},\\
&\frac{2B_\varepsilon}{q}
e^{-2\pi a(1/y-1)}.
\end{aligned}
$$

Since \(q\geq2\) and \(y\leq1/4\), this proves

$$
\max_{1\leq p<Q}
\frac{|K_y(p/Q)|}{K_y(0)}
\leq(6+B_\varepsilon)e^{-3\pi a/(2y)}.
\tag{6}
$$

Let the matrix at the nodes \(j/Q\), \(0\leq j<Q\), have entries \(K_y((j-k)/Q)\), and normalize by \(K_y(0)\) to obtain \(G_y\). The maximum absolute row-sum bound gives (1), with \(C_\varepsilon=6+B_\varepsilon\). No constant depends on \(Q\), so \(Q\) may grow at any rate with \(c\).

The discrete Fourier transform diagonalizes this circulant matrix. If

$$
M_r(y)=\sum_{J_\alpha\equiv r\ ({\rm mod}\ Q)}
d_\alpha e^{-2\pi y\Delta_\alpha},
\qquad M(y)=\sum_rM_r(y),
$$

then its eigenvalues are \(QM_r(y)/M(y)\), up to a permutation of residues. Thus

$$
\max_r\left|\frac{QM_r(y)}{M(y)}-1\right|
\leq C_\varepsilon(Q-1)e^{-3\pi aQ^2/(2\lambda)}.
\tag{7}
$$

This is an exact spin-residue mass law with a uniform exponentially small error. It is compatible with arbitrary large spectral gaps at the level of these positivity inequalities: its right side tends to zero, so no residue mass approaches a negative value.

## The gap-shift matrix also stays positive

Take fixed \(\theta>0\) with \((1+\theta)\lambda<1\), and put

$$
z=(1+\theta)y,\qquad
\alpha=e^{-2\pi E_0\theta y},\qquad
D=\alpha K_y-K_z.
\tag{8}
$$

Here \(K_y,K_z\) denote the matrices on the same grid. The spectral gap makes \(D\succeq0\) term by term. To see the quantitative margin supplied by rational crossing, set

$$
t=\frac{K_z(0)}{\alpha K_y(0)}.
$$

Equation (4) at zero also supplies the upper estimate \(K_z(0)\leq C_\varepsilon z^{-1}e^{2\pi a/z}\). Hence

$$
t\leq C_\varepsilon
\exp\left\{-2\pi\theta
\left[\frac{a}{(1+\theta)y}-E_0y\right]\right\}.
\tag{9}
$$

For \(0<\varepsilon<1/12\), eventually \(E_0/a\leq2\). Since \(Q\geq2\) and \((1+\theta)\lambda<1\),

$$
\frac{E_0}{a}(1+\theta)y^2<\frac18.
$$

Thus \(t\to0\) exponentially, uniformly in \(Q\). The normalized difference is exactly

$$
\frac{D}{D_{00}}=\frac{G_y-tG_z}{1-t},\qquad
\left\|\frac{D}{D_{00}}-I\right\|_{\rm op}
\leq\frac{\delta_y+t\delta_z}{1-t},
\tag{10}
$$

where \(\delta_u=C_\varepsilon(Q-1)e^{-3\pi a/(2u)}\). The exponent in \(t\delta_z\) is at least \(3\pi a/(2y)\), because it differs from that exponent by

$$
\frac{\pi\theta a}{2(1+\theta)y}
\left[1-4\frac{E_0}{a}(1+\theta)y^2\right]>0.
$$

Therefore

$$
\left\|\frac{D}{D_{00}}-I\right\|_{\rm op}
\leq C_{\varepsilon,\lambda,\theta}(Q-1)
e^{-3\pi aQ^2/(2\lambda)}.
\tag{11}
$$

The shift fraction is fixed. Equations (9)–(10), with their explicit parameter dependence, remain available in other regimes; (11) is not asserted uniformly as \(\theta\downarrow0\). Nor does it cover arbitrary denser angular node configurations.

## Uniform local arcs

The exact cusp formula controls more than isolated points. Let \(p/q\) have \(q\leq Q\), keep \(y=\lambda/Q^2\), and write

$$
x=\frac pq+\frac{qy^{3/2}}{\sqrt a}u,
\qquad |u|\leq U,
\qquad Y_0=\frac1{q^2y}.
$$

The image of \(x+iy\) has coordinates

$$
\begin{aligned}
Y&=Y_0-\frac{u^2/a}{1+q^2yu^2/a},\\
\xi&=\frac rq-
\frac{u\sqrt{Y_0}/\sqrt a}{1+q^2yu^2/a}.
\end{aligned}
\tag{12}
$$

For sufficiently large \(a\), uniformly over all \(q,Q\), one has \(Y\geq(1+1/\lambda)/2>1\). In (4), replace \(1/(qy)\) by \(\sqrt{Y/y}\), and use the exact \((\xi,Y)\) from (12). Equation (3) still bounds the full transformed primary contribution.

Dividing by the corresponding central value gives

$$
\frac{K_y(x)}{K_y(p/q)}
=e^{-2\pi u^2}
\left[1+O_{\lambda,U}(a^{-1/2})
+O_{\varepsilon,\lambda,U}(e^{-\kappa c})\right]
\tag{13}
$$

for some \(\kappa>0\), uniformly in \(q,Q\). The vacuum-null-factor estimate is uniform even when \(Y_0\) grows: its phase variation is bounded by a constant times \(a^{-1/2}\sqrt{Y_0}e^{-\pi Y_0}\), and this coefficient is bounded. The direct-vacuum subtraction and transformed heavy contribution give the exponential errors. The expansion of the vacuum itself gives the algebraic error in (13).

These natural arc widths are at most \(\lambda^{3/2}/(Q^2\sqrt a)\), whereas distinct reduced fractions with denominator at most \(Q\) are separated by at least \(Q^{-2}\). The arcs therefore remain separated at this scale. Equation (13) does not turn the Gaussian approximation into an exponentially accurate replacement for the exact vacuum arc. It also does not bound the smallest eigenvalue for a growing cluster of nearby nodes inside one arc.

## Exact integer witnesses for finitely many cusp equations

The following construction has different quantifiers from (1). Fix \(\varepsilon>0\), an integer \(m\geq2\), and finitely many distinct positive heights \(y_1,\ldots,y_L\) satisfying

$$
y_j<\min\left(m^{-2},(12\varepsilon)^{-1/2}\right).
\tag{14}
$$

For each grid angle \(p/m\), reduce it to \(p'/q\), and choose \(\gamma_p\) as in (4). For every sufficiently large real \(c\), there is a finite positive integer primary spectrum with

$$
\Delta_\alpha\geq\left(\frac1{12}+\varepsilon\right)c,
\quad J_\alpha\in\mathbb Z,
\quad \Delta_\alpha>|J_\alpha|,
$$

which, after adding the exact unique vacuum, satisfies all the equations

$$
F(p/m+iy_j)=F(\gamma_p(p/m+iy_j)),
\qquad 0\leq p<m,\quad1\leq j\leq L.
\tag{15}
$$

The construction is allowed to have parity symmetry; parity is not assumed for the physical class in the earlier results.

### Positive residue targets

Let \(W_j(p)\) denote the vacuum-image-minus-direct-vacuum part of (4), with no primary remainder. Its angular discrete Fourier coefficients are

$$
T_{r,j}=\frac1m\sum_{p=0}^{m-1}
W_j(p)e^{-2\pi irp/m}.
$$

The target is real and even under \(p\mapsto-p\). The zero angle has image height \(1/y_j\), while every nonzero angle has image height at most \(1/(4y_j)\). Therefore, for a fixed \(\kappa>0\),

$$
T_{r,j}
=\frac{v_0(1/y_j)}{my_j}e^{2\pi a/y_j}
\left[1+O(e^{-\kappa c})\right]>0,
\qquad T_{r,j}=T_{m-r,j}.
\tag{16}
$$

Constants may depend on the fixed grid and heights. Use the independent residues \(0\leq r\leq\lfloor m/2\rfloor\). For \(r>0\), use the pair of spins \(\pm r\), with a common energy and common multiplicity. At the even-grid residue \(r=m/2\), both members contribute to the same residue, so the target per spin is \(T_{r,j}/2\). All other independent residues have per-spin target \(T_{r,j}\), with only one spin for \(r=0\). This gives exactly \((\lfloor m/2\rfloor+1)L\) independent real equations and energy variables.

### A stable interpolation matrix

At tier \(j\), set the preliminary shifted energy

$$
\mathcal E_j=\frac a{y_j^2}.
\tag{17}
$$

For each independent residue, choose a baseline per-spin multiplicity equal to its target per spin at \(y_j\), multiplied by \(e^{2\pi y_j\mathcal E_j}\). It has size

$$
w^0_{r,j}\asymp e^{4\pi a/y_j}.
\tag{18}
$$

Normalize each residue equation at height \(y_i\) by \(T_{r,i}\), and each multiplicity by its baseline (18). The same-tier hot contribution has coefficient one. A different tier \(j\ne i\) has coefficient with exponential factor

$$
\exp\left[-\frac{2\pi a(y_i-y_j)^2}{y_i y_j^2}\right],
\tag{19}
$$

times a bounded positive prefactor. Thus the hot interpolation matrix is \(I+O(e^{-\kappa c})\).

Exact crossing also includes the constructed primaries on the cold side. At a row with denominator \(q\mid m\), its height is \(Y=1/(q^2y_i)>1\). After normalizing the row, a tier \(j\) contributes a bounded prefactor times

$$
\exp\left\{2\pi a
\left[\frac2{y_j}-\frac{Y}{y_j^2}-\frac1{y_i}\right]\right\}.
\tag{20}
$$

In fact \(Y>1>2\max_jy_j\), so its unnormalized primary contribution already decays exponentially. Equivalently, completing the square bounds the bracket in (20) by \(1/Y-1/y_i<0\). The fixed finite cosine transform that converts angular equations to residue equations preserves this smallness. All first and second energy derivatives have the same control, because the finitely many heights are fixed.

The full hot-minus-cold linear system for real multiplicities is consequently \((I+O(e^{-\kappa c}))u=\mathbf1\). It has a solution \(u=\mathbf1+O(e^{-\kappa c})\), and every multiplicity is strictly positive. This step solves the exact finite crossing equations, not merely their leading vacuum values.

### Rounding and exact correction

Round each common per-spin multiplicity to its nearest positive integer \(N_{r,j}\), using the same integer for both members of a parity pair. By (18), the normalized error is exponentially small. Hold these integers fixed, and replace the shifted energies by

$$
\mathcal E_j+\delta_{r,j}.
$$

For the normalized full crossing equations, the Jacobian at \(\delta=0\) has diagonal entries \(-2\pi y_j+o(1)\), and all off-diagonal entries are exponentially small. The diagonal arises from the matching hot tier; (19)–(20) control the other derivatives. Its inverse has a uniform bound, and its second derivatives are uniformly bounded on a fixed small box.

A quantitative inverse-function argument, or the corresponding contraction map, therefore finds

$$
\delta_{r,j}=O(e^{-\kappa'c})
\tag{21}
$$

which removes the rounding residual exactly. The strict inequality in (14) gives a linear-in-\(c\) margin between \(\mathcal E_j\) and \(E_0\). It survives (21). The spins remain bounded by \(m/2\), so \(a+\mathcal E_j+\delta_{r,j}>|J|\) for large \(c\). The constructed character expansion has positive integer multiplicities, unique vacuum, strict chiral exclusion, local finiteness and all-temperature convergence.

### What the witness does not satisfy

The spectrum is finite and therefore cannot be fully modular. At any fixed constructed \(c\), its reduced function is \(O(\sqrt y)\) on the imaginary axis as \(y\downarrow0\), whereas modular invariance and the vacuum at height \(1/y\) would require \(y^{-1/2}e^{2\pi a/y}\).

Its thermal primary mass is also exponentially small:

$$
M(1)\leq C\sum_j
\exp\left[-2\pi a\left(\frac1{y_j}-1\right)^2\right].
\tag{22}
$$

The exact self-dual derivative identity would require a weighted primary mass of order \(a\), so it is not among the equations matched here. No open angular arc, height interval or additional derivative constraint is matched by (15). The fixed \(m,L,y_j\) quantifiers are essential: the inverse-function constants and exponential separation of distinct tiers have not been controlled for a growing collection.

## Consequence and remaining question

Accurate rational data are stronger than the central profile retained by the earlier nonmodular comparator. Nonetheless, there are two concrete limits to the present approach. Full equispaced grids placed low enough to put all their rational images above height one have normalized positivity matrices exponentially close to the identity, uniformly even as the grid grows. Every fixed finite subset of sufficiently hot rational crossing equations also has exact positive integer high-gap witnesses.

These results leave open coupled tests using increasingly close angular nodes, height shifts tending to zero, growing derivative order, or several fixed-height arc profiles with controlled small eigenvalues and all-spin errors. They do not establish that all rational crossing data and physical positivity are jointly consistent with a violating gap. They provide no sign or upper bound for the actual Eisenstein overlaps, hence no improvement to \(\Gamma_{\mathrm{nc}}\).

## Verification

The uniform rational-grid bound, the gap-shift normalization and exponent, and the local-arc scaling were independently checked from the exact modular map and the full thermal bound. The finite-value interpolation and its upgrade to exact finite crossing were independently derived and reviewed, including the even-grid residue factor, cold-side perturbation, rounded-integer energy correction and strict gap margin. No sampled optimization or numerical infeasibility claim is used.
