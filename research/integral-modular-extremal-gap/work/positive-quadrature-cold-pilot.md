# Actual cold-window error of scalar Gaussian quadrature

A high-precision diagnostic at three charges supports a large, oscillating scalar quadrature error for the actual order-$32$ odd window. The compact Bessel term is retained separately and then subtracted. It does not cancel the measured error. This is numerical evidence about one specified Gaussian family, not an asymptotic theorem, an interval certificate, or an obstruction for the full all-spin source.

The [entry](../ENTRY.md) was read in full. The positive quadrature target and its exact canonical weight are from [shaped positive quadrature](shaped-positive-quadrature-gap.md). The distinction between the actual window and its positive Hankel term is essential in [the source reduction](positive-quadrature-source.md). The [producer](positive-quadrature-cold-pilot.py) and [numerical record](positive-quadrature-cold-pilot.json) retain the construction, precision, nodes and weights. No previous numerical certificate was rerun.

## Exact diagnostic

Set $\beta=9/25$, $L=3/5$, $C=\beta a$, $n=33a/50$, and use charges for which $n$ is integral. In the scalar shaped coordinate $v=\sqrt{E/a}$, retain the complete-null leading canonical measure

$$
d\mu_a(v)=\frac{16}{v}\sinh^2(A_av)\sinh^2(B_av)\,dv,
\quad 0<v<L,
\quad
A_a=\pi a(1+\sqrt{1-2/a}),\quad
B_a=\pi a(1-\sqrt{1-2/a}).
\tag{QCP-1}
$$

Let $Q_{n,a}$ denote its $n$-node Gaussian rule. The coefficient $n/a=.66$ is strictly below the proved shaped-gap allowance $.6682219893\ldots$. In the numerical construction all nodes lie above $\sqrt{.15}$.

For $m=32$, $s=1-v^2/\beta$, $z=4\pi C\sqrt s$, and $d_m=I_m(4\pi C)-I_{m+1}(4\pi C)$, define

$$
F_a(v)=\frac{Hf(av^2)-f(av^2)}{d_m},
\quad
Hf(av^2)=s^{-(m+1)/2}I_{m+1}(z),
\quad
f(av^2)=s^{m/2}I_m(z).
\tag{QCP-2}
$$

The entire quotient is used at $s=0$. The actual unit-origin odd window is $U=-F_a$, so $U(0)=1$. Record the signed errors separately:

$$
\begin{aligned}
e_H(a)&=\int Hf/d_m\,d\mu_a-Q_{n,a}(Hf/d_m),\\
e_f(a)&=\int f/d_m\,d\mu_a-Q_{n,a}(f/d_m),\\
e(a)&=e_H(a)-e_f(a),\qquad
\mathcal R(a)=4\pi\beta+\frac1a\log|e(a)|.
\end{aligned}
\tag{QCP-3}
$$

For the scalar discrepancy $\sigma=Q_{n,a}-\mu_a$, the exact pairing is $\int U\,d\sigma=e(a)$. The diagnostic does not replace it by $e_H(a)$. The additive $4\pi\beta$ in $\mathcal R$ compensates the exponential scale of the standard window tail. Its omitted polynomial factors mean that $\mathcal R(a)$ is not a certified finite-charge inverse-energy lower bound.

## Stable positive quadrature construction

The producer divides the weight by $e^{4\pi aL}$ and evaluates it as the positive expression

$$
e^{4\pi a(v-L)}
\frac{(1-e^{-2A_av})^2(1-e^{-2B_av})^2}{v}.
\tag{QCP-4}
$$

It applies a high-precision positive tanh--sinh integration rule, normalizes the resulting masses to a probability measure, and uses the Stieltjes three-term recurrence on those positive data. Double-precision eigenvalues of the resulting Jacobi matrix serve only as initial guesses. Newton iteration with the high-precision recurrence refines every root; Christoffel sums give positive Gaussian weights. This avoids an ill-conditioned monomial moment matrix.

Both integrals in (QCP-3) and both Gaussian sums are accumulated at the same high precision before their signed differences are formed. The canonical total mass is restored logarithmically. The method approximates the continuous measure by positive quadrature data; high working precision alone is not a proof of its discretization error.

## Observed error

| $a$ | $n$ | Smallest scalar node | Sign of $e(a)$ | $e_f/e_H$ | $\mathcal R(a)$ |
|---:|---:|---:|:---:|---:|---:|
| $50$ | $33$ | $.415668381593$ | $+$ | $.007710965079$ | $8.105323879927$ |
| $100$ | $66$ | $.406755403136$ | $-$ | $-.167709193153$ | $8.085664156804$ |
| $150$ | $99$ | $.402989444740$ | $-$ | $-.011589497964$ | $8.110670033790$ |

The corresponding Hankel-only rates are $8.105478696893$, $8.084113718055$ and $8.110593214762$. Thus retaining the compact term changes both magnitude and the relation between the two signed errors; it does not remove the observed large error. The sign change also demonstrates why a positive-series Peano argument for $Hf$ alone would misdescribe the actual error.

At $a=50$, increasing the tanh--sinh resolution from $96$ to $128$ and precision from $150$ to $180$ decimal digits changes the actual rate by about $1.40\times10^{-90}$. At $a=150$, increasing the resolution from $160$ to $224$ and precision from $210$ to $240$ digits changes it by about $1.42\times10^{-57}$. The Gaussian probability-mass residuals in the three primary runs are below $10^{-148}$, $10^{-178}$ and $10^{-207}$, respectively. These are numerical stability checks, not enclosures of the continuous Gaussian rule or a proof of a charge limit.

The measured rates exceed the proposed exterior budget $4\pi\sqrt\beta=7.5398223686\ldots$. A rigorous asymptotic conclusion still requires an actual Gaussian-error theorem retaining both terms of (QCP-2). Moreover, the source problem sums every spin row, so its radial-window pairing may involve signed cancellation between rows. No scalar-only numerical error is promoted here to a full-kernel obstruction. The repaired threshold is also retained in the complete seminorm of the source reduction; the raw quadrature's vanishing ordinary mass does not set that inverse threshold residual to zero.

One reproduction command is

```sh
uv run --with numpy --with scipy --with mpmath python research/integral-modular-extremal-gap/work/positive-quadrature-cold-pilot.py --charge 50 --resolution 96 --dps 150 --output /tmp/cold-gauss-a50.json
```

The numerical record includes all node locations and probability weights, the canonical mass, both signed component errors, and the producer hash. No gap bound or admissible spectrum is obtained by this diagnostic.
