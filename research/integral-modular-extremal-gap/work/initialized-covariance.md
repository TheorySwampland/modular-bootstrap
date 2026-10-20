# Nonlinear covariance initialization

The actual canonical input admits a correlated integer rounding whose physical crossing jet through order proportional to charge vanishes exactly and whose complete remaining source has an explicit covariance description. The correlation is produced by solving the low jet on a deterministic reserve of actual unit cells. The result controls every physical angular order in one trace norm:

$$
r=Pb+e,\qquad
\|e\|_{\mathcal H_8^*}\le e^{-3\pi\kappa a},
\qquad R_0r=R_0Pb=R_0e=0.
\tag{1}
$$

Here \(b\) is the actual canonical rounding source before initialization, \(P\) is the fixed linear residualization associated with the actual reserve Gram, and \(R_0\) is restriction to the initialized physical block. Thus the exact projected covariance from [actual rounding covariance](source-covariance.md) survives the nonlinear solve with an exponentially small, uniform error. The reserve uses its full near-\(a\) movement capacity, so no late-reserve normalization is imposed on that part.

An independent normalized PQR tail reserve can be included in the same correction coordinates. Its radial frame survives the initialization after a fixed reduction of its scales. This makes the projected covariance refer to all retained correction coordinates, including the tail. A quantitative comparison with the future inverse Gram remains necessary; the theorem does not assert an all-order small Newton decrement.

The [entry](../ENTRY.md) was reread in full. Inputs are the quantitative physical initialization in [the movable cascade](movable-cascade.md), the uniform all-angular reproducer in [the physical trace quotient](trace-quotient.md), and the deterministic whole-cell reserve in [actual rounding covariance](source-covariance.md). The `polar_lift` helper supplied the nonlinear remainder and frame-persistence estimates. No previously established test was rerun.

## Actual cell and deterministic reserve

Fix \(0<\kappa\le1/2\), and let \(\nu\) be an actual positive canonical modular input at charge parameter \(a=(c-1)/12\), with

$$
E\ge |J|,\qquad E\ge\kappa a,
\tag{2}
$$

integer spins and convergence at every positive temperature. Fix

$$
0<\eta\le\min\{1/100,\kappa/100\},
\quad
e_-=1+\eta/4,\quad e_+=1+3\eta/4,
\tag{3}
$$

and set

$$
N=\left\lfloor\frac{\eta^2a}{10^6\log(10^6/\eta)}\right\rfloor,
\qquad d=\lfloor N/2\rfloor-2.
\tag{4}
$$

All following exponential estimates hold for sufficiently large \(a\), depending on \(\kappa,\eta\).

Partition each actual row into consecutive unit-mass measures \(\mu_i\), splitting atomic weights when necessary. Their ordered support hulls have disjoint interiors. The accepted infinite-mass statement for each fixed row ensures that all cells are bounded and there is no unfinished final cell.

Freeze every cell whose closed hull meets

$$
I_a=[e_-a,e_+a].
\tag{5}
$$

Choose its unit representative deterministically in the intersection of its hull with \(I_a\). These representatives need not be original support atoms; their energies remain in the physical cone and above the required gap. All nonreserved representatives lie outside \(I_a\). Only two cells per row can cross a band endpoint, so the number \(M\) of frozen bulk units satisfies

$$
M\le N_\nu(e_+a)+O(a)
\le \operatorname{poly}(a)e^{2\pi(1+e_+)a}.
\tag{6}
$$

For the second estimate, the first radial crossing equation bounds
\(\int e^{-2\pi E}\,d\nu\le C_\kappa e^{2\pi a}\). Indeed, its primary coefficient is \((4\pi E-1)e^{-2\pi E}\), at least \((4\pi\kappa a-1)e^{-2\pi E}\) on the support, and the absolute canonical vacuum budget is at most \(Ca e^{2\pi a}\). The counting bound follows by multiplying by \(e^{2\pi e_+a}\).

Assign each bulk representative the raw scale

$$
s_i=\frac{(x_i/a)^2-(J_i/a)^2}{16e_+^2}.
\tag{7}
$$

Zero-scale edge units remain fixed. For large \(a\), these scales are at most \(1/16\) and fit inside the cone and gap margins.

Optionally add the deterministic radial tail reserve already constructed in [actual rounding covariance](source-covariance.md): choose disjoint PQR energy windows above \(R>e_+a+1\), reserve whole original unit cells inside them, and choose their representatives deterministically. Removing the two endpoint-cut cells from each window leaves the required exponentially large mass. Its normalized cluster weights have the form

