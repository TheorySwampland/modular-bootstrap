# A positive Stieltjes representation of the spectral source

The exact source transform in the positive spectral packet has a fixed sign for the positive denominator-one MWK source. More precisely, after division by the positive Legendre second-kind function, it is an ordinary positive Stieltjes transform supported to the left of the positive spectral half-line. Its variation on a fixed spectral interval is consequently bounded independently of the large projection degree. The transformation from the physical source measure to this representing measure is linear and positive, so it retains the full signed MWK remainder without changing the formula.

The full representing measure is positive on every logarithmic-shift central row for sufficiently large charge. A separate endpoint estimate proves that the full source transform is nonzero and has the same sign on the high-spin row $J=\lfloor .14a\rfloor$, uniformly for all real $q>1$. The latter statement does not claim positivity of the full high-spin representing measure. None of these facts controls cancellation of the remaining Padé and Bessel factors in the complete packet.

The [entry](../ENTRY.md) was read in full. All parameters, denominators, samples, and source measures are those of [the joint spectral packet](joint-spectral-packet.md). The full MWK numerator remainder is bounded as in [the source-energy estimate](source-energy.md), equation (15). Actual nodal signs and Bessel phase are treated separately in [the discrete packet phase](discrete-packet-phase.md). The present finite-degree deductions await independent review.

## Exact exterior kernel

Use the packet parameters

$$
\beta=.36,\quad\kappa=.15,\quad\epsilon_0=.001,
\quad c=.255,\quad d=.025,\quad p_0=4.2,
\quad \frac Na\longrightarrow\nu=.2272.
\tag{1}
$$

Write $\mathsf P_n$ and $\mathsf Q_n$ for the standard Legendre polynomial and second-kind function, respectively. These symbols are distinct from the row polynomial $P_J$ and its actual Padé denominator $Q_{r,a}$. For a retained source point put

$$
v=v(E)=\frac{c-E/a}{d}\in[4.2,10.16],
\qquad \xi(E)=-v,
\qquad \delta=\frac{J^2}{4\beta a}.
\tag{2}
$$

The exact exterior Christoffel–Darboux formula and Legendre parity give, for $q>1$,

$$
\boxed{
\mathcal K_N(q,-v)
=(-1)^N\frac{N+1}{q+v}
\left[\mathsf P_{N+1}(v)\mathsf Q_N(q)
+\mathsf P_N(v)\mathsf Q_{N+1}(q)\right].
}
\tag{3}
$$

All factors inside the brackets are positive. Every actual denominator root lies to the right of the source interval, and its turning factor is positive there. Thus $\operatorname{sgn}P_J(E)=(-1)^m$. Define the finite signed measure

$$
d\omega_J(E)=\frac{\Pi_B(E-\delta)}{|P_J(E)|}
\,d\mu_{a,J}^{>}(E).
\tag{4}
$$

It is positive for the denominator-one source. The sign-normalized transform is exactly

$$
\begin{aligned}
\mathcal C_J(q)
&:=\frac{(-1)^{N-m}S_J(q)}{\mathsf Q_N(q)}\\
&=(N+1)\int
\frac{\mathsf P_N(v)}{q+v}
\left[R_N(v)+T_N(q)\right]d\omega_J(E),\\
R_N(v)&=\frac{\mathsf P_{N+1}(v)}{\mathsf P_N(v)},
\qquad T_N(q)=\frac{\mathsf Q_{N+1}(q)}{\mathsf Q_N(q)}.
\end{aligned}
\tag{5}
$$

The signed measure in (4) is retained in every subsequent exact formula.

## Second-kind ratio and positive measure

There is a positive symmetric measure $\vartheta_N$ on $[-1,1]$ such that

$$
\boxed{
T_N(q)=\int_{-1}^1\frac{d\vartheta_N(t)}{q-t},
\qquad \vartheta_N([-1,1])=\frac{N+1}{2N+3}.
}
\tag{6}
$$

One direct proof uses the monic Legendre recurrence. Its Jacobi coefficients are $b_n=n^2/(4n^2-1)$ and its diagonal is zero. The ratio of successive second-kind functions is $b_{N+1}$ times the resolvent of the Jacobi matrix obtained by removing the first $N+1$ rows. That matrix is a compression of multiplication by $t$ on $[-1,1]$, hence has spectrum there. Returning from monic to standard normalization multiplies by $(2N+1)/(N+1)$, giving the mass in (6). The zero diagonal makes the measure symmetric. This also proves (6) without a continuum replacement for the unrelated Padé spectral measure.

