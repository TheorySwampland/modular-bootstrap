# Spectral initialization in the full compensation box

The entire dangerous block of the relative polynomial model admits a concrete amplitude-capacity test. Let \(\mathcal K_a\) be the minimum weighted quadratic cost of matching its source moments on the target. The least required enlargement \(\mathcal A_a\) of the pointwise compensation box satisfies

$$
\boxed{
\sqrt{\frac{\mathcal K_a}{\operatorname{vol}_\omega(T_a)}}
\le \mathcal A_a
\le \sqrt{C a(N+1)^2\mathcal K_a}.
}
\tag{1}
$$

Thus \(\log\mathcal A_a=\tfrac12\log\mathcal K_a+O(\log a)\). The constants do not contain a small spectral eigenvalue or the condition number of the target Gram matrix. A negative exponential rate for \(\mathcal K_a\) produces an explicit admissible compensator that cancels the whole dangerous block. The remaining actual inverse root energy then has rate at most \(7.1494983057\ldots\), below the required \(7.5398223686\ldots\).

The value of \(\mathcal K_a\) is not estimated here. In particular, this note does not assert that the current box has sufficient capacity. Its new ingredient is the polynomial comparison (1), a matched Riesz construction for the complete block, and a finite-switch realization of the full box. These concern a source chosen anew; they do not reuse the [failed fixed Padé source](pade-collar-obstruction.md).

The companion [weighted polynomial capacity theorem](weighted-box-capacity.md) evaluates a sharp capacity threshold for the concrete module \(q_\beta p\). It provides an analytic benchmark for the target geometry; that module has not been identified with the spectral block used here.

The [entry](../ENTRY.md) was read in full. The operator approximation is the [relative cosine model](relative-cosine-model.md). The target box is the one in [window transport](window-transport.md), and the uniform inner estimate is [the complete interior bound](interior-source-bound.md). All integer-spin, arithmetic, and scalar rank terms are retained.

## Source and target

Fix

$$
\begin{gathered}
\beta=.36,\quad \kappa=.15,\quad s=.23,\quad z=.28,
\quad B=\beta a,\quad C=.281a,\quad N=\lceil35B\rceil,\\
T_a=\{(E,J):sa<E<za,\ J\in\mathbb Z,\ |J|\le\kappa a\},\\
H_{a,J}(E)=\epsilon(a+E+1)^{-10}
\exp\!\left(2\pi\sqrt{a(E+J)}+2\pi\sqrt{a(E-J)}\right),\\
\nu_{M,w}=-\mu^{\rm MWK}_{0<E\le\kappa a}
+M\delta_{(\kappa a,0)}+w\,d\omega,
\qquad \operatorname{supp}w\subset T_a.
\end{gathered}
\tag{2}
$$

The full box is \(|w|\le H_a\); no transport formula or sign restriction is imposed on \(w\). A fixed smaller box \(|w|\le\theta H_a\), \(0<\theta<1\), changes none of the exponential conclusions below.

The multiplicity may first range over \(1\le M\le M_{\max}(a)\), where \(M_{\max}\) is an integer and

$$
M_{\max}(a)\le\operatorname{poly}(a)e^{4\pi\sqrt\kappa\,a}.
\tag{3}
$$

All statements also apply to any fixed multiplicity in that interval. Every source row has a nonempty target interval, separated from its physical edge by \((s-\kappa)a\).

Uniformly over this box and multiplicity interval,

$$
\|\nu_{M,w}\|_{\rm TV}
\le\exp[(4\pi\sqrt z+o(1))a],
\qquad 4\pi\sqrt z=6.649498305652\ldots .
\tag{4}
$$

The proof uses the complete MWK variation bound and the displayed pointwise envelope, not cancellation in a particular transport. The target reference volume is

$$
\operatorname{vol}_\omega(T_a)=O(a).
\tag{5}
$$

Indeed, there are \(O(a)\) rows and \(d\omega_J=dE/\sqrt{E^2-J^2}\) has uniformly bounded mass on each target interval. On the scalar row it is \(dE/E\).

## Complete finite dangerous block

Let \(P_N=I+R^{[N]}\) be the symmetric relative cosine model on \(\Omega_B\). Its finite matrix \(\mathsf M_N\) acts on the rowwise polynomial space \(\mathcal V_{B,N}\) of the relative-model note. On a nonzero row this space consists of polynomials of degree at most \(N\); on the scalar row it is

