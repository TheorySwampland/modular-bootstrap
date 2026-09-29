# Independent homogeneous-injection review

**Verdict: passed within the stated scope.** The full [injection test](injection-test.md) was read against the conventions in [the transition formula](transition.md) and [the reserve theorem](reserve.md). The exact target change, parity separation, positivity limitation, quantitative atomic-tail representative, positive finite-jet realization, and actual large-injection example are valid. A separate independent derivation also checked the quantitative estimates. No all-stage integerization or bound on \(\kappa_*\) follows.

## Fixed-prefix identity

The homogeneous atomic kernel has both zero full crossing output and zero thermal output. The latter uses its signed spin antisymmetry, absolute convergence, and a cutoff depending only on energy. It is stronger than homogeneity alone, which need not imply a vanishing cap.

At a shared integer prefix, changing the reference by \(\theta h\) changes the prefix discrepancy by \(-\theta h_{\le H}\). The vacuum-plus-primary reference residual and the reference cap are unchanged. Therefore the complete crossing-and-cap target changes by

\[
-\theta B_dh_{\le H}=\theta B_dh_{>H}.
\]

The sign in (7) is correct for the convention “seed plus prefix discrepancy minus correction.” The minimum-density representative depends linearly on this output. Since the old and new row spaces are nested in the same metric, projecting its difference onto the new orthogonal complement gives exactly (8). This reasoning compares the actual current prefixes; it does not require identical preceding correction histories.

If the kernel has no support through the current cutoff, its entire crossing-and-cap tail output is zero. Its minimum representative and its injection change are then zero, proving (9). This is consistent with a nonzero homogeneous tail measure: the representative matches finite outputs, not the measure itself. With different integer prefixes, the additional term in (20) is necessary and has no estimate here.

## Atomic evaluation and representation

For an atom at \((E,J)\), the choice

\[
L=\max(H,E-\varepsilon_0),\qquad
0<\varepsilon_0<1/12-\delta
\]

satisfies \(|J|+\delta<L<E\). Thus the full interval \((L,\infty)\) belongs to that spin's reserve domain and contains the evaluation point. The restriction of a physical degree-\(D\) feature belongs to the scalar exponential-polynomial space with the true cap. The previously proved Laguerre-cap estimate applies after translating its origin to \(L\); its constant

\[
K_D^2=2\lambda(D+1+s^{-1})
\]

is independent of \(E,J,L\). The reserve lower bound gives

\[
\|f\|_{L^2((L,\infty))}
\le A^{-1/2}e^{-\gamma\sqrt L/2}
\|f\|_{L^2(\rho,\Omega_H^\delta)}.
\]

Using \(L\ge E-\varepsilon_0\) proves (10), including the factor \(1/2\) multiplying \(\gamma\). The shift toward the atom, rather than using only the original cutoff, is essential: it supplies decay even for atoms of large spin near the purity edge.

Absolute summation now bounds the tail functional on the finite feature span by \(K_DT_{h,\gamma}(H)/\sqrt A\). If its Riesz feature is \(f_0\), the corresponding density is \(k=\rho f_0\), and

\[
\|k\|_\rho^2=\int\rho|f_0|^2.
\]

It has the prescribed output against every feature and is the unique minimum-norm density among all such representatives. Projection onto the new row complement contracts this norm, proving both inequalities in (12). No step places an atomic measure in the density Hilbert space or uses point evaluation on arbitrary \(L^2\) classes. Redundant observable rows cause no problem because the argument is on their feature span.

## Quantitative tail

For sufficiently large \(L\), the allowed choice \(t=(2\pi L)^{-1}\) gives

\[
|h|\{E\le L\}\le eP_{|h|}(t).
\]

The cited thermal estimate therefore implies (13), after enlarging constants on a bounded interval. This is a bound on the cumulative absolute coefficient mass, not merely the number of support points. The finite-orbit estimate gives polynomial absolute coefficient mass. A sharper optimization in \(t\) is unnecessary for the claimed conclusion.

Set \(N(E)=|h|\{E_\alpha\le E\}\) and \(w(E)=e^{-\gamma\sqrt{E-\varepsilon_0}/2}\). Stieltjes integration by parts on the strict tail gives

