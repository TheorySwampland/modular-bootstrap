# Observation schedule and delayed correction

## Status

The [physical reserve frame](frame.md) repairs rounding in a shell next to the reserve while keeping a specified finite sample set. Increasing that set creates an additional obligation. A frozen low-energy discrepancy can be almost invisible at the old samples and still require exponentially growing thermal cost to correct above a later cutoff.

This note makes that distinction quantitative. It gives a necessary correction-cost bound, the precise new-sample error required by the frame estimate, and an explicit family of physical signed spectra that annihilates every old observation but violates any uniform delayed-lift bound when the cutoff grows faster than the observation count. The family consists of differences of positive pure measures with a common unit gap atom and the same thermal value. Its members are not asserted to solve the old equations with the fixed vacuum right-hand side. Consequently it rules out a uniform correction principle based only on positivity, the cap, and old sampled agreement; it does not rule out a more restricted sequence of vacuum-feasible prefixes.

## Necessary thermal cost

Write

\[
k_z(E,J)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{y'}\,e^{-2\pi y'E+2\pi ix'J},
\qquad z'=Sz=x'+iy',
\]

and let

\[
\sigma_z=\min(y,y')>s,\qquad
B_z=\sqrt y+\sqrt{y'},\qquad
\|\eta\|_s=\sum_J\int e^{-2\pi sE}\,d|\eta_J|(E).
\]

For every signed real measure supported at \(E>H\),

\[
\left|\int k_z\,d\eta\right|
\le B_z e^{-2\pi(\sigma_z-s)H}\|\eta\|_s.
\tag{1}
\]

This follows pointwise and allows every integer spin. In particular, correcting a residual \(r_z\) using only that tail requires

\[
\boxed{\|\eta\|_s\ge
\frac{|r_z|}{B_z}e^{2\pi(\sigma_z-s)H}.}
\tag{2}
\]

If the correction is the difference of two positive tails each satisfying \(P(s)\le M\), then \(\|\eta\|_s\le2M\). Thus

\[
|r_z|\le2MB_z e^{-2\pi(\sigma_z-s)H}
\tag{3}
\]

is necessary, independently of which inverse or optimization method constructs the correction. A density reserve may have a much smaller available budget than \(2M\), so (3) is only the weakest obstruction.

## Error budget for the explicit frame

Use the notation and geometry of [the frame](frame.md): \(N\) radial heights, \(M_{\rm ang}\) odd angular points, \(v_k\in[v_-,v_+]\), \(\Lambda=2\pi v_+\), and a reserve of density at least \(\rho_H\). Suppose its proved singular-value bound has reached

\[
\eta_H\ge
\frac{\sqrt{M_{\rm ang}}f_*}{2\sqrt{N+1}}C^{-N}.
\tag{4}
\]

Let an additional old residual have absolute complex value at most \(\varepsilon\) at every sample. Here the residual includes the fixed vacuum and the entire current spectrum. Suppose its thermal-coordinate residual is zero. Row normalization in the frame gives

\[
\|r\|_Y\le
\sqrt{\frac{M_{\rm ang}N}{v_-}}e^{\Lambda H}\varepsilon.
\tag{5}
\]

Combining (4) and (5), a sufficient budget that uses at most half the reserve is

\[
\boxed{\varepsilon\le
\frac{\rho_H f_*\sqrt{v_-}}
{4\sqrt{N(N+1)}}C^{-N}e^{-\Lambda H}.}
\tag{6}
\]

Shell-rounding changes must be added to \(r\), or assigned a separate share of the reserve. Equation (6) is a condition on the full absolute crossing residual, not its ratio to a possibly large vacuum term.

For a reserve lower bound

\[
\rho_H=A_\rho e^{c_\rho\sqrt H},
\qquad N\le\nu\sqrt H,
\tag{7}
\]

the frame's shell-rounding guarantee can hold, as proved in its scaling theorem. But a generic analytic interpolation envelope

\[
\varepsilon_{\rm env}=A_{\rm an}e^{-c_{\rm an}N}
\tag{8}
\]

does not certify (6) for large \(H\). Substitution leaves the logarithmic inequality

\[
\Lambda H
+\bigl(\log C-c_{\rm an}\bigr)N
+O(\log(N+1))
\le c_\rho\sqrt H+O(1),
\tag{9}
\]

which fails for \(N=O(\sqrt H)\). Increasing the angular count to \(M_{\rm ang}=O(H)\), and hence the total real observation count to \(O(H^{3/2})\), does not remove this radial budget deficit.

This is a failure of that sufficient estimate. The actual residual might be much smaller than (8), or might be correctable more efficiently than the bound (4) captures. Neither possibility follows from analyticity alone. Also, the full residual \(R(Sw)\) is not known to be periodic in \(\operatorname{Re}w\) before modularity has been proved; an angular DFT of the reservoir does not supply a periodic Fourier interpolation theorem for that residual.

## Physical residual family

The following obstruction uses the actual thermal crossing functions rather than arbitrary analytic functions. Fix \(s=1/4\), any \(b>0\), and any \(n\ge1\) old observation points

\[
t_j\in[2,9/4],\qquad1\le j\le n.
\]

They may be distinct. Put

\[
\begin{aligned}
q_0&=e^{-\pi/2},&
q_j&=e^{-2\pi/t_j},&
Q_j&=e^{-2\pi t_j},\\
q_*&=e^{-2\pi/3},&
Q_*&=e^{-6\pi},&
c_0&=q_0-q_*>0,\\
d_1&=q_*-e^{-8\pi/9}>0,&
d_2&=q_*-e^{-4\pi}>0,&d&=d_1d_2\in(0,1),\\
D&=6\pi-2\pi/3,&
A&=1+\frac{\log(1/d)+\log(6/c_0)}D.
\end{aligned}
\tag{10}
\]

Define

\[
P_n(q)=(q-q_0)\prod_{j=1}^n(q-q_j)(q-Q_j)
=\sum_{\ell=0}^{2n+1}p_\ell q^\ell.
\tag{11}
\]

All roots lie in \((0,1)\). Its coefficients alternate in sign, so

\[
L_n:=\sum_\ell|p_\ell|
=(1+q_0)\prod_j(1+q_j)(1+Q_j)\le2\cdot4^n.
\tag{12}
\]

Set \(E_n=b+A(n+1)\), and use only spin zero:

\[
\xi_n=\frac1{L_n}\sum_{\ell=0}^{2n+1}
p_\ell\,\delta_{(E_n+\ell,0)}.
\tag{13}
\]

This is a finite signed physical spectral measure with total variation one, supported above the gap and at energies \(O_b(n)\). Its Laplace transform is exactly

\[
\int e^{-\lambda E}\,d\xi_n
=L_n^{-1}e^{-\lambda E_n}P_n(e^{-\lambda}).
\tag{14}
\]

Hence its \(s\)-thermal value and all \(n\) old crossing observations vanish:

\[
\int e^{-\pi E/2}\,d\xi_n=0,
\qquad
\int k_{it_j}\,d\xi_n=0.
\tag{15}
\]

At the new point \(3i\), both \(P_n(q_*)\) and \(P_n(Q_*)\) are negative. The first has the lower bound

\[
|P_n(q_*)|\ge c_0d^n,
\tag{16}
\]

whereas \(|P_n(Q_*)|\le1\). The ratio of the absolute direct term to the absolute inverted term in the new crossing is therefore at most

\[
\frac{3e^{-DE_n}}{c_0d^n}\le\frac12.
\tag{17}
\]

Indeed, \(e^{-DA}=e^{-D}dc_0/6\), and substituting this identity makes the last inequality immediate. Thus the inverted term cannot cancel:

\[
\begin{aligned}
\left|\int k_{3i}\,d\xi_n\right|
&\ge\frac{e^{-(2\pi/3)E_n}}{2\sqrt3\,L_n}c_0d^n\\
&\ge c_b e^{-C_0n},\\
c_b&=\frac{c_0}{4\sqrt3}e^{-(2\pi/3)(b+A)},\qquad
C_0=\frac{2\pi A}{3}+\log(4/d).
\end{aligned}
\tag{18}
\]

The constants are uniform over all choices of the old sample locations in the stated interval.

To express this as actual positive candidates, write the Jordan decomposition \(\xi_n=\xi_n^+-\xi_n^-\), and define

\[
\mu_n^\pm=\delta_{(b,0)}+\xi_n^\pm.
\tag{19}
\]

Both are finite positive real measures, pure with integer spins, and have the same unit gap atom. They have identical thermal values and identical full crossing values at every old sample, since their vacuum terms agree. Their thermal values obey

\[
P_{\mu_n^\pm}(1/4)
\le e^{-\pi b/2}+e^{-\pi E_n/2},
\tag{20}
\]

so one cap independent of \(n\) suffices. Their non-pin multiplicities are real, not integer, and their difference is not claimed to arise from a specified integer rounding rule. These common old crossing values need not be zero; this is precisely the scope restriction stated at the beginning.

If any signed tail correction \(\eta_n\), supported at \(E>H_n\), reproduces their difference at the new observation, then (2) and (18) give

\[
\boxed{\|\eta_n\|_{1/4}\ge
\frac{c_b}{\sqrt3+1/\sqrt3}
\exp\left(\frac{\pi H_n}{6}-C_0n\right).}
\tag{21}
\]

In particular, no uniformly capped lift covers this family if \(H_n/n\to\infty\). If \(\eta_n\) is the difference of two tails each capped by \(M\), a necessary cutoff bound is

\[
H_n\le\frac6\pi
\left(C_0n+
\log\frac{2M(\sqrt3+1/\sqrt3)}{c_b}\right).
\tag{22}
\]

Taking \(H_n=n^2\) places all of (13) below the frozen cutoff for sufficiently large \(n\), while the required correction cost diverges. Thus a quadratic cutoff schedule cannot be justified uniformly by old sampled agreement and a thermal cap even for finite, spin-zero, positive physical candidates. The result does not apply an arbitrary-function obstruction to a spectral problem: (11)–(19) realize every residual directly by spectral measures.

## Remaining route

The finite-shell theorem and (21) leave two concrete possibilities. A vacuum-feasible construction could produce a correlated new-sample residual much smaller than the general physical family allows, or could make observations grow quickly enough relative to the cutoff.

One thermal cap permits temporary reserves denser than \(e^{c\sqrt H}\). For example, a reserve density \(e^{\theta H}\) on polynomially many spins and a window of polynomial length has summable thermal cost along integer cutoffs whenever \(\theta<2\pi s\). The explicit frame then allows \(N=\nu H\) for small enough \(\nu\), provided

\[
\nu\log C<\min(\theta,\gamma_*),
\tag{23}
\]

with a suitable additional budget for shell width. Here \(\gamma_*\) controls the direct-term perturbation. This arithmetic possibility does not supply a vacuum-feasible reserve or compatible stages.

Even this linear schedule does not automatically close the generic interpolation estimate: combining \(\rho_H=e^{\theta H}\), \(N=\nu H\), and (6) requires, up to lower-order terms,

\[
\bigl(c_{\rm an}-\log C\bigr)\nu\ge\Lambda-\theta.
\tag{24}
\]

The right-hand side is positive because \(\Lambda>2\pi s>\theta\). The constants and the actual residual structure therefore matter. A verified finite prefix and reserve remain useful evidence, but an indefinitely growing observation schedule must separately meet these new-sample obligations.
