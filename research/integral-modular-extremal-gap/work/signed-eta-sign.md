# Actual sign of the signed eta family

Date: 2026-10-20. Status: complete asymptotic sign evaluations for one specified signed dilation law. The original cubic has a negative complete vacuum and a positive primary at an explicit fixed high-energy slope, so reversing its normalization does not yield a valid upper functional. A shifted cubic makes both of these evaluated actions positive, but positivity throughout the intervening energy region is not proved. No gap bound changes.

The [entry](../ENTRY.md) was read in full. Absolute interchange and the full canonical identity are established in [Mellin transfer and the complete Virasoro vacuum](mellin-transfer-obstruction.md). The source law is from [Signed source dilation at the vacuum saddle](source-dilation-tilt.md). The new global ingredient is the [eta angular envelope](eta-angular-envelope.md). The [local carrier estimate](eta-carrier-resonance.md) also records why the original signed resonance is suppressed near the vacuum saddle.

## Fixed family and conclusion

Fix the source parameter, independently of the real charge \(c\), at
\[
\epsilon=\frac1{100},\qquad
a_0=10^{-4},\qquad A=\log100,\qquad B=10^6,
\]
\[
Q=e^{-3750},\qquad U=\frac{201}{200}=1.005,
\qquad b(u)=1-\frac{1+u}{50},
\]
\[
w_s(u)=-\frac{b(u)e^{-2u}}{2u^2\cosh u}
\mathbf1_{[a_0,A]}(u),\qquad
w_B(u)=\frac Q{\cosh u}\mathbf1_{[B,B+1]}(u),
\qquad w=w_s+w_B.
\tag{1}
\]
Put
\[
m(z)=\int_0^\infty w(u)(\cosh(uz)-1)\,du,
\qquad
\int_{\mathbb R}e^{zs}\,d\nu_c(s)=e^{cm(z)},
\]
\[
\mathcal D(\beta)=\prod_{n\ge1}(1-e^{-n\beta}),
\qquad L(\beta)=\log\mathcal D(\beta),
\qquad \beta(s)=2\pi e^{2s/c}.
\tag{2}
\]
The logarithm is the analytic Euler-product logarithm on \(\operatorname{Re}\beta>0\). The measure \(\nu_c\) is the finite signed compound Poisson measure from the companion construction.

For a fixed real odd polynomial \(p\), define
\[
F_{c,p}(\Delta)=2\pi^{c/2}\int
p(\partial_s)
\left[e^s\mathcal D(\beta(s))^{2(c-1)}
e^{-\beta(s)\Delta}\right]\,d\nu_c(s),
\]
\[
V_{c,p}=F_{c,p}(0)-2F_{c,p}(1)+F_{c,p}(2).
\tag{3}
\]
Thus the vacuum carrier includes exactly \((1-e^{-\beta})^2\). Every functional in (3) has the already established absolutely convergent full-spectrum identity.

