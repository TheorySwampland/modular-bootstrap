# Integer-spin alias in a positive causal profile

Naively sampling a positive Klein–Gordon cosine profile on the physical spin lattice produces an error above the proposed exterior budget. Changing its donor depth cannot improve the best first-alias exponent. Positive mixtures of depths have the same limitation. This is a signed error estimate for the entire Bessel component, rather than a lower bound on an absolute envelope.

At the working parameters, the best normalized alias rate is \(7.85920864871\ldots\), compared with the exterior cap \(7.53982236861\ldots\). The symmetric depth attaining that minimum has enough actual canonical reserve even for the worst known scalar initializer envelope. Thus the alias issue cannot be attributed to a lack of removable positive density.

Positive angular smoothing by a compact Bessel autocorrelation cannot bring this construction's donor-side alias below the cap for the worst known initializer envelope. Even granting the largest physically allowed smoothing support, its normalized donor alias rate is at least \(7.67712356426\ldots\). The corresponding lower bound for canonical-size demand is below the cap. A full smoothed repair also has source-side aliases, whose signed combination with the donor error must be retained.

The result concerns a specified sampling construction and one actual Bessel component. It is not an inverse-energy obstruction for arbitrary integer-spin repairs. Signed changes across several depths, exact integer-row operators, and cancellation between the two actual window components remain outside the theorem.

