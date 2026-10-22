# Finite signed temperature repair obstruction

Date: 2026-10-23. Batch 34. Status: the raw compact inverse functional cannot be repaired by arbitrary real coefficients on any fixed finite set of real temperatures. The coefficients may depend arbitrarily on charge. The conclusion uses the complete corrected vacuum condition, includes the whole primary half-line, and eliminates every raw primary residue exactly.

The [entry](../ENTRY.md) was read in full. This is a new deduction from the recorded [positive-temperature vacuum cost](real-temperature-repair-obstruction.md), [signed-pair phase bound](signed-temperature-pair-obstruction.md), and [actual real-integral transfer](signed-thermal-tail.md). The scalar mechanism is diagonal dominance of evaluations normalized by their complete vacuum costs; the [temperature-grid scalar theorem](temperature-triple-diagonal-dominance.md) also records its exact triple interval and quantified separation scale. No numerical producer, parameter scan or old certificate was rerun.

## Statement

Retain the physical contact-derived numerator family, its complete vacuum contour hypotheses, and the raw complementary compact-inverse functional $\Omega_C$ from the cited vacuum-cost theorem. In particular, the inverse pair is $A=744+i$, its multiplicity is $m_C=\lfloor\epsilon C\rfloor$, and the actual finite positive numerator measure satisfies

$$
0\le N_C\le\frac1{700},\qquad
\operatorname{Re}B>8124,\qquad |B|<23300.
\tag{1}
$$

The support box alone is not a replacement for the retained complete vacuum contour assumptions. Put

$$
a=\frac{C-1}{12},\qquad
r_C=\frac18+3\left(N_C-\frac{m_C}{C}\right).
\tag{2}
$$

Fix any finite set of distinct temperatures $t_1,\ldots,t_q\in(0,1)$, independently of charge, and allow arbitrary real coefficients $c_{i,C}$. Define

$$
\mathcal L_C=\sum_{i=1}^q c_{i,C}\mathcal E_{t_i},
\qquad
\mathcal E_t(F_\Delta)=\phi_{\Delta-a}(t),
\qquad
\phi_x(t)=e^{-2\pi tx}-t^{-1}e^{-2\pi x/t}.
\tag{3}
$$

For every such fixed set, sufficiently small fixed $\epsilon>0$, and all sufficiently large $C$, the functional $\Omega_C+\mathcal L_C$ cannot have both a positive complete vacuum action and nonnegative primary action at every $\Delta\ge Cr_C+2$.

The same conclusion holds on any proposed primary half-line containing the raw negative primary below and the later test intervals. In particular, it applies to the lower-gap half-lines proposed for this compact inverse family. A finite real temperature greater than one reduces to this statement through the exact identity $\mathcal E_t=-t^{-1}\mathcal E_{1/t}$; the evaluation at one is zero.

The strength and charge thresholds can depend on the fixed temperature set. Neither a growing number of temperatures, coalescing temperatures, derivatives, nor an additional arbitrary complex-jet correction is included.

## Vacuum weight forced into a negative coefficient

Keep both vacuum null factors by writing

$$
\begin{aligned}
W_a(t)&=-\mathcal E_t(F_{\rm vac})\\
&=t^{-1}e^{2\pi a/t}(1-e^{-2\pi/t})^2
-e^{2\pi at}(1-e^{-2\pi t})^2>0.
\end{aligned}
\tag{4}
$$

The raw negative-primary theorem supplies $\Delta_C=Cr_C+\xi_C$, $2\le\xi_C\le8$, with

$$
M_C=-\Omega_C(F_{\Delta_C})>0.
\tag{5}
$$

For sufficiently small fixed inverse strength, the complete vacuum-cost theorem gives

$$
|\Omega_C(F_{\rm vac})|
\le e^{-.01C}e^{2\pi\Delta_C}M_C.
\tag{6}
$$

At this primary, $a\ge\Delta_C-a>1/(4\pi)$. The exact scalar inequality from that theorem is

$$
\phi_{\Delta_C-a}(t)>0,\qquad
W_a(t)\ge c_0e^{2\pi\Delta_C}\phi_{\Delta_C-a}(t),
\qquad c_0=(1-e^{-2\pi})^2.
\tag{7}
$$

