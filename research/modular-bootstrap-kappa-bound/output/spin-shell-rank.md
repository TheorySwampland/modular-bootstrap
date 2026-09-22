# Scalar rank lift on the enlarged scalar shell

Date: 2026-09-23. At the scalar interval \((2001a/10000,2499a/10000)\), the ordinary moment interpolant can retain degree \(\lfloor7a/10\rfloor\) and also match the scalar square-root rank moment. The separate lift has relative-cost exponent strictly below \(-391/10000\). It satisfies the same exponential upper bound as the scalar ordinary interpolation cost on this interval. Combining it with the independently reviewed construction on the other spin rows gives the same proved upper rate while imposing all ordinary row moments and the extra g equation.

This note adapts the analytic projection proof in [row-rank-lift.md](row-rank-lift.md) to the stated new shell; it does not reuse that note's numerical constants or its stronger rank-lift exponent. The matched rank vector is \(g_C\), not the inverse response row \(P_C^{-1}g_C\).

## Parameter and statement

Fix
\[
a\ge100,\quad \kappa=\frac1{10},\quad b=\kappa a,\quad
B=\frac a5,\quad C=\frac a4,\quad
\alpha=\frac{2001}{10000},\quad v=\frac{2499}{10000},
\quad I_a=(\alpha a,va).
\tag{1}
\]
The scalar interval lies strictly inside the shaped shell \(\Omega_C\setminus\Omega_B\). Each endpoint lies \(a/10000\) inside its corresponding scalar cutoff. Use the actual continuous vacuum deletion \(n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}\), the scalar measure \(d\omega_0=dE/E\), and the same reserve as [the ordinary row construction](row-polynomial-cost.md):
\[
H_{a,0}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
 e^{4\pi\sqrt{aE}},\qquad \epsilon_0=(2^{20}66^6)^{-1}.
\]
The inherited actual-source estimate is
\[
|n_{a,0}(F)|\le1100aF e^{4\pi\sqrt{aF}}
\qquad(0<F\le b).
\tag{2}
\]
It includes the scalar origin and does not assume that the signed source is nonnegative. The input rank vector is \(g_C(E,J)=\mathbf1_{J=0}\sqrt E\) on \(\Omega_C\).

Put
\[
h=\frac{v-\alpha}{2}=\frac{249}{10000},\qquad
z=\frac{\alpha+v}{v-\alpha}=\frac{750}{83},\qquad
R=\frac{1250+\sqrt{1500499}}{249},
\]
\[
\Delta_s=4\pi(\sqrt\alpha-\sqrt\kappa),\qquad
C_{\rm lift}=\frac{139392000(63/50)^{10}}{\epsilon_0}.
\tag{3}
\]
Let \(L\) be any integer with \(0\le L\le7a/10\), and put \(N=L+1\). Suppose the scalar ordinary moment output is the degree-L Lebesgue Legendre representative on \(I_a\): \(r_0(E)=Ef_L(E)\mathbf1_{I_a}(E)\), with \(f_L\) a polynomial satisfying
\[
\int E^k[n_{a,0}(E)+r_0(E)]\,\frac{dE}{E}=0
\qquad(0\le k\le L).
\tag{4}
\]
The source part of each integral is supported on \((0,b]\). The existence and explicit reproducing-kernel formula are those of the ordinary row construction, with this interval replacing its original interval.

There is an explicit scalar correction q supported on \(I_a\) that preserves (4), sets
\[
\int\sqrt E\,[n_{a,0}+r_0+q_0]\,\frac{dE}{E}=0,
\]
and satisfies
\[
\boxed{\|q/H_a\|_\infty
\le C_{\rm lift}a^{12}N^{3/2}R^N e^{-\Delta_s a}.}
\tag{5}
\]
It is zero on every nonzero spin row, so it preserves all conditions imposed separately there. In particular, at \(L=\lfloor7a/10\rfloor\),
\[
\boxed{\limsup_{a\to\infty}a^{-1}\log\|q/H_a\|_\infty
<-\frac{391}{10000}.}
\tag{6}
\]
A zero norm has logarithm \(-\infty\). These are finite bounds for every stated a, without asserting that the cost is already small at \(a=100\).

