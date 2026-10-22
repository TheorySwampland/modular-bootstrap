# Adjacent total-source control

This note turns a measured **total nearby CDF source** into a quantitative nonlinear correction of a whole growing physical block. The source need not be fresh, and its old coordinates need not vanish. The result bounds the full inverse-Gram cost, hence both the old cost and the old/new Schur innovation together.

The actual occupied-node matrix is the one already proved in [boundary-capacity.md](boundary-capacity.md), with its central-region counterpart in [hot-local-capacity.md](hot-local-capacity.md). The new achieved hypothesis is an explicit bound on the actual local source extension in terms of its total nearby CDF, including its endpoint. This replaces the unproved inherited-source norm hypothesis for the particular sources covered here.

The theorem is local. If the complete inherited source has contributions outside the specified neighborhood, they cannot be discarded. A radial tiling may apply the theorem to increments whose other contributions already annihilate the requested block; the evolving source and order-raising step still require separate bookkeeping.

## Actual control patch

Fix a canonical input at charge parameter \(a\), with a common positive gap. Work at sufficiently large energy \(R\), and put

\[
A=\sqrt{aR},\qquad
1\le M\le A/200,\qquad W=16M+14.
\tag{1}
\]

Use one of the actual occupied patches from the boundary-capacity theorem: \(M+1\) consecutive spin rows and \(M+1\) separated energy windows inside \([R,R+W]\), all at distance at least \(D_0(a)\) from the physical spin boundary. Previous bounded movements of the selected unit labels are permitted as in that theorem. Put \(J_*=\max |J|\) over the selected rows and require \(R-J_*\ge D_*=D_0+32\).

The rows may be in the bulk, and a same-sign block need not satisfy \(J_*\ge R/2\). The proof of the boundary-capacity matrix theorem uses only the occupied-window theorem, separation of the energy windows, the consecutive spin grid, and \(H(E,J)\ge H(R,J_*)\) for \(E\ge R\), \(|J|\le J_*\). Each of these remains valid here, with exactly the same interpolation constants. Thus the matrix estimate below holds for every such block, including a block meeting spin zero.

Let \(X_i,J_i\) be the current actual unit control labels. Set

\[
x=(E-R)/W,\qquad j\in\{0,1/M,\ldots,1\},
\qquad
H(E,J)=\pi\sqrt a\,[\sqrt{E+J}+\sqrt{E-J}],
\]

and let \(v(x,j)\) contain all monomials of bidegree at most \((M,M)\). Freeze

\[
\omega_i=e^{-H(X_i,J_i)},\qquad
\mathsf H=\sum_i\omega_i v_i v_i^{\mathsf T}.
\]

The achieved actual matrix estimate is

\[
\lambda_{\min}(\mathsf H)
\ge\frac{c_{a,g}}{R(M+1)^2}
e^{H_0-15M},
\qquad H_0=H(R,J_*)\ge\pi\sqrt2\,A.
\tag{2}
\]

All control labels have \(H(X_i,J_i)\ge H_0\). The frozen weights are not differentiated during an update.

We also need an actual upper count in each constant-width occupied window. If \(H_k\) is its central action and \(M_k\) its actual unit-label count, then

\[
M_k\le\operatorname{poly}_{a,g}(R)e^{2H_k+O_a(1)},
\qquad
H_k-H_0\le C_a(M+1).
\tag{3}
\]

The first inequality follows directly from the unequal-temperature canonical cap. At a window center \((z,J)\), choose \(p=\sqrt{a/(z+J)}\), \(q=\sqrt{a/(z-J)}\). The Boltzmann exponent at the center and the transformed vacuum exponent both equal \(H(z,J)\). A constant-width window therefore has mass at most a polynomial times \(e^{2H(z,J)}\). The quantile CDF error changes its count by at most two; previous movements bounded by one only enlarge the window by a constant. The second inequality follows from bounded first derivatives of \(H\) at distance at least \(D_0\) from the spin edge. Thus (3) concerns the same actual labels as (2).

## Measured total source

Fix one thermal rate

\[
1\le\lambda\le2\pi.
\]

The complete self-dual germ uses \(\lambda=2\pi\); the complete order-three elliptic germ uses \(\lambda=\pi\sqrt3\). Old and new coordinates below are taken from one such chosen germ. Simultaneous finite conditions at different thermal rates are not silently included.

Let \(\sigma\) be a signed source on the selected spin rows, supported in

\[
I=[R-d,R+W+d],\qquad d\ge0.
\tag{4}
\]

It may be the full current discrepancy in the requested block, including all previous local movements and the newly rounded prefix. Alternatively, it may be an increment when every other contribution already annihilates that block. In either use, the moment vector below must equal the **actual total target** for the correction.

Write \(U_J(E)=\sigma_J([R-d,E])\), and define