Let $u_{i,C}=c_{i,C}W_a(t_i)$, and let $S_+$ and $S_-$ be the sums of the positive and negative parts of these real numbers. Nonnegative corrected action at $\Delta_C$ forces the sum of its positive correction terms to be at least $M_C$, so

$$
S_+\ge c_0e^{2\pi\Delta_C}M_C.
\tag{8}
$$

Positive corrected vacuum action says

$$
S_+-S_-<\Omega_C(F_{\rm vac}).
\tag{9}
$$

Consequently, for large $C$,

$$
S_-\ge\frac{c_0}{2}e^{2\pi\Delta_C}M_C>0.
\tag{10}
$$

Choose an index $j=j_C$ with the largest negative magnitude, and denote that magnitude by $U_C=-u_{j,C}>0$. Then

$$
U_C\ge\frac{c_0}{2q}e^{2\pi\Delta_C}M_C,
\qquad S_+\le(q+1)U_C
\tag{11}
$$

for all sufficiently large $C$. The second inequality follows from $S_-\le qU_C$, (6), and the first inequality. It remains uniform even if the individual coefficients grow faster than exponentially or cancel to arbitrary accuracy. No limiting coefficient vector is taken.

## A separate primary saddle for each normalized evaluation

Set

$$
\psi_{i,C}(x)=\frac{\phi_x(t_i)}{W_a(t_i)}.
\tag{12}
$$

For fixed $t\in(0,1)$, the complete vacuum formula is exactly

$$
W_a(t)=v(t)e^{2\pi a/t}
\left(1-\eta(t)e^{-2\pi a(t^{-1}-t)}\right),
\tag{13}
$$

where $v(t)=t^{-1}(1-e^{-2\pi/t})^2$ and $0<\eta(t)=t[(1-e^{-2\pi t})/(1-e^{-2\pi/t})]^2<1$. Thus, uniformly for $x\ge\gamma C$ with any fixed $\gamma>0$ and over the fixed finite set,

$$
\psi_{i,C}(x)
=v(t_i)^{-1}
\exp\left[-2\pi\left(t_i x+\frac a{t_i}\right)\right]
\left(1+O(e^{-cC})\right),\qquad c>0.
\tag{14}
$$

For every $i\ne j$, the exact leading exponent at $x=a/t_j^2+s$ satisfies

$$
\left(t_i x+\frac a{t_i}\right)
-\left(t_j x+\frac a{t_j}\right)
=a\frac{(t_i-t_j)^2}{t_i t_j^2}+(t_i-t_j)s.
\tag{15}
$$

The first term is strictly positive for every competing temperature. In particular, define

$$
\mu_j=\frac{1+t_j^{-2}}{12},\qquad
\mathcal W_{j,C}=[\mu_jC,\mu_jC+7m_C].
\tag{16}
$$

On this interval, $x=\Delta-a=a/t_j^2+\mu_j+s'$ with $0\le s'\le7m_C$. Since the set is fixed and finite, (15) shows that one can choose a positive fixed upper bound on $\epsilon$ such that, uniformly in all indices and all these intervals,

$$
\max_{i\ne j}\frac{\psi_{i,C}(\Delta-a)}{\psi_{j,C}(\Delta-a)}
\le K e^{-\kappa C},\qquad K<\infty,\quad\kappa>0.
\tag{17}
$$

For example, when $q\ge2$, let $d=\min_{i\ne j}(t_i-t_j)^2/(t_i t_j^2)>0$ and require $\epsilon\le d/1000$. Then the adverse shift in (15), divided by $C$, is at most $7\epsilon$, whereas $a/C\to1/12$. Fixed offsets and prefactors do not alter the positive margin. For $q=1$ there is no competing term and this step is unnecessary; indeed (8)–(10) already contradict the existence of only one coefficient.

All $\psi_{i,C}$ are positive on the test intervals. Discarding only the other negative terms, equations (11) and (17) imply

$$
\begin{aligned}
\mathcal L_C(F_\Delta)
&=\sum_i u_{i,C}\psi_{i,C}(\Delta-a)\\
&\le-U_C\psi_{j,C}(\Delta-a)
+S_+K e^{-\kappa C}\psi_{j,C}(\Delta-a)\\
&\le-\frac12U_C\psi_{j,C}(\Delta-a)
\qquad(\Delta\in\mathcal W_{j,C})
\end{aligned}
\tag{18}
$$

