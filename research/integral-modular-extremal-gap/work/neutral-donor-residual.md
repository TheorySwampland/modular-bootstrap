# Complete residual of the neutral Chebyshev donor

Date: 2026-10-23. Status: for the explicit linear-degree donor, the complete induced compact-source field has exponential rate at most $4.111826$ throughout the inner shaped band. The complete interior residual instead has the exact vacuum rate $4\pi\sqrt{.15}=4.866934\ldots$, both uniformly and in the weighted correction norm. Thus the small retained Chebyshev coefficients do not make this donor an approximate empty-interior initializer. A separate scalar extension supplies an induced-field bound on the lower donor interval. New deductions await separate review.

The [entry](../ENTRY.md) was read in full. This note uses exactly the source in [scalable source variation](neutral-source-variation.md), with $N=\lfloor a\rfloor$ and protected multiplicity $M=1$. The full vacuum, regular kernel, arithmetic sum, and correction norm are those of [affine neutrality](affine-neutral-seed.md), [exterior control](neutral-seed-tail.md), and [neutral propagation](neutral-seed-propagation.md). No parameter scan or inverse-cost estimate is used.

## Source and conclusion

Keep the fixed parameters

$$
\kappa=\frac3{20},\quad \beta=\frac9{25},\quad
s=\frac4{25},\quad z=\frac7{20},\qquad
D=\kappa a,\quad C=\beta a.
\tag{1}
$$

Write $\sigma=v_a+\chi$, where $v_a$ is the complete four-atom vacuum and $\chi=\delta_{(D,0)}+f\,d\omega$ is the Chebyshev donor. Its ordinary row moments vanish through degree $N$ in $\sigma$, its scalar square-root seed moment vanishes, and

$$
\limsup_{a\to\infty}a^{-1}\log\|\chi\|_{\rm TV}
\le2\log25.
\tag{2}
$$

The density $f$ has support on input rows $0,\pm1$ and energies $sa\le E\le za$. In particular, it is zero on $\Omega_D$ for sufficiently large $a$. The interior continuous residual is exactly $r=H\sigma$; the protected boundary atom is kept separate.

For a physical output $(e,j)$ put

$$
A(e,j)=2\pi\sqrt a\left(\sqrt{e+j}+\sqrt{e-j}\right),
\qquad T=4\pi\sqrt\kappa.
\tag{3}
$$

The shaped condition gives $A\le Ta$ throughout $\Omega_D$. Set

$$
d=\frac{\sqrt z-\sqrt s}{2},\qquad b=Td,
\qquad
Q=2\log25+\sqrt{4-b^2}-2\operatorname{arcosh}(2/b).
\tag{4}
$$

The explicit constants satisfy

$$
b=0.4662717315\ldots,\qquad
Q=4.1118252927\ldots<4.12<T.
\tag{5}
$$

The resulting complete bounds are

$$
\boxed{
\begin{aligned}
\limsup_{a\to\infty}a^{-1}
\log\sup_{\Omega_D}|H\chi|&\le Q,\\
\limsup_{a\to\infty}a^{-1}
\log\sup_{\Omega_D}|r-\rho_a^{(1)}|&\le Q.
\end{aligned}}
\tag{6}
$$

Here $\rho_a^{(1)}(e,j)=2D_a(e+j)D_a(e-j)$ retains both null factors, with $D_a(t)=\cosh(2\pi\sqrt{at})-\cosh(2\pi\sqrt{(a-2)t})$. The first bound includes every arithmetic denominator. Consequently,

$$
\boxed{
\lim_{a\to\infty}a^{-1}\log\sup_{\Omega_D}|r|
=\lim_{a\to\infty}a^{-1}\log\|r\|_{H_D}
=T.
}
\tag{7}
$$

The proof below distinguishes the truncated reproducing sum, the complete vacuum, and the remaining arithmetic denominators. This distinction matters because bounding the finite reproducing sum does not bound its error at the complex vacuum interpolation argument by the same exponent.

## Scalar retained coefficient

On the scalar donor, write $u=\sqrt{E/a}=c+dx$, with $c=(\sqrt z+\sqrt s)/2$ and $-1\le x\le1$. For arithmetic denominator $m$, the physical scalar-input cosine product is

