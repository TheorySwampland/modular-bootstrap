# Signed radial resummation

Date: 2026-09-12. Status: an explicit valid resummed radial certificate, with a subleading improvement at leading slope \(1/6\); a sharp leading-order restriction on the specified single-temperature polynomial family. Conjecture C remains open.

This note constructs a signed infinite odd-Laguerre profile whose vacuum action is positive and whose primary action is positive on the entire required energy ray. With \(a=(c-1)/12\), it proves, for sufficiently large \(c\),

$$
\Delta_1\leq
2a-\sqrt{\frac a\pi}
+\frac1\pi\log(4\pi a)
+\frac{7+8\pi/(e^{2\pi}-1)}{4\pi}+o(1).
\tag{1}
$$

Its leading coefficient is still \(1/6\), and the applicable published bounds in the [audited survey](../input/source/notes/large-c-modular-bootstrap.md) are stronger. The point of (1) is an exact signed construction beyond the coefficient cone excluded in [linear-odd-crossing-route.md](linear-odd-crossing-route.md), with no finite-spin or energy-grid sign test.

The family consists of a polynomial times one Gaussian and its Fourier-odd projection. At any fixed squeeze \(s>1\), even arbitrary signed polynomials of degree \(D=o(a)\) have sharp asymptotic physical positivity threshold \((1+s^2)a\). A positive small linear degree range is also excluded below any fixed smaller threshold. When the squeeze approaches one, every fixed polynomial degree retains the lower leading threshold \(2a\). These restrictions concern this specified resummation family, not the whole radial odd space or full mixed crossing.

## Exact functional and convergence

Use

$$
x=4\pi E=4\pi(\Delta-a),\qquad A=4\pi a,\qquad h=4\pi.
\tag{2}
$$

For \(s>0\), define the polynomial transform

$$
T_s[x^k]=\left(\frac2s\right)^k k!L_k^{(0)}\left(\frac{x}{2s}\right),
\qquad
f_{s,P}(x)=e^{-sx/2}P(x)-s^{-1}e^{-x/(2s)}Q(x),
\quad Q=T_sP.
\tag{3}
$$

The radial two-dimensional Fourier transform, with \(x=2\pi|v|^2\), maps the first Gaussian polynomial to the second. Differentiating the Gaussian transform \(s^{-1}e^{-x/(2s)}\) proves (3) on each monomial, and applying it twice gives \(T_{1/s}T_s=I\). Thus \(f_{s,P}\) is Fourier odd.

The full, unnormalized physical vacuum action is

$$
\mathfrak V_A[f]=f(-A)-2f(h-A)+f(2h-A).
\tag{4}
$$

There are no additional null weights in (4): the Gaussian factors already include them. Here the full reduced thermal sum, including the vacuum, is

$$
M(s)=e^{sA/2}(1-e^{-sh/2})^2+\sum_\alpha d_\alpha e^{-s x_\alpha/2}.
$$

Its exact thermal equation is \(M(s)=s^{-1}M(1/s)\). Applying the finite differential operator \(P(-2\partial_s)\), with the coefficients of \(P\) held fixed, gives

$$
\mathfrak V_A[f_{s,P}]+\sum_\alpha d_\alpha f_{s,P}(x_\alpha)=0.
\tag{5}
$$

All terms converge absolutely for every admissible spectrum. Polynomial factors at either positive temperature are bounded by a constant times a slightly slower positive Boltzmann weight. Consequently \(\mathfrak V_A[f]>0\) and \(f(x)\geq0\) for \(x\geq R\) give a full-spectrum gap certificate at \(g=a+R/(4\pi)\). Its spin independence makes the same sign valid on every actual integer-spin ray.

This functional also has a controlled actual odd-Laguerre expansion. Put \(t=(s-1)/(s+1)\), and, for \(s>1\), define

$$
a_n=P(-2\partial_s)\left[\frac2{s+1}t^n\right].
$$

Then

$$
f_{s,P}(x)=2e^{-x/2}\sum_{n\ {\rm odd}}a_nL_n^{(0)}(x).
\tag{6}
$$

