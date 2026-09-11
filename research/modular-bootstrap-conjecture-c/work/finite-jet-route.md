# Fixed finite modular jet

Date: 2026-09-12. Status: analytic finite-constraint theorem; no proof or counterexample for Conjecture C.

For every fixed finite derivative order, the full mixed thermal and angular \(S\)-crossing constraints at \(i\) admit finite positive integer spectra whose gap slope tends to \(1/6\). The construction keeps integer spin, the exact Virasoro vacuum, strict exclusion of nonvacuum chiral primaries and convergence at every positive temperature. It imposes only the specified finite \(S\)-jet, not full modular invariance. An elementary scalar cubic gives the matching upper slope for every fixed order at least three.

The proof strengthens the asymptotic comparison of [spin-window-route.md](spin-window-route.md). It matches finitely many moments exactly, reserves adjustable atoms whose normalized thermal weights are bounded below by an inverse power of \(a\), rounds their physical multiplicities to integers, and corrects the remaining errors by exponentially small energy shifts. None of the estimates below is uniform in a derivative order growing with the central charge.

## Statement and derivative space

Use \(c_L=c_R=c\), \(a=(c-1)/12\), \(E=\Delta-a\) and \(J=h-\bar h\). Fix an integer \(D\geq0\). A \(D\)-jet spectrum consists of the exact Virasoro vacuum and a discrete, locally finite list of nonvacuum primary terms with

$$
d_\alpha\in\mathbb Z_{>0},\qquad J_\alpha\in\mathbb Z,
\qquad h_\alpha,\bar h_\alpha>0.
$$

The character sum must converge at every positive temperature, and all \(S\)-crossing Taylor coefficients of total derivative order at most \(D\) must vanish at \(i\). Mixed angular and thermal derivatives are included. Integer spin gives exact \(T\) invariance of the character expansion. Both finite and infinite primary lists are allowed; a finite primary list automatically has local finiteness and all-temperature convergence. Thus this class retains the spectral axioms of [ENTRY.md](../ENTRY.md) while replacing full \(S\) crossing by its specified finite jet.

**Theorem.** For each fixed \(D\), and every sufficiently large real \(c\), there is a finite \(D\)-jet spectrum with at most \(2\binom{D+2}{2}\) labeled primary terms and gap

$$
g_c\geq2a-a^{2/3}.
\tag{1}
$$

Coincident final terms may be merged. Let \(G_D(c)\) be the supremum of zero and the gaps of all \(D\)-jet spectra, allowing finite or infinite primary support. Then, for each fixed \(D\geq3\),

$$
\lim_{c\to\infty}\frac{G_D(c)}c=\frac16.
\tag{2}
$$

The same limit holds if the supremum is restricted to finite primary support. No sharp upper statement for \(D=0,1,2\) is needed here. The general \(D\)-jet class is a relaxation containing the complete torus class, while the lower-bound witnesses constructed here have finite primary support. Equation (2) is not a construction in the complete class.

For a precise basis, write

$$
\ell_n(z)=L_n^{(-1/2)}(2\pi z),\qquad
H_{pq}(E,J)=\ell_p(E+J)\ell_q(E-J).
\tag{3}
$$

No symmetry under \(p\leftrightarrow q\) is imposed. The generating identity from [fourier-product-route.md](fourier-product-route.md), equation (19), gives

$$
\sum_{n\geq0}e^{-\pi z}\ell_n(z)b^n
=(1-b^2)^{-1/4}y^{1/4}e^{-\pi yz},
\qquad y=\frac{1+b}{1-b}.
\tag{4}
$$

Use independent variables for left and right. Simultaneous \(S\) sends both \(b\)'s to their negatives; the multiplying factors in (4) are even. Therefore the rows \(H_{pq}\) with \(p+q\) odd and \(p+q\leq D\) span the full finite \(S\)-odd derivative space. Each is a polynomial in \(E,J\) of total degree at most \(D\).

The independent-temperature description is equivalent locally to the full physical angular and thermal jet: put \(y_L=y-ix\), \(y_R=y+ix\). This change of variables is invertible. The factor \((y_Ly_R)^{1/4}\) differs from the physical \(\sqrt y\) factor by a nonvanishing analytic, \(S\)-even multiplier near \(i\), so it does not change the vanishing of a finite crossing jet. This argument uses no parity assumption.

Let \(r=e^{-2\pi}\). The normalized vacuum row for any polynomial \(H\) is

