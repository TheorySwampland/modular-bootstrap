# A precise conjecture for the optimal large-c modular-bootstrap bound

**Date:** 9 September 2026.

**Question:** Can the optimal large-c bound be stated as a precise mathematical conjecture?

**Answer:** Yes. The optimization problem can be defined exactly without specifying an elementary formula for its asymptotic coefficient. A meaningful conjecture should assert convergence and sharpness, and keep the numerical estimate of that coefficient separate. Sections 1–8 concern the **Virasoro spinless modular bootstrap with positive real spectral weights**. Section 9 formulates the stronger problem with a discrete spectrum, full modular invariance, and integer multiplicities. Neither formulation asserts that actual compact CFTs attain its optimum.

The definitions are a reformulation of standard modular crossing and the Laguerre functional basis. Conjectures A and B below are proposed here to organize the open problem; their exact wording and rational bracket are not attributed to an existing paper.

## 1. Fix the problem before taking a limit

Use c_L=c_R=c>1 and set

$$a_c=\frac{c-1}{12},\qquad y=\frac{\beta_{\rm physical}}{2\pi}>0.$$

The variable y is the imaginary part of the torus modulus, so S acts by y↦1/y. Introduce

$$K_{c,\Delta}(y)=\sqrt y\,e^{-2\pi y(\Delta-a_c)},$$

and the vacuum contribution

$$K_{c,\mathrm{vac}}(y)=K_{c,0}(y)-2K_{c,1}(y)+K_{c,2}(y)
=\sqrt y\,e^{2\pi a_cy}(1-e^{-2\pi y})^2.$$

