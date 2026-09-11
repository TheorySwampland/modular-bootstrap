# Chiral boundary in the integer hierarchy

Date: 11 September 2026. Status: the closed modular example, finite-constraint rank argument, finite-spectrum correction, and diagonal limit passed independent review. This is a fixed-central-charge nonclosure result, not a counterexample to Conjecture C and not a proof of infeasibility of the original strict class.

## Precise result

Fix \(c=2\), \(g=1/2\), and any \(0<y<r=\sqrt3/2\). For every finite total derivative order \(N\), there exists a finite character sum with:

* the prescribed unique vacuum;
* positive integer multiplicities, integer spins, and strictly positive nonvacuum \(h,\bar h\);
* dimension gap exactly \(1/2\);
* all exact elliptic constraints through order \(N\), including the nonsymmetric constraints;
* exact thermal evaluation crossing between \(iy\) and \(i/y\).

These finite spectra can be chosen as a sequence converging at every positive temperature to a fully modular discrete integer spectrum in the closed nondegenerate-character cone \(h,\bar h\ge0\). The limit has chiral boundary atoms. The sequence has a uniform thermal moment at the stipulated height \(y<r\), and in fact its Laplace transforms converge at every positive height.

Thus a high gap and the recovery of full modularity do not automatically remove the boundary defect in a compactness proof. This construction does not show that no different strictly nonchiral spectrum with the same gap exists.

## Closed modular example

Write \(q=e^{2\pi i\tau}\), \(\bar q=e^{-2\pi i\bar\tau}\), and define

\[
\Theta(\tau,\bar\tau)=
\sum_{m,n\in\mathbb Z^2}
q^{|m+n|^2/4}\bar q^{|m-n|^2/4},
\qquad
Z_* =\frac{\Theta}{|\eta|^4}.
\tag{1}
\]