$$
\mathcal V_H(a)=H(-a,0)
-r\left[H(1-a,1)+H(1-a,-1)\right]
+r^2H(2-a,0).
\tag{5}
$$

The exact equation to impose for every odd row in (3) is

$$
e^{2\pi a}\mathcal V_H(a)
+\sum_\alpha d_\alpha e^{-2\pi E_\alpha}H(E_\alpha,J_\alpha)=0.
\tag{6}
$$

We will match all polynomial moments of degree at most \(D\), a stronger finite requirement than (6).

## Exact positive continuous model

For \(a>2\), define

$$
\begin{aligned}
f_a(t)&=t^{-1/2}e^{\pi a/t}(1-e^{-2\pi/t}),\qquad \Re t>0,\\
r_a(v)&=\sqrt2\,v^{-1/2}
\left[\cosh(2\pi\sqrt{2av})-
\cosh(2\pi\sqrt{2(a-2)v})\right]>0,\\
\nu_a(E,J)&=\frac12r_a\!\left(\frac{E+J}{2}\right)
r_a\!\left(\frac{E-J}{2}\right)\mathbf1_{E>|J|}.
\end{aligned}
\tag{7}
$$

Here \(J\) is initially real. The elementary Gaussian integral gives

$$
\begin{aligned}
f_a(t)&=\int_0^\infty r_a(v)e^{-2\pi tv}\,dv,\\
f_a(y_L)f_a(y_R)
&=\int_{\mathbb R}\int_{|J|}^\infty
\nu_a(E,J)e^{-\pi(y_L+y_R)E-\pi(y_L-y_R)J}\,dE\,dJ.
\end{aligned}
\tag{8}
$$

The factor \(1/2\) in (7) is the Jacobian from the two positive chiral energies to \((E,J)\). The vacuum in independent temperatures is

$$
V_a(y_L,y_R)=(y_Ly_R)^{1/4}e^{\pi a(y_L+y_R)}
(1-e^{-2\pi y_L})(1-e^{-2\pi y_R}).
$$

Multiplication of the second line of (8) by \((y_Ly_R)^{1/4}\) gives exactly \(V_a(1/y_L,1/y_R)\). Consequently

$$
V_a(y_L,y_R)+V_a(1/y_L,1/y_R)
\tag{9}
$$

is exactly \(S\)-invariant and has a positive continuous nonvacuum primary density. It need not be \(T\)-invariant because \(J\) is real. Equation (9) proves (6) with the primary sum replaced by the integral in (8). Every fixed derivative is justified by absolute convergence in a complex neighborhood of \((y_L,y_R)=(1,1)\).

Normalize the canonical measure by

$$
N_a=f_a(1)^2=e^{2\pi a}(1-r)^2,
\qquad
d\rho_a(E,J)=N_a^{-1}\nu_a(E,J)e^{-2\pi E}\,dE\,dJ.
\tag{10}
$$

This is a probability measure. Introduce centered coordinates

$$
X=\frac{E-a}{\sqrt a},\qquad Y=\frac J{\sqrt a}.
\tag{11}
$$

## Gaussian moments and integer-spin approximation

The exact moment generating function of (11) is

$$
\mathcal M_a(u,v)=
e^{-u\sqrt a}
\frac{
f_a\!\left(1-\frac{u+v}{2\pi\sqrt a}\right)
f_a\!\left(1-\frac{u-v}{2\pi\sqrt a}\right)}{f_a(1)^2}.
\tag{12}
$$

For bounded complex \(u,v\), the arguments stay in the right half-plane when \(a\) is large. Expanding the explicit exponent and bounded nonvanishing prefactor gives, locally uniformly and analytically,

$$
\log\mathcal M_a(u,v)=\frac{u^2+v^2}{2\pi}+O(a^{-1/2}).
\tag{13}
$$

The order \(\sqrt a\) terms cancel the centering factor exactly. Cauchy's formula therefore gives convergence of every fixed centered polynomial moment. The limiting law has positive density

$$
\frac12\exp\left[-\frac\pi2(X^2+Y^2)\right]dX\,dY.
\tag{14}
$$

We next restrict \(J\) to integers, keeping a continuous energy variable:

$$
d\widetilde\rho_a(E,J)=
N_a^{-1}\sum_{j\in\mathbb Z}
\nu_a(E,j)e^{-2\pi E}\,dE\,\delta_j(dJ).
\tag{15}
$$

