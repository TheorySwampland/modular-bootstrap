# Independent transport review

Date: 2026-09-29. The reviewer read [the batch overview](README.md), [stationary rigidity](stationary.md), [boundary degeneration](boundary.md), and [collision and insertion](collision.md) in full, including the final general insertion test. The review also checked the thermal Laguerre identity, the third-order integer moment construction, and the positive Laplace continuation argument used by the notes. No source note was edited during this review.

Verdict: the stated theorems and counterexamples pass. The stationary criteria use actual vacuum-crossing residuals; the boundary example disproves the stated uniform gradient inequalities; the collision state is a strict minimum in its existing energy coordinates; and the unit insertion gives the claimed feasible descent. None proves an all-accuracy construction or changes the κ existence interval. The counterexamples do not assume or produce an exact positive modular real seed.

## Finite stationary certificate

All full physical crossing derivatives through order D have primary columns \(e^{-\lambda E}p_j(E,J)\), with total polynomial degree at most D. The same column formula evaluates the four signed polar vacuum terms, so a polynomial identity can be paired with the complete residual, including its vacuum contribution.

At an active cap, finite variations of two free thermal coordinates give one common coordinate derivative. A decrease of one free coordinate is feasible, so this common derivative is nonpositive at a first-order minimum. Writing it as \(-\zeta\), with \(\zeta\ge0\), gives exactly the source's sign

\[
\partial_E\bigl(e^{-\lambda E}P(E,J)\bigr)
-\sigma\zeta e^{-\sigma E}=0.
\]

For a combined multiplicity, the same argument uses variations of its total thermal mass; the multiplicity cancels from this equation. No infinite-dimensional multiplier theorem is required.

For fixed spin and \(\zeta\ne0\), the derivative of order \(D+1\) of \(Q(E,J)-\sigma\zeta e^{(\lambda-\sigma)E}\) is a nonzero exponential. It cannot have \(D+2\) distinct real zeros by Rolle's theorem. With \(\zeta=0\), enough energy zeros make \(Q=P_E-\lambda P\) identically zero at that spin, and the only polynomial solution of \(P_E-\lambda P=0\) is zero. Interpolation in J then gives \(P\equiv0\). Pairing with the actual residual yields \(r^TWr=0\), which implies \(r=0\) because W is positive definite. Redundant rows cause no problem.

The triangular improvement also has the stated count. The first \(D+2\) levels kill the multiplier and supply the factor \(J-J_0\) in Q. The remaining quotient has total degree at most \(D-1\), so D energy levels at a second spin supply the next factor. Continuing with \(D-1,\ldots,1\) levels forces \(D+1\) distinct spin factors in a polynomial of degree at most D. The total is \((D+1)(D+2)/2+1\).

## Full stationary certificate

The compact patch has both temperatures strictly greater than s. Thus a single thermal cap controls the crossing series and its first derivatives in q. The derivative bound is uniform over spins because the physical Fourier phases have absolute value one. The natural cap space is \(\ell^1\), with derivative in \(\ell^\infty\); finite-coordinate stationarity remains meaningful despite the positive cone and the infinitely many purity bounds.

The entire extension in stationary equation (8) is essential and correct. Taking a real part after substituting a complex energy would not define a holomorphic function. The displayed symmetrized integral does, and compact temperatures give finite exponential type for it, its derivative, and the cap exponential.

Jensen's argument gives \(O(L)\) zeros of any nonzero entire function of finite exponential type in a disk of radius L. The hypothesis concerns distinct energies, so their superlinear count forces the stationary entire function to vanish identically. With the source's multiplier convention this says

\[
U'_J(E)-\sigma\zeta e^{-\sigma E}=0,
\qquad
U_J(E)+\zeta e^{-\sigma E}=0.
\]

The second identity follows by integration and decay at positive infinity. Since \(U_J(E)=O(e^{-\lambda\tau E})\) and \(\tau>s\), the cap term decays more slowly, forcing \(\zeta=0\). Hence \(U_J\equiv0\) for every spin, including at the polar energies.

