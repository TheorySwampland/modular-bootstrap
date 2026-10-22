# Specified member of the shifted raw family

The shifted transport estimates allow several finite factors and target weights. For the current high-frequency and actual radial-window analysis, fix the following single member. Its nonzero-spin finite factor is \(1\); the scalar row retains the already prescribed cut-cancelling denominator and integer multiplicity.

This choice lies directly in the family covered by the [shifted box estimate](shifted-transport-box.md) and [complete finite spectral-window estimate](complete-spectral-window.md). It does not require a separation claim for a shifted nonconstant finite factor on every spin row. Any failure established only for this member must be stated with that scope.

The [entry](../ENTRY.md) was read in full. This note fixes the previously optional data; it asserts no new complete inverse-energy estimate.

## Fixed denominator

Keep

$$
\begin{gathered}
B=.36a,\qquad g=.15a,\qquad \epsilon_0=.001,\\
[s,z]=[.23,.28],\qquad c=.255,\qquad d=.025,\qquad
\xi(E)=\frac{E/a-c}{d},\\
m=\lfloor .227a\rfloor,\qquad
K=\lfloor .0001a\rfloor,\qquad
N=m+k_a+2K+208,\qquad k_a=\deg L_a\le68.
\end{gathered}
\tag{1}
$$

Here \(L_a\), \(q_a\), and \(\mathcal P_\Lambda\) retain their original definitions and affine arguments from [window block transport](window-block-transport.md) and [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md). In particular, \(N\) is exactly the scalar degree \(n_{\rm old}+140\), used in every row.

For \(|J|\le g\), put

$$
\delta_J=\frac{J^2}{4B},\qquad
\tau_J=B+\delta_J,\qquad
\Pi_J(E)=\Pi_B(E-\delta_J),\qquad
\lambda_{J,k}=E_k(B)+\delta_J.
\tag{2}
$$

Let \(\mu_a=\sum_k h_{k,a}\delta_{p_{k,a}}\) be the complete positive scalar pole measure used in the accepted Padé construction, with

$$
p_{k,a}=\frac{E_k(B)/a-c}{d}.
\tag{3}
$$

Use its exact row translate

$$
\mu_{a,r_J}=\sum_kh_{k,a}\delta_{p_{k,a}+r_J},
\qquad r_J=\frac{J^2}{4Ba d}.
\tag{4}
$$

In every row, choose the same original scalar target weight

$$
\rho_{0,a}(x)=L_a(x)(q_a-x)>0,\qquad -1<x<1.
\tag{5}
$$

Let \(Q_{J,a}\) be the degree-\(m\) monic positive Frobenius–Padé denominator for (4) with weight (5). This specifies the denominator through the same construction as in the shifted box theorem. At \(J=0\), uniqueness gives the original \(Q_{m,a}\).

Up to irrelevant nonzero normalization constants, the energy denominators are

$$
\boxed{
\begin{aligned}
P_0(E)
&=\mathcal P_\Lambda(E/B-1)^2
(B-E)^KQ_{0,a}(\xi(E)),\\
P_J(E)
&=(\tau_J-E)^KQ_{J,a}(\xi(E)),
\qquad J\ne0.
\end{aligned}
}
\tag{6}
$$

Thus the nonscalar optional factor \(A_{J,a}\) is identically one. The growing denominator has \(m+K\) roots, all at or above \(\tau_J\). Only the scalar row has the fixed square augmentation. Every row still has enough degree surplus for the 70 reproduced positive-zero coordinates.

## Actual signed measure

Let the retained MWK measure on row \(J\) be

$$
\mu_{a,J}^{>}
=\mathbf1_{\max\{|J|,\epsilon_0a\}<E\le g}
\mu_{a,J}^{\rm MWK}.
\tag{7}
$$

The scalar multiplicity is the prescribed nearest integer to

$$
M_*=\frac{\int r_a(E)\,d\mu_{a,0}^{>}(E)}{r_a(g)},
\qquad |M-M_*|\le\frac12,
\tag{8}
$$

where \(r_a\) is the exact scalar-cut residual for \(P_0,N\) from scalar multiplicity cancellation. Set

$$
\sigma_{a,J}
=\mu_{a,J}^{>}-\mathbf1_{J=0}M\delta_g,
\qquad
\mathcal T_JF(E)=
\frac{\Pi_J(E)}{P_J(E)}
\mathsf P_N\!\left(\frac{P_JF}{\Pi_J}\right)(\xi(E)),
\qquad
\nu_{a,J}=(\mathcal T_J^*-I)\sigma_{a,J}.
\tag{9}
$$

This fixes the actual source, not merely an admissible upper envelope for it. The omitted MWK block \(E\le\epsilon_0a\), together with the separately prescribed threshold and anchor terms of the full construction, remains outside \(\nu_a\) and retains its own energy obligation.

The exact exterior sample coefficients are

$$
d_{J,k}
=\int\mathcal D_{J,k,70}(E)\,d\nu_{a,J}(E).
\tag{10}
$$

Their source identity is

$$
\int Rf\,d\nu_a
=\sum_{J,k}d_{J,k}(Rf)_J(\lambda_{J,k})
-12\mathcal M(f)\int S_B(E)\,d\nu_{a,0}(E).
\tag{11}
$$

Here \(\mathcal M(f)\) denotes the scalar rank functional, to distinguish it from the integer \(M\). The scalar-cut coordinate is already controlled by the chosen multiplicity. The complete sample contribution in (11) is the source whose finite spectral window has bound \(e^{7.487a}\) at \(2.4a\).

The translated product \(\Pi_J\) is an interpolation device. This definition does not assert that a polynomial multiple of \(\Pi_J\) is a genuine low-energy radial test of the complete operator. Such a test, and its actual energy, must be established separately when diagnosing this specified source.