$$
F_{m}(x)=\frac12\left[
\cos(L_+(c+dx))+\cos(L_-(c+dx))\right],
\qquad
L_\pm=\frac{2\pi\sqrt a}{m}
\left(\sqrt{e+j}\pm\sqrt{e-j}\right).
\tag{8}
$$

Both frequencies obey $|dL_\pm|\le ba/m$. This holds on every output row, including limits at its physical edge.

Use the probability measure $d\eta=(2/\pi)\sqrt{1-x^2}\,dx$, for which the polynomials $U_n$ are orthonormal. Their exact exponential coefficients are

$$
\begin{aligned}
\alpha_n(t)
&=\int_{-1}^1e^{itx}U_n(x)\,d\eta(x)\\
&=i^n\bigl[J_n(t)+J_{n+2}(t)\bigr]
=\frac{2i^n(n+1)}{t}J_{n+1}(t).
\end{aligned}
\tag{9}
$$

The limit at $t=0$ is understood. To see (9), put $x=\cos\theta$ and use $2\sin((n+1)\theta)\sin\theta=\cos(n\theta)-\cos((n+2)\theta)$ in the Fourier integral for $J_n$. Cauchy–Schwarz also gives $|\alpha_n(t)|\le1$ for real $t$.

For real $t>0$ and integer $n>t$, the generating function $\exp[(t/2)(\zeta-\zeta^{-1})]=\sum_{k\in\mathbb Z}J_k(t)\zeta^k$ gives

$$
|J_n(t)|\le
\inf_{R>1}R^{-n}\exp\!\left[\frac t2(R-R^{-1})\right]
=\exp\!\left[\sqrt{n^2-t^2}-n\operatorname{arcosh}(n/t)\right].
\tag{10}
$$

The minimizing radius is $R=n/t+\sqrt{(n/t)^2-1}$. The exponent decreases with $n$ and increases with $t$, so (9)–(10) imply

$$
|\alpha_n(t)|\le
2\exp\!\left[\sqrt{n^2-t^2}-n\operatorname{arcosh}(n/t)\right]
\quad(0<t<n).
\tag{11}
$$

Real cosines with an additional real phase have the same bound. Negative or zero frequencies follow by symmetry and continuity.

The scalar source uses three evaluation arguments: the protected real argument and the two complex vacuum arguments. Their exterior Chebyshev radii are all below $25$. Thus, for each of these arguments $w$, its retained reproducing integral is bounded by

$$
\left|\int F_m(x)\mathcal K_{2N}(x,w)\,d\eta(x)\right|
\le\sum_{n=0}^{2N}(n+1)25^n |\widehat F_{m,n}|.
\tag{12}
$$

Taking a real part in the two vacuum-source densities preserves this bound. For $n\le N$, the rate in (12) is at most $\log25$. For $N<n\le2N$, put $t_n=n/a$ and use (11) with frequency at most $ba$. The exponent per charge is bounded by

$$
\Phi(t_n)=t_n\log25+\sqrt{t_n^2-b^2}
-t_n\operatorname{arcosh}(t_n/b).
\tag{13}
$$

On $1\le t\le2$, one has $\Phi'(t)=\log25-\operatorname{arcosh}(t/b)>0$. Since $N/a\to1$, the resulting rate is $\Phi(2)=Q>\log25$. The finite sum, the factor $n+1$, and the three scalar source terms cost only polynomial factors. Therefore every scalar donor contribution to every retained denominator $m\le20$ has uniform rate at most $Q$.

The minus-one part of the kernel contributes only the known row masses, which are fixed constants. The protected atom also contributes only a bounded amount to each retained denominator. Neither term introduces the large total-variation bound into (12).

## Null retained coefficient

For input spin $J=\pm1$, put

$$
E=ay(x),\qquad y(x)=\frac{51}{200}+\frac{19}{200}x,
\qquad
F_{j,J,m}(x)=
\cos\!\left(\frac{2\pi}{m}\sqrt{a(e+j)}\sqrt{y(x)+J/a}\right)
\cos\!\left(\frac{2\pi}{m}\sqrt{a(e-j)}\sqrt{y(x)-J/a}\right).
\tag{14}
$$

