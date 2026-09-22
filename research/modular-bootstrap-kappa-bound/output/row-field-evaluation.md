# Direct field of the actual row polynomial profile

Date: 2026-09-23. This note evaluates the direct regular kernel action on the actual-source profiles in [row polynomial cost](row-polynomial-cost.md). It uses the canonical kernel in [concentration transfer, equation (5)](concentration-transfer.md), the denominator-one source and its remainder in [physical cost Gram, equations (18a)–(19)](physical-cost-gram.md), and [vacuum global constants, (V2)–(V7)](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md). All assertions concern the ordinary continuous vacuum deletion, with no threshold or theta atom.

The principal result is a source-only denominator tail with no exponential Legendre extrapolation factor. If \(p=L+1\), \(U=6a/25\), and \(D\ge1\) is an integer denominator cutoff, both row profiles satisfy

\[
\boxed{
|(\mathcal Q^{>D}F)_j(e)|
\le
\frac{(16\pi^2e)^p}
 {(2p)!(2p-1)D^{2p-1}}
\sum_J\int_0^b(U-t)^p|n_{a,J}(t)|\,d\omega_J(t).
}
\tag{1}
\]

Here \(F=n_a+r_a\), and the integration starts at \(|J|\) on a nonzero row. The regular kernel's continued central action vanishes exactly. For the scalar square-root profile, the scalar rank action also vanishes exactly. A finite sum with the denominator-one vacuum source gives a certified enclosure of this actual-source field, including a correlated source-and-output remainder. It does not require evaluating continued central coefficients, but their contribution inside the actual vacuum source remains bounded uncertainty.

## Definition and exact pairing

Fix \(a\ge100\), \(b=a/10\), \(C=a/4\), and

\[
\alpha=\frac9{40},\qquad v=\frac6{25},\qquad
I=(\alpha a,va),\qquad U=va,\qquad d=(v-\alpha)a.
\tag{2}
\]

Only the finitely many rows \(|J|\le b\) are present. Put \(d\nu_J(t)=n_{a,J}(t)d\omega_J(t)\), supported in \([|J|,b]\), with the scalar origin interpreted as an ordinary improper integral. Its total variation is finite, and

\[
\sum_J\|\nu_J\|_{\rm TV}
\le3300ab^2e^{4\pi\sqrt{ab}}.
\tag{3}
\]

For the energy-coordinate profile, let \(\Pi_J=\Pi_L\) denote the Lebesgue \(L^2(I,dE)\) Legendre projection, evaluated at any real argument:

\[
(\Pi_Lh)(t)
=\frac1d\sum_{k=0}^L(2k+1)P_k(T(t))
 \int_I h(E)P_k(T(E))\,dE,\qquad
T(E)=\frac{400E/a-93}{3}.
\tag{4}
\]

On nonzero rows this is unchanged in the square-root variant. On its scalar row, write \(s=\sqrt E\), \(A=\sqrt{\alpha a}\), \(V=\sqrt{va}\), and replace (4) by the Lebesgue projection of \(h(s^2)\) of degree \(2L+1\) on \((A,V)\). Below \(\Pi_0h(t)\) means that projected polynomial evaluated at \(s=\sqrt t\).

For any continuous test \(h\) on source and shell,

\[
\boxed{
\int h(E)F_J(E)d\omega_J(E)
=\int [h(t)-(\Pi_Jh)(t)]\,d\nu_J(t).
}
\tag{5}
\]

This follows directly by substituting the actual source coefficients in the row Riesz formula. It preserves the dependence of the output on the source. It is an extrapolation error of this particular orthogonal projection, rather than an error of a freely chosen best approximation.

We use \(\mathcal Q_C\) for the regular canonical continuum kernel, including its continued central term but excluding the scalar rank correction. Thus

\[
\mathcal R_C=\mathcal Q_C+12|g_C\rangle\langle g_C|,
\qquad g_C(E,J)=\mathbf1_{J=0}\sqrt E.
\tag{6}
\]

