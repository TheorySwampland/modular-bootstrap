# Positive subband quadrature with a cold transform weight

A positive Gaussian rule for the canonical measure multiplied by a positive cold Bessel transform gives a different concrete positive head. Dividing its weights by that transform preserves positivity and matches generalized moments. On the strict subband below, every node lies above the proposed gap and the raw source variation has a strict exterior margin. The actual complete nonraw inverse estimate remains open; no affordable initializer is asserted.

The [entry](../ENTRY.md) was reread in full. The construction uses the exact canonical row formula and the positive Rayleigh comparison in [shaped positive quadrature](shaped-positive-quadrature-gap.md), the full source realization in [positive quadrature source](positive-quadrature-source.md), and the actual analytic column bounds in [shaped inversion](shaped-inverse.md). It changes both the source support and the functions whose moments are matched. It does not alter the previously excluded all-band Gaussian degree. This new construction awaits independent review.

## Exact positive head

Fix

$$
\kappa=\frac3{20},\quad \beta=\frac9{25},\quad
b=\frac{27}{100},\quad b'=\frac7{10},\quad
D=\kappa a,\quad C=\beta a,\quad B'=b'a,\quad
n=\lfloor a/20\rfloor.
\tag{CTS-1}
$$

Only the old rows that meet the cleared band are changed. Their source set is

$$
S_a=\Omega_{ba}\cap\{|J|\le2D\}.
\tag{CTS-2}
$$

In the shaped coordinate $v$, these rows have upper endpoint $L_b=\sqrt b$ and
$E/a=x_j(v)=v^2+j^2/(4v^2)$, where $j=J/a$.
Their largest energy obeys

$$
x_j(v)\le b+\frac{\kappa^2}{b}
=\frac{53}{150}<\beta<b'.
\tag{CTS-3}
$$

Take the positive Hankel-transform term of the order-$32$ window,

$$
H_a(E)=Hf_{32,B'}(E)
=\left(\frac{B'}{B'-E}\right)^{33/2}
I_{33}\!\left(4\pi\sqrt{B'(B'-E)}\right)>0
\quad(E<B').
\tag{CTS-4}
$$

On each nonempty row of $S_a$, form the $n$-point Gaussian rule for the actual positive measure $H_a(E)\,d\mu^{(1)}_{a,J}(E)$. If its nodes and weights are $(E_{J,r},\omega_{J,r})$, define

$$
Q_a=\sum_{J,r}\frac{\omega_{J,r}}{H_a(E_{J,r})}\delta_{(E_{J,r},J)},
\qquad
\sigma_a=Q_a-\mu_a^{(1)}|_{S_a}.
\tag{CTS-5}
$$

All weights are positive. The exact generalized moments are

$$
\int H_a(E)\,p(v)\,d\sigma_{a,J}(E)=0,
\qquad \deg p\le2n-1.
\tag{CTS-6}
$$

These are not asserted to be ordinary row-mass moments or exact moments of the full odd window $Hf-f$.

## Uniform gap and raw margin

Let $w_{a,J}(v)$ be the exact canonical weight. The established canonical estimate is $\partial_v\log w_{a,J}\ge2A_a$, where $A_a=\pi a(1+\sqrt{1-2/a})$. Differentiating the entire Bessel quotient gives

$$
\partial_E\log H_a(E)
=-\frac{2\pi\sqrt{B'}}{\sqrt{B'-E}}
\frac{I_{34}(4\pi\sqrt{B'(B'-E)})}
{I_{33}(4\pi\sqrt{B'(B'-E)})}.
\tag{CTS-7}
$$

The positive Bessel ratio is less than one. Since $0\le\partial_v x_j(v)\le2v$ on a physical row, (CTS-3) implies

$$
\partial_v\log\bigl(w_{a,J}(v)H_a(a x_j(v))\bigr)
\ge2A_a-4\pi a R,
\qquad
R^2=\frac{b'b}{b'-b-\kappa^2/b}
=\frac{567}{1040}<\left(\frac{37}{50}\right)^2.
\tag{CTS-8}
$$

For all sufficiently large $a$, $2A_a\ge(.99)4\pi a$, so the last lower bound is at least $\pi a$. The Rayleigh comparison with a shifted Laguerre measure therefore puts every Gaussian node at

