# Independent review of rational-phase rigidity

## Verdict and independence

**PASS.** The full proof in [phase.md](phase.md), its interface with [arithmetic.md](arithmetic.md), and the theorem and scope statements in [REPORT.md](REPORT.md) pass this review. The conclusion is finite holomorphic separation rank, hence the previously reviewed finite circle-theta classification, for every pure signed integer homogeneous kernel on a common rational energy lattice. Scalar-free kernels in this class vanish. No finite-rank hypothesis is inserted into the argument.

The reviewer is the theta-cusp agent, `/root/central_charge_rigidity/theta_cusp`, independent of the authors of the phase proof and arithmetic source note. This review read both files completely and checked the assembled argument against the primary sources listed below. The earlier integer finite-rank classification is a separately reviewed input, rather than a theorem proved again here.

The theta-cusp agent authored [construction.md](construction.md); its independent full-file review was instead performed by `/root/central_charge_rigidity/theta_cusp/finite_phase`. That review is attributed separately below.

## Analytic and geometric check

* **Exact Laurent bound.** For \(Q=e^{2\pi i\tau/N}\), purity and \(N(p-1/24)\in\mathbb Z\) give \(r\ge-\lfloor N/24\rfloor\), including the boundary \(p=0\). The reciprocal Euler products preserve integrality. Absolute thermal convergence controls the series at unequal imaginary parts by their minimum, so the joint holomorphic and Laurent expansions used in the proof are justified. The first possible pole occurs at \(N=24\), not \(25\).
* **Separate normal-subgroup invariance.** Dividing by the eta factors gives an invariant scalar kernel for the paired action \((\gamma,\sigma\gamma)\). Holomorphic uniqueness extends the physical-slice identity to the bidomain. Separate \(T^N\)-periodicity can therefore be conjugated separately, giving invariance under \(\mathcal N_N=\langle\!\langle T^N\rangle\!\rangle\) in each variable.
* **Filled cover.** The principal subgroup is torsion-free, its cusp width is \(N\), and \(X(N)\) has genus greater than one for \(N\ge7\). Filling all cusp loops in \(\Gamma(N)\backslash\mathbb H\) kills precisely \(\mathcal N_N\): primitive peripheral loops are the \(\mathrm{PSL}_2(\mathbb Z)\)-conjugates of \(T^N\). Consequently \(\mathcal N_N\backslash\mathbb H\) is the universal disk of \(X(N)\) with the cusp lifts removed.
* **Transport of the column pole bound.** The coefficient identity in phase equation (7) is valid. A fixed right \(W\)-circle is represented by a compact horizontal segment; its image under the fixed modular transformation remains compact in \(\mathbb H\). The joint Laurent bound is uniform on that compact set. Cauchy extraction thus gives \(O(|Q|^{-M})\) for each transformed column. Normality supplies \(T^N\)-periodicity, so the bound excludes all lower Laurent powers and fills each puncture meromorphically, with pole order at most \(M\). This argument avoids exchanging a cusp limit with an uncontrolled infinite column sum.

## Arithmetic interface check

The essential arithmetic input is the all-prime formal cusp chart in the connected arithmetic level model. Bost–Charles §9.3.4 explicitly identifies its formal and analytic coordinates as \(Q=q^{1/N}\). The symplectic pairing convention selecting the connected \(\mathbb Q\)-model is checked against Katz in [arithmetic.md](arithmetic.md); this review independently inspected the Bost–Charles passage and used that source audit for the more detailed Katz and Conrad comparison. Nothing in the assembled proof inverts primes dividing \(N\).

