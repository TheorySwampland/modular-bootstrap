# Signed rapidity and projected iteration

Date: 12 September 2026. This note tests the nonzero-rapidity escape left open in [the mixed rotating analysis](mixed-rotating-route.md). The target remains an exact positive vacuum action together with nonnegative action on every physical integer-spin primary above $(1/12+\varepsilon)c$, at every fixed $\varepsilon>0$ and all sufficiently large $c$.

The all-iterate vacuum obstruction extends from zero rapidity to every real rapidity for $c\geq49$. A different argument excludes a common signed polynomial of odd highest iteration degree against any compact signed rapidity measure, already from primary positivity. Together with integer-spin localization, these results exclude a finite signed sum that places a single independently chosen iterate and odd Laguerre seed at each distinct rapidity.

The remaining signed possibility is more specific: several degrees or iterates must cancel at the same rapidity, or through overlapping continuous profiles. Those cases remain open. No Conjecture C certificate or torus counterexample is obtained, and no sampled sign test is used.

## Exact functional family

Use

$$
a=\frac{c-1}{12}>0,\qquad E=\Delta-a,\qquad
x^2=E+J,\qquad y^2=E-J.
\tag{1}
$$

For real rapidity $u$, put $q=e^{-u}$ and define

$$
t_u=\pi(qx^2+q^{-1}y^2)
=2\pi(E\cosh u-J\sinh u),\qquad
F_{n,u}(x,y)=-e^{-t_u}L_n(2t_u),
\quad n\ \text{odd}.
\tag{2}
$$

The Fourier convention is $e^{-2\pi i(x\xi+y\eta)}$. It gives

$$
\mathcal F F_{n,u}=-F_{n,-u}.
\tag{3}
$$

Thus an even finite rapidity measure gives a Fourier-odd kernel. Equivalently, an individual rapidity means the symmetric pair

$$
K_{n,u}=\frac{F_{n,u}+F_{n,-u}}2,\qquad u\geq0.
\tag{4}
$$

This is a choice of functional, without a parity assumption on the spectrum. The kernels are entire and even in each momentum variable. In particular, the physical region with $E<|J|$ is retained.

Let $M=\Delta^2-J^2$ and use the exact differential operator

$$
\mathscr L=
\frac12\left[
x^2y^2+\frac{\partial_x^2\partial_y^2}{16\pi^4}
+a(x^2+y^2)-\frac a{4\pi^2}(\partial_x^2+\partial_y^2)
+2a^2
\right].
\tag{5}
$$

It commutes with Fourier transform. On the Fourier-odd space it equals $\Pi_-(M\cdot)$, where $\Pi_-=(1-\mathcal F)/2$. Formula (5) also defines its action on an unsymmetrized squeezed branch; only the symmetrized or even-measure kernel is asserted to be an exact modular functional.

We allow a finite real scalar polynomial $P$ and an even compactly supported finite signed real measure $\mu$:

$$
K_{P,n,\mu}
=\int_{\mathbb R}P(\mathscr L)F_{n,u}\,d\mu(u).
\tag{6}
$$

All differentiations and spectral sums converge ordinarily. At fixed finite order, the kernel is bounded on $|u|\leq U$ by a polynomial in $\Delta$ times $e^{-2\pi e^{-U}\Delta}$, with a fixed multiplicative factor depending on $a$ and the support. Thermal convergence absorbs the polynomial. This remains valid when all parameters and the finite order depend on $c$.

Atomic iterates can require derivatives of rapidity atoms when expanded in the earlier pure Laguerre representation. We do not extend that note's finite-measure injectivity theorem to compact distributions. Instead, the arguments below act on the differentiated kernels in (6) and use the original finite measure $\mu$ directly.

## Signed common profiles of odd highest iteration

**Proposition 1.** Fix $a>0$, an odd seed degree $n$, a nonzero finite real scalar polynomial $P$ of odd degree, and a nonzero even compactly supported finite signed real measure $\mu$. Then (6) cannot be nonnegative throughout

$$
J\in\mathbb Z,\qquad E+a>|J|,\qquad E+a\geq g
\tag{7}
$$

for any finite $g$.

This includes signed coefficients at lower iteration orders. It does not require a smooth density, and it does not assume a positive twist gap.

### Timelike localization fixes the measure sign

