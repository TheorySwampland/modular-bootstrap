# Refined cost for separate row moments

Date: 2026-09-23. Keeping the source exponential and the polynomial extrapolation factor at the same source energy doubles the proved affordable ordinary degree from \(\lfloor a/4\rfloor\) to \(\lfloor a/2\rfloor\). A mixed family may instead use that degree on each nonzero spin row and scalar half-powers through the independent degree \(\lfloor a/2\rfloor\); it includes the scalar rank equation. Both constructions have actual-source relative-cost rate strictly below \(-47/1000\).

The source, physical shell and explicit Legendre representatives are unchanged from [row-polynomial-cost.md](row-polynomial-cost.md). This note improves their coefficient estimates. It does not assert that the new family preserves the thermal-angular union or controls inverse energy.

## Parameter and statement

Use
\[
\kappa=\frac1{10},\quad\beta=\frac15,\quad\gamma=\frac14,
\quad \alpha=\frac9{40},\quad v=\frac6{25},\quad a\ge100,
\]
\[
b=\kappa a,\quad C=\gamma a,\quad
I_a=(\alpha a,va),\quad m_a=\lfloor b\rfloor.
\tag{1}
\]
Let \(n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}\) be the actual all-spin continuous vacuum deletion numerator, with the same ordinary reference measure and reserve \(H_{a,J}\) as the cited theorem. In particular no denominator-one source replacement, atomic marker, or threshold atom is included here. Set
\[
C_{\rm row}=\frac{1760(5/4)^{10}}{\epsilon_0},
\quad \epsilon_0=(2^{20}66^6)^{-1},
\]
\[
\Delta_E=2\pi\left(\sqrt{\alpha+\kappa}
+\sqrt{\alpha-\kappa}-2\sqrt\kappa\right),
\qquad \Delta_s=4\pi(\sqrt\alpha-\sqrt\kappa),
\]
\[
R_E=\frac{\alpha+v-2\kappa+
2\sqrt{(\alpha-\kappa)(v-\kappa)}}{v-\alpha}
=\frac{53+20\sqrt7}{3},
\]
\[
R_s=\frac{\sqrt\alpha+\sqrt v-2\sqrt\kappa+
2\sqrt{(\sqrt\alpha-\sqrt\kappa)(\sqrt v-\sqrt\kappa)}}
{\sqrt v-\sqrt\alpha}.
\tag{2}
\]

For every integer \(0\le L\le a/2\), the ordinary-energy Legendre construction in the cited theorem matches all row moments through degree L and has the stronger finite bound
\[
\boxed{\|r_a/H_a\|_\infty
\le C_{\rm row}a^{12}(L+1)^2R_E^L e^{-\Delta_Ea}.}
\tag{3}
\]
This includes the scalar ordinary energy moments through L; it does not separately impose the square-root moment.

There is also a mixed construction with independently chosen integers
\[
0\le L\le a/2,\qquad 0\le D\le a/2.
\]
It matches \(E^k\) on every nonzero source spin row for \(0\le k\le L\), and \(E^{k/2}\) on the scalar row for \(0\le k\le D\). It satisfies
\[
\boxed{\|\widetilde r_a/H_a\|_\infty
\le C_{\rm row}a^{12}
\max\left\{(L+1)^2R_E^L e^{-\Delta_Ea},
(D+1)^2R_s^D e^{-\Delta_sa}\right\}.}
\tag{4}
\]
For \(D\ge1\), it sets \(\langle g_C,n_a+\widetilde r_a\rangle=0\), where \(g_C(E,J)=\mathbf1_{J=0}\sqrt E\). Its scalar ordinary energy degree is \(\lfloor D/2\rfloor\). No relation \(D=2L+1\) is imposed or used in (4).

