# Growing Gaussian order and its moment variational problem

Date: 2026-10-20. Status: an exact finite-degree primal/dual formulation, a sharp whole-energy moment relaxation, and an explicitly solved continuum logarithmic-energy problem. The degree may grow proportionally to charge. No fixed-degree limit is taken in the exact formulation.

The finite-degree statements retain the complete vacuum and all energies in the primary half-line. The continuum equilibrium is solved below, but its identification with the smallest zero for the charge-dependent Bessel weight is left as a separate analytic step. Even that identification would concern a relaxation: the physical Fourier-odd constraints must still be enforced. No improved spectral bound is claimed.

The [entry](../ENTRY.md) was read in full. The growing full-spin integer-cone hierarchy is developed separately in [integer-spin-hierarchy.md](integer-spin-hierarchy.md). This note supplies its radial Gaussian sector and a concrete variational problem at degree proportional to charge. No numerical optimization or previous certificate replay was used.

## An exact tail decision

Growing derivative order at the two self-dual temperatures does not by itself produce a parity coupling. At each fixed charge, any finite self-dual jet pair has the form

\[
F(E)=e^{-2\pi E}P(E),\qquad
G(E)=e^{-\pi E}Q(E),
\tag{1}
\]

where \(P,Q\) are polynomials. Their degrees may be proportional to \(a\), or larger. If \(Q\not\equiv0\), then

\[
\frac{|F(E)|}{|G(E)|}
=e^{-\pi E}\frac{|P(E)|}{|Q(E)|}
\longrightarrow0
\quad(E\to\infty).
\tag{2}
\]

The exact parity cone \(F(E)\ge|G(E)|\) on an unbounded energy half-line therefore forces \(Q\equiv0\). This is a pointwise tail statement at each charge; growing the finite polynomial degree does not change it.

A nontrivial parity construction must also change the decay rate of its thermal component, or leave the finite polynomial-times-Gaussian class. A growing full-spin polynomial at a common Gaussian rate is a different possibility and is not excluded by (2).

## Physical radial polynomial

Use

\[
f(E)=e^{-2\pi E}P(E),\qquad \deg P\le 2n-1.
\tag{3}
\]

With \(E=|x|^2/2\) and the Fourier convention \(e^{-2\pi i x\cdot y}\), the exact radial Fourier-odd condition is

\[
P(E)=\sum_{\substack{0\le k\le2n-1\\k\ {\rm odd}}}
b_kL_k(4\pi E).
\tag{4}
\]

Equivalently, every even Laguerre coefficient vanishes. This follows from the radial Laguerre–Gaussian Fourier eigenvalue \((-1)^k\), with no restriction on how \(n\) depends on charge.

Let \(q=e^{-2\pi}\). The complete vacuum action is

\[
\mathcal V_a[P]
=e^{2\pi a}
\left[P(-a)-2qP(1-a)+q^2P(2-a)\right].
\tag{5}
\]

For (4), the exact weighted Fourier identity gives

\[
\mathcal V_a[P]=-\int_0^\infty P(E)\,d\mu_a(E),
\tag{6}
\]

\[
d\mu_a(E)=2\pi e^{-2\pi E}w_{\rm th}(E)\,dE,
\]

\[
w_{\rm th}(E)
=I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})
+I_0(4\pi\sqrt{(a-2)E}).
\tag{7}
\]

For \(a>2\), this measure is positive on \(E>0\). The null factors in (5) and (7) are retained exactly. At every fixed \(a,n\), Gaussian decay permits the required imaginary-vacuum Fourier interchange.

The primary condition is simply

\[
P(E)\ge0\qquad(E\ge g).
\tag{8}
\]

A polynomial satisfying (4), (5) with positive vacuum, and (8) gives a valid radial functional, hence a valid functional on every integer-spin primary. It does not exploit the additional freedom in spin.

## Exact growing-order semidefinite formulation

Put \(v(E)=(1,E,\ldots,E^{n-1})^{\mathsf T}\). The one-variable half-line positivity theorem gives the exact equivalence

