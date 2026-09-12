# Radial edge

Date: 2026-09-12. Status: exact proportional-degree construction and a limitation of its prescribed threshold; complete independent review accepted. Conjecture C remains open.

The positive reference measure and squeezed transform in [growing-radial-certificate-route.md](growing-radial-certificate-route.md) admit a simpler proportional-degree trial polynomial. Its two competing saddle points can be controlled without an asymptotic formula for the orthogonal polynomials. The construction below has prescribed primary threshold

$$
\frac{R_A}{A}\longrightarrow\frac{81}{100},
\qquad
\limsup_{c\to\infty}\frac{G_{\mathrm{torus}}(c)}c
\leq\frac{181}{1200}.
\tag{1}
$$

This substantially improves the explicit threshold of the preceding construction, but remains weaker than the already verified published baseline in the [audited survey](../input/source/notes/large-c-modular-bootstrap.md). It is a construction result, not an improvement to the current best gap bound.

For the fixed-parameter repeated-root profiles treated here, the same saddle calculation gives a rigorous obstruction to prescribed thresholds at or below \(5A/7\). That restriction concerns the root \(R_A\) at which the proof uses \(Q_A\leq0\). It does not exclude a smaller tail threshold obtained by comparing the two terms of the functional directly, and is not a universal radial obstruction.

## Exact profile and full vacuum

Keep

$$
A=4\pi a,\qquad a=\frac{c-1}{12},\qquad h=4\pi,
\qquad x=4\pi(\Delta-a).
$$

For \(A>2h\) and \(s>0\), set

$$
\begin{aligned}
F_A(y)&=I_0(\sqrt{Ay})-2I_0(\sqrt{(A-h)y})+I_0(\sqrt{(A-2h)y}),\\
C_s&=e^{sA/2}(1-e^{-sh/2})^2,\\
d\nu_{s,A}(y)&=\frac{e^{-y/(2s)}F_A(y)}{2sC_s}\,dy.
\end{aligned}
\tag{2}
$$

This is the positive probability measure proved in the preceding note. Write

$$
T_s[x^k]=\left(\frac2s\right)^k k!L_k^{(0)}\left(\frac{x}{2s}\right),
\qquad T_{1/s}T_s=I.
$$

The exact cold identity and full vacuum action are

$$
\mathfrak V_A[e^{-sx/2}P]=C_s\int T_sP\,d\nu_{s,A},
\qquad
\mathfrak V_A[f]=f(-A)-2f(h-A)+f(2h-A).
\tag{3}
$$

Fix

$$
s=\frac{23}{20},\qquad \kappa=\frac1{25},\qquad
z=\frac{3681}{2500},\qquad n=\lfloor\kappa A\rfloor,
\qquad q_A(x)=(zA-x)^n.
\tag{4}
$$

Define the exact positive norm and Rayleigh quotient

$$
N_A=\int q_A^2\,d\nu_{s,A},
\qquad
\mu_A=\frac{\int yq_A(y)^2\,d\nu_{s,A}(y)}{N_A},
\qquad R_A=\mu_A+1,
\tag{5}
$$

and let

$$
Q_A(x)=(R_A-x)q_A(x)^2,
\quad P_A=T_{1/s}Q_A,
\quad f_A(x)=e^{-sx/2}P_A(x)-s^{-1}e^{-x/(2s)}Q_A(x).
\tag{6}
$$

In particular, \(\int Q_A\,d\nu_{s,A}=N_A\) exactly. No approximation is used to define the functional.

**Theorem.** For every sufficiently large \(A\), the choices (4)–(6) satisfy

$$
\mathfrak V_A[f_A]>0,
\qquad f_A(x)>0\quad(x\geq R_A),
\qquad \frac{R_A}{A}\longrightarrow\frac{81}{100}.
\tag{7}
$$

The functional is an absolutely convergent finite combination of thermal derivatives at \(s\) and \(1/s\), by the positive-temperature domination proved in [signed-radial-resummation-route.md](signed-radial-resummation-route.md). Its polynomial degree is \(2\lfloor A/25\rfloor+1\); its expansion at the self-dual point generally contains infinitely many odd Laguerre rows. Thus (7) is an actual crossing certificate at growing degree, without fixing any even moment of a comparison spectrum. Its sign is independent of spin and covers the full physical spectrum. Equation (1) follows from \(\Delta_1<a+R_A/(4\pi)\).

## A uniform Laplace estimate

The needed large-degree estimate follows directly from the exact positive Bessel formula

$$
F_A(y)=\int_0^h\!\int_0^h
\frac{y}{4(A-u-v)}I_2(\sqrt{(A-u-v)y})\,du\,dv.
\tag{8}
$$