Partial fractions and symmetry yield

$$
\frac{R_N(v)+T_N(q)}{q+v}
=\frac{R_N(v)-T_N(v)}{q+v}
+\int_{-1}^1\frac{d\vartheta_N(t)}{(v+t)(q-t)}.
\tag{7}
$$

The exact Legendre Wronskian is

$$
\mathsf P_{N+1}(v)\mathsf Q_N(v)
-\mathsf P_N(v)\mathsf Q_{N+1}(v)=\frac1{N+1}.
\tag{8}
$$

Consequently $R_N(v)-T_N(v)>0$. Substitution into (5) gives the ordinary Cauchy transform

$$
\boxed{
\mathcal C_J(q)=\int\frac{d\sigma_J(t)}{q-t},
}
\tag{9}
$$

where the representing measure is explicitly

$$
\begin{aligned}
\sigma_J
={}&(E\mapsto-v(E))_*\left[
\frac{d\omega_J(E)}{\mathsf Q_N(v(E))}\right]\\
&+(N+1)\left[
\int\frac{\mathsf P_N(v(E))}{v(E)+t}\,d\omega_J(E)
\right]d\vartheta_N(t).
\end{aligned}
\tag{10}
$$

Its support is contained in

$$
[-10.16,-4.2]\cup[-1,1].
\tag{11}
$$

Every multiplier in (10) is positive. Therefore the map $\mu_{a,J}^{>}\mapsto\sigma_J$ is linear and positive. In particular, the leading measure $\sigma_J^{(1)}$ is positive and nonzero for every row with a nonempty physical source interval. The full measure decomposes exactly as $\sigma_J=\sigma_J^{(1)}+\sigma_J^{\rm rem}$, with no dropped endpoint term.

## Sign and variation

For a positive source, (9) proves strict positivity and complete monotonicity of $\mathcal C_J$ on $q>1$. It is also log-convex, by Cauchy–Schwarz applied to the powers of $(q-t)^{-1}$. In particular,