For fixed \(A,s,P\), \(|a_n|\leq C(n+1)^{\deg P}t^{n-\deg P}\). To justify exchanging this resummation with the spectrum, choose \(t<\rho<1\). Cauchy's coefficient estimate in the Laguerre generating function gives, for \(x\geq0\),

$$
\left|e^{-x/2}L_n^{(0)}(x)\right|
\leq\frac{\rho^{-n}}{1-\rho}
\exp\left[-\frac{1-\rho}{2(1+\rho)}x\right].
\tag{7}
$$

Indeed the minimum of \(\operatorname{Re}(z/(1-z))\) on \(|z|=\rho\) is \(-\rho/(1+\rho)\). Summing the geometric-polynomial coefficient majorant in (7) leaves a positive-temperature Boltzmann bound. The finitely many negative-energy primary terms, if present, and the three vacuum rows cause no convergence problem. Thus (6) is an actual convergent odd resummation, without assigning even moments of a reference spectrum.

## Positive vacuum measure

Assume \(A>2h\), and set

$$
\begin{aligned}
F_A(y)&=I_0(\sqrt{Ay})-2I_0(\sqrt{(A-h)y})+I_0(\sqrt{(A-2h)y}),\\
q_s&=e^{-sh/2},\qquad C_s=e^{sA/2}(1-q_s)^2,\\
d\nu_{s,A}(y)&=\frac{e^{-y/(2s)}F_A(y)}{2sC_s}\,dy.
\end{aligned}
\tag{8}
$$

This is a positive probability measure. Positivity follows from the power series of \(I_0\): its coefficient at degree \(k\) contains the nonnegative second difference \(A^k-2(A-h)^k+(A-2h)^k\), strictly positive for \(k\geq2\). The elementary Laplace identity

$$
\frac1{2s}\int_0^\infty e^{-y/(2s)}I_0(\sqrt{By})\,dy=e^{sB/2}
$$

proves the normalization, by positive termwise integration. The Fourier transform evaluated at the three imaginary vacuum radii, or the same generating identity applied to monomials, gives

$$
\mathfrak V_A[e^{-sx/2}P(x)]
=C_s\int Q(y)\,d\nu_{s,A}(y),\qquad P=T_{1/s}Q.
\tag{9}
$$

Let \(Y\) have law \(\nu_{s,A}\), and denote its mean, variance and third central moment by \(\mu,v,w\). All three are explicit. Put

$$
\eta_s=\frac{2hq_s}{1-q_s},\qquad
\kappa_s=\frac{2h^2q_s}{(1-q_s)^2},\qquad
\zeta_s=\frac{2h^3q_s(1+q_s)}{(1-q_s)^3}.
$$

Then

$$
\begin{aligned}
\mu&=s^2(A+\eta_s)+2s,\\
v&=4s^3(A+\eta_s)+4s^2-s^4\kappa_s,\\
w&=24s^4(A+\eta_s)+16s^3-12s^5\kappa_s+s^6\zeta_s.
\end{aligned}
\tag{10}
$$

These formulas follow by differentiating the exact moment generating function

$$
\mathbb E e^{\lambda Y}
=\frac1{1-2s\lambda}
\frac{C_{s/(1-2s\lambda)}}{C_s},
\qquad \lambda<\frac1{2s}.
\tag{11}
$$

In particular, uniformly for \(1\leq s\leq2\), \(\mu=s^2A+O(1)\), \(v=4s^3A+O(1)\), and \(w=24s^4A+O(1)\).

## A signed cubic with full tail positivity

Define

$$
\lambda_\pm=\mu+\frac{w}{2v}\pm
\sqrt{v+\frac{w^2}{4v^2}},
\qquad u=\lambda_+,\qquad R=\lambda_-+2,
\tag{12}
$$

and take

$$
Q(x)=-(x-R)(x-u)^2,\qquad P=T_{1/s}Q.
\tag{13}
$$

The variance is strictly positive. The number \(\lambda_-\) is the minimum of

