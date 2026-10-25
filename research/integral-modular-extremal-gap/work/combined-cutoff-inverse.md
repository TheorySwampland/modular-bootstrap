# Coupled inverse and a common cutoff coefficient

The actual first and second elimination steps can be controlled together on the cold small-spin region, at one shared propagation weight. An exact reflection identity gives an atomic block inverse with a strict contraction margin. Screening its continuous kernel then transfers the frozen scalar bound to the varying physical maps. The estimate acts on arbitrary signed measures and ordinary densities and does not add the first and second pole rates.

The same block gives explicit coefficients of a monic order-four common left multiple of the two normalized lattice operators. Their forward action has the shared bound. This does not estimate the inverse of the resulting common annihilator, remove its original channel poles, or construct a compact physical donor. The full two Bessel channels also require more than the free-wave annihilation supplied by this order-four formula.

The [entry](../ENTRY.md) was reread in full. The operators, row shift, and second coefficient are from [second cutoff elimination](second-cutoff-elimination.md). The atomic contraction, smoothing comparison, and causal localization are from [varying cutoff inverse](varying-cutoff-inverse.md). The target now requires only a nonnegative annulus and a strict root-energy cap, by [nonnegative annulus integer transfer](nonnegative-annulus-integer-transfer.md). The statements below are new deductions awaiting independent review.

## Exact reflected pivot

Use the physical coefficient operators
\[
\mathscr P_c=S^2+B_cS+C_c,\qquad
C_c=T_{-J/c},\qquad
Sf(E,J)=f(E,J+1).
\]
Write \(\sigma(A)_J=A_{J+1}\), so \(SA=\sigma(A)S\). Fix \(s=.36a,t=.35a\), and put
\[
d=B_s-B_t,\qquad e=C_s-C_t.
\]

There is an exact identity, including the continuous cosine kernel:

$$
\boxed{B_{c,J}=C_{c,J}B_{c,-J}.}
\tag{CCI-1}
$$

Indeed, the physical integral for \(B_{c,J}\) uses
\[
a_c(J)=\frac{2J+1}{4c},\qquad
R'_c(E,J)=\sqrt{c^2-cE+(J+1)^2/4}.
\]
Evaluating \(B_{c,-J}\) at \(E-J/c\) gives
\[
R'_c(E-J/c,-J)=R'_c(E,J),\qquad
-\frac Jc-a_c(-J)=-a_c(J).
\]
This proves (CCI-1) directly, without a frozen-coordinate approximation.

Define

$$
F=eC_t^{-1},\qquad
\widetilde d=d-FB_t
=B_s-C_sC_t^{-1}B_t.
\tag{CCI-2}
$$

Since the \(C\)'s are energy translations and commute,
\[
\boxed{\widetilde d_J=C_{s,J}d_{-J}.}
\tag{CCI-3}
\]
Thus its first inverse is the reflected first inverse followed by the displayed finite translation. No new pole or propagation estimate is required merely to identify this pivot.

For general auxiliary forcing \(g_1,g_2,g_3\), consider
\[
dr-ef=g_1,\qquad
(\sigma d)q-(\sigma e)r=g_2,\qquad
C_tf-B_tr+q=g_3.
\]
Set \(h=C_tf\). Eliminating \(h=g_3+B_tr-q\) gives the finite-range block

$$
\boxed{
\mathbb M
\binom rq
=
\binom{g_1+Fg_3}{g_2},
\qquad
\mathbb M=
\begin{pmatrix}
\widetilde d&F\\
-\sigma e&\sigma d
\end{pmatrix},
\qquad
f=C_t^{-1}(g_3+B_tr-q).}
\tag{CCI-4}
$$

Every coefficient of \(\mathbb M\) is an original finite-range measure operator. This pivot is different from estimating the direct \(w\)-feedback term by term.

## Shared causal theorem

Let \(x_0=.15,x_1=.28\), and let \(p_*(x)\) be the scalar frozen rate in varying cutoff inverse:

$$
\begin{aligned}
\ell_s&=\sqrt{1-x/.36},\qquad
\ell_t=\sqrt{1-x/.35},\\
A&=4\ell_s^2,\qquad B=4\ell_t^2,\\
p_*^2&=\frac{3(4\pi)^2}
{A+B+\sqrt{(A+B)^2+3(A-B)^2}}.
\end{aligned}
\tag{CCI-5}
$$

For fixed \(\epsilon>0\), put
\[
\Psi_a(E)=a\int_{x_0}^{E/a}(p_*(x)+\epsilon)\,dx.
\]

