# A prescribed logarithmic thermal family

Date: 2026-09-23. The fixed-family construction in [three thermal correction](three-thermal-correction.md) extends to the prescribed schedule
\[
p(a)=\lfloor\log\log a\rfloor
\]
for all sufficiently large a, with natural logarithms. The total relative reserve-cost rate remains strictly below \(-1/20\). This is a quantitative growth law, although no numerical onset is claimed. It follows from uniform analytic estimates and a finite-box determinant lower bound, rather than substituting a growing p into a fixed-p asymptotic.

The main conditioning estimate is deliberately coarse:
\[
\|\widehat M_{p,a}^{-1}\|_{\infty\to\infty}
\le a^{p(p-1)/2}\exp\{C p^2\log(p+2)\}.
\tag{1}
\]
Here and below C denotes a positive constant that may increase between estimates but is independent of a, p, the prior optimizer and the target. For the prescribed schedule the logarithm of (1) is \(o(a)\). The sharper fixed-p power \(a^{p-1}\) is unnecessary.

## Exact construction and statement

Use the actual attained reserve-weighted ordinary-plus-g profile \(f_a=n_a+r_a\) from [weighted rank cost](weighted-rank-cost.md), at
\[
\theta=\frac{18}{25},\quad L=\lfloor\theta a\rfloor,\quad
N=L+1,\quad C_{\rm cut}=\frac a4,\quad
\alpha=\frac{2001}{10000},\quad v=\frac{2499}{10000},
\quad \Delta=v-\alpha,\quad m=\frac9{40}.
\]
Fix in advance a real target \(s(a)\) with
\[
\limsup_{a\to\infty}a^{-1}\log(1+|s(a)|)=0.
\]
Take \(p=p(a)\ge1\), \(K=N+p\), and
\[
l=\alpha a,\quad u=va,\quad d=\Delta a,\quad I=(l,u),
\quad \sigma=\frac{4\pi}{\sqrt v+\sqrt\alpha},
\]
\[
W(E)=e^{\sigma(E-l)}[(E-l)(u-E)]^K,\qquad
Z=d^KK!,\qquad p_j(E)=D_E^jW(E).
\]
For \(g(E)=\sqrt E\), put
\[
G_j=\int_Ig p_j\,dE<0,\quad
\rho_r=\frac{G_{N+r}}{G_N},\quad
h_r(E)=\frac{p_{N+r}(E)-\rho_rp_N(E)}Z\mathbf1_I(E),
\quad 1\le r\le p.
\tag{2}
\]
Every derivative used has order at most K. The endpoint vanishing order K removes the integration-by-parts boundary terms and the possible endpoint atoms in the derivatives of the zero extension. Thus every \(h_r\) annihilates ordinary polynomials through degree L and g. Also,
\[
0<\rho_r\le l^{-r}\prod_{j=0}^{r-1}(N+j-\tfrac12)\le C^r.
\]

Use the physical value-one windows \(w_{\nu,C_{\rm cut}}\). On the scalar shell their entire interior expression is
\[
w_\nu(E)=\frac{P_\nu(X)-Q_{\nu+1}(X)}{d_\nu},\qquad
P_j(X)=X^{j/2}I_j(\pi a\sqrt X),\quad
Q_j(X)=X^{-j/2}I_j(\pi a\sqrt X),
\]
\[
X=1-4E/a,\qquad d_\nu=I_\nu(\pi a)-I_{\nu+1}(\pi a)>0.
\]
The P/Q series specify the entire continuations. The physical window retains its compact-seed cutoff above \(C_{\rm cut}\).

For \(0\le i<p\), define the actual defects and response matrix
\[
\mathfrak d_i=\langle w_{32+i,C_{\rm cut}},f_a\rangle+s(a),
\qquad
M_{ir}=\int_Iw_{32+i}(E)h_r(E)\,dE.
\]
The exact correction, once invertibility is proved, is
\[
\beta=-M^{-1}\mathfrak d,\qquad
(t_a)_0(E)=E\sum_{r=1}^p\beta_rh_r(E),\qquad
(t_a)_J=0\quad(J\ne0).
\tag{3}
\]
The factor E is required by the scalar reference measure \(d\omega_0=dE/E\). All value-one source pairings are ordinary absolutely convergent pairings: the actual source numerator is \(O(E)\) at the scalar origin, where \(w_\nu(0)=1\).

