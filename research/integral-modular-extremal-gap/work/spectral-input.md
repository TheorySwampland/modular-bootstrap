# A convergent oscillatory identity for the actual input

Exact modularity controls Gaussian-weighted oscillatory moments of the actual positive spectrum. The identity below retains the oscillation in the canonical kernel, instead of bounding an absolute Taylor series. At half-temperature it gives a thermal Gram error for the analytic part of the near-null band modes with exponent

\[
2\pi a+8\pi\sqrt{aC},
\]

up to polynomial factors. This improves the elementary Cauchy-series bound, but does not cover the initialization cutoff $C=10a$ at that temperature. More usefully, the variable-temperature estimate below has exponent $2\pi a(y+1/(4y))+8\pi\sqrt{aC}$ and includes the scalar rank-one coordinate after a convergent fractional-Laplace calculation. At fixed $a,C$, its leading small-$y$ rate is $\pi a/(2y)$, while the reference peak has rate $2\pi a/y$. The statement is an absolute Gram comparison. A lower bound for the reference Gram in the desired directions is still needed before it becomes an augmented reserve.

The [entry](../ENTRY.md) was read in full. The input is the positive primary measure $\nu$ of an exactly modular real spectrum with vacuum multiplicity one and shifted gap $E\ge\kappa a$, for fixed $\kappa>0$. The canonical cap and holomorphic chiral crossing are [the actual-input reserve](input-reserve.md), equations (7)–(10). The positive reference $\mu_a$ is the periodized S-vacuum measure in [relative crossing](relative-crossing.md). The band kernel and its normalization are [Section 3](../input/paper/sections/03-local-repair.tex). The calculations in this note are derived here and have not received a separate independent review.

## Gaussian identity

Put

\[
r_+=\sqrt{E+J},\qquad r_-=\sqrt{E-J},\qquad
L_\nu(f)=\int f(r_+,r_-)\,d\nu(E,J).
\tag{1}
\]

All tests below are even in each variable, so there is no choice of a square-root sign. Define the vacuum evaluation functional by

\[
L_{V_a}(f)=
f(i\sqrt a,i\sqrt a)
-f(i\sqrt{a-2},i\sqrt a)
-f(i\sqrt a,i\sqrt{a-2})
+f(i\sqrt{a-2},i\sqrt{a-2}),
\tag{2}
\]

where $a>2$. It represents the four primary-numerator terms of the vacuum, including both null subtractions.

For $\Re p,\Re q>0$ and real $u,v$, let

\[
g_{p,q;u,v}(r_+,r_-)
=e^{-\pi p r_+^2-\pi q r_-^2}
\cos(2\pi u r_+)\cos(2\pi v r_-).
\tag{3}
\]

Its two-dimensional Fourier transform, with kernel $e^{-2\pi i r\cdot s}$, is

\[
\widehat g_{p,q;u,v}(s_+,s_-)
=\frac{(pq)^{-1/2}}4
\sum_{\epsilon,\delta=\pm1}
\exp\!\left[-\frac{\pi(s_+-\epsilon u)^2}{p}
-\frac{\pi(s_--\delta v)^2}{q}\right].
\tag{4}
\]

The branches of $p^{-1/2},q^{-1/2}$ are positive on the positive real axis. The sum makes (4) even in both $s$ variables.

**Exact identity.** Every such test satisfies

\[
\boxed{\quad
L_\nu(g)+L_{V_a}(g)
=L_\nu(\widehat g)+L_{V_a}(\widehat g).
\quad}
\tag{5}
\]

All four terms converge ordinarily; no regularized pairing with a growing automorphic function occurs in (5).

To prove (5), first set $u=v=0$. It is exactly the holomorphic chiral crossing relation. Differentiate that identity any finite number of times in $p$ and $q$. Differentiation of a Gaussian commutes with its Fourier transform, so the resulting identities are the Taylor coefficients of (5) at $(u,v)=(0,0)$. Both sides of (5) are entire functions of $(u,v)$. On every compact set of these variables, the positive-spectrum integrals are dominated by $K\exp[-b(r_+^2+r_-^2)]$ for some $b>0$: absorb the linear terms from the shifted Gaussian into half its quadratic decay. Thermal convergence proves domination and differentiation under the integral. Thus equality of the Taylor series proves (5) globally. Formula (4) itself follows by completing the square in each one-dimensional Gaussian integral.

