# A centered variational test for a selected prefix

## Result and limit

There is an explicit physical dual test for whether a proposed integer prefix admits an exact positive real tail which differs from a specified reference by finite weighted energy. The test includes the vacuum, the true thermal cap, and a retained positive reserve. Its finite versions have minimizers; minimizing over the free integer prefix also attains a finite optimum when one exists. At a fixed cutoff, bounded values of these explicit dual problems give a convergent Galerkin construction of a positive full-crossing tail.

This criterion must be centered at a reference carrying the vacuum's thermal growth. The bare vacuum functional has infinite dual norm in every reserve metric dominated by an exact positive real modular comparator. An explicit imaginary-axis crossing row proves this. Consequently a positive real comparator cannot be used as a finite-energy vector supplying the whole vacuum completion.

The centered criterion does not yet select an unbounded compatible sequence of integer prefixes. A real comparator bounds the relaxed prefix problem, while the integer minimum can be larger. Also, a bound for the current tail energy does not bound the sum of promotion energies: the energy already frozen into the prefix must be included. These are precise remaining premises, rather than an assumed inverse or an assumed bound for the injections.

The conventions are those of [the problem](../../input/problem.md), [the common-space recursion](../cumulative-jet/transition.md), and [the weighted reserve estimate](../cumulative-jet/reserve.md). No positive integer modular spectrum or new κ interval is claimed.

## Common reference

Fix λ = 2π, 0 < σ < λ, a cutoff H, and a purity clearance δ ≥ 0. Use every integer spin on

\[
\Omega_H^\delta=\{(E,J):E>\max(H,|J|+\delta),\ J\in\mathbb Z\}.
\tag{1}
\]

Let ρ > 0 be a fixed weight and m ≥ 0 a fixed reference density. Assume both have finite absolute thermal integrals at every positive temperature. The density m is the proposed physical reference; ρ specifies a metric and need not equal m. Write

