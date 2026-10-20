# Common-filter normalization and saddle amplitude

The adjacent-order Bessel seeds can share a single polynomial filter without dividing each scale by its own Bessel difference. Exact scalar-origin cancellation is imposed after filtering. A projective normalization prevents a small origin denominator from increasing the tail bound.

This note proves the structural statement and gives sufficient hypotheses for a genuine saddle asymptotic. For a repeated-root filter, the stable-origin branch and a useful global contour-dominance condition are explicit. The positive-Laurent branch admits a simpler theorem, but it cannot improve the source-to-target exponential separation of the largest single window. No exclusion of the other repeated-root branches, and no separating filter, is claimed.

The common-polynomial construction is an alternative family, not a replacement for an arbitrary combination of the individually normalized windows. In particular, a fixed-order amplitude adjustment at one dominant saddle does not preserve an exponential cancellation between two different filtered orders on a whole interval. The final section instead gives an exact two-contour representation that retains the original normalization and its cancellation.

## Exact construction

Use the compact seed and its Hankel transform from [the thermal-window construction](../../modular-bootstrap-kappa-bound/output/inverse-rate.md):

$$
 f_{r,B}(E)=\mathbf1_{[0,B]}(E)
 (1-E/B)^{r/2}I_r(4\pi B\sqrt{1-E/B}),
 \qquad u_{r,B}=f_{r,B}-Hf_{r,B}.
 \tag{1}
$$

For fixed $r=32,33$, each $u_{r,B}$ is Hankel-odd and belongs to the domain of the twelfth Laguerre power. Its origin value is

$$
 u_{r,B}(0)=d_r(4\pi B),
 \qquad d_r(\lambda)=I_r(\lambda)-I_{r+1}(\lambda).
 \tag{2}
$$

Let $B_i=B_0+ih$, $0\le i\le N$, with $h>0$, and let the real coefficients $\alpha_i$ be arbitrary. Define

$$
 P(Z)=\sum_{i=0}^N\alpha_i Z^i,\qquad
 F_r(E)=\sum_i\alpha_i u_{r,B_i}(E),\qquad
 D_r=F_r(0),\qquad L=|D_{32}|+|D_{33}|.
 \tag{3}
$$

If $L>0$, set

$$
 \boxed{
 \widehat V(E)=
 \frac{D_{33}F_{32}(E)-D_{32}F_{33}(E)}{L}.
 }
 \tag{4}
$$

Then $H\widehat V=-\widehat V$ and $\widehat V(0)=0$. For each fixed $a$, the sum is finite, so membership in the twelfth Laguerre domain is preserved even when $N=N(a)$ grows. The domain norm need not be uniform in $a$: the thermal closure theorem is applied separately at each $a$. It follows that

$$
 \widehat V_J(E)=\widehat V(E),\qquad
 (I+\mathcal R)\widehat V=0
 \tag{5}
$$

is an exact all-spin null vector, under the same canonical completion premises as the cited construction. In particular, $\widehat V=O(E)$ at the scalar origin.

If $D_{33}\ne0$, the ratio construction in the question is recovered as

$$
 V=F_{32}-cF_{33},\qquad c=\frac{D_{32}}{D_{33}},
 \qquad \widehat V=\frac{D_{33}}L V.
 \tag{6}
$$

If $L=0$, both filtered orders already vanish at the origin, and either nonzero $F_r$ can be used directly. Formula (4) is intended for $L>0$.

## Tail and compressed energy

Assume $a\ge1$ and

$$
 0<\gamma_-\le B_i/a\le\beta,\qquad
 A_P=\sum_i|\alpha_i|.
 \tag{7}
$$

Outside $\Omega_{\beta a}$ one has $E>\beta a\ge B_i$, so all compact seeds vanish. The exact transform formula gives