Its mass is close to one, but no renormalization is made. Exact periodization gives

$$
\sum_{j\in\mathbb Z}\int_{|j|}^\infty
\nu_a(E,j)e^{-\pi(y_L+y_R)E-\pi(y_L-y_R)j}\,dE
=\sum_{n\in\mathbb Z}f_a(y_L-in)f_a(y_R+in).
\tag{16}
$$

At positive real temperatures the nonzero translates satisfy

$$
|f_a(y_L-in)f_a(y_R+in)|
\leq4\pi^2|y_L-in|^{-3/2}|y_R+in|^{-3/2}
e^{\pi a\operatorname{Re}((y_L-in)^{-1}+(y_R+in)^{-1})}.
\tag{17}
$$

This follows from \(|1-e^{-z}|\leq|z|\) for \(\Re z\geq0\). The product tail is summable. At \((1,1)\), each nonzero translate has reciprocal exponent at most \(1\), whereas the zero translate has reciprocal exponent \(2\). On a sufficiently small fixed complex polydisc about \((1,1)\), continuity preserves a strict gap between the supremum of the nonzero-translate exponent and \(2\). The summable bound persists there because each shifted argument still has positive real part.

Thus the nonzero part of (16), and every fixed temperature derivative at \((1,1)\), is bounded by \(C_k e^{(2\pi-\kappa)a}\). This is a controlled analytic estimate on the exact sum. Combining it with the polynomial centering in (11) gives, for every fixed degree \(k\),

$$
\left|\int P(X,Y)\,d\widetilde\rho_a
-\int P(X,Y)\,d\rho_a\right|
\leq C_k a^{C_k}e^{-\kappa a}
\tag{18}
$$

for each monomial \(P\) of degree at most \(k\). No differentiation of a merely real-axis asymptotic is used.

## Truncating to a compact physical box

Set

$$
\mathcal B_a=\{|E-a|\leq a^{2/3},\ |J|\leq a^{2/3}\},
\qquad
\sigma_a=\mathbf1_{\mathcal B_a}\widetilde\rho_a.
\tag{19}
$$

For sufficiently large \(a\), every point of this box satisfies \(E>|J|\). Its rescaled coordinates obey \(|X|,|Y|\leq a^{1/6}\). In particular its physical support has

$$
\Delta=a+E\geq2a-a^{2/3},\qquad h,\bar h>a/2.
\tag{20}
$$

For completeness, the moment error caused by this growing box is exponentially small on the moderate-deviation scale. Let \(\lambda,\mu\) be real and sufficiently small. From (8),

$$
\int e^{\lambda(E-a)+\mu J}\,d\rho_a
=e^{-\lambda a}
\frac{f_a(1-(\lambda+\mu)/(2\pi))
f_a(1-(\lambda-\mu)/(2\pi))}{f_a(1)^2}.
\tag{21}
$$

Taylor's formula for this exact expression gives

$$
\log\int e^{\lambda(E-a)+\mu J}\,d\rho_a
\leq C a(\lambda^2+\mu^2)+C(|\lambda|+|\mu|).
\tag{22}
$$

The same upper bound, with a harmless constant factor, holds for \(\widetilde\rho_a\): apply the ordinary positive-temperature estimate for (16) on a fixed neighborhood of \((1,1)\). Choose one of \(\lambda,\mu\) equal to \(\pm b a^{-1/3}\), the other zero, with fixed sufficiently small \(b>0\). Chernoff's inequality then gives

$$
\widetilde\rho_a(\mathcal B_a^c)
\leq C e^{-\kappa a^{1/3}}.
\tag{23}
$$

All fixed centered moments of \(\widetilde\rho_a\) are bounded by (13) and (18). Cauchy–Schwarz applied to a monomial and the indicator of \(\mathcal B_a^c\) therefore gives the same type of bound, with a possibly smaller positive \(\kappa\), for polynomial-weighted tails. Combining with (18), for every fixed \(k\) and each monomial \(P\) of degree at most \(k\),

$$
\left|\int P\,d\sigma_a-\int P\,d\rho_a\right|
\leq C_k a^{C_k}e^{-\kappa_k a^{1/3}},
\qquad \deg P\leq k.
\tag{24}
$$

The displayed polynomial factor is allowed for convenience; its precise power will not matter.

## Correcting the full moment vector positively

Let \(M=\binom{D+2}{2}\), and let \(p(X,Y)\in\mathbb R^M\) be the column of all monomials \(X^rY^s\) with \(r+s\leq D\), including the constant. Define

