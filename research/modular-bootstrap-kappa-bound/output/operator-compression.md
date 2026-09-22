# Full operator compression with threshold control

This note reduces the full compact physical repair problem to a finite set of coefficients with explicit operator, energy, and threshold errors. The reduction includes all spin rows of the shaped shell and the entire continuous energy interval. It is not obtained by selecting a finite list of thermal moments. At any prescribed exponential accuracy in the large parameter, the retained rank is O(a²), under the inherited quantitative analytic kernel estimates.

The result supplies a route to a rigorous physical certificate. It does not evaluate the resulting optimizer, supply the missing canonical kernel point evaluator, or prove an improved κ. Every finite coefficient and continuous integral used below would still need rigorous evaluation before the reduction becomes a numerical certificate.

## Analytic input and shaped space

Use the canonical symmetric completion from [the inverse theorem](inverse-rate.md). Fix \(0<\kappa<\beta<\gamma<1\), \(B=\beta a\), \(C=\gamma a\), and \(D=2C\ge2\). Let

\[
L=\Omega_B,\qquad A=\Omega_C\setminus L,\qquad
\mathcal H_C=L^2(\Omega_C,d\omega),\qquad
P_C=I+R_C.
\]

Every point of Ω_C has \(E\le D\) and \(|J|\le D\); rows supported only at a spin endpoint have zero Hilbert mass. The shaped space embeds isometrically into the rectangular energy band \(E\le D\). Therefore the real kernel and analytic row estimates in [the global inverse input](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md), (GI5)–(GI13), apply after extending an input by zero.

Write \(K_0=345895983\). For physical energies below D, the input gives

\[
|R_{jJ}(e,E)|\le K_0D\sqrt{eE},\qquad
\sum_J\int_{E\le D}E\,d\omega_J\le3D^2,
\qquad
\sum_J\int_{E\le D}\sqrt E\,d\omega_J\le3D^2.
\tag{1}
\]

For every unit \(f\in\mathcal H_C\), define the analytically continued output row

\[
F_j(z)=(R f)_j(Dz^2),\qquad
H_j(z)=F_j(z)\ (j\ne0),\qquad H_0(z)=F_0(z)/z.
\]

The scalar quotient has its removable value at zero, with the same square-root branch as the inherited rank term. The exact input is

\[
H_j\text{ entire},\qquad
\sup_{|z|\le1000}|H_j(z)|\le e^{12700D}.
\tag{2}
\]

This is a bound for every unit input, not just a bound on one source response. Positivity on the rectangular band also gives the explicit, conservative coercivity constant

\[
P_C\succeq mI,\qquad m=e^{-51000D}.
\tag{3}
\]

Any better rigorously available lower bound m may replace (3). The sharp asymptotic inverse exponent does not by itself give a chosen finite-scale constant without its corresponding starting scale and prefactor.

## Finite rank and operator error

For an integer N≥0, truncate every H_j at Taylor degree N at zero, evaluate at \(z=\sqrt{E/D}\), restore the scalar factor z, and restrict the output to Ω_C. This defines a bounded linear finite-rank operator \(F_N\). Set

\[
\delta_N=\frac{e^{12700D}1000^{-N}}{999},\qquad
L_D=\sqrt{1+2D\log(2D)},\qquad \tau_N=L_D\delta_N.
\]

Cauchy's coefficient estimate on the radius-1000 circle gives a uniform row remainder at most δ_N for \(0\le z\le1\). In the scalar row the output error is at most \(z\delta_N\), so

\[
\int_0^D z^2\delta_N^2\,\frac{dE}{E}=\delta_N^2.
\]

Each nonzero row has reference mass at most \(\log(2D)\), and there are at most 2D such rows. Hence

\[
\boxed{\|R_C-F_N\|\le\tau_N,\qquad
\operatorname{rank}F_N\le(2D+1)(N+1).}
\tag{4}
\]

There is no constant scalar output in this construction. Discarding the restored z factor would invalidate the Hilbert estimate at the origin.

Define

\[
\widetilde R_N=\frac{F_N+F_N^*}{2},\qquad
\widetilde P_N=I+\widetilde R_N.
\]

Because R_C is selfadjoint,

