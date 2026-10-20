# Reduced Hecke operation and vacuum charge lift

This note records two deductions for the class in [the statement](../input/59-integral-modular-extremal-gap.md). A reduced-function Hecke operation preserves integer primary weights but cannot generate a new vacuum charge, even when finitely many signed operations are combined. A separate charge-lift condition would transfer a rational spectrum to an integer spectrum without changing its leading gap slope; an exact necessary charge cost is derived below. The subsequent [vacuum-lift theorem](vacuum-lift.md) constructs that lift within the source paper's established small-gap region. No lift covering the unknown extremal gap is proved, and these results do not improve the established lower bound or determine $\gamma_{\mathbb Z}$.

The unit's [entry](../ENTRY.md), both input documents, and the targeted construction-failure and central-charge sections of the two preceding units were read on 2026-10-20. The positive homogeneous obstruction, product obstruction, permutation-orbifold obstruction, and standalone Hecke obstruction for the full partition function are inherited results, not new claims here. Their precise sources are [theta construction](../../modular-bootstrap-kappa-bound-2/work/new-construction/theta-obstruction.md), [product and cover](../../modular-bootstrap-kappa-bound-2/work/new-construction/product-cover-obstruction.md), and [central-charge rigidity](../../modular-bootstrap-kappa-bound-2/work/central-charge-rigidity/REPORT.md).

## Reduced representation

Put $a=(c-1)/12$, $E=h+\bar h-a$, $J=h-\bar h$, and

\[
F_a(\tau)=\sqrt{y}\,|\eta(\tau)|^2Z(\tau),\qquad \tau=x+iy.
\]

Then $F_a$ is modular invariant and

\[
F_a=V_a+\sqrt y\sum_\alpha d_\alpha e^{-2\pi yE_\alpha+2\pi ixJ_\alpha},
\qquad E_\alpha\ge |J_\alpha|,
\]

where

\[
V_a=\sqrt y\left[e^{2\pi ay}-e^{-2\pi y(1-a)+2\pi ix}
-e^{-2\pi y(1-a)-2\pi ix}+e^{-2\pi y(2-a)}\right].
\tag{1}
\]

The vacuum's signed reduced measure has four atoms:

\[
\mu_a^{\rm vac}=\delta_{(-a,0)}-\delta_{(1-a,1)}
-\delta_{(1-a,-1)}+\delta_{(2-a,0)}.
\tag{2}
\]

The two spin-one atoms lie strictly outside $E\ge|J|$ for every $a>0$. They identify $a$ even when one of the scalar terms of (2) lies in the uncensored cone. Equality of thermally absolutely convergent reduced functions determines each spin's signed energy measure by Fourier projection and uniqueness of its Laplace transform.

## Integer-preserving Hecke operation

For $n\ge1$ define

\[
\mathsf H_nF(\tau)=\frac1{\sqrt n}
\sum_{rd=n}\sum_{b=0}^{d-1}F\left(\frac{r\tau+b}{d}\right).
\tag{3}
\]