All nonvacuum contributions use generic nonchiral Virasoro characters; a separate sector of nonidentity chiral primaries is not included. Restricting to zero angular potential removes the spin label, without requiring the physical operators to have spin zero. The reduced partition function is √y |η(iy)|² times the usual partition function. [AJHT, §4.1, Eqs. (4.3)–(4.7)](https://arxiv.org/html/1903.06272).

A spectrum in the relaxed problem is a nonnegative, locally finite Borel measure μ on (0,∞), with

$$\int_0^\infty e^{-s\Delta}\,d\mu(\Delta)<\infty\qquad\text{for every }s>0.$$

Its vacuum multiplicity is fixed to one. It is admissible if

$$\widehat Z_{c,\mu}(y):=K_{c,\mathrm{vac}}(y)+\int_0^\infty K_{c,\Delta}(y)\,d\mu(\Delta)$$

satisfies

$$\widehat Z_{c,\mu}(y)=\widehat Z_{c,\mu}(1/y)\qquad\text{for every }y>0.$$

The Laplace condition ensures convergence and permits finite derivatives to pass through the integral. Define

$$
G(c)=\sup\Bigl(\{0\}\cup
\{g>0:\text{an admissible }\mu\text{ exists with }\operatorname{supp}\mu\subseteq[g,\infty)\}\Bigr).
$$

This is the **primal optimum**. Neither discreteness, integer multiplicities, spin quantization, full two-variable modular invariance, nor OPE consistency is imposed. Adding any of those conditions defines a different optimization problem.

## 2. An exact polynomial definition of the derivative bound

Let L_n denote the ordinary Laguerre polynomial, with normalization

$$L_n(z)=\sum_{k=0}^n {n\choose k}\frac{(-z)^k}{k!}.$$

For N≥1 define the finite-dimensional space

$$\mathcal P_N=\operatorname{span}_{\mathbb R}\{L_1(2x),L_3(2x),\ldots,L_{2N-1}(2x)\}.$$

Here N counts the retained odd-index Laguerre polynomials. For p∈P_N, define the exact vacuum functional

$$
\mathcal V_c[p]=p(-2\pi a_c)
-2e^{-2\pi}p\bigl(2\pi(1-a_c)\bigr)
+e^{-4\pi}p\bigl(2\pi(2-a_c)\bigr).
$$

The finite derivative crossing equations imply

$$
\mathcal V_c[p]+\int_0^\infty e^{-2\pi\Delta}
p\bigl(2\pi(\Delta-a_c)\bigr)\,d\mu(\Delta)=0.
$$

This follows from the standard odd-Laguerre basis; the exponential factors in V_c are the vacuum null-state subtractions. [AJHT, Eqs. (4.8)–(4.13)](https://arxiv.org/html/1903.06272).

Define

$$
B_N(c)=\inf\left\{g>0:\begin{array}{l}
\text{there exists }p\in\mathcal P_N\text{ such that }\mathcal V_c[p]=1,\\[2pt]
p(x)\geq0\quad\text{for all }x\geq2\pi(g-a_c)
\end{array}\right\},
$$

with inf ∅=+∞, and

$$B_{\mathrm{der}}(c)=\inf_{N\geq1}B_N(c)=\lim_{N\to\infty}B_N(c).$$

This last limit exists by monotonicity, because P_N⊂P_(N+1). It is finite once a sufficient number of derivatives is included. No large-c limit has been assumed.

The normalization V_c[p]=1 is legitimate whenever the vacuum action is strictly positive, by rescaling p. The crossing equation then has a positive vacuum term and a nonnegative integral for any proposed gap ≥g, which is impossible. Therefore

$$G(c)\leq B_{\mathrm{der}}(c)\leq B_N(c).$$

This is weak duality. Equality between G(c) and B_der(c) is **not** built into the definitions. In particular, finite-truncation primal–dual optimality does not by itself construct a spectrum obeying crossing at every temperature.

The half-line positivity condition is exact, not a condition sampled at a grid. It can also be written as

$$p(x)=s_0(x)+(x-x_*)s_1(x),\qquad x_*=2\pi(g-a_c),$$

where s_0 and s_1 are sums of squares of real polynomials. Thus, at fixed g and N, this is a finite polynomial/semidefinite feasibility problem with specified coefficients.

## 3. Conjecture A: the optimized derivative limit

> **Conjecture A.** There exists a real number b_V with
>
> $$\frac{109}{1000}<b_V<\frac{112}{1000}$$
>
> such that
>
> $$\boxed{\displaystyle\lim_{c\to\infty}\frac{B_{\mathrm{der}}(c)}{c}=b_V.}$$

The rational interval is a deliberately coarse proposed bracket, not a rigorous confidence interval. The numerical motivation is a slope near 0.1101, conventionally reported as approximately 1/9.08. Different finite-c fit models produce different extrapolated coefficients; those decimals should not be elevated to exact constants. [AJHT, §5.2 and Table 1](https://arxiv.org/html/1903.06272).

Conjecture A has nontrivial content even before b_V is identified in closed form: it asserts that the liminf and limsup agree and locates their common value in a specified interval. It does not assert any particular subleading correction.

The order of operations is part of the statement:

$$b_V=\lim_{c\to\infty}\frac{1}{c}\left[\inf_{N\geq1}B_N(c)\right].$$

At a fixed sufficient finite derivative order, the familiar large-c slope is 1/6. Thus taking c→∞ first does not resolve the conjectured optimal coefficient. A valid upper-bound construction may need N=N(c,ε)→∞. [Friedan–Keller, §3.2](https://arxiv.org/abs/1307.6562).

## 4. Conjecture B: sharpness for the full positive-spectrum problem

Conjecture A defines the optimum of a specified functional hierarchy. To claim optimality for the complete spinless crossing problem, add a matching existence statement.

> **Conjecture B.** Conjecture A holds, and
>
> $$\boxed{\displaystyle\lim_{c\to\infty}\frac{G(c)}{c}=b_V.}$$

Equivalently, the combined conjecture can be expressed without limits. For every 0<ε<b_V, there is c_0 such that, for **every real c≥c_0**, both statements hold:

1. **Upper certificate:** there are a finite N and p∈P_N with V_c[p]=1 and

   $$p(x)\geq0\quad\text{for every }x\geq2\pi\bigl((b_V+\varepsilon)c-a_c\bigr).$$

2. **Lower witness:** there is an admissible nonnegative measure μ_(c,ε), obeying exact crossing for every y>0, with

   $$\operatorname{supp}\mu_{c,\varepsilon}\subseteq[(b_V-\varepsilon)c,\infty).$$

The upper certificate rules out larger gaps. The lower witness proves that a stronger coefficient cannot follow from the same positive-spectrum crossing constraints. It also obstructs any more general functional that legitimately commutes with this spectral integral. This gives asymptotic optimality without having to assume a finite-c infinite-dimensional strong-duality theorem.

A finite list of extremal zeros and positive degeneracies only solves truncated crossing. Turning it into the lower witness requires a limiting measure with controlled tails and all-temperature convergence. Likewise, proving an upper bound alone establishes only one half of optimality.

Requiring μ to be a discrete measure with integer atoms would give a stronger conjecture. Requiring those atoms to come from a full CFT would be stronger again. No such strengthening is implied here.

## 5. A Fourier formulation of the same polynomial problem

For p in the union of the spaces P_N, set

$$H_p(u)=e^{-\pi u}p(\pi u),\qquad f_p(z)=H_p(|z|^2),\qquad z\in\mathbb R^2.$$

With Fourier transform

$$\mathcal Ff(\xi)=\int_{\mathbb R^2}e^{-2\pi iz\cdot\xi}f(z)\,d^2z,$$

the odd Laguerre indices give

$$\mathcal Ff_p=-f_p.$$

The vacuum constraint becomes

$$
H_p(-2a_c)-2H_p(2-2a_c)+H_p(4-2a_c)
=e^{2\pi a_c}\mathcal V_c[p]>0.
$$

The negative arguments are well defined because H_p is entire. For proposed gaps g≥a_c, positivity on the nonvacuum spectrum becomes

$$f_p(z)\geq0\quad\text{whenever }|z|\geq\sqrt{2(g-a_c)}.$$

Thus the derivative optimization can be viewed as a last-sign-radius problem for **two-dimensional Fourier-odd Gaussian-polynomial functions**, subject to a three-point condition at negative squared radii. The locations of those evaluations move with c. The radial Fourier interpretation of Virasoro modular functionals is developed in [HMR, §2.4](https://arxiv.org/html/1905.01319); the normalization above follows directly from the specified Laguerre basis.

If Conjecture A holds, the optimal radius in this formulation scales as

$$\frac{R_c}{\sqrt c}\longrightarrow\sqrt{2\left(b_V-\frac1{12}\right)}\approx0.232.$$

This is structurally different from the U(1)^c problem: there the Fourier dimension grows as 2c, whereas here the Fourier dimension remains two and the vacuum condition moves. A high-dimensional sphere-packing coefficient therefore cannot simply be imported into this Virasoro problem.

The polynomial restriction also avoids assigning complex values to arbitrary Schwartz functions: a general Schwartz function need not admit analytic continuation. Enlarging the functional class requires specifying analytic continuation and swapping conditions explicitly.

## 6. What can and cannot be conjectured responsibly

| Statement | Assessment |
|---|---|
| The optimization problems G(c) and B_N(c) above are precisely defined | Definition, independent of a conjectured coefficient |
| Their optimized large-c slope exists in the proposed rational bracket | Conjecture A |
| Full positive spectra asymptotically attain the derivative coefficient | Stronger Conjecture B |
| The exact coefficient is 1/9.08 | Unsupported promotion of a fitted decimal to an exact number |
| The exact coefficient is 1/12 or 1/π² | Different proposed values/problems; neither is established for this Virasoro optimization by the cited evidence |
| There are real compact CFTs attaining b_V c+o(c) | Substantially stronger than A or B |
| B_der(c)=b_V c+κ log c+O(1) for some κ | Possible refinement; existence and form of the subleading expansion need separate evidence |

The next mathematical target is either an independently defined characterization of b_V, such as a solved continuum variational problem, or matching upper and lower constructions. Recognizing a familiar constant from a few fitted digits would not supply that characterization. HMR's analytic coefficient near 0.1176008 is an upper bound, with a saddle-point characterization for its chosen functional family; it is not a characterization of the numerical optimum. [HMR, §7.3](https://arxiv.org/html/1905.01319).

## 7. Checks on this formulation

The three vacuum terms and their exponential weights were matched to the original character formula. The first few odd-Laguerre basis elements were checked against the generating function

$$\frac{1}{1-z}\exp\left[-x\frac{1+z}{1-z}\right]
=e^{-x}\sum_{n=0}^\infty L_n(2x)z^n,$$

using y=(1+z)/(1−z). The additional factor (1+y)/(2√y) is invariant under y↦1/y; extracting odd powers therefore reproduces finite derivative crossing. These are algebraic consistency checks, not evidence for Conjectures A or B. No new optimized large-c numerical data is claimed.

## 8. Does this conjecture exclude massless BTZ?

**No universal exclusion follows.** With c_L=c_R=c and AdS radius ℓ, the classical BTZ dictionary is

$$M\ell=\Delta-\frac{c}{12},\qquad J=h-\bar h.$$

Thus the classical massless, nonrotating solution has

$$M=J=0,\qquad h=\bar h=\frac{c}{24},\qquad\Delta_{\mathrm{BTZ},0}=\frac{c}{12}.$$

The numerical motivation for Conjecture A instead has b_V≈0.1101>1/12≈0.08333. Its universal implication is an **upper** bound on the first nonvacuum primary,

$$\Delta_1\leq b_Vc+o(c).$$

A spectrum containing a nonvacuum primary at Δ=c/12 has Δ_1≤c/12 and therefore does not violate this upper bound. Passing this one necessary condition does not establish the spectrum's full consistency. The distinction between the numerical gap bound and the BTZ threshold is also explicit in [Afkhami-Jeddi–Hartman–Tajdini, §§5.1 and 6](https://arxiv.org/html/1903.06272).

The stronger Conjecture B concerns a supremum over spectra. It predicts the existence of admissible relaxed spectra with gaps approaching b_Vc; for sufficiently large c, such spectra have no nonvacuum primaries at Δ=c/12. This is a property of spectra approaching the maximal gap, not a restriction on every spectrum. Conjecture B would therefore show that the specified spinless crossing constraints alone cannot force a primary at, or below, the classical BTZ threshold. It does not assert that these spectra are actual compact CFTs or have gravitational duals.

An exact normalizable state at the endpoint is a further question, distinct from the existence of the classical geometry. Our optimization does not retain spin, and its leading large-c coefficient cannot resolve O(1) threshold shifts. In particular, the Virasoro character scale (c−1)/12 should be distinguished from the classical c/12 threshold; the one-loop gravitational interpretation of this shift is discussed in [Maxfield, §5.1](https://arxiv.org/html/1906.04416).

Finally, even a hypothetical universal bound Δ_1≤(1/12−δ)c with fixed δ>0 would force a subthreshold primary rather than forbid a massless BTZ state from coexisting with lighter states. It would challenge the additional premise of a spectrum containing only the vacuum module and black-hole primaries above the classical threshold.

## 9. Adding discreteness and full PSL(2,Z) invariance

For the CFT and gravity questions, these are appropriate additional conditions. They define a new optimization problem whose asymptotic coefficient must be investigated separately. The spinless problem remains a useful relaxation and source of upper bounds.

### 9.1 An exact class of torus spectra

Keep c_L=c_R=c>1, a unique vacuum, and no nonidentity chiral primaries. Work with bosonic partition functions without a gravitational anomaly; no parity symmetry is assumed. Define T_c to consist of functions

$$Z(\tau,\bar\tau)=|\chi_0^{(c)}(\tau)|^2+
\sum_a d_a\,\chi_{h_a}^{(c)}(\tau)\,
\overline{\chi_{\bar h_a}^{(c)}(\tau)},\qquad \tau\in\mathbb H,$$

where the pairs (h_a,bar h_a) are distinct, h_a,bar h_a>0, and

$$\chi_0^{(c)}(\tau)=\frac{q^{-(c-1)/24}(1-q)}{\eta(\tau)},
\qquad \chi_h^{(c)}(\tau)=\frac{q^{h-(c-1)/24}}{\eta(\tau)},
\qquad q=e^{2\pi i\tau}.$$

Impose the following conditions:

1. **Discrete spectrum:** only finitely many pairs satisfy h_a+bar h_a≤D for any finite D. There is no accumulation at finite total dimension. This does not require h_a, bar h_a, or their sum to be integers or rational numbers.
2. **Integer multiplicities:** d_a∈Z_{>0}. This is an additional requirement beyond a discrete spectrum with positive real weights.
3. **Thermal convergence:** for every y>0,

   $$\sum_a d_a e^{-2\pi y(h_a+\bar h_a)}<\infty.$$

4. **Full modular invariance:** for every τ in the upper half-plane,

   $$Z(-1/\tau,-1/\bar\tau)=Z(\tau,\bar\tau),
   \qquad Z(\tau+1,\bar\tau+1)=Z(\tau,\bar\tau).$$

The character decomposition is standard; see [Collier–Lin–Yin, §2.1](https://arxiv.org/html/1608.06241). Here it specifies torus data, without asserting the existence of consistent OPE coefficients. Allowing nonidentity chiral primaries would require additional χ_h times vacuum-character terms and a corresponding change to the admissible class.

S and T generate PSL(2,Z). In this bosonic, equal-central-charge setting, T-invariance is equivalent to integer spin J_a=h_a−bar h_a. It does not quantize Δ_a=h_a+bar h_a. S-invariance must hold throughout the upper half-plane: integer spin together with the imaginary-axis S equation is insufficient. Once exact S and T invariance hold, ST invariance follows; it is not an independent axiom, although an expansion at an ST fixed point can supply useful constraints to a finite truncation.

With integer multiplicities, thermal convergence already ensures a finite number of states below every finite D. Listing discreteness explicitly makes the intended exclusion of continuous spectral components unambiguous.

### 9.2 Which optimum is being strengthened?

For Z∈T_c, let Δ_1(Z)=min_a(h_a+bar h_a), and define

$$G_{\rm torus}(c)=\sup\bigl(\{0\}\cup\{\Delta_1(Z):Z\in T_c\}\bigr).$$

Define G_full,disc,+ by replacing integer multiplicities with positive real weights, and G_full,+ by further allowing positive spectral measures at integer spins with the same convergence and full modular invariance. Let G_CFT be the corresponding supremum over actual CFTs satisfying the same vacuum and no-current assumptions. All suprema use the same zero convention for an empty class. Restriction to τ=iy and forgetting spin gives the exact hierarchy

$$G_{\rm CFT}(c)\leq G_{\rm torus}(c)
\leq G_{\rm full,disc,+}(c)
\leq G_{\rm full,+}(c)
\leq G(c)\leq B_{\rm der}(c).$$

Thus adding conditions can only decrease the optimal allowed gap, but the inequalities need not be strict, and a finite-c improvement need not change the coefficient of c.

The conditions do different work. Full modular invariance retains angular information and yields stronger numerical constraints at finite c; the cited spinning-bootstrap calculation did not determine the optimal large-c slope. [Collier–Lin–Yin, §§1 and 2.4](https://arxiv.org/html/1608.06241). Discreteness excludes the continuous black-hole spectrum in the positive, fully modular construction of [Di Ubaldo–Perlmutter, §§I and IV](https://arxiv.org/html/2308.01787). That construction supplies lower witnesses for a measure relaxation, not for T_c. Integer multiplicities can eliminate candidates even when positive discrete spectra survive; explicit finite-c applications appear in [Fitzpatrick–Li, §§4–6](https://arxiv.org/html/2308.08725).

Consequently, the value b_V≈0.1101 proposed for the spinless relaxation should not be assigned to G_torus. Conversely, the added conditions do not establish a coefficient of 1/12.

### 9.3 A separate candidate conjecture at the BTZ scale

A precise asymptotic invariant that does not assume admissible spectra exist at every real c is

$$b_{\rm torus}:=\limsup_{c\to\infty}\frac{G_{\rm torus}(c)}{c}.$$

If Conjecture A holds, the hierarchy implies b_torus≤b_V. A more ambitious, separately proposed research conjecture is:

> **Conjecture C (BTZ-scale upper bound).**
>
> $$\boxed{b_{\rm torus}\leq\frac1{12}.}$$
>
> Equivalently, for every ε>0 there is C_ε such that every c≥C_ε and every Z∈T_c obey
>
> $$\Delta_1(Z)\leq\left(\frac1{12}+\varepsilon\right)c.$$

This is a conjecture to test, not a consequence of discreteness or full modular invariance already established here. Its BTZ motivation is physical; the spinless numerical coefficient supplies no proof of it.

Calling 1/12 **optimal** requires an additional sharpness conjecture:

> **Conjecture C-sharp.** Conjecture C holds, and there are c_n→∞ and Z_n∈T_(c_n) such that
>
> $$\frac{\Delta_1(Z_n)}{c_n}\longrightarrow\frac1{12}.$$

Together these say b_torus=1/12. Requiring witnesses only along an unbounded sequence avoids silently asserting their existence at every sufficiently large real central charge. A limit of G_torus(c)/c over all admissible c would be a further regularity conjecture. Requiring Z_n to arise from actual CFTs would be a further existence conjecture.

Neither C nor C-sharp forces a scalar primary exactly at Δ=c/12. They concern the dimension gap over all spins and only its leading coefficient. For a question about massless BTZ states, a more direct observable is the scalar primary count

$$N_{0,Z}(I):=\sum_{a:J_a=0}d_a\,\mathbf1_I(\Delta_a).$$

One must specify an energy window I around c/12 and its width as c grows; an exact-threshold question instead asks whether N_(0,Z)({c/12}) is nonzero. These are additional spectral questions, and even a scalar at that dimension does not by itself establish a gravitational interpretation.

### 9.4 What would constitute progress?

For upper bounds, retain derivatives in angular potential as well as temperature, and control positivity at every integer spin, including the spin tail. To exploit integrality, bound primary counts in selected dimension and spin windows from both sides: an interval for such a count containing no integer excludes the spectrum. The latter method is developed in [Fitzpatrick–Li, §§2.2–2.3](https://arxiv.org/html/2308.08725).

For lower witnesses, construct an exact discrete, integer spectrum satisfying the full S equation. Rounding a continuous density or the weights of a truncated extremal solution does not preserve crossing. A finite collection of spectral atoms satisfying finitely many derivative equations is not a witness for T_c.

See also the [literature survey](large-c-modular-bootstrap.md), [source audit](source-audit.md), and [bibliography](../references.bib).

## 10. Conjectures D and D-sharp for pure gravity

**Added and revised:** 13 September 2026. D and D-sharp now separate the upper-bound and spectral-witness assertions for the same restricted dimension-gap problem. The earlier statement called D supplied only the existence clause; that clause is retained in D-sharp, together with the new upper-bound statement D.

Set

$$\xi_c:=\frac{c-1}{24},\qquad
 t_{\mathrm{gap}}(Z):=\inf_a(\Delta_a-|J_a|)=2\inf_a\min(h_a,\bar h_a).$$

The pure-gravity torus class remains

$$\mathcal T_c^{\mathrm{pure}}
:=\{Z\in\mathcal T_c:h_a,\bar h_a\geq\xi_c\text{ for every nonvacuum primary }a\}.$$

Equivalently, its members satisfy $t_{\mathrm{gap}}(Z)\geq(c-1)/12$. All discreteness, positive integer multiplicity, thermal convergence, vacuum, and full modular-invariance conditions of $\mathcal T_c$ remain in force. The restriction applies at every spin, including spins growing with $c$. The vacuum module and its boundary-graviton descendants are retained. An infimum is used because twist need not have a minimum, even when total dimensions are discrete. No OPE or higher-genus completion is asserted.

The threshold is an exact finite-$c$ hypothesis using the character shift $c-1$. It differs from the classical BTZ requirement $h,\bar h\geq c/24$. See [Maxfield, §5.1](https://arxiv.org/abs/1906.04416) for the one-loop interpretation.

Define the restricted **dimension-gap** optimum

$$G_{\mathrm{pure}}(c):=\sup\bigl(\{0\}\cup
\{\Delta_1(Z):Z\in\mathcal T_c^{\mathrm{pure}}\}\bigr),
\qquad b_{\mathrm{pure}}:=\limsup_{c\to\infty}\frac{G_{\mathrm{pure}}(c)}c.$$

The known twist-gap upper bound $(c-1)/12$ under a positive twist gap is a different result: it bounds an infimum of twists, rather than the least total dimension. See [Pal–Qiao–Rychkov, Theorem 3.1](https://arxiv.org/html/2212.04893). We do not relabel that theorem as a new conjecture.

> **Conjecture D (BTZ-scale upper bound for pure-gravity torus spectra).**
>
> $$\boxed{b_{\mathrm{pure}}\leq\frac1{12}.}$$
>
> Equivalently, for every $\varepsilon>0$ there is $C_\varepsilon>1$ such that every real $c\geq C_\varepsilon$ and every $Z\in\mathcal T_c^{\mathrm{pure}}$ satisfy
>
> $$\Delta_1(Z)\leq\left(\frac1{12}+\varepsilon\right)c.$$

The inclusion of classes gives $0\leq G_{\mathrm{pure}}(c)\leq G_{\mathrm{torus}}(c)$, so **C implies D**. D is a weaker universal upper-bound statement. It makes no existence assertion: eventual emptiness of the pure-gravity class gives $b_{\mathrm{pure}}=0$ and satisfies D.

> **Conjecture D-sharp (asymptotic saturation by pure-gravity torus spectra).** D holds, and there are real $c_n>1$ tending to infinity and $Z_n\in\mathcal T_{c_n}^{\mathrm{pure}}$ such that
>
> $$\boxed{\frac{\Delta_1(Z_n)}{c_n}\longrightarrow\frac1{12}.}$$

The exact finite-$c$ condition $h_a,\bar h_a\geq(c_n-1)/24$ is retained for every primary in every witness. It has not been weakened to a limiting twist coefficient.

For any such pure-gravity sequence,

$$\frac{1-1/c_n}{12}\leq\frac{\Delta_1(Z_n)}{c_n}
\leq\frac{G_{\mathrm{pure}}(c_n)}{c_n}.$$

Under D this forces convergence to $1/12$. Thus D-sharp is equivalent to D together with the earlier existence assertion

$$\forall C_0>1\ \exists c\geq C_0:
\quad\mathcal T_c^{\mathrm{pure}}\neq\varnothing.$$

D-sharp gives $b_{\mathrm{pure}}=1/12$. It requires witnesses along an unbounded sequence, rather than at every sufficiently large real central charge. Its negation means either D fails or the pure-gravity class is eventually empty; eventual emptiness is the negation of the existence clause alone.

The logical relations are

$$\boxed{\text{C}\Longrightarrow\text{D},\qquad
\text{C and D-sharp}\Longrightarrow\text{C-sharp}.}$$

D-sharp also implies $b_{\mathrm{torus}}\geq1/12$, but does not assert C's upper bound on the larger class. C-sharp does not impose the twist restriction. These are upper-bound and primal-witness statements, without an assumed strong-duality theorem for the integer-spectrum problem. Neither D nor D-sharp requires a scalar exactly at $c/12$ or $(c-1)/12$.

**Evidence and scope.** The existence clause remains a strong hypothesis. [Benjamin–Ooguri–Shao–Wang, §5 and Appendix C](https://arxiv.org/html/1906.04184) proposes the stronger twist-gap upper bound $(c-1)/16$, while leaving the needed near-extremal double-limit control unresolved. A proof using only the assumptions of $\mathcal T_c$ would make the pure-gravity class empty: it would rule out **D-sharp**, while **D** would hold vacuously. The positive modular construction of [Di Ubaldo–Perlmutter](https://arxiv.org/html/2308.01787) does not witness D-sharp because it has subthreshold-twist primaries and a continuous black-hole spectrum. The separate [source audit](source-audit.md#3-direct-checks-of-tierzs-2025-preprint) records why arXiv:2512.00361v1's claimed no-go theorem is not adopted here.
