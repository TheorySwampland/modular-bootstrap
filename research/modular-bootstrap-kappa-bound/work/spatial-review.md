# Independent spatial review

Date: 2026-09-22. Reviewed the complete current [spatial construction note](spatial-construction.md), including its adjacent-window extension, against the [sharp window theorem](../output/inverse-rate.md), its [independent review](inverse-review.md), the inherited [round-11 exterior estimate](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md), and the [round-13 critical comparison](../input/source/round-19/inputs/round13/analysis.md). A second independent review checked the adjacent-window and signed-moment arguments.

The exact shell criterion, source-energy transfer, remote-tail estimate, and full nonnegative-shell obstruction pass review under their listed canonical operator premises. The obstruction applies uniformly to profiles depending arbitrarily on a. It is restricted to compact seeds and the specified pointwise shell reserve; it gives neither a universal κ bound nor an obstruction to signed shell control.

One small correction is needed in the positive bump paragraph: unit ordinary mass alone does not bound the peak of an arbitrary density. Choosing the explicit numerator below proves the intended existence claim and all its stated rates.

## Source energy

All pairings here use the original weighted Hilbert spaces. The vacuum source numerator n belongs to that space: near scalar zero its factor O(E) compensates dE/E, while every nonzero-spin opening has integrable reference weight. Atomic markers cannot be inserted in these quadratic expressions and remain separate.

Put P=P_B and h=(P−I)n. Self-adjointness gives the exact identity

\[
\langle h,P^{-1}h\rangle
=\langle n,P^{-1}n\rangle+\langle n,Pn\rangle-2\|n\|^2.
\]

The vacuum bound retains its scalar-origin E factor, so the direct norm and the bounded-kernel operator norm bound the last two terms by \(\operatorname{poly}(a)e^{8\pi\sqrt\kappa a}\). The response energy has rate \(8\pi M(\kappa,\beta)\), and \(M(\kappa,\beta)>\sqrt\kappa\). Subtracting the smaller correction therefore preserves that rate, with no possible leading cancellation. This verifies equations (6)–(7) of the construction note for its vacuum-only source.

The block lift \(T\eta=(-P^{-1}K\eta,\eta)\) obeys \(P_CT\eta=(0,S\eta)\). Its energy cross term with \((w,0)\) vanishes exactly. Thus equation (5) gives the complete seed energy, rather than merely an upper bound on it. The enlarged inverse identity (16) also follows directly by block inversion. Clearing the shell exactly incurs the source rate at C and introduces no new cancellation mechanism.

## Remote estimate

Round 11 §5.2 estimates any Hilbert seed supported in the shaped domain. The argument first uses positivity on a local exterior observation interval and applies coarse coercivity only to the analytic approximation remainder. It does not require that the seed be one particular inverse response. Its application with cutoff C and seed σ is valid.

An explicit version of the polynomial suppressed in equation (9) is useful. Write \(Q=\langle\sigma,P_C\sigma\rangle\). For all sufficiently large a,

\[
\sup_{\Omega_C^c}\frac{|\mathcal R\sigma|}{H_a}
\le\frac{10^8C}{\epsilon_0}
(2C+2)^2(a+2C+1)^{10}
e^{-4\pi\sqrt{aC}}\sqrt Q.
\tag{1}
\]

On \(C<E\le2C\), use \(\mathcal S>2\sqrt C\) and bound the polynomial at 2C. On \(E\ge2C\), use \(\mathcal S\ge\sqrt{2E}\). The logarithmic derivative of the remaining expression is at most

\[
\frac{12}{E}-\pi\sqrt{\frac{2a}{E}},
\]

which is negative when \(4\pi\sqrt{aC}>24\). Thus the same value at 2C controls the entire remote tail, including all spins. The required condition holds eventually for fixed positive γ. Equations (10)–(11) consequently imply exponential decay of the relative remote error as stated.

## Exact shell criterion

The shell A satisfies \(B<E\le2C\). Its reference measure is finite, H is bounded and bounded away from zero at each fixed a, and the Schur operator is bounded, positive, and boundedly invertible. These are fixed-a facts; their constants need not be uniform in a for separation.

Consider the product of the real Hilbert-space box \(\{|r|\le\varepsilon H\}\) and the S-energy ball \(\{\langle\eta,S\eta\rangle\le R^2\}\). Both are weakly compact and convex. The bounded linear map

\[
(r,\eta)\longmapsto(r-S\eta,\langle\zeta,\eta\rangle)
\]

