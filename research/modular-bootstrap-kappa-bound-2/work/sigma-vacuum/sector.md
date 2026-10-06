# Absolute assembly of sigma sectors

Allowing countably many arbitrary real sigma exponents does not evade the [prescribed-vacuum obstruction](REPORT.md) when the separate spectral expansions are absolutely summable. The obstruction is narrower than a classification of infinite monodromy: it concerns sectors whose deck action is scalar and supplied by the common sigma logarithm.

## Assembly hypothesis

Use \(z,\mathcal L,D_s\) from the report. For a countable index set, let

\[
\mathcal Z_j(\tau,w)
=D_{s_j}(\tau,w)G_j(z(\tau),z(w)),
\qquad s_j\in\mathbb R,
\tag{1}
\]

where each \(G_j\) is single-valued and holomorphic on
\((\mathbb C\setminus\Lambda)^2\). Assume that each sector has an ordinary Laurent expansion

\[
\mathcal Z_j(\tau,w)
=\sum_{r,t\in\mathbb Z}c^{(j)}_{r,t}
\exp\!\left[\frac{2\pi i}{6}
\bigl((s_j+r)\tau+(s_j+t)w\bigr)\right],
\tag{2}
\]

with lower bounds on \(r,t\) for each fixed \(j\). Zero coefficients outside the sector's actual index set are understood. Holomorphic \(G_j(\mathcal U(Q),\mathcal U(W))\) at the origin gives nonnegative indices; allowing finite-order poles there gives the stated Laurent version.

The assembly assumption is factorwise absolute convergence at every pair of positive temperatures:

\[
\sum_j\sum_{r,t}
|c^{(j)}_{r,t}|
\exp\!\left[-\frac{\pi}{3}
\bigl(y_1(s_j+r)+y_2(s_j+t)\bigr)\right]
<\infty
\qquad(y_1,y_2>0).
\tag{3}
\]

The lower bounds may depend on \(j\), and the real exponents \(s_j\) can be unbounded or dense modulo one. Neither signs, integrality nor a finite number of energy phases is assumed. Equation (3) is a condition before cancellation between sectors. It is not inferred from convergence only after such cancellation.

## Vacuum-row theorem

**Theorem.** Under (1)–(3), the sum \(\sum_j\mathcal Z_j\) cannot equal a signed pure target kernel with the prescribed unit Virasoro vacuum at any \(a>0\).

**Proof.** Let \(c=12a+1\), \(s_0=-c/4\), and

\[
p_0=-\frac c{24}=\frac{s_0}{6}.
\tag{4}
\]

This is the left full-state vacuum exponent. In the target expansion, the coefficient measure on the exact left exponent \(p_0\) is the right vacuum character \(v_a(w)\). Every nonvacuum primary has strictly positive left weight, and every nontrivial left vacuum descendant has positive level, so neither contributes to this row.

Equation (3) defines a two-variable signed atomic coefficient measure with finite exponentially tilted total variation at every temperature pair. Restricting it to the exact row \(p=p_0\) is legitimate and commutes with the countable sum. It also commutes with evaluating the right thermal transform, absolutely on compact subsets of \(\mathbb H\). Indeed, the row's absolute sum at right height \(y_2\), multiplied by \(e^{-2\pi y_1p_0}\), is bounded by (3).

Only sectors with

\[
r_j=s_0-s_j\in\mathbb Z
\tag{5}
\]

can contribute. For such a sector define its row function

\[
f_j(w)=
\sum_t c^{(j)}_{r_j,t}
\exp\!\left(\frac{2\pi i}{6}(s_j+t)w\right).
\tag{6}
\]

It is zero if the indicated row is absent. The target identity would imply

\[
\sum_j f_j(w)=v_a(w),
\tag{7}
\]

with locally normal absolute convergence.

For \(\gamma=ST^6S^{-1}\), the report proves that

\[
\mathcal L(\tau,\gamma w)-\mathcal L(\tau,w)
=2\pi i n_\gamma
\quad\text{for one integer }n_\gamma.
\tag{8}
\]

Single-valuedness of \(G_j\) gives
\(\mathcal Z_j(\tau,\gamma w)=e^{2\pi i s_jn_\gamma}\mathcal Z_j(\tau,w)\).
Extracting the fixed left Laurent coefficient therefore gives

\[
f_j(\gamma w)=e^{2\pi i s_jn_\gamma}f_j(w).
\tag{9}
\]

For every sector that survives the vacuum-row restriction, (5) makes this multiplier the same:

\[
e^{2\pi i s_jn_\gamma}
=e^{2\pi i s_0n_\gamma}.
\tag{10}
\]

Absolute convergence in (7), both at \(w\) and at \(\gamma w\), permits summing (9). Hence \(v_a(\gamma w)=e^{2\pi i s_0n_\gamma}v_a(w)\). This contradicts the exact asymptotic

\[
\frac{|v_a(\gamma iY)|}{|v_a(iY)|}
\sim\frac{e^{-\pi aY}}{\sqrt{6Y}}\longrightarrow0
\]

proved in the report. \(\square\)

The theorem may equivalently be stated for equality of the ordinary atomic coefficient measures. If only equality of the holomorphic transforms is initially given, (3) permits analytic continuation at a fixed positive thermal tilt and Fourier uniqueness in the two real parts. Thus it determines those measures, even when their union is dense or unbounded below. Local finiteness of the union is not needed for the finite tilted-measure uniqueness argument.

## Meaning of the restriction

An infinite set of irrational \(s_j\) can produce infinitely many energy phases, but the exact vacuum row selects a single phase class modulo integers. All surviving scalar sigma sectors then have the same deck character. This is why merely adding more such phases does not solve the boundary strip.

The theorem does not forbid a conditional assembly whose final coefficient measure converges only after cancellations violating (3). Nor does it cover kernels whose deck action mixes infinitely many chiral phase sectors, or whose automorphy factors vary with the covering coordinate. Those mechanisms must be defined and shown to preserve a holomorphic full kernel, ordinary spectrum, exact vacuum, purity, positivity and integrality. They are not supplied by choosing an arbitrary countable list of sigma powers.

## Review

Independent review is pending.
