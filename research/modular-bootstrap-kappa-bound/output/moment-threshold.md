# Threshold completion of physical moments

The exact full Schur threshold can be appended to every finite family of the physical thermal moments, including \(N=\lfloor a/16\rfloor\) at each fixed a. This follows from a genuine extra-row independence argument. Its relative reserve cost has an exact quotient-space formula, but the present estimates do not prove that this cost remains exponentially small. A separate construction using spin-balanced output annihilates every thermal window and reduces the missing estimate to a true threshold contrast between spin rows.

This note uses the actual moment theorem in [physical-moment-cost.md](physical-moment-cost.md), the full threshold and energy conventions in [shell-optimizer.md](shell-optimizer.md), and the ordinary-domain threshold row in [operator-compression.md](operator-compression.md). It supplies precise completion criteria, not a new feasible κ or a Schur-energy upper bound.

## Exact data

Fix the benchmark \(\kappa=1/10\), \(\beta=1/5\), \(\gamma=1/4\), with \(B=\beta a\), \(C=\gamma a\), and \(A=\Omega_C\setminus\Omega_B\). Write \(n\,d\omega=\nu_a\) for the all-spin vacuum deletion source and

\[
V_N=\operatorname{span}_{\mathbb R}\{v_{32,C},\ldots,v_{32+N,C}\},
\qquad
\mathcal L_a(v)=-\langle v,n\,d\omega\rangle.
\tag{1}
\]

Every window depends on energy alone. The scalar construction region is

\[
\mathcal D_a=\{(E,0):a/5<E<21a/100\}.
\]

Outputs considered on this region are set to zero outside it up to null sets. No claim that their closed topological support lies strictly inside this open interval is intended.

In the exact shell parameterization, let

\[
u=S^{-1}\zeta,\qquad
d=\langle u,g\rangle+s-t.
\]

The threshold equation for shell output r is \(\langle u,r\rangle=d\). This is the full threshold row. It is not scalar mass, and it is not obtained by replacing u with the direct coefficient \(c_0=-1\).

For any allowed correction region \(\mathcal D\subset A\), define

\[
\|f\|_{H,1;\mathcal D}=\int_{\mathcal D}H|f|\,d\omega,
\qquad
\Delta_N(\mathcal D)=
\inf_{v\in V_N}\|u-v\|_{H,1;\mathcal D}.
\tag{2}
\]

The functions in \(V_N\) are restricted to \(\mathcal D\) in this formula. At fixed a, the positive bounded reserve and finite shell measure make every expression finite. Finite-dimensional subspaces are closed in this weighted \(L^1\) norm after zero restrictions are omitted.

## Exact moment-preserving correction

Suppose \(r_0\) already matches the physical source moments, so \(\langle v,r_0\rangle=\mathcal L_a(v)\) for every \(v\in V_N\). Put

\[
e=d-\langle u,r_0\rangle.
\]

If \(\Delta_N(\mathcal D)>0\), the exact least relative norm of a threshold correction supported in \(\mathcal D\) and preserving these moments is

\[
\boxed{
\min_{\substack{\langle v,q\rangle=0\ (v\in V_N)\\
\langle u,q\rangle=e}}
\|q/H\|_\infty
=\frac{|e|}{\Delta_N(\mathcal D)}.}
\tag{3}
\]

For every v, a feasible q satisfies

\[
|e|=|\langle u-v,q\rangle|
\le\|q/H\|_\infty\|u-v\|_{H,1;\mathcal D}.
\]

Taking the infimum proves the lower bound. For attainment, apply Hahn–Banach to the nonzero class of \(Hu\) in

\[
L^1(\mathcal D,d\omega)\big/
\operatorname{span}\{Hv:v\in V_N\}.
\]

Its norm is exactly \(\Delta_N\). There is a norm-one \(z\in L^\infty\) annihilating all Hv and satisfying \(\int Hu z\,d\omega=\Delta_N\). Then \(q=eHz/\Delta_N\) attains (3). If \(\Delta_N=0\), every moment-annihilating q has zero threshold, so a nonzero e cannot be repaired on this region. If e vanishes, q = 0 always suffices.