This is the product of two self-dual compact bosons, with \(c_L=c_R=2\). The Narain convention and the self-dual radius \(R=\sqrt2\) are given in [Afkhami-Jeddi–Cohn–Hartman–Tajdini, *Free partition functions and an averaged holographic duality*, arXiv:2006.04839v2, §2.3](https://arxiv.org/html/2006.04839v2#S2.SS3), revised 3 February 2021. The decomposition used below is into the unit's Virasoro kernels, rather than a current-algebra gap.

Here modular invariance can also be checked directly. For one boson, the theta sum is

\[
\Theta_1(x+it)=\sum_{m,n\in\mathbb Z}
e^{-\pi t(m^2+n^2)+2\pi ixmn}.
\]

Poisson summation with the matrix

\[
A(\tau)=\begin{pmatrix}t&-ix\\-ix&t\end{pmatrix},
\qquad \det A=|\tau|^2,
\qquad A(-1/\tau)=A(\tau)^{-1}
\]

gives \(\Theta_1(-1/\tau)=|\tau|\Theta_1(\tau)\). Therefore \(\Theta=\Theta_1^2\) transforms by \(|\tau|^2\), cancelling the transformation of \(|\eta|^4\). Translation invariance follows from \(J=m\cdot n\in\mathbb Z\). All Gaussian and oscillator sums converge at every positive temperature.

At \(c=2\), put \(a=(c-1)/12=1/12\) and extend the nondegenerate character to the boundary by

\[
\psi_h(\tau)=\frac{q^{h-1/24}}{\eta(\tau)},\qquad h\ge0.
\]

The prescribed vacuum is still \(\chi_0=(1-q)\psi_0\). Let

\[
S(q)=\prod_{n\ge1}(1-q^n)^{-1},
\qquad
P(q,\bar q)=S(q)S(\bar q)\Theta-(1-q)(1-\bar q).
\tag{2}
\]

Then

\[
Z_*=|\chi_0|^2+
\sum_{h,\bar h\ge0}d_{h,\bar h}\psi_h\overline{\psi_{\bar h}},
\]

where \(d_{h,\bar h}\) are the coefficients of \(P\). They are nonnegative integers. Indeed, the constant term cancels; the adjustments at \(q\) and \(\bar q\) are positive; the only negative adjustment away from the constant is \(-q\bar q\), and its unadjusted coefficient is at least \([q]S[\bar q]S=1\). Every other coefficient was already nonnegative.

The first nonzero total exponent is \(\Delta=1/2\), from \((h,\bar h)=(1/4,1/4)\). There are nonzero boundary coefficients at \((1,0)\) and \((0,1)\); each equals six. Also, every integer pair \((h,\bar h)=(n,m)\) with \(n,m\ge2\) has a strictly positive coefficient, already supplied by the zero lattice vector and the two oscillator factors. These interior pairs will provide the adjustable variables.

The boundary atoms are genuinely outside the unit's strict class. Algebraically,

\[
\psi_0=\chi_0+\chi_1,
\tag{3}
\]

so a boundary term represents a chiral primary together with the ordinary primary supplied by this character recombination. The unique vacuum is unchanged because all added terms have positive total dimension. Full modularity has therefore not excluded the boundary.

Finally,

\[
\frac12>\frac1{12}+\frac1{4\pi}.
\]

This example is already above the threshold \(g>a+b\) in the thermal first-moment lemma. It is also above \(a+h_y\), where

\[
h_y=\frac{\log(1/y)}{2\pi(1/y-y)}<\frac1{4\pi}.
\]

## Finite constraint map

Fix \(N\). Choose the complete independent real elliptic coefficient basis through that order from [the exact basis note](elliptic-basis.md). Its primary kernels have the form

\[
f_j(\Delta,J)=(-1)^J\sqrt r\,e^{-\beta(\Delta-a)}P_j(\Delta-a,J),
\qquad \beta=2\pi r,
\tag{4}
\]

where the \(P_j\) are linearly independent real polynomials. Include all allowed \((p,q)\), without imposing \(p\leftrightarrow q\) symmetry. Append the thermal kernel

\[
f_H(\Delta,J)=H_y(\Delta-a)
=\sqrt y\,e^{-u(\Delta-a)}-y^{-1/2}e^{-v(\Delta-a)},
\quad u=2\pi y<\beta<v=2\pi/y.
\tag{5}
\]

Let \(f\) be the resulting \(k\)-component real vector. The closed measure \(\mu_*\) defined by (2) satisfies

\[
f_{\rm vac}+\int f\,d\mu_*=0.
\tag{6}
\]

All integrals and their finite dimension derivatives converge absolutely.

## Full row rank from the interior integer grid

Consider the vectors \(\partial_\Delta f(\Delta,J)\) at the integer-grid atoms \(h=n,\bar h=m\ge2\). They span \(\mathbb R^k\).

To prove this, suppose a real row vector annihilates every such derivative vector. Its associated kernel is

\[
F(\Delta,J)=A H_y(E)+(-1)^J\sqrt r\,e^{-\beta E}P(E,J),
\qquad E=\Delta-a,
\]

with \(P\) in the span of the independent \(P_j\). Fix any signed integer \(J\). The interior grid contains infinitely many atoms with this spin and \(\Delta=|J|+2n\), for sufficiently large integers \(n\). On them, \(\partial_\Delta F=0\).

After division by \(e^{-uE}\) and passage to this large-dimension sequence, the strict ordering \(u<\beta<v\) forces \(A=0\). The remaining equation says that the polynomial

\[
\partial_E P(E,J)-\beta P(E,J)
\]

has infinitely many zeros in \(E\), hence vanishes identically. A polynomial solving this differential equation is zero. Since the same holds for every signed integer \(J\), \(P\) vanishes as a bivariate polynomial. Independence of the basis gives the zero row vector, proving the claim.

Consequently, one can select \(k\) distinct interior atoms \((\Delta_i,J_i)\), all arbitrarily far above the gap, such that the matrix with columns

\[
d_i\partial_\Delta f(\Delta_i,J_i)
\]

is invertible. The positive integers \(d_i\) merely rescale columns. This argument includes antisymmetric spin polynomials: both signs of every integer spin occur on the interior grid.

## Finite truncation, boundary lift, and correction

Keep the selected interior atoms fixed. For a large cutoff \(R\), truncate \(\mu_*\) to \(\Delta\le R\). Move every retained boundary atom from \((\Delta,J)\) to \((\Delta+2t,J)\), with \(t>0\), and leave all other atoms unchanged. This replaces its zero chiral weight by \(t\), while preserving spin and multiplicity. Call the resulting finite measure \(\nu_{R,t}\).

As \(R\to\infty\), \(t\to0\), its constraint residual

\[
\varepsilon_{R,t}=f_{\rm vac}+\int f\,d\nu_{R,t}
\]

tends to zero. Tail convergence follows from the closed model's all-temperature convergence; the boundary displacement follows by dominated convergence, with a finite polynomial factor for each derivative kernel.

Now define one fixed map near \(\delta=0\) by

\[
\Phi(\delta)=\sum_{i=1}^k d_i
\left[f(\Delta_i+\delta_i,J_i)-f(\Delta_i,J_i)\right].
\tag{7}
\]

Its Jacobian at zero is invertible by the preceding argument. The inverse function theorem gives a local inverse. Once \(R\) is sufficiently large and \(t\) sufficiently small, solve exactly

\[
\Phi(\delta)=-\varepsilon_{R,t}.
\tag{8}
\]

Shift the selected atoms by these \(\delta_i\). Multiplicities remain their original positive integers. Choosing the inverse neighborhood sufficiently small preserves strict positive chiral weights, keeps these atoms above the gap, and avoids collisions with other retained atoms if desired. Boundary atoms have been lifted; all other atoms were already interior. The atoms at dimension \(1/2\) are not selected or moved. The corrected finite measure therefore has gap exactly \(1/2\) and satisfies every specified constraint exactly.

No uniform condition number in \(N\) is needed. For each fixed finite hierarchy level, select the atoms and an inverse neighborhood first; then choose the cutoff and boundary displacement sufficiently accurately. This is an existence proof without a computational complexity claim.

## Diagonal limit and uniform moment

Repeat the construction for \(N\to\infty\). At level \(N\), choose \(R_N>N\), \(0<t_N<1/N\), and an inverse neighborhood enforcing \(\max_i|\delta_i|<1/N\). Taking the residual sufficiently small makes these choices compatible.

Every retained atom is displaced by at most \(2/N\) in dimension, and no coefficient is changed. For any fixed \(z>0\), the Laplace-transform error due to these displacements is bounded by

\[
\left(e^{4\pi z/N}-1\right)
\int e^{-2\pi z\Delta}\,d\mu_*,
\]

and the removed tail also tends to zero. Thus the corrected measures converge vaguely and in every positive-temperature Laplace transform to \(\mu_*\). The reduced partition functions converge locally uniformly on the upper half-plane as well, by the same absolute bound on compact sets.

There is also a direct uniform moment bound from the exact thermal equation. Let \(C=-H_{y,\rm vac}>0\). Its positivity follows because the reduced vacuum kernel \(\sqrt t\,e^{2\pi at}(1-e^{-2\pi t})^2\) is strictly increasing for \(t>0\), and \(y<1/y\). For \(\Delta\ge g=1/2\),

\[
H_y(\Delta-a)\ge B_y e^{-2\pi y\Delta},
\qquad
B_y=\sqrt y\,e^{2\pi ya}
\left[1-y^{-1}e^{-2\pi(1/y-y)(g-a)}\right]>0.
\]

Hence every corrected spectrum obeys

\[
\int e^{-2\pi y\Delta}\,d\mu_N\le C/B_y.
\tag{9}
\]

Despite these exact finite constraints and convergent moments, the limit still has boundary atoms. Each finite character sum fails full modular invariance: as temperature height \(z\to0\), its reduced partition function is \(O(\sqrt z)\), while its vacuum at height \(1/z\) grows as \(z^{-1/2}e^{2\pi a/z}\). Full modularity is recovered only in the infinite closed-cone limit.

## Separate escape at the moment height

A bound at one height alone does not make the same-height moment continuous under vague convergence. This remains true with integer multiplicities and exact thermal evaluation crossing.

For the same fixed \(c,y\), let \(d_n=2^n\). On the eventual decreasing branch of \(H_y(E)>0\), choose \(E_n\to\infty\) solving

\[
d_n H_y(E_n)=C.
\]

Then \(\mu_n=d_n\delta_{(\Delta_n,J=0)}\), \(\Delta_n=E_n+a\), is a finite strict integer spectrum with the prescribed vacuum and exact \(H_y\) crossing. Its vague limit is zero, but

\[
\int e^{-2\pi y\Delta}\,d\mu_n
\longrightarrow \frac{C e^{-2\pi ya}}{\sqrt y}>0.
\]

The primary contributions to every fixed elliptic derivative vanish, so this escape example does not satisfy an increasing exact elliptic hierarchy. It identifies why the thermal equality cannot simply be passed through a one-height moment bound. The all-jet argument in [crossing completeness](crossing-completeness.md) is needed to recover modularity and then the lost equality. The preceding Narain construction exhibits a different defect: there is no lost thermal mass at any height, but the strict chiral exclusion still fails in the limit.

## Review record

The research lead and a separate reviewer checked the theta normalization, Poisson identity, positive integer coefficients, all-spin Jacobian rank, and strict chiral-weight conditions. The reviewer additionally checked that the fixed inverse neighborhood precedes the cutoff and displacement choices, that the diagonal Laplace bound remains valid with growing selected multiplicities, and that the one-atom escape has the stated limit. No correction to the mathematical claims was required. The result is existential; no numerical root or finite-order model is being presented as a fully modular strict spectrum.
