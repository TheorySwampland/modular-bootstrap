# Chiral-spectrum source mapping

Date: 2026-09-29. The projected chiral law is an elementary specialization of known modular lightcone asymptotics, not a new universality theorem.

## Primary source

Pal–Qiao–van Rees, *Universality of the microcanonical entropy at large spin*, [arXiv:2505.02897v1](https://arxiv.org/html/2505.02897), [published version](https://link.springer.com/article/10.1007/s00220-025-05442-y), supplies a stronger result at each sufficiently large integer spin. Its §2 assumes a positive primary spectral measure, a unique vacuum, positive twist gap, thermal convergence, and full modular invariance. Integrality, discreteness, parity, and OPE consistency are unnecessary. Footnote 5 explicitly includes either spin sign.

The notation map is \(A=a/2\), \(x=h-A\), and \(\beta_L=2\pi p\). Equation (19) is the proposed thermal asymptotic; equations (20)–(21) identify its Laplace inverse. Theorem 4.4 controls smooth averages with widths at least of order \(J^{-1/4+\epsilon}\). Corollary 4.6 gives sharp interval counts, including fixed intervals; Corollary 4.7 bounds maximal spacing. Their fixed-spin result is stronger than a cumulative or thermally averaged statement.

An earlier threshold-only precursor is Pal–Qiao–Rychkov, [arXiv:2212.04893](https://arxiv.org/abs/2212.04893), which proves accumulation at \(h=(c-1)/24\) with the opposite weight tending to infinity. It should not be cited as the full fixed-interval density result.

## Applicability to this unit

For the [target class](../../input/problem.md), \(h,\bar h\geq a/2>0\). Hence the source's strict gap hypothesis is satisfied, for example by taking \(T_{\rm gap}=a/4\). The target's diagonal thermal convergence implies the required double-temperature convergence: for \(p,t>0\),

\[
e^{-2\pi(ph+t\bar h)}\leq e^{-2\pi\min(p,t)(h+\bar h)}.
\]

Full Euclidean modular invariance extends to independent complex temperatures by the usual uniqueness theorem for the holomorphic double-temperature series. This analytic continuation must be justified when presenting the specialization, since the unit defines invariance first on the conjugate slice.

Let \(I=(u,v)\subset(0,\infty)\), and write \(j=\bar h-h=y-x>0\). With \(C_I=\int_I\rho_a(x)\,dx\), the source's fixed-window theorem becomes

\[
N_{I,j}\sim\frac{C_I}{\sqrt{2j}}e^{B\sqrt j},
\qquad B=2\pi\sqrt{2a}.
\]

Thus any such interval contains states at every sufficiently large opposite spin. Exchanging the chiralities gives the other sign. At fixed a, this directly rules out a finite set of residue classes for either chiral weight: choose an open interval avoiding those classes. Since at integer spin \(\widehat E=j+2x\), the same argument rules out a finite set of residues of \(\widehat E\) modulo one. These deductions concern the support of an existing spectrum and do not prove a central-charge restriction.

## Cumulative consequence

The following summation makes the comparison with the proposed cumulative law explicit. Define \(N_I(Y)\) by \(x\in I\) and \(y\leq Y\). Since \(y=j+x\),

\[
\sum_{j\leq Y-v}N_{I,j}\leq N_I(Y)\leq\sum_{j\leq Y-u}N_{I,j}+O(1).
\]

There are only finitely many negative-spin contributions for bounded x, so they are included in the \(O(1)\) term. Elementary integral comparison gives

\[
\sum_{j\leq Y}j^{-1/2}e^{B\sqrt j}\sim\frac2B e^{B\sqrt Y}.
\]

The fixed shifts of Y do not change this equivalent. Therefore the known fixed-spin theorem implies

\[
N_I(Y)\sim\frac{C_I}{2\pi\sqrt a}e^{2\pi\sqrt{2aY}}.
\]

In particular, the proposed logarithmic entropy follows, with an explicit prefactor. These statements hold for fixed a and fixed I; they supply no estimate uniform in a growing central charge unless the constants in the source's error bounds are separately controlled.