$$
 |u_{r,B}(E)|\le
 \frac{(4\pi B)^{r+1}}{2^{r+1}(r+1)!}\quad(E\ge B),
 \qquad
 |u_{r,B}(E)|\le(E/B-1)^{-(r+1)/2}\quad(E\ge2B).
 \tag{8}
$$

The two coefficients of $F_{32}$ and $F_{33}$ in (4) have absolute values summing to one. Applying the cumulative all-spin measure estimate to (8) therefore proves, for each fixed $m$ with $32>2m+1$,

$$
 \int_{\Omega_{\beta a}^c}(1+E)^m|\widehat V|\,d\mu
 \le \operatorname{poly}_m(a)A_P,\qquad
 \int_{\Omega_{\beta a}^c}|\widehat V|^2\,d\mu
 \le\operatorname{poly}(a)A_P^2.
 \tag{9}
$$

The constants depend on the fixed scale interval and orders, not on $N$, the individual coefficients, or the size of $L$. Unlike the individually normalized windows, (9) has no factor $e^{-4\pi B_i}$.

Write $G=\mathbf1_{\Omega_{\beta a}}\widehat V$ and $W=\widehat V-G$. Nullity and the symmetric kernel bound give

$$
 \mathcal Q(G)
 =\langle W,(I+\mathcal R)W\rangle
 \le\operatorname{poly}(a)A_P^2.
 \tag{10}
$$

The exact compressed functional is

$$
 -\mathcal RG=\widehat V+\mathcal RW.
 \tag{11}
$$

Thus the same weighted tail estimate also bounds its difference from the raw filtered function. If instead the ratio form $V$ in (6) is used, (9) acquires $1+|c|$ and (10) acquires $(1+|c|)^2$. An estimate $|c|=e^{o(a)}$ is sufficient to leave exponential rates unchanged, but is unnecessary for (4).

## Shared contour polynomial

For $E<\min_iB_i$, the compact seeds agree with their entire interior formulas. Their Laurent coefficient representation is

$$
 F_r(E)=\frac1{2\pi i}\oint
 e^{2\pi B_0(\zeta+\zeta^{-1})-2\pi E/\zeta}
 A_r(\zeta)
 P\!\left(e^{2\pi h(\zeta+\zeta^{-1})}\right)
 \frac{d\zeta}{\zeta},
 \qquad A_r(\zeta)=\zeta^r-\zeta^{-r-1}.
 \tag{12}
$$

Every circle about zero is allowed. The same polynomial $P$ appears for both orders, exactly. Formula (4) changes only the fixed-order amplitude to

$$
 \frac{D_{33}A_{32}(\zeta)-D_{32}A_{33}(\zeta)}L.
 \tag{13}
$$

This contour is used only below the smallest scale; it does not replace the physical seed by an entire continuation in the exterior estimate.

## Conditional real-saddle theorem

Suppose $B_0=\gamma a$, let $E=xa$ with $0<x<\gamma$, and allow $P=P_a$ to depend on $a$. Near a positive real point $\zeta=q=e^t$, define a real analytic phase by choosing the constant sign of $P_a$ there:

$$
 S_{a,x}(t)=
 2\pi\gamma e^t+2\pi(\gamma-x)e^{-t}
 +a^{-1}\log\left|
 P_a\!\left(e^{4\pi h\cosh t}\right)\right|.
 \tag{14}
$$

The theorem uses the following quantitative hypotheses.

* The origin contour $|\zeta|=1$ has a unique dominant point $\zeta=1$, with $D_a=S_{a,0}''(0)$ bounded above and below by positive constants.
* The interior contour has $t=t_{a,x}<0$, $S_{a,x}'(t_{a,x})=0$, and $H_{a,x}=S_{a,x}''(t_{a,x})$ bounded above and below by positive constants.
* The saddle radii remain in a compact subset of $(0,1)$. The phases have uniformly bounded derivatives through order six in fixed neighborhoods of their saddles, and the polynomial has no zero in those neighborhoods.
* On each saddle circle, the modulus of the full exponential times polynomial in (12) is at most its value at $\theta=0$ times $\exp[-ca(1-\cos\theta)]$, for some fixed $c>0$.

