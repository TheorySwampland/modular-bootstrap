# Complex Padé weight over the complete spin range

For each nonreal macroscopic determinant pole, the actual complex row weight obeys the same physical-shift envelope as the real origin weight:
\[
|\mathscr H_{z,a,r}(E)|\le C_z e^{9.19\delta}|\mathscr H_{z,a,0}(E)|,
\qquad \delta=ad r,\quad 0\le\delta\le a/64.
\]
This gives an integrable full-spin bound after the exact leading MWK envelope and the Bessel factor are included. It closes the absolute-moment tail obligation in the moving-scale pole formula. It does not assert that the complex moment is nonzero.

The [entry](../ENTRY.md) was read in full. The candidate is [the specified shifted source](specified-shifted-source.md). The proof strengthens the actual finite-degree denominator comparison in [the coupled potential](pade-coupled-potential.md) and uses the uniform target-zero estimate in [translated Padé stability](translated-pade-stability.md). The final integrated formula uses [the exact macroscopic Bessel coefficient](macroscopic-pole-bessel.md).

## A finite-degree complex denominator comparison

Put \(b=p_0+r\), and retain the actual translated spectral measure and target polynomial
\[
\mu_{a,r}=\sum_nh_{n,a}\delta_{p_{n,a}+r},
\qquad W_r(p)=\prod_{j=1}^{2m+1}(p-x_{j,a,r}),\qquad -1<x_{j,a,r}<1.
\tag{1}
\]
The actual degree-\(m\) polynomial \(Q_r\) is orthogonal for \(d\mu_{a,r}/W_r\). Let \(Q_r^{\rm c}\) be the monic orthogonal polynomial for
\[
\frac{dp}{W_r(p)\sqrt{p-b}},\qquad b<p<\infty.
\]
The target zeros in this continuous comparison remain the actual \(x_{j,a,r}\).

For \(z\notin[b,\infty)\), define
\[
A(z)=\sqrt{b-z},\qquad \Re A(z)>0,\qquad b_j=\sqrt{b-x_{j,a,r}},
\qquad \Pi_+(A)=\prod_j(A+b_j),\quad
\Pi_-(A)=\prod_j(A-b_j).
\tag{2}
\]
Fix a real reference \(\xi<-1\). Uniformly for \(r\in[0,5/8]\), \(\xi\) in a fixed compact left interval, and \(z\) in a fixed compact subset separated from the translated half-line, one has
\[
\boxed{
\log\frac{Q_r(z)}{Q_r(\xi)}
=\sum_{j=1}^{2m+1}
\log\frac{A(z)+b_j}{A(\xi)+b_j}+O(1).
}
\tag{3}
\]
The logarithms are analytic and normalized to be zero at \(z=\xi\); the error is bounded as a complex number. This strengthens the previous \(o(a)\) complex potential to an \(O(1)\) finite-degree error. It gives no derivative in the translation parameter \(r\).

Here is a proof. The exact continuous formula is
\[
\frac{Q_r^{\rm c}(z)}{Q_r^{\rm c}(\xi)}
=\frac{\Pi_+(A(z))}{\Pi_+(A(\xi))}
\frac{1-\Pi_-(A(z))/\Pi_+(A(z))}
{1-\Pi_-(A(\xi))/\Pi_+(A(\xi))}.
\tag{4}
\]
On the stated compact sets, each factor in the product \(\Pi_-/\Pi_+\) has modulus at most a fixed number smaller than one. Thus the second quotient in (4) is bounded above and below and tends exponentially to one.

Normalize \(P=Q_r/Q_r(\xi)\), put \(A_0=A(\xi)>0\), and form the rational function
\[
\mathcal R_P(u)
=\frac{P(b+u^2)}{(u+iA_0)\prod_j(u+ib_j)}.
\tag{5}
\]
It belongs to the Hardy space in the upper half-plane, is proper, and its boundary norm is exactly
\[
\|\mathcal R_P\|_{L^2(\mathbb R)}^2
=\int_b^\infty\frac{|P(p)|^2}{(p-\xi)W_r(p)\sqrt{p-b}}\,dp.
\tag{6}
\]
The varying-denominator sampling comparison and extremality of the actual constrained minimizer give
\[
\|\mathcal R_P\|_2^2
\le C\mathcal K_{\rm c}(\xi)
\le \frac{C}{A_0\Pi_+(A_0)^2}.
\tag{7}
\]
The factors of \(a\) cancel between the two sampling inequalities. The elementary Hardy evaluation bound at \(u=iA(z)\) therefore yields
\[
\left|\frac{Q_r(z)}{Q_r(\xi)}\right|
\le
\frac{C|A(z)+A_0|}{\sqrt{A_0\Re A(z)}}
\frac{|\Pi_+(A(z))|}{\Pi_+(A_0)}.
\tag{8}
\]
For example, the evaluation bound follows from the Cauchy integral formula and Cauchy–Schwarz, or directly from the nonnegative Fourier frequencies of (5).