Consequently a profile fitting \((\varepsilon-\sigma)H\) can be corrected inside the full reserve ε while preserving the moments whenever

\[
|e|\le\sigma\Delta_N(\mathcal D).
\tag{4}
\]

This is an exact correction-capacity condition; positivity of \(\Delta_N\) alone does not establish (4).

## Scalar independence and explicit correction

The scalar interval \(\mathcal D_a\) always has \(\Delta_N(\mathcal D_a)>0\) for finite a and N. To justify this for the true threshold, let h be the smoothed ordinary threshold row and write

\[
u_{C,J}(E)=c_J-(P_C^{-1}h)_J(E),
\qquad u=u_C|_A.
\tag{5}
\]

The scalar function \(u_{C,0}\) has an analytic continuation in \(z=\sqrt E\) from the interval below C to the scalar origin, and

\[
u_{C,0}(0)=-1.
\tag{6}
\]

Here the analytic assertion follows from the inherited kernel, not from treating c as a Hilbert vector. The scalar kernel row has a normally convergent entire series in z: the higher bracket starts at \(z^2\), and the rank term is proportional to z. Integrating it against the threshold weights defines \(h_0\); the input moments \(\sum_J\int E|c_J|d\omega_J\) and the scalar rank moment are finite on the compact band. This justifies the analytic integral and gives \(h_0(0)=0\). The identity \(P_C^{-1}h=h-R_CP_C^{-1}h\), together with the entire Hilbert-output row estimate, gives the same scalar zero for \(P_C^{-1}h\). Equation (6) follows. Only a scalar continuation is used; no unphysical continuation estimate for a spinning row is assumed.

Every \(v\in V_N\) is analytic in E below C and vanishes at E = 0. If \(u_{C,0}=v\) almost everywhere on the scalar interval, analyticity would extend equality to the origin and contradict (6). Thus \(u\notin V_N\) on this interval. Since the span is finite dimensional and closed, its weighted distance is strictly positive. This argument applies pointwise in a even for \(N=\lfloor a/16\rfloor\); it claims no uniform lower bound for that distance.

There is also an explicit finite-dimensional convex characterization of the optimal correction. Choose

\[
v_*\in\arg\min_{v\in V_N}
\int_{\mathcal D_a}H|u-v|\,d\omega.
\tag{7}
\]

Such a best approximant exists by finite dimensionality. Its residual is a nonzero analytic function on the scalar interval and therefore has a null zero set. Differentiating the objective in every direction of \(V_N\) gives

\[
\int_{\mathcal D_a}Hv\,\operatorname{sgn}(u-v_*)\,d\omega=0
\quad(v\in V_N).
\]

Hence the concrete extremizer in (3) is

\[
\boxed{q=
\frac{e}{\Delta_N(\mathcal D_a)}
H\operatorname{sgn}(u-v_*).}
\tag{8}
\]

It solves a best-approximation problem involving the true threshold row; it is not obtained by adding another Bessel order. No bound on its number of sign switches or its Schur energy follows from this formula.

## Sharp augmentation criterion

The threshold can instead be imposed from the start. Define the exact moment-only and augmented optimal relative costs on the scalar interval by

\[
\varepsilon_M=
\sup_{0\ne v\in V_N}
\frac{|\mathcal L_a(v)|}{\|v\|_{H,1;\mathcal D_a}},
\]

\[
\varepsilon_{M,\mathrm{th}}=
\sup_{(v,\alpha)\ne(0,0)}
\frac{|\mathcal L_a(v)+\alpha d|}
{\|v+\alpha u\|_{H,1;\mathcal D_a}}.
\tag{9}
\]

The scalar independence just proved makes the second functional well defined. Hahn–Banach gives attainment by bounded relative outputs, so these dual norms are exactly the least output costs for their respective constraints.

For any best approximant \(v_*\) in (7), set

\[
R_N=
\frac{|d-\mathcal L_a(v_*)|}{\Delta_N(\mathcal D_a)}.
\]

Then

