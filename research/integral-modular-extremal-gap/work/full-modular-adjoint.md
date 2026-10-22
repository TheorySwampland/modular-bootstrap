# Full modular angular adjoint

Date: 2026-10-21. Status: an exact positive continuous angular price for every nonreal root in the cusp disk \(|w|\le1/2000\). It gives a necessary inequality for the complete modular primary phase, including the full odd theta product. No new physical bound or numerical optimum is claimed.

Subsequent development: [complete-theta-contact.md](complete-theta-contact.md) constructs the positive complete-background contact measure and proves its obstacle inequality on the whole reference circle. [full-modular-calibration.md](full-modular-calibration.md) proves a unique mass-canceling parameter in a specified \((t,\kappa)\) box and the exact reference-circle primal–dual match. [complete-theta-radius.md](complete-theta-radius.md) supplies the limiting measure's primary inequality on every required radius. The [physical theorem](complete-theta-physical.md) realizes a fixed strict point with complete vacuum and real-phase feasibility, while the [global shape adjoint](global-shape-adjoint.md) extends the price to every nonreal complex shape. The statements below identifying those questions as open describe this note's original scope.

The [entry](../ENTRY.md) was reread in full. This note extends the ideal price of [arc-variation.md](arc-variation.md) by solving a full modular adjoint equation. The proof uses exact rational inequalities and convergent series; it executes no numerical producer and changes no earlier certificate. The interior harmonic interface and its boundary limitation are recorded independently in [radial-balayage-interface.md](radial-balayage-interface.md).

## Theorem

Fix
\[
0<t\le\frac1{20000},\qquad
\frac3{10}\le m\le\frac8{25},\qquad
S=\frac1{2000},\qquad r=\sqrt t.
\tag{1}
\]
Let \(dm_\phi=d\phi/(2\pi)\), \(D_k(\phi)=1-\cos k\phi\), and
\[
L(q,w)=-\log F(q,w)
=\sum_{k,l\ge1}b_{kl}q^kw^l,\qquad b_{kl}=b_{lk}\ge0,
\]
\[
F(q,w)=1-\sum_{k,l\ge1}c_{k+l-1}q^kw^l.
\tag{2}
\]
The logarithm is normalized to vanish at either zero argument. The complete modular coefficients satisfy
\[
c_n\le100\cdot100^{n+1}.
\tag{3}
\]
The same elementary Cauchy estimate used in the accepted construction proves (3). In the present bidisk it also proves that \(F\) is zero-free.

There is an even angular price \(K_{t,m}\), supported on
\[
|\phi|\le\theta_m:=2\arcsin\sqrt m,
\]
with the pointwise bounds
\[
\boxed{\frac{24}{25}K_m(\phi)\le K_{t,m}(\phi)
\le\frac{26}{25}K_m(\phi),}
\tag{4}
\]
where the ideal price is
\[
K_m(\phi)=
\frac{\sqrt m\cos(\phi/2)}
{2\sin^2(\phi/2)\sqrt{m-\sin^2(\phi/2)}}
\quad(0<|\phi|<\theta_m),
\tag{5}
\]
and is zero outside the arc. In particular, \(K_{t,m}>0\) on the arc interior. The measure \(K_{t,m}dm_\phi\) has a quadratic pole at zero, but its pairing with any angular increment vanishing quadratically there is finite.

For a root \(w\), write \(z=w/t\) and define
\[
B_z(\phi)=
\log|e^{i\phi}-z|+\log|e^{i\phi}-\bar z|
-2\log|1-z|,
\]
\[
\mathcal A_w(\phi)=B_z(\phi)
+2\operatorname{Re}\sum_{k,l\ge1}b_{kl}t^kw^lD_k(\phi),
\tag{6}
\]
\[
h_t(w)=\operatorname{Re}\frac{1+w/t}{1-w/t}-1-\kappa
-2\operatorname{Re}\sum_{k,l\ge1}k b_{kl}t^kw^l.
\tag{7}
\]
Here \(h_t=\kappa f_v\) is the exact stationary reward when \(t,\kappa\) come from the vacuum parameter. There is a real constant \(M=M(t,m)\) such that
\[
\boxed{
\int\mathcal A_w(\phi)K_{t,m}(\phi)\,dm_\phi
\ge h_t(w)+\kappa-M
}
\tag{8}
\]
for every admissible nonreal \(w\) with \(0<|w|\le S\). Boundary roots on \(|w|=t\), other than \(w=t\), are included by their integrable boundary limit.