\[
P(E)\ge0\quad(E\ge g)
\quad\Longleftrightarrow\quad
P(E)=v(E)^{\mathsf T}Av(E)
+(E-g)v(E)^{\mathsf T}Bv(E)
\tag{9}
\]

for some real positive semidefinite matrices \(A,B\) of size \(n\). The degree bound is \(\deg P\le2n-1\). This is an identity of polynomials, not a sampled sign test. It follows, for example, by factoring the nonnegative even polynomial \(P(g+y^2)\), or by the univariate half-line sum-of-squares theorem.

If \(P(E)=\sum_{r=0}^{2n-1}p_rE^r\), its \(k\)-th Laguerre coefficient is

\[
b_k=(-1)^k\sum_{r=k}^{2n-1}
\frac{r!\binom rk}{(4\pi)^r}\,p_r.
\tag{10}
\]

Indeed, \(\int_0^\infty e^{-x}x^rL_k(x)\,dx=(-1)^kr!\binom rk\) for \(r\ge k\), and the Laguerre polynomials are orthonormal for \(e^{-x}dx\).

The following is therefore an exact semidefinite feasibility problem for a physical radial certificate:

\[
\begin{cases}
A\succeq0,\quad B\succeq0,\\
P=v^{\mathsf T}Av+(E-g)v^{\mathsf T}Bv,\\
b_0=b_2=\cdots=b_{2n-2}=0,\\
\displaystyle
\sum_{r=0}^{2n-1}m_rp_r\le-1,
\end{cases}
\tag{11}
\]

where \(m_r=\int E^r\,d\mu_a\). The last normalization loses nothing because the problem is homogeneous. By (6), it means strictly positive complete vacuum action. The matrix size grows linearly with \(n\), so (11) directly defines the family \(n=\lfloor\rho a\rfloor\).

### Exact moment data

The positive measure has the exact Laplace transform

\[
\int_0^\infty e^{-2\pi(t-1)E}\,d\mu_a(E)
=A_a(t):=\frac1t e^{2\pi a/t}(1-e^{-2\pi/t})^2.
\tag{12}
\]

Thus

\[
m_r=\left(-\frac1{2\pi}\right)^r A_a^{(r)}(1).
\tag{13}
\]

There is also a finite explicit formula:

\[
\boxed{
\begin{aligned}
m_r=\frac{r!}{(2\pi)^r}\bigl[
&e^{2\pi a}L_r(-2\pi a)\\
&-2e^{2\pi(a-1)}L_r(-2\pi(a-1))\\
&+e^{2\pi(a-2)}L_r(-2\pi(a-2))
\bigr].
\end{aligned}}
\tag{14}
\]

It follows by differentiating \(t^{-1}e^{b/t}\):
\[
\frac{d^r}{dt^r}\left(t^{-1}e^{b/t}\right)
=(-1)^rr!t^{-r-1}e^{b/t}L_r(-b/t).
\]
The harmless common factor \(e^{2\pi a}\) may be removed from every moment. Equations (10)–(14) specify the entire growing-degree problem without numerical energy samples or a vacuum asymptotic replacement.

### Matching moment dual

For even \(k\le2n-2\), let

\[
C_{kr}=
\begin{cases}
\displaystyle\frac{r!\binom rk}{(4\pi)^r},&r\ge k,\\
0,&r<k.
\end{cases}
\]

Given real multipliers \(\lambda_k\), define corrected moments

\[
r_j=m_j+\sum_{\substack{0\le k\le2n-2\\k\ {\rm even}}}
\lambda_kC_{kj},
\qquad 0\le j\le2n-1,
\]

\[
H_0(r)=(r_{i+j})_{0\le i,j<n},\qquad
H_1(r)=(r_{i+j+1})_{0\le i,j<n}.
\tag{15}
\]

If

\[
H_0(r)\succeq0,\qquad H_1(r)-gH_0(r)\succeq0,
\tag{16}
\]

then the corrected functional is nonnegative on both terms in (9). On Fourier-odd polynomials the correction vanishes by (10), so \(\int P\,d\mu_a\ge0\). This excludes (11).