\[
\mathcal H=L^2(\Omega_H^\delta,\rho\,dE\,d\#J),
\qquad \eta=\rho u,
\qquad
\|\eta\|_\rho^2=\|u\|_{\mathcal H}^2.
\tag{2}
\]

For a positive integer prefix I supported in b ≤ E ≤ H, the candidate primary measure is

\[
\mu=I+(m-\eta)\,dE\,d\#J.
\tag{3}
\]

All fixed gap atoms are included in I. The variational and compactness statements also allow a fixed positive background measure ν outside \(\Omega_H^\delta\), provided ν is pure, has integer spin and all-temperature thermal convergence, and is supported above H. For the intended off-edge application its support lies in \(\{E>H,\ |J|\le E\le|J|+\delta\}\). Add ν to (3), its row outputs to (6)–(7), and its thermal transform to the reference side of (32); the same variational and compactness proofs apply. All displayed formulas use the zero-background case. The later bare-vacuum obstruction does not allow an extra infinite background to carry the vacuum growth.

Let θ ∈ [0,1) be the retained fraction of the reference. The constraint

\[
u\le c:={(1-\theta)m\over\rho}\quad\text{almost everywhere}
\tag{4}
\]

ensures m−η ≥ θm. The function c need not belong to \(\mathcal H\). The set

\[
C_c=\{u\in\mathcal H:u\le c\text{ almost everywhere}\}
\tag{5}
\]

is closed and convex and contains zero. Closedness follows, for example, by taking an almost-everywhere convergent subsequence of any strongly convergent sequence in this set. A strongly closed convex set in a Hilbert space is weakly closed.

Use the real and imaginary parts of the actual full-crossing derivative features at i through order d, together with the cap feature exp(−σE). Denote this finite list by \(\psi_1,\ldots,\psi_{r_d}\). Every crossing feature is exp(−λE) times a polynomial in E and J; purity and the thermal assumptions make all these features elements of \(\mathcal H\).

For a crossing row ψ, define its target by

\[
r_I(\psi)=K_{\rm vac}(\psi)+\int\psi\,dI+
\int_{\Omega_H^\delta}\psi m.
\tag{6}
\]

Here \(K_{\rm vac}(\psi)\) means the same derivative of the fixed vacuum crossing residual. For the cap row, with prescribed cap T, use instead

\[
r_I(e^{-\sigma E})=
\int e^{-\sigma E}\,dI+
\int_{\Omega_H^\delta}e^{-\sigma E}m-T.
\tag{7}
\]

Thus (3) has the required rows and cap exactly when

\[
\langle u,\psi_j\rangle_{\mathcal H}=r_I(\psi_j)
\quad(1\le j\le r_d).
\tag{8}
\]

A redundant list is allowed. Its target is compatible with every relation among physical rows: analytic continuation in each energy sector extends a vanishing tail relation to the prefix and the four signed polar vacuum terms, while the cap exponential is independent of the polynomial times exp(−λE). Alternatively all formulas below can be read in the row coefficient space; an incompatible relation would simply make the dual value infinite.

## Exact positive dual

Define the minimum energy, with value +∞ for an empty feasible set, by

\[
\mathcal E_d(I)=
\inf\left\{{1\over2}\|u\|_{\mathcal H}^2:
u\in C_c,\ \langle u,\psi_j\rangle=r_I(\psi_j)\right\}.
\tag{9}
\]

For c ≥ 0 define the scalar function

\[
j_c(q)=\sup_{v\le c}\{qv-v^2/2\}
=\begin{cases}
q^2/2,&q\le c,\\
cq-c^2/2,&q>c.
\end{cases}
\tag{10}
\]

Equivalently, \(j_c(q)=q^2/2-(q-c)_+^2/2\). This identity is pointwise; the piecewise formula avoids subtracting two possibly divergent integrals. We have 0 ≤ j_c(q) ≤ q²/2.

For \(f=\sum_j\alpha_j\psi_j\), put \(r_I(f)=\sum_j\alpha_jr_I(\psi_j)\). Then

\[
\boxed{
\mathcal E_d(I)=
\sup_{\alpha\in\mathbb R^{r_d}}
\left\{r_I(f)-\int_{\Omega_H^\delta}\rho\,j_{c(E,J)}(f(E,J))\right\}.}
\tag{11}
\]

This is an exact expression in physical test functions and ordinary integrals. It contains no inverse of a frame matrix. If the dual supremum is attained at f, its primal optimizer is the clipped row combination

\[
u=\min(f,c),\qquad \eta=\rho\min(f,c).
\tag{12}
\]

Dual attainment is not needed for (11) or for existence of a finite-energy primal minimizer.

**Proof.** Let \(J(u)=\|u\|^2/2+\iota_{C_c}(u)\). Its conjugate is

\[
J^*(f)=\int\rho j_c(f).
\tag{13}
\]

Indeed the pointwise maximizer min(f,c) is measurable and has absolute value at most |f|, so it belongs to \(\mathcal H\) and attains the integral supremum. Let B be the bounded map in (8). The value function \(v(r)=\inf_{Bu=r}J(u)\) is proper, convex, and lower semicontinuous in the finite-dimensional output space. To verify lower semicontinuity at a sequence with bounded values, take corresponding almost minimizers. Coercivity bounds them in \(\mathcal H\); a weakly convergent subsequence retains the finite rows and the constraint C_c, and its norm is no larger than the limit inferior. The same argument gives a unique minimizer when the value is finite. The finite-dimensional biconjugate identity gives

\[
v(r)=\sup_\alpha\{\alpha\cdot r-J^*(B^*\alpha)\},
\]

which is (11). This argument requires neither an interior point in the infinite-dimensional cone nor a Slater assertion. ∎

Without (4), the scalar conjugate is q²/2. The corresponding full signed minimum is therefore

\[
\mathcal E^{\rm signed}_\infty(I)=
{1\over2}
\sup_{f\in\bigcup_d\operatorname{span}(\psi_1,\ldots,\psi_{r_d}),\ f\ne0}
{|r_I(f)|^2\over\int\rho|f|^2}.
\tag{14}
\]

Finiteness is equivalent to a bounded source functional on the physical feature span and hence to a finite-energy signed representative. Positivity requires the stronger clipped test (11); the linear dual norm alone does not imply it.

## Fixed-cutoff Galerkin theorem

Keep H, I, m, ρ, θ, and T fixed, and increase d through all orders. Then the following are equivalent:

* The explicit dual values in (11) are uniformly bounded.
* There is a density η of finite weighted energy such that (3) has full modular crossing, cap T, and m−η ≥ θm.

When these conditions hold, the minimizers \(u_d\) converge strongly in \(\mathcal H\) to the unique minimum-energy full solution. Moreover,

\[
\|u_D-u_d\|^2\le\|u_D\|^2-\|u_d\|^2
\quad(D\ge d),
\tag{15}
\]

and, for any increasing sequence of depths,

\[
\sum_n\|u_{d_{n+1}}-u_{d_n}\|^2
\le\|u_\infty\|^2-\|u_{d_0}\|^2.
\tag{16}
\]

**Proof.** The feasible sets at a fixed cutoff are nested closed convex sets. If their minimum norms are bounded, weak compactness gives a common feasible limit; each finite row is eventually imposed. The variational inequality for projection of zero onto the older feasible set gives
\(\langle u_d,u_D-u_d\rangle\ge0\), proving (15). Norms increase to a finite limit, so (15) gives strong convergence and (16) follows by summing.

Finite energy implies absolute thermal convergence of the correction at every t > 0:

\[
\int e^{-\lambda tE}|\eta|
\le\|\eta\|_\rho
\left(\int\rho e^{-2\lambda tE}\right)^{1/2}.
\tag{17}
\]

Together with purity, this gives local normal convergence in a complex neighborhood of every physical point. The residual is real analytic on the connected upper half-plane; all its derivatives at i vanish, so full crossing follows. Integer spin supplies T invariance. The converse follows by using the full solution as a competitor at each finite depth. ∎

This theorem resolves a representability premise at one cutoff. Its hypothesis is an explicit family of vacuum-and-prefix dual inequalities, not a bound assumed for a previously defined injection sequence. It does not show that a specified integer prefix passes those inequalities.

## A free finite integer prefix

Fix H, a retained gap atom such as \(I\ge\delta_{(b,0)}\), and cap T. The pin requires an atom at b but allows additional atoms to collide with it; exact total multiplicity one would not be a closed condition. Positive integer prefixes satisfying this pin and \(P_I(\sigma/\lambda)\le T\) have at most

\[
M=\lfloor T e^{\sigma H}\rfloor
\tag{18}
\]

atoms counted with multiplicity. Their energies lie in the compact interval [b,H], and only finitely many integer spins occur. They form a compact space: represent each as at most M points in the finite disjoint union of its allowed compact spin intervals, pass to symmetric products, and take the finite union over the possible counts. Purity, the cap inequality, and the exact pin are closed conditions. Colliding atoms retain their integer total multiplicity.

The map \(I\mapsto\mathcal E_d(I)\) is lower semicontinuous, since (11) is a supremum of continuous affine functions of I. Consequently

\[
e_d(H)=\min_{I\text{ in this compact prefix class}}\mathcal E_d(I)
\tag{19}
\]

attains its minimum whenever its value is finite. If \(\sup_d e_d(H)<\infty\), choose minimizers and take a convergent subsequence of their prefixes and a weakly convergent subsequence of their corrections. Every fixed row passes to the limit, so the limiting integer prefix has a positive full-crossing real tail of finite energy. Conversely such a prefix bounds every value in (19).

This is a genuine finite-prefix selection rule and a compactness theorem. It is not yet a quantitative bound on (19). A positive real comparator bounds the relaxed minimum from above. The relaxed minimum is at most the integer-restricted minimum, so this gives no upper bound on the latter. The energy of one real comparator need not bound the integer minimum in either direction. In particular one cannot exchange the integer minimum in (19) with the supremum in (11) without an additional argument.

## What rounding can transfer

There is a precise finite-depth comparison estimate. Suppose η is feasible for a prefix I at depth d and leaves reserve \(\theta_0m\), where \(\theta_0>\theta\). Let \(I'=I+\xi\), and let w be an actual physical-row representative of ξ through depth d, including the cap. If

\[
|w|\le(\theta_0-\theta)m,
\tag{20}
\]

then η+w is feasible for I′ with reserve θm, and

\[
\boxed{
\sqrt{2\mathcal E_{d,\theta}(I')}
\le\|\eta\|_\rho+\|w\|_\rho.}
\tag{21}
\]

For a cumulative rounding discrepancy in a shell of width ℓ and S spins, the explicit Laguerre representative from the common-frame estimate gives, if ρ ≥ A_H on the reserve domain,

\[
\|w\|_\rho
\le {\sqrt{2\lambda}\,q\sqrt S\over\sqrt{A_H}}
e^{\lambda(\ell+\delta)}
L_{d+1}^{(1)}(-2\lambda(\ell+\delta)).
\tag{22}
\]

Its pointwise relative bound is given in [the reserve calculation](../cumulative-jet/reserve.md#explicit-fresh-source-bound), and can verify (20). Under its stated Cardy threshold the fresh norms in (22) are summable for d = O(H) and bounded shell width.

Equation (21) is the valid quasi-optimality step. It requires a comparator for the old prefix at the new depth. A real exact completion whose prefix differs from the already frozen integer prefix is not such a comparator. Rounding the whole interval [b,H] instead of the latest shell changes ℓ in (22) to order H; the resulting exponential in \(\sqrt{dH}\) cannot be replaced by the bounded-shell estimate. Thus this comparison does not silently transfer a real full completion to an integer sequence.

## The action that controls promotion

For the unconstrained minimum-row policy of the common-space recursion, define its augmented action by

\[
\mathcal A_N=\|t_N\|_\rho^2+
\sum_{n=1}^N\|t_{n-1}\mathbf1_{A_n}\|_\rho^2,
\qquad
A_n=\Omega_{H_{n-1}}^\delta\setminus\Omega_{H_n}^\delta.
\tag{23}
\]

The second term records the correction energy physically frozen into the prefix. The exact balance is

\[
\mathcal A_N=\|t_0\|_\rho^2+
\sum_{n=1}^N\left(2\langle R_{H_n,H_{n-1}}t_{n-1},\ell_n\rangle_\rho
+\|\ell_n\|_\rho^2+\|g_n\|_\rho^2\right).
\tag{24}
\]

If \(\sup_N\mathcal A_N\le C\) and \(\sum_n\|\ell_n\|_\rho\le B\), then

\[
\boxed{\sum_n\|g_n\|_\rho^2\le C+2\sqrt C\,B.}
\tag{25}
\]

Indeed each old tail norm is at most √C; solve (24) for the injection sum and discard the nonpositive initial-energy and fresh-square terms. Bounded current tail energy alone does not bound the left side: (24) still contains the total frozen energy.

The same distinction appears in constrained minimization. Restriction of an old positive minimum remains the minimum for its old outputs after the frozen slice is removed. To prove this, extend any competing new tail by the fixed old slice; it is feasible for the old problem and cannot lower its norm. But increasing the depth or changing an integer prefix changes the remaining affine problem. A comparator must bound the corresponding augmented action, not just one current minimum.

## The bare vacuum dual norm is infinite

Here is a physical obstruction to an incorrectly uncentered comparator argument. Suppose an exact positive real modular primary measure μ\_* exists at vacuum parameter a > 0, with pure support and all-temperature thermal convergence. Suppose the reference metric is a reserve metric in the natural sense

\[
\rho\,dE\,d\#J\le C\,d\mu_*.
\tag{26}
\]

Then no signed primary density η of finite \(\|\eta\|_\rho\) can itself supply the same vacuum completion, even after adding a fixed finite primary prefix. The bare vacuum functional on all actual crossing jets has infinite dual norm.

**Proof.** Put

\[
V(t)=e^{\lambda at}(1-e^{-\lambda t})^2.
\]

For any signed pure completion with convergent absolute thermal sums, thermal modularity gives

\[
P_\eta(t)=t^{-1}[V(1/t)+P_\eta(1/t)]-V(t)
\sim t^{-1}e^{\lambda a/t}
\quad(t\downarrow0).
\tag{27}
\]

The nonvacuum term at 1/t stays bounded by absolute convergence at one and E ≥ 0. The same asymptotic holds for μ\_*. But finite energy and (26) imply

\[
|P_\eta(t)|^2
\le\|\eta\|_\rho^2P_\rho(2t)
\le C\|\eta\|_\rho^2P_{\mu_*}(2t)
\sim {C\|\eta\|_\rho^2\over2t}e^{\lambda a/(2t)},
\tag{28}
\]

contradicting (27). Adding a fixed finite prefix changes its thermal transform by a bounded quantity as t tends to zero and changes its transform at 1/t by at most a bounded quantity, so it does not affect the exponential contradiction.

This also has an explicit actual-crossing witness. At τ = it use

\[
k_t(E)=\sqrt t\,e^{-\lambda tE}
-t^{-1/2}e^{-\lambda E/t}.
\tag{29}
\]

Its vacuum target has magnitude asymptotic to \(t^{-1/2}e^{\lambda a/t}\), whereas

\[
\|k_t\|_{L^2(\rho)}^2
\le2C\left[tP_{\mu_*}(2t)+t^{-1}P_{\mu_*}(2/t)\right]
=O(e^{\lambda a/(2t)}).
\tag{30}
\]

The dual ratio is therefore at least a constant times

\[
t^{-1/2}\exp\left({3\lambda a\over4t}\right),
\tag{31}
\]

and diverges. Boundedness on the union of selfdual jet spaces would give a Riesz density satisfying all jets. Estimate (17) and analyticity would make it a full completion, contradicting (28). ∎

This does not exclude a finite-energy correction to a reference already carrying the vacuum singularity. For such a reference m the necessary condition is instead the centered thermal estimate

\[
\left|P_m(t)+P_I(t)
-t^{-1}[V(1/t)+P_\mu(1/t)]+V(t)\right|
\le\|\eta\|_\rho\sqrt{P_\rho(2t)}.
\tag{32}
\]

It follows by substituting (3) into modularity. Thus a proposed reference must agree with the required vacuum behavior up to the smaller thermal scale allowed by its correction metric.

## A concrete reference test

For illustration, take the spin-uniform reference and weight

\[
m_J(E)=\rho_J(E)=A e^{\gamma\sqrt E}
\quad\text{on }\Omega_H^\delta,
\qquad A>0,\quad\gamma>0.
\tag{33}
\]

The number of available spins at energy E is 2E+O(1). A Gaussian saddle after E = v² gives

\[
P_\rho(t)\sim
{A\gamma^3\sqrt\pi\over2\lambda^{7/2}}
t^{-7/2}\exp\left({\gamma^2\over4\lambda t}\right).
\tag{34}
\]

Indeed the leading integral is \(4A\int v^3e^{-\lambda tv^2+\gamma v}\,dv\), whose center is \(v=\gamma/(2\lambda t)\) and width is of order \(t^{-1/2}\). A fixed cutoff, the fixed purity clearance, and the O(1) spin-count error do not change its leading term.

Any finite-energy correction obeys

\[
|P_\eta(t)|
\le\operatorname{poly}(t^{-1})
\exp\left({\gamma^2\over16\lambda t}\right).
\tag{35}
\]

An exact vacuum completion would require exponent λa and prefactor \(t^{-1}\). If \(\gamma^2/(4\lambda)\ne\lambda a\), the exponential rates already disagree. If they agree, the \(t^{-7/2}\) prefactor in (34) still disagrees with \(t^{-1}\). In either case (35) is too small to repair the discrepancy, and the finite prefix contributes only a bounded term as t tends to zero. Thus the bare reference (33), without an additional infinite background carrying the missing vacuum growth, admits no full modular completion by a finite-energy correction, even signed. For γ = 0 its polynomial thermal growth is likewise insufficient.

This does not invalidate (33) as a metric or as a subcritical lower reserve inside another reference. It excludes identifying a convenient reserve weight with the whole physical reference without checking its vacuum asymptotic.

## A positive thermal center

The detailed thermal compatibility condition can be satisfied constructively; it is stronger than choosing an exponential rate but is not intrinsically impossible. For a > 2 put

\[
r_a(E)=\lambda\left[
I_0(2\lambda\sqrt{aE})
-2I_0(2\lambda\sqrt{(a-1)E})
+I_0(2\lambda\sqrt{(a-2)E})\right],
\qquad E\ge0.
\tag{36}
\]

This is a nonnegative total energy density. Indeed the power series is

\[
r_a(E)=\lambda\sum_{k\ge0}
{(\lambda^2E)^k\over(k!)^2}
\left[a^k-2(a-1)^k+(a-2)^k\right].
\tag{37}
\]

The bracket vanishes for k = 0,1 and is positive for k ≥ 2 by convexity of xᵏ on x > 0. Termwise integration of the nonnegative series, or of the three convergent Bessel series separately, gives

\[
\int_0^\infty e^{-\lambda tE}r_a(E)\,dE
={1\over t}\left[e^{\lambda a/t}-2e^{\lambda(a-1)/t}
+e^{\lambda(a-2)/t}\right]
={1\over t}V(1/t).
\tag{38}
\]

For example, on the full pure domain with δ = 0, distribute this density over integer spins by

\[
m_{a,J}(E)={r_a(E)\over2\lfloor E\rfloor+1}
\mathbf1_{\{|J|\le E\}}.
\tag{39}
\]

Its total primary transform is (38). Therefore vacuum plus this reference satisfies imaginary-axis S crossing exactly: its thermal sum is V + SV. The density is positive, pure, and thermally finite, with a genuine vacuum coefficient one. This assertion is only about thermal crossing; it does not assert full modularity or an integer spectrum.

To prescribe a positive gap b, remove its part below b and add one atom at (b,0). The resulting reference has exact gap b. Its difference from (38) is the transform of a finite signed measure supported on [0,b], hence is entire in t and bounded near t = 0. It still carries every exponentially growing term of the thermal vacuum expression. This supplies an explicit reference passing the necessary hot-thermal asymptotic test, although the removal generally destroys exact thermal crossing.

The allocation in (39) is not selected by (38): many spin distributions have the same thermal transform. Full angular and rational-cusp compatibility impose additional conditions. In particular passing the thermal test does not establish boundedness of the full physical dual (11). Those profile questions are separate from the present variational criterion.

## Outstanding selection premise

The positive dual formula gives an exact, computable finite criterion; fixed-cutoff boundedness gives a real full completion and even selects an integer prefix when the cutoff is fixed. The vacuum obstruction explains why an uncentered finite-energy comparator cannot supply that boundedness. The shell comparison shows exactly what a valid centered comparator must match before rounding is applied.

What remains unavailable is a quantitative upper bound for the integer-restricted values along growing cutoffs, or a bound for the augmented action of a compatible selected prefix policy. Neither ordinary existence of a positive real completion, summability of fresh shell costs, nor boundedness of the current tail norm supplies it. No assumption called a uniform inverse or all-stage feasibility is introduced in place of this missing argument.

## Review

An independent full mathematical review passed on 2026-09-29. It checked the clipped dual and primal attainment without Slater assumptions, Galerkin convergence, compact integer-prefix selection, the retained pin under collisions, the rounding and augmented-action bounds, the physical vacuum witness, both saddle constants, the Bessel normalization and positivity, and the optional background's support and convergence assumptions. The comparator inequality and the closed-pin wording were corrected during review. No mathematical issue remained in the stated results; the unbounded integer selection problem remains open.
