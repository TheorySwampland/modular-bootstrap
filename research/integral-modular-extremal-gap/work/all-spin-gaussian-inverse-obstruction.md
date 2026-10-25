# All-spin inverse cost of the positive Gaussian target

The canonical shaped-radius Gaussian target with $n=\lfloor33a/50\rfloor$ has an actual complete nonraw inverse cost of lower limiting rate at least $8.1014197206\ldots$, above the proposed exterior reserve $7.5398223686\ldots$. The spin sum preserves the nonzero oscillating scalar saddle contribution. Two actual cold windows, at cutoffs $C$ and $C-1$, remove its oscillatory zeros and give the lower bound for every sufficiently large real charge. The threshold correction is included.

At the same degree, the [raw exterior error](positive-quadrature-raw-tail.md) has a strict exponentially small relative bound. Thus this example separates successful positive moment matching and raw cancellation from the remaining inverse obstruction. The result excludes the strict nonraw-energy criterion on every unbounded charge family for this fixed Gaussian degree schedule. It does not exclude every positive moment design, every degree schedule, or an exterior estimate using cancellations beyond that criterion. There is no new primary-gap bound.

The [entry](../ENTRY.md) was reread in full. The exact source is [positive quadrature source](positive-quadrature-source.md). The strong orthogonal-polynomial asymptotic, including its uniform small-spin version, is proved in [actual scalar Gaussian window](actual-scalar-gaussian-window.md), using the stated Bessel/Airy Riemann--Hilbert construction. Its dominant contour is [Gaussian cold saddle contour](gaussian-cold-saddle-contour.md). The present argument supplies the spin sum, the remaining-spin bound, and the full-threshold passage. These are new deductions awaiting independent review. The separate [numerical pilot](positive-quadrature-cold-pilot.md) is not an input to the proof.

## Statement and exact test

Use

$$
\lambda=4\pi,\quad L=\frac35,\quad \beta=L^2,\quad
\kappa=.15,\quad \alpha=\frac{33}{50},\quad
n=\lfloor\alpha a\rfloor,\quad C=\beta a,\quad
d=L-\frac{4\alpha}{\lambda},\quad T=\lambda L.
\tag{AGI-1}
$$

On every nonempty integer-spin row of $\Omega_C$, take the $n$-point Gaussian rule for the exact canonical measure in
$v=(\sqrt{E+J}+\sqrt{E-J})/(2\sqrt a)$.
Let $Q_a$ be their sum, let $\mu_a^{(1)}$ be the full canonical measure restricted to $\Omega_C$, and put
$\sigma_a=Q_a-\mu_a^{(1)}$.
All quadrature nodes are outside $\Omega_{\kappa a}$ eventually by the strict degree allowance in [shaped positive quadrature](shaped-positive-quadrature-gap.md).

Let $U_B$ be the actual order-$32$ unit-origin odd window. For $s=0,1$, define

$$
K_{a,s}(E,J)=-e^{\lambda(C-s)}U_{C-s}(E)\mathbf1_{E<C-s},
\qquad
\mathfrak D_{a,s}=\int K_{a,s}\,d(\mu_a^{(1)}-Q_a).
\tag{AGI-2}
$$

There are a nonzero complex constant $B_*$ and fixed complex numbers $D_*,\Xi_*$ such that, with $\delta_a=\alpha a-\lfloor\alpha a\rfloor$,

$$
\mathfrak D_{a,s}
=a e^{G a}
\left[2\operatorname{Re}
\left(B_*e^{-\delta_aD_*}e^{-s\Xi_*}e^{i\omega a}\right)+o(1)\right],
\qquad
G=8.1014197206354\ldots,\quad
\omega=-.1214120811294\ldots.
\tag{AGI-3}
$$

The error is uniform in $\delta_a\in[0,1)$ and $s\in\{0,1\}$. Moreover $\operatorname{Im}\Xi_*\in(-1,0)$, so $e^{-\Xi_*}$ is nonreal. Hence a fixed $c>0$ satisfies $\max_{s=0,1}|\mathfrak D_{a,s}|\ge c a e^{Ga}$ for all sufficiently large real $a$.
For the actual inverse and its threshold coefficient, put

