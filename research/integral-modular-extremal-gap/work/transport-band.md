# A band-independent limit on pole attenuation

Moving the target interval to the left of the mirror position does attenuate the turning-point pole of the weighted Legendre transport. The actual amplitude constraint limits that gain, however. At the present parameters, every fixed target interval inside the clearing band leaves an isolated turning-point pole more than $0.419$ above the required energy rate.

This is a statement about the explicit weighted Legendre family and its isolated pole contribution. A lower bound for the complete overlap additionally requires control of the other poles and analytic remainder. The [wider meromorphic analysis](wide-meromorphic.md) supplies that separate step for the previously selected interval; it is not asserted here for every interval.

The [entry](../ENTRY.md) was reread in full. The inputs are the actual weighted transport formula in [window transport](window-transport.md), the positive Bessel asymptotic and amplitude calculation in [the wider transport](window-saddle.md), and the exact simple-pole projection identity in [wide overlap](wide-window-overlap.md). The geometric inequality below is a new deduction.

## Actual amplitude at the left endpoint

Fix

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
\kappa<s<z<\beta,\qquad N=\lfloor\lambda a\rfloor,
\quad \lambda>0.
\tag{1}
$$

The endpoints and $\lambda$ are fixed as $a\to\infty$. Put

$$
\begin{aligned}
\Phi(x)&=4\pi\left[\sqrt x+\sqrt{\beta(\beta-x)}-\beta\right],\\
g(x)&=\operatorname{arcosh}\frac{s+z-2x}{z-s},\\
g_\kappa&=g(\kappa),\qquad
g_\beta=\operatorname{arcosh}\frac{2\beta-s-z}{z-s}.
\end{aligned}
\tag{2}
$$

Use the same actual compressed switching function $q_{\beta,J}$, full low MWK source, and prescribed unit scalar as in the cited transport. Only its target interval and polynomial degree change.

At the left target endpoint, the scalar Legendre kernel has a fixed positive sign:

$$
K_N(-1,\xi(ax))
=\frac12\sum_{n=0}^N(2n+1)
P_n\!\left(\frac{s+z-2x}{z-s}\right)>0,
\qquad 0\le x\le\kappa.
\tag{3}
$$

On every compact positive source subinterval, its logarithmic rate is $\lambda g(x)$. The denominator-one scalar source has rate $4\pi\sqrt x$, while the actual switching function has the positive leading rate

$$
f_\beta(x)=4\pi\left[\sqrt{\beta(\beta-x)}-\beta\right].
$$

It follows that the actual scalar numerator at the left endpoint has rate

$$
M_\lambda
=\max_{0\le x\le\kappa}
\{\Phi(x)+\lambda g(x)\}.
\tag{4}
$$

Here the signed smaller source terms do not cancel the leading contribution. The maximum in (4) is attained away from zero: $\Phi'(x)\to+\infty$ as $x\downarrow0$, whereas $g'$ stays bounded there for a fixed target. The positive leading asymptotic therefore holds in a neighborhood of a maximizing point. The MWK remainder replaces $4\pi\sqrt x$ by at most $2\pi\sqrt x$, so its maximum is strictly smaller. At zero the two entropy bounds coincide, but that endpoint is strictly below (4). The unit atom also has smaller rate. The replacement of $q_\beta$ by its raw window has the strictly smaller exterior-window exponential factor. These are the same scalar-origin and full-source estimates used in the cited overlap proof.

Dividing by the actual target switching function and its allowed density envelope $H_a$ therefore gives

$$
\lim_{a\to\infty}\frac1a
\log\frac{|w_0(sa)|}{H_{a,0}(sa)}
=M_\lambda-\Phi(s).
\tag{5}
$$

The endpoint is understood as the continuous limit from the open target interval. Equivalently, points a physical distance $o(1)$ inside that interval have the same exponential rate.

Consequently, if this actual transport lies in the prescribed amplitude box up to any subexponential factor, then necessarily

$$
M_\lambda\le\Phi(s),
\qquad
\boxed{\lambda g_\kappa\le\Phi(s)-\Phi(\kappa).}
\tag{6}
$$

Thus (6) is not inferred merely by insisting that a sufficient absolute-value envelope pass. It is forced by the transport itself at its left endpoint. If $\Phi(s)\le\Phi(\kappa)$, no positive fixed degree rate can pass this condition.

## The source phase is then increasing

The function $\Phi$ is strictly concave on $(0,\beta)$, and

$$
A:=\Phi'(\kappa)
=2\pi\left[\frac1{\sqrt\kappa}
-\frac{\sqrt\beta}{\sqrt{\beta-\kappa}}\right]>0.
\tag{7}
$$

Concavity and (6) imply

$$
\lambda\le\frac{A(s-\kappa)}{g_\kappa}.
\tag{8}
$$

Also,

