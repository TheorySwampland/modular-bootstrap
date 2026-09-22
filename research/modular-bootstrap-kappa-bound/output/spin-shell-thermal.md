# A surviving thermal moment after polynomial row matching

Date: 2026-09-23. The new spin-dependent shell profile, including its scalar rank lift and ordinary degree \(\lfloor7a/10\rfloor\) on every source row, leaves the fixed-order compact thermal source moment unchanged to relative exponential accuracy. Consequently its actual inverse root energy retains at least the original enlarged-cutoff exponential rate
\[
\Lambda_C=\frac{4\pi}{\sqrt{10}}+\pi\sqrt{\frac35}>2\pi.
\]
The proof controls the signed pairing of the actual source plus the explicit profile. It does not infer energy from a large pointwise field, or infer a source-sized residual merely because the thermal equation was not imposed.

The result rules out reducing this particular profile's energy below \(\Lambda_C\). It is not a physical infeasibility theorem: \(2\pi\) is the threshold of an available sufficient energy-to-field estimate, and a direct signed-field construction remains a different question.

## Actual row and profile

Fix \(\kappa=1/10\), \(C=a/4\), and \(\nu=32\). Write
\[
v(E)=v_{\nu,C}(E),\qquad
V_J(E)=v(E),\qquad
U=\mathbf1_{\Omega_C}V.
\tag{1}
\]
These are exactly the thermal Hilbert rows in [inverse-rate.md](inverse-rate.md), equations (8), (15)–(20), and (30)–(31). The component \(U_J(E)\) is the same physical function \(v(E)\) on every row. Its pairing uses the actual measures
\[
d\omega_0=dE/E,\qquad
d\omega_J=dE/\sqrt{E^2-J^2}\quad(J\ne0).
\]
No extra row weight is inserted into the test. The factors converting a prescribed numerator to a Lebesgue density will appear explicitly below.

Let \(n=-\mathbf1_{0<E\le a/10}q_a^{\rm vac}\) be the actual continuous vacuum deletion. Let r be the ordinary polynomial output from [spin-shell-cost.md](spin-shell-cost.md), and q its scalar lift from [spin-shell-rank.md](spin-shell-rank.md). Set
\[
L=\lfloor7a/10\rfloor,\quad N=L+1,\quad
f_a=n+r+q,\quad
\sigma_a=P_C^{-1}f_a,\quad
\mathcal Q_a=\langle f_a,P_C^{-1}f_a\rangle
=\langle\sigma_a,P_C\sigma_a\rangle.
\tag{2}
\]
All these are the actual Hilbert numerators on \(\Omega_C\). In particular q is the prescribed projection lift, not an arbitrary reserve-bounded replacement.

For \(j=J/a\), the row interval is
\[
I_J=(\alpha_j a,v_j a),\qquad
\alpha_j=\frac{2001}{10000}+\frac54j^2,\qquad
v_j=\frac{2499}{10000}+j^2.
\]
Only \(|J|\le a/10\) occur. Put
\[
R=\frac{1250+\sqrt{1500499}}{249},\quad
S_0=\frac{4\pi}{\sqrt{10}},\quad
S=S_0+\pi\left(\sqrt{\frac35}-1\right).
\tag{3}
\]

The source-specific fixed-window theorem in [inverse-rate.md](inverse-rate.md), equations (27) and (35)–(38), applied at the enlarged cutoff \(C=a/4\), gives
\[
\langle U,n\rangle=-\exp\{Sa+o(a)\}.
\tag{4}
\]
This uses the actual denominator-one vacuum factorization and the strictly smaller signed remainder, not positivity of the full signed vacuum. The proof there applies to the vacuum-only source here; deleting its separate polynomial-size theta contribution does not change the rate or eventual sign. Equivalently, the leading source maximum is at \(E=a/10,J=0\), since \(\kappa<\gamma/(1+\gamma)\) for \(\gamma=1/4\).

The main conclusion is
\[
\boxed{\langle U,f_a\rangle
=\langle U,n\rangle\left[1+O(e^{-a/25})\right]
=-\exp\{Sa+o(a)\}.}
\tag{5}
\]
All large-a bounds below are uniform over every source spin row. Constants may depend on the fixed order \(\nu=32\), but never on a, J, or the polynomial index up to L.

## Exact signed projection identity