$$
f_\sigma=P_C^{-1}(R\sigma_a)_{\Omega_C},\quad
z_\sigma=t(\sigma_a-f_\sigma d\omega),\quad
\mathcal E_C(\sigma_a)^2
=Q_C(f_\sigma)+|z_\sigma|^2Q(\theta_C).
\tag{AGI-4}
$$

The fixed remote anchor $\theta_C$ is the one used in the accepted shaped inverse. Then

$$
\boxed{\displaystyle
\liminf_{a\to\infty}a^{-1}\log\mathcal E_C(\sigma_a)
\ge G>T.}
\tag{AGI-5}
$$

The complete nonraw cost after including the full MWK remainder, protected unit atom, and six threshold anchors has the same lower bound. The full-band remainder and those additional terms have strict smaller rates, as already proved in the source reduction. The proof first treats $s=0$ and the exact ratio $a_n=n/\alpha$; the uniform floor and second window are added below.

## Uniform row phase and the physical continuation correction

Write $j=J/a$ and $v_0=\sqrt{|j|/2}$. The exact row weight is

$$
w_{a,j}(v)=e^{\lambda av}h_{a,j}(v),\qquad
v_0\le v\le L,\qquad
\frac Ea=v^2+\frac{j^2}{4v^2}.
\tag{AGI-6}
$$

For $|j|\le j_0=.30<2d^2$, the uniform resolvent lemma (ASG-20)--(ASG-22) gives

$$
\mathscr E_{n,a,j}(z)
=\mathcal A_j(z)e^{aW(z)}(1+O(a^{-1})),
\qquad
W(z(w))=\lambda L-2\alpha(1+w^{-1}+\log w),
\quad z(w)=L-\frac\alpha\lambda(w+2+w^{-1}).
\tag{AGI-7}
$$

The prefactor is nonzero, even and analytic in $j$ near zero. The phase is independent of $j$. The hypothesis is justified by the exact uniform limit
$h_{a,j}(v)\to[1-2e^{-2\pi v}\cosh(\pi j/v)+e^{-4\pi v}]/v$
on a common complex neighborhood of $[d,L]$, while the physical left endpoint remains a fixed distance inside the inactive region. These are the exact-weight and moving-endpoint hypotheses of the cited Riemann--Hilbert argument.

Use the entire power-series expressions for both $Hf_{32,C}$ and $f_{32,C}$ to define the analytic row function $F_{a,j}(v)$, with the same normalization as (ASG-3). Near the scalar saddles,

$$
F_{a,j}(v)=a\,\mathcal B_j(v)e^{aH_j(v)}(1+O(a^{-1})),
\qquad
H_j(v)=\lambda L\sqrt{\beta-v^2-\frac{j^2}{4v^2}},
\tag{AGI-8}
$$

where $\mathcal B_j$ is even and analytic in $j$ near zero. Its factor
$1-(1-E/(\beta a))^{32.5}$
retains the compact term. At either scalar saddle that factor is nonzero, as proved in the scalar note.

For nonzero spin, part of $v\le L$ has $E\ge C$. There $K_{a,0}=0$, whereas the analytic expression $Hf-f$ contains the continued compact term. This difference is harmless only after it is accounted for: on the physical interval $C\le E\le2C$, both continued terms are fixed-order real $J$-Bessel expressions times fixed powers of $|1-E/C|$. Their turning-point limits and their suprema are polynomial in $a$. Since $\|\sigma_a\|_{\rm TV}=e^{Ta+o(a)}$,

$$
\left|\int K_{a,0}\,d\sigma_a-
\sum_J\int F_{a,J/a}\,d\sigma_{a,J}\right|
\le e^{Ta+o(a)}.
\tag{AGI-9}
$$

For the small-spin calculation, the sum on the right may be restricted to $|J|/a\le.30$, and the same estimate holds for that restricted difference. No analytic continuation of the physical compact support is assumed.

## A spin monotonicity lemma on the dominant ellipse

Let $\Gamma$ be the ellipse $v=z(re^{i\theta})$, where $r=4.4953717160\ldots$ is the modulus of the scalar saddle. The contour lemma gives the unique conjugate maxima

$$
v_* = .3116915142962\ldots-.1510400825065\ldots i,
\qquad
W(v_*)+H_0(v_*)=G+i\omega.
\tag{AGI-10}
$$

The following elementary fact controls all the small scaled spins on this same contour:

$$
\operatorname{Re}(v^2)\ge\frac\beta6
\quad\Longrightarrow\quad
t\longmapsto
\operatorname{Re}\sqrt{\beta-v^2-\frac{t}{4v^2}}
\text{ is nonincreasing on }0\le t\le\beta^2.
\tag{AGI-11}
$$

For a proof, put $z=v^2=X+iY$, use conjugation to assume $Y>0$, and follow the square root with nonnegative real part. The derivative has sign opposite to $\operatorname{Re}[z\sqrt{\beta-z-t/(4z)}]$. This real part is positive at $t=0$. A zero would require

$$
t=4(2\beta X-3X^2+Y^2),\qquad
\operatorname{Re}\left[z^2\left(\beta-z-\frac{t}{4z}\right)\right]
=|z|^2(2X-\beta)\le0.
\tag{AGI-12}
$$

Thus a sign change requires $\beta/6\le X\le\beta/2$, where
$4(2\beta X-3X^2)\ge\beta^2$.
No change occurs before $t=\beta^2$. There is no square-root zero for nonreal $z$ in this range, since $z^2-\beta z+t/4$ has real roots. The case $Y=0$ follows by continuity. The sign is strict at the two nonreal scalar saddles for $0<t<\beta^2$.

Here (AGI-11) applies on all of $\Gamma$. In the notation (GSC-8),

$$
\operatorname{Re}(v^2)
=M^2-B^2-2MA\cos\theta+(A^2+B^2)\cos^2\theta.
\tag{AGI-13}
$$

The already established bracket $4.49<r<4.50$ gives $MA>A^2+B^2$, so the minimum is $(M-A)^2>.0609>\beta/6=.06$. Consequently every fixed range $\delta\le|j|\le.30$ has a strict action gap below $G$ on $\Gamma$. Near $j=0$, the gap is at least $c j^2$ for some fixed $c>0$ outside the two Gaussian spin neighborhoods, by (AGI-11) and the strict scalar contour maximum.

One can use the ellipse without a uniform complex extension to the moving physical endpoint. Its left real intersection is $z_0=.2471723508\ldots$, and every quadrature node lies to its right eventually. Integrating the exact Cauchy-transform difference around this ellipse gives the row quadrature error for the part of the physical measure inside it. When $v_0<z_0$, add the exact ordinary integral over $[v_0,z_0]$. This is also obtained by taking the two banks at the ellipse's real intersection and using Fubini's theorem for the Cauchy kernel. That added integral has action at most

$$
\max_{0\le v\le z_0}\{\lambda v+H_0(v)\}
=7.2282522248\ldots<G,
\tag{AGI-14}
$$

because $E(v,j)\ge av^2$ on the physical interval. The circle stays away from $v=0$, so the rational map has no pole inside the contour. This argument also covers the value of $j$ for which the moving endpoint crosses $z_0$.

## The discrete spin sum has a nonzero leading coefficient

Near either saddle,

$$
H_j(v)=H_0(v)-\mathfrak b(v)j^2+O(j^4),\qquad
\mathfrak b(v)=\frac{\lambda L}{8v^2\sqrt{\beta-v^2}},
\qquad
\mathfrak b_*:=\mathfrak b(v_*)
=10.5468268364\ldots+9.6937903967\ldots i.
\tag{AGI-15}
$$

In particular $\operatorname{Re}\mathfrak b_*>0$. Let $A_*$ be the nonzero scalar saddle coefficient in (ASG-4). For $|J|\le a^{1/2+\varepsilon}$ with any fixed sufficiently small $\varepsilon>0$, the uniform row resolvent and the ordinary local saddle expansion give the contribution of the first saddle as

$$
a^{1/2}e^{a(G+i\omega)}
A_*e^{-\mathfrak b_*J^2/a}(1+o(1)).
\tag{AGI-16}
$$

The $o(1)$ is uniform on this range; for example $\varepsilon<1/8$ controls the phase terms $a j^4$ and the mixed saddle terms. The other saddle gives its conjugate. The phase gap from (AGI-11) bounds the remaining small-spin rows by the Gaussian tail $e^{-cJ^2/a}$, or by a fixed exponential gap when $|j|$ is bounded away from zero. Their number is only polynomial in $a$.

The Riemann sum for this complex Gaussian is absolutely dominated by a real Gaussian and gives

