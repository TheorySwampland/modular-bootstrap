# Exponential scalar field of the original square-root profile

Date: 2026-09-23. The original square-root row interpolant has an actual scalar direct field whose Hilbert norm on the unit band immediately below \(C=a/4\) grows faster than \(e^{\pi a}\). This is a property of that particular explicit profile. It is not an inverse-energy lower bound, a threshold obstruction, or an exclusion of a value of \(\kappa\).

The proof identifies the positive large-order amplitude behind its oscillation. It controls the final geometric block of Fourier–Legendre coefficients, averages the phase over a unit output interval, and bounds every other input row and arithmetic denominator with a strictly smaller exponent. The actual vacuum source is restored using the already proved correlated source-error bound.

## Statement and parameter

Use the original square-root construction from [row polynomial cost](row-polynomial-cost.md), with

\[
\kappa=\frac1{10},\quad \gamma=\frac14,\quad
\alpha=\frac9{40},\quad v=\frac6{25},\quad
b=\kappa a,\quad C=\gamma a,\quad
L=\lfloor a/8\rfloor,\quad D=2L+1.
\tag{1}
\]

The source is the actual continuous vacuum deletion
\(n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}\).
Let \(F_a=n_a+\widetilde r_a\) be its explicit actual-source profile. Nonzero input rows use energy degree \(L\), while the scalar input row uses degree \(D\) in \(\sqrt E\). Both ordinary mass and the scalar square-root moment vanish, so
\(\mathcal R_CF_a=\mathcal Q_CF_a\).
No atoms are included.

Set

\[
u=\sqrt\kappa,\quad A=\sqrt\alpha,\quad V=\sqrt v,\quad
\theta=\frac14,\quad S_0=4\pi u,
\]

\[
R=
\frac{A+V-2u+2\sqrt{(A-u)(V-u)}}{V-A},
\qquad
\sigma=2\pi\sqrt\gamma(V-A)=\pi(V-A),
\]

\[
\xi=\sqrt{\theta^2-\sigma^2},\qquad
\mathcal J(\eta,s)=\sqrt{\eta^2-s^2}
-\eta\operatorname{arcosh}(\eta/s),
\]

\[
\boxed{\chi=S_0+\theta\log R+\mathcal J(\theta,\sigma).}
\tag{2}
\]

Then

\[
\boxed{
\lim_{a\to\infty}\frac1a
\log\|(\mathcal R_CF_a)_0\|_{L^2((C-1,C),de/e)}
=\chi>\frac{91}{20}>\pi.
}
\tag{3}
\]

In particular the full direct-field Hilbert norm has lower logarithmic rate at least \(\chi\). The limit in (3) is along the actual floored degrees in (1), not a subsequence with a specially chosen phase. It is a band-norm statement; a single prescribed output energy can lie near an oscillatory zero.

## Reduction to the denominator-one source

Let \(q^{(1)}_{a,J}\) be the known denominator-one vacuum numerator, and let \(F_a^{(1)}\) be the profile constructed from
\(n_a^{(1)}=-\mathbf1_{0<E\le b}q^{(1)}_{a,J}\)
using exactly the same projections as \(F_a\).

The complete paired source estimate in [row field evaluation, equations (36a)–(42a)](row-field-evaluation.md), valid also for the infinite kernel sum, gives

\[
\limsup_{a\to\infty}\frac1a
\log\|\mathcal R_CF_a-\mathcal R_CF_a^{(1)}\|_{\mathcal H_C}
<\pi.
\tag{4}
\]

Both profiles annihilate the scalar rank moment. The source uncertainty in (4) includes the continued central vacuum contribution on nonzero input rows. Thus it suffices to prove (3) for \(F_a^{(1)}\).

The denominator-one source also obeys the ordinary bound used in the existing nonzero-row estimates. Its exact factorization is
\(q^{(1)}_{a,J}(E)=32\pi^4(E^2-J^2)\chi_a(E+J)\chi_a(E-J)\).
Since
\(\chi_a(t)\le e^{2\pi\sqrt{at}}\), on \(E\le b\),

\[
0\le q^{(1)}_{a,J}(E)
\le32\pi^4E^2e^{4\pi\sqrt{aE}}
\le1100aE\,e^{4\pi\sqrt{aE}}.
\tag{5}
\]

Here \(32\pi^4\kappa<1100\). Consequently its finite source variations and row coefficients have the same coarse exponential bounds as those used in the canonical residual theorem.