## Exact correction and coefficient bound

Let \(\Pi_L\) denote orthogonal projection onto degree-L polynomials in \(L^2(I_a,dE)\), with polynomial continuation outside the interval. Define
\[
\phi_L(E)=\sqrt E-(\Pi_L\sqrt{\cdot})(E),\qquad
\mathcal N_L=\int_{I_a}\phi_L^2\,dE,
\qquad
e_L=\int_0^b\phi_L(F)n_{a,0}(F)\,\frac{dF}{F}.
\]
Then
\[
\boxed{q_0(E)=-\frac{e_L}{\mathcal N_L}
 E\phi_L(E)\mathbf1_{I_a}(E),\qquad q_J=0\ (J\ne0).}
\tag{7}
\]
Because the original density \(f_L\) in (4) is polynomial, orthogonality gives \(\langle g_C,n_a+r\rangle=e_L\). Also
\[
\int p(E)q_0(E)\,\frac{dE}{E}=0\quad(\deg p\le L),
\qquad
\int\sqrt E\,q_0(E)\,\frac{dE}{E}=-e_L.
\tag{8}
\]
These identities use Lebesgue projection and the numerator factor E in (7). The scalar constant equation is an ordinary mass constraint; it is not a global scalar Hilbert pairing.

For the finite norm bounds, write \(E=ah(z+x)\) and
\[
r_*=z-\sqrt{z^2-1},\qquad
9<z<10,\qquad \frac1{20}<r_*<\frac1{16}.
\]
For the Legendre coefficients of \(\sqrt{z+x}\), Rodrigues' formula gives, for \(k\ge1\),
\[
\operatorname{sgn}c_k=(-1)^{k-1},\qquad
A_k=|c_k|
=\frac{2k+1}{4k}b_{k-1}
 \int_{-1}^1\sqrt{z+x}\,\mathfrak h_z(x)^k\,dx,
\]
\[
b_m=4^{-m}\binom{2m}{m},\qquad
\mathfrak h_z(x)=\frac{1-x^2}{2(z+x)},\qquad
r_*-\mathfrak h_z(x)=\frac{(x+r_*)^2}{2(z+x)}.
\tag{9}
\]
The coefficient prefactor lies between \(1/(4\sqrt k)\) and \(3/(4\sqrt k)\), by the elementary binomial recurrence proved in the preceding rank-lift note.

The same Gaussian bound, now with \(z+1<11\), gives
\[
\int_{-1}^1\sqrt{z+x}\,\mathfrak h_z(x)^k\,dx
\le(z+1)\sqrt{\frac{2\pi r_*}{k}}\,r_*^k
<\frac8{\sqrt k}r_*^k.
\]
Here \(\pi<4\), \(r_*<1/16\), and \(11/\sqrt2<8\). For the lower bound restrict to \(|x+r_*|\le1/(4\sqrt k)\). This interval lies inside \([-1,1]\), and
\[
\frac{(x+r_*)^2}{2r_*(z+x)}
<\frac5{64k}<\frac1{2k}.
\]
Bernoulli's inequality gives \((\mathfrak h_z/r_*)^k\ge1/2\). The interval length is \(1/(2\sqrt k)\), and \(\sqrt{z+x}>2\). Consequently
\[
\boxed{\frac18\frac{r_*^k}{k}\le A_k\le10\frac{r_*^k}{k}
\qquad(k\ge1).}
\tag{10}
\]
The upper constant 10 deliberately leaves room beyond the bound just obtained.

## Source and shell bound