$$
\sum_{i\in I_n}s_i^2\le X_n^3h_n,
\qquad h_n=X_{n+1}-X_n\le1.
\tag{8}
$$

Perform its finite kernel-separating spare-node surgery deterministically. The successive spare transport intervals can be chosen arbitrarily far out and mutually disjoint, with lengths below \(1/8\). Give spare \(\ell\) scale at most \(2^{-\ell}/16\). A further common reduction of all tail scales will be made below.

Independently sample the representative \(X_i\) of every remaining original cell with law \(\mu_i\). Do not repartition the remaining measure after removing the reserved cells. Before the spare surgery, every outcome has rowwise cumulative discrepancy at most one, because each original unit cell retains mass one and at most one cell contributes at any energy on a row. The disjoint spare transport intervals add at most one to this bound. Therefore every outcome gives a positive integral spectrum \(Q^0\) with

$$
\left|N_{Q^0,J}(E)-N_{\nu,J}(E)\right|\le2.
\tag{9}
$$

Its gap and spins are preserved, its support is locally finite, and all positive-temperature thermal sums converge. The canonical vacuum is unchanged.

Write its actual crossing source as

$$
b=(Q^0-\nu)|_{\mathcal H_8}
=b_{\rm res}+\xi,\qquad \mathbb E\xi=0.
\tag{10}
$$

The deterministic mean \(b_{\rm res}\) contains both bulk and tail reserve errors and the spare surgery. The centered part uses exactly the nonreserved original cells. Its covariance is

$$
C(f,h)
=\sum_{i\ {\rm nonreserved}}
\operatorname{Cov}_{\mu_i}\bigl(f(\,\cdot\,,J_i),h(\,\cdot\,,J_i)\bigr).
\tag{11}
$$

Every Gram and correction chart below is fixed before this randomness.

## A common all-angular trace norm

Use the real Hilbert completion of the physical trace quotient with norm

$$
\|f\|_8^2
=\sum_{J\in\mathbb Z}\int_{|J|}^\infty
(1+E)^8|\partial_Ef(E,J)|^2\,dE.
\tag{12}
$$

The accepted differentiated canonical reproducer gives, uniformly on the whole physical cone,

$$
|\partial_Ef|\le K_1\|f\|_8,
\qquad
|\partial_E^2f|\le K_2\|f\|_8,
\tag{13}
$$

where

$$
K_1=\frac{4\pi^4}{3\sqrt{42}},
\qquad
K_2=\frac{32\pi^8}{135}\sqrt{\frac2{35}}.
\tag{14}
$$

There is no physical derivative-order or spin cutoff in these estimates.

Equation (9) and rowwise integration by parts imply that \(b\) is an \(\mathcal H_8^*\)-valued random variable, with a uniform deterministic bound

$$
\|b\|_8^*
\le2\sqrt{c_8(\kappa a)},
\qquad
c_8(g)=\int_g^\infty\frac{2E+1}{(1+E)^8}\,dE
=\frac1{3(1+g)^6}-\frac1{7(1+g)^7}.
\tag{15}
$$

For the centered cell source,

$$
\mathbb E\|\xi\|_8^{*\,2}
\le\sum_{i\ {\rm nonreserved}}
\int\frac{F_i(E)(1-F_i(E))}{(1+E)^8}\,dE
\le\frac14c_8(\kappa a),
\tag{16}
$$

where \(F_i\) is the CDF of \(\mu_i\). This proves square integrability in the completed space, not just finite-coordinate covariance.

The normalized tail defines a bounded observation operator on this stronger all-angular space. To see this, put \(g=\partial_Ef\), \(h=(1+x)^{-8/3}\), and apply the one-sided Sobolev estimate on \([x,x+h]\):

$$
\begin{aligned}
|g(x,J)|^2
&\le \frac2h\int_x^{x+h}|g(t,J)|^2\,dt
  +2h^2K_2^2\|f\|_8^2\\
&\le C(1+x)^{-16/3}\|f\|_8^2.
\end{aligned}
\tag{17}
$$

The interval lies in the physical cone even when \(x=|J|\). Consequently (8) gives

$$
\sum_{i\ {\rm tail}}s_i^2|\partial_Ef(x_i,J_i)|^2
\le C R^{-4/3}\|f\|_8^2
\tag{18}
$$

