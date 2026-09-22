# Sharp thermal repair rate

Date: 2026-09-22. Scope: extension of rounds 16–18, conditional on the explicitly listed canonical completion premises. The argument has passed independent review, recorded in [the review note](../work/inverse-review.md); it is not a construction of a larger κ.

The new auxiliary Hankel transform below is an instrument for producing all-spin thermal functionals. It is **not** the rank-corrected scalar block studied in round 16.

## Result

Under the exact modularity, complete spectral identity, symmetric polynomial kernel bound, Gram positivity, and finite-band invertibility assumed in [round 18](../input/source/round-18/analysis.md), the full and even full-spin inverse, and both associated spinning Schur inverses, satisfy

\[
\liminf_{B\to\infty}B^{-1}\log\|X_B^{-1}\|\ge8\pi.
\tag{1}
\]

Combining this with round 18's upper bound, which additionally assumes round 11's shaped energy-evaluation family for every fixed \(q>4\pi\), gives the matching limit

\[
\boxed{\lim_{B\to\infty}B^{-1}\log\|X_B^{-1}\|=8\pi.}
\tag{2}
\]

A separate conclusion uses only modularity and the specified growth class of a repair. A uniform bound of the form

\[
\mathcal N_B(r[\nu])\le e^{o(B)}
 \sum_J\int_{\Omega_B}e^{q\sqrt{B^2-BE+J^2/4}}\,d|\nu_J|(E),
\qquad
\mathcal N_B(r)=\sup_{\Omega_B^c}\frac{|r_J(E)|}{(E+2)^2},
\tag{3}
\]

valid for all scalar input atoms at any fixed fraction \(E=tB\), necessarily has

\[
\boxed{q\ge4\pi.}
\tag{4}
\]

Thus the prior gap between the necessary coefficient \(2\pi\) and the available coefficients \(q>4\pi\) can be closed on the exponential scale for this particular uniform repair norm. It does not show an estimate at \(q=4\pi\), and it does not prove a construction upper bound on κ.

The proof uses explicit compactly supported modified-Bessel windows and their ordinary Hankel transforms. No prolate eigenvalue asymptotic, growing-order Laguerre asymptotic, finite-matrix extrapolation, or numerical evidence enters (1)–(4).

## Inherited premise

Write

\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},\qquad
\Omega_B=\{E>0,\ |J|\le E,\ \mathcal S(E,J)\le2\sqrt B\}.
\]

All \(E\le B\) are inside \(\Omega_B\), and its exterior has \(E>B\). Use the original weights

\[
d\omega_0=dE/E,\qquad d\omega_J=dE/\sqrt{E^2-J^2}\quad(J\ne0),
\qquad d\mu(E)=\sum_Jd\omega_J(E).
\]

The quantitative measure input is

\[
N(R):=\int_0^R E\,d\mu(E)\le3R^2\quad(R\ge2).
\tag{5}
\]

It follows, for example, that \(\mu([R,2R])\le12R\). This integrated estimate handles the integer spin-edge singularities; a pointwise density bound is neither asserted nor needed.

The canonical kernel \(\mathcal R\) is symmetric. The inherited bound implies

\[
|\mathcal R_{jJ}(e,E)|\le D_0eE\quad(e,E\ge2),
\tag{6}
\]

and for fixed input \((e,j)\), it has at most polynomial growth in the output variable and is \(O(\sqrt E)\) at the scalar origin. Its compact-column completions have the exact modular identity and complete reduced spectral expansion of round 18 §1. These assertions, positivity, and invertibility are mathematical premises, not consequences of archived checksums or finite arithmetic certificates.

For (2), the additional inherited upper conclusion is

\[
\limsup B^{-1}\log\|P_{\Omega_B}^{-1}\|\le8\pi.
\tag{7}
\]

Its proof uses the family of round 11 energy-evaluation estimates with every fixed \(q>4\pi\), not an estimate at the endpoint.

## Thermal functional closure

Define an auxiliary self-adjoint unitary Hankel involution on \(L^2((0,\infty),dE)\):

