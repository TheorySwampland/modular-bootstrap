# Exponential ceiling for soft-window duals with separated cutoffs

Nonnegative signed combinations of the actual cold windows cannot improve the known zero-floor dual rate $R_{\rm pos}$ when their cutoffs remain separated by more than the square-root charge scale. This includes every fixed finite family and a growing family of polynomial size. Coefficients may have either sign and arbitrary charge dependence.

The statement uses the intrinsic full-operator energy of the test. A scalar turning jump supplies a lower bound for that energy, so cancellations among the removed tails cannot invalidate the normalization. Positivity at the allowed canonical saddles then makes every negative coefficient beyond the saddle transition subordinate to positive source pairing. The resulting ceiling is sharp within the stated family and remains strictly below the entry target $2\pi$.

Continuous cutoff distributions, closer cutoff clusters, and arbitrary modifications that flatten the turning discontinuities are outside the theorem. The result neither constructs a positive retained profile nor bounds the complete zero-floor obstacle from above.

The [entry](../ENTRY.md) was reread in full. Use the full physical restricted operator and homogeneous forcing from [homogeneous canonical reduction](homogeneous-canonical-obstacle-reduction.md), the complete window identity from [positive-cone coercivity](positive-cone-coercivity.md), the exact cold-window ratio from [canonical-floor obstruction](canonical-floor-entry-obstruction.md), and the local positive-form observation argument from [canonical comparison](canonical-comparison-obstacle-envelope.md). No arithmetic term is removed and no atom is assigned a Hilbert norm. These new deductions await independent review.

## Window family and intrinsic dual value

Fix $D=\kappa a$, $B=da$, $C=\beta a$, with $\kappa=.15$, $d=.25$, $\beta=.36$. Let $A=\Omega_B\setminus\Omega_D$, let $T_A$ be the actual strictly positive restricted threshold-free operator, and let $f$ be the homogeneous canonical initializer's continuum on $A$. Its energy differs from the actual entry problem only at the smaller restoration rate proved in homogeneous canonical reduction.

For the admitted order-$32$ unit-origin window define the same hard cold truncation used in the window moment identities:

$$
K_{a,b}(E)=
\begin{cases}
-e^{4\pi ba}U_{ba}(E),&E<ba,\\
0,&E\ge ba.
\end{cases}
\tag{SWD-1}
$$

Choose a fixed compact interval $[b_-,b_+]\subset(\kappa,d)$ and a fixed $0<\epsilon<1/2$. The number and positions of the cutoffs may depend on charge, subject to

$$
b_i\in[b_-,b_+],
\qquad |b_i-b_j|\ge a^{-1/2+\epsilon}\quad(i\ne j).
\qquad
w_a=\sum_{i=1}^{N_a}c_i(a)K_{a,b_i}|_A\ge0.
\tag{SWD-2}
$$

The separation implies $N_a=O(a^{1/2-\epsilon})$. It is separation in the scaled cutoff: the physical turning energies differ by at least $a^{1/2+\epsilon}$. Every fixed finite set of distinct cutoffs satisfies this condition for all sufficiently large charges. Set

$$
M_a=\max_i|c_i(a)|,
\qquad
\mathcal N_a(w_a)=\sqrt{\langle w_a,T_Aw_a\rangle},
\qquad
\mathcal D_a(w_a)=
\frac{(-\langle f,w_a\rangle)_+}{\mathcal N_a(w_a)}.
\tag{SWD-3}
$$

The quotient is zero for the zero test. The full obstacle root energy is the supremum of this quotient over all nonnegative tests, by optimizing the quadratic obstacle objective along rays. The result here concerns only the family (SWD-2):

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\mathcal D_a(w_a)
\le R_{\rm pos}:=\frac{4\pi\sqrt\kappa}{1-\kappa}<2\pi.}
\tag{SWD-4}
$$

## A turning jump controls the full test energy

Let $\eta_w$ be the exact compact threshold-free lift of $w_a$. Its complete response is $T_Aw_a$ on $A$, and $Q(\eta_w)=\mathcal N_a(w_a)^2$. On the scalar annulus it has the form

