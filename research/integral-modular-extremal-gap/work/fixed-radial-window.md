# A fixed interval of radial window responses

The growing Taylor block in [window-block-transport.md](window-block-transport.md) controls a fixed, positive interval of actual window scales immediately below \(\beta\). An explicit width follows from a bounded rank-two Bessel system. The width obtained here is extremely small, but it is independent of \(a\).

Keep the actual signed compensator \(w^{\mathrm B}\), complete source \(\nu^{\mathrm B}\), fixed anchor, and compressed windows

$$
G_\gamma=\mathbf1_{\Omega_{\beta a}}V_{\gamma a},
\qquad
h^{\mathrm B}=\mathbf1_{\Omega_{\beta a}}R\nu^{\mathrm B}
\tag{1}
$$

from that note. There is an explicit \(\delta_0>0\), defined in (7), such that

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\sup_{\beta-\delta_0\le\gamma\le\beta}
\frac{|\langle G_\gamma,h^{\mathrm B}\rangle|}
{\sqrt{Q_{\beta a}(G_\gamma)}}
\le R_{\mathrm P}+\frac{\eta}{4}
<4\pi\sqrt\beta .
}
\tag{2}
$$

This is a uniform bound for individual actual windows, including the endpoint \(\gamma=\beta\). The accepted macroscopic Gram theorem also extends the same rate to unrestricted combinations on a growing grid in every fixed compact interval \(\Gamma\subset[\beta-\delta_0,\beta)\), as shown below. Arbitrary continuum or more rapidly coalescing combinations, the full inverse energy, and the remaining interval of macroscopic scales remain open. The full MWK source, its prescribed unit atom, and the retained low block are included.

The [entry](../ENTRY.md) was read in full. This note uses the existing actual Padé approximation and its proved source bound; it introduces no approximation to the discrete spectral measure and no numerical scan.

## Explicit interval

Use the fixed geometry and degree constants

$$
\begin{gathered}
\beta=\frac9{25},\quad \kappa=\frac3{20},\quad
s=\frac{23}{100},\quad z=\frac7{25},\quad
\epsilon_0=\frac1{1000},\\
c=\frac{51}{200},\quad d=\frac1{40},\quad
\xi(x)=\frac{x-c}{d},\quad p_0=\frac{21}{5},\\
\lambda=\frac{227}{1000},\quad
\rho=\frac1{10000},\quad
m=\lfloor\lambda a\rfloor,\quad K=\lfloor\rho a\rfloor,
\quad \frac na\longrightarrow\lambda+2\rho .
\end{gathered}
\tag{3}
$$

Let \(g_\kappa=\operatorname{arcosh}p_0\). Define the exact Padé rate using the constant from [pade-error-rate.md](pade-error-rate.md):

$$
\begin{aligned}
\mathcal G(u)
&=\log\frac{\sqrt{2p_0}+\sqrt{p_0-u}}
{\sqrt{2p_0}-\sqrt{p_0-u}},\\
g_*
&=\frac{37}{58}\mathcal G\!\left(-\frac{487}{1369}\right)
+\frac{21}{58}\mathcal G(1),\\
R_0&=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right],\\
R_{\mathrm P}&=R_0-2\lambda g_*,
\qquad \eta=4\pi\sqrt\beta-R_{\mathrm P}>0.
\end{aligned}
\tag{4}
$$

The already certified strict comparison is

$$
R_{\mathrm P}=7.53921761558\ldots,
\qquad
4\pi\sqrt\beta=7.53982236861\ldots .
\tag{5}
$$

Set

$$
H=\frac{\rho}{8}=\frac1{80000},
\qquad
\mathfrak A=R_0+(\lambda+2\rho)g_\kappa,
\tag{6}
$$

and choose