The background pairing uses the complete theta product:
\[
\mathcal B_t(\phi)=
\sum_{\substack{j\ge1\\j\ {\rm odd}}}
\log\frac{1+r^j}{|1+r^je^{ij\phi/2}|},
\qquad |\phi|\le\pi,
\]
\[
c(t,m)=\int\mathcal B_t(\phi)K_{t,m}(\phi)\,dm_\phi.
\tag{9}
\]
The actual angle \(j\phi/2\) occurs in (9); no folded replacement of a higher odd factor is made. The pairing is positive and finite. Consequently, every positive root measure \(\nu\) supported in this cusp disk, with mass \(N\), exact stationary reward
\(\int h_t\,d\nu=\kappa b\), and nonpositive complete primary angular phase at \(q=t\), satisfies
\[
\boxed{
\kappa b+[\kappa-M(t,m)-48c(t,m)]N
\le2c(t,m).
}
\tag{10}
\]
All pairings are assumed finite, as they are for a fixed finite collection of nonreal shapes. Equation (10) also holds for continuous measures obtained by the regularized limits described below.

This is a necessary inequality. This note does not solve the mass-coefficient equation \(\kappa-M-48c=0\), construct a matching feasible full-primary measure, or prove optimality of the complete multiplier class.

## Exact pricing equation

Let \(K_0=(1-\cos\phi)^{-1}\), understood only through pairings with functions vanishing quadratically at zero. The ideal construction supplies an analytic function
\[
F_m(z)=M_m-\left[
\frac{\sqrt{(1-z)^2+4mz}}{\sqrt m(1-z)}
-\frac{1+z}{1-z}\right],
\qquad M_m=\frac1{\sqrt m}-1,
\tag{11}
\]
with \(F_m(0)=0\). Its boundary value \(f_m=\operatorname{Re}F_m\) obeys
\[
K_m=K_0+\Lambda f_m,\qquad \Lambda=|D_\phi|.
\]
The ideal slack is
\[
g_m=M_m-f_m=
\begin{cases}
0,&u\le m,\\[1mm]
\dfrac{\sqrt{u-m}}{\sqrt m\sqrt u},&u>m,
\end{cases}
\qquad u=\sin^2(\phi/2).
\tag{12}
\]
In particular \(g_m\ge0\), its mean is \(M_m\), and the real Taylor coefficients of \(F_m\) satisfy
\[
|(F_m)_k|\le2M_m<\frac53.
\tag{13}
\]

Seek \(F=F_m+\delta F\), with \(F(0)=0\), and
\[
K=K_0+\Lambda\operatorname{Re}F,\qquad
J_k=\int D_kK\,dm_\phi.
\]
Fourier pairing gives
\[
J_k=k-\frac k2F_k.
\tag{14}
\]
For \(|z|<1\),
\[
\int B_zK\,dm_\phi
=\operatorname{Re}\frac{1+z}{1-z}-1-\operatorname{Re}F(z).
\tag{15}
\]
Thus the full modular slack is governed by the analytic function
\[
\widetilde F(z)=
F(z)-2\sum_{k,l\ge1}b_{kl}t^{k+l}(J_k+k)z^l
=(I+\mathcal S)F(z)-g(z),
\]
\[
(\mathcal SF)_l=\sum_{k\ge1}k b_{kl}t^{k+l}F_k,
\qquad
g_l=4\sum_{k\ge1}k b_{kl}t^{k+l}.
\tag{16}
\]
In fact,
\[
\int\mathcal A_wK\,dm_\phi-h_t(w)-\kappa
=-\operatorname{Re}\widetilde F(w/t).
\tag{17}
\]
The required mixed boundary problem is
\[
\operatorname{Re}\widetilde F=M
\quad\hbox{on }|\phi|\le\theta_m,\qquad
K=0\quad\hbox{outside the arc}.
\tag{18}
\]
The operator in (16) is the full modular adjoint. In particular, it includes the exact stationary root-map correction as well as the angular root-map correction.

## Response operator

