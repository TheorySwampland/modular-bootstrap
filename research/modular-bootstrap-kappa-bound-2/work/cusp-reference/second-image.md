# The denominator-two vacuum image

## Result

The denominator-two vacuum image has the exact integer-spin inverse density

\[
(-1)^J q_2(E,J),\qquad
q_2(E,J)={1\over4}w_+\!\left({E+J\over2}\right)
w_+\!\left({E-J\over2}\right),
\tag{1}
\]

where

\[
w_+(X)={\sqrt2\over\sqrt X}
\left[\cosh(\pi\sqrt{2aX})+
\cosh(\pi\sqrt{2(a-2)X})\right],\qquad a>2.
\tag{2}
\]

The image itself cannot be ordinarily T-periodized: its translates have a harmonic divergence. This is exactly the logarithmic divergence of the scalar density at E = 0. The canonical harmonic subtraction and the scalar finite part differ by the explicit constant \(4\log(4\pi)\).

After imposing any fixed energy cutoff b > 0, (1) is a genuine signed pure measure with finite absolute thermal transform at every positive height. Its transform equals the canonically regularized image minus an explicit bounded-energy correction. At the cusp x = 1/2 it has

\[
{1\over2y}e^{2\pi a/(4y)}
\left(1+e^{-2\pi/(4y)}\right)^2+O_{a,b}(1),
\tag{3}
\]

while its signed thermal transform at x = 0 is bounded as y tends to zero. The absolute thermal transform equals its transform at x = 1/2. Thus the cusp coefficient and its absolute thermal cost are both fixed, with no formal use of a divergent scalar integral.

This note constructs only one signed continuum image. It supplies no positive modular seed, integer spectrum, or full Poincaré sum. The convention is the primary transform used in [the angular profile test](../selected-injection/profile.md); the fixed vacuum remains separate.

## Chiral Gaussian inversion

Put λ = 2π and \(\mathfrak A=\lambda a\). For \(\operatorname{Re}p>0\), direct Gaussian integration gives

\[
\int_0^\infty e^{-\lambda pX}w_+(X)\,dX
=p^{-1/2}\left[
e^{\pi a/(4p)}+e^{\pi(a-2)/(4p)}\right].
\tag{4}
\]

Indeed, substitute X = u² in each term and use

\[
\int_0^\infty e^{-Au^2}\cosh(Bu)\,du
={\sqrt\pi\over2\sqrt A}e^{B^2/(4A)}
\quad(A>0).
\tag{5}
\]

For real p > 0, (5) follows by completing the square in the sum of the two Gaussian integrals on the whole real line. Absolute convergence and holomorphic continuation extend (4) to the half-plane, with the positive-real branch of \(p^{-1/2}\).

For z = u+iy, y > 0, set

\[
h_a(u,y)={1\over2|z|}
\exp\!\left({\mathfrak A y\over4|z|^2}\right)
\left|1+\exp\!\left(-{\lambda i\over4z}\right)\right|^2.
\tag{6}
\]

Taking p = y−iu in (4) and multiplying by its conjugate yields twice (6). Before discretizing spin, use

\[
X={E+J\over2},\qquad Y={E-J\over2},\qquad
dE\,dJ=2\,dX\,dY.
\tag{7}
\]

It follows that

\[
h_a(u,y)=
\int_{\mathbb R}e^{i\lambda uJ}
\int_{|J|}^\infty e^{-\lambda yE}q_2(E,J)\,dE\,dJ,
\tag{8}
\]

with q₂ exactly as in (1). The integrand is absolutely integrable jointly in E and J: the equivalent product of the two positive chiral Laplace integrals is finite. A marginal at J = 0 can nevertheless be infinite; one exceptional continuous-spin slice does not contradict joint integrability.

The physical image in question is

\[
g_2(x,y)=h_a(x-1/2,y).
\tag{9}
\]

Its continuous-spin Fourier multiplier is \(e^{-\pi iJ}\). At integer J this becomes exactly \((-1)^J\). The factor 1/4 in (1), the factor 1/2 in (6), and the spin sign therefore follow from the Gaussian integral and the Jacobian, rather than from a normalization convention for a Poincaré series.

## The two logarithmic divergences

At large real u, uniformly for y in a bounded positive interval,

\[
h_a(u,y)={2\over\sqrt{u^2+y^2}}+O_a(|u|^{-3}).
\tag{10}
\]

To check this, expand the exponential and the squared modulus in (6) in 1/z; the squared modulus is 4+O(|u|⁻²), with no term of order |u|⁻¹. Consequently \(\sum_n g_2(x+n,y)\) diverges harmonically.

At the scalar threshold, expansion of the coshes in (2) gives

\[
q_2(E,0)={4\over E}+4\pi^2(a-1)+O_a(E).
\tag{11}
\]

For a nonzero spin J, the singularity at E = |J| is instead a constant times \((E-|J|)^{-1/2}\), which is locally integrable. Thus the uncut scalar thermal integral diverges logarithmically, whereas every nonzero-spin thermal integral is finite.