These conditions can hold uniformly on a compact interval of $x$. They are hypotheses on the full filtered integrand, not on a fixed-order approximation to its Bessel entries.

Let $\sigma_0$ and $\sigma_x$ denote the signs of the polynomial at the origin and interior real saddles. Gaussian expansion on the two circles gives

$$
 D_r=
 \sigma_0
 \frac{(r+\tfrac12)e^{aS_{a,0}(0)}}
 {\sqrt{2\pi}(aD_a)^{3/2}}
 \left(1+O(a^{-1})\right),
 \tag{15}
$$

$$
 F_r(ax)=
 \sigma_x
 \frac{e^{aS_{a,x}(t_{a,x})}}
 {\sqrt{2\pi aH_{a,x}}}
 \left[A_r(q)+O(a^{-1})\right].
 \tag{16}
$$

For (15), symmetry makes the phase even in the unit-circle angle. The real amplitude is

$$
 \cos(r\theta)-\cos((r+1)\theta)
 =(r+\tfrac12)\theta^2+O(\theta^4).
 $$

This explains the extra factor $a^{-1}$ at the origin and shows that

$$
 c=\frac{65}{67}+O(a^{-1}).
 \tag{17}
$$

More usefully, direct substitution into the projective normalization yields

$$
 \boxed{
 \widehat V(ax)=
 \sigma_0\sigma_x
 \frac{e^{aS_{a,x}(t_{a,x})}}{\sqrt{2\pi aH_{a,x}}}
 \left[
 \frac{67A_{32}(q)-65A_{33}(q)}{132}
 +O(a^{-1})
 \right].
 }
 \tag{18}
$$

Its displayed amplitude is strictly positive for every $0<q<1$. Indeed, writing $q=e^{-u}$ with $u>0$, positivity is equivalent to

$$
 \frac{\sinh(67u/2)}{67}>
 \frac{\sinh(65u/2)}{65},
 $$

which follows by differentiating $\sinh(vu/2)/v$ in $v>0$. Thus global origin cancellation removes no interior exponential rate in this regime. If the two saddle signs agree, $\widehat V$ is eventually positive throughout each compact interval where the hypotheses hold.

## Repeated-root filter

Take

$$
 P(Z)=(Z-R)^N,\qquad \tau_a=N/a,\qquad
 \beta_a=\gamma+\tau_a h,\qquad A_P=(1+|R|)^N.
 \tag{19}
$$

Use the actual $\tau_a$, rather than replacing it inside finite-$a$ formulas by its limit. Away from a root, (14) becomes

$$
 S_x(t)=2\pi\gamma e^t+2\pi(\gamma-x)e^{-t}
 +\tau_a\log|Z(t)-R|,
 \qquad Z(t)=e^{4\pi h\cosh t}.
 \tag{20}
$$

For a positive-radius saddle $q<1$, its equation is

$$
 \boxed{
 x=(1-q^2)
 \left[\gamma+\tau_a h\,\frac{Z(q)}{Z(q)-R}\right],
 \qquad Z(q)=e^{2\pi h(q+q^{-1})}.
 }
 \tag{21}
$$

The expression in square brackets must be positive. A real solution alone is not sufficient for (16); positive radial curvature and full-circle dominance remain necessary.

### Stable origin for a large positive root

Suppose $R>e^{4\pi h}$. On the unit circle the sign is $(-1)^N$, and the origin has the exact real integral

$$
 D_r=\frac{(-1)^N}{\pi}\int_{-1}^1
 e^{a\phi_a(y)}
 \frac{T_r(y)-T_{r+1}(y)}{\sqrt{1-y^2}}\,dy,
 \qquad
 \phi_a(y)=4\pi\gamma y+
 \tau_a\log(R-e^{4\pi hy}).
 \tag{22}
