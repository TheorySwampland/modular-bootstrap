# The full MWK remainder in the actual spectral packet

The complete contribution of the signed MWK remainder to the actual positive spectral sample sum has an absolute exponential rate at most $7.347889$, below the cap $4\pi\sqrt\beta=7.539822\ldots$. The estimate includes every positive spectral node, every nonzero physical spin, and the physical spin edge. It is uniform for a fixed bounded family of genuine moving windows $H=B-t\sqrt a$.

Thus the full signed packet can be replaced by its positive denominator-one MWK source at a cost below the cap. The leading packet still contains the signed actual Padé values and the oscillatory genuine-window samples; no bound on that remaining contraction is proved here.

The [entry](../ENTRY.md) was read in full. The exact packet, its uniform sample ratio, and the Legendre estimate are from [the joint spectral packet](joint-spectral-packet.md). The accepted MWK numerator remainder envelope is equation (15) of [the source-energy estimate](source-energy.md). The exact transformation of this source to its signed Stieltjes measure is given separately in [the spectral source calculation](spectral-source-stieltjes.md). This new global packet estimate awaits independent review.

## Uniform ratio over the complete sample sequence

Use the unchanged candidate parameters

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad\epsilon_0=.001,
\quad c=.255,\quad d=.025,\quad p_0=4.2,\\
\lambda=.227,\quad\rho=.0001,\quad\nu=.2272,
\quad B=\beta a,\quad\Lambda=4\pi B,\\
m=\lfloor\lambda a\rfloor,\quad K=\lfloor\rho a\rfloor,
\quad N=m+k_a+2K+208,
\quad k_a=o(a).
\end{gathered}
\tag{1}
$$

For a physical row and actual positive sample write

$$
\begin{gathered}
\delta=\frac{J^2}{4B},\quad r=\frac\delta{ad},\quad
u=p_{n,a}-p_0>0,\quad b=p_0+r,\quad q=b+u,\\
\xi(E)=\frac{E/a-c}{d}\le-p_0,\qquad
\lambda_{J,n}=E_n(B)+\delta.
\end{gathered}
\tag{2}
$$

All roots of the actual $Q_{r,a}$ exceed $b$. For any such root $\zeta$,

$$
\frac{|q-\zeta|}{|\xi-\zeta|}
\le\max\left(1,\frac{u}{b-\xi}\right)
\le D(u),\qquad
D(u):=\max\left(1,\frac{u}{2p_0}\right).
\tag{3}
$$

The turning-factor ratio obeys the same bound, since its value at the sample is $(-ad u)^K$ and $B+\delta-E=ad(b-\xi)$. Therefore the entire actual row polynomial satisfies

$$
\boxed{
\left|\frac{P_J(\lambda_{J,n})}{P_J(E)}\right|
\le D(u)^{m+K}
}
\tag{4}
$$

for every positive node, including a zero of $Q_{r,a}$ at that node. In particular, the bound requires no minimum distance from a Padé root.

Set

$$
g(x)=\operatorname{arcosh}\frac{c-x}{d},
\qquad s_a=N-m-K=k_a+K+208.
\tag{5}
$$

The positive Rodrigues representation and the exact exterior Legendre kernel give

$$
|\mathcal K_N(q,\xi(E))|
\le\operatorname{poly}(a)e^{Ng(E/a)}[2(q-1)]^{-N}.
\tag{6}
$$

One fixed power of $q-1$ in the sharper kernel bound has been dropped harmlessly because $q-1\ge p_0-1>1$. The elementary inequality

$$
D(u)\le\frac{q-1}{p_0-1}
\tag{7}
$$

then gives

$$
\boxed{
D(u)^{m+K}[2(q-1)]^{-N}
\le[2(p_0-1)]^{-N}
\left(\frac{q-1}{p_0-1}\right)^{-s_a}.
}
\tag{8}
$$

This uses only the positive degree margin $s_a/a\to\rho$, without a fixed far-tail cutoff.

## Uniform sum over node and spin

For $t$ in any fixed bounded nonnegative interval, the uniform actual-node estimate in the joint-packet note gives

