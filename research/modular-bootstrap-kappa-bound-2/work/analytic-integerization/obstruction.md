# Analytic obstruction to unrestricted energy correction

Status: derived on 2026-09-29 and [independently reviewed](review.md). The weighted polynomial norm estimate and restriction approximation-number bound also received a separate independent derivation. This note extends the [compact tangent obstruction](../infinite-primal-mechanism/compact-tangent.md). Its conclusion concerns correction of arbitrary analytic residual balls. It neither excludes the correlated residuals of a particular rounding procedure nor bounds κ.

Changing from a real compact supremum norm to an analytic supremum norm does not by itself remove compactness of the energy-motion derivative. Allowing a smaller domain in the correction identity also fails to give a uniformly bounded correction for a full analytic ball whenever a common thermal cap controls a slight extension beyond the larger residual domain. The identity theorem, not a presumed inverse, is the essential point. A quantitative restriction estimate separately compares spectral counting with the loss of domain.

## Analytic coordinate

Write \(p=y-ix=e^z\), \(q=y+ix=e^w\) near the self-dual point. For the primary term define

\[
\begin{aligned}
g_{E,J}(z,w)
={}&e^{(z+w)/4}
e^{-\pi e^z(E+J)-\pi e^w(E-J)}\\
&-e^{-(z+w)/4}
e^{-\pi e^{-z}(E+J)-\pi e^{-w}(E-J)}.
\end{aligned}
\tag{1}
\]

This is the kernel of the gauged residual \(D=(pq)^{1/4}C\), where \(C=R/\sqrt y\) is defined in the [analytic crossing certificate](../uniform-crossing-control/interpolation.md). The fixed vacuum has the same gauge. The important local symmetry is

\[
g_{E,J}(-z,-w)=-g_{E,J}(z,w).
\tag{2}
\]

The gauge is analytic and nonzero on the domains below, so changing between \(D,C,R\) only changes geometric norm constants. Energy derivatives obey (2) as well. This permits a symmetry-compatible test space instead of an arbitrary analytic space that already violates crossing at the self-dual point.

Fix \(h_1,h_2>0\). Let

\[
\Omega_\rho=h_1E_{\rho_1}\times h_2E_{\rho_2},
\qquad \rho_i>1,
\]

where \(E_\rho\) is the closed filled Bernstein ellipse, and let \(A_\rho\) be the Banach space of continuous functions on \(\Omega_\rho\), holomorphic in its interior, with supremum norm. Its closed odd subspace consists of \(f(-z,-w)=-f(z,w)\). One may work over the reals by requiring real Taylor coefficients; all statements below remain valid.

Put

\[
\begin{aligned}
\ell_i&=h_i(\rho_i+\rho_i^{-1})/2,&
v_i&=h_i(\rho_i-\rho_i^{-1})/2,\\
\sigma_\rho&=\min_i e^{-\ell_i}\cos v_i,&
G_\rho&=e^{(\ell_1+\ell_2)/4},\\
U_\rho&=e^{\ell_1}+e^{\ell_2},&
C_\rho&=2\pi G_\rho U_\rho.
\end{aligned}
\tag{3}
\]

Assume \(v_i<\pi/2\). Then \(\sigma_\rho>0\), and each of \(e^z,e^{-z},e^w,e^{-w}\) has real part at least \(\sigma_\rho\). Since \(E\ge|J|\), direct differentiation in (1) gives

\[
\|\partial_E g_{E,J}\|_{A_\rho}
\le C_\rho e^{-2\pi\sigma_\rho E}.
\tag{4}
\]

## Compactness in an analytic norm

Let

\[
\mu=\sum_jd_j\delta_{(E_j,J_j)},
\qquad E_j\ge b>0,\quad E_j\ge|J_j|,
\]

with positive integer multiplicities. Let \(0\le w_j\le W\), with \(W>0\), be displacement capacities, and define

\[
Lu=\sum_jd_jw_ju_j\partial_Eg_{E_j,J_j},
\qquad u\in\ell^\infty.
\tag{5}
\]

If \(P_\mu(t)=\sum_jd_je^{-2\pi tE_j}<\infty\) for some \(0<t<\sigma_\rho\), then \(L:\ell^\infty\to A_\rho^{\rm odd}\) is compact. In fact, the energy-cutoff truncation \(L_{\le H}\) has finite rank and

\[
\begin{aligned}
\|L\|_\rho
&\le C_\rho W P_\mu(t)e^{-2\pi(\sigma_\rho-t)b},\\
\|L-L_{\le H}\|_\rho
&\le C_\rho W P_\mu(t)e^{-2\pi(\sigma_\rho-t)H}.
\end{aligned}
\tag{6}
\]

