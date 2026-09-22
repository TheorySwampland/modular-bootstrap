# Physical cost Gram reduction

Date: 2026-09-22. This note reduces the exact weighted physical moment cost to a positive Gram matrix up to a polynomial factor. It also removes the higher-denominator and continued-central vacuum contribution with a uniform dual-norm error through order \(N=\lfloor a/4\rfloor\). The remaining source is the explicit denominator-one source integrated over the full low band and every allowed spin, not evaluation at the source endpoint.

The input is the exact positive Stieltjes cardinal formula and sharpened norm estimate in [physical-moment-cost.md](physical-moment-cost.md). The benchmark is \(\kappa=1/10\), \(\beta=1/5\), \(\gamma=1/4\), and \(a\ge100\).

## Exact quadratic reduction

Write

\[
I=[A,B]=[4/25,1/5],\qquad \ell=1/25,
\qquad D=2N+66,\qquad L=N+33,
\]

\[
f_i(x)=v_{32+i,\,a/4}(a(1-x)/4),\qquad
h_i(x)=e^{-\pi a\sqrt x}f_i(x),\quad 0\le i\le N.
\]

Define the positive density

\[
\rho_a(x)=\frac{H_{a,0}(a(1-x)/4)e^{\pi a\sqrt x}}{1-x}
=\frac{\epsilon_0\exp\{\pi a[\sqrt x+2\sqrt{1-x}]\}}
 {(1-x)[a(5-x)/4+1]^{10}},
\]

\[
k_i(x)=\rho_a(x)h_i(x),\qquad
G_{ij}=\int_I k_i(x)k_j(x)\,dx.
\tag{1}
\]

The matrix G is positive definite by exact physical independence and analyticity. For a coefficient vector c, let \(f_c=\sum_i c_i f_i\), and similarly for h and k. The actual shell denominator is exactly

\[
\mathcal D_a(f_c)=\int_I|k_c(x)|\,dx.
\tag{2}
\]

Let \(b_i=\mathcal L_a(f_i)\) be the actual all-spin vacuum-source moments, and let

\[
W_{N,a}=\sup_{c\ne0}\frac{|c^{\mathsf T}b|}{\|k_c\|_{L^1[I]}},
\qquad B_{N,a}=\sqrt{b^{\mathsf T}G^{-1}b}.
\tag{3}
\]

Thus W is precisely the minimum critical relative norm of an exact scalar-shell moment match, by the already proved duality. Put

\[
M_{N,a}=6(D+1)(5D+a+4)(1+D^2).
\tag{4}
\]

Then

\[
\boxed{\frac{B_{N,a}}{\sqrt\ell}
\le W_{N,a}\le2\sqrt{M_{N,a}}\,B_{N,a}.}
\tag{5}
\]

In particular, for \(N(a)=\lfloor\theta a\rfloor\), with any fixed \(\theta\ge0\), the quadratic norm B and the exact physical weighted \(L^1\) dual W have the same upper and lower exponential rates. Equation (5) does not calculate that rate. It identifies an exact quadratic extremal problem whose exponential behavior would calculate it.

## Cardinal derivative bound

Set \(q=\lceil3L/2\rceil\). For arbitrary distinct shell nodes \(\xi_0,\ldots,\xi_D\), the positive determinant proof in the base note gives an exact identity on all of I,

\[
h(x)=\sum_{j=0}^D B_j(x)\ell_j(x)h(\xi_j),
\tag{6}
\]

where \(\ell_j\) are polynomial Lagrange cardinal functions and \(B_j\) are positive smooth functions satisfying \(B_j(\xi_j)=1\). The identity is valid across the interpolation nodes by continuity. More explicitly,

\[
B_j(x)=\frac{A_\lambda(x)}{A_\lambda(\xi_j)}
 \frac{1-x}{1-\xi_j}\,R_j(x),
\qquad A_\lambda(x)=e^{-\lambda\sqrt x}I_0(\lambda\sqrt x),
\qquad \lambda=\pi a,
\tag{7}
\]

