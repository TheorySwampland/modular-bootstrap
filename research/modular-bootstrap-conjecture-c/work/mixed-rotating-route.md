# Mixed rotating degree and projected multiplication

Date: 12 September 2026. This note continues the [rotating functional target](rotating-route.md#functional-target) beyond the common positive Laguerre combination excluded in [the earlier rotating analysis](rotating-functional-route.md). The desired conclusion remains an exact vacuum-positive functional with nonnegative action on every integer-spin primary above $g=(1/12+\varepsilon)c$, for every fixed $\varepsilon>0$ and all sufficiently large $c$.

There is no such certificate here. The new results concern the full finite family with independently weighted rapidities and degrees. Its representation is injective after restricting to even rapidity measures. On the $C_c^2$ density subfamily, positive multiplication by $\Delta^2-J^2$ never preserves modular oddness, but exact projection gives an explicit recurrence within the family. Projection can destroy primary positivity: an exact integer-spin counterexample survives replacement of the rapidity atom by smooth compact densities. Repeating the projected multiplier also fails on every odd iterate of the atomic seed, at arbitrarily high derivative order. Moreover, every atomic iterate has negative exact vacuum action for $c\geq25$, including the even iterates not excluded by that primary-tail test.

These facts identify a necessary construction step for this route: a signed correction must control the sign of the projected kernel itself. The sign of an unprojected physical multiplier does not provide that control.

## Independent rapidity representation

Write

$$
a=\frac{c-1}{12}>0,\qquad E=\Delta-a,\qquad
t_u=2\pi(E\cosh u-J\sinh u),\qquad
f_n(t)=e^{-t}L_n(2t).
\tag{1}
$$

Consider the finite family

$$
K(E,J)=\sum_{n=0}^N\int_{\mathbb R}f_n(t_u)\,d\mu_n(u),
\tag{2}
$$

where each $\mu_n$ is a finite signed real, even measure, and all supports lie in a compact interval. Restricting to even measures is essential: without this restriction the parity-averaged formulation has the odd measures as a null space. No symmetry of the spectrum is assumed.

Introduce the entire momentum variables

$$
x^2=E+J,\qquad y^2=E-J,\qquad
t_u=\pi(e^{-u}x^2+e^u y^2).
\tag{3}
$$

The variables may be imaginary on physical primaries; all kernels below are even entire functions in each variable. With Fourier convention

$$
\widehat F(\xi,\eta)=
\int_{\mathbb R^2}F(x,y)e^{-2\pi i(x\xi+y\eta)}\,dx\,dy,
$$

the squeezed radial Laguerre identity is

$$
\mathcal F[f_n(t_u)]=(-1)^n f_n(t_{-u}).
\tag{4}
$$

One can verify (4) by applying the Gaussian Fourier integral to the generating function

$$
\sum_{n\geq0}z^n f_n(t)
=\frac1{1-z}\exp\left(-\frac{1+z}{1-z}t\right).
$$

The squeeze in (3) has determinant one, so its Fourier transform reverses $u$ without an extra factor. Consequently, for even measures the exact odd Fourier projector

$$
\Pi_-=\frac{1-\mathcal F}{2}
\tag{5}
$$

retains precisely the odd $n$ in (2). These are exact $S$ functionals, as established through the thermal generating coordinates in [the Fourier-product note](fourier-product-route.md). Compact rapidity and finite degree justify the full spectral sum using the majorant

$$
C(1+\Delta)^N e^{-2\pi e^{-U}\Delta},
\qquad |u|\leq U.
\tag{6}
$$

Every statement is at fixed $c$ and fixed finite degree. The degree, support, and coefficients may depend on $c$ and may have degree proportional to $c$; no uniform estimate in the degree is being inferred.

**Proposition 1.** If (2) vanishes on all primaries

$$
J\in\mathbb Z,\qquad \Delta=E+a>|J|,\qquad \Delta\geq g
\tag{7}
$$

for some finite $g$, then every $\mu_n$ is zero. If (2) is nonnegative on this domain, and $N$ is its largest nonzero index, then

$$
\frac{(-2)^N}{N!}\,\mu_N\geq0
\tag{8}
$$

as a measure. In particular, the highest measure of an odd family must be nonpositive.

To prove this, use the actual integer-spin tests

$$
J=j\longrightarrow\infty,\qquad
E=j\coth v,\qquad
t_u=\lambda_j(v)\cosh(u-v),\qquad
\lambda_j(v)=\frac{2\pi j}{\sinh v},
\tag{9}
$$

with $v$ in a compact subinterval of $(0,\infty)$. Multiply the action by $e^{\lambda_j}\lambda_j^{1/2-N}/\sqrt{2\pi}$ and integrate against a nonnegative smooth test function of $v$. The Gaussian approximate identity proved in [the rapidity localization lemma](rotating-functional-route.md#a-measure-sign-forced-by-large-integer-spin) gives the limit

$$
\frac{(-2)^N}{N!}\int\phi\,d\mu_N.
\tag{10}
$$

Every lower degree has an additional uniformly vanishing factor $\lambda_j^{n-N}$. The same bounds work for signed measures of finite total variation, including singular measures. Evenness covers negative rapidity. The test $J=0$, normalized by $e^{2\pi E}(2\pi E)^{-N}$, detects the remaining atom at zero. This proves (8). Applying the argument to a zero kernel gives $\mu_N=0$, and descent proves injectivity.

This statement constrains the independent-degree target itself. It does not force all lower measures to be nonpositive, and therefore does not exclude a signed correction.

## Exact projected multiplier

First use the Lorentz polynomial

$$
C=(2\pi)^2(E^2-J^2).
\tag{11}
$$

Suppose the coefficients in an odd family are even densities $b_n\in C_c^2(\mathbb R)$. Set

$$
G_n(t)=f_n(t)+4\sum_{j<n}(-1)^{n-j}(n-j)f_j(t).
\tag{12}
$$

The elementary Laguerre identities

$$
f_n'=-f_n-2\sum_{j<n}f_j,\qquad
t f_n=\frac{2n+1}{2}f_n-\frac{n+1}{2}f_{n+1}
-\frac n2 f_{n-1}
\tag{13}
$$

give $G_n''=f_n$. Since

$$
\partial_u^2G_n(t_u)
=t_uG_n'(t_u)+(t_u^2-C)G_n''(t_u),
$$

one has the exact identity

$$
\int b_n C f_n(t_u)\,du
=\int\left[b_n\{t_u^2f_n(t_u)+t_uG_n'(t_u)\}
-b_n''G_n(t_u)\right]du.
\tag{14}
$$

There are no boundary terms. Applying (13), then retaining the odd indices, yields the following recurrence for the contribution of an odd degree $n$ to $\Pi_-(C K)$:

| Output degree | Output density contributed by $b_n$ |
| --- | --- |
| $n+2$ | $\dfrac{(n+1)(n+2)}4\,b_n$ |
| $n$ | $\dfrac{n(3n-1)}2\,b_n-b_n''$ |
| $n-2$, when $n\geq3$ | $\left[\dfrac{n(n-1)}4-4n+6\right]b_n-8b_n''$ |
| Odd $j\leq n-4$ | $-(4j+2)b_n-4(n-j)b_n''$ |

The contributions from different input degrees are added. This is an exact recurrence, with finite support preserved. For example,

$$
\Pi_-\left(C\int b f_1(t_u)\,du\right)
=\int\left[\frac32 b f_3(t_u)+(b-b'')f_1(t_u)\right]du.
\tag{15}
$$

Thus the projection produces independently weighted degrees even from a single common density. Repeated use is legitimate for $C_c^\infty$ densities; for $m$ iterations it is enough to start with the corresponding finite number of derivatives, at least $C_c^{2m}$.

The same expansion exhibits the highest even term removed by projection. For input degree $n$ its degree $n+1$ density is

$$
-\frac{(n+1)(2n+1)}2\,b_n.
\tag{16}
$$

For the physical positive multiplier

$$
M=\Delta^2-J^2=\frac{C}{4\pi^2}+2aE+a^2,
\tag{17}
$$

the $E$ term contributes another highest even density. Choose the antiderivative $H_n'=f_n$ in the span of $f_0,\ldots,f_n$. Then

$$
\int b_n E f_n(t_u)\,du
=\frac1{2\pi}\int
\left[b_n\cosh u\,t_u f_n(t_u)
+(b_n\sinh u)'H_n(t_u)\right]du.
\tag{18}
$$

The antiderivative involves only degrees at most $n$. Hence the degree $n+1$ coefficient in (18) is $-(n+1)\cosh(u)b_n/(4\pi)$.

If $N$ is the largest nonzero odd degree, the maximal even density in $M K$ is therefore

$$
-(N+1)\left[
\frac{2N+1}{8\pi^2}+\frac{a\cosh u}{2\pi}
\right]b_N(u).
\tag{19}
$$

It cannot vanish when $a>0$ and $b_N\ne0$. Lower degrees cannot reach degree $N+1$, and Proposition 1 prevents a hidden cancellation between rapidities. Thus no nonzero finite odd family with $C_c^2$ densities is preserved by multiplying by $M$. This argument does not extend injectivity to distributional rapidity coefficients arising from derivatives of singular measures.

## Projection does not preserve primary positivity

The loss of an inherited sign in (19) is not merely the absence of a sign theorem. There is an explicit counterexample.

Start with the atomic seed at zero rapidity,

$$
K_0(E,J)=-f_1(2\pi E)
=e^{-t}(2t-1),\qquad t=2\pi E,\quad j=2\pi J.
\tag{20}
$$

For any $g>a+1/(4\pi)$ this seed is positive throughout (7). The physical multiplier $M$ is positive whenever $\Delta>|J|$.

Direct Fourier differentiation, or (14) with derivatives moved onto the kernel before taking the atomic limit, gives

$$
\begin{aligned}
\Pi_-(M K_0)=e^{-t}\bigg\{&
\frac{2t^3-7t^2+8t-5/2+j^2(5-2t)}{4\pi^2}\\
&+\left(a^2+\frac{3a}{2\pi}\right)(2t-1)
\bigg\}.
\end{aligned}
\tag{21}
$$

In particular, $\Pi_-(E K_0)=3K_0/(4\pi)$. On the allowed integer-spin sequence

$$
J\longrightarrow\infty,\quad J\in\mathbb Z,\qquad
E=J-\frac a2,\qquad
\Delta=J+\frac a2,
\tag{22}
$$

the braces in (21) equal

$$
-\frac{4\pi a+2}{4\pi^2}\,t^2+O_a(t).
\tag{23}
$$

They are strictly negative for all sufficiently large integer $J$. These primaries are inside the actual domain: $\Delta>|J|$ and they exceed every fixed gap. The witness uses a positive fixed chiral weight $a/4$, not a forbidden chiral primary.

The failure persists with smooth finite measures. Choose $U>0$ so small that

$$
g e^{-U}-a\cosh U>\frac1{4\pi}.
\tag{24}
$$

For every even nonnegative normalized smooth density $b$ supported in $[-U,U]$,

$$
K_b(E,J)=-\int b(u)f_1(t_u)\,du>0
\tag{25}
$$

on the full primary domain, because $t_u>1/2$ there. First fix a sufficiently large integer-spin witness from (22), at which (21) is strictly negative. Then concentrate such densities at zero. After integration by parts, the projected action is an integral of $b$ against a smooth kernel, so it tends to (21). It is therefore negative for all sufficiently narrow choices of $b$.

This gives an actual smooth compact example with $K_b>0$ and $M K_b>0$ on every allowed primary, but $\Pi_-(M K_b)<0$ on an allowed integer-spin primary. In the fixed-margin contradiction target, $g-a=\varepsilon c+1/12>1/(4\pi)$ for all sufficiently large $c$, so the example applies in that regime too. It is a failure of a proposed construction rule, not a torus spectrum or a Conjecture C counterexample.

## Repeated projected multiplication

There is a useful all-order diagnostic for this particular seed. On an odd Fourier kernel, define

$$
\mathscr L K=\Pi_-(M K).
$$

In the momentum variables of (3), it is the exact differential operator

$$
\mathscr L=
\frac12\left[
x^2y^2+\frac{\partial_x^2\partial_y^2}{16\pi^4}
+a(x^2+y^2)-\frac{a}{4\pi^2}(\partial_x^2+\partial_y^2)
+2a^2
\right].
\tag{26}
$$

This operator commutes with Fourier transform and preserves the odd eigenspace. The atomic iterate $\mathscr L^mK_0$ is a Gaussian times a polynomial of degree $2m+1$ in $(x^2,y^2)$. It has maximal rapidity Laguerre index $2m+1$ when derivatives of the atom are retained as compact distributions. Such distributions are outside Proposition 1; starting instead with a $C_c^\infty$ density gives the corresponding finite-density recurrence.

Let

$$
T_y=y^2+\frac{\partial_y^2}{4\pi^2}.
$$

For fixed $y$, the leading polynomial power of $x$ in an iterate is

$$
\mathscr L^mK_0
=2\pi\,2^{-m}x^{2m+2}e^{-\pi x^2}
\left[T_y^m e^{-\pi y^2}\right]
+e^{-\pi x^2}\,O_{a,m,y}(x^{2m}).
\tag{27}
$$

The coefficient follows by induction. Acting on $e^{-\pi x^2}x^{2k}h(y)$, the terms of maximal $x$ degree in (26) are $x^{2k+2}T_yh/2$. The two terms involving $a x^2$ cancel at this degree, while derivatives of the polynomial in $x$ contribute lower powers.

At $y=iv$, $v>0$, analytic continuation gives

$$
\left.T_y^m e^{-\pi y^2}\right|_{y=iv}
=(-1)^m
\left[v^2+\frac{\partial_v^2}{4\pi^2}\right]^m
e^{\pi v^2}.
\tag{28}
$$

The expression after $(-1)^m$ is strictly positive. To see this without an asymptotic approximation, conjugate the operator by $e^{\pi v^2}$: it preserves nonnegative coefficients of a polynomial in $v^2$, starting from the constant polynomial $1$.

On (22), $y^2=-a/2$ and $x^2=2J-a/2$. Equations (27)–(28) prove that every odd $m$ gives a strictly negative action for all sufficiently large integer $J$. This holds at every finite odd iteration count, including an odd $m(c)$ proportional to $c$ after $c$ has been fixed. As above, at each fixed $m$ and fixed negative witness, sufficiently narrow $C_c^\infty$ rapidity densities preserve the violation.

This primary-tail argument does not exclude even $m$, a signed polynomial in $\mathscr L$, or general independently weighted rapidity densities. The narrow smooth density may depend on $m$ and on the chosen witness; no uniform negative tail is claimed for a previously fixed nonzero-width density.

## Exact vacuum sign of the iterated atomic family

The vacuum gives a separate obstruction that covers all atomic iterates, including even $m$. It also covers the larger finite family

$$
K=\sum_{m=0}^{M_0}\eta_m\mathscr L^m
\left[-\sum_{\substack{n\leq N\\n\ \mathrm{odd}}}
\alpha_n f_n\!\left(\pi(x^2+y^2)\right)\right],
\qquad
\eta_m,\alpha_n\geq0,
\tag{29}
$$

provided both coefficient sums are nonzero. These are exact finite Fourier-odd functionals. Although their coefficients need not remain a common positive Laguerre combination after projection, their full vacuum action is strictly negative whenever $a\geq2$.

Here is a direct proof retaining the null subtraction. Put $x=iv$, $y=iw$, and $V=v^2$, $W=w^2$. The negative of the seed in (29), evaluated at imaginary momenta, is

$$
e^{\pi(V+W)}P_0(V,W),\qquad
P_0(V,W)=\sum_{n\ \mathrm{odd}}\alpha_n
L_n\!\left(-2\pi(V+W)\right).
\tag{30}
$$

This polynomial has nonnegative coefficients and a strictly positive constant. Define

$$
D_v=\partial_v^2+4\pi v\partial_v+2\pi+4\pi^2v^2,
\qquad
D_w=\partial_w^2+4\pi w\partial_w+2\pi+4\pi^2w^2.
$$

After analytic continuation and conjugation by $e^{\pi(V+W)}$, the operator (26) becomes

$$
\widetilde{\mathscr L}
=\frac12\left[
VW+\frac{D_vD_w}{16\pi^4}
+\frac{a}{4\pi^2}(\partial_v^2+\partial_w^2)
+\frac a\pi(v\partial_v+w\partial_w)
+\frac a\pi+2a^2
\right].
\tag{31}
$$

The negative multiplication term $-a(V+W)$ before conjugation has canceled against the corresponding Gaussian derivative terms. Every remaining operation in (31) preserves nonnegative coefficients of an even polynomial in $(v,w)$, equivalently a polynomial in $(V,W)$. The positive constant is preserved too. Therefore

$$
-\big(\mathscr L^m K_{\mathrm{seed}}\big)(iv,iw)
=H_m(V,W):=e^{\pi(V+W)}P_m(V,W),
\qquad P_m=\widetilde{\mathscr L}^{\,m}P_0,
\tag{32}
$$

has

$$
\partial_V\partial_W H_m(V,W)>0
\qquad (V,W\geq0).
\tag{33}
$$

The exact vacuum row is the negative double difference

$$
\begin{aligned}
\Lambda_m^{\mathrm{vac}}
={}&-H_m(a,a)+H_m(a-2,a)
+H_m(a,a-2)-H_m(a-2,a-2)\\
={}&-\int_{a-2}^a\int_{a-2}^a
\partial_V\partial_W H_m(V,W)\,dV\,dW<0.
\end{aligned}
\tag{34}
$$

All four terms are included. The square of integration lies in the nonnegative quadrant when $a\geq2$, equivalent to $c\geq25$. Finite nonnegative combinations in (29) retain strict negativity, at arbitrarily high finite degree, without an assumption on the primary sign.

This is an obstruction to the specified atomic construction, not to every projected rapidity mixture. For a nonzero squeeze, the Gaussian conjugation has unequal coefficients and the cancellation leading to (31) changes. The argument does not assert coefficient positivity for general smooth seeds or signed linear combinations. No infinite operator series or interchange of its terms with the spectrum is used.

## Remaining construction

The exact recurrence offers a legitimate way to generate independent weights, but both one-step positivity inheritance and its odd-iterate version fail on actual physical spins. An effective correction would have to prove primary positivity after projection, including the region $E<|J|$ in which one momentum is imaginary. A scalar or real-momentum test misses (22).

The separate [Fourier quotient analysis](fourier-quotient-route.md) gives an exact integral for the complete vacuum row and excludes a positive cone of odd differential words. The atomic family (29) fails even after its projected iterates are allowed to mix degrees. Genuinely signed combinations and more general rapidity-dependent corrections remain open. Neither the vacuum sign nor the all-primary sign for those remaining families has been established. No finite-degree numerical sampling is used as evidence for a certificate in this note.

## Verification

The Laguerre recurrence, the forbidden top coefficient, the Fourier normalization, the explicit one-step counterexample, and the all-order integer-spin tail were independently checked. Exact rational expansion at odd degrees $1,3,\ldots,11$ was used only as an algebra check; the displayed recurrence follows from (12)–(14). The all-iterate vacuum argument was independently checked including the constant term in (31) and all four null rows in (34). The final expanded artifact passed independent review on 12 September 2026, including the finite-measure versus compact-distribution distinction and the iteration-dependent smooth approximation.