$$
v_{J,r}\ge L_b-\frac{4n}{\pi a}
\ge\sqrt b-\frac1{5\pi}>\sqrt\kappa.
\tag{CTS-9}
$$

This is uniform in all the changed integer-spin rows. The inequality has a fixed margin; it uses no limiting numerical zero calculation.

The source also has a strict raw variation margin, even though ordinary masses are not matched. The leading real action of the tilted weight is

$$
S_j(v)=4\pi v+h_{b'}(x_j(v)),\qquad
h_{b'}(x)=4\pi\sqrt{b'(b'-x)}.
\tag{CTS-10}
$$

Its derivative is bounded below by $4\pi(1-R)>0$. The fixed-order Bessel estimate is uniform because (CTS-3) stays a fixed distance below $b'$. Thus the tilted row mass has upper rate $4\pi L_b+h_{b'}(x_j(L_b))$. Since $H_a$ decreases with $E$, division of the total Gaussian weight by its minimum value $H_a(a x_j(L_b))$ yields $Q_a$ row mass at most $e^{4\pi L_ba+o(a)}$. Summing the polynomial number of rows gives

$$
\limsup_{a\to\infty}a^{-1}\log\|\sigma_a\|_{\rm TV}
\le4\pi\sqrt b<4\pi\sqrt\beta=T.
\tag{CTS-11}
$$

The accepted physical full-kernel estimate consequently controls the raw exterior term relative to the canonical envelope with a strict exponential margin. Continued arithmetic constants and the scalar raw rank term are retained in this variation estimate; their exact cancellation is unnecessary here.

The prescribed positive band measure is

$$
\lambda_a=Q_a+\mu_a^{(1)}|_{\Omega_C\setminus S_a}
+\delta_{(D,0)}.
\tag{CTS-12}
$$

Because $\Omega_D\subset S_a$ and (CTS-9) is strict, it has the exact protected first shifted energy $D$. The canonical outer annulus is retained, while the changed inner head is noncanonical. Remove the full-band MWK remainder and use the exact inverse and threshold anchor as in the source reduction to realize this band target as an ordinary completed source. That exact realization alone says nothing about exterior positivity or its nonraw cost.

## The remaining actual inverse problem

For any actual inverse test function $F_J(E)=(Rf)_J(E)/\sqrt{Q_C(f)}$, or the actual normalized threshold function $F_J(E)=\zeta_J(E)/\sqrt{I_C}$, the generalized quadrature error has the exact identity

$$
\int F_J(E)\,d\sigma_{a,J}(E)
=\widetilde Q_{a,J}\!\left(\frac{F_J}{H_a}\right)
-\int\frac{F_J(E)}{H_a(E)}\,
H_a(E)\,d\mu^{(1)}_{a,J}(E).
\tag{CTS-13}
$$

Here $\widetilde Q$ is the ordinary positive Gaussian rule for the tilted measure. This formula retains the complete actual inverse and threshold; it does not replace either by the positive transform in (CTS-4).

For a contour avoiding $v=0$ and zeros of $H_a(a x_j(v))$, its exact Gaussian resolvent error gives a Cauchy representation of (CTS-13). If $\widetilde W_j$ denotes the resolvent exponent determined by the tilted equilibrium field $-S_j/\alpha$ at $\alpha=n/a$, the corresponding source-sensitive contour action is

$$
\operatorname{Re}\!\left[
\widetilde W_j(v)-h_{b'}(x_j(v))\right]
+q\sqrt\beta\operatorname{Re}
\sqrt{\beta+\frac{j^2}{4\beta}-x_j(v)},
\qquad q>4\pi.
\tag{CTS-14}
$$

The exact resolvent formula, rather than an unproved exponential asymptotic, is available at every charge. Equation (CTS-14) identifies the analytic estimate needed from it. The choice $B'>C$ leaves room beyond the old turning point for the quotient in (CTS-13); choosing the old cold transform itself would put its zeros immediately beyond that turning point. This analytic room does not prove that (CTS-14) admits a contour below $T$.

No such strict complete nonraw bound is established here. Ordinary source variation is already below the reserve and the positive head is explicit, but these do not control the inverse amplification. The construction supplies a precise positive generalized-moment candidate for further analysis, rather than an asserted improvement in the initialization bound.
