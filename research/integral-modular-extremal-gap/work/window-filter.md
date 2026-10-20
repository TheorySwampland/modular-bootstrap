# An exact filter that retains adjacent-order cancellation

The positive continuum-window pilot uses exponential cancellation between the two adjacent Bessel orders. Estimating those orders separately loses the observed target suppression. This note gives an exact double-contour representation in which that cancellation is retained, including the coefficient cost, and reduces fixed-polynomial filter powers to a finite saddle problem.

The accompanying [normalization analysis](window-filter-normalization.md) proves the contour identity, determinant factorization, saddle formula, and a failure theorem for a positive-Laurent family. No separating asymptotic filter is proved here. In particular, the pilot at two charges still does not establish a whole-box obstruction or improve the gap interval.

## The cancellation in the saved pilot

Write the original window as

$$
 v_B(E)=\frac{u_{32,B}(E)}{d_{32}(4\pi B)}
             -\frac{u_{33,B}(E)}{d_{33}(4\pi B)},
 \qquad
 u_{r,B}=f_{r,B}-Hf_{r,B},
 \qquad d_r=I_r-I_{r+1}.
 \tag{1}
$$

For the saved $a=320$, degree-$76$ coefficients, define the two exact sums

$$
 F_r(E)=\sum_i\frac{c_i u_{r,B_i}(E)}{d_r(4\pi B_i)},
 \qquad V_c=F_{32}-F_{33}.
 \tag{2}
$$

Reevaluation of the saved full-precision coefficients gives the following descriptive rates. This calculation does not solve another interpolation problem or add another finite-charge trial.

| $x=E/a$ | $a^{-1}\log(|F_{32}(ax)|/T_a)$ | $a^{-1}\log(|F_{33}(ax)|/T_a)$ | $a^{-1}\log(|V_c(ax)|/T_a)$ | Cross-order gain |
| --- | --- | --- | --- | --- |
| $.15$ | $2.732416$ | $2.733474$ | $2.729574$ | $.003900$ |
| $.26$ | $1.416410$ | $1.416410$ | $.954866$ | $.461544$ |
| $.265$ | $1.384664$ | $1.384664$ | $.906426$ | $.478238$ |
| $.27$ | $1.352989$ | $1.352989$ | $.856755$ | $.496234$ |

The last column is

$$
 \frac1a\log
 \frac{\max\{|F_{32}(ax)|,|F_{33}(ax)|\}}{|V_c(ax)|}.
 \tag{3}
$$

Thus, at the sampled target energies, separating the two sums discards a factor between $e^{.46a}$ and $e^{.50a}$. At the source endpoint it discards only a factor of subleading size in this calculation. A relative $O(a^{-1})$ approximation to each Bessel normalization cannot justify retaining the target difference.

The same saved polynomial has an instructive coefficient diagnostic. Put $\alpha_i=c_i/d_{32}(4\pi B_i)$ and $N=76$. The quantities

$$
 \log\frac{|\alpha_i|}{\binom Ni}
 -\frac12\log\frac{|\alpha_{i-1}|}{\binom N{i-1}}
 -\frac12\log\frac{|\alpha_{i+1}|}{\binom N{i+1}}
 \tag{4}
$$

are numerically negative for every $1\le i<N$, between approximately $-.000629$ and $-.000318$. If an alternating polynomial has only positive real roots, Newton's inequalities make (4) nonnegative. This diagnostic therefore points away from a real-root Chebyshev or binomial model of the saved filter. It is a high-precision numerical observation, not a certified root-location theorem.

The [diagnostic script](window-filter-diagnostic.py) records these calculations separately from the original pilot in [its output](window-filter-diagnostic.json). It uses the saved $300$-digit coefficient arrays, evaluates the Bessel functions at that precision, and reports cancellation in each sum. The target evaluations consume approximately $164$–$168$ decimal digits; summing the original windows and subtracting the two order sums agree to a relative error below $5\cdot10^{-135}$ at the three target points. This is a precision diagnostic, not an interval enclosure.

From the repository root, reproduce it with:

```sh
uv run --with mpmath python \
research/integral-modular-extremal-gap/work/window-filter-diagnostic.py \
--output research/integral-modular-extremal-gap/work/window-filter-diagnostic.json
```

## One polynomial with the original normalization

Let

$$
 B_i=B_0+ih,\qquad
 b_i=\frac{c_i}{d_{32}(4\pi B_i)d_{33}(4\pi B_i)},
 \qquad P_b(Z)=\sum_i b_iZ^i,
 \qquad S_\zeta=\zeta+\zeta^{-1}.
 \tag{5}
