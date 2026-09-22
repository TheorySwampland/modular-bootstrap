# Reserve weighted polynomial moment matching

Date: 2026-09-23. A weighted polynomial evaluation inequality improves ordinary energy matching to degree \(\lfloor21a/25\rfloor=\lfloor0.84a\rfloor\) on every actual source spin row. The relative reserve cost has upper rate strictly below \(-13/1000\). The resulting bounded densities are specified by an attained finite-dimensional dual problem; their moment integrals and optimizing polynomial coefficients have not been numerically evaluated.

The proof begins with one scalar interval and then gives a uniform extension to the existing shaped row shells. It uses a disk maximum principle, a local weighted derivative estimate, and exact finite-dimensional duality. It does not require asymptotics for orthogonal polynomials with varying weight.

## Polynomial inequality

Let p be a real polynomial of degree at most L, let \(\lambda\ge0\), and put
\[
M_\lambda(p)=\max_{-1\le t\le1}e^{\lambda t}|p(t)|,
\qquad D_{L,\lambda}=(1+\lambda)(1+6L^2).
\]
For a real exterior point \(t_F<-1\), define
\[
\rho_F=-t_F+\sqrt{t_F^2-1}>1.
\]
Then
\[
\boxed{|p(t_F)|\le M_\lambda(p)\rho_F^L e^{\lambda/\rho_F},
\qquad
M_\lambda(p)\le4D_{L,\lambda}
\int_{-1}^1e^{\lambda t}|p(t)|\,dt.}
\tag{1}
\]

For the first inequality, the function
\[
F(\zeta)=\zeta^L
p\left(\frac{\zeta+\zeta^{-1}}2\right)e^{\lambda\zeta}
\]
is holomorphic on the disk, including zero: the prefactor removes all negative Laurent powers. On the unit circle its modulus is at most \(M_\lambda(p)\). At \(\zeta=-\rho_F^{-1}\), the maximum principle gives the first bound in (1), with the displayed positive exterior exponential.

For the second bound, fix any t in the interval and choose a subinterval of length \(\delta=(1+\lambda)^{-1}\le1\) containing t. Markov's polynomial inequality rescaled to that interval gives
\[
|p'(t)|\le2L^2\delta^{-1}\sup_{\rm subinterval}|p|.
\]
The weight varies there by a factor at most \(e^{\lambda\delta}\le e<3\). Hence, for \(q(t)=e^{\lambda t}p(t)\),
\[
|q'(t)|\le[\lambda+6L^2(1+\lambda)]M_\lambda(p)
\le D_{L,\lambda}M_\lambda(p).
\]
At a maximum of \(|q|\), one side has available length at least one. On a segment of length \(1/(2D_{L,\lambda})\) in that direction, \(|q|\ge M_\lambda(p)/2\). Integration proves (1). This argument includes both endpoints and L = 0.

## Scalar reserve and source

First take
\[
\kappa=\frac1{10},\quad \alpha=\frac{2001}{10000},
\quad v=\frac{2499}{10000},\quad
m=\frac{\alpha+v}{2}=\frac9{40},\quad
h=\frac{v-\alpha}{2}=\frac{249}{10000},
\quad a\ge100.
\]
The scalar shell is \(I_a=(\alpha a,va)\), and \(E=a(m+ht)\). The actual continuous vacuum deletion and reserve are
\[
n_a=-\mathbf1_{0<E\le\kappa a}q_a^{\rm vac},\qquad
|n_{a,0}(F)|\le1100aF e^{4\pi\sqrt{aF}},
\]
\[
H_{a,0}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
e^{4\pi\sqrt{aE}},\qquad
\epsilon_0=(2^{20}66^6)^{-1},\qquad d\omega_0=dE/E.
\tag{2}
\]
These are the same actual source and reserve as [spin-shell-cost.md](spin-shell-cost.md). The source estimate includes the scalar origin and retains its numerator factor F.

