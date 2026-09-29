# Compact tangent obstruction for direct integerization

Status: derived on 2026-09-29 and [independently reviewed](compact-tangent-review.md), including a separate check of the changing-candidate rank bound. This is a narrow necessary condition on one proposed direct construction mechanism. It neither excludes target spectra nor supplies a bound on κ.

The [fixed-a compactness criterion](../../output/integer-compactness.md) permits the finite integer spectrum to change completely at every stage. One tempting strengthening would start with a thermally convergent integer spectrum, round or otherwise perturb its data, and use a single bounded inverse for energy motion to cancel every modular residual. A stage-independent inverse in a fixed compact supremum norm cannot exist when it is asked to correct arbitrary independent residual coordinates. The obstruction is already present before positivity, purity, or integrality constraints are imposed on the infinitesimal motion.

## Energy motion

Let a candidate primary measure be

\[
\mu=\sum_{j\ge1}d_j\delta_{(E_j,J_j)},\qquad
E_j\ge b>0,\quad |J_j|\le E_j,\quad d_j\in\mathbb Z_{>0},
\]

with \(\sum_jd_je^{-2\pi tE_j}<\infty\) for every \(t>0\). Combining coincident points is optional. No modularity of μ is assumed. Let K be a compact subset of the upper half-plane, and put

\[
s=\min_{z\in K}\min(\operatorname{Im}z,\operatorname{Im}(-1/z))>0,
\quad
C_K=2\pi\max_{z\in K}
\left[(\operatorname{Im}z)^{3/2}+
(\operatorname{Im}(-1/z))^{3/2}\right].
\]

