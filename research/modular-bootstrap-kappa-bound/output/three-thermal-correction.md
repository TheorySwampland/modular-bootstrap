# Three value-one windows and a fixed finite thermal family

Date: 2026-09-23. This note first constructs a simultaneous correction of \(w_{32,C},w_{33,C},w_{34,C}\), retaining ordinary degree \(\lfloor18a/25\rfloor\) and the scalar square-root equation. The normalized three-window determinant is negative of order \(a^{-3}\), the actual response determinant is positive, and its normalized inverse is \(O(a^2)\). An exact alternant integral controls the second degeneracy; separate real \(O(a^{-1})\) asymptotic errors are not subtracted.

The positive hyperbolic-sine series then extends the argument to each fixed finite number of consecutive value-one windows. The common certified reserve-cost margin survives. A final diagonal existence statement allows an unbounded number of matched windows with no asserted quantitative growth law. Throughout, a common value \(-s\) is an ordinary moment condition, not the true inverse-threshold equation.

## Three-window problem and exact correction

Use the actual attained weighted ordinary-plus-g profile \(f_a=n_a+r_a\), physical source and shell measures, and reserve from [two thermal correction](two-thermal-correction.md), equations (1)–(4). In particular,
\[
\theta=\frac{18}{25},\quad L=\lfloor\theta a\rfloor,\quad N=L+1,\quad
C=\frac a4,\quad
\alpha=\frac{2001}{10000},\quad v_+=\frac{2499}{10000},\quad
\Delta=v_+-\alpha,\quad m=\frac9{40}.
\tag{1}
\]
Fix a real target \(s=s(a)\) with
\(\limsup a^{-1}\log(1+|s|)=0\). All value-one pairings below are absolutely defined ordinary pairings. At the scalar origin \(w_{\nu,C}(0)=1\), while the actual source numerator is \(O(E)\); the outputs stay away from zero.

Take
\[
l=\alpha a,\quad u=v_+a,\quad d=\Delta a,\quad I=(l,u),\quad
K=N+3,\quad \sigma=\frac{4\pi}{\sqrt{v_+}+\sqrt\alpha},
\]
\[
W(E)=e^{\sigma(E-l)}[(E-l)(u-E)]^K,\qquad
p_j=D_E^jW,\qquad Z=d^KK!.
\tag{2}
\]
For \(g(E)=\sqrt E\), define
\[
G_j=\int_Ig(E)p_j(E)\,dE,\qquad
\rho_r=G_{N+r}/G_N,\qquad
h_r=\frac{p_{N+r}-\rho_rp_N}{Z}\mathbf1_I,\quad 1\le r\le3.
\tag{3}
\]
Every \(G_j<0\), so these quantities are defined. Integration by parts gives
\[
0<\rho_r\le
l^{-r}\prod_{k=0}^{r-1}(N+k-\tfrac12),
\tag{4}
\]
which is bounded independently of a for each fixed r. The endpoint order K removes every boundary term through derivative order \(N+3\), including for the zero extension. Each \(h_r\) annihilates degree-\(L\) polynomials and \(\sqrt E\).

For \(i=0,1,2\), put
\[
\mathfrak d_i=\langle w_{32+i,C},f_a\rangle+s,\qquad
M_{ir}=\int_Iw_{32+i,C}(E)h_r(E)\,dE.
\]
Whenever M is invertible, the exact correction is
\[
\boxed{
\beta=-M^{-1}\mathfrak d,\qquad
(t_a)_0(E)=E\sum_{r=1}^3\beta_rh_r(E),\qquad
(t_a)_J=0\quad(J\ne0).
}
\tag{5}
\]
The physical numerator factor E implements \(d\omega_0=dE/E\).

**Three-window theorem.** Matrix M is invertible for all sufficiently large a. Formula (5) preserves every ordinary degree-\(L\) row moment and g, gives
\[
\langle w_{32,C},f_a+t_a\rangle
=\langle w_{33,C},f_a+t_a\rangle
=\langle w_{34,C},f_a+t_a\rangle=-s,
\tag{6}
\]
and satisfies, uniformly over the prior attained optimizer,
\[
\boxed{\limsup a^{-1}\log\|(r_a+t_a)/H_a\|_\infty<-\frac1{20}.}
\tag{7}
\]
Both adjacent differences \(v_{32,C}\) and \(v_{33,C}\) consequently pair to zero. No explicit finite-a onset is claimed.

