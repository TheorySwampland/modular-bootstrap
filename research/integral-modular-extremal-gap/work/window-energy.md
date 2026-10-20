# A growing genuine window family with exact ordinary moments

An explicit modification of [the switching-weight transport](window-transport.md) matches a logarithmically growing family of genuine near-null directions and restores the ordinary moments needed to remove the continued arithmetic and scalar rank terms from its direct source field. The extra ordinary constraints cost only polynomial factors. The construction uses the full signed MWK clearing measure and its prescribed unit atom.

Fix

$$
 \kappa=\frac3{20},\quad \beta=\frac9{25},\quad
 s=\frac{13}{50},\quad z=\frac{27}{100},\quad
 b=\kappa a,\quad B_0=\beta a.
 \tag{1}
$$

Set $M=\lfloor(\log a)/100\rfloor$ and fix any integer $L\ge1$. There is an explicit compensator supported in $sa<E<za$, $|J|\le b$, with

$$
 \frac{|w_J(E)|}{H_{a,J}(E)}
 \le \operatorname{poly}_{L}(a)e^{-\eta_0a},
 \qquad
 \eta_0=0.469509337589\ldots>0.468,
 \tag{2}
$$

such that its actual initialized source

$$
 \nu=-\mu_L^{\rm MWK}+\delta_{(b,0)}+w\,d\omega
 \tag{3}
$$

obeys both

$$
 \int E^{\ell/2}\,d\nu_J(E)=0
 \quad(0\le\ell\le L,\ |J|\le b)
 \tag{4}
$$

and

$$
 \int q_{m,J}(E)\,d\nu_J(E)=0
 \quad(0\le m\le M,\ |J|\le b).
 \tag{5}
$$

Here $q_m=-RG_m$, and $G_m$ is the compression to the same $\Omega_{B_0}$ of the genuine all-spin null window with parameter $B_0+m$. Thus

$$
 \boxed{\langle G_m,R_\Omega\nu\rangle=0\quad(0\le m\le M)}.
 \tag{6}
$$

The number of exact constraints is $M+L+2$ per source spin row, and the number of genuine summed near-null tests is $M+1\to\infty$. These tests obey

$$
 Q(G_m)\le\operatorname{poly}(a)
 \exp\left[-8\pi\beta a+C\sqrt{a\log a}\right]
 \quad(0\le m\le M).
 \tag{6a}
$$

All polynomial exponents and constants are uniform in $m$, every used integer spin, and $a$; they may depend on the fixed $L$. A separate fixed derivative version is given below. The present growing theorem keeps the Bessel seed order $\nu=32$ unchanged.

The subsequent [lower-window obstruction](window-family-obstruction.md) proves that this explicit transport nevertheless fails the actual inverse-energy cap: its root-energy rate is at least $8.322115084238\ldots$, above $4\pi\sqrt\beta=7.539822368615\ldots$. The same obstruction applies to the fixed derivative alternative below. The exact cancellation and box theorems remain valid; the positive Schur formula records where the surviving energy lies.

## Shifted genuine window

Use the fixed-order Bessel window $v_B$ of [correlated-energy.md](correlated-energy.md), with seed order $\nu=32$. Keep the compression domain fixed for every shift:

$$
 G_m=\mathbf1_{\Omega_{B_0}}V_{B_0+m},
 \qquad (V_B)_J(E)=v_B(E),\qquad q_m=-RG_m.
 \tag{7}
$$

Each uncompressed window is exactly null. To estimate its discarded part $W_m=V_{B_0+m}-G_m$, the region $E\ge B_0+m$ has the original oscillatory tail, with exponential factor $e^{-4\pi(B_0+m)}$. On the intervening strip $B_0\le E\le B_0+m$, the entire fixed-order Bessel quotient gives

$$
 |v_{B_0+m}(E)|
 \le\operatorname{poly}(a)
 e^{-4\pi(B_0+m)+4\pi\sqrt{(B_0+m)m}}.
 \tag{8}
$$

The power prefactor is uniform for $m\le M$: the seed order is fixed, and the apparent singularity at $E=B_0+m$ is removed by the entire quotient. The all-spin cumulative measure bound then gives weighted exterior $L^1$ and $L^2$ estimates with this rate. The identity $Q(G_m)=Q(W_m)$ and the polynomial kernel bound prove (6a). No moving-domain derivative or singular endpoint measure is used.

