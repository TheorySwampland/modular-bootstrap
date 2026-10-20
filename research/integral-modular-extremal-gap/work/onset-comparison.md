# Uniform onset and actual rounding capacity

A compact smoothing kernel chosen with the charge gives a uniform bound for the actual vacuum-free residual. Its polynomial density constant is at most $\exp(Ca/T)$, and its canonical positive tail begins by energy $Ca/T^2$. The constants depend on a fixed proportional input gap, but not on the admissible input spectrum. Exact completion of the thin edge replacement and exact clearance of a smaller gap preserve this onset scale.

The nonlinear comparison also improves. Curvature is exponentially small at the high-energy correction nodes in the anisotropic trace norm. If the usable nodes begin at the desired shaped cutoff, pure cumulative rounding fits the correction neighborhood whenever

$$
\kappa<\frac{1+2\sqrt2}{8}\theta^2.
$$

The coefficient is approximately $0.478553$, replacing $0.208027$ in the earlier estimate using a global curvature constant.

These improvements do not close the onset problem. The proved cutoff $Ca/T^2$ is much later than the desired $\kappa a$. An actual first-crossing test shows why this delay cannot be paid by arbitrary bounded-CDF rounding error: even using the full raw motion weights, a nonnegligible low-energy rounding discrepancy can exceed the capacity of a late-only local correction chart. The finite prefix must supply earlier correction nodes, have suitably small actual rounding discrepancy, or be made integral by a different construction.

The [entry](../ENTRY.md) was reread in full. The `polar_lift` helper supplied the adapted kernel, uniform residual estimate, and the necessary lower bound on the residual constant. The exact completion used below is proved in [gap-preserving smoothing](gap-preserving-smoothing.md). The weighted-curvature estimate and actual-CDF obstruction are new deductions. Only the present note was written in this branch. No numerical experiment or independent review was performed.

## Uniform input convention

Fix $\kappa_0>0$. Let $\nu$ be any admissible discrete positive real primary spectrum at charge parameter $a$, with

$$
g(\nu)\ge\kappa_0a.
\tag{1}
$$

Its exact canonical vacuum has multiplicity one. Write $R_a$ for the accepted canonical MWK primary measure, including its scalar threshold. Let

$$
D=F_\nu-M_a,\qquad H=D-c\Theta_1
\tag{2}
$$

be the vacuum-free residual and its square-integrable threshold subtraction from [Gevrey boost](gevrey-boost.md). The Narain coefficient $c$ is fixed by the canonical threshold; it is not an adjustable new vacuum.

Throughout $0<T\le T_0\le1$. A desired smaller gap $b=\kappa a$ is fixed with

$$
0<\kappa<e^{-2T_0}\kappa_0.
\tag{3}
$$

Constants may depend on $\kappa_0,\kappa,T_0$ and explicitly fixed moment degrees or exponent margins. They will be uniform over $\nu$, $a$ sufficiently large, and $0<T\le T_0$. A symbol $\operatorname{poly}_q$ means a fixed polynomial whose degree may depend on $q$.

The first radial crossing identity and positivity give the uniform cap

$$
P_\nu(1)\le C_{\kappa_0}e^{2\pi a}.
\tag{4}
$$

The actual-input proof and its two temperature extensions are in [input reserve](input-reserve.md), equations (6)--(8). This removes the otherwise arbitrary norm of the input from the following smoothing estimate.

## A uniform spectral estimate

Let $\Pi_{[R,R+1]}$ be the full spectral projection onto principal parameters in $[R,R+1]$, with the continuous spectrum and all cusp multiplicities included. The estimates in [Gevrey boost](gevrey-boost.md) can be made uniform:

$$
\boxed{
\|\Pi_{[R,R+1]}H\|_2
\le \operatorname{poly}(a,R)
\exp\!\left[-\frac{\pi R}{2}
+C_{\kappa_0}a+C_{\kappa_0}\sqrt{aR}\right].
}
\tag{5}
$$