Define the chord parameters and the exterior factor at the source edge by
\[
A_s=2\pi(\sqrt\alpha+\sqrt v),\qquad
s_s=2\pi(\sqrt v-\sqrt\alpha),\qquad
R_0=\frac{1250+\sqrt{1500499}}{249}.
\tag{3}
\]
Concavity of the reserve action implies
\[
H_{a,0}(E)\ge\frac{\epsilon_0}{(63a/50)^{10}}
e^{a(A_s+s_st)}\qquad(E\in I_a).
\tag{4}
\]
For a polynomial p in physical energy, apply (1) to \(p(a(m+ht))\) with \(\lambda=as_s\). Since \(dE/E\ge(h/v)dt\), this gives
\[
M_{as_s}(p)\le
4D_{L,as_s}\frac vh\frac{(63a/50)^{10}}{\epsilon_0}
e^{-A_sa}\int_{I_a}H_{a,0}|p|\,d\omega_0.
\tag{5}
\]
Here \(M_{as_s}(p)\) means the norm in the t coordinate.

For scaled source energy \(0\le x\le\kappa\), let
\[
\rho(x)=\frac{\alpha+v-2x+
2\sqrt{(\alpha-x)(v-x)}}{v-\alpha},
\qquad \rho(\kappa)=R_0.
\]
Combining the first part of (1) with the actual source retains the complete phase
\[
4\pi\sqrt x+\frac La\log\rho(x)+\frac{s_s}{\rho(x)}.
\tag{6}
\]
Its derivative on \(x>0\) is
\[
\frac{2\pi}{\sqrt x}
-\frac{L/a-s_s/\rho(x)}{\sqrt{(\alpha-x)(v-x)}}.
\]
For \(L\le a\), it is greater than \(18-25/3=29/3\), because \(\sqrt\kappa<1/3\), \(\pi>3\), and
\((\alpha-\kappa)(v-\kappa)=1500499/10^8>(3/25)^2\).
Thus (6) is maximized at the source edge. The scalar reference factor cancels the source numerator F before integration, giving
\[
\left|\int_0^{\kappa a}p(F)n_{a,0}(F)\,\frac{dF}{F}\right|
\le110a^2M_{as_s}(p)R_0^L
e^{a(4\pi\sqrt\kappa+s_s/R_0)}.
\tag{7}
\]
Define
\[
\Delta_s^{\rm wt}=A_s-4\pi\sqrt\kappa-\frac{s_s}{R_0},
\qquad
C_s=\frac{4840(63/50)^{10}}{\epsilon_0}.
\]
Since \(v/h=833/83<11\), (5)–(7) imply the explicit scalar functional bound
\[
\boxed{\left|\int p\,n_{a,0}\,d\omega_0\right|
\le C_sa^{12}D_{L,as_s}R_0^Le^{-\Delta_s^{\rm wt}a}
\int_{I_a}H_{a,0}|p|\,d\omega_0
\quad(\deg p\le L\le a).}
\tag{8}
\]
The gain over the unweighted exponent is exact:
\[
\Delta_s^{\rm wt}
=\underbrace{4\pi(\sqrt\alpha-\sqrt\kappa)}_{\Delta_0}
+s_s(1-R_0^{-1})>\Delta_0.
\tag{9}
\]
Thus reserve weighting changes the exponential gap, while the conversion from a weighted maximum to a weighted integral costs only the displayed polynomial factor.

## Uniform physical row bound

Use the same shaped row shells as the canonical ordinary construction:
\[
j=J/a,\quad |j|\le\kappa,\qquad
\alpha_j=\alpha+\frac54j^2,\quad
v_j=v+j^2,\quad
I_{a,J}=(\alpha_ja,v_ja),
\]
\[
m_j=(\alpha_j+v_j)/2,\quad
h_j=(v_j-\alpha_j)/2,\quad
E=a(m_j+h_jt).
\tag{10}
\]
All endpoints lie strictly between the shaped cutoffs \(\Omega_{a/5}\) and \(\Omega_{a/4}\), with positive distance from the spin openings. The source and ordinary reference measure satisfy
\[
|n_{a,J}(F)|\le1100aF
e^{2\pi aS(F/a,j)},\qquad
S(x,j)=\sqrt{x+j}+\sqrt{x-j},
\]
\[
d\omega_J=\frac{dE}{\sqrt{E^2-J^2}}\quad(J\ne0),
\qquad d\omega_0=dE/E.
\tag{11}
\]
The refined actual-source estimate (11), including the scalar remainder below energy one, was proved in the canonical shell note. It is not a denominator-one source replacement.