The exact vacuum decomposition is

\[
k(-a,0)-k(1-a,1)-k(1-a,-1)+k(2-a,0).
\]

Pairing these terms, the held gap atom, and every movable primary with \(U_J\equiv0\) gives \(\|R\|_{L^2(\omega)}^2=0\). The cap and the strict temperature margin justify the infinite primary pairing. The full-support measure then gives vanishing on the open patch. The cited local criterion supplies the remaining passage to all-temperature convergence and full crossing: positivity prevents analytic continuation of the thermal transform through a positive convergence abscissa without actual convergence there. Thus an all-temperature premise is not silently being added.

An additional independent reviewer checked the entire-function zero count, the multiplier equation, and the polar-vacuum pairing.

## Boundary degeneration

The reservoir has strictly increasing energies in n at each spin, finitely many points in every bounded energy region, and unit integer multiplicities. Its two thermal sums converge separately: the spin sum has exponential decay and \(\exp[-c\log^2(n+1)]\) is eventually bounded by any chosen inverse power of n. Its distinct-level count in each spin is superlinear.

Every reservoir thermal sum factors exactly by \(e^{-2\pi tH}\). This verifies the common cap, the thermal \(\ell^1\) convergence to the held pin, and the residual estimate. The coordinate derivative bound gives the displayed \(\ell^\infty\) rate \(e^{-2\pi(\tau-s)H}\). Summing squared derivatives uses the same convergent reservoir sum at temperature \(2(\tau-s)\), and gives the identical rate in \(\ell^2\). The cap itself is not a bounded functional on ambient \(\ell^2\), as the source correctly states.

The limiting residual is nonzero: vacuum plus finitely many positive-energy primaries cannot satisfy the thermal crossing identity at arbitrarily large inverse temperature. Consequently the zero-target residual-gradient estimate fails.

The scalar insertion proves the stronger statement about loss minus the class infimum. At \(2i\), the source's polynomial is positive because, for \(0<u<1/2\),

\[
2u-u^2-4u^4+2u^8
=u(2-u-4u^3)+2u^8>0.
\]

