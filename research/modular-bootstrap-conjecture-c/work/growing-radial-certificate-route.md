# Growing radial certificate

Date: 2026-09-12. Status: an actual signed radial certificate with polynomial order in a positive linear range; Conjecture C remains open.

The moving cubic in [signed-radial-resummation-route.md](signed-radial-resummation-route.md) extends to growing degree. Uniform Gaussian-mixture estimates place all reference quadrature roots in a positive interval and force the first root a controlled distance below the mean. Two lower bounds on the cold vacuum norm, together with the exact negative-point hot action, determine a squeeze for which the full vacuum stays positive. The [linear root-floor transform theorem](root-floor-transform-route.md) then proves the primary sign on the entire energy ray.

The construction works for every integer \(1\leq n\leq A/1024\), with polynomial degree \(2n+1\), once \(A=4\pi a\geq10^6\). Taking \(n=\lfloor10^{-6}A\rfloor\) supplies, for sufficiently large \(c\), the explicit leading bound

$$
\Delta_1\leq\left(\frac16-\frac1{30000}\right)c.
\tag{1}
$$

This is weaker than the already verified published baseline in the [audited survey](../input/source/notes/large-c-modular-bootstrap.md). It advances the signed certificate construction, rather than the best current gap bound. It is a full-spectrum upper certificate, not a large-gap comparison spectrum or a counterexample.

## Exact choice of the functional

Use the notation of the preceding resummation note:

$$
A=4\pi a,\quad a=\frac{c-1}{12},\quad x=4\pi(\Delta-a),\quad h=4\pi,
$$

$$
\begin{aligned}
F_A(y)&=I_0(\sqrt{Ay})-2I_0(\sqrt{(A-h)y})+I_0(\sqrt{(A-2h)y}),\\
C_s&=e^{sA/2}(1-e^{-sh/2})^2,\\
d\nu_{s,A}(y)&=\frac{e^{-y/(2s)}F_A(y)}{2sC_s}\,dy.
\end{aligned}
\tag{2}
$$

For \(A>2h\), \(\nu_{s,A}\) is a positive probability measure on \((0,\infty)\), with all polynomial moments. Its exact vacuum identity is

$$
\mathfrak V_A[e^{-sx/2}P(x)]
=C_s\int Q\,d\nu_{s,A},\qquad Q=T_sP,
\tag{3}
$$

where

$$
T_s[x^k]=\left(\frac2s\right)^k k!L_k^{(0)}\left(\frac{x}{2s}\right),
\qquad T_{1/s}T_s=I,
\qquad
\mathfrak V_A[f]=f(-A)-2f(h-A)+f(2h-A).
$$

The Gaussian factors in \(f\) already contain the null weights in this last formula.

Fix \(A\geq10^6\), \(1\leq n\leq A/1024\), and define the following positive constants and explicit lower norm bound:

$$
c_I=\frac1{3\pi e\,2^{5/2}},\qquad
K=\frac{c_Ie^{-\sqrt5}}{64\,5^{1/4}},
$$

$$
H_{A,n}=\max\left\{
(2n)!,\quad
\frac{K\sqrt n\,e^{-n/8}}{(2n+1)\binom{2n}{n}^{\!2}}(An)^n
\right\}.
\tag{4}
$$

Choose

$$
W_{A,n}=\log\frac{8(6A)^{2n+1}}{H_{A,n}},
\qquad b=\frac{W_{A,n}}A,
\qquad s=b+\sqrt{1+b^2}.
\tag{5}
$$

These quantities depend only on \(A,n\); they do not use unknown spectrum data or the roots defined next. The proof below gives \(0<b<0.02\), so \(1<s<1.021\), and

$$
\frac{s-s^{-1}}2A=W_{A,n}
\tag{6}
$$

holds exactly.

Let \(\pi_{n+1}\) be the monic degree-\(n+1\) orthogonal polynomial for \(\nu_{s,A}\), with ordered Gaussian quadrature nodes \(\lambda_1<\cdots<\lambda_{n+1}\). Define