$$
m_a=\int p\,d\rho_a,
\qquad G_a=\int pp^{\mathsf T}\,d\sigma_a.
\tag{25}
$$

By (13) and (24), applied through degree \(2D\), \(G_a\) tends to the corresponding Gram matrix of the positive Gaussian (14). A nonzero polynomial cannot vanish almost everywhere under that Gaussian, so its Gram matrix is positive definite. Therefore

$$
\|G_a\|+\|G_a^{-1}\|\leq C_D
\tag{26}
$$

for all sufficiently large \(a\).

Set

$$
b_a=G_a^{-1}\left(m_a-\int p\,d\sigma_a\right),
\qquad q_a(X,Y)=p(X,Y)^{\mathsf T}b_a.
\tag{27}
$$

Then \((1+q_a)\sigma_a\) has exactly the target moment vector \(m_a\). Moreover, (24), (26), and the box bound give

$$
\sup_{\mathcal B_a}|q_a|
\leq C_D a^{C_D+D/6}e^{-\kappa_Da^{1/3}}=o(1).
\tag{28}
$$

This corrected measure is positive. The use of all polynomial moments avoids a possible degeneracy from considering only the \(S\)-odd rows.

## Reserving atoms before cubature

An arbitrary positive cubature need not have sufficiently large or suitably placed weights for integer rounding. We reserve explicit adjustable atoms first.

Choose the fixed triangular grid \((i,j)\), \(i,j\geq0\), \(i+j\leq D\), and replace it by physical anchor nodes

$$
E_{ij}=a+\sqrt a\,i,\qquad
J_{ij}=\operatorname{round}(\sqrt a\,j),\qquad
z_{ij}^{(a)}=\left(i,\frac{J_{ij}}{\sqrt a}\right).
\tag{29}
$$

For large \(a\), all anchors lie strictly inside \(\mathcal B_a\), and their integer spins are distinct between different rows. The triangular grid is unisolvent for polynomials of total degree at most \(D\), for example by the triangular Newton interpolation basis. Its evaluation matrix is invertible. Rounding in (29) changes the rescaled nodes by \(O(a^{-1/2})\), so the evaluation matrices and their inverses remain uniformly bounded.

Take

$$
\eta_a=a^{-K},\qquad K>D/6+1.
$$

Reserve normalized thermal weight \(\eta_a\) at every anchor. This is achieved by a second Gram correction:

$$
c_a=-\eta_aG_a^{-1}\sum_{i+j\leq D}p(z_{ij}^{(a)}),
\qquad s_a=p^{\mathsf T}c_a.
\tag{30}
$$

The anchor evaluations are uniformly bounded, and hence

$$
\sup_{\mathcal B_a}|s_a|\leq C_D\eta_a a^{D/6}=o(1).
\tag{31}
$$

The positive measure

$$
d\omega_a=(1+q_a+s_a)\,d\sigma_a
\tag{32}
$$

therefore has moment vector

$$
\int p\,d\omega_a
=m_a-\eta_a\sum_{i+j\leq D}p(z_{ij}^{(a)}).
\tag{33}
$$

Its support is compact and has integer spin. The image of this support under \(p\) is compact. Dividing (33) by the positive mass of \(\omega_a\), its mean lies in the convex hull of that image. Since the constant coordinate is one, elementary Carathéodory gives a representation by at most \(M\) support points. Thus there are positive weights and physical nodes representing \(\omega_a\) exactly on every polynomial of degree at most \(D\).

Adding the \(M\) reserved anchors gives a cubature

$$
\sum_{k=1}^{L}w_kp(X_k,Y_k)=m_a,
\qquad L\leq2M,\qquad w_k>0,
\tag{34}
$$

whose nodes all lie in \(\mathcal B_a\) with integer spin. Each reserved labeled anchor has weight exactly \(\eta_a\). The constant moment gives \(\sum_kw_k=1\). If a cubature point coincides with an anchor, they may be kept as separate labels during the correction.

## Integer multiplicity and energy correction

The raw physical multiplicity of node \(k\) is

$$
d_k^*=N_aw_ke^{2\pi E_k}.
\tag{35}
$$

It is positive but need not be integral. Replace it by \(n_k=\lceil d_k^*\rceil\), keeping spins fixed. In normalized thermal moments the resulting residual is

