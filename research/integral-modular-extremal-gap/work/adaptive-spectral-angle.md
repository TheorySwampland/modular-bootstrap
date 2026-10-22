# A larger spectral window and the limit of the angle envelope

The current complete shifted sample source is controlled through $3.25a$ in the actual shaped inverse metric:

$$
\boxed{
\|P_B^{-1/2}b_{a;\le3.25a}\|\le e^{7.536a}.
}
\tag{1}
$$

The same bound holds for the added shell $3a<|r|\le3.25a$, including every Eisenstein and cusp contribution. The rate is strictly below $4\pi\sqrt{.36}=7.5398223686\ldots$. The improvement uses a different contour angle and an analytic two-interval enclosure; it is not a spectral scan.

There is also a precise limitation. Even if its angle is chosen separately at each scaled frequency, the root-location modulus envelope used here cannot certify a rate below the cap at $|r|/a\ge3.4$. That statement concerns this particular upper-envelope mechanism. It is not a lower bound for the actual signed sample sum or its inverse energy.

The [entry](../ENTRY.md) was read in full. The actual source, finite factors, integer multiplicity, positive-form normalization, and global complex product and Legendre estimates are those in [the tilted spectral shell](tilted-spectral-shell.md). This note changes only the analytic estimate of that same source. The new geometric comparison and envelope enclosure await independent review. Frequencies beyond the stated window remain unresolved.

## Parametric contour geometry

Retain

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad c=.255,\quad d=.025,\quad
\mu=.2271,\quad\nu=.2272,\\
B_0=\Phi_0(\kappa)+\nu\operatorname{arcosh}4.2
=4.278465261135\ldots,
\qquad T_{\rm box}=4\pi\sqrt{.28}.
\end{gathered}
\tag{2}
$$

Write an angle in the left half-plane as

$$
\theta=\arccos(-\chi),\qquad
s_\chi=\sqrt{1-\chi^2},\qquad
\alpha=\pi-\theta=\arccos\chi,
\qquad 0\le\chi<1.
\tag{3}
$$

For a nonzero row, let $j=|J|/a$, $\delta=j^2/(4\beta)$ and $b=\beta+\delta$. Parameterize its shifted hyperbolic contour by

$$
v=\sqrt{u^2+j^2},\qquad
z_j(u)=-\chi v+i s_\chi u,
\qquad t=az_j(u).
\tag{4}
$$

The scalar contour is the corresponding ray, obtained with $j=0$. Put

$$
R_j=|b+z_j|,\qquad C_j=|c+z_j|,
\qquad T_j=\operatorname{Re}\sqrt{\beta(b+z_j)}.
\tag{5}
$$

The exact equations are

$$
\begin{aligned}
R_j^2&=b^2-2b\chi v+v^2-s_\chi^2j^2,\\
C_j^2&=c^2-2c\chi v+v^2-s_\chi^2j^2,\\
T_j^2&=\frac\beta2(R_j+b-\chi v).
\end{aligned}
\tag{6}
$$

For every fixed angle below $\pi$ the branch deformation remains exact. In particular, on the retained physical source $x\ge j$,

$$
|x+z_j(u)|\ge(1-\chi)x\ge(1-\chi)\epsilon_0.
\tag{7}
$$

The complex Legendre denominator is therefore uniformly separated from zero. For the actual/model product comparison, an intermediate positive zero satisfies $r=e/a+\delta\ge\beta\ge2j$. Then

$$
|r+z_j(u)|^2
\ge(1-\chi)
\left[\frac12-\frac{1+\chi}{9}\right](r+v)^2.
\tag{8}
$$

This supplies the same $O(\log(2+|u|))$ product perturbation bound as in the preceding contour proof. Thus all actual-zero and complex-$Q_N$ estimates continue to hold uniformly at the fixed angle used below.

There is a useful stronger spin comparison. Hold $v$ fixed and vary $\delta$. If

$$
A=\beta(2\chi^2-1)+\delta-\chi v,
\tag{9}
$$

then

$$
R_j^2-A^2=s_\chi^2(v-2\beta\chi)^2\ge0,
\qquad
\partial_\delta T_j^2=\frac\beta2\left(1+\frac A{R_j}\right)\ge0.
\tag{10}
$$

Consequently

$$
\boxed{T_j(v)\ge T_0(v).}
\tag{11}
$$

The scalar function has its exact minimum at $v=2\beta\chi$:

$$
T_0(v)\ge\beta s_\chi.
\tag{12}
$$

It decreases before that point and increases afterwards. Its growth as $v\to\infty$ is a positive multiple of $\sqrt v$, so retained differences from the minimum control every fixed polynomial prefactor on the contour.

## A concrete angle

Choose

$$
\boxed{\chi=7/10,\qquad s_\chi=\sqrt{51}/10.}
\tag{13}
$$

For all used rows, the minimum growing-root ratio remains above one:

$$
\min_v R_j=s_\chi(\beta-\delta)>b-\kappa.
\tag{14}
$$

Thus the root-location bound has the form $[R_j/(\beta-\kappa)]^{D_a}$, as in the previous note.

At this angle,

$$
R_j(v)\le R_0(v),\qquad
C_0(v)^2-C_j(v)^2=s_\chi^2j^2.
\tag{15}
$$

For the first inequality, the squared difference is

$$
j^2\left[\chi^2-\frac12-\frac{\chi v}{2\beta}
+\frac{j^2}{16\beta^2}\right]\le0,
\tag{16}
$$

using $v\ge j$, $j\le\kappa<8\beta\chi$ and $\chi^2<1/2$.

Completing a square gives

$$
C_j^2\ge s_\chi^2(c^2-\kappa^2),
\qquad
\nu\log\frac{C_0}{C_j}
\le\frac{\nu}{2(c^2-\kappa^2)}j^2<2.672j^2.
\tag{17}
$$

The source's established physical entropy penalty is $\Phi_j(x)\le\Phi_0(x)-21j^2$ on $j\le x\le\kappa$. Hence (17) is fully absorbed before taking a scalar envelope. Equation (11) shows that the product action creates no additional spin loss.

For the complex Legendre parameter, $|p|\ge C_j/d$ and

$$
\left(\frac{C_j}{d}\right)^2
\ge\frac{s_\chi^2(c^2-\kappa^2)}{d^2}
=34.7004.
\tag{18}
$$

The ellipse identity therefore gives the explicit lower bound

$$
\operatorname{Re}\operatorname{arcosh}p
\ge\log(2C_j/d)-\varepsilon,
\qquad \varepsilon=.0074.
\tag{19}
$$

For an elementary verification, if $X^2\ge34.7004$ then $X^{-2}<.029$ and $\sqrt{1-X^{-2}}>.985$. The logarithmic loss from $\operatorname{arcosh}X$ to $\log(2X)$ is consequently below $29/3941<.0074$.

## Two-interval enclosure

Suppress the zero spin subscript and write

$$
R(v)=\sqrt{v^2-2\beta\chi v+\beta^2},\qquad
C(v)=\sqrt{v^2-2c\chi v+c^2},\qquad
f(v)=R(v)/C(v).
\tag{20}
$$

After the preceding spin comparison, the complete branch-source phase is bounded by

$$
\mathcal A+\mu\log f(v)
-4\pi[T_0(v)-\beta s_\chi],
\tag{21}
$$

where

$$
\begin{aligned}
\mathcal A={}&B_0+4\pi\beta(1-s_\chi)
-\mu\log(\beta-\kappa)-\nu\log(2/d)\\
&+(\mu-\nu)\log(c s_\chi)+\nu\varepsilon\\
={}&4.932330822374\ldots .
\end{aligned}
\tag{22}
$$

This retains the actual complete MWK source and scalar multiplicity through the same endpoint phase $B_0$. The term $(\mu-\nu)\log(c s_\chi)$ is valid because $\mu-\nu<0$ and $C(v)\ge c s_\chi$.

The global maximum of $f$ is explicit. If

$$
Z=\beta^2+c^2-2\beta c\chi^2,
\tag{23}
$$

then

$$
M(\chi)^2=
\frac{Z+\sqrt{Z^2-4\beta^2c^2(1-\chi^2)^2}}
{2c^2(1-\chi^2)}.
\tag{24}
$$

This follows by requiring the quadratic $M^2C(v)^2-R(v)^2$ to have zero discriminant. Equivalently, the sign of $f'(v)$ is the sign of

$$
\chi v^2-(\beta+c)v+\beta c\chi.
\tag{25}
$$

Its two roots straddle $\beta$, since (25) is positive at zero and negative at $\beta$. Hence

$$
f(v)\le M(\chi)\quad(v\ge0),
\qquad
f(v)\le\max\{1,f(\beta)\}=f(\beta)\quad(v\ge\beta).
\tag{26}
$$

On the other hand, $\beta<2\beta\chi$, so $T_0$ is decreasing throughout $[0,\beta]$. Split (21) at $v=\beta$. The two analytic upper bounds are

$$
\begin{aligned}
U_1&=\mathcal A+\mu\log M(\chi)
-4\pi[T_0(\beta)-\beta s_\chi],\\
U_2&=\mathcal A+\mu\log f(\beta).
\end{aligned}
\tag{27}
$$

They evaluate to

$$
U_1=4.940726401181\ldots,
\qquad
U_2=4.950769386270\ldots .
\tag{28}
$$

This enclosure avoids assigning the global ratio maximum and the product minimum to the same point. No sampled optimization is used. For $v\ge\beta$ the negative term $-4\pi[T_0(v)-\beta s_\chi]$ is retained in addition to $U_2$, so the unbounded contour tail remains integrable against every fixed polynomial factor. The part $v\le\beta$ has uniformly bounded length in the actual hyperbolic parameter.

