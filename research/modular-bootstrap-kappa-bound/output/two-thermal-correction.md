# A weighted correction of two thermal windows

Date: 2026-09-23. One common tilted Rodrigues weight supplies an affordable simultaneous correction of two thermal equations, while preserving every ordinary row moment through degree \(\lfloor18a/25\rfloor\) and the scalar square-root equation. The actual residuals are those of the attained weighted profile in [the joint weighted theorem](weighted-thermal-dual.md); neither residual is assumed to have the source's exponential rate or sign.

Two applications are proved. The adjacent zero-value windows \(v_{32,C},v_{33,C}\) can both be set to zero. Alternatively the individual value-one windows \(w_{32,C},w_{33,C}\) can both be set to a prescribed fixed common value \(-s\). The latter is equivalent to imposing \(v_{32,C}=w_{32,C}-w_{33,C}=0\) and the missing common moment \(\langle w_{32,C},F\rangle=-s\). The combined relative reserve-cost rate remains strictly below \(-1/20\).

The exact response matrix is asymptotically rank one at its leading scale. Its determinant has a signed nonzero term of relative size \(a^{-1}\), so its inverse costs only a polynomial factor. The proof uses exact radial moments and covariance under one positive weight, rather than subtraction of independent asymptotic remainders.

## Actual profile and two target choices

Use
\[
\kappa=\frac1{10},\quad C=\frac a4,\quad
\alpha=\frac{2001}{10000},\quad v_+=\frac{2499}{10000},\quad
\Delta=v_+-\alpha=\frac{249}{5000},\quad m=\frac9{40},
\]
\[
\theta=\frac{18}{25},\qquad
a\ge100,\qquad L=\lfloor\theta a\rfloor,\quad N=L+1.
\tag{1}
\]
Let \(n_a\) be the actual continuous all-spin vacuum deletion, and let \(r_a\) be any attained weighted ordinary-plus-square-root profile used in the joint weighted theorem, equations (1)–(3). Thus \(f_a=n_a+r_a\) annihilates all ordinary degree-\(L\) polynomials on every source row and the scalar square-root row, with the inherited finite reserve bound \(\mathcal B^+_{a,L}\). All physical source and shell measures are unchanged.

Write the individual window and its adjacent difference as
\[
w_{\nu,C}(E)=\frac{f_{\nu,C}(E)-(Hf_{\nu,C})(E)}{d_\nu},
\qquad
d_\nu=I_\nu(\pi a)-I_{\nu+1}(\pi a)>0,
\qquad
v_{\nu,C}=w_{\nu,C}-w_{\nu+1,C}.
\tag{2}
\]
Here \(f_{\nu,C}\) is the compact Bessel seed of the inverse theorem. The two choices are
\[
\begin{array}{c|c|c}
\text{choice}&(\phi_0,\phi_1)&(\zeta_0,\zeta_1)\\ \hline
\mathrm V&(v_{32,C},v_{33,C})&(0,0)\\
\mathrm W&(w_{32,C},w_{33,C})&(-s,-s).
\end{array}
\tag{3}
\]
The real number s may be fixed or depend on a subexponentially:
\(\limsup a^{-1}\log(1+|s|)=0\).
Define the exact signed defects
\[
\mathfrak d_i=\sum_J\int_{\Omega_C}
\phi_i(E)f_{a,J}(E)\,d\omega_J(E)-\zeta_i,\qquad i=0,1.
\tag{4}
\]
The sums include all source rows and their prescribed shell outputs.

For choice W the functions \(\phi_i\) have value one at the scalar origin and are not scalar Hilbert vectors on the full band. Formula (4) is an absolutely convergent ordinary pairing: the actual scalar deletion is \(O(E)\), while the output is supported away from zero. No application of \(P_C^{-1}\) to an individual value-one window occurs.