$$

The function $\phi_a$ is strictly concave. Its unconstrained maximizer is

$$
 y_a=\frac{\log(R\gamma/\beta_a)}{4\pi h}.
 \tag{23}
$$

In particular, the explicit strict condition

$$
 \boxed{R>e^{4\pi h}\frac{\beta_a}{\gamma}}
 \tag{24}
$$

puts the maximum at $y=1$, with positive angular curvature

$$
 D_a=4\pi\left[
 \gamma-\tau_a h\frac{e^{4\pi h}}{R-e^{4\pi h}}
 \right]>0.
 \tag{25}
$$

With a fixed margin in (24), the origin hypotheses of the saddle theorem follow directly: concavity gives
$\phi_a(y)\le\phi_a(1)-\phi_a'(1)(1-y)$.
Consequently $c\to65/67$ and the normalization has bounded coefficients.

### A sufficient global interior condition

Suppose a solution $q<1$ of (21) lies on the negative branch $Z(q)<R$. Define

$$
 C=2\pi h(q+q^{-1}),\qquad
 D=2\pi h(q-q^{-1}),\qquad Z=e^C,
 \qquad K=2\pi[\gamma q+(\gamma-x)/q].
 $$

Its radial curvature is exactly

$$
 H_x=
 K-\tau_a\left[
 \frac{CZ}{R-Z}+\frac{RZD^2}{(R-Z)^2}
 \right].
 \tag{26}
$$

The two inequalities

$$
 \boxed{R\ge2Z,\qquad H_x>0}
 \tag{27}
$$

are sufficient for global dominance on this circle. More precisely,

$$
 \frac{\left|
 e^{2\pi\gamma a\zeta+2\pi(\gamma-x)a/\zeta}
 (e^{2\pi h(\zeta+\zeta^{-1})}-R)^N
 \right|}
 {e^{2\pi\gamma aq+2\pi(\gamma-x)a/q}(R-Z)^N}
 \le e^{-aH_x(1-\cos\theta)},
 \qquad \zeta=qe^{i\theta}.
 \tag{28}
$$

To prove this, put $y=1-\cos\theta$ and
$w=e^{C\cos\theta+iD\sin\theta}$. Since $R\ge2Z$,
$v(R-v)$ is increasing for $0\le v\le Z$. Therefore

$$
 \begin{aligned}
 |R-w|^2-(R-Z)^2
 &=(R-e^{C\cos\theta})^2-(R-Z)^2
   +2Re^{C\cos\theta}(1-\cos(D\sin\theta))\\
 &\le2\left[CZ(R-Z)+RZD^2\right]y.
 \end{aligned}
 \tag{29}
$$

Apply $\log(1+u)\le u$ to (29), then combine it with the base exponential's exact modulus ratio $e^{-aKy}$. This proves (28). Uniform strict curvature, compact saddle radii, and fixed parameter margins supply the other local regularity hypotheses automatically.

Under (24) and (27), the two saddle signs are both $(-1)^N$. Thus the projectively normalized function has the positive amplitude (18), independent of the parity of $N$. After normalization by $A_P$, its root-energy cost is polynomial and its interior exponential rate is

$$
 S_x(\log q)-\tau_a\log(1+R).
 \tag{30}
$$

The inequalities in (27) are sufficient, not necessary. Failure of them does not exclude a useful saddle or a separating filter.

### Origin away from the endpoint

Formula (22) also describes the regime where the origin maximum lies at a fixed interior point $y_a\in(-1,1)$. Let
$\theta_a=\arccos y_a$ and
$\Delta_r(\theta)=\cos(r\theta)-\cos((r+1)\theta)$.
At this maximum,

$$
 |\phi_a''(y_a)|=\frac{16\pi^2\gamma\beta_a}{\tau_a}
 =:\Lambda_a.
 $$

Laplace expansion gives, uniformly away from the interval endpoints,

