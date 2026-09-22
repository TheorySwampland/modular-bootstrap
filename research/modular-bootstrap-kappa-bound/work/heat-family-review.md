# Heat-family limit review

Date: 2026-09-22. Independent review of the complete frozen [heat-family-limit.md](../output/heat-family-limit.md), including every proof leg and its scope. The underlying growing-order phase and contour formula have their separate [review](growing-heat-review.md).

## Verdict

The theorem passes: the particular analytic contour-rate formula satisfies

\[
R_{u,\eta}(\kappa,\beta)<0
\]

for every fixed \(0<\kappa\le1/4\), \(\kappa<\beta<1\), \(0<u<1\), and \(\eta\ge0\). The three proof cases cover the full stated parameter set. No numerical optimization or asymptotic extrapolation is needed.

This is a limitation of the proved contour envelope, not an upper bound on the actual heat witness's dual ratio or a theorem about the attainable spectral gap. Pointwise strictness implies that the supremum of this formula over its parameters is at most zero; it does not supply a uniform negative margin or justify parameters varying with \(a\) inside previously fixed-parameter asymptotics.

## Source and moderate parameter

The saddle equation has one positive solution throughout \(0\le x\le\beta\), because its derivative is at least \(\beta+(\beta-x)/z^2>0\). The real phase diverges at both positive endpoints. Its derivative with respect to \(x\) is \(-F_u(z_x)\), and increasing \(x\) decreases \(z_x\), so \(F_u(z_x)\) increases. These facts justify integration of the derivative through the boundary \(x=\beta\), as used in both of the first two cases.

For \(u\ge1/5\), increasing \(\eta\) decreases \(F_u(z_\beta)\), reducing the comparison to \(\eta=0\). At zero order, increasing \(u\) raises the saddle, which remains below one; both contributions to the derivative of \(F_u(z_\beta(u))\) are then negative. The exact rational test is

\[
F_{1/5}(11/17)=4/3,
\qquad
\frac{g_\beta(11/17)}\beta
=\frac{187}{216}-\frac{168}{187}
=-\frac{1319}{40392}<0.
\]

It therefore gives the strict uniform bound \(F_u(z_\beta)<4/3\). The resulting source-to-boundary gap is positive because \(\sqrt\beta+\sqrt x<3/2\) for \(x\le\kappa\le1/4\). Its derivative in \(x\) is \(-1/\sqrt x+4/3<0\), so replacing \(x\) by \(\kappa\) gives precisely (13).

The inequality \(D_{u,\eta}(\beta)\ge S_\eta(\beta)\) has the required direction: each contour supremum includes its real point before the infimum is taken.

## Large order parameter

At \(z=\sqrt\beta\), direct substitution gives \(g_\beta(z)\le\beta^{3/2}\). Thus \(\eta\ge\beta^{3/2}\) forces \(z_\beta\ge\sqrt\beta\). If that saddle is at most one, use \(F_u(z)\le1/z\); if it is at least one, use \(F_u(z)\le1\). In either case \(F_u(z_\beta)\le1/\sqrt\beta\).

Integrating yields exactly

\[
A_\eta(\beta)-A_\eta(x)
\ge\frac{(\sqrt\beta-\sqrt x)^2}{\sqrt\beta}.
\]

This verifies (14), including its strict sign. As stated in the note, this leg holds for all \(0<\kappa<\beta<1\), without the restriction \(\kappa\le1/4\).

## Circle and weak parameter

The circle argument tests every contour separately. For \(\sigma\le\rho\), its intersection with \(|z|=\rho\) has the displayed phase \(L(\sigma)\), and

\[
L'(\sigma)\ge\beta(1+\rho^{-2})-xd/\rho^2
\ge\beta/\rho^2>0.
\]

For \(\sigma\ge\rho\ge z_0\), the real phase increases. Therefore the supremum on every vertical line is at least the same limiting value \(L(0)\). Taking their infimum proves (16); no invalid exchange of minimax operations occurs.

For the remaining region \(u\le1/5\), \(\eta\le\beta^{3/2}\), the selected radius satisfies \(\rho\ge\sqrt{24}>z_0\) and \(\rho^2=xd/\beta\). The rational loss is at most \(\beta u\). Since \(\rho>1\), replacing \(\eta\log\rho\) by

\[
\beta^{3/2}\left(\log(1/u)-\tfrac12\log\beta\right)
\]

preserves the lower-bound direction. The subtracted expression increases in \(\beta\), and the resulting lower bound decreases in \(u\). Both derivatives in the note are correct. Their boundary value is \(14/5-\log5\).

Finally,

\[
1+\frac95+\frac{(9/5)^2}{2}
+\frac{(9/5)^3}{6}+\frac{(9/5)^4}{24}>5
\]

proves \(e^{9/5}>5\), hence \(14/5-\log5>1\), using only positive series terms. Subtracting the source excess bound \(2\sqrt\kappa\le1\) gives exactly (21). This covers the entire region left by the first two cases, including their boundaries and \(\eta=0\).

## Scope and independent check

If the true exterior exponent is smaller than the contour majorant, the actual witness ratio can exceed the rate bounded in this theorem. In particular, \(R_{\rm contour}<0\) cannot be used to deduce \(R_{\rm actual}<0\). The note expressly preserves this distinction. It also makes no claim of repair existence, κ feasibility, or optimality of the inherited construction endpoint.

The `ring_single` reviewer, with an independent child, checked the first two legs and the scope. The separate `heat_contour_review` reviewer checked the circle comparison, weak-parameter optimization, and exact logarithm bound. This review read and checked the complete frozen proof directly. All reviewers found no substantive gap. No reviewed source file was edited, and no commit was made by the reviewer.