**Theorem.** For either choice (3), the explicit two-column scalar density constructed below is defined for all sufficiently large a. Its scalar numerator \(t_a\) satisfies
\[
\int E^k(t_a)_J\,d\omega_J=0\quad(0\le k\le L),\qquad
\langle g_C,t_a\rangle=0,
\]
\[
\sum_J\int_{\Omega_C}\phi_i(E)(f_a+t_a)_J(E)\,d\omega_J(E)
=\zeta_i\quad(i=0,1),
\tag{5}
\]
and, uniformly over every choice of the prior attained optimizer,
\[
\boxed{
\limsup_{a\to\infty}a^{-1}\log\|t_a/H_a\|_\infty<-\frac1{20},
\qquad
\limsup_{a\to\infty}a^{-1}\log\|(r_a+t_a)/H_a\|_\infty<-\frac1{20}.
}
\tag{6}
\]
The onset is not numerically specified. These are exact finite formulas with an eventual invertibility theorem, not a finite-scale numerical certificate.

## One weight and exact square-root elimination

Put
\[
l=\alpha a,\quad u=v_+a,\quad d=u-l=\Delta a,\quad I=(l,u),
\qquad K=N+2,
\]
\[
\sigma=\frac{4\pi}{\sqrt{v_+}+\sqrt\alpha},\quad
\tau=\sigma d,\quad Z=d^KK!,
\]
\[
W(E)=e^{\sigma(E-l)}[(E-l)(u-E)]^K,\qquad
p_j(E)=D_E^jW(E)\quad(N\le j\le K).
\tag{7}
\]
The weight vanishes to order K at both endpoints. Each derivative therefore annihilates every ordinary polynomial of degree at most \(L=N-1\).

For \(g(E)=\sqrt E\), set
\[
G_j=\int_Ig(E)p_j(E)\,dE,\qquad
\rho_1=G_{N+1}/G_N,\qquad \rho_2=G_{N+2}/G_N.
\]
All three \(G_j\) are strictly negative, by integration by parts and
\((-1)^jg^{(j)}<0\). Consequently
\[
0<\rho_1\le\frac{N-1/2}{l}<\frac{15}{4},
\qquad
0<\rho_2\le\frac{(N-1/2)(N+1/2)}{l^2}
<\left(\frac{15}{4}\right)^2.
\tag{8}
\]
Here \(N/a\le73/100\) and \(\alpha>1/5\).
Define the two ordinary \(dE\) densities
\[
h_1=\frac{p_{N+1}-\rho_1p_N}{Z}\mathbf1_I,\qquad
h_2=\frac{p_{N+2}-\rho_2p_N}{Z}\mathbf1_I.
\tag{9}
\]
Both annihilate all degree-\(L\) polynomials and \(\sqrt E\) exactly. Their physical scalar numerators are \(E h_1,E h_2\), because \(d\omega_0=dE/E\).

The exact thermal response matrix is
\[
\boxed{M_{i,r}=\int_I\phi_i(E)h_r(E)\,dE,\qquad
i=0,1,\quad r=1,2.}
\tag{10}
\]
Once its invertibility is proved, the correction is completely specified by
\[
\binom{\beta_1}{\beta_2}=-M^{-1}\binom{\mathfrak d_0}{\mathfrak d_1},
\qquad
(t_a)_0(E)=E[\beta_1h_1(E)+\beta_2h_2(E)],\qquad
(t_a)_J=0\quad(J\ne0).
\tag{11}
\]
Equations (9)–(11) already prove every exact moment assertion in (5) whenever M is invertible.

## Signs and relative amplitudes of the actual windows

For \(X=1-4E/a\), the scalar shell has
\[
\frac1{2500}\le X\le\frac{499}{2500}<\frac15.
\]
Define the entire functions
\[
P_\nu(X)=X^{\nu/2}I_\nu(\pi a\sqrt X),\qquad
Q_\nu(X)=X^{-\nu/2}I_\nu(\pi a\sqrt X).
\]
On this shell,
\(w_{\nu,C}=(P_\nu-Q_{\nu+1})/d_\nu\).
For every \(j>\nu+1\),
\[
(-1)^jw_{\nu,C}^{(j)}
=\frac{(2\pi)^j}{d_\nu}
[Q_{j-\nu}-Q_{j+\nu+1}].
\tag{12}
\]
The corresponding expression for \(v_{\nu,C}\) is the difference of (12) at \(\nu\) and \(\nu+1\). Both compact-seed terms remain present.

