# The first unreproduced radial coefficient

The first scalar scale coefficient outside the reproduced Taylor block has an exact source exponent above the desired cap. Its turning-point contribution dominates both the polynomial Padé contribution and the second positive-square term. This is a statement about a coefficient of the complete signed retained-source response, rather than about one separately bounded scale-transfer coefficient.

The result uses the actual coupled Padé measure from [pade-coupled-potential.md](pade-coupled-potential.md). In particular, the genuine Padé error at the spectral edge has exponential rate zero. The paired evolution also acquires its first nonzero boundary derivative at the next order, \(K+3\); that derivative has an explicit sign and a noncancelling leading term.

The [entry](../ENTRY.md) was read in full. The original retained source, all spins, full MWK remainder, and prescribed unit atom are kept. The final corollary transfers the same coefficient exponent to the existing source with the large integer gap multiplicity and finite denominator augmentation. The source concentration used below and the resulting real-window consequence are recorded in [radial-window-obstruction.md](radial-window-obstruction.md). No old certificate was rerun and no spectral truncation was introduced.

## Coefficient statement

Retain the fixed geometry and actual polynomials

$$
\begin{gathered}
\beta=\frac9{25},\quad \kappa=\frac3{20},\quad
c=\frac{51}{200},\quad d=\frac1{40},\quad
p_0=\frac{\beta-c}{d}=\frac{21}{5},\\
\lambda=\frac{227}{1000},\quad \rho=\frac1{10000},\quad
m=\lfloor\lambda a\rfloor,\quad K=\lfloor\rho a\rfloor,\quad
\Lambda=4\pi\beta a,\\
\xi(x)=\frac{x-c}{d},\quad
t(\xi)=\frac{c+d\xi}{\beta}-1,\quad
T_a(\xi)=\mathcal P_\Lambda(t(\xi))t(\xi)^K,\\
D_0=L_aQ_{m,a},\qquad D_a=T_aD_0,\qquad
n=m+\deg L_a+2K+68.
\end{gathered}
\tag{1}
$$

Write \(Q=Q_{m,a}\), \(W=W_{m,a}\), and

$$
\begin{gathered}
e_a=r_1-r_1^{\mathrm P},\qquad
r_j=\frac{\partial_\Lambda^j\widetilde v_{\beta a}}
{\widetilde v_{\beta a}},\\
\mathscr L_{D_a}f
=f-\frac{\Pi_n(D_af)}{D_a},\qquad
\mathcal R_{h,a}(\xi)
=\frac{\widetilde v_{ha}(a(c+d\xi))}
{v_{\beta a}(a(c+d\xi))}.
\end{gathered}
\tag{2}
$$

The projection is the unchanged ordinary Legendre projection on \([-1,1]\). Define the original signed retained-source functional

$$
\begin{aligned}
\sigma_>
&=\mathbf1_{E>\epsilon_0a}
\left(\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\delta_{(\kappa a,0)}\right),
\qquad \epsilon_0=10^{-3},\\
\mathcal S_a[f]
&=\sum_J\int v_{\beta a}(E)
f(\xi(E/a))\,d\sigma_{>,J}(E).
\end{aligned}
\tag{3}
$$

For a complex scale displacement \(s\) near zero, let

$$
\mathcal F_a(s)
=e^{4\pi\beta a}\,
\mathcal S_a[\mathscr L_{D_a}\mathcal R_{\beta+s,a}],
\qquad
c_{j,a}=[s^j]\mathcal F_a(s)
=e^{4\pi\beta a}\frac{(4\pi a)^j}{j!}
\mathcal S_a[\mathscr L_{D_a}r_j].
\tag{4}
$$

The derivative in \(r_j\) holds the physical energy fixed; the factor \((4\pi a)^j\) in (4) converts it to differentiation in \(h\).

Let \(\tau\) be the actual target-zero limit, and put

$$
\begin{aligned}
b(u)&=\sqrt{p_0-u},\qquad A_*=\sqrt{2p_0},\\
J_{\mathrm{edge}}
&=2\lambda\int_{-1}^1
\log\frac{A_*+b(u)}{b(u)}\,d\tau(u),\\
R_0&=4\pi\left[\sqrt\kappa+
\sqrt{\beta(\beta-\kappa)}\right],\\
R_{\mathrm{jet}}
&=R_0-J_{\mathrm{edge}}-\rho\log(\beta-\kappa).
\end{aligned}
\tag{5}
$$