$$
\sum_{J\in\mathbb Z}e^{-\mathfrak b_*J^2/a}
=\sqrt a\left(\sqrt{\frac\pi{\mathfrak b_*}}+o(1)\right),
\qquad
B_*=A_*\sqrt{\frac\pi{\mathfrak b_*}}\ne0.
\tag{AGI-17}
$$

Thus the discrete spin sum multiplies the scalar leading term by a nonzero Gaussian factor. It cannot cancel it. It remains to bound the rows $.30\le|j|\le\beta$; the cold test is zero on rows $|j|>\beta$.

## The remaining spin row is below the reserve

First, Gaussian weights on this fixed scaled-spin range have the elementary exponential bound

$$
\omega_{a,j,r}\le
\exp\{\lambda a v_{a,j,r}+o(a)\},
\qquad .30\le|j|\le\beta,
\tag{AGI-18}
$$

uniformly over their nodes. A proof, including the modest zero-distribution input, follows below.

For a physical cold point, write $v^2=u$ and
$q^2=\beta-u-j^2/(4u)\ge0$.
The inequality $(|j|/(2\sqrt u)-\sqrt u/2)^2\ge0$ gives
$3u/4+q^2\le\beta-|j|/2$.
Hence for $|j|\ge.30$,

$$
\begin{aligned}
(v+Lq)^2
&\le(4/3+\beta)(3u/4+q^2)\\
&\le(4/3+\beta)(\beta-.15)
=\frac{2667}{7500}=.3556<\beta.
\end{aligned}
\tag{AGI-19}
$$

The canonical density and (AGI-18), combined with the fixed-order window bound, therefore show that both its canonical integral and its positive Gaussian sum on these rows have upper rate
$\lambda\sqrt{.3556}=7.4936040194\ldots<T$.
This is an absolute bound on the two terms separately. It needs no cancellation between high-spin rows.

Here is the promised proof of (AGI-18). Uniformly for $.30\le|j|\le\beta$ and $v_0\le v\le L$, the exact hyperbolic-sine formula gives fixed constants $c_1,c_2>0$ with

$$
c_1(v-v_0)^2\le h_{a,j}(v)\le c_2.
\tag{AGI-20}
$$

For the lower bound, the positive chiral factor is uniformly away from zero; the two negative-chiral hyperbolic sines each supply a factor comparable from below to $v-v_0$, after the large exponential is removed. The remaining factors and $e^{(2A_a-\lambda a)v}$ are uniformly bounded above and below. The lengths $L-v_0$ stay in a fixed positive compact interval.

These bounds imply the weighted Bernstein--Markov comparison needed for orthogonal-polynomial extremality. One direct argument is to let $M=\max|p(v)|e^{\lambda av/2}$, restrict to an interval of fixed length $\delta$ about a maximizing point, and apply the ordinary degree-$n$ Markov inequality there. On a one-sided interval of length at least
$\delta e^{-\lambda a\delta/2}/(4n^2)$,
the polynomial remains at least half its maximizing value before weighting. Integrating (AGI-20) on that interval yields
$M\le\operatorname{poly}(n,\delta)e^{3\lambda a\delta/4}\|p\|_{L^2(w_{a,j})}$.
Letting $\delta\downarrow0$ after the charge limit gives a subexponential norm comparison, uniformly in $j$. The reverse comparison is immediate. The monic orthogonal polynomial therefore has the same weighted extremal nth-root norm as the weighted Chebyshev polynomial.