For an integer denominator \(q\ge1\), define

\[
\begin{aligned}
c_{q,z,J}(E)
&=\cos\left(\frac{2\pi\sqrt{(E+J)(e+j)}}q\right)
  \cos\left(\frac{2\pi\sqrt{(E-J)(e-j)}}q\right),\\
\epsilon_{q,z,J}(t)
&=c_{q,z,J}(t)-(\Pi_Jc_{q,z,J})(t),\\
W_{D,z,J}(t)
&=2\sum_{q=1}^D\frac{S(j,J;q)}q\,\epsilon_{q,z,J}(t),
\qquad z=(e,j),\quad e\ge|j|.
\end{aligned}
\tag{7}
\]

Each square root is interpreted through the even entire cosine series at an endpoint. The Kloosterman sum is

\[
S(j,J;q)=
\sum_{\substack{d\bmod q\\(d,q)=1}}
\exp\left(\frac{2\pi i(jd+Jd^{-1})}{q}\right),
\tag{8}
\]

with \(S(j,J;1)=1\). It is real by pairing \(d\) with \(-d\), and \(|S(j,J;q)|\le q\). Only finite sums (8) occur in (7).

Both projections reproduce constants. Consequently the subtraction of 1 in the canonical cosine series and the entire continued central kernel disappear from (5). The exact finite-denominator action is

\[
\boxed{
(\mathcal Q^{\le D}F)_j(e)
=\sum_J\int W_{D,z,J}(t)\,d\nu_J(t).
}
\tag{9}
\]

In the square-root scalar construction, \(\Pi_0\sqrt E=\sqrt E\), so \(\mathcal R_CF=\mathcal Q_CF\). In the energy-coordinate construction the additional rank term is the explicitly defined quantity

\[
12\mathbf1_{j=0}\sqrt e
\int[\sqrt t-\Pi_L\sqrt t]\,d\nu_0(t).
\tag{10}
\]

No rank cancellation is asserted there.

## Source-only denominator tail

The coefficient of \(q^{-2r}\) in \(c_{q,z,J}(E)\) is a polynomial in \(E\) of degree at most \(r\). Thus (5) annihilates it when \(r\le L\), including on the scalar square-root row, where its degree in \(s\) is at most \(2L\). This already explains why the denominator tail starts at \(q^{-2L-2}\).

A derivative argument gives the stronger bound (1). For \(u\ge0\), \(r\ge1\), and \(A_0\ge0\),

\[
\left|\frac{d^r}{du^r}\cos(A_0\sqrt u)\right|
\le \frac{r!A_0^{2r}}{(2r)!}.
\tag{11}
\]

For completeness, its derivative is \((-1)^rr!A_0^{2r}/(2r)!\) times the probability average of \(\cos(A_0\sqrt u\,s)\) on \([-1,1]\) with normalized weight \((1-s^2)^{r-1}\). Expanding the cosine and integrating its even moments proves this identity, including at \(u=0\). The case \(r=0\) uses \(|\cos|\le1\).

Apply Leibniz with \(A_0=2\pi\sqrt{e+j}/q\), \(B_0=2\pi\sqrt{e-j}/q\). For \(p\ge1\),

\[
\begin{aligned}
|c_{q,z,J}^{(p)}(E)|
&\le\frac{p!}{2(2p)!}
 \big[(A_0+B_0)^{2p}+(A_0-B_0)^{2p}\big]\\
&\le\frac{p!}{2(2p)!}
 \left(\frac{16\pi^2e}{q^2}\right)^p,
\qquad E\ge|J|.
\end{aligned}
\tag{12}
\]

The final inequality follows from \(x^p+y^p\le(x+y)^p\) for nonnegative \(x,y\), applied to \(x=(A_0+B_0)^2\), \(y=(A_0-B_0)^2\).

