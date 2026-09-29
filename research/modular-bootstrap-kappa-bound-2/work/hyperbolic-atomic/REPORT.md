# Integer rigidity on a rational energy lattice

## Result

Let a homogeneous kernel have pure locally finite atomic support, signed integer coefficients, integer spin, all-temperature absolute convergence, and full modular invariance:

\[
\Theta(\tau,w)=\sum_{p,q\ge0}d(p,q)e^{2\pi i(p\tau+qw)},
\qquad
F(\tau)=\sqrt{\operatorname{Im}\tau}\,\Theta(\tau,-\bar\tau).
\]

If the energy \(E=p+q\) has only finitely many **rational** phases modulo one, then \(\Theta\) has finite holomorphic separation rank. The established integer finite-rank classification consequently makes \(F\) a finite circle-theta combination. Its scalar sector determines it; in particular, a scalar-free such kernel is zero.

The coefficient signs are unrestricted. Neither a positive gap nor a rank bound is assumed. The conclusion also holds when all coefficients have one fixed finite denominator, by multiplying the kernel by that denominator.

The [complete proof](phase.md) covers every common rational energy lattice, beyond the previously settled \(E\in1/12+(1/3)\mathbb Z\) case. It does not cover finitely many irrational phases or rational energies with unbounded denominators.

## Mechanism

Choose \(N\ge7\) so that \(p-1/24,q-1/24\in N^{-1}\mathbb Z\), and divide the kernel by the two eta factors. The resulting integral Laurent series has exponents at least \(-M\), where \(M=\lfloor N/24\rfloor\).

Separate \(T^N\) periodicity and joint modular covariance imply separate invariance under the normal closure of \(T^N\). Filling its cusp lifts gives the universal disk of the compact modular curve \(X(N)\). A fixed contour in the right variable extracts each left column and preserves the uniform cusp pole bound \(M\) at every lifted cusp. Thus every column extends meromorphically over this disk.

The [arithmetic argument](arithmetic.md) uses the standard Tate cusp coordinate \(Q=q^{1/N}\). Katz's symplectic arithmetic level model has a smooth integral cusp with completion \(\mathbb Z[[Q]]\), including primes dividing \(N\). The Tate disk has arithmetic tangent degree zero. Its lift into the universal disk has derivative of absolute value strictly less than one, giving a strict archimedean capacity gain. The integral graph keeps all finite-place tangent norms at most one. Bost–Chambert-Loir's positive-degree criterion then algebraizes every column. Possible poles are handled by a graph in \(X(N)\times\mathbb P^1\).

Algebraicity over \(j\) gives a finite modular orbit. Multiplication by \(\Delta\) clears the cusp poles, so the scalar unbounded-denominators theorem makes each column congruence modular. Its normal stabilizer contains the normal closure of \(T^N\); Wohlfahrt's theorem therefore fixes the same level \(N\) for every column. They all lie in the finite-dimensional space

\[
H^0\!\left(X(N),\mathcal O\!\left(M\sum_{\text{cusp }P}P\right)\right).
\]

This proves finite rank without assuming it. The previously reviewed unary-theta classification and scalar sieve supply the final circle-theta conclusion.

## Consequence for the target

A nonzero signed integer scalar-free pure homogeneous direction, if one exists, must escape every finite rational energy-phase set. Hyperbolic triangle covers of fixed order cannot produce such a direction with a jointly integral coefficient array on their common rational grid.

This closes a construction and repair mechanism. It does not show that arbitrary target spectra have rational energies, force a restriction on the real central-charge parameter, produce a positive-vacuum partition function, or change any established bound on \(\kappa_*\). The unrestricted integer existence question remains open.

The separate [construction note](construction.md) proves additional limitations of finite-rank approximation and algebraic scalar kernels. Its remaining possibilities are subject to the stronger theorem here: an infinite-rank transcendental candidate must also escape the common rational grid. Drifting phases, irrational offsets, and impure intermediate approximations remain outside the combined obstruction.

## Source and review

The principal external inputs are [Bost–Charles, §9.3.4 and Proposition 9.3.5](https://arxiv.org/abs/2206.14242), [Bost–Chambert-Loir, Proposition 5.15 and Theorem 6.1](https://arxiv.org/abs/math/0702593), [Calegari–Dimitrov–Tang, Theorem 1.0.1](https://www.math.uchicago.edu/~fcale/papers/UDC.pdf), and [Hsu's formulation of Wohlfahrt's theorem, Theorem 2.3](https://wstein.org/edu/Fall2003/252/lectures/09-19-03/Hsu-Identifying_congruence_subgroups_of_the_modular_group.pdf). The proof and arithmetic note bind each use to its hypotheses, including the symplectic connected component, all-prime cusp model, projective graph target, and common level.

The arithmetic note, assembled phase proof, and supplemental construction note received independent full-file reviews. The [review record](review.md) identifies the checks and their scope. No canonical file or prior result was modified in this batch.