$$
\boxed{
\delta_0=
\min\left\{
\frac1{10000},\
\frac{\eta}{256\pi},\
\frac{H}{8\pi},\
\frac{H}{4\pi}
\exp\!\left[
\frac{R_{\mathrm P}-\eta/4-\mathfrak A-8H}{\rho}
\right]
\right\}.
}
\tag{7}
$$

Every term in this minimum is strictly positive and depends only on the fixed geometry. No decimal representation of its smallest term is needed. The estimate below uses

$$
64\pi\delta_0\le\frac{\eta}{4},
\qquad
\frac{4\pi\delta_0}{H}\le\frac12,
\qquad
\mathfrak A+8H+
\rho\log\frac{4\pi\delta_0}{H}
\le R_{\mathrm P}-\frac{\eta}{4}.
\tag{8}
$$

## Uniform analytic bound

Write

$$
B=\beta a,\qquad \Lambda=4\pi B,\qquad
t=\frac EB-1,\qquad w=\Lambda^2t,
\qquad
X=[\epsilon_0,\kappa]\cup[s,z].
\tag{9}
$$

All analytic estimates in this section are uniform for real \(x=E/a\in X\). The entire interior formula for the order-32 window has the exact representation

$$
\begin{gathered}
\widetilde v_B(E)=C(\Lambda)U_0(t,\Lambda)Z,\qquad
C(\Lambda)=\frac{\Lambda^{33}}{d_{33}(\Lambda)},\\
d_r(\Lambda)=I_r(\Lambda)-I_{r+1}(\Lambda),\qquad
\alpha(\Lambda)=\frac{d_{33}(\Lambda)}{d_{32}(\Lambda)},\\
U_0=(-N,A),\qquad
A=1-\alpha t^{33},\qquad
N=\alpha-t^{33}-66\alpha\Lambda^{-1}t^{32},\\
Z=\begin{pmatrix}j_{33}(w)\\ \Lambda j_{34}(w)\end{pmatrix},
\qquad j_r(w)=\frac{J_r(\sqrt w)}{w^{r/2}}.
\end{gathered}
\tag{10}
$$

At fixed physical energy \(E\), the balanced vector obeys

$$
\partial_\Lambda Z=\mathsf M Z,
\qquad
\mathsf M=
\begin{pmatrix}
0&-(t-1)/2\\
(t-1)/(2t)&(34/t-33)/\Lambda
\end{pmatrix}.
\tag{11}
$$

These formulas and the determinant identity below are the exact identities in the growing-block note.

Allow the parameter to vary in the complex disk

$$
|\Delta|\le\frac a{1000},\qquad
\Lambda'=\Lambda+\Delta,\qquad
t'=\frac{4\pi ax}{\Lambda'}-1 .
\tag{12}
$$

For all sufficiently large \(a\), direct geometric bounds give

$$
\frac15\le|t'|\le1,\qquad
|t'+1|\ge\frac1{400},\qquad |\Lambda'|\ge1000.
\tag{13}
$$

For example, the smallest distance of \(x\) from \(\beta\) is \(\beta-z=.08\), while the parameter disk in the scaled variable has radius \(1/(4000\pi)\). The bound \(|t'|\le1\) also follows directly from \(4\pi ax<2\operatorname{Re}\Lambda'\).

The fixed-order complex-sector asymptotic gives