$$
R_a=\sum_k\frac{n_k}{N_a}e^{-2\pi E_k}p(X_k,Y_k)-m_a.
$$

Every rounding error is smaller than one. From the lower energy bound and the polynomial bound on the box,

$$
\|R_a\|\leq C_Da^{D/6}
e^{-4\pi a+2\pi a^{2/3}}=:\epsilon_a.
\tag{36}
$$

All multiplicities are now positive integers. It remains to eliminate (36) exactly using only the reserved anchor energies.

For polynomials of degree at most \(D\), define

$$
\mathcal L_a=a^{-1/2}\partial_X-2\pi.
$$

This map is invertible on the full polynomial space, with the exact finite inverse

$$
\mathcal L_a^{-1}
=-\frac1{2\pi}\sum_{r=0}^{D}
\left(\frac{\partial_X}{2\pi\sqrt a}\right)^r.
\tag{37}
$$

Its norm and inverse norm are bounded independently of large \(a\). Combining (37) with anchor unisolvence, the square matrix with columns \((\mathcal L_ap)(z_{ij}^{(a)})\) has a uniformly bounded inverse.

Let \(t_i\) be the energy displacement at anchor \(i\), with its integer spin and rounded multiplicity held fixed. The normalized moment map is

$$
F_a(t)=
\sum_{\text{anchor }i}\frac{n_i}{N_a}e^{-2\pi(E_i+t_i)}
p\!\left(X_i+\frac{t_i}{\sqrt a},Y_i\right)
+\sum_{\text{other }k}\frac{n_k}{N_a}e^{-2\pi E_k}p(X_k,Y_k)-m_a.
\tag{38}
$$

At zero, \(F_a(0)=R_a\). The normalized thermal mass of each rounded anchor is

$$
\frac{n_i}{N_a}e^{-2\pi E_i}
=\eta_a+O(e^{-4\pi a+O_D(\sqrt a)}).
$$

Consequently its Jacobian obeys

$$
\|DF_a(0)^{-1}\|\leq C_D\eta_a^{-1}.
\tag{39}
$$

On a fixed small ball of energy displacements, the anchor rescaled coordinates stay in a bounded set and their normalized thermal masses remain comparable to \(\eta_a\). Direct differentiation of (38) therefore bounds its second derivative by \(C_D\eta_a\).

Taylor's formula and (39) make the usual Newton fixed-point map a contraction on a ball of radius \(2C_D\eta_a^{-1}\epsilon_a\), for sufficiently large \(a\). This proves an exact solution \(F_a(t)=0\) with

$$
\max_i|t_i|
\leq C_D a^{K+D/6}e^{-4\pi a+2\pi a^{2/3}}=o(1).
\tag{40}
$$

Thus energy adjustment resolves every moment equation without changing an integer multiplicity or an integer spin. The anchors lie at energies at least \(a\), a distance of order \(a^{2/3}\) from the lower cutoff. Equation (40) keeps them above that cutoff and inside the strict physical spin domain. The other cubature nodes are unchanged. This proves the gap bound (1).

At fixed \(a\), translation and dilation in (11) preserve the space of polynomials of total degree at most \(D\). Equation (38) therefore matches the exact continuous moments of every \(H_{pq}(E,J)\) appearing in (6). The continuous identity (9) transfers all those finite crossing equations to the final positive integer spectrum. This completes the existence proof.

## Matching scalar upper bound

For completeness, the same finite relaxation has the established scalar derivative upper slope. Laguerre addition gives

$$
R_n(E):=L_n^{(0)}(4\pi E)
=\sum_{p+q=n}H_{pq}(E,J).
\tag{41}
$$

Therefore orders one and three are among the constraints whenever \(D\geq3\), independently of spin or parity. Explicitly,

$$
\begin{aligned}
R_1(E)&=1-4\pi E,\\
R_3(E)&=1-12\pi E+24\pi^2E^2-\frac{32}{3}\pi^3E^3.
\end{aligned}
$$

Put

$$
V_n(a)=R_n(-a)-2rR_n(1-a)+r^2R_n(2-a).
$$

The first vacuum row is positive:

$$
V_1(a)=(1-r)^2(1+4\pi a)+8\pi r(1-r)>0.
\tag{42}
$$

Choose

$$
A_a=\frac{V_3(a)}{V_1(a)}+1
=\frac83\pi^2a^2+O(a),\qquad
H_a(E)=-R_3(E)+A_aR_1(E).
\tag{43}
$$