\[
\int_{(H,\infty)}w\,dN
=-w(H)N(H)+\int_H^\infty N(E)(-w'(E))\,dE.
\]

The boundary term at infinity vanishes because the cumulative coefficient growth is \(\exp(O_h(\log^2E))\). Discarding the nonpositive lower endpoint term gives an upper bound, including when \(H\) is an atom. With \(u=\sqrt{E-\varepsilon_0}\), the remaining integral has the factor \((\gamma/2)e^{-\gamma u/2}du\). Its cumulative-mass envelope is bounded by \(\exp(C_h\log^2(2+u))\), with polynomial factors absorbed into that exponent. The logarithmic derivative of the envelope is at most \(-\gamma/4\) for all sufficiently large \(u\). Hence the integral is bounded by a constant times its lower-end value, preserving the leading exponent \(-\gamma\sqrt H/2\) in (14).

Constants here may depend on the one fixed kernel and the fixed metric parameters \(A,\gamma,s,\varepsilon_0\). The note fixes these before its asymptotic statement. It supplies no bound uniform over changing kernels, amplitudes, or metrics. With those parameters fixed, \(D_n=O(H_n)\) and \(H_n\asymp n\), the factor \(\sqrt{D_n+1}\) and \(O_h(\log^2H_n)\) are dominated by any fixed positive fraction of \(\gamma\sqrt{H_n}\). This proves the summability in (15).

## Parity and positivity

When \(\rho_J=\rho_{-J}\), reflection is a unitary involution. The physical row space is reflection-invariant because each angular derivative has its stated parity and the thermal row is even. All orthogonal projections and cutoff restrictions therefore commute with reflection. The odd atomic tail vanishes against every even feature, so its minimum representative and promotion component are odd. Orthogonality of the two parity spaces proves (16) and (17). This conclusion would require modification for an asymmetric metric; the note explicitly imposes symmetry here.

The measure argument (18) also holds without a metric: reflection sends \(\nu+h\) to \(\nu-h\), and their average is \(\nu\). A nonzero odd real atomic kernel has both positive and negative atoms. A purely continuous positive measure assigns zero mass to each of those singletons, so it cannot absorb either sign of such a kernel. The matching atomic buffer in (19) is therefore substantive.

## Positive finite-jet realization

The previously reviewed finite-jet theorem supplies a regular integer point for the ten raw moments through degree three, including strict bulk margins and the protected scalar gap atom. The linked proof and its inherited-source audit justify persistence of the invertible ten-coordinate energy Jacobian at the exact rounded solution; the realization does not assume an unproved regular source.

Fixing \(a,A,\gamma\), the all-spin density above \(H_0\) has raw moments through degree three tending to zero as \(H_0\to\infty\). Purity leaves only \(O(E+1)\) spins at energy \(E\), so their additional factor is polynomial and is dominated by the thermal exponential. Choose \(H_0\) large first. The high-gap family then supplies one fixed kernel above it. Its absolute raw moments are finite, and choosing \(\theta>0\) sufficiently small places the sum of density and atomic-buffer moments inside the regular bulk map's inverse-function neighborhood.

The energy adjustment cancels the moments of the density plus \(\theta|h|\); it need not cancel the raw moments of \(h\). Full crossing of \(h\) is already zero, so both signs in (19) retain the third-order vacuum equations. The coefficients of \(|h|\pm h\) are nonnegative, the bulk margins persist, and neither tail changes the unit gap atom or the common integer prefix. Absolute thermal convergence gives finite caps; antisymmetry makes the two caps equal. Their difference is \(2\theta h\), so all unchecked full crossing residuals are identical as well.

These are two positive real finite-jet sources, not exact modular integer spectra. Their initial prefix lies below the kernel, so its injection change is zero at every finite depth there. The construction does not assert that later rounding histories share a prefix, or that the positive buffer is uniform over a changing family of kernels. All stated limitations are appropriate.

## Actual injection and completion obstruction

The extension (21)–(29) uses a different source family, without assuming an exactly modular reference. The finite integer source \(\mu_*\), its real parameter \(a\), and its regular degree-three moment map are fixed first. The normalized Cayley identity expresses the thermal residual as twice its odd Laguerre-moment series. Its coefficients of degrees one and three vanish. Some later odd coefficient must be nonzero: otherwise analyticity would give thermal crossing for a finite primary sum, contradicting the polar-vacuum exponential growth at large temperature and the finite inverted sum's polynomial growth. Thus \(q\ge5\) and \(m_*\ne0\) are fixed before \(H\) varies.

At each cutoff, the added all-spin density has degree-three raw moments bounded by a constant times \(H^4e^{-\lambda H+\gamma\sqrt H}\). The extra power of \(H\) compared with a scalar tail is the physical count of allowed integer spins. The fixed local inverse theorem gives bulk energy shifts of the same order. This preserves the integer multiplicities and spins, strict purity, and protected gap atom. For fixed \(q\), the direct added moments and the moved bulk give (26); the latter's error is absorbed because \(q+1\ge6>4\).

The endpoint-lift constants in (27) are valid. At degree three and \(s=1/3\), the four normalized Laguerre evaluations at the endpoint have squared sum \(8\lambda\). The normalized true-cap remainder has endpoint square \(2\sigma=2\lambda/3\). Their total is \(26\lambda/3<10\lambda\), so the stated unweighted norm bound \(\alpha\sqrt{10\lambda}\) is conservative. Weighted minimization divides that bound by \(\sqrt A e^{\gamma\sqrt H/2}\). The all-spin evaluation constant at degree three is \(\sqrt{14\lambda}\), giving precisely the relative bound \(\alpha\lambda\sqrt{140}/(Ae^{\gamma\sqrt H})\). This proves positivity of the actual first floor step throughout the tail, including newly populated spins.

The source sign in (24) is correct: the floored-minus-original atom is \(-\alpha\delta_H\), and its representative is subtracted. Its prescribed cap output cancels the discarded atom's cap exactly. The bulk cap converges to that of \(\mu_*\), and both added tail and atom caps vanish. Hence \(M=P_{\mu_*}(1/3)+1\) is an eventual common bound.

For \(E\ge1\), the Laguerre coefficient formula gives

\[
|L_q(2\lambda E)|
\le E^q\sum_{j=0}^q\binom qj(2\lambda)^j/j!
\le (1+2\lambda)^qE^q.
\]

The pure spin count is at most \(3E\). Under the stated lower threshold for \(H\),

\[
\frac{d}{dE}\log\!\left(E^{2q+1}e^{\gamma\sqrt E-2\lambda E}\right)
=\frac{2q+1}{E}+\frac{\gamma}{2\sqrt E}-2\lambda
\le-\lambda.
\]

Integrating this envelope gives exactly the factor \(3AC_q^2/\lambda\) in (28). Multiplying its square root by the first-lift norm gives \(\alpha C_q\sqrt{30}\,H^{q+1/2}e^{-\lambda H}\). Both this moment and the removed atom's moment vanish, proving convergence of the post-step residual to \(m_*\).

At the same cutoff and prefix, projection of the degree-\(q\) minimum representative onto the degree-three space is the old representative. Their difference is therefore the actual promotion term, and its \(q\)-moment is the post-step residual. The thermal row is even, so it tests only the even component of that promotion. Cauchy–Schwarz with (28) proves (25), including its constant and power \(H^{-q-1/2}\). No orthogonality of the thermal row to the old space is asserted or needed.

Finally, for any positive replacement tail with cap at most \(M\), the absolute moment-to-cap ratio is bounded by

\[
C_q E^q e^{-(\lambda-\sigma)E}.
\]

This **majorant** is decreasing when \(E\ge q/(\lambda-\sigma)\); monotonicity of the actual Laguerre absolute-value ratio is unnecessary. It proves (29). The vacuum-plus-frozen-bulk moment tends to the nonzero \(m_*\), while every allowed replacement tail supplies a vanishing moment. Thus, for sufficiently large \(H\), this prefix has no positive completion through order \(q\) with the common cap, at any spin support.

This is a family of separately retuned sources at one fixed \(a\), not one nested iteration. Selecting one sufficiently large cutoff does give one actual positive, third-order feasible source with an integer frozen prefix that cannot continue through the fixed order \(q\) under the cap. It therefore disproves a uniform continuation claim for arbitrary positive low-order seeds with Cardy reserves. It does not address a prefix already known to be extendable, an exactly modular seed, or a selected linear-depth construction. The note states these distinctions explicitly.