The quotient
\[
R_{a,r}(z)
=\frac{Q_r(z)/Q_r(\xi)}{Q_r^{\rm c}(z)/Q_r^{\rm c}(\xi)}
\tag{9}
\]
is analytic and zero-free off the half-line and equals one at \(\xi\). Equations (4) and (8) bound it above on every compact subset of that domain. Apply Harnack's inequality to \(C-\log|R_{a,r}|\) on a slightly larger connected domain joining the compact set to \(\xi\). This gives a uniform lower bound for \(|R_{a,r}|\). The harmonic-conjugate estimate, with its imaginary value fixed to zero at \(\xi\), also bounds the analytic logarithm of (9). The domains and constants can be chosen uniformly for the compact range of \(r\). Combining this with (4) proves (3).

The same argument and Cauchy's estimate bound every fixed \(z\)-derivative of the error in (3). Such derivatives keep \(r\) fixed; they are not a substitute for a physical-shift derivative of the coupled problem.

## Actual complex positive-square weight

For a simple nonreal macroscopic pole \(z=z_a\), write
\[
q_r=\frac{z+ad r-ac}{ad},\qquad
A=\sqrt{p_0-q_0},\quad \Re A>0,
\qquad A_\xi(b)=\sqrt{b-\xi}.
\tag{10}
\]
The quantity \(A\) is independent of \(r\). For the macroscopic pole associated with \(u=e^{i\theta}\), \(\Re u>0\), it satisfies
\[
A=\sqrt{\beta/d}\,u+O(a^{-1}),\qquad |A|^2=14.4+O(a^{-1}).
\tag{11}
\]
All constants may depend on this fixed pole; no uniform limit to the real Stokes pole is asserted.

Retain the actual integral
\[
I_r(w)=\int\frac{Q_r(p)^2}{(p-w)W_r(p)}\,d\mu_{a,r}(p).
\tag{12}
\]
For real \(\xi\) in the retained source interval, \(I_r(\xi)>0\). The ratio \(I_r(q_r)/I_r(\xi)\) is an average of
\[
\frac{p-\xi}{p-q_r},\qquad p\ge b,
\]
against a positive probability measure. These values lie in a fixed sector of opening strictly smaller than \(\pi\), and their moduli are bounded above and below. Indeed \(p-q_r=(p-b)+A^2\), so their arguments range between \(0\) and \(-2\arg A\), with \(|\arg A|<\pi/2\). Consequently
\[
0<c_z\le\left|\frac{I_r(q_r)}{I_r(\xi)}\right|\le C_z<\infty
\tag{13}
\]
uniformly over the complete physical shift range.

The exact constrained-norm comparison, (3), and (13) now give
\[
\boxed{
\left|\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)Q_r(\xi)}\right|
\asymp
 a\prod_{j=1}^{2m+1}
\frac{|A-\sqrt{b-x_{j,a,r}}|}
{A_\xi(b)+\sqrt{b-x_{j,a,r}}}.
}
\tag{14}
\]
All constants are uniform in \(a,r,E\). To verify the cancellation of the factors, use \(I_r(\xi)/Q_r(\xi)^2\asymp a/[A_\xi\Pi_+(A_\xi)^2]\), the ratio (3), and
\[
|W_r(q_r)|=\prod_j|A- b_j||A+b_j|.
\]
The bounded factor \(A_\xi^{-1}\) is absorbed in (14). Thus (14) is a two-sided statement about the actual discrete Padé weight, rather than only its exponential rate.

## Monotonicity of the complex modulus

For fixed \(A\) and source \(\xi\), let
\[
h_{b,\xi}(x)
=\log\frac{|A-\sqrt{b-x}|}{\sqrt{b-\xi}+\sqrt{b-x}}.
\tag{15}
\]
On the complete range
\[
b\in[4.2,4.825],\qquad x\in[-1,1],\qquad
\xi\in[-10.16,-4.2],
\]
this function increases with \(x\) and decreases with \(b\), for all sufficiently large \(a\).

