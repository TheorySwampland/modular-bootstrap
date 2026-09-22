# Growing compact window review

Date: 2026-09-22. This review independently checks [growing-compact-window.md](growing-compact-window.md), the exact transform and closure premises in [inverse-rate.md](../output/inverse-rate.md), and the directed rational certificate embedded in the working note. The source was frozen after the two premise-notation corrections recorded below.

## Verdict

The result passes. For integer orders with \(n/a\to\theta>0\), the note correctly derives the positive interior amplitude, the source overlap rate, and exact all-spin polynomial tail-moment rates without importing fixed-order constants. Exact thermal closure then gives the stated upper bound for the compressed window energy. Energy Cauchy–Schwarz proves both the conditional residual-energy obstruction and the unconditional necessary relative cancellation rate under the base cap.

The exact arithmetic reproduces both benchmark gaps and

\[
0.248736120771<\theta_*<0.248736120772.
\]

The interpretation is appropriately limited. An unmatched moment need not retain the source exponent; it could cancel automatically. Above the certified critical order, the available energy upper bound becomes inconclusive. The result does not establish the actual cost of interpolation or a matching lower bound for the compressed window energy.

## Order and interior amplitude

The exact Poisson integral used in (6) has a unique interior saddle for every positive order slope and positive argument. For \((\theta,z)\) in compact positive ranges, its saddle stays away from the endpoints, its quadratic term stays nondegenerate, and Laplace expansion with Stirling's formula gives

\[
I_n(az)=\frac{e^{a\psi_{n/a}(z)}}
{\sqrt{2\pi a\sqrt{(n/a)^2+z^2}}}
\bigl(1+O(a^{-1})\bigr).
\]

Using \(n/a\) exactly avoids any assumption about the speed of convergence to \(\theta\). Differentiating the exact positive integral, together with the elementary Bessel recurrence, identifies \(I_{n+1}/I_n\) with its expectation of the integration variable. Its leading ratio is therefore \(z/(\sqrt{\theta^2+z^2}+\theta)\), uniformly on the same compact ranges. In particular, the neighboring normalization factors have a uniformly positive ratio to their corresponding \(I_n\).

For \(x\) in a compact subset of \((0,1)\), the P terms are exponentially smaller than the Q terms. The first normalized Q amplitude is

\[
\sqrt{\frac{D_1}{D_x}}\,
\frac{\ell}{(D_x+\theta)(1-r_1)}.
\]

The adjacent normalized Q term has limiting ratio

\[
\rho=\frac{D_1+\theta}{D_x+\theta}>1.
\]

Their subtraction thus leaves precisely the positive factor \(\rho-1\) in (5). Neither its sign nor its exponential size is inferred from a subtraction of comparable unsigned bounds. The stated derivatives of \(h_{\ell,\theta}\) follow directly from differentiating \(\psi_\theta\), and both signs are correct.

All order-uniform statements retain a compact positive range for \(n/a\). The limit \(\theta\downarrow0\) of the phase is valid, but the proportional-order prefactor theorem itself is not asserted at zero.

## Source and origin

At the benchmark, the leading vacuum phase is strictly increasing over \(0<y\le1/10\), since

\[
\sqrt{(\theta/\pi)^2+1-4y}+\theta/\pi
\ge\sqrt{1-4y}>\sqrt y.
\]

The same expression is greater than \(2\sqrt y\), so the signed-remainder phase is also strictly increasing there. Their endpoint exponents differ by exactly \(2\pi/\sqrt{10}\). This verifies the source maximum and the strict separation from the remainder in (9)–(13).

The origin estimate does not use an interior asymptotic at its endpoint. The positive series give \(P_n(x),Q_n(x)\le I_n(\lambda)\) on \([0,1]\), and the exact derivative identity

\[
(P_n-Q_{n+1})'(x)=\frac\lambda2(P_{n-1}-Q_{n+2})
\]

is correct. Neighboring Bessel ratios remain bounded on the allowed order ranges. Converting the derivative from x to E cancels \(\lambda/C=4\pi\), while exact normalization gives \(v(0)=0\). Combining the derivative and value bounds proves \(|v(E)|\le C\min(E,1)\) uniformly on the source interval.