$$

For $E<\min_iB_i$, the exact original filter is

$$
 \boxed{
 V_c(E)=\frac1{(2\pi i)^2}
 \oint\!\oint
 e^{2\pi B_0(S_\zeta+S_\eta)-2\pi E/\zeta}
 \mathscr D(\zeta,\eta)
 P_b\!\left(e^{2\pi h(S_\zeta+S_\eta)}\right)
 \frac{d\zeta}{\zeta}\frac{d\eta}{\eta},
 }
 \tag{6}
$$

where

$$
 A_r(\zeta)=\zeta^r-\zeta^{-r-1},\qquad
 \mathscr D(\zeta,\eta)
 =A_{32}(\zeta)A_{33}(\eta)
       -A_{33}(\zeta)A_{32}(\eta).
 \tag{7}
$$

The identity follows by representing the second Bessel factor as the origin value $u_{r,B}(0)=d_r(4\pi B)$. It is valid at every finite degree and has no asymptotic replacement of either denominator.

The energy factor in (6) may equivalently be symmetrized as

$$
 \frac12\left(e^{-2\pi E/\zeta}-e^{-2\pi E/\eta}\right).
 \tag{8}
$$

The remaining factors are symmetric apart from $\mathscr D$, which is antisymmetric. Thus scalar-origin cancellation is pointwise in the double integrand. A further exact factorization is

$$
 \mathscr D(\zeta,\eta)
 =2(w_\eta-w_\zeta)(1-\zeta^{-1})(1-\eta^{-1})
       \sum_{k=0}^{32}C_k(w_\zeta)C_k(w_\eta),
 \quad
 w_\zeta=S_\zeta/2,\quad C_k=U_k+U_{k-1}.
 \tag{9}
$$

Here $U_{-1}=0$. The recurrence for $C_k$ proves (9) by telescoping. In particular, the determinant vanishes at $\eta=\zeta$, at $\eta=\zeta^{-1}$, and when either variable is one.

The coefficient cost also remains explicit. On any fixed scale interval $0<\gamma_-\le B_i/a\le\beta$,

$$
 \boxed{
 T_a=\sum_i|c_i|e^{-4\pi B_i}
 \asymp a^{-3}e^{4\pi B_0}
                   \|P_b\|_{e^{4\pi h},1},
 \qquad
 \|P\|_{r,1}=\sum_i|[Z^i]P|r^i.
 }
 \tag{10}
$$

The constants are uniform in the number and conditioning of the coefficients. This follows from $d_r(4\pi B)\asymp B^{-3/2}e^{4\pi B}$ for each fixed order. In contrast to an estimate of the two normalized contours separately, (6)–(10) preserve both the true cancellation and its energy cost.

## A fixed-polynomial power family

Equations (6)–(10) give a scalable exact family without solving a new interpolation system at each charge. Fix a real polynomial $Q$ of degree $d$, a positive grid spacing $h$, and constants $\gamma,\tau>0$ with

$$
 z<\gamma,\qquad \gamma+\tau dh\le\beta.
 \tag{11}
$$

Let $m(a)=\lfloor\tau a\rfloor$, set $P_b=Q^{m(a)}$, and define $c_i$ from (5). Each resulting $V_c$ is a finite combination of the genuine original windows. Its tail cost obeys

$$
 \limsup_{a\to\infty}\frac{\log T_a}{a}
 \le 4\pi\gamma+\tau\log\|Q\|_{e^{4\pi h},1}.
 \tag{12}
$$

If $Q$ has coefficients with one alternating sign pattern, products have the same pattern and equality holds in the norm identity
$\|Q^m\|_{r,1}=\|Q\|_{r,1}^m$. The exponent in (12) is then exact. This observation avoids assuming that a coefficient norm is multiplicative for an arbitrary signed polynomial.

Away from the zeros of $Q$, the limiting double-contour phase is

$$
 \Phi_x(\zeta,\eta)
 =2\pi\gamma(S_\zeta+S_\eta)-\frac{2\pi x}{\zeta}
 +\tau\log Q\!\left(e^{2\pi h(S_\zeta+S_\eta)}\right).
 \tag{13}
$$

Only its real part is needed for an upper bound, so the logarithm's branch does not affect that bound. For fixed admissible circles or other compact contours about zero, the determinant contributes a constant independent of $a$. Taking the modulus of the exact integral proves a uniform capacity bound with exponent at most

