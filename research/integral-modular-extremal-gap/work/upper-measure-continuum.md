# Closed-form positive measure family

Date: 2026-10-20. Status: the potential identities and polygon majorant below are derived analytically; the optimization results are floating-point exploration only. None improves the established bound. This record complements the discrete multiplier search without asserting a global optimum over measures.

## Uniform segment

Let \(a_0,a_1\) lie in the upper half-plane, let \(d=a_1-a_0\ne0\), and distribute total strength \(N\) uniformly over the conjugate-paired quadratic shapes with upper root \(a(t)=a_0+td\), \(0\le t\le1\). Define

\[
L(w;a_0,a_1)=\int_0^1\log|w-a_0-td|\,dt.
\]

Writing \(z_0=w-a_0\), \(z_1=w-a_1\), integration gives the closed form

\[
L=\log|z_0|-\operatorname{Re}\left\{\frac{z_1}{d}
\operatorname{Log}\frac{z_1}{z_0}\right\}-1.
\tag{1}
\]

The ratio logarithm uses its principal branch. Along a straight segment avoiding zero, this is the continuous change of argument of the two endpoints. A common branch change in the endpoint logarithms contributes only a purely imaginary constant before taking the real part. Formula (1) extends continuously onto the segment and to its endpoints; at an endpoint its value is \(\log|d|-1\).

The paired potential is

\[
U(w)=N\{L(w;a_0,a_1)+L(w;\bar a_0,\bar a_1)\}.
\tag{2}
\]

For real \(w\), its derivative is

\[
U'(w)=2N\operatorname{Re}\left\{-\frac1d
\operatorname{Log}\left(1-\frac d{w-a_0}\right)\right\}.
\tag{3}
\]

This directly supplies the stationary and real-phase constraints. Angular evaluation can avoid a large \(j\)-value cancellation by applying (1) to the segment endpoints \(E_4(q)^3-D(q)a_0\) and \(E_4(q)^3-D(q)a_1\). The two conjugate-segment logarithms then already include the \(2N\log|D(q)|\) contribution.

The six real optimization variables were the two complex endpoints, total strength, and vacuum root. The numerical script [upper-measure-continuum.py](upper-measure-continuum.py) constrained sampled primary angular cost on \(0<r\le1/128\), a vacuum nome interval of half-width \(0.00005\), sampled real \(P\), and the exact scalar stationary equation. It included a relative \(0.1\%\) variation in the common total mass, with target net angular reserve \(0.02\) and real lower bound \(0.02\). These are finite samples, not continuous-domain bounds or independent variations of a discretized density.

Three starts gave a best numerical value

\[
a_0\simeq22331.5011+100i,\quad
a_1\simeq22278.0884+22098.0040i,\quad
N\simeq0.0007864031,
\]

\[
v\simeq0.8946575025,
\qquad
\mu_{\rm reflected}\simeq0.1166565152.
\]

The optimizer drives the lower imaginary endpoint to its imposed minimum \(100\), and nearly removes the horizontal slope. The displayed value is worse than the five-shape bound. The [executed output](upper-measure-continuum.json) retains termination status and numerical residuals; feasibility at the displayed last digits is not certified.

## Arcsine segment

For the arcsine density on the same segment, let \(c=(a_0+a_1)/2\), \(h=(a_1-a_0)/2\), and \(z=(w-c)/h\). Define

\[
S(z)=\sqrt{z-1}\sqrt{z+1},\qquad S(z)\sim z\quad(z\to\infty).
\]

The logarithmic potential of one segment is

\[
L_{\rm arc}(w)=\log|h/2|+\log|z+S(z)|,
\qquad
\partial_w\mathcal L_{\rm arc}(w)=\frac1{hS(z)}.
\tag{4}
\]

The square-root product specifies the branch off \([-1,1]\), and the real potential extends continuously across the segment. Adding the conjugate expression produces the real paired potential. The [arcsine search](upper-measure-continuum-arcsine.py) used the same sampled interfaces. Its best reported stationary value was \(v\simeq0.8943532698\), or \(\mu_{\rm reflected}\simeq0.1166974737\), also worse. See the [executed output](upper-measure-continuum-arcsine.json). Endpoint concentration raises the angular cost enough that the optimizer keeps the smaller imaginary endpoint near \(1623\).

## Circle and explicit finite polynomial

A uniform upper semicircle of roots centered at real \(C\), paired with its reflected lower semicircle, has total strength \(N\) and potential

\[
U_\infty(w)=2N\log\max\{|w-C|,R\}.
\tag{5}
\]

This follows by averaging \(\log|w-C-Re^{i\theta}|\) over the full circle. The endpoints have zero imaginary part, so a compact-support theorem requiring a fixed positive lower bound on every \(B\) does not directly cover this limiting measure.

There is, however, an explicit finite polynomial approximation. For each integer \(m\ge1\), use the \(m\) upper roots