$$
(P\eta_w)_0(E)
=w_a(E,0)+H_a(E),
\qquad
H_a=R\eta_w-\alpha_w\zeta_C,
\tag{SWD-5}
$$

where $H_a$ is analytic across every interior turning point. This retains the direct threshold-price term.

At $L_i=b_i a$, only the $i$th cold truncation jumps. Its one-sided jump has magnitude
$|c_i|\,[-e^{4\pi L_i}U_{L_i}(L_i)]$.
The exact fixed-order Bessel formula gives a strictly positive diagonal factor with polynomial size. More explicitly, with $m=33$,

$$
-e^{4\pi L}U_L(L)
=\frac{e^{4\pi L}(2\pi L)^m}
{m!\,[I_{m-1}(4\pi L)-I_m(4\pi L)]}
\asymp L^{m+3/2}.
\tag{SWD-6}
$$

The complete response has precisely this jump because the term $H_a$ is continuous. The separated cutoffs leave unit scalar observation intervals on both sides of each $L_i$, inside $A$, with no other turning point.

The positive-form observation bound controls the ordinary $L^2$ norm of the complete response on both unit intervals by $P(a)\mathcal N_a(w_a)$. Here and below $P$ denotes a fixed polynomial whose coefficients and degree may increase. For the rough analytic bound, finite-band inversion and the window formulas give
$\|\eta_w\|_2+|\alpha_w|\le e^{O(a)}M_a$.
The polynomial number of summands is absorbed into this bound. Each of the two analytic branches of (SWD-5) on a disk of radius $\sqrt a$ about $L_i$ therefore has magnitude at most $e^{O(a)}M_a$. The scalar square-root branch avoids the origin.

Approximate each branch on its unit interval by a Taylor polynomial of degree $O(a/\log a)$, choosing the fixed degree coefficient so that the approximation error is at most $e^{-a}M_a$. The endpoint polynomial $L^2$ inequality then bounds both one-sided values by
$P(a)\mathcal N_a(w_a)+P(a)e^{-a}M_a$.
Apply this to an index with $|c_i|=M_a$ and use the jump (SWD-6). Absorbing the exponentially small error proves

$$
\boxed{
P(a)^{-1}M_a\le\mathcal N_a(w_a)
\le e^{o(a)}M_a.}
\tag{SWD-7}
$$

The upper bound follows from the rescaled removed-tail identity for each window and the polynomial number of terms. The lower bound is the new part: it is a statement about the actual positive quadratic form, not an assumed coefficient norm or a bound for an isolated kernel term. It also shows that a nonzero coefficient vector cannot give a zero test.

This argument uses the stated cold truncations. It does not supply an energy lower bound for a continuous superposition with no turning jumps or for arbitrary changes that flatten the turning layer to all orders.

## Uniform source action and the allowed saddle

Put

$$
m_a(b)=\langle f,K_{a,b}\rangle_A,
\qquad
R_b=4\pi\sqrt{b(1+b)},
\qquad
x_b=\frac b{1+b},
\qquad
\varphi_b(x)=4\pi\sqrt x+4\pi\sqrt{b(b-x)}.
\tag{SWD-8}
$$

Uniformly for $b\in[b_-,b_+]$, the actual full-window identity gives
$P(a)^{-1}e^{R_ba}\le m_a(b)\le P(a)e^{R_ba}$
for all sufficiently large charges. Indeed, the canonical full pairing has its positive scalar saddle at $x_b$ and has polynomial two-sided bounds. The inner-clearing source-tail error has rate at most $R_\kappa$, uniformly strictly below $R_b$ on this compact cutoff interval. The homogeneous threshold is exactly zero. Thus every $m_a(b)$ is eventually positive; the full operator remains present in its definition.

Fix any small constant $\delta>0$. Consider a negative coefficient $c_i<0$ whose cutoff obeys
$b_i\ge b_*+\delta$, where $b_*=\kappa/(1-\kappa)$. Its scalar saddle $E=x_{b_i}a$ lies in $A$. Nonnegativity of $w_a$ at that point gives

