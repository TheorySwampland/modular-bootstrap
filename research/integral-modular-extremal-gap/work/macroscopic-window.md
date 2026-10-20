# Finite macroscopic cancellation on a physical-width band

Any fixed finite set of distinct macroscopic Bessel-window scales can be cancelled simultaneously, together with any fixed number of ordinary row moments, by an explicit all-spin compensator on a target band of fixed physical width. The construction uses the full MWK clearing source and its prescribed unit atom, and has a box margin greater than $a/4$ in the exponent.

The actual inverse energy nevertheless fails the sufficient cap for this explicit fixed-family Gram construction. A limiting transported profile has a nonzero Laplace transform at unlisted scales arbitrarily close to the compression scale. Those residuals give an actual root-energy rate at least $8.322115084238\ldots$, above the required $7.539822368615\ldots$.

The constructive theorem and its limitation are both proved below. The latter does not exclude a growing family, a wider changing profile, or a different compensator outside the displayed construction.

## Parameter and exact test

Fix

$$
 \kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
 s=\frac{13}{50},\qquad b=\kappa a,
 \tag{1}
$$

a positive integer $K$, an integer $L\ge1$, and distinct fixed scales

$$
 \frac3{10}\le\gamma_1<\gamma_2<\cdots<\gamma_K\le\beta.
 \tag{2}
$$

All these choices are independent of $a$. Constants below may depend on this finite list and $L$, including the separation between its scales. The target is the physical-width band

$$
 E=sa+u,\quad 0<u<1,\quad |J|\le b.
 \tag{3}
$$

For large $a$, it lies inside the earlier proportional target $sa<E<(27/100)a$ and inside $\Omega_{\beta a}$. Use the same fixed compression operator $P=P_{\Omega_{\beta a}}$ throughout. For every scale in (2), let

$$
 G_i=\mathbf1_{\Omega_{\beta a}}V_{\gamma_i a},
 \qquad q_i=-RG_i,
 \tag{4}
$$

where $V_B$ is the genuine all-spin null window of fixed Bessel seed order $32$. The [lower-window proof](window-family-obstruction.md) gives

$$
 Q(G_i)\le\operatorname{poly}(a)e^{-8\pi\gamma_i a},
 \qquad
 q_{i,J}(E)=v_{\gamma_i a}(E)
                  +\operatorname{poly}(a)\sqrt E\,e^{-4\pi\gamma_i a}
 \tag{5}
$$

as an absolute error bound on the compact source and target. This also holds at $\gamma_i=\beta$, by the original window-tail estimate.

Define

$$
 f_\gamma(x)=4\pi\left[\sqrt{\gamma(\gamma-x)}-\gamma\right],
 \quad
 A_j(x)=2\pi(\sqrt{x+j}+\sqrt{x-j}),
 \quad
 \Phi_\gamma(x)=A_0(x)+f_\gamma(x).
 \tag{6}
$$

The positive interior asymptotic and (5) imply, uniformly for all used integer spins,

$$
 q_{i,J}(sa)
 =a\,c_{\gamma_i}(s)e^{af_{\gamma_i}(s)}
                  (1+O(a^{-1}))>0,
 \qquad c_{\gamma_i}(s)>0,
 \tag{7}
$$

$$
 h_{i,a,J}(u):=\frac{q_{i,J}(sa+u)}{q_{i,J}(sa)}
 =e^{\lambda_i u}+O(a^{-1}),
 \quad
 \lambda_i=f_{\gamma_i}'(s)
 =-2\pi\sqrt{\frac{\gamma_i}{\gamma_i-s}}.
 \tag{8}
$$

The error in (8) is uniform on $0\le u\le1$. The $\lambda_i$ are distinct and nonzero. Indeed, $\lambda_\gamma$ is strictly increasing in $\gamma>s$. Taylor expansion of the fixed-order Bessel phase proves (8); the exterior correction in (5) has a strict exponential deficit there.

## Ordinary feature and limiting Gram

Define the global ordinary features

$$
 p_{\ell,a}(E)
 =\left[2\sqrt s\,a\left(\sqrt{E/a}-\sqrt s\right)\right]^\ell,
 \qquad 0\le\ell\le L,
 \tag{9}
$$

with $p_{0,a}=1$. Their span is exactly that of $1,E^{1/2},\ldots,E^{L/2}$. On the target,

$$
 p_{\ell,a}(sa+u)
 =\left(\frac{2\sqrt s\,u}
               {\sqrt{s+u/a}+\sqrt s}\right)^\ell
 =u^\ell+O_L(a^{-1}).
 \tag{10}
