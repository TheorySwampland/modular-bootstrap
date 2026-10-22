# Full modular equilibrium

The successor [complete theta physical theorem](complete-theta-physical.md) retains every odd background factor and improves the bound below to $\gamma_{\mathbb R}<.11631457$. The earlier fixed instance and its certificate remain valid.

Date: 2026-10-21. Status: one fixed directed instance passes the full modular exclusion interface. Retaining the accepted HMR positive-kernel premise,
\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le \mu(89718/100000)<0.11631552.}
\tag{1}
\]
The [new producer](full-modular-equilibrium-scalar.py) was executed once, and its [record](full-modular-equilibrium-scalar.json) has status `PASS`. It encloses
\[
\mu(89718/100000)
=0.1163155189867460675549909393091149623415\ldots.
\]
This construction solves the full modular equilibrium equation, including every root-map harmonic. Its background is the exact theta factor. The cancellation of the discriminant term in the complete leading phase is essential: compensating that term separately would introduce a proof loss. The exact background identity, its Poisson inequality, and the direct primary-phase interface are proved in [theta-background-field.md](theta-background-field.md).

The parameters were fixed before execution:
\[
v=\frac{89718}{100000},\qquad
m=\frac{7789}{25000},\qquad
\rho=\frac{999999}{1000000},\qquad
\varepsilon=10^{-20}.
\tag{2}
\]
There was no parameter scan, angular grid, shape quadrature, or execution of an older certificate. The previously accepted construction is unchanged.

## Field

Use the scalar definition from [half-angle.md](half-angle.md):
\[
y=\frac{K(1-v)}{K(v)},\quad t=e^{-2\pi/y},\quad p=\rho t,\quad
a=\sqrt p,\quad A=\frac{a}{(1+a)^2},
\]
\[
\kappa=\frac{4(2v-1)K(1-v)^2}{\pi^2},\qquad
b=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2},\qquad
\mu(v)=\frac{1+y^2}{12}.
\tag{3}
\]
On the folded interval \(-\pi\le\phi\le\pi\), periodically continued when used as a circular field, put
\[
C(\phi)=1-\cos(\phi/2),\qquad
D_a(\phi)=\log\frac{1+a}{|1+ae^{i\phi/2}|}
=-\frac12\log[1-2A C(\phi)].
\tag{4}
\]
The line coordinate is \(x=\sin(\phi/2)\), with \(u=x^2\).

The full root-map factor and its positive logarithm are
\[
F(q,w)=1-\sum_{k,l\ge1}c_{k+l-1}q^kw^l,\qquad
L(q,w)=-\log F(q,w)=\sum_{k,l\ge1}b_{kl}q^kw^l,
\quad b_{kl}\ge0.
\tag{5}
\]
Here \(j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n\), with \(c_n>0\). A unit-strength even circular measure has line density
\[
\eta_f(x)=\frac1\pi\sqrt{m-x^2}\,f(x^2),
\qquad |x|\le\sqrt m.
\tag{6}
\]
Its positive-half mass and cosine moment are
\[
n(f)=\int_0^{\sqrt m}\eta_f(x)\,dx,\qquad
M_l(f)=\int_0^{\sqrt m}T_l(1-2x^2)\eta_f(x)\,dx.
\tag{7}
\]
Set
\[
a_k(f)=2\sum_{l\ge1}b_{kl}p^lM_l(f).
\tag{8}
\]
The physical positive-half shape measure will be \(Q\eta_f\), pushed through \(j(pe^{i\theta})\), and then cut at \(\theta=\varepsilon\). Before cutting, its mass is \(N_0=Qn(f)\).

The exact self-consistent external field is
\[
V_f(\phi)=Q\left[D_a(\phi)-
\sum_{k\ge1}a_k(f)p^k(1-\cos k\phi)\right].
\tag{9}
\]
No first-harmonic approximation is made in (9).

## Equation