For fixed \(s>0\), define

$$
V_s(t)=\frac{(\sqrt t-s)^2}{2s},\qquad t\geq0.
$$

If \(\rho_A(t)\,dt=d\nu_{s,A}(At)\), then, for \(A\geq4h\),

$$
\rho_A(t)\leq C_s' A^3t^2\,e^{-AV_s(t)}\quad(t>0),
\tag{9}
$$

with a constant depending only on \(s,h\). The positive integral representation used in the preceding note gives \(I_2(v)\leq(v^2/8)e^v\): replace its exponential by \(e^v\) and integrate the remaining beta weight. In (8), its factor \((A-u-v)y/8\) cancels the denominator \(A-u-v\), leaving \(F_A(y)\leq h^2y^2e^{\sqrt{Ay}}/32\). This proves (9).

On every compact interval \([\epsilon,M]\subset(0,\infty)\), there are constants \(c_{\epsilon,M,s}>0\) and \(A_0\) such that

$$
\rho_A(t)\geq c_{\epsilon,M,s}\sqrt A\,e^{-AV_s(t)}
\quad(\epsilon\leq t\leq M,\ A\geq A_0).
\tag{10}
$$

For this lower bound, restrict both variables in (8) to \([0,1/2]\). Then \(A-1\leq A-u-v\leq A\), \(At/[4(A-u-v)]\geq t/4\), and

$$
A\sqrt t-\sqrt{(A-u-v)At}\leq\sqrt M.
$$

Apply the proved estimate \(I_2(v)\geq c_Ie^v/\sqrt v\) for \(v\geq1\), with \(c_I=(3\pi e\,2^{5/2})^{-1}\). The factor \(A\) from the density change and the factor \(A^{-1/2}\) from this estimate give (10). All constants are uniform in \(A\) and on the specified interval.

Consequently, for fixed \(z>0\), \(\kappa>0\), and any integer schedule \(n/A\to\kappa\), put

$$
\Phi(t)=2\kappa\log|z-t|-V_s(t),\qquad
\Phi(z)=-\infty.
\tag{11}
$$

Then

$$
\frac1A\log\frac{\int(zA-y)^{2n}\,d\nu_{s,A}(y)}{A^{2n}}
\longrightarrow\max_{t\geq0}\Phi(t).
\tag{12}
$$

If the maximum is unique, at \(t_0>0\), then

$$
\frac{\int y(zA-y)^{2n}\,d\nu_{s,A}(y)}
{A\int(zA-y)^{2n}\,d\nu_{s,A}(y)}\longrightarrow t_0.
\tag{13}
$$

Here is a direct justification that keeps control of the unbounded integration range and growing degree. On compact sets avoiding \(z\), the exponent \(2(n/A)\log|z-t|-V_s(t)\) converges uniformly to (11), and (9)–(10) give the usual upper and lower exponential bounds by a finite interval covering. A sufficiently small fixed neighborhood of \(z\) has the factor \(|z-t|^{2n}\) bounded by \(\eta^{\kappa A}\), and therefore contributes below the maximal rate. Near zero, (9) supplies an integrable factor \(t^2\), and the exponent is continuous there. Finally, for all sufficiently large \(A\), one has \(n/A\leq2\kappa\). For sufficiently large \(t\),

$$
2(n/A)\log|z-t|-V_s(t)\leq-\frac{t}{8s}.
$$

The upper bound (9) therefore controls the tail, including its first moment, by an exponentially decaying integral. Splitting off any fixed neighborhood of the unique maximizer proves concentration there and uniform integrability, which yield (13). If there are two maximizers, every subsequential Rayleigh limit lies between them. These estimates are uniform along \(n/A\to\kappa\), and do not assume fixed polynomial degree.

## Two stationary points and exact constants

Write \(u=\sqrt t\). The exponent becomes

$$
\Psi(u)=2\kappa\log|z-u^2|-\frac{(u-s)^2}{2s}.
$$

It has one maximum on \((0,\sqrt z)\), at \(v\in(0,\min(s,\sqrt z))\), and one on \((\sqrt z,\infty)\), at \(w>\max(s,\sqrt z)\). They are characterized by

$$
z=v^2+\frac{4s\kappa v}{s-v},
\qquad
z=w^2-\frac{4s\kappa w}{w-s}.
\tag{14}
$$

The two right sides are strictly increasing on their respective domains: their derivatives are \(2v+4s^2\kappa/(s-v)^2\) and \(2w+4s^2\kappa/(w-s)^2\). The derivative of \(\Psi\) at zero is positive, while \(\Psi\to-\infty\) at \(\sqrt z\) and at infinity. These facts prove the assertions about the two possible global maxima.