and \(R_j(x)\) is a positive average, with respect to the determinant integral at the fixed original nodes, of

\[
\prod_{s=1}^{q+1}\frac{\xi_j-t_s}{x-t_s},
\qquad t_s<0.
\]

This is the equality underlying the one-sided comparison in the base note. For \(x\in I\), logarithmic differentiation gives

\[
\left|\frac{R_j'(x)}{R_j(x)}\right|
\le\frac{q+1}{A}.
\tag{8}
\]

The derivatives pass under the positive integral because the extra reciprocal factors are bounded by \(1/A\); the previously justified infinite-measure integral remains integrable.

The Bessel recurrence and \(I_2(z)<I_1(z)\) give

\[
\frac{I_1(z)}{I_0(z)}>\frac{z}{z+2}.
\]

Therefore

\[
\left|\frac{A_\lambda'(x)}{A_\lambda(x)}\right|
=\frac{\lambda}{2\sqrt x}
 \left(1-\frac{I_1(\lambda\sqrt x)}{I_0(\lambda\sqrt x)}\right)
<\frac1x\le\frac1A.
\tag{9}
\]

Together with the factor \((1-x)/(1-\xi_j)\), this proves

\[
| (\log B_j)' |
\le C_D:=\frac{q+2}{A}+\frac1{1-B}
=\frac{25q+55}{4}\le5D.
\tag{10}
\]

The last inequality uses \(q\le3D/4+1/2\) and \(D\ge66\).

For the physical weight, direct differentiation gives

\[
(\log\rho_a)'=
\frac{10a}{a(5-x)+4}+\frac1{1-x}
+\pi a\left(\frac1{2\sqrt x}-\frac1{\sqrt{1-x}}\right).
\tag{11}
\]

The bracket is nonnegative on I because \(x\le1/5\), and it is at most \(1/4\) because \(\sqrt x\ge2/5\) and \(\sqrt{1-x}\le1\). Thus, using \(\pi<4\),

\[
0<(\log\rho_a)'<a+\frac{10}{3}.
\tag{12}
\]

Multiplying (6) by \(\rho_a(x)\) produces the exact cardinal formula for k, with positive amplitude factors

\[
\widetilde B_j(x)=\frac{\rho_a(x)}{\rho_a(\xi_j)}B_j(x),
\qquad |(\log\widetilde B_j)'|\le K:=5D+a+4.
\tag{13}
\]

Fix any x in I, and choose a subinterval of I of length \(\delta=1/K\) containing x. This is possible since \(K>25\). Take the \(D+1\) Chebyshev extremal nodes of this subinterval. Since \(\widetilde B_j(\xi_j)=1\), throughout the subinterval

\[
|\widetilde B_j|\le e,\qquad |\widetilde B_j'|\le Ke.
\tag{14}
\]

The ordinary cardinal functions at those nodes satisfy

\[
\sum_{j=0}^D|\ell_j(x)|\le2(D+1),\qquad
\sum_{j=0}^D|\ell_j'(x)|\le\frac{2D^2(D+1)}\delta.
\tag{15}
\]

For completeness, map the subinterval to \([-1,1]\). At the nodes \(t_j=\cos(j\pi/D)\), discrete cosine orthogonality gives

\[
\ell_j(t)=\frac{\alpha_j}{D}
\left[1+2\sum_{r=1}^{D-1}\cos(rj\pi/D)T_r(t)
+\cos(j\pi)T_D(t)\right],
\]

where \(\alpha_j=1\) at interior nodes and \(\alpha_j=1/2\) at the endpoints. Hence \(|\ell_j|\le2\). Also \(|T_r'|\le r^2\), since \(T_r'(\cos t)=r\sin(rt)/\sin t\) and \(|\sin(rt)|\le r|\sin t|\). The same formula gives \(|d\ell_j/dt|\le(2D^2+1)/3\le D^2\). Rescaling by \(2/\delta\) proves (15). No derivative estimate for an approximately polynomial h is used.

Differentiate the exact cardinal formula for k at the fixed x, treating the chosen nodes as fixed for that differentiation. Equations (14)–(15) imply

\[
|k'(x)|\le2e(D+1)(K+D^2/\delta)\|k\|_{L^\infty[I]}
\le M_{N,a}\|k\|_{L^\infty[I]},
\tag{16}
\]

because \(e<3\) and \(\delta=1/K\). The point x was arbitrary, including either shell endpoint with a one-sided subinterval, so (16) holds uniformly on I.

## Norm comparison

Let \(P=\|k\|_{L^\infty[I]}\). The derivative bound (16) ensures that \(|k|\ge P/2\) within distance \(1/(2M_{N,a})\) of a maximizer. At least a one-sided interval of that length lies in I, since \(M_{N,a}>1/\ell\). Therefore

\[
P\le4M_{N,a}\|k\|_{L^1[I]},
\qquad
\|k\|_{L^2[I]}^2\le P\|k\|_{L^1[I]},
\]

\[
\|k\|_{L^2[I]}\le2\sqrt{M_{N,a}}\|k\|_{L^1[I]},
\qquad
\|k\|_{L^1[I]}\le\sqrt\ell\|k\|_{L^2[I]}.
\tag{17}
\]

The quadratic dual norm is exactly \(B_{N,a}\), since \(\|k_c\|_2^2=c^{\mathsf T}Gc\). Taking dual norms in (17) proves (5). The proof controls every physical linear combination, including cancellations whose precision grows exponentially with a.

## Uniform replacement of the vacuum source

Let \(q^{(1)}_{a,J}\) be the exact denominator-one ordinary vacuum numerator, and define its distributed all-spin functional

\[
\mathcal L_a^{(1)}(f)=
\sum_{|J|\le\kappa a}\int_{|J|}^{\kappa a}
 f(1-4E/a)q^{(1)}_{a,J}(E)\,d\omega_J(E).
\tag{18}
\]

For the scalar row the lower limit is understood as the ordinary improper integral at zero. Let \(W_{N,a}^{(1)}\) be its dual norm with the same shell denominator as W, and let \(b_i^{(1)}=\mathcal L_a^{(1)}(f_i)\).

The exact source in (18) has the elementary positive formula from [round 11, §6](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md),

\[
q^{(1)}_{a,J}(E)=2\mathfrak d_a(E+J)\mathfrak d_a(E-J),
\qquad
\mathfrak d_a(v)=2\sinh(\alpha_a\sqrt v)\sinh(\alpha_a'\sqrt v),
\tag{18a}
\]

where \(\alpha_a=\pi(\sqrt a+\sqrt{a-2})\), \(\alpha_a'=\pi(\sqrt a-\sqrt{a-2})\), and \(\alpha_a\alpha_a'=2\pi^2\). This product form avoids subtracting close hyperbolic cosines. Its value at \(v=0\) is understood by continuity.


Equations (V2) and (V6) of the inherited [vacuum global constants](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md) give, for \(a\ge100\),

\[
|q^{\rm vac}_{a,J}(E)-q^{(1)}_{a,J}(E)|
\le512aE\,e^{2\pi\sqrt{aE}}
\tag{19}
\]

on every physical row. For nonzero spin, \(E\ge|J|\ge1\) is within (V6). For scalar output, the continued central term vanishes, and the normal-series bound (V2) holds for all \(E>0\); its coefficient \(1280/3\) is less than 512. Thus (19) preserves the factor E down to the scalar origin.

The source phase

\[
\pi\sqrt{1-4y}+2\pi\sqrt y
\]

is increasing through \(0\le y\le\kappa=1/10\), since its stationary point is \(y=1/8\). Its maximum on the source interval is \(4\pi M_\gamma-2\pi\sqrt\kappa\). Using the cumulative all-spin measure bound at \(\kappa a\ge10\),

\[
|\mathcal L_a(f)-\mathcal L_a^{(1)}(f)|
\le\frac{384}{25}a^3
 e^{(4\pi M_\gamma-2\pi\sqrt\kappa)a}
 \|h\|_{L^\infty[3/5,1]}.
\tag{20}
\]

Insert the refined interpolation bound \(5000D^4 82^D\) and the exact scalar-shell denominator estimate. It follows that

\[
\boxed{|W_{N,a}-W_{N,a}^{(1)}|\le\varepsilon_{N,a},}
\]

\[
\boxed{\varepsilon_{N,a}=
\frac{76800\,3^{10}}{\epsilon_0}
 a^{13}D^4\,82^D
 e^{-(w_{\min}+2\pi\sqrt\kappa)a}.}
\tag{21}
\]

This is a bound for the difference of the full dual functionals, not a componentwise relative error estimate. It therefore remains valid for exponentially cancelling coefficient vectors.

For any \(N(a)=\lfloor\theta a\rfloor\) with \(0\le\theta\le1/4\),

\[
\limsup_{a\to\infty}a^{-1}\log\varepsilon_{N,a}
\le2\theta\log82-w_{\min}-2\pi\sqrt\kappa
<-\frac13.
\tag{22}
\]

Indeed \(\log82<9/2\), \(w_{\min}>3/5\), \(\pi>157/50\), and \(\sqrt{1/10}>79/250\) make the right side at \(\theta=1/4\) less than \(-4181/12500<-1/3\). For \(\theta=6/25\), the same bound is less than \(-2/5\).

## Finite certificate

Define

\[
B_{N,a}^{(1)}=\sqrt{(b^{(1)})^{\mathsf T}G^{-1}b^{(1)}}.
\]

Combining (5), applied to the denominator-one functional, with (21), gives the exact two-sided enclosure

\[
\boxed{
\max\left(0,\frac{B_{N,a}^{(1)}}{\sqrt\ell}-\varepsilon_{N,a}\right)
\le W_{N,a}
\le2\sqrt{M_{N,a}}B_{N,a}^{(1)}+\varepsilon_{N,a}.}
\tag{23}
\]

No inverse needs to be certified for a lower bound. Every nonzero rational coefficient vector c gives

\[
\boxed{W_{N,a}\ge
\frac{|c^{\mathsf T}b^{(1)}|}
 {\sqrt{\ell\,c^{\mathsf T}Gc}}-\varepsilon_{N,a}.}
\tag{24}
\]

One should evaluate \(c^{\mathsf T}Gc\) directly as the single positive integral \(\int_I k_c^2 dx\), rather than subtract nearly cancelling matrix entries. Validated lower and upper enclosures for the numerator and this square integral give a rigorous finite-a certificate. A quadratic witness approximating \(G^{-1}b^{(1)}\) is a useful way to choose c, but any exact rational c is admissible.

The uniform error (21) contains the large fixed factor \(82^{66}\). It can therefore be inefficient at moderate finite a even though its asymptotic rate is negative. For a chosen witness c, retain the more precise source-dependent error instead. Put \(\widehat f_c(E)=f_c(1-4E/a)\) and define the positive low-band measure

\[
d\tau_a(E,J)=512aE e^{2\pi\sqrt{aE}}\,d\omega_J(E),
\qquad 0<E\le\kappa a,
\]

\[
T_a=\int d\tau_a,\qquad R_c=\int\widehat f_c(E)^2\,d\tau_a,
\qquad Q_c=\int_I k_c(x)^2\,dx.
\tag{25}
\]

By (19) and Cauchy–Schwarz,

\[
|\mathcal L_a(f_c)-\mathcal L_a^{(1)}(f_c)|
\le\int|\widehat f_c|\,d\tau_a\le\sqrt{T_aR_c}.
\]

Thus an alternative exact finite-a certificate is

\[
\boxed{W_{N,a}\ge
\frac{\bigl(|c^{\mathsf T}b^{(1)}|-\sqrt{T_aR_c}\bigr)_+}
 {\sqrt{\ell Q_c}}.}
\tag{26}
\]

This uses positive square integrals for the remainder and denominator, preserves cancellation in the chosen witness, and has no global interpolation prefactor. One may use whichever of (24) and (26) is stronger. If useful, the cumulative measure estimate gives the explicit upper bound \(T_a\le(384/25)a^3e^{2\pi\sqrt\kappa a}\) without quadrature.

## Integral preparation

Every source sum is finite. For \(J\ne0\), put \(E=\sqrt{J^2+t^2}\), with \(0\le t\le\sqrt{(\kappa a)^2-J^2}\). Then

\[
d\omega_J=dt/E,\qquad d\tau_a=512a e^{2\pi\sqrt{aE}}dt.
\tag{27}
\]

For the scalar row, put \(E=s^2\), with \(0\le s\le\sqrt{\kappa a}\). Its remainder measure becomes

\[
d\tau_a=1024a s e^{2\pi\sqrt a\,s}ds.
\tag{28}
\]

These substitutions remove the spin-edge singularity and the scalar square-root endpoint from the positive remainder integrals.

For the denominator-one source, use the entire function of v

\[
\chi_a(v)=\operatorname{sinhc}(\alpha_a\sqrt v)
\operatorname{sinhc}(\alpha_a'\sqrt v),
\qquad \operatorname{sinhc}(z)=\frac{\sinh z}{z},\quad
\operatorname{sinhc}(0)=1.
\]

Each factor is entire in v by its even power series. Equivalently, \(\operatorname{sinhc}(\alpha\sqrt v)={}_0F_1(;3/2;\alpha^2v/4)\), which avoids a square-root branch in validated complex quadrature. The identity follows term by term from \((3/2)_m m!=(2m+1)!/4^m\). Formula (18a) becomes

\[
\mathfrak d_a(v)=4\pi^2v\chi_a(v),\qquad
q^{(1)}_{a,J}(E)=32\pi^4(E^2-J^2)\chi_a(E+J)\chi_a(E-J).
\tag{29}
\]

Hence in a nonzero-spin row

\[
q^{(1)}_{a,J}(E)d\omega_J
=32\pi^4\frac{t^2}{E}\chi_a(E+J)\chi_a(E-J)dt.
\tag{30}
\]

In the scalar row the same expression simplifies to \(32\pi^4E\chi_a(E)^2dE\), or \(64\pi^4s^3\chi_a(s^2)^2ds\). All endpoint values are regular. Evaluating \(\alpha_a'=2\pi^2/\alpha_a\) also avoids subtracting close square roots. These explicit formulas prepare finite smooth or analytic integrals for validated interval or Taylor quadrature. They require no continued-central-term evaluator, infinite denominator sum, or limiting source functional.

There is also a finite upper-certificate option that avoids computing a remainder Gram matrix. For \(n=32+i\), write every Bessel value below at \(\lambda=\pi a\), and put

\[
K_i=\frac{I_n+I_{n+1}}{d_n}
+\frac{I_{n+1}+I_{n+2}}{d_{n+1}},\qquad
T_a^{\rm up}=1536a(\kappa a)^2e^{2\pi\sqrt\kappa a}.
\tag{31}
\]

The positive series give \(0\le P_j(x),Q_j(x)\le I_j(\lambda)\) for \(0\le x\le1\), including the continuous value of Q at zero. Thus \(|f_i(x)|\le K_i\), and (19) gives \(|b_i-b_i^{(1)}|\le K_iT_a^{\rm up}\). The triangle inequality for the \(G^{-1}\) norm consequently proves

\[
\|b-b^{(1)}\|_{G^{-1}}
\le E_{N,a}^{\rm up}:=
T_a^{\rm up}\sum_{i=0}^N K_i\sqrt{(G^{-1})_{ii}}.
\tag{32}
\]

Combining this with (5) gives the actual-source upper certificate

\[
\boxed{W_{N,a}\le
2\sqrt{M_{N,a}}\left(B_{N,a}^{(1)}+E_{N,a}^{\rm up}\right).}
\tag{33}
\]

This requires certified upper bounds on the inverse diagonal and the quadratic denominator-one norm, but only the original shell Gram matrix and source vector. The off-diagonal error correlations are covered by the triangle inequality. Whether this bound is small at a chosen finite a is a computational question; separate exponential sizes alone do not prove it.

The separate [finite-scale certificate](physical-cost-certificate.md) evaluates \((a,N)=(200,4)\) and \((200,12)\) with validated ball integration and interval matrix inversion, using the upper-certificate route (31)–(33). The actual source has 21 distinct symmetry-reduced spin rows, one with zero-length support. Both calculations also lie in the proved physical window positivity regime, although the Gram argument itself needs only independence. The direct rational-witness option (26) remains an alternative.

An upper enclosure for \(B^{(1)}\) distinguishes the actual cost from a poor witness. The polynomial gap in (23) gives an explicit finite-a uncertainty. The two computed records certify finite profiles; they are not a parameter scan or evidence by themselves for an asymptotic exponent.

A certified value \(W_{N,a}>1\) would exclude an exact match of those moments by a scalar profile within the stated reserve at that finite a. It would not prove an asymptotic obstruction, exclude an output supported on a larger shell, or settle the full Schur-energy problem. Conversely, a small cost for this moment family would not control the omitted thermal moments. The remaining analytic task is the large-a rate of the explicit distributed-source Gram norm in (23). The proposed slopes 0.24 and 0.25 would probe the cost geometry near the limiting model ceiling; they are not claimed to be necessary for the sufficient remote-observation energy cap. That cap is less restrictive than forcing the original base energy, so the growing-window threshold derived for the latter must not be transferred to it. The Gram reduction itself is uniform in N and applies equally to the smaller slopes relevant to that separate sufficient-energy test.



## Explicit scalar output

The Gram representation also gives a finite formula for an exact moment-matching output. Use the actual all-spin source vector b, and define

\[
u=G^{-1}b,\qquad z_a(x)=\sum_{i=0}^N u_i k_i(x),
\]

\[
r_{a,0}(E)=H_{a,0}(E)z_a(1-4E/a)
\quad\left(\frac a5<E<\frac{21a}{100}\right),
\qquad r_{a,J}(E)=0\quad\text{otherwise}.
\tag{34}
\]

The scalar numerator is set to zero at the shell endpoints as well. Its topological support may contain those endpoints, and the induced ordinary measure has no endpoint atom. Since \(k_j(x)=H_{a,0}(a(1-x)/4)f_j(x)/(1-x)\), the exact moment identity is

\[
\int_{a/5}^{21a/100}f_j(1-4E/a)r_{a,0}(E)\frac{dE}{E}
=\int_I k_j(x)z_a(x)\,dx
=(Gu)_j=b_j.
\tag{35}
\]

Thus (34) matches the actual distributed vacuum-source target in every required order. This is a direct finite-dimensional Riesz construction and does not require extraction of a weighted \(L^1\) dual maximizer. Moreover,

\[
\|z_a\|_{L^2[I]}^2=u^{\mathsf T}Gu
=b^{\mathsf T}G^{-1}b=B_{N,a}^2.
\tag{36}
\]

The derivative estimate (16) applies to \(z_a\). In fact it yields the useful bound

\[
\boxed{\|r_a/H_a\|_\infty
=\|z_a\|_{L^\infty[I]}
\le\sqrt{3M_{N,a}}\,B_{N,a}.}
\tag{37}
\]

To prove it, write \(P=\|z_a\|_\infty\) and choose a maximizer \(x_0\). If \(P=0\), there is nothing to show. Otherwise one of the two sides from \(x_0\) has available length at least \(\ell/2\). Since the explicit value in (4) satisfies \(M_{N,a}>2/\ell\), that side contains an interval of length \(1/M_{N,a}\). The derivative bound gives

\[
|z_a(x_0\pm t)|\ge P(1-M_{N,a}t),
\qquad 0\le t\le1/M_{N,a},
\]

with the sign selecting this side. Hence

\[
B_{N,a}^2\ge
P^2\int_0^{1/M_{N,a}}(1-M_{N,a}t)^2dt
=\frac{P^2}{3M_{N,a}},
\]

which proves (37). The simpler half-height estimate would give \(\sqrt{8M_{N,a}}B_{N,a}\); the triangular integration retains the better constant with the same hypotheses.

Together with (32), this gives the explicitly constructed actual-source bound

\[
\boxed{\|r_a/H_a\|_\infty
\le\sqrt{3M_{N,a}}
 \left(B_{N,a}^{(1)}+E_{N,a}^{\rm up}\right).}
\tag{38}
\]

The right side is \(\sqrt3/2\) times the earlier moment-cost upper certificate (33). Thus any validated numerical upper bound on (33) also certifies this explicit profile after multiplication by that factor.

The distinction between the actual and denominator-one coefficients remains exact. With \(u^{(1)}=G^{-1}b^{(1)}\), the profile built from \(u^{(1)}\) matches only the denominator-one source. The correction

\[
\delta u=G^{-1}(b-b^{(1)}),\qquad
\delta z_a=\sum_i\delta u_i k_i
\]

restores the full source moments, and its relative cost obeys

\[
\|\delta z_a\|_\infty
\le\sqrt{3M_{N,a}}\,\|b-b^{(1)}\|_{G^{-1}}
\le\sqrt{3M_{N,a}}\,E_{N,a}^{\rm up}.
\tag{39}
\]

The same formula also makes the growing-family existence theorem explicit. Equation (5) gives \(B_{N,a}\le\sqrt\ell W_{N,a}\), so (37) and the physical moment-cost theorem imply, for every \(a\ge100\),

\[
\|r_a/H_a\|_\infty
\le\sqrt{3M_{N,a}\ell}\,
\frac{165000\,3^{10}}{\epsilon_0}
 a^{13}D^4\,82^D e^{-w_{\min}a}.
\tag{40}
\]

If \(N(a)=\lfloor\theta a\rfloor\), the additional factor \(\sqrt{3M_{N,a}\ell}\) is polynomial in a. Hence the actual-source Riesz output satisfies

\[
\limsup_{a\to\infty}a^{-1}\log\|r_a/H_a\|_\infty
\le2\theta\log82-w_{\min}.
\tag{41}
\]

In particular, the explicit finite-matrix formula (34) with \(N(a)=\lfloor a/16\rfloor\) matches all orders \(32\le n\le32+N(a)\) exactly and has relative-cost exponent strictly less than \(-3/80\). The coefficients are those of the actual all-spin source vector, not its leading asymptotic evaluation data.

These formulas are statements for the full source vector b, whether or not its exact entries have been numerically evaluated. The construction is a real signed scalar shell numerator for the stated finite family of moments. It imposes no threshold equation and supplies no complete Schur-energy bound.

## Review

The Gram reduction, finite-certificate formulas, and explicit-output corollary (1)–(41) passed [independent review](../work/physical-cost-gram-review.md). Separate reviews checked the local positive-cardinal derivative argument, including the infinite Stieltjes measure and endpoint differentiation, and the distributed-source remainder estimate. The inverse-diagonal upper certificate also passed a separate check. The explicit Riesz output, endpoint normalization, sharper triangular peak bound, actual-source correction, and unchanged growing-family exponent received a supplemental review, including an independent check of the peak estimate. The auxiliary Bessel factor was renamed to \(A_\lambda\) to distinguish it from the physical basis element \(k_0\); the source-error prose was clarified to identify which integrals are positive. No mathematical correction to the bounds was required.

The Gram reduction, the uniform source replacement, and the finite-certificate implications are proved statements. The analytic proof does not rely on a computed Gram matrix. The separate [finite-scale certificate](physical-cost-certificate.md) supplies validated full-source calculations and explicit-profile bounds; its computation and independent audit are distinct from this analytic review.

The [exact arithmetic checker](verify-physical-cost-gram.py) and [record](physical-cost-gram-certificate.json) retain the finite rational constants used in the proof.
