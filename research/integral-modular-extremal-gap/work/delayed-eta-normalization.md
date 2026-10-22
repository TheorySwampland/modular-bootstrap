# The physical normalization cost of the delayed eta response

The delayed eta/Faber correction has an actual negative packet whose normalized mass is too large to pay the present deficit upper envelope. This is a lower bound on a physical spin-row measure, not a failure of a complete-response majorant.

Consider the family already proved in [delayed eta response](delayed-eta-response.md), with outer width \(T=1/4\), window degree \(M=4d+2\), the smallest Fourier cancellation prefix placing its nonleading response at shaped radius \(bA=.175A\), and a starting gap \(g'_A<.15A\). Normalize its positive scalar mass on a fixed ordinary-width interval beginning at \(.15A\).

Throughout the full starting-gap interval certified by the preceding positive-prefix criterion,
\[
.147747522477908\ldots<g'_A/A<.15,
\tag{1}
\]
an isolated negative packet in spin \(J=L+2\) has normalized mass with exponential rate at least
\[
5.229116254116\ldots A.
\tag{2}
\]
Its shaped radius is \(.182141885484\ldots A\), where the canonical-order available mass has rate \(5.363086207910\ldots A\). Hence positivity after adding a multiple \(t_A\) requires
\[
\boxed{\displaystyle
\limsup A^{-1}\log t_A
\le .133969953795\ldots.}
\tag{3}
\]
In particular, amplification at the current deficit upper-envelope rate \(5.219205700775\ldots A\) is not affordable in this family. An upper bound on the actual deficit does not prove that it attains that rate; (3) is a necessary budget for whatever mass this particular correction is asked to supply.

The obstruction includes starts approaching \(.15A\), so moving the start just below the desired endpoint does not avoid it. It does not cover different window degrees, different widths, larger cancellation prefixes, or combinations of several distinct Faber forms.

The [entry](../ENTRY.md) was read in full. Exact modularity, ordinary measures, shaped support, zero threshold, and zero mean are accepted from [delayed eta response](delayed-eta-response.md). The `charge_difference` helper derived the first two tail coefficients and the complete angular derivative comparison. The normalized window-growth lower bound and its uniform physical reserve comparison are assembled here. Only this new note is written.

## Parameter and endpoint normalization

Fix
\[
\kappa=.15,\qquad b=.175,\qquad T=1/4,
\qquad r_*=\sqrt7/4,
\qquad s_*=T(1-r_*).
\tag{4}
\]
Use the preceding definitions
\[
N=2m+1,\quad e_0=N/12,\quad
d=m+12L,\quad M=4d+2,
\quad g'_A=e^{-2T}e_0.
\tag{5}
\]
Write \(\kappa_{0,A}=g'_A/A\). The smallest prefix is fixed by
\[
K:=L+1
=\left\lceil2e^{2T}A
\bigl(b-\sqrt{b\kappa_{0,A}}\bigr)\right\rceil.
\tag{6}
\]
Allowing bounded extra integer rounding does not change the conclusions.

The earlier scalar-positivity proof applies through \(bA\) when
\[
\kappa_{0,A}>\kappa_{\min}:=
b e^{-2T(1-r_*)}
=.147747522477908\ldots.
\tag{7}
\]
For a limiting start \(\kappa_0\) in this interval, set
\[
u=e^{2T}\kappa_0,\qquad
\ell=2e^{2T}(b-\sqrt{b\kappa_0}),\qquad
\nu=12u,\qquad
D=6u+12\ell.
\tag{8}
\]
Then \(e_0/A\to u\), \(L/A\to\ell\), \(N/A\to\nu\), and \(d/A\to D\). The bounds below are uniform when the start varies in (1), so no convergence of \(\kappa_{0,A}\) is necessary.

Let \(\mathscr T_A=\rho_T-\lambda\rho_{T'}\) be the exact mean-zero correction of the preceding note, with
\[
T'=T-\frac12\log\frac{bA}{g'_A},
\qquad 1\le\lambda\le\cosh T.
\tag{9}
\]
Its positive leading scalar profile is governed by
\[
P_d(\partial_s)w(-T+s),
\qquad P_d(X)=\prod_{r=0}^{d-1}(X+2r),
\qquad w(t)=c_{M,T}(1-t^2/T^2)_+^M.
\tag{10}
\]

Put
\[
s_{0,A}=\frac12\log\frac{\kappa A}{g'_A},
\qquad
I_A=[\kappa A,\kappa A e^{2/A}],
\qquad
q_A=\mathscr T_{A,0}(I_A)>0.
\tag{11}
\]
This interval has ordinary width \(2\kappa+o(1)\). Only the leading scalar input contributes there; the narrower mean-cancelling copy has not begun. Thus the normalization is exactly
\[
q_A=(4\pi e_0)^{-d}
\int_{s_{0,A}}^{s_{0,A}+1/A}
P_d(\partial_s)w(-T+s)\,ds.
\tag{12}
\]
Define \(\widehat{\mathscr T}_A=\mathscr T_A/q_A\). It has positive scalar mass one on the actual endpoint interval, with its original zero threshold and zero mean unchanged.

## The first negative Fourier coefficient

Write the holomorphic Faber form as
\[
f_{N,L}=q^{N/24}\sum_{n\ge0}a_nq^n,
\qquad a_0=1,
\qquad a_1=\cdots=a_L=0.
\]
As in the preceding construction, let
\[
V(q)=\prod_{n\ge1}(1-q^n),\quad
U(q)=E_4(q)^3,\quad z(q)=qV(q)^{24}/U(q),
\]
and let \(b_r\) be the coefficients of \(V(q(z))^{-N}U(q(z))^{-L}\). Set
\[
Q=N+24K,
\qquad S(q)=\sum_{n\ge1}\sigma_1(n)q^n,
\qquad D_U(q)=qU'(q)/U(q).
\tag{13}
\]
Lagrange inversion at the first omitted coefficient gives exactly
\[
b_K=
\frac1K[q^K]
U(q)[NS(q)-LD_U(q)]V(q)^{-Q},
\qquad a_K=-b_K.
\tag{14}
\]

Choose the positive saddle \(r_A\) by
\[
Q S(r_A)=K.
\tag{15}
\]
Uniformly for the starts in (1),
\[
.01<r_A<.012
\tag{16}
\]
for all sufficiently large \(A\). For example, the limiting values of \(K/Q\) lie in \([.0107147231,.0115717606]\); the elementary bound \(S(.01)\le\sum n^2(.01)^n\) is below this interval, while \(S(.012)\ge.012\) is above it.

The coefficient saddle of the positive product is
\[
[q^K]V(q)^{-Q}
\sim
\frac{V(r_A)^{-Q}r_A^{-K}}
{\sqrt{2\pi Q r_AS'(r_A)}}.
\tag{17}
\]
This asymptotic, including analytic prefactors, is uniform on (16). A direct proof expands the logarithm on the coefficient circle at angle zero. Its linear term vanishes by (15), its quadratic term is \(-Qr_AS'(r_A)\theta^2/2\), and higher derivatives are uniformly bounded on the compact radius interval. Away from zero, the \((1-q)^{-Q}\) factor alone gives a strict exponential modulus loss. Thus no additional competing saddle is present.

Substitution of (17) in (14) yields
\[
a_K\sim
U(r_A)\left[
\frac LK D_U(r_A)-\frac NQ
\right][q^K]V(q)^{-Q}>0.
\tag{18}
\]
The prefactor is uniformly positive. Indeed \(E_4(r)\ge1+240r\), and its positive coefficients imply
\[
D_U(r)\ge3\left(1-\frac1{E_4(r)}\right)>2
\qquad(r>.01).
\]
Since \(L/K\to1\) and \(N/Q<1\), the bracket stays away from zero.

The next coefficient has the opposite sign. The expansions
\(z=q-744q^2+O(q^3)\) and
\(V^NU^L=1+(720L-N)q+O(q^2)\) give the exact identity
\[
\frac{a_{K+1}}{a_K}
=\frac{b_{K+1}}{b_K}-(Q+720).
\tag{19}
\]
Applying the same saddle to the two consecutive Lagrange coefficients gives
\[
\frac{b_{K+1}}{b_K}\longrightarrow
\frac{U(r_A)}{r_AV(r_A)^{24}}=j(r_A)
\]
uniformly; the right-hand side is bounded on (16). Therefore
\[
\boxed{a_{L+2}=a_{K+1}\sim-Q a_K<0.}
\tag{20}
\]
The first delayed angular packet is positive, but the next one is negative and has the same exponential coefficient rate.

For a simple uniform lower bound, the positive product contains its \((1-q)^{-Q}\) factor, so
\[
[q^K]V(q)^{-Q}\ge\binom{Q+K-1}{K}.
\]
The limiting binomial entropy increases with both \(Q/A\) and \(K/A\). Their simultaneous lower values occur at \(\kappa_0=.15\):
\[
w_{\min}=3.995034913912855\ldots,
\qquad \ell_{\min}=.042805692777193\ldots.
\]
Consequently (18)–(20) imply
\[
\liminf\frac1A\log|a_{L+2}|
\ge H_{\min}:=
(w_{\min}+\ell_{\min})\log(w_{\min}+\ell_{\min})
-w_{\min}\log w_{\min}-\ell_{\min}\log\ell_{\min}
=.237206668856\ldots.
\tag{21}
\]
No upper estimate for the entire Faber polynomial is used in this lower bound.

## Complete angular derivative comparison

Take
\[
j_A=L+2,
\qquad e_A=e_0+j_A,
\qquad \Lambda_A=\sqrt{e_0(e_0+2j_A)}.
\tag{22}
\]
The first input in this row has coefficient \(a_{L+2}<0\). Write \(u(e)=\operatorname{arcosh}(e/j_A)\). The Legendre generating function gives
\[
(-1)^{n-1}u^{(n)}(e_A)
=(n-1)!\Lambda_A^{-n}
P_{n-1}(e_A/\Lambda_A)
\ge(n-1)!\Lambda_A^{-n}.
\tag{23}
\]
Here \(P_n(x)\ge1\) for \(x\ge1\). For the scalar logarithm at input \(e_0\), the corresponding absolute derivative is \((n-1)!e_0^{-n}\).

At a common left-window coordinate \(-T+s\), \(0<s<s_*\), all window derivatives through order \(d\) are positive. Every term of the complete composition formula has the same positive sign after multiplication by \((-1)^d\). Comparing the terms in (23) with the scalar logarithm term by term therefore proves
\[
\boxed{\displaystyle
\text{complete angular derivative at }s
\ \ge\left(\frac{e_0}{\Lambda_A}\right)^d
\text{complete leading scalar derivative at }s.}
\tag{24}
\]
This controls the whole derivative, not only its top-order summand. Integrating over the window coordinate introduces no exponential Jacobian: \(d\omega_{j_A}=dr=2ds\), while the kernel carries its factor \(1/2\).

The suppression in (24) has a uniform upper rate
\[
\limsup\frac dA\log\frac{\Lambda_A}{e_0}
\le S_{\max}=.329176861944\ldots.
\tag{25}
\]
For an analytic monotonicity check, put \(t=\sqrt{b/\kappa_0}>1\). Then
\[
\Lambda_A/e_0\longrightarrow2t-1,
\qquad
D=6e^{2T}b(2-1/t)^2.
\]
Both \(D\) and \(D\log(2t-1)\) increase as the start decreases. Equation (25) is their endpoint value at \(\kappa_{\min}\).

## Growth from the normalization interval to the negative packet

For every \(k\le d\), the Jacobi factors in \(w^{(k)}\) have all their zeros in \([-r_*,r_*]\). This follows from the same recurrence bound used previously: with \(\alpha=M-k\), its squared bound is \(k(2M-k)/(M^2-1/4)\), increasing in \(k\le d\).

For \(0<s_0<s_1<s_*\), define
\[
B(s_0,s_1)=
\frac{s_1(2T-s_1)}{s_0(2T-s_0)}>1,
\qquad
R(s_0,s_1)=\frac{s_*-s_1}{s_*-s_0}<1.
\tag{26}
\]
Factor the derivative polynomial into its endpoint zeros and its interior Jacobi zeros. Each interior factor has ratio at least \(R\); the endpoint factors give \(B\). Hence
\[
\frac{w^{(k)}(-T+s_1)}{w^{(k)}(-T+s_0)}
\ge B^{M-k}R^k.
\]
Since every coefficient of \(P_d\) is nonnegative and \(B>1>R\),
\[
\boxed{\displaystyle
\frac{P_d(\partial_s)w(-T+s_1)}
{P_d(\partial_s)w(-T+s_0)}
\ge B^{M-d}R^d\ge\exp\{d[3\log B+\log R]\}.}
\tag{27}
\]
This is an exact positive-profile comparison; it does not invoke a Jacobi asymptotic.

Choose the fixed later coordinate
\[
s_1=.02.
\tag{28}
\]
The normalization coordinate satisfies
\[
0<s_{0,A}\le s_{0,\max}+o(1),
\qquad
s_{0,\max}=\tfrac12\log(\kappa/\kappa_{\min})
=.007565203144834\ldots.
\]
The coupled expression \(3\log B+\log R\) decreases with \(s_0\) on this range, because
\[
\frac{d}{ds_0}(3\log B+\log R)
=-\frac3{s_0}+\frac3{2T-s_0}+\frac1{s_*-s_0}<0.
\tag{29}
\]
It is important to use this coupled expression; the two factors need not separately attain their worst value at the same endpoint.

Also \(d/A\ge D_{\min}+o(1)\), where \(D_{\min}=1.997517456956\ldots\). Substituting \(s_{0,\max}\) in (26) gives
\[
B=2.576925747343\ldots,
\qquad R=.838666986495\ldots,
\]
and therefore the uniform profile-growth rate is at least
\[
G_{\min}:=
D_{\min}(3\log B+\log R)
=5.321086447203\ldots.
\tag{30}
\]
Using coordinate intervals of width \(1/A\) around both points changes only \(o(A)\) in this bound. Equations (12) and (27) thus compare actual masses, not merely point values.

## Isolation of the negative physical row

Let \(\mathcal J_A\) be the output interval in row \(j_A\) defined by
\[
E=j_A\cosh\left(
\operatorname{arcosh}(e_A/j_A)-2T+2s
\right),
\qquad s_1\le s\le s_1+1/A.
\tag{31}
\]
Its ordinary energy width is bounded above and below by positive constants. Since (6) places the first input at shaped radius \(bA+O(1)\),
\[
\mathfrak r(E,j_A)/A\longrightarrow
r_1:=b e^{2s_1}
=.182141885484\ldots.
\tag{32}
\]

Only the first input contributes in this row on \(\mathcal J_A\). The narrower mean-cancelling copy begins at shaped radius at least
\[
b^2/\kappa=.204166666667\ldots.
\tag{33}
\]
The next possible outer input has \((n,l)=(j_A+K,K)\). Taking the independent minimum input parameters over (1) bounds its boosted shaped onset below by
\[
\frac{e^{-2T}}2
\left[u_{\min}+3\ell_{\min}
+\sqrt{u_{\min}^2+6u_{\min}\ell_{\min}+8\ell_{\min}^2}\right]
=.224887068766\ldots,
\tag{34}
\]
where \(u_{\min}=e^{2T}\kappa_{\min}\). Both onsets strictly exceed (32). The second branch of the first-input boost kernel is outside its compact window there. All these separations are uniform in the allowed starts.

Thus \(\widehat{\mathscr T}_{A,j_A}\) is strictly negative throughout \(\mathcal J_A\), with no other same-row contribution that could cancel it. The construction remains an ordinary measure, and neither the zero threshold nor the zero mean has been changed.

Combining its coefficient (21), the complete derivative comparison (24), the normalization (12), and the profile growth (30), gives
\[
\boxed{\displaystyle
\liminf_{A\to\infty}\frac1A
\log\widehat{\mathscr T}_{A,j_A}^-(\mathcal J_A)
\ge H_{\min}+G_{\min}-S_{\max}
=5.229116254116\ldots.}
\tag{35}
\]

## Compare with the actual canonical-order donor cap

The point (32) lies strictly in the bulk: \(j_A/A\) stays near \(.045\), while \(E/A\) stays near \(.185\). The exact canonical leading numerator has exponential rate
\[
2\pi\sqrt A\bigl(\sqrt{E+j_A}+\sqrt{E-j_A}\bigr)
=4\pi\sqrt{A\mathfrak r(E,j_A)}.
\]
Its vacuum null factors are bounded away from zero on this scaled compact region, and the accepted remainder has a smaller rate. A canonical-order reservoir on \(\mathcal J_A\) therefore has mass at most
\[
\exp[(C_{\rm res}+o(1))A],
\qquad
C_{\rm res}=4\pi\sqrt{r_1}
=5.363086207910\ldots.
\tag{36}
\]
This comparison includes a fixed polynomial multiple or a correction with strictly smaller exponential rate. It does not presume an arbitrarily larger positive reservoir.

If \(\mu_A+t_A\widehat{\mathscr T}_A\ge0\) and \(\mu_A\) supplies at most (36) in this interval, its integral on \(\mathcal J_A\) and (35) imply (3). The full negative response need not be estimated elsewhere: failure in this one isolated row already prevents positivity.

For amplification at the current source upper-envelope rate,
\[
s_{\rm init}=4\pi\sqrt{.15(1+.15)}
=5.219205700775\ldots,
\]
the negative packet has rate at least \(10.448321954891\ldots\), exceeding the available rate by \(5.085235746980\ldots\).

There is a consequence that does not assume the unknown deficit attains its upper envelope. Adding a scalar density floor of canonical order throughout the endpoint interval \(I_A\) would require added mass with rate at least
\[
4\pi\sqrt\kappa=4.866934411168\ldots.
\tag{37}
\]
Since the chosen normalization has scalar mass exactly one there, any multiple of this family supplying that floor must have amplification rate at least (37). Equation (3) rules this out when its negative packet is paid from the canonical-order donor cap (36). This statement concerns adding such a floor with the present family, not the existence of a canonical floor by another construction.

The loss is the growth of the wide positive Jacobi lobe between the endpoint being filled and the nearby negative donor packet. The first Faber coefficients contribute a controlled positive-product saddle; an unknown full polynomial norm is not responsible for this lower bound. The preceding relocation theorem still correctly places every negative contribution beyond shaped radius \(.175A\), but location alone does not make the normalized response affordable.

This closes the simple starting-gap retuning within (1) for the stated widths, window degree, and minimal prefix. A different family would need to flatten or cancel this normalized lobe growth, or provide a larger actual reserve. No universal obstruction to other homogeneous corrections, no lower bound asserting that the actual deficit attains its current upper envelope, and no conclusion about the sharp modular gap are claimed.