$$
\left|\frac{V_{B-t\sqrt a}(E_n(B)+\delta)}{\Pi'_B(E_n(B))}\right|
\le\operatorname{poly}(a,u)e^{C\sqrt a},
\qquad 0\le\delta\le a/64.
\tag{9}
$$

The polynomial has a fixed degree independent of $a,J,n,t$. This estimate uses the actual separated zero sequence to bound $|\Pi'_B(E_n)|$ from below and the real oscillatory Bessel expression at the sample. Fixed genuine scale derivatives can be included by increasing that fixed polynomial degree.

The actual counting function obeys

$$
\#\{n:0<p_{n,a}-p_0\le U\}\le Ca\sqrt U+C.
\tag{10}
$$

Since $(q-1)/(p_0-1)\ge1+u/(p_0-1)$ and $s_a\to\infty$, equations (9)–(10) imply

$$
\sum_{n\ge1}\operatorname{poly}(a,u)
\left(\frac{q-1}{p_0-1}\right)^{-s_a}
\le\operatorname{poly}(a).
\tag{11}
$$

For example, absorb the fixed power of $u$ into the exponent, leaving at least $(1+u/(p_0-1))^{-2}$ for sufficiently large $a$. Stieltjes integration against (10) is then $O(a+1)$. This includes the first node and the infinite tail, uniformly in the row translation.

Write the signed remainder as

$$
d\mu_{a,J}^{\rm rem,>}(E)
=\rho_{a,J}^{\rm rem}(E)
\frac{dE}{\sqrt{E^2-J^2}},
\qquad |\rho_{a,J}^{\rm rem}(E)|\le CaE e^{2\pi\sqrt{aE}}.
\tag{12}
$$

Only the retained interval $E\ge\epsilon_0a$, $|J|<E\le\kappa a$ is integrated. Its reference mass is bounded by

$$
\int_{\max(|J|,\epsilon_0a)}^{\kappa a}
\frac{dE}{\sqrt{E^2-J^2}}
\le\operatorname{arcosh}\frac{\kappa a}{|J|}
\le\log(2\kappa a)
\tag{13}
$$

for every nonzero integer $J$ with a nonempty row. There are $O(a)$ such rows. Thus using (12) in total variation costs only a polynomial beyond its displayed exponential action. This treatment retains the physical endpoint, even though the leading numerator may vanish there.

## Complete absolute remainder bound

Let $\mathfrak R_a(t)$ be the packet with $\mu^{>}$ replaced by $\mu^{\rm rem,>}$. Its absolute majorant is

$$
\begin{aligned}
\mathfrak R_a^{\rm abs}(t)
=e^\Lambda\sum_{J\ne0}\sum_{n\ge1}
\frac{|P_J(\lambda_{J,n})V_{B-t\sqrt a}(\lambda_{J,n})|}
{ad\,|\Pi'_B(E_n)|}
\int\frac{\Pi_B(E-\delta_J)}{|P_J(E)|}
|\mathcal K_N(q_{J,n},\xi(E))|
\,d|\mu_{a,J}^{\rm rem,>}|(E).
\end{aligned}
\tag{14}
$$

The accepted subturning product bound and physical translation estimate give

$$
\Pi_B(E-\delta_J)
\le\operatorname{poly}(a)
\exp\left\{4\pi a\left[\sqrt{\beta(\beta-x)}-\beta\right]
+8.23\delta_J\right\},\qquad x=E/a.
\tag{15}
$$

Since $|J|\le E\le\kappa a$,

$$
\delta_J\le\frac{x^2}{4\beta}a
\le\frac{\kappa^2}{4\beta}a.
\tag{16}
$$

Combining (4), (6), (8), (9), and (11)–(16), the exponential action remaining after the exact $e^\Lambda$ normalization is at most

$$
2\pi\sqrt x+4\pi\sqrt{\beta(\beta-x)}
+\frac Na\left[g(x)-\log\bigl(2(p_0-1)\bigr)\right]
+\frac{8.23\kappa^2}{4\beta}+o(1).
\tag{17}
$$

The $o(1)$ includes the uniformly bounded moving-scale normalization cost $O(a^{-1/2})$. For the following coarse bound there is no need to optimize the common energy variable. Use separately $\sqrt x\le\sqrt\kappa$, $\sqrt{\beta(\beta-x)}\le\beta$, and $g(x)\le g(\epsilon_0)$. Define

$$
\begin{aligned}
R_{\rm rem}
={}&2\pi\sqrt\kappa+4\pi\beta
+\nu\left[g(\epsilon_0)-\log\bigl(2(p_0-1)\bigr)\right]
+\frac{8.23\kappa^2}{4\beta}\\
={}&2\pi\sqrt{.15}+1.44\pi
+.2272\,[\operatorname{arcosh}(10.16)-\log(6.4)]
+8.23\cdot .015625\\
={}&7.3478880099\ldots<7.349<\frac{12\pi}{5}.
\end{aligned}
\tag{18}
$$

Equations (11), (13), and (17) prove the full, absolutely convergent estimate

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{0\le t\le T}\mathfrak R_a^{\rm abs}(t)
\le R_{\rm rem}<7.349.
}
\tag{19}
$$

The same statement holds for each fixed genuine scale derivative, with its fixed normalization understood as in (9). No Gaussian concentration of the signed remainder and no cancellation between spectral nodes or spins is needed.

## Remaining leading packet

By linearity of the exact all-node packet,

$$
\mathfrak B_a^{\rm ns}(t)
=\mathfrak B_a^{(1),\rm ns}(t)+\mathfrak R_a(t),
\qquad |\mathfrak R_a(t)|\le\mathfrak R_a^{\rm abs}(t).
\tag{20}
$$

Here $\mathfrak B_a^{(1),\rm ns}$ uses exactly the positive denominator-one density, the actual translated Padé denominator, the original projection degree, and the entire actual positive sample sequence. Combining (19) with the accepted direct-and-projection, scalar, and selected-atom bounds leaves a subcap error in the complete diagnostic. The unresolved estimate is precisely the signed contraction of this leading packet; the positivity of its source factor alone does not control its Padé–Bessel oscillation.
