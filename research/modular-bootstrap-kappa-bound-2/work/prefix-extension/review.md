# Independent prefix-extension review

This review checks the [finite reserve frame](frame.md), [physical tail obstruction](obstruction.md), [observation schedule](schedule.md), and the executable frame certificate. It distinguishes a finite shell correction from an all-stage construction at fixed \(a\), and distinguishes agreement of two physical candidates from exact crossing with the prescribed vacuum.

## Reserve frame

The frame proof passes. Its row normalization follows directly from \(z=-1/w\), with \(w=x+iv\) inside the unit circle. The inverted contribution is the slower exponential in energy, and the normalized feature has the stated dominant Fourier term and exponentially suppressed direct term. The geometric constants bound both terms with the correct signs and rates.

The packet matrix factors as a positive diagonal matrix times a Vandermonde matrix. The coefficient vector of each Lagrange polynomial is a column of the inverse Vandermonde matrix; since its roots are positive, its coefficient absolute sum is exactly the displayed product ratio. The Frobenius bound then proves \(w_N=f_*/(\sqrt{N+1}K_N)\). The rate-spacing estimate and factorial bound give \(K_N\le C^N\) for fixed packet width. The stated sample-height choice supplies the required spacing. Enlarging the reserve window linearly with \(N\) is an explicit premise of this exponential conditioning bound.

The real angular normalization is correct without imposing parity. Opposite angular rows are complex conjugates for any real measure. The unitary discrete Fourier transform sends the dominant column for each integer spin to its corresponding real Fourier coordinate with factor \(\sqrt M\). The shared thermal row is counted once in the data norm but appears in every dual spin block, giving precisely \(M\|\xi\|^2\). This proves the \(\sqrt M\,w_N\) lower bound. The perturbation Frobenius estimate uses the same real norm and correctly counts the conjugate row pairs.

The reserve correction is an explicit finite right inverse of a specified matrix. Its Euclidean coefficient bound controls every signed packet-density change, so the lower density hypothesis proves positivity. A zero thermal-coordinate change preserves the cap exactly. The correction is supported above the protected prefix and cannot undo its integerization. Reserving half the density at one step does not by itself control infinitely many uses, as the note states.

The actual shell error is also correctly bounded. Its cumulative discrepancy can remain constant beyond the shell endpoint; integration over the full half-line accounts for this terminal fractional mass. The resulting bound has the stated \(e^{\beta\ell}\) factor after row normalization. Counting all possible shell spins yields \(2\lfloor H\rfloor+1\), and the Euclidean norm gives equation (23).

Under the uniform reserve and spacing hypotheses, the perturbation is negligible compared with the dominant frame, and the shell-to-reserve ratio is a polynomial factor times

\[
\exp\bigl((\nu\log C+\Lambda\lambda-c)\sqrt H\bigr).
\]

Thus the strict tradeoff in equation (26) is sufficient for all sufficiently large \(H\). This is a statement conditional on reserves over every selected spin sector, not a density theorem for modular spectra. The two-spin variant has least pairwise eigenvalue \(1-|\cos\theta_i|\); its additional uniform angle and rate assumptions correctly delimit its asymptotic use.

## Actual-vacuum rounding obstruction

The obstruction proof passes. For \(E\ge1\), the two positive thermal kernels decrease strictly, and their ratio \(r(E)=k_2(E)/k_3(E)\) decreases strictly to zero. Every positive tail above \(H\), including a spinful one, therefore has moment ratio below \(r(H)\). The displayed dual-norm separation bounds follow from this half-space restriction.

The constructed source has the actual vacuum right-hand sides at \(2i\) and \(3i\). For each fixed \(0<\kappa<6\), the target ratio is eventually smaller than \(r(\kappa a)\), giving a unique energy \(e(a)>\kappa a\) for every sufficiently large real \(a\). The asymptotics

\[
e(a)=6a+\frac3\pi\log\frac{3Q_3}{2Q_2}+o(1),\qquad
d(a)\sim\frac{27Q_3^3}{4Q_2^2}e^{10\pi a}
\]

are correct. Replacing the single atom by two nearby energies allows a strictly fractional upper weight for every such \(a\), avoiding an exceptional integrality case.

Both cumulative-rounding cases are valid. If the upper atom rounds to zero, the deficit is a positive combination with ratio above \(r(H)\). If it rounds to one, its individual deficit is negative, but the exact algebra in equation (24) shows that the full positive deficit ratio is even larger than \(r(e_-)\). Thus no positive tail above the cutoff can restore both observations, regardless of its cap.

The source fits the prescribed canonical cap, rather than a cap chosen after its construction: its \(s=1/4\) thermal sum is \(O_\kappa(e^{7\pi a})\), whereas the canonical \(t=4\) cap is asymptotic to \(4Q_4e^{8\pi a}\). This estimate is uniform over the allowed choice of the lower auxiliary energy. The source and rounded prefix retain the unit gap pin. Neither is asserted to be a full modular spectrum.

## Physical interior radius

The cutoff-dependent moment set lies in the stated right triangle. Its inradius formula and asymptotic coefficient \(M/(2\sqrt2)\) are correct; the asymptotic describes the upper bound, not the unknown exact inradius.