for large $C$. This is a quantitative negative interval selected by the actual coefficients, rather than an asymptotic sign assertion for a chosen coefficient pattern.

## Comparison with the complete raw action

Use the common positive normalization $b_C=X(d_0)K_A^{m_C}$ from the compact-pole calculation. For any sufficiently small fixed $\eta>0$, its raw negative-primary estimate and the directed point-phase bound give

$$
M_C\ge b_Ce^{C(P_C-\eta)},\qquad
P_C+2\pi r_C>.16
\tag{19}
$$

after choosing sufficiently small fixed inverse strength; the latter inequality holds for $m_C/C\le10^{-5}$. At the test interval, (14) gives, uniformly in its finite set of possible indices,

$$
\psi_{j,C}(\Delta-a)
\ge k_j\exp\left[-\frac{\pi C}{3t_j}-14\pi t_jm_C\right],
\qquad k_j>0.
\tag{20}
$$

Combining (11), (18)–(20), taking $\eta=10^{-3}$, and decreasing the fixed inverse strength if needed yields

$$
\boxed{
-\mathcal L_C(F_\Delta)
\ge b_C\exp\left[C\left(.15-\frac\pi{3t_j}\right)\right]
\quad(\Delta\in\mathcal W_{j,C}).
}
\tag{21}
$$

The fixed factors in (11), (18), and (20) cost $o(C)$ in the exponent. The interval loss is at most $14\pi\epsilon C$ and is already absorbed by the displayed margin.

The complete real-integral estimate proved in the signed-pair argument and transferred to the actual kernels applies at every one of these fixed temperatures. Write the raw primary action exactly as

$$
\Omega_C(F_\Delta)
=\sum_{k=0}^1 c_{k,C}(\Delta)I_{k,C}(\Delta)
+\mathcal P_C(\Delta),
\qquad 0\le c_{k,C}(\Delta)\le2,
\tag{22}
$$

where $I_{k,C}>0$ are the actual two real integrals and $\mathcal P_C$ is their entire residue ledger. For all $\Delta\ge\mu_jC$,

$$
\sum_{k=0}^1c_{k,C}(\Delta)I_{k,C}(\Delta)
\le b_C\exp\left[C\left(.14-\frac\pi{3t_j}\right)\right]
\tag{23}
$$

once $C$ is large. This retains the two open endpoints and their full character factors, and follows from the stronger rate $.13-\pi/(3t_j)+o(1)$. No extra saddle calculation or guessed residue sign is used.

Finally, the exact positive probability measure from the signed-pair proof has support in $[0,7m_C]$ and satisfies

$$
\int\mathcal P_C(D+s)\,d\sigma_C(s)=0
\quad\text{for every real }D.
\tag{24}
$$

Explicitly, if the three left-pole exponents are $\alpha_h=A_h+iB_h$ with $B_h>0$, take the convolution of the $m_C$th powers of $(\delta_0+e^{-A_h\pi/B_h}\delta_{\pi/B_h})/(1+e^{-A_h\pi/B_h})$. Its Laplace transform has the required zeros through the full polynomial order, and the accepted pole enclosure gives total support less than $7m_C$.

Average (21)–(23) against this measure with $D=\mu_jC$. Equation (24) removes every residue, leaving

$$
\int(\Omega_C+\mathcal L_C)(F_{\mu_jC+s})\,d\sigma_C(s)<0.
\tag{25}
$$

This contradicts nonnegative primary action throughout that interval and proves the statement.

## Consequence

Extra fixed real-temperature components cannot repair the signed pair by transferring its negative tail to another fixed temperature. The complete vacuum condition forces a large negative vacuum-normalized coefficient, and that coefficient has its own primary saddle at which every other fixed temperature is exponentially suppressed. Exact positive averaging then prevents the original complex residues from covering the resulting negative interval.

The proof allows arbitrary charge-dependent signs and magnitudes, and it uses the full corrected vacuum budget rather than imposing vacuum neutrality on the correction. It does not establish a new spectral bound or exclude coalescing temperature grids, growing derivative families, or a different raw kernel.