$$
\operatorname{span}\{\sqrt E,E,E^2,\ldots,E^N\}.
\tag{6}
$$

The orthogonal complement sees the identity. Choose an orthonormal real basis \(e_1,\ldots,e_d\) of the complete spectral subspace

$$
\mathbf1_{(0,e^{-a}]}(\mathsf M_N),
\qquad \mathsf M_Ne_i=\lambda_i e_i.
\tag{7}
$$

Its dimension is at most \(18.144a^2+O(a)\). These are the actual eigenvectors of the complete finite matrix, not an assumed derivative or angular frame.

Put \(\mathbf e(E,J)=(e_1(E,J),\ldots,e_d(E,J))^T\). For a finite measure \(\nu\) supported in the physical band, symmetry and the eigenvalue equation give the exact identity

$$
\langle e_i,R^{[N]}\nu\rangle
=(\lambda_i-1)\int e_i\,d\nu.
\tag{8}
$$

The integral is a measure pairing; no Hilbert norm is assigned to the atomic source. Consequently the entire block (7) is canceled exactly when

$$
\int_{T_a}\mathbf e(E,J)w_J(E)\,d\omega_J(E)
=-\mathbf t(M),
\qquad
\mathbf t(M)=\int\mathbf e\,d\nu_{M,0}.
\tag{9}
$$

The small \(\lambda_i\) do not appear in these interpolation constraints.

## Target Gram and matched Riesz control

Define the positive semidefinite target matrix

$$
\mathsf G_a=
\sum_{|J|\le\kappa a}\int_{sa}^{za}
H_{a,J}(E)^2\mathbf e(E,J)\mathbf e(E,J)^T\,d\omega_J(E).
\tag{10}
$$

The source vector always lies in its range:

$$
\mathbf t(M)\in\operatorname{ran}\mathsf G_a.
\tag{11}
$$

To see this, let \(v\in\ker\mathsf G_a\). The row function \(v^T\mathbf e(E,J)\) vanishes almost everywhere on each open target interval. It is a polynomial on every nonzero row and a polynomial plus a multiple of \(\sqrt E\) on the scalar row. Analytic continuation along \(E>0\) makes it zero on the entire corresponding source row, including the scalar gap atom. Hence \(v^T\mathbf t(M)=0\). This also handles eigenvectors whose restriction to every source row is zero.

Set

$$
\mathcal K_a(M)=\mathbf t(M)^T\mathsf G_a^\dagger\mathbf t(M),
\qquad
w_M^{\rm R}(E,J)=
-H_{a,J}(E)^2\mathbf e(E,J)^T\mathsf G_a^\dagger\mathbf t(M).
\tag{12}
$$

Here \(\dagger\) denotes the Moore–Penrose inverse on the range. Equations (10)–(11) prove that \(w_M^{\rm R}\) satisfies every constraint in (9). Moreover,

$$
\int_{T_a}\left|\frac{w_M^{\rm R}}{H_a}\right|^2d\omega
=\mathcal K_a(M).
\tag{13}
$$

It is the minimum possible value of this integral among all controls satisfying (9): subtract (12) from any other feasible control and use orthogonality to the span of \(H_a\mathbf e\) in \(L^2(T_a,d\omega)\).

Precisely, the amplitude in (1) is \(\mathcal A_a(M)=\inf\{\|w/H_a\|_\infty:w\text{ satisfies (9)}\}\). The logarithmic comparison is asserted when \(\mathcal K_a(M)>0\); if the cost is zero, both quantities are zero and the zero control suffices.

The source dependence is explicit and quadratic. If \(\mathbf t(M)=\mathbf t_0+M\mathbf u\), minimize (12) over the multiplicity interval by clipping

$$
M_{\rm R}=-
\frac{\mathbf u^T\mathsf G_a^\dagger\mathbf t_0}
{\mathbf u^T\mathsf G_a^\dagger\mathbf u}
\tag{14}
$$

to that interval. If the denominator is zero, compatibility implies \(\mathbf u=0\), and the cost is independent of \(M\).

## Polynomial amplitude loss

There is a constant independent of \(a,N,J\) and of the polynomial coefficients such that every row function \(p_J\) from (6) or its nonzero-row counterpart obeys

