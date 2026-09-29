# Independent analytic integerization review

This review checks the proposed rounding and analytic correction mechanisms against the [full target problem](../../input/problem.md) and the [local crossing criterion](../uniform-crossing-control/local-criterion.md). It distinguishes approximation of a prescribed primary transform from cancellation of its crossing residual. The latter permits a change by a signed modular contribution, so an obstruction to the former is not by itself an obstruction to target-spectrum existence.

## Barycenter rounding

The persisted [rounding note](rounding.md) was read in full. Its quantitative bounds and fixed-target closure result pass.

For a bounded unit-mass cell, the energy barycenter lies in the same pure cone and makes the first central moment vanish. Jensen's inequality shows that replacing the cell by its unit barycenter atom decreases the thermal sum at every positive temperature. Expanding the bounded-cell exponential gives equation (5) exactly, including its sign and absence of a linear term. Taylor's remainder and \(|E-m_C|\le h_C\) give

\[
|\delta H_C|
\le 2\pi^2|y|^2 e^{2\pi|y|h_C}
\sigma_C^2 e^{-2\pi(\operatorname{Re}y-|\operatorname{Im}x|)m_C}.
\]

Purity is used in the angular factor through \(|J_C|\le m_C\). The variance bound \(\sigma_C^2\le h^2/4\), the thermal cap, and the remainder cap then give the stated coefficient \(\pi^2Q^2h^2e^{2\pi Qh}/2\) in equation (7). The remainder transform is controlled by its actual thermal mass; a bound on its unweighted mass in each spin sector would not suffice.

The crossing estimate correctly applies the same primary error bound at both complex coordinate pairs. The vacuum cancels exactly in the residual difference, the factor \(B_D\) controls the two square roots, and the resulting Cauchy coefficient estimate is valid on the stated polydisc. Equations (12)–(14) are the direct Taylor coefficient formula and exact second-order cell remainder; polynomial factors are integrable at the expansion point when \(s<1\).

The strict convexity bound in equation (15) has the correct lower endpoint for the second derivative, namely its value at the cell's upper energy \(u_C\). All cell errors and the discarded positive remainder have the same sign on the thermal axis. The density bound \(\sigma_C^2\ge1/(12D^2)\) follows from the quantile gap inequality and is attained by a uniform interval. These statements prohibit exact second-moment matching by a single unit atom unless the cell variance is zero; they do not prohibit larger equal-weight quadratures at a prescribed finite order.

A terminal quantile issue was identified during review and corrected by the author. A finite spin sector with integer total mass and unbounded support need not admit a bounded last unit cell. The corrected construction retains only cells whose endpoints are finite and permits a final remainder of mass at most one. All displayed rounding estimates are conditional on the bounded decomposition and the actual remainder cap, so they remain valid. A finite total mass and a thermal cap alone do not imply a finite energy barycenter of an unbounded last cell.

## Fixed-target closure

For measures with \(P_\nu(s)\le M\), the local integer count bound and exponentially small tails at every temperature strictly above \(s\) give compactness of primary transforms on any compact physical set in \(y>s\). The proof preserves integrality and the cap by vague extraction and positive exhaustion. It does not claim convergence on the boundary \(y=s\).

The transform uniqueness argument also passes. Equality on an open physical rectangle extends in the angular variable to all real \(x\), Fourier integration isolates each integer spin, and analytic continuation extends the corresponding Laplace equality to all \(y>s\). Weighting a spin-sector difference at any \(u>s\) makes a finite signed measure. Under \(q=e^{-2\pi E}\), equality at \(u+n\), \(n\ge0\), annihilates every polynomial moment on a compact interval. Polynomial density then identifies the measures. The strictly positive weight at each finite energy allows recovery of the original measure.

Consequently a fixed noninteger primary measure has strictly positive uniform distance from the fixed-cap integer transform family on every compact patch with interior. The proof gives no effective value for that general distance. It also correctly implies that all mixed primary derivatives cannot converge to a fixed noninteger germ under a common cap.

For the fractional atom example, expanding multiplicities into unit atoms gives \(B=\sum x_i^p\le(\sum x_i)^p=A^p\). The lower error condition is therefore necessary. Its unique root is attained by the single atom specified in the note, so the claimed two-temperature lower bound is sharp. That optimizer lies strictly above \(b\); with an exact gap atom imposed, the separate sharp minimum \(1-w\) is correct.

The conclusion is properly limited to direct primary-transform approximation. An integer limit with the same crossing residual could have a different primary transform. No existence obstruction follows merely by replacing transform error with residual error in the closure statement.

## Analytic correction obstruction

The assembled [obstruction note](obstruction.md) was independently read and checked. Its unrestricted analytic-ball conclusions pass, including the extension to nonlinear selections for a fixed derivative operator and the separate common-extension argument permitting different candidates.