Then the first unreproduced scalar order \(j_*=K+2\) obeys

$$
\boxed{
\lim_{a\to\infty}\frac1a\log|c_{K+2,a}|
=R_{\mathrm{jet}}>7.8849
>4\pi\sqrt\beta.
}
\tag{6}
$$

This normalization specifies the coefficient completely. Multiplying this coefficient by a displacement \(\delta^{K+2}\) adds \(\rho\log\delta\) to its rate. Changing the outside factor in (4) to the physical normalization \(e^{4\pi(\beta-\delta)a}\) adds a further \(-4\pi\delta\).

For the elementary numerical lower bound in (6), no numerical construction of \(\tau\) is needed. Since \(b(u)\ge\sqrt{p_0-1}\),

$$
\begin{aligned}
J_{\mathrm{edge}}
&\le
2\lambda\log
\frac{\sqrt{2p_0}+\sqrt{p_0-1}}{\sqrt{p_0-1}},\\
R_{\mathrm{jet}}
&\ge
4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
-2\lambda\log
\frac{\sqrt{2p_0}+\sqrt{p_0-1}}{\sqrt{p_0-1}}
-\rho\log(\beta-\kappa)\\
&=7.884957\ldots>7.8849.
\end{aligned}
\tag{7}
$$

The analogous bound \(b(u)\le\sqrt{p_0+1}\) gives \(R_{\mathrm{jet}}<7.95\). The actual exponent is close to \(7.92\), but only the explicit lower bound (7) is used.

## Actual edge potential

The limiting formula for \(Q(z)/Q(0)\) was previously established off \([p_0,\infty)\). It extends to \(z=p_0\):

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log\left|\frac{Q(p_0)}{Q(0)}\right|
=2\lambda\int_{-1}^1
\log\frac{b(u)}{\sqrt{p_0}+b(u)}\,d\tau(u).
}
\tag{8}
$$

Here is the endpoint justification. Distinguish the actual spectral nodes \(s_{\nu,a}\), which support the positive measure \(\mu_a\), from the \(m\) zeros \(\zeta_{j,a}\) of \(Q\). The accepted node geometry in [resolvent-sampling.md](resolvent-sampling.md) gives

$$
s_{1,a}-p_0\ge c_1a^{-2},\qquad
\#\{\nu:s_{\nu,a}\le p_0+\epsilon\}
\le C_1(a\sqrt\epsilon+1).
\tag{9}
$$

Every zero of \(Q\) exceeds \(s_{1,a}\). Moreover, between two consecutive zeros of \(Q\) there is a spectral node. Otherwise
\[
\int\frac{Q(p)^2}
{(p-\zeta_{j,a})(p-\zeta_{j+1,a})W(p)}\,d\mu_a(p)
\]
would be strictly positive, whereas orthogonality of \(Q\) makes it zero. Thus

$$
\zeta_{j,a}-p_0\ge c_1a^{-2},\qquad
N_a(\epsilon):=
\#\{j:\zeta_{j,a}\le p_0+\epsilon\}
\le C_2(a\sqrt\epsilon+1).
\tag{10}
$$

For \(0<\epsilon<1\), integration of this counting estimate gives

$$
\frac1m
\sum_{\zeta_{j,a}-p_0\le\epsilon}
\left|\log(\zeta_{j,a}-p_0)\right|
\le C\sqrt\epsilon(1+|\log\epsilon|)
+O\left(\frac{\log a}{a}\right).
\tag{11}
$$

Indeed the left side is
\[
\frac{|\log\epsilon|}{m}N_a(\epsilon)
+\frac1m\int_{c_1a^{-2}}^\epsilon\frac{N_a(t)}t\,dt
\]
when the interval is nonempty. This proves the required uniform logarithmic integrability.

The actual empirical denominator measures converge to \(\nu=\mathcal B_E\tau\). Its density has the same integrable inverse-square-root behavior at \(p_0\). The function
\(\log(1-p_0/p)\) is bounded away from that endpoint and tends to zero at infinity. Weak convergence together with (11) therefore passes this function to the limit. Taking the real limit \(z\uparrow p_0\) in the already established potential identifies that limit and proves (8).

