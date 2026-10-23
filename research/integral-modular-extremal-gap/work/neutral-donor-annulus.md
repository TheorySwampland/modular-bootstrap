# A bulk annulus obstruction for the explicit neutral donor

The continuous donor in [scalable neutrality](neutral-source-variation.md) meets the affine moment conditions at an affordable variation rate, but its complete modular density has exponentially large negative mass inside the annulus. This is a bulk effect on a fixed proportional energy interval, separate from the thin spinning edge layers. Repairing it requires a correction of the same exponential variation order as the donor itself. An interior residual estimate alone does not control this cost.

The [entry](../ENTRY.md) was read in full. This note uses the exact donor with $N=\lfloor a\rfloor$, protected multiplicity one and support ratios $s=.16$, $z=.35$. The full scalar induced-field bound is derived in [neutral donor residual](neutral-donor-residual.md); all other estimates below follow from the explicit Chebyshev formula. The result does not exclude a redesigned neutral initializer or the proposed asymptotic gap.

## Exterior interpolation root

Write

$$
l=\frac25,\qquad h=\sqrt{\frac7{20}},\qquad
x(u)=\frac{2u-l-h}{h-l},\qquad
w=x(i),\quad w_a=x\bigl(i\sqrt{1-2/a}\bigr),
\quad L=2\lfloor a\rfloor.
\tag{1}
$$

Let $\zeta$ be the root of $\zeta+\zeta^{-1}=2w$ with $R:=|\zeta|>1$, and put $s_w=(\zeta-\zeta^{-1})/2$. The corresponding root at $w_a$ is denoted by $\zeta_a$. Both $w$ and $s_w$ have negative real part and positive imaginary part. Taylor expansion at this fixed nonreal point gives

$$
\log(\zeta_a/\zeta)=\frac d a+O(a^{-2}),
\qquad d=-\frac{2i}{(h-l)s_w},
\qquad \operatorname{Re}d<0.
\tag{2}
$$

Indeed, $d\log\zeta/dw=1/s_w$, and $w_a-w=-2i/((h-l)a)+O(a^{-2})$. The negative real part in (2) follows directly by writing $s_w=-b+ic$ with $b,c>0$.

The actual exponential scale of the scalar donor is

$$
v_0=2\log R=6.29922415\ldots.
\tag{3}
$$

No decimal is needed for the strict comparisons below: $\operatorname{Im}w>10$, so $R>2|w|-1>19$, whereas the previous reproducer estimate gives $R<25$. Hence $v_0>2\log19>5.88$.

## Negative mass of the direct source

Set $x=\cos\theta$ on a fixed closed subinterval strictly inside $(-1,1)$. The second-kind Christoffel–Darboux identity is

$$
\mathcal K_L(x,w)=
\frac{U_{L+1}(x)U_L(w)-U_L(x)U_{L+1}(w)}{2(x-w)},
\qquad
U_n(w)=\frac{\zeta^{n+1}-\zeta^{-n-1}}{\zeta-\zeta^{-1}}.
\tag{4}
$$

This follows by telescoping the recurrence $2xU_n(x)=U_{n+1}(x)+U_{n-1}(x)$. Define

$$
B_a=\frac{\zeta^{L+1}}{\zeta-\zeta^{-1}}
+\frac{\zeta_a^{L+1}}{\zeta_a-\zeta_a^{-1}}.
\tag{5}
$$

Equation (2) and $L/a\to2$ imply

$$
B_a=\frac{\zeta^{L+1}}{\zeta-\zeta^{-1}}
\bigl(1+e^{2d}+o(1)\bigr),
\qquad cR^L\le|B_a|\le CR^L.
\tag{6}
$$

The lower bound is uniform in large real charge, since $|1+e^{2d}|\ge1-e^{2\operatorname{Re}d}>0$. Thus the two scalar polar terms cannot cancel their leading interpolation amplitude along a sparse charge sequence.

Using (4) and $w_a-w=O(a^{-1})$, uniformly on the fixed real subinterval,

$$
\mathcal K_L(x,w)+\mathcal K_L(x,w_a)
=\frac{B_a}{2(x-w)\sin\theta}
\left[(x-\zeta)\sin((L+1)\theta)
+\sin\theta\cos((L+1)\theta)\right]
+O(R^L/a).
\tag{7}
$$

For every phase of $B_a$, the two real coefficients of the sine and cosine in the real part of (7) have a norm bounded below by a fixed positive multiple of $|B_a|$. To see this, the two complex coefficients before taking real parts have nonzero determinant proportional to

