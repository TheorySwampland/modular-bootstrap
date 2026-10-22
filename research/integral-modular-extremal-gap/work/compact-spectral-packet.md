# A compact spectral interval for the complete signed packet

Both ends of the actual positive spectral sample sum can be removed with an arbitrarily small exponential error. After fixing a sufficiently small \(\varepsilon>0\) and a sufficiently large \(R\), the complete fixed-jet diagnostic is therefore the signed sum over the actual nodes
\(\varepsilon\le p_{n,a}-p_0<R\), plus an error below rate \(7.522\). The reduction also holds uniformly on every fixed bounded moving-window grid \(H=B-t\sqrt a\).

The lower endpoint estimate is new here. It uses the actual growing turning power and the uniform lower bound for the positive-zero derivative. A further split at \(p_{n,a}-p_0=8.4\) bounds the complete signed MWK remainder in the full sample sum below rate \(7.17\). The retained sum may therefore use the exact positive leading MWK source, while keeping all integer spins and actual row denominators. No signed cap or lower estimate for that leading contraction is established.

The [entry](../ENTRY.md) was read in full. The sample coefficient, its exact relation to the complete pole-and-cut source, and the far-tail estimate are those of [joint-spectral-packet.md](joint-spectral-packet.md). The source is unchanged from [specified-shifted-source.md](specified-shifted-source.md). The exact orthogonality formula and its positivity limitation are developed in [spectral-divided-difference.md](spectral-divided-difference.md).

## Actual near-edge sample

Retain

$$
\begin{gathered}
\beta=.36,\quad \kappa=.15,\quad d=.025,\quad p_0=4.2,
\quad B=\beta a,\quad \Lambda=4\pi B,\\
m=\lfloor .227a\rfloor,\quad K=\lfloor\rho a\rfloor,
\quad \rho=.0001,\quad N=m+k_a+2K+208.
\end{gathered}
\tag{1}
$$

For a nonzero physical row, put \(\delta_J=J^2/(4B)\), \(r_J=\delta_J/(ad)\), and

$$
\begin{gathered}
u_{n,a}=p_{n,a}-p_0=\frac{E_n(B)-B}{ad}>0,\qquad
b_J=p_0+r_J,\qquad q_{J,n}=b_J+u_{n,a},\\
\lambda_{J,n}=E_n(B)+\delta_J,
\qquad
P_J(E)=(B+\delta_J-E)^KQ_{r_J,a}(\xi(E)).
\end{gathered}
\tag{2}
$$

The exact coefficient in the sample contraction is