$$
 D_r=(-1)^N
 \frac{\sqrt{2\pi}\,e^{a\phi_a(y_a)}}
 {\pi\sqrt{a\Lambda_a}\sin\theta_a}
 \left[\Delta_r(\theta_a)+O(a^{-1})\right].
 \tag{31}
$$

The conjugate contour saddles combine into the real trigonometric amplitude; there is no additional oscillatory phase in (31). Where $\Delta_{33}$ stays nonzero,

$$
 c=
 \frac{\sin(65\theta_a/2)}{\sin(67\theta_a/2)}
 +O(a^{-1}).
 \tag{32}
$$

This ratio can have poles in its leading approximation. The projective coefficient pair remains controlled, including at such points:

$$
 \left(\frac{D_{33}}L,-\frac{D_{32}}L\right)
 =(-1)^N
 \frac{(\Delta_{33}(\theta_a),-\Delta_{32}(\theta_a))}
 {|\Delta_{32}(\theta_a)|+|\Delta_{33}(\theta_a)|}
 +O(a^{-1}).
 \tag{33}
$$

The two amplitudes have no common zero in $0<\theta<\pi$, since $65$ and $67$ are coprime. Thus (33) is uniform on compact interior angle intervals without a denominator-separation assumption on either order alone. The interior saddle amplitude must then be evaluated using (13); the positivity conclusion (18) is specific to the stable endpoint-origin regime.

The limiting case $R=e^{4\pi h}$ has the same interior-origin formula, with

$$
 y_a=1+\frac{\log(\gamma/\beta_a)}{4\pi h}.
 \tag{34}
$$

Its filter vanishes at $\zeta=1$, so it does not satisfy the stable-origin hypothesis. A positive real interior saddle can fail to exist, and must not be presumed from the origin Laplace formula.

## Positive-Laurent branch and its limitation

For

$$
 0\le R\le I_0(4\pi h),
 \tag{35}
$$

the Laurent expansion

$$
 e^{2\pi h(\zeta+\zeta^{-1})}-R
 =I_0(4\pi h)-R+
 \sum_{n\ne0}I_{|n|}(4\pi h)\zeta^n
 \tag{36}
$$

has nonnegative coefficients. Its modulus on any positive-radius circle is maximized at $\theta=0$. For $0<x<\gamma$, the base exponential also has positive coefficients on both $\zeta$ and $\zeta^{-1}$, and already gives a strict Gaussian modulus gap. The logarithm of (36) is convex as a function of $\log q$, since its second derivative is the variance of the Laurent index under its positive weights.

It follows that $S_x(t)$ is strictly convex, has a unique saddle $q\in(0,1)$, and satisfies the full saddle theorem on compact interior energy intervals. The origin has the ordinary endpoint saddle, $c\to65/67$, and $\widehat V$ has positive leading amplitude.

However, this branch makes the interior phase flatter than that of the largest single window. Equation (21) gives

$$
 \gamma+\tau_a h\frac{Z(q)}{Z(q)-R}\ge\beta_a,\qquad
 q\ge\sqrt{1-x/\beta_a}.
 \tag{37}
$$

By the envelope theorem for the saddle value,

$$
 \frac{d}{dx}S_x(\log q_x)=-\frac{2\pi}{q_x}
 \ge-\frac{2\pi\sqrt{\beta_a}}{\sqrt{\beta_a-x}}
 =\frac{d}{dx}\left[4\pi\sqrt{\beta_a(\beta_a-x)}\right].
 \tag{38}
$$

Consequently, for any $0<x<t<\gamma$,

$$
 S_x(\log q_x)-S_t(\log q_t)
 \le
 4\pi\sqrt{\beta_a(\beta_a-x)}
 -4\pi\sqrt{\beta_a(\beta_a-t)}.
 \tag{39}
$$

Normalization by $A_P$ or by the origin pair adds only a common term to these exponential rates. Thus this branch cannot improve source-to-target exponential separation over the largest single window.

