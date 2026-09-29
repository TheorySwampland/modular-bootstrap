# Independent finite-jet review

Date: 2026-09-29. Reviewed source: [Finite derivative barrier](../universal-obstruction/finite-jet-barrier.md), as read in full on this date. Reviewer worked independently through the formulas, rather than relying on the proof author's claim.

Verdict: the stated fixed-\(N\), fixed-\(0<\kappa<1\) theorem is supported by the argument. It produces exact integer, integer-spin, finite-jet feasible spectra for every sufficiently large real \(a\), with an exact prescribed gap. It does not produce a fully modular-invariant spectrum or a lower bound on \(\kappa_*\).

## Transform normalization

For \(u>0\) and real \(b\),

\[
\int_0^\infty x^{-1/2}e^{-ux}\cosh(b\sqrt x)\,dx
=2\int_0^\infty e^{-ur^2}\cosh(br)\,dr
=\sqrt{\frac{\pi}{u}}e^{b^2/(4u)}.
\]

Taking \(b=2\pi\sqrt{2a}\) and \(b=2\pi\sqrt{2(a-2)}\), and multiplying their difference by \(\sqrt2\), gives precisely

\[
\int_0^\infty e^{-ux}\rho_a(x)\,dx
=\sqrt{\frac{2\pi}{u}}e^{2\pi^2a/u}
(1-e^{-4\pi^2/u})=W_a(u).
\]

The density is positive for \(a>2\) and \(x>0\). At the origin its cancellation leaves \(O(\sqrt x)\), so it is integrable. At infinity the Gaussian Laplace factor dominates its exponential in \(\sqrt x\). There is no hidden distributional or signed measure term.

The reduced modular factor is also correct. With \(u=-2\pi i\tau\), \(v=2\pi i\bar\tau\), eta transformation gives

\[
F(4\pi^2/u,4\pi^2/v)
=\frac{\sqrt{uv}}{2\pi}F(u,v).
\]

Thus the source's \(\mathsf S\) is an involution and \(\mathsf S V_a=W_a(u)W_a(v)\).

## Moment limit

Writing the logarithm of the displayed moment generating function, the only term of order \(\sqrt a\) is

\[
\frac{2\pi^2a}{2\pi-t/\sqrt a}-\pi a
=\frac{t\sqrt a}{2}+\frac{t^2}{4\pi}
+O(a^{-1/2}),
\]

locally uniformly for complex \(t\) near zero. The first term cancels the centering factor. The logarithms of the square-root factor and of \(1-e^{-4\pi^2/u}\) change by \(O(a^{-1/2})\), since the latter is nonzero near \(u=2\pi\). Consequently the limiting logarithmic moment generating function is \(t^2/(4\pi)\), corresponding to variance \(1/(2\pi)\).

Local uniform analyticity provides convergence of every fixed moment by Cauchy's formula. This is stronger than weak convergence and is exactly what the subsequent finite moment system requires.

## Positive integer-spin cubature

The product quadrature with \(N+1\) nodes in each coordinate has a full-rank evaluation map on all total-degree-\(\le N\) polynomials. To check this, a polynomial vanishing on the product grid, evaluated at any fixed second-coordinate node, has \(N+1\) first-coordinate roots and degree at most \(N\); it therefore vanishes identically in the first coordinate. Each resulting coefficient polynomial has \(N+1\) second-coordinate roots and degree at most \(N\), so it too vanishes identically.

Spin rounding changes one original coordinate by at most \(1/2\), hence the rescaled node by \(O(a^{-1/2})\). The selected evaluation matrix remains invertible for all sufficiently large real \(a\). The gap atom changes the normalized target moments by

\[
O_{N,\kappa}\!\left(a^{N/2}e^{-2\pi(1+\kappa)a}\right),
\]

which tends to zero. The selected weights therefore approach their strictly positive quadrature limits. This establishes eventual positivity without any assumption that the family is continuous in \(a\).

## Integer multiplicity correction

The unrounded multiplicities satisfy

\[
d_i^*=M_a p_i(a)e^{2\pi E_i}
=\exp(4\pi a+O_N(\sqrt a)).
\]

Rounding changes each by at most \(1/2\). Because the number of nodes is fixed and their rescaled coordinates remain bounded, the error in every normalized moment is