Subtracting the off-spectrum formula at \(z=-p_0\) now gives

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log\left|\frac{Q(p_0)}{Q(-p_0)}\right|
=-J_{\mathrm{edge}}.
}
\tag{12}
$$

The relation to the actual Padé gain is exact:

$$
J_{\mathrm{edge}}
=\lambda g_{\mathrm{act}}
+\lambda\int_{-1}^1
\log\frac{p_0+u}{p_0-u}\,d\tau(u),
\qquad
g_{\mathrm{act}}
=\int_{-1}^1
\log\frac{A_*+b(u)}{A_*-b(u)}\,d\tau(u).
\tag{13}
$$

It follows by using \(A_*^2-b(u)^2=p_0+u\). The edge transfer consequently has approximately half the gain of the source-side Padé square.

## The edge Padé error has rate zero

Use the actual positive spectral integral

$$
I_a(z)=\int
\frac{Q(p)^2}{(p-z)W(p)}\,d\mu_a(p).
\tag{14}
$$

The support bound in (9) gives the polynomial comparison

$$
1\le\frac{I_a(p_0)}{I_a(0)}\le Ca^2.
\tag{15}
$$

This follows directly by comparing \(p/(p-p_0)\) on the full positive support. No limiting density is substituted into (14).

At zero, the accepted constrained-norm comparison and its exact continuous expression give

$$
\lim_{a\to\infty}\frac1a
\log\frac{I_a(0)}{Q(0)^2}
=-4\lambda\int_{-1}^1
\log(\sqrt{p_0}+b(u))\,d\tau(u).
\tag{16}
$$

Also

$$
\lim_{a\to\infty}\frac1a\log W(p_0)
=4\lambda\int_{-1}^1\log b(u)\,d\tau(u).
\tag{17}
$$

Since \(q_a-p_0\to72/5>0\), the exact positive square

$$
e_a(p_0)=
\frac{q_a-p_0}{4\pi a}
\frac{W(p_0)}{Q(p_0)^2}I_a(p_0)
\tag{18}
$$

is strictly positive. Combining (8) and (15)–(18) cancels all limiting logarithmic terms:

$$
\boxed{
\lim_{a\to\infty}\frac1a\log e_a(p_0)=0.
}
\tag{19}
$$

Thus an exponentially small source-side Padé error cannot be assigned to its value at the spectral edge.

All finite exceptional factors used at this endpoint have zero exponential rate. More strongly, \(L_a(p_0)\) is bounded above and below by positive constants. Its nonreal roots lie outside \(|E-\beta a|\le2\beta a/3\), by [wide-zero.md](wide-zero.md), and inside \(|E-\beta a|<2\beta a\), by [real-zero.md](real-zero.md). The other two roots stay near the origin. Their scaled distances from \(E=\beta a\) therefore have fixed positive lower and upper bounds, and the degree is at most \(68\).

## The two positive squares do not cancel

For the target orthogonality weight

$$
\omega_a(u)
=\frac{L_a(u)(q_a-u)I_a(u)}{|Q(u)|}>0,
\tag{20}
$$

\(W\) is monic orthogonal of degree \(L=2m+1\). Define

$$
\mathcal I_a(p_0)
=\int_{-1}^1\frac{D_0(u)e_a(u)}{u-p_0}\,du.
\tag{21}
$$

The exact target-square identity is

$$
\mathcal I_a(p_0)
=\frac{(-1)^{m+1}}{4\pi a\,W(p_0)}
\int_{-1}^1\frac{W(u)^2\omega_a(u)}{p_0-u}\,du.
\tag{22}
$$

Monic Chebyshev extremality for the \(L^2(\omega_a)\) norm gives

$$
\int_{-1}^1W(u)^2\omega_a(u)\,du
\le 2^{2-2L}\int_{-1}^1\omega_a(u)\,du.
\tag{23}
$$

On the target, \(I_a(u)\le I_a(p_0)\) and
\(|Q(u)|\ge|Q(p_0)|\), while the remaining weight factor is uniformly bounded. Dividing (22), bounded by (23), by (18) times \(|D_0(p_0)|\) gives

$$
\boxed{
\frac{|\mathcal I_a(p_0)|}
{e_a(p_0)|D_0(p_0)|}
\le\operatorname{poly}(a)
\left[\frac1{2(p_0-1)}\right]^{2L}.
}
\tag{24}
$$

This bound concerns the actual target weight; it uses no replacement of its zero distribution.