The lift of the Tate disk to the universal disk has nonzero derivative of absolute value \(\alpha_N<1\). The strict inequality follows because the Tate map omits other cusps, whereas a universal covering is surjective. The direction of the resulting norm inequality is correct: the integral tangent vector is \(b'(0)\partial_z\), not its reciprocal.

For a column \(g\), division by \(j\) gives

\[
g/j\in Q^{N-M}\mathbb Z[[Q]],\qquad N-M>0.
\]

The formal graph is therefore smooth and integral, and analytic at every place. It satisfies the \(A\)-analyticity criterion. Its finite-place canonical tangent norms are at most one, while the archimedean norm is at most \(\alpha_N\). Thus its canonical Arakelov degree is strictly positive. The graph map takes values in the projective variety \(X(N)\times\mathbb P^1\); poles at zeros of \(j\) are permitted and do not require affine holomorphy on the entire disk. The algebraization criterion applies, yielding algebraicity over \(\mathbb Q(X(N))\), hence over \(\mathbb C(j)\). The proof uses a positive capacity gain, not an invalid claim that a hyperbolic disk has a zero canonical tangent norm.

## Congruence and rank check

Every modular translate of a column satisfies the same nonzero polynomial over the meromorphic function field of \(\mathbb H\). The finite root bound gives a finite orbit and a finite-index stabilizer without assuming either in advance.

Multiplication by \(\Delta\) clears every cusp pole because it adds \(N\) to the \(Q\)-order, while \(M<N\). This yields a weight-twelve form holomorphic on \(\mathbb H\) and at all cusps, with integral Puiseux coefficients. These hypotheses suffice for the scalar Calegari–Dimitrov–Tang theorem. Its convention \(q=e^{\pi i\tau}\) is harmless: the series here is still an integral series in a fractional power of that variable. Dividing by the full-level \(\Delta\) then gives congruence modularity of the original column.

The common-level step is essential and passes. The normal core \(H_g\) of the stabilizer is congruence and contains the normal subgroup \(\mathcal N_N\). Hence the order \(n_g\) of \(T\) modulo \(H_g\) divides \(N\). For a normal subgroup this order is its common cusp width and geometric level. The \(\mathrm{PSL}_2(\mathbb Z)\) version of Wohlfahrt's theorem gives

\[
\Gamma(N)\subset\Gamma(n_g)\subset H_g.
\]

Thus the proof obtains one subgroup for every column, rather than unrelated column-dependent levels. All columns lie in the same space \(H^0(X(N),\mathcal O(MD_N))\). Its finite dimension and closure under compact convergence put every left section of the kernel in that space. Holomorphic coefficient functions in a finite basis can, for example, be recovered using finitely many evaluation functionals. This establishes finite holomorphic separation rank. The earlier integer finite-rank theorem then applies with its original hypotheses.

For \(7\le N\le23\), \(M=0\). Constancy of the left columns alone leaves possible right dependence, but the final proof explicitly repeats the argument in the right variable. Hence \(K\) is constant in both variables, and its integral Laurent array gives \(\Theta=C\eta\eta\) with \(C\in\mathbb Z\). No such constancy claim is made for general \(N\ge24\).

## Primary source inspection

The following passages were inspected directly for this audit:

* [Bost–Charles, *Quasi-projective and formal-analytic arithmetic surfaces*](https://arxiv.org/pdf/2206.14242), Proposition 9.3.5 and §9.3.4, printed pp. 158–161: strict Schwarz comparison and the all-prime arithmetic Tate cusp chart, including equality of the formal and analytic parameters.
* [Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*](https://arxiv.org/pdf/math/0702593), Proposition 3.8, the projective-target setup and inequality of Proposition 5.15, and Theorem 6.1: \(A\)-analyticity, the direction of the canonical norm comparison, and algebraization from positive degree.
* [Calegari–Dimitrov–Tang, *The unbounded denominators conjecture*](https://www.math.uchicago.edu/~fcale/papers/UDC.pdf), Theorem 1.0.1 and its following discussion: finite-index integer-weight modularity with integral fractional-power coefficients implies congruence modularity. The authors also explicitly clear Laurent poles with \(\Delta\) in their discussion of \(j^{1/3}\).
* [Hsu, *Identifying congruence subgroups of the modular group*](https://wstein.org/edu/Fall2003/252/lectures/09-19-03/Hsu-Identifying_congruence_subgroups_of_the_modular_group.pdf), Definitions 2.1–2.2 and Theorems 2.3–2.4: the principal-group convention is in \(\mathrm{PSL}_2\), the level is the order of the parabolic coset permutation, and a congruence subgroup contains the principal subgroup of that level. This directly checks the common-level inference and avoids an \(\mathrm{SL}_2\) odd-subgroup ambiguity.

## Supplemental construction review

The finite-phase child independently read the complete [construction note](construction.md) and returned **PASS**. Its checks covered the low scalar witness, continuity of the finite-phase coefficient projectors, eventual vanishing with a common denominator, the compact-set lower bound, the stronger finite radius pool even with varying denominators, the phase-independent thermal-total-variation bound, the algebraic compact-curve scalar-function obstruction, and the disk correction estimate. The distinction between scalar functions and differential forms or bidifferentials was retained. This child review is independent of the construction note's author; it is not presented as an independent review of the new arithmetic theorem.

The added scope crosslink subjects the construction note's remaining possibilities to the stronger rational-phase theorem. No construction of a nonzero scalar-free integer kernel is claimed.

## Report and boundary check

[REPORT.md](REPORT.md) matches the proof. Finitely many rational energy phases admit a common \(N\), divisible by \(24\), that clears both chiral exponents after the eta shift. A single fixed coefficient denominator can be cleared by scaling. Neither positive gap nor a Cardy bound is required.

The theorem does not cover finitely many irrational energy phases or rational energies with unbounded denominators. It neither establishes rationality for arbitrary target spectra nor constructs a positive-vacuum target partition. It changes no established bound on \(\kappa_*\), whose full real-parameter existence problem remains open. These limitations are explicit in the report. No unresolved defect was found in the reviewed batch.