for the cluster coordinates. The finite spares have the same bound with their summable squared scales. By increasing \(R\) and reducing spare scales, the norm of the complete tail observation operator can be made at most one. This is an upper bound only; no full angular lower frame bound is inferred.

Let \(\mathcal I\) denote all retained bulk and optional tail coordinates, and put \(s_*=\sup_i s_i\le1/16\). The source derivative map

$$
T:\ell^2(\mathcal I)\longrightarrow\mathcal H_8^*,
\qquad
(Tu)(f)=\sum_i s_i u_i\,\partial_Ef(x_i,J_i)
\tag{19}
$$

is bounded, with

$$
\|T\|\le K_1s_*\sqrt M+1.
\tag{20}
$$

Thus all infinite linear sums used below converge in the same Hilbert source space.

## Quantitative low-block solve

Let \(\Phi=(\phi_1,\ldots,\phi_m)\) be the independent real physical crossing kernels through total order \(d\), written as

$$
\phi_\alpha(E,J)=e^{-2\pi E}P_\alpha(E/a,J/a),
\tag{21}
$$

where the \(P_\alpha\) are orthonormal in polynomial coefficient norm. Let \(R_0:\mathcal H_8^*\to\mathbb R^m\) be evaluation on this list, and set

$$
A=R_0T,\quad G=AA^{\mathsf T},
\quad U=G^{-1/2}A,\quad UU^{\mathsf T}=I.
\tag{22}
$$

The joint actual-input reserve and the proof of Theorem 4 in [the movable cascade](movable-cascade.md) apply to every unit-cell representative, not only cumulative-floor endpoints. The only transfer estimate there is a rowwise cumulative-discrepancy bound. Our bulk has discrepancy at most one before the remote surgery, and all its representatives are deterministic. Therefore

$$
G\ge G_{\rm bulk}\ge e^{-10\eta a}I.
\tag{23}
$$

The optional tail coordinates only increase this Gram.

For clarity, the same estimates give the sharper source and curvature bounds needed here:

$$
\begin{aligned}
\|R_0b\|
&\le\operatorname{poly}(a,d)
 e^{-2\pi\kappa a+d\log(1+\kappa)},\\
\varepsilon:=e^{-(2\pi\kappa-6\eta)a},
\qquad
\|G^{-1/2}R_0b\|&\le\varepsilon,\\
L:=\sup_i\sup_{|t|\le s_i}
\left\|G^{-1/2}s_i^2\Phi''(x_i+t,J_i)\right\|
&\le e^{-(2\pi e_--6\eta)a}.
\end{aligned}
\tag{24}
$$

The harmless factor two in (9) is absorbed in the polynomial prefactor. The last estimate follows from the coefficient bound for \(T_a^2P\), where \(T_a=a^{-1}\partial_e-2\pi\), and (23). On the remote tail the same exponential-polynomial envelope decreases with energy. Enlarging the bulk band by one changes only a constant. All allowed segments stay in the cone.

Move the retained unit nodes by

$$
\delta_i=s_i(U^{\mathsf T}z)_i.
\tag{25}
$$

The normalized low defect map has derivative \(I\) at zero and Hessian norm at most \(L\). Indeed, the frame identity \(\|U^{\mathsf T}v\|_2=\|v\|\) bounds the sum of products of its coordinate directions. The finite-dimensional contraction therefore gives a unique local solution with

$$
R_0r=0,\qquad
z=-\zeta+q,\quad
\zeta=G^{-1/2}R_0b,\quad
\|z\|\le2\varepsilon,\quad
\|q\|\le2L\varepsilon^2.
\tag{26}
$$

This construction is uniform over every independent-cell outcome. It produces a measurable correlated rounding, since the contraction depends continuously on the finite low source vector. The final spectrum \(Q^1\) preserves positivity, integral multiplicity, spin, gap, local finiteness and all-temperature convergence. Its physical movement norm obeys

$$
\|\delta\|_2\le2s_*\varepsilon.
\tag{27}
$$

The solved block includes all angular derivatives through order \(d\).

## Complete nonlinear remainder

Define the fixed bounded projection

$$
P=I-TU^{\mathsf T}G^{-1/2}R_0
=I-TA^{\mathsf T}G^{-1}R_0.
\tag{28}
$$

It satisfies \(P^2=P\) and \(R_0P=0\). It need not be orthogonal in the trace norm.

The nonlinear spectral change is well defined in \(\mathcal H_8^*\):