Let \(\Pi_{J,L}\) be the Lebesgue orthogonal projection onto degree-L polynomials on \(I_J\). It projects the actual physical function v, including its cutoff behavior if the interval crosses C. Its polynomial result is then evaluated at source energies by polynomial continuation.

The ordinary output has
\[
r_J(E)=\sqrt{E^2-J^2}\,f_J(E)\mathbf1_{I_J},
\qquad r_J\,d\omega_J=f_J\,dE,
\]
with \(f_J\) a degree-L polynomial. Polynomial reproduction therefore gives the exact identity
\[
\boxed{\langle U,n+r\rangle
=\sum_{|J|\le a/10}\int_{|J|}^{a/10}
[v(F)-(\Pi_{J,L}v)(F)]n_J(F)\,d\omega_J(F).}
\tag{6}
\]
On the scalar row the numerator multiplier is E, and the same formula is valid. The scalar source retains its \(O(F)\) numerator at zero.

Let \(g(E)=\sqrt E\) on the scalar interval, and define
\[
\phi=g-\Pi_{0,L}g,\quad
\mathcal N=\int_{I_0}\phi^2\,dE,\quad
e_g=\int_0^{a/10}\phi(F)n_0(F)\,\frac{dF}{F},\quad
c_v=\frac{\int_{I_0}v\phi\,dE}{\mathcal N}.
\]
The rank lift is \(q_0=-e_gE\phi/\mathcal N\) on \(I_0\), so
\[
\langle U,q\rangle=-e_gc_v.
\tag{7}
\]
Thus in (6) the scalar projected row is replaced by
\[
\Pi_{0,L}^{+}v=\Pi_{0,L}v+c_v\phi.
\tag{8}
\]
This is exactly the Lebesgue orthogonal projection onto
\(\operatorname{span}\{1,E,\ldots,E^L,\sqrt E\}\), followed by the indicated continuation of each basis function to \(F>0\). Equations (6)–(8) identify the signed residual of the specific constructed profile. They do not identify ordinary numerator moments with Hilbert pairings against a constant.

## Entire continuation and the physical cutoff

Put \(\lambda=\pi a\), \(X=1-4E/a\), and use the exact functions from [physical-window-moment.md](physical-window-moment.md), equations (2)–(3):
\[
P_m(X)=X^{m/2}I_m(\lambda\sqrt X),\qquad
Q_m(X)=X^{-m/2}I_m(\lambda\sqrt X),
\]
\[
d_m=I_m(\lambda)-I_{m+1}(\lambda)>0,
\qquad
w(E)=\frac{P_\nu(X)-Q_{\nu+1}(X)}{d_\nu}
-\frac{P_{\nu+1}(X)-Q_{\nu+2}(X)}{d_{\nu+1}}.
\tag{9}
\]
Their convergent power series define w as an entire function of E. It agrees with the physical v on \(E\le C\). For \(E>C\), the compact seed is absent, so
\[
v(E)-w(E)=-\frac{P_\nu(X)}{d_\nu}
+\frac{P_{\nu+1}(X)}{d_{\nu+1}}.
\tag{10}
\]
This difference cannot be discarded: some nonzero-spin intervals extend beyond C.

For integer m and \(X<0\),
\[
P_m(X)=(-1)^m(-X)^{m/2}J_m(\lambda\sqrt{-X}).
\]
On the present shells, \(E/a\le2599/10000\), so any negative X obeys
\(|X|\le99/2500<1\). The integer-order bound \(|J_m|\le1\) and the actual fixed-order normalizer give
\[
|v(E)-w(E)|\le K a^{3/2}e^{-\pi a}
\quad(E\in I_J,\ E>C).
\tag{11}
\]
Here and below K is finite and independent of a and J once a is sufficiently large. The scalar interval lies below C, so \(\langle v-w,q\rangle=0\).

The ordinary profile has the proved numerator bound
\[
\|r\|_\infty\le660a^2(L+1)^2R^Le^{S_0a}.
\]
The total reference mass of its shell is at most a: every row lies above \(E=a/5\), has \(|J|\le a/10\), and has width at most \(a/20\), so its reference mass is at most \(1/2\); there are at most \(a/5+1\le a\) rows for \(a\ge100\). Consequently
\[
|\langle v-w,r\rangle|
\le\operatorname{poly}(a)
 \exp\{aT_{\rm cut}\},\qquad
T_{\rm cut}=S_0+\frac7{10}\log R-\pi.
\tag{12}
\]
This bound uses the physical continuation defect directly. No asymptotic sign of a cutoff-generated Legendre coefficient is needed.