For \(\eta=j/a\), set
\[
D_\eta(X)=\sqrt{\eta^2+\pi^2X},\quad
q_\eta(X)=\frac{\pi}{\eta+D_\eta(X)},\quad
F_\eta(X)=D_\eta(X)+\eta\log q_\eta(X).
\tag{13}
\]
The fixed-shift large-order formula and fixed-order normalizers in [thermal projection lift](spin-shell-thermal-lift.md), equations (10)–(13), give the following actual high-derivative asymptotic. Put \(\epsilon=+1\) for choice V and \(\epsilon=-1\) for choice W, and let
\[
V_{\nu,j}(E)=\epsilon(-1)^j\phi_\nu^{(j)}(E),\qquad
\nu=32,33,
\]
where \(\phi_\nu\) denotes the selected family at order \(\nu\). Then
\[
\boxed{
V_{\nu,j}(E)
=(2\pi)^j a\,\frac{2\pi^{3/2}}{D_\eta(X)^{1/2}}\,
\mathcal A_\nu(q_\eta(X))
e^{a(F_\eta(X)-\pi)}[1+O(a^{-1})].
}
\tag{14}
\]
For the two choices the positive amplitudes are
\[
\mathcal A_\nu^{\mathrm V}(q)
=\frac{q^{-\nu}-q^{\nu+1}}{2\nu+1}
-\frac{q^{-\nu-1}-q^{\nu+2}}{2\nu+3},
\]
\[
\mathcal A_\nu^{\mathrm W}(q)
=\frac{q^{\nu+1}-q^{-\nu}}{2\nu+1}.
\tag{15}
\]
These formulas include the first nonzero normalizer difference. Formula (14) is uniform for \(\eta\in[2/3,3/4]\) and the whole closed scalar shell. This range contains \(j=N,N+1,N+2\) for \(a\ge100\). The equation
\[
Xq^2+(2\eta/\pi)q=1
\]
shows \(q>5/4\): its left side at \(5/4\) is below \(15/16\) throughout that range.

Both amplitudes in (15) are strictly positive for \(q>1\). More importantly, for either family
\[
\boxed{\frac{d}{dq}
\left(\frac{\mathcal A_{33}(q)}{\mathcal A_{32}(q)}\right)>0
\qquad(q>1).}
\tag{16}
\]
Here is a direct proof retaining the adjacent difference. Write \(q=e^t\), \(t>0\). For family V,
\[
\mathcal A_\nu^{\mathrm V}(e^t)=e^{t/2}B_\nu(t),\quad
B_\nu(t)=
\frac{\sinh((\nu+3/2)t)}{\nu+3/2}
-\frac{\sinh((\nu+1/2)t)}{\nu+1/2},
\]
\[
B_\nu(t)=\int_0^t2\sinh((\nu+1)s)\sinh(s/2)\,ds.
\tag{17}
\]
Thus \(B_{\nu+1}/B_\nu\) is a positive weighted average on \([0,t]\) of
\(\sinh((\nu+2)s)/\sinh((\nu+1)s)\), a strictly increasing function of s. Its endpoint value strictly exceeds that average, so the average has positive derivative. For family W,
\[
\frac{\mathcal A_{\nu+1}^{\mathrm W}(e^t)}
{\mathcal A_\nu^{\mathrm W}(e^t)}
=\frac{2\nu+1}{2\nu+3}
\frac{\sinh((\nu+3/2)t)}{\sinh((\nu+1/2)t)},
\]
which is strictly increasing directly. In both arguments one may use the elementary fact that \(z\coth z\) is strictly increasing for \(z>0\). This proves (16), with derivative bounded away from zero on each fixed compact q-range.

## Exact radial moment matrix