Both divergences can be separated by the elementary baseline

\[
h_{\rm base}(u,y)={2\over\sqrt{u^2+y^2}},
\qquad
q_{\rm base}(E,J)={4\over\sqrt{E^2-J^2}}.
\tag{12}
\]

This pair follows from the same Gaussian calculation with each chiral factor replaced by \(2\sqrt2/\sqrt X\). Since a > 2, q₂−q_base is nonnegative. At J = 0 its threshold singularity cancels, and its scalar thermal integral is finite.

## Canonical periodization

Let \(H_N=\sum_{n=1}^N1/n\). Define

\[
\boxed{
G_2(x,y)=\lim_{N\to\infty}
\left[\sum_{n=-N}^N h_a(x+n-1/2,y)-4H_N\right].}
\tag{13}
\]

After subtracting 2/|n| from each nonzero translate, the summands are O(|n|⁻²) on every compact set in x and y > 0. The derivatives also converge locally uniformly. Thus (13) is a well-defined smooth function. Shifting x by one changes a finite partial sum only by its two endpoint terms, whose difference tends to zero. Hence G₂ is T-periodic. Its real analyticity also follows from the finite-cutoff identity below.

For J ≠ 0 its Fourier coefficient is

\[
\widehat G_2(J;y)=(-1)^J
\int_{|J|}^\infty e^{-\lambda yE}q_2(E,J)\,dE.
\tag{14}
\]

A direct justification avoids applying ordinary L¹ Fourier inversion to h_a itself. By (10), h_a−h_base is integrable in u. Its continuous-spin density is q₂−q_base, whose thermal marginal is continuous also at J = 0 and exponentially decreasing in |J| for fixed y > 0. Ordinary Fourier inversion and periodization apply to this difference.

For the baseline, the nonzero-frequency integral converges in the Dirichlet sense. A Gaussian representation of \((u^2+y^2)^{-1/2}\), with an auxiliary Gaussian cutoff if needed, gives

\[
\begin{aligned}
\int_{\mathbb R}{2e^{-i\lambda Ju}\over\sqrt{u^2+y^2}}\,du
&=2\int_0^\infty t^{-1}
e^{-y^2t-\lambda^2J^2/(4t)}\,dt\\
&=4\int_0^\infty e^{-\lambda y|J|\cosh v}\,dv\\
&=\int_{|J|}^\infty
{4e^{-\lambda yE}\over\sqrt{E^2-J^2}}\,dE.
\end{aligned}
\tag{15}
\]

The middle equality uses \(t=(\lambda|J|/(2y))e^v\) and the symmetry in v; the final equality uses E = |J| cosh v. Translation by 1/2 gives the sign in (14). This proves the asserted coefficient for the baseline and hence for the full image. In particular the unregularized Fourier integral in this argument is conditionally convergent, not absolutely integrable.

## Scalar finite part

The scalar coefficient of the baseline periodization is elementary:

\[
\begin{aligned}
\widehat G_{\rm base}(0;y)
&=\lim_{N\to\infty}
\left[\int_{-N-1/2}^{N+1/2}{2\,du\over\sqrt{u^2+y^2}}-4H_N\right]\\
&=4\log(2/y)-4\gamma_{\rm E},
\end{aligned}
\tag{16}
\]

where \(\gamma_{\rm E}=\lim_N(H_N-\log N)\). Adding the scalar coefficient of the integrable difference gives

\[
\boxed{
\widehat G_2(0;y)=
4\log(2/y)-4\gamma_{\rm E}
+\int_0^\infty e^{-\lambda yE}
\left[q_2(E,0)-{4\over E}\right]dE.}
\tag{17}
\]

The subtraction is integrable both at zero, by (11), and at infinity after the thermal factor. Define the energy finite part by

\[
\operatorname{FP}Q_0(y)=
\lim_{\epsilon\downarrow0}
\left[\int_\epsilon^\infty e^{-\lambda yE}q_2(E,0)\,dE
+4\log\epsilon\right].
\tag{18}
\]

The elementary exponential-integral limit
\(\lim_{z\downarrow0}[\int_z^\infty e^{-v}\,dv/v+\log z]=-\gamma_{\rm E}\)
now yields

\[
\operatorname{FP}Q_0(y)
=-4\gamma_{\rm E}-4\log(\lambda y)
+\int_0^\infty e^{-\lambda yE}
\left[q_2(E,0)-{4\over E}\right]dE.
\tag{19}
\]

Comparing (17) and (19) fixes the normalization constant:

\[
\boxed{\widehat G_2(0;y)
=\operatorname{FP}Q_0(y)+4\log(2\lambda)
=\operatorname{FP}Q_0(y)+4\log(4\pi).}
\tag{20}
\]

Changing the convention for harmonic subtraction would change a scalar constant. Formula (13) fixes the convention and (20) gives its precise spectral meaning. No scalar atom or divergent density is implicitly discarded.

## A finite energy cutoff

For b > 0, define the genuine signed measure