$$
q_n(x)=\frac{\pi_{n+1}(x)}{x-\lambda_1},\qquad
R=\lambda_1+1,\qquad
Q(x)=-(x-R)q_n(x)^2,
\qquad P=T_{1/s}Q,
\tag{7}
$$

and

$$
f(x)=e^{-sx/2}P(x)-s^{-1}e^{-x/(2s)}Q(x).
\tag{8}
$$

**Theorem.** These exact choices satisfy

$$
\mathfrak V_A[f]>0,
\qquad f(x)>0\quad(x\geq R).
\tag{9}
$$

Consequently every admissible torus spectrum has \(\Delta_1<a+R/(4\pi)\). In addition,

$$
R\leq A-\frac12\sqrt{An}+\frac{21}{10}W_{A,n}+1.
\tag{10}
$$

This is an actual radial crossing functional. The spectrum action is a finite combination of temperature derivatives at the positive temperatures \(s,1/s\), and is absolutely convergent by the same positive-temperature domination as in the resummation note. The degree \(2n+1\) refers to these derivatives; the functional generally uses infinitely many odd Laguerre rows at the self-dual point. At each fixed \(A,n\), that series has the exponentially decaying majorant proved in the resummation note. No even moments of a competing spectrum are fixed. Spin independence proves the sign simultaneously on every actual integer-spin ray.

## A positive six-dimensional Gaussian mixture

The positive second-difference identity is

$$
F_A(y)=\int_0^h\!\int_0^h
\frac{y}{4(A-u-v)}I_2(\sqrt{(A-u-v)y})\,du\,dv.
\tag{11}
$$

Put \(B=A-u-v\). It expresses \(\nu_{s,A}\) as a mixture of the densities

$$
f_B(y)=\frac{y}{2s^3B}
e^{-y/(2s)-sB/2}I_2(\sqrt{By}),
\qquad
d\omega(u,v)=\frac{s^2e^{sB/2}}{4C_s}\,du\,dv.
\tag{12}
$$

The mixing measure \(\omega\) is a probability measure: integration over \([0,h]^2\) gives one directly. Expanding \(I_2\) and integrating powers against the exponential, or performing the Gaussian integral, identifies \(f_B\) as the density of

$$
Y_B=\left\|s\sqrt B\,e_1+\sqrt s\,G\right\|^2,
\qquad G\sim N(0,I_6).
\tag{13}
$$

Its moment generating function is

$$
M_B(t)=(1-2st)^{-3}
\exp\left(\frac{s^2Bt}{1-2st}\right).
\tag{14}
$$

All subsequent Gaussian estimates hold separately for every \(B\in[A-2h,A]\), and therefore survive the positive mixture.

## Uniform location of every quadrature root

Write \(m=s^2A\), and set

$$
\begin{aligned}
D_0&=4s^{3/2}\sqrt{2An},\\
L&=s^2(A-2h)-D_0,\\
U&=m+D_0+s(\sqrt{2n}+\sqrt{2n+6})^2.
\end{aligned}
\tag{15}
$$

For all \(A>2h\), \(s>0\), and \(n\geq1\), every \((n+1)\)-node Gauss root belongs to \([L,U]\). To prove this, take any polynomial \(q\) of degree at most \(n\), and put \(p(G)=q(Y_B)\), which has Gaussian polynomial degree at most \(d=2n\). Hermite orthogonality gives

$$
\mathbb E\|\nabla p\|^2\leq d\,\mathbb Ep^2.
$$

Gaussian integration by parts then gives

$$
|\mathbb E[G_1p^2]|\leq2\sqrt d\,\mathbb Ep^2.
$$

If \(J=\mathbb E[\|G\|^2p^2]\), a second integration by parts yields

$$
J=6\mathbb Ep^2+2\mathbb E[pG\cdot\nabla p]
\leq6\mathbb Ep^2+2\sqrt{dJ\,\mathbb Ep^2}.
$$

Hence \(J\leq(\sqrt d+\sqrt{d+6})^2\mathbb Ep^2\). Substitution in

$$
Y_B=s^2B+2s^{3/2}\sqrt B\,G_1+s\|G\|^2
$$