\[
(Hf)(e)=2\pi\int_0^\infty J_0(4\pi\sqrt{eE})f(E)\,dE.
\tag{8}
\]

The substitution \(E=r^2\) identifies it with the ordinary radial two-dimensional Fourier transform, so Hankel Plancherel gives \(H^2=I\). Put

\[
\phi_n(E)=e^{-2\pi E}L_n(4\pi E).
\]

These form an orthogonal complete basis, with squared norm \(1/(4\pi)\), and

\[
H\phi_n=(-1)^n\phi_n.
\tag{9}
\]

For a direct check of (9), apply (8) to the Laguerre generating function and use

\[
H(e^{-aE})(e)=\frac{2\pi}{a}e^{-4\pi^2e/a},\qquad a>0.
\]

The generating function is thereby sent from parameter \(z\) to parameter \(-z\).

For every reduced modular function \(F(iy)=F(i/y)\), set \(y=(1+z)/(1-z)\). Then \(F(iy)/\sqrt{1-z^2}\) is even in \(z\), whereas each positive-energy primary contributes the series

\[
\frac{\sqrt y\,e^{-2\pi yE}}{\sqrt{1-z^2}}
 =\sum_{n\ge0}\phi_n(E)z^n.
\tag{10}
\]

A scalar threshold contributes \((1-z)^{-1}\), whose coefficients all equal one. Hence every finite sum of odd \(\phi_n\) whose coefficient sum is zero is an exact thermal null functional, including when a threshold is present. A constant reduced modular term has only even coefficients and is also annihilated. Applying this statement to a compact-column completion yields an all-spin vector \(V_J(E)=v(E)\) satisfying

\[
(I+\mathcal R)V=0.
\tag{11}
\]

The same finite functional annihilates any exact modular repair with no vacuum change and with an exterior numerator bounded by C(E+2)^2.

We need (11) for a nonpolynomial \(v\). The following explicit approximation justifies that extension.

Suppose \(Hv=-v\), \(v(0)=0\), and \(v\) lies in the domain of the twelfth power of

\[
\mathcal L=-(E\partial_E^2+\partial_E)+4\pi^2E,
\qquad \mathcal L\phi_n=2\pi(2n+1)\phi_n.
\tag{12}
\]

Here the domain is the self-adjoint Laguerre realization; equivalently the basis coefficients \(a_n\) obey \(\sum_n(1+n)^{24}|a_n|^2<\infty\). In particular \(|a_n|\le C_v(1+n)^{-12}\), and the even coefficients vanish. The standard Laguerre inequality \(|\phi_n(E)|\le1\), together with the three-term recurrence, gives

\[
\sup_{E\ge0}(1+E)^m|\phi_n(E)|\le C_m(1+n)^m.
\]