For a line field \(F_0(u)=\sum_{j\ge1}d_ju^j\), its soft-edge equilibrium density factor is
\[
(\mathcal E_m F_0)(u)=
\sum_{j\ge1}2j d_j
\sum_{\ell=0}^{j-1}\frac{\binom{2\ell}{\ell}}{4^\ell}
m^\ell u^{j-1-\ell}.
\tag{10}
\]
This is the same linear equilibrium formula used for the half-angle density. The endpoint \(m\) is fixed; the mass is an output. Define
\[
f_D=\mathcal E_m D_a,\qquad
\mathcal T f=\sum_{k\ge1}a_k(f)p^k
\mathcal E_m[1-T_k(1-2u)].
\tag{11}
\]
The required density solves
\[
\boxed{(I+\mathcal T)f=f_D.}
\tag{12}
\]
The Banach space has norm \(\|f\|_U=\sum_{j\ge0}|f_j|U^j\), with \(U=1/2>m\). The elementary moment bound is
\[
|M_l(f)|\le\frac m4\|f\|_U.
\tag{13}
\]
Write \(\zeta=1+2U+\sqrt{(1+2U)^2-1}=2+\sqrt3\). The alternating coefficients of the Chebyshev polynomial give
\[
\|\mathcal E_m[1-T_k(1-2u)]\|_U
\le \frac{4k^2\zeta^{k-1}}{1-m/U}.
\tag{14}
\]
Indeed, the norm of its derivative before applying \(\mathcal E_m\) is \(2kU_{k-1}(1+2U)\le2k^2\zeta^{k-1}\), and (10) supplies the remaining factor \(2/(1-m/U)\).

Define the complete positive derivative sums
\[
\ell_d(S,P)=\sum_{k,l\ge1}k^d b_{kl}S^kP^l.
\tag{15}
\]
Then
\[
\|\mathcal T\|
\le \frac{m}{(1-m/U)\zeta}\,2\ell_2(\zeta p,p)
\le\alpha<0.000975652<\frac1{850}.
\tag{16}
\]
The producer uses \(p<1/20000\), \(\zeta<4\), and \(\zeta>11/3\), so its right side is an exact rational majorant evaluated at \(S_*=1/5000\), \(P_*=1/20000\). Thus (12) has a unique analytic solution, with convergent Neumann series.

## Positive density

