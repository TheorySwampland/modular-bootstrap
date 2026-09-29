# Fixed finite angular observations at large charge

## Result

Fix a finite set of points \(\mathcal S\subset\mathbb H\), a number \(0<\kappa\le1\), and a thermal anchor \(T>1\). For every sufficiently large **real** a, there is a finite nonvacuum spectrum with the prescribed full Virasoro vacuum, positive integer multiplicities, integer spins, purity \(E\ge|J|\), and exact first shifted energy \(b=\kappa a\), such that all full S-crossing equations at the points of \(\mathcal S\) and at \(iT\) hold exactly. The gap atom is scalar and has multiplicity one. The spectrum also obeys the strict canonical cap

\[
P(1/T)<M_{a,b,T}(0).
\tag{1}
\]

Here E denotes the shifted energy of [the target problem](../../input/problem.md). Equal opposite-spin multiplicities are a construction choice; parity is not added to the target's requirements. The number of nonvacuum support points and their spin bound can be fixed independently of a. The other energies have the form \(a/v_j^2+o(1)\), for a fixed finite set of heights \(0<v_j<1\).

The sufficiently large threshold depends on the **entire fixed observation set**. The theorem supplies no common threshold as observations become dense or approach a derivative limit. This is not an all-stage existence theorem, a full modular spectrum, or a lower bound on \(\kappa_*\). It shows that no exclusion based only on one fixed finite collection of crossing values can rule out these κ at all sufficiently large charges, even if its algebraic treatment of those values fully uses integrality. Derivative observations and charge-dependent observation sets are outside this statement.

The construction extends the [finite thermal observation argument](../vacuum-integer-dual/thermal-resolution.md) by resolving angular constraints with a positive finite cosine quadrature and a modular-orbit reduction. It does not use a modular completion, repair operator, or assumed infinite seed. Its [independent review](review.md) checks the orbit reduction and the rounding correction.

## Reduced function

For \(z=x+iy\), write

\[
\begin{aligned}
V_a(z)&=\sqrt y\,e^{2\pi ay}Q(z),\\
Q(z)&=1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y},\\
\Phi_z(E,J)&=\sqrt y\,e^{-2\pi yE}\cos(2\pi xJ).
\end{aligned}
\tag{2}
\]

A positive-spin cosine column represents the total multiplicity of its two signs; a scalar column represents its single multiplicity. With these conventions,

\[
F_a(z)=V_a(z)+\sum_q d_q\Phi_z(E_q,J_q)
\tag{3}
\]

is the reduced partition function \(\sqrt y\,|\eta(z)|^2Z(z)\). It is real and automatically invariant under T and \(z\mapsto-\bar z\). Thus equalities between these real values are full complex crossing equations in the parity ansatz, not an omission of imaginary equations.

## Finite orbit reduction

Adjoin \(iT\) to \(\mathcal S\), and form the finite list of these points and their S images. Partition this list into orbits under the modular group and reflection \(z\mapsto-\bar z\). Choose one standard fundamental-domain representative \(w=X+iY\) for each orbit. Its height Y is maximal in that orbit.

The following sufficient conditions imply every requested S equality.

* If \(Y\ge1\), impose \(F_a(z)=F_a(w)\) for each listed point not already equivalent to w under translations and reflection.
* If \(Y<1\), impose \(F_a(z)=0\) for each listed point and for w itself.

Merge all rows referring to the same height and real part modulo translations and sign. They are identical conditions, because such points belong to the same chosen orbit. Rows in the first case all have height \(v<1\). Indeed, any nontranslation image of w satisfies

\[
\operatorname{Im}(\gamma w)
=\frac{Y}{|cw+d|^2}\le\frac1{c^2Y}\le\frac1Y.
\tag{4}
\]

When \(Y>1\), this is strictly below one. When \(Y=1\), equality at height one requires \(|c|=1\) and \(cX+d=0\), hence \(X=0\) for the selected representative; the image is then equivalent to w under translations and reflection. Such rows have already been removed. In the second case every height is at most \(Y<1\).

If a remaining point has height v and real part \(u\notin\mathbb Z\), its orbit's maximal height obeys the strict bound

\[
Y<1/v\qquad\text{whenever }Y\ge1.
\tag{5}
\]

To see this directly, write \(w=\gamma(u+iv)\). Since the height increases, \(c\ne0\), and

\[
Y=\frac{v}{(cu+d)^2+c^2v^2}\le1/v.
\]

Equality requires \(|c|=1\) and \(cu+d=0\), contradicting \(u\notin\mathbb Z\). If \(u\in\mathbb Z\), the point is equivalent to \(iv\), its maximal representative is \(i/v\), and its equation is just the thermal equation at \(iv\).