\[
\|P_C-\widetilde P_N\|\le\tau_N,
\qquad
\operatorname{rank}\widetilde R_N\le2(2D+1)(N+1).
\tag{5}
\]

If \(\tau_N<m\), then \(\widetilde P_N\succeq(m-\tau_N)I\), and the resolvent identity gives

\[
\boxed{\|P_C^{-1}-\widetilde P_N^{-1}\|
\le e_N:=\frac{\tau_N}{m(m-\tau_N)}.}
\tag{6}
\]

The shell inverse \(S^{-1}\) is the shell-to-shell block of \(P_C^{-1}\), so the corresponding approximate block has the same norm error bound. This observation includes the low-shell coupling; it does not approximate S by dropping that coupling.

For example, to obtain \(e_N\le e^{-qD}\) for any fixed q>0, it suffices to choose

\[
N\ge\frac{(12700+102000+q)D+\log(2L_D/999)}{\log1000}.
\tag{7}
\]

Indeed this makes \(\tau_N\le\tfrac12m^2e^{-qD}<m/2\), and (6) is at most \(2\tau_N/m^2\). The ceiling of the positive right side is allowed. Thus exponential inverse accuracy requires N=O(D), and rank O(D²)=O(a²). The constants inherited from (2)–(3) are very large; (7) is an existence and complexity bound, not an efficient implementation claim.

## Threshold without an unbounded Hilbert functional

The threshold weights are \(c_0=-1\) and \(c_J=2d(|J|)\) for J≠0, as in [the anchor input](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-anchor-constants.md). Let \(\mathfrak a\) denote their action on ordinary finite measures. The vector c on Ω_C is not in \(\mathcal H_C\), because its scalar component is constant at zero. We never apply a bounded Hilbert functional represented by c on the full space.

Instead define the smoothed row h by

\[
\langle h,f\rangle=\mathfrak a((R_Cf)\,d\omega).
\tag{8}
\]

This is a bounded functional. Indeed \(|c_J|\le4\sqrt D\), and (1) gives the pointwise bound

\[
|h_J(E)|\le12K_0D^{7/2}\sqrt E,
\qquad
\boxed{\|h\|\le H_D:=12\sqrt3K_0D^{9/2}.}
\tag{9}
\]

Absolute convergence follows from the same estimate, including the scalar origin, so Fubini and Hilbert representation are justified.

Similarly, define \(h_N\) by

\[
\langle h_N,f\rangle=\mathfrak a((F_Nf)\,d\omega).
\]

This is a finite linear combination of the Taylor coefficient representers, hence lies in the finite-dimensional range of \(F_N^*\). This definition does not require c to be a Hilbert vector. The scalar remainder integrates to at most \(2\delta_N\) against its threshold weight. The nonzero rows give at most \(8D^{3/2}\log(2D)\delta_N\). Consequently

\[
\boxed{\|h-h_N\|\le b_N:=
[2+8D^{3/2}\log(2D)]\delta_N.}
\tag{10}
\]

For an ordinary, Hilbert numerator f, put \(\sigma=P_C^{-1}f\). The identity \(\sigma=f-R_C\sigma\) makes σ ordinary by smoothing and proves the exact formula

\[
\mathfrak a(\sigma\,d\omega)
=\mathfrak a(f\,d\omega)-\langle h,P_C^{-1}f\rangle.
\tag{11}
\]

Thus threshold control uses the bounded smoothed row and the inverse, in addition to the directly known ordinary mass of f. No operator-norm approximation is applied to an unbounded threshold functional.

## Uniform energy and threshold certificate

Fix the low numerator n from the vacuum deletion, and let r be a real shell output with \(|r|\le\varepsilon H\). Write \(f=(n,r)\). Its true seed and total compact energy are

\[
\sigma=P_C^{-1}f,\qquad
Q(f)=\langle f,P_C^{-1}f\rangle.
\]

This is the total energy, including the low source. Define the proxies

\[
\widetilde Q_N(f)=\langle f,\widetilde P_N^{-1}f\rangle,
\]

\[
\widetilde\theta_N(f)=
\mathfrak a(n\,d\omega)+\langle c_A,r\rangle
-\langle h_N,\widetilde P_N^{-1}f\rangle.
\tag{12}
\]

