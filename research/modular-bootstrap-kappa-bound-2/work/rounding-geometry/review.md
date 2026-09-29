# Independent rounding-geometry review

The analytic argument and finite numerical embedding in [README.md](README.md) pass. The asymptotic theorem is for even \(m\ge2\) and explicitly fixes the fractional discrepancy \(\delta>0\), for example \(\delta=1/2\), or permits only the stated subexponential decay. The result concerns the unique linear energy predictor on the specified square reserve. It is not a nonlinear nonexistence theorem, a statement about the fractional weights of a fixed exact modular source, or a bound on \(\kappa_*\).

## Exact kernel

Write \(A_i=\sqrt{t_i}e^{-\lambda Ht_i}\) and \(B_i=t_i^{-1/2}e^{-\lambda H/t_i}\). Then \(A_i/B_i=c_i\), and the genuine thermal kernel and its derivative at the grid energies satisfy

\[
k_{t_i}(E_j)=B_i(c_i r_i^j-q_i^j),\qquad
\partial_E k_{t_i}(E_j)=\frac{\lambda B_i}{t_i}(q_i^j-t_i^2c_i r_i^j).
\]

Dividing the physical linear correction equation by the nonzero factor \(\lambda B_i/t_i\) gives equation (6), including its minus sign. Both modular terms remain present. The same division gives equation (17) for a general signed discrepancy polynomial. Multiplication of columns by positive integer \(N_j\) does not affect invertibility.

These thermal observations are actual \(S\)-crossing equations. The exact inequalities \(4/3<t_i<3/2\) put both \(t_i\) and \(1/t_i\) above \(1/2\). If several spins share a displayed energy, thermal crossing determines their multiplicity-weighted average displacement; an average below the gap margin forces at least one individual displacement below that margin. Additional spin labels at the same energies do not change this conclusion. Additional energy locations can change it.

## Interpolation estimate

The reciprocal-logarithm representation (8) has the stated sign. The function \(1/\log z-1/(z-1)\) is regular at \(1\), and its jump across the negative axis gives the displayed convergent Stieltjes integral. Taking the divided difference of order \(m-1\) gives a positive contribution from both terms when \(m\) is even. Since every \(q_i>3/5\), the pole term alone gives the lower bound \(\Delta(5/2)^m\) in (9).

The monic Chebyshev polynomial and derivative bound are correctly normalized:

\[
P_m(q)=2^{1-m}80^{-m}T_m(80q-49),\qquad
|P_m'(q_i)|\ge m160^{-(m-1)}.
\]

Bounding the \(m-1\) numerator factors of each cardinal polynomial by \(5/8\), then summing over the \(m\) nodes, gives exactly the two bounds \(100^{m-1}\) and \(160^{m-1}\) in (10). The first controls the polynomial on all of \([0,1]\), so it also controls every reflected evaluation \(p(r_i)\).

The inequalities \(t_i-1/t_i>7/12\) and \(H=10m\) give the exponent \(35\pi m/3\) in (11). Hence the reflected operator has norm at most \(\alpha_m<1\). Writing

\[
p-p_0=(I-T)^{-1}\{Tp_0+\delta I_m(fc)\}
\]

proves (13). Applying the leading-coefficient bound in (10) to this polynomial proves (14). The coarse constants also suffice: its left side is at most \(\delta e^{-18m}<(\delta/2)e^{-17m}\), while \(\Delta>1/16\) proves the final comparison for every even \(m\ge2\). Thus the sign and constant in (15) are valid for the genuine thermal Jacobian.

## Source dependence

For a polynomial \(P\) of degree below \(m\), division by \(1-q\) and by \(q+u\) leaves the remainders \(P(1)\) and \(P(-u)\). The polynomial quotients have degree at most \(m-2\), so their divided differences vanish. This proves (18), including the plus sign for even \(m\). The integral is absolutely convergent: in the highest-degree case its integrand is \(O(1/[u(\log u)^2])\) at infinity, and it is integrable at zero.