This argument does not assert that the full growing spectral measure has an ordinary tempered Fourier transform. It establishes Fourier crossing on the explicit Gaussian test class for which both sides converge.

## Row identity

For a fixed integer $J_0$, put

\[
p_x=\frac12-ix,\qquad q_x=\frac12+ix,\qquad
C_U(r)=\cos(2\pi u r_+)\cos(2\pi v r_-),\quad U=(u,v).
\tag{6}
\]

Multiplying (5) by $e^{-2\pi iJ_0x}$ and integrating $-1/2\le x\le1/2$ extracts the row on the direct side. The result is

\[
\begin{aligned}
\mathcal E_{J_0}(U)
&:=\int e^{-\pi E}C_U\,d(\nu_{J_0}-\mu_{a,J_0})\\
&=\int_{-1/2}^{1/2}e^{-2\pi iJ_0x}
L_\nu(\widehat g_{p_x,q_x;U})\,dx
-\mathcal V_{J_0}(U)\\
&\quad-\int_{|x|>1/2}e^{-2\pi iJ_0x}
L_{V_a}(\widehat g_{p_x,q_x;U})\,dx,
\end{aligned}
\tag{7}
\]

where

\[
\mathcal V_{J_0}(U)=\int_{-1/2}^{1/2}
e^{-2\pi iJ_0x}L_{V_a}(g_{p_x,q_x;U})\,dx.
\tag{8}
\]

The last term of (7) is necessary. The positive reference periodizes the S-vacuum over all translates, while the original modular identity integrates over one angular period. Equivalently, the reference row moment is

\[
\int e^{-\pi E}C_U\,d\mu_{a,J_0}
=\int_{\mathbb R}e^{-2\pi iJ_0x}
L_{V_a}(\widehat g_{p_x,q_x;U})\,dx.
\tag{9}
\]

One may verify (9) either by the positive reference density or by differentiating its periodized transform and using the entire continuation argument above.

All integrals in (7)–(9) converge absolutely. For the exterior angular integral, write the vacuum functional as a double finite difference in the two squared arguments. Each difference contributes $O(|x|^{-1})$ to the Gaussian Fourier expression, and its prefactor contributes another $O(|x|^{-1})$. The resulting integrand is $O(|x|^{-3})$. The bounds below give a uniform integrable majorant.

The direct vacuum term is zero for $|J_0|\ge2$. For $J_0=0$, it is

\[
\begin{aligned}
\mathcal V_0(U)={}&e^{\pi a}
\cosh(2\pi u\sqrt a)\cosh(2\pi v\sqrt a)\\
&+e^{\pi(a-2)}
\cosh(2\pi u\sqrt{a-2})
\cosh(2\pi v\sqrt{a-2}).
\end{aligned}
\tag{10}
\]

For $J_0=1$ and $-1$, it is respectively the negative mixed vacuum term, with coefficient $e^{\pi(a-1)}$.

## Quantitative bound

Let $R=\sqrt{u^2+v^2}$ and assume $a\ge4$. There is a fixed polynomial $P_\kappa$ such that, uniformly in the row $J_0$,

\[
\boxed{\quad
|\mathcal E_{J_0}(U)|
\le P_\kappa(a,1+R)
\exp\!\left[2\pi a+2\pi\sqrt{2a}\,R\right].
\quad}
\tag{11}
\]

The exponent in (11) is explicit. Here a polynomial factor has degree independent of the charge, the row, and the input spectrum.

For the first term of (7), set

\[
s(x)=\Re(p_x^{-1})=\frac{1/2}{1/4+x^2}\ge1
\qquad (|x|\le1/2).
\]

The absolute value of each shifted Gaussian in (4) is $\exp[-\pi s(x)|r-U_{\epsilon,\delta}|^2]$, and $|(p_xq_x)^{-1/2}|\le2$. For $0<t<1$,