For \(0\le F\le b\), set
\[
T(F)=z-\frac F{ah}\in[1250/249,z],\qquad
\rho(F)=T(F)+\sqrt{T(F)^2-1}.
\]
The minimum \(1250/249\) is greater than 5. The Legendre integral therefore gives
\[
0<P_k(T)\le2\rho^k/\sqrt k\qquad(k\ge1).
\]
Indeed \(\sqrt{T^2-1}/\rho=(1-\rho^{-2})/2>1/3\), so the same Gaussian angular estimate applies. Equations (9)–(10) yield
\[
\boxed{|\phi_L(F)|\le60\sqrt{ah}\,N^{-1/2}
[r_*\rho(F)]^N\qquad(0\le F\le b).}
\tag{11}
\]
This includes the endpoint F = 0, where \(r_*\rho(0)=1\). The unscaled continued Legendre tail is bounded there by \(20\sum_{k\ge N}k^{-3/2}\), which is at most \(60N^{-1/2}\). Thus it converges absolutely and uniformly up to zero. Local normal convergence at all positive source energies, together with continuation across the shell endpoint, identifies its sum with the actual square-root remainder; continuity then identifies its value at zero. These arguments are the same analytic continuation steps as in the preceding rank-lift proof, with the new coefficient bounds (10).

Let \(\rho_E(x)=\rho(ax)\). Its logarithmic derivative is
\[
(\log\rho_E)'(x)=-\frac1{\sqrt{(\alpha-x)(v-x)}}.
\]
Since \(N=L+1\le a\) for the stated a and L, and
\[
(\alpha-\kappa)(v-\kappa)
=\frac{1500499}{10^8}>\frac1{81},
\]
the complete source phase obeys
\[
\frac{d}{dx}\left[4\pi\sqrt x+\frac Na\log\rho_E(x)\right]
>18-9=9\qquad(0<x\le\kappa).
\tag{12}
\]
Here \(\sqrt\kappa<1/3\) and \(\pi>3\). Hence
\[
e^{4\pi\sqrt{aF}}\rho(F)^N
\le e^{4\pi\sqrt\kappa\,a}R^N.
\]
Combining this with the actual source factor F in (2), the scalar measure, and (11), gives
\[
\boxed{|e_L|\le6600a^2\sqrt{ah}\,N^{-1/2}
 (r_*R)^N e^{4\pi\sqrt\kappa\,a}.}
\tag{13}
\]
The source integration is finite at zero because F cancels \(dF/F\) before the bound is applied.

On the shell, the upper coefficient bound gives
\[
\|\phi_L\|_\infty\le20\sqrt{ah}\frac{r_*^N}{N}.
\]
Orthogonality and the first coefficient in the tail give
\[
\boxed{\mathcal N_L
=2a^2h^2\sum_{k\ge N}\frac{A_k^2}{2k+1}
\ge\frac{a^2h^2}{96}\frac{r_*^{2N}}{N^3}>0.}
\tag{14}
\]
Inserting (13)–(14) in (7) cancels every geometric factor \(r_*^N\) and proves
\[
\|q_0\|_\infty
\le\frac{10555776000}{83}
 a^2N^{3/2}R^N e^{4\pi\sqrt\kappa\,a}
<139392000\,a^2N^{3/2}R^N e^{4\pi\sqrt\kappa\,a}.
\]
The exact coefficient is \(6600\cdot20\cdot96\cdot(v/h)\), with \(v/h=833/83<11\). Finally,
\[
H_{a,0}(E)\ge\frac{\epsilon_0}{(63a/50)^{10}}
 e^{4\pi\sqrt\alpha\,a}\qquad(E\in I_a),
\]
since \(a+E+1\le(1+v+1/100)a<63a/50\). This proves (5).

## Strict rate and reproducible arithmetic

The inherited Machin comparison gives \(\pi>314159/100000\). The rational square comparisons
\[
\sqrt\alpha>\frac{4473}{10000},\qquad
\sqrt\kappa<\frac{31623}{100000}
\]
then give
\[
\Delta_s>\frac{4117682013}{2500000000}>\frac{1647}{1000}.
\]
Also \(\sqrt{1500499}<1225\), so \(R<825/83\). The positive exponential sum gives
\[
\sum_{j=0}^{12}\frac{(2297/1000)^j}{j!}>\frac{825}{83},
\qquad
\log R<\frac{2297}{1000}.
\]
Therefore
\[
\boxed{\Delta_s-\frac7{10}\log R>
\frac{1647}{1000}-\frac7{10}\frac{2297}{1000}
=\frac{391}{10000}>0.}
\tag{15}
\]
The polynomial factor in (5), and the difference \(N-L=1\), contribute zero logarithmic rate as \(a\to\infty\). This proves (6).