For a common lower reserve chord set
\[
c=\frac{1249}{5000}=0.2498,\qquad
A_*=2\pi(\sqrt\alpha+\sqrt c),\qquad
s_*=2\pi(\sqrt c-\sqrt\alpha)>0.
\tag{12}
\]
The lower endpoint obeys \(\alpha_j\ge\alpha+j^2/(4\alpha)\). At the upper endpoint,
\[
v_j-\left(c+\frac{j^2}{4c}\right)
=\frac1{10000}-\frac{j^2}{1249}
\ge\frac{1149}{12490000}>0.
\]
The identity \(S(d+j^2/(4d),j)=2\sqrt d\) for \(|j|\le2d\) therefore gives endpoint actions at least \(4\pi\sqrt\alpha\) and \(4\pi\sqrt c\), respectively. Concavity of S in its energy coordinate and \(a+E+1<(127/100)a\) yield
\[
\boxed{H_{a,J}(E)\ge
\frac{\epsilon_0}{(127a/100)^{10}}
e^{a(A_*+s_*t)}\qquad(E\in I_{a,J}).}
\tag{13}
\]
Since \(d\omega_J\ge dE/E\ge(h_j/v_j)dt\) and \(v_j/h_j<12\), (1) gives the uniform analogue of (5) with \(v/h\) replaced by 12.

The row extrapolation factor is
\[
\rho_j(x)=\frac{\alpha_j+v_j-2x+
2\sqrt{(\alpha_j-x)(v_j-x)}}{v_j-\alpha_j},
\qquad R_j=\rho_j(\kappa).
\]
For \(L/a\le1\), the source-energy phase
\[
2\pi S(x,j)+(L/a)\log\rho_j(x)+s_*/\rho_j(x)
\]
has derivative greater than \(29/3\) on the open physical source interval. This follows from the same product bound as above and
\(2\pi\partial_xS(x,j)\ge2\pi/\sqrt x\).

Keep the spin dependence coupled at \(x=\kappa\). With \(y=j^2\), the canonical shell proof gives
\[
\frac d{dy}\bigl[2\pi S(\kappa,\sqrt y)\bigr]<-45,
\qquad 0<\frac d{dy}\log R_j<20.
\]
Thus the full endpoint phase has derivative
\[
\frac d{dy}\bigl[2\pi S(\kappa,\sqrt y)\bigr]
+(L/a-s_*/R_j)\frac d{dy}\log R_j<-25.
\tag{14}
\]
Continuity covers the source edge \(y=\kappa^2\); that edge row has zero continuous source mass. The two monotonicity arguments prove
\[
e^{2\pi aS(x,j)}\rho_j(x)^L e^{as_*/\rho_j(x)}
\le e^{a(4\pi\sqrt\kappa+s_*/R_0)}R_0^L.
\tag{15}
\]
Since \(\int_{|J|}^{\kappa a}F\,d\omega_J=\sqrt{\kappa^2a^2-J^2}\le\kappa a\), the exact source-functional bound becomes
\[
\boxed{\left|\int p\,n_{a,J}\,d\omega_J\right|
\le\mathcal B_{a,L}\int_{I_{a,J}}H_{a,J}|p|\,d\omega_J,}
\]
\[
\boxed{\mathcal B_{a,L}
=\frac{5280(127/100)^{10}}{\epsilon_0}
a^{12}(1+as_*)(1+6L^2)R_0^L e^{-\Delta_*^{\rm wt}a},}
\]
\[
\Delta_*^{\rm wt}=A_*-4\pi\sqrt\kappa-s_*/R_0
=\Delta_0+s_*(1-R_0^{-1}),\qquad 0\le L\le a.
\tag{16}
\]
The finite constant is \(110\cdot4\cdot12=5280\), with the scalar numerator factor included. No number-of-spin-rows factor enters this per-row norm bound.