$$
\sum_i\left[f(x_i+\delta_i,J_i)-f(x_i,J_i)\right]
=TU^{\mathsf T}z(f)+\mathcal N(z)(f).
\tag{29}
$$

The linear part converges by (19), and the entire Taylor remainder obeys

$$
\|\mathcal N(z)\|_8^*
\le\frac{K_2}{2}\sum_i|\delta_i|^2
\le2K_2s_*^2\varepsilon^2.
\tag{30}
$$

The quadratic bound has no factor counting the many bulk units. Combining (26)--(30) gives the exact identity

$$
r=Pb+e,\qquad
e=TU^{\mathsf T}q+\mathcal N(z),
\tag{31}
$$

and hence

$$
\|e\|_8^*
\le\left[2(K_1s_*\sqrt M+1)L+2K_2s_*^2\right]\varepsilon^2.
\tag{32}
$$

The actual capacity estimate (6) is precisely sufficient:

$$
\sqrt M\,L
\le\operatorname{poly}(a)
\exp\!\left[
\bigl(\pi(1+e_+)-2\pi e_-+6\eta\bigr)a
\right]
\le e^{7\eta a}.
\tag{33}
$$

Since \(e_+-2e_-+1=\eta/4\), the first exponent coefficient is \((6+\pi/4)\eta<7\eta\). Absorbing fixed constants with the remaining slack yields

$$
\boxed{
\|e\|_8^*
\le e^{-(4\pi\kappa-20\eta)a}
\le q_a:=e^{-3\pi\kappa a}.
}
\tag{34}
$$

Both \(R_0r\) and \(R_0Pb\) vanish, so \(R_0e=0\) exactly. This error estimate is simultaneous over the complete physical crossing space, although only the finite low block has been solved.

The full observation chart also changes little. Write \(T_z\) for (19) at the moved nodes, keeping the original scales. Equation (13) and (27) give

$$
\boxed{
\|T_z-T\|_{\ell^2\to\mathcal H_8^*}
\le K_2s_*\|\delta\|_2
\le c_*\varepsilon,\qquad c_*=2K_2s_*^2.
}
\tag{35}
$$

This is an operator bound on all physical orders, with no multiplicity loss.

## Covariance and the changing Schur complement

From (10) and (31),

$$
r=Pb_{\rm res}+P\xi+e.
\tag{36}
$$

Thus

$$
\|\mathbb Er-Pb_{\rm res}\|_8^*\le q_a.
\tag{37}
$$

The exact covariance of the linear initialized source is \(PCP^*\). For every \(f\in\mathcal H_8\),

$$
\left|
\sqrt{\operatorname{Var}r(f)}
-\sqrt{\operatorname{Var}(P\xi)(f)}
\right|
\le q_a\|f\|_8.
\tag{38}
$$

Identifying the dual Hilbert space with its Riesz space, the trace-class form is

$$
\boxed{
\|\operatorname{Cov}r-PCP^*\|_1
\le2q_a\sqrt{\operatorname{tr}(PCP^*)}+q_a^2.
}
\tag{39}
$$

Indeed, the centered remainder \(e-\mathbb Ee\) has squared Hilbert mean at most \(q_a^2\); expand the covariance and apply Cauchy--Schwarz to the two cross operators. No independence between \(e\) and \(\xi\) is assumed.

There is also a precise finite-coordinate comparison with the actual moved chart. Append any finite independent future physical list \(\Psi\) for which the full retained derivative Gram is positive. Write \(R_1\) for evaluation on that list and

$$
G_{\rm aug}
=\begin{pmatrix}G&G_{01}\\G_{10}&G_{11}\end{pmatrix},
\quad
L_1=G_{10}G^{-1},
\quad
S=G_{11}-G_{10}G^{-1}G_{01}.
\tag{40}
$$

Then

$$
R_1Pb=R_1b-L_1R_0b.
\tag{41}
$$

If \(\mu_\alpha=\mathbb E R_\alpha b\) and \(C_{\alpha\beta}\) are the blocks of the actual covariance (11), the exact projected second moment is

$$
\begin{aligned}
\mathcal D_{\rm lin}
={}&(\mu_1-L_1\mu_0)^{\mathsf T}
S^{-1}(\mu_1-L_1\mu_0)\\
&+\operatorname{tr}\!\left[
S^{-1}
\left(C_{11}-L_1C_{01}-C_{10}L_1^{\mathsf T}
+L_1C_{00}L_1^{\mathsf T}\right)
\right].
\end{aligned}
\tag{42}
$$