$$
\mathcal A_{J,n}[V]
=\frac{P_J(\lambda_{J,n})V(\lambda_{J,n})}
{ad\,\Pi'_B(E_n(B))}
\int\frac{\Pi_B(E-\delta_J)}{P_J(E)}
\mathcal K_N(q_{J,n},\xi(E))\,d\mu_{a,J}^{>}(E).
\tag{3}
$$

Here \(V\) is a fixed genuine scale jet at \(B\), or a moving genuine window \(V_H\) with \(H=B-t\sqrt a\), \(0\le t\le T\), \(T\) fixed. The measure in (3) is the full signed MWK source, with its physical spin edge.

For every actual denominator zero \(\zeta\ge b_J\), and every retained source point \(\xi(E)\le-p_0\),

$$
\frac{|q_{J,n}-\zeta|}{|\xi(E)-\zeta|}
\le\max\!\left(1,\frac{u_{n,a}}{b_J-\xi(E)}\right).
\tag{4}
$$

Hence, if \(0<u_{n,a}\le\varepsilon\le2p_0\), the actual denominator quotient is at most one. Also \((\beta-\kappa)/d=2p_0\), so the turning factor gives

$$
\boxed{
\left|\frac{P_J(\lambda_{J,n})}{P_J(E)}\right|
\le\left(\frac{u_{n,a}}{2p_0}\right)^K
\le\left(\frac{\varepsilon}{2p_0}\right)^K.
}
\tag{5}
$$

The row dependence of \(Q_{r_J,a}\) is fully retained. This estimate does not replace it by its unshifted value.

## Uniform sample factor through the turning edge

The uniform actual-zero estimate proved in the joint-packet note is

$$
|\Pi'_B(E_n(B))|
\ge e^{-\Lambda}(2+a+v_n)^{-C},
\qquad v_n=4\sqrt B\sqrt{E_n(B)-B}.
\tag{6}
$$

It holds for the first node as well as the far sequence. On \(u_{n,a}\le2p_0\), one has \(v_n=O(a)\), uniformly over the physical rows.

The genuine window on \(E\ge H\) is a finite combination of normalized fixed-order \(J\)-Bessel functions with polynomial coefficient factors. Every fixed scale derivative has the same form after increasing the fixed Bessel order. The quotients \(J_\ell(y)/y^\ell\) are bounded at \(y=0\) by their entire power series, and are bounded on the whole nonnegative real axis. Thus the apparent inverse powers at the turning point introduce no exponential loss. The window normalization is \(e^{-4\pi H}\) times a polynomial in \(a\).

Since \(\lambda_{J,n}>B\ge H\), (6) proves

$$
\boxed{
\left|\frac{V(\lambda_{J,n})}{\Pi'_B(E_n(B))}\right|
\le\operatorname{poly}_{V,T}(a)e^{O_T(\sqrt a)},
\qquad 0<u_{n,a}\le2p_0.
}
\tag{7}
$$

The \(O(\sqrt a)\) is absent for a fixed jet at \(B\). In particular, (7) does not require a fixed positive distance between the first spectral node and the base turning point.

The exact exterior Legendre formula gives, uniformly for \(q\ge p_0\),

$$
|\mathcal K_N(q,\xi(E))|
\le\operatorname{poly}(a)
\exp\{N[g(E/a)-g(\kappa)]\},
\qquad
g(x)=\operatorname{arcosh}\frac{.255-x}{d}.
\tag{8}
$$

This follows from the positive real second-kind Legendre factor, which decreases as \(q\) increases, and from \(g(\kappa)=\operatorname{arcosh}p_0\). The bound includes the entire source-dependent Christoffel–Darboux bracket.

## Complete near-edge tail bound

Define the absolute near-edge tail by taking absolute values of every factor and replacing the measure in (3) by its total variation, then summing over \(u_{n,a}\le\varepsilon\) and every nonzero physical spin, with the prescribed normalization \(e^\Lambda\). Call it \(\mathfrak N_a[V;\varepsilon]\).

The actual node count is \(O(a\sqrt\varepsilon+1)\). Equations (5), (7), and (8) leave the same energy action as the unshifted source estimate:

$$
\mathcal R(x)
=4\pi[\sqrt x+\sqrt{\beta(\beta-x)}]
+\nu[g(x)-g(\kappa)],
\qquad \nu=.2272.
\tag{9}
$$

For the leading MWK density, the exact physical inequalities
\(\Pi_B(E-\delta_J)\le C\Pi_B(E)e^{8.227\delta_J}\) and
\(\rho^{(1)}_{a,J}(ax)\le C\rho^{(1)}_{a,0}(ax)e^{-q_x\delta_J}\),
\(q_x\ge38.935\), make the complete weighted integer-spin sum polynomial in \(a\). The signed remainder is integrated using its established physical-interval total-variation envelope. Its half-entropy deficit exceeds the possible physical-shift cost, as in the joint-packet tail proof. No pointwise division by a density vanishing at the spin edge is used.

The action (9) is increasing on the retained energy interval. Write

$$
R_0=\mathcal R(\kappa)
=4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}]
=8.3221150842\ldots .
\tag{10}
$$

It follows that

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\mathfrak N_a[V;\varepsilon]
\le R_0+\rho\log\frac{\varepsilon}{2p_0}.
}
\tag{11}
$$

The bound is uniform on every fixed bounded moving-window grid and for every fixed jet order. The cutoff \(\varepsilon\) is fixed before \(a\to\infty\). Since \(\rho>0\), the right side can be made smaller than any specified rate by choosing a sufficiently small fixed \(\varepsilon\).

## The retained signed interval

The far-tail theorem in the joint-packet note gives an absolute rate at most

$$
C_\infty-\rho\log R,\qquad
C_\infty=R_0+\nu g(\kappa)
-(\lambda+\rho)\log(2p_0)-\nu\log2.
\tag{12}
$$

Fix any \(L<7.522\). Choose \(0<\varepsilon\le10^{-4}\) and \(R\ge2p_0\), both independent of \(a\), so that the right sides of (11) and (12) are below \(L\). Define the actual signed interval contraction

$$
\mathfrak S_a[V;\varepsilon,R]
=e^\Lambda\sum_{J\ne0}
\sum_{\varepsilon\le p_{n,a}-p_0<R}
\mathcal A_{J,n}[V].
\tag{13}
$$

Both discarded portions have been bounded absolutely, before any signed cancellation. Combining the exact sample identity with the prescribed scalar-row estimate gives

$$
\boxed{
\mathfrak b_a[V]
=\mathfrak S_a[V;\varepsilon,R]
+\mathfrak E_a[V;\varepsilon,R],
\qquad
\limsup_{a\to\infty}a^{-1}
\log|\mathfrak E_a[V;\varepsilon,R]|<7.522.
}
\tag{14}
$$

For fixed jets this is the exact diagnostic of the source ledger. For moving windows, use its uniform version in [shrinking-scale-pole-reduction.md](shrinking-scale-pole-reduction.md). The scalar atom and its fixed multiplicity remain in the stated error, with their already established estimate.