$$
\operatorname{Im}\!\left(
\frac{x-\zeta}{x-w}\,
\overline{\frac{\sin\theta}{x-w}}
\right)
=-\frac{\sin\theta\operatorname{Im}\zeta}{|x-w|^2}.
\tag{8}
$$

Its absolute value has a positive lower bound on the subinterval. Those coefficients and their first derivatives are uniformly bounded after division by $|B_a|$. Partitioning into complete oscillation periods of length $2\pi/(L+1)$ therefore bounds both positive and negative integrals of the real part in (7) below by $c|B_a|$. The variation of the coefficients within one period is $O(|B_a|/L)$, giving integrated error $O(|B_a|/L^2)$ per period. Summing those errors and the two incomplete endpoint periods leaves the fixed lower bound for large $L$.

Apply this to the fixed scalar window

$$
\mathcal B_a=\{(E,0):.161a\le E\le.17a\}.
\tag{9}
$$

Its $x$ interval is strictly inside the donor interval. The measure $d\eta=(2/\pi)\sin^2\theta\,d\theta$ has a density bounded above and below there. The protected-atom reproducer has root modulus below two, so its variation is at most a polynomial times $2^L$, exponentially smaller than (6). The scalar continuum of the donor is the negative real part of the two polar reproducers, minus that protected-atom reproducer. Consequently

$$
cR^L\le\int_{\mathcal B_a}(f_0)_-\,d\omega_0
\le\|\chi\|_{\rm TV}\le\operatorname{poly}(a)R^L,
\qquad
\lim_{a\to\infty}a^{-1}\log\|\chi\|_{\rm TV}=v_0.
\tag{10}
$$

For the last upper bound, the scalar reproducer estimate uses its actual roots $\zeta,\zeta_a$; (2) bounds their ratio to the power $L$. The null-spin donors have variation at most a polynomial times $27^{\lfloor a\rfloor}$, whose rate is less than $v_0$. The protected atom has unit mass. Thus (10) includes every seed row and is an actual variation rate, rather than only the earlier convenient upper bound $2\log25$.

## Complete modular density

The full scalar field estimate in the residual note gives, on $0\le E\le.17a$,

$$
\limsup_{a\to\infty}a^{-1}
\log\sup|H\sigma(E,0)|
\le4\pi\sqrt{.17}=5.18124734\ldots<v_0.
\tag{11}
$$

It retains every arithmetic denominator and all four vacuum terms. The compact-source part has rate below $4.234$; the complete vacuum supplies the larger rate in (11). The scalar reference volume of $\mathcal B_a$ is the fixed number $\log(.17/.161)$. Hence its field variation is exponentially smaller than the negative direct mass in (10). For the actual completed numerator $r=f+H\sigma$,

$$
\boxed{
\lim_{a\to\infty}\frac1a\log
\int_{\mathcal B_a}(r_0)_-\,d\omega_0
=v_0.
}
\tag{12}
$$

This is a negative-mass statement for the full modular signed completion, not merely for the uncompensated seed. It rules out positivity on a fixed subinterval of the scalar annulus for this exact donor family.

## Cost of correction

Let a further ordinary compact correction $q\,d\omega$, supported in $\Omega_{.36a}$, satisfy the homogeneous affine constraints so that its complete added density is $q+Hq$. Write $V_q=\|q\,d\omega\|_{\rm TV}$. If the new density is nonnegative on $\mathcal B_a$, then

$$
\int_{\mathcal B_a}(r_0)_-\,d\omega_0
\le\int_{\mathcal B_a}|q_0+Hq|\,d\omega_0
\le(1+C a)V_q.
\tag{13}
$$

The second inequality uses the exact physical bound $|Hq(E,0)|\le36\pi\sqrt{2(.36a)E}\,V_q$ and integrates over the fixed proportional window. Therefore any such annulus repair necessarily has

$$
\boxed{\liminf_{a\to\infty}a^{-1}\log V_q\ge v_0.}
\tag{14}
$$

This excludes a repair whose own variation is exponentially smaller than the donor. It does not imply that the final combined seed has variation at least the sum of the two costs: the correction can cancel the donor itself. In particular, (14) does not exclude a leading-order redesign with final variation below the exterior cap. The meaningful remaining task is simultaneous interior clearance and annulus positivity with that total budget, not a perturbative correction justified only by the donor's neutral moments.