The shell vector \(c_A\) is in \(L^2(A,d\omega)\), since A is bounded away from zero and has finite reference mass. The threshold proxy in (12) is defined by that formula; no assertion identifying it with the threshold of an arbitrary approximate Hilbert seed is needed.

Put

\[
Z_\varepsilon=\sqrt{\|n\|^2+\varepsilon^2\|H\|_{L^2(A)}^2},
\qquad
\rho_N=H_De_N+\frac{b_N}{m-\tau_N}.
\]

Equations (6), (9), (10), and (11) give the uniform, full-box estimates

\[
\boxed{|Q(f)-\widetilde Q_N(f)|\le e_N Z_\varepsilon^2,}
\]

\[
\boxed{|\mathfrak a(\sigma\,d\omega)-\widetilde\theta_N(f)|
\le\rho_NZ_\varepsilon.}
\tag{13}
\]

All spin rows and every point of the shell remain in these estimates. Since the vacuum source norm and the reserve norm grow at most exponentially in a under the inherited estimates, choosing a larger fixed coefficient in N=O(a) makes the errors in (13) as small as any prescribed exponential scale. This does not bound the optimizer itself; it only controls the error in an approximation to it.

## Exact finite-coefficient obstacle problem

Let U be an isometry from \(\mathbb R^k\) onto the span of the ranges of \(F_N\) and \(F_N^*\), omitting linear dependencies. Here \(k\le2(2D+1)(N+1)\), and \(h_N\in\operatorname{ran}U\). There is a symmetric matrix A_N with

\[
\widetilde P_N=I+UA_NU^*,\qquad I+A_N\succ0,
\]

\[
\widetilde P_N^{-1}=I+UM_NU^*,\qquad
M_N=(I+A_N)^{-1}-I.
\tag{14}
\]

The matrix M_N need not be positive. The full operator in (14) is positive, which is what makes the optimization below strictly convex.

Set

\[
\widetilde u_N=c_A-\pi_A\widetilde P_N^{-1}h_N,\qquad
\widetilde d_N=s-\mathfrak a(n\,d\omega)
+\langle h_N,\widetilde P_N^{-1}(n,0)\rangle.
\]

The proxy threshold \(\widetilde\theta_N(n,r)=s\) is precisely
\(\langle\widetilde u_N,r\rangle=\widetilde d_N\). Assume \(\widetilde u_N\ne0\) and the strict threshold margin

\[
|\widetilde d_N|<\varepsilon\int_AH|\widetilde u_N|\,d\omega.
\tag{15}
\]

The unique minimum of \(\widetilde Q_N(n,r)\) over this threshold slice of the box has a finite scalar multiplier ξ. If \(U_A=\pi_AU\), \(z_0=U^*(n,0)\), it is exactly characterized by

\[
\boxed{
\begin{aligned}
r&=\operatorname{clip}_{[-\varepsilon H,\varepsilon H]}
\bigl(\xi\widetilde u_N-U_AM_Nz\bigr),\\
z&=z_0+U_A^*r,\\
\widetilde d_N&=\langle\widetilde u_N,r\rangle.
\end{aligned}}
\tag{16}
\]

To prove this, the shell gradient of \(\tfrac12\widetilde Q_N(n,r)\) is \(r+U_AM_N(z_0+U_A^*r)\). The box normal-cone condition with the scalar threshold multiplier is equivalent to the first equation of (16). A supporting slope for the finite scalar threshold value function exists under (15), exactly as in [the physical optimizer theorem](shell-optimizer.md). Strict convexity gives necessity and sufficiency and a unique output r. The remaining two equations express its moments and threshold without approximation.

Thus (16) has only k+1 real unknown coefficients. It still contains exact continuous integrals over A, and clipping is performed as a function, not at sampled points. At an extremal threshold one must use a limiting multiplier or optimize on the threshold face. If \(\widetilde u_N=0\), feasibility requires \(\widetilde d_N=0\), and the scalar equation is omitted.

## Repairing the true threshold

The true output threshold row is

\[
u=c_A-\pi_AP_C^{-1}h,
\qquad \|u-\widetilde u_N\|\le\rho_N.
\]