\[
\epsilon_a=O_{N,\kappa}\!\left(e^{-4\pi a+O_N(\sqrt a)}\right).
\]

For the selected \(D\) energy shifts, the Jacobian column is explicitly

\[
\frac{d_i e^{-2\pi E_i}}{M_a}
\left[
-2\pi p(z_i(a))
+\frac{(\partial_\xi+\partial_\eta)p(z_i(a))}{2\sqrt a}
\right].
\]

Its limit is \(-2\pi w_i p(z_i^0)\), and the selected columns are independent. Multiplicity integrality causes no obstruction because the continuous energy shift changes the Boltzmann weight, with the weight derivative dominating the small displacement of the rescaled polynomial node.

Uniformity in the inverse-function step is justified as follows. The normalized coefficients \(d_i e^{-2\pi E_i}/M_a\) are uniformly bounded; the rescaled nodes remain in a compact set; \(p\) has fixed degree. On a fixed small ball in the shift variables, the Hessians are therefore uniformly bounded by a constant \(H\), while the inverse Jacobian norms are bounded by \(B\). Choose a fixed radius \(r>0\) with \(BH r<1/2\). Taylor's formula and a contraction argument solve the exact moment equation whenever \(B\epsilon_a<r/2\), with shift norm at most \(2B\epsilon_a\). No derivative with respect to \(a\), or compatibility of rounding choices at different \(a\), is used.

The shifts preserve \(J=x-y\) exactly and leave the rounded positive integers unchanged.

## Target property audit

| Property | Direct evidence |
| --- | --- |
| All sufficiently large real \(a\) | Every approximation is uniform as \(a\to+\infty\) over real \(a\); spin and multiplicity rounding only require uniform bounded error. |
| Positive integer multiplicity | Explicit rounding of exponentially large positive \(d_i^*\), followed by moving energies only. |
| Integer spin and exact \(T\) invariance | Spin is rounded to an integer once, then preserved by equal left/right shifts; equal left/right central charges remove the central phase. |
| Uncensored support | Bulk \(x_i,y_i=a/2+O_N(\sqrt a)>0\); the reserved atom has \(x_g=y_g=\kappa a/2>0\). |
| Exact gap | Bulk energy is \(a+O_N(\sqrt a)\), strictly larger than \(\kappa a\) because \(\kappa<1\); the reserved scalar at \(\kappa a\) is fixed and has multiplicity one. |
| No collision with the gap | Its distance from every bulk energy is \((1-\kappa)a+O_N(\sqrt a)\), larger than the exponentially small correction. |
| Complete degree-\(N\) jet | Affine rescaling preserves the total-degree-\(\le N\) polynomial space, and those moments are exactly the Laplace derivatives at \(u=v=2\pi\). |
| Physical \(\tau,\bar\tau\) jet | The complex linear transformation \(u=2\pi(\operatorname{Im}\tau-i\operatorname{Re}\tau)\), \(v=2\pi(\operatorname{Im}\tau+i\operatorname{Re}\tau)\) is invertible; analytic eta factors preserve zero jets. |
| Unique vacuum and convergence | The vacuum is inserted once; finitely many other strictly positive primary weights give local finiteness and convergence at all positive temperatures. |

Finally, matching the jet of \(Q\) to that of \(\mathsf S V_a\) makes \(R=Q-\mathsf S V_a\) vanish to order \(N+1\). Since \((2\pi,2\pi)\) is fixed by the analytic involution, \(\mathsf S R\) has the same vanishing order. Thus \(F-\mathsf S F=R-\mathsf S R\) has zero \(N\)-jet, with no loss of derivative order.

## Limitation

The proof has no bound uniform in \(N\); both the quadrature geometry and the required central charge depend on \(N\). It therefore cannot exchange the quantifiers to obtain full crossing at a fixed \(a\).

Indeed, full crossing fails directly. At \(u=v\downarrow0\), a finite primary sum is bounded and \(V_a(u,u)=O(u^2)\). Its modular transform contains \((2\pi/u)V_a(4\pi^2/u,4\pi^2/u)\), which grows exponentially. This verifies that the construction is an exact obstruction to fixed finite-jet exclusion, rather than an overlooked solution of the original problem.

The theorem also leaves nonlocal functionals, other modular fixed points, and derivative order increasing with \(a\) outside its scope. No conclusion about the actual existence interval or its endpoint follows from these finite spectra.