**Theorem.** For every sufficiently large a, the matrix in (3) is invertible. Uniformly over the prior attained optimizer, its exact correction preserves all ordinary degree-L row equations and g, satisfies
\[
\langle w_{32+i,C_{\rm cut}},n_a+r_a+t_a\rangle=-s(a)
\quad(0\le i<p(a)),
\tag{4}
\]
and obeys
\[
\boxed{
\limsup_{a\to\infty}a^{-1}
\log\|(r_a+t_a)/H_a\|_\infty<-\frac1{20}.
}
\tag{5}
\]
The schedule is chosen in advance and does not depend on fixed-p onset scales. The eventual onset in (5) may depend on the chosen subexponential target.

## Uniform analytic thermal amplitude

All estimates through the conditioning argument hold simultaneously for integers
\[
1\le p\le\log\log a
\]
once a exceeds one absolute threshold. In particular \(N>p+32\).

The exact high-derivative identity is
\[
V_{\nu,N}(E):=-(-1)^Nw_\nu^{(N)}(E)
=\frac{(2\pi)^N}{d_\nu}
[Q_{N+\nu+1}(X)-Q_{N-\nu}(X)].
\tag{6}
\]
Set \(\eta=N/a\), and write
\[
D_\eta(X)=\sqrt{\eta^2+\pi^2X},\quad
q_\eta(X)=\frac{\pi}{\eta+D_\eta(X)},\quad
F_\eta(X)=D_\eta(X)+\eta\log q_\eta(X),
\]
\[
\mathcal A_\nu(q)=\frac{q^{\nu+1}-q^{-\nu}}{2\nu+1}.
\]
On the full real scalar shell \(X\in[1-4v,1-4\alpha]\), \(\eta\) is near \(\theta\) and \(5/4<q_\eta<3\). Consequently
\[
V_{\nu,N}(ax)
=(2\pi)^N a\,2\pi^{3/2}D_\eta(1-4x)^{-1/2}
\mathcal A_\nu(q_\eta(1-4x))
e^{a(F_\eta(1-4x)-\pi)}
\left[1+O\left(\frac{(\nu+1)^2}{a}\right)\right]>0
\tag{7}
\]
uniformly for \(32\le\nu\le31+p\). In particular these measures are positive for the growing family.

Here are the uniform inputs, including the complex control needed later. The exact normalizer identity in [weighted angular matrix](weighted-angular-matrix.md), equations (32)–(33), gives
\[
d_\nu(\pi a)
=\frac{(\nu+1/2)e^{\pi a}}{\sqrt{2\pi}(\pi a)^{3/2}}
(1+\varepsilon_{\nu,a}),\qquad
-\frac{(\nu-1/2)(\nu+3/2)}{2\pi a}
\le\varepsilon_{\nu,a}\le0.
\tag{8}
\]
This controls the cancellation in \(I_\nu-I_{\nu+1}\) directly.