$$
\frac{\mathbb E[Y(Y-z)^2]}{\mathbb E[(Y-z)^2]},
$$

attained at \(z=u\). Writing \(d=z-\mu\), the ratio is \(\mu+(w-2dv)/(v+d^2)\); differentiation proves (12) directly. Consequently

$$
\mathbb E Q(Y)=2\mathbb E(Y-u)^2
=2[v+(u-\mu)^2]=16s^3A+O(\sqrt A).
\tag{14}
$$

The transform in (13) is the following exact polynomial:

$$
\begin{aligned}
P(x)={}&s^6x^3+s^4(R+2u-18s)x^2\\
&+s^2[u^2+2Ru-8s(R+2u)+72s^2]x\\
&+Ru^2-2s(u^2+2Ru)+8s^2(R+2u)-48s^3.
\end{aligned}
\tag{15}
$$

Since \(R,u=s^2A+O(\sqrt A)\), every displayed coefficient is positive for sufficiently large \(A\), uniformly for \(1\leq s\leq2\). Thus \(P(x)>0\) for \(x\geq0\). Also \(Q(x)\leq0\) for every \(x\geq R\), directly from (13). It follows that

$$
f_{s,P}(x)>0\qquad(x\geq R).
\tag{16}
$$

This proof covers the full unbounded primary ray, including the double zero of \(Q\); it requires no interpolation of a sampled sign.

Now choose the moving squeeze

$$
s=1+\frac{2\log A}{A}.
\tag{17}
$$

The full vacuum is positive. To retain every null contribution, write it exactly as

$$
\frac{\mathfrak V_A[f_{s,P}]}{C_s}
=2[v+(u-\mu)^2]
-\frac{e^{-\delta_s A}}{s(1-q_s)^2}
\left[Q(-A)-2q_{1/s}Q(h-A)+q_{1/s}^2Q(2h-A)\right],
\quad \delta_s=\frac{s-s^{-1}}2.
\tag{18}
$$

For (17), \(\delta_s A=2\log A+o(1)\). Moreover, for each \(j=0,1,2\),

$$
A^{-3}Q(jh-A)\longrightarrow8,
\qquad q_s,q_{1/s}\longrightarrow e^{-h/2}.
$$

Thus the second term in (18), divided by \(A\), tends to eight; by (14), its first term divided by \(A\) tends to sixteen. Therefore

$$
\frac{\mathfrak V_A[f_{s,P}]}{C_s A}\longrightarrow8>0.
\tag{19}
$$

Equations (5), (16) and (19) prove the gap bound with exact threshold \(a+R/(4\pi)\) for all sufficiently large \(A\). Expanding (10)–(12) gives

$$
\begin{aligned}
R&=s^2A-2s^{3/2}\sqrt A+s^2\eta_s+5s+2+O(A^{-1/2})\\
&=A-2\sqrt A+4\log A+7+\eta_1+o(1),
\end{aligned}
\tag{20}
$$

which proves (1). The coefficients of \(P\) depend on \(A\), but are held constant when applying the differential functional at the chosen value of \(s\).

### Coefficient positivity at growing degree

There is a uniform sufficient condition for retaining the primary sign mechanism with higher signed polynomials. Let \(d\) be odd, let \(r_1,\ldots,r_d\geq R_0>0\), and put

$$
Q(x)=\prod_{j=1}^d(r_j-x),\qquad P=T_{1/s}Q.
$$

If

$$
R_0>\frac{s(d+1)^2}{2},
\tag{21a}
$$

then every monomial coefficient of \(P\) is positive. Repeated roots are allowed, so this applies to \(Q=-(x-r)\prod_i(x-u_i)^2\).

To prove it, let \(e_k\) be the elementary symmetric polynomial of degree \(k\) in the \(d\) roots. The coefficient of \(x^\ell\) in \(P\) is exactly

$$
s^{2\ell}\sum_{j=0}^{d-\ell}(-1)^j
\frac{(2s)^j}{j!}
\left(\frac{(\ell+j)!}{\ell!}\right)^2e_{d-\ell-j}.
\tag{21b}
$$