The identity \(L_n'=-\sum_{j<n}L_j\) similarly gives

\[
\sup_{E\ge0}(1+E)^m|\phi_n'(E)|\le C_m(1+n)^{m+1}.
\tag{13}
\]

These bounds imply convergence in the weighted \(C^1\) norm with weight \((1+E)^8\). As \(\phi_n(0)=1\), the coefficient sum is \(v(0)=0\). The finite approximants

\[
v_N=\sum_{\substack{n\le N\\n\ {\rm odd}}}a_n\phi_n
 -\left(\sum_{\substack{n\le N\\n\ {\rm odd}}}a_n\right)\phi_1
\tag{14}
\]

are exact thermal null functionals, vanish at zero, and converge to \(v\) in that weighted \(C^1\) norm. In particular their error is \(O(E)\) at the scalar origin, uniformly with a coefficient tending to zero. Equation (5), the fixed-column kernel bound, and the degree-two exterior bound \(|r_J(E)|\le C(E+2)^2\) permit dominated convergence in all the required pairings. Therefore both (11) and the repair identity extend to this \(v\).

Special-function references use NIST DLMF version 1.2.8 (released 2026-09-15), inspected on 2026-09-22; the exact generating function is [DLMF 18.12.13](https://dlmf.nist.gov/18.12.E13), and the uniform Laguerre bound is [DLMF 18.14.8](https://dlmf.nist.gov/18.14.E8), read on 2026-09-22. Equations (9), (12)–(14) provide the needed domain and convergence details rather than assuming all Hankel-odd functions automatically define valid modular functionals.

## Explicit witness

Fix the integer \(\nu=32\), set \(\lambda=4\pi B\), and define

\[
f_{\nu,B}(E)=\mathbf1_{[0,B]}(E)
 (1-E/B)^{\nu/2}I_\nu(\lambda\sqrt{1-E/B}).
\tag{15}
\]

For readability write \(f_\nu=f_{\nu,B}\). Its exact Hankel transform is

\[
(Hf_\nu)(E)=\lambda^{\nu+1}\frac{J_{\nu+1}(s)}{s^{\nu+1}},
\qquad s=\lambda\sqrt{E/B-1}.
\tag{16}
\]

The quotient is defined by its entire power series in \(s^2\), so this includes the endpoint and the continuation for \(E<B\). In particular, for \(x=1-E/B>0\),

\[
(Hf_\nu)(E)=x^{-(\nu+1)/2}I_{\nu+1}(\lambda\sqrt x).
\tag{17}
\]

A short derivation avoids reliance on an unrecorded transform table. Substitute \(E=Br^2\) in (8), expand \(J_0(Kr)\) with \(K=4\pi\sqrt{eB}\), expand the modified Bessel factor, and use

\[
\int_0^1r^{2\ell+1}(1-r^2)^{\nu+k}\,dr
 =\frac{\ell!\,\Gamma(\nu+k+1)}{2\Gamma(\ell+\nu+k+2)}.
\]

Grouping \(n=\ell+k\) gives

\[
\int_0^1rJ_0(Kr)(1-r^2)^{\nu/2}I_\nu(\lambda\sqrt{1-r^2})\,dr
 =\frac{\lambda^\nu}{2^{\nu+1}}
 \sum_{n\ge0}\frac{((\lambda^2-K^2)/4)^n}{n!\,\Gamma(n+\nu+2)}.
\]

This is \(\lambda^\nu J_{\nu+1}(\sqrt{K^2-\lambda^2})/(\sqrt{K^2-\lambda^2})^{\nu+1}\). The outer factor \(4\pi B=\lambda\) gives (16). Both series converge absolutely and uniformly on the integration interval for fixed parameters.

Let

\[
d_\nu(\lambda)=I_\nu(\lambda)-I_{\nu+1}(\lambda),\qquad
v_B=\frac{f_\nu-Hf_\nu}{d_\nu(\lambda)}
 -\frac{f_{\nu+1}-Hf_{\nu+1}}{d_{\nu+1}(\lambda)}.
\tag{18}
\]

Only sufficiently large \(B\) are required. The fixed-order asymptotic gives

\[
d_\nu(\lambda)=\frac{(\nu+\tfrac12)e^\lambda}{\sqrt{2\pi}\,\lambda^{3/2}}
 (1+O_\nu(\lambda^{-1})),
\tag{19}
\]

so these denominators are positive there. It is immediate that

\[
Hv_B=-v_B,\qquad v_B(0)=1-1=0.
\tag{20}
\]

The function \(f_\nu\) is smooth at zero and vanishes to order \(\nu\) at \(B\). Repeated integration by parts against the Laguerre differential equation, twelve times, produces no endpoint term: the factor \(E\) kills the lower boundary, and derivatives up to order 23 vanish at \(B\). Its twelfth differential iterate is square integrable and compactly supported. Thus its Laguerre coefficients obey the bound used in (12). Equation (9) gives the identical coefficient bound for \(Hf_\nu\); the same holds for \(\nu+1\). This verifies the domain hypothesis in the thermal closure argument. In particular \(V_{B,J}(E)=v_B(E)\) is an exact all-spin null vector as in (11).

For the fixed-order modified-Bessel expansion and remainder, see [DLMF 10.40.1](https://dlmf.nist.gov/10.40.E1), read on 2026-09-22. Only fixed orders 32 and 33 and one or two asymptotic terms are used; no derivative order grows with \(B\).

## Exterior bound

On \(E\ge B\), both compact seeds vanish. For an integer \(k\ge0\), the elementary integral representations give

\[
|J_k(s)|\le1,\qquad
\left|\frac{J_k(s)}{s^k}\right|\le\frac1{2^k k!}\quad(s\ge0).
\tag{21}
\]

Equations (16), (19), and (21) imply, with constants depending only on \(\nu\),

\[
|v_B(E)|\le C B^{\nu+7/2}e^{-\lambda}\qquad(B\le E\le2B),
\tag{22}
\]

and

\[
|v_B(E)|\le C B^{3/2}e^{-\lambda}(E/B-1)^{-(\nu+1)/2}
 \le C B^{(\nu+4)/2}e^{-\lambda}E^{-(\nu+1)/2}
\quad(E\ge2B).
\tag{23}
\]

The \(\nu+1\) window obeys a faster large-\(E\) power and is absorbed in (23). Splitting into \([B,2B]\) and dyadic intervals and using (5) proves, for every fixed \(m\ge0\) with \(\nu>2m+1\),

\[
\int_B^\infty(1+E)^m|v_B(E)|\,d\mu(E)
 \le C_m B^{M_m}e^{-4\pi B},
\tag{24}
\]

for finite constants \(C_m,M_m\) independent of \(B\). Likewise,

\[
\int_B^\infty|v_B(E)|^2\,d\mu(E)
 \le C B^M e^{-8\pi B}.
\tag{25}
\]

The proof only needs \(m=1\) for the kernel form and \(m=2\) for the repair norm. Taking \(\nu=32\) leaves substantial room for the closure argument. Estimates against ordinary \(dE\) alone would not suffice for all spins; (24)–(25) explicitly use the cumulative all-spin measure.

## Interior bound

Fix \(0<t<1\), put \(x=1-t\), and write

\[
G_\nu(x)=
 \frac{x^{\nu/2}-x^{-(\nu+1)/2}}{\nu+1/2}
 -\frac{x^{(\nu+1)/2}-x^{-(\nu+2)/2}}{\nu+3/2}.
\tag{26}
\]

The same fixed-order modified-Bessel asymptotic applied to (17)–(19) gives

\[
v_B(tB)=\lambda x^{-1/4}e^{-\lambda(1-\sqrt x)}
 \bigl(G_\nu(x)+O_{\nu,t}(\lambda^{-1})\bigr).
\tag{27}
\]

The leading coefficient is strictly positive for every \(0<x<1\). To check this without numerical cancellation, put \(z=-\tfrac12\log x>0\), \(n=\nu+1/2\). Then

\[
G_\nu(x)=2e^{z/2}
 \left(\frac{\sinh((n+1)z)}{n+1}-\frac{\sinh(nz)}n\right)>0,
\]

because \(s\mapsto\sinh(sz)/s\) is strictly increasing for \(s>0\). The expansion is uniform when \(t\) ranges in a compact subset of \((0,1)\), including an interval of width \(1/B\) around any fixed \(t\). Therefore

\[
\lim_{B\to\infty}B^{-1}\log v_B(tB)
 =-4\pi(1-\sqrt{1-t}).
\tag{28}
\]

A fixed-width interval around \(tB\) in spin rows \(J=\pm1\) is inside \(\Omega_B\) for sufficiently large \(B\), and has reference mass bounded below by a positive constant times \(B^{-1}\). Its squared norm has exponential rate

\[
-8\pi(1-\sqrt{1-t}).
\tag{29}
\]

This argument deliberately avoids a more delicate expansion at fixed \(E\). To obtain the final sharp rate one fixes \(t>0\), takes the large-\(B\) limit, and only then lets \(t\downarrow0\).

## Inverse consequence

Let \(U_B=\mathbf1_{\Omega_B}V_B\) and \(W_B=\mathbf1_{\Omega_B^c}V_B\). All pairings are absolute: at zero \(v_B=O(E)\), at infinity (23) is sufficient, and all relevant spin sums are controlled by (5). The exact null identity gives

\[
\langle U_B,P_BU_B\rangle
 =\langle W_B,(I+\mathcal R)W_B\rangle.
\tag{30}
\]

Gram positivity gives nonnegativity; (6), (24) with \(m=1\), and (25) give

\[
0\le\langle U_B,P_BU_B\rangle\le e^{-8\pi B+O(\log B)}.
\tag{31}
\]

Let \(g_B\) be the nonzero-spin part of \(U_B\). By (29), for every fixed \(t\in(0,1)\),

\[
\liminf B^{-1}\log\|g_B\|^2
 \ge-8\pi(1-\sqrt{1-t}).
\tag{32}
\]

The Schur form is obtained by minimizing the full form over the scalar coordinate. Taking the actual scalar part of \(U_B\) gives

\[
\langle g_B,S_B^{\rm even}g_B\rangle
 \le\langle U_B,P_BU_B\rangle.
\]

Thus every fixed \(t\in(0,1)\) gives

\[
\liminf B^{-1}\log\|(S_B^{\rm even})^{-1}\|
 \ge8\pi\sqrt{1-t}.
\]

Letting \(t\downarrow0\) proves (1). The full even and unrestricted inverse norms are at least as large as this Schur inverse norm, and the unrestricted Schur inverse norm is at least as large as its even restriction. Their upper rates are all bounded by (7). This proves (2) for all four operators.

The witnesses vary with \(B\), but their exact null property has been proved for each \(B\) separately. The approximation constants in (12)–(14) need not be uniform in \(B\); no exchange of the Laguerre truncation limit with the large-\(B\) limit is used.

## Uniform repair consequence

For an exact local modular repair with no vacuum change, prescribed positive-energy measure \(\nu\) on \(\Omega_B\), and exterior continuous numerator \(r\) satisfying \(\mathcal N_B(r)<\infty\), the thermal closure identity is

\[
\sum_J\int_{\Omega_B}v_B(E)\,d\nu_J(E)
 +\sum_J\int_{\Omega_B^c}v_B(E)r_J(E)\,d\omega_J(E)=0.
\tag{33}
\]

This remains valid with an arbitrary scalar threshold because \(v_B(0)=0\). Take \(\nu=\delta_{(tB,0)}\) for fixed \(0<t<1\). Equation (24), now with \(m=2\), gives

\[
\mathcal N_B(r)\ge
 \frac{|v_B(tB)|}{\int_{\Omega_B^c}|v_B(E)|(E+2)^2\,d\mu(E)}.
\]

Consequently

\[
\boxed{\liminf_{B\to\infty}B^{-1}\log\mathcal N_B(r)
 \ge4\pi\sqrt{1-t}.}
\tag{34}
\]

This lower bound applies to the complete modular repair and includes any cancellation between its low inverse and anchor parts. It does not model a prescribed atom as a Hilbert vector. Comparing (34) with (3) gives \(q\sqrt{1-t}\ge4\pi\sqrt{1-t}\), proving (4) at any fixed fraction \(t\in(0,1)\).

## Source-specific consequence

There is also a consequence for the actual original gap-removal source \(\nu_b=-(\mu_a^{\rm base})_{0<E\le b}\), with \(b=\kappa a\), \(B=\beta a\), and fixed \(0<\kappa<\beta<1\). This paragraph additionally inherits the denominator-one vacuum factorization and exponentially smaller remainder estimates used in round 18 §6. No new assumption that the entire signed source is positive is made.

Define

\[
M(\kappa,\beta)=\max_{0\le x\le\kappa}
 \bigl(\sqrt x+\sqrt{\beta(\beta-x)}\bigr).
\tag{35}
\]

The explicit scalar leading contribution, (27), and the vacuum exponential give the rate

\[
\lim_{a\to\infty}a^{-1}
 \log\left|\sum_J\int v_{\beta a}(E)\,d\nu_{\kappa a,J}(E)\right|
 =4\pi\bigl(M(\kappa,\beta)-\beta\bigr).
\tag{36}
\]

Here is the cancellation check. On every macroscopic interval \(E/a\in[\delta,\kappa]\), (27) is uniformly positive, and the denominator-one vacuum term is nonnegative. The scalar row on a fixed-width interval near a maximizer in (35) supplies the lower exponential rate; if the maximizer is the endpoint, take the interval immediately below it. The prefactor from the exact vacuum factorization has a positive limit at every fixed positive \(x\). All-spin leading terms have no larger rate because \(\mathcal S(E,J)\le2\sqrt E\) and their cumulative reference measure is polynomial. Since \(\beta<1\), \(M(\kappa,\beta)-\beta>0\). At sufficiently small \(\delta\), the region \(E\le\delta a\) has at most rate \(4\pi\sqrt\delta\), as \(v_B\) has a polynomial upper bound on \([0,B]\); this is strictly smaller than (36). The scalar near-zero numerator and \(v_B(0)=0\) ensure integrability there.

The non-leading vacuum remainder is bounded by the maximum of

\[
2\pi\sqrt x+4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),
\qquad 0\le x\le\kappa.
\]

Its maximum is strictly smaller than (36): pointwise the leading exponent is strictly larger for \(x>0\), while at \(x=0\) both are zero and the leading maximum is positive. Compactness makes the maximum gap strict. Theta atoms contribute at most polynomial growth. These facts rule out cancellation of the leading positive term and prove (36).

Applying (33) and (24) to the actual repair gives

\[
\boxed{\liminf_{a\to\infty}a^{-1}\log\mathcal N_{\beta a}(r_{\rm gap})
 \ge4\pi M(\kappa,\beta).}
\tag{37}
\]

The maximizer is elementary:

\[
M(\kappa,\beta)=
\begin{cases}
\sqrt\kappa+\sqrt{\beta(\beta-\kappa)},
 &\kappa\le\beta/(1+\beta),\\
\sqrt{\beta(1+\beta)},
 &\kappa\ge\beta/(1+\beta).
\end{cases}
\tag{38}
\]

This matches the infimum of the leading unweighted costs supplied by the inherited bounds as their allowed fixed geometry varies and \(q\downarrow4\pi\), in the endpoint regime. It does not assert that one fixed geometry attains an upper bound with \(q=4\pi\). Thus a smaller source-specific bound for this *polynomial exterior norm* cannot remove that exponential cost. A source-specific estimate of the spatially varying *relative* error remains a distinct possibility.

## Actual inverse energy consequence

The same source overlap also supplies a lower bound for the energy norm used in the inherited inverse estimate. Keep the source and parameter regime of (35), and write

\[
h_a=\mathbf1_{\Omega_B}\mathcal R\nu_b,\qquad
Q_a=\langle h_a,P_B^{-1}h_a\rangle.
\tag{39}
\]

The real-kernel estimates and compact input support put \(h_a\) in the prescribed low Hilbert space; its scalar component is \(O(\sqrt E)\) at zero. Kernel symmetry, the global null identity, and absolute convergence give

\[
\langle U_B,h_a\rangle
 =-\langle V_B,\nu_b\rangle-\langle W_B,\mathcal R\nu_b\rangle.
\tag{40}
\]

The fixed-input polynomial kernel bound and (24) imply

\[
|\langle W_B,\mathcal R\nu_b\rangle|
 \le\operatorname{poly}(a)e^{-4\pi\beta a}
 \sum_J\int\sqrt e\,d|\nu_{b,J}|(e)
 \le\exp\{4\pi(\sqrt\kappa-\beta)a+o(a)\}.
\tag{41}
\]

The last source-mass estimate is the same absolute vacuum bound already used for the upper side of (36). Since \(M(\kappa,\beta)>\sqrt\kappa\) for \(\kappa<\beta\), this tail term is exponentially smaller than the overlap in (36), including its sign. Therefore (40) has logarithmic rate \(4\pi(M-\beta)\).

Energy Cauchy–Schwarz for the positive invertible operator \(P_B\) gives

\[
|\langle U_B,h_a\rangle|
 \le\sqrt{\langle U_B,P_BU_B\rangle}\sqrt{Q_a}.
\]

Using (31) proves

\[
\boxed{\liminf_{a\to\infty}a^{-1}\log\sqrt{Q_a}
 \ge4\pi M(\kappa,\beta).}
\tag{42}
\]

Thus the sharp polynomial-norm obstruction is accompanied by a source-specific obstruction in the actual inverse quadratic norm. A smaller exponential upper bound for that norm cannot explain a κ improvement. This still does not prohibit cancellation or a sharper spatial profile in the final relative error: that error is a different quantity.

The inherited all-q family also gives a matching upper rate for this particular energy. For every fixed q > 4π, round 11 (4.14)–(4.16) bounds √Qₐ by a geometry-dependent polynomial times W_(B,q)(ν_b). The exact all-spin source maximum is [Proposition 1 of the rate analysis](rate.md): with r = q/(4π), its rate is 4πM_r(κ,β). Therefore the limsup of a⁻¹log√Qₐ is at most 4πM_r for every fixed r > 1. The function M_r is continuous in r, being the maximum of a continuous function on the compact interval [0,κ]. Taking r down to one after the large-a limit gives

\[
\boxed{\lim_{a\to\infty}a^{-1}\log\sqrt{Q_a}
=4\pi M(\kappa,\beta),\qquad0<\kappa<\beta<1.}
\tag{43}
\]

Here Qₐ, hₐ, and P_B do not depend on the auxiliary proof geometry or anchor, so all fixed-q upper estimates bound the same quantity. This is why the limiting upper rate proves equality for the inverse energy, whereas the earlier complete-repair comparison does not establish endpoint attainment for one fixed anchor geometry. This additional step was independently checked in [the source-energy review](../work/inverse-review.md).

## Scope limit and audit

The original round-18 cubic witness proves only the weaker lower coefficients \(4\pi\) for inverse growth and \(2\pi\) for uniform repair. That proof appears internally sound under its exact modularity and kernel premises. The new witness changes with the cutoff, and exploiting that freedom is what improves both coefficients.

The new all-spin Hankel construction does not contradict round 16's \(\Theta(\sqrt B)\) scalar inverse logarithm. Each new vector has infinitely many spin rows, and the auxiliary transform (8) is distinct from the canonical scalar Mellin involution.

The inverse lower bound does not by itself estimate the actual gap source. Equation (37) adds a source-specific statement, but its norm is still an unweighted polynomial exterior norm. The positivity budget used in the κ construction is instead an energy- and spin-dependent majorant proportional to \(\exp(2\pi\sqrt a\,\mathcal S(E,J))\). The exterior tail (23) is polynomial. Therefore its absolute pairing with that majorant is generally infinite, and (33) cannot be divided by that majorant's integral to deduce a relative-error obstruction. This is a concrete limitation, not an omitted convergence detail.

Accordingly, these results identify sharp exponential coefficients for the inherited inverse and uniform polynomial-norm repair mechanism, but do not prove the golden-ratio κ endpoint optimal over the allowed construction class. They do not improve the feasible κ interval, settle its endpoint, or exclude a refined spatial estimate, a correlated initialization/anchor choice, or another permitted repair architecture.

## Reproducible normalization check

The analytic transform proof above has a separate finite sanity check in [verify-window.py](../output/verify-window.py), with the complete recorded output in [window-check.json](../output/window-check.json). The check compares direct quadrature of (8) against (16) at orders 0, 1, 4, and 32, at six energies below, at, and above the cutoff. With pinned `mpmath==1.3.0` and 80 decimal digits, all 24 scaled absolute errors are below `1e-60`.

```sh
uv run --with mpmath==1.3.0 research/modular-bootstrap-kappa-bound/output/verify-window.py
```

These checks test the normalization and endpoint continuation at finite parameters. They do not certify a full inverse, the Laguerre closure argument, all-spin integrability, or an asymptotic rate; those conclusions rest on the analytical proof.