**Theorem.** There are \(\delta(\epsilon)>0\), \(a_0\), and \(C_\epsilon<\infty\) such that, for \(a\ge a_0\) and every integer \(|J|\le\delta a\), the ordinary adjoint block \(\mathbb M_J^*\) has a causal inverse on the cold interval. For arbitrary signed vector measures \(\boldsymbol\mu=(\mu_1,\mu_2)\), its solution \(\boldsymbol v\) satisfies

$$
\boxed{
\sum_{i=1}^2\int e^{-\Psi_a(E)}\,d|v_i|(E)
\le C_\epsilon
\sum_{i=1}^2\int e^{-\Psi_a(u)}\,d|\mu_i|(u).}
\tag{CCI-6}
$$

The integrals are over the cold interval after causal inversion, with zero past before the source. The inverse maps ordinary densities to ordinary densities, with the same type of bound on every \(L^q\), \(1\le q\le\infty\). Constants are uniform in the indicated rows, including every fixed row shift used below.

The reconstruction in (CCI-4) has a bounded weighted operator norm as well. Its sole explicit finite translation \(C_t^{-1}\) must be retained when stating the support of \(f\); it can advance energy by \(|J|/t\) on one sign of spin. This is a bounded physical distance on the stated scaled-spin interval. The reduced block itself is causal.

The theorem prices the actual ordered operators. In particular, the first inverse, the extracted second inverse, and their ordered composition are bounded at the same weight. Constants multiply under a fixed finite composition; the action \(\Psi_a(E)-\Psi_a(u)\) is not added again.

## Atomic block with a strict margin

Replace each \(B_c\) by its two endpoint atoms and mark the corresponding coefficients with a subscript \({\rm at}\). The reflection (CCI-1) remains exact. On the scalar collar, the first atomic inverse has weighted norm at most

$$
\frac{e^{-p_*\ell_s}}{1-q_{\rm at}}
<
\frac{e^{-\pi\sqrt3}}{.053}<.082,
\qquad
q_{\rm at}<.947.
\tag{CCI-7}
$$

These are the explicit bounds established in varying cutoff inverse. The small-spin translations, the \(J+1\) coefficient, and the finite-charge endpoint Jacobians change them continuously. Shrinking \(\delta\) and increasing \(a_0\), obtain uniformly

$$
\|\widetilde d_{\rm at}^{-1}\|<.09,\qquad
\|(\sigma d_{\rm at})^{-1}\|<.09,\qquad
\|F\|<2.1,\qquad
\|\sigma e\|<2.1.
\tag{CCI-8}
$$

Norms here mean weighted ordinary-measure norms; the same bounds hold with an \(o(1)\) correction for the derivative part of a \(BV\) or \(W^{1,q}\) norm.

Put \(T=\sigma d_{\rm at}\). Solving the second equation and substituting into the first gives

$$
\begin{aligned}
H_{\rm at}
&=\widetilde d_{\rm at}^{-1}F T^{-1}\sigma e,\\
r&=(I+H_{\rm at})^{-1}\widetilde d_{\rm at}^{-1}
(g_1+Fg_3-FT^{-1}g_2),\\
q&=T^{-1}(g_2+\sigma e\,r).
\end{aligned}
\tag{CCI-9}
$$

The exact feedback therefore obeys

$$
\boxed{\|H_{\rm at}\|<.09^2(2.1)^2=.035721.}
\tag{CCI-10}
$$

The derivative or variation correction is \(O(a^{-1})\), so the inverse is uniformly bounded on measures, \(BV\), and the relevant density spaces. This uses the two first inverses before the feedback returns. It does not estimate the nearly coincident opposite-sign terms of the original \(w\)-loop independently.

All operators in the feedback have ordinary locally finite measure kernels. Each first atomic inverse starts at its positive leading delay. The translations in \(F\) and \(\sigma e\) have size \(O(|J|/a)+O(a^{-1})\). Hence the feedback has a strictly positive delay, tending at zero scaled spin to \(2\ell_s\). The off-diagonal entries of the block inverse contain two such inverse delays, while the diagonal entries contain at least one. Thus the reduced atomic block inverse is causal for the chosen small-spin interval. Its weighted memory decays exponentially, by the same geometric-series argument as for the first inverse.

The original coefficients have derivatives \(O(a^{-1})\) after weight conjugation. Differentiating an actual pushforward leaves the same strict feedback margin on the derivative, plus an \(O(a^{-1})\) lower-order term. This proves the uniform \(BV\) and \(W^{1,q}\) assertions used in the next step.

## Screening the massive block

