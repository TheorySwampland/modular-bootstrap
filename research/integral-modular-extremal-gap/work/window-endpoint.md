# Endpoint residual after ordinary moment matching

The ordinary half-moment block of [window-energy.md](window-energy.md) has an explicit limiting residual at the right target endpoint. A new Bessel window with parameter $(\beta+\delta)a$, for fixed $\delta>0$, pairs with that residual through a strictly positive Laplace factor. Consequently, matching any fixed number of ordinary half moments does not remove the endpoint contribution of a nonzero thermal coefficient polynomial.

The result below is a uniform endpoint estimate, including the exact dual functions $q=-RG$ and the growing thermal degree $M=\lfloor(\log a)/100\rfloor$. It does not assume that an arbitrary polynomial is nonzero at the endpoint. Its error is stated in terms of the thermal coefficient norm, so a separate estimate of the actual endpoint coefficient can be inserted without hiding a cancellation assumption.

The explicit transport is now rejected by the simpler [lower-window argument](window-family-obstruction.md), which does not require an endpoint coefficient or spin-sign theorem. The present conditional formula remains an ancillary result.

Keep

$$
 \beta=\frac9{25},\qquad
 s=\frac{13}{50},\qquad z=\frac{27}{100},
 \qquad B_0=\beta a,
 \qquad M=\left\lfloor\frac{\log a}{100}\right\rfloor,
 \tag{1}
$$

and fix $L\ge0$. Write

$$
 f_\gamma(x)=4\pi\left(\sqrt{\gamma(\gamma-x)}-\gamma\right),
 \qquad f=f_\beta.
 \tag{2}
$$

For the new window, take $\beta_+=\beta+\delta$, where either $\delta=1/200$ or $\delta=1/100$ is allowed. All the statements hold for any fixed $\delta>0$. Define

$$
 \Delta(x)=f_{\beta_+}(x)-f_\beta(x),\qquad
 \lambda=-f_\beta'(z)=4\pi,\qquad
 \lambda_+=-f_{\beta_+}'(z)
 =2\pi\sqrt{\frac{\beta_+}{\beta_+-z}},
 \qquad
 \tau=\lambda-\lambda_+.
 \tag{3}
$$

Since $x>0$ and $\beta_+>\beta$, one has $\Delta'(x)>0$ on the target and

$$
 0<\tau<\lambda.
 \tag{4}
$$

## Exact ordinary projection

In a source row $J$, use the exact thermal ratios and ordinary features from the augmented transport:

$$
 h_{m,J}(x)=\frac{q_{m,J}(ax)}{q_{0,J}(ax)},\qquad
 t_{\ell,J}(x)=
 a^{\ell+1}e^{af(z)}
 \frac{(\sqrt z-\sqrt x)^\ell}{q_{0,J}(ax)}.
 \tag{5}
$$

Let $\mathbf t_J=(t_{0,J},\ldots,t_{L,J})^T$, and let

$$
 \mathsf D_J=\int_s^z\mathbf t_J(x)\mathbf t_J(x)^T\,dx,
 \qquad
 (\Pi_{a,J}H)(x)=
 \mathbf t_J(x)^T\mathsf D_J^{-1}
 \int_s^z\mathbf t_J(y)H(y)\,dy.
 \tag{6}
$$

Thus $\Pi_{a,J}$ is the exact ordinary-block orthogonal projection in $L^2([s,z],dx)$.

Write the thermal part of the solved augmented coefficient vector as $\mathbf c_J=(c_{0,J},\ldots,c_{M,J})^T$, and put

$$
 H_J(x)=\sum_{m=0}^M c_{m,J}h_{m,J}(x).
 \tag{7}
$$

The ordinary block equation of the full Gram system gives the exact target numerator

$$
 F_J(x)^T\mathsf G_J^{-1}b_J
 =(I-\Pi_{a,J})H_J(x)
 +\mathbf t_J(x)^T\mathsf D_J^{-1}b_J^{\rm ord}.
 \tag{8}
$$

Here $b_J^{\rm ord}$ is the prescribed ordinary source column. Formula (8) is valid regardless of how the thermal coefficient vector was obtained.

Let

$$
 G_+=\mathbf1_{\Omega_{B_0}}V_{\beta_+a},
 \qquad q_+=-RG_+,
 \qquad r_{+,J}(x)=\frac{q_{+,J}(ax)}{q_{0,J}(ax)}.
 \tag{9}
$$

The transport contribution to the new actual dual test is therefore

$$
 \int q_{+,J}(E)w_J(E)\,d\omega_J(E)
 =\int_s^z r_{+,J}(x)
 \left[(I-\Pi_{a,J})H_J(x)
       +\mathbf t_J(x)^T\mathsf D_J^{-1}b_J^{\rm ord}\right]dx.
 \tag{10}
$$

This is an exact identity for the actual dual functions. No uncompressed window is substituted in the pairing.

## Boundary scaling of the exact weight

The fixed-order Bessel asymptotic defines positive smooth amplitudes $c_\gamma(x)$ by