Here is the constant tracking. The actual primary part satisfies the thermal majorant supplied by (4) and modularity. The canonical leading and remainder estimates in [Appendix D](../input/paper/appendices/D-global-estimates.tex) give

$$
P_{|R_a|}(s)\le
\operatorname{poly}(a,s^{-1})e^{C a/s},
\qquad 0<s\le1.
\tag{6}
$$

The canonical scalar ordinary density obeys
$|\rho_{R_a,0}(E)|\le Ca\,e^{4\pi\sqrt{aE}}$ near zero. Once $\kappa_0a\ge1$, the actual input is absent below $1/4$. Thus the low-energy part of the threshold-subtracted residual is controlled on this fixed interval, with no input-dependent cutoff.

For complex Lorentz time $i\vartheta$, put $q=\cos(2\vartheta)>0$. The physical inequality
$\operatorname{Re}E_{i\vartheta}^{\pm}=qE$, the fixed scalar interval, and (6) give

$$
\|\mathcal L_{i\vartheta}H\|_2
\le \operatorname{poly}(a,q^{-1})
\exp(C_{\kappa_0}a/q).
\tag{7}
$$

The same estimate follows by integrating the majorant in the proof of the earlier Gevrey theorem over $y\ge\sqrt3/2$. The constant and exceptional discrete modes have uniformly bounded boost parameters and are included in the low-frequency part.

The principal spectral multiplier at imaginary time is $\cosh(2R\vartheta)$. Taking $\vartheta=\pi/4-\epsilon$ therefore bounds a block by

$$
\operatorname{poly}(a,R,\epsilon^{-1})
\exp\!\left[-\frac{\pi R}{2}
+2\epsilon R+\frac{C_{\kappa_0}a}{\epsilon}\right].
\tag{8}
$$

Optimize $\epsilon$ at a fixed multiple of $\sqrt{a/R}$ when this is small; otherwise use one fixed $\epsilon$. This proves (5), including the $C_{\kappa_0}a$ term for $R=O(a)$.

## A compact kernel adapted to the charge

Choose $D_{\kappa_0}>0$ sufficiently large, and define

$$
L=D_{\kappa_0}a,\qquad
N=\lceil L/T\rceil,\qquad
\ell_n=\frac{L}{(N+n)^2},\quad n=1,2,\ldots.
\tag{9}
$$

Let $w_{a,T}$ be the infinite convolution of the uniform probability densities on $[-\ell_n,\ell_n]$. Its underlying random series converges absolutely because $\sum_n\ell_n<\infty$. Its support is exactly $[-T_*,T_*]$, where

$$
\frac{L}{N+1}\le
T_*=\sum_{n\ge1}\ell_n
\le\frac LN\le T.
\tag{10}
$$

The measure is even and nonnegative. Its Fourier transform is

$$
\widehat w_{a,T}(\xi)
=\prod_{n\ge1}\operatorname{sinc}(\ell_n\xi).
\tag{11}
$$

Whenever $\ell_n|\xi|\ge2$, the corresponding factor has modulus at most $1/2$. There are at least
$\sqrt{L|\xi|/2}-N-1$ such factors when this number is positive. Hence, for every real $\xi$,

$$
\boxed{
|\widehat w_{a,T}(\xi)|
\le
2\exp\!\left[
(\log2)N-\frac{\log2}{\sqrt2}\sqrt{L|\xi|}
\right].
}
\tag{12}
$$

Every polynomial multiple of the right side is integrable. Fourier inversion therefore gives an even $C^\infty$ probability density, flat at the two support endpoints. Its density is positive in the support interior. Indeed, for a fixed interior point, sufficiently many initial uniform factors have a positive convolution density on an interval containing that point plus the entire support of the remaining convolution tail.

The variance is exact and small:

$$
\begin{aligned}
m_2(w_{a,T})
&=\frac{L^2}{3}\sum_{n\ge1}(N+n)^{-4},\\
\frac{L^2}{9(N+1)^3}
&\le m_2(w_{a,T})\le\frac{L^2}{9N^3}.
\end{aligned}
\tag{13}
$$