For any real analytic \(h\), either \(h-\Pi_Lh\) vanishes identically on \(I\), or its orthogonality to every polynomial of degree at most \(L\) forces at least \(L+1\) distinct sign-changing zeros in \(I\). Otherwise the product of its fewer sign-change factors contradicts that orthogonality. Thus \(\Pi_Lh\) interpolates \(h\) at \(p=L+1\) points of \(I\). The ordinary divided-difference remainder, on the interval joining these nodes to a source point \(t<\alpha a\), yields

\[
|\epsilon_{q,z,J}(t)|
\le
\frac{[16\pi^2e(U-t)]^p}{2(2p)!q^{2p}}.
\tag{13}
\]

If the projection error is identically zero, (13) is automatic. Node locations can depend on every parameter; only their membership in \(I\) is used.

On the square-root scalar row, \(c_{q,z,0}(s^2)=\cos(A_0s)\cos(B_0s)\). Its derivative of order \(2p\) is bounded by \((16\pi^2e/q^2)^p/2\). The degree \(2p-1\) projection supplies \(2p\) interpolation nodes, giving the sharper scalar version

\[
|\epsilon_{q,z,0}(t)|
\le
\frac{[16\pi^2e(V-\sqrt t)^2]^p}{2(2p)!q^{2p}}
\le
\frac{[16\pi^2e(U-t)]^p}{2(2p)!q^{2p}}.
\tag{14}
\]

Multiplying by the canonical prefactor 2 and \(|S|/q\le1\), and using
\(\sum_{q>D}q^{-2p}\le D^{1-2p}/(2p-1)\), proves (1). Absolute convergence and interchange with the finite source measure follow from the same bound.

The improvement in (13) uses the exact Legendre Riesz construction. For an arbitrary output with only the same vanishing row moments, the elementary Taylor argument instead gives

\[
|(\mathcal Q^{>D}F)_j(e)|
\le
\frac{2(16\pi^2e)^p}
 {(2p)!(2p-1)D^{2p-1}}
\sum_J\int E^p|F_J(E)|d\omega_J(E).
\tag{15}
\]

It is not legitimate to replace this last moment by the source-only moment in (1) without the projection identity.

The inherited bound \(|n_{a,J}(t)|\le1100at e^{4\pi\sqrt{at}}\) and \(\sum_J\int_0^b t\,d\omega_J\le3b^2\) give a simple finite specialization. If

\[
\frac pa\le\frac{2\pi(v-\kappa)}{\sqrt\kappa}
=\frac{7\pi\sqrt{10}}{25},
\qquad \kappa=\frac1{10},
\tag{16}
\]

then \(t\mapsto(U-t)^pe^{4\pi\sqrt{at}}\) is increasing on \([0,b]\). In particular, both \(L=\lfloor a/4\rfloor\) and \(L=\lfloor a/8\rfloor\) satisfy (16) for \(a\ge100\). Therefore

\[
\boxed{
\mathcal T_D(e):=
33a^3e^{4\pi\sqrt\kappa a}
\frac{[16\pi^2e(U-b)]^p}
 {(2p)!(2p-1)D^{2p-1}}
}
\tag{17}
\]

bounds (1). The weighted source integral in (1) may be retained for a sharper certificate.

## Finite actual-source enclosure

Write \(q^{(1)}_{a,J}\) for the exact denominator-one vacuum contribution and

\[
d\tau_J(t)=512at\,e^{2\pi\sqrt{at}}d\omega_J(t),\qquad
T_a=\sum_J\int d\tau_J
\le1536ab^2e^{2\pi\sqrt{ab}}.
\tag{18}
\]

The numerator bound
\(|q^{\rm vac}_{a,J}-q^{(1)}_{a,J}|\le512at e^{2\pi\sqrt{at}}\)
holds on all physical rows, including \(t\downarrow0\) on the scalar row. There the normal-series estimate (V2) applies and the continued central source term is absent.

