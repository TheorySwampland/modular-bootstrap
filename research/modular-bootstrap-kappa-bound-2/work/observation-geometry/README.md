# Observation geometry and shell correction

## Result

Self-dual jets improve the correction cost for the actual nearby-shell rounding discrepancy. An explicit Laguerre kernel restores all requested crossing derivatives and one thermal value with density cost \(e^{O(\sqrt d)}\) at derivative order \(d\). A finite orthogonal projection preserves only crossing derivatives and the cap, allowing the primary transform to change.

The inverse and interpolation constants are simultaneously compatible at \(d=O(H)\). This resolves the local estimate mismatch identified in [the earlier schedule analysis](../prefix-extension/schedule.md) for this particular residual. It does not yet produce a growing-prefix spectrum: the newly required derivatives of the previous source may already be wrong, and their correction is not included in the nearby-shell bound.

Two complementary obstructions delimit what geometry alone can achieve. A scalar spectral polynomial defeats arbitrary node clustering and full mixed jets unless their effective order grows at least linearly with a delayed cutoff. A separate, instantiated example places a delayed-correction obstruction inside the actual 146-equation vacuum-feasible fiber, with the exact gap, retained integer prefix, and common strict thermal cap.

No all-stage existence theorem, improved \(\kappa\) interval, or endpoint claim is obtained.

## File

| File | Result |
| --- | --- |
| [jet-frame.md](jet-frame.md) | Explicit Laguerre lift, correlated cap restoration, crossing-only projection, density and transport bound, and off-center remainder. |
| [interpolation-compatibility.md](interpolation-compatibility.md) | Concrete complex-patch estimate showing that the local inverse and interpolation constants close together. |
| [universal-residual.md](universal-residual.md) | Geometry-independent residual lower bound for arbitrary samples and mixed jets, with precise positive-real and conditional vacuum scope. |
| [vacuum-fiber.md](vacuum-fiber.md) | Actual vacuum-feasible pair with positive infinite tails and an explicit delayed-replacement obstruction. |
| [certify_vacuum_fiber.py](certify_vacuum_fiber.py) | Arb verification of the instantiated pair's physical residual and correction-cost inequalities. |
| [vacuum-fiber-certificate.json](vacuum-fiber-certificate.json) | Saved interval output, input hashes, and scope. |
| [geometry-review.md](geometry-review.md) | Independent review of the universal residual, Laguerre lift, and interpolation constants. |
| [adaptive-review.md](adaptive-review.md) | Independent review emphasizing the actual vacuum fiber, cap restoration, and replay. |

All spectral energies are the shifted energies \(E=\widehat E\) from the [problem](../../input/problem.md). The signed corrections use integer spins and pure support. Positivity is supplied by an explicitly stated real-density reserve; only the protected prefix is integer.

## Compatible local scale

For a shell of fixed width \(\ell\), cumulative discrepancy at most \(q_0\) per spin, and \(\lambda=2\pi\), the unprojected density cost is

\[
\mathcal B_d\le
2\lambda q_0(d+2)
\exp\!\left[\lambda\ell+2\sqrt{2\lambda(d+1)\ell}\right].
\]

The crossing-only projection adds at most \(\sqrt{S(d+2)}\), where \(S\) is the number of affected spin sectors. These are derived bounds for the actual rounding flux, without an assumed inverse estimate. The cap-restoring coefficient stays small because its apparent small denominator divides the same Taylor remainder.

For one explicit choice, take unit shell width, floor rounding, \(s=1/2\), integer \(H\ge10^6\), and \(d=H\). A density reserve \(e^{8\sqrt H}\) in each affected spin sector throughout \(E>H\) suffices. On the fixed real patch

\[
|x|\le1/64,\qquad |y-1|\le1/64,
\]

the projected operation changes the full absolute crossing residual by at most

\[
16H^2\exp\!\left[
8\sqrt H-\left(\frac{5\pi}3+\log4\right)H
\right],
\]

while preserving all derivatives through degree \(H\) and the thermal value exactly. Its signed thermal cost is at most

\[
\frac{3H}{\pi}e^{8\sqrt H-\pi H}.
\]

These are bounds on one operation's change. They neither bound the original residual nor prove that the required reserve exists in a sequence of vacuum-feasible sources.

## Geometry-independent limitation

For old points \(z_j\) with complete mixed jets through order \(d_j\), a scalar signed measure can annihilate all of those observations and the cap using a polynomial of degree

\[
m=1+2\sum_j(d_j+1).
\]

Its support lies at energies \(O(m)\). At some point of any chosen fixed thermal interval inside the cap domain, its physical crossing signal is at least \(c e^{-Cm}\), uniformly over all old sample locations and clustering. Correcting that signal using only a tail above \(H\) requires signed thermal cost at least

\[
c'e^{\omega H-Cm},\qquad \omega>0.
\]

Thus no common cap covers this whole residual class when \(H/m\to\infty\). For a single complete jet, the effective degree is linear in its order even though its coordinate count is quadratic. Rescaling observation coordinates does not change this physical cost. The generic pair has real weights and common old values; a quantified reserve is needed to embed it into a varying vacuum-feasible family.

The instantiated companion removes that last qualification at one actual stage. At \(a=30,b=6\), two explicitly defined positive real candidates retain the certified integer prefix through \(24\), satisfy all 146 prescribed vacuum equations, share the same strict canonical cap, and have identical positive infinite scalar tails. Their crossing difference at \(7i/4\) exceeds \(10^{-615}\). For every \(H\ge4100\), at least one cannot be repaired there by a signed tail replacement of thermal variation at most \(2M\). This is a fixed-stage obstruction; the core above \(24\) is not claimed to be integer.

## Remaining premise

The earlier exponential inverse estimate was unnecessarily pessimistic for nearby shell rounding. The Laguerre construction removes that particular obstacle. It also exposes the remaining one precisely: after introducing higher derivatives, the inherited residual must lie in a class that admits a comparably cheap correction, while positivity reserves remain available.

The off-center formulas make each earlier operation's contribution explicit, but their aggregate is not shown to satisfy the same shell bound. Summable changes need not make the final residual zero. Matching all primary jets to a fixed noninteger seed would be impossible under the common cap; the crossing-only projection avoids imposing that target, but does not itself prove the required iteration.