These are operator-norm bounds, not just pointwise convergence. Summability at \(t=\sigma_\rho\) also proves fixed-candidate compactness by direct column-tail convergence, without the explicit exponential bound in (6). Bounded energy shifts have uniformly summable first and second derivatives, so (5) is the Fréchet derivative of the full residual-change map in this norm.

Thus no infinite-dimensional closed subspace of \(A_\rho^{\rm odd}\) can have its entire unit ball corrected by a uniformly bounded set of displacement vectors. This statement applies even to nonlinear choices of exact preimages. Such a ball cannot lie in a fixed scalar multiple of the relatively compact image of the unit displacement ball.

## Restriction estimate

Take nested ellipses \(1<r_i<R_i\), and denote restriction by

\[
J:A_R^{\rm odd}\longrightarrow A_r^{\rm odd}.
\]

Set \(\alpha=\log(R_1/r_1)>0\), \(\beta=\log(R_2/r_2)>0\), and \(d=\min(\alpha,\beta)\). For a bounded operator \(T\), use the convention

\[
a_m(T)=\inf_{\operatorname{rank}S<m}\|T-S\|.
\]

Then

\[
\boxed{a_m(J)\ge e^{-d-2\sqrt{\alpha\beta m}}.}
\tag{7}
\]

Without the odd constraint the slightly stronger bound is \(a_m(J)\ge e^{-\sqrt{2\alpha\beta m}}\). The square root in the exponent reflects two complex variables.

Here is a direct proof, including the norm estimate. For a polynomial

\[
P(z,w)=\sum_{\alpha i+\beta j\le L}c_{ij}
T_i(z/h_1)T_j(w/h_2),
\]

one has the exact weighted Bernstein inequality

\[
\|P\|_R\le e^L\|P\|_r.
\tag{8}
\]

To see this, put \(\mathcal J(\zeta)=(\zeta+\zeta^{-1})/2\), fix real phases \(\theta_1,\theta_2\), and consider

\[
F(\tau)=P\bigl(h_1\mathcal J(r_1e^{\alpha\tau+i\theta_1}),
h_2\mathcal J(r_2e^{\beta\tau+i\theta_2})\bigr).
\]

Its exponential frequencies are \(\pm i\alpha\pm j\beta\), where here \(i,j\) are nonnegative integer indices. Their largest possible value is \(L\). Consequently \(e^{-L\tau}F(\tau)\) is bounded and holomorphic in \(\operatorname{Re}\tau\ge0\); its boundary modulus is at most \(\|P\|_r\). The bounded half-plane maximum principle gives \(|F(1)|\le e^L\|P\|_r\). Equivalently, apply the three-lines inequality to strips \(0\le\operatorname{Re}\tau\le T\), use \(|F(T+is)|\le C_Pe^{LT}\), and let \(T\to\infty\). Taking the supremum of both phases gives (8), by the maximum principle in each ellipse variable.

The number of lattice indices \(\alpha i+\beta j\le L\) is at least \(L^2/(2\alpha\beta)\): unit squares based at those indices cover the continuous triangle. To count odd indices \(i+j\) odd, map every even index of weight at most \(L-d\) to the next odd index along the less costly axis, and leave odd indices unchanged. Each resulting odd index has at most two preimages. Thus

\[
N_{\rm odd}(L)\ge{(L-d)^2\over4\alpha\beta}
\qquad(L\ge d).
\]

Choose \(m\) odd indices of weight at most \(d+2\sqrt{\alpha\beta m}\). Any operator of rank less than \(m\) annihilates a nonzero element of their polynomial span. Applying (8) to that kernel element proves (7). More exactly, the exponent in (7) can be replaced by the \(m\)-th smallest odd weighted degree.

## Spectral counting comparison

Suppose \(P_\mu(t)\le M_t\), with \(0<M_t<\infty\) and \(t<\sigma_r\), and let \(q(H)=\operatorname{rank}L_{\le H}\). It is always safe to replace this by the number of independently adjustable atoms below \(H\). Put \(m=q(H)+1\). All subsequent quotient bounds use \(W M_t>0\). If the cap or every displacement capacity is zero, then \(L=0\), and a nonzero target has no correction.

If a bounded linear correction operator \(B:A_R^{\rm odd}\to\ell^\infty\) satisfies \(LB=J\), then \(L_{\le H}B\) has rank below \(m\). Combining (6) and (7) gives the necessary bound

\[
\boxed{
\|B\|\ge
{\exp\!\left(2\pi(\sigma_r-t)H-d-2\sqrt{\alpha\beta m}\right)
\over C_rWM_t}.
}
\tag{9}
\]

This does not assume an inverse exists. It states the quantitative cost that any such inverse would have to meet.