The uniform large-order expansion [DLMF 10.41.3 and §10.41(iii)](https://dlmf.nist.gov/10.41#iii), checked on 2026-09-23, gives
\[
Q_N(X)=\frac{e^{aF_\eta(X)}}{\sqrt{2\pi aD_\eta(X)}}[1+O(a^{-1})].
\]
It holds on a fixed complex neighborhood of the thermal saddle after choosing the branches continued from positive X and keeping \(X,\sqrt X,D_\eta,q_\eta\) away from their branch and zero sets. Since
\[
\partial_\eta F_\eta=\log q_\eta,\qquad
\partial_\eta^2F_\eta=-1/D_\eta,
\]
Taylor's theorem there gives, uniformly for \(|c|\le p+32\),
\[
Q_{N+c}(X)=
\frac{e^{aF_\eta(X)}q_\eta(X)^c}
{\sqrt{2\pi aD_\eta(X)}}
\left[1+O\left(\frac{(|c|+1)^2}{a}\right)\right].
\tag{9}
\]
The square-shift remainder is controlled independently of p. On a sufficiently small fixed complex neighborhood, \(|q_\eta|\ge q_*>1\). Hence
\[
|1-q_\eta^{-2\nu-1}|\ge1-q_*^{-65}>0
\]
for every \(\nu\ge32\). The two terms in (6) therefore have uniformly bounded relative cancellation. Equations (8)–(9) imply (7) and its analytic version.

Choose fixed separated real intervals \(J_t,J_g\Subset(\alpha,v)\) around the limiting thermal and g saddles, respectively. They and fixed complex neighborhoods will be narrowed below, independently of p and a. Put
\[
R_{i,a}(x)=\frac{V_{32+i,N}(ax)}{V_{32,N}(ax)},\qquad
h_{i,a}(x)=
\frac{\mathcal A_{32+i}(q_\eta(1-4x))}
{\mathcal A_{32}(q_\eta(1-4x))},
\qquad R_{0,a}=h_{0,a}=1.
\]
The denominator amplitude is nonzero on the chosen complex neighborhood. For some fixed radius \(r_*>0\), Cauchy's inequality on nested neighborhoods gives
\[
\boxed{
\frac{|\partial_x^k(R_{i,a}-h_{i,a})(x)|}{k!}
\le a^{-1}e^{Cp}r_*^{-k},\qquad
\frac{|\partial_x^kh_{i,a}(x)|}{k!}
\le e^{Cp}r_*^{-k}
}
\tag{10}
\]
for \(x\in J_t\), \(0\le i<p\), \(0\le k<p\). On the whole real shell one also has
\[
e^{-Cp}\le R_{i,a}(x)\le e^{Cp}.
\tag{11}
\]
The parameter \(\eta=N/a\) is retained in \(h_{i,a}\); no growing derivative of an unspecified limiting remainder is used.

## Exact radial feature and saddle localization

Let \(\Pi(x)=(x-\alpha)(v-x)\), \(k_a=K/a\), and
\[
b_a(x)=\sigma+k_a[(x-\alpha)^{-1}-(v-x)^{-1}].
\]
Define \(f_{0,a}=1\), \(f_{r+1,a}=b_af_{r,a}+a^{-1}f'_{r,a}\). These are exactly \(W^{(r)}(ax)/W(ax)\). Their generating identity is
\[
\sum_{r\ge0}f_{r,a}(x)\frac{z^r}{r!}
=\frac{W(ax+z)}{W(ax)}
=e^{\sigma z}
\left(1+\frac z{a(x-\alpha)}\right)^K
\left(1-\frac z{a(v-x)}\right)^K.
\tag{12}
\]
On fixed complex neighborhoods of \(J_t\cup J_g\), the right side is
\[
e^{b_a(x)z}\left[1+O\left(\frac{|z|^2}{a}\right)\right]
\]
on \(|z|=r\le p\), with absolute majorant \(e^{Cr}\). Cauchy's coefficient bound and \(r!\le C\sqrt r(r/e)^r\) show
\[
\sup|f_{r,a}-b_a^r|\le a^{-1}e^{Cp},\qquad
\sup|f_{r,a}|+\sup|b_a^r|\le e^{Cp}\quad(0\le r\le p).
\tag{13}
\]
A second fixed-radius Cauchy estimate supplies the corresponding normalized derivative bounds through order \(p-1\), with an additional factor \(r_*^{-j}\). This treats all growing feature orders before taking a small determinant.

For endpoint control, exact Leibniz and \((K)_{\underline j}\le K^j\) instead give the real bound
\[
|f_{r,a}(x)|
\le\left[\sigma+\frac{k_a}{x-\alpha}+\frac{k_a}{v-x}\right]^r
\le\left(\frac C{\Pi(x)}\right)^r
\quad(\alpha<x<v,\ 0\le r\le p).
\tag{14}
\]

Define positive probabilities
\[
T_i=\int_IWV_{32+i,N}\,dE,\qquad
d\mu_i=T_i^{-1}WV_{32+i,N}\,dE,
\]
\[
T_g=\int_IW|(-1)^Ng^{(N)}|\,dE,\qquad
d\mu_g=T_g^{-1}W|(-1)^Ng^{(N)}|\,dE.
\]
We use their pushforwards under \(x=E/a\), and write \(\mu=\mu_0\). The exact phases of \(\mu,\mu_g\), up to positive smooth amplitudes with uniform upper and lower bounds, are
\[
\Phi_a(x)=\sigma(x-\alpha)+k_a\log\Pi(x)
+F_\eta(1-4x)-\pi,
\]
\[
\Phi_{g,a}(x)=\sigma(x-\alpha)+k_a\log\Pi(x)-\eta\log x.
\tag{15}
\]
The base thermal order here is always 32. Both phases have uniformly strictly concave maxima \(x_{t,a}\), \(x_{g,a}\) in the fixed intervals \(J_t,J_g\). This follows from the concavity proof in [two thermal correction](two-thermal-correction.md), equations (21)–(24), uniformly for \((\eta,k_a)\) in a fixed small neighborhood of \((\theta,\theta)\). Their limiting equations give
\[
b(x_t)>15/2,\qquad b(x_g)<15/4,\qquad b'<0.
\]
We can therefore choose the intervals and an absolute \(c>0\) so that
\[
b_a(x)-b_a(z)\ge c,\qquad -b'_a(x)\ge c
\quad(x\in J_t,\ z\in J_g).
\tag{16}
\]
In particular \(J_t\) lies to the left of \(J_g\).

The elementary one-dimensional Laplace bounds are uniform:
\[
\frac{d\mu}{dx}\ge c\sqrt a
\quad\text{when }|x-x_{t,a}|\le c/\sqrt a,
\qquad \mu_g(J_g)\ge\frac12.
\tag{17}
\]
Outside the corresponding fixed intervals, either normalized measure has mass at most \(Ce^{-ca}\). We also need the same assertion after multiplication by \(\Pi^{-p}\). This replaces the weight exponent K by \(K-p=N\). Its phase has the same uniformly concave structure; the saddle moves by \(O(p/a)\), and its normalized integral relative to the original measure is at most \(e^{Cp}\). Indeed the derivative of the maximal phase with respect to \(k_a\) is \(\log\Pi\) evaluated at a uniformly interior saddle, hence bounded. Uniform Laplace upper and lower bounds then give
\[
\int\Pi^{-p}\,d\mu,\ \int\Pi^{-p}\,d\mu_g\le e^{Cp},
\]
\[
\int_{J_t^c}\Pi^{-p}\,d\mu,\
\int_{J_g^c}\Pi^{-p}\,d\mu_g\le e^{-ca+Cp}.
\tag{18}
\]
Endpoint singularities therefore do not spoil the fixed phase gap.

## Uniform divided alternant

Write \(s_p=p(p-1)/2\) and
\(\Delta_p(x)=\prod_{j<k}(x_k-x_j)\). For ordered thermal nodes in \(J_t\), let
\[
t_j=\log q_\eta(1-4x_j)>0,\quad
\lambda_i=\frac{65}{2}+i,\quad
F_i(t)=\frac{\sinh(\lambda_it)}{\lambda_i}.
\]
Then \(h_{i,a}=F_i/F_0\) and \(t'(x)>c>0\). The positive series
\[
F_i(t)=\sum_{k\ge0}\frac{\lambda_i^{2k}t^{2k+1}}{(2k+1)!}
\]
has a Cauchy–Binet evaluation determinant with every generalized Vandermonde term positive. Keeping only the indices \(k=0,\ldots,p-1\) proves the finite-node inequality
\[
\det[h_{i,a}(x_j)]_{i=0}^{p-1}{}_{j=1}^p
\ge
\frac{\prod_{i<j}(\lambda_j^2-\lambda_i^2)}
{\prod_{k=0}^{p-1}(2k+1)!}
\prod_{j=1}^p\frac{t_j}{F_0(t_j)}
\prod_{j<k}(t_k^2-t_j^2).
\]
The generalized Vandermonde positivity is proved in three thermal correction, equation (27); it applies to each finite truncation, followed by convergence of the positive series. Since all t-nodes lie in a fixed positive interval, division by \(\Delta_p\) gives
\[
\boxed{
\frac{\det[h_{i,a}(x_j)]}{\Delta_p(x)}
\ge \exp\{-Cp^2\log(p+2)\}.
}
\tag{19}
\]
The estimate extends continuously to coincident nodes. We used only
\(\prod_{i<j}(\lambda_j^2-\lambda_i^2)\ge1\) and
\(\prod_{k<p}(2k+1)!\le(2p)^{p(p+1)}\).

To compare the exact alternant, perform Newton divided-difference column operations. After division by \(\Delta_p\), every entry is a divided difference of order at most \(p-1\). The Hermite–Genocchi formula bounds it by the supremum of \(|f^{(j)}|/j!\) on the node interval. Equations (10) thus give entry bounds \(e^{Cp}\) and entrywise error \(a^{-1}e^{Cp}\). Expanding the determinant difference one column at a time gives
\[
\left|
\frac{\det[R_{i,a}(x_j)]-\det[h_{i,a}(x_j)]}{\Delta_p(x)}
\right|\le a^{-1}e^{Cp^2}.
\tag{20}
\]
In particular, once \(a^{-1}e^{Cp^2\log(p+2)}\) is small, the exact first quotient is positive and at least half the lower bound (19), uniformly throughout \(J_t^p\).

For the second alternant, use
\(\mathcal F_a=(1,f_{1,a},\ldots,f_{p,a})\), and divide only its p thermal rows by their Vandermonde. The same divided-difference argument, now using (13), compares it with the powers \((1,b_a,\ldots,b_a^p)\) with error at most \(a^{-1}e^{Cp^2}\). The latter quotient is exactly
\[
\prod_{j=1}^p[b_a(x_j)-b_a(z)]
\prod_{j<k}\frac{b_a(x_k)-b_a(x_j)}{x_k-x_j}.
\]
By (16), its sign is \((-1)^{s_p}\) and its magnitude is at least \(e^{-Cp^2}\). It follows that, uniformly on \(J_g\times J_t^p\),
\[
\operatorname{sgn}
\frac{\det[\mathcal F_a(z);\mathcal F_a(x_1);\ldots;
\mathcal F_a(x_p)]}{\Delta_p(x)}
=(-1)^{s_p},
\]
\[
\left|
\frac{\det[\mathcal F_a(z);\mathcal F_a(x_1);\ldots;
\mathcal F_a(x_p)]}{\Delta_p(x)}
\right|\ge e^{-Cp^2}.
\tag{21}
\]
All thresholds in (19)–(21) hold for every \(p\le\log\log a\) at sufficiently large a. Unlike a bare fixed-p Wronskian limit, these bounds control the small divided determinants relatively.

## Exact determinant and separated box

Set \(m_i=\mathbb E_\mu R_{i,a}=T_i/T_0\) for \(1\le i<p\). Exact integration by parts gives
\[
M=-\operatorname{diag}(T_0/Z,\ldots,T_{p-1}/Z)\widehat M,\qquad
\widehat M_{ir}=\mathbb E_i f_{r,a}-\mathbb E_g f_{r,a}.
\]
The exact p-variable alternant identity is
\[
\det\widehat M
=\frac1{p!\prod_{i=1}^{p-1}m_i}
\int\mu_g(dz)\int\prod_{j=1}^p\mu(dx_j)\,
\det[R_{i,a}(x_j)]
\det[\mathcal F_a(z);\mathcal F_a(x_1);\ldots;\mathcal F_a(x_p)].
\tag{22}
\]
This follows by subtracting the g row from the p thermal expectation rows and antisymmetrizing. No asymptotic determinant identity is involved.

The integrand has the constant sign \((-1)^{s_p}\) on \(J_g\times J_t^p\). Choose p ordered intervals of width \(c/(4p\sqrt a)\), with centers spaced \(c/(p\sqrt a)\), all within \(c/\sqrt a\) of \(x_{t,a}\). By (17), each has \(\mu\)-mass at least \(c'/p\). On their product,
\[
|x_k-x_j|\ge\frac{c'(k-j)}{p\sqrt a},\qquad
\Delta_p(x)^2\ge a^{-s_p}e^{-Cp^2\log(p+2)}.
\]
Integrate z over \(J_g\), use (19)–(21), and discard the remaining same-sign part. The absolute localized numerator of (22) is at least
\[
a^{-s_p}e^{-Cp^2\log(p+2)}.
\tag{23}
\]
The factor \((c'/p)^p\) has been absorbed into the exponent. This lower bound uses fixed one-dimensional density estimates, with no growing-dimensional Gaussian limit.

The complement cannot cancel (23). By (11) the first determinant has absolute value at most \(e^{Cp^2}\). By (14) the second has absolute value at most
\[
e^{Cp^2\log(p+2)}
\Pi(z)^{-p}\prod_{j=1}^p\Pi(x_j)^{-p}.
\]
For at least one variable outside its fixed saddle interval, (18) and a union bound therefore give absolute complementary numerator at most
\[
e^{-ca+Cp^2\log(p+2)}.
\tag{24}
\]
This is \(o\big(a^{-s_p}e^{-Cp^2\log(p+2)}\big)\) for \(p\le\log\log a\). Also (11) bounds \(p!\prod m_i\) between \(e^{-Cp^2\log(p+2)}\) and \(e^{Cp^2\log(p+2)}\). Consequently
\[
\boxed{
\operatorname{sgn}\det\widehat M=(-1)^{s_p},\qquad
|\det\widehat M|
\ge a^{-s_p}e^{-Cp^2\log(p+2)}.
}
\tag{25}
\]
The actual response determinant has sign \((-1)^{p+s_p}\).

Equations (11), (14) and (18) also bound every entry of \(\widehat M\) by \(e^{Cp}\): one may apply (18) with r rather than p to bound the required feature expectation. The determinant expansion bounds each cofactor by \(e^{Cp^2\log(p+2)}\). Division by (25), including the p row-sum factor, proves (1). The hardest p-dependence has therefore been estimated explicitly:
\[
\log\|\widehat M^{-1}\|
\le s_p\log a+Cp^2\log(p+2)=o(a).
\tag{26}
\]

## Uniform probe capacity

For every \(0\le j\le p\), the same finite Cauchy-circle estimate as [two thermal correction](two-thermal-correction.md), equation (30), gives
\[
\frac{|p_{K-j}(E)|}{Z}
\le C_j(a)e^{\sigma(E-l)+\tau^2/(8K)},\qquad
C_j(a)=\frac{d^j(K-j)!}{2^jK!}\le C^j,\quad \tau=\sigma d.
\]
Put
\[
D_a^{\rm pr}=\max_{1\le r\le p}
\{C_{p-r}(a)+\rho_rC_p(a)\},\qquad
Q_a=\frac{u(63a/50)^{10}}{\epsilon_0}D_a^{\rm pr}
e^{-4\pi\sqrt\alpha\,a+\tau^2/(8K)}.
\]
Here \(1\le D_a^{\rm pr}\le e^{Cp}\), and the physical numerator is retained:
\[
\|Eh_r/H_{a,0}\|_\infty\le Q_a.
\tag{27}
\]

Let \(\mathcal C_{\rm mid}(\theta)\) be the explicit midpoint capacity in two thermal correction, equation (34). Uniformly for \(0\le i<p\),
\[
\boxed{
\frac{T_i}{ZQ_a}\ge
\exp\{\mathcal C_{\rm mid}(\theta)a-C(p+1)\log a-Cp^2\}.
}
\tag{28}
\]
To verify the dependence, restrict the positive integral to \(|E-ma|\le1\). The amplitude \(\mathcal A_{32+i}(q)\) in (7) is bounded below by \(e^{-Cp}\) on that fixed midpoint neighborhood, and its relative error tends to zero uniformly. The remaining numerator contains
\((2\pi)^N d^{2K}4^{-K}\); division by \(Z=d^KK!\) is controlled by uniform Stirling bounds. Replacing \(K=N\) by \(N+p\) changes its logarithm by at most \(C(p+1)\log a\), while the bounded-shift remainder in (7) is \(O(p^2/a)\). The probe factor in (27) costs at most \(Cp+O(\log a)\). The coefficients \(N/a-\theta=O(a^{-1})\), \(K/a-\theta=O((p+1)/a)\) change the smooth midpoint phase by \(O((p+1)/a)\). These estimates give (28), with a fixed constant and no fixed-p remainder.

## Actual defect, not an assumed source rate

The source-plus-profile decomposition is exactly [two thermal correction](two-thermal-correction.md), equation (35), separately for each \(\nu=32,\ldots,31+p\). It contains the actual source, its weighted interpolation polynomial, the shell interpolation error and the physical cutoff defect above \(C_{\rm cut}\). The interpolation nodes and their finite bounds are independent of \(\nu\).

All order-dependent prefactors can be bounded uniformly. Equation (8) gives
\(d_\nu^{-1}\le Ca^{3/2}e^{-\pi a}\). On ellipse 6 the established row geometry has \(|X|\le\chi=4071/10000\). Positivity of the entire P/Q coefficients gives
\[
|P_\nu(X)|+|Q_{\nu+1}(X)|
\le e^{Cp}e^{\pi a\sqrt\chi}.
\]
On the physical source, \(X\in[3/5,1]\), the analogous bound is
\(e^{Cp}e^{\pi a\sqrt X}\). The source numerator estimate
\(|n_{a,J}(E)|\le1100aE e^{4\pi\sqrt{aE}}\)
retains the scalar factor E and is summed using the actual cumulative reference measure. Above the compact cutoff, the omitted seed has modulus at most \(d_\nu^{-1}\), since \(|X|<1\) and \(|J_\nu|\le1\) for real argument and integer order. Thus neither the scalar origin nor continuation above \(C_{\rm cut}\) introduces a new exponential rate.

Let \(S,T_{\rm src},T_{\rm sh},T_{\rm cut},b_\theta\) be the explicit constants in two thermal correction, equation (37), and set
\[
\mathcal E_*=\frac{174761179}{51975000}.
\]
Applying the same finite weighted interpolation inequalities now gives
\[
\max_{0\le i<p}|\mathfrak d_i|
\le |s(a)|+
\exp\{\mathcal E_*a+C(p+1)\log a\}
\tag{29}
\]
for sufficiently large a, uniformly over the attained optimizer. More precisely its four exponential terms have the respective rates \(S,T_{\rm src},T_{\rm sh},T_{\rm cut}\), all strictly below \(\mathcal E_*\); the displayed bound is a convenient common envelope. It uses their absolute upper bounds and makes no sign or source-sized-residual assumption.

Combining the exact solve, (1), (27) and (28) yields
\[
\|t_a/H_a\|_\infty
\le \exp\{-\mathcal C_{\rm mid}(\theta)a
+s_p\log a+Cp^2\log(p+2)+C(p+1)\log a+Cp^2\}
\max_i|\mathfrak d_i|.
\tag{30}
\]
Every additional term after the capacity term is \(o(a)\) for the prescribed schedule. The unchanged exact rational certificate in [weighted thermal dual](weighted-thermal-dual.md) gives
\[
\mathcal C_{\rm mid}(18/25)>
\frac{107506447}{31500000},\qquad
\frac{107506447}{31500000}-\mathcal E_*
=\frac{7498453}{148500000}>\frac1{20},\qquad
b_\theta<-\frac1{20}.
\]
Therefore
\[
\limsup a^{-1}\log\|(r_a+t_a)/H_a\|_\infty
\le\max\{b_\theta,\mathcal E_*-\mathcal C_{\rm mid}(\theta)\}
<-\frac1{20},
\tag{31}
\]
proving the theorem.

## Quantifier and scope

The number \(p(a)=\lfloor\log\log a\rfloor\) is explicit before the asymptotic limit. All matrix and Bessel constants above are independent of p in the stated range. A large but unspecified absolute starting scale makes the matrix invertible; the final reserve-cost onset may additionally depend on the fixed subexponential target \(s(a)\). No algorithmically certified numerical onset is provided.

At every finite a the number of matched windows remains finite. The theorem neither matches an infinite family at one scale nor bounds the cost uniformly in p with a fixed. Thus it is consistent with a fixed-a obstruction to matching all value-one windows.

The scalar correction is invisible to the raised angular family. The same balanced correction from [weighted angular transfer](weighted-angular-transfer.md), for any prescribed \(R(a)^2\log a=o(a)\), may therefore be added: its target depends only on \(n_a+r_a\), and its zero complete energy pushforward preserves every pairing (4). The combined relative cost still has rate strictly below \(-1/20\).

The common value-one target remains an ordinary moment constraint. In the notation of [the exact threshold identity](riesz-threshold.md),
\[
\theta(y_a)-s(a)
=-\langle\mathsf K W_{\rm ext},P_{C_{\rm cut}}^{-1}y_a\rangle.
\]
No estimate here sets that exterior inverse-energy remainder to zero. No full inverse-energy, spatial-field, threshold or spectral-feasibility conclusion is asserted.

## Review

Two independent reviewers read equations (1)–(31) and all final quantifier and scope paragraphs in full; both reviews passed without mathematical corrections. The root reviewer independently read the complete proof and passed the same mathematics and scope. They checked the exact growing-shift range, positive normalizer, uniform zero-free complex amplitude and Cauchy derivative control, fixed-neighborhood divided alternants, finite-box probability and Vandermonde factors, exact determinant normalization and signs, endpoint-weight tilt and complementary cancellation bound, coarse inverse, actual weighted residual, common-weight capacity and target-dependent final onset. They also checked angular preservation and the unresolved inverse-threshold remainder. Exact rational arithmetic reproduced the inherited strict reserve margin and the uniform probe constants. Equation tags, local links, control characters and whitespace were checked. No numerical source integration, saddle scan, optimizer coefficient or inverse-energy computation is used.
