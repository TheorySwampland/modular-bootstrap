# Mathematical well-posedness of the four conjectures

**Date:** 9 September 2026.  
**Scope:** A read-only mathematical audit of [the current LaTeX manuscript](conjectures/conjectures.tex), concentrating on Definitions 1.1 and 3.1 and Conjectures A, B, C, and C-sharp. The manuscript and PDF were not changed by this audit.

**Addendum, 13 September 2026:** D and D-sharp were subsequently added and reorganized as an upper-bound/witness pair. Their well-posedness is checked below; the original four-conjecture audit remains dated 9 September.

## Addendum: Conjectures D and D-sharp

The class $\mathcal T_c^{\mathrm{pure}}$ is the subset of $\mathcal T_c$ whose nonvacuum primary weights satisfy $h_a,\bar h_a\geq(c-1)/24$. This is an exact support restriction at every spin, with the vacuum module retained. The equivalent twist condition uses an infimum and does not assume that the least twist is attained.

The quantity $G_{\mathrm{pure}}(c)$ is the supremum of $\Delta_1(Z)$ over this class, with zero included to handle an empty class. The asymptotic invariant is $b_{\mathrm{pure}}=\limsup_{c\to\infty}G_{\mathrm{pure}}(c)/c$. It concerns the dimension gap within a restricted class; it is not a newly conjectured twist-gap upper bound.

D states $b_{\mathrm{pure}}\leq1/12$, with the equivalent uniform quantifiers over $\varepsilon>0$, sufficiently large real $c$, and all $Z\in\mathcal T_c^{\mathrm{pure}}$. It has no implicit existence assertion. Since $G_{\mathrm{pure}}\leq G_{\mathrm{torus}}$, C implies D.

D-sharp includes D and asks for witnesses $Z_n\in\mathcal T_{c_n}^{\mathrm{pure}}$ along $c_n\to\infty$ with $\Delta_1(Z_n)/c_n\to1/12$. Every pure-class witness has $\Delta_1(Z_n)\geq(c_n-1)/12$. Therefore, under D, the limiting equality is forced by the mere existence of such a sequence. Equivalently, D-sharp is D together with

$$\forall C_0>1\ \exists c\geq C_0:\quad\mathcal T_c^{\mathrm{pure}}\neq\varnothing.$$

This last clause is precisely the earlier conjecture called D, before the requested split. The split adds an upper-bound assertion and moves the old existence clause into D-sharp; it does not weaken the exact finite-$c$ twist restriction.

The negation of D-sharp is failure of D or eventual emptiness of the pure-gravity class. Eventual emptiness alone would satisfy D, with $b_{\mathrm{pure}}=0$, and refute D-sharp. Neither statement assumes a CFT completion or existence at every large real $c$.

D-sharp gives $b_{\mathrm{pure}}=1/12$ and $b_{\mathrm{torus}}\geq1/12$. C together with D-sharp implies C-sharp. These implications require no attainment of either gap supremum, no strong duality, and no uniform large-spin theorem. The manuscript separately records the tension between the existence clause and the proposed $(c-1)/16$ twist-gap upper bound; well-posedness supplies no evidence that the clause is true.

## Assessment

All four core conjectures have a precise mathematical interpretation using the manuscript's existing upper-half-plane character notation. Their objects and quantifiers do not depend on a definition of an actual interacting CFT. No assumption that an optimum is attained, no interchange of large-c and derivative-order limits, and no strong-duality theorem is needed merely to state them.

This establishes well-posedness of the statements, not their truth, plausibility, or realization by CFTs. The explanations below can aid exposition; the character notation and the elementary gap argument should not have been presented as gaps in the definitions.

| Statement | Precisely specified object | Logical content |
|---|---|---|
| A | The real-polynomial optimization B_N(c), then B_der(c)=inf_N B_N(c) | A finite large-c limit exists and lies in (109/1000,112/1000) |
| B | The positive Borel-measure class A_c and its gap supremum G(c) | A holds and the primal gap has the same limiting coefficient |
| C | The discrete integer full-modular torus class T_c and G_torus(c) | Every sufficiently large-c member has gap at most (1/12+ε)c, for each ε>0 |
| C-sharp | A sequence c_n→∞ and spectra Z_n∈T_(c_n) | C holds and these spectra have Δ_1(Z_n)/c_n→1/12 |