Write $P(z)=p_dz^d+\cdots$, with $p_d\ne0$. At large $(x^2,y^2)$ in a fixed real timelike direction, the leading polynomial multiplier contributed by (5) to a squeezed Gaussian is

$$
x^2y^2=E^2-J^2.
\tag{8}
$$

Indeed, the quartic derivative contributes $q^2q^{-2}x^2y^2$, equal to the multiplication term, and the outside factor $1/2$ averages the two. Terms involving $a$, or a derivative hitting the polynomial rather than the Gaussian, have lower total degree in $(x^2,y^2)$. Consequently

$$
\mathscr L^m F_{n,u}
=e^{-t_u}\left[
\frac{2^n}{n!}\,t_u^n(E^2-J^2)^m
+\text{lower total degree}
\right].
\tag{9}
$$

The sign is positive because $n$ is odd and $F_{n,u}$ includes the minus sign in (2). Coefficients and degree remainders are uniform when $q$ ranges over a compact positive interval.

Test actual integer spins

$$
J=j\longrightarrow\infty,\qquad E=j\coth v,\qquad
\lambda_j(v)=\frac{2\pi j}{\sinh v},\qquad
t_u=\lambda_j(v)\cosh(u-v).
\tag{10}
$$

On every compact subinterval of $v>0$ these tests eventually satisfy (7). The same Gaussian approximate identity as in [the original rapidity lemma](rotating-functional-route.md#a-measure-sign-forced-by-large-integer-spin), now normalized by

$$
\frac{e^{\lambda_j(v)}
\lambda_j(v)^{1/2-n-2d}}{\sqrt{2\pi}},
$$

gives the limit

$$
\frac{2^n}{n!(2\pi)^{2d}}\,p_d
\int\phi(u)\,d\mu(u)
\tag{11}
$$

with a strictly positive prefactor, for each nonnegative compactly supported smooth test function $\phi$ on the positive half-line. Lower degrees vanish uniformly under this normalization. Evenness covers negative rapidity, while the scalar test $J=0$ normalized by $e^{2\pi E}(2\pi E)^{-n-2d}$ detects the atom at zero. Thus primary positivity would force

$$
p_d\mu\geq0.
\tag{12}
$$

These limits fix $a$, the polynomial and the compact measure before taking spin and dimension large. They remain necessary when the degree grows proportionally to $c$.

### The physical near-lightlike tail has the opposite sign

For fixed $y$, the coefficient of the highest $x$ power produced by (5) on a squeezed Gaussian is controlled by

$$
A_q=\frac12\left[
y^2+\frac{q^2}{4\pi^2}\partial_y^2+a(1-q^2)
\right].
\tag{13}
$$

More precisely,

$$
\mathscr L^m F_{n,u}
=\frac{2^n\pi^nq^n}{n!}\,
x^{2n+2m}e^{-\pi qx^2}
A_q^m e^{-\pi y^2/q}
+e^{-\pi qx^2}O_{a,n,m,q,y}(x^{2n+2m-2}).
\tag{14}
$$

The $a x^2$ multiplication and Gaussian derivative terms leave $a(1-q^2)/2$ at this order, rather than canceling as they do at $q=1$.

Use the physical sequence

$$
J\longrightarrow\infty,\quad J\in\mathbb Z,\qquad
E=J-\frac a2,\qquad
x^2=2J-\frac a2,\qquad y^2=-\frac a2.
\tag{15}
$$

It has $h=J+a/4$ and $\bar h=a/4>0$, so it is within the allowed nonchiral primary domain and eventually exceeds every finite gap.

Set $y=iv$ and $Z=v^2-a/2$. Conjugating $-2A_q$ by $e^{\pi v^2/q}$ gives the polynomial operator

$$
\begin{aligned}
D_q={}&\frac{q^2}{\pi^2}\left(Z+\frac a2\right)\partial_Z^2\\
&+\left[\frac{q^2}{2\pi^2}
+\frac{2q}{\pi}\left(Z+\frac a2\right)\right]\partial_Z
+2Z+aq^2+\frac q{2\pi}.
\end{aligned}
\tag{16}
$$

Every coefficient is nonnegative as a polynomial in $Z$, and the constant multiplying $1$ is strictly positive. Therefore

$$
\left.A_q^m e^{-\pi y^2/q}\right|_{y=i\sqrt{a/2}}
=(-1)^m2^{-m}e^{\pi a/(2q)}
\left(D_q^m1\right)(0),
\qquad \left(D_q^m1\right)(0)>0.
\tag{17}
$$

The sign is $(-1)^m$ for every squeeze, including $q>1$. It is uniform on a compact positive interval of $q$: the leading coefficient has a positive minimum there, and all lower polynomial coefficients are bounded.

For odd $d$, equations (14)–(17) show that, after absorbing $p_d$ into $\mu$ as in (12), the entire integrand of (6) is strictly negative on (15) for all sufficiently large integer $J$, uniformly over its compact support. Lower iterates have lower powers of $x$. Since $p_d\mu$ is nonzero and nonnegative, the integral is negative. This contradiction proves Proposition 1.

Unlike the earlier smooth approximation argument, this proof gives an eventual negative tail for every fixed compact nonnegative rapidity measure in the specified common-profile family. It does not require narrowing that measure around an atom.

## Complete vacuum sign at every squeeze

**Proposition 2.** Suppose $a\geq4$, equivalently $c\geq49$. Every finite iterate $\mathscr L^mK_{n,u}$, at every real rapidity and every odd seed degree, has strictly negative complete Virasoro vacuum action. The same is true of every nonzero finite nonnegative combination of these kernels and of nonzero compact nonnegative rapidity mixtures.

The threshold is sufficient, not asserted sharp. The point is its independence from rapidity and from the finite iteration order.

It is enough to prove the assertion for an unsymmetrized branch with the full four vacuum rows retained. At imaginary momenta put

$$
x=iv,\qquad y=iw,\qquad V=v^2,\qquad W=w^2,\qquad
G_q=e^{\pi(qV+q^{-1}W)}.
\tag{18}
$$

The negative of the seed is

$$
-F_{n,u}(iv,iw)
=G_q\,L_n\!\left(-2\pi(qV+q^{-1}W)\right).
\tag{19}
$$

Conjugate the imaginary continuation of (5) by $G_q$. Let

$$
\begin{aligned}
\mathcal A_v&=\partial_v^2+4\pi qv\partial_v,&
B_v&=2\pi q+4\pi^2q^2V,\\
\mathcal A_w&=\partial_w^2+4\pi q^{-1}w\partial_w,&
B_w&=2\pi q^{-1}+4\pi^2q^{-2}W.
\end{aligned}
$$

Its derivative-containing terms, before the common factor $1/2$, are

$$
\frac{\mathcal A_v\mathcal A_w+
B_w\mathcal A_v+B_v\mathcal A_w}{16\pi^4}
+\frac a{4\pi^2}(\partial_v^2+\partial_w^2)
+\frac a\pi(qv\partial_v+q^{-1}w\partial_w).
\tag{20}
$$

The remaining multiplication term is $R_q(V,W)/2$, where

$$
\begin{aligned}
R_q(V,W)={}&2VW+\frac{qV+q^{-1}W}{2\pi}
+\frac1{4\pi^2}\\
&+a\left[(q^2-1)V+(q^{-2}-1)W\right]
+\frac{a(q+q^{-1})}{2\pi}+2a^2.
\end{aligned}
\tag{21}
$$

There is no differentiation of another coordinate's coefficients in (20). In $(V,W)$ coordinates,

$$
\partial_v^2=4V\partial_V^2+2\partial_V,\qquad
v\partial_v=2V\partial_V,
\tag{22}
$$

and likewise for $w$.

The unshifted coefficient cone used for the atomic seed is insufficient when $q\ne1$. Instead put

$$
V=A+X,\qquad W=A+Y,\qquad A=a-2.
\tag{23}
$$

Every derivative coefficient in (20) is now a polynomial with nonnegative coefficients in $(X,Y)$. The $X$ and $Y$ coefficients of (21) become

$$
a(1+q^2)-4+\frac q{2\pi},
\qquad
a(1+q^{-2})-4+\frac{q^{-1}}{2\pi},
\tag{24}
$$

respectively. They are nonnegative for $a\geq4$. The $XY$ coefficient is $2$, and the constant is strictly positive: its only potentially indefinite group is $aA(q^2+q^{-2}-2)$, which is nonnegative. Thus the entire conjugated operator preserves the cone of polynomials with nonnegative coefficients in $(X,Y)$.

The seed polynomial in (19), expressed in $(X,Y)$, lies in this cone and has positive constant. Every iterate retains these properties. Hence

$$
-\big(\mathscr L^mF_{n,u}\big)(iv,iw)
=H_{m,n,q}(V,W)
=G_q\,P_{m,n,q}(V-A,W-A)
\tag{25}
$$

has strictly positive mixed derivative $\partial_V\partial_W H_{m,n,q}$ for $V,W\geq A$. The exact four vacuum rows give

$$
\begin{aligned}
\Lambda^{\rm vac}_{m,n,q}
={}&-H(a,a)+H(a-2,a)+H(a,a-2)-H(a-2,a-2)\\
={}&-\int_{a-2}^a\int_{a-2}^a
\partial_V\partial_W H(V,W)\,dV\,dW<0.
\end{aligned}
\tag{26}
$$

This uses both null rows separately; symmetrization in $u$ may be performed afterward. Compact rapidity integration against a nonzero nonnegative measure preserves strict negativity and ordinary convergence. Every order here is finite; no infinite operator series is being summed.

## What a signed pair must actually change

Consider distinct rapidity magnitudes $u_i\geq0$ and the finite signed family

$$
K=\sum_{i=1}^r c_i\,\mathscr L^{m_i}K_{n_i,u_i},
\qquad
c_i\in\mathbb R,\quad n_i\ \text{odd},\quad m_i\geq0.
\tag{27}
$$

There is one monomial iterate at each magnitude; the degrees and iteration counts need not agree. Primary positivity on (7) forces every $c_i\geq0$. For $u_i>0$, set $v=u_i$ in (10): its Gaussian exponent is uniquely smallest, and all other rapidities are exponentially suppressed, regardless of their finite polynomial degrees. Equation (9) makes the isolated leading sign precisely the sign of $c_i$. The scalar test isolates $u_i=0$ when it is present.

Proposition 2 therefore excludes a positive vacuum action for every nonzero kernel (27) at $c\geq49$. Placing opposite signs at distinct rapidities cannot repair this family. This includes a signed pair, arbitrary central-charge-dependent distinct rapidities, and derivative orders proportional to $c$, provided the choices are finite and the rapidities remain distinct at each fixed $c$. A separation uniform in $c$ is not needed, because full primary positivity permits the integer spin test to be taken arbitrarily large at that fixed $c$.

For several iterates at the same rapidity, group them into a real polynomial $P_i$ and write instead

$$
K=\sum_i P_i(\mathscr L)K_{n_i,u_i}.
\tag{28}
$$

Here the $u_i$ remain pairwise distinct after grouping, with one fixed seed degree $n_i$ at each magnitude. The same isolated bulk test forces the leading coefficient of every nonzero $P_i$ to be positive, but it does not fix its lower coefficients. At the largest rapidity magnitude, (14)–(17) give another necessary condition:

$$
\deg P_i\ \text{must be even at the largest }u_i.
\tag{29}
$$

There the branch with smallest $q$ dominates every other rapidity exponentially on (15). An odd degree would make it negative. By Proposition 2, if every coefficient of every $P_i$ were nonnegative, its full vacuum would be negative as well. Thus this construction can only remain viable with a negative lower coefficient at a shared rapidity, together with an even highest iteration at the outermost rapidity.

These conditions do not prove that such a signed correction exists or that it can attain the desired gap scale. They do identify the part of the full target that the tested separated profiles cannot reach. Independently weighted overlapping continuous profiles, signed combinations of several seeds at one rapidity, and more general modular functionals remain open. Their exact vacuum separation and their signs in the physical mixed-momentum sector both require proof.

## Verification

The squeezed principal multiplier, uniform integer-spin localization, near-lightlike operator and shifted polynomial recurrence were independently checked. A separate calculation independently reconstructed the all-squeeze conjugated operator, its constant and linear coefficients, and all four vacuum rows. The finite distinct-rapidity argument was independently checked, including the scalar isolation of zero rapidity. The complete artifact passed independent mathematical review on 12 September 2026; the requested clarifications about real coefficients, the positive prefactor, and grouping at distinct rapidities are incorporated.
