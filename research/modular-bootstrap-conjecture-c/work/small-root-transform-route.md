# A small simple root in the radial transform

Date: 12 September 2026. This note removes the minimum-root requirement on the single sign-transition root in the [linear root-floor theorem](root-floor-transform-route.md). A simple root as small as \(2s\) is compatible with nonnegative inverse-transform coefficients when the other roots exceed a suitable linear function of their number. The boundary threshold is sharp as a uniform guarantee based only on the other roots' lower bound.

The application supplies the full primary-ray sign for an actual signed radial functional, including when its threshold is \(O(1)\) in the shifted energy coordinate. A separate vacuum argument nevertheless excludes approaching Conjecture C with the particular threshold \(x\geq r\) supplied by the root-sign proof when \(s\geq1\), at every degree schedule. These are restrictions and capabilities of the stated root criterion, not a universal radial-functional result. Conjecture C remains unresolved.

## Statement

Use the polynomial transform

\[
T_s[x^k]
=\left(\frac2s\right)^k k!L_k^{(0)}\left(\frac{x}{2s}\right),
\qquad T_{1/s}T_s=I,\qquad s>0.
\tag{1}
\]

For \(m\geq1\), define

\[
Q(x)=(r-x)\prod_{j=1}^m(u_j-x),\qquad
P=T_{1/s}Q,\qquad U_m=2s(m+2).
\tag{2}
\]

**Theorem.** If

\[
r\geq2s,\qquad u_j\geq U_m\quad(1\leq j\leq m),
\tag{3}
\]

then every monomial coefficient of \(P\) is nonnegative. More precisely, in coefficientwise order,

\[
P(x)\succeq
T_{1/s}\bigl[(2s-x)(U_m-x)^m\bigr]\succeq0.
\tag{4}
\]

The polynomial on the right has positive coefficients in degrees \(0,\ldots,m-1,m+1\), and its degree-\(m\) coefficient is zero. Every coefficient of \(P\) is strictly positive unless simultaneously \(r=2s\) and all \(u_j=U_m\).

At \(r=2s\), the lower bound \(U_m\) is the sharp uniform lower-root guarantee for this coefficient property. Also, no threshold \(r<2s\) can have a guarantee based only on a finite lower bound for the \(u_j\), without an upper restriction on them.

There is no parity requirement in the algebraic theorem. For the radial functional application, \(m\) will be even.

## Equal roots at the boundary

For a common other root \(U\), put \(t=U/(2s)\), and define the formal coefficients

\[
H_m(z;t)
=(1-z)^m\exp\left(\frac{tz}{1-z}\right)
=\sum_{n\geq0}h_n^{(m)}(t)z^n.
\tag{5}
\]

The equal-root transform identity from the root-floor note is

\[
[x^\ell]T_{1/s}(U-x)^m
=C_{m,\ell}h_{m-\ell}^{(m)}(t),
\qquad
C_{m,\ell}
=s^{2\ell}\frac{m!}{\ell!}(2s)^{m-\ell},
\quad 0\leq\ell\leq m.
\tag{6}
\]

It follows directly by expansion of (1). The formal coefficients are \(h_n^{(m)}(t)=L_n^{(-m-1)}(-t)\); no orthogonality property with this negative parameter is used.

Differentiate (5). The exact identity

\[
(1-z)^2H_m'(z;t)=[t-m+mz]H_m(z;t)
\]

gives \(h_0=1,\ h_1=t-m\), and

\[
(n+1)h_{n+1}
=(2n+t-m)h_n+(m-n+1)h_{n-1},
\qquad n\geq1.
\tag{7}
\]

At the boundary \(t=m+2\), this becomes

\[
h_0=1,\qquad h_1=2,\qquad
h_{n+1}-2h_n
=\frac{m-n+1}{n+1}h_{n-1}.
\tag{8}
\]

In particular, \(h_n>0\) through \(n=m+1\), and \(h_{n+1}>2h_n\) for \(1\leq n\leq m\). The difference for \(n=0\) is zero.

The elementary product identity

\[
(r-x)(U-x)^m
=(U-x)^{m+1}+(r-U)(U-x)^m
\tag{9}
\]

allows both terms to use the same generating function. Indeed,

\[
H_{m+1}(z;t)=(1-z)H_m(z;t),
\]

so for \(0\leq\ell\leq m\), with \(n=m-\ell\),

