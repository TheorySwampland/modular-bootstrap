# Angular crossing and the shrinking twist window

Date: 2026-09-29. This investigation uses the full angular modular equation, independently of the audited HMR thermal functional. It finds an exact positive spin test with a negative vacuum contribution, but also proves why that test has an unavoidable negative primary tail. The results do not improve the universal dimension-gap bound or exclude the boundary-inclusive pure spectrum class.

The substantive record is split between the [parity identity and filter proof](parity/REPORT.md) and the [quantitative window countermodel](window/PROOF.md). Each component identifies its independent review. The original BOSW primary source is archived with [provenance](source/manifest.json); its Appendix C explicitly leaves the moving-window error estimate unproved.

## Exact parity identity

Write \(A=(c-1)/24=a/2\), \(x=h-A\), \(y=\bar h-A\), \(J=x-y\in\mathbb Z\). Purity means \(x,y\ge0\). For inverse temperatures \(u,v>0\), define

\[
P(u,v)=\sum_\alpha d_\alpha e^{-ux_\alpha-vy_\alpha},\qquad
Q(u,v)=\sum_\alpha(-1)^{J_\alpha}d_\alpha e^{-ux_\alpha-vy_\alpha}.
\]

The reduced vacuum terms at angles zero and \(\pi\) are

\[
V_0(u,v)=e^{A(u+v)}(1-e^{-u})(1-e^{-v}),\qquad
V_\pi(u,v)=e^{A(u+v)}(1+e^{-u})(1+e^{-v}).
\]

Thermal \(S\) crossing gives a factor \(2\pi/\sqrt{uv}\) and inverse temperatures \((4\pi^2/u,4\pi^2/v)\). The cusp-\(1/2\) transformation \(\left(\begin{smallmatrix}1&-1\\2&-1\end{smallmatrix}\right)\) gives factor \(\pi/\sqrt{uv}\), temperatures \((\pi^2/u,\pi^2/v)\), and the same parity phase. Thus, with \(\rho=\pi^2\),

\[
\begin{aligned}
O(u,v)&:=\frac{P(u,v)-Q(u,v)}2=\sum_{J_\alpha\text{ odd}}d_\alpha e^{-ux_\alpha-vy_\alpha}\\
&=K_A(u,v)+\frac\pi{\sqrt{uv}}\left[P(4\rho/u,4\rho/v)-\frac12Q(\rho/u,\rho/v)\right],
\end{aligned}
\tag{1}
\]

where

\[
K_A=\frac\pi{\sqrt{uv}}\left[V_0(4\rho/u,4\rho/v)-\frac12V_\pi(\rho/u,\rho/v)\right]
+e^{A(u+v)}(e^{-u}+e^{-v}).
\tag{2}
\]

The last term is essential: the reduced complete vacuum has odd descendant contributions at spins \(\pm1\). The parity proof establishes \(K_A(u,v)>0\) for every \(u,v>0\) when \(A\ge1/2\). Consequently a nonnegative Laplace mixture of the unfiltered identity cannot obtain a contradiction from a negative vacuum kernel. This is a restriction on that sign mechanism, not on every angular functional.

## Positive filter and negative vacuum

Integer spin provides a simple escape from the preceding vacuum-sign obstruction. On odd integers, \(J^2-1\ge0\). Let \(D=\partial_u-\partial_v\). Applying \(D^2-1\) to (1) gives the positive physical sum

\[
\sum_{J_\alpha\text{ odd}}(J_\alpha^2-1)d_\alpha e^{-ux_\alpha-vy_\alpha}\ge0.
\tag{3}
\]

The two original-vacuum terms in (2) are annihilated exactly. For fixed \(A>0\), put \(C=\pi^2A\) and evaluate the partial derivatives before restricting to \(v=e^{\lambda/u}\). If \(\lambda>3C\), then

\[
(D^2-1)K_A(u,e^{\lambda/u})
\sim-\pi C^2u^{-9/2}e^{(C-\lambda/2)/u}<0
\qquad(u\downarrow0).
\tag{4}
\]

This is an exact integrated spin test with a controlled negative vacuum asymptotic. It uses no fixed-spin inverse Laplace transformation. The dual primary contribution in (1), however, cannot be discarded.

To make that obligation explicit, define

\[
\ell_1^{(r)}=-\frac1{2u}+\frac1{2v}+\frac{rx}{u^2}-\frac{ry}{v^2},\qquad
\ell_2^{(r)}=\frac1{2u^2}+\frac1{2v^2}-\frac{2rx}{u^3}-\frac{2ry}{v^3},
\]

\[
H_r=(\ell_1^{(r)})^2+\ell_2^{(r)}-1.
\]

The exact filtered remainder is

\[
\mathcal R=\frac\pi{\sqrt{uv}}\sum_\alpha d_\alpha
\left[e^{-4\rho(x_\alpha/u+y_\alpha/v)}H_{4\rho}(x_\alpha,y_\alpha)
-\frac{(-1)^{J_\alpha}}2e^{-\rho(x_\alpha/u+y_\alpha/v)}H_\rho(x_\alpha,y_\alpha)\right].
\tag{5}
\]