The inequality \(e_{k-1}/e_k\leq k/[(d-k+1)R_0]\) follows by counting the ways to enlarge a \((k-1)\)-element subset. Therefore the ratio of consecutive absolute summands in (21b) is at most

$$
\frac{2s(\ell+j+1)(d-\ell-j)}{(j+1)R_0}
\leq\frac{s(d+1)^2}{2(j+1)R_0}<1.
$$

Pairing consecutive terms in the finite alternating sum proves strict positivity. In fact its value is at least

$$
s^{2\ell}e_{d-\ell}
\left[1-\frac{s(d+1)^2}{2R_0}\right]>0.
$$

Thus roots bounded below by a fixed positive multiple of \(A\), with \(s\) bounded above, retain this positivity for \(d=o(\sqrt A)\), and throughout an explicit sufficiently small \(d/\sqrt A\) range. This is only the primary sign part of the construction. It does not bound the hot vacuum relative to the positive reference expectation at growing degree, or prove that the required roots and Rayleigh expectation have the necessary uniform behavior. Those estimates remain necessary before claiming a growing-degree certificate.

The subsequent [linear root-floor theorem](root-floor-transform-route.md) improves this sufficient condition to \(R_0>2sd\), with a sharp uniform threshold and an explicit coefficientwise lower bound. Roots above a fixed positive multiple of \(A\) then permit a positive linear degree range. The separate [growing radial certificate](growing-radial-certificate-route.md) supplies uniform Gauss-node estimates and full vacuum control in such a range. It yields an eventual coefficient \(1/6-1/30000\), still weaker than the published baseline.

## Fixed squeeze and growing polynomial order

There is a uniform restriction on all signed polynomials in (3), including coefficients with arbitrarily large charge dependence and degenerate vacuum values.

**Theorem.** Fix \(s>1\) and \(0<\epsilon<s^2\). There are constants \(c,C,\delta>0\), depending only on \(s,\epsilon\), such that, for sufficiently large \(A\), no nonzero polynomial of degree at most \(D\) can satisfy both

$$
\mathfrak V_A[f_{s,P}]>0,
\qquad f_{s,P}(x)\geq0\quad(x\geq(s^2-\epsilon)A),
\tag{21}
$$

whenever \(1\leq D\leq\delta A\) and

$$
C D\log(eA/D)\leq cA.
\tag{22}
$$

In particular the exclusion holds for every \(D=o(A)\), and for a sufficiently small positive fixed ratio \(D/A\). The constants are not optimized. The dependence on \(s-1\) matters; this theorem does not supply a uniform moving-squeeze estimate as \(s\downarrow1\).

Here is a proof exposing the degree dependence. Write \(m=s^2A\), \(S=\sqrt{AD}\), \(z=(x-m)/S\), and normalize the coefficient Euclidean norm of \(Q(m+Sz)\) to one. Positive scalar normalization preserves both signs in (21). Let \(I=[(s^2-\epsilon)A,(s^2+\epsilon)A]\); taking \(\delta\) small puts the core \(0\leq z\leq1\) inside \(I\).

Three elementary bounds will be used, with positive constants depending only on \(s,\epsilon\):

$$
\begin{aligned}
d\nu_{s,A}(m+Sz)&\geq e^{-C_0D}\,dz\quad(0\leq z\leq1),\\
\mathbb E Q(Y)^2&\leq e^{C_0D},\\
\mathbb E[|Q(Y)|\mathbf1_{Y\notin I}]&\leq e^{C_0D-c_0A}.
\end{aligned}
\tag{23}
$$

For the first, the positive second-difference identity is

$$
F_A(x)=\int_0^h\!\int_0^h
\frac{x}{4(A-v-w)}I_2(\sqrt{(A-v-w)x})\,dv\,dw.
$$

The positive integral representation \(I_2(u)=u^2(3\pi)^{-1}\int_{-1}^1e^{ut}(1-t^2)^{3/2}\,dt\), restricted to \(1-1/u\leq t\leq1-1/(2u)\), gives \(I_2(u)\geq c e^u/\sqrt u\) for \(u\geq1\). Substitution in (8) uses