Its exact vacuum action is \(e^{2\pi a}V_1(a)>0\). Its leading coefficient is positive, and

$$
\frac{H_a(as)}{(32/3)\pi^3a^3}
=s^3-s+O(a^{-1})
\tag{44}
$$

as a coefficientwise polynomial limit. The three roots of the limiting polynomial are simple and real. For large \(a\), the largest root of \(H_a\) is therefore

$$
G(a)=a+O(1),
$$

and \(H_a(E)\geq0\) for every \(E\geq G(a)\). If a \(D\)-jet spectrum had gap at least \(a+G(a)\), all its primary actions in this scalar combination would be nonnegative, contradicting the positive vacuum action. This also applies to an infinite primary list: all-temperature convergence absorbs the fixed polynomial factor, so the scalar crossing combination is absolutely summable. Hence

$$
G_D(c)\leq2a+O(1),\qquad D\geq3.
\tag{45}
$$

Combining (1) and (45), and using \(a/c\to1/12\), proves (2). This scalar argument is an elementary rederivation of the familiar fixed-order \(1/6\) asymptotic coefficient, not a stronger universal bound on the complete torus class.

## Scope and source context

The theorem concerns every fixed finite total order \(D\), with the large-central-charge threshold and all constants allowed to depend on \(D\). It does not interchange the limits in \(D\) and \(c\). In particular it does not rule out a certificate at growing derivative order or an analytic functional with controlled infinite tails. The constructed witnesses do not satisfy all rational-cusp equations, all finite jets simultaneously, or global modular crossing. Their failure of full thermal crossing is explicit: at fixed constructed \(c\), their reduced thermal sum is \(O(\sqrt y)\) as \(y\downarrow0\), whereas its \(S\)-image would grow as \(y^{-1/2}e^{2\pi a/y}\) from the isolated vacuum.

Unlike a numerical primal relaxation, the construction imposes continuous energies, exact integer spins, positive integer multiplicities and every row of the specified finite mixed \(S\)-jet exactly. Its Gram correction controls a positive moment-cone neighborhood, and its reserved anchors supply the quantitative Jacobian needed after integer rounding. The need for these two steps is why approximate moment matching or an arbitrary cubature alone would be insufficient.

The following primary-source versions were inspected on 2026-09-12. Their scalar results supply context; the mixed positive integer construction above is proved here rather than imported from them.

* [Hellerman, *A Universal Inequality for CFT and Quantum Gravity*, arXiv:0902.2790v2](https://arxiv.org/html/0902.2790v2), revised 30 March 2011: section 3 and Appendix A.4 give the scalar cubic argument and the leading upper coefficient \((c_L+c_R)/12=c/6\) in the present convention. Equations (41)–(45) rederive that leading coefficient in this note's Laguerre normalization; they do not claim a stronger universal upper bound.
* [Friedan–Keller, *Constraints on 2d CFT partition functions*, arXiv:1307.6562v1](https://arxiv.org/html/1307.6562v1), 24 July 2013: section 3.2, equations (3.4)–(3.13), analyzes the fixed-order scalar large-central-charge coefficient \(1/6\). That scalar functional analysis is not used as an existence theorem for mixed-jet integer spectra.
* [Collier–Lin–Yin, *Modular Bootstrap Revisited*, arXiv:1608.06241v1](https://arxiv.org/html/1608.06241v1), 22 August 2016: the introduction and section 2.3 distinguish the fixed-order scalar \(c/6+O(1)\) behavior from the numerically studied order-of-limits problem. Section 2.4 studies spinning constraints numerically. None of those numerical conclusions is used in (1)–(2), and the present theorem makes no growing-order claim.

## Verification

The full-moment strategy, positive reserve and scalar cubic were derived jointly with the lead, who read the complete artifact. Two independent full-artifact reviews checked the exact continuous normalization, Gaussian and moderate-deviation estimates, integer periodization, both additive Gram corrections, compact cubature, reserved anchors, integer ceiling, Jacobian and contraction, full mixed jet transfer, and scalar cubic. They corrected the distinction between finite primary support and the general finite-jet relaxation, and made the monomial quantifier in (24) explicit. Both then independently accepted the broader \(D\)-jet class, the absolutely convergent scalar upper bound for infinite support, and the explicit thermal failure of the finite witnesses. Source versions and scalar versus mixed scope were checked against the primary records linked above. No numerical search, symbolic black-box positivity test or growing-order approximation is used.