Apply the asymptotically extremal zero theorem, [Díaz Mendoza--Orive--Pijeira Cabrera, Theorem 1.1](https://doi.org/10.1016/j.jmaa.2008.05.029), after mapping each row interval affinely to $[0,1]$. Its limiting weight is the positive continuous exponential $e^{\lambda v/(2\alpha)}$. The just-proved norm comparison supplies extremality; the required pointwise nth-root condition holds by (AGI-20) away from the single endpoint. This gives the equilibrium zero distribution for the linear external field. With $\ell=v_0$ and $m_\ell=(\ell+L)/2$, its explicit density is

$$
\rho_\ell(v)=
\begin{cases}
\displaystyle\frac{\lambda}{2\pi\alpha}
\sqrt{\frac{v-d}{L-v}}\mathbf1_{[d,L]}(v),&\ell\le d,\\[6pt]
\displaystyle\frac{1+\frac{\lambda}{2\alpha}(v-m_\ell)}
{\pi\sqrt{(v-\ell)(L-v)}}\mathbf1_{[\ell,L]}(v),&\ell\ge d.
\end{cases}
\tag{AGI-21}
$$

The two formulas agree at $\ell=d$. They follow directly by taking the Cauchy transform and checking normalization and the linear-field variational condition. Their density is positive on every interior subinterval of their support. This zero convergence is uniform in the modest sense needed here: any parameter sequence $j_a$ has a convergent subsequence; the affine interval and limiting exponential weight then converge uniformly, while (AGI-20) and the norm comparison stay uniform, so the same extremal theorem applies on that subsequence.

The finite node lower bound from shaped positive quadrature gives
$v_{a,j,1}\ge\max(v_0,d-o(1))$.
Together with the weak zero convergence and the fact that all nodes are in $[v_0,L]$, this proves that the maximum gap between consecutive nodes tends to zero uniformly, and the largest node tends to $L$. Otherwise a subsequence would leave an open interval of positive equilibrium measure without zeros; the lower bound excludes a separated outlier below the equilibrium support.

Finally the Chebyshev--Markov--Stieltjes inequalities give, for every nonfinal node,

$$
\omega_{a,j,r}
\le\mu_{a,j}([v_0,v_{a,j,r+1}])
\le\operatorname{poly}(a)e^{\lambda a v_{a,j,r+1}}.
\tag{AGI-22}
$$

For the final node use the total mass and its convergence to $L$. The vanishing mesh now proves (AGI-18). No strong asymptotic at the transition $v_0=d$ is needed.

Combining this high-spin bound with (AGI-9), (AGI-14), and (AGI-17) proves (AGI-3) for $s=0$ on $a_n=n/\alpha$. The next step removes both the charge-family restriction and the oscillatory zeros.

## Two nearby windows remove the oscillatory zero

For a general large real charge, set $\alpha_a=n/a=\alpha-\delta_a/a$. The strong resolvent construction is uniform for $\alpha_a$ in a sufficiently small fixed neighborhood of $\alpha$: the active endpoints, the regular Airy and Bessel local maps, the nonzero Szegő factor, and the strict inactive variational gap all vary continuously there. The matching estimates remain $O(a^{-1})$. The contour maximum is nondegenerate and separated from its complement, so its expansion is uniform as well. On the fixed contour, Taylor expansion at constant $v$ gives

$$
aW_{\alpha_a}(v)
=aW_\alpha(v)-\delta_a\,\partial_\alpha W_\alpha(v)+O(a^{-1}),
\qquad D_*:=\partial_\alpha W_\alpha(v_*).
\tag{AGI-23}
$$

Thus the floor convention multiplies the leading coefficient by $e^{-\delta_aD_*}$, whose modulus is bounded above and below by fixed positive constants. The small-spin sum has the same factor; its analytic amplitude remains uniform and nonzero. The high-spin weighted-extremal argument and all strict action gaps also stay uniform under this $O(a^{-1})$ change of degree ratio.

Next change only the test cutoff from $C$ to $C-1$. The quadrature and its inverse are unchanged. With $b=\beta-s/a$, its phase is $\lambda\sqrt{b(b-E/a)}$. Uniformly near the dominant saddle and for the small spins,

$$
aH_{\beta-s/a,j}(v)
=aH_{\beta,j}(v)-s\,\partial_\beta H_{\beta,j}(v)+O(a^{-1}),
\qquad
\Xi_*:=\partial_\beta H_{\beta,0}(v_*)
=\frac{\lambda(2\beta-v_*^2)}{2\sqrt{\beta(\beta-v_*^2)}}.
\tag{AGI-24}
$$

The fixed-order window prefactor changes by $1+O(a^{-1})$; its normalization $e^{\lambda B}/d_{32}(\lambda B)$ is already included. Therefore the second window multiplies the leading coefficient by $e^{-\Xi_*}$.

This factor is nonreal. Put $y=\sqrt{\beta-v_*^2}$ with positive real part. Then

$$
\operatorname{Im}\Xi_*
=\frac{\lambda}{2\sqrt\beta}\operatorname{Im}y
\left(1-\frac\beta{|y|^2}\right)
=-.1792585852\ldots\in(-1,0).
\tag{AGI-25}
$$

The sign follows without a delicate decimal computation: $\operatorname{Im}y>0$ and the contour enclosure gives $|\beta-v_*^2|<\beta$. For the magnitude, $.311<\operatorname{Re}v_*<.313$ and $.150<-\operatorname{Im}v_*<.152$ give $.284<\operatorname{Re}(\beta-v_*^2)<.287$, $0<\operatorname{Im}y<.09$, and $\beta/|y|^2-1<.27$. Hence the magnitude is less than one. In particular it is not an integer multiple of $\pi$.

All earlier smaller-action estimates persist for the shifted window. Its cutoff differs by one physical energy unit; on the small added interval $C-1\le E\le C$, its continued expression is in the turning region and has at most $e^{o(a)}$ size. Thus the physical continuation correction still has rate at most $T$. The pole-free contour and spin estimates retain their strict margins. This proves the full uniform expansion (AGI-3).

Finally, for any fixed nonreal $\eta$, the real linear map $z\mapsto(\operatorname{Re}z,\operatorname{Re}(\eta z))$ is invertible. Apply this with $\eta=e^{-\Xi_*}$ and $z=B_*e^{-\delta_aD_*}e^{i\omega a}$. Its modulus is uniformly bounded below. Consequently

$$
\max_{s=0,1}|\mathfrak D_{a,s}|\ge c a e^{Ga}
\quad\text{for every sufficiently large real }a,
\tag{AGI-26}
$$

for one fixed $c>0$. The window pair therefore closes the sparse-charge loophole left by a single oscillating saddle. No phase irrationality or subsequence selection is needed.

## The actual inverse and repaired threshold

The remaining passage uses the full ordinary completion identity, not a scalar kernel model. Define the threshold-free completed seed

$$
\chi_\sigma=\sigma_a-f_\sigma d\omega-z_\sigma\theta_Cd\omega.
\tag{AGI-27}
$$

Its exact positive-energy measure in $\Omega_C$ is $\sigma_a$, and $t(\chi_\sigma)=0$. Both physical cold regions $E<C-s$ lie in $\Omega_C$. For $B=C-s$, the global odd-window identity gives

$$
\int K_{a,s}\,d\sigma_a
=e^{\lambda B}\int_{E\ge B}U_B(E)\,d(P\chi_\sigma)_J(E).
\tag{AGI-28}
$$

The normalized warm tail $e^{\lambda B}U_B\mathbf1_{E\ge B}$ has subexponential positive-form norm and polynomially weighted ordinary variation, uniformly for $B=C,C-1$, by the full-spin order-$32$ tail estimate used in [window-family redistribution](window-family-redistribution.md). Form Cauchy--Schwarz controls its pairing with $Pf_\sigma$ and $z_\sigma P\theta_C$. The direct and raw terms from $P\sigma_a$ are bounded by $e^{o(a)}\|\sigma_a\|_{\rm TV}$, using the full physical kernel estimate and that same integrable tail. Thus

$$
\max_{s=0,1}\left|\int K_{a,s}\,d\sigma_a\right|
\le e^{o(a)}\left[\|\sigma_a\|_{\rm TV}
+\sqrt{Q_C(f_\sigma)}+|z_\sigma|\sqrt{Q(\theta_C)}\right]
\le e^{o(a)}\left[\|\sigma_a\|_{\rm TV}+\sqrt2\,\mathcal E_C(\sigma_a)\right].
\tag{AGI-29}
$$

The source variation has exact rate $T<G$. Equation (AGI-26) therefore forces (AGI-5). This retains all spin rows, the actual arithmetic kernel, direct seed, remote anchor, and repaired threshold. In fact the two nonraw components are form-orthogonal because $(P\theta_C)|_{\Omega_C}=0$, so the seminorm in (AGI-4) is the actual positive-form norm of their sum.

Adding the omitted MWK remainder, unit atom, and six extra anchors cannot remove this lower bound: the triangle inequality applies to the complete nonraw map, and all three omitted costs have rates below $T$. The strict raw estimate and the strict positive quadrature gap remain valid. What fails for this explicit family is the required nonraw margin, through a full-spin oscillating cold moment that ordinary polynomial matching does not reproduce accurately enough.