\[
\mathcal B=
\sum_J\left[
|U_J(R+W+d)|+\int_{R-d}^{R+W+d}|U_J(E)|\,dE
\right].
\tag{5}
\]

The endpoint is necessary unless the source has zero mass separately on every selected row. Define the effective adjacent-source size

\[
\boxed{
\mathcal A_\sigma=
\mathcal B\,e^{\lambda d}(1+d/W)^M.
}
\tag{6}
\]

For

\[
b_\sigma=\int e^{-\lambda E}v(x,j)\,d\sigma(E,J),
\]

finite-interval integration by parts gives the achieved source bound

\[
\boxed{
\|b_\sigma\|\le C(M+1)e^{-\lambda R}\mathcal A_\sigma.
}
\tag{7}
\]

Indeed, on the source interval, \(\|v\|\le(M+1)(1+d/W)^M\). The derivative matrix is

\[
T=-\lambda I+W^{-1}D_x,
\qquad\|D_x\|\le M,\qquad M/W\le1/16.
\tag{8}
\]

Thus \(T\) and \(T^{-1}\) have uniform bounds, and the derivative of the thermal feature is bounded by the same expression times a constant. The lowest source energy contributes exactly the factor \(e^{\lambda d}\). This proves (7) without replacing the total source by a fresh-cell surrogate.

The minimum extension norm of the actual crossing functional to the local thermal-polynomial space is at most the right side of (7). For elliptic jets, the spin sign is represented exactly on the \(M+1\) selected rows; coefficient conditioning of that representation need not be estimated because the stronger thermal-polynomial correction below is exact.

## Exact nonlinear correction

Use the actual frozen-label velocity

\[
\delta_i(z)=e^{\lambda X_i}\omega_i
v_i^{\mathsf T}\mathsf H^{-1/2}z.
\tag{9}
\]

The derivative of the moment map, normalized by \(\mathsf H^{-1/2}T^{-1}\), is the identity. Its source norm is

\[
s=\|\mathsf H^{-1/2}T^{-1}b_\sigma\|.
\]

The same exact whitening and Hessian calculation as in boundary-capacity applies to this arbitrary target. Combining (2), (7), and

\[
\max_i e^{\lambda X_i}\omega_i
\le e^{\lambda(R+W)-H_0}
\]

gives both the maximum-movement product and the normalized-curvature product bounded by

\[
\boxed{
\mathcal E=
C_{a,g}\,R(M+1)^6\,
\mathcal A_\sigma
\exp[-2H_0+\lambda W+15M].
}
\tag{10}
\]

The displayed polynomial is harmless slack; the estimate uses only one inverse-matrix loss. The source factor \(e^{-\lambda R}\) cancels the physical velocity factor \(e^{\lambda R}\).

Choose the constant in (10) to include the unit-neighborhood Hessian bound. If \(\mathcal E\) is below a fixed sufficiently small constant and the remaining physical movement margin exceeds \(2\mathcal E\), the normalized contraction theorem supplies an exact correction with

\[
\boxed{\max_i|\delta_i|\le2\mathcal E.}
\tag{11}
\]

The update changes the thermal-polynomial vector by \(-b_\sigma\). Therefore it corrects every requested old and new physical coordinate through degree \(M\), including a nonzero old source. Integer multiplicities and spins are unchanged. The occupied patch and the movement margin ensure the original gap and uncensored support remain valid.

The theorem is finite-dimensional and finite-stage. Matching all thermal moments to a nonintegral reference in an infinite limit is not proposed; a crossing-only use may take a smaller target subspace and its minimum extension.

## Full inverse-source cost

The result also bounds a physical source-and-response cost, rather than only the size of coefficients. Give each actual unit label in window \(k\) the natural column weight

\[
\eta_i=M_k^{-1}.
\]

Let \(\Phi\) be any independent requested physical subvector in the chosen germ through degree \(M\), and let

\[
\mathsf G=\sum_i\eta_i\Phi_i'\Phi_i'^{\mathsf T},
\qquad b=\sigma(\Phi).
\]

The linear version of (9) is an actual control realizing \(-b\). Its weighted squared cost bounds the minimum:

\[
b^{\mathsf T}\mathsf G^{-1}b
\le\sum_i\frac{\delta_{i,\rm lin}^2}{\eta_i}.
\tag{12}
\]

On window \(k\), the explicit velocity, (2), and (7) imply

\[
|\delta_{i,\rm lin}|
\le\operatorname{poly}_{a,g}(R,M)\mathcal A_\sigma
e^{\lambda W+15M-H_k-H_0}.
\]

There are \(M_k\) unit labels in that window, and \(\eta_i^{-1}=M_k\). Applying the actual count bound (3) gives

\[
M_k\sum_{i\in k}\delta_{i,\rm lin}^2
\le\operatorname{poly}_{a,g}(R,M)\mathcal A_\sigma^2
e^{2\lambda W+30M+2(H_k-H_0)}.
\]

