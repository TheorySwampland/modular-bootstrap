# Continuous multiplier obstruction after real-phase relaxation

Date: 2026-10-20. Status: the local curvature identities and the uniform exclusion for \(v\ge447/500\) below are analytic. The sharper scalar threshold is exploratory. No optimization, full angular cover, old certificate replay, or new spectral bound was performed. The setting is the enlarged positive-measure class of [real-phase-relaxation.md](real-phase-relaxation.md), without the earlier \(P_\nu>0\) condition.

The main conclusion is a family obstruction: a positive root distribution whose logarithmic potential agrees near the vacuum value with a real pole to its right cannot reach the current upper bound. This excludes the useful smooth branch of both a real-centered circular distribution and a Cauchy distribution on a vertical line. A vertical arcsine distribution has a different local response, but its formal best local limit has divergent finite-angle cost.

## Common notation

Let \(v\in(1/2,1)\), \(s=v(1-v)\), and put

\[
u=j(v)=\frac{256(1-s)^3}{s^2},\qquad
a=\frac{2+s}{1-s},\qquad
b_v=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\tag{1}
\]

Here \(K\) uses the elliptic parameter convention of the existing measure theorem. The reflected primary radius and modular nome are

\[
r=\exp\left[-\pi\frac{K(v)}{K(1-v)}\right],
\qquad t=r^2,\qquad
\kappa=\frac{(1+r)^2}{r}.
\tag{2}
\]

Thus \(j(t)=u\). In formulas with nome argument, write

\[
\mathcal D(q)=q\prod_{n\ge1}(1-q^n)^{24},\qquad
j(q)=\frac{E_4(q)^3}{\mathcal D(q)},\qquad
L=q\frac{d}{dq}.
\]

The following quantities are evaluated at the positive nome \(t\):

\[
p=\frac{E_6}{E_4},\qquad
Q=\frac{L^2j}{j}
=\frac23p^2+\frac12E_4-\frac16E_2p,
\]

\[
\delta=-L^2\log\mathcal D
=\frac{E_4-E_2^2}{12},
\qquad e=\delta-\frac6\kappa.
\tag{3}
\]

The Ramanujan differential identities give \(Lj=-jp\) and (3).

For a positive shape measure \(\nu\) of mass \(N\), define its paired root potential by

\[
U(w)=\int\left[\log|w-J-iB|+\log|w-J+iB|\right]\,d\nu(J,B).
\tag{4}
\]

The total root mass is \(2N\). Its real stationary equation is

\[
-\frac{au}{2}U'(u)-N=b_v.
\tag{5}
\]

Indeed the stationary reward of one shape is \(au\operatorname{Re}(J+iB-u)^{-1}-1\), as in [measure-dual-potential.md](measure-dual-potential.md). At the fixed radius (2), the full angular kernel is

\[
G_\nu(r,\cos\theta)
=\frac{\kappa}{1-\cos\theta}
\left[
2N\log\left|\frac{\mathcal D(te^{2i\theta})}{\mathcal D(t)}\right|
+U(j(te^{2i\theta}))-U(u)
\right].
\tag{6}
\]

The necessary angular inequality is \(G_\nu-48N\le2\). A strict certificate has a strictly smaller right side. Only this necessary condition at the reflected primary radius is used below.

## Real-pole germ

Suppose \(b_v>0\) and, on an open complex neighborhood of \(u\), the potential has the form

\[
U(w)=2N\log|w-T|+\text{constant},
\qquad T>u.
\tag{7}
\]

Set \(h=(T-u)/u\). Equations (5) and (7) give

\[
N\left(\frac ah-1\right)=b_v,\qquad
0<h<a,\qquad
N=\frac{b_vh}{a-h}.
\tag{8}
\]

The \(x=1\) extension of (6) can be computed from the local analytic logarithm. For any nonzero analytic function \(F\) real on the positive axis,

\[
\log|F(te^{2i\theta})|-\log|F(t)|
=-2\theta^2L^2\log F(t)+O(\theta^4).
\]