For the target ratio, define

$$
 f(x)=4\pi\left(\sqrt{\beta(\beta-x)}-\beta\right),\qquad
 p(x)=\partial_\beta f(x)
 =2\pi\left[\frac{2\beta-x}{\sqrt{\beta(\beta-x)}}-2\right].
 \tag{9}
$$

On the target interval,

$$
 q_{0,J}(ax)=a\,c(x)e^{af(x)}(1+O(a^{-1})),\qquad c(x)>0,
 \tag{10}
$$

$$
 h_{m,J}(x):=\frac{q_{m,J}(ax)}{q_{0,J}(ax)}
 =e^{mp(x)}\left(1+O\!\left(\frac{(M+1)^2}{a}\right)\right).
 \tag{11}
$$

These estimates are uniform for $s\le x\le z$, $m\le M$, and $|J|\le b$. Indeed, the fixed-order interior asymptotic for $v_{(\beta+m/a)a}(ax)$ has amplitude ratio $1+O(M/a)$ and exponent

$$
 a\left[f_{\beta+m/a}(x)-f_\beta(x)\right]
 =mp(x)+O(M^2/a).
 \tag{11a}
$$

The exterior correction to $q_m$ has size at most $\operatorname{poly}(a)\exp[-4\pi\beta a+C\sqrt{aM}]$ on the target; relative to $v_{B_0}$ this is $e^{-ca+o(a)}$. Thus it is absorbed in (11). On the low source,

$$
 |q_{m,J}(ax)|\le\operatorname{poly}(a)e^{af(x)}
 \quad(0<x\le\kappa,\ |J|\le ax).
 \tag{12}
$$

The additional factor from the shift in (12) is at most $e^{CM}$, hence polynomial in $a$. The function $p$ is strictly increasing on $(0,\beta)$, with $p'(x)=\pi x/[\sqrt\beta(\beta-x)^{3/2}]$. Put $y(x)=e^{p(x)}$. The fixed target obeys

$$
 [15,22]\subset y([s,z]),\qquad y(x)<24,\qquad
 \frac{dx}{dy}>\frac1{1300}\quad\text{on }y^{-1}([15,22]).
 \tag{12a}
$$

For example, $p(s)<2.7$, $p(z)=\pi$, $e^{2.7}<15$, $22<e^\pi<24$, and $p'(z)=50\pi/3<53$ prove these coarse constants. The [growing-family constant checker](window-energy-check.py) verifies them with rational bounds.

## Ordinary feature concentrated at the endpoint

Set

$$
 t_{\ell,J}(x)=
 a^{\ell+1}e^{af(z)}
 \frac{(\sqrt z-\sqrt x)^\ell}{q_{0,J}(ax)},
 \qquad 0\le\ell\le L.
 \tag{13}
$$

The factors in (13) are chosen to expose the endpoint scale; they do not change the span of the ordinary half-energy constraints. Put $u=a(z-x)$. Since $f'(z)<0$, (10) gives, for bounded $u\ge0$,