Write, after conjugation by the weight,
\[
\mathbb M^*=\mathbb A+\mathbb K,
\]
where \(\mathbb A\) is the actual atomic block. The remainder \(\mathbb K\) is diagonal in the reduced two-component system: it consists of the continuous parts of \(\widetilde d\) and \(\sigma d\). The finite translation in (CCI-3) does not affect its smoothing property. The explicit radial-cosine kernel gives

$$
\mathbb K:\mathcal M^2\longrightarrow BV^2,\qquad
\mathbb K:L^q{}^2\longrightarrow W^{1,q}{}^2
\quad(q=1,\infty),
\tag{CCI-11}
$$

uniformly on the cold region.

Set \(\mathbb S=\mathbb A^{-1}\mathbb K\). It is causal: on a diagonal entry the earliest continuous endpoint is canceled by the same leading inverse endpoint; off-diagonal entries contain an additional positive inverse delay. This also gives exponentially decaying weighted memory.

For frozen or nearby parameter values, the exact matrix identity is

$$
\boxed{
\mathbb S_1-\mathbb S_0
=\mathbb A_1^{-1}
\left[
(\mathbb A_0-\mathbb A_1)
\mathbb A_0^{-1}\mathbb K_0
+(\mathbb K_1-\mathbb K_0)
\right].}
\tag{CCI-12}
$$

The atom difference acts after \(BV\) smoothing. Thus endpoint displacement \(O(\eta)\) costs \(O(\eta)\) in measure norm, using the ordinary \(BV\)-translation inequality; the continuous-kernel difference has the same bound including its endpoint strips. No comparison of bare shifted delta measures is used.

At principal frozen spin \(j=0\), \(F=e=0\) and
\[
\mathbb M_0=\operatorname{diag}(d_0,d_0).
\]
The known first frozen inverse therefore supplies the whole block inverse at every weight strictly above \(p_*(x)\). Work first at \(p_*+\epsilon/2\). Equation (CCI-12) makes \(\mathbb S_j-\mathbb S_0=O(|j|)\) uniformly in \(x\), on measures and \(L^\infty\). A sufficiently small fixed \(\delta(\epsilon)\) gives a causal Neumann inverse of \(I+\mathbb S_j\). Using the final weight \(p_*+\epsilon\) supplies uniform exponential memory with the remaining slack. This proves frozen small-spin stability without estimating the separated residues of the two resultant poles.

For the actual energy dependence, freeze on blocks of length \(L=\sqrt a\). Equation (CCI-12) gives a local error \(O((L+\log a)/a)\), after truncating exponentially decaying memory at \(O(\log a)\). A causal partition parametrix has commutator error \(O(L^{-1})\), controlled by the finite first memory moment. Its total error is \(o(1)\) in measure and density norms, so a final causal Neumann inverse proves (CCI-6). This is the same screened localization argument as for the first inverse, now with the exact atomic block (CCI-9).

Finite-interval boundary conventions are retained: extend coefficients outside a slightly larger collar while preserving the gaps, construct the zero-past inverse, and restrict afterward. A later compact cutoff still creates boundary data. The theorem does not discard those data.

## Explicit common left multiple

The block also supplies a concrete forward coefficient map. Let

$$
\begin{aligned}
F&=eC_t^{-1},\qquad T=\sigma d,\\
Z&=\sigma^2(e)-\sigma^2(d)\,\sigma(B_t),\\
V&=\bigl(\widetilde d+FT^{-1}\sigma e\bigr)^{-1}.
\end{aligned}
\tag{CCI-13}
$$

Here \(V\) is the upper-left entry of \(\mathbb M^{-1}\). Define the energy-operator coefficients

$$
\boxed{
\begin{aligned}
\beta&=
\bigl[\sigma^2(d)\,\sigma(C_t)+ZT^{-1}\sigma e\bigr]V,\\
\alpha&=(\beta F-Z)T^{-1},\\
\gamma&=\alpha+\sigma^2(d),\\
\delta&=\beta C_sC_t^{-1}.
\end{aligned}}
\tag{CCI-14}
$$

Then the monic row-degree-four operator

$$
\boxed{
Q=(S^2+\alpha S+\beta)\mathscr P_s
=(S^2+\gamma S+\delta)\mathscr P_t}
\tag{CCI-15}
$$

is exact on the common causal coefficient domain, with its zero incoming boundary convention. To verify it, compare the four lower coefficients after the common \(S^4\) term. They reduce respectively to
\[
\sigma^2d+\alpha-\gamma=0,\qquad
Z+\alpha T-\beta F=0,\qquad
\beta\widetilde d+\alpha\,\sigma e-\sigma^2(d)\sigma(C_t)=0,
\qquad
\beta C_s-\delta C_t=0.
\]
The middle equation uses the definition of \(V\). This calculation respects coefficient order throughout.