In particular,

$$
m_2(w_{a,T})\asymp_{\kappa_0}\frac{T^3}{a}.
\tag{14}
$$

This differs from a fixed profile rescaled to width $T$. Most of the probability lies in a much narrower interval, while its exact compact support still supplies the required gap guarantee.

At principal spectral frequency $2r$, (12) reads

$$
|\widehat w_{a,T}(2r)|
\le2e^{(\log2)N-(\log2)\sqrt{Lr}}.
\tag{15}
$$

Choose $D_{\kappa_0}$ so large that

$$
(\log2)\sqrt{D_{\kappa_0}}>C_{\kappa_0}+1,
\tag{16}
$$

where the constant on the right is from (5). The product of (5) and (15) retains a summable factor $e^{-\sqrt{aR}}$. Therefore, for every fixed integer $q\ge0$,

$$
\boxed{
\sum_{R\ge1}(1+R)^q e^{\pi R/2}
\|\Pi_{[R,R+1]}\mathcal L_{w_{a,T}}H\|_2
\le
\operatorname{poly}_q(a,T^{-1})
e^{C_{\kappa_0}a/T}.
}
\tag{17}
$$

The same bound applies to every fixed derivative of $w_{a,T}$: integrate $|\xi|^q$ times (12). Thus the explicit Narain contribution has the same uniform dependence. The square-root Fourier decay is sufficient because its coefficient grows with $\sqrt a$; the restriction to a fixed Gevrey order strictly below two in the earlier fixed-profile construction is unnecessary for this family.

## The actual residual and its necessary size

The inverse-measure theorem in [cusp localization](cusp-localization.md) applies to (17), with its exact Maass and Eisenstein normalizations. It identifies the actual measure

$$
h=\mathcal L_{w_{a,T}}(\nu-R_a).
\tag{18}
$$

For a nonzero spin, let $h_J(E)$ denote its numerator relative to $d\omega_J$; in the scalar row let $\rho_{h,0}$ be its ordinary positive-energy density. Then

$$
\boxed{
\begin{aligned}
|h_J(E)|&\le C_{a,T}(1+E),&&J\ne0,\\
|\rho_{h,0}(E)|&\le C_{a,T}(1+E)^{-1/2},&&E>0,\\
C_{a,T}&\le
\operatorname{poly}(a,T^{-1})e^{C_{\kappa_0}a/T}.
\end{aligned}
}
\tag{19}
$$

Every fixed rapidity derivative and every scalar derivative required for the compact gap estimate has the same exponential dependence, with a different polynomial factor. The scalar origin is controlled by the direct compact boost and the canceled threshold, exactly as in the inverse-measure proof; no origin distribution is discarded.

Consequently

$$
\zeta_{a,T}=R_a+h
\tag{20}
$$

is an exactly modular signed primary measure with the original canonical vacuum and a uniformly controlled polynomial residual. This is an assertion about the actual input, not a substitute reference density.

A residual constant subexponential in $a$ is impossible in general, and in fact impossible here before the input's gap. Fix $\epsilon>0$ and put

$$
E=(1-\epsilon)\kappa_0a e^{-2T}.
\tag{21}
$$

Every scalar preimage of $E$ under the boost lies below the actual gap, so

$$
\rho_{h,0}(E)
=-\mathcal L_{w_{a,T}}\rho_{R_a,0}(E).
\tag{22}
$$

On a fixed positive scaled interval $E'/a\in[c,C]$, the exact canonical scalar leading formula and its strictly smaller remainder give