The strict constants proved below are
\[
\boxed{\Delta_E-\tfrac12\log R_E>\frac{47}{1000},
\qquad \Delta_s-\tfrac12\log R_s>\frac{69}{625}>\frac{11}{100}.}
\tag{5}
\]
Consequently the ordinary construction with \(L=\lfloor a/2\rfloor\), and the mixed construction with \(L=D=\lfloor a/2\rfloor\), both obey
\[
\boxed{\limsup_{a\to\infty}a^{-1}\log\|r_a/H_a\|_\infty
<-\frac{47}{1000}.}
\tag{6}
\]
The notation r in (6) means the corresponding construction. A zero norm has logarithm \(-\infty\). The finite bounds are valid for every stated a; they need not yet be numerically small at \(a=100\).

## Joint source and extrapolation bound

For \(0\le x\le\kappa\), define
\[
\rho_E(x)=\frac{\alpha+v-2x+
2\sqrt{(\alpha-x)(v-x)}}{v-\alpha}.
\]
The Legendre estimate on the source is
\[
|P_k(t_a(F))|\le\rho_E(F/a)^k,
\qquad t_a(F)=\frac{2F/a-\alpha-v}{v-\alpha}.
\]
Differentiation gives the exact identity
\[
(\log\rho_E)'(x)=-\frac1{\sqrt{(\alpha-x)(v-x)}}.
\tag{7}
\]
For \(0<x\le\kappa\) and \(0\le k/a\le1/2\),
\[
\frac{d}{dx}\left[4\pi\sqrt x+\frac ka\log\rho_E(x)\right]
=\frac{2\pi}{\sqrt x}-
\frac{k/a}{\sqrt{(\alpha-x)(v-x)}}>14.
\tag{8}
\]
Indeed \(\sqrt\kappa<1/3\), \(\pi>3\), and
\(\sqrt{(\alpha-\kappa)(v-\kappa)}=\sqrt7/20>1/8\).
Continuity at x=0 therefore yields
\[
\boxed{e^{4\pi a\sqrt x}\rho_E(x)^k
\le e^{4\pi a\sqrt\kappa}R_E^k
\quad(0\le x\le\kappa,\ k\le a/2).}
\tag{9}
\]
The estimate takes the supremum after multiplying the two energy-dependent factors. Their individual maxima occur at different source energies.

For the exact signed coefficients of the original row interpolant,
\[
\mu_{J,k}=
\int_{|J|\le F\le b,\ F>0}
P_k(t_a(F))n_{a,J}(F)\,d\omega_J(F),
\]
the inherited actual-source bound (V5) gives
\[
\begin{aligned}
|\mu_{J,k}|
&\le1100a\int_{|J|}^{b}F
 e^{4\pi\sqrt{aF}}\rho_E(F/a)^k\,d\omega_J(F)\\
&\le1100a\sqrt{b^2-J^2}
 e^{4\pi\sqrt\kappa\,a}R_E^k\\
&\le110a^2 e^{4\pi\sqrt\kappa\,a}R_E^k.
\end{aligned}
\tag{10}
\]
At \(J=0\), the middle integral of \(F\,d\omega_0\) is b. Thus (10) retains the vanishing scalar source numerator; it never integrates the scalar reference measure alone at zero. At \(|J|=b\) the continuous source mass is zero.

The exact Legendre representative and density conversion from the original theorem are
\[
r_{a,J}(E)=-\frac{\sqrt{E^2-J^2}}{(v-\alpha)a}
\sum_{k=0}^{L}(2k+1)\mu_{J,k}P_k(t_a(E))
\mathbf1_{I_a}(E),
\qquad r_{a,J}d\omega_J=f_J(E)dE.
\tag{11}
\]
They reproduce every polynomial target through L. Since \(|P_k|\le1\) on the shell, \(R_E>1\), and \(v/(v-\alpha)=16\), (10) implies
\[
\boxed{\|r_a\|_\infty
\le1760a^2(L+1)^2R_E^L e^{4\pi\sqrt\kappa\,a}.}
\tag{12}
\]
The common reserve lower bound is unchanged:
\[
H_{a,J}(E)\ge\frac{\epsilon_0}{(5a/4)^{10}}
\exp\left[2\pi a\left(\sqrt{\alpha+\kappa}
+\sqrt{\alpha-\kappa}\right)\right]
\quad(E\in I_a,\ |J|\le b).
\tag{13}
\]
Dividing (12) by (13) proves (3), for all physical source rows including the scalar row. There is no factor for the number of spin rows in a supremum norm.