For (4), the lower saddle is exactly \(v=9/10\). Direct rational substitution in the second increasing function in (14) gives

$$
\frac32<w<\frac{1503}{1000}.
\tag{15}
$$

The elementary bounds

$$
\log\frac{414}{625}>-\frac{21}{50},
\qquad \log\frac{79}{100}<-\frac{23}{100},
\qquad \log\frac{6181}{2500}<\frac{91}{100}
\tag{16}
$$

give

$$
\begin{aligned}
\Psi(v)&> -\frac{2}{25}\frac{21}{50}-\frac5{184}>-0.060774,\\
\Psi(w)&< -\frac{2}{25}\frac{23}{100}-\frac{49}{920}<-0.071660.
\end{aligned}
\tag{17}
$$

For the upper bound, (15) implies \(w^2-z<79/100\) and \((w-s)^2/(2s)>49/920\). Thus \(v^2=81/100\) is the unique global maximum, with a strict rate margin exceeding \(0.0108\). Equations (12)–(13) now prove

$$
\log N_A=2n\log A+A\Psi(v)+o(A),
\qquad \frac{\mu_A}{A}\longrightarrow\frac{81}{100}.
\tag{18}
$$

The bounds (16) require no numerical logarithm evaluation. For the first and third, truncate the positive exponential series at degrees three and four, respectively. For the second, the series bound

$$
e^x\leq1+x+\frac{x^2}{2(1-x/3)}\quad(0\leq x<3)
$$

at \(x=23/100\) gives \(e^{23/100}<63/50\), and \((79/100)(63/50)<1\). The factorial inequality behind this series bound is \(k!\geq2\cdot3^{k-2}\) for \(k\geq2\).

## Primary sign and complete vacuum comparison

The roots of \(Q_A\) are \(R_A\) once and \(zA\) with multiplicity \(2n\). Equation (18) gives

$$
\frac{\min(R_A,zA)}A\longrightarrow\frac{81}{100}
>4s\kappa=\frac{23}{125}.
$$

Thus, eventually, every root exceeds \(2s(2n+1)\). The [root-floor transform theorem](root-floor-transform-route.md) makes all coefficients of \(P_A=T_{1/s}Q_A\) strictly positive. Hence \(P_A(x)>0\) for \(x\geq0\), and \(Q_A(x)\leq0\) for \(x\geq R_A\), proving the entire tail sign in (7).

Set \(\delta_s=(s-s^{-1})/2\) and \(b_s=e^{-h/(2s)}\). The complete vacuum is

$$
\frac{\mathfrak V_A[f_A]}{C_s}
=N_A-\frac{e^{-\delta_sA}}{s(1-e^{-sh/2})^2}
\left[Q_A(-A)-2b_sQ_A(h-A)+b_s^2Q_A(2h-A)\right].
\tag{19}
$$

For sufficiently large \(A\), all roots of \(Q_A\) are positive, so the three displayed evaluations are positive and at most \(Q_A(-A)\). Dropping the negative middle term bounds the hot contribution above by

$$
C_s''e^{-\delta_sA}(A+R_A)A^{2n}(z+1)^{2n},
\tag{20}
$$

where \(C_s''=(1+b_s^2)/[s(1-e^{-sh/2})^2]\) is fixed. Since \(\delta_s=129/920\), equations (16)–(18) give

$$
\delta_s+\Psi(v)-2\kappa\log(z+1)
>\frac{129}{920}-\frac{42}{1250}-\frac5{184}-\frac{182}{2500}
>0.0066.
\tag{21}
$$

Dividing (20) by (18) therefore gives a ratio tending to zero exponentially in \(A\). In particular, (19) is at least \(N_A/2>0\) for every sufficiently large \(A\). This proves the full vacuum claim, including both null subtractions, and completes (7).

## A parameter limitation of the repeated-root profile

The following restriction is independent of the coefficient positivity condition. Fix arbitrary constants \(s>1\), \(z>0\), \(\kappa>0\), and an integer schedule \(n/A\to\kappa\). Use \(q_A=(zA-x)^n\), and let \(R_A\geq0\) be any sequence with \(R_A=O(A)\). Define \(Q_A=(R_A-x)q_A^2\) and \(f_A\) by (6).

**Proposition.** If the full vacuum \(\mathfrak V_A[f_A]\) is positive for all sufficiently large \(A\), then

$$
\liminf_{A\to\infty}\frac{R_A}{A}>\frac57.
\tag{22}
$$

This concerns the parameter \(R_A\), hence the threshold supplied by \(Q_A\leq0\). It does not assert that \(f_A\) is negative anywhere below \(R_A\).

To prove the proposition, first note that the complete hot bracket has no exponential cancellation:

$$
\frac{Q_A(h-A)}{Q_A(-A)}\longrightarrow
e^{-2\kappa h/(z+1)},\qquad
\frac{Q_A(2h-A)}{Q_A(-A)}\longrightarrow
e^{-4\kappa h/(z+1)}.
$$

Indeed the factor from \(R_A+A\) tends to one uniformly for \(R_A\geq0\), and the paired-root factors have the displayed limits. Consequently the bracket divided by \(Q_A(-A)\) tends to

$$
\left(1-e^{-h/(2s)-2\kappa h/(z+1)}\right)^2>0.
\tag{23}
$$

The full cold term is \((R_A-\mu_A)N_A\). Positivity of the vacuum therefore forces \(R_A>\mu_A\) eventually. If the upper saddle is uniquely dominant, (13) gives \(\mu_A/A\to w^2>s^2>1\), and (22) follows. Otherwise the lower saddle \(v\) is also a global maximizer, and every subsequential Rayleigh limit is at least \(v^2\). The rate of the hot term is \(2\kappa\log(z+1)-\delta_s\); the rate of the cold norm is \(\Psi(v)\). Since \(R_A-\mu_A=O(A)\), a necessary condition for positive vacuum is

$$
E:=\delta_s+\Psi(v)-2\kappa\log(z+1)\geq0.
\tag{24}
$$

The lower saddle and its equal-potential mirror \(2s-v\) have the same quadratic part in \(\Psi\). Global maximality therefore implies

$$
z\geq\frac{v^2+(2s-v)^2}{2}=s^2+(s-v)^2.
$$

This also holds if the mirror equals \(\sqrt z\), when its logarithm is \(-\infty\). Combining this inequality with stationarity (14), and putting \(D=z-v^2\), gives

$$
D=\frac{4s\kappa v}{s-v}\geq2s(s-v),
\qquad \kappa\geq\kappa_0:=\frac{(s-v)^2}{2v}.
\tag{25}
$$

Writing \(C=v^2+1\), the necessary exponent is

$$
E=v-\frac C{2s}+2\kappa\log\frac D{D+C}.
$$

At fixed \(s,v\), the last term is decreasing in \(\kappa\), because \(\log(1+u)>u/(1+u)\) for \(u>0\). Thus (25), followed by \(\log(1+u)\geq2u/(2+u)\), gives, with \(t=s/v>1\) and \(c=C/v^2\),

$$
\frac Ev\leq
1-\frac c{2t}
-\frac{2c(t-1)^2}{4t(t-1)+c}.
\tag{26}
$$

The numerator after multiplication by the positive denominator \(2t[4t(t-1)+c]\) is

$$
\mathcal N(c,t)=4(2-c)t^2(t-1)+2ct-c^2.
$$

For \(c\geq12/5\), this is strictly decreasing in \(c\): on writing \(u=t-1\geq0\),

$$
\partial_c\mathcal N=-4u^3-8u^2-2u+2-2c<0.
$$

At \(c=12/5\),

$$
\mathcal N(12/5,1+u)
=-\frac{24}{25}+\frac{16}{5}u-\frac{16}{5}u^2-\frac85u^3
\leq-\frac4{25}<0.
\tag{27}
$$

If \(v^2\leq5/7\), then \(c=1+1/v^2\geq12/5\), so (26)–(27) contradict (24). Therefore \(v^2>5/7\). Every subsequential Rayleigh limit is at least this fixed \(v^2\), and \(R_A>\mu_A\), proving (22).

The prescribed-threshold infimum of this fixed-parameter repeated-root mechanism therefore lies between \(5/7\) and \(81/100\), with the lower endpoint excluded for every individual profile. The exact optimum in that interval is not determined. Parameters with no fixed finite positive limit, non-repeated paired roots, and a direct sign comparison below \(R_A\) fall outside the proposition.

## Verification

The positive reference measure, Bessel lower bound, exact transform and convergence statement are the proved and source-checked results in the two linked preceding notes. The growing-degree Laplace estimates, exact rational parameter choice, full vacuum rate comparison and restricted threshold obstruction are derived here. The concrete parameter and vacuum calculation received independent algebraic review. A separate reviewer read the complete written artifact and accepted the density normalization, all regions of the growing-degree Laplace argument including the tail first moment, rational saddle and logarithm bounds, full null subtraction, primary sign, convergence, and physical coefficient. The exact rational lower margin in (21) is \(191/28750>0.0066\). A further independent review accepted the limitation proof and its prescribed-parameter scope. No mathematical correction was required. No sampled tail sign, high-degree numerical optimizer, or uncontrolled orthogonal-polynomial asymptotic is used.