has weakly compact convex image. The support function in direction \((y,\xi)\) is exactly

\[
\varepsilon\int_AH|y|\,d\omega
+R\|S^{1/2}y-\xi S^{-1/2}\zeta\|.
\]

Separation of the target \((g,s-t)\) gives equation (15), with its displayed sign and absolute value. This proves sufficiency as well as necessity and leaves no closure relaxation. The argument concerns real seed and output numerators, as required by the physical construction.

The threshold-only formula (13) is also exact: H is positive, so \(\int H|S^{-1}\zeta|>0\) whenever \(S^{-1}\zeta\ne0\), and its sign extremizer belongs to the shell Hilbert space. If that vector vanishes, the threshold target must vanish. Neither this formula nor an L² surrogate supplies an energy bound for the pointwise problem.

## Bump correction

The statement that unit-mass normalization costs only a polynomial needs a specified density or an explicit polynomial supremum bound. For example, a unit ordinary density can be concentrated on an interval of width \(e^{-a^2}\), producing an \(e^{a^2}\) peak while leaving its overlap exponent unchanged. Equation (19) survives this possibility, but the pointwise conclusion (20) does not.

A sufficient explicit choice, in numerator coordinates, is

\[
\rho_{a,0}(E)=E\mathbf1_{[B+1,B+2]}(E),
\qquad \rho_{a,J}=0\quad(J\ne0).
\tag{2}
\]

Since \(d\omega_0=dE/E\), it has unit ordinary mass and supremum O(a). Its support lies in A for sufficiently large a. Uniform fixed-order window asymptotics on this fixed-width interval give equation (19); the polynomial supremum bound then proves equation (20). Thus the intended inexpensive one-moment bump exists. The correction does not affect the later obstruction, which rules out every nonnegative admissible profile independently of how that profile was chosen.

## Adjacent window

Let \(v_n=v_C^{(n)}\). The exact G formula in the sharp theorem, with \(x=e^{-2z}\), gives

\[
G_n(x)=4e^{z/2}\int_0^z
\sinh((n+1)t)\sinh(t/2)\,dt.
\]

Hence \(G_{n+1}/G_n\) is the weighted average of \(\sinh((n+2)t)/\sinh((n+1)t)\). That quotient is strictly increasing because \(s\coth(st)\) is strictly increasing in s for t>0. Increasing the upper integration limit strictly increases the average. This proves the ratio monotonicity in equation (21), without relying on a numerical comparison.

At the benchmark, the source phase

\[
\Phi(x)=\sqrt x+\sqrt{\gamma(\gamma-x)}
\]

is strictly increasing through κ. Every source region \(E/a\le\kappa-h\), for fixed h>0, has a strict exponential gap from its value at κ. The all-spin vacuum upper estimate and cumulative measure bound preserve that gap, while the scalar row supplies the matching lower rate. The leading vacuum numerator has a nonnegative sign; its signed remainder is exponentially smaller. Together with uniform window asymptotics on compact energy intervals, these facts prove the source ratio limit (22). No assumption on a hypothetical shell profile enters this concentration argument.

## Full-shell proposition

The following formulation makes uniformity and the quantitative lower bound explicit. Keep the benchmark parameters and fixed \(\varepsilon>0\). Let \(r_a\) be any measurable shell numerator satisfying \(|r_a|\le\varepsilon H_a\), and assume only that it is nonnegative where \(E<(\gamma-\delta)a\), with \(\delta=1/10000\). Its sign in the remaining strip is unrestricted. Whenever a Hilbert seed \(\sigma_a\) supported in \(\Omega_C\) has complete output \(n+r_a\) on that domain,

\[
\boxed{\liminf_{a\to\infty}\frac1a
\log\sqrt{\langle\sigma_a,P_C\sigma_a\rangle}
\ge4\pi M_\gamma.}
\tag{3}
\]

In particular this proves the construction note's full nonnegative-shell obstruction, allowing arbitrary dependence of the profile on a.

To prove it, put \(J_a=-\langle v_{32},\nu\rangle>0\), whose rate is \(4\pi(M_\gamma-\gamma)\), and define

\[
R_s=\frac{G_{33}(1-\kappa/\gamma)}{G_{32}(1-\kappa/\gamma)},
\qquad
R_b=\frac{G_{33}(1-\beta/\gamma)}{G_{32}(1-\beta/\gamma)}.
\]