The new rational comparisons can be replayed without source integration:

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
from math import factorial
alpha, v, kappa = F(2001, 10000), F(2499, 10000), F(1, 10)
h = (v-alpha)/2
assert F(9) < (alpha+v)/(v-alpha) < F(10)
assert (alpha+v-2*kappa)/(v-alpha) == F(1250, 249) > 5
assert (alpha-kappa)*(v-kappa) == F(1500499, 10**8) > F(1, 81)
assert F(4473, 10000)**2 < alpha
assert F(31623, 100000)**2 > kappa
delta = 4*F(314159, 100000)*(F(4473, 10000)-F(31623, 100000))
assert delta == F(4117682013, 2500000000) > F(1647, 1000)
assert 1500499 < 1225**2
x = F(2297, 1000)
assert sum((x**j/factorial(j) for j in range(13)), F(0)) > F(825, 83)
assert F(1647, 1000)-F(7, 10)*x == F(391, 10000)
assert 6600*20*96*v/h == F(10555776000, 83) < 139392000
print("PASS: scalar shell, phase, lift coefficient, and strict rate")
PY
```

The quoted pi lower bound has the existing finite Machin proof in [row-cost-refinement.md](row-cost-refinement.md); the remaining new estimates are displayed in (9)–(15). No floating-point approximation or evaluated source moment is used.

## Combination and scope

For comparison, the scalar ordinary Legendre output itself has the same exponential envelope. The joint source phase (12), now with \(k\le L\), gives coefficient bounds \(110a^2R^k e^{4\pi\sqrt\kappa\,a}\). Its density conversion factor is \(v/(v-\alpha)=833/166<6\). Thus
\[
\|r_0/H_{a,0}\|_\infty
\le\frac{660(63/50)^{10}}{\epsilon_0}
 a^{12}(L+1)^2R^L e^{-\Delta_sa}.
\tag{16}
\]
Equations (5) and (16) show that adding the rank lift preserves this scalar row's proved upper rate at \(L=\lfloor7a/10\rfloor\).

For the complete ordinary row family, use the independently reviewed [spin-dependent shell theorem](spin-shell-cost.md), equations (3), (6), and (22). Its source, reserve, scalar interval, and scalar Legendre density are exactly those required here. It uses
\[
\alpha_j=\frac15+\frac54j^2+\frac1{10000},
\qquad
v_j=\frac14+j^2-\frac1{10000},\qquad j=J/a,
\]
and has the finite bound
\[
\|r/H_a\|_\infty
\le C_{\rm spin}a^{12}(L+1)^2R^Le^{-\Delta_sa},
\qquad C_{\rm spin}=\frac{660(127/100)^{10}}{\epsilon_0}.
\]
The scalar-only lift preserves every nonzero row. The triangle inequality and (5) therefore give the combined finite certificate
\[
\boxed{\|(r+q)/H_a\|_\infty
\le a^{12}R^Le^{-\Delta_sa}
\left[C_{\rm spin}(L+1)^2+
C_{\rm lift}R(L+1)^{3/2}\right].}
\tag{17}
\]
For \(L=\lfloor7a/10\rfloor\), this matches every ordinary energy polynomial through L on every source row and also sets the input g overlap to zero, with
\[
\boxed{\limsup_{a\to\infty}a^{-1}
\log\|(r+q)/H_a\|_\infty<-\frac{391}{10000}.}
\tag{18}
\]
The additional scalar equation is independent of the old polynomial rows by (14). Thus for independently variable signed spin rows and \(m_a=\lfloor a/10\rfloor\), the ordinary equation count is \((2m_a+1)(L+1)+1\). Omitting only the scalar constant leaves \((2m_a+1)(L+1)\) Hilbert rows, asymptotic to \(7a^2/50\). A spin-even restriction identifies the positive and negative row equations and has a smaller count.

The corrected scalar row retains every ordinary energy moment through \(\lfloor7a/10\rfloor\), including ordinary mass, and also the input g equation. The numerator is bounded and Hilbert on a compact scalar interval away from zero, with an ordinary finite density and no endpoint atoms. The inverse response is different: (8) does not impose \(\langle P_C^{-1}g_C,n_a+r+q\rangle=0\). No inverse-energy, field, threshold, thermal-angular-union, or complete-spectrum conclusion follows here.

## Finite reserve scale

The combined estimate also gives an explicit scale at which the relative reserve cost is small. For every real \(a\ge5000\), at \(L=\lfloor7a/10\rfloor\),
\[
\boxed{\|(r+q)/H_a\|_\infty<10^{-6}.}
\tag{19}
\]
This conclusion concerns the exact actual-source outputs already defined; it does not require evaluating their individual source moments.

Indeed \(N=L+1\le a\), \(R<10\), and (15), (17) imply
\[
\|(r+q)/H_a\|_\infty
<K\,a^{14}e^{-391a/10000},
\]
\[
K=\frac{660(127/100)^{10}+1393920000(63/50)^{10}}{\epsilon_0}
<2^{90}.
\tag{20}
\]
The envelope \(a^{14}e^{-391a/10000}\) is strictly decreasing for \(a\ge5000\), since its logarithmic derivative is \(14/a-391/10000<0\). At the lower endpoint the exponential argument is \(391/2\). The positive exponential sum and a rational square comparison give
\[
\mathrm e>\sum_{j=0}^{6}\frac1{j!}
=\frac{1957}{720}>\frac{1359}{500},
\qquad
\sqrt{\mathrm e}>\frac{329}{200}.
\]
Finally,
\[
\left(\frac{1359}{500}\right)^{195}\frac{329}{200}
>10^6\,2^{90}\,5000^{14}.
\]
Thus \(e^{391/2}>10^6\,2^{90}\,5000^{14}\), proving (19). All comparisons can be checked with rational arithmetic:

```sh
uv run --no-project python -B - <<'PYCHECK'
from fractions import Fraction as F
from math import factorial
inv_epsilon = 2**20 * 66**6
K = inv_epsilon * (660*F(127, 100)**10 + 1393920000*F(63, 50)**10)
assert K < 2**90
assert F(14, 5000) < F(391, 10000)
assert sum((F(1, factorial(j)) for j in range(7)), F(0)) == F(1957, 720)
assert F(1957, 720) > F(1359, 500)
assert F(329, 200)**2 < F(1359, 500)
assert F(1359, 500)**195*F(329, 200) > 10**6*2**90*5000**14
print("PASS: combined actual reserve below one millionth for all a >= 5000")
PYCHECK
```

The explicit reserve inequality does not bound the direct field, full inverse energy or true threshold. It is a finite-scale consequence of the analytic moment construction, not a complete spectral construction.

## Review

Two full read-only reviews independently rederived the new Rodrigues coefficient bounds, analytic continuation and scalar-origin convergence, the index \(N=L+1\) in the source phase, the reference-measure factors, the residual norm and finite lift coefficient, and the ordinary-moment and input-rank identities. Both passed without mathematical corrections; the combined bounds and equation counts in (17)–(18) also passed independent regression review. The embedded exact arithmetic was replayed successfully. The separate all-row theorem used in (17) had also passed a full independent review and its rational certificate before this combination was added; (17) is the direct sum of its bound and (5). No source moment, numerical inverse, or field estimate was computed.

The explicit finite reserve scale (19)–(20) received a separate independent derivation and full written regression. All rational comparisons and the embedded checker passed, including the monotonicity for every real a above the stated cutoff. This review does not evaluate source moments or supply any inverse-energy conclusion.