$$
 v_{\gamma a}(ax)
 =a\,c_\gamma(x)e^{af_\gamma(x)}(1+O(a^{-1}))
 \quad(s\le x\le z).
 \tag{11}
$$

Set

$$
 A_+=\frac{c_{\beta_+}(z)}{c_\beta(z)}>0.
 \tag{12}
$$

The exact dual function $q_+$ has the same target asymptotic as (11). Indeed, its discarded window has exponential upper rate

$$
 -4\pi\beta_+ +4\pi\sqrt{\beta_+(\beta_+-\beta)}.
 \tag{13}
$$

This follows from the entire modified-Bessel quotient on the strip $B_0<E<\beta_+a$ and the original oscillatory bound above $\beta_+a$. Its correction $RW_+$, divided by $v_{\beta_+a}(ax)$ on the target, is bounded by a polynomial times

$$
 \exp\left\{
 -4\pi a\sqrt{\beta_+}
 \left[\sqrt{\beta_+-z}-\sqrt{\beta_+-\beta}\right]
 \right\}.
 \tag{14}
$$

The exponent is strictly negative because $z<\beta$. The base dual correction is also exponentially smaller than its window. All these estimates are uniform in the used integer spin rows.

Set $u=a(z-x)$ and extend boundary-scaled functions by zero beyond $u=a(z-s)$. Then

$$
 T_{\ell,a,J}(u):=t_{\ell,J}(z-u/a)
 \longrightarrow
 T_\ell^*(u):=
 c_\beta(z)^{-1}(2\sqrt z)^{-\ell}u^\ell e^{-\lambda u},
 \tag{15}
$$

$$
 R_{a,J}(u):=
 \frac{r_{+,J}(z-u/a)}{A_+e^{a\Delta(z)}}
 \longrightarrow e^{-\tau u}.
 \tag{16}
$$

For the finitely many weighted integrals used below, these limits have an $O_L(a^{-1})$ error, uniformly in the row. More explicitly,

$$
 \|\mathbf T_{a,J}-\mathbf T^*\|_{L^1}
 +\|\mathbf T_{a,J}-\mathbf T^*\|_{L^2}
 +\|R_{a,J}-e^{-\tau u}\|_{L^1}
 \le C_La^{-1},
 \tag{17}
$$

and the same estimates hold with any fixed polynomial weight needed for the products.

To see the rate, expand the smooth amplitudes and exponents at $z$. The local errors have the form $a^{-1}$ times a fixed polynomial in $u$, multiplied by a decaying exponential. On $u\le\epsilon a$, choose fixed $\epsilon>0$ small enough that the quadratic exponent remainder is absorbed by half the limiting decay. On $u>\epsilon a$, the uniform positivity of $-\!f'$ and $\Delta'$ gives an exponentially small tail. The exact dual corrections (14) are smaller still.

## Uniform thermal flattening

The growing-family estimate gives

$$
 h_{m,J}(x)=y(x)^m
 \left(1+O\!\left(\frac{(M+1)^2}{a}\right)\right),
 \qquad
 y(x)=e^{p(x)},\qquad y(x)<24.
 \tag{18}
$$

The derivative $p'$ is bounded on the target. Thus, for $0\le u\le a(z-s)$,

$$
 \begin{aligned}
 |H_J(z-u/a)-H_J(z)|
 &\le
 \frac{C\,24^M\sqrt{M+1}\,\|\mathbf c_J\|_2}{a}
 \bigl((M+1)^2+(M+1)u\bigr),\\
 \sup_{[s,z]}|H_J|
 &\le C\,24^M\sqrt{M+1}\,\|\mathbf c_J\|_2.
 \end{aligned}
 \tag{19}
$$

This estimate uses only the exact ratio approximation (18), monotonicity of $p$, and $1-e^{-v}\le v$ for $v\ge0$. It does not require a relative lower bound on $H_J(z)$.

For convenience set

$$
 K_J=(M+1)^{5/2}24^M\|\mathbf c_J\|_2.
 \tag{20}
$$

Equation (19) implies an $O(K_J/a)$ error in every boundary integral against a fixed polynomial times a decaying exponential. This remains quantitative at $M=\lfloor(\log a)/100\rfloor$.

## Limiting ordinary residual

The limit of the ordinary projection of a constant is

$$
 Q_L(u)e^{-\lambda u},
 \tag{21}
$$

where $Q_L$ is the unique polynomial of degree at most $L$ satisfying

$$
 \int_0^\infty u^k e^{-\lambda u}
 \left[1-Q_L(u)e^{-\lambda u}\right]du=0,
 \qquad 0\le k\le L.
 \tag{22}
$$

The feature normalizations in (15) cancel in this projection. Although the constant function is not in $L^2(0,\infty)$, every pairing in (22) and the finite-dimensional projection coefficients are finite. Equivalently, $Q_L$ solves the positive moment Gram system with weight $e^{-2\lambda u}$.

An explicit expression is

