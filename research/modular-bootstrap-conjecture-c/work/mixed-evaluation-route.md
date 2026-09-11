# Mixed evaluation route

Date: 2026-09-11. Status: the exact two-generator criterion and the sublinear-degree extension were independently checked by a second agent. This note tests one escape from the unbounded-spin obstruction to derivatives at the two elliptic points. It establishes a barrier for the specified certificate family, not for Conjecture C.

## Result

Let \(r=\sqrt3/2\), and fix one height \(0<y<r\), independent of \(c\). Combine imaginary-axis evaluation crossing between \(iy\) and \(i/y\) with a finite collection of derivatives at \(\rho=-1/2+ir\), whose maximal order \(D(c)\) satisfies \(D(c)=o(c)\). Require the resulting functional to be nonnegative for every allowed primary dimension and integer spin above the proposed gap, and strictly positive on the vacuum.

This family cannot produce an asymptotic gap coefficient below

\[
\boxed{\gamma_y=\frac{1/y-y}{12(r-y)}\ge\frac13.}
\tag{1}
\]

The coefficients of the derivatives may depend arbitrarily on \(c\). The minimum in (1) is attained at \(y=1/\sqrt3\). Using only the first vertical derivative at \(\rho\) already achieves coefficient \(1/3\), with an order-one additive correction. Thus this mixed family controls the spin tail but cannot approach the desired coefficient \(1/12\), even when its derivative order grows sublinearly with \(c\).

## Exact setup

Set

\[
a=\frac{c-1}{12},\qquad E=\Delta-a,
\qquad \mathcal F(\tau)=\sqrt{\operatorname{Im}\tau}\,|\eta(\tau)|^2 Z(\tau,\bar\tau).
\]

The nonvacuum reduced block is

\[
K_{E,J}(x+it)=\sqrt t\,e^{-2\pi tE}e^{2\pi ixJ}.
\]

The reduced partition function is modular invariant. Consequently

\[
H_y[\mathcal F]:=\mathcal F(iy)-\mathcal F(i/y)=0,
\qquad D_\rho[\mathcal F]:=\partial_t\mathcal F(-1/2+it)|_{t=r}=0.
\tag{2}
\]

The second equality follows because the order-three stabilizer rotates the tangent plane nontrivially and hence annihilates the gradient of an invariant function. No parity assumption is used. On one primary,

\[
H(E)=\sqrt y\,e^{-2\pi yE}-y^{-1/2}e^{-2\pi E/y},
\qquad
D(E,J)=-2\pi(-1)^J\sqrt r\,(E-b)e^{-2\pi rE},
\quad b=\frac1{4\pi r}.
\tag{3}
\]

Write \(v_t=(1-e^{-2\pi t})^2\), \(s=e^{-2\pi r}\), and \(w=(1+s)^2\). The vacuum actions are

\[
H_{\rm vac}=\sqrt y\,e^{2\pi ay}v_y-y^{-1/2}e^{2\pi a/y}v_{1/y},
\tag{4}
\]

\[
D_{\rm vac}=\sqrt r\,e^{2\pi ar}w
\left(2\pi a+\frac1{2r}-\frac{4\pi s}{1+s}\right).
\tag{5}
\]

For sufficiently large \(c\), these have signs \(H_{\rm vac}<0<D_{\rm vac}\).

## Complete two-generator criterion

Consider \(L=A H_y+B D_\rho\). At fixed spin and \(E\to\infty\), the \(H\) term decays more slowly than the derivative term. Positivity therefore requires \(A\ge0\). If \(A=0\), the two spin parities force \(B=0\), precluding vacuum positivity. Normalize \(A=1\).

Let \(g\) be the proposed gap and \(E_g=g-a\). Define

\[
\kappa=2\pi(r-y),\qquad k=2\pi(1/y-y),
\qquad h=\frac{\log(1/y)}k.
\]

For \(E>\max(h,b)\), define the positive ratio

\[
R(E)=\frac{H(E)}{2\pi\sqrt r\,(E-b)e^{-2\pi rE}}
=\frac{\sqrt y}{2\pi\sqrt r}\,
\frac{e^{\kappa E}}{E-b}\left(1-y^{-1}e^{-kE}\right).
\tag{6}
\]

Once \(g>1\), both \(J=0\) and \(J=1\) are allowed at every \(\Delta\ge g\). Vacuum positivity demands