In the present setup, $\beta_a\to0.36$, $\kappa=0.15$, and the target is $[0.26,0.27]$, below the smallest scale. The scalar source phase is increasing up to $\kappa$: (38) bounds its derivative below by that of
$4\pi\sqrt x+4\pi\sqrt{\beta_a(\beta_a-x)}$,
which is positive there. Inequality (39) then bounds the filtered source-minus-target rate by the corresponding single-window rate, which is strictly negative on this target. Therefore the positive-Laurent branch does not produce a full-box separating witness for these parameters.

The large-root branch in (24)–(30) is different: its effective scale in (21) is smaller than $\gamma$, so it can steepen the decay in energy. Whether this overcomes the coefficient cost and the full target capacity requires a separate rate construction; the normalization and saddle theorems above do not settle it.

## Exact determinant packaging of the original window

There is a different way to obtain one shared polynomial that preserves the original, individually normalized window exactly. Let

$$
 V_c(E)=\sum_i c_i v_{B_i}(E),\qquad
 b_i=\frac{c_i}{d_{32}(4\pi B_i)d_{33}(4\pi B_i)},
 \qquad P_b(Z)=\sum_i b_iZ^i.
 \tag{40}
$$

Assume the normalizing differences are nonzero, as they are for the large scales in use. Write
$S_\zeta=\zeta+\zeta^{-1}$ and define the fixed-order determinant

$$
 \mathscr D(\zeta,\eta)
 =A_{32}(\zeta)A_{33}(\eta)
  -A_{33}(\zeta)A_{32}(\eta).
 \tag{41}
$$

For $E<\min_iB_i$, direct multiplication of the two contour representations gives

$$
 \boxed{
 V_c(E)=\frac1{(2\pi i)^2}\oint\!\oint
 e^{2\pi B_0(S_\zeta+S_\eta)-2\pi E/\zeta}
 \mathscr D(\zeta,\eta)
 P_b\!\left(e^{2\pi h(S_\zeta+S_\eta)}\right)
 \frac{d\zeta}{\zeta}\frac{d\eta}{\eta}.
 }
 \tag{42}
$$

Indeed, the numerator of a single normalized window is
$u_{32,B}(E)d_{33}(4\pi B)-u_{33,B}(E)d_{32}(4\pi B)$.
The second contour represents the origin value $d_r=u_{r,B}(0)$, so (42) follows before taking any asymptotic expansion.

The rest of the integrand is symmetric under $\zeta\leftrightarrow\eta$, while $\mathscr D$ is antisymmetric. Thus, using identical circles for the symmetrization, the energy-dependent factor in (42) can equivalently be replaced by

$$
 \frac12\left[e^{-2\pi E/\zeta}-e^{-2\pi E/\eta}\right].
 \tag{43}
$$

This form makes scalar-origin cancellation pointwise in the double integrand. The resulting identity is independent of the selected radii, so the contours can subsequently be deformed separately.

The determinant also has an exact Christoffel–Darboux factorization. Define

$$
 w_\zeta=\frac{\zeta+\zeta^{-1}}2,\qquad
 C_r(w)=U_r(w)+U_{r-1}(w),\qquad U_{-1}=0.
 $$

The elementary Laurent identity

$$
 A_r(\zeta)=(1-\zeta^{-1})C_r(w_\zeta)
 $$

and the recurrence $C_{r+1}(w)=2wC_r(w)-C_{r-1}(w)$ give

$$
 \boxed{
 \mathscr D(\zeta,\eta)=
 2(w_\eta-w_\zeta)(1-\zeta^{-1})(1-\eta^{-1})
 \sum_{k=0}^{32}C_k(w_\zeta)C_k(w_\eta).
 }
 \tag{44}
$$

To verify (44), subtract the recurrences at two arguments and telescope:

$$
 C_n(u)C_{n+1}(v)-C_{n+1}(u)C_n(v)
 =2(v-u)\sum_{k=0}^{n}C_k(u)C_k(v).
 $$