The log-coordinate gauge correctly makes \(S\) act by \((z,w)\mapsto(-z,-w)\), and its kernel is odd under that map. The thermal derivative bound follows from \(E\pm J\ge0\), the positive lower real parts of \(e^{\pm z},e^{\pm w}\), and the two gauge factors. Summing the bound with a strict thermal margin gives operator-norm convergence of finite-energy truncations. This proves compactness into the analytic supremum norm itself. Bounded shifts remain differentiable there: the additional exponential factor from the shift is uniformly bounded for a bounded displacement ball, including shifts temporarily outside the pure cone.

The weighted polynomial inequality is valid with its stated constant. Under the Joukowski parametrization, every frequency in the auxiliary exponential polynomial is at most the weighted degree \(L\). After multiplication by \(e^{-L\tau}\), the function is bounded on the right half-plane and bounded by the inner norm on its boundary. The half-plane maximum principle, or the supplied limiting three-lines argument, gives \(\|P\|_R\le e^L\|P\|_r\). Negative frequencies cause no problem because their exponent decreases into the right half-plane.

The lattice-square cover gives at least \(L^2/(2\alpha\beta)\) indices without parity restriction. Sending an even index to its neighbor on the less expensive axis gives at most two preimages of each odd index and establishes the stated odd-index count. Applying the weighted polynomial inequality to the kernel of an operator of rank below \(m\) proves the approximation-number lower bound, with the stated root-exponential dependence on \(m\).

The nonlinear-selection width argument is also sound. If an \((m-1)\)-dimensional subspace approximated the unit sphere of an \(m\)-dimensional normed subspace with error strictly below one, finite partition of unity would give a continuous approximation with that error. Odd symmetrization preserves the error. Borsuk–Ulam then forces a zero, contradicting the unit norm. The complex case follows by comparing underlying real dimensions. This proves the needed width fact in the ambient norm, not merely in the finite-dimensional subspace itself. The lower bound with tolerance \(\eta\) follows by projecting every corrected target to the one fixed finite-energy range. The argument correctly does not cover candidate-dependent approximation ranges.

The independent common-extension proof does cover changing candidates under a common cap and capacity bound. Its normalized odd Chebyshev polynomial has unit outer norm, while its norm on the slightly larger ellipse grows exponentially. Equality only on the smaller domain still forces equality on the larger domain by holomorphic uniqueness. The common extension bound on \(Lu\), or on the finite nonlinear change \(\Phi(u)\), then gives the asserted divergent displacement requirement. The finite-motion factor \(\exp(\pi U_{R^+}WB_0)\) correctly bounds the energy-shift exponential.

The counting qualifications are essential and correct. The cap alone gives an exponential upper bound on the number of atoms, which does not imply the \(o(H^2)\) or small-quadratic counting premise used for divergence of the counting lower bound. Coincident columns also need not contribute independent rank.

## Residual scope and flux

The normalized polynomial targets satisfy the local odd symmetry but need not come from admissible spectral residuals. In fact, a common thermal cap bounds actual residuals on the enlarged domain as well, by the vacuum norm plus the stated primary bound \(2G_{R^+}M_t e^{-2\pi(\sigma_{R^+}-t)b}\). The bad polynomial sequence eventually leaves that bounded set. Therefore the unrestricted analytic-ball obstruction does not rule out a correction adapted to actual rounding residuals.

The spinwise flux identity has the correct sign and lower boundary convention. If \(D_J(E)=\delta\nu_J([b,E])\), integration by parts gives the residual difference as \(-\int D_J(E)\partial_Eg_{E,J}\,dE\), with a possible atom at \(b\) included by \(D_J(b^-)=0\). This represents motion distributed continuously in energy, not a displacement vector supported at the candidate's actual atoms. A summable spin bound is necessary before summing the identities.

Two minor degeneracies were raised during review and their corrections were inspected in the persisted note. Quotient lower bounds involving \(WM_t\) require \(WM_t>0\); otherwise the derivative operator is zero and a nonzero target is impossible directly. Also, bounded cumulative discrepancy controls the improper Stieltjes integral and the derivative integral, but need not imply absolute integrability against the total variation of the signed error measure. Common thermal caps on the two positive spectra supply that stronger absolute integrability on a strict common thermal domain.

## Gap sensitivity and arithmetic

The [gap-sensitivity calculation](gap-sensitivity.md) and its [Arb script](gap_signal.py) were read in full. Differentiating the unit-atom crossing kernel gives

\[
r_b'(1)=(1-4\pi b)e^{-2\pi b},\qquad
\frac{\partial}{\partial b}r_b'(1)
=(8\pi^2b-6\pi)e^{-2\pi b}.
\]

The stated vacuum normalization is explicitly \(e^{2\pi a}\), so no normalization by a vacuum derivative is being implied. The special value \(b=1/(4\pi)\) has zero first-jet signal; the formulas remain correct, and the bulk obstruction applies only when its displayed strict inequality holds.