For (7),

\[
L^2\log(T-j)=-\frac{Q}{h}-\frac{p^2}{h^2}.
\]

Consequently the exact net primary curvature cost is

\[
\boxed{\;
C_v(h):=G_\nu(r,1)-48N
=8\kappa b_v
\frac{p^2/h+Q+eh}{a-h}.
\;}
\tag{9}
\]

This is a necessary cost after removal of the mixed-real condition; it does not use \(P_\nu\), either real-phase monotonicity condition, or a negative-vacuum bound.

Whenever \(Q+ae>0\), minimization over \(0<h<a\) is elementary:

\[
h_*=\frac{ap}{p+\sqrt{p^2+aQ+a^2e}},
\]

\[
\boxed{\;
\min_{0<h<a}C_v(h)=8\kappa b_v\Lambda_v,\qquad
\Lambda_v=
\frac{aQ+2p^2+2p\sqrt{p^2+aQ+a^2e}}{a^2}.
\;}
\tag{10}
\]

The derivative of the fraction in (9) has the sign of
\((Q+ae)h^2+2p^2h-ap^2\), so the displayed critical point is its unique minimum. The fraction diverges at both endpoints under the stated hypotheses.

Exploratory scalar evaluations of (10), using the Lambert series for \(E_2,E_4,E_6\), are:

| \(v\) | Minimum net curvature cost | \(h_*\) | Reflected slope \(\mu(v)\) |
| --- | ---: | ---: | ---: |
| \(0.892\) | \(1.6802896222\) | \(0.8339542003\) | \(0.1170131089\) |
| \(0.894\) | \(2.4982311299\) | \(0.8321727115\) | \(0.1167449894\) |
| \(0.896\) | \(3.3553751221\) | \(0.8303859820\) | \(0.1164753472\) |
| \(0.900\) | \(5.1972872804\) | \(0.8267971287\) | \(0.1159312426\) |

Here \(\mu(v)=[1+K(1-v)^2/K(v)^2]/12\). The scalar equation \(\min C_v=2\) has a numerically observed crossing at \(v\simeq0.8927928475160552\), corresponding to \(\mu\simeq0.1169069982874329\). No root enclosure or global monotonicity assertion is attached to those decimal values. The following weaker uniform exclusion is proved without them.

## Uniform rational exclusion

**Proposition.** Every potential satisfying (7) and stationarity at \(v\ge447/500\) violates the necessary primary angular condition. More precisely,

\[
C_v(h)>\frac{56}{25}>2
\qquad(0<h<a).
\tag{11}
\]

First, \(a\) decreases on \(v>1/2\), and its rational value at \(447/500\) is less than \(7/3\). Also \(b_v\) increases there. To bound the latter from below, use the arithmetic-geometric mean identity

\[
b_v=\frac1{24}-
\frac{\operatorname{AGM}(1,\sqrt{1-v})^2}{12(2v-1)}.
\]

At \(v=447/500\), elementary upper bounds for the AGM iteration are

\[
\sqrt{1-v}<0.3256,\quad
a_1<0.6628,\quad b_1<0.5707,\quad
a_2<0.61675,\quad b_2<0.6151,
\]

\[
a_3<0.615925=\frac{24637}{40000}.
\]

The square of the last rational is less than \(47477/125000=0.379816\), which is exactly \(12(2v-1)(1/24-3/2000)\) at this \(v\). Hence

\[
a<\frac73,\qquad b_v>\frac3{2000}.
\tag{12}
\]

Next, \(t<1/20000\). One direct verification avoids elliptic numerical evaluation. At \(q_0=1/20000\), the Lambert sums and \(\sigma_k(n)\le n^{k+1}\) give

\[
E_4(q_0)
\le1+240\frac{q_0(1+11q_0+11q_0^2+q_0^3)}{(1-q_0)^5}
<1.013,
\]