$$
\sum_{j:c_j>0}c_jK_{a,b_j}(x_{b_i}a)
\ge |c_i|K_{a,b_i}(x_{b_i}a).
\tag{SWD-9}
$$

If this point is another window's turning point, use the right representative from (SWD-1); nonnegativity of the right limit follows from the almost-everywhere inequality. Terms with $b_j\le x_{b_i}$ vanish.

The phase $\varphi_{b_j}$ is strictly concave, with unique maximum $R_{b_j}$ at $x_{b_j}$. Its second derivative is
$-\pi x^{-3/2}-\pi\sqrt{b_j}(b_j-x)^{-3/2}$.
The compact cutoff interval therefore gives a fixed $c>0$ such that, whenever the $j$th term in (SWD-9) is nonzero,

$$
R_{b_j}-\varphi_{b_j}(x_{b_i})
\ge c(b_j-b_i)^2
\ge c a^{-1+2\epsilon}.
\tag{SWD-10}
$$

The first inequality follows from strong concavity and the derivative
$x_b'=(1+b)^{-2}$ bounded away from zero. It holds up to the larger window's turning point. The Bessel power series supplies a polynomial upper bound times $e^{4\pi a\sqrt{b_j(b_j-x_{b_i})}}$ there, so the comparison does not lose an uncontrolled turning factor.

At least one positive term in (SWD-9) is at least $1/N_a$ of its right side. Combine the uniform window bounds with (SWD-10). They imply
$|c_i|m_a(b_i)\le P(a)e^{-c a^{2\epsilon}}c_jm_a(b_j)$
for such a positive index $j$, after adjusting the fixed $c$. Summing over all negative coefficients beyond the transition gives

$$
\boxed{
\sum_{i:c_i<0,\ b_i\ge b_*+\delta}|c_i|m_a(b_i)
\le P(a)e^{-c a^{2\epsilon}}
\sum_{j:c_j>0}c_jm_a(b_j).}
\tag{SWD-11}
$$

This estimate is uniform in the sizes and signs of the coefficients. The fixed saddle gap, together with the cutoff separation, overcomes the polynomial number of terms. Negative coefficients in this region cannot create a large negative total source pairing while the test stays nonnegative on the annulus.

## The ceiling and its sharpness

For all large charges the factor in (SWD-11) is below one. The only remaining possible negative source pairing is bounded by the negative coefficients with $b_i<b_*+\delta$. Since $R_b$ is increasing, this gives

$$
(-\langle f,w_a\rangle)_+
\le P(a)M_a e^{R_{b_*+\delta}a}.
\tag{SWD-12}
$$

Divide by the intrinsic energy lower bound in (SWD-7), take the charge limsup, and then let the fixed $\delta\downarrow0$. Since $R_{b_*}=R_{\rm pos}$, this proves (SWD-4).

The ceiling cannot be decreased uniformly over this family. Choose two fixed cutoffs
$\kappa<b_1<b_2<b_*$ and set
$w_a=[K_{a,b_1}(D)/K_{a,b_2}(D)]K_{a,b_2}-K_{a,b_1}$ on $A$.
The exact cold-window ratio makes $w_a\ge0$. The function $R_b-h_b(\kappa)$ is strictly decreasing before $b_*$, so its actual source pairing is negative with rate $R_{b_1}$. Its largest coefficient is one, and (SWD-7) makes its energy norm subexponential in both directions. Therefore

$$
\lim_{a\to\infty}\frac1a\log\mathcal D_a(w_a)=R_{b_1}.
\tag{SWD-13}
$$

Taking fixed pairs increasingly close to $b_*$ makes these rates approach $R_{\rm pos}$. This is a supremum statement over permitted families; it does not require a charge-dependent coincidence of cutoffs.

The result shows that finitely many separated soft modes, even with signed and charge-dependent coefficients, do not yield a zero-floor obstruction to the entry target. A continuous or more tightly clustered cutoff family would need separate control of its true energy and simultaneous physical positivity. Constructing the corresponding positive retained profile, or controlling that remaining family, is still necessary to settle the entry estimate.