For every distinct remaining height v, add the thermal equation

\[
F_a(iv)=F_a(i/v).
\tag{6}
\]

These extra equations only strengthen the finite problem. There are now finitely many heights \(v_1,\ldots,v_p\in(0,1)\). At each height there is one thermal row and a list of distinct nonzero frequencies \(u_{j,\ell}\) modulo \(u\sim\pm u\pmod1\). Each angular row has one of the forms

\[
F_a(u+iv)-F_a(w)=0\quad(Y\ge1),
\qquad
F_a(u+iv)=0\quad(Y<1).
\tag{7}
\]

In particular, the arbitrary rationality or irrationality of the original real parts causes no difficulty.

## Positive finite cosine quadrature

For distinct nonzero frequencies \(u_1,\ldots,u_m\) modulo sign and integers, there are finitely many nonnegative integer spins \(J_q\) and strictly positive weights \(w_q\) such that

\[
\sum_q w_q=1,
\qquad
\sum_q w_q\cos(2\pi u_\ell J_q)=0
\quad(1\le\ell\le m),
\tag{8}
\]

and the matrix with columns

\[
\left(1,\cos(2\pi u_1J_q),\ldots,
\cos(2\pi u_mJ_q)\right)^T
\tag{9}
\]

has full row rank. For \(m=0\), a single scalar column suffices.

Here is an elementary finite-dimensional proof. Put \(f(J)=(\cos(2\pi u_\ell J))_\ell\). The Cesàro mean of every component over \(J=0,\ldots,N\) tends to zero. Distinct components have zero Cesàro inner product; each component's mean square is either \(1/2\) or one. Thus for every nonzero real vector λ, the bounded sequence \(g(J)=\lambda\cdot f(J)\) has mean zero and strictly positive mean square. It cannot be nonnegative for every J: otherwise \(g(J)^2\le\|g\|_\infty g(J)\) contradicts those two limits. Replacing λ by −λ gives both signs.

For every unit λ choose a J with \(\lambda\cdot f(J)<0\). Continuity and a finite cover of the unit sphere produce a finite collection of J for which zero lies in the interior of their convex hull. This hull has full dimension. Assigning a sufficiently small positive mass to every chosen point still leaves the compensating barycenter inside the hull, so a representation of zero with all chosen weights strictly positive exists. After merging repeated J, it proves (8) and the full rank in (9). No bound of \(m+1\) on the number of positive nodes is asserted.

Apply this lemma independently to the frequency list at each height \(v_j\). All selected spins are fixed integers, independent of a.

## Positive real solution

At every spin selected for height \(v_j\), place an atom at

\[
E_j(a)=a/v_j^2,
\qquad
D_j(a)=e^{4\pi a/v_j}.
\tag{10}
\]

Its physical total weight will be \(D_j(a)u_{j,q}(a)\). Also place the fixed scalar atom of unit weight at \(b=\kappa a\). All bulk energies exceed b by a positive multiple of a, including when \(\kappa=1\), and eventually exceed every selected spin.

Normalize every row at height v by dividing by \(\sqrt v\,e^{2\pi a/v}\). The direct contribution of a column belonging to height \(v_j\) becomes

\[
\exp\!\left[-\frac{2\pi a(v-v_j)^2}{v v_j^2}\right]
\cos(2\pi uJ_q).
\tag{11}
\]

It equals the cosine feature when \(v=v_j\) and decays exponentially in a otherwise. A subtracted reference value at height \(Y\ge1\) has absolute normalized column bounded by

\[
\sqrt{Y/v}\,
\exp\!\left[2\pi a\left(\frac1Y-\frac1v\right)\right].
\tag{12}
\]

This follows from \(4/v_j-2Y/v_j^2\le2/Y\). Since \(v<1\le Y\), it also decays exponentially. Thermal rows have the same estimate with \(Y=1/v\).

The normalized matrix \(A_a\) therefore converges exponentially to a block diagonal matrix \(A_\infty\) whose j-th block is (9). The right-hand side includes the actual vacuum and subtracts the unit gap pin. On a thermal row it tends exponentially to

\[
c_v=\frac1v\left(1-e^{-2\pi/v}\right)^2>0.
\tag{13}
\]

On every angular row it tends exponentially to zero. For a reference row this uses the strict inequality (5) for the reference vacuum and \(v<1\) for the local vacuum. For a zero-value row it only uses \(v<1\). The unit pin's normalized contribution is exponentially small in every row. Thus the normalized right-hand side \(b_a\) tends to the vector \(b_\infty\) with thermal coordinates (13) and angular coordinates zero.