For the Legendre projection kernel \(K_n\), let

$$
\mathcal K_n(p,\xi)
=\frac1{\xi-p}
-\Pi_n\!\left(\frac1{\,\cdot-p}\right)(\xi).
\tag{25}
$$

Use \(P_n\) for the ordinary Legendre polynomial and \(Q_n^{\mathrm{Leg}}\) for the Legendre function of the second kind. The exact formula is

$$
\mathcal K_n(p,\xi)
=\frac{n+1}{\xi-p}
\left[P_{n+1}(\xi)Q_n^{\mathrm{Leg}}(p)
-P_n(\xi)Q_{n+1}^{\mathrm{Leg}}(p)\right].
\tag{26}
$$

For \(p=p_0>1\) and every retained source point \(\xi<-1\), the two terms have the same sign after using \(P_j(\xi)=(-1)^jP_j(-\xi)\). Thus \(\mathcal K_n(p_0,\xi)\) has the fixed sign \((-1)^n\), and its magnitude has no parity cancellation.

Write \(g_0=\operatorname{arcosh}p_0\). The fixed-argument Legendre estimates, uniform on the compact retained source, give

$$
\frac{|K_n(\xi,p_0)|}{|\mathcal K_n(p_0,\xi)|}
\le\operatorname{poly}(a)e^{2ng_0}.
\tag{27}
$$

Combining (24) and (27), and using \(n/a\to\lambda+2\rho\), gives

$$
\frac{|K_n(\xi,p_0)\mathcal I_a(p_0)|}
{|\mathcal K_n(p_0,\xi)|e_a(p_0)|D_0(p_0)|}
\le e^{-(\nu+o(1))a},
\qquad
\nu=4\lambda\log[2(p_0-1)]-2(\lambda+2\rho)g_0
>0.72.
\tag{28}
$$

In particular \(e^{-.71a}\) is a valid eventual upper bound. This is a pointwise comparison throughout the retained source, so it persists after integration against the total variation of that source.

## Complete scalar coefficient

The exact jet calculation in [radial-paired-evolution.md](radial-paired-evolution.md) gives, for \(j_*=K+2\),

$$
\begin{aligned}
\mathscr L_{D_a}r_{j_*}
&=\frac1{T_a}\left[
B_{*,a}e_a+\chi_a\mathscr L_{D_0}H_{p_0}\right],\\
H_{p_0}(\xi)
&=\frac{r_1(\xi)-r_1(p_0)}{\xi-p_0},\\
\chi_a
&=\frac{\beta}{d}\mathcal P_\Lambda(0)
\frac{(35)_{K+1}}{\Lambda^{K+1}},\\
T_ab_{j_*}
&=B_{*,a}+\frac{\chi_a}{\xi-p_0}.
\end{aligned}
\tag{29}
$$

Here \(b_j\) is the coefficient of \(r_1\) in \(r_j=a_j+b_jr_1\). The divided difference is exactly

$$
\mathscr L_{D_0}H_{p_0}(\xi)
=\frac{e_a(\xi)}{\xi-p_0}
-e_a(p_0)\frac{D_0(p_0)}{D_0(\xi)}
\mathcal K_n(p_0,\xi)
-\frac{K_n(\xi,p_0)}{D_0(\xi)}\mathcal I_a(p_0).
\tag{30}
$$

The endpoint term in (30) has fixed sign throughout the retained source, apart from the source measure itself. Its complete signed-source integral has the same exponential rate as its positive leading MWK part. The source concentration lemma in [radial-window-obstruction.md](radial-window-obstruction.md) places that mass at \(x=\kappa\); the full signed remainder and unit atom have strictly smaller rates. Equations (12) and (19), together with

$$
\lim_{a\to\infty}\frac1a
\log|\mathcal K_n(p_0,-p_0)|=0,
\tag{31}
$$

therefore give

$$
\lim_{a\to\infty}\frac1a\log
\left|
e^{4\pi\beta a}\,
\mathcal S_a\!\left[
\frac{e_a(p_0)D_0(p_0)}
{T_aD_0}\mathcal K_n(p_0,\,\cdot)
\right]\right|
=R_0-J_{\mathrm{edge}}
-\rho\log(1-\kappa/\beta).
\tag{32}
$$