Define the entirely finite-denominator expression

\[
V_{1,D}(z)=
-\sum_J\int_0^b
q^{(1)}_{a,J}(t)W_{D,z,J}(t)d\omega_J(t).
\tag{19}
\]

If a validated computation returns \(\widehat V_{1,D}\) with absolute error at most \(\eta_{\rm num}\), then

\[
\boxed{
|(\mathcal Q_CF)(z)-\widehat V_{1,D}(z)|
\le
\eta_{\rm num}+\mathcal T_D(e)+\mathcal E_D(z),
\quad
\mathcal E_D(z)=\sum_J\int|W_{D,z,J}(t)|d\tau_J(t).
}
\tag{20}
\]

A useful alternative is

\[
\mathcal E_D(z)
\le
\sqrt{T_a
 \sum_J\int W_{D,z,J}(t)^2d\tau_J(t)}.
\tag{21}
\]

The complete signed denominator sum and the complete source-minus-projection residual remain inside the absolute value or square. No separate estimate of the much larger source and shell contributions is necessary.

Equation (20) is a certificate for the actual profile constructed from the actual source, even though its center (19) uses \(q^{(1)}\). The reason is linearity of the whole map \(\nu\mapsto\nu+\text{Legendre output}(\nu)\). Replacing the source also changes its output; (5) includes both changes exactly.

The source formula needed in (19) is

\[
\begin{aligned}
q^{(1)}_{a,J}(t)
&=32\pi^4(t^2-J^2)\chi_a(t+J)\chi_a(t-J),\\
\chi_a(u)
&=\operatorname{sinhc}(\alpha_a\sqrt u)
 \operatorname{sinhc}(\alpha'_a\sqrt u),\\
\alpha_a&=\pi(\sqrt a+\sqrt{a-2}),\qquad
\alpha'_a=\frac{2\pi^2}{\alpha_a},\qquad
\operatorname{sinhc}(z)=\frac{\sinh z}{z},\quad
\operatorname{sinhc}(0)=1.
\end{aligned}
\tag{22}
\]

There is no subtraction of nearly equal hyperbolic cosines.

For validated one-dimensional integration, the nonzero-row substitution
\(t=\sqrt{J^2+x^2}\), \(0\le x\le\sqrt{b^2-J^2}\), gives

\[
q^{(1)}_{a,J}(t)d\omega_J
=32\pi^4\frac{x^2}{t}\chi_a(t+J)\chi_a(t-J)\,dx,
\qquad
d\tau_J=512a e^{2\pi\sqrt{at}}\,dx.
\tag{23}
\]

On the scalar row put \(t=s^2\), \(0\le s\le\sqrt b\). Then

\[
q^{(1)}_{a,0}(t)d\omega_0
=64\pi^4s^3\chi_a(s^2)^2\,ds,\qquad
d\tau_0=1024as e^{2\pi\sqrt a\,s}\,ds.
\tag{24}
\]

These formulas remove the physical endpoint singularities. Source rows with \(|J|=b\) have zero continuous mass.

## Polynomial implementation without large integrals

There is also a finite polynomial implementation of (19), useful when a general integration oracle is undesirable. Put

\[
B_{r,z,J}(E)=
\sum_{\ell=0}^r
\frac{[(e+j)(E+J)]^\ell[(e-j)(E-J)]^{r-\ell}}
 {(2\ell)!(2r-2\ell)!}.
\tag{25}
\]

For an integer Taylor cutoff \(M\ge L\), replace each residual in (7) by

\[
\epsilon^{[M]}_{q,z,J}(t)
=\sum_{r=L+1}^M
(-1)^r\left(\frac{2\pi}{q}\right)^{2r}
[B_{r,z,J}(t)-(\Pi_JB_{r,z,J})(t)].
\tag{26}
\]

Every annihilated coefficient is removed symbolically. The projection in (26) is finite polynomial algebra, in \(E\) or in \(s=\sqrt E\), with exact shell endpoints.

For \(m=M+1\), the real cosine Taylor remainder and product-to-sum identity imply

\[
\left|c_{q,z,J}(E)
-\sum_{r=0}^M(-1)^r(2\pi/q)^{2r}B_{r,z,J}(E)\right|
\le\frac{(16\pi^2eE)^m}{(2m)!q^{2m}}.
\tag{27}
\]

Let \(\Lambda_J(t)\) be any bound for the projection evaluation norm at the source point, for example

\[
\Lambda_J(t)=
\begin{cases}
\sum_{k=0}^L(2k+1)|P_k(T(t))|,&\text{energy projection},\\
\sum_{k=0}^{2L+1}(2k+1)|P_k(\tau(\sqrt t))|,&\text{square-root scalar projection},
\end{cases}
\tag{28}
\]

where \(\tau(s)=(2s-A-V)/(V-A)\). Then replacing \(W_D\) by the finite polynomial \(W_D^{[M]}\) formed from (26) has pointwise error at most

\[
\frac{2(16\pi^2e)^m}{(2m)!}
[t^m+\Lambda_J(t)U^m]\sum_{q=1}^Dq^{-2m}.
\tag{29}
\]

Multiplying (29) by \(q^{(1)}d\omega\) and integrating gives an explicit additional numerical error in (19). This converges to zero for fixed finite \(a,L,D,z\) as \(M\to\infty\). The coefficient growth affects required precision, not the validity of the remainder.

To make the remaining \(q^{(1)}\) integral finite algebra as well, truncate each factor

\[
\operatorname{sinhc}(A_0\sqrt u)
=\sum_{k=0}^P\frac{(A_0^2u)^k}{(2k+1)!}
+\operatorname{Tail}_P(A_0^2u).
\tag{30}
\]

On \(0\le u\le2b\), put \(T=A_0\sqrt{2b}\). If
\(\rho=T^2/[(2P+4)(2P+5)]<1\), positivity and the successive-term ratio give

\[
0\le\operatorname{Tail}_P(A_0^2u)
\le
\frac{T^{2P+2}}{(2P+3)!(1-\rho)}.
\tag{31}
\]

There are two factors with \(A_0=\alpha_a\) and two with \(A_0=\alpha'_a\). If their tail bounds are \(\varepsilon_\alpha,\varepsilon_{\alpha'}\), the error in their product is at most