Using the crossing kernel \(k_z(E,J)=\sqrt y e^{-2\pi yE+2\pi ixJ}-\sqrt{y'}e^{-2\pi y'E+2\pi ix'J}\), where \(z'=x'+iy'=-1/z\), gives

\[
|\partial_E k_z(E,J)|\le C_K e^{-2\pi sE}.
\tag{1}
\]

For bounded energy displacements \(u=(u_j)\in\ell^\infty\), the derivative of the crossing map is

\[
Lu(z)=\sum_jd_ju_j\partial_Ek_z(E_j,J_j),\qquad z\in K.
\tag{2}
\]

The derivative is a Fréchet derivative for the map obtained by shifting each energy by \(u_j\), for \(\|u\|_\infty\) in any fixed bounded interval. Indeed, the first and second energy derivatives of the kernels have uniform summable majorants on K after multiplying by the bounded shift factor. This analytic extension can be considered even at a pure-cone boundary; forbidding inadmissible shifts only reduces the available directions.

Equation (1) shows that the column norms are summable:

\[
\sum_j\|d_j\partial_E k_\cdot(E_j,J_j)\|_{C(K)}
\le C_KP_\mu(s)<\infty.
\tag{3}
\]

Consequently L is a norm limit of finite-rank maps from \(\ell^\infty\) to \(C(K;\mathbb C)\), viewed as real Banach spaces. It is compact.

The same conclusion holds for motions \(u_j=w_jv_j\), \(\|v\|_\infty<\infty\), whenever \(\sum_jd_jw_je^{-2\pi sE_j}<\infty\). In particular, polynomial capacities in E satisfy this condition. Fréchet differentiability of the full nonlinear map additionally requires the corresponding shifted first and second derivative majorants; bounded capacities suffice, and capacities at most proportional to E suffice in a sufficiently small parameter ball. The compactness assertion for the displayed linear operator needs only the weighted first-derivative summability.

## Uniform inverse obstruction

Let Y be any infinite-dimensional closed subspace of \(C(K;\mathbb C)\). There is no bounded linear map \(B:Y\to\ell^\infty\) with \(LB=\operatorname{id}_Y\). Such an identity would make the unit ball of Y relatively compact, contradicting infinite dimensionality. The conclusion remains valid if B takes values in a closed subspace of the allowed displacement sequences.

A finite version makes the loss quantitative. Retain any r displacement columns and let

\[
\varepsilon_r=\sum_{j>r}d_jw_j
\|\partial_Ek_\cdot(E_j,J_j)\|_{C(K)}.
\]

Let \(A_m:\ell^\infty\to\mathbb R^m\) record m real or imaginary crossing evaluations at points in K, with the output norm \(\|\cdot\|_\infty\). Suppose \(m>r\) and \(B_m\) is any linear right inverse. Then

\[
\boxed{\ \|B_m\|\ge\varepsilon_r^{-1}.\ }
\tag{4}
\]

When \(\varepsilon_r=0\), a right inverse does not exist. To prove (4), write \(A_m=A_m^{(r)}+T_m^{(r)}\), with \(\operatorname{rank}A_m^{(r)}\le r\) and \(\|T_m^{(r)}\|\le\varepsilon_r\). There is a real row vector λ annihilating \(A_m^{(r)}\), normalized by \(\|\lambda\|_1=1\). Choose \(y\in\mathbb R^m\) with \(\|y\|_\infty=1\) and \(\lambda y=1\). Then

\[
1=\lambda A_mB_my
=\lambda T_m^{(r)}B_my
\le\varepsilon_r\|B_m\|.
\]

Thus whenever progressively larger independent sample systems are solvable, their minimum right-inverse norm diverges. This statement uses one fixed candidate and its fixed displacement capacities; changing the entire spectrum with m changes the operator and is not covered.

For an energy cutoff L, retain every adjustable point with \(E_j\le L\), and call their number r(L). Thermal convergence implies that r(L) is finite. If

\[
P_w(s/2)=\sum_jd_jw_je^{-\pi sE_j}<\infty,
\]

then

\[
\varepsilon_{r(L)}\le C_KP_w(s/2)e^{-\pi sL}.
\]

Any right inverse for \(m>r(L)\) independent sample equations therefore has

\[
\|B_m\|\ge\frac{e^{\pi sL}}{C_KP_w(s/2)}.
\tag{5}
\]

The bounds count independently adjustable energies. Expanding a repeated atom into unit atoms gives repeated first-derivative columns, so the rank can be substantially smaller than that count; this only strengthens the obstruction.

## Varying candidate

The fixed-operator argument alone allows the entire spectrum to change with stage. Thermal coercivity gives a stronger result which still applies to that freedom, provided the allowed energy displacement per atom stays uniformly bounded.

Let \(\mu_n\) be integer candidate spectra, and suppose \(P_{\mu_n}(t)\le M_t\) for some \(0<t<s\), uniformly over the stages under consideration. Let each displacement capacity satisfy \(0\le w_j\le W\), with \(W>0\). At an energy cutoff H, integrality bounds the number of adjustable points below H, counting every state separately if desired, by

\[
r_n(H)\le M_t e^{2\pi tH}.
\]

The omitted derivative columns obey

\[
\varepsilon_n(H)\le C_KWM_t e^{-2\pi(s-t)H}.
\]

For an m-dimensional system of real or imaginary evaluations in K, choose

\[
H=\frac{\log((m-1)/M_t)}{2\pi t}.
\]

For all sufficiently large m this cutoff exceeds b; its retained rank is at most m−1. The proof of (4) applies independently to each candidate and gives

\[
\boxed{
\|B_{n,m}\|\ge
\frac{(m-1)^{(s-t)/t}}{C_KW M_t^{s/t}}.
}
\tag{6}
\]

If there is no full right inverse, the claim that such an inverse could be uniformly bounded already fails. Otherwise (6) is a quantitative lower bound on every choice of right inverse. The proof uses the integer bound on the number of points below H; arbitrary positive real-weight candidates can have arbitrarily many independently movable small-weight points there, so this particular conclusion does not automatically transfer to that relaxation.

For the original [global finite approximation hierarchy](../../output/integer-compactness.md), the sample set includes unbounded thermal anchors. Its two-temperature estimate supplies \(M_t<\infty\), eventually in n, for every fixed \(t>0\) at fixed a and b. Therefore, for any fixed power p, choose \(0<t<s/(p+1)\). Equation (6) implies that full right-inverse norms for increasingly many independent evaluations in K grow faster than \(m^p\). Constants and the initial stage may depend on t. No uniform bound over t is needed for this conclusion.

This superpolynomial consequence does not automatically apply to every equivalent existence hierarchy. In the [local criterion with one thermal anchor](../uniform-crossing-control/local-criterion.md), the finite candidates have only one stipulated thermal cap, say \(P_{\mu_n}(t_0)\le M_{t_0}\). Their hot thermal mass may escape even though positivity and analytic continuation prove convergence of the limiting spectrum at every positive temperature. Convergence of that limit does not provide uniform hot-temperature bounds on the approximants. With only the cap at \(t_0<s\), equation (6) gives the single fixed polynomial lower bound with exponent \(s/t_0-1\); superpolynomial growth would require additional uniform caps at arbitrarily small positive temperatures.

This is a statement about worst-case corrections of arbitrary residual vectors in the compact supremum norm. The actual sequence of analytic residuals might avoid the bad directions. The bound does not obstruct residual-specific estimates in a stronger norm or with controlled loss of derivatives.

## Scope

The theorem rules out a specific unjustified passage from finite-dimensional transversality to a uniform all-stage inverse for arbitrary residual balls. It does not rule out a direct energy-motion construction. Three distinctions matter.

* Actual modular residuals form a correlated analytic family. They need not point in the poorly conditioned directions used in (4). A residual-specific bound can be much better than the operator norm of a full right inverse.
* A stronger analytic output norm, with derivative control or a shrinking domain, changes the question. The compactness statement here does not establish compactness in that stronger norm. A scheme with controlled loss of regularity remains possible.
* The finite spectrum, its multiplicities, its energy range, and its capacities may all change with stage. The compactness criterion explicitly permits this. Equation (6) still constrains arbitrary-residual inverses when thermal bounds and uniformly bounded per-atom capacities are retained, but does not cover unrestricted capacities or a change of output norm.

A useful constructive advance would therefore be a residual-specific estimate that balances the declining tail-column sizes against correspondingly smaller unresolved residual components. Merely checking finite Jacobian rank, or using the exponential size of multiplicities at a fixed derivative order, does not supply that estimate. The companion [tail-completion obstruction](tail-completion.md) gives a separate quantitative test for append-only changes and applies it to the saved finite witnesses.