$$
d_r(\Lambda')
=\frac{(2r+1)e^{\Lambda'}}
{2\sqrt{2\pi}\,(\Lambda')^{3/2}}
\bigl(1+O(a^{-1})\bigr),
\qquad r=32,33.
\tag{14}
$$

In particular both denominators are nonzero throughout (12). After increasing the fixed lower threshold for \(a\), one may use

$$
|\alpha|\le2,\qquad
|\alpha'|\le|\Lambda'|^{-1},\qquad
\left|\frac{C'}C\right|\le2.
\tag{15}
$$

The sector and order remain fixed; the asymptotic and differentiated remainder are the standard [DLMF §10.40](https://dlmf.nist.gov/10.40) estimates.

Equations (13)–(15) imply \(\|U_0(t',\Lambda')\|_2\le5\) and

$$
\left\|\mathsf M(t',\Lambda')+\frac{C'(\Lambda')}{C(\Lambda')}I
\right\|_2\le8.
\tag{16}
$$

One elementary estimate is
\(\|\mathsf M\|_2\le\|\mathsf M\|_{\mathrm F}
\le\sqrt{1+9+.203^2}<4\), followed by (15).

Express the entire window at \(\Lambda+\Delta\) in the original basis \(C(\Lambda)Z(\Lambda)\):

$$
\widetilde v_{(\Lambda+\Delta)/(4\pi)}(E)
=C(\Lambda)U(\Delta;\Lambda,E)Z(\Lambda,E).
\tag{17}
$$

The fundamental matrix along the straight segment from \(0\) to \(\Delta\), with (16), proves

$$
\|U(\Delta;\Lambda,E)\|_2\le5e^{8|\Delta|}.
\tag{18}
$$

Only the original basis needs to be inverted. Define \(U_1\) by
\(\partial_\Lambda\widetilde v_B=C(\Lambda)U_1Z\). Its exact determinant is

$$
\det(U_0,U_1)=-\frac{\mathcal P_\Lambda(t)}{2t}.
\tag{19}
$$

This determinant has an explicit positive lower bound on the real physical set. Put \(t=-q^2\), so \(0<q\le\sqrt{359/360}\) and \(1-q\ge1/720\). At \(\Lambda=\infty\), the smaller factor of \(H_0(-q^2)\) obeys the identity

$$
65\left(1-\frac{67}{65}q+\frac{67}{65}q^{66}-q^{67}\right)
=(1-q)^3\sum_{j=0}^{64}(j+1)(65-j)q^j .
\tag{20}
$$

It is at least \(65(1-q)^3\), while the other factor is at least one. Since
\(\mathcal P_0(t)=(t-1)H_0(t)\), the limiting determinant in (19) has modulus at least \(720^{-3}\). Uniform coefficient convergence therefore gives

$$
|\det(U_0,U_1)|\ge\frac1{2\cdot720^3}.
\tag{21}
$$

The direct formula for \(U_1\), together with (13)–(15), bounds its entries by \(100\) for all sufficiently large \(a\). Consequently the inverse of the matrix with rows \(U_0,U_1\) has Euclidean operator norm at most \(1000\cdot720^3\).

Write the exact analytic coefficients as

$$
U(\Delta)=a(\Delta,E)U_0+b(\Delta,E)U_1,
\qquad
b(\Delta,E)=\sum_{k\ge0}\frac{\Delta^k}{k!}b_k(E).
\tag{22}
$$

The base logarithmic derivative

$$
r_1(E)=\frac{\partial_\Lambda\widetilde v_B(E)}
{\widetilde v_B(E)}
\longrightarrow\frac{q+q^{-1}}2-1
\tag{23}
$$

is uniformly bounded by \(2\) on \(X\), eventually. Thus the ratio

$$
R(\Delta,E)=
\frac{\widetilde v_{(\Lambda+\Delta)/(4\pi)}(E)}
{\widetilde v_B(E)}
=a(\Delta,E)+b(\Delta,E)r_1(E)
\tag{24}
$$

satisfies, with the convenient fixed constant \(C_*=10^{14}\),

$$
\boxed{
|R(\Delta,E)|+|b(\Delta,E)|
\le C_*e^{8|\Delta|},
\qquad |\Delta|\le a/1000,\quad E/a\in X.
}
\tag{25}
$$

The particular polynomial prefactor is immaterial to the rate. Its fixed value makes the Cauchy argument below independent of an unspecified analytic growth constant.

## Finite Taylor reproduction

Let

$$
s_a=4\pi\delta_0a,\qquad
\Delta=4\pi a(\gamma-\beta)\in[-s_a,0],
\tag{26}
$$

and form

$$
B_K(\Delta,E)=\sum_{k=0}^K\frac{\Delta^k}{k!}b_k(E),
\qquad
T_K(\Delta,E)=\sum_{k=0}^K\frac{\Delta^k}{k!}r_k(E),
\tag{27}
$$

where \(r_k=\partial_\Lambda^k\widetilde v_B/\widetilde v_B\). Cauchy on the circle of radius \(2s_a\), contained in (12) by (8), gives

$$
\sup_{|\Delta|\le s_a,\,E/a\in X}|B_K(\Delta,E)|
\le2C_*e^{16s_a}
=2C_*e^{64\pi\delta_0a}.
\tag{28}
$$

For the ratio remainder, use the larger circle of radius \(Ha\). Equation (25) gives

$$
\begin{aligned}
\sup_{|\Delta|\le s_a,\,E/a\in X}|R-T_K|
&\le C_*e^{8Ha}
\frac{(4\pi\delta_0/H)^{K+1}}{1-4\pi\delta_0/H},\\
\limsup_{a\to\infty}\frac1a\log\sup|R-T_K|
&\le8H+\rho\log\frac{4\pi\delta_0}{H}.
\end{aligned}
\tag{29}
$$

All points of \(X\) lie strictly below \(\gamma\) because \(\delta_0\le10^{-4}\). Therefore the entire interior formula in (24) is the physical window formula at every source and target point used here.

Let

$$
\mathcal L_aF
=F-\frac{\Pi_n(D_aF)}{D_a},
\qquad
D_a=L_a\mathcal P_\Lambda t^KQ_{m,a},
\tag{30}
$$

where \(\Pi_n\) is ordinary Legendre projection on the target \(\xi\in[-1,1]\). The exact growing-block identity is

$$
\mathcal L_ar_k=\frac{b_k}{4\pi a}\mathcal E_a,
\qquad
\mathcal E_a=(q_a-\xi)
\left(F_a-\frac{A_{m,a}}{Q_{m,a}}\right),
\qquad 0\le k\le K.
\tag{31}
$$

Hence

$$
\mathcal L_aT_K=\frac{\mathcal E_a}{4\pi a}B_K.
\tag{32}
$$

This is an identity for the actual discrete Padé construction. No high derivative of the globally cut-off seed is used as a Hilbert-space vector.

## Complete source estimate

Retain

$$
\sigma=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\delta_{(\kappa a,0)},
\qquad
\sigma_>=\mathbf1_{E>\epsilon_0a}\sigma .
\tag{33}
$$

Put

$$
f_\beta(x)=4\pi[\sqrt{\beta(\beta-x)}-\beta],
\qquad
\Phi_\beta(x)=4\pi\sqrt x+f_\beta(x).
\tag{34}
$$

The proved full-source Padé estimate is

$$
\sum_J\int |v_{\beta a}(E)\mathcal E_a(E)|
\,d|\sigma_{>,J}|(E)
\le
\exp\left[
\bigl(\Phi_\beta(\kappa)-2\lambda g_*+o(1)\bigr)a
\right].
\tag{35}
$$

Together with (28) and (32), it bounds the Taylor contribution after multiplication by \(e^{4\pi\beta a}\) by the rate

$$
R_{\mathrm P}+64\pi\delta_0
\le R_{\mathrm P}+\frac{\eta}{4}.
\tag{36}
$$

The remainder has a simple full-source amplification bound. Every growing root of \(D_a\) is at or to the right of \(p_0\), and its finite factors remain separated from the retained physical intervals. Therefore

$$
\sup_{u\in[-1,1]}
\left|\frac{D_a(u)}{D_a(\xi(x))}\right|
\le\operatorname{poly}(a),
\qquad \epsilon_0\le x\le\kappa .
\tag{37}
$$

The Legendre kernel costs \(\operatorname{poly}(a)e^{ng(x)}\), where \(g(x)=\operatorname{arcosh}((c-x)/d)\). The inherited source monotonicity puts the maximum of
\(\Phi_\beta(x)+(\lambda+2\rho)g(x)\) at \(\kappa\). Thus, for any function bounded on the source and target by \(M_a\),

$$
e^{4\pi\beta a}
\sum_J\int|v_{\beta a}\mathcal L_aF|\,d|\sigma_{>,J}|
\le
M_a\exp[(\mathfrak A+o(1))a].
\tag{38}
$$

The all-spin MWK bounds, integrable edge measures, full MWK remainder, and unit atom are included in this inequality. Applying (29) and (8) gives a remainder rate at most

$$
\mathfrak A+8H+
\rho\log\frac{4\pi\delta_0}{H}
\le R_{\mathrm P}-\frac{\eta}{4}.
\tag{39}
$$

The actual weight and energy normalization require two further estimates, supplied next.

## Actual energy and row correction

The accepted coercivity estimate for the fixed compression is

$$
\|P_{\beta a}^{-1}\|\le e^{8\pi\beta a+o(a)}.
\tag{40}
$$

It follows by taking the fixed column constant \(q>4\pi\) arbitrarily close to \(4\pi\); the unaugmented operator in (40) is independent of the chosen threshold anchor.

There is a uniform subexponential lower bound on the window mass:

$$
\inf_{\beta-\delta_0\le\gamma\le\beta}
\|G_\gamma\|^2\ge e^{-o(a)}.
\tag{41}
$$

To see this, fix a small \(u>0\) and use the row \(J=1\) on \(E/a\in[u,2u]\). This interval lies inside the fixed compression and below every \(\gamma\) in the stated range. The positive interior asymptotic is uniform there. Since

$$
f_\gamma(x)
=-\frac{4\pi x}{1+\sqrt{1-x/\gamma}}
\ge-4\pi x,
\tag{42}
$$

its squared norm on that row is at least \(e^{-16\pi ua+o(a)}\), uniformly in \(\gamma\). First take \(a\to\infty\) at fixed \(u\), then let \(u\downarrow0\). Polynomial measure factors do not alter the exponent.

Combining (40)–(41) with coercivity yields

$$
\boxed{
Q_{\beta a}(G_\gamma)\ge e^{-8\pi\beta a-o(a)},
\qquad
\frac1{\sqrt{Q_{\beta a}(G_\gamma)}}\le e^{4\pi\beta a+o(a)}
}
\tag{43}
$$

uniformly on the fixed interval, including \(\gamma=\beta\). Equality of the energy rate is unnecessary for (2).

For the actual response write

$$
q_{\gamma,J}=-\bigl(RG_\gamma\bigr)_J
=v_{\gamma a}+\delta_{\gamma,J},
\qquad
|\delta_{\gamma,J}(E)|
\le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\gamma a}.
\tag{44}
$$

The constants in this inherited real-axis discarded-tail bound are uniform for the compact scale interval in (7). No complex continuation of the discarded tail is used.

Normalize the actual response by its energy. The [generic actual-weight replacement](generic-response-projection.md) bounds the change from the actual transport weight \(q_{\beta,J}\) to \(v_{\beta a}\) by

$$
\exp[(6.869+o(1))a]
\tag{45}
$$

uniformly on the entire actual energy unit sphere. It therefore applies uniformly to all the windows under consideration.

After this replacement, (44) and (43) replace the numerator \(q_{\gamma,J}\) by \(v_{\gamma a}\). The direct source term has rate at most \(4\pi\sqrt\kappa+4\pi\delta_0\). The projected term has rate at most

$$
\Phi_\beta(\kappa)+(\lambda+2\rho)g_\kappa
-f_\beta(z)+4\pi\delta_0
<6.68 .
\tag{46}
$$

The strict bound uses \(\delta_0\le10^{-4}\); the base expression without \(4\pi\delta_0\) is below \(6.67\). Equations (37) and the same all-spin source estimates justify both terms.

The low block \(E\le\epsilon_0a\), which remains in the actual source, has the inherited full augmented-norm rate below \(5\). The fixed six-anchor term has rate below \(4.524\). These are estimates for the complete source contributions, not only their scalar leading terms.

Finally combine (36), (39), and (43)–(46), together with the low-block estimate. Every error rate is strictly smaller than \(R_{\mathrm P}+\eta/4\), which proves (2). The signed compensator and its proved box margin are exactly those of the growing-block construction.

## Growing grid corollary

Fix a nondegenerate compact interval

$$
\Gamma=[\gamma_-,\gamma_+]\subset[\beta-\delta_0,\beta),
\qquad
\omega_\pm=\sqrt{\frac{\gamma_\pm}{\beta-\gamma_\pm}},
\tag{47}
$$

for example \(\Gamma=[\beta-\delta_0,\beta-\delta_0/2]\). Choose any integer sequence \(N\to\infty\) with \(N=o(a^{2/5})\), and use

$$
\begin{gathered}
\mathcal J_a=\{j\in\mathbb Z:N\omega_-\le j\le N\omega_+\},
\qquad d_a=|\mathcal J_a|=O_\Gamma(N),\\
\gamma_j=\frac{\beta(j/N)^2}{1+(j/N)^2},
\qquad F_{j,a}=e^{4\pi\gamma_ja}G_{\gamma_j},
\qquad
\mathcal H_a=\operatorname{span}\{F_{j,a}:j\in\mathcal J_a\}.
\end{gathered}
\tag{48}
$$

The accepted theorem in [macroscopic-window-gram.md](macroscopic-window-gram.md) applies to every fixed \(\Gamma\Subset(0,\beta)\). In the present interval it gives, for unrestricted complex coefficients \(b_j\),

$$
c_\Gamma a^{-4}\|b\|_2^2
\le Q_{\beta a}\!\left(\sum_jb_jF_{j,a}\right)
\le C_\Gamma a^{C_\Gamma}\|b\|_2^2.
\tag{49}
$$

By (2), the individual pairings satisfy \(\max_j|\langle F_{j,a},h^{\mathrm B}\rangle|\le a^{O_\Gamma(1)}e^{(R_{\mathrm P}+\eta/4+o(1))a}\); here the polynomial upper bound in (49) controls each \(Q(F_{j,a})\). Cauchy–Schwarz on the coefficient vector and the lower bound in (49) multiply this estimate by at most \(\sqrt{d_a}/\sqrt{c_\Gamma a^{-4}}\), a polynomial factor. Consequently

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\sup_{\substack{F\in\mathcal H_a\\F\ne0}}
\frac{|\langle F,h^{\mathrm B}\rangle|}
{\sqrt{Q_{\beta a}(F)}}
\le R_{\mathrm P}+\frac{\eta}{4}
<4\pi\sqrt\beta .
}
\tag{50}
$$

The coefficients may depend arbitrarily on \(a\); cancellations in the denominator are controlled by the actual Gram bound (49). The compensator is unchanged.

## Scope

The strict Padé margin pays for a fixed parameter displacement because the analytic coefficient growth is at most \(e^{64\pi\delta_0a}\), while the linearly many reproduced Taylor coefficients make the remaining error smaller than the same margin. This upgrades the previously proved shrinking neighborhood to the fixed interval (7).

The individual estimate includes \(\gamma=\beta\); the growing-grid result uses a fixed compact interval strictly below that endpoint. Equation (50) controls every signed or complex combination on the specified grid. It leaves arbitrary continuum combinations, grids with faster coalescence or intervals approaching \(\beta\), the remaining macroscopic scale interval, and the complete source inverse energy unresolved.