\[
B>B_{\rm vac}:=-\frac{H_{\rm vac}}{D_{\rm vac}}>0.
\tag{7}
\]

Even-spin positivity demands \(B\le R(E)\), while the odd-spin block is automatically positive. Furthermore,

\[
\frac{d}{dE}\log R(E)
=\kappa-\frac1{E-b}
+\frac{k y^{-1}e^{-kE}}{1-y^{-1}e^{-kE}}>0
\quad\text{if}\quad E>\max\left(h,b+\kappa^{-1}\right).
\tag{8}
\]

Thus, whenever \(E_g\) exceeds this fixed threshold, the exact criterion for a certificate is

\[
\boxed{B_{\rm vac}<R(E_g).}
\tag{9}
\]

Any \(B\) between the two sides makes the vacuum strictly positive and every primary block nonnegative for all \(\Delta\ge g\) and every integer \(|J|<\Delta\). This is a global positivity argument with no spin or dimension cutoff.

## Exponent and optimum

For fixed \(y\) and \(E_g\) proportional to \(c\),

\[
B_{\rm vac}\sim
\frac{y^{-1/2}v_{1/y}}{2\pi a\sqrt r\,w}
e^{2\pi a(1/y-r)},
\qquad
R(E_g)\sim\frac{\sqrt y}{2\pi\sqrt r\,E_g}
e^{2\pi(r-y)E_g}.
\tag{10}
\]

Their comparison gives the necessary leading condition

\[
(r-y)(g-a)\ge (1/y-r)a+o(c),
\]

which is exactly (1). Conversely, \(g/c>\gamma_y\) with fixed positive slack makes (9) hold exponentially strongly for all sufficiently large \(c\).

The coefficient can also be attained with an additive constant. Put

\[
q_y=\frac{1/y-r}{r-y},\qquad
g=(1+q_y)a+\sigma.
\]

For every fixed \(\sigma\),

\[
\frac{R(E_g)}{B_{\rm vac}}
\longrightarrow
\frac{y w}{q_y v_{1/y}}e^{\kappa\sigma}.
\tag{11}
\]

Choosing \(\sigma>\kappa^{-1}\log[q_yv_{1/y}/(yw)]\) gives an exact certificate for sufficiently large \(c\). At \(y=1/\sqrt3\), \(q_y=3\), so this yields \(g=(c-1)/3+\sigma\).

The exact identity

\[
\gamma_y=\frac13+
\frac{(\sqrt3y-1)^2}{12y(r-y)}
\tag{12}
\]

proves the optimum and its unique minimizer directly.

## Sublinear-degree extension

The same necessary coefficient applies when \(D_\rho\) is replaced by any finite linear combination of derivatives at \(\rho\), provided their maximal total order obeys \(D=D(c)=o(c)\). It is enough to prove the assertion for the larger class of primary actions

\[
L_{\Delta,J}=A H(E)+(-1)^J\sqrt r\,e^{-2\pi rE}P_c(E,J),
\tag{13}
\]

where \(P_c\) is any real polynomial with degree at most \(D\) in each variable and arbitrary \(c\)-dependent coefficients. Actual derivative actions are contained in this class. Only combinations annihilating modular invariants define certificates, but relaxing that restriction strengthens the barrier. Each functional uses finitely many derivatives, so the thermal convergence assumption justifies its termwise action at that \(c\); no uniform derivative interchange is needed.

As before, tail positivity gives \(A\ge0\). For fixed \(E\) such that \(\Delta=E+a\ge g\) and \(\Delta>D+1\), let

\[
h_A(E)=\frac{A H(E)}{\sqrt r\,e^{-2\pi rE}},
\qquad u_j=(-1)^jP_c(E,j),\quad 0\le j\le D+1.
\]

Each sampled integer spin is physical. Positivity gives \(u_j\ge-h_A(E)\), and the vanishing \((D+1)\)-st finite difference gives

\[
\sum_{j=0}^{D+1}\binom{D+1}{j}u_j=0.
\tag{14}
\]

Therefore

\[
|P_c(E,j)|\le (2^{D+1}-1)h_A(E)
\le (2^{D+1}-1)A\sqrt{y/r}\,e^{\kappa E}.
\tag{15}
\]