The following explicit response solves the linear mixed problem with an analytic forcing. Work in the norm
\[
\|e\|_1=\sum_{j\ge0}|e_j|.
\]
For a line field \(V(u)=\sum_{j\ge1}v_ju^j\), define
\[
(\mathcal E_mV)(u)=
\sum_{j\ge1}2jv_j
\sum_{\ell=0}^{j-1}\frac{\binom{2\ell}{\ell}}{4^\ell}
m^\ell u^{j-1-\ell}.
\tag{19}
\]
If \(h(\phi)=\sum_{l\ge1}h_l\cos l\phi\), put
\[
e=\mathcal E_m(-h/2)
=\frac12\sum_{l\ge1}h_l\mathcal E_mD_l.
\tag{20}
\]
Let
\[
\eta_e(x)=\frac{\sqrt{m-x^2}}{\pi}e(x^2),\qquad
n(e)=\int_0^{\sqrt m}\eta_e(x)\,dx.
\]
Subtract its mass times the normalized arcsine conductor charge:
\[
d\tau_e(x)=
\left[
\eta_e(x)-\frac{2n(e)}{\pi\sqrt{m-x^2}}
\right]dx,\qquad |x|<\sqrt m.
\tag{21}
\]
This signed charge has total mass zero. Its circular density relative to \(dm_\phi\) is
\[
\delta K_e(\phi)=
\frac{\sqrt{1-u}}{\sqrt{m-u}}
[(m-u)e(u)-2n(e)]
\quad(0\le u<m),
\tag{22}
\]
and zero outside. Define the analytic \(\delta F_e\), vanishing at zero, by
\[
\Lambda\operatorname{Re}\delta F_e=\delta K_e.
\]
Equivalently, if
\[
M_k(e)=\int_0^{\sqrt m}\cos(2k\arcsin x)\eta_e(x)\,dx
\]
and \(A_k\) is the \(k\)-th cosine moment of the normalized full arcsine charge, then
\[
(\delta F_e)_k=\frac4k[M_k(e)-n(e)A_k].
\tag{23}
\]
The useful bounds are
\[
|n(e)|,\ |M_k(e)|\le\frac m4\|e\|_1,\qquad
k|(\delta F_e)_k|\le2m\|e\|_1.
\tag{24}
\]

To verify the response, the circular logarithmic potential of \(\tau_e\) equals
\(-\operatorname{Re}\delta F_e/2\). On the contact arc the soft-edge potential has field \(-h/2\), and the arcsine potential is constant. Therefore
\[
\operatorname{Re}\delta F_e=h+\delta M
\quad\hbox{on the arc}
\tag{25}
\]
for a real constant \(\delta M\). This proves both parts of the mixed boundary response, including its additive constant.

## Contraction

Set \(F=F_m+\delta F_e\) in (16), and require (20) with
\[
h=g-\mathcal S(F_m+\delta F_e).
\]
The resulting equation is
\[
e=e_0-\mathcal T^*e,
\]
\[
e_0=\frac12\sum_{k,l\ge1}
k b_{kl}t^{k+l}[4-(F_m)_k]\,\mathcal E_mD_l,
\]
\[
\mathcal T^*e=\frac12\sum_{k,l\ge1}
k b_{kl}t^{k+l}(\delta F_e)_k\,\mathcal E_mD_l.
\tag{26}
\]
This is an exact convergent equation, not a Fourier truncation.

For \(U=1\), put \(\zeta=3+\sqrt8\), so \(29/5<\zeta<6\). The Chebyshev estimate gives
\[
\|\mathcal E_mD_l\|_1
\le\frac{4l^2\zeta^{l-1}}{1-m}.
\tag{27}
\]
Use the coefficientwise Cauchy majorant
\[
A_{\rm c}(q,w)=
\frac{100(100q)(100w)}
{(1-100q)(1-100w)}
\quad\hbox{for }1-F(q,w).
\tag{28}
\]
At \(q\le1/20000\), \(w\le6/20000\), every Euler derivative
\[
(q\partial_q)^i(w\partial_w)^jA_{\rm c},
\qquad 0\le i\le1,\quad0\le j\le2,
\]
is less than \(1/50\). This follows directly from
\[
A_{ij}=100M_i(1/200)M_j(3/100),
\]
\[
M_0(x)=\frac{x}{1-x},\quad
M_1(x)=\frac{x}{(1-x)^2},\quad
M_2(x)=\frac{x(1+x)}{(1-x)^3}.
\]
Consequently the complete logarithm derivatives obey
\[
L_{02}<\frac1{49}+\frac1{49^2},\qquad
L_{12}<\frac1{49}+\frac3{49^2}+\frac2{49^3}.
\tag{29}
\]
The second formula is the positive derivative identity
\[
L_{12}=
\frac{A_{12}}{1-A}
+\frac{A_{02}A_{10}+2A_{11}A_{01}}{(1-A)^2}
+\frac{2A_{10}A_{01}^2}{(1-A)^3}.
\]