\[
\boxed{
\max\{\varepsilon_M,R_N\}
\le\varepsilon_{M,\mathrm{th}}
\le2\varepsilon_M+R_N.}
\tag{10}
\]

The lower bound uses α = 0 and the residual \(u-v_*\). For the upper bound, put \(F=v+\alpha u\). Distance to the moment span gives \(|\alpha|\Delta_N\le\|F\|_{H,1}\), and

\[
\|v+\alpha v_*\|_{H,1}
\le\|F\|_{H,1}+|\alpha|\Delta_N
\le2\|F\|_{H,1}.
\]

Split the target as \(\mathcal L_a(v+\alpha v_*)+\alpha[d-\mathcal L_a(v_*)]\) to obtain (10). Thus the new quantitative issue is one normalized defect, not mere linear independence of an extra row.

In full output coordinates, the target also has the exact expression

\[
d=s-\langle u_C,n\,d\omega\rangle,
\qquad
d-\mathcal L_a(v_*)
=s-\langle u_C-v_*,n\,d\omega\rangle.
\tag{11}
\]

The first pairing is an ordinary threshold-domain pairing. The extended row \(u_C\) has scalar value −1 at zero and is not a Hilbert vector on the full band; the actual vacuum source is nevertheless ordinary-integrable there. Equation (11) does not replace the all-spin source by scalar evaluation.

For \(N(a)=\lfloor a/16\rfloor\), the physical moment theorem gives

\[
\limsup a^{-1}\log\varepsilon_M
\le-w_{\min}+\frac18\log82<-\frac3{80}.
\tag{12}
\]

Therefore an exponentially small augmented cost follows if \(R_{N(a)}\) has a strictly negative exponential rate. Conversely, every bound on the augmented cost bounds \(R_{N(a)}\) from above. More quantitatively, if \(\varepsilon_M\le e^{-\omega a+o(a)}\) and \(R_{N(a)}\le e^{-\omega' a+o(a)}\) for positive fixed rates, then (10) gives cost at most \(e^{-\min\{\omega,\omega'\}a+o(a)}\).

## Correction preserving every thermal window

There is another route that avoids N altogether. Let \(\mathcal D\subset A\) now contain several spin rows. Write

\[
w_J(E)=H_J(E)\frac{d\omega_J}{dE},
\qquad w_0(E)=H_0(E)/E,
\]

with weights set to zero outside \(\mathcal D\). If \(q_J=H_Jz_J\) and

\[
\sum_Jw_J(E)z_J(E)=0\quad\hbox{for a.e. E},
\tag{13}
\]

then the ordinary energy pushforward of \(q\,d\omega\) is zero. Every thermal window, including every unselected order, pairs to zero with q.

The exact unit-relative-norm threshold capacity of this subspace is

\[
\boxed{
\mathcal C(\mathcal D)=
\int\min_{t\in\mathbb R}
\sum_Jw_J(E)|u_J(E)-t|\,dE.}
\tag{14}
\]

At each energy only finitely many spins occur. The inner minimizer is a weighted median of their threshold values. The finite-dimensional support problem with \(|z_J|\le1\) and \(\sum_Jw_Jz_J=0\) has this value: take signs of \(u_J-t\), and choose values in \([-1,1]\) on the median tie set to make the weighted sum zero. Weighted-median inequalities ensure that this balancing is possible. The construction is measurable, for example by using an ordered finite-spin selection of the lower median and a fixed ordering for tie allocation. Its value is integrable because it is at most \(\sum_Jw_J|u_J|\).

Thus \(\mathcal C>0\) supplies an exact threshold correction preserving every thermal moment with least relative norm \(|e|/\mathcal C\) within this subspace. Also

\[
\Delta_N(\mathcal D)\ge\mathcal C(\mathcal D)
\quad\hbox{for every N},
\tag{15}
\]

because the admissible fiber-balanced corrections form a subset of each finite-moment annihilator. This lower bound has no growing-order conditioning factor.

For a concrete two-spin construction, choose a common physical lower-shell interval, for example \(I_a=(201a/1000,209a/1000)\) at sufficiently large a. Both rows J = 0 and J = 1 then lie in A: the nonzero-spin lower boundary is \(B+1/(4B)\), and the upper end is below C. Define