The constants do not need known closed forms for these to be precise statements. In particular, A existentially quantifies b_V; the fitted decimal 0.1101 is motivation outside the formal assertion.

## 1. Positive measures, derivatives, and finite optima

The Laplace condition in Definition 1.1 controls every finite derivative. For s>0 and an integer k≥0, there is a finite constant C_(k,s) such that

$$\Delta^k e^{-s\Delta}\leq C_{k,s}e^{-s\Delta/2}\qquad(\Delta>0).$$

Thus polynomial factors from differentiation are integrable, locally uniformly at positive temperature. The crossing equations and the vacuum functional have a defined value for every admissible measure.

The empty-set conventions are appropriate: B_N uses inf ∅=+∞, while the gap suprema include zero. In fact B_der(c) is finite at every c>1. To see this directly, write r=e^(−2π), a_c=(c−1)/12, and p_1(x)=L_1(2x)=1−2x. Then

$$\mathcal V_c[p_1]=(1+4\pi a_c)(1-r)^2+8\pi r(1-r)>0.$$

For sufficiently large real λ, the polynomial

$$p(x)=-L_3(2x)+\lambda L_1(2x)\in\mathcal P_2$$

has positive vacuum action and positive leading cubic coefficient. It is nonnegative on some real half-line; rescaling its vacuum action to one gives a finite feasible gap. Consequently

$$0\leq G(c)\leq B_{\rm der}(c)\leq B_2(c)<\infty.$$

The zero measure is not admissible. Its reduced partition function would be K_vac(y), which grows like √y exp(2πa_c y) as y→∞, whereas K_vac(1/y) behaves like 4π² y^(−5/2). These cannot satisfy S crossing.

## 2. The equivalence asserted after Conjecture B

The certificate-and-witness version is equivalent to B, including its assumption A. Attainment of either infimum or supremum is unnecessary.

In the forward direction, use an ε/2 margin. The limit of B_der(c)/c makes B_der(c)<(b_V+ε/2)c for all sufficiently large c. By the definitions of the two infima, some finite-order polynomial is feasible at a gap strictly below (b_V+ε)c. Positivity on that half-line implies positivity on the smaller domain required by the stated upper certificate.

Likewise, G(c)>(b_V−ε/2)c implies that an admissible measure exists with gap greater than (b_V−ε)c, by the definition of a supremum. No spectrum at exactly G(c) is required.

In the reverse direction, the two witnesses and weak duality give

$$(b_V-\varepsilon)c\leq G(c)\leq B_{\rm der}(c)\leq(b_V+\varepsilon)c.$$

Since this holds for every sufficiently small positive ε, both limits follow. The quantifier “every sufficiently large real c” in B is a substantive existence conjecture, not an implicit fact about CFTs.

## 3. Torus spectra: conventions and well-defined gaps

The manuscript already takes τ∈H as its variable and writes q=e^(2πiτ). In this setting the usual character notation means

$$q^\alpha:=e^{2\pi i\alpha\tau},\qquad
\eta(\tau):=e^{\pi i\tau/12}\prod_{n=1}^\infty(1-e^{2\pi in\tau}),\qquad\tau\in\mathbb H.$$