Both \(P(q_i)\) and \(P(r_i)\) are bounded by \(D=\sum_j|d_j|\). Therefore the same reflected correction estimate holds with \(\delta\) replaced by \(D\), and the triangle inequality gives the necessary condition (19). Nonnegative even-index discrepancies make both terms in (18) nonnegative. General nonnegative discrepancies can have an alternating Stieltjes contribution, which is precisely the cancellation left to control. Satisfying this one necessary condition would not control the remaining polynomial coefficients.

## Asymptotic scope

For fixed \(\delta>0\), the exponential factor \((5/2)^m\) dominates every fixed Cardy-type bound at \(E_{m-1}<11m\), and also every uniform subexponential bound in energy. The argument from a single fixed positive seed uses its all-temperature estimates with one sufficiently small, fixed temperature. A single cap on a varying family does not supply those estimates.

The fixed-\(\delta\) qualification is essential to the word “eventually”: arbitrary choices \(\delta_m\to0\) can cancel the exponential growth. Choosing \(\delta=1/2\) is enough for the intended obstruction to a guarantee covering all rounding patterns. No assumption that an exact vacuum-crossing source realizes this chosen pattern has been proved or used.

A large negative linear predictor cannot certify the absence of an admissible nonlinear root. It rules out the proposed uniform admissible predictor on these square grids, even though its thermal transport cost may be small. An overcomplete reserve or correlated fractional weights can avoid this particular mechanism.

## Independent calculation

A separate in-memory Arb calculation at 1,536 bits directly solved the physical derivative matrix, before interpolation normalization, with \(N_j=1\) and \(\delta=1/2\), for \(m=2,4,8,16,32\). Every solution overlapped the independently assembled reflected-polynomial solution, satisfied (15), and obeyed the error bound (14). The last coefficients were approximately

| \(m\) | Last coefficient |
| ---: | ---: |
| 2 | \(-0.3749503247559644\) |
| 4 | \(-2.454749450287390\) |
| 8 | \(-108.7431964710218\) |
| 16 | \(-214327.1546252583\) |
| 32 | \(-832794300899.4213\) |

These finite calculations check the physical normalization and signs; the analytic argument above supplies the all-even-\(m\) statement. A separate reviewer independently checked the Chebyshev constants, reflected bounds, general-discrepancy estimate, and Stieltjes functional.

## Finite vacuum embedding

The final [verifier](embed.py), [support](embedding-support.csv), [background](embedding-background.csv), and [certificate](embedding-certificate.json) were checked separately. The background matrix is exactly the negative thermal crossing matrix multiplied by nonzero row and column scales. Its right-hand side includes the prescribed vacuum, the unit gap pin, and every real probe contribution with the correct sign. An invertible Arb solve and positive coefficient enclosures establish an exact positive real background satisfying all eight equations; residual intervals containing zero are supplementary checks.

An independent 1,536-bit calculation assembled and solved the unscaled physical background matrix and the unscaled physical energy Jacobian. All eight saved background-weight balls contained the independent solution, all weights were strictly positive, and every stored predictor, cap, and slack enclosure agreed. It reproduced

\[
E_7+h_7=-27.9709718704874750945686628534\ldots,
\qquad
\frac{P(1/2)}{M_{30,6,2}(0)}
=1.87717857484468577907477925210\ldots\times10^{-8}.
\]

The final saved verifier was also replayed at 1,536 bits in a system temporary directory using its documented dependency versions. The support bytes were identical, every saved background ball contained its replay, and all final source, support, and background hashes matched. The stored scalar and vector diagnostic enclosures contained the higher-precision replay.

All background energies satisfy \(6<E<80\); all probe energies are at least \(80\), all spins are zero, and the pin has unit multiplicity. Thus this positive real finite source has exact gap \(6\), purity, all-temperature convergence, and the displayed cap. After the one probe weight is floored from \(3/2\) to \(1\), the frozen real background cancels from the residual and derivative. The eight unit probe blocks alone give the unique, inadmissible linear predictor.

The background is real weighted and is held fixed. The observations are thermal only. Allowing the background to move adds correction directions, and nonlinear roots are not excluded. This one finite vacuum embedding does not realize the unfavorable source in exact vacuum fibers for all even \(m\); the README correctly distinguishes that question from its asymptotic interpolation theorem.