$$

Let

$$
 F_{a,J}(u)=
 (h_{1,a,J}(u),\ldots,h_{K,a,J}(u),
       p_{0,a}(sa+u),\ldots,p_{L,a}(sa+u))^{\mathsf T},
 \tag{11}
$$

$$
 F_\infty(u)=
 (e^{\lambda_1u},\ldots,e^{\lambda_Ku},1,u,\ldots,u^L)^{\mathsf T},
 \quad
 \mathsf G_{a,J}=\int_0^1F_{a,J}F_{a,J}^{\mathsf T}\,du,
 \quad
 \mathsf G_\infty=\int_0^1F_\infty F_\infty^{\mathsf T}\,du.
 \tag{12}
$$

The limiting Gram is positive definite. If a linear combination of its features vanishes on an interval, analyticity makes it identically zero. Applying $D^{L+1}$ removes the polynomial, leaving a sum of distinct nonzero exponentials. Evaluating its first $K$ derivatives at zero gives an invertible Vandermonde system, so every exponential coefficient vanishes. The polynomial then vanishes as well.

Consequently, with $m_*=\lambda_{\min}(\mathsf G_\infty)>0$, (8) and (10) give

$$
 \sup_{|J|\le b}\|\mathsf G_{a,J}-\mathsf G_\infty\|
 =O(a^{-1}),
 \qquad
 \mathsf G_{a,J}>0,\qquad
 \|\mathsf G_{a,J}^{-1}\|\le2/m_*
 \tag{13}
$$

for all sufficiently large $a$. This is a uniform statement in the physical spin rows for a fixed finite family; it is not a bound uniform as the number of scales grows or their separation shrinks.

## Exact simultaneous transport

Use the finite signed measure

$$
 \sigma=\mu_L^{\rm MWK}-\delta_{(b,0)}.
 \tag{14}
$$

Its endpoint atom is kept inside every source integral. Define a source column of dimension $K+L+1$ in each used spin row by

$$
 (b_{a,J})_i
 =\int\frac{q_{i,J}(E)}{q_{i,J}(sa)}\,d\sigma_J(E)
 \quad(1\le i\le K),
 \tag{15}
$$

$$
 (b_{a,J})_{K+1+\ell}
 =\int p_{\ell,a}(E)\,d\sigma_J(E)
 \quad(0\le\ell\le L).
 \tag{16}
$$

For $E=sa+u$ in (3), set

$$
 \boxed{
 w_J(E)=\sqrt{E^2-J^2}\,
       F_{a,J}(u)^{\mathsf T}\mathsf G_{a,J}^{-1}b_{a,J},
 }
 \tag{17}
$$

and set $w=0$ elsewhere. The absence of a factor $1/a$ in (17) is intentional: the target coordinate has $dE=du$. Since $d\omega_J=dE/\sqrt{E^2-J^2}$, the Gram identity gives exactly

$$
 \int q_{i,J}\,d\nu_J=0
 \quad(1\le i\le K),
 \qquad
 \int E^{\ell/2}\,d\nu_J=0
 \quad(0\le\ell\le L),
 \quad
 \nu=-\sigma+w\,d\omega.
 \tag{18}
$$

These are rowwise identities for the source. Kernel symmetry then gives genuine global inverse-energy cancellations

$$
 \boxed{\langle G_i,R_\Omega\nu\rangle=0
                   \quad(1\le i\le K).}
 \tag{19}
$$

As before, the ordinary row masses remove the continued arithmetic part of the direct field, and the scalar square-root moment removes its rank term. Thus $R_\Omega\nu=C_\Omega\nu$ for the absolutely convergent cosine kernel, and $t(\nu)=0$. The inverse operator itself retains its full arithmetic sector. None of these formulas identifies the atomic source with an $L^2$ density.

## Uniform box margin

Put

$$
 C_\gamma=f_\gamma(\kappa)-f_\gamma(s)>0.
 \tag{20}
$$

The function $C_\gamma$ is strictly decreasing for $\gamma>s$: the derivative $\partial_\gamma f_\gamma(x)$ is strictly increasing in $x>0$, so its value at $\kappa$ is smaller than its value at $s$.

For each $i$, the full MWK row estimate and (7) give

$$
 |(b_{a,J})_i|
 \le\operatorname{poly}(a)
       e^{a[A_j(\kappa)+C_{\gamma_i}]},
 \qquad j=J/a.
 \tag{21}
$$