For a contradiction, one would need the **upper** bound \(\mathcal R<-(D^2-1)K_A\). Positivity of the primary spectrum gives no such sign for these transformed derivative kernels. An absolute remainder estimate smaller than the magnitude in (4) would suffice but is stronger than necessary.

## Primary tail obstruction

Move (5) to the left of (3). This defines the exact crossing functional's primary kernel. Fix \(u,v\) with \(v>\pi\), choose any fixed \(x=\epsilon\ge0\), and let \(y=\epsilon+N\) with \(N\) an odd positive integer tending to infinity. Then

\[
H_\rho(\epsilon,\epsilon+N)=\frac{\rho^2N^2}{v^4}+O(N)>0.
\]

The odd cusp term moved to the left has negative coefficient and decay \(e^{-\rho N/v}\). This dominates the original term with decay \(e^{-vN}\) and the ordinary \(S\)-cusp term with decay \(e^{-4\rho N/v}\), because \(\rho/v<v\). Therefore the primary kernel is strictly negative for every sufficiently large odd \(N\).

These rejected test points satisfy the entire pure support condition, may lie strictly inside it by choosing \(\epsilon>0\), and eventually exceed any proposed finite dimension gap. Thus the filtered identity is not a globally nonnegative bootstrap certificate. Its failure is an actual tail-sign obstruction, beyond the absence of a known error estimate.

The same reasoning applies to every nonzero real polynomial \(p(J)\) that is nonnegative on all odd integers. Its degree is even with positive leading coefficient, unless it is a positive constant. Apply \(p(-D)\) to (1). The leading power of \(N\) in the transformed cusp kernel is positive, so the slow odd cusp still makes the primary crossing kernel negative. Killing more vacuum spins by a higher polynomial does not repair this tail.

There is also a useful finite-mixture restriction. Consider positive coefficients multiplying finitely many such polynomial-filtered identities, all with \(u_iv_i>\pi^2\). Let \(B=\max_i\{u_i,v_i\}\). In an orientation where this maximum is attained, all direct decay rates are strictly larger than \(\pi^2/B\), while the slow odd cusp at the maximum has precisely that rate. The leading polynomial coefficients of those slow negative terms are all positive and cannot cancel. All ordinary \(S\)-cusp rates are at least \(4\pi^2/B\). Hence the mixture also has a negative odd-spin tail. A positive finite mixture that succeeds must include a temperature pair with \(u_iv_i\le\pi^2\), or use a genuinely different kernel or signed combination. This necessary condition is a statement about this explicit family, not a universal spectral no-go.

## What the self-dual cap cannot supply

The [window construction](window/PROOF.md) gives two positive integer pure spectra with the same exact prescribed low gap, an arbitrarily small difference in self-dual thermal and derivative budgets, and identical broad-window logarithmic Cardy growth. They are deliberately not asserted to obey modular crossing.

At each sufficiently large odd spin, move an integer packet between \(y=w_J/2\) and \(y=2w_J\), where

\[
w_J=\frac{e^{-2\pi\sqrt{AJ}}}{8\pi^2}.
\]

Choosing packet size approximately \(e^{\gamma\pi\sqrt{AJ}}\) for \(1<\gamma<2\) changes the shrinking-window count by much more than \(e^{\pi\sqrt{AJ}}\), the BOSW negative integrated scale. Yet every fixed-temperature Laplace difference tends to zero exponentially, as do all fixed-temperature derivatives. The self-dual cap penalizes large dimension rather than separation from the twist boundary, so it permits this rearrangement at arbitrarily small cost.

This proves that integer local finiteness, a self-dual cap, broad Cardy logarithmic counts, and fixed finite derivative information cannot close the double-limit argument by themselves. A successful angular argument must extract new uniform information from the exact modular equation at the moving temperature scale, or construct a functional whose complete primary kernel has the required sign. Equations (3)–(5) give an explicit starting point; the tail theorem rules out merely increasing the polynomial degree at the same temperatures.

The [moving-temperature extension](window/moving-temperature.md) tests precisely the path in (4). Replace the inner packet position by \(y_J=e^{-J}\), retain the outer position \(2w_J\), and choose \(\gamma=3/2\). With \(\sigma=9\pi^2A/16\), the inside model's positive filtered sum satisfies

\[
O_{2,\mathrm{inside}}(u,e^{\lambda/u})\ge(\sigma^2+o(1))u^{-4}e^{\sigma/u}.
\]

For \(\lambda>3\pi^2A\), the outside model's corresponding sum tends to zero. Both can retain the same prescribed gap and first self-dual derivative budget, obey the same cap, and have differences tending to zero at every fixed twist temperature. This pair is not modular; it demonstrates quantitatively that those necessary conditions alone do not determine the moving positive test required by the angular identity.