The same estimate holds for arbitrary, possibly nonlinear, choices of corrections for this fixed operator \(L\). The needed width fact is that, for an \(m\)-dimensional subspace \(E\subset Y\), its unit ball has Kolmogorov width \(d_{m-1}(B_E;Y)=1\). Here \(d_n(K;Y)\) is the infimum over subspaces \(F\subset Y\) of dimension at most \(n\) of \(\sup_{x\in K}\operatorname{dist}(x,F)\).

For completeness, suppose one such \(F\) approximated the unit sphere of \(E\) with error uniformly below one. Compactness of that sphere and a finite partition of unity give a continuous map \(f:S_E\to F\) with \(\|x-f(x)\|<1\). Its odd symmetrization \([f(x)-f(-x)]/2\) retains this error. Borsuk–Ulam forces this odd map to vanish somewhere because \(\dim F<\dim E\), contradicting \(\|x\|=1\). Over complex scalars, apply the same argument to the underlying real dimensions. The opposite width inequality follows by choosing \(F=\{0\}\).

For the \(m\)-dimensional polynomial space used in (7), inequality (8) shows that its inner-norm ball of radius

\[
c_m=e^{-d-2\sqrt{\alpha\beta m}}
\tag{10}
\]

lies in \(J(B_{A_R^{\rm odd}})\). Therefore its width relative to any fixed subspace of dimension below \(m\) is at least \(c_m\). If every unit-norm analytic target has a correction of displacement norm at most \(B_0\), with error at most \(\eta\) in \(A_r\), its distance to the fixed subspace \(\operatorname{range}L_{\le H}\) is at most \(\eta+B_0\|L-L_{\le H}\|_r\). It follows that

\[
\boxed{
B_0\ge
{(c_m-\eta)_+e^{2\pi(\sigma_r-t)H}\over C_rWM_t}.
}
\tag{11}
\]

The argument works over the real coefficient subspace. It does not require a linear, continuous, or measurable selection of corrections. It does require one fixed finite-dimensional approximation range; this counting proof by itself does not cover selecting an entirely different candidate operator for each target. The extension argument below gives a separate result with that freedom.

These estimates identify a counting threshold for this particular lower bound:

* If \(q(H)=o(H^2)\), the exact-correction lower bounds diverge exponentially along \(H\to\infty\).
* If \(q(H)\le AH^2+o(H^2)\), divergence follows when \(2\pi(\sigma_r-t)>2\sqrt{\alpha\beta A}\).
* The thermal estimate \(q(H)\le M_te^{2\pi tH}\) alone does not imply either condition. Substituting only that estimate into (9) or (11) gives no useful divergence conclusion. Even subexponential counting can be too large compared with \(H^2\).

Repeated coincident atoms have repeated first-derivative columns, so their multiplicities increase the thermal norm without necessarily increasing \(q(H)\). Conversely, an exponentially large number of independently movable energies invalidates any argument that silently assumes only a polynomial number of columns.

## Exact domain loss

The preceding comparison uses only the thermal margin on the smaller domain. There is a stronger obstruction when the same candidate, or a whole family of candidates, has a common analytic bound beyond the larger residual domain.

Suppose \(R_i^+>R_i\), \(v_i(R_i^+)<\pi/2\), and \(P_\mu(t)\le M_t\) with \(t<\sigma_{R^+}\). Let

\[
K_+=C_{R^+}WM_t e^{-2\pi(\sigma_{R^+}-t)b}.
\tag{12}
\]

Then \(\|L\|_{R^+}\le K_+\). For any odd integer \(N\ge1\), consider the odd, real-type polynomial

\[
f_N(z,w)={T_N(z/h_1)\over(R_1^N+R_1^{-N})/2}.
\]

It has norm one in \(A_R\). If a displacement vector satisfies \(Lu=f_N\) merely on the smaller \(\Omega_r\), the holomorphic identity theorem gives the same equality throughout \(\Omega_{R^+}\). Consequently

\[
\boxed{
\|u\|_\infty\ge
{1\over K_+}
{(R_1^+)^N+(R_1^+)^{-N}\over R_1^N+R_1^{-N}}.
}
\tag{13}
\]

The right side tends to infinity. Thus exact correction of the whole unit ball in \(A_R^{\rm odd}\) cannot have any uniform displacement bound, even when correctness is requested only on \(\Omega_r\), and even when the integer candidate changes with the target. Changing candidates is covered precisely because (12) is a common bound.