bounds \(\mathbb E[Y_Bq(Y_B)^2]/\mathbb E q(Y_B)^2\) between \(L\) and \(U\). Mixing and applying Rayleigh–Ritz to multiplication by \(y\) on polynomials of degree at most \(n\) gives the claimed root enclosure.

In the explicit range

$$
A\geq10^6,\qquad1\leq n\leq A/1024,\qquad1\leq s\leq2,
\tag{16}
$$

these bounds imply

$$
\lambda_j\geq0.82s^2A,
\qquad U+1<5A.
\tag{17}
$$

For example, \(L/(s^2A)\geq1-8\pi/10^6-1/(4\sqrt2)>0.82\). Also \(D_0\leq A/2\), and \(s(\sqrt{2n}+\sqrt{2n+6})^2\leq A/64+24\), which proves the upper estimate in (17).

## A uniform leftward displacement

The same range (16) has the stronger first-root estimate

$$
\lambda_1\leq m-\frac12\sqrt{An}.
\tag{18}
$$

Differentiating (14) proves the exact polynomial Stein identity

$$
\mathbb E[(Y_B-6s-s^2B)p(Y_B)]
=4s\,\mathbb E[(Y_B-3s)p'(Y_B)]
-4s^2\,\mathbb E[Y_Bp''(Y_B)].
\tag{19}
$$

For completeness, one can first verify it for \(p(y)=e^{ty}\) using (14), and then compare Taylor coefficients; every Gaussian moment is finite. If \(p\) is nonnegative on \((0,\infty)\), mixing and using \(B\leq A\) replace the left side by an upper bound on \(\mathbb E[(Y-m-6s)p(Y)]\).

Choose

$$
b_0=m+D_0+s(8n+12),\qquad p(y)=(b_0-y)^{2n}.
$$

All Gauss nodes lie below \(b_0\), and \(p''\geq0\). The positive \((n+1)\)-node Gauss rule is exact through degree \(2n+1\). At each node,

$$
(\lambda_j-3s)(b_0-\lambda_j)^{2n-1}
\geq\frac{L-3s}{b_0-L}(b_0-\lambda_j)^{2n}.
$$

Therefore (19) gives the polynomial Rayleigh bound

$$
\lambda_1\leq
\frac{\mathbb E[Y(b_0-Y)^{2n}]}{\mathbb E[(b_0-Y)^{2n}]}
\leq m+6s-\frac{8sn(L-3s)}{b_0-L}.
\tag{20}
$$

The constants in (16) leave explicit room:

$$
\frac{L-3s}{s^2A}
\geq1-\frac{8\pi}{10^6}-\frac1{4\sqrt2}-\frac3{10^6}>0.82,
$$

$$
\frac{b_0-L}{2D_0}
\leq1+\frac1{32\sqrt2}+\frac3{2000\sqrt2}+\frac\pi{1000}<1.03.
$$

Thus the negative term in (20) is at least \([0.82/(1.03\sqrt2)]s^{3/2}\sqrt{An}\), while \(6s\leq0.006s^{3/2}\sqrt{An}\). Their difference exceeds \(\frac12\sqrt{An}\), proving (18). This is a finite-degree inequality with explicit uniform range, not a fixed-degree Gaussian approximation.

## Two cold norm bounds

For every real monic degree-\(n\) polynomial \(q\), uniformly in (16),

$$
\int q(y)^2\,d\nu_{s,A}(y)\geq H_{A,n}.
\tag{21}
$$

The first bound in (4) follows directly from the mixture (13). For each \(B\), the coefficient of the tensor Hermite polynomial \(\operatorname{He}_{2n}(G_1)\) in \(q(Y_B)\) is \(s^n\): it is the coefficient of \(G_1^{2n}\), and all lower powers of \(Y_B\) have smaller total degree. Its squared Gaussian norm is \((2n)!\). Hermite orthogonality therefore gives \(\mathbb E q(Y_B)^2\geq s^{2n}(2n)!\geq(2n)!\); positive mixing proves the first lower bound.

The second retains the central scale \(\sqrt{An}\). Write \(y=s^2A+\sqrt{An}\,z\), \(0\leq z\leq1\). For \(1\leq n\leq A\), \(1\leq s\leq2\), one has \(A\leq y\leq5A\). The positive Bessel integral in the preceding note gives \(I_2(v)\geq c_Ie^v/\sqrt v\) for \(v\geq1\). Restrict both variables in (11) to \([0,1/2]\). Then \(A-1\leq B\leq A\), and

$$
\frac y{4B}\geq\frac14,
\qquad(By)^{-1/4}\geq5^{-1/4}A^{-1/2},
\qquad \sqrt{Ay}-\sqrt{By}\leq\sqrt5.
$$

The completed-square exponent satisfies

$$
\sqrt{Ay}-\frac y{2s}-\frac{sA}2
=-\frac{(\sqrt y-s\sqrt A)^2}{2s}\geq-\frac n8.
$$

Inserting these inequalities in (2), with \(1/[2s(1-e^{-sh/2})^2]\geq1/4\), gives

$$
d\nu_{s,A}(s^2A+\sqrt{An}\,z)
\geq K\sqrt n\,e^{-n/8}\,dz.
\tag{22}
$$

Writing \(q(s^2A+\sqrt{An}\,z)=(An)^{n/2}q_*(z)\), the polynomial \(q_*\) is monic. Orthogonality of the monic shifted Legendre polynomial gives

$$
\int_0^1q_*(z)^2\,dz\geq
\frac1{(2n+1)\binom{2n}{n}^{\!2}}.
$$

The leading coefficient of the shifted Legendre polynomial is \(\binom{2n}{n}\), and its squared norm is \(1/(2n+1)\); subtracting its monic normalization proves the displayed minimum. Combining it with (22) proves the second term of (4), and hence (21).

## Squeeze, full vacuum, and primary sign

The squeeze in (5) is well defined and lies in (16). Both terms of \(H_{A,n}\) are at most \(A^{2n}\): for the second, use \(K\sqrt n e^{-n/8}<1\), and for the first use \((2n)!\leq(2n)^{2n}\) and \(2n\leq A\). Thus \(W_{A,n}>0\). Conversely, the factorial lower bound gives

$$
W_{A,n}\leq2n\log\frac{3eA}{n}+\log(48A).
\tag{23}
$$

The function \(u\log(3e/u)\) is increasing in the relevant interval \(0<u\leq1/1024\). Using \(\log(3e\cdot1024)<10\) and \(\log(48A)/A\leq18/10^6\) for \(A\geq10^6\), equation (23) gives \(0<W_{A,n}/A<0.02\), and hence \(1<s<1.021\).

Orthogonality in (7) gives an exact positive cold expectation:

$$
\int(y-\lambda_1)q_n(y)^2\,d\nu_{s,A}(y)=0,
\qquad
\int Q\,d\nu_{s,A}=\int q_n^2\,d\nu_{s,A}\geq H_{A,n}.
\tag{24}
$$

All \(2n+1\) roots of \(Q\), including repetitions, lie between \(0.82s^2A\) and \(U+1<5A\). In (16),

$$
0.82s^2A>2s(2n+1).
$$

The linear root-floor theorem consequently makes every monomial coefficient of \(P=T_{1/s}Q\) strictly positive. Thus \(P(x)>0\) for \(x\geq0\), while \(Q(x)=-(x-R)q_n(x)^2\leq0\) for all \(x\geq R\). Equation (8) proves the whole-ray sign in (9).

To check the complete vacuum, put \(q=e^{-h/(2s)}\), \(\delta_s=(s-s^{-1})/2\), and write

$$
\frac{\mathfrak V_A[f]}{C_s}
=\int q_n^2\,d\nu_{s,A}
-\frac{e^{-\delta_sA}}{s(1-e^{-sh/2})^2}
\left[Q(-A)-2qQ(h-A)+q^2Q(2h-A)\right].
\tag{25}
$$

All three evaluations of \(Q\) are positive, and each is at most \((6A)^{2n+1}\), since \(A>2h\) and every root lies below \(5A\). Discarding the negative middle term bounds the second contribution from above by

$$
4e^{-\delta_sA}(6A)^{2n+1}
=\frac12H_{A,n},
\tag{26}
$$

where \(2/[s(1-e^{-sh/2})^2]<4\) for \(s\geq1\), and (5)–(6) give the equality. Equations (21), (25) and (26) prove \(\mathfrak V_A[f]\geq\frac12 C_s\int q_n^2\,d\nu_{s,A}>0\). This checks the full null-subtracted vacuum at growing degree.

Finally \(s^2A=A+2sW_{A,n}\), and \(2s<21/10\). Combining this identity with (18) and \(R=\lambda_1+1\) proves (10).

## Degree dependence and a positive linear example

The second lower norm bound gives the useful refinement

$$
W_{A,n}\leq n\log\frac{576e^{1/8}A}{n}
+\log\frac{144A\sqrt n}{K}.
\tag{27}
$$

Indeed \(\binom{2n}{n}\leq4^n\) and \(2n+1\leq3n\) in (4) prove it. Together, (23) and (27) show the cost \(n\log(A/n)+O(n)+O(\log A)\). The maximum in (4) chooses the stronger available cold lower bound; (5) uses exactly the suppression needed to make the proved hot upper bound half that value. This is a concrete sufficient squeeze, not a proof of optimality among all parameters or functionals.

For any schedule \(n\to\infty\), \(n=o(A)\), with \(\log A=o(\sqrt{An})\), the error in (27) is \(o(\sqrt{An})\). Thus the actual certificate has

$$
R\leq A-\left(\frac12-o(1)\right)\sqrt{An}.
\tag{28}
$$

This includes polynomial degrees beyond \(\sqrt A\); the old quadratic root-floor criterion would not have proved their primary sign.

For a fixed linear ratio \(n/A\to\kappa\in(0,1/1024]\), equation (27) gives

$$
\limsup\frac{W_{A,n}}A
\leq\kappa\log\frac{576e^{1/8}}\kappa,
\qquad
\limsup\frac RA
\leq1-\frac12\sqrt\kappa
+\frac{21}{10}\kappa\log\frac{576e^{1/8}}\kappa.
\tag{29}
$$

At \(\kappa=10^{-6}\), use \(576e^{1/8}<700\) and \(\log(700\cdot10^6)<21\). The right side is less than \(1-1/2500\). Since \(a/c\to1/12\), this proves (1), with room for the floor in \(n=\lfloor10^{-6}A\rfloor\) and finite-charge errors.

The established range does not reach Conjecture C. Its root enclosure keeps \(R\) above a positive fraction of \(A\); approaching the desired physical coefficient \(1/12\) would require a much smaller root relative to \(A\), with simultaneous full-vacuum and primary-tail control outside the present estimates. Equation (29) is only a sufficient bound inside this family and is not an optimized radial bootstrap result.

## Verification

The Gaussian-mixture identity, every-node enclosure, Stein identity, quadrature Rayleigh argument, and explicit constants in (16)–(20) received independent derivation and review. The central monic norm estimate and its constants were independently derived and checked. The root-floor transform theorem has its own accepted full and algebra review in the linked note. A separate reviewer read this complete written certificate and accepted the norm bounds, exact squeeze, full null subtraction, primary sign, and linear-ratio conclusion. A further independent audit checked the integrated cold norm, squeeze and vacuum comparison, including all constants in (23), (26), (27) and the strict margin for (1). No mathematical correction was required.

The Bessel and Laguerre identities and the spectral convergence mechanism are the checked identities in [signed-radial-resummation-route.md](signed-radial-resummation-route.md). The monic Gaussian Hermite squared norm and shifted Legendre leading coefficient and squared norm were checked against the actual rows of [DLMF Table 18.3.1](https://dlmf.nist.gov/18.3), accessed 12 September 2026, version 1.2.7, released 15 June 2026. The lead independently checked both table rows and that version. Those checks concern the stated classical identities; the Gaussian-mixture estimates, polynomial Stein calculation and two norm bounds are derived here. No numerical optimizer, sampled positivity test, spin cutoff, or uncontrolled growing-degree orthogonal-polynomial limit is used.