Here bar τ is the complex conjugate of τ, whereas bar h is an independent positive real conformal-weight label. This is the standard upper-half-plane interpretation of the [Virasoro characters in Collier–Lin–Yin, §2.1](https://arxiv.org/html/1608.06241). A branch choice would arise if one instead treated q as an independent variable on the punctured disk, but the manuscript does not do that. The earlier recommendation to add a convention as a rigor repair was therefore overstated; no such repair is needed here.

Thermal convergence makes the character sum absolutely and locally uniformly convergent on the upper half-plane. On a compact set with Im τ≥y_0>0, the terms are bounded by a fixed multiple of d_a exp(−2πy_0Δ_a). Angular derivatives are controlled as well because |J_a|<Δ_a.

The following elementary lemma is sufficient to justify the notation Δ_1(Z).

> **Lemma (existence and extraction of the primary gap).** Fix c>1 and let Z satisfy Definition 3.1 of the manuscript. Its nonvacuum primary dimensions have a positive minimum δ, and this minimum is determined by Z through
>
> $$\delta=-\lim_{y\to\infty}\frac{\log P_Z(y)}{2\pi y},$$
>
> where
>
> $$\begin{aligned}
> P_Z(y)&:=e^{-2\pi a_cy}|\eta(iy)|^2Z(iy,-iy)-(1-e^{-2\pi y})^2\\
> &=\sum_a d_a e^{-2\pi y\Delta_a},\qquad a_c=\frac{c-1}{12}.
> \end{aligned}$$

**Proof.** The nonvacuum spectrum is nonempty because a vacuum-only function fails S invariance, as shown above. Choose any nonvacuum primary and call its dimension D. The primaries of dimension at most D form a finite nonempty set, whose smallest dimension δ is then the minimum of the entire nonvacuum spectrum. Positivity of all dimensions gives δ>0.

Let D_1=Σ_(a:Δ_a=δ)d_a. Discreteness gives 0<D_1<∞. For any fixed y_0>0 and y≥y_0,

$$d_a e^{-2\pi y(\Delta_a-\delta)}
\leq e^{2\pi y_0\delta}d_a e^{-2\pi y_0\Delta_a},$$

and the sum of the right-hand side is finite by thermal convergence. Dominated convergence therefore gives

$$e^{2\pi y\delta}P_Z(y)\longrightarrow D_1.$$

Taking a logarithm yields the displayed formula for δ. Its right-hand side is defined directly from Z, so different character decompositions, if there were any, could not give different gaps. This proves the lemma using only the conditions already imposed.

The previously mentioned **uniqueness of the entire primary spectrum** is a stronger, optional statement: at fixed c, two decompositions of the same Z into the specified vacuum term and nondegenerate character products have identical pairs (h,bar h) and multiplicities, up to relabeling. Removing the known vacuum and prefactors gives

$$F(x,y):=e^{-2\pi a_cy}|\eta(x+iy)|^2Z(x+iy,x-iy)
-|1-e^{2\pi i(x+iy)}|^2
=\sum_a d_a e^{-2\pi y\Delta_a}e^{2\pi ixJ_a}.$$

T invariance and positivity give integer J_a. Fourier coefficients in x isolate each spin, and uniqueness of the Laplace transform in y recovers the dimension measure at that spin. Then h=(Δ+J)/2 and bar h=(Δ−J)/2 recover the two weights. This explains the stronger uniqueness claim, but it is unnecessary for defining Δ_1(Z): the gap-extraction lemma already suffices.

Writing T_c directly as integer counting measures would be another possible presentation, not a necessary repair of the existing definition.

## 4. Limsup, empty classes, and sharpness

The limsup in C has the precise meaning

$$b_{\rm torus}=\inf_{C>1}\ \sup_{c\geq C}\frac{G_{\rm torus}(c)}c.$$

The convention G_torus(c)=0 when T_c is empty makes this definition applicable without assuming existence at every c. An upper bound can therefore be vacuously satisfied where the class is empty. C-sharp supplies a separate, nonvacuous existence assertion along an unbounded sequence.

C together with the existence sequence in C-sharp is equivalent to b_torus=1/12. For the converse implication, approximate the limsup along c_n→∞ and then approximate the gap supremum at each c_n. Again, no maximum needs to be attained.

## 5. What remains outside the formal claims

The comparison quantity G_CFT uses “actual CFT” without choosing a complete system of mathematical CFT axioms. It should be regarded as a physical comparison unless such axioms are supplied. It does not appear in the definitions or conclusions of A, B, C, or C-sharp.

Likewise, “optimal modular-bootstrap bound” must remain tied to its stated class: B_der is an optimum of the specified derivative hierarchy; G is an optimum over positive thermal spectra; G_torus is an optimum over discrete integer full-modular torus data. The manuscript does not establish equality of these quantities or identify any of them with the optimum over actual CFTs.

No character-convention correction is needed. The gap-extraction lemma and the expanded limsup formula may be included as optional explanations, rather than as missing assumptions or changes to the conjectures. The stronger full-spectrum uniqueness statement is not needed for the gap optimization. None of these observations supplies evidence for any conjectured coefficient.