For \(g>1/(4\pi)\), this dual condition is also necessary when (11) is infeasible. The required constraint qualification can be checked explicitly. The Fourier-odd polynomial

\[
P_*(E)=-L_1(4\pi E)+\varepsilon[-L_{2n-1}(4\pi E)]
\tag{17}
\]

is strictly positive on \([g,\infty)\) for sufficiently small \(\varepsilon>0\), and has a strictly positive top coefficient. For \(n=1\), simply use \(-L_1\). To verify (17), first take an energy above every real root of the second summand; on the remaining compact interval the first summand has a positive minimum, so a small enough \(\varepsilon\) preserves positivity. A positive leading coefficient and a positive minimum on every finite part give an interior point of the half-line polynomial cone.

Thus the Fourier-odd subspace intersects the interior of that cone. Finite-dimensional conic separation gives the exact dual alternative: a functional nonnegative on their intersection is the sum of a half-line-positive moment functional and a functional annihilating the Fourier-odd subspace. The latter is precisely the even-Laguerre correction in (15).

Consequently, in the physically relevant range \(g>1/(4\pi)\),

\[
\boxed{\text{(11) is infeasible}
\quad\Longleftrightarrow\quad
\text{there exist }\lambda_k\text{ satisfying (16).}}
\tag{18}
\]

This is a matching primal/dual formulation at every finite \(a,n\), including \(n\) proportional to \(a\). It does not rely on a retained exponential rate.

## Sharp whole-energy moment relaxation

Temporarily omit only the even-Laguerre constraints. Define

\[
\Lambda_{n,a}
=\min_{\substack{Q\ne0\\\deg Q<n}}
\frac{\int E\,Q(E)^2\,d\mu_a(E)}
{\int Q(E)^2\,d\mu_a(E)}
=\lambda_{\min}\bigl(H_1(m),H_0(m)\bigr).
\tag{19}
\]

Both integrals are finite, and \(H_0(m)\) is positive definite. The number \(\Lambda_{n,a}\) is the smallest zero of the degree-\(n\) orthogonal polynomial for \(\mu_a\), equivalently the lowest node of its \(n\)-point Gaussian quadrature.

There is an exact sharp sign rule:

\[
\boxed{
\begin{gathered}
\exists\,P,\quad \deg P\le2n-1,\quad
P(E)\ge0\ (E\ge g),\quad
\int P\,d\mu_a<0\\
\Longleftrightarrow\qquad g>\Lambda_{n,a}.
\end{gathered}}
\tag{20}
\]

If \(g\le\Lambda_{n,a}\), representation (9) gives

\[
\int P\,d\mu_a
\ge\operatorname{tr}\!\left(AH_0(m)\right)
+(\Lambda_{n,a}-g)\operatorname{tr}\!\left(BH_0(m)\right)
\ge0.
\tag{21}
\]

Conversely, if \(Q\) minimizes (19) and \(g>\Lambda_{n,a}\), then

\[
P(E)=(E-g)Q(E)^2
\tag{22}
\]

is nonnegative on the entire half-line and has strictly negative integral. At equality \(g=\Lambda_{n,a}\), it gives zero integral.

More explicitly, if \(p_n\) is the degree-\(n\) orthogonal polynomial, the minimizer is proportional to

\[
Q(E)=\frac{p_n(E)}{E-\Lambda_{n,a}}.
\tag{23}
\]

Its other \(n-1\) roots are double contact points of the polynomial (22). Equations (19)–(23) are a complete variational description of the relaxation, with an exact nonnegative candidate on every energy and an exact positive-moment obstruction on the other side.

The missing physical constraint is substantial: (22) need not be Fourier odd. For example, at degree one the physical odd subspace consists of multiples of \(L_1(4\pi E)\), whereas the relaxed extremizer is \(E-\int E\,d\mu_a/\int d\mu_a\). These are generally different. Therefore \(\Lambda_{n,a}\) is a necessary obstruction for a degree-\(2n-1\) physical certificate, not its achieved gap.

## Continuum degree proportional to charge

