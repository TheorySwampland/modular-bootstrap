# Pure-spectrum functional investigation

This investigation uses the full contract in [the statement](../input/statement.md). It establishes a necessary high-spin accumulation property and a limitation of fixed-degree spin-sensitive repair tests. It does not improve the universal value \(K_{\rm HMR}\) in [universal-bound.md](universal-bound.md). Several apparent literature bounds below the accepted positive-\(\kappa\) range require additional hypotheses or have identifiable proof defects.

## Exact consequence of purity

Set \(A=(c-1)/24=a/2\). Pal, Qiao, and Rychkov, [arXiv:2212.04893v3](https://arxiv.org/html/2212.04893v3), 17 May 2023, Theorem 3.1, prove twist accumulation for positive, convergent Virasoro character sums with a normalizable vacuum, \(c>1\), modular invariance, and positive twist gap. Its modular proof in section 3 uses no OPE coefficients.

For the present class, positivity gives mixed-temperature convergence by

\[
\sum_\alpha d_\alpha e^{-\beta_Lh_\alpha-\beta_R\bar h_\alpha}
\le\sum_\alpha d_\alpha e^{-\min(\beta_L,\beta_R)\Delta_\alpha}<\infty.
\]

Analytic continuation transfers physical modular invariance to the two independent chiral variables. One justification is to differentiate the vanishing real-analytic modular difference on the physical section: all its holomorphic Taylor coefficients vanish; the identity then continues on the connected product domain. Thus the theorem's analytic hypotheses hold for the formal torus spectrum without a CFT realization.

The unit's pure condition gives \(h,\bar h\ge A\). The theorem therefore implies

\[
\boxed{\inf_{\alpha\ne\mathrm{vac}}(\Delta_\alpha-|J_\alpha|)=a,
\qquad E_\alpha-|J_\alpha|\longrightarrow0
\text{ along }|J_\alpha|\longrightarrow\infty.}
\]

The approach is from the allowed side. Both spin signs occur in unbounded sequences. These states can have arbitrarily large total dimension \(\Delta=a+|J|+o(1)\), so the conclusion is compatible with a fixed positive dimension-gap parameter \(\kappa\).

Pal and Qiao, [arXiv:2307.02587v2](https://arxiv.org/html/2307.02587v2), Corollary 2.3 and Remark 2.4(3), give a finer fixed-\(c\) result: every sufficiently large integer spin has exponentially many primaries within an \(O(J^{-1/2}\log J)\) twist window about the same threshold. Their simultaneous large-\(c\) result adds uniform low-temperature control and works in a regime with \(J/A^3\to\infty\); that control has not been checked for the construction here.

An immediate construction constraint is that adding a fixed positive margin to purity, \(E\ge|J|+\delta\) for every nonvacuum primary at a fixed \(c\), is impossible for any \(\delta>0\). A gap in total dimension may be protected, but the whole high-spin boundary cannot be shifted inward by a fixed amount.

## Why the stronger twist proposal does not apply

Benjamin, Ooguri, Shao, and Wang, [arXiv:1906.04184v2](https://arxiv.org/html/1906.04184v2), section 5, propose a stronger twist limit \((c-1)/16\) from negative odd-spin vacuum density extremely near the threshold. They explicitly leave control of discretization and other corrections unresolved. Their section 5, footnote 9, assumes finitely many primaries below some \(h<t_{\rm gap}+\varepsilon\); Appendix C discusses accumulation and an additional inverse-Laplace error assumption.

That finite-low-twist assumption is incompatible with the accumulation just proved for a pure spectrum: \(t_{\rm gap}=A\), and every \(\varepsilon>0\) contains infinitely many primaries with \(h<A+\varepsilon\) and unbounded opposite chiral weight. Local finiteness in total dimension does not imply finiteness in one chiral weight. Moreover, the proposed negativity window is exponentially narrow in \(\sqrt J\), whereas the cited rigorous counting window is only polynomially narrow. The latter theorem cannot justify the former approximation.

## Elliptic-point hypothesis audit

The standard \(ST\) fixed point is \(\rho=-1/2+i\sqrt3/2\). The point \(1/2+i\sqrt3/2\) is its \(T\)-translate and gives equivalent constraints for integer spin. At either point, the spectral phase is \((-1)^J\), and the energy damping coefficient is \(t_\rho=\pi\sqrt3\).

Qualls, [arXiv:1412.0383v2](https://arxiv.org/abs/1412.0383v2), proves a \(c/12+O(1)\) gap bound under an **even-spin-only** hypothesis. The unit permits every integer spin. Symmetry under \(J\mapsto-J\), including restriction of a Hilbert operator to its even subspace, is not absence of odd integer spins. This result supplies no universal \(\kappa\) upper bound here.

Gliozzi, [arXiv:1908.00029v4](https://arxiv.org/html/1908.00029v4), section 2, equation (27), imposes the extra truncation condition \(m<n_0\): a common partial sum preserving the signs of \(n_0\) moment equations contains fewer than \(n_0\) primary terms. The paper's resulting \(a+1/(2\sqrt3\pi)\) bound is therefore not obtained from thermal convergence alone. Thermal convergence gives a finite cutoff separately for each finite collection of derivatives, with no bound of that form on its size. No such condition is part of this unit's contract.

## New limitation for fixed-degree spin-sensitive repair tests

This result concerns a repair's **relative-error dual lower test**, with the critical comparison used in [weighted-route.md](weighted-route.md). It is not a universal modular-bootstrap gap theorem.

Fix \(0<\kappa<\beta<1\), \(0<t\le2\pi\), \(\epsilon>0\), and an integer degree bound \(d\ge0\). Let \(\phi_J\) be any fixed, nonzero periodic function of integer spin. This includes \((-1)^J\), an odd-spin projector, and a phase at a rational cusp. Consider

\[
v_{a,p}(E,J)=\phi_J p_a(E/a,J/a)e^{-tE},
\qquad \deg p_a\le d,
\qquad \max_{m,n}|[x^my^n]p_a|=1,
\]

where degree is total degree, and coefficients may depend arbitrarily on \(a\). With the actual inherited gap source \(\nu_{\kappa a}\), put

\[
D_{a,t}(p)=\sum_J\int_{\Omega_{\beta a}^c}|v_{a,p}(E,J)|
\frac{\epsilon e^{2\pi\sqrt a\mathcal S(E,J)}}{(a+E+1)^{10}}d\omega_J(E).
\]

There are constants \(C,c>0\) and a finite starting scale, independent of the coefficient choice, such that

\[
|\langle v_{a,p},\nu_{\kappa a}\rangle|
\le Ca^3e^{(4\pi\sqrt\kappa-t\kappa)a},
\qquad
D_{a,t}(p)\ge ca^{-d-21/2}e^{4\pi^2a/t}.
\tag{P1}
\]

Consequently,

\[
\boxed{\frac{|\langle v_{a,p},\nu_{\kappa a}\rangle|}{D_{a,t}(p)}
\le Ca^{d+27/2}
\exp\!\left[-t\left(\sqrt\kappa-\frac{2\pi}{t}\right)^2a\right].}
\tag{P2}
\]

Actual finite-order modular derivative tests form a subset of this larger polynomial family. The comparison applies to those that annihilate every vacuum or threshold contribution required by their repair identity. No assertion that an arbitrary polynomial is itself a modular null test is used.

### Source proof

On the source band, \(|E/a|,|J/a|\le\kappa\), so coefficient normalization gives a uniform bound on \(|p_a|\). Also

\[
-tE+2\pi\sqrt a\mathcal S(E,J)
\le a(4\pi\sqrt{E/a}-tE/a).
\]

The last function increases on \([0,\kappa]\), since \(t\le2\pi\) and \(\kappa<1\). Integrating the retained vacuum numerator factor \(E\) with

\[
\sum_J\int_{|J|}^b E\,d\omega_J(E)\le3b^2
\]

gives the first bound in (P1); the inherited polynomial theta mass is absorbed as in [rate-review.md](rate-review.md). Periodic \(\phi\) is bounded, so no spin row is omitted.

### Spin-sensitive saddle proof

Choose \(d+1\) distinct fixed integer spins \(j_0,\ldots,j_d\) in one residue class on which \(\phi\ne0\). Set

\[
x_s=(2\pi/t)^2\ge1,\qquad E=ax_s+\sqrt a\,z,\quad |z|\le1.
\]

All these intervals eventually lie in \(\Omega_{\beta a}^c\), because their shape coordinate is \(u(E,j_k)=(E+\sqrt{E^2-j_k^2})/2=E-O(a^{-1})>\beta a\). Uniformly over the selected fixed spins,

\[
\mathcal S(E,j_k)=2\sqrt E+O(a^{-3/2}),
\]

\[
-tE+4\pi\sqrt{aE}
=\frac{4\pi^2a}{t}-t\left(\sqrt E-\frac{2\pi\sqrt a}{t}\right)^2
=\frac{4\pi^2a}{t}+O(1).
\]

On these intervals \(d\omega_{j_k}(E)\ge c_t a^{-1/2}dz\), and the comparison's denominator contributes at least \(c_ta^{-10}\).

Define the bivariate polynomial

\[
P_a(z,j)=p_a(x_s+z/\sqrt a,j/a).
\]

The inverse coefficient transformation

\[
p_a(x,y)=P_a(\sqrt a(x-x_s),ay)
\]

implies \(1\le C_{d,t}a^d\|P_a\|_{\rm coeff}\), because a monomial \(z^m j^n\) has \(m+n\le d\) and costs at most \(a^{m/2+n}\le a^d\). The expression

\[
\sum_{k=0}^d\int_{-1}^1|P(z,j_k)|dz
\]

is a norm on total-degree-at-most-\(d\) polynomials: if it vanishes, the polynomial vanishes identically in \(z\) on \(d+1\) distinct spin lines, so it is identically zero. Finite-dimensional norm equivalence gives a lower bound \(c_{d,t,\phi}a^{-d}\), uniformly over all \(a\)-dependent coefficients. This proves the second bound in (P1). In particular, inserting a factor \(J^m\), or forcing zeros on several low-spin rows, produces only a polynomial loss for fixed degree; it cannot remove the leading saddle.

### Elliptic-point comparison

Let \(L(t)=4\pi\sqrt\kappa-t\kappa-4\pi^2/t\). Then

\[
L'(t)=4\pi^2/t^2-\kappa>0\quad(0<t\le2\pi,\ \kappa<1).
\]

At \(t=t_\rho=\pi\sqrt3\), the exponent in (P2) is strictly more negative than the existing self-dual thermal exponent. Explicitly,

\[
L(t_\rho)-L(2\pi)
=\pi(2-\sqrt3)\left(\kappa-\frac2{\sqrt3}\right)<0.
\]

Thus any fixed-order spin derivative test based at this elliptic point, including fixed periodic spin projections, cannot give a stronger leading relative-error lower exponent for this source and comparison. This conclusion leaves open mixed functionals at several modular points, degree growing with \(a\), nonpolynomial spin dependence, and a different comparison norm. It does not rule out improvements in a spectral-gap functional such as HMR, whose functional class differs from this repair test.

## A recent claimed no-go fails elementary checks

Tierz, [arXiv:2512.00361v1](https://arxiv.org/html/2512.00361v1), 29 November 2025, claims a pure-spectrum no-go theorem. The following direct checks prevent using that claim as an input here.

* In Lemma 2.1, take \(n=1,z=0\). The defined integral has absolute value at most \(\int_{\mathbb R}\operatorname{sech}(\pi w)dw=1\), while its claimed finite-sum expression is \(\operatorname{sech}(i\pi/2)\), which has a pole. This is a finite-versus-divergent contradiction, requiring no numerical integration or choice of normalization.
* In Lemma 2.2, the stated phases give \(S_3=1+e^{2\pi i/3}+1=3/2+i\sqrt3/2\). The displayed claimed formula instead gives \(-3i\).
* The gap lemma in section 4.3 infers a contradiction from \(0=A_{\rm vac}+I\), \(A_{\rm vac}<0\), and \(I\ge0\). These conditions are compatible, for example with \(I=-A_{\rm vac}\). A separating bootstrap functional requires matching signs for the vacuum and allowed spectral contributions.

These are failures of displayed identities and inference rules in the inspected version, not an appeal to the accepted counterexample as authority. They do not establish the opposite of every physical statement in the paper, but its claimed \(\kappa\le0\) conclusion has no usable proof here. Its scalar-channel decomposition also cannot be substituted for the unit's all-spin character expansion.

## Remaining direction

The pure condition is useful as a support restriction in a two-variable modular functional, but the inspected low-order elliptic and rational-phase tests do not strengthen the current universal bound. A potentially effective next step must control an order or localization scale growing with \(a\), or combine chiral temperatures and spin dependence so that the denominator saddle cannot be recovered in a fixed collection of spin rows. Any rational-cusp negativity argument must retain the full accumulated near-boundary spectrum with uniform error control; replacing it by finitely many light-twist atoms is invalid for every admissible pure spectrum.

The source audit, the lightcone theorem transfer, and the bivariate coefficient/saddle proof were independently checked by a `lightcone_audit` subagent. Constants in (P1)–(P2) depend on the fixed temperature, degree, phase period and amplitudes, as well as the fixed source and comparison parameters; no uniform limit in those parameters is claimed. No external messages were sent and no files outside this note were changed.