The half-angle reference is
\[
f_C(u)=\mathcal E_m[1-\sqrt{1-u}]
=\frac2\pi\Pi(u\mid m)\ge1.
\tag{17}
\]
For \(m\le8/25\), \(A<1/140\), and \(U=1/2\), positivity of the background Taylor coefficients gives
\[
\|f_D/A\|_U
\le\frac{250}{63}\frac{700}{697}<4,\qquad
\|f_D/A-f_C\|_U
\le\frac{250}{63}\frac3{697}.
\tag{18}
\]
For example, these follow directly from \(C(U)<3/10\), \(C'(U)<5/7\), \(1-m/U\ge9/25\), and
\[
\frac{d}{du}\frac{D_a(u)}A
=\frac{C'(u)}{1-2AC(u)}.
\]
Together with (16),
\[
\left\|\frac fA-f_C\right\|_U
\le e_*:=\frac{250}{63}\frac3{697}
+\frac{4\alpha}{1-\alpha}
<0.020986422<\frac1{40}.
\tag{19}
\]
Consequently \(f/A\ge1-e_*>0\).

The central cut needs a decreasing circular density, and a uniform value bound alone would not prove this. The analytic norm also implies
\[
|e(u)|\le e_*,\qquad |e'(u)|\le\frac{e_*}{U-m},
\quad e=f/A-f_C,\quad 0\le u\le m.
\tag{20}
\]
Let \(R_m(u)=\sqrt{(1-u)(m-u)}\). Using \(\Pi'(u\mid m)\le\Pi(u\mid m)/(1-u)\), the derivative of \(R_m f_C\), after multiplication by \(2(1-u)(m-u)/R_m\), is at most \(-(1-m)f_C\). The error in this same expression is at most
\[
e_*\left[1+m+\frac{2m}{U-m}\right].
\]
The producer proves
\[
1-m-e_*\left[1+m+\frac{2m}{U-m}\right]>0.59151864.
\tag{21}
\]
Thus the positive circular density
\[
\frac{d\sigma_f}{d\theta}
=\frac{\sqrt{(1-u)(m-u)}}{2\pi}f(u)
\tag{22}
\]
decreases away from zero. Its normalized positive-half maximum satisfies
\[
\omega'(0)\le
\frac{\sqrt m[2K(m)/\pi+e_*]}
{2\pi[(K(m)-E(m))/\pi-me_*/4]}
<1.131362<\frac65.
\tag{23}
\]
Removing \(0\le\theta<\varepsilon\) therefore removes probability at most
\[
\bar\delta=\frac65\varepsilon.
\tag{24}
\]

## Global equilibrium

Positive density on its support does not by itself establish the outside-arc equilibrium inequality. Here the full external field is strictly convex in the line coordinate throughout \((-1,1)\). For \(D_k(x)=1-\cos(2k\arcsin x)\),
\[
(1-x^2)^{3/2}|D_k''(x)|\le6k^2,
\qquad
(D_a)''(x)\ge A(1-x^2)^{-3/2}.
\tag{25}
\]
The first inequality follows by differentiating twice; the two terms are bounded by \(4k^2\sqrt{1-x^2}\) and \(2k|x|\). The second follows from the increasing convex composition in (4).

Since \(|M_l(f)|\le n(f)\), a sufficient strict-convexity condition for (9) is
\[
6\sum_{k\ge1}k^2|a_k(f)|p^k
\le12n(f)\ell_2(p,p)<A.
\tag{26}
\]
The certified ratio of the left majorant to \(A\) is less than \(0.000666462\). Let \(U_f\) denote the circular logarithmic potential of the physical measure \(Q\sigma_f\). The line equilibrium formula and strict convexity imply that its deficit
\[
\mathcal D=U_f(0)+V_f-U_f
\]
vanishes on the support, is even, and increases outside it. The Poisson comparison for this deficit is therefore valid. This proves the global equilibrium property required by the angular and vacuum arguments.

## Primary phase

The exact cancellation proved in [theta-background-field.md](theta-background-field.md) expresses the complete leading primary phase as
\[
-(2+48N)\mathcal B_r(\phi)
+(\hbox{cusp increment})+(\hbox{root-map increment}),
\]
\[
\mathcal B_r(\phi)=\sum_{\substack{j\ge1\\j\ {\rm odd}}}
\log\frac{1+r^j}{|1+r^je^{ij\phi/2}|},
\qquad q=r^2,\qquad 0<r\le R:=1/128.
\tag{27}
\]
The displayed product uses the actual angle \(j\phi/2\); the periodically continued folded field \(D_a\) is used only for the first-factor comparison. In particular, the \(2N\log(D(q)/q)\) produced by the polynomial multiplier cancels the same term from the base factor. The feedback operator (11) consequently contains only the root-map logarithm.

For \(q\le p\), put \(s=q/p\). The background Green inequality and the equilibrium deficit give
\[
P_sU_f(\phi)-P_sU_f(0)
\le QD_r(\phi)
-Q\sum_{k\ge1}a_k(f)p^ks^k(1-\cos k\phi).
\tag{28}
\]
The second term cancels the complete root-map increment
\[
Q\sum_{k\ge1}a_k(f)q^k(1-\cos k\phi)
\]
coefficient by coefficient. The combined cusp and root-map contribution is at most \(QD_r\).

For \(r\ge\sqrt p\), write \(z=p/r\le r\). The background Green inequality instead gives \(QD_z\); the uncancelled feedback is bounded using
\[
D_r(\phi)-D_z(\phi)
\ge (r-z)C(\phi)\frac{1-R}{(1+R)^3},
\]
\[
r^{2k}-z^{2k}\le2kR^{2k-1}(r-z),
\qquad 1-\cos(k\phi)\le4k^2C(\phi).
\tag{29}
\]
Thus \(QD_r\) still bounds the combined contribution if
\[
\frac{8(1+R)^3}{R(1-R)}
\sum_{k\ge1}k^3|a_k(f)|R^{2k}
\le
\frac{16n(f)(1+R)^3}{R(1-R)}\ell_3(R^2,p)\le1.
\tag{30}
\]
The certified upper value is less than \(0.000806504\). This covers the entire outer radial interval, without sampling it.

Before the central cut, \(\mathcal B_r\ge D_r\) now gives the strict primary condition \(Q(1-48n)<2\). The cut has a controlled cost. Its removed cusp increment is nonnegative because the removed density is even and decreasing; deleting it can only improve the primary upper bound. Put
\[
H_{\rm odd}=
\frac{(1+R)^2}{(1-R)^2}
\sum_{\substack{j\ge1\\j\ {\rm odd}}}j^2R^{j-1},
\quad
C_{\rm root}=8\frac{(1+R)^2}{R}\bar\ell_2(R^2,P_*).
\tag{31}
\]
Then \(\mathcal B_r/D_r\le H_{\rm odd}\). Deleting mass \(N_{\rm cut}\) costs at most \(N_{\rm cut}C_{\rm root}D_r\) in the root-map term and \(48N_{\rm cut}H_{\rm odd}D_r\) in the background mass term. The sum in (31) is evaluated exactly as
\[
\sum_{j\ {\rm odd}}j^2R^{j-1}
=\frac{S_2(R)-4S_2(R^2)}R,\qquad
S_2(x)=\frac{x(1+x)}{(1-x)^3}.
\]
With rigorous mass endpoints \(n_-\le n\le n_+\) and strength upper bound \(\bar Q\), the final sufficient condition is
\[
\boxed{\mathcal P:=
\bar Q[1-48n_-+\bar\delta n_+(48H_{\rm odd}+C_{\rm root})]<2.}
\tag{32}
\]
It is a bound for the complete direct primary phase, not a renamed bound for one isolated polynomial factor. The record gives \(\mathcal P<1.998684986171\).

## Enclosure

For clarity, the finite calculation encloses an infinite-dimensional solution. It does not define that solution by a finite truncation. Every omitted \(j\)-coefficient is bounded by
\[
c_n\le100\cdot100^{n+1},
\tag{33}
\]
using the elementary Cauchy estimate \(|qj(q)|<100\) on \(|q|=1/100\). The producer generates the first seven exact \(c_n\) by integer power-series division of \(E_4^3\) by \(D/q\). It generates every \(b_{kl}\) with \(k+l\le8\) by the exact expansion of \(-\log(1-(1-F))\).

For \(0<P<S<1/100\), define
\[
B_d(S,P)=\sum_{n\ge1}c_nPS
\sum_{k=0}^{n-1}(k+1)^dS^kP^{n-1-k}.
\tag{34}
\]
After the seven known terms, an exact rational upper tail is
\[
\frac{10000P}{1-P/S}
\left[\sum_{n\ge1}n^d(100S)^n-
\sum_{n=1}^7n^d(100S)^n\right].
\tag{35}
\]
The infinite moments for \(d=0,1,2,3\) are rational functions. Positive logarithmic differentiation gives
\[
\bar\ell_1=\frac{\bar B_1}{1-\bar B_0},\quad
\bar\ell_2=\frac{\bar B_2}{1-\bar B_0}
+\frac{\bar B_1^2}{(1-\bar B_0)^2},
\]
\[
\bar\ell_3=\frac{\bar B_3}{1-\bar B_0}
+\frac{3\bar B_1\bar B_2}{(1-\bar B_0)^2}
+\frac{2\bar B_1^3}{(1-\bar B_0)^3}.
\tag{36}
\]
These bound the complete sums (15).

Let \(\mathcal T_0\) retain \(k+l\le8\), and let \(f_{D,80}\) come from the first 80 background coefficients. At \(V=3/4\), positivity gives the background remainder
\[
\|f_D-f_{D,80}\|_U
\le E_D:=
\frac{2(81)}{U(1-m/U)}
\left(\frac UV\right)^{81}D_a(V).
\tag{37}
\]
The factor \(j(U/V)^j\) decreases for \(j\ge81\), which proves this tail bound directly from (10).

The operator remainder is bounded by
\[
\|\mathcal T-\mathcal T_0\|\le\beta:=
\frac{m}{(1-m/U)(11/3)}\,2
\left[
\bar\ell_2(S_*,P_*)-
\sum_{k+l\le8}k^2b_{kl}S_*^kP_*^l
\right].
\tag{38}
\]
The subtraction is valid because every omitted logarithm coefficient is nonnegative. The computed polynomial is
\[
f_{\rm app}=\sum_{j=0}^{8}(-\mathcal T_0)^j f_{D,80}.
\]
The exact resolvent estimate is
\[
\boxed{
\|f-f_{\rm app}\|_U
\le E_f:=
\frac{E_D+4A\alpha^9+4A\beta/(1-\alpha)}{1-\alpha}
<2.141071\times10^{-13}.
}
\tag{39}
\]
This follows either from its residual in (12) or directly from the resolvent identity. In particular, the finite operator omits no uncontrolled harmonic.

The positive-half polynomial moment is
\[
\beta_j=\int_0^{\sqrt m}\frac{\sqrt{m-x^2}}{\pi}x^{2j}\,dx
=\frac{m^{j+1}}{4^{j+1}}\frac{\binom{2j}{j}}{j+1}.
\tag{40}
\]
Thus \(n_{\rm app}=\sum_j(f_{\rm app})_j\beta_j\), with error at most \(mE_f/4\). The mass enclosure is
\[
0.00059827254033031966<n<
0.00059827254036367327.
\tag{41}
\]

## Stationary strength

The full stationary identity remains
\[
\kappa f_v(j(pe^{i\theta}))
=P_\rho(\theta)-\operatorname{Re}H_t(\rho e^{i\theta})-\kappa.
\tag{42}
\]
Instead of replacing \(H_t-1\) by a pointwise \(22t\) bound in the stationary integral, factorization (5) gives its exact average:
\[
H_t(w/t)-1=-2t\,\partial_t\log F(t,w)
=2\sum_{k,l\ge1}k b_{kl}t^kw^l,
\]
\[
\mathcal H(f)=2\sum_{k,l\ge1}k b_{kl}t^kp^lM_l(f).
\tag{43}
\]
The derivative holds \(w\) fixed. The same positive tail and density error enclose this complete average; the error is below \(5.875\times10^{-17}\), and
\[
\mathcal H(f)<4.221273540\times10^{-7}.
\tag{44}
\]

The Poisson integral \(J(f)=\int P_\rho\,d\sigma_f^+\) is evaluated exactly for each polynomial term. Put
\[
d=\frac{1-\rho}{2\sqrt\rho},\quad c_\rho=\frac{1-\rho^2}{4\rho},\quad
I_0=\frac{\sqrt{d^2+m}-d}{2d},\quad
I_j=\beta_{j-1}-d^2I_{j-1}.
\]
Then
\[
J(f_{\rm app})=c_\rho\sum_j(f_{\rm app})_jI_j,\qquad
|J(f)-J(f_{\rm app})|\le\frac{\sqrt m}{2}E_f.
\tag{45}
\]
The last estimate follows from positivity of the Poisson kernel and its full half-circle integral; it is uniform as \(\rho\uparrow1\). It avoids an error amplified by \(1/(1-\rho)\).

Let \(J_-\) and \(\mathcal H_+\) be the resulting rigorous endpoints, and \(P_{\max}=(1+\rho)/(1-\rho)\). The full pointwise bound \(|H_t-1|\le\bar H<1+\kappa\) is still checked for the cut. Hence the removed stationary reward is at most \(P_{\max}\bar\delta n_+\), and
\[
D_{\rm exact}\ge D_*:=
J_--(1+\kappa)n_+-\mathcal H_+
-P_{\max}\bar\delta n_+
>0.0009468742376049257.
\tag{46}
\]
Choose the exact physical strength \(Q=\kappa b/D_{\rm exact}\). This imposes exact vacuum stationarity and gives
\[
Q\le\bar Q=\frac{\kappa b}{D_*}<2.057778376413,\qquad
N\le N_0\le\bar N:=\bar Q n_+<0.001231112296762.
\tag{47}
\]
The normalization \(Q\) multiplies \(D_a\), so it differs from the strength multiplying \(C\) in the preceding construction.

## Vacuum

The deficit comparison applies to the full field (9). For \(s=\rho e^{-L}\le\rho\), it gives
\[
P_sU_f(\psi)-P_\rho U_f(0)
\le P_sV_f(\psi)-P_\rho V_f(0).
\tag{48}
\]
The periodic background has the distributional bound
\[
(D_a)_{\phi\phi}\le\frac{A}{4(1-2A)^2}.
\]
Its boundary derivative jump at \(\pm\pi\) is negative, which is favorable. Also
\[
-s\partial_sP_sD_a(0)\le\frac{A}{\pi(1-2A)}.
\tag{49}
\]
To see the radial inequality, use the positive derivative of the symmetric Poisson interval probability with respect to \(s\), together with \(D_a'(\phi)\le A C'(\phi)/(1-2A)\), and the established half-angle radial estimate. Therefore
\[
P_sD_a(\psi)-P_\rho D_a(0)
\le A\left[\frac{L}{\pi(1-2A)}
+\frac{\psi^2}{8(1-2A)^2}\right].
\tag{50}
\]
The signed root feedback in (9), without a sign assumption on its cosine moments, contributes at most
\[
2N_0\ell_1(p,p)L+N_0\ell_2(p,p)\psi^2.
\tag{51}
\]
This follows from \(1-e^{-kL}\le kL\) and \(1-\cos(k\psi)\le k^2\psi^2/2\).

The complete [vacuum majorant](half-angle-vacuum.md) now applies using (50)–(51), plus its exterior radial term, discriminant term, retained root-map term, and central-cut term. With \(y_0=629/1000\), \(y_1=16/25\), \(\pi_+=22/7\), and vacuum nome upper bound \(1/400\), the new field contributions inside its final factor \(5/2\) are
\[
\bar Q A\left[
\frac{2}{y_0^3(1-2A)}
+\frac{\pi_+^2}{2y_0^4(1-2A)^2}
\right]
\]
and
\[
\bar N\left[
\frac{4\pi_+}{y_0^3}\bar\ell_1(R^2,P_*)
+\frac{4\pi_+^2}{y_0^4}\bar\ell_2(R^2,P_*)
\right].
\tag{52}
\]
The producer retains every other term. It proves
\[
G_{\rm vacuum}<1.654770888026<2.
\tag{53}
\]
The proof first holds at the exact vacuum root. The fixed cut gives compact support with strictly positive width; the strict angular margin therefore extends to a sufficiently narrow closed vacuum interval preserving \(p<t_y\). The coarse height bounds only provide constants and are not an assertion about that inequality throughout the whole coarse interval.

## Real phase

The same positive arc, fixed central cut, and density bound (23) permit the real-phase estimate from [half-angle-compensation.md](half-angle-compensation.md). The complete root-map majorant proves
\[
J>8930.95,\qquad |\mathcal A|<22503.14<22800,\qquad
B>2.17384\times10^{-16}.
\tag{54}
\]
The normalized chord integral is greater than \(-2\). In particular, if \(\beta_T\) is the complete diagonal root-map majorant and
\[
\mathcal B=-2\log p+2\log(1-\beta_T)-2\log v
+4\log(1-v)-16\log2-\log32,
\]
then \(\mathcal B<0\) and
\[
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
\ge-\frac14\log v+\bar N(\mathcal B-4)
>0.01793502681835
\quad(0\le z\le v).
\tag{55}
\]
The record also proves
\[
\mu(v)-\left(\frac18+3\bar N\right)
\left(1-\frac{4vK(1-v)^2}{\pi^2}\right)
>0.1094751467951,
\tag{56}
\]
\[
G_0(v)=\frac{v(1-v)}{4[v(1-v)+2]}
<0.011022600<\frac1{85}.
\tag{57}
\]
These are the scalar negative-primary and mixing conditions of the [replacement theorem](real-phase-relaxation.md). No whole-real-interval \(P\)-positivity assumption is reintroduced.

## Finite transfer

The exact field, its density, its central cut, and the strength in (46) are fixed before any atomic approximation. Equations (32), (53), (55), (56), and (57) have strict margins. The support lies in a compact positive-width shape rectangle. The measure approximation interface from [upper-measure.md](upper-measure.md), applied to the complete direct primary phase as in [theta-background-field.md](theta-background-field.md), therefore gives finite positive rational atomic measures preserving a fixed fraction of both angular margins and all scalar and real-phase inequalities.

The approximation need not preserve the Fredholm equation, the exact root circle, or individual harmonic cancellation. It preserves the resulting strict full-phase inequalities. At a complex zero the logarithmic kernel has value \(-\infty\); joint upper semicontinuity is the relevant approximation property. A small independent relative strength box remains available after choosing a finite measure. The simple vacuum root persists nearby.

The reflected primary nome is \(\sqrt t<1/128\), as verified directly in the record. All low-primary and endpoint-layer contours remain in the proved small-nome interval. The full primary half-line is then covered exactly as in the [finite physical transfer of the preceding construction](half-angle-compensation.md#primary-half-line): use the complete pair of HMR channels, positive integer ceiling powers, three nearby strength scales, the positive cycle gain, and the one-sided endpoint estimate. The high-primary range uses the exact complementary real-channel formula, whose two nonnegative coefficients sum to two; it does not require an angular bound above \(1/128\).

The complete vacuum retains \(F_0-2F_1+F_2\). Its positive saddle, full angular margin, negative-vacuum gap, and nonnegative first real contribution give positivity. The accepted fixed-charge swapping theorem applies to the resulting fixed finite family. All choices precede the large real-charge limit. Letting the final target excess tend to zero proves (1), conditionally on the same retained HMR positive-kernel premise as the existing upper-bound construction. Integrality is not needed for this upper bound.

## Directed result

| Interface | Directed bound |
| --- | --- |
| Reflected coefficient | \(<0.116315518986747<0.11631552\) |
| Complete direct primary budget | \(<1.998684986171\) |
| Complete vacuum raw angular cost | \(<1.654770888026\) |
| Entire negative-vacuum gap | \(>0.01793502681835\) |
| Scalar negative-primary margin | \(>0.1094751467951\) |
| HMR mixing parameter | \(<0.011022600<1/85\) |
| Banach contraction | \(<0.000975652\) |
| Infinite density enclosure error | \(<2.141071\times10^{-13}\) |

The self-contained producer uses 256-bit Arb arithmetic and exact rational infinite-series majorants. Its sole execution took approximately \(0.0474\) seconds. Its source SHA-256 is `3463bebd2ea70dceff2a3835b5eee880f3a2fdf1a59e5712ce4a91380f4e6905`. The calculation certifies one feasible full modular equilibrium; it makes no optimality claim for the physical multiplier class and does not determine the sharp spectral constant.