Write
\[
\mathcal A(\beta)=1+4\beta\sum_{n\ge1}\frac n{e^{n\beta}-1},
\qquad
\beta(z)=2\pi e^{2m'(z)}.
\tag{4}
\]
There is a vacuum saddle \(z_v\), uniquely in the following interval, satisfying
\[
z_v=\mathcal A(\beta(z_v)),\qquad
1.0037<z_v<1.0038,\qquad 9<\beta_v:=\beta(z_v)<10.
\tag{5}
\]
For every fixed polynomial with \(p(z_v)\ne0\),
\[
\boxed{\operatorname{sgn}V_{c,p}=\operatorname{sgn}p(z_v)}
\qquad(c\text{ sufficiently large}).
\tag{6}
\]
This conclusion follows from a global contour estimate, not just positive local curvature.

Define one explicit primary slope by
\[
z_t=-U,\qquad \beta_t=2\pi e^{-2m'(U)},\qquad
\boxed{\gamma_t=\frac{\mathcal A(\beta_t)+U}{2\beta_t}>1.}
\tag{7}
\]
The number \(\gamma_t\) is finite, fixed independently of \(c\), and extremely large. For every fixed polynomial with \(p(-U)\ne0\),
\[
\boxed{\operatorname{sgn}F_{c,p}(\gamma_t c)
=\operatorname{sgn}p(-U)}
\qquad(c\text{ sufficiently large}).
\tag{8}
\]
The charge threshold may depend on the law, the polynomial, and this fixed slope.

For the original cubic \(p_0(z)=2z(1-z^2)\), equations (6) and (8) give
\[
V_{c,p_0}<0,\qquad F_{c,p_0}(\gamma_t c)>0.
\tag{9}
\]
Hence neither its original nor its reversed normalization has a positive complete vacuum and nonnegative action on an entire primary halfline whose threshold satisfies
\(\limsup_{c\to\infty}\Delta_c^*/c<\gamma_t\). This includes every target slope at or below \(1/6\).

There is also a concrete endpoint repair. Set
\[
r=\frac{2009}{2000}=1.0045,\qquad
p_r(z)=2z(r^2-z^2).
\tag{10}
\]
Since \(z_v<r<U\), the same proofs give
\[
\boxed{V_{c,p_r}>0,\qquad F_{c,p_r}(\gamma_t c)>0}
\tag{11}
\]
for sufficiently large \(c\). Oddness retains the full crossing identity and absolute interchange. Equation (11) is not whole-halfline positivity: dimensions between a prospective gap and this high-energy sample remain to be controlled.

## Explicit vacuum bracket

For \(1\le z\le U\), elementary hyperbolic bounds give
\[
-\frac{U}{2(3-U)}<m_s'(z)<0,\qquad
|m_s''(z)|<\frac1{2(3-U)}.
\tag{12}
\]
Both absolute bounds are below \(0.252\). If \(z=1.0037\), then
\[
0<m_B'(z)\le(B+1)e^{-50+0.0037}<10^{-3}.
\]
Thus \(\beta(z)<7\) and \(\mathcal A(\beta(z))-z>0\). At \(z=1.0038\), the remote contribution exceeds \(2\), so \(m'(z)>1\), \(\beta(z)>40\), and \(\mathcal A(\beta(z))-z<0\).

A root therefore lies in (5). Since \(\mathcal A\) is strictly decreasing,
\[
\mathcal A(9)-1>0.0038,\qquad
\mathcal A(10)-1<0.0037
\]
give its stated beta bracket. At any root in that interval,
\[
m_B'(z)=\frac12\log\frac{\beta(z)}{2\pi}-m_s'(z)>0.17,
\]
\[
m''(z)\ge Bm_B'(z)-0.252>0.
\tag{13}
\]
Consequently \(\mathcal A(\beta(z))-z\) crosses strictly downward at every such root, proving uniqueness within the interval.

Set
\[
\delta=z_v-1,\qquad \alpha=z_v+1=\delta+2,
\]
\[
\phi(\rho)=-\frac\delta2\log\frac{\rho}{2\pi}+2L(\rho),
\qquad k_v=\max_{\rho>0}\phi(\rho)=\phi(\beta_v).
\tag{14}
\]
Using the trial point \(\rho=10\), \(\log(10/(2\pi))<0.47\), and
\[
L(10)\ge-\frac{e^{-10}}{(1-e^{-10})^2},
\]
gives the useful loose bound
\[
\boxed{k_v>-\frac1{1000}.}
\tag{15}
\]

## Signed loss and rotated carrier

For \(z=z_v\), the negative shell is bounded by the gamma density:
\[
|w_s(u)|\cosh(zu)
\le\frac{49}{50}\frac{e^{-\alpha u}}{2u^2}.
\tag{16}
\]
Indeed, the ratio to \(e^{-\alpha u}/(2u^2)\) is at most
\[
b(u)e^{2(z-1)u}
\le b(u)e^{u/100}\le\frac{49}{50};
\]
the last expression decreases with \(u\ge0\). The positive remote shell only improves damping. Therefore
\[
\operatorname{Re}[m(z+it)-m(z)]
\le\frac{49}{50}D_\Gamma(t),
\]
\[
D_\Gamma(t)=\int_0^\infty\frac{e^{-\alpha u}}{2u^2}
(1-\cos(tu))\,du
=\frac{t\theta}{2}+\frac\alpha2\log\cos\theta,
\qquad
\theta=\arctan(t/\alpha).
\tag{17}
\]
It suffices to take \(t\ge0\) by conjugation.

Let the exact complete vacuum carrier be
\[
H_c(\zeta)=\int_{\mathbb R}e^{-\zeta s}e^s
\mathcal D(\beta(s))^{2(c-1)}(1-e^{-\beta(s)})^2\,ds.
\tag{18}
\]
For \(\operatorname{Re}\zeta>1\), its Mellin integral is
\[
H_c(\zeta)=\frac c2(2\pi)^{c(\zeta-1)/2}
\int_0^\infty
\beta^{-c(\zeta-1)/2-1}
\mathcal D(\beta)^{2(c-1)}(1-e^{-\beta})^2\,d\beta.
\tag{19}
\]
Rotate this contour to \(\beta=\rho e^{-i\theta}\). No zero or branch cut is crossed. The small arc vanishes by the eta hot-end exponential, and the large arc vanishes by the cold-end power, for each fixed \(\theta<\pi/2\).

Define
\[
\phi_\theta(\rho)=
-\frac\delta2\log\frac{\rho}{2\pi}
+2\operatorname{Re}L(\rho e^{-i\theta}),
\qquad
K(\theta)=\sup_{\rho>0}\phi_\theta(\rho),
\]
\[
\mathcal M(\rho,\theta)=
\phi_\theta(\rho)-k_v+\frac\alpha2\log\cos\theta
-\frac1{50}D_\Gamma(\alpha\tan\theta).
\tag{20}
\]
The last expression is the joint exponential rate upper bound after the contour rotation and (17).

Here and below the nonexponential factors are controlled globally. Splitting \(c=(c-2)+2\), the rotated integral is at most
\[
\frac c2e^{-ct\theta/2}e^{(c-2)K(\theta)}A_2(\theta),
\]
\[
A_2(\theta)=
\int_0^\infty \frac{d\rho}{\rho}
\left(\frac{\rho}{2\pi}\right)^{-\delta}
|\mathcal D(\rho e^{-i\theta})|^2
|1-e^{-\rho e^{-i\theta}}|^2.
\tag{21}
\]
The angular envelope gives, for \(\rho\ge2\pi\cos\theta\), an integrable bound by \(\sec\theta\) times the displayed power. On the complementary interval, the eta transformation and the cold product at the dual point give
\[
|\mathcal D(\rho e^{-i\theta})|^2
\le C\rho^{-1}e^{-a\cos\theta/\rho}
\]
with fixed \(C,a>0\). Consequently
\[
A_2(\theta)\le C(\cos\theta)^{-1-\delta}.
\tag{22}
\]
Choosing \(\rho=10/\cos\theta\) in \(K\), and using
\(|\mathcal D(\beta)|\ge\mathcal D(\operatorname{Re}\beta)\), also gives
\[
K(\theta)\ge-C+\frac\delta2\log\cos\theta.
\tag{23}
\]
Real Laplace asymptotics give \(H_c(z_v)\ge C^{-1}\sqrt c\,e^{ck_v}\). Thus
\[
\left|
e^{c[m(z_v+it)-m(z_v)]}\frac{H_c(z_v+it)}{H_c(z_v)}
\right|
\le C\sqrt c\,(\cos\theta)^{-1-2\delta}
\exp\!\left[c\sup_{\rho>0}\mathcal M(\rho,\theta)\right].
\tag{24}
\]
All constants in this note are independent of \(c\); the law is fixed.

## Global phase bound

The following three sectors cover every frequency:
\[
\boxed{
\sup_{\rho>0}\mathcal M(\rho,\theta)
\le
\begin{cases}
-\dfrac7{100}\theta^2,&0\le\theta\le\dfrac1{10},\\[4pt]
-\dfrac1{2500},&\dfrac1{10}\le\theta\le\dfrac{17}{50},\\[4pt]
-\dfrac1{500}D_\Gamma(\alpha\tan\theta),
&\dfrac{17}{50}\le\theta<\dfrac\pi2.
\end{cases}}
\tag{25}
\]
The elementary estimates proving this are included to make the global step explicit.

First consider the cold angular variation. Put
\[
S(x)=\sum_{n\ge1}\frac n{e^{nx}-1},\qquad
T(x)=\sum_{n\ge1}\frac{n^2e^{nx}}{(e^{nx}-1)^2}.
\]
For \(0\le\theta\le\theta_1<\pi/2\),
\[
2\operatorname{Re}L(\rho e^{-i\theta})-2L(\rho)
\le\theta^2\{\rho S(\rho\cos\theta_1)+\rho^2T(\rho\cos\theta_1)\}.
\tag{26}
\]
This follows by differentiating twice in the angle. If \(q=e^{-x}\),
\[
S(x)\le\frac q{(1-q)^3},\qquad
T(x)\le\frac{q(1+q)}{(1-q)^5}.
\tag{27}
\]
The right sides in (26), with their powers of \(\rho\), decrease over the ranges used next.

For \(\theta_1=1/10\), \(\rho\ge4\), use
\(\cos(1/10)>199/200\) and \(e^{-3.98}<19/1000\). The coefficient in braces is less than \(43/100\). Since \(\phi(\rho)\le k_v\) and
\(\log\cos\theta\le-\theta^2/2\), equation (20) is at most
\(-7\theta^2/100\).

For \(\theta\le1/10\) and \(\rho\le4\), modular transformation instead gives
\[
\phi_\theta(\rho)
\le-\frac\alpha2\log\frac{\rho}{2\pi}
+\frac{\rho}{12}
-\frac{\pi^2\cos(1/10)}{3\rho}
+\frac{2q_*}{(1-q_*)^2},
\qquad q_*<\frac1{18000}.
\tag{28}
\]
The first three terms increase on \(0<\rho\le4\), and their value at \(4\), including the last error, is less than \(-3/100\). With (15), this is stronger than the first line of (25).

Next suppose \(\theta\ge1/10\) and \(\rho<2\pi\cos\theta\). Set \(u=\rho/\cos\theta<2\pi\). The dual beta has real part \(4\pi^2/u>2\pi\), and the exact eta transformation gives
\[
\begin{aligned}
\phi_\theta(\rho)+\frac\alpha2\log\cos\theta
\le{}&
-\frac\alpha2\log\frac u{2\pi}
+\frac{u\cos^2\theta-4\pi^2/u}{12}\\
&+\frac{2q_0}{(1-q_0)^2},
\qquad q_0=e^{-2\pi}<\frac1{530}.
\end{aligned}
\tag{29}
\]
Replace \(\cos^2\theta\) by \(\cos^2(1/10)\). The resulting function of \(u\) is strictly increasing: its derivative numerator is
\[
u^2\cos^2(1/10)-6\alpha u+4\pi^2>0
\]
because its discriminant is negative for \(\alpha\le2.0038\). At \(u=2\pi\), (29) is bounded by
\[
-\frac\pi6\sin^2(1/10)+\frac{2q_0}{(1-q_0)^2}
<-\frac7{5000}.
\tag{30}
\]
Thus throughout this hot sector,
\[
\mathcal M<-\frac1{2500}-\frac1{50}D_\Gamma.
\tag{31}
\]

For \(1/10\le\theta\le17/50\) in the remaining sector
\(\rho\ge2\pi\cos\theta\), one has \(\rho>5.9\). In (26), take
\(\theta_1=17/50\), \(\cos\theta_1>0.94\), and
\(e^{-0.94(5.9)}<1/250\). Equations (26)–(27) bound the coefficient by \(18/100\). Therefore
\(\mathcal M\le-32\theta^2/100\), proving the middle line of (25) together with (31).

Finally, when \(\theta\ge17/50\) and \(\rho\ge2\pi\cos\theta\), the global angular envelope gives directly
\[
\phi_\theta(\rho)+\frac\alpha2\log\cos\theta
\le-\frac\delta2\log\frac{\rho}{2\pi\cos\theta}\le0.
\]
Also
\[
D_\Gamma(\alpha\tan\theta)
=\frac\alpha2(\theta\tan\theta+\log\cos\theta)
\ge\frac{\theta^2}{2}\ge\frac{289}{5000}.
\tag{32}
\]
Using (15), it follows that
\[
\mathcal M\le\frac1{1000}-\frac1{50}D_\Gamma
\le-\frac1{500}D_\Gamma.
\]
Together with (31), this proves the last line of (25).

In particular, every nonzero frequency has a strict exponential loss. At infinity \(D_\Gamma(t)\) grows linearly in \(|t|\), so (24)–(25) also control the unbounded frequency tail despite its polynomial prefactor.

## Actual vacuum asymptotic

The tilted complete carrier in (18) is smooth with integrable derivatives of every order. For fixed \(c\), its Fourier transform therefore decays faster than every power. The compact signed law makes \(e^{cm(z_v+it)}\) bounded in \(t\), for fixed \(c\). Fourier inversion and the exponential absolute moments of \(\nu_c\) justify the exact inverse representation
\[
\frac{V_{c,p}}{2\pi^{c/2}}
=\frac1{2\pi}\int_{\mathbb R}
p(z_v+it)e^{cm(z_v+it)}H_c(z_v+it)\,dt.
\tag{33}
\]
This step retains the complete null factor in \(H_c\).

Set
\[
\sigma_v=m'(z_v),\qquad
\kappa_v=-\Phi_0''(\sigma_v)>0,\qquad
v_v=m''(z_v)>0,
\qquad
\Phi_0(\sigma)=\sigma+2L(2\pi e^{2\sigma}).
\]
The analytic carrier saddle near \(z_v\) has exponent
\[
k(\zeta)=\Phi_0(\sigma_\zeta)-\zeta\sigma_\zeta,
\qquad
k'(z_v)=-\sigma_v,\qquad k''(z_v)=\frac1{\kappa_v}.
\]
Its actual local expansion is
\[
H_c(\zeta)=
\sqrt{2\pi c}\,
\frac{a_v(\beta_\zeta)}{\sqrt{\kappa(\zeta)}}
e^{ck(\zeta)}(1+O(c^{-1})),
\qquad
a_v(\beta)=e^{-2L(\beta)}(1-e^{-\beta})^2>0.
\tag{34}
\]
For this fixed law the standard local analytic deformation applies on a sufficiently small fixed disk; it uses strict concavity and the positive real carrier curvature. The global estimate (25) now supplies the part not available from a local deformation alone.

The joint exponent \(m+k\) is stationary at \(z_v\), with
\[
(m+k)''(z_v)=v_v+\kappa_v^{-1}>0.
\]
Equations (24)–(25) make the complement of a shrinking central neighborhood exponentially negligible. Gaussian integration in (33) therefore proves
\[
\boxed{
\frac{V_{c,p}}{2\pi^{c/2}}
=
\frac{a_v(\beta_v)p(z_v)}
{\sqrt{1+v_v\kappa_v}}\,
e^{c[m(z_v)+k_v]}(1+o(1))
}
\tag{35}
\]
whenever \(p(z_v)\ne0\). This proves the actual sign assertion (6).

## Actual high-energy primary sign

At the second tilt \(z_t=-U\), the remote positive density has the elementary lower bound
\[
w_B(u)\cosh(Uu)\ge\frac12e^{1250}
\qquad(B\le u\le B+1).
\tag{36}
\]
The negative shell has mass below \(5000\), and its second moment below \(1/3\), after multiplication by \(\cosh(Uu)\). For every real \(t\),
\[
\int_B^{B+1}(1-\cos(tu))\,du
\ge1-\left|\frac{\sin(t/2)}{t/2}\right|
\ge\frac1{30}\min(t^2,1).
\tag{37}
\]
For \(|t|\le1\), the last estimate follows from the alternating Taylor bound for sine. For \(1\le|t|\le2\pi\), use monotonicity of \(\sin x/x\) on \([1/2,\pi]\); beyond that interval use \(|\sin x/x|\le1/\pi\).

Consequently the signed transform itself now has global damping:
\[
\boxed{
m(z_t)-\operatorname{Re}m(z_t+it)
\ge d\,\min(t^2,1),\qquad
d=\frac{e^{1250}}{60}-10000>0.
}
\tag{38}
\]
Also \(m'(U)>1\) and \(m''(U)>0\). This proves \(\beta_t<1\), the lower bound \(\gamma_t>1\) in (7), and positivity of \(m''(z_t)\).

For \(\gamma=\gamma_t\), the positive primary carrier is
\[
H_{c,\gamma}(\zeta)=
\int_{\mathbb R}e^{-\zeta s}e^s
\mathcal D(\beta(s))^{2(c-1)}
e^{-\gamma c\beta(s)}\,ds.
\tag{39}
\]
It is entire in \(\zeta\). Its phase
\[
\Phi_\gamma(\sigma)=
\sigma+2L(2\pi e^{2\sigma})-\gamma\,2\pi e^{2\sigma}
\]
is strictly concave. Formula (7) makes its saddle at \(\zeta=z_t\) satisfy
\[
\sigma_t=m'(z_t),\qquad \Phi_\gamma'(\sigma_t)=z_t.
\tag{40}
\]

There is a simple global bound requiring no positivity of the signed tilt. For every fixed integer \(N\), the positive tilted carrier density \(h_c(s)\) in (39) satisfies
\[
\frac{\|h_c^{(N)}\|_{L^1}}{\|h_c\|_{L^1}}\le C_N
\qquad(c\text{ sufficiently large}).
\tag{41}
\]
Indeed, logarithmic differentiation bounds the derivative ratio pointwise by a fixed polynomial in \(\beta+\beta^{-1}\). Its expectation under the normalized carrier stays bounded by real Laplace asymptotics: the unique saddle is fixed, and the hot and cold endpoint phases dominate every such polynomial. Integration by parts and positivity therefore give
\[
\left|\frac{H_{c,\gamma}(z_t+it)}{H_{c,\gamma}(z_t)}\right|
\le \min(1,C_N|t|^{-N}).
\tag{42}
\]
Combining (38) with (42) proves global domination of the inverse integral. The complement of any fixed central neighborhood is exponentially small; the central neighborhood has the same ordinary analytic saddle expansion as before.

Put
\[
\kappa_t=-\Phi_\gamma''(\sigma_t)>0,\qquad
v_t=m''(z_t)>0,\qquad
k_t=\Phi_\gamma(\sigma_t)-z_t\sigma_t,
\qquad a_0(\beta)=e^{-2L(\beta)}>0.
\]
The resulting actual asymptotic is
\[
\boxed{
\frac{F_{c,p}(\gamma_t c)}{2\pi^{c/2}}
=
\frac{a_0(\beta_t)p(-U)}
{\sqrt{1+v_t\kappa_t}}\,
e^{c[m(-U)+k_t]}(1+o(1)).
}
\tag{43}
\]
This proves (8). The proof evaluates one fixed finite high-energy slope; it does not assert a charge-uniform positive halfline beginning there.

## Scope

Equations (35) and (43) resolve two actual signs of the specified signed family. The original cubic cannot be repaired by reversing its overall sign. The shifted cubic (10) repairs the two evaluated signs while preserving admissibility, leaving a concrete candidate whose primary action throughout the required energy halfline is still unknown.

The argument does not exclude all signed dilation laws, all fixed odd multipliers, or families whose law or polynomial depends on \(c\). It makes no claim that the shifted cubic yields a modular-bootstrap upper bound. No previous numerical certificate was rerun.