Equations (13), (24), and (27) now give the entirely rational bounds
\[
\|\mathcal T^*\|
\le\frac{4m}{(1-m)\zeta}L_{02}
<\frac{8000}{1183693}<\frac1{140},
\]
\[
\|e_0\|_1
\le\frac{2(4+2M_m)}{(1-m)\zeta}L_{12}
<\frac{637500}{10235463}<\frac1{16}.
\tag{30}
\]
Hence (26) has a unique solution and
\[
\boxed{\|e\|_1<\frac{35}{556}<\frac1{15}.}
\tag{31}
\]
The series have analytic continuation beyond \(u=1\); the norm at one is used only for the stated uniform bounds.

## Positive price and global cap

On the arc, (22) divided by (5) gives
\[
\left|\frac{\delta K_e}{K_m}\right|
\le3m^{3/2}\|e\|_1
<\frac{32}{875}<\frac1{25}.
\tag{32}
\]
This proves (4), including positivity all the way to either endpoint in the weighted sense. Near zero \(\delta K_e\) is bounded, so the leading quadratic pole is exactly the ideal one.

A contact equation alone would not establish the cap outside the arc. Here it follows from a direct derivative bound. Put
\[
\widetilde g=M-\operatorname{Re}\widetilde F
=g_m+\delta g,\qquad M=M_m+\delta M.
\]
The response gives \(\delta g=0\) on the arc. For \(x=\sin(\phi/2)>\sqrt m\), the Cauchy transform of (21) yields
\[
\frac{d}{dx}\delta g(x)=
-2\sqrt{x^2-m}\,e(x^2)
-\frac{4n(e)}{\sqrt{x^2-m}}.
\tag{33}
\]
Meanwhile
\[
\frac{d}{dx}g_m(x)=
\frac{\sqrt m}{x^2\sqrt{x^2-m}}.
\]
Thus
\[
\frac{|\delta g'(x)|}{g_m'(x)}
\le\frac{2-m}{\sqrt m}\|e\|_1
<\frac{17}{75}<\frac14,
\qquad \sqrt m<x\le1.
\tag{34}
\]
Integrating from the endpoint proves
\[
\boxed{\widetilde g(\phi)\ge\frac34g_m(\phi)\ge0.}
\tag{35}
\]
The apparent pole of \(F_m\) at \(z=1\) cancels. The response \(\delta F_e\) and the modular correction in (16) are continuous there. Therefore \(\widetilde F\) has continuous boundary values, including \(z=1\), and the harmonic maximum principle gives
\[
\operatorname{Re}\widetilde F(z)\le M\qquad(|z|\le1).
\tag{36}
\]
Equations (17) and (36) prove (8) for all interior roots. The slack is strictly positive at a strictly interior point because the nonzero boundary slack has positive harmonic measure. This does not assert a uniform gap as a root approaches the contact arc.

## Exterior root

