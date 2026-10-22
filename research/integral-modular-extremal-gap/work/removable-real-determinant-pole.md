# Removability of the real determinant pole

The real macroscopic determinant zero near \(2B\) contributes no principal part to the rational model \(Y_{H,\delta}\) of the specified transport. Its pole is removable for every physical row and every genuine scale considered in the moving-scale decomposition. The cancellation remains exact when that determinant zero coincides with a positive spectral node or with a Padé denominator zero.

The two outgoing Bessel waves are both retained in the argument. Their common rational-model coefficient vanishes by an exact finite-factor identity. This removes the real determinant column from the model pole sum; it does not remove an actual positive spectral principal part from the identity \(Y+Z=P_\delta V_H/\Pi_\delta\).

The [entry](../ENTRY.md) was read in full. The zero-velocity polynomial and residue-sign-change factor are those of [resolvent orthogonality](resolvent-orthogonality.md). The exact coefficient-row determinants are in [window block transport](window-block-transport.md). The rational model and its principal parts are those of [the finite-shift reduction](finite-shift-pole-reduction.md) and [the shrinking-scale reduction](shrinking-scale-pole-reduction.md). No source or denominator is changed.

## The determinant root is exactly the sign-change root

Use the base variables
\[
B=\beta a,\quad \Lambda=4\pi B,\quad
 t=E/B-1,\quad \xi=(E/a-c)/d.
\tag{1}
\]
The exact coefficient polynomials satisfy
\[
\mathcal P_\Lambda(t)
=(t-1)H_\Lambda(t)-\frac{2t}{\Lambda}K_\Lambda(t)
=H_\Lambda(t)\chi_\Lambda(t),
\tag{2}
\]
where
\[
\chi_\Lambda(t)=t-1-\Lambda^{-1}e_\Lambda(t),\qquad
 e_\Lambda(t)=\frac{2tK_\Lambda(t)}{H_\Lambda(t)}.
\]
For large \(a\), \(H_\Lambda(t)>0\) on \([0,\infty)\), and \(\chi_\Lambda'(t)>0\) there. Its unique positive root is \(\tau_\Lambda=1+O(\Lambda^{-1})\). Therefore the real determinant zero is exactly
\[
E_*=B(1+\tau_\Lambda),\qquad
q_a=\frac{E_*/a-c}{d}.
\tag{3}
\]
This is the same \(q_a\) that appears in the positive Stieltjes decomposition, not merely a point with the same leading asymptotic.

Put
\[
\eta_\Lambda(t)=\frac{\chi_\Lambda(t)}{t-\tau_\Lambda},
\tag{4}
\]
with the removable value at \(t=\tau_\Lambda\). The exact positive spectral weights are
\[
h_{n,a}=\beta^{-1}\eta_\Lambda(t_n),
\qquad t_n=E_n(B)/B-1.
\tag{5}
\]
The zero in (3) is simple because \(\mathcal P_\Lambda'(\tau_\Lambda)=H_\Lambda(\tau_\Lambda)\chi_\Lambda'(\tau_\Lambda)>0\).

## A common slope without dividing by a branch value

Let \(U_0,U_1,U_E\) be the exact coefficient rows for the base window, its fixed-energy \(\Lambda\)-derivative, and its energy derivative, including the scalar normalization in \(U_1\). Their determinants are
\[
\det(U_0,U_1)=-\frac{\mathcal P_\Lambda(t)}{2t},
\qquad
\det(U_0,U_E)=-\frac{2\pi H_\Lambda(t)}t.
\tag{6}
\]
Near \(E_*\), the second determinant is nonzero. Hence there are analytic coefficients \(\mathfrak a_B(E),\mathfrak b_B(E)\) such that
\[
U_1=\mathfrak a_B U_0+\mathfrak b_B U_E,
\qquad
\mathfrak b_B(E)=\frac{\mathcal P_\Lambda(t)}{4\pi H_\Lambda(t)}
=\frac{(t-\tau_\Lambda)\eta_\Lambda(t)}{4\pi}.
\tag{7}
\]
This row identity holds simultaneously for both Bessel solutions. At \(E_*\), it gives
\[
U_1(E_*)=s_B U_0(E_*),\qquad
s_B:=\mathfrak a_B(E_*).
\tag{8}
\]
No physical branch value is divided out in (8). In particular it remains valid if the physical window vanishes at \(E_*\).

Away from zeros of the physical branch, (7) gives its logarithmic derivative
\[
r_1(E)=\mathfrak a_B(E)+\mathfrak b_B(E)\frac{\partial_E V_B(E)}{V_B(E)}.
\tag{9}
\]
The identity is meromorphic and will only be used after the relevant singular terms have been combined.

## The regular Stieltjes part at the determinant root

Write the exact genus-zero factorization as
\[
V_B(E)=\mathscr F_B(E)\Pi_B(E),\qquad
\mathscr F_B(E)=C_B E\mathsf H_B(E).
\tag{10}
\]
The polynomial \(\mathsf H_B\) contains the nonzero origin zeros and the nonreal window zeros. It has no zero near the positive point \(E_*\). Thus
\[
\frac{\partial_E V_B}{V_B}
=\frac1E+\frac{\mathsf H_B'}{\mathsf H_B}
+\frac1B\sum_n\frac1{t-t_n}.
\tag{11}
\]
The sum converges locally meromorphically by the accepted positive-zero growth.

Define the finite rational part of the accepted Stieltjes decomposition by
\[
\mathcal R_B(E)
=\frac1{4\pi a}\left[C_a+\frac{J_a(\xi)}{L_a(\xi)}\right].
\tag{12}
\]
Then
\[
r_1(E)=\mathcal R_B(E)+\frac{q_a-\xi}{4\pi a}F_a(\xi).
\tag{13}
\]
Equations (3)–(5) give the exact conversion
\[
\frac{q_a-\xi}{4\pi a}F_a(\xi)
=\frac{t-\tau_\Lambda}{4\pi B}
\sum_n\frac{\eta_\Lambda(t_n)}{t-t_n}.
\tag{14}
\]
Subtract (14) from (9), using (7) and (11). The result is
\[
\boxed{
\begin{aligned}
\mathcal R_B(E)
={}&\mathfrak a_B(E)
+\mathfrak b_B(E)
\left[\frac1E+\frac{\mathsf H_B'(E)}{\mathsf H_B(E)}\right]\\
&+\frac{t-\tau_\Lambda}{4\pi B}
\sum_n\frac{\eta_\Lambda(t)-\eta_\Lambda(t_n)}{t-t_n}.
\end{aligned}
}
\tag{15}
\]

The divided-difference series in (15) is analytic near \(t=\tau_\Lambda\). A term with \(t_n=\tau_\Lambda\) is interpreted by its removable value \(\eta_\Lambda'(\tau_\Lambda)\). The large-node tail is normally convergent: \(\eta_\Lambda(t_n)\) is bounded and the summands are \(O(t_n^{-1})\), while \(\sum_n t_n^{-1}<\infty\) at each fixed \(a\). The finitely many remaining terms have the same removable interpretation. This uses the combined difference, not a separate evaluation of two singular sums.

Since \(\mathfrak b_B(E_*)=0\), equation (15) proves the exact identity
\[
\boxed{\mathcal R_B(E_*)=\mathfrak a_B(E_*)=s_B.}
\tag{16}
\]
It remains true when \(E_*\) is a positive spectral zero. At such a collision, the physical quotient \(r_1(E_*)\), if continued in energy, need not equal \(s_B\); the regular part in (12) is the quantity identified by (16).

## Cancellation in the actual rational model

For a row shift \(\delta\), let
\[
E'=E-\delta,\quad r=\frac\delta{ad},\quad q_*=q_a+r,
\quad
P_\delta(E)=(B+\delta-E)^KQ_r(\xi),\quad
U_\delta(E)=\mathscr F_B(E').
\tag{17}
\]
The actual rational approximation is
\[
r_{1,r}^{\rm P}(\xi)
=\mathcal R_B(E')
+\frac{q_a+r-\xi}{4\pi a}\frac{A_r(\xi)}{Q_r(\xi)}.
\tag{18}
\]
The two coefficient functions \(a_{H,\delta},b_{H,\delta}\) express the genuine scale-\(H\) branch in the base pair \((V_B,\partial_\Lambda V_B)\). The rational model is
\[
Y_{H,\delta}
=P_\delta U_\delta
\left[a_{H,\delta}+b_{H,\delta}r_{1,r}^{\rm P}\right].
\tag{19}
\]
Near \(q_*\), each coefficient has at most a simple determinant pole. The rank-one relation (8), or the adjugate of the two-row coefficient matrix, gives
\[
\operatorname{Res}_{q_*}a_{H,\delta}
=-s_B\operatorname{Res}_{q_*}b_{H,\delta}.
\tag{20}
\]
This relation holds for the entire paired transfer and therefore for both outgoing real-pole waves together. It does not assume either wave is dominant or nonzero.

Before evaluating a residue, clear the Padé denominator in the remaining factor:
\[
\begin{aligned}
P_\delta(E)[r_{1,r}^{\rm P}(\xi)-s_B]
=(B+\delta-E)^K\bigg[
&Q_r(\xi)(\mathcal R_B(E')-s_B)\\
&+\frac{q_a+r-\xi}{4\pi a}A_r(\xi)
\bigg].
\end{aligned}
\tag{21}
\]
The right side is analytic near \(q_*\), and both terms in its bracket vanish there by (16). Therefore (19)–(21) give
\[
\boxed{\operatorname{Res}_{q_*}Y_{H,\delta}=0.}
\tag{22}
\]
Since the determinant root is simple, the apparent pole is removable. The proof is unchanged if \(Q_r(q_*)=0\), because (21) was cleared before evaluation. It is also unchanged if \(E_*=E_n(B)\), because neither (16) nor (20) divides by the physical branch or by \(\Pi_B(E_*)\).

All base factors are fixed as \(H\) varies. Differentiating (22) in the genuine scale therefore also removes this pole from every fixed scale jet. The same identity holds throughout the moving-scale interval \(H=B-t\sqrt a\).

## What remains at a spectral collision

The exact decomposition still reads
\[
Y_{H,\delta}+Z_{H,\delta}
=\frac{P_\delta(E)V_H(E)}{\Pi_B(E-\delta)}.
\tag{23}
\]
If \(E_*\) is not a spectral node, (22) removes the real determinant principal part from \(Y\), and the corresponding model pole is absent. If \(E_*=E_n(B)\), the right side of (23) can have a genuine positive spectral principal part. Equation (22) does not cancel that part: it is carried by \(Z\), subject to any additional removable factor in the full numerator. The established direct and target-projection error estimates for \(Z\) remain the relevant source estimates.

In particular, the off-support residue expression involving \(U_\delta(q_*)e_r(q_*)\) cannot be inserted at a collision merely by evaluating the Stieltjes function there. Its derivation used a nonzero physical base branch to identify \(r_1(q_*)\) with the common slope. Equation (16), followed by the cleared expression (21), is the collision-safe calculation.

Thus the finite determinant-pole sum of the rational model consists only of its surviving nonreal macroscopic poles and the two nonstationary origin poles; the exact stationary origin factor is already cleared by \(U_\delta\). The real macroscopic root near \(2B\) requires no separate two-wave column in that sum. This conclusion does not estimate the full turning cut or combine its source with the surviving pole family.