The sample-dependent slab estimate also passes. In the disk centered at \(17/8\) with radius \(1/2\), the reciprocal real part is at least \(8/21\). With \(s=1/4\), the damping margin is \(11/84\), and the square-root factors give the stated constant \(A\). Truncating the Taylor expansion at degree \(n-2\) and evaluating within one quarter of the disk radius gives the factor \((4/3)4^{-(n-1)}\).

A real vector annihilating those sampled monomials places the entire capped moment set in a thin slab. Its dual norms give the stated bounds for both cube and Euclidean ball radii, at any center. Distinct slow exponential rates, separated from every fast rate, prove that the physical feature functions are linearly independent. Thus the loss of interior radius is not caused by duplicate samples or a hidden lower-dimensional data space.

## Observation schedule

The necessary tail-cost bound follows directly from the slower of the two physical thermal damping rates. When a correction is a difference of two capped positive tails, its signed thermal norm is at most \(2M\), so the displayed residual-size restriction is necessary independently of the correction method.

The finite frame's sufficient new-residual budget has the correct factors. Row normalization gives \(\sqrt{M_{\rm ang}N/v_-}\,e^{\Lambda H}\varepsilon\); comparison with half of the proved frame reserve gives equation (6). An \(e^{-c_{\rm an}N}\) envelope with \(N=O(\sqrt H)\) cannot certify the required \(e^{-\Lambda H+O(\sqrt H)}\) scale. Two missing plus signs in the logarithmic inequality were identified during review and corrected. This compares sufficient estimates; it does not lower-bound every actual new residual.

The physical signed-spectrum family is valid. Its coefficient normalization gives total variation one, its polynomial roots annihilate the thermal coordinate and both exponential terms at every old observation, and its two Jordan parts give positive pure measures sharing the same unit gap pin and thermal value.

At the new observation \(3i\), both polynomial values have the stated negative sign. The lower bound \(|P_n(q_*)|\ge c_0d^n\), together with

\[
e^{-DA}=e^{-D}dc_0/6,
\]

ensures that the fast direct contribution is at most half the slow contribution. The lower bound \(c_b e^{-C_0n}\) follows after using \(L_n\le2\cdot4^n\). All constants are uniform over the old sample locations in their specified interval.

The resulting correction-cost lower bound is \((c_b/B)\exp(\pi H_n/6-C_0n)\), since the new point's thermal margin is \(1/3-1/4=1/12\). It diverges when \(H_n/n\to\infty\); for \(H_n=n^2\), the whole signed source lies below the frozen cutoff eventually. The note correctly states that the common old crossing values of the positive sources need not be zero, their non-pin weights are real rather than integer, and their difference is not asserted to arise from a specified rounding rule. This is an obstruction to a uniform lifting principle based on agreement, positivity, and a cap, not a counterexample to a carefully selected vacuum-feasible sequence.

The exponential-reserve discussion gives only conditional arithmetic possibilities. A thermal cost with exponent \(\theta-2\pi s<0\) is summable over integer cutoffs, and the stated restrictions on \(\nu\log C\) control reserve use and the direct-term perturbation. Equation (24) is a leading-order necessary comparison for the generic interpolation envelope; it is not an all-stage construction.

## Arithmetic replay

The [frame script](certify_frame.py) was inspected and independently rerun:

    uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/prefix-extension/certify_frame.py

The 1024-bit Arb replay reproduced [frame-certificate.json](frame-certificate.json). The \(11\times15\) real matrix uses the thermal row and ten independent real crossing coordinates; positive angular samples have the required \(\sqrt2\) real and imaginary weights. The Gram determinant is strictly positive. The maximum absolute row sum of its inverse bounds the inverse spectral norm because the exact Gram inverse is symmetric positive definite, yielding a certified singular-value lower bound near \(0.00429909390169243\).

The shell norm bound is approximately \(31424.8392607626\), and the resulting packet-density correction bound is approximately \(7309642.44544452\), strictly below half the reserved density \(20000000\). The code includes the actual direct terms and the full shell spin bound, rather than relying on their asymptotic approximations. It also computes the reserve's thermal mass near \(2.66228096864069\times10^{-61}\).

The certificate is conditional: a candidate must already have the prescribed positive density in spins \(-2,\ldots,2\) on the reserve interval. The calculation constructs neither a vacuum-feasible seed nor an infinite sequence of compatible reserves.

The final [branch summary](README.md) was also checked. Its concrete interval bounds round conservatively from the certificate, its gap and reserve assumptions match the finite-shell theorem, and it separates the \(O(H^{3/2})\) observation count under the frame's hypotheses from the unresolved control of newly introduced observations. Its description of the signed residual family preserves the real-weight and non-vacuum-feasible scope restrictions.

## Verdict

The finite reserve theorem, physical rounding obstruction, interior-radius estimates, observation-schedule obstruction, and conditional arithmetic certificate pass independent review. Their residuals and norms have the stated physical normalization and quantifiers. The missing step remains a compatible fixed-parameter sequence with controlled new-sample residuals and available reserves at every stage; the finite-shell certificate does not establish that premise or improve the κ interval.