The positive number \(G(0+)\) permits a fixed small macroscopic cutoff \(\delta\) with \(4\pi\sqrt\delta<G(0+)\). The region below that cutoff has a smaller exponential upper rate and remains integrable at the scalar origin under the inherited source numerator bound. Above it the window is uniformly positive. A scalar interval of fixed energy width immediately below \(\kappa a\) supplies the leading lower rate; the all-spin estimates supply the matching upper rate. Consequently the signed source has the claimed eventual sign and logarithm \(aS(n/a)+O(\log a)\). This conclusion retains the original denominator-one vacuum factorization and remainder assumptions.

## Tail and energy

The exact exterior transform has order \(q=n+1\) and amplitude

\[
u^{-q/2}J_q(\lambda\sqrt u),\qquad
A_q=(\lambda/2)^q/q!.
\]

Both uniform bounds in (17) have the correct normalization. The integral representation controls the normalized small-argument amplitude by \(A_q\); the integer-order Fourier representation gives \(|J_q|\le1\). No constant from a fixed-order large-argument expansion is used.

For \(E\ge R=C(1+T)\),

\[
u=E/C-1\ge T(E/R),\qquad T\ge A_q^{-2/q}.
\]

This gives the stated envelope \(A_q(E/R)^{-q/2}\). On each dyadic interval the cumulative all-spin estimate gives mass at most \(12\cdot2^jR\), while the polynomial weight contributes at most \(2^{jk}(1+2R)^k\). Summing yields exactly the denominator and constants in (18). Its denominator remains uniformly bounded away from zero for the growing orders, so the bracket contributes only a polynomial in a. This establishes the tail upper rate \(p\tau_\ell(\theta)\).

For the lower rate, the exact normalized Bessel series on \(E=C+h\), \(0\le h\le1\), is dominated termwise by one fixed exponential series. Its uniform limit is the stated positive exponential. Moreover,

\[
\frac{A_{n+2}/d_{n+1}}{A_{n+1}/d_n}
\longrightarrow\frac{\sqrt{\ell^2+\theta^2}+\theta}{2\theta}>1.
\]

Thus adjacent subtraction does not remove the boundary-strip exponent. The scalar strip \(C<E<C+1\) belongs to the actual shaped exterior and has only polynomially small reference mass. It proves sharpness for every fixed polynomial moment and for both powers \(p=1,2\), including the actual all-spin shaped integral.

Exact closure gives \((I+\mathcal R)(U+W)=0\). Symmetry and the absolutely convergent pairings imply

\[
\langle U,P_CU\rangle
=\langle W,(I+\mathcal R)W\rangle.
\]

The exterior kernel estimate applies because both exterior energies exceed \(C\to\infty\). Bounding its absolute quadratic contribution by \(D_0(\int E|W|\,d\mu)^2\) proves the energy limsup in (20). This is an upper bound, even though the tail-moment exponent is exact. No unjustified energy equality follows from the tail lower bound.

## Residual and critical order

Positivity of \(P_C\) gives the energy Cauchy–Schwarz inequality (21). A lower exponential bound on the residual moment, together with the upper exponent for the window energy, yields

\[
\liminf a^{-1}\log\sqrt{\mathcal Q_a}
\ge S(\theta)-\tau_\pi(\theta).
\]

The residual premise is essential. The note correctly does not derive it from omission of an interpolation equation. Conversely, the imposed base energy cap bounds the residual moment directly; division by the nonzero source moment gives (25) without the retained-source premise.

Cancellation of the common normalization phase gives exactly

\[
S(\theta)-\tau_\pi(\theta)
=\frac{4\pi}{\sqrt{10}}
+\mathcal D_\theta(\pi\sqrt{3/5}).
\]

The derivative of \(\mathcal D_\theta(z)\) is strictly negative as stated. Its limit at zero exceeds the benchmark base increment, and its limit at infinity is zero. Thus the equation defining \(\theta_*\) has exactly one root. Below it there is a necessary positive relative cancellation exponent under the base cap; at the root the leading exponents tie. Above it this particular certificate gives no conclusion about actual cost.

## Exact arithmetic and correction

The embedded rational program was extracted from the Markdown and executed unchanged with `uv run --no-project python`. All four printed intervals matched the table exactly, and its sign assertions passed:

| Order slope | Verified enclosure of the excess rate |
| --- | --- |
| \(23/100\) | \([0.032308286493884089,\ 0.032308286493884090]\) |
| \(6/25\) | \([0.014899930413097258,\ 0.014899930413097259]\) |
| \(248736120771/10^{12}\) | \([0.000000000000862864,\ 0.000000000000862865]\) |
| \(248736120772/10^{12}\) | \([-0.000000000000826706,\ -0.000000000000826705]\) |

The alternating arctangent truncations enclose both terms of Machin's identity. The integer-square-root construction encloses the exact positive radical. The logarithm series has a positive remainder bounded by the displayed geometric tail. Interval subtraction reverses the appropriate endpoints, and the final integer floor and ceiling implement outward decimal rounding, including negative values. Hence these are rational sign certificates, not floating-point checks.

Two premise-notation corrections were coordinated with the author before final approval: the cumulative measure bound now explicitly retains its inherited range \(R\ge2\), and integration over a spin-dependent shaped region explicitly means summing the row integrals with that region's indicator. The range correction does not change any proof step, since all applications have \(C,R\to\infty\).

A separate reviewer and its child independently checked the full exterior normalization, dyadic estimate, scalar-strip sharpness, energy identity, and Cauchy–Schwarz directions. The author's source and tail reviewers also reported agreement. No substantive gap remains in the final reviewed note.

## Addendum on the energy target

The subsequent extension to an arbitrary fixed root-energy cap \(\Lambda\) also passes. The same Cauchy–Schwarz argument gives

\[
\limsup_{a\to\infty}a^{-1}\log
\frac{|\mathcal M_{a,n}|}{|\langle V_{n,C},\nu_a\rangle|}
\le\Lambda-K(\theta).
\]

Thus the earlier \(\theta_*\approx0.248736\) comparison is specifically relative to the stricter base-energy target \(\Lambda_\beta\). It is not a necessary order range for every feasible repair.

At \(\gamma=1/4\), the available remote observation estimate has upper exponential rate \(\Lambda-4\pi\sqrt\gamma=\Lambda-2\pi\). Any proved cap \(\Lambda<2\pi\) is sufficient for that estimate to yield exponential remote decay. The endpoint \(2\pi\) is the threshold of this upper estimate; no argument here makes it a necessary cap for every possible repair.

The unique equation \(K(\theta_{\rm remote})=2\pi\) is equivalent to the stated equation (28). Strict monotonicity and the new directed signs establish

\[
0.025479311543<\theta_{\rm remote}<0.025479311544.
\]

The updated eight-case certificate was extracted and executed unchanged. All original intervals remain unchanged, and the added intervals are

| Order slope | Verified enclosure of \(K(\theta)-2\pi\) |
| --- | --- |
| \(25479311543/10^{12}\) | \([0.000000000001675147,\ 0.000000000001675148]\) |
| \(25479311544/10^{12}\) | \([-0.000000000002201381,\ -0.000000000002201380]\) |
| \(1/24\) | \([-0.058498823920605157,\ -0.058498823920605156]\) |
| \(1/16\) | \([-0.124732774597124388,\ -0.124732774597124387]\) |

A separately implemented rational calculation produced the same four intervals. The new power-of-two logarithm reduction preserves outward bounds: its residual argument lies in \([1,2]\), and the nonnegative integer multiple of the independently enclosed \(\log2\) is added with the same endpoint orientation. The positive tail bound after 64 terms suffices uniformly on this reduced range. The remote target interval also has the correct orientation under the reciprocal square root and positive multiplication by \(\pi\). The additional assertions \(K(1/24)<2\pi-1/20\) and \(K(1/16)<2\pi-1/10\) pass.

The actual physical matching theorem imposes the exact moments for \(32\le n\le32+\lfloor a/24\rfloor\), so its proportional-order range already extends beyond this particular comparison root for the remote estimate. There is room to choose a hypothetical cap strictly between \(K(1/24)\) and \(2\pi\). This removes the claim that the source-sized residual certificate alone requires matching to order \(0.248736a\) before that route could work.

No full energy cap follows from this comparison. An unmatched residual may be exponentially larger than the source, or may cancel automatically; other windows or combinations can impose stronger conditions. The new section explicitly retains these distinctions and does not promote a necessary lower certificate into a construction upper bound. The extension is approved with that scope.