$$
\rho_{R_a,0}(E')
\ge \operatorname{poly}(a)^{-1}
e^{4\pi\sqrt{aE'}}
\tag{23}
$$

for large $a$. The ordinary scalar boost is

$$
\mathcal L_w\rho(E)
=\int w(t)e^{2t}\rho(Ee^{2t})\,dt.
\tag{24}
$$

Evenness puts half of its mass at $t\ge0$. Applying (23) there shows that any constant valid in the scalar part of (19) satisfies

$$
\log C_{a,T}
\ge4\pi\sqrt{(1-\epsilon)\kappa_0}\,e^{-T}a-O(\log a).
\tag{25}
$$

In particular, for $T(a)\to0$,

$$
\liminf_{a\to\infty}\frac1a\log C_{a,T(a)}
\ge4\pi\sqrt{\kappa_0}.
\tag{26}
$$

This lower bound uses only the actual gap and positivity of the smoothing kernel. It does not prove that the stronger $a/T$ divergence in (19) is necessary.

## Uniform canonical tail after exact repair

Choose a fixed number

$$
\frac1{\sqrt2}<\eta<1,
\qquad
\gamma=2\pi\sqrt a,\qquad
\beta=\eta\gamma,\qquad
\Delta=(1-\eta)\gamma.
\tag{27}
$$

Choose a fixed integer $n\ge1$ with

$$
\Lambda_n=
\left(n+\frac32\right)\Delta-\beta>0.
\tag{28}
$$

The choice $n=1$ permits $\eta<5/7$, but no such upper restriction is intrinsic: every fixed $\eta<1$ permits a sufficiently large fixed $n$.

**Uniform tail theorem.** There is a constant $M<\infty$, depending only on the fixed parameters above, such that the following construction is possible for every sufficiently large $a$, every input satisfying (1), and every $0<T\le T_0$:

* Smooth with $w_{a,T}$.
* Perform the positive thin-edge replacement, matching moments through degree $n$, starting at an integer $J_0\le Ma/T^2$.
* Complete its entire infinite discrepancy exactly.
* Apply the complete bounded-band repair that removes the primary measure on $0\le E\le b=\kappa a$.

The resulting signed primary measure $\Xi_{a,T,b}$ has the original canonical vacuum, is exactly modular, has zero mass below $b$, and is positive on every row for

$$
E\ge R_0,\qquad
R_0\le M'\frac a{T^2}.
\tag{29}
$$

Its remaining negative part lies in $b<E<R_0$. The constants are uniform over the actual admissible input.

To prove the onset, first absorb (19) into the edge estimates. At $j\ge Ma/T^2$, its polynomial residual costs at most
$\operatorname{poly}(a,j,T^{-1})e^{C_{\kappa_0}a/T}$. The canonical remainder has exponent $\gamma\sqrt j$, strictly below $\beta\sqrt{2j}$. Taking $M$ large supplies a strict exponential margin for both errors.

On $0\le x=E-j\le1$, the leading numerator has one large square root. Uniformly at this onset,

$$
W_a(\sqrt{2j+x})\asymp e^{\gamma\sqrt{2j}},
\qquad
W_a(z)=\cosh(2\pi\sqrt a\,z)
-\cosh(2\pi\sqrt{a-2}\,z).
\tag{30}
$$

For the exponentially thin interval

$$
0\le x\le h_j,\qquad
h_j=H_n e^{-\Delta\sqrt{2j}},
\tag{31}
$$

one has $\gamma\sqrt{h_j}\ll1$, hence $W_a(\sqrt x)\asymp x$ with uniform constants. The positive moment-cone construction of [canonical background](canonical-background.md) then works with a fixed $H_n$. It retains ordinary density at least

$$
c_nj^{-1/2}
e^{(\gamma+\beta)\sqrt{2j}/2}.
\tag{32}
$$

Its numerator relative to $d\omega_J$ is at least
$c_ne^{\beta\sqrt{2j}}$ throughout the replaced edge interval. The latter bound includes the edge limit and is what absorbs subsequent polynomial induced terms.

Let $\delta_J$ be the discrepancy of the direct replacement. Its known variation estimate and (31) imply

$$
\begin{aligned}
\epsilon_n(J_0)
&:=\sum_{|J|\ge J_0}
\int(E-|J|)^{n+1}\,d|\delta_J|(E)\\
&\le
\operatorname{poly}(a,J_0)
e^{-\Lambda_n\sqrt{2J_0}}.
\end{aligned}
\tag{33}
$$

The constants can be uniform because the spectral residual and canonical remainder were absorbed with strict margins before applying the moment construction.

The exact infinite completion in [gap-preserving smoothing](gap-preserving-smoothing.md) extends from $n=1$ to this fixed degree. The input derivative bound
$|\partial_{E'}^{n+1}Q|\le C_{n+1}E^{n+1}$ gives

$$
\left|\sum_J\int Q_{J',J}(E,E')\,d\delta_J(E')\right|
\le C_n\epsilon_n(J_0)E^{n+1}.
\tag{34}
$$

The mass moments make the threshold coefficient vanish. The induced scalar density is integrable at zero, and the polynomial bound is thermally summable over all rows. Finite partial completions therefore converge to an exact modular completion with the same vacuum.

The low-band primary source is also uniform. Equation (3) ensures that the boosted actual input vanishes there. The canonical boost remainder and (14) give

$$
\|[\zeta_{a,T}]_{\le b}\|_{\rm TV}
\le
\operatorname{poly}(a)e^{C_{\kappa,T_0}a}
m_2(w_{a,T}).
\tag{35}
$$

The additional low-band contribution of (34) is at most a polynomial in $a$ times $\epsilon_n$. The accepted complete local repair, including its direct scalar anchor, has exterior numerator bounded by

$$
C_b\|\lambda_b\|_{\rm TV}\sqrt E,
\qquad C_b\le e^{Cb}.
\tag{36}
$$

Thus the complete extra exterior response is polynomial in $E$, with coefficient at most

$$
\operatorname{poly}(a,T^{-1})e^{C a/T}
\tag{37}
$$

after increasing the constants. For $J_0=Ma/T^2$, (33) is exponentially small on the $a/T$ scale and can absorb every fixed exponential-in-$a$ factor in (36).

On the replaced edges, the numerator reserve following (32) dominates (34)--(37) once the final cutoff is another sufficiently large multiple of $a/T^2$. On the part $h_j\le E-j\le1$, the leading density has the same lower exponential margin. For $E-j\ge1$, the two leading chiral factors directly dominate the canonical remainder and every polynomial response. Take $R_0$ integer. If $|J|<J_0$ and $E\ge R_0\ge J_0$, then $E-|J|\ge1$, so no untreated low-row edge occurs. These comparisons prove (29).

The same argument supplies genuine macro-cell capacities. Fix

$$
0<\theta<\frac{1+\eta}{2},
\qquad
0<u<\frac{\pi}{\sqrt2}(1+\eta-2\theta).
\tag{38}
$$

For
$W_J(E)=(1+E)^s e^{\theta\gamma S_J(E)}$,
the positive tail admits cells of width $e^{-u\sqrt{aE}}$, with any prescribed fixed number of separated upper-half clusters satisfying

$$
\sum_{\text{cluster}}m_i s_i^2
\ge\frac1m\int_IW_J(E)\,dE
\tag{39}
$$

after increasing $R_0$ by a fixed factor. Here $m_i$ are the actual cumulative-floor multiplicities of the positive tail, with any fixed rowwise quantile phase, and $s_i$ are the allowed energy movements. The proof is the actual count comparison
$\#\text{nodes}=\text{continuous mass}+O(1)$ and the lower bound $s_i\ge c_m|I|$. Near the edge, the exponential margin is exactly (38); away from the edge the reserve is larger. Thus the previously unspecified input-dependent onset has been replaced by a uniform scale, though not by the desired near-gap cutoff.

## Curvature at the usable nodes

Return to the physical trace norm of [source frame](source-frame.md):

$$
\mathcal B(f)=
\sum_J\int_{|J|}^{\infty}
(1+E)^s e^{\theta\gamma S_J(E)}
|g_J(E)|^2\,dE,
\qquad g_J=\partial_Ef(\,\cdot\,,J),
\quad s>6.
\tag{40}
$$

Fix $\lambda\ge\kappa>0$, independently of $a$, and use correction nodes only outside

$$
\Omega_{\lambda a}
=\{S_J(E)\le2\sqrt{\lambda a}\}.
\tag{41}
$$

Suppose their normalized sampling frame has lower constant

$$
K_a\le e^{[k(\lambda,\theta)+o(1)]a},
\qquad
k(\lambda,\theta)
=4\pi\sqrt\lambda
\left(\sqrt{4\lambda+\theta^2}-\theta\right).
\tag{42}
$$

The continuous observation and discrete cluster argument proving this estimate are already in [source frame](source-frame.md). Only the curvature estimate needs strengthening.

For any fixed $\alpha<1$, the one-sided interpolation inequality for $g'$ on $[E,E+1]$, together with sufficiently many globally bounded derivatives, gives

$$
|f''(E,J)|
\le\operatorname{poly}_\alpha(a)
W_J(E)^{-\alpha/2}\sqrt{\mathcal B(f)}.
\tag{43}
$$

For example, using $g^{(M)}$ gives
$\alpha=2(M-1)/(2M+1)\to1$. The analytic reproducer radius $\theta^2a/4$ makes every fixed global derivative bound polynomial in $a$. Monotonicity of $W_J$ controls the local $L^2$ norm. The argument is valid at a spin edge and uses no derivative of the square-root weight.

Node motions have magnitude at most $1/2$. Along their physical segments,

$$
S_J(E)\ge S_J(x_i)-O(1),
\tag{44}
$$

so the possible weight loss is only $e^{O(\sqrt a)}$. Equations (41), (43), and (44) give the effective curvature constant

$$
\boxed{
L_a\le
e^{-2\pi\alpha\theta\sqrt\lambda\,a+o(a)}.
}
\tag{45}
$$

For normalized weights $a_i\le m_i s_i^2\le m_i/4$, move nodes by
$\delta_i=\sqrt{a_i}u_i/m_i$. The nonlinear remainder now satisfies

$$
\begin{aligned}
\|\mathcal N(u)\|_{\mathcal H_W^*}
&\le\frac{L_a}{8}\|u\|_2^2,\\
\|\mathcal N(u)-\mathcal N(v)\|_{\mathcal H_W^*}
&\le\frac{L_a}{8}
(\|u\|_2+\|v\|_2)\|u-v\|_2
\end{aligned}
\tag{46}
$$

on the unit ball. The infinite series and its linear part converge by the same two-sided frame argument as before. Thus the tail's actual location improves the nonlinear estimate exponentially; the global constant $L_s$ is unnecessary here.

## The improved rounding comparison

For pure cumulative-floor rounding of a positive background with gap at least $\kappa a$, its actual source $\sigma$ obeys

$$
\|\sigma\|_{\mathcal H_W^*}
\le e^{-d(\kappa,\theta)a+o(a)},
\qquad
d(\kappa,\theta)=\pi\theta\sqrt{2\kappa}.
\tag{47}
$$

This is the bounded-CDF estimate already proved in [source frame](source-frame.md). Its linear control norm is at most
$\sqrt{K_a}\|\sigma\|$.

**Improved local correction theorem.** With $\lambda\ge\kappa$ fixed, the actual rounding source is inside the simultaneous nonlinear correction neighborhood for all sufficiently large $a$ if

$$
\boxed{
\frac12 k(\lambda,\theta)<d(\kappa,\theta).
}
\tag{48}
$$

To prove this, choose once and for all $\alpha>1/\sqrt2$ in (45). Since $\lambda\ge\kappa$,

$$
2\pi\alpha\theta\sqrt\lambda
>\pi\theta\sqrt{2\kappa}=d(\kappa,\theta).
\tag{49}
$$

Equations (42), (45), and (48) show both

$$
\sqrt{K_a}\|\sigma\|\longrightarrow0,
\qquad
\sqrt{K_a}L_a\longrightarrow0.
\tag{50}
$$

The map $u\mapsto R(-\sigma-\mathcal N(u))$, with $\|R\|\le\sqrt{K_a}$, is therefore a contraction on a fixed radius-$1/2$ ball. It realizes all physical crossing equations, retains the gap and integer spin, and preserves thermal convergence. An additional canonical initialization source would have to satisfy the same linear-control condition; it has not disappeared from this theorem.

When the onset is the desired shaped cutoff, $\lambda=\kappa$, (48) simplifies exactly to

$$
\boxed{
\kappa<\frac{1+2\sqrt2}{8}\theta^2.
}
\tag{51}
$$

Indeed, the inequality is
$2(\sqrt{4\kappa+\theta^2}-\theta)<\sqrt2\,\theta$.
Squaring its positive sides gives (51). In contrast to the earlier global-curvature estimate, the nonlinear radius itself has no exponential loss once (48) holds.

By taking $\eta$ close to one and choosing a sufficiently large fixed moment degree in (28), the density condition (38) permits $\theta$ arbitrarily close to one. The fixed trace exponent may remain $s=8$. Consequently (51) would cover the full presently allowed real-gap range if near-gap capacities and the complete initialization source were established. For orientation, the current [result](../output/RESULT.md) gives the shifted upper benchmark below $0.39656732$, which is smaller than the coefficient in (51). This is a comparison of conditional mechanisms and does not prove equality of the real and integral slopes.

The available theorem (29) only yields $\lambda\le M'/T^2$. For fixed small $T$, this is a finite scaled cutoff, but its bound need not satisfy (48). As $\lambda$ grows,

$$
\frac12k(\lambda,\theta)
=4\pi\lambda-2\pi\theta\sqrt\lambda+O(1),
\tag{52}
$$

while the source exponent in (47) stays fixed. Improving curvature isolates the remaining difficulty as linear observation and actual low-source capacity.

## An actual-CDF obstruction to late correction

The first physical radial test supplies a direct obstruction involving the actual source. Let

$$
f_0(E,J)=(1-4\pi E)e^{-2\pi E},
\qquad
g_0(E,J)=(8\pi^2E-6\pi)e^{-2\pi E}.
\tag{53}
$$

It is independent of $J$ and is a genuine physical crossing test. For large $a$, $g_0>0$ above any fixed proportional gap.

Let $\bar\nu$ be a positive background and $Q$ its rowwise cumulative-floor quantization. Its actual cumulative discrepancy is

$$
H_J(E)=(Q_J-\bar\nu_J)([|J|,E])\in[-1,0].
\tag{54}
$$

Hence

$$
\sigma(f_0)
=-\sum_J\int H_J(E)g_0(E)\,dE\ge0.
\tag{55}
$$

Every row contributes with the same sign. There is no cancellation between a low rounding error and the remaining floor errors.

Suppose on one actual physical row there is an interval
$[\xi a,\xi a+1]$, with fixed $\xi>0$, such that

$$
\int_{\xi a}^{\xi a+1}-H_J(E)\,dE
\ge e^{-o(a)}.
\tag{56}
$$

Then

$$
\sigma(f_0)\ge e^{-2\pi\xi a+o(a)}.
\tag{57}
$$

This is a source-dependent condition, directly measurable from the actual quantile phase. It holds, for example, for a unit-mass continuous cell occupying such an interval; its floor CDF there is $H(E)=-(E-\xi a)$. It need not hold for an already integral atomic prefix, whose CDF error vanishes almost everywhere.

Consider first the normalized frame weights of (40), with every usable node at energy at least $\lambda a$, $\lambda>\theta^2/4$. Their cell totals are the corresponding integrals of $W$. Since $g_0$ decays on that tail,

$$
S_{\rm norm}(f_0)
\le
\exp[(4\pi\theta\sqrt\lambda-4\pi\lambda)a+o(a)].
\tag{58}
$$

To verify (58), bound the spin sum by $2E+1$, use
$S_J(E)\le2\sqrt E$, and integrate a polynomial times
$e^{4\pi\theta\sqrt{aE}-4\pi E}$ from $\lambda a$ onward. Its exponent is decreasing past $\theta^2a/4$, so its endpoint gives the displayed rate.

Every linear control $u$ with $T^*u=\sigma$ must consequently satisfy

$$
\|u\|_2\ge
\frac{|\sigma(f_0)|}{\sqrt{S_{\rm norm}(f_0)}}
\ge
\exp[2\pi(\lambda-\theta\sqrt\lambda-\xi)a+o(a)].
\tag{59}
$$

Thus the normalized unit control ball cannot correct this actual source when

$$
\lambda-\theta\sqrt\lambda>\xi.
\tag{60}
$$

The obstruction is not removed just by replacing normalized weights with the full raw weights. Suppose the actual available tail has the Cardy cumulative upper bound

$$
\sum_{\substack{i:\lambda a\le x_i\le X}}m_i
\le \operatorname{poly}(a,X)e^{4\pi\sqrt{aX}},
\qquad X\ge\lambda a.
\tag{61}
$$

The tail supplied by (29) has this bound after increasing its uniform onset by a fixed factor. Its canonical leading measure has this upper rate. The polynomial residual and complete repairs are absorbed below that rate; the total variation of the edge replacements has a strictly smaller square-root rate. Cumulative-floor nodes inherit the cumulative upper estimate, up to a bounded phase error.

For full raw weights $a_i=m_i s_i^2\le m_i/4$, Stieltjes integration of the decreasing $g_0^2$ against (61) gives, when $\lambda>1/4$,

$$
S_{\rm raw}(f_0)
\le
\exp[(4\pi\sqrt\lambda-4\pi\lambda)a+o(a)].
\tag{62}
$$

Combining (57) and (62) proves the stronger practical statement

$$
\boxed{
\|u\|_2\ge
\exp[2\pi(\lambda-\sqrt\lambda-\xi)a+o(a)].
}
\tag{63}
$$

This applies to the actual first-test discrepancy and the actual raw node capacities. If $\lambda-\sqrt\lambda>\xi$, no control of norm at most one can realize it.

The same conclusion holds for the nonlinear chart with bounded shifts. Along any segment of length at most $1/2$ at large energy,

$$
|g_0(x_i+t)|\le C|g_0(x_i)|
\qquad(|t|\le1/2).
\tag{64}
$$

The constant is independent of $a$ and the node. The fundamental theorem of calculus followed by Cauchy--Schwarz therefore gives

$$
|\mathcal A(u)(f_0)|
\le C\sqrt{S_{\rm raw}(f_0)}\,\|u\|_2.
\tag{65}
$$

Equations (57), (62), and (65) rule out a nonlinear correction in the unit ball under the same strict inequality. This does not exclude much larger control vectors, a different movement scheme, or useful earlier nodes.

The scalar unit-cell example shows that (56) is compatible with genuine cumulative-floor rounding of a positive measure; it is not an arbitrary dual source invented by normalizing a test. Adding an already integral physical tail leaves that example's low CDF and rounding source unchanged. Such an example is not asserted to be modular. For an actual canonical background, (56) itself is the relevant check.

## Remaining finite-band problem

The adapted kernel removes the input-dependent onset constant and gives a finite, uniform band containing every unresolved positivity hole. Exact edge completion removes the infinite edge source, and exact gap repair removes the subgap source. Weighted curvature shows that a near-gap frame would have sufficient nonlinear stability throughout a much larger conditional gap range.

The late-tail obstruction explains what is still needed. A large canonical density far above the input gap does not by itself control the actual first-test rounding defect. A successful finite initialization must retain usable early capacities, make the low actual CDF discrepancy sufficiently small, or arrange a different exact integral prefix. Neither the uniform onset theorem nor the conditional comparison (51) supplies that finite-band construction. No new value or bound for $\gamma_{\mathbb Z}$ follows.