## A uniform bound on the exact thermal coefficients

Set
\[
m_j=(\alpha_j+v_j)/2,\qquad h_j=(v_j-\alpha_j)/2,\qquad
E=a(m_j+h_jt).
\]
On the Bernstein ellipse with parameter 6, write \(t=(\zeta+\zeta^{-1})/2\), \(|\zeta|=6\). Then \(|t|\le37/12\), and
\[
X=A_j-B_jt,\qquad
A_j=\frac1{10}-\frac92j^2>0,\qquad
B_j=\frac{249}{2500}-\frac12j^2>0.
\]
For every source row,
\[
|X|\le A_j+\frac{37}{12}B_j
\le\frac1{10}+\frac{37}{12}\frac{249}{2500}
=\chi,\qquad \chi=\frac{4071}{10000}.
\tag{13}
\]
The positive series for each \(P_m,Q_m\), evaluated at the fixed positive \(\chi\), bound their complex modulus. For fixed m,
\[
|P_m(X)|+|Q_m(X)|\le K_m e^{\pi a\sqrt\chi}
\quad(|X|\le\chi).
\]
Together with
\(d_m\asymp a^{-3/2}e^{\pi a}\), this proves
\[
\boxed{\sup_{J,\ |\zeta|=6}|w(a(m_j+h_jt))|
\le M_a:=K a^{3/2}
e^{\pi a(\sqrt\chi-1)}.}
\tag{14}
\]
This is a bound for the actual finite-a window, with its fixed order and exact normalization.

Define its exact row Legendre coefficients by
\[
b_{J,k}=\frac{2k+1}{2}\int_{-1}^1
w(a(m_j+h_jt))P_k(t)\,dt.
\]
For every \(k\ge0\),
\[
\boxed{|b_{J,k}|\le8(k+1)M_a6^{-k}.}
\tag{15}
\]
For completeness, Cauchy's formula on the Joukowski circle gives Chebyshev coefficients bounded by \(2M_a6^{-m}\). Legendre orthogonality removes every Chebyshev polynomial of degree \(m<k\). Since both polynomials have modulus at most one on \([-1,1]\), the remaining coefficient is at most
\((12/5)(2k+1)M_a6^{-k}\), which is smaller than (15). The case k = 0 follows directly from the integral.

These are bounds on exact coefficients. Source energies are outside the parameter-6 ellipse in general. No infinite Legendre expansion of w is evaluated there; only its finite polynomial projections are continued to the source.

The actual source coefficients of the ordinary construction are
\[
\mu_{J,k}=\int P_k(T_J(F))n_J(F)\,d\omega_J(F),
\qquad
|\mu_{J,k}|\le110a^2e^{S_0a}R^k
\quad(0\le k\le L),
\tag{16}
\]
by [spin-shell-cost.md](spin-shell-cost.md), equations (19)–(22). That estimate already keeps the actual source entropy and the spin-dependent extrapolation factor together.

The exact density conversion and Legendre orthogonality give
\[
\langle w,r\rangle=-\sum_J\sum_{k=0}^L b_{J,k}\mu_{J,k}.
\]
As \(R/6>1\), equations (15)–(16) imply the finite bound
\[
\boxed{|\langle w,r\rangle|
\le880a^3(L+1)^2M_a(R/6)^L e^{S_0a}.}
\tag{17}
\]
The spin count and the finite sum only contribute the displayed polynomial factors.

## The scalar rank covariance

On \(I_0\), put \(h=249/10000\), \(z=750/83\), and
\(r_*=z-\sqrt{z^2-1}\). Write
\[
\sqrt E=\sqrt{ah}\sum_{k\ge0}c_kP_k(t),\qquad
\phi(E)=\sqrt{ah}\sum_{k\ge N}c_kP_k(t).
\]
The canonical rank-lift proof gives
\[
|c_k|\le10r_*^k/k,\quad r_*<1/16,\qquad
\mathcal N\ge\frac{a^2h^2r_*^{2N}}{96N^3},
\]
\[
|e_g|\le6600a^2\sqrt{ah}\,N^{-1/2}
(r_*R)^Ne^{S_0a}.
\tag{18}
\]
All these are finite inequalities retaining \(N=L+1\).

