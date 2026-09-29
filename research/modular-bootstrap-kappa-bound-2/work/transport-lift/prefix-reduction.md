# Integer prefix with a positive real tail

## Status

The full integer spectrum problem admits an exact hierarchy in which only an increasing finite energy prefix must have integer multiplicities. The remaining tail is allowed to have positive real weights, subject to one common thermal cap and finitely many local crossing constraints. For \(n\) complex crossing samples, this tail can always be compressed to at most \(2n+1\) atoms while preserving the sample values and cap exactly. At each stage, cumulative rounding converts the real tail to an integer tail with an explicit error. Downward rounding preserves the cap exactly.

This supplies a useful convex tail relaxation once a prefix is fixed. It does not prove that prefixes of arbitrary depth admit a feasible tail, that a chosen feasible prefix can be extended, or that any new κ interval exists. The all-stage existence premise remains essential.

The [local crossing criterion](../uniform-crossing-control/local-criterion.md) is the compactness and analytic-continuation input. The rounding proof below is independent of a density estimate, a bounded cell width, or a tail having infinite mass in every spin sector.

An independent proof-review agent checked the full note on 2026-09-29, including the boundary and finite-total-mass cases, the actual-convex-hull compression argument, the all-stage quantifiers, and the explicit cutoff estimate. No substantive issue remained after review; the inline mathematical delimiters were also repaired and checked.

## Definition

Use the problem's shifted energy \(E=\widehat E\), and fix \(a,b>0\). Write

\[
X_b=\{(E,J):J\in\mathbb Z,\ E\ge\max(b,|J|)\},
\qquad
P_\mu(t)=\int_{X_b}e^{-2\pi tE}\,d\mu,
\]

\[
H_\mu(x,y)=\int_{X_b}e^{-2\pi yE+2\pi ixJ}\,d\mu.
\tag{1}
\]

The residual \(R_{a,\mu}\) includes the fixed unique vacuum, as in [integer compactness](../../output/integer-compactness.md). For \(z=x+iy\), put \(Sz=x'+iy'=-1/z\). Differences of residuals satisfy