\[
s|r-U|^2\ge t|r|^2-\frac{s t}{s-t}R^2
\ge t|r|^2-\frac{t}{1-t}R^2.
\tag{12}
\]

The actual-input canonical cap therefore gives

\[
\begin{aligned}
|L_\nu(\widehat g_{p_x,q_x;U})|
&\le2e^{\pi tR^2/(1-t)}P_\nu(it)\\
&\le\frac{2(1+C_\kappa)}t
\exp\!\left[\frac{2\pi a}{t}
+\frac{\pi tR^2}{1-t}\right].
\end{aligned}
\tag{13}
\]

For $R>0$, choose

\[
t=\frac{\sqrt{2a}}{\sqrt{2a}+R}.
\]

The exponent in (13) becomes exactly $2\pi a+2\pi\sqrt{2a}R$. At $R=0$ use the cap at $t=1$.

For the exterior vacuum term, put

\[
s=\frac{1/2}{1/4+x^2},\qquad
b=\frac{|x|}{1/4+x^2};
\qquad s\le1,\quad b\le1\quad(|x|\ge1/2).
\]

For real squared argument $z\in[-a,2-a]$, define

\[
H_p(z)=e^{-\pi z/p}\cosh(2\pi u\sqrt z/p).
\]

Its derivative obeys

\[
|H_p'(z)|\le\frac\pi{|p|}
\left(1+\frac{|u|}{\sqrt{a-2}}\right)
e^{\pi a s+2\pi|u|\sqrt a\,b}.
\tag{14}
\]

Applying the two length-two finite differences and retaining the outside factor $e^{-\pi(u^2/p+v^2/q)}$ proves

\[
\begin{aligned}
|L_{V_a}(\widehat g_{p_x,q_x;U})|
\le{}&4\pi^2(1/4+x^2)^{-3/2}
\left(1+\frac{|u|}{\sqrt{a-2}}\right)
\left(1+\frac{|v|}{\sqrt{a-2}}\right)\\
&\times\exp\!\left[2\pi a s-\pi sR^2
+2\pi\sqrt a\,b(|u|+|v|)\right].
\end{aligned}
\tag{15}
\]

Dropping $-\pi sR^2$, using $|u|+|v|\le\sqrt2R$, and integrating the displayed integrable factor proves the needed bound for this term. Finally,

\[
|\mathcal V_{J_0}(U)|\le
2\exp[\pi a+2\pi\sqrt{2a}R].
\tag{16}
\]

Equations (13), (15), and (16) prove (11).

Every fixed-order derivative in $U$ satisfies (11) with a different polynomial factor. One way to see this without differentiating an infinite spectral sum is to extend (7) to complex $U$ and use Cauchy's estimate in disks of radius $(1+\sqrt a+R)^{-1}$. The exponent changes by a bounded amount. For the first term, completing the square shows that an imaginary frequency shift changes the real Gaussian center by at most the size of the shift when $|x|\le1/2$. The finite-difference bound (15) has the same local complex extension. This supplies, in particular, the derivatives through order four needed below.

## Analytic band mode

Let $0<\eta<1$ and let $\mathcal D_{C,\eta}$ be the spectral subspace of $P_C=I+R_C$ for eigenvalues in $(0,\eta)$. For $f\in\mathcal D_{C,\eta}$ put

\[
h=(P_C-I)^{-1}f,
\qquad
\|h\|_{\mathcal H_C}\le(1-\eta)^{-1}\|f\|_{\mathcal H_C}.
\tag{17}
\]

Then $f=R_Ch$ in the band. Write $q_h=Q[h\,d\omega]$ for the analytic part, extended to every physical output energy. In the scalar row,

\[
f_0(E)=q_{h,0}(E)+12\sqrt E\,\langle g,h\rangle,
\qquad g_J(E)=\delta_{J,0}\sqrt E.
\tag{18}
\]

For $J\ne0$, $f_J=q_{h,J}$ directly. Formula (18) isolates one scalar rank-one coordinate; it is not silently included in the Gaussian test class.

Each summand in the exact $Q$ kernel is, apart from its arithmetic constant,