The [entry](../ENTRY.md) was reread in full. The canonical reservoir and its specified remote-anchor initializer are those in [annulus-reservoir-geometry.md](annulus-reservoir-geometry.md). The common angular geometry is recorded in [common-angular-reservoir.md](common-angular-reservoir.md). The exact Fourier representation of the entire Bessel component is [equation (7) of angular-window-moment.md](angular-window-moment.md#fourier-endpoint-and-ordinary-moment). The deductions below have not received a separate independent review.

## Continuum profile and physical mesh

Put

$$
\lambda=4\pi,\qquad
R=aR_0,\qquad R_0=\sqrt{\beta(\beta-\kappa)},\qquad
0<r<1,\qquad L=(1-r)R.
\tag{1}
$$

The positive cosine propagator on the real line is

$$
d\mathcal C_L(u)
=\frac12(\delta_{-L}+\delta_L)
+c_L(u)\,du,
\qquad
c_L(u)=\mathbf1_{|u|<L}
\frac{\lambda L I_1(\lambda\sqrt{L^2-u^2})}
{2\sqrt{L^2-u^2}}.
\tag{2}
$$

With the Fourier convention \(\widehat f(\xi)=\int e^{-i\xi u}f(u)\,du\), its transforms are

$$
\widehat{\mathcal C_L}(\xi)
=\cosh\!\left(L\sqrt{\lambda^2-\xi^2}\right),\qquad
\widehat c_L(\xi)
=\cosh\!\left(L\sqrt{\lambda^2-\xi^2}\right)-\cos(L\xi).
\tag{3}
$$

Entire continuation is understood. For \(|\xi|>\lambda\), both terms on the right are ordinary cosines and their difference has absolute value at most two. For \(|\xi|<\lambda\), the difference is nonnegative and has exponential rate \(L\sqrt{\lambda^2-\xi^2}\).

For fixed \(\nu\ge0\), define the entire channel

$$
K_\nu(R,t)
=(R^2-t^2)^{-\nu/2}
I_\nu\!\left(\lambda\sqrt{R^2-t^2}\right).
\tag{4}
$$

Its Fourier density is supported on \([-\lambda,\lambda]\), is nonnegative, and is proportional to

$$
W_\nu(R,\xi)
=(\lambda^2-\xi^2)^{\nu-1/2}
{}_0F_1\!\left(;\nu+\tfrac12;
\frac{R^2(\lambda^2-\xi^2)}4\right).
\tag{5}
$$

The omitted proportionality constant is positive and independent of \(R\). On compact subsets of the open frequency interval,

$$
W_\nu(rR,\xi)
=\exp\!\left[rR\sqrt{\lambda^2-\xi^2}+O(\log a)\right].
\tag{6}
$$

The actual entire component of the order-\(32\) window uses \(\nu=33\). All powers of the cutoff multiplying this component are polynomial in \(a\), so they do not affect the rate below.

Physical integer spin places the donor centers at \(u=-J/2\). The mesh is therefore \(h=1/2\), whose reciprocal period is

$$
\frac{2\pi}{h}=4\pi=\lambda.
\tag{7}
$$

Consider the trapezoidal sampling error at zero tilt,

$$
\mathcal E_{r,a}
=h\sum_{m\in\mathbb Z}
c_L(hm)K_\nu(rR,hm)
-\int_{\mathbb R}c_L(u)K_\nu(rR,u)\,du.
\tag{8}
$$

At a sampled endpoint, use the average of the two one-sided density values. Any other bounded endpoint convention changes (8) by a polynomial times \(e^{r\lambda R}\). Placing the two endpoint atoms of (2) on their nearest integer-spin rows has the same upper rate and does not affect the conclusion.

## First alias and its sign

Poisson summation expresses (8) as the sum of nonzero aliases. Up to a common positive Fourier constant, the alias of index \(m\) is

$$
\int_{-\lambda}^{\lambda}
W_\nu(rR,\xi)\,
\widehat c_L(m\lambda-\xi)\,d\xi.
\tag{9}
$$

For \(m=1\), the overlap interval \(0<\xi<\lambda\) makes both square roots real. The integrand is nonnegative there. With \(t=\xi/\lambda\), its action is

$$
\lambda R\left[
(1-r)\sqrt{2t-t^2}+r\sqrt{1-t^2}
\right].
\tag{10}
$$

Define

$$
F(r)=\max_{0\le t\le1}
\left[(1-r)\sqrt{2t-t^2}+r\sqrt{1-t^2}\right].
\tag{11}
$$

For \(r\) in a fixed compact subinterval of \((0,1)\), the maximizer is unique and stays inside \((0,1)\). Laplace's estimate gives a strictly positive overlap contribution with rate \(\lambda R F(r)\). The \(m=-1\) overlap contributes the same amount.

The nonoverlap part of these two aliases has absolute size at most a polynomial times \(e^{r\lambda R}\), because \(|\widehat c_L|\le2\) outside its hyperbolic frequency interval. The remaining aliases have the same upper rate after summation. Here is the elementary tail control needed for that last assertion. Pair \(m\) with \(-m\). Uniformly for \(|\xi|\le\lambda\), the expansion of (3) at large \(m\) has leading paired term

$$
\frac{L\lambda}{m}\sin(m\lambda L)\cos(L\xi),
\tag{12}
$$

with remainder \(O((L+L^2)/m^2)\) once \(m\) exceeds a fixed multiple of \(1+L\). The sine harmonic sums are uniformly bounded; the remainder is summable. The preceding \(O(1+L)\) aliases each have a bounded cosine difference. Thus the symmetrically summed nonoverlap aliases are polynomially bounded before integration against \(W_\nu\). This also proves the stated endpoint-convention tolerance. No absolute summation of a spurious \(1/m\) bound is used.

Since \(F(r)>r\) on every such compact depth interval, the positive first-overlap term dominates those remainders. Therefore

$$
\boxed{
\mathcal E_{r,a}>0\quad\text{eventually},\qquad
\lim_{a\to\infty}\frac1a\log\mathcal E_{r,a}
=\lambda R_0 F(r).
}
\tag{13}
$$

Multiplying the source by an ordinary mass \(M_a=e^{sa+o(a)}\) adds \(s\) to this rate. Dividing by the actual zero-tilt window normalization subtracts \(4\pi\beta\); equivalently, the normalized error rate is \(s+\lambda R_0F(r)\).

## Depth optimization and positive mixture

The same frequency \(t=1/2\) gives, for every split,

$$
F(r)\ge
(1-r)\frac{\sqrt3}{2}+r\frac{\sqrt3}{2}
=\frac{\sqrt3}{2}.
\tag{14}
$$

Equality holds only at \(r=1/2\). Indeed the derivative of the expression in (11) at \(t=1/2\) is \((1-2r)/\sqrt3\); if \(r\ne1/2\), moving slightly in the appropriate direction strictly improves (14). For \(r=1/2\), symmetry and strict concavity make \(t=1/2\) the unique maximum.

This extends to a positive mixture of depths. Let \(\alpha_a\) be any nonnegative measure supported on a fixed compact subinterval of \((0,1)\), with total mass \(e^{o(a)}\). Polynomial or bounded positive normalizations of individual components can be included in it. The first-alias overlap stays nonnegative, and a frequency interval of width \(O(a^{-1})\) about \(t=1/2\) supplies the uniform lower rate in (14). The nonoverlap remainder is exponentially smaller relative to the positive overlap for each depth, uniformly on the compact interval. Consequently

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\int M_a\mathcal E_{r,a}\,d\alpha_a(r)
\ge s+\frac{\sqrt3}{2}\lambda R_0.
}
\tag{15}
$$