This is entire in $x$, since each cosine is entire in its squared argument. On the Bernstein ellipse of radius $4$, let

$$
q=\frac{17}{320},\qquad B=\frac{57}{320}.
\tag{15}
$$

The ellipse geometry gives $\operatorname{Re}y\ge q$ and $|\operatorname{Im}y|\le B$. For sufficiently large $a$, its two shifted arguments have positive real part, and

$$
\left|\operatorname{Im}\sqrt{y\pm J/a}\right|
\le\frac{B}{2\sqrt{q-1/a}}.
\tag{16}
$$

Indeed, $|\operatorname{Im}\sqrt v|=|\operatorname{Im}v|/\sqrt{2(|v|+\operatorname{Re}v)}$. It follows that

$$
\sup_{\mathcal E_4}|F_{j,J,m}|
\le\exp\!\left[\frac{Ta}{m}\frac{B}{2\sqrt{q-1/a}}\right].
\tag{17}
$$

If an analytic function has modulus at most $M_4$ on this ellipse, its $U_n$ coefficient has absolute value at most $(1+4^{-2})M_4 4^{-n}$. To obtain this from the elementary first-kind contour estimate, expand $F=b_0+\sum_{n\ge1}b_nT_n$ with $|b_n|\le2M_4 4^{-n}$, and use $T_n=(U_n-U_{n-2})/2$. The coefficient of $U_0$ is $b_0-b_2/2$, while that of $U_n$, $n\ge1$, is $(b_n-b_{n+2})/2$.

The null-source evaluation radius is below $27$ and the retained degree is $N$. Therefore its reproducing integral has rate at most

$$
Q_1=T\frac{B}{2\sqrt q}+\log(27/4)
=3.7901618696\ldots<Q.
\tag{18}
$$

This estimate is uniform in both null input rows, every output row in $\Omega_D$, and every $m\le20$. The two input null terms are retained separately; no cancellation between them is assumed.

## Complete arithmetic sum

