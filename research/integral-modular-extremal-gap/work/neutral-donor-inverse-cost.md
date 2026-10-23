# A source-specific inverse obstruction for the neutral donor

## Result

Consider exactly the linear-degree Chebyshev donor in [neutral donor residual](neutral-donor-residual.md), with

$$
\kappa=\frac3{20},\quad\beta=\frac9{25},\quad
D=\kappa a,\quad C=\beta a,\quad
I=\Omega_D,\quad r=H(v_a+\chi)|_I.
\tag{NDI-1}
$$

Let $q_a$ be an ordinary compact correction supported in $\Omega_C$, satisfying the homogeneous neutral constraints and clearing this actual residual:

$$
(q_a+Hq_a)|_I=-r.
\tag{NDI-2}
$$

Then its physical total variation necessarily obeys

$$
\boxed{
\liminf_{a\to\infty}\frac1a\log\|q_a\|_{\rm TV}
\ge R_0:=4\pi\sqrt{\kappa(1+\kappa)}.
}
\tag{NDI-3}
$$

Here $R_0=5.2192057\ldots$, whereas the proved residual norm rate is $T=4\pi\sqrt\kappa=4.8669344\ldots$. Thus a source-specific neutral inverse cannot have merely polynomial amplification on this family: in the weighted correction space,

$$
\liminf_{a\to\infty}\frac1a
\log\frac{\|q_a\|_{H_C}}{\|r\|_{H_D}}
\ge R_0-T>0.
\tag{NDI-4}
$$

The bound is an actual obstruction for this source, rather than a generic inverse estimate. It does **not** reach the exterior cap $4\pi\sqrt\beta=7.539822\ldots$. The separate [bulk annulus obstruction](neutral-donor-annulus.md) gives the stronger variation lower rate $6.299224\ldots$ when the correction must also repair the donor's negative annulus mass. Both lower bounds remain below the cap. No matching upper estimate or cap violation is claimed.

## Window identity

Use the unit-origin radial Bessel window $U_D$ of [threshold source reduction](threshold-source-reduction.md), with order $32$. Its full-kernel identity and asymptotic normalization are retained; see also [threshold Schur representer](threshold-schur-representer.md). The pairing is with the complete physical integer-spin measure $d\omega$, or equivalently with the parity measure used in the neutral inverse notes.

For $0\le E\le D$, its uniform absolute envelope is

$$
|U_D(E)|\le\operatorname{poly}(a)
\exp\!\left[a\,u(E/a)\right],\qquad
u(x)=4\pi\sqrt{\kappa(\kappa-x)}-4\pi\kappa.
\tag{NDI-5}
$$

For $E\ge D$, its accepted tail estimate is a polynomial times $e^{-4\pi D}$, with sufficiently high algebraic decay in $E/D$. The full window annihilates every homogeneous neutral completion:

$$
\int U_D(E)(q+Hq)(E,J)\,d\omega_J(E)=0.
\tag{NDI-6}
$$

Indeed, the accepted full-kernel column identity gives the threshold pairing on the right. Every row mass of $q$ is zero, so that pairing vanishes. The continued row constants and scalar rank term in the full kernel vanish on $q$ by its row masses and scalar square-root moment, leaving $Hq$. The ordinary-measure window identity applies by its convergent approximation argument; no scalar constant is treated as a Hilbert vector. Compact support of $q$, the scalar kernel's vanishing at the origin, and the window's order-$32$ tail justify the pairings.

The complete canonical source has an already attained window pairing:

$$
L_a:=-\int_I U_D\rho_a^{(1)}\,d\omega>0,
\qquad
\lim_{a\to\infty}\frac1a\log L_a
=R_0-4\pi\kappa.
\tag{NDI-7}
$$

This is (19) of [threshold Schur representer](threshold-schur-representer.md), proved from the scalar saddle $E/a=\kappa/(1+\kappa)$ while retaining both vacuum null factors. Numerically, its rate is $3.334250\ldots$. To use it for the actual donor residual, its donor contribution must be controlled in the same window pairing. The uniform induced-field estimate alone would not suffice.

## Donor pairing is smaller

The needed source-specific estimate is

$$
\limsup_{a\to\infty}\frac1a
\log\int_I|U_D(E)H\chi(E,J)|\,d\omega_J(E)
\le\log25<R_0-4\pi\kappa.
\tag{NDI-8}
$$

Here $\chi$ is the actual protected atom plus all scalar and null-spin donor rows. The following argument refines the energy-dependent coefficient bounds in [neutral donor residual](neutral-donor-residual.md); it does not replace the full vacuum by a truncated reproducing sum.

Put $x=E/a$ and

$$
d=\frac{\sqrt{.35}-\sqrt{.16}}2<\frac1{10},\qquad
b_x=4\pi d\sqrt x.
\tag{NDI-9}
$$