In particular, a positive depth mixture normalized to preserve a nonzero continuum target cannot eliminate this alias. Signed depth coefficients are not covered: they can cancel a selected alias moment, and controlling their full frequency dependence is a different problem.

For \(\kappa=.15,\ \beta=.36\), and canonical source rate \(s=S_\kappa=4\pi\sqrt\kappa\),

$$
\begin{aligned}
S_\kappa+\frac{\sqrt3}{2}\lambda R_0
&=7.859208648712\ldots,\\
C_{\rm cap}=4\pi\sqrt\beta
&=7.539822368615\ldots,\\
\text{excess}&=.319386280096\ldots.
\end{aligned}
\tag{16}
$$

If the demand is suppressed by \(e^{-\delta a}\), this construction still needs \(\delta>.319386280096\ldots\) merely to put the diagnosed entire-channel alias strictly below that cap. This is not a sufficient condition for the full repair. At the worst known initializer-envelope rate \(s=4\pi\sqrt{\kappa(1+\kappa)}\), the alias rate is \(8.211479938319\ldots\), with excess \(.671657569703\ldots\).

## Available density at the optimal split

The minimizing split \(r=1/2\) is compatible with the actual reservoir. Its continuum donor curve is

$$
x=x_0+\frac{j^2}{4\beta},\qquad
x_0=\beta-\frac{\beta-\kappa}{4}=.3075,
\qquad |j|\le R_0,
\tag{17}
$$

and its ordinary mass rate for canonical demand is

$$
H(j)=S_\kappa+4\pi\sqrt{R_0^2/4-j^2/4}.
\tag{18}
$$

Its shaped radius \(g=(x+\sqrt{x^2-j^2})/2\) stays above \(.296189500386\ldots\), well inside the known actual positive reservoir. The following sharper pointwise comparison improves the coarse estimate obtained by subtracting the maximum profile mass from the minimum canonical action.

Write \(h=x-g\). Then \(j^2=4gh\),

$$
(\beta-g)(\beta-h)=\beta(\beta-x_0),\qquad
g(h)=\frac{x_0-h}{1-h/\beta},\qquad
Q(h)=R_0^2/4-g(h)h.
\tag{19}
$$

The canonical-minus-profile gap divided by \(4\pi\) is \(\sqrt{g(h)}-\sqrt\kappa-\sqrt{Q(h)}\). It increases with \(h\) on the whole donor segment. To check the sign without a numerical search, use

$$
\begin{aligned}
g&\ge .29618,&0\le h&\le .06382,\\
0<-g'&\le .216,&\sqrt Q&\le R_0/2<.138.
\end{aligned}
\tag{20}
$$

These bounds follow directly from (19) and the endpoint values. The numerator controlling the derivative is