For (31), the two conformal radii agree, and (26) reads
\[
\mathcal K_n(p_0,-p_0)
=(-1)^n\frac{n+1}{2p_0}
\left[
P_{n+1}(p_0)Q_n^{\mathrm{Leg}}(p_0)
+P_n(p_0)Q_{n+1}^{\mathrm{Leg}}(p_0)
\right].
\]
Both products are positive and have rate zero.

The Taylor factor has the exact rate

$$
\lim_{a\to\infty}\frac1a
\log\left|
\frac{(4\pi a)^{K+2}}{(K+2)!}\chi_a
\right|
=-\rho\log\beta.
\tag{33}
$$

Indeed \((35)_{K+1}/(K+2)!\) is only polynomial in \(K\), and \(\mathcal P_\Lambda(0)\to-1\). Combining (32) and (33) yields the exponent in (5).

There are three remaining contributions to check before this proves (6). First, the last term of (30) is exponentially smaller by (28), also after the complete source integration.

Second, the accepted complete-source Padé estimate has the absolute form

$$
e^{4\pi\beta a}\sum_J\int
v_{\beta a}(E)|e_a(\xi(E/a))|
\,d|\sigma_{>,J}|(E)
\le e^{(R_{\mathrm{act}}+o(1))a},
\qquad R_{\mathrm{act}}<7.519653.
\tag{34}
$$

The leading MWK part is positive, while the already controlled signed remainder and unit atom were estimated in absolute value. Multiplication by the fixed source factor \(|\xi-p_0|^{-1}\), by \(T_a^{-1}\), and by the scalar factor in (33) bounds the first term of (30), with its coefficient from (29), by the rate

$$
R_{\mathrm{act}}-\rho\log(\beta-\kappa)<7.52.
\tag{35}
$$

Finally the polynomial term \(B_{*,a}e_a/T_a\) is also smaller. The accepted analytic bound from [fixed-radial-window.md](fixed-radial-window.md) is

$$
|b(\Delta,E)|\le C_*e^{8|\Delta|},
\qquad |\Delta|\le a/1000,\qquad
E/a\in[\epsilon_0,\kappa],
\quad
b(\Delta,E)=\sum_{j\ge0}\frac{\Delta^j}{j!}b_j(E).
\tag{36}
$$

Apply Cauchy at radius \(j_*/8\), which lies in that disk. It gives

$$
\frac{(4\pi a)^{j_*}}{j_*!}|b_{j_*}(E)|
\le C_*
\left(\frac{32\pi e\,a}{j_*}\right)^{j_*}
=e^{(\sigma+o(1))a},
\qquad
\sigma=\rho\log\frac{32\pi e}{\rho}<.00149.
\tag{37}
$$

By the last equation of (29),
\[
\frac{B_{*,a}}{T_a}
=b_{j_*}-\frac{\chi_a}{T_a(\xi)(\xi-p_0)}.
\]
After multiplication by \((4\pi a)^{j_*}/j_*!\), the subtracted term has uniform source rate at most \(-\rho\log(\beta-\kappa)<.000157\). Therefore (34) bounds the complete polynomial contribution by

$$
R_{\mathrm{act}}+\sigma<7.522.
\tag{38}
$$

All three bounds are strictly below (7). The endpoint contribution cannot cancel inside this complete Taylor coefficient. This proves (6).

## First paired boundary derivative

The paired evolution uses

$$
\mathbf F_h=\frac{D_a C_hZ_h^I}{v_{\beta a}},
\qquad
\mathfrak b_h=\langle F_{h,1},\phi_\ell\rangle_{L^2(-1,1)},
\qquad
\ell=n-33=m+\deg L_a+2K+35,
\tag{39}
$$

where \(\phi_\ell=\sqrt{(2\ell+1)/2}\,P_\ell\). Derivatives in this section are in the parameter \(\lambda_h=4\pi ha\), evaluated at \(\lambda_h=\Lambda\). They satisfy

$$
\boxed{
\mathfrak b_\beta^{(j)}=0\quad(0\le j\le K+2),\qquad
\mathfrak b_\beta^{(K+3)}
=-\frac{\chi_a}{2}e_a(p_0)D_0(p_0)C_\ell(p_0)
\left[1+O(e^{-.71a})\right]\ne0,
}
\tag{40}
$$

where