\[
\begin{aligned}
[x^\ell]T_{1/s}[(r-x)(U-x)^m]
=C_{m,\ell}\bigl[
2s(m+1)h_{n+1}
+(r-U-2s(m+1))h_n
\bigr].
\end{aligned}
\tag{10}
\]

The remaining leading coefficient in degree \(m+1\) is \(s^{2m+2}\).

At \(r=2s,\ U=U_m=2s(m+2)\), the bracket in (10) is

\[
2s(m+1)(h_{n+1}-2h_n).
\]

For \(0\leq\ell\leq m-1\), equations (8) and (10) therefore give the explicit positive coefficient

\[
2s(m+1)C_{m,\ell}
\frac{\ell+1}{m-\ell+1}
h_{m-\ell-1}^{(m)}(m+2)>0.
\tag{11}
\]

For \(\ell=m\), it is zero. This proves the precise boundary claim in (4).

## Increasing the roots

First keep \(r=2s\) and all other roots equal. We prove nonnegative coefficients for every \(U\geq U_m\), by induction on \(m\).

The auxiliary case \(m=0\) is

\[
T_{1/s}(2s-x)=s^2x\succeq0.
\tag{12}
\]

For \(m\geq1\),

\[
\frac{\partial}{\partial U}
T_{1/s}[(2s-x)(U-x)^m]
=m\,T_{1/s}[(2s-x)(U-x)^{m-1}].
\tag{13}
\]

The induction hypothesis makes the right side coefficientwise nonnegative throughout \(U\geq U_m\), since \(U_m>U_{m-1}\). Integration from the established boundary value proves the equal-root assertion at all \(U\geq U_m\).

Now write \(u_j=U_m+v_j\), \(v_j\geq0\). The positive subset expansion is

\[
(2s-x)\prod_{j=1}^m(u_j-x)
=\sum_{S\subseteq\{1,\ldots,m\}}
\left(\prod_{j\in S}v_j\right)
(2s-x)(U_m-x)^{m-|S|}.
\tag{14}
\]

For \(k=m-|S|\geq1\), one has \(U_m\geq U_k\); each transformed term is nonnegative by the equal-root assertion. The case \(k=0\) uses (12). Keeping just the empty subset proves the first inequality in (4) for \(r=2s\).

Finally,

\[
Q(x)
=(2s-x)\prod_j(u_j-x)
+(r-2s)\prod_j(u_j-x).
\tag{15}
\]

The last transformed product has strictly positive coefficients by the earlier root-floor theorem, because every \(u_j\geq2s(m+2)>2sm\). Thus increasing \(r\) preserves (4), and makes every coefficient positive when \(r>2s\).

If \(r=2s\) but one other root is strictly larger than \(U_m\), all degrees except \(m\) are already strictly positive by (11) and the leading term. The degree-\(m\) coefficient, computed next, is also strictly positive. This proves the full strictness statement.

## Sharpness and exact coefficient test

For the degree-\(m+1\) polynomial (2), direct expansion of (1) gives

\[
[x^{m+1}]P=s^{2m+2},\qquad
[x^m]P
=s^{2m}\left(r+\sum_{j=1}^m u_j-2s(m+1)^2\right).
\tag{16}
\]

At \(r=2s\), equal other roots \(u_j=U\) give

\[
[x^m]P=m\,s^{2m}\bigl[U-2s(m+2)\bigr].
\tag{17}
\]

Any smaller uniform lower-root threshold therefore permits equal roots with a negative coefficient. This proves sharpness for the boundary choice \(r=2s\). For \(r>2s\), (3) is a convenient sufficient criterion and is not asserted to be the optimal threshold for that \(r\).

Conversely, fix \(r<2s\), and let the other roots all tend to \(+\infty\). The constant coefficient has the polynomial asymptotic

\[
[x^0]T_{1/s}[(r-x)(U-x)^m]
=(r-2s)U^m+O_{m,r,s}(U^{m-1})<0
\tag{18}
\]

for sufficiently large \(U\). Thus no finite lower bound on the other roots can give a uniform coefficient guarantee at this smaller \(r\).

One may also isolate the simple-root operation directly. If

\[
B(x)=T_{1/s}\prod_{j=1}^m(u_j-x)=\sum_{\ell=0}^m b_\ell x^\ell,
\]

then conjugating multiplication by \(x\) through (1) gives

\[
P=(r-2s+s^2x)B+(4-4sx)B'+4xB'',
\]

and hence

\[
[x^\ell]P
=s^2b_{\ell-1}
+(r-2s-4s\ell)b_\ell
+4(\ell+1)^2b_{\ell+1},
\tag{19}
\]

