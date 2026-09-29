# Integer rounding of a positive real spectrum

## Status

This note proves a quantitative rounding estimate and a fixed-target obstruction. Spinwise unit-mass barycenter rounding preserves a thermal cap and has a controlled quadratic analytic error. Nevertheless, fixed-cap integer spectra cannot approximate a specified noninteger real spectrum arbitrarily well on an open primary-transform patch. This is an obstruction to direct approximation of that real spectrum, not to correcting its crossing residual or to target-spectrum existence.

The cap-closure theorem and sharp two-temperature example below were independently checked by one proof-review agent on 2026-09-29. A second reviewer checked the full note, including the analytic rounding estimate, and identified the finite integer-total unbounded-tail qualification now included in the quantile construction. These results do not change the known κ interval.

Use the [problem's shifted energy](../../input/problem.md), the pure set

\[
X_b=\{(E,J):J\in\mathbb Z,\quad E\ge\max(b,|J|)\},
\qquad b>0,
\]

and the primary transform without its square-root prefactor,

\[
H_\mu(x,y)=\int_{X_b}e^{-2\pi yE+2\pi ixJ}\,d\mu(E,J),
\qquad P_\mu(s)=H_\mu(0,s).
\tag{1}
\]

Here μ can be an arbitrary positive locally finite real measure, while ν will be an integer counting measure. A cap at one temperature s>0 gives holomorphy in the complex tube \(\operatorname{Re}y-|\operatorname{Im}x|>s\). No modularity is assumed until explicitly stated.

## Unit-mass barycenter rounding

Suppose a spinwise quantile partition decomposes μ as

\[
\mu=\sum_C\mu_C+\rho,
\qquad
\mu_C(X_b)=1,
\qquad
\operatorname{supp}\mu_C\subset [\ell_C,u_C]\times\{J_C\},
\tag{2}
\]

where every cell interval is bounded and \(\rho\ge0\) is the remainder. Set

\[
m_C=\int E\,d\mu_C,\quad
\sigma_C^2=\int(E-m_C)^2\,d\mu_C,\quad
h_C=u_C-\ell_C,\quad
\nu=\sum_C\delta_{(m_C,J_C)}.
\tag{3}
\]

For a spin sector with infinite total mass, consecutive quantile cells can all have mass one with no remainder; every finite mass coordinate is reached at a finite energy. In a finite-total sector, take all full cells whose upper quantile lies strictly below the total mass and leave a final mass at most one. The final full cell can also be taken if it has bounded support. This qualification matters when the sector has exactly integer total mass and an unbounded tail. A measure atom can be split between adjacent cells. The bounds below also apply to any other decomposition of form (2), without relying on a density or on uniqueness of the quantile partition. A small uniform cell width is an additional hypothesis, not a consequence of the thermal cap.

Since \(m_C\ge\max(b,|J_C|)\), ν remains pure with gap at least b. Jensen's inequality gives, for every t>0 at which the right side is finite,

\[
e^{-2\pi tm_C}\le\int e^{-2\pi tE}\,d\mu_C,
\qquad
\boxed{P_\nu(t)\le P_\mu(t).}
\tag{4}
\]

In particular, a finite cap implies local finiteness of ν and prevents infinitely many rounded atoms from accumulating in a bounded energy region. An exact unit gap atom can be kept unchanged by removing it before (2) and restoring it afterwards, provided μ already contains that unit mass. Rounding a fractional atom at the gap does not supply this condition.

For a cell C, write \(D=E-m_C\). Its exact transform error is

\[
\begin{aligned}
\delta H_C(x,y)
&=e^{-2\pi ym_C+2\pi ixJ_C}
\left[1-\int e^{-2\pi yD}\,d\mu_C\right]\\
&=-e^{-2\pi ym_C+2\pi ixJ_C}
\sum_{r\ge2}{(-2\pi y)^r\over r!}
\int D^r\,d\mu_C.
\end{aligned}
\tag{5}
\]

The linear term vanishes because the node is the barycenter. The expansion converges absolutely for every complex y because the cell is bounded. This displays correlations among the analytic error coefficients; they are not arbitrary residual coordinates.

Taylor's integral remainder implies

\[
|e^{-z}-1+z|\le\tfrac12|z|^2e^{|z|}.
\]

Consequently, with \(u=\operatorname{Re}y-|\operatorname{Im}x|\),

\[
\boxed{
|\delta H_C(x,y)|
\le2\pi^2|y|^2e^{2\pi|y|h_C}
\sigma_C^2 e^{-2\pi u m_C}.}
\tag{6}
\]

The spin factor is controlled by \(|J_C|\le m_C\). If \(h_C\le h\) for every cell, then \(\sigma_C^2\le h^2/4\), the variance bound for a random variable in an interval of length h. Therefore, if \(u\ge s>0\), \(|y|\le Q\), \(P_\mu(s)\le M\), and \(P_\rho(s)\le\eta\), summing (6) and using (4) yields

\[
\boxed{
|H_\nu(x,y)-H_\mu(x,y)|
\le A_h(Q,M)+\eta,
\qquad
A_h(Q,M)={\pi^2\over2}Q^2h^2e^{2\pi Qh}M.}
\tag{7}
\]

Equation (6), summed directly, is preferable when cell widths vary substantially. A remainder of mass at most one in each spin sector does not by itself imply that η is small; the discarded remainder must be estimated at the actual anchor temperature.

## Actual crossing coefficient bound

Complexify the physical coordinates near i by writing \(y=1+v\), and define

\[
x'=-{x\over x^2+y^2},\qquad
y'={y\over x^2+y^2}.
\tag{8}
\]

Choose a closed polydisc \(D=\{|x|\le r_x,|v|\le r_v\}\), with a slightly larger neighborhood on which (8) and the square roots are holomorphic, such that both coordinate pairs obey

\[
\operatorname{Re}y-|\operatorname{Im}x|>s,
\qquad
\operatorname{Re}y'-|\operatorname{Im}x'|>s.
\tag{9}
\]

Put

\[
Q_D=\sup_D\max(|y|,|y'|),
\qquad
B_D=\sup_D\bigl(|\sqrt y|+|\sqrt{y'}|\bigr).
\]

The vacuum cancels in the difference of crossing residuals, so

\[
R_{a,\nu}-R_{a,\mu}
=\sqrt y\,(H_\nu-H_\mu)(x,y)
-\sqrt{y'}\,(H_\nu-H_\mu)(x',y').
\]

Under the hypotheses of (7), the actual rounded residual satisfies

\[
\boxed{
\sup_D|R_{a,\nu}-R_{a,\mu}|
\le B_D\,[A_h(Q_D,M)+\eta].}
\tag{10}
\]

Writing its convergent Taylor series as \(\sum_{j,k\ge0}c_{jk}x^jv^k\), Cauchy's formula gives the explicit mixed coefficient envelope

\[
\boxed{
|c_{jk}|\le
{B_D\,[A_h(Q_D,M)+\eta]\over r_x^j r_v^k}.}
\tag{11}
\]

If the real measure μ solves full crossing exactly, (10)–(11) bound the integer candidate's residual itself. All constants are evaluated at the same fixed a and cap. A density estimate making h exponentially small as a grows can yield a very small first residual; it does not make this residual tend to zero through all stages at one fixed a.

There is also a direct formula for primary coefficients. With \(f_k(E)=E^ke^{-2\pi E}\),

\[
[x^jv^k](H_\nu-H_\mu)
={ (2\pi i)^j(-2\pi)^k\over j!k!}
\left[
\sum_CJ_C^j\left(f_k(m_C)-\int f_k(E)\,d\mu_C\right)
-\int J^jf_k(E)\,d\rho
\right].
\tag{12}
\]

Each parenthesized cell contribution has the exact second-order representation

\[
-\int (E-m_C)^2
\int_0^1(1-t)f_k''(m_C+t(E-m_C))\,dt\,d\mu_C,
\tag{13}
\]

where

\[
f_k''(E)=e^{-2\pi E}
\left[k(k-1)E^{k-2}-4\pi kE^{k-1}+4\pi^2E^k\right].
\tag{14}
\]

Terms with a zero prefactor are omitted for k=0 or 1. Equations (12)–(14) can be sharper than a generic Cauchy bound when the actual cell data are known. For s<1 all moments in (12) are absolutely convergent under the cap, since \(|J|\le E\) and polynomial factors are absorbed by \(e^{-2\pi(1-s)E}\).

## Why one atom gives only second-order accuracy

For a fixed cell and real t>0, convexity gives a signed error with no cancellation between cells:

\[
\int e^{-2\pi tE}\,d\mu_C-e^{-2\pi tm_C}
\ge{(2\pi t)^2\over2}e^{-2\pi t u_C}\sigma_C^2.
\tag{15}
\]

This follows by applying the lower bound \(f''(E)\ge(2\pi t)^2e^{-2\pi tu_C}\) in the integral Taylor remainder. Thus the full thermal rounding error has the lower bound obtained by summing (15), plus \(P_\rho(t)\). It is strictly positive if any cell has positive variance or the remainder is nonzero.

The quadratic order is attained by a uniform cell on \([m-h/2,m+h/2]\). With \(\lambda=2\pi t\), its exact deficit is

\[
e^{-\lambda m}\left[{\sinh(\lambda h/2)\over\lambda h/2}-1\right]
=e^{-\lambda m}{\lambda^2h^2\over24}+O(h^4)
\quad(h\to0).
\]

The mass and first moment of a unit cell force its single unit-weight node to be m_C. Its second moment then differs by exactly \(\sigma_C^2\). Accordingly, a one-node-per-unit-cell rule cannot match all polynomial moments through degree two unless every cell is already a point mass. A quantile midpoint need not even match the first moment; the quadratic estimate above uses the energy barycenter, not the midpoint in quantile coordinate.

For scale, suppose a cell is absolutely continuous with density at most D>0. Its variance obeys

\[
\sigma_C^2\ge {1\over12D^2}.
\tag{16}
\]

Indeed, its quantile function Q satisfies \(Q(u)-Q(v)\ge(u-v)/D\) for u≥v, and
\(\operatorname{Var}(Q(U))=\tfrac12\int_0^1\int_0^1(Q(u)-Q(v))^2\,du\,dv\).
The uniform measure on an interval of length 1/D attains the bound. Combining (15) and (16) supplies a positive one-cell thermal error floor. High density helps quantitatively, but a fixed finite density does not supply an all-accuracy limit.

Equal-weight rules using several integer atoms in a larger mass block are not ruled out at any prescribed finite moment order. However, fixed thermal mass limits their number in every bounded energy interval. The following theorem prevents such rules from converging to a fixed diffuse or fractionally weighted spectrum at all orders under one cap.

## Closedness and positive approximation distance

**Theorem.** Fix s>0 and M<∞. Let \(\mathcal I_{s,M}\) be the positive integer counting measures on \(X_b\) with \(P_\nu(s)\le M\). If K is a compact physical-coordinate set contained in y>s, the set

\[
\{H_\nu|_K:\nu\in\mathcal I_{s,M}\}
\tag{17}
\]

is compact in \(C(K;\mathbb C)\). If K has nonempty two-dimensional interior and μ is a positive measure with \(P_\mu(s)<\infty\) which is not an integer counting measure, then

\[
\boxed{
\inf_{\nu\in\mathcal I_{s,M}}
\sup_K|H_\nu-H_\mu|>0.}
\tag{18}
\]

**Proof.** The cap gives

\[
\nu\{E\le L\}\le Me^{2\pi sL},
\qquad
\int_{E>L}e^{-2\pi uE}\,d\nu
\le Me^{-2\pi(u-s)L}\quad(u>s).
\tag{19}
\]

Only finitely many integer spins appear in a bounded energy interval. Expanding multiplicities into unit atoms, the local count bound and a diagonal subsequence give vague convergence to an integer counting measure ν. A positive compact exhaustion gives \(P_\nu(s)\le M\). The second bound in (19) upgrades vague convergence to locally uniform convergence of transforms on y>s and, with \(u=\operatorname{Re}y-|\operatorname{Im}x|\), on compact subsets of the complex tube. This proves compactness of (17).

It remains to show that equality of primary transforms on an open physical patch determines the measure. Select a real rectangle in the patch. For each y in its vertical interval, holomorphy in x extends equality from the horizontal interval to all real x. Periodicity and Fourier integration over \(0\le x\le1\) isolate the Laplace transform in each integer-spin sector. Equality on the vertical interval extends holomorphically to all real y>s. Laplace uniqueness then identifies the two measures in that sector.

For completeness, uniqueness here reduces to the compact moment problem. Choose u>s, weight the difference of the two sector measures by \(e^{-2\pi uE}\), and push it forward by \(q=e^{-2\pi E}\) to a compact interval. Equality at temperatures u+n, n≥0, makes every polynomial moment zero. Polynomial density in continuous functions on that interval implies the finite signed measure is zero; its weight is strictly positive at each finite E. Hence every spin sector agrees.

If the infimum in (18) were zero, compactness would give an integer measure with transform equal to \(H_\mu\) on K, and uniqueness would force it to be μ, a contradiction. This proves (18). No effective value for its general positive distance is asserted. ∎

The strict domain margin y>s is essential: a cap at s alone does not give uniform convergence at y=s. For the [local mixed-derivative criterion](../uniform-crossing-control/local-criterion.md), s<1 and a common cap also imply that convergence of all mixed primary derivatives at i to those of μ forces μ to be integer. Every subsequential limit has the same analytic germ, and the uniqueness argument above applies.

## Sharp fractional-atom example

Let \(\mu=w\delta_{(b,0)}\), where 0<w<1. Fix t>0 and p>1. For any integer measure ν with finite thermal transform at t and support E≥b, normalize its two thermal values by

\[
A=e^{2\pi tb}P_\nu(t),\qquad
B=e^{2\pi ptb}P_\nu(pt).
\]

After expanding multiplicities into unit atoms, set \(x_i=e^{-2\pi t(E_i-b)}\in(0,1]\). Then

\[
A=\sum_i x_i,
\qquad B=\sum_i x_i^p\le A^p.
\tag{20}
\]

Thus an error \(\max(|A-w|,|B-w|)\le\varepsilon\) requires

\[
w-\varepsilon\le(w+\varepsilon)^p.
\]

There is a unique positive root \(\varepsilon_p(w)\in(0,w)\) of

\[
(w+\varepsilon_p(w))^p+\varepsilon_p(w)=w.
\tag{21}
\]

It is the sharp minimum error over all such integer measures. To attain it, set \(x=w+\varepsilon_p(w)\), so \(x+x^p=2w\) and 0<x<1, and use the single scalar atom

\[
E=b-{\log x\over2\pi t}>b.
\]

Its two errors are exactly \(+\varepsilon_p(w)\) and \(-\varepsilon_p(w)\). In particular,

\[
\varepsilon_2(w)
={\sqrt{1+8w}-1-2w\over2},
\qquad
\varepsilon_2(1/2)={\sqrt5-2\over2}>0.
\tag{22}
\]

Temperatures can be taken arbitrarily close by choosing p close to one; the positive obstruction persists for every fixed p>1. If an atom at the exact gap E=b is additionally required, A≥1 gives the stronger sharp minimum \(1-w\), attained by \(\nu=\delta_{(b,0)}\). The unpinned optimizer above therefore must not be called an exact-gap spectrum.

## Consequence for the construction route

Equations (5), (10), and (11) give an actual analytic residual envelope for barycenter rounding, including its second-order moment structure. They can be used as the input to a residual-specific correction scheme. They do not provide the correction itself.

There is a necessary distinction between two proposed limits. Requiring the entire primary transform to converge to a fixed noninteger μ is impossible under the cap by (18), regardless of changing partitions or quadrature orders. Requiring only the crossing residual to tend to zero is different: an integer limit may differ from μ by a nonzero S-invariant reduced primary contribution. The crossing map has a kernel, so (18) does not exclude this outcome. Any successful correction scheme must permit such a change in the limiting primary transform and prove the fixed-a, fixed-cap, all-stage conditions of the local criterion.