$$
\boxed{
\|H_{a,J}p_J\|_{L^\infty(sa,za)}^2
\le C a(N+1)^2
\int_{sa}^{za}|H_{a,J}p_J|^2\,d\omega_J.
}
\tag{15}
$$

Here is a local proof. On a unit energy interval in the target,

$$
|\partial_E\log H_{a,J}(E)|\le C_0,
\tag{16}
$$

uniformly in \(|J|\le\kappa a\), because \(s>\kappa\). At a maximum point of \(|Hp|\), take a one-sided or two-sided unit interval contained in the target. The weight changes by at most a fixed factor there. The polynomial Markov inequality bounds \(|p'|\) by \(C(N+1)^2\) times that local polynomial supremum. For the scalar function, use \(t=\sqrt E\), where it becomes a polynomial of degree at most \(2N\); converting the local interval and derivative back to \(E\) gives the same bound. Thus \(|Hp|\) stays at least half its maximum on a subinterval of length \(c(N+1)^{-2}\). Since \(d\omega_J\ge dE/(za)\), integration proves (15).

Apply (15) to the polynomial factor in (12), and use (13). It follows that

$$
\left\|\frac{w_M^{\rm R}}{H_a}\right\|_\infty^2
\le C a(N+1)^2\mathcal K_a(M).
\tag{17}
$$

Conversely, any feasible control with \(\|w/H_a\|_\infty\le A\) has weighted quadratic cost at most \(A^2\operatorname{vol}_\omega(T_a)\). Minimality in (13) proves the lower inequality in (1). This establishes both bounds without estimating \(\mathsf G_a^{-1}\) separately.

For example, if some allowed real multiplicity satisfies

$$
\limsup_{a\to\infty}\frac1a\log\mathcal K_a(M)<0,
\tag{18}
$$

then (12) lies in any fixed smaller box \(\theta H_a\) for all sufficiently large \(a\). It cancels the whole block (7). If instead the minimum of \(\mathcal K_a(M)\) has a strictly positive lower exponential rate, (1) excludes exact cancellation of that block by the box. This latter conclusion does not exclude a successful initialization with a nonzero residual in that block.

## Actual inverse energy and integer multiplicity

For a control satisfying (18), the finite source has no component in (7). The remaining finite inverse norm satisfies

$$
\mathcal E_N(\nu_{M,w})
\le e^{a/2}\|R^{[N]}\nu_{M,w}\|
\le\exp[(4\pi\sqrt z+\tfrac12+o(1))a].
\tag{19}
$$

The last inequality is uniform over the whole box. The complete physical kernel has polynomial column norm, and the source-tail estimate in the relative-model note transfers that bound to \(R^{[N]}\).

The same note gives, uniformly over these sources,

$$
\epsilon_a\le e^{-(.6129601259+o(1))a},
\qquad
\eta_a\le e^{-(5.8636780916+o(1))a},
\tag{20}
$$

and

$$
\mathcal F_B(\nu):=\|P_B^{-1/2}(R\nu)|_{\Omega_B}\|
\le\sqrt{1+\epsilon_a}\,\mathcal E_N(\nu)+\eta_a.
\tag{21}
$$

Thus (18) implies

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\mathcal F_B(\nu_{M,w})
\le7.149498305652\ldots
<4\pi\sqrt\beta.
}
\tag{22}
$$

Round the real \(M\) to an integer in the allowed integer-ended interval, leaving \(w\) fixed. The change is at most one scalar gap atom. The accepted complete directional column estimate gives its actual inverse root-energy rate

$$
4\pi\sqrt{\beta(\beta-\kappa)}
=3.455180673070\ldots .
\tag{23}
$$

The triangle inequality therefore preserves (22). No fine divisibility or exponentially accurate choice of an integer multiplicity is required.

## Exact finite optimization of the full box

When exact block cancellation is too costly, residual energy should be optimized directly. This can also be done without an uncontrolled continuum discretization.

Use the finite inner and collar blocks \(\mathsf A_N,\mathsf D_N,\mathsf S_N\) from [relative collar stability](relative-collar-stability.md). For each physical source point \(x\), form its exact finite screened column

$$
\mathbf k_N(x)=\mathsf S_N^{-1/2}
\left[\mathbf b_X(x)-\mathsf D_N^T\mathsf A_N^{-1}\mathbf b_I(x)\right].
\tag{24}
$$