\[
E_6(q_0)
\ge1-504\frac{q_0(1+57q_0+302q_0^2+302q_0^3+57q_0^4+q_0^5)}
{(1-q_0)^7}
>0.974.
\tag{13}
\]

The product estimate

\[
\frac{\mathcal D(q_0)}{q_0}
\ge\exp\left[-\frac{24q_0}{(1-q_0)^2}\right]
\ge1-\frac{24q_0}{(1-q_0)^2}>0.9987
\]

then implies

\[
j(q_0)<20000\frac{1.013^3}{0.9987}<21000.
\]

On the other hand, direct rational substitution gives \(j(447/500)>21000\). The real \(j(v)\) increases for \(v>1/2\), while \(j(q)\) decreases on the real primary nome interval. Therefore \(t<q_0\) throughout the range in question.

The estimates in (13) hold uniformly for \(0<q\le q_0\). The analogous bound
\(E_2(q)\ge1-24q(1+q)/(1-q)^3>0\) gives

\[
\frac{24}{25}<p\le1,\qquad
Q>\frac{47}{50},\qquad
\delta\ge0,\qquad
\kappa>140,\qquad
e>-\frac3{70}.
\tag{14}
\]

For the bound on \(Q\), use
\(Q\ge(2/3)(24/25)^2+1/2-1/6>47/50\).
For the last two bounds, \(\kappa\ge1/\sqrt t>\sqrt{20000}>140\).
The elementary rational inequalities in (12)–(14), including each AGM square comparison, were evaluated with exact fractions; none uses a floating-point enclosure.

For every \(0<h<a<7/3\), the numerator in (9) is positive and

\[
\frac{p^2/h+Q+eh}{a-h}
>
\frac{576/(625h)+47/50-3h/70}{7/3-h}
>\frac43.
\tag{15}
\]

The second inequality is equivalent to positivity of

\[
\frac{271}{210}h^2-\frac{977}{450}h+\frac{576}{625}.
\]

Its leading coefficient is positive and its discriminant is exactly
\(-308221/7087500<0\). Combining (12), (14), and (15) proves
\(C_v(h)>8\cdot140\cdot(3/2000)\cdot(4/3)=56/25\).

Since \(\mu(v)\) decreases with \(v\), exclusion for \(v\ge0.894\) already prevents this family from improving the established upper bound \(0.11642055\). This is an obstruction to the multiplier family, not a lower bound on the modular spectral gap.

## Distribution covered by the obstruction

A uniform full circle of radius \(R\) centered at real \(C\), with total root mass \(2N\), has potential

\[
U_{\rm circ}(w)=2N\log\max\{|w-C|,R\}.
\tag{16}
\]

The upper semicircle is the positive shape measure and the lower semicircle its conjugate. At a differentiable real base point, \(b_v>0\) forces \(u<C-R\): inside the circle \(U'=0\) and (5) gives \(-N\); to the right \(U'>0\) and its left side is negative. On the useful left branch, (7) holds with \(T=C\). Thus (11) excludes this smooth limiting circle family. The finite polygon approximation in [upper-measure-continuum.md](upper-measure-continuum.md) has \(B>0\) at every root; sequences converging with a fixed positive separation between \(u\) and the circle inherit the curvature obstruction. A boundary layer with \(u\to C-R\) is not covered by that convergence statement.

For the full vertical line \(C+iy\), put root density

\[
d\sigma(y)=\frac{2Nb}{\pi(y^2+b^2)}\,dy,\qquad b>0.
\]

The exact potential is

\[
U_{\rm Cau}(w)
=N\log\left[(|\operatorname{Re}w-C|+b)^2+
(\operatorname{Im}w)^2\right].
\tag{17}
\]

For example, (17) follows by differentiating the Cauchy integral in each half-plane and fixing the constant by its behavior at infinity. On the useful side \(u<C\), it equals \(2N\log|w-(C+b)|\) throughout a neighborhood of \(u\), so \(T=C+b\). On the other differentiable side the stationary left side is negative. The ridge \(u=C\) is nonsmooth and does not satisfy the present saddle hypothesis.

