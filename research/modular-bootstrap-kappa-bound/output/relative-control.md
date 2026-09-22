# Relative repair control

Two new results retain the spatial comparison that is lost in the sharp global inverse estimate: a heat-regularized modular dual with a convergent relative pairing, and an exact criterion for controlling a compact shell while bounding the remote tail by seed energy. At the concrete candidate κ = 1/10, thermal windows exclude all reserve-bounded shell profiles with a bounded number of aggregate energy sign blocks from one proposed energy budget. Profiles with growing oscillation remain unresolved. Neither result changes the current feasible κ interval or universal spectral upper bound.

## Convention and premise

Use the shaped set Ω_B, reference measure dω, canonical completion P = I + R, and vacuum source of [inverse-rate.md](inverse-rate.md). All geometric parameters are fixed before a tends to infinity. Write

\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},\qquad
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
 e^{2\pi\sqrt a\mathcal S(E,J)},\quad \epsilon_0=(2^{20}66^6)^{-1}.
\]

The imported estimates give \(\int_{E\le R}E\,d\omega\le3R^2\). Scalar zero and spin openings require their stated ordinary-measure treatment. The source factorization, remainder bounds, canonical modular identity, compression coercivity, and remote observation estimate remain explicit analytic premises. They are not established by the finite computations accompanying this note.

H is a reserve for the inherited integrated polynomial-moment positivity argument. It is not a pointwise lower bound for the vacuum numerator, which vanishes at nonzero-spin openings. Any construction of a discrete positive integer spectrum still requires the complete signed-cell discretization and exact-marker argument.

The separate [relative duality theorem](relative-duality.md) describes the enlarged class of measurable full-S/T repairs. The shell theorem below concerns compact canonical Hilbert seeds. These classes are not identified without an additional representation theorem.

## Convergent thermal dual

Fix \(0<\kappa<\beta<1\), \(B=\beta a\), and \(0<r<1\). Set \(u=(1-r)/(1+r)\). For \(x>0\), let \(s_u(x)\in(0,1)\) be the unique solution of

\[
x=\beta\frac{(1-s^2)(s+u)^2}{s^2(1-u^2)},\qquad
\Phi_u(x)=\beta(s+s^{-1})-x\frac{us+1}{s+u},
\quad\Phi_u(0)=2\beta.
\]

Let \(s_c^2(s_c+u)=u\) and \(x_c=\beta(s_c+u)/[s_c(1-u^2)]>\beta\). Define

\[
D_u(x)=
\begin{cases}
\Phi_u(x),&x\le x_c,\\
-ux+\dfrac{\beta^2u}{x(1-u^2)-\beta},&x\ge x_c.
\end{cases}
\]

For every exact gap repair in the local modular class of the inverse-rate theorem, with its prescribed low vacuum deletion and no added threshold atom,

\[
\boxed{
\liminf_{a\to\infty}\frac1a\log
 \operatorname*{ess\,sup}_{\Omega_B^c}|r_{\rm gap}/H_a|
\ge R_u(\kappa,\beta),}
\]

\[
R_u=2\pi\left[
\max_{0\le x\le\kappa}(2\sqrt x+\Phi_u(x))
-\sup_{x\ge\beta}(2\sqrt x+D_u(x))\right].
\tag{1}
\]

The low source may include the already specified polynomial theta contribution. The complete exterior correction, including its correlated threshold anchor, appears in (1). An infinite relative norm satisfies the inequality trivially.

For every sufficiently small fixed r > 0,

\[
R_u=-2\pi(1-\sqrt\kappa)^2
 +\frac{\pi(1-\kappa^2)}{2\beta}r^2
 +O_{\kappa,\beta}(r^4).
\tag{2}
\]

This strictly improves the earlier cubic thermal lower rate. Its baseline remains negative for sufficiently small r. A negative lower bound does not imply that a small repair exists.

For the proof, apply the Laguerre semigroup \(T_r\phi_n=r^n\phi_n\) to the compact Bessel windows, where \(\phi_n=e^{-2\pi E}L_n(4\pi E)\) and the auxiliary thermal Hankel transform obeys \(H\phi_n=(-1)^n\phi_n\). Form \((T_r-T_{-r})f_{\nu,B}\), normalize its value at zero, and subtract the similarly normalized adjacent order. With fixed ν = 32, this gives an exactly Hankel-odd, threshold-zero witness. Weighted Laguerre convergence places it in the closure of finite thermal null functionals, with absolute pairing against H_a over every spin and energy.

The exact Bromwich representation has a positive source saddle with phase Φ_u. Its full exterior contour bound has phase D_u, including the oscillatory branch; at infinity D_u(x) = −ux + O(1/x). Source noncancellation and the all-spin measure bound then give (1). Near r = 0 the exterior maximum lies in the positive-saddle branch and yields (2). The exact exterior rate is not asserted to equal its contour upper bound for every r.