Here \(\mathbf b_I(x),\mathbf b_X(x)\) are the finite coordinates of \(R^{[N]}(\cdot,x)\). Define \(\mathbf a=-\int\mathbf k_N\,d\mu^{\rm MWK}_{\le\kappa a}\) and \(\mathbf b=\mathbf k_N(\kappa a,0)\). The full-box finite optimum is the concrete convex problem

$$
\mathfrak g_a=
\min_{\substack{1\le M\le M_{\max}\\ |w|\le H_a}}
\left\|\mathbf a+M\mathbf b+
\int_{T_a}\mathbf k_N(x)w(x)\,d\omega(x)\right\|_2.
\tag{25}
$$

Its exact finite-dimensional dual is

$$
\boxed{
\mathfrak g_a=
\max_{\|v\|_2\le1}
\left[
v^T\mathbf a+
\min\{v^T\mathbf b,M_{\max}v^T\mathbf b\}
-\int_{T_a}H_a(x)|v^T\mathbf k_N(x)|\,d\omega(x)
\right].
}
\tag{26}
$$

This follows by separating the compact convex set of source vectors from the open ball of smaller radius, or by the Euclidean norm duality and compact convex minimax. A dual vector evaluates the entire pointwise box; it is not a test on a sampled set of target energies.

Every row function \(v^T\mathbf k_N(E,J)\) is a degree-\(N\) polynomial, with the additional \(\sqrt E\) term on the scalar row. Hence the integral in (26) is computable by isolating finitely many real polynomial roots and integrating \(H_a\) times signed polynomials on the intervening intervals. On the scalar row substitute \(t=\sqrt E\). This is an exact integral description of the convex support function, not a finite point fit.

There is a corresponding finite-switch primal realization. Any vector of moments of a control \(|w_J|\le H_{a,J}\) on one row can be realized by a control taking only the values \(\pm H_{a,J}\), with at most \(N+1\) switches. To prove this, preserve the \(N+1\) relevant row moments and maximize one additional moment, using \(E^{N+1}\). The resulting point is on the boundary of the compact \((N+2)\)-dimensional moment body. A supporting nonzero linear combination of those functions is maximized uniquely, up to its zero set, by its sign. The monomials, or the ordered scalar powers \(E^{1/2},E,\ldots,E^{N+1}\), form a Chebyshev system on the positive interval: division by the lowest power and Rolle's theorem prove that a nonzero combination has at most \(N+1\) zeros. This gives the stated control and switch count.

Applying this replacement row by row preserves the complete source vector of \(R^{[N]}\), so it preserves (25) exactly. Therefore an optimizer can be realized with at most

$$
(2\kappa a+1)(N+1)=3.78a^2+O(a)
\tag{27}
$$

switches in total. Spin symmetry permits the same profile on \(J\) and \(-J\), halving the leading count. There is no mesh whose spacing must resolve the smallest eigenvalue. The actual continuum source error of this replacement remains bounded by twice the uniform \(\eta_a\) in (20).

Finally, the complete inner bound is uniform over (2)–(3):

$$
\mathcal F_C(\nu_{M,w})
\le e^{(7.530966936497\ldots+o(1))a}=:U_a.
\tag{28}
$$

Together with relative collar stability, this gives a uniform screened source error \(\delta_a\) of rate at most \(6.918006810590\ldots\). If \(\mathfrak f_a\) is the infimum of the actual full inverse norm over the same box and integer multiplicities, then

$$
\begin{aligned}
\mathfrak f_a
&\ge\max\{0,\sqrt{1-\epsilon_a}\,\mathfrak g_a-\delta_a\},\\
\mathfrak f_a
&\le
\sqrt{U_a^2+
\left(\sqrt{1+\epsilon_a}\,\mathfrak g_a+\delta_a\right)^2}
+e^{(3.455180673071+o(1))a}.
\end{aligned}
\tag{29}
$$

The upper inequality uses a real minimizer of (25), its finite-switch realization, and integer rounding. Thus a strict margin below \(4\pi\sqrt\beta\) for (25) is equivalent to one for the optimal actual continuum source in this box. Unlike a fixed-source contraction, (25) synthesizes the compensator and can return either a feasible source or the full-box separator (26).

The unresolved numerical or analytic quantity is now a target capacity, not the already excluded fixed Padé contraction. The matched Riesz cost (12) gives a constructive sufficient route with the sharp exponential amplitude comparison (1); the exact convex problem (25) retains successful solutions that leave a small dangerous-block residual.