$$
g_\kappa
=2\operatorname{artanh}
\sqrt{\frac{s-\kappa}{z-\kappa}}
\ge2\sqrt{\frac{s-\kappa}{z-\kappa}}.
\tag{9}
$$

For $0<x\le\kappa$, $\Phi'(x)\ge A$ and
$(s-x)(z-x)\ge(s-\kappa)(z-\kappa)$. Hence

$$
\begin{aligned}
\frac{d}{dx}[\Phi(x)+\lambda g(x)]
&=\Phi'(x)-\frac{\lambda}{\sqrt{(s-x)(z-x)}}\\
&\ge A-\frac{\lambda}
{\sqrt{(s-\kappa)(z-\kappa)}}\ge\frac A2>0.
\end{aligned}
\tag{10}
$$

Every amplitude-feasible fixed degree therefore has its source maximum at $\kappa$. This also supplies the endpoint dominance needed to integrate a simple-pole remainder against the full source.

## A geometric upper bound on the gain

A turning-point pole at scaled energy $\beta+O(a^{-2})$ has Legendre parameter $g_\beta+O(a^{-2})$. Its source extrapolation factor has rate

$$
\lambda(g_\kappa-g_\beta).
\tag{11}
$$

When $s+z\ge\kappa+\beta$, one has $g_\beta\le g_\kappa$, so (11) gives no attenuation. It remains to consider the left-shifted bands
$s+z<\kappa+\beta$.

The two parameters can also be written as

$$
g_\kappa
=2\operatorname{arsinh}\sqrt{\frac{s-\kappa}{z-s}},
\qquad
g_\beta
=2\operatorname{arsinh}\sqrt{\frac{\beta-z}{z-s}}.
\tag{12}
$$

Since $\operatorname{arsinh}(u)/u$ decreases for $u>0$,

$$
\frac{g_\beta}{g_\kappa}
\le\sqrt{\frac{\beta-z}{s-\kappa}}.
\tag{13}
$$

Combining (6), concavity, and (13) gives

$$
\begin{aligned}
\lambda(g_\beta-g_\kappa)
&\le A(s-\kappa)
\left(\sqrt{\frac{\beta-z}{s-\kappa}}-1\right)\\
&=A\left[\sqrt{(s-\kappa)(\beta-z)}-(s-\kappa)\right]\\
&\le A\max_{0\le x\le\beta-\kappa}
\left[\sqrt{x(\beta-\kappa-x)}-x\right].
\end{aligned}
\tag{14}
$$

The last elementary maximum is $(\beta-\kappa)(\sqrt2-1)/2$. Thus

$$
\boxed{
\lambda(g_\beta-g_\kappa)_+
\le
\Phi'(\kappa)(\beta-\kappa)\frac{\sqrt2-1}{2}.
}
\tag{15}
$$

This estimate is independent of the target endpoints. It allows the largest degree consistent with the actual left-endpoint amplitude constraint.

## Comparison with the energy cap

The normalized isolated-pole rate is

$$
R_{\rm pole}
=4\pi\left[\sqrt\kappa+
\sqrt{\beta(\beta-\kappa)}\right]
+\lambda(g_\kappa-g_\beta).
\tag{16}
$$

For the genuine first parameter derivative of the window, the moving turning-point zero has a residue bounded away from zero, so it contributes no additional exponential rate. The full-source pole integration has one parity sign and uses (10). These statements concern the principal part, before adding the remaining meromorphic terms.

The required root-energy cap is $R_*=4\pi\sqrt\beta$. Conservative rational bounds suffice:

$$
\begin{aligned}
A&<
2\frac{22}{7}\left(\frac{13}{5}-\frac{13}{10}\right)
=\frac{286}{35},\\
(\beta-\kappa)\frac{\sqrt2-1}{2}
&<\frac{21}{100}\frac{21}{100},\\
4\pi\left[
\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}-\sqrt\beta
\right]&>\frac{39}{50}.
\end{aligned}
\tag{17}
$$

The last inequality follows from $\pi>3141/1000$,
$\sqrt{3/20}>38729/100000$, and
$\sqrt{189/2500}>5499/20000$.
Their squared rational comparisons are strict.

Equations (15)--(17) give

$$
\boxed{
R_{\rm pole}-R_*
>
\frac{39}{50}
-\frac{286}{35}\left(\frac{21}{100}\right)^2
=0.41964>0.419.
}
\tag{18}
$$

The actual maximum attenuation is smaller than this coarse bound. A bounded exploratory endpoint grid gave a gain about $0.168755$, against the needed $0.782293$; that diagnostic is not used in (18).

The implication for continuation is specific. Merely moving the target interval while retaining this weighted Legendre ansatz cannot put its isolated turning-point obstruction below the cap. A full exclusion on another interval would still need a noncancellation theorem for its complete meromorphic remainder. A constructive successor could instead change the approximation space, for example by matching the actual rational pole features together with the polynomial family; its amplitude and complete inverse energy would require new estimates.