## Exact scalar coefficient and sign

Write \(s=\sqrt E\). The scalar shell is
\((A\sqrt a,V\sqrt a)\), with midpoint and half-length

\[
c_a=\frac{A+V}{2}\sqrt a,\qquad
h_a=\frac{V-A}{2}\sqrt a.
\]

For output \(e\), define

\[
w(e)=4\pi\sqrt e\,h_a
=2\pi(V-A)\sqrt{ea},\qquad
\Phi(e)=4\pi\sqrt e\,c_a
=2\pi(A+V)\sqrt{ea}.
\tag{6}
\]

Let \(\mu_k\) be the exact scalar Legendre coefficient of the negative denominator-one source. On the source interval the Legendre argument is negative and below \(-1\), so

\[
\mu_k=(-1)^{k+1}m_k,\qquad
m_k=\int_0^b q^{(1)}_{a,0}(E)
P_k\left(\frac{A+V-2\sqrt{E/a}}{V-A}\right)\frac{dE}{E}>0.
\tag{7}
\]

Let \(\mathrm j_k\) denote the spherical Bessel function. The exact Fourier–Legendre identity is

\[
\frac12\int_{-1}^1e^{iwx}P_k(x)\,dx=i^k\mathrm j_k(w).
\tag{8}
\]

It is [DLMF 10.54.2](https://dlmf.nist.gov/10.54.E2). Hence the degree-\(k\) coefficient of \(\cos(4\pi\sqrt e\,s)\) is

\[
(2k+1)\mathrm j_k(w(e))
\cos(\Phi(e)+k\pi/2).
\tag{9}
\]

There is no extra factor of two: the scalar kernel at denominator one is
\(\cos(4\pi\sqrt{eE})-1\), because the canonical factor 2 cancels the half in the cosine product.

The scalar-input, kernel-denominator-one shell contribution is therefore exactly

\[
\mathscr A_a(e)
=\operatorname{Re}\left[
e^{i\Phi(e)}
\sum_{k=0}^{D} a_k(e)(-i)^k
\right],
\qquad
a_k(e)=(2k+1)m_k\mathrm j_k(w(e)).
\tag{10}
\]

The sign in (7) changes the phase to \(\Phi-k\pi/2\). The direct source contribution at that denominator is
\(-\int_0^b q^{(1)}_{a,0}(E)\cos(4\pi\sqrt{eE})\,dE/E\).
Its absolute upper rate is at most \(S_0\). Constants may be omitted at this one denominator because source and output have exactly opposite ordinary masses.

## Uniform source endpoint asymptotic

Put

\[
z(y)=\frac{A+V-2y}{V-A},\qquad
\rho(y)=z(y)+\sqrt{z(y)^2-1},\qquad
H=\sqrt{(A-u)(V-u)}.
\tag{11}
\]

For \(E=ay^2\), the exact scalar source is

\[
q^{(1)}_{a,0}(ay^2)=
2[\cosh(2\pi ay)-\cosh(2\pi\sqrt{a(a-2)}\,y)]^2.
\]

Uniformly on a fixed neighborhood of \(y=u>0\),

\[
q^{(1)}_{a,0}(ay^2)
=\frac12(1-e^{-2\pi y})^2e^{4\pi ay}
(1+O(a^{-1})).
\tag{12}
\]

The positive Legendre integral
\(P_k(z)=\pi^{-1}\int_0^\pi(z+\sqrt{z^2-1}\cos t)^kdt\)
and ordinary endpoint Laplace expansion give, uniformly on compact subsets of \(z>1\),

\[
P_k(z)=
\frac{(z+\sqrt{z^2-1})^{k+1/2}}
 {\sqrt{2\pi k}(z^2-1)^{1/4}}
(1+O(k^{-1})).
\tag{13}
\]

The exponent in the source integral is
\(4\pi y+\eta\log\rho(y)\), where \(\eta=k/a\).
Its derivative is \(4\pi-\eta/\sqrt{(A-y)(V-y)}\), uniformly positive for \(0\le y\le u\) and
\(1/10\le\eta\le26/100\).
Thus a second endpoint Laplace expansion gives

\[
\boxed{
m_k=a^{-3/2}C(\eta)e^{S_0a}R^k
(1+O(a^{-1})),
\qquad \frac1{10}\le k/a\le\frac{26}{100},
}
\tag{14}
\]

where the uniform positive smooth prefactor is

\[
C(\eta)=
\frac{(1-e^{-2\pi u})^2\sqrt R}
 {u\sqrt{2\pi\eta}(z(u)^2-1)^{1/4}
 [4\pi-\eta/H]}.
\tag{15}
\]

These two Laplace steps can be justified on fixed compact parameter sets: expand the positive Legendre integrand quadratically at its maximum, and the source phase linearly at \(u\). The source away from \(u\) is exponentially smaller, using (5), the exterior Legendre bound \(P_k(z(y))\le\rho(y)^k\), and the uniform positive phase derivative. This also handles the origin, where (12) is not used. All error constants are uniform on the displayed \(\eta\) interval.

The upper endpoint \(0.26\) is deliberate. Since \(D=2\lfloor a/8\rfloor+1\), the top degree can exceed \(a/4\) by a bounded amount. Restricting the uniformity statement to \(\eta\le1/4\) would not cover every \(a\).

For every \(0\le k\le D\), a simpler bound follows from (5) and the same joint monotonicity:

\[
m_k\le110a^2e^{S_0a}R^k.
\tag{16}
\]

## Uniform Bessel asymptotic and the final geometric block

For \(k/a\in[0.1,0.26]\) and \(e\in[C-1,C]\), put
\(\nu=k+1/2\), \(\eta_\nu=\nu/a\), \(s_e=w(e)/a\).
The quotient \(w(e)/\nu\) lies in a fixed compact subinterval of \((0,1)\) for all sufficiently large \(a\).

The uniform expansion [DLMF 10.20.4](https://dlmf.nist.gov/10.20.E4), combined with the positive-argument Airy expansions [DLMF 9.7.5–9.7.6](https://dlmf.nist.gov/9.7), gives

\[
\mathrm j_k(as_e)=
\frac{\exp[a\mathcal J(\eta_\nu,s_e)]}
 {2a\sqrt{s_e}(\eta_\nu^2-s_e^2)^{1/4}}
(1+O(a^{-1})).
\tag{17}
\]

The relative remainder is uniform on this compact set. In particular these Bessel values are positive eventually. This use of the uniform expansion avoids extending a fixed-ratio asymptotic without its uniformity condition. The cited NIST formulas were inspected on 2026-09-23, DLMF version 1.2.8.

Since \(\partial_\eta\mathcal J=-\operatorname{arcosh}(\eta/s)\), (14) and (17) imply

\[
\frac{a_{k-1}(e)}{a_k(e)}
=
\frac{\eta+\sqrt{\eta^2-s_e^2}}{R s_e}
(1+O(a^{-1})),
\qquad \eta=k/a,
\tag{18}
\]

uniformly when both neighboring degrees are in the stated interval. The prefactor \((2k-1)/(2k+1)\) is included in the error term.

Here \(R\sigma>2\), and \(\eta\le0.26\). Therefore the reverse ratio in (18) is eventually below \(1/3\), uniformly over the high-degree block and \(e\in[C-1,C]\). For each fixed integer \(\ell\ge0\),

\[
\frac{a_{D-\ell}(e)}{a_D(e)}\longrightarrow q_*^\ell,
\qquad
q_*=\frac{\theta+\xi}{R\sigma}<1,
\tag{19}
\]

uniformly on that output interval. Dominated geometric summation then yields

\[
\sum_{k=\lceil a/10\rceil}^{D}a_k(e)(-i)^k
=a_D(e)(-i)^D
\left[\frac1{1-iq_*}+o(1)\right].
\tag{20}
\]

The sign is important: reversing \(k=D-\ell\) produces \(i^\ell\).

For the omitted lower degrees, (8) implies \(|\mathrm j_k(w)|\le1\). Equation (16) therefore gives their absolute upper rate at most

\[
S_0+\frac1{10}\log R<\frac{22}{5}.
\tag{21}
\]

Below we prove \(\chi>91/20>22/5\), so these degrees are exponentially negligible compared with \(a_D\). Combining (14) and (17),

\[
\frac1a\log a_D(C)\longrightarrow\chi.
\tag{22}
\]

More precisely \(a_D(C)\) is bounded above and below by positive constants times \(a^{-3/2}e^{\chi a}\); bounded degree-rounding shifts only change those constants.

## Band noncancellation

Write \(e=C-t\), \(0\le t\le1\), and set

\[
\omega=\frac{\pi(A+V)}{\sqrt\gamma}=2\pi(A+V),\qquad
h=\frac{\xi}{2\gamma}=2\xi,\qquad
B_*=\frac1{1-iq_*}.
\tag{23}
\]

Uniformly on this fixed interval,

\[
\Phi(C-t)=\Phi(C)-\omega t+O(a^{-1}),\qquad
\frac{a_D(C-t)}{a_D(C)}\longrightarrow e^{-ht}.
\tag{24}
\]

For the second relation, apply (17) and
\(\partial_s\mathcal J(\eta,s)=\sqrt{\eta^2-s^2}/s\);
the source factor \(m_D\) is independent of the output energy.
Equations (20)–(24) give

\[
\frac{\mathscr A_a(C-t)}{a_D(C)}
=
e^{-ht}\operatorname{Re}
[B_*e^{i(\psi_a-\omega t)}]+o(1),
\qquad
\psi_a=\Phi(C)-D\pi/2,
\tag{25}
\]

uniformly in \(t\), even though \(\psi_a\) need not converge.

For every real phase \(\psi\),

\[
\int_0^1e^{-2ht}
\bigl(\operatorname{Re}[B_*e^{i(\psi-\omega t)}]\bigr)^2dt
\ge
\frac{e^{-2h}}{1+q_*^2}
\left(\frac12-\frac1{2\omega}\right)>0.
\tag{26}
\]

Indeed \(\omega>1\), and integration of \(\cos^2\) gives the lower bound
\(1/2-|\sin\omega|/(2\omega)\ge1/2-1/(2\omega)\).
The scalar Hilbert weight on the band differs from \(dt/C\) only by a factor tending uniformly to one. Thus the shell contribution in (10) has band-norm exponent \(\chi\). Its direct denominator-one source term has exponent at most \(S_0<\chi\), and cannot change that conclusion.

This proves the exponent for the scalar-input, kernel-denominator-one part. Controlling the remaining contributions is necessary before concluding (3).

## Remaining scalar input denominator

The complete scalar kernel is

\[
Q_{00}(e,E)=
\sum_{q\ge1}\frac{\varphi(q)}q
\left[\cos\left(\frac{4\pi\sqrt{eE}}q\right)-1\right].
\tag{27}
\]

On the physical source, the complete direct source term is bounded by a polynomial in \(a\) times \(e^{S_0a}\), using
\(|Q_{00}(e,E)|\le(8\pi^4/3)eE\).

For the shell projection at denominators \(q\ge2\), retain the intact subtraction in degree zero. Its coefficient is
\(\mathrm j_0(w/q)\cos(\Phi/q)-1\), bounded by
\(O((w^2+\Phi^2)/q^2)\).
The degree-one coefficient is
\(-3\mathrm j_1(w/q)\sin(\Phi/q)\), also bounded by \(O(w|\Phi|/q^2)\).
Their complete sums therefore have rate at most \(S_0\).

For \(k\ge2\), the Poisson representation [DLMF 10.54.1](https://dlmf.nist.gov/10.54.E1) gives

\[
|\mathrm j_k(x)|\le\frac{|x|^k}{(2k+1)!!}.
\]

Also

\[
\sum_{q\ge2}\frac{\varphi(q)}q\,q^{-k}
\le3\,2^{-k}\qquad(k\ge2).
\]

Combining these inequalities with (16), the remaining projected terms are at most a polynomial in \(a\) times

\[
e^{S_0a}\sum_{k=2}^{D}
(Rw(e))^k\frac{k!}{(2k)!}.
\tag{28}
\]

The ratio of consecutive summands is
\(Rw(e)/[2(2k+1)]\).
Uniformly on the output band, its minimum through degree \(D\) tends to
\(R\sigma/(4\theta)>1\).
Thus the sum is bounded by a polynomial factor times its last term. Stirling's formula yields the upper rate

\[
\chi_{\ge2}
=S_0+\theta\left[1+\log\frac{R\sigma}{4\theta}\right]
<\frac{89}{20}.
\tag{29}
\]

The low-degree intact brackets are essential; summing their isolated constant or sine factors without these cancellations would not prove convergence.

## Nonzero input row

Every nonzero input row uses degree \(L=\lfloor a/8\rfloor\) in the ordinary energy coordinate. The complete-kernel ellipse bound in [row kernel residual, equation (15)](row-kernel-residual.md), restricted to those rows and using (5), gives their combined upper rate

\[
\chi_{\ne0}
=S_0+\frac{\pi\sqrt7}{40}
+\frac18\log(31/3)
<
4+\frac{22}{105}+\frac5{16}
=\frac{7597}{1680}
<\frac{91}{20}.
\tag{30}
\]

This includes both spin orientations, their growing number, every arithmetic denominator, and the direct source term. Its polynomial prefactors do not affect the rate. The same estimate applies to the scalar output band because it is a subset of the shaped cutoff.

Equations (29)–(30) show that the remaining contributions cannot cancel the scalar-input, denominator-one band norm. Equation (4) then transfers the same conclusion to the actual source.

## Strict separation without a parameter scan

Here are elementary bounds sufficient for every strict comparison used above:

\[
42<R<43,\qquad
\frac6{125}<\sigma<\frac1{20},\qquad
\frac{397}{100}<S_0<4.
\tag{31}
\]

For \(R>42\), use
\(A>0.474\), \(V>0.489\), \(u<0.317\).
Then
\[
\frac{A+V-2u}{V-A}
>
\frac{0.329\cdot0.963}{0.015}
>
\frac12(42+42^{-1}).
\]
The inequality \(R<43\) was proved in the companion source-error estimate. Since
\(\sigma=\pi(v-\alpha)/(A+V)\),
the bounds \(A+V<0.965\), \(\pi>157/50\) give
\(\sigma>471/9650>6/125\).
The lower bound \(A+V>0.95\) and \(\pi<22/7\) give
\(\sigma<33/665<1/20\).
Finally \(\pi>157/50\), \(u>3161/10000\) imply \(S_0>397/100\), while \(\pi^2<10\) gives \(S_0<4\).

Using \(\sqrt{\theta^2-\sigma^2}>\theta-\sigma^2/\theta\) and
\(\operatorname{arcosh}(\theta/\sigma)<\log(2\theta/\sigma)\),

\[
\begin{aligned}
\chi
&>S_0+\theta\left[1+\log\frac{R\sigma}{2\theta}\right]
-\frac{\sigma^2}{\theta}\\
&>\frac{421}{100}+\frac12\log2
>\frac{421}{100}+\frac{28}{81}
=\frac{36901}{8100}>\frac{91}{20}.
\end{aligned}
\tag{32}
\]

Here \(R\sigma>2\), \(\sigma^2/\theta<1/100\), and
\(\log2=2\operatorname{artanh}(1/3)>56/81\).
This also proves the strict separation needed in (21).

For (29), \(R\sigma<43/20\) and
\(\log(43/20)<4/5\). The latter follows already from
\(\sum_{r=0}^4(4/5)^r/r!>43/20\).
Since \(4\theta=1\), (29) follows.
For (30), \(\pi\sqrt7/40<22/105\) and
\(\log(31/3)<5/2\); the latter follows from
\(e>8/3\) and \((8/3)^5>(31/3)^2\).
No numerical optimization or large-\(a\) sample is used in these separations.

## Conclusion and scope

The scalar-input denominator-one contribution has both upper and lower band-norm rate \(\chi\), by (22)–(26). Every other denominator or input row has a strictly smaller upper rate, by (29)–(30). The actual-source error has rate below \(\pi\), by (4). Triangle inequalities in the band Hilbert norm prove the exact limit (3).

The result explains why large scalar direct-field values can occur for the original square-root profile despite its cheap finite moment matching. It rules out a direct-residual bound with rate at most \(\pi\) for this profile. It does not turn such a sufficient estimate into a necessary inverse-energy condition. In particular it proves neither excessive Schur energy nor failure of a fixed \(\kappa\), and it does not address the newer mixed half-degree or rank-lift profiles.

## Review

Two independent full-draft reviews checked equations (1)–(32), including the actual-source transfer, exact normalization and signs, source endpoint prefactor, uniform Bessel expansion and degree rounding, reverse geometric phase, band noncancellation, complete arithmetic sum, all nonzero input rows, and every strict exponent comparison. Both passed without a mathematical correction; the root review also passed. Fifteen exact rational checks were replayed for the displayed finite constants. These arithmetic checks certify only those inequalities; the uniform asymptotic and noncancellation arguments supply the proof of the limit. The document is frozen after these reviews.