The complete source moments through degree $N$ cancel the corresponding cosine Taylor coefficients before any arithmetic summation. The arithmetic-tail estimate in [scalable source variation](neutral-source-variation.md#fixed-arithmetic-cutoff), now using $e\le2\kappa a$, yields

$$
\begin{aligned}
\limsup a^{-1}\log\sup_{\Omega_D}|H_{m>20}\sigma|
\le\max\Bigg\{&2\log25+2\left[1+\log\frac{4\pi\sqrt{2\kappa z}}{40}\right],\\
&2\left[1+\log\frac{4\pi\sqrt{2\kappa}}{40}\right]
+\frac{4\pi\sqrt{2\kappa}}{21}\Bigg\}
=3.8682463066\ldots<Q.
\end{aligned}
\tag{19}
$$

All terms in this bound use the complete source $\sigma$, not the seed $\chi$ alone. To extract the seed tail, use the exact identity $H_{m>20}\chi=H_{m>20}\sigma-H_{m>20}v_a$. The complete polar quartet satisfies

$$
|H_{m>20}v_a|
\le8\sum_{m\ge21}[\cosh(A/m)-1]
\le\frac{A^2}{5}\cosh(A/21),
\tag{20}
$$

where $\sum_{m\ge21}m^{-2}\le1/20$. Its rate is at most $T/21$. Equations (12), (18)–(20) prove the first bound in (6).

Finally, the full higher-denominator vacuum remainder obeys

$$
|H_{m\ge2}v_a|
\le4(\zeta(2)-1)A^2\cosh(A/2).
\tag{21}
$$

Its rate is at most $T/2<Q$. The denominator-one vacuum is exactly $\rho_a^{(1)}$, so (21) proves the second bound in (6). No continued arithmetic constant or scalar rank remains: those were cancelled algebraically by the exact affine source constraints.

## Residual norm

On the scalar interval $I_a=[D-1,D-1/2]$, both complete null factors have positive relative size, uniformly for large $a$. Thus

$$
\inf_{e\in I_a}\rho_a^{(1)}(e,0)\ge c e^{Ta}.
\tag{22}
$$

Equation (6) and $Q<T$ imply $r(e,0)/\rho_a^{(1)}(e,0)\to1$ uniformly on this interval. This proves the lower uniform rate in (7). The upper rate follows from (6), $\rho_a^{(1)}\le2e^A$, and $A\le Ta$.

For parity-even functions the weighted interior norm is

$$
\|r\|_{H_D}^2
=\int_0^D|r(e,0)|^2\frac{de}{e^{3/2}}
+2\sum_{1\le j<2D}\int_j^{\tau_j(D)}
|r(e,j)|^2\frac{de}{\sqrt{e^2-j^2}}.
\tag{23}
$$

Integrating (22) on $I_a$ gives $\|r\|_{H_D}\ge c a^{-3/4}e^{Ta}$. For the upper bound, the total nonzero-row reference volume is at most $O(a\log a)$, since each row has volume $\log(2D/j)$. On the scalar interval $a^{-1}\le e\le D$, the weighted volume is at most $2\sqrt a$. The uniform estimate already proves the required upper rate on these regions.

At the scalar origin, use exact neutrality rather than integrating a constant upper bound against a singular weight. Subtract the cosine Taylor coefficients through degree $2N$ and sum $\sum_{m\ge1}m^{-2N-2}\le2$. The real positive-source remainder and polar remainder give

$$
|r(e,0)|\le
\frac4{(2N+2)!}\left[
V(4\pi\sqrt{zae})^{2N+2}
+4(4\pi\sqrt{ae})^{2N+2}\cosh(4\pi\sqrt{ae})
\right],
\quad V=\|\chi\|_{\rm TV}.
\tag{24}
$$

For $0\le e\le a^{-1}$, the right side is at most $K_a(ae)^{N+1}$, where $\log K_a\le-2a\log a+O(a)$ by (2) and Stirling's formula. Moreover,

$$
\int_0^{a^{-1}}(ae)^{2N+2}\frac{de}{e^{3/2}}
=\frac{\sqrt a}{2N+3/2}.
\tag{25}
$$

The origin contribution is therefore smaller than any fixed exponential rate. This completes the norm assertion in (7), including the singular scalar weight and all growing output rows.

## Lower donor interval

The same retained-coefficient proof applies on the scalar output interval $0\le e\le(17/100)a$ with

$$
T_*=4\pi\sqrt{17/100},\qquad b_*=T_*d,
\qquad
Q_*=2\log25+\sqrt{4-b_*^2}-2\operatorname{arcosh}(2/b_*).
\tag{26}
$$

Here $T_*=5.1812473374\ldots$ and $Q_*=4.2333108461\ldots$. The null-donor rate becomes $T_*B/(2\sqrt q)+\log(27/4)=3.9116147032\ldots$. In (19), replace the output-energy maximum $2\kappa$ by $17/100$; the positive-source branch is below $3.31$, while the polar branch remains smaller. Thus

$$
\boxed{
\begin{aligned}
\limsup a^{-1}\log\sup_{0\le e\le .17a}|H\chi(e,0)|&\le Q_*<4.234,\\
\limsup a^{-1}\log\sup_{0\le e\le .17a}|H\sigma(e,0)|&\le T_*.
\end{aligned}}
\tag{27}
$$

This controls the induced field on a fixed part of the donor support. It does not bound the direct donor density $f$ there and does not establish annulus positivity.

## Consequence for initialization

The scalar retained reproducing sum has rate near $4.11$ because its degree is $2a+O(1)$ and its real frequency is only $0.4663a$ at the inner boundary. Evaluating the entire cosine at the imaginary vacuum interpolation point instead has rate $T=4.8669\ldots$. The omitted reproducing series consequently contains a contribution of this larger rate. Treating the small retained sum as a bound on the entire residual would discard that vacuum contribution.

The explicit donor therefore has an interior residual of the full vacuum scale, although its own induced field is smaller. Any exact interior repair must pay for this residual through its actual inverse estimate and must also control the direct signed density and induced response on the annulus. The existing exponential inverse bound supplies no strict subcap correction cost from (7). No exact empty-interior family, positive annulus, or new admissible gap bound is established here.