This is deterministic linear residualization, not a formula for a conditional probability distribution.

Let \(H_{\rm aug}\) be the trace-norm Gram of the functions \((\Phi,\Psi)\), and define the finite comparison constant

$$
\Lambda
=\left\|G_{\rm aug}^{-1/2}(R_0,R_1)\right\|_{\mathcal H_8^*\to\mathbb R^{m+\dim\Psi}}
=\sqrt{\lambda_{\max}
\left(G_{\rm aug}^{-1/2}H_{\rm aug}G_{\rm aug}^{-1/2}\right)}.
\tag{43}
$$

Put \(t=c_*\varepsilon\Lambda\). Equation (35) implies, uniformly over the random initialization, that when \(t<1\),

$$
(1-t)^2G_{\rm aug}
\le G_{\rm aug}(z)\le
(1+t)^2G_{\rm aug}.
\tag{44}
$$

Taking the infimum over old coefficients in the associated quadratic forms gives the same bounds for the moved Schur complement:

$$
(1-t)^2S\le S(z)\le(1+t)^2S.
\tag{45}
$$

Since \(R_0r=R_0e=0\), the exact next linear correction cost at the moved spectrum is
\((R_1r)^{\mathsf T}S(z)^{-1}R_1r\). Minkowski's inequality, (34), and (45) yield

$$
\boxed{
\frac{\bigl(\sqrt{\mathcal D_{\rm lin}}-q_a\Lambda\bigr)_+}{1+t}
\le
\sqrt{\mathbb E\left[(R_1r)^{\mathsf T}S(z)^{-1}R_1r\right]}
\le
\frac{\sqrt{\mathcal D_{\rm lin}}+q_a\Lambda}{1-t}.
}
\tag{46}
$$

Thus the nonlinear initialized covariance and its actual changing inverse can be compared to the fixed, exact Schur covariance with explicit errors. Replacing a random inverse Gram by an inverse expected Gram is unnecessary.

## Persistence of the radial tail frame

The optional PQR reserve can retain its full radial frame throughout this initialization. This point uses its original radial norm

$$
\|f\|_3^2=\int_0^\infty E^3|f'(E)|^2\,dE,
\tag{47}
$$

not a lower bound in the stronger all-angular norm (12).

Before a final common reduction of its scales, let \(K_0<\infty\) be its accepted radial lower-frame constant and \(C_{H,0}<\infty\) its \(C^{1,1/2}\) derivative constant. Replace every tail and spare scale by \(\tau\) times that scale, choosing \(0<\tau\le1\) so that

$$
\sqrt\tau\,C_{H,0}\sqrt{K_0}\le\frac14.
\tag{48}
$$

The original lower observation bound becomes \(\tau/\sqrt{K_0}\), while the derivative perturbation throughout a unit scaled-movement ball is at most \(\tau^{3/2}C_{H,0}\). Therefore the moved tail still satisfies

$$
\|\mathcal S_{{\rm tail},z}f\|_{\ell^2}
\ge\frac{3\tau}{4\sqrt{K_0}}\|f\|_3
\tag{49}
$$

whenever its scaled displacement has norm at most one, where \(\mathcal S_{{\rm tail},z}\) is the tail derivative observation map at the moved nodes. Equation (26) ensures this throughout the low-block correction. Adding the bulk observations only increases the sample norm.

This scale reduction does not affect (23) or any exponential estimate above, since the bulk scales remain raw. It also leaves the polynomial tail upper bound (18) valid. The number \(\tau\), the PQR onset and the eventual radial inverse constant need not be effective uniformly in the input.

## Scope

The construction is on one actual canonical input and one deterministic reserve. It produces actual correlated integral spectra, solves a physical block of order proportional to \(a\), preserves a radial tail frame when included, and controls the complete all-angular nonlinear source error and the changing observation chart. It removes the already-solved low modes from both source and error exactly.

What remains unproved is smallness of (42), uniformly over all future constraints, together with a usable bound on the corresponding inverse comparisons. The oblique projection \(P\) can have a large trace-norm operator norm. An exponentially small additive error in that norm does not by itself imply a small inverse-Schur error when \(\Lambda\) grows. The retained PQR corridor also supplies no full angular lower frame bound. These are explicit remaining estimates; no exact canonical integerization or value of \(\gamma_{\mathbb Z}\) follows from this finite initialization theorem.