The fixed vector \(u^0_{j,q}=c_{v_j}w_{j,q}\) is strictly positive and solves \(A_\infty u^0=b_\infty\). Select a square full-rank set of columns within each block. Keep all other coefficients equal to \(u^0\), and solve the selected square subsystem at finite a. Its matrix converges to a nonsingular matrix, so the exact solution exists and

\[
u(a)=u^0+O(e^{-\delta a})
\tag{14}
\]

for some fixed \(\delta>0\). All coefficients remain strictly positive. This defines a positive real finite spectrum solving every enlarged equation exactly for every sufficiently large real a.

## Integer rounding and energy correction

For a column at nonnegative spin J let \(m_J=1\) when \(J=0\), and \(m_J=2\) otherwise. Replace its physical total weight by

\[
\widetilde d_{j,q}
=m_{J_q}\left\lfloor\frac{D_j(a)u_{j,q}(a)}{m_{J_q}}\right\rfloor.
\tag{15}
\]

Every per-sign multiplicity is a positive integer for large a, and the removed total weight is less than two. Leave the unit gap pin unchanged. Since there are only finitely many columns, the error in the normalized equation vector is

\[
\|r_a\|=O(e^{-\delta_1a})
\tag{16}
\]

for some \(\delta_1>0\). Indeed every unscaled primary contribution divided by the row normalization contains \(e^{-2\pi a/v}\) and a decaying exponential at a positive height. The same holds for each reference term.

Now vary the energies only of the previously selected square subsystem, preserving the spin and integer multiplicity of each column. The normalized Jacobian at zero displacement converges to the block matrix obtained from its selected columns in \(A_\infty\) by multiplying column \((j,q)\) by

\[
-2\pi v_j u^0_{j,q}.
\tag{17}
\]

It is nonsingular. To verify (17), differentiate the exponential kernel with respect to its physical energy; the direct same-height term contributes \(-2\pi v_j\), while all off-height and reference terms retain exponential suppression. Equation (15) divided by \(D_j(a)\) converges to \(u^0_{j,q}\).

On a fixed small ball of energy displacements, second derivatives of the normalized equations are uniformly bounded in a: differentiating adds only powers of the finitely many heights, and energy shifts add bounded exponential factors. Hence the inverse Jacobian norm and a Jacobian Lipschitz constant are bounded independently of sufficiently large a. Let \(G_a(x)\) denote the normalized residual after displacement, and \(J_a=DG_a(0)\). On a ball of radius \(2\|J_a^{-1}\|\|r_a\|\), the map

\[
x\longmapsto x-J_a^{-1}G_a(x)
\tag{18}
\]

maps the ball to itself and is a contraction for large a. This follows by integrating the derivative difference and using (16). Its fixed point has \(G_a(x)=0\) and \(\|x\|=O(e^{-\delta_1a})\).

The corrected bulk energies still lie strictly above b and \(|J|\). All multiplicities remain the positive integers in (15), and the scalar pin remains the unique support point at b. Floors need not depend continuously on a; the contraction estimates hold uniformly for every possible rounding fraction. This proves the all-real-a quantifier without selecting a charge subsequence.

## Thermal cap

The requested anchor equation at \(iT\) holds after the energy correction. Positivity and the exact gap give

\[
P(T)<e^{-2\pi b(T-1/T)}P(1/T),
\tag{19}
\]

strictly because the constructed bulk is nonempty and lies above b. The anchor identity is

\[
V_a(iT)-V_a(i/T)
=T^{-1/2}P(1/T)-T^{1/2}P(T).
\tag{20}
\]

For large a, \(1-Te^{-2\pi b(T-1/T)}>0\), so (19)–(20) give

\[
P(1/T)<
\frac{\sqrt T\,[V_a(iT)-V_a(i/T)]}
{1-Te^{-2\pi b(T-1/T)}}
=M_{a,b,T}(0).
\tag{21}
\]

The finite spectrum has all-temperature convergence automatically. Its crossing identities are exactly those of the finite enlarged system, not a claim about other observations.

## Consequence for continuation

At each fixed a, sufficiently many suitable observations can still exclude a nonexistent target by [compactness and finite separation](../integer-dual/REPORT.md). The theorem does not interchange that statement with the large-a limit. Instead, for every fixed finite value-test, sufficiently large charges defeat that test for every fixed \(0<\kappa\le1\). An asymptotic exclusion below one must therefore involve growing or moving observations, derivative information, or another condition beyond that fixed value-test. Likewise, building a new finite exact solution at each larger charge cannot establish the fixed-a all-stage premise needed by the [local existence criterion](../uniform-crossing-control/local-criterion.md).