## Attained profile and exact matching

For each source row, let
\[
\Lambda_J(p)=-\int p(E)n_{a,J}(E)\,d\omega_J(E),\qquad
\mathcal N_J(p)=\int_{I_{a,J}}H_{a,J}(E)|p(E)|\,d\omega_J(E),
\]
\[
B_J=\max_{\substack{\deg p\le L\\\mathcal N_J(p)=1}}\Lambda_J(p)
\le\mathcal B_{a,L}.
\tag{17}
\]
The weighted integral is a norm on this finite-dimensional polynomial space. Its unit sphere is compact, so the maximum is attained. If the source functional vanishes, set \(r_{a,J}=0\). Otherwise choose any maximizing real polynomial \(p_J^*\), orient it so that \(B_J>0\), and set
\[
\boxed{r_{a,J}(E)=B_JH_{a,J}(E)
\operatorname{sgn}(p_J^*(E))\mathbf1_{I_{a,J}}(E).}
\tag{18}
\]
Set all rows \(|J|>\kappa a\) to zero. Formula (18) is an exact variational specification of the density; the optimizing coefficients have not been enumerated numerically.

To verify (18), the zero set of the nonzero polynomial \(p_J^*\) has measure zero. Thus \(\mathcal N_J\) is differentiable there, with
\[
D\mathcal N_J(p_J^*)[p]
=\int_{I_{a,J}}H_{a,J}\operatorname{sgn}(p_J^*)p\,d\omega_J.
\]
The inequality \(\Lambda_J(p_J^*+tp)\le B_J\mathcal N_J(p_J^*+tp)\), applied for both signs of t and differentiated at zero, gives \(\Lambda_J(p)=B_JD\mathcal N_J(p_J^*)[p]\). Consequently
\[
\boxed{\int p(E)[n_{a,J}(E)+r_{a,J}(E)]\,d\omega_J(E)=0
\qquad(\deg p\le L),}
\tag{19}
\]
and \(\|r_a/H_a\|_\infty=\max_J B_J\le\mathcal B_{a,L}\). Conversely any matching numerator has relative norm at least \(B_J\), by testing the defining functional against polynomials. Hence (18) attains the reserve-weighted minimum on each fixed row and shell.

Each row profile has at most L sign changes and is bounded on its shell. At fixed a there are finitely many rows, all supported away from their physical openings. The full numerator is Hilbert, its ordinary density is finite, and it has no endpoint atoms. It vanishes outside the open row shells; its closed support may meet their endpoints. The scalar constant equation is an ordinary mass equality, whereas the remaining scalar powers and all nonzero-row polynomial tests are Hilbert rows on the finite shaped band.

## Certified degree and comparison

Take \(L=\lfloor21a/25\rfloor\). All factors outside the exponential in (16) are polynomial in a. The exact strict margin is
\[
\boxed{\Delta_*^{\rm wt}-\frac{21}{25}\log R_0
>\frac{13}{1000}.}
\tag{20}
\]
For a rational verification, the existing Machin comparison gives \(\pi>314159/100000\), and the square comparisons give
\[
\sqrt\alpha>\frac{4473}{10000},\quad
\sqrt c>\frac{4997}{10000},\quad
\sqrt\kappa<\frac{31623}{100000}.
\]
Also \(s_*<1/3\), since \(\sqrt c<1/2\), \(\pi<22/7\), and
\((44/7)(1/2-4473/10000)<1/3\). The exterior coordinate comparison with \((r+r^{-1})/2\) proves \(R_0>99/10\). Thus
\[
\Delta_*^{\rm wt}>
2\frac{314159}{100000}
\left(\frac{4473}{10000}+\frac{4997}{10000}
-2\frac{31623}{100000}\right)-\frac{10}{297}.
\]
Using the already certified bound \(\log R_0<2297/1000\), the margin is greater than
\[
\frac{9772342121}{742500000000}>\frac{13}{1000}.
\tag{21}
\]
Consequently the attained actual-source profiles satisfy
\[
\boxed{\limsup_{a\to\infty}\frac1a\log\|r_a/H_a\|_\infty
\le\frac{21}{25}\log R_0-\Delta_*^{\rm wt}
<-\frac{13}{1000}.}
\tag{22}
\]
The sharper scalar gap in (9) is larger because it uses \(v=0.2499\) rather than the common \(c=0.2498\). The comparison with the unweighted certificate is explicit: its exponent \(\Delta_0-\theta\log R_0\) is improved by \(s_*(1-R_0^{-1})>0\), without doubling the scalar degree.