$$
 t_{\ell,J}(z-u/a)
 \longrightarrow
 c(z)^{-1}\left(\frac{u}{2\sqrt z}\right)^\ell e^{f'(z)u}.
 \tag{14}
$$

Moreover, uniformly throughout the target,

$$
 |t_{\ell,J}(x)|
 \le C_{\ell}(1+a(z-x))^\ell e^{-c_1a(z-x)}.
 \tag{15}
$$

Indeed, $\sqrt z-\sqrt x=(z-x)/(\sqrt z+\sqrt x)$, and the negative derivative $f'$ is bounded away from zero on $[s,z]$. Thus every $t_\ell$ is uniformly bounded and is concentrated in a layer of normalized width $1/a$ at the right endpoint.

Let the feature column be

$$
 F_J(x)=(h_{0,J}(x),\ldots,h_{M,J}(x),
              t_{0,J}(x),\ldots,t_{L,J}(x))^{\mathsf T},
 $$

and define its exact Gram matrix

$$
 \mathsf G_J(a)=\int_s^z F_J(x)F_J(x)^{\mathsf T}\,dx.
 \tag{16}
$$

Compare its thermal block with the exact model matrix

$$
 (\mathsf A_M)_{mn}=\int_s^z y(x)^{m+n}\,dx.
 \tag{17}
$$

The ordinary block has the uniform limit

$$
 a\,\mathsf D_{k\ell}(a)\longrightarrow
 \frac{c(z)^{-2}}{(2\sqrt z)^{k+\ell}}
 \int_0^\infty u^{k+\ell}e^{2f'(z)u}\,du
 =:\mathsf D^*_{k\ell}.
 \tag{18}
$$

This is a strictly positive polynomial moment Gram on $(0,\infty)$. Dominated convergence justifies (18), uniformly in the row; the ordinary block has the same fixed dimension for every $a$. The quantitative estimates for the full block matrix are

$$
 \|\mathsf A_{a,J}-\mathsf A_M\|
 \le C\frac{(M+1)^3 24^{2M}}a,
 \quad
 \|\mathsf C_{a,J}\|
 \le C_L\frac{\sqrt{M+1}\,24^M}{a},
 \quad
 \mathsf D_{a,J}=a^{-1}(\mathsf D^*+o(1)).
 \tag{19}
$$

The first estimate uses the relative error in (11). The second uses the endpoint concentration (15) and $|h_m|\le2\,24^M$.

Here is an explicit lower bound for the model thermal block. For a coefficient vector $c=(c_0,\ldots,c_M)$, write $P(y)=\sum c_my^m$, and expand on $[15,22]$ as

$$
 P(y)=\sum_{n=0}^M b_nP_n\!\left(\frac{2y-37}{7}\right).
 \tag{19a}
$$

The coefficient $\ell^1$ norm of the shifted Legendre polynomial is at most $17^n$. One elementary proof uses the usual three-term recurrence: these norms obey $c_n\le(78/7)c_{n-1}+c_{n-2}$, with $c_0=1$, $c_1=39/7$, and induction gives $c_n\le17^n$. Cauchy–Schwarz and Legendre orthogonality consequently give

$$
 \|c\|_2^2
 \le\frac{(M+1)^2}{7}\,17^{2M}
       \int_{15}^{22}|P(y)|^2\,dy.
 \tag{19b}
$$

Together with (12a), this proves

$$
 \lambda_{\min}(\mathsf A_M)
 \ge\frac7{1300(M+1)^2}\,17^{-2M}.
 \tag{19c}
$$

The perturbation in (19), divided by this lower bound, is at most

$$
 C(M+1)^5\frac{(17^2\cdot24^2)^M}{a}
 =C(M+1)^5\frac{166464^M}{a}\longrightarrow0,
 \tag{19d}
$$

because $\log166464<13$ and $M\le(\log a)/100$. Thus the exact thermal block has at least half the lower bound (19c). Its contribution to the ordinary Schur complement is at most

$$
 \|\mathsf C_{a,J}^{\mathsf T}
       \mathsf A_{a,J}^{-1}\mathsf C_{a,J}\|
 \le C_L(M+1)^3\frac{166464^M}{a^2}=o(a^{-1}).
 \tag{19e}
$$

The ordinary Schur complement is therefore $a^{-1}(\mathsf D^*+o(1))$. Also $\|\mathsf A_{a,J}^{-1}\|=o(a)$ and $\|\mathsf A_{a,J}^{-1}\mathsf C_{a,J}\|=o(1)$ by the same bounds. The exact block inverse proves, for all sufficiently large $a$,

$$
 \boxed{\mathsf G_J(a)>0,\qquad
         \|\mathsf G_J(a)^{-1}\|\le C_{L}a}
 \tag{20}
$$

uniformly for every source spin. This proves the claimed polynomial cost for the explicit growing family; no assumed uniform inverse of the modular kernel enters it.

## Exact augmented transport

Let $\sigma=\mu_L^{\rm MWK}-\delta_{(b,0)}$, a finite signed measure. Define the source feature column by

$$
 (b_J)_m=\int q_{m,J}(E)\,d\sigma_J(E)
 \quad(0\le m\le M),
 \tag{21}
$$

$$
 (b_J)_{M+1+\ell}
 =a^{\ell+1}e^{af(z)}
 \int(\sqrt z-\sqrt{E/a})^\ell\,d\sigma_J(E)
 \quad(0\le\ell\le L).
 \tag{22}
$$

The scalar endpoint atom is included in these integrals. For $sa<E<za$ and $|J|\le b$, put

$$
 \boxed{
 w_J(E)=\frac{\sqrt{E^2-J^2}}{a\,q_{0,J}(E)}
     F_J(E/a)^{\mathsf T}\mathsf G_J(a)^{-1}b_J.
 }
 \tag{23}
$$

Set $w=0$ elsewhere. Since $d\omega_J=dE/\sqrt{E^2-J^2}$, multiplying (23) by any exact target feature gives precisely (16). The thermal features therefore reproduce (21). The ordinary features reproduce (22), whose span is the same as $1,E^{1/2},\ldots,E^{L/2}$. This proves (4)–(5), including the scalar row. Kernel symmetry gives (6).

All source integrals are finite. The full MWK scalar numerator vanishes at least linearly at zero, while nonzero-spin reference singularities are integrable. The source remains a measure containing an atom; it is never identified with an $L^2$ density.

## Uniform source and box estimate

Write $j=J/a$ and

$$
 A_j(x)=2\pi(\sqrt{x+j}+\sqrt{x-j}),\qquad
 \Phi(x)=A_0(x)+f(x).
 \tag{24}
$$

The full MWK bounds from [window-transport.md](window-transport.md) and (12) show that the thermal entries in (21) are at most

$$
 \operatorname{poly}(a)
       e^{a[A_j(\kappa)+f(\kappa)]}.
 \tag{25}
$$

To locate the source maximum, convexity of $y\mapsto y^{-1/2}$ gives $A_j'(x)\ge A_0'(x)$, and $\Phi'(x)>0$ for $x\le\kappa<\beta/(1+\beta)$. This proves monotonicity of $A_j(x)+f(x)$ through the low source interval. The separately present scalar atom satisfies the same upper bound.

The ordinary entries in (22) obey the smaller bound

$$
 \operatorname{poly}_{L}(a)
       e^{a[A_j(\kappa)+f(z)]},
 \tag{26}
$$

because $f(z)<f(\kappa)$ and $\sqrt z-\sqrt{E/a}$ is bounded on the source. Combining (10), (15), (20), (23), and (25)–(26) gives

$$
 \frac{|w_J(at)|}{H_{a,J}(at)}
 \le\operatorname{poly}_{L}(a)
 e^{a[A_j(\kappa)-A_j(t)+f(\kappa)-f(t)]}.
 \tag{27}
$$

For every physical $|j|\le\kappa<t$, the exact spin comparison is

$$
 A_j(t)-A_j(\kappa)\ge A_0(t)-A_0(\kappa).
 \tag{28}
$$

Thus the exponent in (27) is at most $\Phi(\kappa)-\Phi(t)$. Since $\Phi$ is concave,

$$
 \eta_0=\min\{\Phi(s),\Phi(z)\}-\Phi(\kappa)
       =0.469509337589\ldots.
 \tag{29}
$$

The already executed [rational constant certificate](window-transport-check.py) gives $\Phi(\kappa)<3.799$ and $\Phi(s),\Phi(z)>4.267$, proving $\eta_0>0.468$ without reliance on decimal arithmetic. This proves (2), and hence the required box $|w|\le H_a/4$ eventually.

## Fixed derivative alternative

There is also a genuine derivative version of the same augmented construction. Keep $\Omega_{B_0}$ fixed and replace the shifted vectors in (7) by

$$
 \widetilde G_m=\mathbf1_{\Omega_{B_0}}
      \left.\partial_B^m V_B\right|_{B=B_0},
 \qquad 0\le m\le M_0\le8,
 \tag{29a}
$$

where $M_0$ is fixed. The [exact derivative calculation](window-derivative.md) proves genuine null closure, $Q(\widetilde G_m)\le\operatorname{poly}(a)e^{-8\pi\beta a}$, and target ratios $\widetilde q_m/\widetilde q_0=p(x)^m+O(a^{-1})$. The thermal Gram then converges to a fixed positive polynomial Gram on $p([s,z])$. The ordinary endpoint block (13)–(18) and the exact transport (21)–(23) apply unchanged, with the same margin $\eta_0$.

The fixed seed cannot supply unbounded derivative order: derivative $33$ contains a nonzero endpoint Dirac mass. This is why the growing theorem uses shifted genuine windows instead. No growing-order derivative asymptotic is presumed.

## Actual remaining energy

The ordinary moment identities make the direct source field arithmetic-free:

$$
 r=R_\Omega\nu=C_\Omega\nu,
 \tag{30}
$$

where $C$ is the absolutely convergent cosine-sum kernel. The continued Kloosterman-zeta term vanishes rowwise, and $L\ge1$ removes the scalar rank term. For fixed $L$, the denominator tail also has the factorial bound of [source-energy.md](source-energy.md), with $K=\lfloor L/2\rfloor$. The threshold of the source itself is $t(\nu)=0$, because it is a linear combination of row masses.

The inverse still has its full finite arithmetic sector. In the notation of [correlated-schur.md](correlated-schur.md), put

$$
 r_N=\Pi r,\quad r_D=U^*r,\quad
 x=A^{-1}r_N,\quad d=r_D-K^*x,\quad
 \eta=t(V\,d\omega).
 \tag{31}
$$

Then the actual fixed-anchor objective, including its six added anchors, is exactly

$$
 \boxed{\mathcal J_B(w)=
 \langle r_N,A^{-1}r_N\rangle+d^*S^{-1}d
 +Q(\theta)\left|6+t(x\,d\omega)+\eta S^{-1}d\right|^2.}
 \tag{32}
$$

This is the general-field Schur formula, which remains valid for the atomic source (3). The special density formula must not be substituted for it.

The following bulk estimate identifies the proposed complementary inverse condition that is now ruled out. The transport bounds above give

$$
 \|\nu\|_{\rm TV}+\|r\|_{L^2(d\omega)}
 \le\operatorname{poly}_{L}(a)e^{Ta},\qquad
 T=\Phi(\kappa)-f(z)
 =4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}
                   -\sqrt{\beta(\beta-z)}\right]
 =6.060168373654\ldots.
 \tag{33}