$$
 Q_L(u)=2\sum_{k=0}^L(-1)^kL_k(2\lambda u),
 \tag{23}
$$

where $L_k$ is the ordinary Laguerre polynomial. For example, $Q_0=2$ and $Q_1=4\lambda u$.

The required Laplace transform can be obtained without using (23). Put

$$
 \mathcal R_L(t)=
 \int_0^\infty e^{-tu}
 \left[1-Q_L(u)e^{-\lambda u}\right]du,
 \qquad t>0.
 \tag{24}
$$

This is a rational function with denominator $t(t+\lambda)^{L+1}$. Equation (22) says that it has a zero of order $L+1$ at $t=\lambda$. Its numerator has degree at most $L+1$, and its value at $t=0$ before dividing is $\lambda^{L+1}$. Therefore

$$
 \boxed{
 \mathcal R_L(t)=
 \frac{(\lambda-t)^{L+1}}{t(t+\lambda)^{L+1}}.
 }
 \tag{25}
$$

At the new-window decay rate $t=\tau=\lambda-\lambda_+$,

$$
 \boxed{
 \mathcal R_L(\tau)
 =\frac1{\lambda-\lambda_+}
 \left(\frac{\lambda_+}{2\lambda-\lambda_+}\right)^{L+1}>0.
 }
 \tag{26}
$$

Thus every fixed $L$ leaves a strictly positive factor. Increasing a fixed $L$ changes this constant, not its exponential rate in $a$.

## Quantitative endpoint formula

The exact ordinary matrix in the scaled coordinate obeys

$$
 a\mathsf D_J
 =\int_0^\infty\mathbf T_{a,J}(u)
               \mathbf T_{a,J}(u)^T\,du
 =\mathsf D^*+O_L(a^{-1}),
 \qquad \mathsf D^*>0.
 \tag{27}
$$

Combining (17), (19), and (27), the projection coefficient of $H_J$ differs from the projection coefficient of the constant $H_J(z)$ by $O_L(K_J/a)$. Substituting into the pairing gives the uniform formula

$$
 \boxed{
 \begin{aligned}
 &\int_s^z r_{+,J}(x)(I-\Pi_{a,J})H_J(x)\,dx\\
 &\qquad=
 \frac{A_+}{a}e^{a\Delta(z)}
 \left[
 H_J(z)\mathcal R_L(\tau)+O_L\!\left(\frac{K_J}{a}\right)
 \right].
 \end{aligned}
 }
 \tag{28}
$$

The ordinary inhomogeneous source column contributes at most

$$
 \left|
 \int_s^z r_{+,J}(x)\,
       \mathbf t_J(x)^T\mathsf D_J^{-1}b_J^{\rm ord}\,dx
 \right|
 \le C_L e^{a\Delta(z)}\|b_J^{\rm ord}\|.
 \tag{29}
$$

This follows because $\mathsf D_J^{-1}=O_L(a)$, the features are localized on width $1/a$, and the scaled test is integrable.

In particular, if the actual thermal coefficients satisfy

$$
 \frac{(M+1)^{5/2}24^M\|\mathbf c_J\|_2}
      {a|H_J(z)|}\longrightarrow0,
 \qquad
 \frac{a\|b_J^{\rm ord}\|}{|H_J(z)|}\longrightarrow0,
 \tag{30}
$$

then the complete transported new-window pairing has the asymptotic

$$
 \int q_{+,J}(E)w_J(E)\,d\omega_J(E)
 =\frac{A_+}{a}e^{a\Delta(z)}
 H_J(z)\mathcal R_L(\tau)(1+o(1)).
 \tag{31}
$$

It has the same sign as $H_J(z)$. The formula therefore applies equally to alternating endpoint signs; no positivity of the thermal coefficient polynomial is assumed.

The first condition in (30) has substantial room: $24^M\le a^{(\log24)/100}$, so any coefficient-to-endpoint bound $O(a^\gamma)$ with $\gamma<1-(\log24)/100$ suffices, up to powers of $\log a$. The second condition holds whenever the thermal endpoint has the expected rate $A_j(\kappa)+f(\kappa)$, since the ordinary source column has the strictly smaller rate $A_j(\kappa)+f(z)$.

For $\delta=1/200$ and $1/100$, respectively, the descriptive values are

$$
 \begin{array}{c|cc}
 \delta & 1/200 & 1/100\\ \hline
 \tau &0.2505175761\ldots&0.4804223629\ldots\\
 \Delta(z)&0.0152335136\ldots&0.0295792336\ldots
 \end{array}
 \tag{32}
$$

The strict sign in (26) follows from the exact inequalities (3)–(4), not from these numerical values.

To turn (31) into a lower bound for the full initialized dual source, one must also control $H_J(z)$, verify the first condition in (30) for the solved thermal coefficients, and compare the direct low-source pairing with the transported endpoint term. Summation over spin rows must preserve the leading sign or use an independent lower-bound argument. Those are separate source and Christoffel-kernel questions; the ordinary endpoint block contributes exactly the nonzero factor (26).