\[
2\varepsilon_\alpha e^{T_\alpha+2T_{\alpha'}}
+2\varepsilon_{\alpha'}e^{2T_\alpha+T_{\alpha'}}.
\tag{32}
\]

This follows by telescoping the product and using \(\operatorname{sinhc}(t)\le e^t\). Multiplication by \(32\pi^4(t^2-J^2)\) bounds the numerator error. Pair this bound with \(|W_D^{[M]}|\), or a certified polynomial absolute-value bound, to obtain another explicit part of \(\eta_{\rm num}\).

After these two finite truncations, every nonzero-row source integral reduces to

\[
I_r(J;b)=\int_{|J|}^b\frac{t^r}{\sqrt{t^2-J^2}}\,dt,
\tag{33}
\]

with the exact recurrence

\[
\begin{aligned}
I_0&=\operatorname{arcosh}(b/|J|),\qquad
I_1=\sqrt{b^2-J^2},\\
I_r&=\frac{b^{r-1}\sqrt{b^2-J^2}}r
+\frac{(r-1)J^2}{r}I_{r-2},
\qquad r\ge2.
\end{aligned}
\tag{34}
\]

On the scalar row, the required exponents may be half-integers in the square-root construction; all are positive because the source polynomial retains its factor \(t^2\). The rule is simply
\(\int_0^b t^\rho d\omega_0=b^\rho/\rho\) for \(\rho>0\).
Thus finite Kloosterman sums, finite polynomial arithmetic, and enclosures of elementary constants suffice to evaluate the center (19) to arbitrary precision. This is a statement about the denominator-one center, not about eliminating the actual-source uncertainty in (20).

A reproducible finite computation records the exact computable parameter \(a\), the output \(z=(e,j)\), integers \(L,D,M\), the four sinhc truncation orders, the row range, arithmetic precision, and enclosures for all elementary constants and finite Kloosterman sums. It reports the polynomial-evaluation enclosure, the errors from (29) and (31)–(32), the actual-source uncertainty from (20) or (21), and the denominator tail from (1) or (17). When the source integrals are evaluated by quadrature instead, its validated error replaces the polynomial implementation errors. No pointwise continued-central oracle is among these inputs.

For one output point, a direct implementation needs \(2\lfloor b\rfloor+1\) source rows, denominators \(q\le D\), and finitely many shell/source moments. A naive Kloosterman enumeration costs \(O(aD^2)\) arithmetic terms; the polynomial degrees and the precision must be recorded separately. No large quadrature or high-degree calculation has been run here.

## Explicit error scale on the canonical cutoff

The bounds can be stronger than a uniform \(62^L\) or \(124^{2L+1}\) source estimate. Put \(x=t/a\), \(y=\sqrt x\), and define the exact extrapolation factors

\[
\begin{aligned}
\rho_E(x)
&=\frac{\alpha+v-2x+2\sqrt{(\alpha-x)(v-x)}}{v-\alpha},\\
\rho_s(y)
&=\frac{\sqrt\alpha+\sqrt v-2y
+2\sqrt{(\sqrt\alpha-y)(\sqrt v-y)}}{\sqrt v-\sqrt\alpha}.
\end{aligned}
\tag{35}
\]

For a source point below the shell, the elementary exterior Legendre bound gives \(|P_k(T(t))|\le\rho_E(x)^k\), and similarly in the scalar coordinate. Since \(|c_q|\le1\),

\[
|W_{D,z,J}(t)|\le2D[1+\Lambda_J(t)]
\tag{36}
\]

uniformly over every physical output \(z\). There is also a bound uniform in the denominator cutoff which keeps the scalar-output origin:

\[
\boxed{
|W_{D,z,J}(t)|
\le\frac{8\pi^4}{3}\,e[t+U\Lambda_J(t)].
}
\tag{36a}
\]

Indeed \(c_q-\Pi_Jc_q=(c_q-1)-\Pi_J(c_q-1)\), and
\(|c_q(E)-1|\le8\pi^2eE/q^2\) by the real cosine inequality and \(jJ\le eE\). Summing the canonical prefactor 2 with \(\zeta(2)=\pi^2/6\) proves (36a). It holds also for the infinite denominator sum by absolute convergence. Retaining the dependence on \(t\) in the source exponential is essential.

For the ordinary profile, \(L=\lfloor a/4\rfloor\). For the square-root profile, \(L=\lfloor a/8\rfloor\). The relevant functions
\(2\pi\sqrt x+(L/a)\log\rho_E(x)\) and
\(2\pi y+((2L+1)/a)\log\rho_s(y)\)
are increasing on their source intervals. Indeed

\[
(\log\rho_E)'=-\frac1{\sqrt{(\alpha-x)(v-x)}},\qquad
(\log\rho_s)'=-\frac1{\sqrt{(\sqrt\alpha-y)(\sqrt v-y)}}.
\tag{37}
\]

For \(x\le1/10\), the positive derivative in the energy expression exceeds \(9\), while its negative term has magnitude below \(2\). In the scalar expression, \((2L+1)/a\le0.26\), the denominator exceeds \(0.157\), and \(2\pi>6\). These inequalities hold for every \(a\ge100\).

Consequently a fully finite bound for (20)'s source error is

\[
\mathcal E_D(z)
\le3072Dab^2e^{2\pi\sqrt{ab}}\,[1+\mathfrak B_a],
\tag{38}
\]

where

\[
\mathfrak B_a=
\begin{cases}
(L+1)^2\rho_E(\kappa)^L,&\text{ordinary profile},\\
\max\{(L+1)^2\rho_E(\kappa)^L,\,
(2L+2)^2\rho_s(\sqrt\kappa)^{2L+1}\},
&\text{square-root profile}.
\end{cases}
\tag{39}
\]

The bounds
\(\rho_E(\kappa)<36<e^4\) and
\(\rho_s(\sqrt\kappa)<43<e^4\)
are sufficient. For the second, use
\(\sqrt\alpha<0.475\), \(\sqrt v<0.49\), \(\sqrt\kappa>0.316\),
\(\sqrt v-\sqrt\alpha=(v-\alpha)/(\sqrt v+\sqrt\alpha)>3/193\),
and bound the numerator by
\(2(\sqrt\alpha+\sqrt v-2\sqrt\kappa)<0.666\).
Thus for fixed \(D\), both constructions obey

\[
\limsup_{a\to\infty}\frac1a\log
\sup_{z\in\Omega_C}\mathcal E_D(z)
\le2\pi\sqrt\kappa+1<\pi-\frac1{10}.
\tag{40}
\]

The last strict inequality follows from \(\sqrt{1/10}<19/60\) and \(\pi>3\).

A concrete denominator choice also places the kernel tail below the rate \(\pi\). The weaker bound \(U-t\le U\) in (1), Stirling's formula, and \(e\le2C=a/2\) give, if \(L/a\to\eta>0\),

\[
\limsup_{a\to\infty}\frac1a\log
\sup_{z\in\Omega_C}|(\mathcal Q^{>D}F)(z)|
\le
4\pi\sqrt\kappa+
2\eta\left[1+\log\frac{2\pi\sqrt{v/2}}{\eta D}\right].
\tag{41}
\]

For \(\eta=1/4\), choose \(D=256\). The ratio in (41) is below \(1/25\), and \(\log25>3\), giving a rate below \(4\pi\sqrt\kappa-1<\pi\). For \(\eta=1/8\), choose \(D=2048\). The ratio is below \(1/100\), and \(\log100>9/2\), giving a rate below \(4\pi\sqrt\kappa-7/8<\pi\). Using \(\pi<22/7\) and \(\sqrt\kappa<19/60\), the latter margin is at least \(31/840\). These are fixed finite denominator cutoffs, not growing scans.

The same error rates hold in \(\mathcal H_C\), despite the scalar infinite reference mass at zero. For the tail, its \(e^p\) factor and \(\int_{\Omega_C}e\,d\omega\le12C^2\) imply
\(\|\mathrm{tail}\|_{\mathcal H_C}\le\sqrt{6C}\mathcal T_D(2C)\).
For the source uncertainty, use (38) on \(e\ge1\), whose reference measure is at most \(4C+\log C\). On the scalar output row \(0<e<1\), (13)–(14) and the finite sum give an additional bound \(A_a e^p\), where

\[
A_a\le
T_a\,\frac{(16\pi^2U)^p}{(2p)!}
\sum_{q=1}^Dq^{-2p}.
\tag{42}
\]

Its norm on \((0,1)\) is at most \(A_a/\sqrt{2p}\), and
\(a^{-1}\log A_a\to-\infty\) at either positive slope. A simpler complete finite Hilbert bound follows directly from (36a), \(\|e\|_{\mathcal H_C}\le\sqrt{24}\,C^{3/2}\), and the same endpoint monotonicity:

\[
\boxed{
\|\mathcal E_D\|_{\mathcal H_C}
\le
\frac{8\pi^4}{3}\,U\sqrt{24}\,C^{3/2}
\;1536ab^2e^{2\pi\sqrt{ab}}[1+\mathfrak B_a].
}
\tag{42a}
\]

It is uniform in finite \(D\), and also bounds the difference between the two complete direct fields built from the actual source and from \(q^{(1)}\). Together with \(\sqrt{6C}\mathcal T_D(2C)\), it is an explicit finite bound for the error between the actual direct field and the unevaluated finite-denominator center (19) in \(\mathcal H_C\). The physical scalar origin therefore costs no exponential factor.

A numerical certificate for the center in the Hilbert norm must also preserve the scalar-output vanishing factor. A uniform absolute rounding error cannot be integrated against \(de/e\) down to zero. In the finite polynomial implementation, the scalar-output expansion starts at \(e^{L+1}\), so coefficient enclosures can retain this factor exactly; alternatively one proves a separate vanishing error bound near zero.

Equations (40)–(42a) are error scales for the finite direct-field enclosure. They are not estimates of the center (19), whose signed value still has to be evaluated. For example, \((a,L,D)=(100,25,256)\) and \((100,12,2048)\) specify the two finite constructions, but no numerical value of (19), no finite relative-reserve certificate for its direct field, and no energy conclusion at those parameters are asserted. A cheaper first implementation test can take \(a=100,L=4,D=16\) and one output point; the same finite formulas apply with their explicit, possibly large errors.

## Continued source term and remaining input

The direct kernel's central term vanishes because each input row of \(F\) has zero ordinary mass. This does not cancel the continued central term inside the vacuum source. On a nonzero source row it is

\[
c_J^{\rm vac}
=-2[Z_{J,1}(1/2)+Z_{J,-1}(1/2)].
\tag{43}
\]

Its contribution to (19)'s actual-source replacement is
\(-c_J^{\rm vac}\int W_{D,z,J}(t)d\omega_J(t)\).
There is no identity in this argument forcing that integral to vanish.

If a sharper source enclosure is needed, compute the ordinary vacuum series through a finite source denominator \(T\), using the four censored seeds
\((-a,0),(1-a,1),(1-a,-1),(2-a,0)\)
with signs \(+,-,-,+\). The omitted normal series is bounded by

\[
\frac{64\pi^2at}{T}
\exp\left(\frac{4\pi\sqrt{ab}}{T+1}\right),
\tag{44}
\]

by the intact hyperbolic bracket estimate and \(\sum_{q>T}q^{-2}\le1/T\). The separate central uncertainty can be bounded after its signed pairing by

\[
4C_Z\sum_{0<|J|\le b}\sqrt{|J|}
\left|\int W_{D,z,J}(t)d\omega_J(t)\right|,
\qquad C_Z=172947960.
\tag{45}
\]

Increasing \(D,T\) and numerical precision does not make (45) vanish. Arbitrary-accuracy evaluation of the actual-source field would additionally need enclosures for these finitely many continued central coefficients, or a new exact cancellation of their displayed weights. The denominator-one enclosure (20) needs neither, and already has the rigorously improved source-error scale (40).

Finally, the row conditions belong to \(F\), not to \(P_C^{-1}F\). None of (1)–(45) asserts that the row-moment annihilator is invariant under that inverse. These results give a finite direct-field evaluation route and control its approximation errors. The signed center, the full inverse response, the threshold condition, and the total Schur energy remain separate questions.

## Review

The complete draft received two independent passes, including the finite polynomial evaluator, all source-tail constants, endpoint monotonicity, both denominator cutoffs, Hilbert-origin control, and the continued-source qualification. Both reviewers separately verified the projection identity, scalar-coordinate normalization, real derivative bound, orthogonality-zero argument, source-only denominator tail, the factor \(1/2\) in (12), its cancellation against the canonical prefactor 2, and the new bounds (36a)/(42a). The review also required preserving the scalar-output vanishing factor in any numerical Hilbert error, as now stated. No mathematical correction was required, no additional agents were spawned, and no numerical field value has been inferred.