The exact covariance identity is
\[
\int_{I_0}w\phi\,dE
=2ah\sqrt{ah}\sum_{k\ge N}\frac{b_{0,k}c_k}{2k+1}.
\]
Its series is absolutely convergent on the shell. Equations (15) and (18) yield
\[
\left|\int_{I_0}w\phi\,dE\right|
\le320ah\sqrt{ah}\,M_a
 \frac{(r_*/6)^N}{N},
\tag{19}
\]
using \((k+1)/(2k+1)\le1\) and \(1/(1-r_*/6)<2\). Multiplying (19) by \(|e_g|/\mathcal N\) cancels every power of \(r_*\) and proves
\[
\boxed{|\langle v,q\rangle|=|\langle w,q\rangle|
\le202752000\,a^2N^{3/2}M_a(R/6)^Ne^{S_0a}.}
\tag{20}
\]
This covariance estimate is stronger than multiplying the pointwise norm of q by the largest scalar window value. It uses precisely the orthogonality built into the rank lift.

Equations (14), (17), and (20) give the common correction upper rate
\[
T=S_0+\pi(\sqrt\chi-1)+\frac7{10}\log(R/6).
\tag{21}
\]

## Noncancellation and actual energy

The gap between the source and this correction rate is strictly positive:
\[
\delta=S-T
=\pi\left(\sqrt{\frac35}-\sqrt{\frac{4071}{10000}}\right)
-\frac7{10}\log(R/6)>\frac{221}{5000}>\frac1{25}.
\tag{22}
\]
An elementary rational proof uses
\[
\sqrt{3/5}>\frac{77}{100},\quad
\sqrt{4071/10000}<\frac{16}{25},\quad
\pi>\frac{157}{50},\quad R<10,\quad
\log(5/3)<\frac{13}{25}.
\]
The last inequality follows because the positive exponential sum through degree four at \(13/25\) exceeds \(5/3\). These comparisons give
\( (157/50)(13/100)-(7/10)(13/25)=221/5000\).

The physical cutoff defect also has a strict gap:
\[
S-T_{\rm cut}
=\pi\sqrt{\frac35}-\frac7{10}\log R
>\frac{8099}{10000}>\frac1{25},
\tag{23}
\]
using \(\sqrt{3/5}>77/100\), \(\pi>157/50\), and the already certified \(\log R<2297/1000\).

Since the actual source moment (4) has a known eventual negative sign, (12), (17), and (20) are exponentially too small to cancel it. The strict room in (22)–(23) absorbs the polynomial factors and the \(o(a)\) remainder in (4). This proves the signed statement (5).

Finally the actual compact thermal energy upper bound is
\[
0<\langle U,P_CU\rangle
\le e^{-8\pi C+O(\log C)}
=e^{-2\pi a+O(\log a)},
\tag{24}
\]
by [inverse-rate.md](inverse-rate.md), equations (30)–(31). It uses the canonical all-spin null identity and the shaped exterior, not just a scalar Hankel tail. Positivity and invertibility give the energy Cauchy–Schwarz inequality
\[
|\langle U,f_a\rangle|^2
\le\langle U,P_CU\rangle\,
\langle f_a,P_C^{-1}f_a\rangle.
\]
Combining (5) and (24) proves
\[
\boxed{\liminf_{a\to\infty}\frac1a\log\sqrt{\mathcal Q_a}
\ge S+\pi
=\frac{4\pi}{\sqrt{10}}+\pi\sqrt{\frac35}
=\Lambda_C>2\pi.}
\tag{25}
\]
For a rational strict margin, \(\sqrt{1/10}>79/250\) and
\(\sqrt{3/5}>1549/2000\) imply
\(\Lambda_C-2\pi>231/2000>1/10\).

This is a lower bound on the actual energy of the prescribed profile. It prevents this profile from attaining either the smaller base-energy target or the \(2\pi\) threshold used in the available sufficient remote-tail estimate. That threshold is not a necessary condition for every relative-field construction. A matching upper rate for \(\mathcal Q_a\) is not proved here; its energy could be larger. The conclusion leaves direct signed-field cancellation, the actual threshold equation, and full spectral feasibility separate.

## Narrow ordinary profile with the scalar rank lift