For $0<x\le\kappa$, every real scalar-input frequency in a retained denominator is at most $b_xa$. The reproducer coefficients with $n\le N=\lfloor a\rfloor$ have rate at most $\log25$. Since $u(x)\le0$, their window-weighted contribution has this same upper rate.

For $N<n\le2N$, write $t=n/a$. The Bessel coefficient bound in the residual note also implies the simpler inequality

$$
\sqrt{t^2-b_x^2}-t\operatorname{arcosh}(t/b_x)
\le t\left[1+\log\frac{b_x}{2t}\right].
\tag{NDI-10}
$$

One can verify it by differentiating the difference after setting $b_x/t\in(0,1)$; its derivative is nonpositive and its limit at zero is zero. Maximizing the resulting expression over $1\le t\le2$ bounds the high-degree scalar branch by

$$
\max\{2,C_s+\log x\},\qquad
C_s=2+2\log(25\pi d).
\tag{NDI-11}
$$

If the unconstrained maximizer $25b_x/2$ is below $2$, its value is at most $2$; otherwise the maximum on this interval occurs at $t=2$. This proves (NDI-11) also for the small-$x$ region.

The second branch remains strictly below $\log25$ after multiplying by the window. Indeed, use $\log x\le\log(.1)+10(x-.1)$ and maximize the remaining linear-plus-square-root expression. This gives

$$
\sup_{0<x\le\kappa}[C_s+\log x+u(x)]
\le C_s-\log10-1+10\kappa+
\frac{2\pi^2\kappa}{5}-4\pi\kappa
<3.05<\log25.
\tag{NDI-12}
$$

The rough inequality $d<.1$ already proves the displayed strict comparison; no optimized constant is needed.

For the two null-input donors, retain the ellipse parameters $q_*=17/320$ and $B_*=57/320$ from the residual note. Their pointwise rate at energy $xa$ is at most $\log(27/4)+4\pi B_*\sqrt x/(2\sqrt{q_*})$. Weighted by (NDI-5), its maximum is

$$
\log(27/4)+4\pi\sqrt\kappa
\sqrt{\kappa+\frac{B_*^2}{4q_*}}-4\pi\kappa
<2.71<\log25.
\tag{NDI-13}
$$

This uses Cauchy--Schwarz on the two square roots $\sqrt x$ and $\sqrt{\kappa-x}$ and retains the two null terms separately.

For denominators $m>20$, the same exact moment cancellation as in the residual note gives, at energy $xa$, the positive-source branch

$$
C_t+\log x,\qquad
C_t=2\log25+2+2\log\frac{\pi\sqrt{.35}}{10}.
\tag{NDI-14}
$$

The bound obtained by replacing $C_s$ with $C_t$ in (NDI-12) is below $2.04$. The polar branch $2+2\log(\pi\sqrt x/10)+4\pi\sqrt x/21$, even before the nonpositive window exponent, is negative for $x\le\kappa$. Separating the full-source tail from the vacuum tail adds only the branch $4\pi\sqrt x/21+u(x)$, whose maximum is below $.02$. Thus every arithmetic denominator is included in (NDI-8).

On the part of $I$ with $E>D$, the window contributes $-4\pi\kappa$ and the full induced-field rate is at most $Q=4.111826$ from the residual note. Their sum is below $2.227<\log25$. The protected atom and fixed row-mass subtraction terms contribute only polynomial factors.

There is no scalar-origin divergence in this argument. On $E\le a^{-1}$, write $H\chi=r-Hv_a$. Exact ordinary-moment cancellation makes $r$ smaller than every fixed exponential there, with its explicit $E^{N+1}$ factor as in (24)--(25) of the residual note. The vacuum term is bounded by a polynomial in $a$ times $E$. Since $U_D$ is polynomially bounded there, its integral against $dE/E$ has rate zero. On $E\ge a^{-1}$ and on all nonzero rows, the reference volumes cost only polynomial factors. These observations complete (NDI-8), including the full growing row set and the singular scalar measure.

## Actual residual pairing and repair cost

The full higher-denominator vacuum remainder has uniform rate at most $T/2$, with the same harmless scalar-origin treatment. The window is at most polynomially large on $I$. Since $T/2<\log25$, (NDI-7)--(NDI-8) prove the actual, fixed-sign asymptotic

$$
-\int_I U_Dr\,d\omega
=L_a(1+o(1))>0,\qquad
\lim_{a\to\infty}\frac1a
\log\left|\int_I U_Dr\,d\omega\right|
=R_0-4\pi\kappa.
\tag{NDI-15}
$$

There is no undetermined Schur remainder in this identity: it pairs the explicit residual before inversion. The donor contribution is exponentially smaller by (NDI-8).