The complete derivation is in [heat-window.md](../work/heat-window.md), with independent [fixed-order review](../work/heat-review.md). The pinned [program](../work/heat-window.py) and [record](../work/heat-window.json) reproduce exploratory parameter values; 86 fixed-order records were independently replayed. Those values are not interval certificates or global optimizations. The growing-order extension in the working note passed a separate [analytic review](../work/growing-heat-review.md), with 42 numerical records independently replayed. Its numerical nested minimax has no certified bound direction.

There is now an analytic limit on that quantitative route: [heat-family-limit.md](heat-family-limit.md) proves that the existing vertical-contour rate is strictly negative for every fixed \(0<\kappa\le1/4\), \(\kappa<\beta<1\), heat parameter, and nonnegative growing-order parameter. Further optimization of this formula cannot yield a positive exponential obstruction in that range. The subsequent [exact contour shift](heat-saddle.md) improves this envelope but proves that it still has the same range limitation. It additionally bounds the actual single-window ratio in the moderate-heat and large-order regions. The subsequent [contributing-cycle and exterior analysis](heat-tail-lower.md) completes the remaining weak-heat region. Thus the actual ratio for this prescribed single-window family is exponentially small throughout κ ≤ 1/4 for every fixed parameter choice. This does not limit arbitrary window combinations or parameters varying with scale.

## Compact shell criterion

Fix \(0<\kappa<\beta<\gamma<1\), and let \(L=\Omega_{\beta a}\), \(A=\Omega_{\gamma a}\setminus L\). Use the vacuum-only continuous deletion \(n\,d\omega=-\mathbf1_{0<E\le\kappa a}q_a^{\rm vac}\,d\omega\); an atomic marker is handled separately. In block form, write

\[
P_{\gamma a}=\begin{pmatrix}P&K\\K^*&D\end{pmatrix},
\quad S=D-K^*P^{-1}K,
\quad w=P^{-1}n,\quad g=K^*w.
\]

S is positive and invertible on the finite shell. Every Hilbert seed supported in \(\Omega_{\gamma a}\) with prescribed low output n has the form

\[
\sigma=\binom w0+
\binom{-P^{-1}K\eta}{\eta},\qquad \eta\in H_A.
\]

Its shell output is \(r_A=g+S\eta\). Let \(t=\mathfrak a(w\,d\omega)\), and let ζ represent the smoothed threshold functional of the compensated lift. To prescribe total threshold change s requires \(\langle\zeta,\eta\rangle=s-t\). Here s = 6 cancels the raw MWK threshold, whereas s = 0 describes a threshold-preserving local repair.

Given \(R_0>0\) and \(\varepsilon>0\), the three simultaneous requirements

\[
|r_A|\le\varepsilon H_a,\qquad
\langle\zeta,\eta\rangle=s-t,\qquad
\langle\eta,S\eta\rangle\le R_0^2
\]

are feasible if and only if, for every \(y\in H_A\), \(\xi\in\mathbb R\),

\[
\boxed{
|\langle y,g\rangle+\xi(s-t)|
\le\varepsilon\int_AH_a|y|\,d\omega
 +R_0\|S^{1/2}y-\xi S^{-1/2}\zeta\|.}
\tag{3}
\]

This is an exact infinite-dimensional separation criterion. The weighted shell box and the energy ball are weakly compact at fixed a; their support functions give the two terms on the right. No sampled grid or finite Schur matrix replaces the condition.

The orthogonal energy decomposition is

\[
Q_{\rm total}=\langle\sigma,P_{\gamma a}\sigma\rangle
=\langle n,P^{-1}n\rangle+\langle\eta,S\eta\rangle.
\tag{4}
\]

The first term has the sharp source rate

\[
\lim_{a\to\infty}a^{-1}\log
 \sqrt{\langle n,P^{-1}n\rangle}=4\pi M(\kappa,\beta),
\]

where M is the two-branch maximum in [rate.md](rate.md). The inherited observation estimate gives

\[
\sup_{\Omega_{\gamma a}^c}|\mathcal R\sigma/H_a|
\le\operatorname{poly}(a)e^{-4\pi\sqrt\gamma a}
 \sqrt{Q_{\rm total}}.
\tag{5}
\]

Therefore a shell lift whose square-root energy has rate at most \(4\pi M(\kappa,\beta)\) has a decaying remote relative tail whenever \(M(\kappa,\beta)<\sqrt\gamma\). Inequality (3), including its threshold, is the unproved constructive requirement for the candidate below.

## Nonnegative shell obstruction

At the exact rational geometry

\[
(\kappa,\beta,\gamma)=(1/10,1/5,1/4),
\]

put \(M_\beta=M(\kappa,\beta)\) and \(M_\gamma=M(\kappa,\gamma)\). Then