It agrees with the row \(S^{-1}\zeta\) in the physical optimizer theorem, because both represent threshold change under shell output variation.

Suppose a candidate \(r_0\) has proxy threshold s and fits the smaller box \(|r_0|\le(\varepsilon-\sigma)H\), with \(0<\sigma<\varepsilon\). Put

\[
p=H\operatorname{sgn}\widetilde u_N,\qquad
\alpha_-=\int_AH|\widetilde u_N|\,d\omega-\rho_N\|H\|_2.
\]

If \(\alpha_->0\), then \(\alpha=\langle u,p\rangle\ge\alpha_->0\). Let

\[
f_0=(n,r_0),\qquad
 e=s-\mathfrak a(P_C^{-1}f_0\,d\omega),\qquad
r=r_0+(e/\alpha)p.
\tag{17}
\]

The true threshold is exactly s. Since \(|e|\le\rho_NZ_{\varepsilon-\sigma}\), this r also fits the full box whenever

\[
\rho_NZ_{\varepsilon-\sigma}\le\sigma\alpha_-.
\tag{18}
\]

The true total energy has the sufficient upper bound

\[
\boxed{
\sqrt{Q(n,r)}
\le\sqrt{\widetilde Q_N(f_0)+e_NZ_{\varepsilon-\sigma}^2}
+\frac{\rho_NZ_{\varepsilon-\sigma}}{\alpha_-}
\frac{\|H\|_2}{\sqrt m}.}
\tag{19}
\]

This is the triangle inequality in the \(P_C^{-1}\) norm and its bound by \(m^{-1/2}\) times the Hilbert norm. It is conservative but treats the true threshold and true energy jointly. If (19) fits the chosen total-energy budget, the candidate supplies the actual compact shell repair; the inherited remote-tail estimate then applies. The existence formula (17) does not pretend that the exact values of e and α have already been numerically evaluated.

## Complementary exclusion certificate

The same approximation gives a lower certificate without knowing the true threshold row numerically. Define the relaxed proxy value

\[
\mathcal L_N(\varepsilon)=
\min_{\substack{|r|\le\varepsilon H\\
|\widetilde\theta_N(n,r)-s|\le\rho_NZ_\varepsilon}}
\widetilde Q_N(n,r)-e_NZ_\varepsilon^2,
\tag{20}
\]

with value +∞ if the displayed feasible set is empty. Otherwise the minimum exists by weak compactness of the box, weak closure of the affine threshold slab, and lower semicontinuity of the positive quadratic form. Its unique minimizing output is a finite-coefficient obstacle problem of the same type as (16), with a scalar interval constraint in place of the threshold equality. Endpoint multiplier qualifications remain necessary.

Every truly threshold-feasible output in the full box belongs to this relaxed set by (13), and its true energy is at least its proxy energy minus the displayed uniform error. Therefore

\[
\inf_{\substack{|r|\le\varepsilon H\\
\mathfrak a(P_C^{-1}(n,r)\,d\omega)=s}}Q(n,r)
\ge\mathcal L_N(\varepsilon).
\]

If the relaxed set is empty, the true problem is infeasible. If \(\mathcal L_N(\varepsilon)\) exceeds the proposed total-energy budget, that budget is impossible. In the other direction, (17)–(19) turn a proxy candidate with strict margins into a true repair. These are complementary certified reductions; neither conclusion follows until its actual continuous optimizer bounds or candidate margins have been established.

## Evidence boundary

The approximation theorem is conditional on the explicitly cited canonical kernel, analyticity, and positive-compression inputs. It proves full-operator and threshold error bounds, an exact finite-coefficient formulation of the approximate optimizer, and a sufficient correction criterion for a true optimizer candidate. It does not solve (16), evaluate central continuation coefficients, certify its continuous integrals, or produce a new spectrum. The next substantive task is a bound for the optimizer at the desired exponential scale; rank control alone does not supply that bound.

The complete proof, including the relaxed-threshold exclusion certificate, passed [independent review](../work/operator-compression-review.md). The [concentration comparison](concentration-transfer.md) applies its raw finite-rank estimate to bound the number of actual small shell eigenvalues.