$$

For the first bound, the largest target factor $q_0^{-1}$ is at $z$, and all source row entropies are at most the scalar entropy. The low MWK measure has the smaller total-variation rate $4\pi\sqrt\kappa$. The second bound follows from the accepted compact-column polynomial kernel estimate, including its scalar vanishing at zero.

Let $\mathcal W_a=\operatorname{span}\{G_0,\ldots,G_M\}$, let $\Pi_\perp$ be the Hilbert projection onto its orthogonal complement, and let $\mathcal F$ be the column map with columns $G_m$. The positive thermal Gram proves that these columns are independent. Since $r\perp\mathcal W_a$, its inverse energy is exactly

$$
 \langle r,P^{-1}r\rangle
 =\langle r,\mathcal P_\perp^{-1}r\rangle,
 \quad
 \mathcal P_\perp=
 \Pi_\perp P\Pi_\perp
 -\Pi_\perp P\mathcal F
       (\mathcal F^*P\mathcal F)^{-1}
       \mathcal F^*P\Pi_\perp,
 \tag{34}
$$

where the operator is restricted to $\mathcal W_a^\perp$. This is the exact positive Schur complement, rather than only the compression $\Pi_\perp P\Pi_\perp$. Thus a sufficient bulk condition, with any fixed $\varepsilon>0$, would be