\[
M_\beta=\frac1{\sqrt{10}}+\frac1{\sqrt{50}}<\frac12,
\qquad
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}}>\frac12.
\]

For every family of shell outputs \(0\le r_A\le\varepsilon H_a\), and every compact Hilbert seed producing the prescribed low deletion and that output,

\[
\boxed{
\liminf_{a\to\infty}a^{-1}\log\sqrt{Q_{\rm total}}
\ge4\pi M_\gamma>4\pi M_\beta.}
\tag{6}
\]

This is uniform over a-dependent profiles and all spins, and independent of the threshold prescription. Thus nonnegative shell output cannot satisfy the proposed base-energy cap. Choosing zero output also incurs the enlarged inverse energy, by block inversion.

To prove (6), use the fixed-order cutoff-C windows \(v_C^{(32)}\) and \(v_C^{(33)}\), with \(C=\gamma a\). Their leading interior coefficient ratio increases strictly with E/C. The deleted-source ratio converges to its value at E/a = κ, strictly below every ratio on \([\beta,\gamma-\delta]\). Choose λ between these limiting ratios. The combination \(W=v_C^{(33)}-\lambda v_C^{(32)}\) has a positive deleted-source pairing and is nonnegative on the lower shell. Nonnegative shell output cannot cancel that pairing.

The upper strip, including E ≥ C and high-spin openings, contributes an exponentially smaller amount for every \(|r_A|\le\varepsilon H_a\): choose \(\delta=1/10000\), so

\[
\sqrt\gamma+\sqrt{\gamma\delta}=0.505<M_\gamma.
\]

Finally, the truncated W has energy at most \(e^{-8\pi\gamma a+O(\log a)}\). Energy Cauchy–Schwarz gives (6). This proof also allows a signed bounded profile in the upper strip; its essential sign restriction is on the lower shell.

A signed lower-shell profile can cancel the two moments, so (6) is not an obstruction to every shell repair. For profiles supported in the lower shell, fitting the base-energy cap requires the entire fixed-order window family to be matched to relative accuracy \(e^{-0.656314\ldots a+o(a)}\), while the available weighted total variation grows at rate \(0.617512\ldots\). These distinct exponents alone decide neither feasibility nor impossibility. Substituting orders proportional to a into fixed-order asymptotics would require a new uniform proof.

The full proof and remaining signed moment problem are in [spatial-construction.md](../work/spatial-construction.md), independently checked in [spatial-review.md](../work/spatial-review.md). The [rational checker](../work/verify-shell.py) and [certificate](../work/shell-certificate.json) verify nine finite rate comparisons. They do not certify a solution of (3), a spectrum, or an improved κ.

The new [finite interpolation theorem](finite-shell-moment.md) makes the fixed-mode issue precise. For every fixed number m, explicit signed scalar bumps exactly match m consecutive thermal windows with an exponentially small relative shell norm. Strict total positivity also proves that their next unmatched window retains the enlarged source-energy exponent. This prescription therefore fails the cheaper energy cap even though all its selected moments are solved exactly. Growing mode count, distributed output, and the threshold equation remain substantive requirements.

The [moving-shell theorem](moving-shell-moment.md) now makes the next-mode obstruction uniform over each fixed number of arbitrary ordered positive shapes, including moving or arbitrarily coalescing shapes. An adaptive bounded-coefficient witness annihilates their entire signed span while retaining a nonzero source overlap. Applied to sign blocks of the net energy density after summing over spin, this forces the block count to tend to infinity under the proposed base-energy cap. The result extends to any fixed geometry with M(κ,γ) > √γ. No bound on the necessary growth rate, solution of the threshold equation, or full signed construction follows.

The [limiting extrapolation model](shell-extrapolation-model.md) provides an explicit quantitative target: floor(0.23a) consecutive limiting moments fit within the benchmark reserve, and the exact weighted optimizer has that many sign switches. The physical windows and source targets differ at growing order; the model supplies no upper bound for the full Schur energy or threshold-constrained repair.

The [physical optimizer theorem](shell-optimizer.md) now characterizes the full condition by an attained fixed-energy dual under a strict threshold-energy margin, or a unique minimum-energy metric projection at fixed reserve. A scalar threshold search and a primal–dual gap retain every physical mode. The optimizer need not saturate the reserve everywhere. The separate [physical-window theorem](physical-window-moment.md) gives order-uniform positive entries and exact moment duality, but these do not replace the full energy and threshold equations.

The [operator compression theorem](operator-compression.md) replaces the full compact inverse by identity plus a finite-rank correction with explicit uniform errors. It also approximates the threshold through its bounded smoothed row. A proxy candidate with strict margins can be corrected to the true threshold, while a relaxed proxy minimization supplies a lower energy certificate. The [concentration theorem](concentration-transfer.md) bounds the number of actual small Schur directions by O(a²); it does not prove that arbitrary thermal windows span them or that their required projections fit the reserve.