\[
a_k=C+R\exp\left(\frac{(2k+1)\pi i}{2m}\right),
\qquad 0\le k<m,
\]

with strength \(N/m\) each. All imaginary parts are strictly positive. The conjugate product and its potential are exactly

\[
\prod_{k=0}^{m-1}(w-a_k)(w-\bar a_k)
=(w-C)^{2m}+R^{2m},
\]

\[
U_m(w)=\frac Nm\log|(w-C)^{2m}+R^{2m}|.
\tag{6}
\]

For real \(w\), (6) converges to (5), and

\[
U_m'(w)=\frac{2N(w-C)^{2m-1}}{(w-C)^{2m}+R^{2m}},
\qquad |U_m'(w)|\le\frac{2N}{R}.
\tag{7}
\]

Indeed the maximum absolute derivative is attained at \(|w-C|=R(2m-1)^{1/(2m)}\) and is below \(2N/R\). Thus this regular-polygon approximation has no diverging real derivative as its smallest imaginary root approaches zero. For rational \(C,R\), the entire polynomial in (6) has rational coefficients, even though the individual root coordinates are generally algebraic. A fixed \(m\) can be chosen before the large-charge limit.

## Uniform angular majorant

Put

\[
h_m(u)=\frac Nm\log(u^{2m}+R^{2m}),\qquad u\ge0.
\]

The triangle inequality gives \(U_m(w)\le h_m(|w-C|)\), with equality for real \(w\). In the variable \(x=u^2>0\),

\[
\frac{d}{dx}h_m(\sqrt x)
=\frac{Nx^{m-1}}{x^m+R^{2m}}
\le\min\left\{\frac N{R^2},\frac N x\right\}.
\tag{8}
\]

The first inequality follows from \(y^{m-1}\le1+y^m\), \(y=x/R^2\); the second is immediate. Consequently, for \(u_1>u_0>0\),

\[
h_m(u_1)-h_m(u_0)
\le N\min\left\{\frac{u_1^2-u_0^2}{R^2},\ 2\log\frac{u_1}{u_0}\right\}.
\tag{9}
\]

If \(u_0=0\), use only the first term. If \(u_1\le u_0\), the increment is at most zero.

For a complex nome \(q\) and its positive real comparison nome \(q_0\), set \(u_1=|j(q)-C|\), \(u_0=|j(q_0)-C|\), and let \(B(u_1,u_0)\) denote the bound in (9), or its stated boundary case. The degree-normalized multiplier obeys the **uniform-in-\(m\)** inequality

\[
\begin{aligned}
&\frac Nm\log\frac{|(E_4(q)^3-CD(q))^{2m}+(RD(q))^{2m}|}
{(E_4(q_0)^3-CD(q_0))^{2m}+(RD(q_0))^{2m}}\\
&\hspace{12mm}\le
2N\log\left|\frac{D(q)}{D(q_0)}\right|+B(u_1,u_0).
\end{aligned}
\tag{10}
\]

The logarithmic alternative in (9) is needed near the primary cusp. The constant derivative bound \(N/R^2\) alone grows too quickly there after angular normalization. The logarithmic bound instead has the correct small-nome behavior away from \(u_0=0\). Formula (10) is a possible sufficient certificate interface; no feasible candidate using it was found or claimed here.

The [circle search](upper-measure-continuum-circle.py) tested the limiting potential (5), with the vacuum real \(j\)-value strictly left of the circle. It also sampled both one-sided real derivatives at the circle intersections. All four attempted local searches were substantially infeasible: sampled constraint deficits ranged from about \(19\) to \(51\). Their small printed reflected slopes are therefore **not feasible candidates**. The [output](upper-measure-continuum-circle.json) records these failures. They neither exclude all circles nor test every use of (10).

## Circle away from the real axis

There is a simple dominance result for a different circle construction. Suppose a root circle has center \(a=C+iB\) and radius \(R<B\), and pair it with its conjugate circle. Its averaged potential is

\[
\log\max\{|w-a|,R\}+\log\max\{|w-\bar a|,R\}.
\]

For every real \(w\), this agrees exactly with the central quadratic atom's potential \(\log|w-a|+\log|w-\bar a|\), including real derivatives. For every complex \(w\), it is at least that atom's potential. It therefore preserves stationary and real-phase data while weakly increasing every angular log-modulus increment from a real base point. Such a circle replacement cannot improve an angular upper-bound constraint. The real-centered circle (5) is not covered by this dominance argument.

## Scope

The useful outputs are the closed-form segment potentials, the explicit regular-polygon multiplier, and the uniform majorant (10). These formulas expose possible limiting structures and avoid treating an infinite positive measure as an automatically admissible modular multiplier. The numerical batches supplied no new bound, and no optimization was promoted to a proof. All archived inputs remained read-only; no previous certificate or review was rerun.