$$
(g+hg')\sqrt g+g'\sqrt Q
\ge(.29618-.06382\cdot.216)\sqrt{.29618}
-.216\cdot.138>0.
\tag{21}
$$

The minimum gap is therefore at \(j=0\), and is exactly

$$
\boxed{
\inf_j\left[\mathcal S(x,j)-H(j)\right]
=4\pi\left[\sqrt{.3075}-\sqrt{.15}
-\frac12\sqrt{.0756}\right]
=.373864854877\ldots.
}
\tag{22}
$$

Increasing the source rate to the actual initializer envelope \(4\pi\sqrt{\kappa(1+\kappa)}+\eta\) shifts \(H\) upward by \(.352271289607\ldots+\eta\). The remaining uniform cap margin is

$$
.021593565270\ldots-\eta>0
\tag{23}
$$

for a sufficiently small fixed anchor loss. The full profile, including its physical endpoints, stays away from the spin edge and has shaped radius above \(.1725\). Thus the established actual canonical lower estimate applies uniformly. Integer sampling, bounded energy-cell thickening, polynomial prefactors, and a fixed retained canonical fraction preserve this strict exponential margin.

## Positive angular smoothing

A natural remedy is to convolve the continuum source and donor with the same positive angular bump before sampling. Translation in the center variable preserves a continuum window identity. At fixed source depth \(R=aR_0\), the translated low source lies at

$$
E=\kappa a+\frac{z^2}{C}\ge\kappa a,\qquad J=2z.
\tag{24}
$$

Thus it retains the ordinary energy gap, while relaxing the stronger shaped-band clearing condition. Physical support requires

$$
|z|+R\le C,\qquad A\le A_{\max}:=\beta-R_0
\tag{25}
$$

if the smoothing bump has half-width \(Aa\).

This section estimates the donor-side quadrature error. Smoothing also makes the low source continuous in spin; sampling that source generates further aliases. A lower bound on the donor-side term alone does not exclude cancellation in the complete source-minus-donor response.

Consider a positive autocorrelation filter. For fixed \(A>0,\gamma>0\), set \(\ell=Aa/2\) and

$$
\psi_a(z)=
\frac{\mathbf1_{|z|<\ell}
I_0(\gamma\sqrt{\ell^2-z^2})}{I_0(\gamma\ell)},
\qquad
\phi_a=\frac{\psi_a*\widetilde\psi_a}
{(\psi_a*\widetilde\psi_a)(0)},
\qquad
\widetilde\psi_a(z)=\psi_a(-z).
\tag{26}
$$

Then \(\phi_a\ge0\), \(\phi_a(0)=1\), and \(\widehat\phi_a\ge0\). With the quadrature convention \(h\sum_J\), multiply this filter by the fixed factor \(h^{-1}=2\) to keep the prescribed scalar row unchanged at \(J=0\). This factor, the convolution normalization, and the total bump mass have logarithm \(o(a)\). The source can therefore acquire additional positive spinning rows without changing its mass rate.

The exact transform

$$
\widehat\psi_a(\xi)
=\frac{2\sinh(\ell\sqrt{\gamma^2-\xi^2})}
{\sqrt{\gamma^2-\xi^2}\,I_0(\gamma\ell)}
\tag{27}
$$

uses ordinary sine when \(|\xi|>\gamma\). Consequently the Fourier penalty, in the sense of a pointwise upper bound and a local averaged lower bound, is

$$
P_{A,\gamma}(\xi)
=A\left[\gamma-\sqrt{(\gamma^2-\xi^2)_+}\right].
\tag{28}
$$

Specifically, on each fixed frequency neighborhood, \(\widehat\phi_a\) is bounded above by a polynomial times \(e^{-aP_{A,\gamma}}\). Away from the turning frequency the same rate is a lower bound on an averaged interval of width \(O(a^{-1})\). In the oscillatory region, (27) reduces this assertion to a squared sine: take a frequency interval spanning a fixed positive fraction of one period. Its integral loses only a polynomial factor. At the turning point, a one-sided shrinking neighborhood gives the same exponential rate, by the continuous formula (27). Zeros of the Fourier transform therefore do not remove the overlap exponent.

For the first alias, the filter is evaluated at the translated frequency \(\lambda-\xi\). With \(t=\xi/\lambda\), the positive-overlap action becomes

$$
s+\lambda R_0\left[
(1-r)\sqrt{2t-t^2}+r\sqrt{1-t^2}
\right]
-P_{A,\gamma}(\lambda(1-t)).
\tag{29}
$$

The overlap remains nonnegative because the filter is an autocorrelation. The nonoverlap terms have upper rate \(s+r\lambda R_0-P_{A,\gamma}(\lambda)\): the penalty is nondecreasing in absolute frequency, and the additional Fourier decay makes the alias tails summable. The overlap maximum strictly exceeds that endpoint rate. Indeed, moving from \(t=0\) into the overlap gains a positive multiple of \(\sqrt t\) from the cosine propagator, loses only \(O(t^2)\) in the other square root, and does not increase the filter penalty. Thus the positive overlap still controls the signed sampling error.

At the common midpoint \(t=1/2\), every depth split has the same unfiltered action. For every \(\gamma>0\),

$$
P_{A,\gamma}(\lambda/2)\le A\lambda/2.
\tag{30}
$$

For \(\gamma\le\lambda/2\), this is \(A\gamma\le A\lambda/2\). For larger \(\gamma\), it follows from
\(\gamma-\sqrt{\gamma^2-v^2}\le v\). The local-average observation following (28) supplies the lower bound even when the midpoint happens to be a Fourier zero. Therefore the normalized filtered alias satisfies

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log|\text{filtered donor alias}|
\ge
s+\frac{\lambda}{2}\left(\sqrt3 R_0-A\right)
\ge
s+\frac{\lambda}{2}\left(\sqrt3 R_0-A_{\max}\right).
}
\tag{31}
$$

