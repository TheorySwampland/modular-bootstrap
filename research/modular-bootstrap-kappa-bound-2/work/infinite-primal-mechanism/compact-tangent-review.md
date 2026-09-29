# Independent compact tangent review

Date: 2026-09-29. Reviewed [Compact tangent obstruction](compact-tangent.md) in full, against the crossing kernel and hypotheses in [Integer spectrum compactness](../../output/integer-compactness.md). No source file was changed during this review.

Verdict: the compactness statement and the quantitative bounds (4), (5), and (6) are correct as stated. The source was reread after its varying-candidate section was added. These bounds obstruct uniformly bounded correction of arbitrary residual balls in the specified norm. They neither obstruct the actual correlated errors produced by a particular integerization scheme nor bound κ.

## Kernel and derivative

For \(z=x+iy\) and \(z'=x'+iy'=-1/z\), direct differentiation gives

\[
\partial_E k_z(E,J)
=-2\pi y^{3/2}e^{-2\pi yE+2\pi ixJ}
+2\pi(y')^{3/2}e^{-2\pi y'E+2\pi ix'J}.
\]

Since \(E\ge b>0\) and \(y,y'\ge s\), its absolute value is at most \(C_K e^{-2\pi sE}\), with exactly the source's \(C_K\). The sign of the second term is positive. Absolute thermal summability therefore supplies operator-norm convergence of the finite column truncations on the entire unit ball of \(\ell^\infty\); pointwise convergence alone would not have proved compactness.

For bounded shifts, multiplying by the bounded factors \(e^{2\pi y\|u\|_\infty}\) and \(e^{2\pi y'\|u\|_\infty}\) controls the first and second derivatives uniformly on K. Taylor's theorem gives the claimed Fréchet derivative and a quadratic remainder in the compact supremum norm. Extending to unconstrained shifts at a gap or pure-cone boundary is legitimate for proving an obstruction: the physically allowed directions form a subset.

For weighted capacities, the displayed linear operator requires only \(\sum_j d_jw_j e^{-2\pi sE_j}<\infty\), assuming \(w_j\ge0\). This condition alone does not guarantee that the nonlinear map is defined on a whole parameter ball. The source correctly imposes additional shifted derivative majorants. Bounded capacities satisfy them. Capacities bounded by a constant times \(1+E\) also satisfy them on a sufficiently small ball by using a smaller positive thermal exponent. Polynomial capacities of higher degree satisfy the linear claim but need not satisfy the nonlinear claim.

## Finite rank audit

After keeping r real displacement coordinates, the observation operator has real rank at most r, even though the unobserved functions are complex valued. For m real or imaginary evaluations, the observation map has norm at most one from \(C(K;\mathbb C)\) to \(\mathbb R^m\) with its maximum norm. Hence the omitted operator has norm at most \(\varepsilon_r\).

If \(m>r\), the annihilating row \(\lambda\) exists. The normalization \(\|\lambda\|_1=1\) permits the explicit choice \(y_j=\operatorname{sgn}(\lambda_j)\), taking any number of absolute value at most one when \(\lambda_j=0\). Then \(\|y\|_\infty=1\) and \(\lambda y=1\). Applying the absolute-value inequality to the source's last displayed line gives precisely (4), with no missing factor of m or factor of two. If \(\varepsilon_r=0\), surjectivity is impossible.

For (5), every omitted energy satisfies \(E_j>L\), so

\[
e^{-2\pi sE_j}
=e^{-\pi sE_j}e^{-\pi sE_j}
\le e^{-\pi sL}e^{-\pi sE_j}.
\]

Multiplying by \(d_jw_j\), summing, and applying (4) gives exactly the stated lower bound. Local finiteness follows already from integer multiplicity and the thermal bound, so only finitely many coordinates lie below L. Splitting multiplicities introduces repeated columns and cannot increase their rank beyond the number of coordinates retained.

An independent additional reviewer checked the finite-rank argument, its extension to arbitrary, possibly nonlinear, choices of preimages, and the varying-candidate estimate below, including its exponent and superpolynomial consequence.

## Stronger consequence

The following refinements are consequences of the same argument, rather than corrections needed for the source's validity.

* The range of L cannot contain any infinite-dimensional closed subspace Y of \(C(K;\mathbb C)\). Indeed, \(L^{-1}(Y)\) is a closed Banach subspace. If \(Y\subset\operatorname{range}L\), the restriction is a compact surjection onto Y. The open mapping theorem would put a neighborhood of zero in Y inside the image of a bounded ball, making that neighborhood relatively compact, which is impossible in infinite dimension. Thus the obstruction does not require a bounded linear right inverse.
* The finite-stage bound also applies to arbitrary choices of corrections. If every unit-norm target y has some exact preimage u with \(\|u\|_\infty\le B_m\), use the same annihilating row and its maximizing target to obtain \(1\le\varepsilon_r B_m\). No linearity, continuity, or measurability of the choice is needed. An infimal uniform bound follows by allowing arbitrarily small extra slack.
* For bounded energy shifts, the full nonlinear residual-change map sends each fixed displacement ball into a compact subset of \(C(K)\). Finite coordinate boxes are compact, and the series tails converge uniformly over the whole box. Equivalently, the map extends continuously to the product topology on the infinite coordinate box. Its image cannot contain a neighborhood in an infinite-dimensional closed residual space. This remains a statement about arbitrary residual balls, not a prohibition on solving one prescribed residual.

## Changing candidate with thermal control

The source's equation (6) extends its fixed-candidate result to changing candidates under an explicit uniform hypothesis. This section independently derives that extension in full.

Suppose \(\mu_n\) are integer candidate measures with \(E\ge b\), with displacement capacities bounded by one common \(W>0\). Fix \(0<t<s\) and assume

\[
P_{\mu_n}(t)=\sum_j d_{n,j}e^{-2\pi tE_{n,j}}\le M_t
\]

for the stages under consideration. Retaining all coordinates at energies at most H gives the bounds

\[
\begin{aligned}
\operatorname{rank}L_{n,\le H}
&\le\#\{j:E_{n,j}\le H\}
\le M_t e^{2\pi tH},\\
\|L_n-L_{n,\le H}\|
&\le C_K W M_t e^{-2\pi(s-t)H}.
\end{aligned}
\tag{R1}
\]

The counting inequality uses \(d_{n,j}\ge1\); it also holds when multiplicities are split into unit atoms. For a contractive observation map with an m-dimensional real target, choose

\[
H=\frac{\log((m-1)/M_t)}{2\pi t},
\]

once this H is at least b. The retained rank is then at most \(m-1\). Any exact arbitrary-target correction bound, linear or otherwise, must satisfy

\[
\boxed{
B_{n,m}\ge
\frac{(m-1)^{(s-t)/t}}{C_K W M_t^{s/t}}.
}
\tag{R2}
\]

For any sequence satisfying the original global fixed-a, fixed-b finite approximation hierarchy, including its unbounded thermal anchors, the two-temperature estimate in the compactness theorem supplies an eventual uniform bound at each fixed \(t>0\): choose a thermal anchor T with \(1/T<t\) and \(q_b(T)<1\), then use \(P_{\mu_n}(t)\le P_{\mu_n}(1/T)\). Consequently, if the number m of independently and arbitrarily prescribable evaluation coordinates tends to infinity, a uniform bound W on the displacement capacities forces \(B_{n,m}\) to grow faster than every fixed power of m. For a given power p, choose \(t<s/(p+1)\) in (R2). The thermal constant and the starting stage depend on t; no uniformity as \(t\downarrow0\) is asserted.

Scope clarification after the local criterion was added: a sequence meeting the [one-anchor local criterion](../uniform-crossing-control/local-criterion.md) need not have these uniform bounds at every positive temperature. The analytic-continuation argument establishes hot thermal convergence of its limiting spectrum, not uniform hot thermal control of its finite approximants. With only \(P_{\mu_n}(t_0)\le M_{t_0}\) and \(t_0<s\), (R2) establishes the fixed exponent \(s/t_0-1\). The superpolynomial conclusion requires uniform caps at arbitrarily small positive temperatures as an additional premise.

This extension does not assume that the candidate spectra are nested. It also does not require that the observations exhaust the upper half-plane: the ill-conditioned correction systems can all lie in the fixed compact set K. Its essential extra assumption is a uniform thermal bound at a smaller positive temperature, together with bounded capacities and an arbitrary-target correction requirement.

## Scope check

The distinctions in the source's scope section are necessary. A poorly conditioned direction in a full residual ball need never occur among the actual rounding residuals. A stronger analytic norm can make the relevant error set much smaller. Raw derivatives are not bounded observation maps in the compact supremum norm; any application to derivative coordinates must first prove their operator norm in a specified analytic domain and normalization. A general observation norm \(\|Q_m\|\le C_m\) inserts a factor \(C_m\) in the denominator of the inverse lower bound.

The fixed-candidate obstruction does not itself constrain freely changing spectra. Formula (R2) gives a separate, conditional extension for that situation; it still does not exclude direct integerization by residual-specific estimates, increasing displacement capacities, loss of regularity, or other constructions outside its hypotheses. No conclusion about the endpoint or attainability of κ follows.