For the elementary verification put \(v=\sqrt{b-x}\), \(C=\sqrt{b-\xi}\), and \(s=\Re A\ge0\). Then
\[
\begin{aligned}
\partial_x h
&=\frac1{2v}\Re\frac1{A-v}+\frac1{2v(C+v)},\\
\partial_b h
&=-\frac1{2v}\Re\frac1{A-v}-\frac1{2Cv}.
\end{aligned}
\tag{16}
\]
Since \(|A|>v\),
\[
\Re\frac1{A-v}
=\frac{s-v}{|A|^2+v^2-2sv}
\ge-\frac{v}{|A|^2+v^2}.
\tag{17}
\]
The last inequality follows by differentiating its middle expression in \(s\); its derivative is \((|A|^2-v^2)/(|A|^2+v^2-2sv)^2>0\). Equations (16)–(17) show \(\partial_xh>0\) when \(|A|^2>Cv\), and \(\partial_bh<0\) when \(|A|^2+v^2>Cv\). Both hold with a fixed margin because
\[
Cv\le\sqrt{14.985}\sqrt{5.825}<9.35,
\qquad |A|^2=14.4+O(a^{-1}).
\tag{18}
\]

The uniform finite-charge estimate
\[
W_1(\tau_{a,r},\tau_b)\le C/m
\]
changes the logarithm of the product in (14) by only \(O(1)\), since (15) is uniformly Lipschitz in \(x\). The limiting measure \(\tau_b\) decreases in stochastic order with \(b\). Equations (15)–(18) therefore imply
\[
\prod_j
\frac{|A-\sqrt{b-x_{j,a,r}}|}{\sqrt{b-\xi}+\sqrt{b-x_{j,a,r}}}
\le C_z
\prod_j
\frac{|A-\sqrt{p_0-x_{j,a,0}}|}{\sqrt{p_0-\xi}+\sqrt{p_0-x_{j,a,0}}}.
\tag{19}
\]
For bounded physical \(\delta=ad r\), the reverse comparison holds with a constant depending only on the bound for \(\delta\). Use the Lipschitz dependence \(W_1(\tau_b,\tau_{b'})\le .025|b-b'|\) and the bounded derivatives of (15). Thus the complex comparison has the same physical-shift uniformity as the origin comparison, without requiring a phase-motion theorem.

## Complete row and spin tail

Define the signed complex row weight
\[
\mathscr H_{z,a,r}(E)
=\frac{\Pi_B(E-\delta)}{P_\delta(E)}
 P_\delta(z+\delta)e_r(q_r)\mathcal K_N(q_r,\xi(E)).
\tag{20}
\]
The finite factor \(q_a+r-q_r=q_a-q_0\) in \(e_r\) is independent of \(r\). The turning-factor ratio
\[
\left|\frac{B-z}{B+\delta-E}\right|^K
\]
decreases with \(\delta\). The shifted positive-zero product costs at most \(C e^{8.23\delta}\).

For the exterior Legendre kernel, its exact formula and the uniform asymptotic away from \([-1,1]\) give
\[
\left|\frac{\mathcal K_N(q_r,\xi)}{\mathcal K_N(q_0,\xi)}\right|
\le C_z e^{.956\delta}.
\tag{21}
\]
Indeed \(q_0=4.2-14.4u^2+O(a^{-1})\), so throughout \(0\le r\le5/8\),
\[
|q_r-1|\ge10.575+o(1),\qquad
|q_r+1|\ge8.575+o(1),
\]
and
\[
\frac\nu{d\sqrt{10.575\cdot8.575}}<.955.
\]
The leading Legendre bracket stays away from zero: its source ratio has modulus greater than one, while the reciprocal exterior ratio at \(q_r\) has modulus less than one. The remaining factors are bounded uniformly. The harmless finite-degree and finite-pole errors fit inside the slack in (21).

Combining (14), (19), and (21) proves
\[
\boxed{
|\mathscr H_{z,a,r}(E)|
\le C_z e^{9.19\delta}|\mathscr H_{z,a,0}(E)|.
}
\tag{22}
\]
For each fixed \(D\), there is also a reverse comparison by a positive constant for \(0\le\delta\le D\).

Let \(d\mu^{(1),>}_{a,J}\) denote the exact positive leading retained MWK measure. Since \(q_\kappa>38.935\), (22) and the integer Gaussian estimate imply, for every fixed \(c<q_\kappa-9.19\),
\[
\begin{aligned}
\sum_{J\ne0}\int
 |\mathscr H_{z,a,r_J}(E)|e^{c\delta_J}
 \,d\mu^{(1),>}_{a,J}(E)
&\le C_{z,c}\sqrt a\int
 |\mathscr H_{z,a,0}(E)|\,d\mu^{(1),>}_{a,0}(E),\\
\sum_{\delta_J>D}\int
 |\mathscr H_{z,a,r_J}(E)|e^{c\delta_J}
 \,d\mu^{(1),>}_{a,J}(E)
&\le C_{z,c}e^{-c' D}\sqrt a\int
 |\mathscr H_{z,a,0}(E)|\,d\mu^{(1),>}_{a,0}(E),
\end{aligned}
\tag{23}
\]
with \(c'>0\). A fixed nonempty shift band provides a reverse bound for the first line. Fixed powers of \(1+\delta_J\) are also integrable. In particular \(c=6.5\) is admissible with a substantial margin.

## Global integrated complex column

Use the notation of [the Bessel pole formula](macroscopic-pole-bessel.md). For a nonreal simple pole let
\[
\begin{gathered}
u=e^{i\theta},\quad \Re u>0,\quad h_u=\cos\theta,\quad
C_u=\frac{2\pi\sin^2\theta}{\beta u},\quad \ell_u=\frac{2\pi}{u},\\
J_a(B-t\sqrt a,\delta)
=D_u a^{k_u/2}t^{k_u}
 e^{4\pi(1+h_u)t\sqrt a-C_ut^2+\ell_u\delta}
\left[1+O_T\left(\frac{(1+\delta)^2}{\sqrt a}\right)\right]
\end{gathered}
\tag{24}
\]
on logarithmic shifts, where \(k_u\in\{0,1\}\) and \(D_u\ne0\) are the exact constants there. Define the actual complex moment and its positive comparison by
\[
\begin{aligned}
\mathcal L_{u,a}
&=\frac{e^\Lambda U_a(z_a)}{ad}
\sum_{J\ne0}\int
 \mathscr H_{z_a,a,r_J}(E)e^{\ell_u\delta_J}
 \,d\mu^{(1),>}_{a,J}(E),\\
\mathcal V_{u,a}
&=\frac{e^\Lambda|U_a(z_a)|}{ad}
\sum_{J\ne0}\int
 |\mathscr H_{z_a,a,r_J}(E)|e^{\Re\ell_u\delta_J}
 \,d\mu^{(1),>}_{a,J}(E).
\end{aligned}
\tag{25}
\]
Here \(U_a(z_a)=\mathscr F_B(z_a)\) is independent of the shift. The full spin range is present in both expressions.

The complete signed MWK contribution \(\mathfrak P_{u,a}(t)\) of this simple pole therefore obeys
\[
\boxed{
\mathfrak P_{u,a}(t)
=D_u a^{k_u/2}t^{k_u}
 e^{4\pi(1+h_u)t\sqrt a-C_ut^2}
\left[\mathcal L_{u,a}
+O_T(a^{-1/2})\mathcal V_{u,a}\right],
}
\tag{26}
\]
uniformly for \(t\in[t_0,T]\). The error bound concerns complex absolute value. To derive it, first apply (24) on \(\delta\le c_0\log a\). The fixed moments of \((1+\delta)^2\) in (23) bound the integrated local error by \(C a^{-1/2}\mathcal V_{u,a}\). Then choose the fixed constant \(c_0\) large enough to absorb the polynomial prefactors in the full-range Bessel envelope. Equation (23) makes the discarded tail smaller than the same error. The signed MWK remainder has a strict exponential deficit by its integrated half-entropy estimate and the shift envelope \(9.19+6.5<q_\kappa/2\); it is included in the error of (26).

The full-range Bessel bound used in the tail step can be normalized by the exact leading scale growth:
\[
|J_a(B-t\sqrt a,\delta)|
\le C_T a^L e^{4\pi(1+h_u)t\sqrt a}e^{6.5\delta},
\qquad 0\le\delta\le a/64.
\tag{26a}
\]
Here \(L\) is fixed. Compare each of the two branches at \(z_a+\delta\) to its exponential normalization at \(z_a\). Its phase derivative in physical energy has modulus at most \(6.43\) throughout the shifted compact sector, and its reduced amplitude is uniformly bounded. A vanishing base prefactor costs only a fixed power of \(a\). At zero shift, the two branch terms are bounded by the leading scale exponential in (26a), since the second branch dominates there. Thus no unaccounted factor \(e^{C\sqrt a}\) occurs in the logarithmic-shift tail argument.

This supplies the full-spin additive estimate required to discuss a relative complex amplitude. The remaining noncancellation condition is precisely a lower bound such as
\[
|\mathcal L_{u,a}|\ge c_u\mathcal V_{u,a}
\tag{27}
\]
for the actual row-dependent weights. Neither the Hardy argument nor the monotonicity of the modulus proves (27): both allow a phase varying with the translation. A finite-degree phase-motion estimate for the coupled Padé problem, or another estimate for the actual moment, is still needed. The real Stokes pole lies on the spectral half-line and is outside (3), (14), and (26); its complete principal-part treatment remains separate.
