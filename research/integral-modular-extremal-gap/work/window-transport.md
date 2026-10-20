# A bounded transport adapted to the actual window test

The Bessel witness that rejects ordinary Legendre transport can be cancelled exactly by another explicit all-spin transport. The new transport uses the actual dual function $-(RF_B)_J(E)$ as its weight and matches linearly many weighted moments in every source spin row. It handles the full MWK clearing measure and the prescribed unit atom together.

Fix

$$
 \kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
 s=\frac{13}{50},\qquad z=\frac{27}{100},\qquad
 b=\kappa a,\quad B=\beta a,\quad N=\lfloor a/10\rfloor.
 \tag{1}
$$

There is an explicit real compensator $w$, supported in $sa<E<za$ and $|J|\le b$, such that

$$
 |w_J(E)|\le\operatorname{poly}(a)e^{-\eta a}H_{a,J}(E),
 \qquad
 \eta=0.086692490456\ldots>0.0851,
 \tag{2}
$$

and the actual initialized source

$$
 \nu_w=-\mu_L^{\rm MWK}+\delta_{(b,0)}+w\,d\omega
 \tag{3}
$$

satisfies

$$
 \int q_J(E)(E/a)^k\,d(\nu_w)_J(E)=0
 \quad
 (|J|\le b,\ 0\le k\le N),
 \qquad
 \boxed{\langle F_B,R_\Omega\nu_w\rangle=0}.
 \tag{4}
$$

Here $F_B$ is the compressed all-spin Bessel window from [correlated-energy.md](correlated-energy.md), and $q=-RF_B$ is defined precisely below. In particular, $|w|\le H_a/4$ for all sufficiently large $a$. The strict constants in (2) are certified by [window-transport-check.py](window-transport-check.py).

Equation (4) removes the exact inverse-energy test used against the ordinary transport. It does not bound the full inverse energy or the threshold-anchor term. The new weighted moments also do not imply vanishing ordinary row masses or the scalar square-root moment, so the arithmetic cancellations established for the ordinary transport do not carry over.

The subsequent [growing genuine-window transport](window-energy.md) replaces these polynomial tests by $\lfloor\log(a)/100\rfloor+1$ actual near-null windows, restores every ordinary half-energy moment up to any fixed order, and retains a certified box margin above $0.468a$. That different transport is now [ruled out by a smaller macroscopic window](window-family-obstruction.md), with an actual root-energy lower rate $8.322115084238\ldots$. The full energy of the linear-degree polynomial transport in the present note remains open; its pointwise envelope has an additional exponential degree cost, so that later obstruction is not automatically a theorem about it.

## Actual dual weight

Use the fixed-order window $v_B$ and the exact all-spin null vector

$$
 (V_B)_J(E)=v_B(E),\qquad
 (I+R)V_B=0,\qquad
 F_B=\mathbf1_{\Omega_B}V_B,\qquad
 W_B=\mathbf1_{\Omega_B^c}V_B.
 \tag{5}
$$

The [explicit-window proof](../../modular-bootstrap-kappa-bound/output/inverse-rate.md) establishes the null identity and the absolute exterior bound

$$
 \sum_J\int_{\Omega_B^c}(1+E)|v_B(E)|\,d\omega_J(E)
 \le\operatorname{poly}(a)e^{-4\pi\beta a}.
 \tag{6}
$$

Define, on every physical row,

$$
 q_J(E):=-(RF_B)_J(E)
       =v_B(E)+(RW_B)_J(E).
 \tag{7}
$$

The second identity is exact. Kernel symmetry and the accepted bound for a compact input column imply, uniformly for $0<E\le za$ and physical $J$,

$$
 |(RW_B)_J(E)|
 \le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\beta a}.
 \tag{8}
$$

For example, symmetry lets the compact variable $E$ be the input of the bound $|R_{jJ}(e,E)|\le C(1+\log C_0)\sqrt{eE}$ with $C_0=\max(2,za)$; (6) then bounds the exterior integral. This also proves the required vanishing at the scalar origin.

Put

$$
 f_\beta(x)=4\pi\left(\sqrt{\beta(\beta-x)}-\beta\right).
 \tag{9}
$$

The positive fixed-order Bessel asymptotic is uniform on $s\le x\le z$ and gives

$$
 v_B(ax)=a\,c_\beta(x)e^{af_\beta(x)}
          (1+O(a^{-1})),
 \qquad \min_{[s,z]}c_\beta>0.
 \tag{10}
$$

Consequently

$$
 \sup_{\substack{s\le E/a\le z\\ |J|\le b}}
 \left|\frac{q_J(E)}{v_B(E)}-1\right|
 \le\operatorname{poly}(a)
       e^{-4\pi\sqrt{\beta(\beta-z)}\,a}
 =\operatorname{poly}(a)e^{-18\pi a/25}.
 \tag{11}