This bound is independent of the fixed depth \(r\) and filter parameter \(\gamma\). It also applies to positive mixtures within fixed compact depth ranges, since their overlap contributions retain the same sign. The limiting zero-width filter is already covered by the unfiltered result.

At the working parameters,

$$
\begin{aligned}
A_{\max}&=.0850454583026\ldots,\\
s=4\pi\sqrt{\kappa(1+\kappa)}
\quad\Longrightarrow\quad
\text{lower rate}&=7.677123564269\ldots,\\
\text{excess over }C_{\rm cap}&=.137301195654\ldots.
\end{aligned}
\tag{32}
$$

An additional fixed anchor loss increases this excess. Thus even the maximal geometrically allowed filter cannot bring the diagnosed donor error below the cap for that conservative source envelope, regardless of whether its donor cap can also be satisfied. Cancellation against source-side aliases remains a separate question. For canonical-size demand, the same universal lower bound is only \(7.324852274662\ldots<C_{\rm cap}\).

The autocorrelation hypothesis matters. It gives a nonnegative Fourier factor, which is what prevents overlap cancellation. A general signed filter, or a positive filter with sign-changing Fourier transform, is outside this result.

## Remaining scope

The alias in (13) is a genuine excess of the lattice-sampled entire-channel pairing over its continuum integral. Its positivity on the overlap explains why positive depth mixing does not help. The estimate alone does not show that the two components of the actual normalized window fail to cancel one another, or that an arbitrary signed response has the same error. It also does not convert approximate angular moments into an inverse-energy bound.

After angular smoothing, the low source itself must also be sampled. The filtered lower bound (31) controls only the donor-side term and cannot be promoted to failure of the complete source-minus-donor repair without retaining those source aliases. The [complete integer-window transform ledger](integer-window-transform.md) records that distinction. Its \(7.90212\ldots\) source rate is the current absolute majorant, not an established lower bound for the actual complete signed error.

An exact integer-row operator avoids this quadrature mechanism entirely. Writing \(p=C^2-CE+J^2/4\), \(q=n+3/2\), and \(\mathcal L_q=p\partial_p^2+q\partial_p\), the entire-channel kernel obeys \(\mathcal L_qG_q(pA)=A G_q(pA)\). Hence \(\cos[(J/2)\sqrt{\lambda^2-4\mathcal L_q}]\) implements the physical factor \(\cos(\xi J/2)\) exactly when \(A=(\lambda^2-\xi^2)/4\). Such operators produce signed radial responses; their compatibility with the second window component and with positivity near the prescribed gap must be handled separately. They are not excluded by the positive-sampling result above.