Summing the polynomially many windows proves

\[
\boxed{
\sqrt{b^{\mathsf T}\mathsf G^{-1}b}
\le\operatorname{poly}_{a,g}(R,M)
\mathcal B\,
\exp\left[\lambda d+M\log(1+d/W)+C_a(M+1)\right].
}
\tag{13}
\]

The Cardy factor has canceled from the source cost. This is an upper bound for the full actual inverse Gram, obtained by a feasible control; it does not assume a lower bound for a protected Schur matrix.

In particular, for any old/new split,

\[
b^{\mathsf T}\mathsf G^{-1}b
=b_0^{\mathsf T}\mathsf G_{00}^{-1}b_0
+(b_1-\mathsf G_{10}\mathsf G_{00}^{-1}b_0)^{\mathsf T}
\mathsf S^{-1}
(b_1-\mathsf G_{10}\mathsf G_{00}^{-1}b_0)
\tag{14}
\]

is controlled by (13). The old source is retained. No separate estimate of \(b_1\) is substituted for the innovation.

The same window calculation bounds the total transport of the nonlinear correction:

\[
\boxed{
\sum_i|\delta_i|
\le\operatorname{poly}_{a,g}(R,M)
\mathcal B\,
e^{\lambda d+M\log(1+d/W)+C_a(M+1)}.
}
\tag{15}
\]

## Uniform fixed-order specialization

For radial patching, fix an integer order \(K\ge1\), a unit-cell hull bound \(D_h\), and a source lower edge \(r\). Use \(K+1\) consecutive rows with \(J_*\le r+K\), and put

\[
U=r+K+D_*,\qquad W=16K+14,\qquad
L=32(K+1)+2D_*+2D_h.
\tag{16}
\]

Suppose the source is a fresh subcollection of complete original unit cells on these rows with support in \([r,r+L+D_h]\). Its per-row CDF discrepancy is bounded by one, so

\[
\mathcal B\le(K+1)(L+D_h+1).
\]

Apply the theorem with donor base \(R=U\), order \(M=K\), and

\[
d=\max\{U-r,\ r+L+D_h-U-W,\ 0\}=O_a(K+1).
\]

Here \(D_*\) and \(D_h\) are fixed at the chosen charge. Equations (6), (10), and (15), together with \(H_0\ge\pi\sqrt{2aU}\), give constants \(A_{a,g},C_a\) and an absolute fixed exponent \(p\), independent of \(K\), for which

\[
\boxed{
\begin{aligned}
\max_i|\delta_i|
&\le A_{a,g}(1+r)^p
\exp[-2\pi\sqrt{2ar}+C_a(K+1)],\\
\sum_i|\delta_i|
&\le A_{a,g}(1+r)^p\exp[C_a(K+1)].
\end{aligned}}
\tag{17}
\]

These hold when \(r\) is sufficiently large for \(K\le\sqrt{aU}/200\), the smallness condition (10), and the physical movement margin. The polynomial degrees in (2), (3), (7), and the window sum are fixed; factors polynomial in \(K\) are absorbed using \(K\le\sqrt{aU}/200\), while \(U=r+O_a(K+1)\). This is why \(p\) is independent of the fixed order. The full inverse-source cost has the same upper bound as the second line.

The estimate also applies to a nonfresh total source with the same support and the displayed bound on \(\mathcal B\). Contributions from earlier patches may be omitted only if they annihilate the complete block currently being corrected.

## Affordable growing regime

At fixed charge, suppose the actual total local source obeys

\[
\log(1+\mathcal B)=o(\sqrt R),\qquad
d=o(\sqrt R),\qquad
M=o(\sqrt R),\qquad M\to\infty.
\tag{18}
\]

Since \(W\ge16M\),

\[
M\log(1+d/W)\le d/16.
\]

Equations (10) and (13) then give

\[
\max_i|\delta_i|\le e^{-2\pi\sqrt{2aR}+o(\sqrt R)},
\qquad
\sqrt{b^{\mathsf T}\mathsf G^{-1}b}
+\sum_i|\delta_i|\le e^{o(\sqrt R)}.
\tag{19}
\]

Thus an actual nearby total source with the measured CDF budget (18) can be corrected in a whole growing complete-germ block, with curvature controlled and summably small movements on the usual sufficiently sparse energy schedules. For \(d=O_a(M+1)\) and polynomial \(\mathcal B\), the cost in (13) is \(\operatorname{poly}(R,M)e^{C_aM}\), which is convenient for radial patching at fixed old degree.

What has been achieved is the source-dependent full-block estimate (13) under an independently checkable actual CDF localization condition. A proof that a proposed order-raising cascade always has such a representation, with the required budget, is still missing. Contributions outside the patch must either already annihilate the full requested block or be included through an additional proved control step.