\[
W(E)=\min\left\{\frac{H_0(E)}E,
\frac{H_1(E)}{\sqrt{E^2-1}}\right\}.
\]

The exact capacity is

\[
\mathcal C_{01}=
\int_{I_a}W(E)|u_1(E)-u_0(E)|\,dE.
\tag{16}
\]

Take an ordinary density \(m(E)=W(E)\operatorname{sgn}(u_1-u_0)\), and numerator components \(q_0=-Em\), \(q_1=\sqrt{E^2-1}\,m\). Their ordinary energy masses cancel identically, their relative norms are at most one, and their threshold equals \(\mathcal C_{01}\). Scaling gives the desired defect e.

A parity-symmetric version uses equal ordinary masses in rows ±1 and their mean threshold value in (16); its second capacity weight becomes \(2H_1/\sqrt{E^2-1}\). No parity assumption is needed for the two-row statement. For fixed spins on these macroscopic intervals the two reserve weights have the same exponential action, so the unresolved factor is the true threshold contrast.

## Quantitative gap

The direct coefficients do not settle that contrast. In the two-spin case,

\[
u_1(E)-u_0(E)
=3-\bigl[(P_C^{-1}h)_1(E)-(P_C^{-1}h)_0(E)\bigr].
\tag{17}
\]

The inverse response can cancel the direct difference 3. The known inverse and smoothed-row bounds give upper estimates; they supply no useful lower bound for (16), nor for the normalized scalar defect in (10). A general norm upper bound for u also does not provide a lower bound for its distance from the moment span.

The physical moment proof controls \(V_N\) through an exact Bessel recurrence and a constrained Stieltjes module. The extra row u is a full inverse response and is not shown to belong to that module. Substituting N + 1 into its interpolation estimate is therefore unjustified. Likewise, the threshold corrector \(H\operatorname{sgn}u\) from the unconstrained optimizer generally changes the thermal moments; equations (2)–(8) quantify the missing annihilator requirement.

Analytic endpoint separation alone cannot establish affordability. As an illustration of that limited evidence, the artificial scalar rows

\[
u_a^{\rm ex}(E)=-(1-E/C)^{\lceil10a\rceil}
\]

are analytic, have value −1 at the scalar origin, and have only an exponential-in-a bound on every fixed disk in the square-root macroscopic coordinate. Yet their weighted norm on \(\mathcal D_a\) is at most

\[
\operatorname{poly}(a)
\exp\{[4\pi\sqrt{21/100}-10\log5]a\},
\]

which decays exponentially. Even an order-one threshold target for these rows would require an exponentially large relative output. This is not a counterexample for the canonical row u; it shows why endpoint normalization, analyticity, and the available type of upper norm bound alone cannot supply the needed lower capacity.

Finally, neither successful reserve correction controls the full Schur energy. With \(T=S^{-1}\), a moment-preserving correction q changes the shell energy norm by at most

\[
\sqrt{\langle r_0+q-g,T(r_0+q-g)\rangle}
\le\sqrt{\langle r_0-g,T(r_0-g)\rangle}
+\sqrt{\langle q,Tq\rangle}.
\tag{18}
\]

The last term still requires an estimate for the actual correction. The present progress is exact finite-a compatibility, an attained optimal moment-annihilator correction, a quantitative augmentation criterion, and an all-window spin-balanced alternative. A bound for \(R_{N(a)}\) or for the spin-contrast capacity relative to the true defect, together with the independent Schur-energy estimate, remains necessary for a complete construction.

## Review

An independent reviewer rederived the quotient-space correction, then read this full note and accepted it without a mathematical correction. The review checked the augmentation bound for nonunique best approximants, the scalar analytic domain without a Hilbert threshold vector, the full-source sign in (11), weighted-median attainment and both spin constructions, and the deliberately limited scope of the artificial analytic example. No numerical experiment or finite kernel approximation enters these results.


A separate [root review](../work/threshold-geometry-review.md) records the domain, quantifier, and objective checks for this result.