The same argument treats the earlier narrow-shell ordinary profile with its prescribed scalar rank lift from [row-rank-lift.md](row-rank-lift.md), also used in the scalar rank pilot. It does not treat the different scalar half-power projection.

Keep the actual vacuum source, cutoff \(C=a/4\), fixed window \(v=v_{32,C}\), thermal Hilbert row \(U=\mathbf1_{\Omega_C}v\), and constants S, \(S_0\), and \(\Lambda_C\) of the cited theorem. Use instead

\[
a\ge100,\qquad I=(9a/40,6a/25),\qquad
L=\lfloor a/2\rfloor,\quad N=L+1,\quad
R_E=\frac{53+20\sqrt7}{3},\qquad
f_a^{\rm narrow}=n+r^{\rm narrow}+q^{\rm narrow}.
\tag{N1}
\]

Here r is the actual degree-L ordinary Legendre output on every source spin row, and q is exactly its scalar projection lift. Both source and shell lie below C. The result is

\[
\boxed{
\langle U,f_a^{\rm narrow}\rangle
=\langle U,n\rangle[1+O(e^{-a/4})]
=-\exp\{Sa+o(a)\},
}
\tag{N2}
\]

\[
\boxed{
\liminf_{a\to\infty}\frac1a
\log\sqrt{\langle f_a^{\rm narrow},P_C^{-1}f_a^{\rm narrow}\rangle}
\ge\Lambda_C>2\pi+\frac1{10}.
}
\tag{N3}
\]

These are asymptotic statements about this specific actual-source family. They do not supply a finite-a energy certificate for a pilot point, or exclude a direct signed-field construction.

### Ellipse and ordinary pairing

Write \(E/a=93/400+(3/400)t\) on the shell. The variable in the entire interior continuation w of v is

\[
X=1-4E/a=\frac7{100}-\frac3{100}t.
\]

On the parameter-6 Bernstein ellipse, \(|t|\le37/12\), so

\[
|X|\le\frac7{100}+\frac3{100}\frac{37}{12}
=\frac{13}{80}.
\tag{N4}
\]

The exact entire Bessel series and fixed-order normalizer argument in the parent theorem give, for a finite constant K independent of a,

\[
\sup_{|\zeta|=6}|w(E(t))|
\le M_a^{\rm narrow}:=Ka^{3/2}
\exp\left\{\pi a\left(\sqrt{13/80}-1\right)\right\}.
\tag{N5}
\]

The same Chebyshev-to-Legendre argument bounds its exact coefficients by
\(|b_k|\le8(k+1)M_a^{\rm narrow}6^{-k}\).
The [ordinary cost refinement](row-cost-refinement.md), equation (10), proves

\[
|\mu_{J,k}|\le110a^2e^{S_0a}R_E^k
\quad(0\le k\le L)
\]

for the actual source. The exact Lebesgue density conversion therefore gives

\[
\langle w,r^{\rm narrow}\rangle
=-\sum_J\sum_{k=0}^Lb_k\mu_{J,k},
\qquad
\boxed{
|\langle w,r^{\rm narrow}\rangle|
\le880a^3N^2M_a^{\rm narrow}(R_E/6)^L e^{S_0a}.
}
\tag{N6}
\]

There are at most a source rows, and \(R_E/6>1\), so their count and the finite k sum are covered by the displayed polynomial factor.

### Scalar covariance

On the scalar interval put \(h=3/400\), \(z=31\), and \(r_*=z-\sqrt{z^2-1}\). The actual scalar correction has the form
\(q_0=-e_gE\phi/\mathcal N\), with \(\phi=\sqrt E-\Pi_L\sqrt E\). The preceding narrow rank-lift proof gives

\[
|c_k|\le10r_*^k/k,\qquad r_*<1/60,
\qquad
\mathcal N\ge\frac{25}{384}a^2h^2\frac{r_*^{2N}}{N^3},
\]
\[
|e_g|\le6600a^2\sqrt{ah}\,N^{-1/2}
(r_*R_E)^Ne^{S_0a},
\tag{N7}
\]

where \(\phi(E)=\sqrt{ah}\sum_{k\ge N}c_kP_k(t)\). Exactly as for the enlarged shell, orthogonality gives