To locate the source maximum, $A_j'(x)\ge A_0'(x)$ and $\kappa<\gamma_i/(1+\gamma_i)$ imply that $A_j(x)+f_{\gamma_i}(x)$ is increasing through the low source interval. The signed MWK remainder and the prescribed atom obey the same absolute upper bound. All reference-measure edge singularities are integrable; the scalar MWK numerator vanishes at zero. The ordinary columns satisfy

$$
 |(b_{a,J})_{K+1+\ell}|
 \le\operatorname{poly}_L(a)e^{aA_j(\kappa)},
 \tag{22}
$$

because $p_{\ell,a}=O_L(a^\ell)$ on the source. Therefore the smallest scale $\gamma_1$ controls every source column. Equations (13), (17), and boundedness of the target features give

$$
 |w_J(sa+u)|
 \le\operatorname{poly}_L(a)
            e^{a[A_j(\kappa)+C_{\gamma_1}]}.
 \tag{23}
$$

The target box has exponent $A_j(s+u/a)\ge A_j(s)$. The spin comparison

$$
 A_j(s)-A_j(\kappa)\ge A_0(s)-A_0(\kappa)
 \tag{24}
$$

then proves

$$
 \boxed{
 \sup_{E,J}\frac{|w_J(E)|}{H_{a,J}(E)}
 \le\operatorname{poly}_L(a)e^{-\eta_1a},
 \qquad
 \eta_1=\Phi_{\gamma_1}(s)-\Phi_{\gamma_1}(\kappa)>\frac14.
 }
 \tag{25}
$$

The last inequality holds for every $\gamma_1\ge3/10$: the surplus is strictly increasing in $\gamma$, and [the exact rational certificate](window-family-obstruction-check.py) already proves its value at $3/10$ exceeds $1/4$. This proves $|w|\le H_a/4$ eventually. In particular, the construction works simultaneously for every fixed finite set in the interval requested above the individual energy threshold $\gamma_E=0.300537133206\ldots$, and also permits the slightly lower endpoint $3/10$.

## Limiting transported profile

The same finite-dimensional structure identifies a residual obstruction. This section concerns precisely (17), not arbitrary compensators satisfying the cancellations (18).

Let

$$
 B_a=\sum_{|J|\le b}(b_{a,J})_1,\qquad
 d_1=A_0(\kappa)+C_{\gamma_1}.
 \tag{26}
$$

The full source asymptotic implies

$$
 B_a>0,\quad
 \frac{\log B_a}{a}\longrightarrow d_1,\qquad
 \sum_{|J|\le b}|(b_{a,J})_1|=(1+o(1))B_a.
 \tag{27}
$$

Here is why the absolute statement in (27) does not require individual spin prefactors. On a fixed neighborhood of the low-source endpoint, the denominator-one MWK measure is positive, and $q_{1,J}/q_{1,J}(sa)$ is uniformly positive. The scalar row supplies the rate $d_1$ there. Outside that neighborhood, the source phase has a strict deficit. The full MWK remainder, the unit atom, and the exterior correction to $q_1$ have strictly smaller total absolute rates, by the same estimates that prove the full-source statement in [window-family-obstruction.md](window-family-obstruction.md). Thus the sum of all negative row contributions is exponentially smaller than $B_a$. The row-dependent normalization in (7) is positive and differs from the common leading normalization by a uniform relative error, so it preserves these conclusions.

For every other thermal column, (21), strict monotonicity of $C_\gamma$, and (27) give

$$
 \frac{\sum_J|(b_{a,J})_i|}{B_a}\longrightarrow0
 \quad(i>1)
 \tag{28}
$$

exponentially. The same holds for every ordinary column, by (22) and $C_{\gamma_1}>0$.

Define the aggregate transported density with respect to physical energy by

$$
 \mathcal W_a(u)=
 \sum_{|J|\le b}
 \frac{w_J(sa+u)}{\sqrt{(sa+u)^2-J^2}},
 \qquad
 \Psi_1(u)=F_\infty(u)^{\mathsf T}\mathsf G_\infty^{-1}e_1.
 \tag{29}
$$

Uniform convergence of $F_{a,J}^{\mathsf T}\mathsf G_{a,J}^{-1}$, together with (27)–(28), proves

$$
 \boxed{\frac{\mathcal W_a(u)}{B_a}
                   \longrightarrow\Psi_1(u)
       \quad\text{uniformly on }[0,1].}
 \tag{30}
$$