Consequently the determinant vanishes both at $\eta=\zeta$ and at $\eta=\zeta^{-1}$, as well as when either variable equals one. These cancellations are retained in (42)–(44); replacing the two normalized polynomials by an unrelated common polynomial in a single contour would not retain them.

This reparameterization also has a transparent tail norm. Uniformly for $B_i/a$ in a fixed compact positive interval, the fixed-order normalization asymptotic gives

$$
 \sum_i|c_i|e^{-4\pi B_i}
 \asymp
 a^{-3}\,
 e^{4\pi B_0}\sum_i|b_i|e^{4\pi hi}.
 \tag{45}
$$

The constants do not depend on the coefficients or their number. Thus the natural absolute-coefficient cost of the shared polynomial in (42) is
$e^{4\pi B_0}\sum_i|b_i|e^{4\pi hi}$.
It preserves the original root-energy cost up to a polynomial factor. Equations (42)–(45) are an exact representation and norm comparison; extracting a uniform multivariable saddle asymptotic in a strongly canceling regime remains a separate problem.

### Joint saddle identity

Some exact saddle identities reduce that remaining problem. Set $B_0=\gamma a$, $E=xa>0$, and, away from a polynomial root, put

$$
 Z=e^{2\pi h(S_\zeta+S_\eta)},\qquad
 G=\gamma+\frac h a\frac{ZP_b'(Z)}{P_b(Z)}.
 \tag{46}
$$

The logarithmic stationary equations of the unsymmetrized integrand (42) are

$$
 G(\zeta-\zeta^{-1})+\frac x\zeta=0,\qquad
 G(\eta-\eta^{-1})=0.
 \tag{47}
$$

Since $G=0$ is incompatible with the first equation, every finite nonzero stationary point has

$$
 \eta=\pm1,\qquad x=G(1-\zeta^2).
 \tag{48}
$$

At a real point $(\zeta,\eta)=(q,1)$ with $0<q<1$, one has $G>0$. The radial logarithmic Hessian is diagonal there. Its entries are

$$
 H_\eta=4\pi G,
 \qquad
 H_\zeta=
 4\pi Gq+
 \frac{4\pi^2h^2}{a}(q-q^{-1})^2
 Z\frac d{dZ}\left(\frac{ZP_b'(Z)}{P_b(Z)}\right).
 \tag{49}
$$

In particular, the determinant zero at $\eta=1$ must be included in any saddle evaluation. With $\eta=e^{i\theta}$, its even part is

$$
 \frac{\mathscr D(q,e^{i\theta})+
             \mathscr D(q,e^{-i\theta})}{2}
 =
 \frac{67A_{32}(q)-65A_{33}(q)}2\,\theta^2
 +O(\theta^4).
 \tag{50}
$$

The phase is exactly even in the $\eta$ angle, so its odd amplitude integrates to zero. If this saddle is uniformly nondegenerate, has positive $H_\zeta$, and dominates the full product contour with the local regularity and Gaussian gap required for Laplace expansion, then (49)–(50) give

$$
 V_c(ax)=
 \sigma\,
 \frac{e^{a\Phi_x(q,1)}}{4\pi a^2
            H_\eta^{3/2}H_\zeta^{1/2}}
 \left[67A_{32}(q)-65A_{33}(q)+O(a^{-1})\right],
 \tag{51}
$$

where

$$
 \Phi_x(q,1)=
 2\pi\gamma(q+q^{-1}+2)-\frac{2\pi x}q
 +a^{-1}\log|P_b(e^{2\pi h(q+q^{-1}+2)})|,
 $$

and $\sigma$ is the real sign of the polynomial at this saddle. The leading amplitude is positive for $0<q<1$. Formula (51) is conditional on global dominance; the stationary identity (48) alone does not establish it or exclude a competing saddle, a root-adjacent regime, or a degenerate Hessian.