## Independent scalar half-degree

Put \(A=\sqrt\alpha\), \(V=\sqrt v\), and \(y=s/\sqrt a\), where \(s=\sqrt E\). For \(0\le y\le\sqrt\kappa\), define
\[
\rho_s(y)=\frac{A+V-2y+2\sqrt{(A-y)(V-y)}}{V-A},
\qquad
(\log\rho_s)'(y)=-\frac1{\sqrt{(A-y)(V-y)}}.
\tag{14}
\]
The scalar source phase is \(4\pi ay\). For \(k/a\le1/2\),
\[
\frac{d}{dy}\left[4\pi y+\frac ka\log\rho_s(y)\right]
=4\pi-\frac{k/a}{\sqrt{(A-y)(V-y)}}>\frac{17}{2}.
\tag{15}
\]
For an elementary lower bound, use \(A>47/100\), \(V>48/100\), and \(\sqrt\kappa<8/25\). Their product bound gives
\((A-\sqrt\kappa)(V-\sqrt\kappa)>3/125>1/49\), and \(\pi>3\) proves (15). Consequently the analogue of (9) is
\[
e^{4\pi ay}\rho_s(y)^k
\le e^{4\pi a\sqrt\kappa}R_s^k.
\tag{16}
\]

Use the actual scalar pushforward and the Legendre coordinate
\[
d\widetilde\nu_0(s)=2n_{a,0}(s^2)\frac{ds}{s},
\qquad
\tau_a(s)=\frac{2s/\sqrt a-A-V}{V-A},
\quad 0<s\le\sqrt b.
\]
For its exact signed coefficients,
\[
\widetilde\mu_k=\int P_k(\tau_a(s))\,d\widetilde\nu_0(s),
\]
(V5) and (16) give directly
\[
\begin{aligned}
|\widetilde\mu_k|
&\le2200a\int_0^{\sqrt b}s
 e^{4\pi\sqrt a\,s}\rho_s(s/\sqrt a)^k\,ds\\
&\le1100ab\,e^{4\pi\sqrt\kappa\,a}R_s^k
=110a^2 e^{4\pi\sqrt\kappa\,a}R_s^k.
\end{aligned}
\tag{17}
\]
No source total-variation estimate is multiplied by a separate worst extrapolation factor in this step.

For any chosen D in the theorem, define
\[
\widetilde f(s)=-\frac1{\sqrt a(V-A)}
\sum_{k=0}^{D}(2k+1)\widetilde\mu_kP_k(\tau_a(s)),
\]
\[
\widetilde r_{a,0}(E)=\frac{\sqrt E}{2}
\widetilde f(\sqrt E)\mathbf1_{I_a}(E).
\tag{18}
\]
The exact identity
\(\widetilde r_{a,0}\,dE/E=\widetilde f(s)\,ds\)
proves all scalar half-power matches through D. The density conversion and the original rational comparison \(V/[2(V-A)]<16\) imply
\[
\|\widetilde r_{a,0}\|_\infty
\le1760a^2(D+1)^2R_s^D e^{4\pi\sqrt\kappa\,a}.
\tag{19}
\]
This row has the stronger scalar reserve bound
\[
H_{a,0}(E)\ge\frac{\epsilon_0}{(5a/4)^{10}}
 e^{4\pi\sqrt\alpha\,a},\qquad E\in I_a.
\tag{20}
\]
Equations (19)–(20) give the scalar term in (4). Combine it with (3) only on the disjoint nonzero rows, taking a maximum. This proves the full mixed bound.

## Strict arithmetic margin

All comparisons in this section can be checked with rational arithmetic and positive finite exponential sums. The standalone [checker](verify-row-cost-refinement.py) records them in [the certificate](row-cost-refinement-certificate.json); neither script nor certificate evaluates the source coefficients.