$$
 \|\mathcal P_\perp^{-1}\|
 \le\exp\left[(2.959307989923\ldots-\varepsilon)a\right],
 \qquad
 2.959307989923\ldots=2(4\pi\sqrt\beta-T).
 \tag{35}
$$

Condition (35) is false for this family. The [complementary-operator obstruction](window-family-obstruction.md) proves that the inverse norm on the left has lower rate at least $4.523893421169\ldots$. A source-specific quadratic estimate can in general be weaker than a uniform operator condition, but the same note separately proves that this particular source already exceeds the required bulk energy cap. The threshold square in (32) cannot cancel that positive bulk term.

Equations (5)–(6) give exact additional information about this particular $r$: it is globally orthogonal to a logarithmically growing family of genuine compressed windows, and this follows from the stronger rowwise identities for the source against $q_m$. No separate rowwise orthogonality of $r$ to $G_m$ is asserted, because $R$ couples the rows. These identities do not imply $d=0$, do not identify a spectral complement on which $A^{-1}$ has a smaller exponential norm, and do not bound the last square in (32). The lower-window obstruction shows that the present pointwise envelope misses every fixed smaller macroscopic window scale, preserving the original bulk lower rate. The explicit growing family, controlled target Gram, and ordinary moment cancellation are valid construction results; improving the gap requires a different compensator or a different sufficient criterion.