Put \(E=ax\) and suppose \(n/a\to\rho>0\). On every compact subinterval of \(x>0\), the complete measure has density

\[
\frac{d\mu_a(ax)}{dx}
=\sqrt{\frac a2}\,
x^{-1/4}(1-e^{-2\pi\sqrt x})^2
\exp[-aQ(x)]\bigl(1+O(a^{-1})\bigr),
\]

\[
Q(x)=2\pi x-4\pi\sqrt x.
\tag{24}
\]

Formula (24) follows from the large-positive-argument expansion of \(I_0\) in each of the three terms in (7): the shifts \(a,a-1,a-2\) produce the factor \((1-e^{-2\pi\sqrt x})^2\). Thus the complete null subtraction is subexponential on a positive compact interval, but is not discarded in the exact finite-degree problem.

The associated logarithmic-energy problem is

\[
\boxed{
\inf_{\sigma\in\mathcal P([0,\infty))}
\left[
\frac1\rho\int Q(x)\,d\sigma(x)
-\iint\log|x-t|\,d\sigma(x)d\sigma(t)
\right].
}
\tag{25}
\]

This problem retains the full non-Gaussian profile at degree proportional to charge. The \(O(\sqrt a)\) Gaussian window of fixed-order interpolation cannot resolve an endpoint \(E=\kappa a\) with fixed \(\kappa<1\).

### Exact equilibrium endpoint

For \(0<m<1\), use the complete elliptic integrals in parameter convention,

\[
\mathbf K(m)=\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-m\sin^2\theta}},
\qquad
\mathbf E(m)=\int_0^{\pi/2}\sqrt{1-m\sin^2\theta}\,d\theta.
\]

Define

\[
\boxed{
\begin{aligned}
\beta(m)&=\frac{4\mathbf K(m)^2}{\pi^2},\\
\alpha(m)&=(1-m)\beta(m),\\
\rho(m)&=\frac4\pi\left[
\mathbf K(m)^2(1-m/2)-\mathbf K(m)\mathbf E(m)
\right].
\end{aligned}}
\tag{26}
\]

For each \(\rho>0\), there is exactly one \(m\in(0,1)\) with \(\rho=\rho(m)\). The equilibrium measure in (25) has support \([\alpha(m),\beta(m)]\).

Here is a direct verification, independent of any orthogonal-polynomial edge theorem. The endpoint equations are