\[
\int_Iw\phi\,dE
=2ah\sqrt{ah}\sum_{k\ge N}\frac{b_kc_k}{2k+1},
\qquad
\left|\int_Iw\phi\,dE\right|
\le320ah\sqrt{ah}\,M_a^{\rm narrow}
\frac{(r_*/6)^N}{N}.
\]

The bound uses \((k+1)/(2k+1)\le1\) and \((1-r_*/6)^{-1}<2\). Multiplication by \(|e_g|/\mathcal N\) now gives the narrower interval's coefficient

\[
\boxed{
|\langle w,q^{\rm narrow}\rangle|
\le32440320\,a^2N^{3/2}M_a^{\rm narrow}
(R_E/6)^Ne^{S_0a},
\qquad 32440320=6600\cdot320\cdot\frac{384}{25}.
}
\tag{N8}
\]

Every \(r_*\) factor cancels, and the index \(N=L+1\) is retained. Since all shell energies are below C, \(v=w\) on the complete correction support; there is no physical cutoff defect in this case.

### Strict gap and energy

The correction rate in (N6) and (N8) is at most

\[
T_{\rm narrow}=S_0+\pi\left(\sqrt{13/80}-1\right)
+\frac12\log(R_E/6).
\]

The rational comparisons

\[
\sqrt{3/5}>\frac{7745}{10000},\quad
\sqrt{13/80}<\frac{4032}{10000},\quad
\pi>\frac{157}{50},\quad R_E<36,\quad \log6<\frac95
\]

prove

\[
\boxed{
S-T_{\rm narrow}
>\frac{157}{50}\left(\frac{7745-4032}{10000}\right)-\frac9{10}
=\frac{132941}{500000}>\frac14.
}
\tag{N9}
\]

The square comparisons are direct, and \(R_E<36\) follows from \(\sqrt7<11/4\). The logarithm comparison follows from the positive exponential partial sum through degree six at \(9/5\), which exceeds 6. Thus (N9) is an exact rational certificate, without source integration.

The unchanged actual source pairing is \(-\exp\{Sa+o(a)\}\). The strict gap (N9) absorbs the polynomial correction factors and this source remainder, proving (N2) with its eventual sign. Finally the same exact all-spin thermal row has
\(\langle U,P_CU\rangle\le\exp\{-2\pi a+O(\log a)\}\).
Energy Cauchy–Schwarz proves (N3), with the same rational margin above \(2\pi\) as in the parent theorem.

This result concerns the narrow ordinary-energy profile plus its scalar projection lift. It neither transfers automatically to the different scalar half-power profile nor turns the previously measured direct-field point into a finite-a inverse-energy bound. It identifies a surviving thermal energy cost for this explicit family, while leaving relative signed-field behavior and full spectral feasibility separate.

## Review

The parent theorem's author completed an independent full read of (N1)–(N9), separately checking the ellipse, the actual Hilbert-row and Lebesgue-density normalization, both correction constants, every rank geometric-factor cancellation, the absent cutoff defect, and the strict gap after absorbing the source remainder. The root reviewer independently read the complete appendix and replayed its rational arithmetic. Both passed without corrections. The distinction from the scalar half-power family and from a finite-a pilot energy claim was explicitly checked. No source integral or field value was computed.

## Verification scope

The physical cutoff defect and uniform ellipse coefficient estimate were independently derived and checked. A separate independent derivation checked the scalar covariance normalization, every \(r_*\) cancellation, and the finite constant in (20). The estimates use no parameter scan, source quadrature, or finite-dimensional spectral fit. The signed source asymptotic and compact energy upper bound inherit precisely the canonical completion and vacuum-source premises in the cited inverse theorem. The result applies to the explicit ordinary Legendre output and the explicit scalar projection lift; reserve smallness alone would not imply (5).

Two full-note reviews independently checked equations (1)–(25), including the actual source sign, the finite and augmented projections, both uniform correction bounds, the strict rational gaps, the relative remainder in (5), and the passage to actual inverse energy. Both passed without corrections. Exact rational replay verified the displayed gap and covariance arithmetic; no numerical source or inverse calculation was involved.

The narrow ordinary-profile consequence (N1)–(N9) was independently derived and then fully reviewed by a second reviewer and the root reviewer. Its separate coefficient normalization and strict source gap passed exact rational replay. It is a consequence for the ordinary-plus-rank family, with no transfer to the distinct half-power profile or to a finite pilot energy value.