$$
\sqrt{Ax}-\frac{x}{2s}-\frac{sA}{2}
=-\frac{(\sqrt x-s\sqrt A)^2}{2s}.
$$

On the core this exponent is bounded below by \(-C_sD\); replacing \(A\) by \(A-2h\) costs only a constant. The Jacobian \(dx=S\,dz\) supplies a prefactor proportional to \(\sqrt D\), proving the first bound in (23).

For the other bounds, (11) gives

$$
\log\mathbb E e^{\lambda(Y-m)}
\leq4s^3A\lambda^2+C_s|\lambda|,
\qquad |\lambda|\leq\frac1{4s}.
\tag{24}
$$

The linear term in \(A\) cancels exactly. Applying \(|u|^{2D}\leq(2D)!\lambda^{-2D}(e^{\lambda u}+e^{-\lambda u})\) with \(\lambda=\sqrt{D/(4s^3A)}\) bounds the normalized \(2D\)-th moment by \(e^{C_sD}\) after decreasing \(\delta\). Cauchy–Schwarz bounds the coefficient-normalized polynomial by these moments. A fixed Chernoff parameter of order \(\epsilon/s^3\) bounds \(\nu_{s,A}(I^c)\) by \(e^{-c_{s,\epsilon}A}\); another Cauchy–Schwarz inequality proves (23).

Whole-ray positivity in (21) implies on \(I\)

$$
Q(x)\leq s e^{-\delta_s x}|P(x)|
\leq\exp[-c_1A+C_1D\log(eA/D)]=:\tau.
\tag{25}
$$

For the polynomial estimate, the monomial formula (3) gives

$$
|T_{1/s}x^k|\leq(s^2x+2sk)^k\quad(x\geq0).
$$

Expanding \((x-m)^k\) therefore bounds \(|T_{1/s}z^k|\) on \(I\) by \((C_s\sqrt{A/D})^k\). This proves (25) without assuming a sign or a size bound on the original coefficients.

On the grid \(z_j=j/D\), \(0\leq j\leq D\), a Lagrange polynomial has coefficient \(\ell^1\) norm at most \((4e)^D\). Interpolating a coefficient-normalized polynomial consequently forces some \(|Q(m+Sz_j)|\geq e^{-C_2D}\). If \(\tau\) is smaller than half this value, (25) forces that grid value to be negative. Since \(|\partial_zQ|\leq D\sqrt{D+1}\) on the core, a one-sided core interval of length at least \(e^{-C_3D}\) retains a negative value of magnitude at least \(e^{-C_3D}\). Its negative integral, using (23), is at most \(-e^{-C_4D}\). On the rest of \(I\), (25) bounds the positive integral by \(\tau\). Thus

$$
\mathbb E Q(Y)\leq-e^{-C_4D}
+\tau+e^{C_0D-c_0A}.
\tag{26}
$$

Finally the second, hot vacuum term in (18), now with arbitrary \(Q\), has absolute value at most

$$
\exp[-\delta_s A+C_5D\log(eA/D)]
\tag{27}
$$

after division by \(C_s\). This follows by evaluating the same normalized polynomial at the three negative vacuum points. Choosing \(c,C,\delta\) in (22) to make each positive error in (26)–(27) smaller than one quarter of \(e^{-C_4D}\), equation (9) gives \(\mathfrak V_A[f]<0\). This proves the theorem.

The leading threshold is sharp in this family. At fixed \(s>1\), take \(P(x)=x+B\), with \(B=A+\eta_s+1\). Its cold vacuum is exactly \(C_s\), its hot vacuum is exponentially smaller, and \(Q=B+2/s-x/s^2\). Therefore its vacuum is positive for large \(A\), and its whole primary ray is positive for \(x\geq s^2B+2s=s^2A+O_s(1)\). Together with (21), this establishes the leading coefficient \((1+s^2)/12\) at every sublinear degree schedule that permits degree one.

## Coalescing squeeze at fixed degree