\[
R_{a,\nu}(z)-R_{a,\mu}(z)
=\sqrt y\,(H_\nu-H_\mu)(x,y)
-\sqrt{y'}\,(H_\nu-H_\mu)(x',y').
\tag{2}
\]

Fix a cutoff \(H\ge b\). Suppose \(\mu\ge0\), \(P_\mu(s)<\infty\) for some \(s>0\), and

\[
\mu=I+\rho,\qquad
I=\mu|_{E\le H},\qquad
\rho=\mu|_{E>H},
\tag{3}
\]

where \(I\) is an integer counting measure. It is automatically finite, with at most \(P_\mu(s)e^{2\pi sH}\) unit atoms. An existing unit gap atom in \(I\) will be retained exactly, including its spin. A fractional gap atom is not an adequate replacement for this hypothesis.

## Cumulative rounding

For each integer spin \(J\), define the right-continuous cumulative tail

\[
N_J(E)=\rho\bigl((H,E]\times\{J\}\bigr),\qquad E\ge H.
\tag{4}
\]

Use either of the following rules:

\[
\begin{array}{c|c|c}
\text{rule}&\widetilde N_J(E)&D_J(E)=\widetilde N_J(E)-N_J(E)\\ \hline
\text{downward}&\lfloor N_J(E)\rfloor&-1<D_J(E)\le0\\
\text{nearest}&\lfloor N_J(E)+\tfrac12\rfloor&-\tfrac12<D_J(E)\le\tfrac12.
\end{array}
\tag{5}
\]

Each \(\widetilde N_J\) is nondecreasing, integer valued and right continuous, vanishes at \(H\), and is bounded on bounded energy intervals. It therefore determines a positive integer counting measure \(\widetilde\rho_J\) on \((H,\infty)\). More explicitly, its jump at an energy is the number of unit atoms placed there. The measure can have repeated atoms when \(N_J\) has a large jump. No differentiability or absence of atoms is needed.

There is no spurious atom at \(H\): local finiteness and continuity from above give \(N_J(E)\to0\) as \(E\downarrow H\), so the rounded cumulative function remains zero sufficiently near \(H\). If a sector has finite total mass and a rounding threshold is only approached at infinite energy, it contributes no atom at that threshold. The pointwise discrepancy in (5) remains valid. Thus no quantile at infinity has been silently inserted.

Purity is preserved. With

\[
L_J=\max(H,|J|),
\tag{6}
\]

both cumulative functions vanish for \(H\le E<L_J\). When \(|J|>H\), atoms at \(E=|J|\) are allowed and can be rounded there. At \(|J|=H\), the original atom at \(E=H\), if present, belongs to \(I\) and is untouched. The value at the single lower endpoint does not affect any integral below.

Define the full rounded measure

\[
\widetilde\mu=I+\sum_{J\in\mathbb Z}\widetilde\rho_J.
\tag{7}
\]

It has integer multiplicities and exactly the original prefix on \(E\le H\). Only finitely many spins can occur below a fixed energy, so the local finiteness of each rounded sector gives local finiteness of the total measure.

## Thermal cap and transport estimate

Set \(\lambda_t=2\pi t\), and write \(q=1\) for downward rounding and \(q=1/2\) for nearest rounding. Define

\[
S_t(H)=\sum_{J\in\mathbb Z}e^{-\lambda_tL_J}.
\tag{8}
\]

Tonelli's theorem gives the cumulative identity

\[
P_{\rho_J}(t)
=\lambda_t\int_H^\infty e^{-\lambda_tE}N_J(E)\,dE,
\tag{9}
\]

including when either side is infinite. Indeed, integrating \(\lambda_t e^{-\lambda_tE}\) over \(E\ge u\) gives \(e^{-\lambda_tu}\) for each tail atom or mass element at \(u>H\). The same identity holds for the rounded measure. Consequently, whenever \(P_\mu(t)<\infty\),

\[
\boxed{
\begin{aligned}
P_{\widetilde\mu}(t)&\le P_\mu(t)
&&\text{under downward rounding},\\
|P_{\widetilde\mu}(t)-P_\mu(t)|&\le\tfrac12S_t(H)
&&\text{under nearest rounding}.
\end{aligned}}
\tag{10}
\]

In the second line, finiteness of the rounded thermal transform follows first from \(\widetilde N_J\le N_J+1/2\) on \(E\ge L_J\); subtracting the two finite integrals then justifies the difference formula. In particular, downward rounding preserves a prescribed cap \(P_\mu(s)\le M\) without slack. It preserves every other convergent thermal cap simultaneously. It need not preserve the total mass of a finite tail, which is not a constraint of the target spectral problem.

In fact, the unrounded and rounded measures have the same set of convergent thermal parameters: \(|D_J|\le q\) gives both extended-value inequalities \(P_\mu(t)\le P_{\widetilde\mu}(t)+qS_t(H)\) and \(P_{\widetilde\mu}(t)\le P_\mu(t)+qS_t(H)\) for every \(t>0\). Since \(S_t(H)<\infty\), either both transforms are finite or both are infinite. Rounding by itself does not repair a divergence below the initial anchor.

The normalized cumulative transport quantity used in the [transport geometry](geometry.md) obeys

\[
\begin{aligned}
\|D\|_{s,\mathrm{flux}}
&:=\lambda_s\sum_J\int_{L_J}^\infty
e^{-\lambda_sE}|D_J(E)|\,dE\\
&\le q S_s(H).
\end{aligned}
\tag{11}
\]

This extends the flux expression to a real measure and an integer measure. It does not assert an equal-mass transport coupling; a finite sector can lose or gain fractional total mass under rounding.

The spin sum is explicit. For \(m=\lfloor H\rfloor\),

\[
\boxed{
S_t(H)=(2m+1)e^{-\lambda_tH}
 +{2e^{-\lambda_t(m+1)}\over1-e^{-\lambda_t}}
\le\left(2H+1+{2\over1-e^{-\lambda_t}}\right)e^{-\lambda_tH}.}
\tag{12}
\]

There is no implicit finite spin cutoff. The first term counts \(|J|\le H\), and the geometric tail counts all \(|J|>H\). If only a set of spin sectors is rounded, (8) is restricted to that set. A computational truncation in spin is a separate approximation and cannot be inferred from (12) without accounting for the omitted original mass.

## Uniform crossing error

For physical \(x\in\mathbb R\) and any \(y>0\) with \(P_\mu(y)<\infty\), sectorwise application of (9) gives

\[
H_{\widetilde\mu}(x,y)-H_\mu(x,y)
=\lambda_y\sum_Je^{2\pi ixJ}
\int_{L_J}^\infty e^{-\lambda_yE}D_J(E)\,dE.
\tag{13}
\]

Hence

\[
\boxed{|H_{\widetilde\mu}(x,y)-H_\mu(x,y)|\le qS_y(H).}
\tag{14}
\]

The bound is independent of the real tail's total mass and local density. It is stronger than estimating the two tails separately by their common cap, because cumulative rounding has discrepancy at most one per spin.

Let \(0<s<1\), and let \(K\) be a compact physical-coordinate subset of

\[
\Omega_s=\{x+iy:y>s,\ y/(x^2+y^2)>s\}.
\]

Define

\[
\sigma_K=\min_{z\in K}\min(y,y')>s,
\qquad
B_K=\max_{z\in K}(\sqrt y+\sqrt{y'}).
\tag{15}
\]

Combining (2), (12), and (14) proves

\[
\boxed{
\sup_K|R_{a,\widetilde\mu}-R_{a,\mu}|
\le qB_K S_{\sigma_K}(H)
=O_K\bigl((H+1)e^{-2\pi\sigma_KH}\bigr).}
\tag{16}
\]

The implicit constant is explicit in (12) and (15), and is independent of \(a\), \(M\), and the real tail. The fixed vacuum cancels. This is an estimate for full complex crossing at physical two-dimensional points, with no parity assumption.

There is also a weaker estimate uniform on the whole open lens. For \(z\in\Omega_s\), one has \(s<y,y'<1/s\): for example, \(y'=y/(x^2+y^2)\le1/y\), and \(y'>s\) implies \(y<1/s\). Consequently,

\[
\sup_{z\in\Omega_s}|R_{a,\widetilde\mu}(z)-R_{a,\mu}(z)|
\le {2q\over\sqrt s}S_s(H)\longrightarrow0.
\tag{16a}
\]

This bound uses the finiteness of the original transform at \(s\). It does not assert a finite transform below \(s\), where both unrounded and rounded transforms may diverge even though the weighted discrepancy integral converges.

For complexified coordinates, put \(u=\operatorname{Re}y-|\operatorname{Im}x|\). If \(u\ge s>0\), absolute convergence permits the corresponding identity, and

\[
|H_{\widetilde\mu}(x,y)-H_\mu(x,y)|
\le q{|y|\over u}S_u(H).
\tag{17}
\]

To verify this, bound \(|e^{2\pi ixJ}|\le e^{2\pi|\operatorname{Im}x|E}\) inside the integral in (13), and integrate the resulting exponential. Thus the same rounding also controls a complex neighborhood and its Cauchy derivative bounds when that neighborhood and its S image have a fixed margin above \(s\). Equation (16) is the sharper physical-coordinate form.

## Exact hierarchy with a real tail

Fix \(a,b>0\), \(0<s<1\), and \(M<\infty\). Choose a compact set \(K\subset\Omega_s\) whose interior contains a nonempty open set \(U\), and a sequence \(z_1,z_2,\ldots\) dense in \(U\). Fix any cutoff sequence \(H_n\ge b\) tending to infinity and any nonnegative tolerance sequence \(\varepsilon_n\to0\).

**Theorem.** The following are equivalent.

1. There is a target spectrum in \(\mathcal U_{12a+1}\) with exact shifted gap \(b\) and primary measure \(\mu\) satisfying \(P_\mu(s)\le M\).
2. For every \(n\), there is a positive real measure \(\mu_n\) on \(X_b\) with \(P_{\mu_n}(s)\le M\), an integer restriction to \(E\le H_n\) containing a unit atom at \(E=b\), and

    \[
    \max_{j\le n}|R_{a,\mu_n}(z_j)|\le\varepsilon_n.
    \tag{18}
    \]

3. For every \(n\), there is a positive real measure with the same cap, integer prefix, and unit gap atom such that \(R_{a,\mu_n}=0\) on the full upper half-plane and its thermal transforms are finite at every positive temperature.

The measures at distinct stages need not agree, their integer prefixes need not be nested, and the real tails may be continuous. All parameters \(a,b,s,M,U\) are fixed before taking \(n\to\infty\). In particular, neither a stage-dependent diverging cap nor a lower threshold in \(a\) growing with \(n\) meets the premise.

Statement 2 is unchanged if the real tail at stage \(n\) is required to have at most \(2n+1\) atoms, with arbitrary positive real weights. The compression lemma below proves this without any compact-support hypothesis. Thus every stage can be a finite measure whose noninteger weights occur only above \(H_n\).

**Proof.** Statement 1 implies both 2 and 3 by taking the exact integer spectrum at every stage. Statement 3 implies 2 with zero residual. It remains to prove 2 implies 1.

First compress the tail of each \(\mu_n\) to at most \(2n+1\) positive real atoms, using the lemma below. Keep the notation \(\mu_n\) for this replacement: its cap and all first \(n\) residuals are identical to the originals. Then downward-round its tail beyond \(H_n\). The resulting integer measure \(\nu_n\) has the same exact gap pin, satisfies \(P_{\nu_n}(s)\le M\), and by (16) obeys

\[
\max_{j\le n}|R_{a,\nu_n}(z_j)|
\le\varepsilon_n+B_KS_{\sigma_K}(H_n)\longrightarrow0.
\tag{19}
\]

Each \(\nu_n\) is finite: cumulative rounding of a finitely supported tail can jump only at the original support energies. Its tail therefore has at most \(2n+1\) distinct support points, now with integer multiplicities, although the multiplicities can be large.

These finite integer candidates satisfy the local crossing compactness criterion with errors tending to zero at each fixed sample. Its proof applies to any such null tolerances: extract an integer measure under the cap, pass locally uniform transforms above \(s\) to the limit, and use dense crossing in \(U\), real-analytic continuation, and positive Laplace continuation to obtain full modularity and convergence at every positive temperature. Lower semicontinuity of the positive thermal integral retains \(P_\mu(s)\le M\). This proves statement 1. ∎

For an uncompressed tail, the rounded measure may be infinite. It can instead be truncated at a finite \(T\ge H\), preserving the cap, prefix and gap pin. Positivity and the cap give the independent estimate

\[
\sup_K|R_{a,\nu|_{E\le T}}-R_{a,\nu}|
\le B_K M e^{-2\pi(\sigma_K-s)T}.
\tag{20}
\]

This truncation estimate is useful for the uniform-patch version below, where finite-sample compression need not preserve the original uniform residual bound.

The local criterion's proof only needs \(0<s<1\) when a direct cap is given; the additional restriction \(q_b(1/s)<1\) is used to derive a universal cap from thermal crossing. Accordingly, the cap restriction can be removed from statement 1 by choosing \(s=1/t\) with \(t>1\) and \(q_b(t)<1\), and taking the canonical bound \(M=M_{a,b,t}(0)\). Every exact target spectrum obeys that bound. No exact thermal crossing condition is required of an individual real-tail stage.

The theorem also holds if (18) is replaced by \(\sup_K|R_{a,\mu_n}|\le\varepsilon_n\). For this stronger finite-stage condition the same proof uses (16) directly; its necessity remains true by choosing the exact spectrum.

## Finite tail compression

**Lemma.** Fix \(H\ge b\), a finite list of \(n\) physical points \(z_j\in\Omega_s\), and a positive tail measure \(\rho\) supported on \(X_b\cap\{E>H\}\) with \(T=P_\rho(s)<\infty\). There is a positive real measure

\[
\rho_{\mathrm{fin}}=\sum_{\ell=1}^{r}\alpha_\ell\delta_{(E_\ell,J_\ell)},
\qquad r\le 2n+1,\quad \alpha_\ell>0,\quad E_\ell>H,
\tag{23}
\]

with pure support and integer spins, such that

\[
P_{\rho_{\mathrm{fin}}}(s)=P_\rho(s),\qquad
\int(g_{z_j}-g_{Sz_j})\,d\rho_{\mathrm{fin}}
=\int(g_{z_j}-g_{Sz_j})\,d\rho
\quad(1\le j\le n).
\tag{24}
\]

The atom energies and weights are finite, but the lemma supplies no uniform upper bound for them. It does not preserve crossing at an unsampled point or an infinite family of exact modular identities.

**Finite-dimensional barycenter fact.** If an integrable random vector \(F\) takes values in a subset \(S\subset\mathbb R^m\), then its expectation belongs to the actual convex hull \(\operatorname{conv}(S)\), even when \(S\) is neither closed nor bounded.

Here is a proof that rules out replacement by a point only in the closed hull. Let \(C=\overline{\operatorname{conv}(S)}\), and work in its affine hull of dimension \(d\). The expectation belongs to \(C\) by finite-dimensional separation: a separating affine functional outside \(C\) would contradict its expectation identity. If the expectation is in the relative interior of \(C\), choose a small simplex in that interior which encloses it. Approximate each vertex by a point of \(\operatorname{conv}(S)\). Sufficiently small perturbations preserve the enclosing property, so the expectation is a convex combination of points of \(\operatorname{conv}(S)\), and therefore belongs to \(\operatorname{conv}(S)\).

If instead it lies on the relative boundary of \(C\), a supporting affine functional \(\ell\) satisfies \(\ell(F)\ge\ell(\mathbb EF)\) almost surely. Equality of expectations implies \(\ell(F)=\ell(\mathbb EF)\) almost surely. Discard the null set where this equality fails. The random vector now takes values in \(S\) intersected with a supporting hyperplane, whose affine dimension is smaller than \(d\). Repeat the argument there. The dimension decreases at each boundary step, and dimension zero is immediate. This proves the fact.

An element of the convex hull in \(\mathbb R^m\) can be represented by at most \(m+1\) points. To check this last assertion directly, start with a finite convex combination. If more than \(m+1\) coefficients are positive, its points have an affine dependence \(\sum c_\ell F_\ell=0\), \(\sum c_\ell=0\). Move the coefficients along this dependence until one first becomes zero, preserving nonnegativity, the sum of coefficients, and the represented vector. Iterate.

**Proof of the lemma.** If \(T=0\), positivity of \(e^{-2\pi sE}\) at every finite energy implies \(\rho=0\), and the empty tail suffices. Otherwise, give the tail domain the probability measure

\[
d\gamma=T^{-1}e^{-2\pi sE}\,d\rho,
\]

and define the vector in \(\mathbb R^{2n}\)

\[
F(E,J)=e^{2\pi sE}
\bigl(
\operatorname{Re}(g_{z_1}-g_{Sz_1}),
\operatorname{Im}(g_{z_1}-g_{Sz_1}),
\ldots,
\operatorname{Re}(g_{z_n}-g_{Sz_n}),
\operatorname{Im}(g_{z_n}-g_{Sz_n})
\bigr)(E,J).
\tag{25}
\]

This vector is bounded: every sample and its S image has positive height strictly greater than \(s\), so the factor \(e^{2\pi sE}\) leaves a decaying exponential. The barycenter fact and the finite reduction above give actual domain points \((E_\ell,J_\ell)\), \(r\le2n+1\), and positive \(p_\ell\) with \(\sum p_\ell=1\) such that

\[
\int F\,d\gamma=\sum_{\ell=1}^{r}p_\ell F(E_\ell,J_\ell).
\]

Set \(\alpha_\ell=Tp_\ell e^{2\pi sE_\ell}\). Multiplying the vector identity by \(T\) reproduces every crossing contribution, and \(\sum\alpha_\ell e^{-2\pi sE_\ell}=T\) reproduces the cap exactly. Every chosen point is in the original strict tail domain, so no mass is inserted at \(E=H\) or at infinity. This proves (23)–(24). ∎

For a fixed prefix \(I\), apply the lemma to \(\rho=\mu-I\). The total residual at each sample is preserved because the prefix and vacuum contributions are unchanged. Hence the finite-tail refinement of statement 2 follows in both directions.

## Meaning of the relaxation

For a specified finite integer prefix \(I\) on \(E\le H\), the unknown real tail \(\rho\ge0\) is supported on \(E>H\). Its remaining cap is a positive linear inequality,

\[
P_\rho(s)\le M-P_I(s),
\]

and each residual condition is an affine equality or a convex norm inequality in \(\rho\). Thus the fixed-prefix completion problem is convex in its measure variable, even though choosing the prefix, its energies, and its integer multiplicities remains nonconvex. The exact modular version has infinitely many linear constraints. The sampled version admits the finite representation (23), but searching over its atom locations is not itself a convex parameterization; the lemma supplies neither a uniform energy cutoff nor an algorithm to find those atoms. The tail support condition \(E>H\) is open, so convexity alone does not imply attainment of a tail optimizer. Replacing it by \(E\ge H\) requires retaining integrality of the full boundary mass at \(E=H\), or deliberately moving the protected prefix boundary.

For a desired patch error \(\delta>0\), choose \(H\) so that \(B_KS_{\sigma_K}(H)\le\delta/2\), and solve the real-tail problem with residual at most \(\delta/2\). Downward rounding then gives an integer measure with residual at most \(\delta\) on the same patch and with exactly the original cap. Equation (12) makes this cutoff explicit. A subsequent finite truncation has the independently controlled cost (20).

The exact modular real-tail formulation alone could hide nearly the whole existence problem in its premise. The sampled formulation avoids that premise and supplies an explicit conversion from a relaxed feasible stage to an integer feasible stage. Neither formulation is useful as an existence proof until feasible stages can be constructed at every depth for the same fixed parameters. The gain is a precise division of the remaining problem: finite-prefix integrality and a positive convex tail, with no integer constraints on individual high-energy tail weights.

There is a quantitative choice of prefix depth. For a fixed patch with \(\sigma=\sigma_K>s\), take

\[
H_n=\max\!\left\{b,\,
{\log n+2\log\log(n+e)+C\over2\pi\sigma}\right\},
\tag{26}
\]

where the fixed constant \(C\) is sufficiently large. Equation (12) then gives \(B_KS_\sigma(H_n)\le1/n\) for every \(n\ge1\). For example, writing \(\lambda=2\pi\sigma\) and \(c_\sigma=1+2/(1-e^{-\lambda})\), it suffices to choose \(C\ge0\) such that

\[
B_Ke^{-C}\left({6+2C\over\lambda}+c_\sigma\right)\le1.
\]

Indeed, \(\log n\le L=\log(n+e)\), \(\log L\le L\), and \(L>1\), which bound the prefactor in (12) after substitution; increasing the cutoff to \(b\) only decreases the exact sum \(S_\sigma\).

The protected prefix consequently has at most

\[
M e^{2\pi sH_n}
=O_{b,s,K,C}\!\left(
M n^{s/\sigma}\,[\log(n+e)]^{2s/\sigma}
\right)
\tag{27}
\]

unit atoms. Since \(s/\sigma<1\), its count grows more slowly than \(n\), apart from the displayed logarithmic factor, while the positive real tail needs at most \(2n+1\) atoms for \(n\) complex samples. This is a bound on the number of spectral states subject to integrality at a feasible stage. It is not a running-time bound, a bound on the real tail energies or weights, or a proof that such stages are feasible.

## Sparse integer corollary

For the same fixed parameters, exact target-spectrum existence with cap \(M\) is also equivalent to the existence, for every \(n\), of a finite **integer** measure \(\nu_n\) on \(X_b\), with a unit gap atom, cap \(P_{\nu_n}(s)\le M\), and all of the following properties:

* Its prefix on \(E\le H_n\) has at most \(\lfloor M e^{2\pi sH_n}\rfloor\) unit atoms.
* Its tail on \(E>H_n\) has at most \(2n+1\) distinct support points, with positive integer multiplicities.
* Its first \(n\) sampled residuals obey

    \[
    \max_{j\le n}|R_{a,\nu_n}(z_j)|
    \le\varepsilon_n+B_KS_{\sigma_K}(H_n).
    \tag{28}
    \]

Necessity follows by compressing and then downward-rounding the tail of an exact target spectrum. Compression preserves its zero residual at the selected samples and its thermal cap; rounding introduces at most the displayed error and uses no new support point. Sufficiency is the local crossing compactness criterion, since the right side of (28) tends to zero. The prefix count bound is the elementary cap bound, not an additional construction assumption.

In particular, take \(\varepsilon_n=0\) and the logarithmic cutoff (26). The exact existence problem is equivalent to such finite integer candidates with sampled error at most \(1/n\) and total distinct support bounded by

\[
2n+1+
O_{b,s,K,C}\!\left(
M n^{s/\sigma_K}[\log(n+e)]^{2s/\sigma_K}
\right)
=2n+1+o(n)
\quad(n\to\infty)
\tag{29}
\]

for fixed parameters. The bound counts distinct spectral points; the compression step alone does not bound their high-energy locations, spins, or integer multiplicities. It gives a sparsity guarantee for an equivalent integer feasibility hierarchy, without asserting a linear program or an efficient algorithm.

A controlled truncation also gives an explicit energy ceiling at each finite tolerance. Assume \(M>0\), choose the constant in (26) large enough that \(B_KS_{\sigma_K}(H_n)\le1/(2n)\), and set

\[
L_n=\max\!\left\{
H_n,\,
{\log(2nB_KM)\over2\pi(\sigma_K-s)}
\right\}.
\tag{30}
\]

Starting from the exact spectrum, compress and downward-round beyond \(H_n\), then discard every rounded atom with \(E>L_n\). Equation (20) bounds this last change by \(1/(2n)\), so the resulting finite integer candidate has residual at most \(1/n\) on the first \(n\) samples. The support count, protected prefix, gap pin, and cap are retained. All its energies and spins satisfy \(b\le E\le L_n\) and \(|J|\le E\), and its total unit-state count is at most \(\lfloor M e^{2\pi sL_n}\rfloor\).

Therefore exact target existence is equivalent to the all-stage feasibility of this sparse, energy-bounded integer hierarchy as well: necessity is the construction just given, and sufficiency is the same local criterion. Here \(L_n=O_{s,K,C}(\log n+\log_+M+b+1)\), where \(\log_+M=\max(0,\log M)\). The continuous energy variables still range over real intervals, and the existence proof supplies no procedure for finding feasible candidates. If \(M=0\), a unit gap atom already makes either side of the existence equivalence impossible.

## Consistent prefix extension

There is a stronger constructive variant. Suppose \(H_n\uparrow\infty\), finite integer prefixes \(I_n\) are consistent in the sense

\[
I_{n+1}|_{E\le H_n}=I_n,
\tag{21}
\]

and every \(I_n\) contains a fixed unit gap atom and has a positive real completion \(\mu_n=I_n+\rho_n\) supported as in (3), satisfying the common cap and the vanishing sample residuals (18). Then no subsequence is needed. The union \(I_\infty\) is a locally finite integer counting measure, since every bounded energy interval is eventually contained in a stabilized prefix and the cap bounds its number of atoms. Monotone convergence gives \(P_{I_\infty}(s)\le M\).

Both \(\mu_n\) and \(I_\infty\) have the same restriction to \(E\le H_n\) and obey the cap, so

\[
\sup_K|R_{a,\mu_n}-R_{a,I_\infty}|
\le 2B_KM e^{-2\pi(\sigma_K-s)H_n}\longrightarrow0.
\tag{22}
\]

Hence \(I_\infty\) has zero residual on the dense sample set, and the same local propagation proves that it is the exact target spectrum. Boundary atoms cause no problem because consistency fixes the entire closed prefix and later cutoffs eventually lie strictly above every fixed energy.

Feasibility of one prefix does not imply that it has an extension to every larger cutoff. The all-stage theorem permits changing the prefix and uses compactness to select a compatible limit. An actual monotone algorithm must prove that its chosen prefix retains the required extension property, or allow revision of earlier choices. Downward rounding of a single real modular completion does not supply that property: it generally introduces a nonzero crossing residual and need not admit a further exact real completion with the rounded prefix.