where out-of-range coefficients vanish. This is an exact test for a proposed profile, not an additional positivity premise. The coefficient criterion above controls cancellations in (19) through the formal recurrence and positive root expansion.

## Full primary-ray application and its limit

Take \(m=2n\geq2\), and pair the other roots:

\[
Q(x)=(r-x)\prod_{i=1}^n(u_i-x)^2,\qquad
P=T_{1/s}Q.
\tag{20}
\]

Under

\[
r\geq2s,\qquad u_i\geq4s(n+1),
\tag{21}
\]

the theorem gives \(P\succeq0\) with positive leading coefficient. Since \(r>0\), one has \(P(x)>0\) for \(x\geq r\), while \(Q(x)\leq0\) there. Consequently

\[
f_{s,P}(x)
=e^{-sx/2}P(x)-s^{-1}e^{-x/(2s)}Q(x)>0
\qquad(x\geq r).
\tag{22}
\]

This covers the entire unbounded primary ray, including every paired root. Exact modular action and spectral convergence follow from the preceding [resummation proof](signed-radial-resummation-route.md) at each finite degree.

The sign-change threshold \(r\) is no longer required to be proportional to degree. If the paired roots exceed \(\gamma A\), and \(s\leq s_{\max}\), then every schedule with \(\limsup n/A<\gamma/(4s_{\max})\) satisfies their part of (21) eventually, while \(r=2s\) remains allowed by the primary sign.

The full vacuum requirement remains

\[
f_{s,P}(-A)-2f_{s,P}(4\pi-A)+f_{s,P}(8\pi-A)>0.
\tag{23}
\]

The theorem does not supply (23) for a small \(r\). In the [growing certificate](growing-radial-certificate-route.md), the simple root is fixed by a positive-reference Rayleigh quotient, and the paired roots are the remaining Gauss nodes. Reducing the first node can also move those other nodes; their lower bounds in (21) must still be checked. No inference that the existing certificate reaches \(r/A\to0\), or that every radial functional satisfies these sufficient root conditions, is made.

## A remaining vacuum obstruction inside this root class

The small simple root in (21) does not suffice for a small-threshold certificate. In fact the lower bound imposed on the paired roots has a separate vacuum cost at every degree.

Let \(A>2h\), \(h=4\pi\), \(s>0\), and let \(q\in\mathbb R[x]\) be a nonzero degree-\(n\) polynomial, \(n\geq1\), all of whose roots obey \(u_i\geq4s(n+1)\). For the positive Bessel probability measure in the growing-certificate note, define

\[
\mathcal R(q)=
\frac{\int yq(y)^2\,d\nu_{s,A}(y)}
{\int q(y)^2\,d\nu_{s,A}(y)}.
\tag{24}
\]

**Proposition.** Under these hypotheses,

\[
\boxed{\mathcal R(q)\geq\frac{s^2(A-2h)}{32}.}
\tag{25}
\]

If \(r>0\), \(Q=(r-x)q^2\), and \(P=T_{1/s}Q\), a positive full vacuum action additionally requires

\[
r>\mathcal R(q)\geq\frac{s^2(A-2h)}{32}.
\tag{26}
\]

Thus, for \(s\geq1\), the particular threshold \(a+r/(4\pi)\) supplied by the proof \(Q\leq0\) on \(x\geq r\) cannot approach the conjectured coefficient \(1/12\) at any degree schedule. The bound (25) is a necessary floor for this parameter \(r\), not a sharp characterization of the functional's true sign threshold. The same functional could conceivably already be positive on a ray starting at \(x_0<r\), through cancellation of its two Gaussian terms. Such an earlier ray, arbitrary paired-root distributions, general signed polynomials and unrestricted radial functionals are not excluded.

### A Gaussian lower bound at smaller degree

Write \(B_0=A-2h>0\). The reviewed positive mixture representation expresses \(\nu_{s,A}\) as a mixture, with \(B\in[B_0,A]\), of

\[
Y_B=\|s\sqrt B\,e_1+\sqrt s\,G\|^2,\qquad G\sim N(0,I_6).
\tag{27}
\]

For \(p(G)=q(Y_B)\), Gaussian polynomial degree is at most \(2n\), so Hermite orthogonality and integration by parts give

\[
\mathbb E\|\nabla p\|^2\leq2n\,\mathbb Ep^2,\qquad
\|\mathbb E[Gp^2]\|
=2\|\mathbb E[p\nabla p]\|
\leq2\sqrt{2n}\,\mathbb Ep^2.
\]