By (NDI-2) and (NDI-6), the pairing in (NDI-15) must be carried by the correction outside $I$. For $V_q=\|q\|_{\rm TV}$, the direct term is bounded by $\operatorname{poly}(a)e^{-4\pi D}V_q$. The full induced term has the same bound, using

$$
|Hq(E,J)|\le36\pi\sqrt{2CE}\,V_q
\tag{NDI-16}
$$

from [neutral propagation](neutral-seed-propagation.md), followed by the convergent all-spin integral of $|U_D(E)|\sqrt E$ over $I^c$. Consequently,

$$
\left|\int_I U_Dr\,d\omega\right|
\le\operatorname{poly}(a)e^{-4\pi\kappa a}V_q.
\tag{NDI-17}
$$

Equations (NDI-15)--(NDI-17) prove (NDI-3). Finally, $V_q\le\sqrt{6C}\|q\|_{H_C}$ for sufficiently large $a$, while $\|r\|_{H_D}$ has exact rate $T$. This proves (NDI-4).

## Interpretation

The analytic structure of the full-vacuum residual does not place it in a uniformly well-conditioned inverse direction. At least the exponential gain $R_0-T$ is forced by an explicit modular dual test. This is substantially more informative than treating the generic propagation constant as the actual source cost.

For a positive final annulus, the already proved donor negative-mass obstruction still imposes the larger rate $6.299224\ldots$. Neither obstruction reaches $7.539822\ldots$, and neither lower bound can be added to the donor's variation: a correction may cancel the donor itself. The unresolved direction is a constructive source-specific upper estimate compatible with simultaneous annulus positivity, or a stronger dual test that actually reaches the exterior cap. The present result establishes neither of those alternatives.

## Outer-band affine budget

The [annulus cone criterion](neutral-annulus-cone.md) permits a direct evaluation of the intrinsic affine vector before any interior repair. Let $\ell_\lambda$ be a real combination of the chosen constraints, let $a_\lambda(E,J)$ be its ordinary integral coefficient, and let

$$
h_\lambda(x)=a_\lambda(x)-
\ell_\lambda\!\left(P_C^{-1}R(\cdot,x)|_{\Omega_C}\right).
\tag{NDI-18}
$$

For polar arguments, this expression denotes the analytic column extension, followed by its real part where the scalar square root occurs; it is not an ordinary measure inverse applied to a negative-energy atom. Write the full quartet as $v_a=\sum_pv_p\delta_p$. The affine target for the positive-energy seed is $b_\lambda=-\operatorname{Re}\sum_pv_pa_\lambda(p)$, including zero for its scalar square-root target. If $\chi=\delta_{(D,0)}+f\,d\omega$, then $\ell_\lambda(f)=b_\lambda-a_\lambda(D,0)$. Substituting its complete continuum into (NAC-11) gives the exact intrinsic budget

$$
\boxed{
\begin{aligned}
\kappa_\lambda
&=b_\lambda+
\ell_\lambda(P_C^{-1}\rho_{\rm MWK})-h_\lambda(D,0)\\
&=-\operatorname{Re}\sum_pv_ph_\lambda(p)-h_\lambda(D,0).
\end{aligned}}
\tag{NDI-19}
$$

All four vacuum terms and the protected direct atom occur in this identity. A prescribed floor still subtracts $\langle h_\lambda,f_*\rangle_X$; positivity of the affine budget cannot be inferred from positivity of $P_C$.

For the threshold combination $c_0=-1$, $c_j=2d(|j|)$, the vacuum target is exactly $6$ and the mode is the actual threshold inverse column $\zeta_C$. Therefore

$$
\kappa_c=6+t(P_C^{-1}\rho_{\rm MWK})-\zeta_C(D,0),
\qquad
\limsup_{a\to\infty}\frac1a\log|\zeta_C(D,0)|
\le4\pi\left[\sqrt{\beta(\beta-\kappa)}-\beta\right]<0.
\tag{NDI-20}
$$

The last bound follows from the normalized inverse-column estimate (18) in [shaped inversion](shaped-inverse.md) and the observation-normalization upper bound (14) in [threshold Schur representer](threshold-schur-representer.md). For each fixed $q>4\pi$ they give the exponent $q\sqrt{\beta(\beta-\kappa)}-4\pi\beta$; the price function itself is independent of that auxiliary observation choice, so $q\downarrow4\pi$ is legitimate.

Thus the unit protected atom has an exponentially small threshold price. The full-vacuum inverse pairing remains the substantive sign question. The available canonical window decomposition has a positive explicit term and a Schur remainder of the same allowed exponential order; it cannot be substituted for that pairing with a definite sign. Neither nonnegativity of $\zeta_C$ throughout the annulus nor a decisive sign of its full-vacuum affine budget has been established here. This reduction supplies no additional positivity or failure conclusion for the cone criterion.