For a fixed thermally convergent spectrum, every compact admissible \(\Omega_R\) has such a slightly larger admissible domain, and thermal convergence supplies \(M_t<\infty\) at a sufficiently small \(t>0\). For a family with only one common thermal cap, the argument applies whenever \(t<\sigma_R\), because a sufficiently small enlargement still has \(t<\sigma_{R^+}\). This is exactly the strict-margin situation used to control analytic residuals in the [local criterion](../uniform-crossing-control/local-criterion.md).

There is also a short qualitative proof for a fixed candidate: \(L\) is compact into \(A_R\) itself, and equality on the smaller domain extends to equality on \(\Omega_R\). It therefore cannot cover an entire infinite-dimensional analytic ball with a bounded displacement ball. Merely observing that restriction \(J:A_R\to A_r\) is compact misses this identity-theorem step.

The same conclusion holds for finite, bounded energy motions rather than just their derivative. Let \(\Phi(u)=\sum_jd_j[g_{E_j+w_ju_j,J_j}-g_{E_j,J_j}]\). For \(\|u\|_\infty\le B_0\), integration of the energy derivative gives

\[
\|\Phi(u)\|_{R^+}
\le K_+B_0\exp(\pi U_{R^+}WB_0).
\tag{14}
\]

Every fixed \(B_0\) supplies a finite common extension bound, while the norms of \(f_N\) on \(\Omega_{R^+}\) diverge. The same polynomial test rules out a uniform bounded nonlinear correction of the entire analytic ball. Allowing shifts that temporarily violate the gap or pure cone only enlarges the possible correction set; imposing admissibility cannot evade this conclusion.

## Actual rounding residual

The arbitrary analytic ball is much larger than the residual family generated by a specified rounding algorithm. In particular, the polynomial targets above have the local \(S\)-odd symmetry but need not be differences of globally admissible spectral partition functions. They are not counterexamples to a residual-specific construction.

There is a quantitative reason for this distinction. At fixed \(a\), the full gauged residual of candidates sharing the cap in (12) satisfies

\[
\|D_{a,\mu}\|_{R^+}
\le \|D_{{\rm vac},a}\|_{R^+}
+2G_{R^+}M_t e^{-2\pi(\sigma_{R^+}-t)b}.
\]

The right side is finite and uniform over those candidates. The normalized polynomial family in (13) eventually violates this bound. The same is true after multiplying that family by any fixed positive radius. Thus the extension obstruction removes a generic analytic-ball inverse argument, while its own bad targets eventually leave this thermally bounded physical residual family.

A useful exact identity exhibits extra structure that arbitrary analytic targets lack. At a fixed spin, let \(\delta\nu_J\) be a signed rounding error measure on \([b,\infty)\), and let

\[
D_J(H)=\delta\nu_J([b,H]),\qquad D_J(b^-)=0.
\]

Interpret the signed kernel integral as the limit of its finite-energy restrictions. Assume that this improper integral and the derivative integral converge, and \(D_J(H)g_{H,J}\to0\) on the chosen analytic domain. Integration by parts gives

\[
\int_{[b,\infty)}g_{E,J}\,d\delta\nu_J(E)
=-\int_b^\infty D_J(E)\partial_Eg_{E,J}\,dE.
\tag{15}
\]

Bounded spinwise counting discrepancy suffices for the boundary condition, absolute convergence of the derivative integral, and convergence of the improper Stieltjes integral on every admissible compact domain. It need not imply absolute integrability of the kernel against \(|\delta\nu_J|\). Such absolute integrability follows, for example, when both measures being subtracted have a common thermal cap at a hotter temperature. A sum over spins additionally requires a summable bound; spinwise convergence alone does not justify exchanging that sum and integral.

Equation (15) represents a rounding residual as an energy-derivative flux over a continuum. It does not represent it as bounded motion of the actual discrete atoms. Turning this continuous flux into an admissible discrete motion, with a thermal cap and all-stage control, is a genuine remaining construction problem. The identity explains why a proof must estimate the actual residual's spectral structure rather than assume that every analytic residual of the same norm is equally correctable.

## Gap and scope

An exact first level can be kept by freezing one atom at \(E=b\); pure-cone boundaries can similarly restrict some displacement signs. Removing or restricting columns only strengthens the unrestricted lower bounds proved above. At a fixed thermal cap, increasing \(b\) improves the upper bound (12) on the motion operator, and hence worsens the corresponding correction lower bound. In the target problem the cap itself depends strongly on \(a,b\), so this observation gives no universal inequality for κ.

Controlled loss of domain remains a possible constructive tool when the output operator has no common bound on any extension of the residual domain, when displacement capacities change enough to invalidate that bound, or when the required residuals form a smaller structured set. What is excluded here is the unsupported inference that analytic norms or domain loss automatically furnish a uniformly bounded correction of an unrestricted residual ball. The every-accuracy feasibility required by the local criterion remains unproved.