The strict ratio monotonicity gives \(R_s<R_b\). Choose one fixed \(\Lambda\in(R_s,R_b)\), independent of a and r, and set \(W_a=v_{33}-\Lambda v_{32}\). Uniform fixed-order asymptotics on the lower shell give \(W_a\ge0\) there for all sufficiently large a. The source ratio limit gives

\[
\langle W_a,\nu\rangle
=(\Lambda-R_s+o(1))J_a\ge cJ_a.
\tag{4}
\]

The lower-shell contribution of any admissible \(r_a\) has the same nonnegative sign. It remains to bound the complete upper strip uniformly.

For \((\gamma-\delta)a\le E<C\), the positive power series

\[
x^{-(n+1)/2}I_{n+1}(\lambda\sqrt x)
=\sum_{k\ge0}
\frac{(\lambda/2)^{2k+n+1}x^k}{k!\,\Gamma(k+n+2)}
\]

is increasing on \(0\le x\le\delta/\gamma\), with a removable endpoint value at zero. The compact term has the same positive-series bound. Dividing by \(d_n(\lambda)\), where \(\lambda=4\pi C\), yields a polynomial times \(e^{-4\pi(\gamma-\sqrt{\gamma\delta})a}\), uniformly up to C. For \(C\le E\le2C\), the sharp theorem's Bessel bound gives the stronger polynomial times \(e^{-4\pi\gamma a}\). No asymptotic expansion is applied nonuniformly at \(E=C\).

The shaped domain gives \(H_a\le\operatorname{poly}(a)e^{4\pi\sqrt\gamma a}\), while its entire shell mass satisfies

\[
\omega(A)\le\frac{N(2C)}B\le\frac{12C^2}B=O(a).
\tag{5}
\]

This integrated estimate includes every spin opening and every high-spin row reaching energy 2C. Consequently the absolute strip pairing is bounded uniformly over all the allowed profiles by

\[
\operatorname{poly}(a)
e^{4\pi(\sqrt\gamma-\gamma+\sqrt{\gamma\delta})a}
=o(J_a).
\tag{6}
\]

The strict comparison is exact: \(\sqrt\gamma+\sqrt{\gamma\delta}=101/200\), whereas \(\sqrt{1/10}>63/200\) and \(\sqrt{3/80}>19/100\), so \(M_\gamma>101/200\). Combining (4)–(6) gives \(\langle W_a,\nu+r_a\,d\omega\rangle\ge cJ_a/2\).

The truncated vector \(\mathbf1_{\Omega_C}W_a\) has positive quadratic energy at most \(e^{-8\pi\gamma a+o(a)}\), by the two fixed-order window bounds and the triangle inequality in the positive energy norm. Since the complete output on \(\Omega_C\) is \(P_C\sigma_a=n+r_a\), energy Cauchy–Schwarz now proves (3). This argument does not first assume the base-energy cap and then derive a contradiction: it supplies the asserted lower rate for every profile in the class. The threshold value is irrelevant because these windows annihilate it.

## Signed requirement and reserve

Dividing the same window energy estimate by \(J_a\) gives the error exponent in equation (25). On a lower shell separated from C, \(v_{32}>0\), so equation (26) is an exact variation majorant. Its maximal action is

\[
\max_{\beta\le x\le\gamma-\delta}
\left(\sqrt x+\sqrt{\gamma(\gamma-x)}\right)
=\sqrt{\gamma(1+\gamma)}
\]

at the benchmark because \(\beta=\gamma/(1+\gamma)\). The all-spin estimate gives the upper rate; scalar intervals just above B give the lower rate. Thus both numerical exponents in (27) are correct. Their comparison alone supplies no signed-profile impossibility result, and the note correctly says so. Fixed-order asymptotics must not be used uniformly for an order growing with a.

Finally, H is the round-13 reserve for positivity on nonnegative polynomials used by signed-cell quadrature. It is not a pointwise lower bound on the leading vacuum numerator: that numerator vanishes at a nonzero-spin edge, while H does not. The exact lower bound retains \(E^2-J^2\), and the integrated polynomial inequality is what absorbs the error near an opening. Passing the shell criterion and remote estimate would still require the stated inherited discretization, source bounds, marker repair, and thermal convergence argument. The review establishes no new full spectrum construction.

The updated [verify-shell.py](verify-shell.py) was rerun successfully with all nine exact checks, including the upper-strip margin, variation maximizer, and comparison of the two signed-moment exponents. These arithmetic checks do not certify the adjacent-window obstruction or signed feasibility. The proof above supplies the required analytical uniformity, including an elementary exact strip margin, without depending on floating-point tests.