The finite rational comparisons can be replayed without source integration:

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
from math import factorial
alpha, v, c, kappa = F(2001,10000), F(2499,10000), F(1249,5000), F(1,10)
pi_lower = F(314159,100000)
atan_lower = sum((F((-1)**j,(2*j+1)*5**(2*j+1)) for j in range(8)),F())
assert 16*atan_lower-F(4,239) > pi_lower
assert F(4473,10000)**2 < alpha
assert F(4997,10000)**2 < c
assert F(31623,100000)**2 > kappa
assert F(1,10000)-kappa**2/1249 == F(1149,12490000) > 0
assert (alpha-kappa)*(v-kappa) == F(1500499,10**8) > F(3,25)**2
assert F(44,7)*(F(1,2)-F(4473,10000)) < F(1,3)
w, rlo, rup = F(1250,249), F(99,10), F(825,83)
assert (rlo+1/rlo)/2 < w < (rup+1/rup)/2
assert sum((F(2297,1000)**j/factorial(j) for j in range(13)),F()) > rup
margin = 2*pi_lower*(F(4473,10000)+F(4997,10000)-2*F(31623,100000))-F(10,297)-F(21,25)*F(2297,1000)
assert margin == F(9772342121,742500000000) > F(13,1000)
assert 110*4*12 == 5280
assert 2*kappa*F(21,25) == F(21,125)
print('PASS: weighted ordinary degree .84, physical chord, and strict negative cost margin')
PY
```

There are \((2\lfloor a/10\rfloor+1)(L+1)=21a^2/125+O(a)\) independent ordinary row equations in the space with independently signed spin rows. Omitting the scalar constant gives one fewer Hilbert test. This is a larger ordinary family than the prior degree-0.7 construction.

The new scalar density is the saturated weighted-dual profile (18), not a polynomial Lebesgue density. Accordingly the old scalar rank-lift identity does not apply without a new argument. This note does not claim to preserve g, the thermal row, an angular union, or the inverse response, and it does not import the surviving-moment asymptotic proved for the old Legendre profile. Actual thermal and angular pairings of this changed profile, its inverse energy and spatial field, and complete spectral feasibility remain separate tasks.

The separate `weighted-rank-cost.md` companion extends the scalar test space to ordinary polynomials together with \(\sqrt E\). Its augmented argument is independent of the old Legendre rank lift. The ordinary-only theorem and finite bounds established here remain valid without invoking that extension.

## Review

An independent derivation checked the disk outer-function estimate, the weighted maximum-to-integral inequality, the physical measure conversion and dual attainment, and both coupled source phases. A separate reviewer then read the complete note and its canonical shell dependency and replayed the embedded exact arithmetic. That full review also checked the common reserve chord, the finite constant 5280, and the differentiability argument producing the saturated primal profile. Both reviews passed without mathematical corrections. The parent subsequently audited the entire proof and authorized canonical promotion.

The finite arithmetic replay passed. No actual source moment, maximizing polynomial coefficient, numerical density, quadrature or inverse field was evaluated. The bound and attained variational specification are the mathematical result; no numerically enumerated spectrum is asserted.