For strict numerical separation it suffices to use

$$
\mathcal A<4.93234,\quad
\mu\log M<.093733,\quad
4\pi[T_0(\beta)-\beta s_\chi]>.085336,
\quad\mu\log f(\beta)<.018439.
\tag{29}
$$

Thus $U_1<4.941$ and $U_2<4.950779$.

## Actual complete window through $3.25a$

The exact branch shift contributes the frequency factor $e^{\alpha|r|}$, where $\alpha=\arccos(.7)$. The direct source moment has the existing box rate $T_{\rm box}$. Therefore both the scalar Mellin sum and every nonscalar cosine sum satisfy the uniform rate

$$
\boxed{
\Lambda(\rho)
\le\max\{T_{\rm box},\ \max(U_1,U_2)+\rho\arccos(.7)\}.
}
\tag{30}
$$

At $\rho=3.25$,

$$
U_2+3.25\arccos(.7)
=7.535815584368\ldots<7.536
<4\pi\sqrt\beta.
\tag{31}
$$

The coarse bounds (29) and $\arccos(.7)<.795399$ already give a value below $7.535826$.

The exact positive-form normalization and polynomial row-coefficient estimate from [nonscalar spectral sampling](nonscalar-spectral-sampling.md) now apply without change. All signed correlations within each infinite row sum remain in (30). Summing the $O(a)$ rows and all spectral columns in the finite window costs only a polynomial factor. The strict margin in (31) therefore proves (1) and

$$
\boxed{
\|P_B^{-1/2}b_{a;(3,3.25]}\|\le e^{7.536a}
}
\tag{32}
$$

for all sufficiently large $a$. The represented source is the actual fixed current member, including the original scalar finite factor and its chosen integer multiplicity.

## Why further angle optimization alone stops

The preceding proof uses an explicit root-location modulus envelope. On the scalar ray at a general fixed angle, define it before any further simplification by

$$
\begin{aligned}
\mathcal M_\theta(u)={}&B_0+
\mu\log\max\left\{1,\frac{|\beta+ue^{i\theta}|}{\beta-\kappa}\right\}\\
&-4\pi\left[\operatorname{Re}\sqrt{\beta(\beta+ue^{i\theta})}-\beta\right]
-\nu\operatorname{Re}\operatorname{arcosh}\frac{c+ue^{i\theta}}d .
\end{aligned}
\tag{33}
$$

Its signed-branch majorant at scaled frequency $\rho$ is

$$
\sup_{u\ge0}\mathcal M_\theta(u)+(\pi-\theta)\rho.
\tag{34}
$$

Suppose $\pi/2\le\theta<\pi$ and put $\chi=-\cos\theta$, $\alpha=\pi-\theta$. Evaluate (33) at the exact product minimum $u=2\beta\chi$. There

$$
|\beta+ue^{i\theta}|=\beta,
\quad
\operatorname{Re}\sqrt{\beta(\beta+ue^{i\theta})}
=\beta\sin\alpha,
\quad
|c+ue^{i\theta}|\le2\beta-c.
\tag{35}
$$

For every complex $z$ outside the cut,

$$
\operatorname{Re}\operatorname{arcosh}z
\le\operatorname{arsinh}|z|,
\tag{36}
$$

because the sum of its two focal distances is at most $2\sqrt{1+|z|^2}$. Thus (34) has the lower bound

$$
C_*-A\sin\alpha+\rho\alpha,
\quad
A=4\pi\beta,
\quad
C_*=B_0+\mu\log\frac\beta{\beta-\kappa}
+A-\nu\operatorname{arsinh}\frac{2\beta-c}d
=8.102975433904\ldots .
\tag{37}
$$

This is a lower bound on the explicit upper envelope (34), not on the actual source. Its minimum over the entire angle range is elementary:

$$
\inf_{0\le\alpha\le\pi/2}
(C_*-A\sin\alpha+\rho\alpha)
=
\begin{cases}
C_*-\sqrt{A^2-\rho^2}
+\rho\arccos(\rho/A),&0\le\rho<A,\\
C_*,&\rho\ge A.
\end{cases}
\tag{38}
$$

At $\rho=3.4$, this equals

$$
7.567989255602\ldots>7.5679
>4\pi\sqrt\beta.
\tag{39}
$$

It is nondecreasing in $\rho$. Angles below $\pi/2$ do not evade the conclusion: evaluating their envelope at $u=0$ already gives at least $C_{\rm cut}+\pi\rho/2$, which exceeds the cap at $\rho=3.4$.

Therefore choosing the angle separately as a function of $r/a$ cannot make this same root-location modulus envelope certify the whole middle range if that range reaches $3.4a$. Actual Padé root correlations, source cancellation, or a different physical-band spectral representative can still improve the true contraction. Equations (37)–(39) do not exclude any such mechanism and do not claim an inverse-energy lower obstruction.
