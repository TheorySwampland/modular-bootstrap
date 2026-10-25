# Actual atom cost for a tiny-variance splice

Exponentially small boost variance can force an excessive repair cost already at energy proportional to the charge. This remains true when the support is much broader than the standard deviation. For an actual canonical integer input, any admitted ordinary-source correction that makes the restored smoothing canonical on a scalar interval beyond the splice cutoff has root-energy rate at least

$$
4\pi\sqrt b+\frac s2,
\tag{AVS-1}
$$

where the interval is centered at energy \(ba\) and the boost standard deviation is \(e^{-sa+o(a)}\). This exceeds the usual exterior reserve rate \(4\pi\sqrt\beta\) whenever \(b>\beta\). The result concerns an energy-controlled smoothing and repair procedure, not all canonical splices or the optimal spectral gap.

The [entry](../ENTRY.md) was read in full. The actual input is supplied by [infinite packet inclusion](infinite-packet-inclusion.md). The full MWK estimates are in [Appendix D](../input/paper/appendices/D-global-estimates.tex), and the positive-form observation is the one used in [actual atom boost cost](actual-atom-boost-cost.md). The final exterior condition is that of [radial gap transfer](radial-gap-canonical-tail-transfer.md). Unlike the earlier shrinking-support estimate, the observation here stays at energy \(O(a)\) and uses concentration from the variance.

## Input and statement

Fix \(0<\kappa_0\le .142351\), \(p>5\), \(A>0\), and a splice ratio \(\beta>0\). Choose

$$
b>\max\{\beta,\kappa_0\},\qquad
\kappa_0<K<b.
\tag{AVS-2}
$$

For every sufficiently large \(a\), choose the actual positive integer spectrum \(Q_a\) from the critical packet theorem, with its unit canonical vacuum, first shifted energy \(\kappa_0a\), and literal scalar packet

$$
d_n\delta_{(n,0)}\le Q_a,
\qquad
d_n\ge A n^{-p}e^{4\pi\sqrt{an}},
\qquad n\ge\lceil Ka\rceil+2.
\tag{AVS-3}
$$

One such input contains all the packet atoms. Set \(n_a=\lceil ba\rceil\), so (AVS-3) applies eventually.

Let \(w_a\) be any even positive probability measure with

$$
\operatorname{supp}w_a\subset[-T_a,T_a],\qquad
T_a\longrightarrow0,\qquad
\sigma_a^2=\int t^2\,dw_a(t),\qquad
\sigma_a=e^{-sa+o(a)},\quad s>0.
\tag{AVS-4}
$$

No comparison between \(T_a\) and \(\sigma_a\), beyond the necessary \(\sigma_a\le T_a\), is imposed. In particular, the support may shrink only polynomially while the variance shrinks exponentially. Write \(R_a\) for the complete canonical MWK primary reference, including its scalar threshold, and retain the exact restored measure

$$
\zeta_a=R_a+\mathcal L_{w_a}(Q_a-R_a).
\tag{AVS-5}
$$

It has the original unit vacuum. Both terms in the canonical restoration \(R_a-\mathcal L_{w_a}R_a\) remain present.

Suppose a correction produces \(\Gamma_a=\zeta_a+r_a\), whose scalar density on the interval defined below satisfies the canonical exterior bound of radial gap transfer. Assume the **entire** correction there, including any anchor response, is realized by an admitted ordinary source \(v_a\) of finite positive-form energy: for the scalar interval indicator \(u_a\),

$$
\mathcal Q(u_a,v_a)=r_a(I_a).
\tag{AVS-6}
$$

This is an explicit realization hypothesis. Smoothing does not itself establish it. It is satisfied when the complete positive-energy response is \(Pv_a\,d\omega\), with every ordinary anchor component included in \(v_a\). Any scalar threshold term is outside the observation interval.

Then

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\sqrt{\mathcal Q(v_a)}
\ge4\pi\sqrt b+\frac s2.
}
\tag{AVS-7}
$$

The source may be supported on the splice band or on a larger band; no source-cutoff factor enters the estimate. A correction without a finite-energy ordinary realization lies outside this assertion. The scalar interval alone is sufficient, so imposing the full all-spin exterior condition cannot weaken the conclusion.

## Concentrated mass with full restoration

Put \(\delta_a=2\sigma_a\), \(S_a=4\pi\sqrt{an_a}\), and

$$
I_a=[n_ae^{-2\delta_a},n_ae^{2\delta_a}],
\qquad
\omega_0(I_a)=4\delta_a=8\sigma_a.
\tag{AVS-8}
$$