$$
C_\ell(p)=\int_{-1}^1\frac{\phi_\ell(u)}{u-p}\,du
=-2\sqrt{\frac{2\ell+1}{2}}Q_\ell^{\mathrm{Leg}}(p)<0.
\tag{41}
$$

In particular the sign of the first nonzero derivative is \((-1)^{m+1}\).

To obtain its residue, write
\[
\frac{\partial_\Lambda^j(C_\Lambda Z_{\Lambda,1}^I)}
{v_{\beta a}}=A_j+B_jr_1,\qquad
u=\lambda_h-4\pi E=-\lambda_h t_h.
\]
The first component of the second Bessel solution has leading term
\[
C_{\lambda_h}\frac{K_{33}(\sqrt{\lambda_hu})}
{(\lambda_hu)^{33/2}}
=c_1(\lambda_h)u^{-33}+\cdots,
\]
whereas the full second window is
\(-66c_1(\lambda_h)u^{-34}+\cdots\). Their cross-product formula consequently yields

$$
B_j(t)
=\frac12(35)_{j-2}(\Lambda t)^{2-j}
+O(t^{3-j}),\qquad j\ge2.
\tag{42}
$$

The factor follows from
\((33)_j/(34\cdot66)=\tfrac12(35)_{j-2}\). The first uncancelled turning pole of \(T_aB_j\) is thus at \(j=K+3\), with residue \(\chi_a/2\). The residue of \(T_aA_j\) is its negative times \(r_1(p_0)\), because the physical component is regular there.

For completeness, the component recurrence beginning with row \((1,0)\) has growth degrees \((\lfloor j/2\rfloor,\lceil j/2\rceil)\). Inverting the original rows \(U_0,U_1\) gives

$$
A_j=O(t^{\lfloor j/2\rfloor-33}),\qquad
B_j=O(t^{\lceil j/2\rceil-34}).
\tag{43}
$$

The polynomial parts of \(T_aA_j,T_aB_j\) therefore have degrees at most \(K+35+\lfloor j/2\rfloor\) and \(K+34+\lceil j/2\rceil\). Replacing \(r_1\) by \(r_1^{\mathrm P}\) gives a polynomial of degree at most
\[
m+\deg L_a+K+35+\lceil j/2\rceil<\ell
\]
for \(j\le K+3\) and \(K\ge5\). The remaining polynomial multiplier of \(D_0e_a\) is orthogonal to \(\phi_\ell\), since its total degree is at most \(2m\) for the fixed degree choices.

All earlier derivatives consequently vanish. At \(j=K+3\) the surviving divided difference gives the exact identity

$$
\mathfrak b_\beta^{(K+3)}
=\frac{\chi_a}{2}
\left[
\phi_\ell(p_0)\mathcal I_a(p_0)
-e_a(p_0)D_0(p_0)C_\ell(p_0)
\right].
\tag{44}
$$

The ratio \(\phi_\ell(p_0)/|C_\ell(p_0)|\) has rate \(2(\lambda+2\rho)g_0\). Equation (24) therefore bounds the first term in the bracket relative to the second by the same \(e^{-.71a}\) factor as in (28), proving (40).

One normalization independent of the arbitrary scalar normalization of \(Q\) is

$$
\begin{aligned}
\lim_{a\to\infty}\frac1a\log
\left|
\frac{(4\pi a)^{K+3}}{(K+3)!}
\frac{\mathfrak b_\beta^{(K+3)}}{Q(0)}
\right|
={}&-\rho\log\beta-(\lambda+2\rho)g_0\\
&+2\lambda\int_{-1}^1
\log\frac{b(u)}{\sqrt{p_0}+b(u)}\,d\tau(u).
\end{aligned}
\tag{45}
$$

The first forced boundary derivative is thus a definite property of the actual physical initial state. The scalar coefficient theorem (6), combined with polynomial truncation and endpoint Markov inequalities in the companion note, is what converts this local mechanism into a statement about real radial windows.

## The modified source has the same coefficient exponent

Use exactly the source and augmentation from [augmented-source-module.md](augmented-source-module.md):

$$
\begin{gathered}
A_a(\xi)=(c+d\xi)\mathcal P_\Lambda(t(\xi)),\qquad
\widetilde D_0=A_aD_0,\qquad
\widetilde D=T_a\widetilde D_0=A_aD_a,\qquad
\widetilde n=n+140,\\
\sigma_{M,>}
=\mathbf1_{E>\epsilon_0a}
\left(\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-M(a)\delta_{(\kappa a,0)}\right),\\
\mathcal S_{M,a}[f]
=\sum_J\int v_{\beta a}(E)f(\xi(E/a))
\,d\sigma_{M,>,J}(E).
\end{gathered}
\tag{46}
$$