Jensen's inequality under the probability proportional to \(p^2\,d\gamma_6\) yields

\[
\frac{\mathbb E[Y_Bp^2]}{\mathbb Ep^2}
\geq
\bigl(s\sqrt B-2\sqrt{2sn}\bigr)_+^2.
\]

The bound is uniform in \(B\), and positive mixing therefore proves

\[
\mathcal R(q)\geq
\bigl(s\sqrt{B_0}-2\sqrt{2sn}\bigr)_+^2.
\tag{28}
\]

When \(n\leq sB_0/32\), this is at least \(s^2B_0/4\), already stronger than (25). No hypothesis on the roots was needed in this case.

### A positive density slope at larger degree

The component density in (27) is

\[
f_B(y)=\frac{y}{2s^3B}
e^{-y/(2s)-sB/2}I_2(\sqrt{By}),\qquad y>0.
\tag{29}
\]

The positive integral representation of \(I_2\) used in the earlier resummation proof implies, for \(z>0\),

\[
\frac{I_2'(z)}{I_2(z)}\geq1-\frac1{2z}.
\tag{30}
\]

Here is a direct justification. Up to its positive constant and factor \(z^2\), that integral is \(\int_{-1}^1e^{zt}(1-t^2)^{3/2}\,dt\). For \(V=1-t\), the tilted density is proportional to

\[
e^{-zV}V^{3/2}(2-V)^{3/2}\mathbf1_{(0,2)}(V).
\]

It is a gamma density of shape \(5/2\) and rate \(z\), multiplied by a nonnegative decreasing function. Such multiplication lowers the mean: the covariance of an increasing variable and a decreasing function is nonpositive, as follows by using two independent copies. Thus \(\mathbb EV\leq5/(2z)\). Logarithmic differentiation of the integral gives \(I_2'/I_2=2/z+1-\mathbb EV\), proving (30).

Equations (29)–(30) give

\[
\frac{d}{dy}\log f_B(y)
\geq-\frac1{2s}+\frac{\sqrt B}{2\sqrt y}+\frac3{4y}.
\]

A mixture's logarithmic derivative is the corresponding positive density-weighted average. Writing \(v_{s,A}(y)\) for the density of \(\nu_{s,A}\), one obtains

\[
\frac{d}{dy}\log v_{s,A}(y)
\geq-\frac1{2s}+\frac{\sqrt{B_0}}{2\sqrt y}+\frac3{4y}.
\tag{31}
\]

Now suppose \(n\geq sB_0/32\), and set \(L=s^2B_0/16\). The paired-root bound implies

\[
L\leq2sn<\tfrac12\min_i u_i.
\]

On \(0<y\leq L\), no root occurs, and

\[
\frac{d}{dy}\log q(y)^2
=-2\sum_{i=1}^n\frac1{u_i-y}
\geq-\frac{4n}{\min_i u_i}
\geq-\frac1s.
\]

Combining this with (31) and \(\sqrt{B_0}/(2\sqrt y)\geq2/s\) shows that \(q(y)^2v_{s,A}(y)\) is strictly increasing on \((0,L]\). Any nonnegative density increasing on that interval has conditional mean at least \(L/2\) there. To see this, pair the points \(y\) and \(L-y\) in its integral against \(y-L/2\). All mass beyond \(L\) also has mean at least \(L/2\). Therefore

\[
\mathcal R(q)\geq L/2=s^2B_0/32.
\]

Together with the smaller-degree case, this proves (25).

### Any fixed positive linear root floor

The same argument has a useful qualitative extension. Fix \(\rho>0\), and assume only \(u_i\geq\rho sn\), with all roots real. Put

\[
\theta_\rho=\min\left\{\frac{\rho}{64},
\frac{\rho^2}{(\rho+8)^2},\frac12\right\},
\qquad c_\rho=\frac{\theta_\rho}{2}>0.
\tag{31a}
\]

Then

\[
\mathcal R(q)\geq c_\rho s^2(A-2h).
\tag{31b}
\]

Indeed, the case \(n\leq sB_0/32\) still gives \(s^2B_0/4\), at least the stated bound. Otherwise choose \(L=\theta_\rho s^2B_0\). Its first defining bound ensures \(L\leq\min_i u_i/2\). Thus the logarithmic derivative of \(q^2\) is at least \(-4/(\rho s)\) on \((0,L]\). Its second defining bound ensures

\[
\frac{1}{2s\sqrt{\theta_\rho}}
\geq\frac1{2s}+\frac4{\rho s}.
\]

Equation (31) again makes the full weighted density increasing there, and its mean is at least \(L/2\). This proves (31b). At \(\rho=4\), this reproduces \(c_\rho=1/32\), with the harmless stronger floor \(4s(n+1)\) used in (25).

### The full hot vacuum has a positive sign

All roots of \(Q=(r-x)q^2\) are positive. Consequently \(Q>0,\ Q'<0,\ Q''>0\) on the negative axis. The function \(g(x)=e^{-x/(2s)}Q(x)\) satisfies

\[
g''(x)=e^{-x/(2s)}
\left(Q''(x)-s^{-1}Q'(x)+(4s^2)^{-1}Q(x)\right)>0
\quad(x<0).
\]

Since \(A>2h\), its full vacuum difference is the positive double integral

\[
g(-A)-2g(h-A)+g(2h-A)
=\int_0^h\!\int_0^h g''(-A+u+v)\,du\,dv>0.
\tag{32}
\]

The exact cold identity gives

\[
\mathfrak V_A[f_{s,P}]
=C_s\bigl(r-\mathcal R(q)\bigr)\int q^2\,d\nu_{s,A}
-s^{-1}\mathfrak V_A[g],
\quad C_s=e^{sA/2}(1-e^{-sh/2})^2>0.
\]

Positive full action therefore forces \(r>\mathcal R(q)\), proving (26). In particular, if \(s\geq1\), the threshold \(a+r/(4\pi)\) furnished by the root-sign proof (21)–(22) exceeds \(a+(a-2)/32\). Its asymptotic coefficient is bounded below by \(11/128>1/12\). This restricts that root-sign threshold; it is not an upper bound on admissible spectra, an exclusion of earlier positivity of the same functional, or a universal radial-bootstrap barrier.

More generally, (31b) excludes reaching C through the threshold \(x\geq r\) with any fixed positive floor \(u_i\geq\rho sn\), when \(s\geq1\). If a sequence with \(A\to\infty\), \(r>0\), positive paired roots, positive full vacuum and \(s\geq1\) were to have \(r/A\to0\), it would necessarily have \(\min_i u_i/(sn)\to0\). Otherwise a subsequence with a fixed positive lower bound would contradict (31b).

The explicit estimates give two stronger necessary scales for such a sequence:

\[
\boxed{
\liminf\frac{n}{sA}\geq\frac18,\qquad
\frac{\min_i u_i}{n}\longrightarrow0.
}
\tag{33}
\]

For the first, (28) and \(r>\mathcal R(q)\) imply

\[
n\geq
\frac{(s\sqrt{A-2h}-\sqrt r)_+^2}{8s}.
\]

Divide by \(sA\), use \(s\geq1\), and pass to the lower limit. For the second, write \(U=\min_i u_i\) and \(\rho=U/(sn)\), which tends to zero by the preceding argument. For \(0<\rho\leq1\), the minimum in (31a) is \(\rho^2/(\rho+8)^2\), so \(c_\rho\geq\rho^2/162\). Since (31b) is an explicit pointwise bound for every parameter choice, it applies to these varying values of \(\rho\). Therefore

\[
\frac rA>
\left(1-\frac{2h}{A}\right)\frac{(U/n)^2}{162},
\]

which proves the second limit. These necessary scales concern the simple-root threshold, and do not assert existence or sufficiency of the required root distribution.

## Verification

The generating identity used in (5) is the formal Laguerre identity already sourced and independently checked in [root-floor-transform-route.md](root-floor-transform-route.md). The new recurrence, boundary coefficients, induction, subset expansion and sharpness calculations are derived explicitly here.

A bounded standard-library exact-integer calculation checked the boundary \(s=1,r=2,U=2(m+2)\) through \(1\leq m\leq40\); it found nonnegative coefficients throughout. This was a diagnostic before the all-degree proof, not its justification. No retained executable or numerical output was added. Independent complete-artifact review accepted equations (1)–(33), with a separate algebra check of the scaling, sharpness and multiplication operator. A separate narrow review accepted the hot-vacuum sign. Review required the real-polynomial hypothesis and the asymptotic assumptions explicitly, and narrowed the obstruction to the threshold \(a+r/(4\pi)\) furnished by the root-sign criterion: earlier positivity of the same functional through cancellation is not excluded. Those corrections are included. Both necessary scales in (33) were independently derived and accepted.