$$
 \sup_{s\le x\le z}
 \left[
 4\pi\sqrt x+
 \sup_{(\zeta,\eta)\in\mathcal C_x}
        \operatorname{Re}\Phi_x(\zeta,\eta)
 \right].
 \tag{14}
$$

Here $\mathcal C_x$ is the chosen product contour; bounded lengths and a compact nonzero range of radii suffice. The $O(1)$ change from $\tau a$ to $\lfloor\tau a\rfloor$ changes neither the bound nor its exponent. More explicitly, the integrand contains the exact polynomial $Q^{m(a)}$; neighborhoods of a zero of $Q$ can be bounded directly before using a logarithm. The all-spin target weight has the same exponential upper rate $4\pi\sqrt x$ as in the preceding continuum note.

The stationary equations simplify substantially. Put

$$
 Z=e^{2\pi h(S_\zeta+S_\eta)},\qquad
 G=\gamma+\tau h\,\frac{ZQ'(Z)}{Q(Z)}.
 \tag{15}
$$

For $x>0$, every finite nonzero stationary point satisfies

$$
 \boxed{\eta=\pm1,\qquad x=G(1-\zeta^2).}
 \tag{16}
$$

Indeed, the two logarithmic derivatives give
$G(\zeta-\zeta^{-1})+x/\zeta=0$ and
$G(\eta-\eta^{-1})=0$; $G=0$ is incompatible with the first equation.

At a real saddle $(q,1)$ with $0<q<1$, the logarithmic Hessian is diagonal:

$$
 H_\eta=4\pi G,\qquad
 H_\zeta=4\pi Gq+
 4\pi^2\tau h^2(q-q^{-1})^2
 Z\frac{d}{dZ}\left(\frac{ZQ'(Z)}{Q(Z)}\right).
 \tag{17}
$$

Under uniform nondegeneracy and a global contour gap, the exact determinant gives an $a^{-2}$ saddle prefactor, with nonzero amplitude proportional to

$$
 67A_{32}(q)-65A_{33}(q)>0.
 \tag{18}
$$

The positivity follows from monotonicity of $\sinh(tu)/t$ for $u>0$. The detailed formula, including the finite-$a$ phase and its required dominance hypotheses, is proved in the normalization note. A real solution of (16) by itself is insufficient: another saddle or a root-adjacent contour region can dominate.

Consequently, when such a positive saddle controls a neighborhood of the source endpoint and the source-weighted phase has its unique maximum at $\kappa$, the leading-source rate is

$$
 4\pi\sqrt\kappa+\operatorname{Re}\Phi_\kappa(q_\kappa,1).
 \tag{19}
$$

For this source conclusion, the rest of the low-energy interval must have a strict smaller weighted phase or a compatible positive saddle asymptotic; otherwise cancellation in the signed source integral has not been excluded. Subtracting the exact coefficient rate from (12), and comparing (19) with (14), gives a finite analytic test for this family. Establishing a strict source-over-capacity margin and a normalized source rate above $4\pi\sqrt\beta$ would then invoke the already proved full-box transfer. Neither strict inequality has been established for a particular $Q$ here.

## A proved failure branch

A tempting simplification is to apply the same polynomial directly to the two unnormalized orders and impose the origin zero only after summation. This does give a genuine all-spin null vector with a controlled tail norm. It is a different family from (6).

For its repeated-root filter $P(Z)=(Z-R)^N$, the normalization note proves a complete saddle theorem on the positive-Laurent branch

$$
 0\le R\le I_0(4\pi h).
 \tag{20}
$$

There the coefficient expansion of $e^{2\pi h(\zeta+\zeta^{-1})}-R$ is nonnegative, so full-circle dominance and strict radial convexity follow directly. If $\beta_a=\gamma+(N/a)h$, the saddle obeys

$$
 q_x\ge\sqrt{1-x/\beta_a},\qquad
 \frac d{dx}S_x(\log q_x)\ge
 \frac d{dx}\left[4\pi\sqrt{\beta_a(\beta_a-x)}\right].
 \tag{21}
$$

Thus this branch's source-to-target phase difference is at most that of the largest single window. For $\kappa=.15$, $\beta=.36$, and target $[.26,.27]$, the latter difference is negative after including the entropy weights. This whole branch therefore fails to separate the specified box. This is an analytic failure theorem, not an inference from a finite parameter scan.

Larger positive roots and complex-root polynomials are not excluded by (20)–(21). The exact double-contour representation identifies what a successful analysis must retain: the original coefficient norm, the determinant cancellation, and the globally selected saddle. Separate single-order bounds and a common leading Bessel normalization cannot be substituted into the positive pilot.