For completeness, fixed polynomial degree cannot remove the leading \(2a\) barrier by any approach \(s=s(A)\to1\), including approaches much faster than (17). This conclusion allows arbitrary charge-dependent coefficients and does not assume a nonzero leading vacuum value.

Fix a degree bound \(d\). Set \(H(x)=e^{x/2}f_{s,P}(x)\), \(\alpha=(1-s)/2\) and \(\beta=(1-1/s)/2\). This exponential polynomial solves

$$
(\partial_x-\alpha)^{d+1}(\partial_x-\beta)^{d+1}H=0.
\tag{28}
$$

Let \(N=2d+2\), \(r_A=\max(|\alpha|,|\beta|,A^{-1/2})=o(1)\), and normalize \(\max_{k<N}|H^{(k)}(A)|/r_A^k=1\). A nonzero function admits this normalization by uniqueness for (28). The companion matrix in the coordinate \(z=r_A(x-A)\) has uniformly bounded coefficients. It follows that \(|H(x)|\leq C_d e^{C_dr_A|x-A|}\). Compactness of normalized initial data and of \(\alpha/r_A,\beta/r_A\in[-1,1]\), followed by ODE uniqueness, gives a uniform positive lower bound on \(\int_{-1}^1|H(A+z/r_A)|\,dz\).

If \(f\geq0\) for \(x\geq(1-\epsilon)A\), the packet \(|x-A|\leq1/r_A\leq\sqrt A\) is nonnegative. The positive kernel in the exact identity

$$
\mathfrak V_A[f]
=-\frac12\int_0^\infty e^{-x/2}F_A(x)H(x)\,dx
\tag{29}
$$

is at least \(c e^{A/2}/\sqrt A\) on this packet. Hence its positive contribution is at least \(c_d e^{A/2}/(r_A\sqrt A)\). The possible negative part lies below \((1-\epsilon)A\); there the completed-square exponent is at most \(A/2-c_\epsilon A\), whereas the ODE bound costs only \(e^{o(A)}\). Its integral is exponentially smaller. All integrals converge, since \(s\to1\) and \(H\) has fixed polynomial degree. Thus (29) gives \(\mathfrak V_A[f]<0\), excluding a positive-vacuum certificate at that threshold.

The argument does not give a uniform result for growing degree while \(s\to1\). That joint regime, especially polynomial order proportional to \(A\), remains the main unclosed part of this family. The signed cubic above improves a subleading term precisely while retaining the leading threshold required by this fixed-degree result.

## Verification and scope

The exact Gaussian transform, Bessel probability measure, three cumulants, Rayleigh minimizer, explicit cubic coefficients, full vacuum subtraction, moving-squeeze asymptotic, and positive-temperature convergence received independent derivation and review. An independent reviewer also checked the coalescing fixed-degree ODE argument. The growing-degree fixed-s core and tail estimates were separately checked. The reviewer then read the complete written artifact, including the growing-degree coefficient positivity lemma, and accepted it after one correction: the remainder in (14) is \(O(\sqrt A)\), not \(O(1)\). That correction does not change the exact formulas, positive vacuum limit, or gap expansion. The corrected artifact was reread and accepted.

The lead checked the actual HTML formulas and hypotheses of [DLMF 10.32.2](https://dlmf.nist.gov/10.32.E2) and [DLMF 18.12.13](https://dlmf.nist.gov/18.12.E13) on 12 September 2026, using DLMF version 1.2.7, released 15 June 2026. The former, specialized to \(\nu=2\), supplies the positive integral representation used for the \(I_2\) lower bound; the latter, specialized to \(\alpha=0\), supplies the Laguerre generating function used in (7). These source checks concern the stated identities. The estimates and certificate above are derived here, and no further source theorem is invoked.

No numerical optimization is used. Equation (1) is an upper certificate applicable to the full class, but does not improve the best published leading coefficient and does not approach the coefficient required by Conjecture C. The family obstructions are not existence theorems for large-gap modular spectra. Neither they nor the successful cubic settle the general signed radial or mixed problem.