\[
d\mu_{2,b;J}(E)=(-1)^Jq_2(E,J)
\mathbf1_{\{E\ge b,\ E>|J|\}}\,dE,
\tag{21}
\]

and its primary transform

\[
T_{2,b}(x,y)=\sum_{J\in\mathbb Z}(-1)^Je^{i\lambda xJ}
\int_{\max(b,|J|)}^\infty e^{-\lambda yE}q_2(E,J)\,dE.
\tag{22}
\]

All integrals at a threshold are understood as locally integrable improper integrals. The scalar cutoff removes (11). The remaining density obeys

\[
q_2(E,J)\le {4e^{\lambda\sqrt{aE}}\over\sqrt{E^2-J^2}}.
\tag{22a}
\]

The edge singularities are integrable. For a fixed y > 0, absorb the square-root exponential into half the thermal factor. In each nonzero spin row, E = |J| cosh v then bounds the remaining integral by a constant times \(|J|^{-1/2}e^{-\lambda y|J|/2}\). Thus the spin sum is finite. The scalar integral over E ≥ b is finite separately. It follows that (21) is locally finite and (22) converges absolutely for each y > 0, with locally normal convergence when |Im x| < y.

Define the finite correction

\[
\begin{aligned}
C_b(x,y)={}&4\log(4\pi b)
+\int_0^b\left[e^{-\lambda yE}q_2(E,0)-{4\over E}\right]dE\\
&+\sum_{0<|J|<b}(-1)^Je^{i\lambda xJ}
\int_{|J|}^b e^{-\lambda yE}q_2(E,J)\,dE.
\end{aligned}
\tag{23}
\]

The scalar integrand has a finite limit at zero. The spin sum is finite, and its endpoint singularities are integrable. Thus C_b is a finite Fourier sum, entire in y, and bounded uniformly for real x and y in any bounded interval containing zero.

The exact finite-cutoff identity is

\[
\boxed{T_{2,b}(x,y)=G_2(x,y)-C_b(x,y).}
\tag{24}
\]

**Proof.** For nonzero J, subtract the bounded-energy integral from (14); only |J| < b is affected. For J = 0, split (18) at b and use

\[
\lim_{\epsilon\downarrow0}
\left[\int_\epsilon^b e^{-\lambda yE}q_2(E,0)\,dE+4\log\epsilon\right]
=4\log b+
\int_0^b\left[e^{-\lambda yE}q_2(E,0)-{4\over E}\right]dE.
\]

Equation (20) then gives exactly the first line of (23). Equality of all Fourier coefficients proves (24); the genuine series (22) is absolutely convergent, while (13) is continuous and periodic. ∎

The scalar term in C_b is a finite-part counterterm, not a claim that the uncut scalar density is a finite signed measure on [0,b]. It is bounded and entire as asserted. The finite part is only a device for relating the image formula to (21): the measure (21) itself has ordinary finite thermal integrals and contains no residual threshold counterterm.

## Cusp and thermal asymptotic

At x = 1/2, the n = 0 term in (13) is

\[
h_a(0,y)={1\over2y}e^{\mathfrak A/(4y)}
\left(1+e^{-\lambda/(4y)}\right)^2.
\tag{25}
\]

For n ≠ 0, (10) implies that
\(h_a(n,y)-2/|n|\) is bounded by a summable multiple of |n|⁻³ uniformly as y tends to zero. Consequently (24) gives

\[
\boxed{T_{2,b}(1/2,y)=
{1\over2y}e^{\mathfrak A/(4y)}
\left(1+e^{-\lambda/(4y)}\right)^2+O_{a,b}(1).}
\tag{26}
\]

At x = 0 every translate is at least distance 1/2 from the image's center. The subtracted translate sum is then uniformly bounded as y tends to zero, as is (23). Hence

\[
\boxed{T_{2,b}(0,y)=O_{a,b}(1).}
\tag{27}
\]

The signed transform in (27) has large cancellations. Since q₂ is positive, its absolute thermal transform is instead

\[
P_{|\mu_{2,b}|}(y)
=\sum_J\int_{\max(b,|J|)}^\infty e^{-\lambda yE}q_2(E,J)\,dE
=T_{2,b}(1/2,y).
\tag{28}
\]

Thus (26) also gives the exact leading absolute thermal cost of adding this cusp image. It does not imply that the signed density can be added to a positive reference without checking the odd-spin edge bands.

The same argument is uniform for x = 1/2 + u y^{3/2}, with u in a compact real interval. Dividing by (25), the central image tends to \(\exp(-\mathfrak A u^2/4)\); all other translates and the finite-cutoff correction remain bounded. This is a local profile of the single denominator-two image, not a claim of full modularity.

## Review

Before this note was written, a separate agent independently derived the Gaussian normalization and Jacobian, the integer-spin sign, the harmonic subtraction, the scalar finite-part constant \(4\log(4\pi)\), and the finite-cutoff identity and cusp coefficient. A full review of the persisted proof is requested separately. The measure remains a signed continuum and the displayed cusp identity is the stated scope.