Here \(M(a)\) is the already selected integer that cancels the scalar cut, with the sharper established bound

$$
M(a)\asymp a^{-1}e^{4\pi\sqrt\kappa\,a}
\tag{47}
$$

from [large-multiplicity-derivative.md](large-multiplicity-derivative.md). Define the corresponding complete raw response and Taylor coefficient by

$$
\begin{aligned}
\widetilde{\mathcal F}_a(s)
&=e^{4\pi\beta a}
\mathcal S_{M,a}[
\mathscr L_{\widetilde D}\mathcal R_{\beta+s,a}],\\
\widetilde c_{j,a}
&=[s^j]\widetilde{\mathcal F}_a(s)
=e^{4\pi\beta a}\frac{(4\pi a)^j}{j!}
\mathcal S_{M,a}[\mathscr L_{\widetilde D}r_j],
\end{aligned}
\tag{48}
$$

where \(\mathscr L_{\widetilde D}\) uses projection degree \(\widetilde n\). Then

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log|\widetilde c_{K+2,a}|
=R_{\mathrm{jet}}>7.8849.
}
\tag{49}
$$

The transfer is exact at the level of the projection identities. The finite multiplier has degree at most \(69\), and
\[
A_a(p_0)=\beta\mathcal P_\Lambda(0)\longrightarrow-\beta\ne0.
\]
It therefore does not remove the first turning pole in (29). The existing augmentation budget gives

$$
\widetilde n+\deg A_a+(2K+67)
\le m+\deg L_a+4K+344\le2m
\tag{50}
$$

eventually. The polynomial parts in (29) are reproduced, and their \(e_a\) multiples are annihilated by the enlarged projection. Consequently (29) holds with
\(\mathscr L_{D_a}\), \(\mathscr L_{D_0}\) replaced by
\(\mathscr L_{\widetilde D}\), \(\mathscr L_{\widetilde D_0}\).

The new target Cauchy integral is particularly simple:

$$
\widetilde{\mathcal I}_a(p_0)
:=\int_{-1}^1
\frac{A_a(u)D_0(u)e_a(u)}{u-p_0}\,du
=A_a(p_0)\mathcal I_a(p_0).
\tag{51}
$$

Subtract \(A_a(p_0)\) before dividing by \(u-p_0\); the remaining multiplier is a polynomial of degree at most \(68\), killed by the original orthogonality of \(D_0e_a\). In particular,

$$
\frac{|\widetilde{\mathcal I}_a(p_0)|}
{e_a(p_0)|\widetilde D_0(p_0)|}
=\frac{|\mathcal I_a(p_0)|}
{e_a(p_0)|D_0(p_0)|}.
\tag{52}
$$

Thus the target-square suppression (28) is unchanged. The fixed increase in Legendre degree changes no exponential rate. The endpoint source kernel acquires the factor \(A_a(p_0)/A_a(\xi)\), which has zero exponential rate, fixed positive sign on the retained source, and bounded physical logarithmic derivative there.

It remains to retain the large atom when applying the source concentration result. That endpoint kernel is comparable to its endpoint value on the fixed physical interval \(\kappa a-1\le E\le\kappa a\). The leading MWK contribution occupies order \(\sqrt a\) integer-spin rows with comparable positive density on that interval. Equation (47) therefore makes the large negative atom smaller than this full positive contribution by \(O(a^{-1/2})\). The same comparison was proved for the derivative source in [large-multiplicity-derivative.md](large-multiplicity-derivative.md); the source lemma in [radial-window-obstruction.md](radial-window-obstruction.md) supplies the requisite endpoint comparison for the present kernel. The full MWK remainder still has an exponential deficit.

Accordingly the modified endpoint contribution has exactly the rate (32). The absolute Padé source bound (34) also remains valid with \(\sigma_{M,>}\), because (47) times the actual endpoint Padé error has rate \(R_{\mathrm{act}}\). The polynomial term and the other divided-difference term retain (35) and (38). These observations prove (49) for the actual prescribed large multiplicity; the atom is not replaced by a free or negligible exponential parameter.