In particular, \(A=0\) would force \(P_c\) to vanish identically and cannot yield a certificate; hence \(A>0\). Interpolation in \(J\) from nodes \(0,\ldots,D\) to \(J=-1\) has coefficients \((-1)^j\binom{D+1}{j+1}\). Their absolute sum is \(2^{D+1}-1\). Thus (15) extends to \(J=-1\) with a further factor at most \(2^{D+1}\).

To exclude a feasible sequence with \(\liminf g/c<\gamma_y\), pass to a subsequence and choose a fixed \(\gamma\in(1/12,\gamma_y)\) such that \(g\le\widetilde g:=\gamma c\). All dimensions above \(\widetilde g\) must also have nonnegative functional action. Fix any \(\eta>0\). Since \(D=o(c)\), every sampled spin \(0,\ldots,D+1\) is physical at every \(\Delta\ge\widetilde g\) for sufficiently large \(c\). For \(D\ge1\), interpolate the polynomial in \(E\) from the equally spaced nodes

\[
E_k=\widetilde g-a+\frac{\eta c k}{D},\qquad 0\le k\le D.
\]

For each evaluation point \(E_*=-a,1-a,2-a\), choose the fixed constant \(M=\gamma+\eta+1\). For sufficiently large \(c\), all numerator distances \(|E_*-E_k|\) are at most \(Mc\). The Lagrange coefficient at node \(k\) therefore satisfies

\[
|\ell_k(E_*)|\le
\frac{(MD/\eta)^D}{k!(D-k)!},
\qquad
\sum_{k=0}^D|\ell_k(E_*)|
\le \frac{(MD/\eta)^D2^D}{D!}
\le\left(\frac{2eM}{\eta}\right)^D.
\]

The factorial cancels the potential \(D\log D\) loss. Combining this bound with the two spin factors gives the four virtual-vacuum estimates

\[
|P_c(-a,0)|,
\ |P_c(1-a,\pm1)|,
\ |P_c(2-a,0)|
\le 4A\sqrt{y/r}\left(\frac{8eM}{\eta}\right)^D
e^{\kappa(\widetilde g-a+\eta c)}.
\tag{16}
\]

For \(D=0\), the polynomial is constant and (16) holds directly. The vacuum is the signed block combination at \((\Delta,J)=(0,0),(1,1),(1,-1),(2,0)\), with coefficients \((1,-1,-1,1)\). At \(\rho\), its phases turn all four coefficients positive. Hence the derivative component acts on the vacuum as

\[
\sqrt r\,e^{2\pi ar}\left[
P_c(-a,0)+s\bigl(P_c(1-a,1)+P_c(1-a,-1)\bigr)
+s^2P_c(2-a,0)\right].
\tag{17}
\]

Combining (16) with the negative evaluation vacuum in (4), strict vacuum positivity requires

\[
2\pi a/y\le 2\pi ar+\kappa(\widetilde g-a+\eta c)
+D\log\!\left(\frac{8eM}{\eta}\right)+O_y(1).
\]

Hold \(\eta\) fixed and divide by \(c\). The interpolation cost vanishes because \(D/c\to0\), giving \(\gamma+\eta\ge\gamma_y\). Choosing \(0<\eta<\gamma_y-\gamma\) is a contradiction. Consequently every such certificate sequence obeys \(\liminf g/c\ge\gamma_y\). The surrogate threshold also covers proposed gaps at or below \(c/12\); no interpolation across negative \(E_g\) is needed.

This extension proves necessity only; the explicit sufficiency construction remains the two-generator family above.

## Scope and continuation

The height \(y\) is fixed and the maximal derivative order satisfies \(D(c)=o(c)\). The result does not cover moving evaluation heights, several independently weighted evaluation pairs, derivative orders of order \(c\) or larger, integral kernels, or adding a separate derivative component at \(i\). When \(D\) is proportional to \(c\), the explicit interpolation cost can compete with the vacuum exponent, so the present proof no longer imposes the same coefficient. This identifies a next regime to investigate without asserting that it succeeds.

The scale \(c/3\) is also the zero of the optimized absolute-tail exponent at elliptic height in [thermal control](thermal-control.md). Here it emerges from balancing the vacuum term at height \(1/y\) against the primary positivity cost at heights \(y\) and \(r\). This agreement identifies a limitation of the tested thermal domination mechanism; it supplies no exclusion near the conjectured \(c/12\) scale.