\[
2\frac{S(J,J';m)}m\,[C_U(r)-1],\qquad
U=\frac1m\left(\sqrt{E'+J'},\sqrt{E'-J'}\right),
\quad |U|^2=\frac{2E'}{m^2}\le2C.
\tag{19}
\]

This is the frequency representation relevant to (7). It is exact on every output row; no expansion in $E$ is involved. A product of two cosine products in (19) is a sum of four cosine products whose frequency vectors have norm at most $2\sqrt{2C}$.

Retaining the subtractions in (19) makes the infinite sums convergent. For example, since $C_U-1$ has a double zero at $U=0$, the second-derivative version of (11) bounds its discrepancy by a polynomial factor times $|U|^2$. For a product of two such brackets, the fourth-derivative bound gives factors $|U|^2|V|^2$. Consequently the sums over the two Kloosterman denominators cost only $\sum m^{-2}$ and $\sum n^{-2}$. The input integrals converge because

\[
\sum_{J'}\int_{|J'|}^{C}E'|h_{J'}(E')|\,d\omega_{J'}
\le K C^{3/2}\|h\|_{\mathcal H_C}.
\tag{20}
\]

The arithmetic constant has polynomial norm by the source bound on $\mathcal Z_{J,J'}(1/2)$. It can be included as the zero-frequency coordinate. These observations prove the following thermal Gram estimate, uniformly for $|J|<C$ and $C\ge2$:

\[
\boxed{\quad
\left|\int e^{-\pi E}
q_{h,J}(E)q_{k,J}(E)\,d(\nu_J-\mu_{a,J})(E)\right|
\le P_\kappa(a,C)
e^{2\pi a+8\pi\sqrt{aC}}
\|h\|_{\mathcal H_C}\|k\|_{\mathcal H_C}.
\quad}
\tag{21}
\]

All energy integrals here extend over the full physical row. The canonical kernel bounds give polynomial growth of $q_h$ on the real row, so the thermal integrals converge. Fubini for the bracket sums follows from their $m^{-2}$ decay and the finite thermally weighted second energy moment. The proof uses the actual input measure throughout.

For a near-null orthonormal family, take $h_l=(\lambda_l-1)^{-1}\phi_l$ in (21). The resulting matrix error in the Hilbert norm is at most

\[
\varepsilon_{a,C,\eta}
=(1-\eta)^{-2}P_\kappa(a,C)
e^{2\pi a+8\pi\sqrt{aC}}.
\tag{22}
\]

This estimate does not contain $\lambda_l^{-1}$. It does not say that $\lambda_l$ controls the size of the reference Gram.

For $J=0$, (21) applies to $\phi_{l,0}-12\sqrt E\langle g,h_l\rangle$. It applies to the complete scalar restriction on the codimension-at-most-one subspace $\langle g,h\rangle=0$. The even continuation of the missing coordinate in the momentum variable is $|r|$, and its Gaussian Fourier transform does not have the decay needed to integrate against an arbitrary exponentially growing spectrum. It cannot be inserted directly into (5). The fractional-Laplace argument below supplies the missing mixed moment at small temperature.

## Consequence and range

At $C=ca$, (21) has exponential rate

\[
2\pi+8\pi\sqrt c.
\tag{23}
\]

The peak thermal S-vacuum rate is $4\pi$. Thus for every fixed $c<1/16$, all cosine-product Gram errors with the frequency support in (19) are exponentially smaller than $e^{4\pi a}$, after division by the polynomial norm of their kernel representation. This is a concrete range in which the oscillatory identity improves the absolute Taylor estimate.

For the explicit core $7a/2\le E\le9a/2$, $|J|\le a/2$, the already established reference bound yields

\[
\int e^{-\pi E}|q_{h,J}(E)|^2\,d\mu_{a,J}(E)
\ge\frac{e^{31\pi a/8}}{160a}
\int_{7a/2}^{9a/2}|q_{h,J}(E)|^2\,dE.
\tag{24}
\]

The rate in (23) is strictly less than $31\pi/8$ when

\[
c<\frac{225}{4096}=0.054931640625.
\tag{25}
\]

Equations (21) and (24) are useful for any subspace whose core restriction has a quantified lower bound. They also give an unconditional matrix statement: if $G_\nu$ and $G_\mu$ are the corresponding full-row thermal Gram matrices, then

\[
G_\nu\succeq G_\mu-\varepsilon_{a,C,\eta}I.
\tag{26}
\]

Hence reference directions with Gram eigenvalue at least $2\varepsilon_{a,C,\eta}$ retain at least half their reference reserve. No assertion is made about the complementary directions. Reference concentration, truncation to the actual initialization band, and the isolated scalar rank-one coordinate remain separate issues.

For the desired $C=10a$, (23) equals $2\pi+8\pi\sqrt{10}$, which is much larger than $4\pi$. The derived bound therefore does not close that initialization. The exact expression (7), including its exterior vacuum integral, is available for a further oscillatory or contour argument; the present estimate has already retained the shifted-Gaussian oscillation but takes an absolute value in the remaining angular integral.

## Cauchy comparison

For comparison, if $D_J(\beta)=\int e^{-\beta E}\,d(\nu_J-\mu_{a,J})$ is bounded by $M$ on $|\beta-\pi|\le r$, then the absolutely convergent identity

\[
\int e^{-\pi E}\cos(T\sqrt E)\,d(\nu_J-\mu_{a,J})
=\frac1{2\pi i}\oint_{|z|=r}
\frac{D_J(\pi+z)}{z}\,S(T^2/z)\,dz
\tag{27}
\]

uses

\[
S(w)=\sum_{n\ge0}\frac{n!}{(2n)!}w^n
=1+\frac{\sqrt\pi\sqrt w}{2}e^{w/4}
\operatorname{erf}(\sqrt w/2).
\tag{28}
\]

The right side of (28) is independent of the branch of $\sqrt w$ and is entire. The absolute contour estimate has cost $M S(T^2/r)$, hence exponent $T^2/(4r)$. The oscillatory Gaussian identity (7) is the more useful continuation of this calculation: it evaluates the transformed test exactly before estimating the actual dual spectrum.

## Variable temperature

Replace (6) by

\[
p_x=y-ix,\qquad q_x=y+ix,\qquad 0<y\le\frac12,
\]

and replace the thermal factor $e^{-\pi E}$ by $e^{-2\pi yE}$. Equations (7)–(9) remain exact with these replacements. Write the resulting discrepancy as $\mathcal E_{J,y}(U)$ and set

\[
s_0=\frac{y}{y^2+1/4},\qquad
H_a(y)=\frac{2\pi a}{s_0}
=2\pi a\left(y+\frac1{4y}\right).
\tag{29}
\]

Then, uniformly in $J$ and real $U$,

\[
\boxed{\quad
|\mathcal E_{J,y}(U)|
\le P_\kappa(a,1+|U|,y^{-1})
e^{H_a(y)+2\pi\sqrt{2a}|U|}.
\quad}
\tag{30}
\]

Every fixed-order frequency derivative satisfies the same estimate with a different polynomial. In particular, the dependence on $y^{-1}$ outside the displayed exponential is polynomial, including when $a,C$ are fixed and $y$ tends to zero.

For the dual-input term, $s(x)=\Re(p_x^{-1})\ge s_0$ on the original angular interval, and $s_0\le1$. For $0<T<s_0$, Young's inequality and the canonical cap give

\[
|L_\nu(\widehat g_{p_x,q_x;U})|
\le\frac{1+C_\kappa}{yT}
\exp\!\left[\frac{2\pi a}{T}
+\frac{\pi s_0T}{s_0-T}|U|^2\right].
\tag{31}
\]

For $|U|>0$, choose

\[
T=\frac{s_0\sqrt{2a}}{\sqrt{2a}+s_0|U|}\le s_0\le1.
\tag{32}
\]

The exponent in (31) becomes exactly $H_a(y)+2\pi\sqrt{2a}|U|$. At $U=0$, use $T=s_0$ directly. Its prefactor is polynomial in the stated variables.

The exterior vacuum estimate requires keeping its negative quadratic frequency term. For $x\ge1/2$, put

\[
s=\frac{y}{y^2+x^2},\qquad b=\frac{x}{y^2+x^2}.
\]

The counterpart of (15) has exponent at most

\[
\pi\left[s(2a-R^2)+2b\sqrt{2a}R\right],\qquad R=|U|.
\]

For every such $x,y,R$,

\[
s(2a-R^2)+2b\sqrt{2a}R
\le\frac{2a}{s_0}+2\sqrt{2a}R.
\tag{33}
\]

If $b\le1$, this follows from $s\le s_0\le1/s_0$. If $b>1$, maximize the difference after subtracting $2\sqrt{2a}R$ over $R\ge0$. The maximum is

\[
2a\left[s+\frac{(b-1)^2}{s}\right]
=2a\left[y+\frac{(x-1)^2}{y}\right]
\le2a\left[y+\frac1{4y}\right].
\]

Here $b>1$ forces $x<1$, and $x\ge1/2$ gives $(x-1)^2\le1/4$. The same argument applies to negative $x$ with $|x|$. The two vacuum null differences still supply the integrable factor $(y^2+x^2)^{-3/2}$ on $|x|\ge1/2$, whose integral is bounded independently of $0<y\le1/2$. The direct vacuum term has exponent at most $2\pi ay+2\pi\sqrt{2a}R$, which is smaller than (30). This proves (30).

For the derivative statement, use complex-frequency Cauchy disks of radius

\[
\delta=\frac{y}{1+\sqrt a+R}.
\tag{34}
\]

Completing the square in the dual Gaussian replaces a real frequency center by $\Re U-(x/y)\Im U$. On $|x|\le1/2$, its change has size $O(\delta/y)$, so it changes the exponent in (30) by $O(1)$. The extra factor from the imaginary part is $\exp[\pi|\Im U|^2/y]$, also bounded. The exterior vacuum expression and the direct vacuum term obey the same local complex estimate. Cauchy's derivative factors $\delta^{-k}$ are polynomial in $a,R,y^{-1}$.

The kernel argument proving (21) now gives

\[
\boxed{\quad
\left|\int e^{-2\pi yE}q_{h,J}(E)q_{k,J}(E)
\,d(\nu_J-\mu_{a,J})(E)\right|
\le P_\kappa(a,C,y^{-1})
e^{H_a(y)+8\pi\sqrt{aC}}
\|h\|_{\mathcal H_C}\|k\|_{\mathcal H_C}.
\quad}
\tag{35}
\]

Unlike (21), this estimate has a useful separation of exponential scales at fixed $a,C$ as $y\downarrow0$: its leading rate is $\pi a/(2y)$, while the row reference saddle at $E\simeq a/y^2$ has rate $2\pi a/y$. No uniform lower bound for a particular reference Gram is inferred from the saddle rate alone.

## Scalar mixed moment

The remaining scalar coordinate can be treated without applying a Fourier transform to $|r|$. Let $q=q_{h,0}$ and define

\[
D_q(\beta)=\int e^{-\beta E}q(E)\,d(\nu_0-\mu_{a,0})(E),
\qquad \beta>0.
\]

The ordinary convergent identity

\[
\boxed{\quad
\int \sqrt E\,e^{-\beta E}q(E)\,d(\nu_0-\mu_{a,0})(E)
=\frac1{2\sqrt\pi}\int_0^\infty
\bigl[D_q(\beta)-D_q(\beta+t)\bigr]\,
\frac{dt}{t^{3/2}}
\quad}
\tag{36}
\]

follows from $\int_0^\infty(1-e^{-tE})t^{-3/2}dt=2\sqrt\pi\sqrt E$. Absolute Fubini is justified against the positive measure $e^{-\beta E}|q(E)|\,d(\nu_0+\mu_{a,0})$, which has a finite square-root energy moment.

Both $D_q$ and $D_q'$ have the variable-temperature error bound obtained from (30). For the derivative, use

\[
E C_U=-\frac1{8\pi^2}
(\partial_u^2+\partial_v^2)C_U.
\tag{37}
\]

The function $H_a(y)$ decreases on $(0,1/2]$. Thus when $\beta=2\pi y$ and $\beta\le s\le\pi$, all the required bounds at $s$ are bounded by a polynomial in $y^{-1}$ times $\exp[H_a(y)+4\pi\sqrt{aC}]$. Split (36) into $t\le\beta$ and $t\ge\beta$. The first part is bounded using $t\sup_{\beta\le s\le2\beta}|D_q'(s)|$, and the second uses the bounds for $D_q$ itself. Their integrals cost only factors $\beta^{1/2}$ and $\beta^{-1/2}$.

For the part with $\beta+t\ge\pi$, ordinary thermal convergence supplies a constant at fixed $a,C$. A uniform sufficient bound is polynomial in $C$ times $e^{8\pi a}$: the real kernel grows at most as a polynomial times $\sqrt E$, and one may bound the remaining thermal integral by the input and reference transforms at height $1/4$. For $0<y\le1/16$ this is absorbed by $e^{H_a(y)}$. Consequently

\[
\left|\int\sqrt E\,e^{-2\pi yE}q_{h,0}(E)
\,d(\nu_0-\mu_{a,0})(E)\right|
\le P_\kappa(a,C,y^{-1})
e^{H_a(y)+4\pi\sqrt{aC}}\|h\|_{\mathcal H_C},
\quad 0<y\le\frac1{16}.
\tag{38}
\]

The pure rank-one square is the moment $E$, controlled directly by (37) at $U=0$. Since $|12\langle g,h\rangle|\le12\sqrt C\|h\|_{\mathcal H_C}$, expanding (18) proves (35) for the complete scalar continuation

\[
f_h(E)=q_{h,0}(E)+12\sqrt E\langle g,h\rangle
\tag{39}
\]

in place of $q_{h,0}$, for $0<y\le1/16$. Thus all rows, including the full scalar rank-one contribution, have at fixed $a,C$ the error scale

\[
\log\bigl(\text{Gram error}\bigr)
\le\frac{\pi a}{2y}+O_{a,C,\kappa,\eta}(\log(1/y))
\qquad(y\downarrow0).
\tag{40}
\]

The remaining passage from this full-row thermal estimate to a finite-band reserve is not included here.

## Joint test without an angular projection

At $x=0$, the same Gaussian identity also has a simpler joint form, but its reference measure has continuous spin. Let $\mu_a^{\mathrm{cont}}$ have density

\[
d\mu_a^{\mathrm{cont}}(E,J)
=\frac12w_a\!\left(\frac{E+J}{2}\right)
w_a\!\left(\frac{E-J}{2}\right)
\mathbf1_{E>|J|}\,dE\,dJ,
\tag{41}
\]

with the positive $w_a$ of the reference note. Its transform is the single unperiodized S-vacuum term. Therefore, for $g=g_{y,y;U}$,

\[
L_\nu(g)-L_{\mu_a^{\mathrm{cont}}}(g)
=L_\nu(\widehat g)-L_{V_a}(g).
\tag{42}
\]

There is no exterior angular integral in (42). For

\[
\theta=\frac{\sqrt{2a}\,y}{\sqrt{2a}\,y+R},
\qquad \frac\theta y\le1,
\tag{43}
\]

the canonical cap and Young's inequality give

\[
|L_\nu(g)-L_{\mu_a^{\mathrm{cont}}}(g)|
\le P_\kappa(a,R,y^{-1})
e^{2\pi ay+2\pi\sqrt{2a}R}.
\tag{44}
\]

The condition in (43) is automatic for $y\ge1$; for $0<y<1$ it is $R\ge\sqrt{2a}(1-y)$. Below this frequency threshold, taking dual temperature one instead gives the valid bound with exponent $2\pi a+\pi R^2/(1-y)$. The unmodulated continuous-spin reference mass is exactly

\[
y^{-1}e^{2\pi a/y}(1-e^{-2\pi/y})^2.
\tag{45}
\]

These joint statements apply to cosine polynomials with coefficients independent of the output spin, and to convergent superpositions of them. They do not automatically control a sum of row-dependent $Q$ tests: the Kloosterman and arithmetic coefficients depend on the output spin. The $m=1$ part of $Q$ has spin-independent coefficients and is covered by (42); higher Kloosterman terms require their angular phases, while the scalar rank-one term also singles out one row. The row identity (30) is the applicable statement for the full canonical kernel.