Chebyshev's inequality gives \(w_a(|t|\le\delta_a)\ge3/4\). The exact scalar Lorentz action sends energy \(n_a\) to \(n_ae^{\pm2t}\), with total mass unchanged. Thus

$$
(\mathcal L_{w_a}Q_a)(I_a)\ge\frac34d_{n_a}.
\tag{AVS-9}
$$

For sufficiently large \(a\), the full MWK scalar numerator satisfies \(|\rho_{R_a,0}(E)|\le3e^{4\pi\sqrt{aE}}\) on every preimage used here. Indeed these energies are at least \(n_ae^{-2(T_a+\delta_a)}>Ka\) eventually. For each fixed boost time, each preimage of \(I_a\) has logarithmic length \(4\delta_a\). Its largest energy is at most \(n_ae^{2(T_a+\delta_a)}\). Averaging these separate preimages, rather than bounding their union, gives

$$
\begin{aligned}
|(\mathcal L_{w_a}R_a)(I_a)|
&\le12\delta_a\exp\!\left[S_ae^{T_a+\delta_a}\right]\\
&=\exp\!\left[(4\pi\sqrt b-s)a+o(a)\right]
=o(d_{n_a}).
\end{aligned}
\tag{AVS-10}
$$

The same bound holds for \(|R_a|(I_a)\). This controls the complete canonical subtraction, with no sign assumption on the MWK reference. Consequently

$$
\zeta_a(I_a)\ge\frac12d_{n_a}
\tag{AVS-11}
$$

eventually. The interval lies outside \(\Omega_{\beta a}\), since it is scalar and its lower energy is \(ba+o(a)>\beta a\).

On the other hand, the canonical exterior estimate implies

$$
|\Gamma_a(I_a)|
\le\operatorname{poly}(a)\,\sigma_a e^{S_a+o(a)}
=o(d_{n_a}).
\tag{AVS-12}
$$

Here the ordinary scalar measure is obtained from its numerator by multiplying \(dE/E\). The leading numerator is at most \(2e^{4\pi\sqrt{aE}}\), and the allowed exterior error has the same exponential action with a smaller polynomial factor. Thus the required correction has \(|r_a(I_a)|\ge d_{n_a}/3\) eventually.

## Energy observation

Use \(u_a=\mathbf1_{I_a}\) on the scalar row, zero elsewhere. Its support is below \(2n_a\). The accepted positive-form estimate \(\|P_B\|\le CB^3\), valid on every rectangular band, yields

$$
\mathcal Q(u_a)
\le\|P_{2n_a}\|\,\omega_0(I_a)
\le C a^3\sigma_a.
\tag{AVS-13}
$$

Positive-form Cauchy–Schwarz and (AVS-6) now give

$$
\sqrt{\mathcal Q(v_a)}
\ge c\,\frac{d_{n_a}}{a^{3/2}\sqrt{\sigma_a}}
\ge\exp\!\left[
\left(4\pi\sqrt b+\frac s2\right)a+o(a)
\right],
\tag{AVS-14}
$$

which proves (AVS-7). For compact sources the form pairing is taken in any common band containing both supports. The estimate on \(\mathcal Q(u_a)\) still uses only the test's support. The same statement extends to the admitted global form domain by continuity. No pointwise spike is being identified with an energy norm.

The same result allows a sublinear charge change. Replace (AVS-5) by \(\zeta_a=R_{A_a}+\mathcal L_{w_a}(Q_a-R_a)\), where \(A_a=a+o(a)\), so its exact vacuum is the one at \(A_a\). The added reference mass on \(I_a\) and the new canonical target mass are still at most \(\exp[(4\pi\sqrt b-s)a+o(a)]\). Every step above, including (AVS-7), is unchanged.

## Remaining splice problem

The elementary mixture \((1-\varepsilon)\delta_0+\varepsilon w_T\) makes its input-independent local polar-restoration source proportional to \(\varepsilon\), but leaves \((1-\varepsilon)Q_a\) in the exterior. Replacing the point mass by a narrow continuous core removes literal atoms but is subject to (AVS-7) whenever the resulting profile obeys (AVS-4). Neither local cancellation supplies a cheap canonical exterior at the proposed cutoff.

This does not rule out truncating or changing the tail before smoothing, replacing the boost construction by another positive-head completion, or using a larger correction with a separate signed-cancellation estimate. The construction of an early canonical exterior for an arbitrary positive real input remains open. In particular, neither a local Tauberian estimate uniform over all spin rows and their openings nor the complete inverse estimate needed to turn such information into an admissible splice is proved here. No new finite-gap construction or improved gap slope follows.

The derivation uses the established packet and kernel results and the displayed interval inequalities. No numerical calculation or additional independent audit was performed.