The circle touches \(B=0\); the Cauchy distribution additionally has noncompact support. Neither automatically belongs to the compact positive-\(B\) measure theorem. The exclusion is nevertheless decisive for their differentiable potential limits and for approximations whose first two derivatives converge locally at a strictly separated base point. It makes no blanket claim about arbitrary singular boundary approximations.

## Vertical arcsine germ

There is a genuinely different local response for the arcsine distribution on the vertical segment \([C-iR,C+iR]\). Give the full segment root mass \(2N\), and define

\[
g_R(w)=\operatorname{arcosh}
\frac{|w-C-iR|+|w-C+iR|}{2R}.
\]

Its potential is

\[
U_{\rm arc}(w)=2N\left[\log(R/2)+g_R(w)\right].
\tag{18}
\]

This is the equilibrium potential of the segment, including its continuous value on the segment. At \(u<C\), set

\[
d=C-u,\qquad \rho=\sqrt{d^2+R^2},\qquad
k=\frac{\rho}{u},\qquad \eta=\frac d\rho\in(0,1).
\]

Then

\[
U'_{\rm arc}(u)=-\frac{2N}{\rho},\qquad
U''_{\rm arc}(u)=-\frac{2Nd}{\rho^3},\qquad
N=\frac{b_vk}{a-k},\quad0<k<a.
\tag{19}
\]

The curvature cost is therefore

\[
\boxed{\;
G_\nu(r,1)-48N
=8\kappa b_v\frac{Q+\eta p^2/k+ek}{a-k}.
\;}
\tag{20}
\]

The extra parameter \(\eta\) suppresses the \(p^2/h\) term in (9). When \(Q+ae>0\), the infimum of (20) over \(k,\eta\) is

\[
\frac{8\kappa b_vQ}{a},
\tag{21}
\]

approached by \(k\to0\) and \(\eta=o(k)\). Thus (11) is not an obstruction for the entire vertical arcsine family.

The local improvement in (21) does not yield a feasible angular limit. Fix \(c>1\), take \(\eta=o(k)\), and test the shrinking angle

\[
\theta_k=\frac{ck}{2p}.
\]

The expansion \(j(te^{2i\theta_k})=u-icku+O(k^2u)\), together with \(R=ku(1+o(1))\) and \(d=o(k^2u)\), gives

\[
g_R(j(te^{2i\theta_k}))\longrightarrow\operatorname{arcosh}c,
\qquad g_R(u)=\operatorname{atanh}\eta\longrightarrow0.
\]

Using \(N\sim b_vk/a\), \(1-\cos\theta_k\sim c^2k^2/(8p^2)\), and the \(O(\theta_k^2)\) discriminant increment in (6), one obtains

\[
G_\nu(r,\cos\theta_k)-48N
\sim
\frac{16\kappa b_vp^2\operatorname{arcosh}c}{ac^2k}
\longrightarrow+\infty.
\tag{22}
\]

The limit that minimizes the single \(x=1\) row therefore violates nearby angular rows by an unbounded amount. Nondegenerate arcsine parameters are not excluded here. Their upper-half measure approaches \(B=0\), so any use in the theorem would again require a compact approximation and strict full angular control.

## Relation to a global angular dual

Equations (9)–(11) explain the failure of a substantial closed-form family even after removing the real-phase restriction. Equations (20)–(22) identify why the endpoint curvature alone cannot characterize the enlarged class: a different measure can lower that curvature while shifting its cost to angles of order its support scale.

The completed [global continuous angular dual](upper-global.md) integrates the whole angular inequality and applies to each admissible compact positive measure, independently of these potential forms. It proves the enlarged-class method floor \(\mu\ge0.11503853318673867\ldots\) at the level of the infimum, and therefore also constrains compact approximations to the arcsine family. The present note neither supplies a better primal measure nor substitutes the local cost (21) for that global angular condition.
