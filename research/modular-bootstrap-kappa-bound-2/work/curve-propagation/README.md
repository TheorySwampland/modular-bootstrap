# Curve propagation and atomic reconstruction

This batch proves a rigidity mechanism that uses atomicity, and an exact construction criterion using only rational points on one smooth curve. It also identifies a limit of propagation from finitely many analytic crossing curves. The [target problem](../../input/problem.md), including the all-real-\(a\) quantifier and exact gap, remains unresolved; the batch changes no bound on \(\kappa_*\).

## Atomic circle

The [atomic-circle theorem](atomic-curve.md), with [independent review](atomic-review.md), says that a countable atomic signed or complex Fourier–Laplace transform with pure support and absolute thermal convergence is uniquely determined by its restriction to any open arc of

\[
\mathcal C_v:\quad x^2+y^2=y/v,\qquad y>0.
\]

This is the S image of the horizontal line at height \(v\). Positivity, integer multiplicity, integer spin, and isolated projected chiral energies are unnecessary. A uniformly bounded purity defect is allowed, so a finite polar vacuum term causes no difficulty. One absolute thermal cap \(P_{\rm abs}(s)<\infty\) already suffices when \(2vs<1\), provided the observed circle arc lies above \(s\).

The proof converts the circle restriction to \(\sum_jd_j e^{-\alpha_j\zeta-\beta_j/\zeta}\). Its inverse Laplace transform is a finite atomic measure plus a locally bounded Volterra density. Separating those mutually singular parts, differentiating, and repeating recovers every conditional moment in the other chiral energy. The exponential moment supplied by the cap makes those moments determinate. This remains valid even when the projected atomic support is dense.

**Modular reconstruction consequence.** Two fully modular atomic spectra with the same prescribed vacuum are identical if, at any one fixed temperature \(v>0\), they have the same primary thermal sum in every signed spin sector:

\[
A_J(v)=\sum_{\alpha:J_\alpha=J}d_\alpha e^{-2\pi vE_\alpha},
\qquad J\in\mathbb Z.
\]

These data give their entire warm trace; S invariance transfers equality to the circle, where atomic injectivity applies. This uses infinitely many spin-resolved values, not one scalar thermal value. The same uniqueness holds among spectra satisfying only that entire horizontal crossing identity, once their warm traces are fixed. It does not by itself prove that an arbitrary atomic spectrum satisfying one horizontal crossing identity is fully modular: its residual need not possess an atomic primary representation to which circle injectivity applies.

## Rational sequence

For any sufficiently small positive rational \(\epsilon\), the sequence

\[
z_n=\epsilon/n+i(1+\epsilon2^{-n^2})
\]

is a uniqueness set for real-analytic germs near \(i\). Its transverse displacement tends to zero faster than every power of its horizontal displacement. The least nonzero transverse Taylor coefficient therefore prevents a nonzero analytic germ from vanishing on an infinite subsequence.

The [sequence criterion](uniqueness-sequence.md), with [independent review](sequence-review.md), combines this fact with integer compactness and positive Laplace continuation. At each fixed \(a,b>0\), exact target-spectrum existence is equivalent to finite positive integer pure spectra with exact first level \(b\), one common canonical thermal cap, and residual at the first \(N\) nodes at most \(1/N\) for every \(N\). The nodes lie on one regular smooth curve which is nonanalytic at its accumulation point. This removes the need for two-dimensional dense samples in the equivalence. It supplies neither finite-stage feasibility nor a stable numerical reconstruction; high transverse derivatives can be extremely weakly visible at the nodes.

## Finite analytic curve

The [finite-curve construction](curve-union.md), with [independent review](curve-union-review.md), extends the earlier signed continuous example to any finite collection of horizontal curves, their modular images, and prescribed finite normal jet orders. The resulting nonzero compactly supported real signed ordinary measure has integer spin, pure support, any chosen positive exact signed gap, and full thermal convergence. Its reduced transform satisfies all selected crossing identities but fails full modularity. Both signs and a continuous energy component are essential features of the construction; it neither supplies a physical counterexample nor contradicts atomic circle injectivity.

The still-open horizontal question is therefore narrower: whether positivity and an actual prescribed vacuum force full modularity for a discrete integer spectrum satisfying crossing along one entire horizontal line. The present atomic result excludes every homogeneous atomic perturbation that vanishes separately on the warm line and its S circle, and establishes exact reconstruction from the warm spin-resolved trace within the curve-crossing class. A nontrivial residual outside that circle-injectivity hypothesis remains the missing step.