The standard determinant-$n$ coset representatives are permuted by right multiplication by $\mathrm{SL}_2(\mathbb Z)$, after a left modular transformation. Thus (3) preserves modular invariance, with no holomorphy assumption. The representative formula and elementary Hecke algebra can also be found in [Stein's treatment of Hecke operators](https://wstein.org/books/modform/modform/level_one.html#hecke-operators); the normalization in (3) is chosen specifically for the reduced spectral measure.

For one reduced atom,

\[
\mathsf H_n\left[\sqrt y\,e^{-2\pi yE+2\pi ixJ}\right]
=\sqrt y\sum_{\substack{rd=n\\d\mid J}}
e^{-2\pi y(r/d)E+2\pi ix(r/d)J}.
\tag{4}
\]

Indeed the residue sum is $d$ when $d\mid J$, zero otherwise, and $d\sqrt{r/d}/\sqrt n=1$. The output spin is integral because $J=dk$ gives $(r/d)J=rk$. Consequently (3) preserves positivity, integer weights, uncensored support, local finiteness, and thermal convergence for any *homogeneous* spectrum consisting only of uncensored atoms. The same statements hold for the nonvacuum component of a target spectrum before its transformed vacuum is included.

The complete transformed vacuum measure is

\[
\mathsf H_n\mu_a^{\rm vac}
=\sum_{rd=n}\left[\delta_{(-ra/d,0)}
+\delta_{(r(2-a)/d,0)}\right]
-\delta_{(n(1-a),n)}-\delta_{(n(1-a),-n)}.
\tag{5}
\]

Only $d=1$ survives for the original spins $\pm1$. In particular, at positive spin $n$ there is exactly one censored atom, with coefficient $-1$ and energy $n(1-a)$. No transformed uncensored primary can cancel it.

This calculation concerns Hecke operators on $\sqrt y|\eta|^2Z$. It is distinct from the inherited missing-stress-tensor obstruction for Hecke operators acting directly on $Z$.

## Hecke normal form

**Proposition.** Let $F_i$ be admissible reduced functions at charge parameters $a_i>0$. Consider a finite combination

\[
K=\sum_{i,n}\lambda_{i,n}\mathsf H_nF_i+R,
\tag{6}
\]

where the coefficients may be signed or complex and $R$ is any modular function with a thermally absolutely convergent signed reduced measure supported in $E\ge|J|$. If $K$ is an admissible one-vacuum reduced function at parameter $A>0$, then

\[
\sum_{i:a_i=a}\lambda_{i,n}
=\begin{cases}1,&(n,a)=(1,A),\\0,&\text{otherwise.}\end{cases}
\tag{7}
\]

**Proof.** Project onto positive spin $n$ and the open censored region $E<n$. By (5), the contribution of seeds at parameter $a$ is exactly

\[
-\left(\sum_{i:a_i=a}\lambda_{i,n}\right)\delta_{n(1-a)}.
\]

Different positive values of $a$ give different energies. The output has only the vacuum's spin-one censored atom $-\delta_{1-A}$, and $R$ has none. Uniqueness of the signed Fourier–Laplace measure gives (7). No comparison of scalar energies, nonvacuum multiplicities, or Cardy asymptotics is required. $\square$

The same proof applies to a countable combination if the sum is defined by an absolutely convergent signed spectral measure at every temperature and Fourier projection and restriction to the censored region commute with summation. It does not cover regularized or distributional operations lacking this hypothesis.

Three consequences are immediate.

* A new charge cannot appear: at least one input with $a_i=A$ and an $n=1$ coefficient is necessary. Choosing a sparse sequence of output charges does not evade this obstruction.
* With nonnegative coefficients and $R=0$, every surviving term has $n=1$ and $a_i=A$, and their coefficients sum to one. The result is merely a convex combination at the original charge, whose gap cannot exceed the largest input gap. Its coefficients need not be integral, even though each individual operation (3) preserves integral primary measures.
* With signed coefficients, choose one reference seed at each occurring charge. Every term with $n>1$ is a Hecke transform of a linear combination of same-charge seeds whose vacuum cancels. The sole net vacuum is an existing seed at $A$. Thus an improvement can only come from a separately supplied signed homogeneous correction; finite Hecke operations do not furnish the missing new-charge seed.

The standard normalized Hecke algebra reduces finite compositions to finite linear combinations of the operators (3), so the conclusion also covers a finite sequence of additions and Hecke operations. Products and nonlinear spectral surgery remain outside this proposition.

For a single fixed seed, (7) gives the stronger statement $\sum_n\lambda_n\mathsf H_nF=F$ whenever the result has one pure vacuum and no extra signed homogeneous input. Thus no positive-gap improvement can be obtained from that seed by a finite signed reduced-Hecke polynomial alone.

## Vacuum charge lift

The preceding no-go identifies the polar data that a genuinely new interpolation mechanism must supply. Let $M\in\mathbb Z_{>0}$, $a>0$, $\delta>0$, and $A=a+\delta$. Seek a modular function

\[
H=V_A-MV_a+\sqrt y\sum_\beta m_\beta
e^{-2\pi yE_\beta+2\pi ixJ_\beta},
\quad m_\beta\in\mathbb Z_{>0},\quad E_\beta\ge\max(B,|J_\beta|),
\tag{8}
\]

with local finiteness and all-temperature convergence. The entire finite expression $V_A-MV_a$ is prescribed, including any scalar term inside the cone; it is not discarded or reinterpreted as a positive primary.

If a seed $F_a$ has nonvacuum weights in $M^{-1}\mathbb Z_{>0}$ and shifted gap at least $B$, then

\[
F_{\rm new}=MF_a+H
\tag{9}
\]

has exactly one vacuum at charge $12A+1$, a positive integral nonvacuum spectrum, and shifted gap at least $B$. If the seed's gap equals $B$, it remains equal to $B$. This implication checks every defining property directly: modularity is linear, the polar terms cancel exactly, and the two nonvacuum measures in (9) are positive, integral, uncensored, locally finite, and thermally summable. No OPE or higher-genus assertion is involved.

An asymptotic version is a possible route to the internal integrality question. Suppose an extremizing rational-weighted sequence has $a_k\to\infty$, common coefficient denominators $M_k$ with $\log M_k=o(a_k)$, and shifted gaps $B_k$ proportional to $a_k$. If corrections (8) exist with $\delta_k=o(a_k)$ and the same $B_k$, then (9) gives integer spectra with the same leading dimension-gap slope because

\[
\frac{a_k+\delta_k+B_k}{12(a_k+\delta_k)+1}
-\frac{a_k+B_k}{12a_k+1}\longrightarrow0.
\tag{10}
\]

Both premises remain unproved in the extremal regime: arbitrary positive real modular spectra need not admit such common-denominator rational approximations, and no correction theorem supplying (8) at an improved proportional gap is available. The subsequent [vacuum-lift theorem](vacuum-lift.md) establishes correction existence only in the source paper's small-gap region. This is a sufficient construction target, not a claim that $\gamma_{\mathbb Z}=\gamma_{\mathbb R}$.

## Necessary cost of the lift

Assume $B>1/(4\pi)$ in (8). On the imaginary axis, modularity implies $H(iy)=H(i/y)$ and hence $H'(i)=0$, where the derivative means differentiation with respect to $y$ at $1$. Every remainder atom contributes

\[
m_\beta e^{-2\pi E_\beta}\left(\frac12-2\pi E_\beta\right)<0.
\]

Termwise differentiation is justified by thermal convergence at a slightly smaller positive temperature. The remainder is nonempty: otherwise a finite vacuum difference, which is $O(y^{5/2})$ as $y\downarrow0$, would equal its exponentially growing large-$y$ modular image.

Along this axis,

\[
V_a(y)=\sqrt y\,e^{2\pi ay}(1-e^{-2\pi y})^2,
\qquad
V_a'(1)=2\pi(a+r)e^{2\pi a}(1-e^{-2\pi})^2,
\]

where

\[
r=\frac1{4\pi}+\frac2{e^{2\pi}-1}.
\]

Thus (8) necessarily obeys the strict inequality

\[
M<e^{2\pi\delta}\frac{a+\delta+r}{a+r}.
\tag{11}
\]

In particular, if $\delta=o(a)$, then

\[
\delta>\frac{\log M}{2\pi}-o(1).
\tag{12}
\]

If $\log M/a\to\lambda>0$ and $\delta/a$ stays bounded, (11) forces $\liminf\delta/a\ge\lambda/(2\pi)$. Denominator clearing with exponentially large common denominators therefore cannot have negligible charge cost in this positive-remainder lift class. Subexponential denominators pass this necessary test, but (11) is far from sufficient.

## Research consequence

Sparse central charges remove the need to interpolate an arbitrary real charge, but they do not rescue finite-character lattice constructions, product constructions, or the reduced-Hecke amplification tested here. The distinct remaining target exposed by this analysis is a completion of the signed source $V_{a+\delta}-MV_a$ with a positive integral remainder above a proportional gap. The negative old vacuum is essential: a separately modular positive homogeneous reservoir necessarily has a threshold atom and therefore destroys every positive shifted gap, as proved in the inherited theta analysis.

The [vacuum-lift theorem](vacuum-lift.md) now supplies (8) for a nonempty fixed small-$\kappa$ interval, with $\delta=O(\log(2M))=o(a)$. The remaining construction target is to reach the unknown extremal shifted gap, beyond that sufficient interval. Optimizing only the finite Hecke coefficients cannot supply it. The results in this note have complete short derivations but have not received a separate independent review.