## Positive radial measures and their common saddle

For \(\nu=32,33,34\), use the positive high derivative
\[
V_{\nu,N}(E)=-(-1)^Nw_{\nu,C}^{(N)}(E)>0
\]
for all sufficiently large a. On the whole scalar shell the two-window theorem proves
\[
V_{\nu,N}(E)
=(2\pi)^N a\,\frac{2\pi^{3/2}}{D_\eta(X)^{1/2}}\,
\mathcal A_\nu(q_\eta(X))
e^{a(F_\eta(X)-\pi)}[1+O(a^{-1})],
\tag{8}
\]
\[
X=1-4E/a,\quad \eta=N/a,\quad
D_\eta(X)=\sqrt{\eta^2+\pi^2X},\quad
q_\eta(X)=\frac{\pi}{\eta+D_\eta(X)},\quad
F_\eta(X)=D_\eta(X)+\eta\log q_\eta(X),
\]
\[
\mathcal A_\nu(q)=\frac{q^{\nu+1}-q^{-\nu}}{2\nu+1}>0.
\tag{9}
\]
The same fixed-shift formula applies at order 34. Eventually every derivative order used lies in \(2/3\le j/a\le3/4\), where \(q>5/4\).

Set
\[
T_i=\int_IWV_{32+i,N}\,dE,\qquad
d\mu_i=T_i^{-1}WV_{32+i,N}\,dE\quad(0\le i\le2),
\]
\[
T_g=\int_IW|(-1)^Ng^{(N)}|\,dE,\qquad
d\mu_g=T_g^{-1}W|(-1)^Ng^{(N)}|\,dE.
\tag{10}
\]
These are positive probability measures. In the coordinate \(x=E/a\), write
\[
b_a(x)=\sigma+\frac Ka
\left[\frac1{x-\alpha}-\frac1{v_+-x}\right].
\]
The exact radial feature row is
\[
\mathcal F_a(x)=(1,f_{1,a},f_{2,a},f_{3,a}),
\]
\[
f_{1,a}=b_a,\quad
f_{2,a}=b_a^2+\frac{b_a'}a,\quad
f_{3,a}=b_a^3+\frac{3b_ab_a'}a+\frac{b_a''}{a^2}.
\tag{11}
\]
Primes mean x derivatives. These are \(W^{(r)}(E)/W(E)\). Exact integration by parts gives
\[
\rho_r=\mathbb E_gf_{r,a},\qquad
\boxed{
M=-\operatorname{diag}(T_0/Z,T_1/Z,T_2/Z)\,\widehat M,\quad
\widehat M_{ir}=\mathbb E_if_{r,a}-\mathbb E_gf_{r,a}.
}
\tag{12}
\]

The common thermal phase is
\[
\Phi_a(x)=\sigma(x-\alpha)+\frac Ka
\log[(x-\alpha)(v_+-x)]+F_{N/a}(1-4x)-\pi.
\]
Its limiting phase \(\Phi\) has a unique strictly concave interior maximum \(x_t\). The g measure has limiting phase
\[
\Phi_g(x)=\sigma(x-\alpha)+\theta
\log[(x-\alpha)(v_+-x)]-\theta\log x
\]
and unique strictly concave interior maximum \(x_g\). Let
\[
b(x)=\sigma+\theta\left[\frac1{x-\alpha}-\frac1{v_+-x}\right],
\quad H_t=-\Phi''(x_t)>0,\quad b_t=b(x_t),\quad b_g=b(x_g).
\]
The exact saddle equations and bounds are
\[
b_t=2\pi q_\theta(1-4x_t)>\frac{15}{2},\qquad
b_g=\theta/x_g<\frac{15}{4},\qquad b'(x_t)<0.
\tag{13}
\]
Their derivation and the endpoint-pole localization are unchanged from the two-window theorem, equations (21)–(24), since \(K-N=3\) is fixed.

## Derivative control before taking small determinants

Let
\[
R_{i,a}(x)=\frac{V_{32+i,N}(ax)}{V_{32,N}(ax)},\qquad
h_i(x)=\frac{\mathcal A_{32+i}(q_\theta(1-4x))}
{\mathcal A_{32}(q_\theta(1-4x))}\quad(i=1,2),
\quad h_0=R_{0,a}=1.
\]
A real uniform \(O(a^{-1})\) error alone would not justify a determinant of order \(a^{-3}\). We use the stronger local statement
\[
\boxed{\|R_{i,a}-h_i\|_{C^k(J_t)}=O(a^{-1})}
\tag{14}
\]
for every fixed k on a fixed real neighborhood \(J_t\) of \(x_t\).

Here is its analytic justification. [DLMF §10.41(iii)](https://dlmf.nist.gov/10.41#iii), checked on 2026-09-23, extends the large-order expansion (10.41.3) uniformly to closed complex sectors strictly inside the right half-plane. Choose a fixed complex neighborhood of \(x_t\) such that X, \(\sqrt X\), \(D_\eta(X)\) and \(q_\eta(X)\) have the branches continued from their positive real values. Shrink it so these functions avoid their branch and zero sets for \(\eta\) near \(\theta\). The leading denominator amplitude \(\mathcal A_{32}(q_\eta(X))\) is nonzero there, since it is strictly positive on a real compact neighborhood.

Factor the common exponential \(e^{a(F_\eta(X)-\pi)}\), the common \(D_\eta^{-1/2}\) factor and the positive scalar normalization from the exact high derivatives. The fixed-shift complex expansion gives analytic amplitudes
\(\mathcal A_\nu(q_\eta(X))+O(a^{-1})\) uniformly on that neighborhood. The exact denominator amplitude is then nonzero for large a. Dividing these analytic amplitudes gives a uniform analytic \(O(a^{-1})\) ratio error. Cauchy's estimate on a smaller fixed neighborhood proves (14), including the \(O(a^{-1})\) change from \(N/a\) to \(\theta\). This differentiates a controlled analytic error, not an unspecified real asymptotic remainder.

Outside this neighborhood only the uniform real bounds (8) are needed. The endpoint poles in the fixed features (11) are absorbed by removing finitely many powers from \([(x-\alpha)(v_+-x)]^K\), preserving exponential localization.

## A positive three-function Wronskian

Set \(q=e^t\), \(t>0\), and
\[
\lambda_i=\frac{65}{2}+i,\qquad
f_i(t)=\frac{\sinh(\lambda_i t)}{\lambda_i}
=\sum_{k\ge0}\frac{\lambda_i^{2k}t^{2k+1}}{(2k+1)!},
\qquad i=0,1,2.
\tag{15}
\]
Then \(\mathcal A_{32+i}(e^t)=e^{t/2}f_i(t)\), so \(h_i=f_i/f_0\). All Wronskians here use functions as rows and successive derivative orders as columns.

The differentiated series and finite Cauchy–Binet formula show
\[
W_t(f_0,f_1,f_2)
=\sum_{k_0<k_1<k_2}
\det[\lambda_i^{2k_j}]
\frac{t^{\sum_j(2k_j+1)-3}
\prod_{j<l}(2k_l-2k_j)}
{\prod_j(2k_j+1)!}>0.
\tag{16}
\]
Every generalized Vandermonde determinant is positive. For three points this follows by factoring the smallest power, then reducing to the strict convexity of \(y^p\), \(p>1\). Applying finite Cauchy–Binet to truncated series and then taking the uniformly convergent differentiated limit justifies the displayed expansion.

The first term \(k=(0,1,2)\) gives the explicit bound
\[
W_t(f_0,f_1,f_2)\ge\frac{601392}{45}t^6>0,
\quad
601392=66\cdot134\cdot68
=\prod_{i<j}(\lambda_j^2-\lambda_i^2).
\]
Since \(t'(x)=q'(x)/q(x)>0\), quotient and change-of-variable rules give
\[
\boxed{
\mathcal W(x):=W_x(1,h_1,h_2)
=h_1'h_2''-h_1''h_2'
=\frac{t'(x)^3}{f_0(t)^3}W_t(f_0,f_1,f_2)>0.
}
\tag{17}
\]
This is the missing second separation; pairwise monotonicity alone would not prove it.

## Exact alternant identity and determinant coefficient

Let \(\mu=\mu_0\), \(m_i=\mathbb E_\mu R_{i,a}=T_i/T_0\) for \(i=1,2\), and
\[
\Delta(x_1,x_2,x_3)=\prod_{j<k}(x_k-x_j).
\]
An exact expansion of the finite determinant gives
\[
\boxed{
\begin{aligned}
\det\widehat M
={}&\frac1{6m_1m_2}
\int\mu_g(dz)\int\mu(dx_1)\mu(dx_2)\mu(dx_3)\\
&\times
\det\begin{pmatrix}
1&1&1\\
R_{1,a}(x_1)&R_{1,a}(x_2)&R_{1,a}(x_3)\\
R_{2,a}(x_1)&R_{2,a}(x_2)&R_{2,a}(x_3)
\end{pmatrix}
\det\begin{pmatrix}
\mathcal F_a(z)\\
\mathcal F_a(x_1)\\
\mathcal F_a(x_2)\\
\mathcal F_a(x_3)
\end{pmatrix}.
\end{aligned}
}
\tag{18}
\]
To verify it, start from the four-row matrix of expectations of \(\mathcal F_a\), with the g row first. Subtract that row from the three thermal rows and expand the first column; the remaining determinant is \(\det\widehat M\). Express the latter three row measures relative to \(\mu\), then antisymmetrize the three integration variables. The factor is exactly \(1/3!=1/6\).

Restrict \(z\) to \(|z-x_g|\le a^{-2/5}\) and every \(x_i\) to \(|x_i-x_t|\le a^{-2/5}\). The omitted part is smaller than any inverse power of a, including after all fixed endpoint poles. Divided differences, (14), and (17) imply uniformly on the retained region
\[
\frac{\det[R_{i,a}(x_j)]_{i=0,1,2;\ j=1,2,3}}{\Delta(x)}
\longrightarrow\frac{\mathcal W(x_t)}2,
\]
\[
\frac{\det[\mathcal F_a(z);\mathcal F_a(x_1);
\mathcal F_a(x_2);\mathcal F_a(x_3)]}{\Delta(x)}
\longrightarrow(b_t-b_g)^3b'(x_t)^3.
\tag{19}
\]
These quotients extend continuously at coincident points. In the second limit the features converge in \(C^2\) to \((1,b,b^2,b^3)\), whose determinant is exactly a Vandermonde in the four b-values.

Gaussian saddle moments give
\[
\mathbb E_{\mu^3}\Delta(x)^2
=\frac{12+o(1)}{a^3H_t^3}.
\tag{20}
\]
The number 12 is elementary: for three independent standard Gaussians it is \(3!\) times the moment Gram determinant
\(\det\bigl(\begin{smallmatrix}1&0&1\\0&1&0\\1&0&3\end{smallmatrix}\bigr)=2\).
Uniform Gaussian moment convergence follows from the same strictly concave localization; the floor in N shifts the maximum by \(O(a^{-1})\).

Combining (18)–(20) and \(m_i\to h_i(x_t)\) proves
\[
\boxed{
\det\widehat M
=\frac{\mathcal W(x_t)(b_t-b_g)^3b'(x_t)^3}
{h_1(x_t)h_2(x_t)H_t^3}\,a^{-3}
+o(a^{-3})<0.
}
\tag{21}
\]
The constants \(12,6,2\) cancel exactly. By (12), three negative row factors make \(\det M>0\) eventually.

Every row difference of \(\widehat M\) is \(O(a^{-1})\). This follows from the exact covariance identity with the smooth ratios \(R_{i,a}\), Gaussian variance \(O(a^{-1})\), and the endpoint-pole bounds, just as in the two-window proof. Thus all its \(2\times2\) cofactors are \(O(a^{-1})\). Equation (21) yields
\[
\boxed{
\|\widehat M^{-1}\|\le C a^2,\qquad
\sum_{r=1}^3|\beta_r|
\le C a^2 Z\sum_{i=0}^2\frac{|\mathfrak d_i|}{T_i}.
}
\tag{22}
\]
This controls the full signed solve, not just its individual entries.

## Reserve capacity and actual residual

For \(0\le j\le3\), the finite common-weight Cauchy bound is
\[
\frac{|p_{K-j}(E)|}{Z}
\le C_j(a)e^{\sigma(E-l)+\tau^2/(8K)},\qquad
C_j(a)=\frac{d^j(K-j)!}{2^jK!},\qquad \tau=\sigma d.
\]
Define
\[
D_a^{\rm pr}=\max_{1\le r\le3}
\{C_{3-r}(a)+\rho_rC_3(a)\}.
\]
The reserve chord inequality then gives
\[
\left\|\frac{Eh_r}{H_{a,0}}\right\|_\infty\le Q_a:=
\frac{u(63a/50)^{10}}{\epsilon_0}D_a^{\rm pr}
\exp\left\{-4\pi\sqrt\alpha\,a+\frac{\tau^2}{8K}\right\}.
\tag{23}
\]
The factors \(C_j,\rho_r,D_a^{\rm pr}\) have zero exponential rate, with \(D_a^{\rm pr}\) bounded below by one.

The positive fixed-width midpoint integral \(|E-ma|\le1\) gives for each i
\[
\liminf a^{-1}\log\frac{T_i}{ZQ_a}
\ge\mathcal C_{\rm mid}(18/25)>
\frac{107506447}{31500000}.
\tag{24}
\]
This is the same constructive capacity as in the two-window theorem, equations (33)–(38). The numerator factors are
\((2\pi)^N d^{2K}4^{-K}\); division by \(d^KK!\), now with \(K-N=3\), changes only fixed or polynomial factors relative to the previous derivation. Each of the three positive amplitudes (9) is uniformly bounded below on the midpoint compact set.

The weighted interpolation proof for the actual prior optimizer applies independently to orders 32, 33 and 34. The value-one origin and source integrability are exactly as in the two-window theorem. Thus
\[
\max_i\limsup a^{-1}\log|\mathfrak d_i|
<\mathcal E_*:=\frac{174761179}{51975000},
\]
\[
\mathcal C_{\rm mid}(18/25)-\mathcal E_*
>\frac{7498453}{148500000}>\frac1{20}.
\tag{25}
\]
This is an upper bound on the actual defects, not an assertion that they have the uncorrected source rate or a known sign. A subexponential common target does not change it. The original optimizer also has reserve-cost rate below \(-1/20\).

Combining (22)–(25) proves (7) and the exact theorem. The new \(a^2\) conditioning factor has no exponential cost.

## Every fixed finite number of value-one windows

The same argument gives a precise extension. Fix \(p\ge1\), independently of a, take \(K=N+p\), and use derivatives \(p_N,\ldots,p_{N+p}\). Define \(\rho_r,h_r,M,\beta\) by (3)–(5) with \(1\le r\le p\), and targets
\[
\langle w_{32+i,C},f_a+t_a^{(p)}\rangle=-s,
\qquad 0\le i<p.
\tag{26}
\]
The endpoint order is always \(N+p\). Every constant and onset below may depend on p.

Here is the required algebra for the general determinant, rather than a dimension argument. Let \(\lambda_i=65/2+i\), \(f_i(t)=\sinh(\lambda_it)/\lambda_i\) for \(0\le i<p\), and put \(s_p=p(p-1)/2\). The series proof in (16) gives
\[
\boxed{
W_t(f_0,\ldots,f_{p-1})
\ge
\frac{\prod_{i<j}(\lambda_j^2-\lambda_i^2)}
{\prod_{j=0}^{p-1}(2j+1)!!}\,
t^{p(p+1)/2}>0.
}
\tag{27}
\]
For completeness every generalized Vandermonde in its Cauchy–Binet expansion is positive. A nontrivial combination of p distinct powers has at most \(p-1\) distinct positive zeros: divide by its lowest power and apply Rolle's theorem and induction to its derivative. Therefore the evaluation determinant never vanishes on the connected ordered positive chamber. Coalescing its nodes fixes its sign by the explicit monomial Wronskian
\(x^{\sum k_j-s_p}\prod_{i<j}(k_j-k_i)>0\).
The derivative determinant of the t-powers in the series is positive as well. The first indices \(k_j=j\) give exactly the coefficient in (27). Uniform convergence of each fixed differentiated series justifies the limit.

With \(h_i=f_i/f_0\), \(h_0=1\), and \(t=\log q_\theta(1-4x)\), it follows that
\[
\mathcal W_p(x):=W_x(h_0,\ldots,h_{p-1})
=t'(x)^{s_p}\frac{W_t(f_0,\ldots,f_{p-1})}{f_0(t)^p}>0.
\tag{28}
\]
The analytic argument (14) supplies \(C^{p-1}\) ratio control for this fixed p. Define the features recursively by
\[
f_{0,a}=1,\qquad
f_{r+1,a}=b_af_{r,a}+a^{-1}f_{r,a}'\quad(0\le r<p).
\]
They are exactly \(W^{(r)}/W\), converge locally in every fixed derivative norm to \(b^r\), and have only fixed-order endpoint poles.

The \(p+1\)-row version of (18) has factor
\([p!\prod_{i=1}^{p-1}\mathbb E_{\mu_0}R_{i,a}]^{-1}\).
Its first alternant divided by the p-point Vandermonde tends to
\(\mathcal W_p/\prod_{j=0}^{p-1}j!\); its second tends to
\((b_t-b_g)^p b'(x_t)^{s_p}\).
For p independent Gaussian saddle variables,
\[
\mathbb E\Delta_p(x)^2
=\frac{p!\prod_{j=0}^{p-1}j!+o(1)}
{(aH_t)^{s_p}}.
\]
This follows from the monomial Gram determinant under the standard Gaussian, whose monic Hermite norms are \(j!\); the latter identity follows directly by Rodrigues integration by parts. Thus the constants cancel and give
\[
\boxed{
\det\widehat M_p=
\frac{\mathcal W_p(x_t)(b_t-b_g)^p b'(x_t)^{s_p}}
{H_t^{s_p}\prod_{i=1}^{p-1}h_i(x_t)}
a^{-s_p}+o(a^{-s_p}).
}
\tag{29}
\]
Its sign is \((-1)^{s_p}\); the actual response has the additional sign \((-1)^p\). In particular it is eventually invertible. Each cofactor is another exact moment determinant, with the g row, \(p-1\) retained thermal rows and one fewer feature. Choose any retained thermal row as its positive base measure. The two alternants each contain the \((p-1)\)-point Vandermonde; their divided differences are uniformly bounded on the saddle neighborhoods. Gaussian localization therefore bounds each cofactor by \(O(a^{-(p-1)(p-2)/2})\), without needing its leading coefficient to be nonzero. Dividing by (29) proves
\[
\|\widehat M_p^{-1}\|=O(a^{p-1}).
\]
For \(p=1\) this is the direct nonzero scalar response. Thus the explicit \(O(a^2)\) estimate in (22) is the three-window case of the same polynomial bound.

The same finite Cauchy bound (23), with \(0\le j\le p\), controls every probe. All fixed orders \(32,\ldots,31+p\) have the same high-derivative phase and actual weighted-residual rate. The fixed difference \(K-N=p\) leaves (24) unchanged. Therefore for every fixed p the simultaneous correction (26) preserves all ordinary degree-\(L\) equations and g, and
\[
\boxed{
\limsup a^{-1}\log\|(r_a+t_a^{(p)})/H_a\|_\infty
\le \max\{b_\theta,\mathcal E_*-\mathcal C_{\rm mid}(\theta)\}
<-\frac1{20}.
}
\tag{30}
\]
Here \(b_\theta\) is the original optimizer's certified rate. The common rate bound is uniform over the attained optimizer. Constants and the onset are not asserted uniform in p, so (30) alone is not a quantitative growing-p estimate.

## Diagonal existence and its quantifier

There nevertheless is a nonquantitative diagonal consequence. Choose one number \(\delta>1/20\) strictly smaller than both
\(-b_\theta\) and \(\mathcal C_{\rm mid}(\theta)-\mathcal E_*\).
For every fixed p, (30) gives a scale \(A_p\) beyond which the exact p-window correction is defined and
\[
\|(r_a+t_a^{(p)})/H_a\|_\infty\le e^{-\delta a}
\]
uniformly over the prior optimizer. Choose \(A_p\) increasing to infinity with \(A_p\ge p^4\), enlarging it as necessary. If s depends on a, this sequence may depend on the chosen subexponential target.

For \(a\ge A_1\), define
\[
p(a)=\max\{p:A_p\le a\},\qquad t_a=t_a^{(p(a))}.
\tag{31}
\]
Then \(p(a)\to\infty\), \(p(a)\le a^{1/4}\), and all the finite formulas apply at that scale. Every fixed value-one order \(32+i\) is matched to the common value \(-s(a)\) for all sufficiently large a, while the ordinary degree-\(L\) and g equations hold and the total relative reserve norm is at most \(e^{-\delta a}\).

This is an existence choice of a staircase based on individual onset scales. It asserts no lower growth rate for \(p(a)\), no explicit values of \(A_p\), and no validity for the independently prescribed schedule \(p(a)=\lfloor a^{1/4}\rfloor\). It also does not match an infinite number of windows at any one finite a.

## Combination and scope

The balanced angular correction of [weighted angular transfer](weighted-angular-transfer.md) depends only on the actual nonzero-spin target \(\langle U_r,n_a+r_a\rangle\), because every scalar correction above is invisible to its raised angular family. Thus its same exact \(q_a\) can be combined with either a fixed-p or diagonal scalar profile. Its zero complete energy pushforward preserves every defined value-one pairing, and its zero scalar component preserves g. For each prescribed angular size \(R(a)\) with \(R(a)^2\log a=o(a)\), the combined construction retains all stated scalar moments, matches the exact raised family of order \(\nu=64+8R(a)\), and has relative reserve-cost rate strictly below \(-1/20\). This uses the same direct preservation argument as equation (41) of the two-window theorem and requires no uniform scalar asymptotic in the diagonal p(a).

The common value-one moment still has precisely the threshold limitation:
\[
\theta(y_a)-s(a)
=-\langle\mathsf K W_{\rm ext},P_C^{-1}y_a\rangle,
\]
where \(\mathsf K\) is the exterior-to-interior kernel block from [the threshold identity](riesz-threshold.md). Matching these moments does not set that inverse-energy remainder to zero. No true inverse-threshold, full-energy, spatial-field or complete-spectrum conclusion is claimed. Earlier energy exclusions tied to specified baseline profiles are not transferred to the all-row weighted optimizer.

## Review

Two independent reviewers read equations (1)–(31), the fixed-p extension, diagonal construction and scope in full; both reviews passed without mathematical corrections. The root reviewer performed a separate full read and passed the same proof. They checked the common-weight endpoint order and physical numerator, the complex Debye sector and zero-free analytic amplitude, the Cauchy derivative upgrade before small determinants, the explicit Wronskian coefficient, exact alternant factors, Gaussian constant 12, raw and normalized signs, cofactor bounds, and fixed-p inverse power.

The reviews also checked the unchanged actual-residual and capacity estimates, uniformity over prior optimizers, target-dependent onset scales, finite-at-each-scale diagonal quantifiers, angular preservation and true-threshold limitation. Exact arithmetic reproduced the three-window Wronskian and Gaussian constants, and the inherited degree-0.72 reserve certificate was replayed successfully. The published DLMF reference, equation tags, local links, control characters and whitespace were checked after promotion. No source quadrature, numerical saddle, optimizer coefficient or inverse-energy computation is used.