$$

In particular, every target weight $q_J(E)$ is strictly positive for large $a$, uniformly in the used spin rows. On the entire low source interval the uniform absolute Bessel estimate and (8) give

$$
 |q_J(ax)|\le\operatorname{poly}(a)e^{af_\beta(x)}
 \quad(0<x\le\kappa,\ |J|\le ax).
 \tag{12}
$$

Here it suffices that $f_\beta(x)>-4\pi\beta$ on $[0,\kappa]$; no relative estimate near the zero of $v_B$ at the scalar origin is needed.

## Exact weighted transport

Let the signed source to be transported be

$$
 \sigma=\mu_L^{\rm MWK}-\delta_{(b,0)}.
 \tag{13}
$$

The continuous MWK part includes its full arithmetic remainder and excludes the separately handled scalar threshold. Define

$$
 \xi(E)=\frac{2E/a-s-z}{z-s},\qquad
 K_N(u,v)=\sum_{n=0}^N\frac{2n+1}{2}P_n(u)P_n(v).
 \tag{14}
$$

For $|J|\le b$ and $sa<E<za$, set

$$
 \boxed{
 w_J(E)=
 \frac{2\sqrt{E^2-J^2}}{a(z-s)q_J(E)}
 \int_{|J|}^{b}
 K_N\bigl(\xi(E),\xi(y)\bigr)q_J(y)\,d\sigma_J(y).
 }
 \tag{15}
$$

The integral includes the scalar atom at its endpoint. Set $w_J=0$ elsewhere. At $J=0$, the factor $\sqrt{E^2-J^2}=E$ gives the same formula with $d\omega_0=dE/E$. All target rows stay a fixed distance from their physical edge because $s>\kappa$.

For every polynomial $p$ of degree at most $N$, Legendre reproduction and $\xi'(E)=2/[a(z-s)]$ give exactly

$$
 \begin{aligned}
 \int_{sa}^{za}q_J(E)p(E/a)w_J(E)\,d\omega_J(E)
 &=\int_{|J|}^{b}q_J(y)
 \left[\int_{-1}^{1}
 K_N(u,\xi(y))p\!\left(\frac{s+z+(z-s)u}{2}\right)\,du\right]
 d\sigma_J(y)\\
 &=\int_{|J|}^{b}q_J(y)p(y/a)\,d\sigma_J(y).
 \end{aligned}
 \tag{16}
$$

This proves all rowwise moment identities in (4). Symmetry and $q=-RF_B$ then give

$$
 \langle F_B,R_\Omega\nu_w\rangle
 =\langle RF_B,\nu_w\rangle
 =-\sum_{|J|\le b}\int q_J(E)\,d(\nu_w)_J(E)=0.
 \tag{17}
$$

All measures in this pairing are supported in a finite band. The scalar MWK estimate below, the scalar vanishing of the kernel, and the integrable nonzero-spin reference singularities justify the integrals and the interchange. No globally growing MWK measure is paired with $R$.

## Full source bound

Write $j=J/a$ and

$$
 A_j(x)=2\pi\left(\sqrt{x+j}+\sqrt{x-j}\right),\qquad
 g(x)=\operatorname{arcosh}\frac{s+z-2x}{z-s}.
 \tag{18}
$$

For $0\le x\le\kappa$, one has $\xi(ax)=-\cosh g(x)<-1$. The elementary Legendre bound therefore yields

$$
 |K_N(\xi(E),\xi(y))|
 \le\frac{(N+1)^2}{2}e^{Ng(y/a)}
 \quad(sa\le E\le za,\ 0<y\le b).
 \tag{19}
$$

The exact denominator-one density obeys a polynomial-times-$e^{aA_j(x)}$ upper bound. The accepted full MWK remainder obeys

$$
 |\rho^{\rm rem}_{a,J}(E)|
 \le CaE\,e^{2\pi\sqrt{aE}}.
 \tag{20}
$$

Its exponential rate is no larger than $A_j(x)$ because $2\pi\sqrt x\le A_j(x)$ for every physical $|j|\le x$. For a nonzero row,

$$
 \int_{|J|}^{b}d\omega_J
 =\operatorname{arcosh}(b/|J|)
 \le\log(2b),
 \tag{21}
$$

so the spin-edge singularity contributes only a uniform polynomial factor. In the scalar row the accepted estimate

$$
 |\rho^{\rm MWK}_{a,0}(E)|
 \le CaE\,e^{4\pi\sqrt{aE}}
 \tag{22}
$$