$$
\boxed{
\frac1{q+10.16}
\le-\frac{\mathcal C_J'(q)}{\mathcal C_J(q)}
\le\frac1{q-1},
\qquad
0<\frac{(-1)^k\mathcal C_J^{(k)}(q)}{\mathcal C_J(q)}
\le\frac{k!}{(q-1)^k}.
}
\tag{12}
$$

The first inequality follows because the logarithmic derivative is a positive weighted average of $(q-t)^{-1}$. These bounds are independent of $a,m,N,J$ except through the fixed support interval. Thus the rapid degree-dependent spectral variation of the source factor is isolated in the explicit positive factor $\mathsf Q_N(q)$.

Rodrigues' positive representation

$$
\mathsf Q_N(q)=2^{-N-1}
\int_{-1}^1\frac{(1-y^2)^N}{(q-y)^{N+1}}\,dy
\tag{13}
$$

also shows complete monotonicity of $\mathsf Q_N$. The product in (5) proves complete monotonicity of $(-1)^{N-m}S_J$ for the positive source. In particular,

$$
\operatorname{sgn}S_J^{(1)}(q)=(-1)^{N-m}
\qquad(q>1).
\tag{14}
$$

This sign does not remove the $m$ discrete sign changes of the actual Padé nodal factor established in the discrete-phase note.

## Full source on central rows

Fix any $L>0$ and suppose $\delta_J\le L\log a$. Then $|J|=O(\sqrt{a\log a})$, uniformly smaller than every retained $E\ge\epsilon_0a$. The exact denominator-one numerator is

$$
\rho^{(1)}_{a,J}(E)=2D_a(E+J)D_a(E-J),
\qquad
D_a(u)=\cosh(2\pi\sqrt{au})-
\cosh(2\pi\sqrt{(a-2)u}).
\tag{15}
$$

On this central range its null factors are bounded away from zero, and its exponent is $4\pi a\sqrt{E/a}-O(\log a)$. The accepted full remainder satisfies

$$
|\rho^{\rm rem}_{a,J}(E)|\le CaE e^{2\pi\sqrt{aE}}.
\tag{16}
$$

The reference density $dE/\sqrt{E^2-J^2}$ is shared by both numerators. Since $2\pi\sqrt{\epsilon_0}>.1986$, equations (15)–(16) give, eventually and uniformly on these rows,

$$
|d\mu_{a,J}^{\rm rem,>}|\le e^{-.19a}d\mu_{a,J}^{(1),>}.
\tag{17}
$$

Applying the positive linear map (10) preserves this domination:

$$
|\sigma_J^{\rm rem}|\le e^{-.19a}\sigma_J^{(1)}.
\tag{18}
$$

Hence the full $\sigma_J$ is positive, and the exact full source obeys (12)–(14), for every sufficiently large $a$ on the stated logarithmic-shift range. No such pointwise density comparison is used at a physical spin edge.

## Full transform on one high-spin row

Put $j_*=.14$, $J=\lfloor j_*a\rfloor$, and $g=\kappa a$. The source interval is $|J|<E\le g$. Define

$$
w_J(E)=\frac{\Pi_B(E-\delta_J)}{|P_J(E)|}\mathsf P_N(v(E)),
\qquad
L_N(q,v)=\frac{R_N(v)+T_N(q)}{q+v}.
\tag{19}
$$

The actual denominator roots and turning factor give that $|P_J(E)|^{-1}$ is increasing in $E$ on this source interval. The accepted physical product bound gives

$$
\frac{\Pi_B(E-\delta_J)}{\Pi_B(g-\delta_J)}
\le C e^{8.23(g-E)}.
\tag{20}
$$

The positive integral representation of the Legendre polynomial yields

$$
0<\partial_v\log\mathsf P_N(v)
\le\frac N{\sqrt{v^2-1}}.
\tag{21}
$$

Thus its physical logarithmic derivative has modulus at most $2.23$ on $v\ge4.2$, for sufficiently large $a$. Combining these inequalities gives

$$
w_J(E)\le Cw_J(g)e^{10.46(g-E)}.
\tag{22}
$$

On the fixed energy band $g-1\le E\le g$ the same factors are comparable up to a fixed constant. For the inverse denominator this follows directly from its root gap $\zeta-\xi\ge8.4$ and $m/a\to.227$, together with the turning gap $B+\delta_J-g\ge a(\beta-\kappa)$.

Here $4.2\le v\le4.6+o(1)$. The positive Legendre recurrence bounds $R_N(v)$ between fixed positive constants there, and $0<T_N(q)<1$ for $q>1$. It follows that $L_N(q,v)/L_N(q,4.2)$ is bounded above and below by fixed positive constants, uniformly for all $q>1$, all source energies, and all sufficiently large $a$. Set

$$
\mathcal B_{J,a}(q)
=(N+1)\mathsf Q_N(q)L_N(q,4.2)w_J(g)>0.
\tag{23}
$$

Applying (16) and (22) to the full physical interval gives

$$
|S_J^{\rm rem}(q)|
\le\operatorname{poly}(a)\mathcal B_{J,a}(q)
\exp\left\{a\left[2\pi\sqrt\kappa+
10.46(\kappa-j_*)+o(1)\right]\right\}.
\tag{24}
$$

In particular, the spin edge is included through the finite integral

$$
\int_{|J|}^{g}\frac{dE}{\sqrt{E^2-J^2}}
=\operatorname{arcosh}(g/|J|)=O(1).
\tag{25}
$$

No division by a vanishing leading density occurs there. On the edge band $[g-1,g]$, the two arguments of $D_a$ are bounded below by positive multiples of $a$. Equation (15), the comparability following (22), and its positive reference density give

$$
|S_J^{(1)}(q)|
\ge\operatorname{poly}(a)^{-1}\mathcal B_{J,a}(q)
\exp\left\{a\left[
2\pi(\sqrt{\kappa+j_*}+\sqrt{\kappa-j_*})+o(1)
\right]\right\}.
\tag{26}
$$

The exponent in (24) is below $2.539$, whereas that in (26) is above $4.011$. The floor in $J$ changes the displayed actions only by $O(a^{-1})$. Therefore, for all sufficiently large $a$,

$$
\boxed{
|S_J^{\rm rem}(q)|\le e^{-1.4a}|S_J^{(1)}(q)|,
\qquad
\operatorname{sgn}S_J(q)=(-1)^{N-m},
\quad J=\lfloor .14a\rfloor,\ q>1.
}
\tag{27}
$$

The statement is uniform over the entire real interval $q>1$, and in particular over every positive sample interval used for the high-spin divided-difference obstruction. It proves that the full source factor cannot supply zeros which cancel those of the paired Bessel expression. It asserts no sign for the complete node sum or its sum over spin.