\[
\int_\alpha^\beta
\frac{Q'(t)}{\sqrt{(\beta-t)(t-\alpha)}}\,dt=0,
\]

\[
\int_\alpha^\beta
\frac{tQ'(t)}{\sqrt{(\beta-t)(t-\alpha)}}\,dt=2\pi\rho,
\qquad Q'(t)=2\pi(1-t^{-1/2}).
\tag{27}
\]

The first equation is
\[
\frac{2\mathbf K(m)}{\pi\sqrt\beta}=1,
\qquad m=1-\alpha/\beta.
\]
For the normalized arcsine measure on \([\alpha,\beta]\),
\[
\mathbb E[t]=\beta(1-m/2),\qquad
\mathbb E[\sqrt t]=\frac{2\sqrt\beta}{\pi}\mathbf E(m).
\]
The second equation in (27) therefore gives exactly the last line of (26).

The density is explicitly

\[
\boxed{
\sigma_\rho'(x)=
\frac{\sqrt{(\beta-x)(x-\alpha)}}{\pi\rho\sqrt x}
\int_\alpha^\beta
\frac{dt}
{\sqrt t(\sqrt t+\sqrt x)
\sqrt{(\beta-t)(t-\alpha)}},
\quad \alpha<x<\beta.
}
\tag{28}
\]

It is strictly positive inside the interval. To verify its mass and equilibrium condition, let

\[
R(z)=\sqrt{(z-\alpha)(z-\beta)},\qquad R(z)\sim z
\quad(z\to\infty),
\]

\[
W(z)=\frac{R(z)}{2\pi\rho}
\int_\alpha^\beta
\frac{Q'(t)\,dt}{(z-t)\sqrt{(\beta-t)(t-\alpha)}}.
\tag{29}
\]

Equations (27) give \(W(z)=z^{-1}+O(z^{-2})\), so the density obtained from its jump has total mass one. The jump is (28), using

\[
\frac{Q'(t)-Q'(x)}{t-x}
=\frac{2\pi}{\sqrt t\sqrt x(\sqrt t+\sqrt x)}.
\]

On the support,
\[
2\rho\,\operatorname{PV}\int\frac{d\sigma_\rho(t)}{x-t}=Q'(x).
\]
Outside it, one has
\[
Q'(x)-2\rho W(x)
=\frac{R(x)}{\pi}
\int_\alpha^\beta
\frac{Q'(x)-Q'(t)}
{(x-t)\sqrt{(\beta-t)(t-\alpha)}}\,dt.
\tag{30}
\]

Because \(Q''(x)=\pi x^{-3/2}>0\), the right side is negative for \(0<x<\alpha\) and positive for \(x>\beta\). Thus \(Q-2\rho\int\log|x-t|\,d\sigma_\rho(t)\) equals its minimum constant on the support and is larger elsewhere. This is the full Euler inequality for (25); uniqueness follows from the usual strict convexity of logarithmic energy on probability measures of finite energy.

The parametrization is monotone. Differentiation gives

\[
\rho'(m)=\frac4\pi\mathbf K'(m)
\bigl(\mathbf K(m)-\mathbf E(m)\bigr)>0,
\]

\[
\alpha'(m)=
\frac{4\mathbf K(m)}{\pi^2m}
\bigl(\mathbf E(m)-\mathbf K(m)\bigr)<0.
\tag{31}
\]

Moreover \(\rho\) increases from zero to infinity, while \(\alpha\) decreases from one to zero. Near \(\rho=0\),

\[
\rho=\frac{\pi m^2}{16}+O(m^3),
\qquad
\alpha=1-2\sqrt{\rho/\pi}+O(\rho).
\tag{32}
\]

The leading small-\(\rho\) displacement agrees with the Gaussian-window scale; the finite-\(\rho\) elliptic curve is its nonlinear continuation.

### What still has to be transferred

Equation (25) and its solution (26)–(30) are proved continuum statements. To turn them into the assertion

\[
\frac{\Lambda_{n,a}}a\longrightarrow\alpha(\rho),
\qquad n/a\to\rho,
\tag{33}
\]

one must control the **smallest** zero for the actual charge-dependent weight (7), including exclusion of a vanishing number of outlying zeros below the equilibrium support. Weak convergence of the zero-counting measure alone is insufficient.

The varying-exponential-weight results of [Deift, Kriecherbauer, McLaughlin, Venakides, and Zhou](https://scholars.duke.edu/publication/803801) provide the relevant type of edge analysis, but their stated whole-line real-analytic setting is not directly the present half-line Bessel-difference weight. Here \(Q\) is singular in derivative at zero, and the positive prefactor in (24) depends on charge. This note does not silently identify those hypotheses. A restricted-range estimate or a verified half-line edge argument is still needed for (33).

Even after (33) is established, \(\alpha(\rho)\) describes the raw moment relaxation (20). The actual Fourier-odd problem is (11), or equivalently (15)–(18), and can have a larger threshold. The even-Laguerre corrections are the concrete additional variables that its large-degree analysis must retain.

## Constructive continuation

The smallest closed radial problem now consists of two \(n\times n\) positive semidefinite Gram matrices, the exact even-Laguerre equalities, and the complete vacuum moments (14), with \(n=\lfloor\rho a\rfloor\). A feasible solution has a whole-energy positivity certificate by polynomial identity (9); no energy mesh is needed.

The full-spin continuation can retain the same Gaussian Fourier-odd polynomial basis while replacing the radial half-line cone by the integer-spin hierarchy. The explicit tail failure (2) says that a growing self-dual parity polynomial alone is insufficient. The solved equilibrium (25) provides a quantitative degree-scale model, while the physical crossing constraints and the full-spin integer cone remain the parts that can change the resulting spectral bound.