For two capped bulk measures differing only at \(E\ge H\), the weighted total variation is at most \(2M\). With \(\lambda=2\pi(1-s)>0\), the envelope \((1+4\pi E)e^{-\lambda E}\) is decreasing for \(E\ge1/\lambda\). This proves the stated tail bound and hence the conditional obstruction to compensating for one gap atom using only the far bulk. It is a statement about a prescribed support restriction on the change; allowing changes in the lower bulk is not excluded.

The arithmetic was independently replayed with

    uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/analytic-integerization/gap_signal.py

The 512-bit Arb comparisons reproduced [gap-signal.json](gap-signal.json) and certified, at \(a=30,b=6,s=1/2,H=134\),

\[
|r_b'(1)|\approx3.15534114400831\times10^{-15}
>
5.33777797301843\times10^{-16},
\]

where the right side bounds both capped bulk changes combined. The normalized pin signal is approximately \(4.32977262169632\times10^{-97}\). The script proves this conditional first-jet obstruction; it neither constructs a spectrum nor infers a gap from small residuals.

## Explicit band response

The [spectral-band construction](band-lift.md) was independently read in full. Its linear response, thermal cost, integer realization, and stated limitations pass. The gauge wording was corrected during review to specify the primary contribution to the reduced partition function; equation (3) does not include the vacuum.

For \(E_{mn}=E_0+m+n\) and \(J_{mn}=J_0+m-n\), one has

\[
E_{mn}+J_{mn}=E_0+J_0+2m,\qquad
E_{mn}-J_{mn}=E_0-J_0+2n.
\]

Differentiation with respect to energy at fixed spin contributes exactly \(-\pi(p+q)\). Factoring the central exponential \(e^{-2\pi E_{mn}}\) leaves \(\xi^m\eta^n\), so equation (6) has the correct factor \(B_0\) and coefficient normalization. All coefficients and displacements are real; complex off-axis residuals do not require complex energy motions.

The weighted displacement identity follows term by term from

\[
D_{mn}|u_{mn}|e^{-2\pi sE_{mn}}
=|v_{mn}|e^{2\pi(1-s)E_{mn}}
=r^{E_0}|v_{mn}|r^{m+n}.
\]

The ceiling choice in equation (8) gives positive integer multiplicity at every nonzero coefficient and a displacement of magnitude at most \(w\). The overhead is bounded by the geometric sum of one atom at every lattice point, exactly as in equation (9). The strict slack assumptions preserve both purity and the lower gap, and a separate frozen unit atom preserves the exact gap. Bounded energy displacements change the reservoir cap by at most \(e^{2\pi sw}\). Neither the original nor moved reservoir is required to converge below \(s\), which is consistent with the one-cap limiting criterion.

The centered-mode coefficient norm is exactly \((1+r)^{k+l}\) by the binomial theorem with absolute coefficients. For a sum of modes, the stated summability condition is sufficient by the triangle inequality; cancellations can make it non-necessary. A geometric coefficient bound with radius greater than \(1+r\) indeed supplies that summability. This is an explicit coefficient-class construction and does not assert that a small residual on a smaller patch has the required continuation.

For the finite nonzero weight-rounding polynomial \(W\), direct primary cancellation forces the quotient in equation (15). Fix a positive value of \(\eta\) for which \(W(\cdot,\eta)\) is not identically zero, and let its leading power near \(\xi=0\) be \(c\xi^k\). The quotient behaves as a nonzero multiple of \(\xi^k/\log\xi\). It cannot extend holomorphically through zero: if it did, its ratio to \(\xi^k\) tending to zero would force vanishing order at least \(k+1\), whereas its ratio to \(\xi^{k+1}\) is unbounded. Thus the raw lift cannot belong to the stated absolutely summable nonnegative-power class, regardless of its small amplitude.

The crossing-only equation is correctly equivalent to adding an \(S\)-invariant term before dividing by \(B_0\). The existence of such a term with the required coefficient norm and available integer reservoir is an additional construction requirement. The reservoir's own crossing contribution must also be accounted for; the note explicitly excludes adding it for free.

Finally, the exact nonlinear factor \(e^{-2\pi u}\xi^{u/2}\eta^{u/2}\) has the stated normalization. General real shifts introduce fractional powers, so preservation of the linear coefficient class does not follow. The note correctly makes no Newton or all-stage existence claim. Its contribution is an explicit response for a specified class together with a concrete reason ordinary raw weight rounding falls outside that class.

## Verdict

The reviewed rounding bounds, fixed-target closure, unrestricted analytic correction obstruction, flux identity with its stated convergence conditions, conditional gap calculation, and explicit band response are valid after the recorded minor corrections. They sharpen the remaining construction problem without resolving it: the missing step is a correction adapted to actual rounding residuals, using admissible discrete atoms at fixed \(a\), with one thermal cap and every required accuracy. None of these statements changes the current κ interval.