The retained nodes satisfy \(E_n(B)/a\in[\beta+d\varepsilon,\beta+dR]\), a fixed compact interval strictly above the turning point. Thus nodal Bessel phase estimates may be applied uniformly there while retaining the actual signed coefficients (3). This geometric simplification is not a bound for their signed contraction; a polynomial relative error against the absolute sum would still require a separate exponential comparison.

## Complete MWK remainder and positive leading source

The complete signed MWK remainder can be removed at a stronger rate than is required in (14). The accepted total-variation envelope, written explicitly in [spectral-packet-remainder.md](spectral-packet-remainder.md), gives

$$
\sum_{J\ne0}\|\mu_{a,J}^{\rm rem,>}\|_{\rm TV}
\le\operatorname{poly}(a)e^{2\pi\sqrt\kappa\,a}.
\tag{15}
$$

This is a physical-interval integral estimate: its square-root spin-edge factor has already been integrated. Also \(0<E-\delta_J<B\) on every retained row, so the normalized positive-zero product gives the exact inequality \(0<\Pi_B(E-\delta_J)\le1\).

Split the complete node sequence at \(u=2p_0=8.4\). On its lower part, the actual polynomial quotient is at most one by (4)–(5), the sample ratio has only polynomial cost by (7), and (8) costs at most \(\nu[g(\epsilon_0)-g(\kappa)]\). There are only \(O(a)\) nodes. Its full-source absolute remainder rate is consequently at most

$$
R_{\rm rem}^{\rm near}
=4\pi\beta+2\pi\sqrt\kappa
+\nu[g(\epsilon_0)-g(\kappa)]
=7.160801565\ldots<7.17.
\tag{16}
$$

For \(u\ge2p_0\), use the exact far-node estimate from the joint-packet note: the row polynomial quotient is at most \((u/(2p_0))^{m+K}\), the Legendre kernel is bounded by \(\operatorname{poly}(a)e^{Ng(\epsilon_0)}(2u)^{-N-1}\), and summing the actual nodes supplies the remaining \((2p_0)^{-K}\) on the exponential scale. Since \(m/a\to\lambda\), \(K/a\to\rho\), and \(\nu=\lambda+2\rho\), the far rate is at most

$$
\begin{aligned}
R_{\rm rem}^{\rm far}
&=4\pi\beta+2\pi\sqrt\kappa+\nu g(\epsilon_0)
-(\lambda+\rho)\log(2p_0)-\nu\log2-\rho\log(2p_0)\\
&=4\pi\beta+2\pi\sqrt\kappa
+\nu[g(\epsilon_0)-\log(4p_0)]
<R_{\rm rem}^{\rm near}.
\end{aligned}
\tag{17}
$$

The strict comparison uses \(g(\kappa)=\operatorname{arcosh}p_0<\log(4p_0)\). This proves an absolute rate below \(7.17\) for the entire signed-remainder packet, including every node and spin. It is uniform for the same fixed jets and bounded moving-window grids, since their additional normalization is \(e^{O(\sqrt a)}\). No Gaussian approximation to the signed source is used.

Let \(\mathfrak S_a^{(1)}[V;\varepsilon,R]\) be exactly (13), with only its measure replaced by the prescribed positive leading MWK density. Its null factors are retained. Equations (14)–(17) imply the complete diagnostic reduction

$$
\boxed{
\mathfrak b_a[V]
=\mathfrak S_a^{(1)}[V;\varepsilon,R]
+\widetilde{\mathfrak E}_a[V;\varepsilon,R],
\qquad
\limsup_{a\to\infty}a^{-1}
\log|\widetilde{\mathfrak E}_a[V;\varepsilon,R]|<7.522.
}
\tag{18}
$$

The coefficient \(P_J(\lambda_{J,n})V(\lambda_{J,n})/\Pi'_B(E_n)\) remains signed, and the denominator is still the actual row-dependent Padé polynomial. Equation (18) removes an already bounded component of the fixed source; it does not propose a new source or transport.

The positivity obstruction in the divided-difference note persists on this retained interval. For \(J=\lfloor .14a\rfloor\), its canonical actual multiplier has more than \(.240a-O(1)\) zeros already in \(\varepsilon\le p-p_0\le8\), for every fixed \(0<\varepsilon\le10^{-4}\). This exceeds the actual degree \(m=.227a+O(1)\). The full-source factor is nonzero there by [spectral-source-stieltjes.md](spectral-source-stieltjes.md), and the leading-source factor is strictly positive after its fixed sign normalization. Hence removing both absolutely controlled tails and the MWK remainder does not restore the strong globally one-sign divided-difference argument. The divided differences at the one prescribed denominator-root tuple, and cancellation after the complete integer-spin sum, remain the precise unresolved possibilities.