Since \(\mathscr P_c=T_{-(2J+1)/(4c)}K_cS\), the physical operator
\[
L=QS^{-1}
\]
annihilates the two free-wave kernels whenever the corresponding coefficient pairings belong to that domain. Its row range is fixed. Every coefficient in (CCI-14) uses the priced block entry \(V\), the priced first inverse \(T^{-1}\), and finitely many original coefficient operators. Fixed row shifts have norm one under the spin-independent energy weight. Consequently the complete forward coefficient map, including every displayed inverse and finite-range coefficient, is bounded at the same weight, after a fixed enlargement of the permitted row interval.

Applying this identity to an untruncated growing window also requires its inverse pairings and incoming boundary terms to be admitted. Bounded row range is not bounded energy range: the coefficient kernels have retarded tails. In addition, the actual Bessel window channels obey \(K_c^{98}M_c\Phi_c=0\), not generally \(K_c\Phi_c=0\). Equation (CCI-15) therefore establishes the free-wave common operator only. A confluent or augmented construction for both full Bessel channels has not been supplied.

## Propagation of a signed cold source

The estimates retain source location. For a vector source supported in \(E\ge u\), the block solution through \(v\), and any fixed finite composition of the priced coefficient maps, have weighted variation bounded by a constant times the source's weighted variation. Finite advances of the original coefficients change the endpoint by \(O(1)\) and cost only a fixed weight factor. In particular,

$$
|\boldsymbol v|([u,v])
\le C_\epsilon
\int_u^v
\exp\{\Psi_a(v)-\Psi_a(z)\}\,
d|\boldsymbol\mu|(z).
\tag{CCI-16}
$$

For a fixed coefficient composition with finite advances, enlarge the endpoints in (CCI-16) by a fixed physical distance; the bound changes only by a constant weight factor. The analogous local \(L^2\) and bounded-density estimates follow from (CCI-6). A fixed number of coefficient operations multiplies \(C_\epsilon\), not the action. A number of operations growing with \(a\) is not covered by that statement.

This can be evaluated for the signed contact forcing \(-r_a\,d\omega\) on a sufficiently small fixed collar outside \(g=.15a\). Its ordinary variation and local \(L^2\) rate are at most
\[
R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}
=5.2192057007\ldots,
\]
provided the collar is small enough that its canonical action is no larger than \(R_\kappa\), and its spin support lies in the theorem's interval. This forcing includes removal of existing positive cold continuum as well as addition on the negative set.

For this numerical bound choose \(\epsilon<\min_{[.15,.28]}(p_{\rm KG}-p_*)\), so that \(\Psi_a'\le p_{\rm KG}\). Using the larger original Klein--Gordon action as an upper bound, propagation from \(x=.15\) to \(x=.28\) costs

$$
\begin{aligned}
\int_{.15}^{.28}p_{\rm KG}(x)\,dx
&=4\pi(.36)
\left[\sqrt{1-.15/.36}-\sqrt{1-.28/.36}\right]\\
&=1.3225968627\ldots.
\end{aligned}
\tag{CCI-17}
$$

Thus the controlled auxiliary propagation and every fixed coefficient composition have upper rate at most
\[
6.5418025635\ldots
<4\pi\sqrt{.36}=7.5398223686\ldots.
\]
This includes the actual signed source norm and the complete coefficient operations just specified. It is not yet the energy of an admissible modular repair.

## Physical step still missing

The block inverse prices auxiliary potentials and the coefficients of \(L\). It does not price \((L^*)^{-1}\) for a prescribed physical response. Already in the scalar frozen row-frequency-zero model, a channel operator has symbol
\[
2(1-\cosh\kappa_c),\qquad
\kappa_c^2=\ell_c^2z^2-(2\pi)^2.
\]
It vanishes at \(z=2\pi/\ell_c=p_{{\rm KG},c}>p_*\). A common annihilator retains these channel zeros. The smaller elimination rate cannot simply be assigned to a generic source inverse of that annihilator.

Moreover, cutting off the auxiliary potentials gives the full vector boundary defect, including the first two constraint components. Eliminating those defects can recreate the one-sided coefficient tails. A physical scalar response with exact common window identities, compact support, the required signed cold redistribution, and the claimed energy bound has not been obtained.

The new result is the sharp actual coupled coefficient inverse and the explicit common free-wave coefficient map. Under the nonnegative-annulus transfer criterion, the remaining construction must use these tools to produce a nonnegative full annulus with root-energy below the cap; no floor or source-variation condition is added here.