removes the $1/E$ reference singularity directly. The scalar atom contributes at rate $f_\beta(\kappa)+g(\kappa)/10$, below the bound that also includes $A_0(\kappa)$.

Combining (12), (19)–(22), and $N/a\le1/10$ proves uniformly in every used integer row

$$
 \int |q_J(y)|e^{Ng(y/a)}\,d|\sigma_J|(y)
 \le\operatorname{poly}(a)
 \exp\left[
 a\sup_{|j|\le x\le\kappa}
 \left(A_j(x)+f_\beta(x)+\frac{g(x)}{10}\right)
 \right].
 \tag{23}
$$

This estimate uses the full signed source in (13), without an omitted remainder or atom.

## Uniform box margin

The canonical box is

$$
 H_{a,J}(E)=
 \epsilon(a+E+1)^{-10}e^{aA_j(E/a)}.
 \tag{24}
$$

For $t>x\ge|j|$, its entropy gain satisfies

$$
 A_j(t)-A_j(x)\ge A_0(t)-A_0(x).
 \tag{25}
$$

Indeed, for $j\ge0$,

$$
 \partial_jA_j(x)
 =\pi\left((x+j)^{-1/2}-(x-j)^{-1/2}\right)\le0,
$$

and the absolute value of this derivative decreases as $x$ increases. Thus the $j$-derivative of the left side of (25) is nonnegative; evenness handles negative $j$, and continuity handles the spin edge.

Set

$$
 \Phi(x)=A_0(x)+f_\beta(x)
 =4\pi\left(\sqrt x+\sqrt{\beta(\beta-x)}-\beta\right).
 \tag{26}
$$

Equations (10)–(12), (15), (23), and (25) give

$$
 \frac{|w_J(at)|}{H_{a,J}(at)}
 \le\operatorname{poly}(a)
 \exp\left\{
 a\left[
 \sup_{0\le x\le\kappa}\left(\Phi(x)+\frac{g(x)}{10}\right)
 -\Phi(t)\right]\right\}
 \quad(s\le t\le z).
 \tag{27}
$$

The source phase is strictly increasing. In fact,

$$
 \frac{d}{dx}\left(\Phi(x)+\frac{g(x)}{10}\right)
 =\frac{2\pi}{\sqrt x}
 -\frac{2\pi\sqrt\beta}{\sqrt{\beta-x}}
 -\frac1{10\sqrt{(s-x)(z-x)}}
 >\frac{7\pi}{3}-\frac{10}{11}>0
 \tag{28}
$$

for $0<x\le\kappa$. Here $\sqrt\kappa<2/5$, $\sqrt{\beta-\kappa}>9/20$, and $\sqrt{(s-\kappa)(z-\kappa)}>11/100$. Meanwhile, $\Phi$ is strictly concave on $(0,\beta)$, so its minimum on $[s,z]$ is attained at an endpoint. It follows that (27) has exponent at most $-\eta a$, where

$$
 \begin{aligned}
 \eta
 &=\min\{\Phi(s),\Phi(z)\}
   -\Phi(\kappa)-\frac{g(\kappa)}{10}\\
 &=4.267731000658\ldots-4.181038510202\ldots\\
 &=0.086692490456\ldots.
 \end{aligned}
 \tag{29}
$$

The strict rational certificate uses only

$$
 g(\kappa)=\operatorname{arcosh}23<3.829,\qquad
 \Phi(\kappa)<3.799,\qquad
 \Phi(s)>4.267,\qquad\Phi(z)>4.267,
 \tag{30}
$$

which imply $\eta>0.0851$. This proves (2) with one uniform polynomial prefactor for all source rows.

## Scope of the cancellation

The compensator matches $N+1$ weighted moments in each of $2\lfloor b\rfloor+1$ rows. Its zeroth moments cancel the actual dual projection (17), including the full MWK remainder and the unit atom. This establishes more than matching the uncompressed thermal weight $v_B$ approximately.

Only the summed zeroth identity has been identified here with the actual Bessel inverse-energy test. The higher rowwise weighted moments have not been identified with a complete family of near-null vectors. Their number alone supplies no bound on $\langle R_\Omega\nu_w,P^{-1}R_\Omega\nu_w\rangle$.

In particular, $q_J$ is not constant and depends on the row. Equations (16) do not imply $\int d(\nu_w)_J=0$ or $\int\sqrt E\,d(\nu_w)_0=0$. The continued Kloosterman-zeta contribution, scalar rank contribution, and repaired threshold must therefore remain in any subsequent exact source calculation. The new transport resolves this one explicit witness obstruction; simultaneous control of the remaining inverse-energy directions and the fixed threshold anchor remains open.