The rational square comparisons and the Machin lower bound for pi give
\[
\pi>\frac{314159}{100000},\qquad
\sqrt{13/40}>\frac{570087}{10^6},\quad
\sqrt{1/8}>\frac{353553}{10^6},\quad
\sqrt{1/10}<\frac{316228}{10^6}.
\]
They imply
\[
\Delta_E>\frac{3659}{2000}.
\tag{21}
\]
Since \(\sqrt7<53/20\), one has \(R_E<106/3\). The finite positive sum satisfies
\[
\sum_{j=0}^{12}\frac{(713/200)^j}{j!}>\frac{106}{3},
\]
so
\[
\log R_E<\frac{713}{200},\qquad
\Delta_E-\tfrac12\log R_E>\frac{47}{1000}.
\tag{22}
\]

For the scalar gap use
\[
\sqrt\alpha>\frac{4743416}{10^7},\qquad
\sqrt\kappa<\frac{3162278}{10^7},
\qquad \Delta_s>\frac{19869}{10000}.
\tag{23}
\]
To bound its extrapolation factor, let
\[
w=\frac{A+V-2\sqrt\kappa}{V-A},\qquad R_s=w+\sqrt{w^2-1}.
\]
Here w increases with A and decreases with V and \(\sqrt\kappa\). The rational bounds
\[
A<\frac{474342}{10^6},\qquad
V>\frac{489897}{10^6},\qquad
\sqrt\kappa>\frac{316227}{10^6}
\]
give
\[
w<\frac{331785}{15555}
<\frac12\left(\frac{1066}{25}+\frac{25}{1066}\right),
\qquad R_s<\frac{1066}{25}.
\]
Finally
\[
\sum_{j=0}^{12}\frac{(3753/1000)^j}{j!}>\frac{1066}{25}
\]
proves
\[
\log R_s<\frac{3753}{1000},\qquad
\boxed{\Delta_s-\tfrac12\log R_s>\frac{69}{625}.}
\tag{24}
\]
These prove (5)–(6). For orientation only, the exact margins are approximately \(0.04756048\) for ordinary rows and \(0.11060975\) for the scalar half-power row. The proof uses the strict rational bounds above.

## Domain and scope

The shell geometry and ordinary-measure conventions are unchanged. Every nonzero output value lies strictly in \(\Omega_C\setminus\Omega_B\), away from every spin opening. Endpoint values may be zero; the closed support can contain the shell endpoints and there are no atoms. All displayed source moments are absolutely convergent. The scalar degree-zero equation is ordinary mass matching; it is not a Hilbert test. All positive scalar powers, including the half-powers, are legitimate finite-band Hilbert rows.

For independently variable real signed spin rows, the ordinary family has \((2m_a+1)(L+1)\) independent equations. The mixed family has \(2m_a(L+1)+(D+1)\). One scalar constant must be removed to count only Hilbert rows. With \(L=D=\lfloor a/2\rfloor\), the mixed count is asymptotic to \(a^2/10\). An imposed spin-even sector duplicates the positive and negative row conditions and has the corresponding smaller count.

In the mixed construction, the direct scalar rank term vanishes on \(n_a+\widetilde r_a\). The scalar response row \(P_C^{-1}g_C\) is a different condition; it is not imposed by this result. These families neither assert preservation of the earlier thermal-angular union nor provide an inverse-energy, threshold, or complete-spectrum certificate. The proved improvement is an explicit affordable degree for the same actual source and physical shell.

## Reproduction

From the repository root run:

```sh
uv run --no-project python -B \
  research/modular-bootstrap-kappa-bound/output/verify-row-cost-refinement.py
```

The checker uses only exact standard-library rational arithmetic. Its 36 passing comparisons include both joint-phase derivative margins, the reserve gaps, the positive Taylor sums for the logarithm bounds, and the density-conversion constants. It records its own SHA-256 hash and zero new source integrals. These arithmetic checks do not replace the analytic moment reproduction, actual vacuum estimate, or support proof.

## Review

The complete theorem and finite constants passed independent full-note review, followed by an exact replay of all 36 rational comparisons. The audit separately checked both joint phases, actual-source integrability, Legendre density conversion, independent scalar degree, support and dimension statements, and the direct-versus-inverse distinction. The [review record](../work/row-cost-refinement-review.md) gives the verification scope.