The exterior inversion identity from [exterior-balayage.md](exterior-balayage.md) supplies the remaining disk. For \(t<|w|=s\le S\), put
\[
\rho=t/s,\qquad \zeta=t/\bar w,\qquad
w^\#=t^2/\bar w=t\zeta.
\]
Then \(B_{w/t}=B_\zeta\), while the Poisson part of the reward changes sign. Substituting (16) gives the exact slack
\[
\begin{aligned}
&\int\mathcal A_wK\,dm_\phi-h_t(w)-\kappa+M\\
&=2P_\zeta+M-\operatorname{Re}\widetilde F(\zeta)\\
&\quad+2\operatorname{Re}
\sum_{k,l\ge1}b_{kl}t^k
(w^l-(w^\#)^l)(J_k+k),
\end{aligned}
\tag{37}
\]
where \(P_\zeta=\operatorname{Re}(1+\zeta)/(1-\zeta)>0\).

The price bound (4) and \(D_k\le k^2D_1\) imply
\[
0\le J_k\le\frac{26}{25}k^2\sqrt m,\qquad
J_k+k\le\frac{51}{25}k^2.
\tag{38}
\]
Here \(\int D_1K_m\,dm_\phi=\sqrt m\). Also
\[
|w^l-(w^\#)^l|
=s^l(1-\rho^{2l})
\le l(1-\rho^2)S^l,
\]
\[
2P_\zeta\ge\frac{1-\rho^2}{2}.
\tag{39}
\]
It therefore suffices that
\[
\frac{51}{25}L_{21}(t,S)<\frac14.
\tag{40}
\]
At \(100t\le1/200\), \(100S=1/20\), the Cauchy majorant (28) satisfies \(A_{ij}<1/35\) for \(0\le i\le2\), \(0\le j\le1\). Its largest required derivative is
\[
100M_2(1/200)M_1(1/20)<\frac1{35}.
\]
The same positive logarithmic derivative formula consequently gives
\[
\frac{51}{25}L_{21}(t,S)
<
\frac{51}{25}\left[
\frac1{34}+\frac3{34^2}+\frac2{34^3}\right]
<\frac14.
\tag{41}
\]
Together with (36), this proves (8) for every exterior root in the stated cusp disk. The correction in (37) has been bounded as a full infinite modular series; no ideal inversion symmetry of the modular root map is assumed.

## Complete background pairing

At the single primary radius \(q=t\), the [exact phase identity](theta-background-field.md) for an arbitrary root measure is
\[
\mathcal E_\nu(\phi)
=-(2+48N)\mathcal B_t(\phi)
+\int\mathcal A_w(\phi)\,d\nu(w).
\tag{42}
\]
The discriminant terms have already canceled in this exact identity. If \(\mathcal E_\nu\le0\), multiply by the positive price \(K\,dm_\phi\). Equations (8)–(9) give
\[
\kappa b+(\kappa-M)N
\le(2+48N)c,
\]
which is (10). Every summand of \(\mathcal B_t\) is nonnegative, and the full sum vanishes quadratically at zero. Endpoint singularities of \(K\) are integrable. Thus the complete pairing is well-defined.

One could replace \(\mathcal B_t\) by a larger background to weaken the necessary inequality, but that is not done here. In particular, the first factor \(D_{\sqrt t}\) is strictly smaller than the full background and cannot simply replace it in this necessary bound.

## Boundary and one-sided reward

For a nonreal boundary root \(w=te^{i\theta}\), the logarithmic singularity at \(\phi=\pm\theta\) is integrable against \(K\), including an arc endpoint. The difference between pricing and reward is the continuous function \(M-\operatorname{Re}\widetilde F\). The singular Poisson pole at \(w=t\) cancels from this difference before the boundary limit is taken. The real point \(w=t\) itself is not an admissible shape.

An uncut continuous arc reaching \(\theta=0\) needs a different order of limits. If its positive-half density is \(g(\theta)\), continuous at zero, then
\[
\lim_{\rho\uparrow1}
\int_0^{\theta_m}P_\rho(\theta)g(\theta)\,d\theta
=\pi g(0).
\tag{43}
\]
For the full symmetric density the corresponding value is \(2\pi g(0)\). The analytic root-map correction converges ordinarily. One must therefore integrate the \(\rho<1\) stationary reward before taking its boundary limit. Substitution of the pointwise boundary value \(P_1(\theta)=0\) away from zero would lose (43).

The dual inequality is first applied to admissible roots at \(\rho<1\), or to a positive central cut, and only then passed to the limit. It does not use a Fubini interchange of the two singular boundary variables. A continuous equilibrium potential that is twice differentiable near the central contact point gives an integrable bound for its divided angular increment, so its pairing with \(K\) has the expected limit.

## Primal relation and remaining gap

There is an exact conditional matching identity, useful for subsequent work. Suppose a positive symmetric boundary measure on \(|w|=t\) solves the complete contact equation
\[
\int\mathcal A_w(\phi)\,d\nu_0(w)=\mathcal B_t(\phi)
\quad(|\phi|\le\theta_m),
\tag{44}
\]
has a suitable central smooth potential, and has positive-half mass \(n\). Let \(R\) denote its integrated one-sided stationary reward, with (43) included. Since the price is supported on the contact arc, regularizing radially from inside in (17) gives
\[
\boxed{R=c+(M-\kappa)n.}
\tag{45}
\]
This is the full modular counterpart of the ideal primal–dual identity. It uses the full background in (44) and the complete root-map adjoint; the first-factor equilibrium of Batch 24 is not asserted to satisfy (44) exactly.

If one additionally establishes
\[
\kappa-M(t,m)-48c(t,m)=0,
\tag{46}
\]
then (45) becomes \(R=c(1-48n)\). Under the further feasibility hypotheses needed for a matching primal construction, its limiting primary threshold would agree with the mass-free dual threshold \(\kappa b\le2c\).

Neither (46) nor those full feasibility hypotheses are proved or numerically solved in this batch. Equation (10) is the established unconditional necessary inequality for the specified cusp-root class. It covers arbitrary mixtures of root radii in that disk and has a positive continuous price, but this alone does not establish that radial variation cannot improve the current physical bound. Roots outside \(|w|\le1/2000\), the existence and full-radius feasibility of a matching complete-background equilibrium, vacuum and real-phase feasibility at its threshold, and optimality in a larger physical class remain separate questions. The established bound \(0.11631552\) is unchanged.