For \(x=E/a\), define
\[
P(x)=(x-\alpha)(v_+-x),\qquad
b_a(x)=\frac{W'(E)}{W(E)}
=\sigma+\frac Ka\left[\frac1{x-\alpha}-\frac1{v_+-x}\right],
\]
\[
c_a(x)=\frac{W''(E)}{W(E)}
=b_a(x)^2+\frac1a b_a'(x).
\tag{18}
\]
The prime on \(b_a\) means differentiation in x.

For all sufficiently large a, (14) makes \(V_{\nu,N}\) strictly positive on the shell. Let
\[
T_\nu=\int_I W(E)V_{\nu,N}(E)\,dE,\qquad
d\mu_\nu(E)=\frac{W(E)V_{\nu,N}(E)}{T_\nu}\,dE.
\]
Also put
\[
T_g=\int_IW(E)|(-1)^Ng^{(N)}(E)|\,dE,\qquad
d\mu_g(E)=\frac{W(E)|(-1)^Ng^{(N)}(E)|}{T_g}\,dE.
\tag{19}
\]
These are three positive probability measures, with \(G_N=-T_g\).

Because \(V_{\nu,N+1}=-\partial_EV_{\nu,N}\), integration by parts gives the exact identities
\[
\frac{\int_IWV_{\nu,N+1}\,dE}{T_\nu}=\mathbb E_\nu b_a,\qquad
\frac{\int_IWV_{\nu,N+2}\,dE}{T_\nu}=\mathbb E_\nu c_a.
\]
The same identities for g show
\[
\rho_1=\mathbb E_g b_a,\qquad \rho_2=\mathbb E_g c_a.
\]
All boundary terms vanish by the common endpoint order K. Therefore (10) is exactly
\[
\boxed{
M=\epsilon
\begin{pmatrix}T_{32}/Z&0\\0&T_{33}/Z\end{pmatrix}
\begin{pmatrix}
\mathbb E_{32}b_a-\mathbb E_gb_a&
\mathbb E_{32}c_a-\mathbb E_gc_a\\
\mathbb E_{33}b_a-\mathbb E_gb_a&
\mathbb E_{33}c_a-\mathbb E_gc_a
\end{pmatrix}.
}
\tag{20}
\]
This finite integral matrix accounts for every sign and for the physical scalar numerator. No signed auxiliary kernel is used as a probability measure.

## Separated radial saddles

Let \(\eta_a=N/a\), \(k_a=K/a\). Apart from positive prefactors, the common thermal phase of the measures \(\mu_{32},\mu_{33}\) is
\[
\Phi_a(x)=\sigma(x-\alpha)+k_a\log P(x)
+F_{\eta_a}(1-4x)-\pi.
\tag{21}
\]
It is strictly concave on \((\alpha,v_+)\), diverges to \(-\infty\) at both endpoints, and has one interior maximum. Its limiting phase \(\Phi\) has a unique maximum \(x_t\). Set
\[
b(x)=\sigma+\theta\left[\frac1{x-\alpha}-\frac1{v_+-x}\right],
\quad
q(x)=q_\theta(1-4x),\quad
H_t=-\Phi''(x_t)>0.
\]
The saddle equation and derivative signs are
\[
b(x_t)=2\pi q(x_t)=:b_t,\qquad
b'(x)<0,\qquad q'(x)=\frac{2\pi q(x)^2}{D_\theta(1-4x)}>0.
\tag{22}
\]
Strict concavity follows either from these signs or directly from
\(F_\eta''(X)<0\).

The g measure has phase
\[
\Phi_{g,a}(x)=\sigma(x-\alpha)+k_a\log P(x)-\eta_a\log x
\]
and smooth positive prefactor \(x^{1/2}\). Its limiting phase is also strictly concave: the negative term
\(-\theta/(x-\alpha)^2\) already dominates the positive second derivative \(+\theta/x^2\). Denote its unique maximum by \(x_g\). Then
\[
b(x_g)=\theta/x_g=:b_g,\qquad
b_t>\frac{15}{2},\qquad b_g<\frac{15}{4}.
\tag{23}
\]
In particular the two saddles are separated. Standard one-dimensional Laplace localization, with these strictly concave phases and positive smooth amplitudes, proves
\[
\mathbb E_\nu b_a\to b_t,\quad
\mathbb E_\nu c_a\to b_t^2,\quad
\mathbb E_g b_a\to b_g,\quad
\mathbb E_g c_a\to b_g^2.
\tag{24}
\]
The endpoint poles of \(b_a,c_a\) are harmless. Any fixed product needed below is bounded by a fixed power of \(P(x)^{-1}\), while W contains \(P(x)^K\), \(K\sim\theta a\). Removing that fixed power preserves the phase gap away from the interior maximum and its Gaussian moment bounds.

## Signed determinant and conditioning

Set
\[
h(x)=\frac{\mathcal A_{33}(q(x))}{\mathcal A_{32}(q(x))}.
\]
By (16) and (22), \(h'(x)>0\) on the shell. The uniform derivative asymptotic (14) gives the positive density ratio
\[
R_a(x)=\frac{V_{33,N}(ax)}{V_{32,N}(ax)}
=h(x)+O(a^{-1})
\tag{25}
\]
uniformly. The floor in N changes \(\eta_a-\theta\) by \(O(a^{-1})\), already included in this error. In particular \(T_{33}/T_{32}\to h(x_t)>0\).

For any integrable radial test \(B_a\), there is the exact identity
\[
\mathbb E_{33}B_a-\mathbb E_{32}B_a
=\frac{\operatorname{Cov}_{32}(B_a,R_a)}
{\mathbb E_{32}R_a}.
\tag{26}
\]
The thermal saddle has variance
\(\operatorname{Var}_{32}(x)=1/(aH_t)+o(a^{-1})\).
Taylor expansion of smooth tests near the maximum, with the exponentially localized complement, therefore gives
\[
\delta b_a:=\mathbb E_{33}b_a-\mathbb E_{32}b_a
=\frac{b'(x_t)h'(x_t)}{aH_th(x_t)}+o(a^{-1}),
\]
\[
\delta c_a:=\mathbb E_{33}c_a-\mathbb E_{32}c_a
=2b_t\,\frac{b'(x_t)h'(x_t)}{aH_th(x_t)}+o(a^{-1}).
\tag{27}
\]
No differentiated Bessel remainder is needed. In fact
\(\operatorname{Var}_{32}(b_a),\operatorname{Var}_{32}(c_a)=O(a^{-1})\);
the uniform \(O(a^{-1})\) error in (25) contributes only \(O(a^{-3/2})\) to either covariance by Cauchy–Schwarz. The additional \(b_a'/a\) term in \(c_a\) has no leading covariance. This is why independent unknown first-order amplitude corrections cannot change (27).

Let \(\widehat M\) be the final matrix in (20). Its determinant is exactly
\[
\det\widehat M
=(\mathbb E_{32}b_a-\mathbb E_gb_a)\delta c_a
-(\mathbb E_{32}c_a-\mathbb E_gc_a)\delta b_a.
\]
Using (24)–(27) yields
\[
\boxed{
\det\widehat M
=\frac{(b_t-b_g)^2b'(x_t)h'(x_t)}
{aH_th(x_t)}+o(a^{-1})<0.
}
\tag{28}
\]
Every factor other than \(b'(x_t)\) is strictly positive. This proves eventual invertibility for both families. It also records the determinant's sign; the common sign \(\epsilon\) in (20) does not change it.

All entries of \(\widehat M\) stay bounded, and their leading values are nonzero. Hence
\[
\|\widehat M^{-1}\|\le C a,\qquad
|\beta_1|+|\beta_2|
\le C aZ\left(\frac{|\mathfrak d_0|}{T_{32}}
+\frac{|\mathfrak d_1|}{T_{33}}\right)
\tag{29}
\]
for all sufficiently large a. Its condition number is of order a; the raw matrix also contains its explicit common thermal exponential scale. The estimate is independent of the chosen prior optimizer, which enters only the two exact defects.

## Finite reserve bound for the probes

The same Cauchy-circle argument as [weighted thermal correction](weighted-thermal-correction.md), equations (8)–(11), gives for \(r=0,1,2\)
\[
\frac{|p_{K-r}(E)|}{Z}
\le
\frac{d^r(K-r)!}{2^rK!}
e^{\sigma(E-l)+\tau^2/(8K)}.
\tag{30}
\]
The extra factor on that contour is the r-th power of its radius, at most \(2^{-r}\). Thus define
\[
D_a^{\rm pr}=
\max\left\{
\frac d{2K}+\rho_1\frac{d^2}{4K(K-1)},
\quad
1+\rho_2\frac{d^2}{4K(K-1)}
\right\}.
\]
The chord bound for the scalar reserve proves the finite estimate
\[
\boxed{
\left\|\frac{E h_r}{H_{a,0}}\right\|_\infty
\le Q_a^{\rm pr}:=
\frac{u(63a/50)^{10}}{\epsilon_0}D_a^{\rm pr}
\exp\left\{-4\pi\sqrt\alpha\,a+\frac{\tau^2}{8K}\right\}
\quad(r=1,2).
}
\tag{31}
\]
Here \(\epsilon_0\) is the original reserve constant. The factor \(D_a^{\rm pr}\) is bounded above and below by positive constants, by (8) and \(K/a\to\theta\). Therefore
\[
\lim a^{-1}\log Q_a^{\rm pr}
=R_{\rm pr}:=-4\pi\sqrt\alpha
+\frac{2\pi^2}{\theta}(\sqrt{v_+}-\sqrt\alpha)^2.
\tag{32}
\]
Every scalar numerator factor E has been retained.

## Thermal mass per unit reserve

Both positive amplitudes in (15) are uniformly bounded below on the relevant compact q-range. Restrict the positive integral \(T_\nu\) to \(|E-ma|\le1\), which lies in I. There
\[
(E-l)(u-E)=d^2/4+O(1),\qquad
\sigma(E-l)=\tau/2+O(1),\qquad
X=1/10+O(a^{-1}).
\]
Stirling's formula, (14), and \(K-N=2\) give
\[
\liminf a^{-1}\log(T_\nu/Z)\ge J_{\rm mid},
\]
\[
J_{\rm mid}=
\frac c2+s_\theta+\theta\log\frac{\pi}{\theta+s_\theta}-\pi
+\theta\left[1+\log\frac{\pi\Delta}{2\theta}\right],
\quad
c=4\pi(\sqrt{v_+}-\sqrt\alpha),\quad
s_\theta=\sqrt{\theta^2+\pi^2/10}.
\tag{33}
\]
For the factorial cancellation, the midpoint integrand contains
\((2\pi)^N d^{2K}4^{-K}\); division by \(Z=d^KK!\) has the displayed rate. Changing the fixed difference \(K-N\) from one to two changes only a fixed factor, not this exponential rate.

Combining (32) and (33) yields for both windows
\[
\liminf a^{-1}\log\frac{T_\nu}{ZQ_a^{\rm pr}}
\ge\mathcal C_{\rm mid}(\theta),
\]
\[
\mathcal C_{\rm mid}(\theta)=
2\pi(\sqrt\alpha+\sqrt{v_+})
-\frac{2\pi^2}{\theta}(\sqrt{v_+}-\sqrt\alpha)^2
+s_\theta-\pi
+\theta\left[
1+\log\frac{\pi^2\Delta}{2\theta(\theta+s_\theta)}
\right].
\tag{34}
\]
This is precisely the constructive lower rate in the joint weighted theorem. The extra inverse factor a in (29) has zero logarithmic rate. No evaluation of the full radial saddle is needed for this lower capacity bound.

## Actual weighted defects

The single-window actual-residual argument in the joint weighted theorem extends to each of the four fixed windows here. For a selected \(\phi_\nu\), let \(w\) denote its entire interior continuation, interpolate it separately on each row by the degree-\(L\) weighted interpolation polynomial \(p_J\), and retain the physical cutoff defect above C. Exact ordinary matching gives
\[
\begin{aligned}
\langle\phi_\nu,f_a\rangle
={}&\langle\phi_\nu,n_a\rangle
-\sum_J\int p_Jn_{a,J}\,d\omega_J\\
&+\sum_J\int_{I_J}(w-p_J)r_{a,J}\,d\omega_J
+\sum_J\int_{I_J\cap\{E>C\}}(\phi_\nu-w)r_{a,J}\,d\omega_J.
\end{aligned}
\tag{35}
\]
For an adjacent window, replace order 32 by \(\nu\) in the finite bounds there. For an individual window, its ellipse and cutoff bounds are
\[
M_{\nu,a}=
\frac{P_\nu(\chi)+Q_{\nu+1}(\chi)}{d_\nu},
\quad
D_{\nu,a}^{\rm cut}=\frac1{d_\nu},
\qquad \chi=\frac{4071}{10000}.
\tag{36}
\]
Their logarithmic rates are still
\[
B_6=\pi(\sqrt\chi-1),\qquad -\pi.
\]
For either family, fixed orders change only finite prefactors. The actual-source absolute upper rate remains
\[
S=\frac{4\pi}{\sqrt{10}}+\pi(\sqrt{3/5}-1).
\]
The individual window's endpoint amplitude and sign can differ, but its phase is identical. At the scalar origin its bounded value is integrated against the actual \(O(E)\) numerator and \(dE/E\). The source and interpolation terms in (35) therefore retain the same integrability and upper estimates.

For clarity, let \(R_0,S_0,A_*,s_*,\Delta_*^{\rm wt}\) denote exactly the constants of the joint weighted theorem, equation (1), and put
\[
b_\theta=\theta\log R_0-\Delta_*^{\rm wt},
\]
\[
T_{\rm src}=S_0+B_6+\theta\log(R_0/6)
+s_*(1/R_0+1/6),\quad
T_{\rm sh}=T_{\rm src}+6-A_*,
\quad T_{\rm cut}=b_\theta+\pi.
\]
Applying its explicit finite interpolation bounds to (35) proves, uniformly over every prior optimizer,
\[
\boxed{
\limsup a^{-1}\log|\mathfrak d_i|
\le\max(S,T_{\rm src},T_{\rm sh},T_{\rm cut})
<\mathcal E_*:=\frac{174761179}{51975000}
\quad(i=0,1).
}
\tag{37}
\]
A fixed or subexponential target s does not change this upper rate. For a target with a larger exponential rate, that rate would have to be included in (37); no such extension is claimed in (6). No defect lower bound or eventual sign is used.

The exact rational certificate in the joint weighted theorem gives
\[
\boxed{
\mathcal C_{\rm mid}(18/25)>
\frac{107506447}{31500000},\qquad
\frac{107506447}{31500000}-\mathcal E_*
=\frac{7498453}{148500000}>\frac1{20},
\qquad b_\theta<-\frac1{20}.
}
\tag{38}
\]
Equations (29), (31), (34), and (37) imply
\[
\limsup a^{-1}\log\|t_a/H_a\|_\infty
\le\max_i\limsup a^{-1}\log|\mathfrak d_i|
-\mathcal C_{\rm mid}(\theta)<-\frac1{20}.
\tag{39}
\]
The old bound \(b_\theta<-1/20\) and the triangle inequality prove the second assertion in (6). Both actual defects can vanish, in which case the formula simply gives \(t_a=0\).

## Common moment and limitation

Choice W gives, exactly,
\[
\langle w_{32,C},f_a+t_a\rangle
=\langle w_{33,C},f_a+t_a\rangle=-s,\qquad
\langle v_{32,C},f_a+t_a\rangle=0.
\tag{40}
\]
These are ordinary source-and-shell pairings. In [the exact threshold identity](riesz-threshold.md), equations (5)–(7), the relation is
\[
\theta(y)+\langle w_{32,C},y\rangle
=-\langle \mathsf K W_{\rm ext},P_C^{-1}y\rangle.
\]
Here \(\mathsf K\) is the exterior-to-interior kernel block in the cited identity, distinct from the derivative order K. Thus (40) sets the previously missing common moment to the value compatible with a target threshold s and a small exterior energy remainder. It does not force that remainder to vanish and does not impose \(\theta(f_a+t_a)=s\). No inverse-threshold, full-energy, spatial-field, or complete-spectrum conclusion is asserted.

The construction is a simultaneous solve from the attained weighted ordinary-plus-g profile; it does not estimate the second residual by treating the previous one-window correction as if it still had the old optimizer bound. Both actual defects are those in (4), and both are canceled at once. The two-column argument proves only the stated two-equation results. Additional fixed windows would require a higher-order determinant analysis, and a growing number of windows would additionally require quantitative control uniform in that number.

Every two-window correction constructed above is scalar, so its addition leaves each scalar-zero angular pairing of the actual weighted profile unchanged. That scalar construction alone gives no bound for those pairings or for the full inverse energy. The earlier energy exclusions apply only under their stated baseline-profile premises; they are not transferred to this new all-row weighted optimizer. Affordable moment matching and an affordable full inverse-energy solve remain separate questions.

## Combination with the growing angular family

Let \(R(a)\ge1\) be any integer-valued function satisfying \(R(a)^2\log a=o(a)\). Use exactly the raised angular family \(U_r=\mathbf1_{\Omega_C}\mathsf D^r\Psi_{\nu}\), with \(\nu=64+8R\) and \(0\le r<R\), defined in [weighted angular transfer](weighted-angular-transfer.md), equation (3). Let \(q_a\) be its exact balanced correction, equations (11)–(18), with target \(d_r=\langle U_r,n_a+r_a\rangle\). For either two-window choice (3), the same \(q_a\) may be added to the scalar correction (11). The resulting \(y_a=n_a+r_a+t_a+q_a\) obeys
\[
\boxed{
\begin{gathered}
\int E^k(y_a)_J\,d\omega_J=0\quad(0\le k\le L),\qquad
\langle g_C,y_a\rangle=0,\qquad
\langle\phi_i,y_a\rangle=\zeta_i\quad(i=0,1),\\
\langle U_r,y_a\rangle=0\quad(0\le r<R(a)),\qquad
\limsup a^{-1}\log\|(r_a+t_a+q_a)/H_a\|_\infty<-\frac1{20}.
\end{gathered}
}
\tag{41}
\]
All statements are eventual for each such R; this is the specified raised-order family, not all fixed-order angular windows.

Every \(U_r\) has zero scalar component. Hence its actual target is independent of either scalar two-window correction: \(\langle U_r,n_a+r_a+t_a\rangle=d_r\). The same target vector, finite matrices and coefficients in the angular transfer theorem therefore give the same \(q_a\). That correction cancels all these angular pairings, preserves every ordinary degree-\(L\) row equation, and has no scalar component, so it also preserves g.

The angular correction has zero complete ordinary energy pushforward. Thus it preserves both chosen energy-only window pairings, including the value-one windows: its support is away from the scalar origin, and these ordinary pairings are absolutely defined. Its relative reserve-cost rate is strictly below \(-1/20\), so the triangle inequality with (6) proves the final bound in (41). For choice W, one consequently has \(w_{32}=w_{33}=-s\) in the pairing sense and \(v_{32}=0\), but the exact threshold identity still reads \(\theta(y_a)-s=-\langle\mathsf K W_{\rm ext},P_C^{-1}y_a\rangle\). That exterior inverse-energy remainder is not controlled by these moment equations.

## Review

Two independent full read-only reviews of equations (1)–(40) passed, as did a separate full root review. They checked the common endpoint order \(K=N+2\), exact response signs and scalar numerator factors, both strict amplitude-ratio inequalities, separated saddles, the covariance remainder without differentiated Bessel errors, the signed determinant and its polynomial conditioning, all three Cauchy-contour factors, the midpoint factorial cancellation, and the actual weighted-residual bounds. The value-one origin integrability and common-moment interpretation were checked separately. The final scope explicitly avoids transferring earlier fixed-baseline energy exclusions to the new all-row weighted optimizer.

The subsequent combination with the growing angular family, equation (41), passed a separate full read-only comparison with the canonical angular transfer theorem. That review checked the unchanged actual target and finite matrices, complete energy-pushforward cancellation for both thermal choices, every ordinary and g equation, the precise growth condition, the strict combined cost rate, and the sign and scope of the remaining threshold term.

The inherited exact arithmetic for the degree-0.72 capacity and residual margin was replayed successfully. Equation tags, canonical local links, control characters and whitespace were checked after promotion. No optimizer coefficients, source quadrature, saddle scan, field value or inverse energy were computed.