Indeed, the uniform matrix error is $O(a^{-1})$, while the sum of the source-column norms is $O(B_a)$. The same estimates give $\sum_J\int|w_J|\,d\omega_J=O(B_a)$.

The limiting cardinal profile has the exact identities

$$
 \int_0^1e^{\lambda_i u}\Psi_1(u)\,du=\delta_{i1},
 \qquad
 \int_0^1u^\ell\Psi_1(u)\,du=0
 \quad(0\le\ell\le L).
 \tag{31}
$$

In particular, its Laplace transform

$$
 \mathscr L_1(\lambda)=\int_0^1e^{\lambda u}\Psi_1(u)\,du
 \tag{32}
$$

is entire and not identically zero, because $\mathscr L_1(\lambda_1)=1$. Its zeros are isolated.

## Residual at an unlisted larger scale

Assume first that $\gamma_1<\beta$. For any fixed unlisted

$$
 \gamma_1<\gamma<\beta,\qquad
 \mathscr L_1(\lambda_\gamma)\ne0,
 \tag{33}
$$

form the same-domain test $G_\gamma=\mathbf1_{\Omega_{\beta a}}V_{\gamma a}$ and $q_\gamma=-RG_\gamma$. Equations (5), (8), and (30) imply the exact asymptotic

$$
 \frac{\displaystyle\int q_\gamma w\,d\omega}
      {v_{\gamma a}(sa)B_a}
 \longrightarrow\mathscr L_1(\lambda_\gamma).
 \tag{34}
$$

For the exterior correction in this statement, its absolute contribution is at most $\operatorname{poly}(a)e^{-4\pi\gamma a}B_a$, while the denominator in (34) has rate $f_\gamma(s)+d_1$. The deficit is $4\pi\sqrt{\gamma(\gamma-s)}>0$. The spin-independent window term reduces directly to (30). Thus no unproved spin-sign cancellation enters (34).

The transported overlap has rate $d_1+f_\gamma(s)$. The direct full-source overlap has rate $A_0(\kappa)+f_\gamma(\kappa)$, smaller by

$$
 C_{\gamma_1}-C_\gamma>0.
 \tag{35}
$$

It follows that the actual initialized source obeys

$$
 \lim_{a\to\infty}\frac1a
 \log|\langle G_\gamma,R_\Omega\nu\rangle|
 =d_1+f_\gamma(s).
 \tag{36}
$$

Using $Q(G_\gamma)\le\operatorname{poly}(a)e^{-8\pi\gamma a}$ in energy Cauchy–Schwarz gives

$$
 \liminf_{a\to\infty}\frac1a\log\sqrt{\mathcal J_{\beta a}(w)}
 \ge d_1+4\pi\sqrt{\gamma(\gamma-s)}.
 \tag{37}
$$

The fixed threshold-anchor contribution is nonnegative, so the full objective has the same lower bound as its bulk term.

Since $\mathscr L_1$ is nonzero and entire, scales satisfying (33) occur arbitrarily close to $\beta$. Taking the supremum of (37), with the same compensator, operator, and anchor, gives

$$
 \boxed{
 \liminf_{a\to\infty}\frac1a\log\sqrt{\mathcal J_{\beta a}(w)}
 \ge A_0(\kappa)+C_{\gamma_1}
                         +4\pi\sqrt{\beta(\beta-s)}
 >8.322115084238\ldots
 >4\pi\sqrt\beta.
 }
 \tag{38}
$$

The first strict inequality follows from $\gamma_1<\beta$ and $C_{\gamma_1}>C_\beta$, because

$$
 A_0(\kappa)+C_\beta+4\pi\sqrt{\beta(\beta-s)}
 =4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right].
 \tag{39}
$$

If $\gamma_1=\beta$, distinctness forces the singleton family $\{\beta\}$. There is no larger scale below $\beta$. Instead, (23) satisfies the envelope of the earlier lower-window obstruction: on $E=sa+u$, $f_\beta(E/a)\le f_\beta(s)$. Every fixed $\gamma<\beta$ sufficiently close to $\beta$ then retains a source-dominated overlap. Letting $\gamma\uparrow\beta$ gives the non-strict lower bound (39), which still exceeds the cap.

Thus this explicit fixed-family physical-width construction proves simultaneous finite macroscopic cancellation with ordinary moment restoration and a strict box reserve, but it does not reduce the actual inverse energy. Its limiting profile leaves unlisted window scales visible. Growing the number of constraints or changing the physical profile with $a$ would require a new uniform argument; neither conclusion is supplied by the fixed Gram theorem.