The vacuum difference increases with a. The proposed parameter-independent neighborhood is valid: first preserve the strict a-zero vacuum margin over \(\sqrt{y'}\) and \(y>y'\); these imply monotonicity in a throughout the neighborhood. The scalar pin contributes no less than \(-\sqrt{y'}\).

On this patch, a sufficiently high-energy scalar column is negative everywhere and uniformly small. The displayed pointwise estimate therefore makes its actual loss change strictly negative. Its cap cost is arbitrarily small, and an appended reservoir gives a competitor in the same rich cap-bounded class. The class infimum is strictly below the limiting pin loss, so the standard form \(\|D\mathcal E\|^2\ge c(\mathcal E-\mathcal E_*)\) fails as claimed.

This is boundary degeneration with a common cap inequality. The sequence actually converges in thermal transport. It is neither a failure of sequential compactness nor a counterexample on one fixed exact-cap level.

## Collision algebra

The first and third odd Laguerre moments belong to the actual third-order crossing row span, including the prescribed vacuum terms. The local thermal change of coordinate and its nonvanishing normalization preserve that span. Therefore the vector c used by the construction is an actual row functional, rather than an independently assigned residual direction.

Independent symbolic calculation confirmed the formula for \(\beta\), \(\psi'(E_*)=0\), the displayed value of \(\psi(E_*)\), and \(\psi''(E_*)\). The two sign cubics are positive for \(z\ge24\). Explicitly, on writing \(z=24+w\), they become

\[
\begin{aligned}
z^3-6z^2+9z-6&=w^3+66w^2+1449w+10578,\\
z^3-12z^2+45z-60&=w^3+60w^2+1197w+7932.
\end{aligned}
\]

The denominator \(z-3\) is positive there. Thus the stated thermal potential value is negative and its second energy derivative is positive.

For the vacuum asymptotic, \(\beta(z)=z^2/6+O(z)\). At the fixed vacuum shifts \(E=-a+j\), \(j=0,1,2\), the polynomial part of \(\psi\) has leading term \(z^3\), and the exponential is \(e^ze^{-\lambda j}\). Their signed sum consequently has leading coefficient \((1-e^{-\lambda})^2\), exactly as in equation (5). The gap pin has exponentially smaller contribution. Thus B is positive, \(B/u\) tends to infinity, and the integer choice of N gives \(B-Nu\in[u,2u)\).

The five spins are pure for large a, and \(E_*=a/2>b\) uses exactly \(\kappa<1/2\). There are at least five unit atoms in every listed spin when \(N\ge25\). Arbitrarily small perturbations can make their energies distinct while preserving all strict margins, so the nearby-state comparison with the stationary certificate is valid.

The metric W is positive definite even with redundant rows. Its two nonnegative quadratic terms can vanish simultaneously only for a vector parallel to r and orthogonal to c; \(c^Tr=d>0\) excludes such a nonzero vector. Direct multiplication gives \(Wr=c\), and the objective value is \(d/2\).

Holding W fixed, differentiating the actual residual twice gives exactly the source's Hessian: a nonnegative Gram term plus \(\psi''(E_*)\sum_i h_i^2\). This is positive for every nonzero displacement, including motions that separate coincident atoms. It proves a strict local minimum and strong convexity in a sufficiently small finite-dimensional neighborhood. Local gradient flow therefore converges to the collision state from sufficiently nearby states. The Gauss–Newton right-hand side vanishes, as do the ordinary Newton and Levenberg–Marquardt steps.

The prior finite-jet theorem supplies an exact root at the same a and b for sufficiently large real a. Including its finite cap is legitimate. That root may have a different atom count; the source does not claim fixed-count infeasibility. The row metric was chosen to produce the example and is not asserted to represent every natural metric.

## Insertion calculation

For a scalar unit insertion the exact objective difference is the adjoint column value plus half its squared W norm. At fixed a and fixed W, the negative cubic term is of order \(E^3e^{-\lambda E}\), while the quadratic column cost is of order \(E^6e^{-2\lambda E}\). The negative term therefore wins for all sufficiently large energies.

Substituting \(E=3\log(1/q)/\lambda\) gives

\[
-\frac{(2\lambda E)^3}{6}e^{-\lambda E}
=-36q^3\log^3(1/q).
\]

The remaining terms have the stated orders. Their first and second one-sided derivatives at the empty coordinate are zero; the derivatives exist, since each expression is a finite sum of powers of q times polynomials in \(\log(1/q)\). The source is thus a local minimum only among its existing coordinates. Unit insertion remains integer, preserves the exact gap, and is feasible at sufficiently large energy under strict cap slack.

The final general test has the correct constants. Its first condition bounds the lower terms of \(P_J\) by \(AE^d/2\), leaving \(P_J\le-AE^d/2\). The second condition bounds half the squared column by \(AE^de^{-\lambda E}/4\). Their sum is at most \(-AE^de^{-\lambda E}/4\), including the constant-polynomial case. The purity and gap inequalities are separately imposed in the text.

A fixed positive linear penalty in thermal mass dominates this descent as \(q\to0\) because \(\lambda/\sigma>1\). In the specific cubic example a positive quadratic penalty also dominates. These observations concern a changed objective; they do not invalidate the feasible descent for the hard-cap objective with slack.

## Scope

The review supports a stationary endpoint certificate, two concrete failures of derivative-based convergence reasoning, and a sufficient residual-dependent unit-insertion test. It does not show that every residual admits such an insertion, that the resulting corrections have summable thermal cost, or that richness persists along a successful global trajectory. The boundary and collision examples are actual vacuum-source states, but neither is derived by rounding an exact positive modular real seed. The all-accuracy and endpoint questions remain open.
