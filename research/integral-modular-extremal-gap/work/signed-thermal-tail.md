# Uniform real-integral control for signed thermal repair

This note supplies two analytic estimates for the actual compact inverse family. First, a global bound on the exact HMR real kernel transfers a leading-phase upper bound to the complete positive real integral, including both open endpoints. This is the estimate used by the [signed-temperature obstruction](signed-temperature-pair-obstruction.md). Second, fixed real probes and fixed pole contours give a sufficient criterion for absorbing a signed evaluation's negative tail uniformly in both central charge and unbounded dimension. The latter criterion does not assert that an affordable repair weight exists.

The family, branches, full residue ledger, and fixed-charge swapping are those of [meromorphic-kernel-residue.md](meromorphic-kernel-residue.md) and [compact-pole-residue.md](compact-pole-residue.md). The exact hypergeometric reduction used below is proved in [finite-parameter-kernel-ratio.md](finite-parameter-kernel-ratio.md). No producer or numerical scan is run.

## Exact family and phase

Write \(C\) for the central charge, \(a=(C-1)/12\), and \(x=\Delta-a\). Let

\[
A=744+i,\quad D_A(j)=(j-A)(j-\overline A),\quad
s=z(1-z),\quad j=256(1-s)^3/s^2.
\tag{1}
\]

At each charge, let \(M_+\) be the total integer numerator multiplicity and \(m\) the inverse multiplicity. Set

\[
N_C=M_+/C,\qquad \epsilon_C=m/C,\qquad
n_C=N_C-\epsilon_C,\qquad r_C=1/8+3n_C,
\qquad d_k=Cr_C+3k/2\quad(k=0,1).
\tag{2}
\]

The parameter range used for the upper estimate is

\[
0\le N_C\le1/700,\quad 0\le\epsilon_C\le10^{-3},
\quad |B|<23300,\quad 0<\gamma<1/85.
\tag{3}
\]

All numerator roots occur in nonreal conjugate pairs. The exact atomic measure is \(\nu_C=C^{-1}\sum_lm_l\delta_{B_l}\). Factor the positive constant \(K_A^m\) out of the shape multiplier, and denote the remaining multiplier by \(\widehat b_C(z)\). Thus

\[
(Q_k,R_k)=K_A^m\widehat b_C(z)[256s]^{-k}
\bigl(Q_{d_k}^{\beta}+8\gamma d_kQ_{d_k}^{\widetilde\alpha},
R_{d_k}^{\beta}+8\gamma d_kR_{d_k}^{\widetilde\alpha}\bigr).
\tag{4}
\]

For \(0<z<1\), put \(t=K(1-z)/K(z)\), and define

\[
H_B(s)=\left|(1-s)^3-\frac{Bs^2}{256}\right|^2.
\]

The exact leading exponent, with \(\mu=\Delta/C\), is

\[
\begin{aligned}
\Phi_C(\mu,z)&=k_C(t)-2\pi t(\mu-1/12),\\
k_C(t)&=-\left(\frac1{12}+6n_C\right)\log z
+\frac16\log(1-z)+16n_C\log2-\frac23\log2\\
&\quad+\int\log H_B(s)\,d\nu_C(B)-\epsilon_C\log H_A(s).
\end{aligned}
\tag{5}
\]

This retains the actual rounded multiplicities. There is no replacement of \(m/C\) by its limit in an exponent. The factor \(K_A^m\) remains outside (5).

The character's remaining factor is exactly

\[
h_0(z)=\prod_{n\ge1}(1-e^{-2\pi nt})^{-2}.
\tag{6}
\]

Indeed the \(e^{-\pi t/6}\) caused by \(a=(C-1)/12\) cancels the eta prefactor. This is why the phase in (5) uses \(\mu-1/12\) while the repair evaluation uses the exact variable \(x=\Delta-a\).

## Global exact real-kernel bound

For every \(d\ge1\), \(0\le\gamma\le1/85\), and \(0<z<1\),

\[
\boxed{
\left|R_d^\beta(Tz)+8\gamma dR_d^{\widetilde\alpha}(Tz)\right|
\le3X(d)(1-z)^2z^{-5/2},
\qquad Tz=\frac z{z-1}.}
\tag{7}
\]

This bound covers the endpoint where the hypergeometric argument tends to minus infinity. It does not use a compact Barnes estimate there.

To prove it, use the notation \(a_d=2d+3/2\), \(B_d,J_d,F_d\) of the [exact ratio note](finite-parameter-kernel-ratio.md). Set \(v=-q\ge0\). The positive Euler representation gives \(0<J_d(-v)\le1\). For the beta factor, differentiate first:

\[
F_d'(q)=-\frac{3a_d}{4(d+1)(d+2)}W_d(q),
\]

\[
W_d(q)={}_3F_2\left(\frac12,\frac52,a_d+1;d+2,d+3;q\right)
=\mathbb E(1-qUV)^{-a_d-1},
\tag{8}
\]

where \(U\sim\operatorname{Beta}(1/2,d+3/2)\) and \(V\sim\operatorname{Beta}(5/2,d+1/2)\) are independent. Both beta parameters are positive. In particular, \(0<W_d(-v)\le1\). No inadmissible Euler representation of the original \(F_d\), whose first numerator parameter is negative, is used.

Integrating (8) and using \(B_d=(1+3\theta/a_d)F_d\) yields

\[
1\le B_d(-v)
\le1+\frac{3a_d+9}{4(d+1)(d+2)}v
\le1+v\qquad(d\ge1).
\tag{9}
\]

The exact mixed kernel has the common beta rational prefactor times

\[
B_d(q)-\frac{4\gamma d}{d+1}(1+8q)J_d(q).
\]

Its absolute value at \(q=-v\) is at most

\[
(1+v)+\frac4{85}(1+8v)\le\frac{117}{85}(1+v).
\tag{10}
\]

At \(Tz<0\),

\[
v=\frac{(1-z)^2}{4z},\qquad
\left|\frac{2Tz-1}{(\sqrt{Tz}\sqrt{Tz-1})^3}\right|
=\frac{(1+z)(1-z)^2}{z^{3/2}},\qquad
1+v=\frac{(1+z)^2}{4z}.
\]

Combining these identities gives (7), since \((117/340)(1+z)^3<3\).

Covariance and the actual transport now imply the global bound

\[
0<Q_k(z)
\le3X(d_k)K_A^m\widehat b_C(z)256^{-k}
z^{-5/2-k}(1-z)^{2Cr_C+2k}.
\tag{11}
\]

Positivity in (11) is the retained HMR premise; the upper bound has just been proved independently.

## Transfer of the global phase cap

Let

\[
I_k(\Delta)=\int_0^1Q_k(z)f_\Delta(z)\,dz.
\]

Equations (5), (6), and (11) give

\[
I_k(\Delta)
\le3X(d_k)K_A^m256^{-k}
\int_0^1z^{-5/2-k}(1-z)^{2k}h_0(z)
e^{C\Phi_C(\mu,z)}\,dz.
\tag{12}
\]

Fix \(0<t_2<1\) and set

\[
\mu_2=\frac{1+t_2^{-2}}{12}.
\tag{13}
\]

The elementary phase argument in [signed-temperature-pair-obstruction.md](signed-temperature-pair-obstruction.md) supplies the cap

\[
\Phi_C(\mu_2,z)\le M(t_2):=\frac{13}{100}-\frac\pi{3t_2}
\qquad(0<z<1)
\tag{14}
\]

under (3). The present section transfers this stated cap to the actual integral; it does not infer (14) from a finite sample.

There is one constant \(K(t_2)\), independent of sufficiently large \(C\), the allowed numerator configuration, the inverse multiplicity, and \(k\), such that

\[
\boxed{
I_k(\Delta)
\le K(t_2)K_A^mX(d_k)e^{CM(t_2)}
\le K'(t_2)K_A^m\sqrt C\,e^{CM(t_2)}
\quad\text{for every }\Delta\ge\mu_2C.}
\tag{15}
\]

To handle the open endpoints, first take \(\Delta=\mu_2C\). Uniformly in (3),

\[
\Phi_C(\mu_2,z)=2(\mu_2-r_C)\log z+O(1)
\quad(z\downarrow0),
\]

\[
\Phi_C(\mu_2,z)=\frac16\log(1-z)+O(1)
\quad(z\uparrow1).
\tag{16}
\]

The bounded-root hypothesis makes these remainders uniform. The inverse polynomial has no real zero, and its fixed compact lower bound prevents a new endpoint singularity. Also

\[
\mu_2-r_C\ge\frac1{24}-\frac3{700}=\frac{157}{4200}>0.
\tag{17}
\]

The eta transformation gives the global estimate \(h_0(z)\le K(1-z)^{-1/6}\). More explicitly, for \(t\le1\),

\[
h_0(t)=t\,e^{\pi/(6t)-\pi t/6}h_0(1/t),
\]

and \(1-z\sim16e^{-\pi/t}\); for \(t\ge1\), the product in (6) is bounded.

Split the exponential using the fixed power forty:

\[
e^{C\Phi_C}=e^{(C-40)\Phi_C}e^{40\Phi_C}.
\tag{18}
\]

The first factor is bounded by \(e^{(C-40)M(t_2)}\). At zero, the remaining worst power is

\[
z^{-7/2+80(157/4200)},
\]

whose exponent exceeds \(-1\). At one, its worst power is \((1-z)^{40/6-1/6}\). Thus the remaining integral is uniformly finite. This proves the first bound in (15), with \(e^{-40M(t_2)}\) absorbed into the fixed constant. The actual parameters \(d_k\) lie between positive constant multiples of \(C\), so \(X(d_k)\asymp\sqrt C\) uniformly.

Finally, \(I_k(\Delta)\) decreases exactly with \(\Delta\), because its positive integrand has the factor \(e^{-2\pi t(\Delta-a)}\). Therefore the same bound holds for all \(\Delta\ge\mu_2C\), in particular throughout the window \([\mu_2C,\mu_2C+7m]\). No uniform expansion in a growing window is needed.

The complementary coefficients satisfy \(C_0+C_1=2\) and \(0\le C_k\le2\), while the two integrals and normalization factors need not be equal. Hence their actual positive contribution has the same upper rate. A positive averaging operator of total mass one, supported in the displayed window, also preserves (15). This estimate concerns the positive integral only; the exact residues must be retained until a separate exact annihilator removes them.

## Fixed real-probe lower bound

For the sufficient tail criterion, use the exact energy coordinate \(x=\Delta-a\). Define the normalized real intercept

\[
\ell_C(t)=\frac1C\log\widehat b_C(z_t)
-\frac1{12}\log[256z_t(1-z_t)]
+2r_C\log(1-z_t),\qquad z_t=\lambda(it).
\tag{19}
\]

It equals \(k_C(t)\) in (5). Choose a fixed closed probe interval \([T_-,T]\subset(0,\infty)\), and suppose

\[
\inf_C\inf_{t\in[T_-,T]}\ell_C(t)\ge L.
\tag{20}
\]

The interval is chosen away from real numerator zeros. This is automatic for the actual compact nonreal support; if only the coarse root bound \(|B|<23300\) is used, it is enough to choose the interval sufficiently cold that \(j(z_t)>23300\). Then \(|j(z_t)-B|\ge j(z_t)-23300\) supplies an explicit uniform lower bound for every numerator factor.

Compact Barnes convergence, covariance, and the strictly positive limiting real amplitude give, for both actual channels,

\[
\boxed{
I_k(\Delta)\ge c_0K_A^m\sqrt C\,
e^{CL-2\pi T x},\qquad x\ge0.}
\tag{21}
\]

The constant is independent of \(x\) and sufficiently large \(C\). The finite channel shifts, eta factor on the probe, and interval Jacobian are bounded positive factors. Because \(C_0+C_1=2\), (21) gives twice this common lower bound for \(C_0I_0+C_1I_1\), without identifying the two unequal channels.

## Uniform bound on every primary residue

For dimensions above the exact convergence threshold, the full endpoint identity is

\[
\Omega_C(F_\Delta)=C_0I_0(\Delta)+C_1I_1(\Delta)
+\operatorname{Re}\left[2\pi i\sum_{k=0}^1
\sum_{p\in\mathbb H_L}\operatorname*{Res}_{z=p}(R_k(z)f_\Delta(z))\right].
\tag{22}
\]

For this compact inverse, the primary residue set is exactly the three left upper-half-plane poles in the [directed orbit record](compact-pole-residue.md). Their heights exceed \(0.9727\). Fix disjoint positively oriented contours \(\Gamma_p\) around them, staying in the upper half-plane and avoiding every other pole and kernel singularity. They may be chosen so that

\[
y_p:=\min_{\Gamma_p}\operatorname{Im}\tau(z)>0.97.
\tag{23}
\]

One construction takes the local inverse image of \(|j-A_p|=\sigma\), where \(A_p\) is \(A\) or \(\overline A\), and fixes a sufficiently small \(0<\sigma<1\) once and for all. Along such a contour,

\[
|D_A(j)|\ge\sigma(2-\sigma)>0.
\tag{24}
\]

The contour is independent of \(C\), \(m\), and \(\Delta\).

Define the normalized complex intercept

\[
\begin{aligned}
U_C(z)={}&-\left(\frac1{12}+2n_C\right)\log|s|
-\frac23\log2\\
&+\int\log|(j-B)(j-\overline B)|\,d\nu_C(B)
-\epsilon_C\log|D_A(j)|.
\end{aligned}
\tag{25}
\]

Let \(U_p\) be any uniform upper bound for \(U_C\) on \(\Gamma_p\). Such a finite bound follows directly from the compact contours, (24), and

\[
\int\log|(j-B)(j-\overline B)|\,d\nu_C(B)
\le2N_C\log(|j|+23300).
\tag{26}
\]

Cauchy's residue formula and the compact uniform HMR bound give

\[
\boxed{
\left|\operatorname{Re}\left[2\pi i\sum_{k,p}
\operatorname*{Res}_{p}(R_kf_\Delta)\right]\right|
\le K K_A^m\sqrt C\sum_p e^{CU_p-2\pi y_p x},
\qquad x\ge0.}
\tag{27}
\]

This estimates the exact order-\(m\) residue by its contour integral. It never expands it into a degree-\(m-1\) polynomial in \(\Delta\). Thus (27) remains uniform when \(m\asymp C\) and when \(\Delta/C\) is unbounded. All primary residues in (22) are retained. The vacuum has a different residue set and is not covered by a primary-tail argument.

## Sufficient signed-tail criterion

For fixed \(0<t_2<t_1<1\), let

\[
\phi_x(t)=e^{-2\pi tx}-t^{-1}e^{-2\pi x/t},
\]

\[
V_a(t)=e^{2\pi at}(1-e^{-2\pi t})^2
-t^{-1}e^{2\pi a/t}(1-e^{-2\pi/t})^2,
\qquad \mathcal R_C=\frac{V_a(t_1)}{V_a(t_2)}>0.
\tag{28}
\]

The legal signed pair is \(\lambda_C[\phi_x(t_1)-\mathcal R_C\phi_x(t_2)]\), with \(\lambda_C\ge0\). Its exact full-vacuum value vanishes. Write

\[
R_{\rm temp}=\frac\pi6\left(\frac1{t_2}-\frac1{t_1}\right)>0.
\tag{29}
\]

Directly from (28), \(\mathcal R_C\le K e^{-CR_{\rm temp}}\) for all sufficiently large \(C\). Suppose the repair weight, normalized by the same positive factor as the kernel, obeys

\[
\lambda_C/K_A^m\le C^p e^{CW}.
\tag{30}
\]

Choose the probe with \(T<t_2\) and \(T<\min_py_p\). Let \(b>\sup_Cr_C-1/12\). If the strict inequalities

\[
L+2\pi(y_p-T)b>U_p\quad\text{for every }p,
\]

\[
W<R_{\rm temp}+L+2\pi(t_2-T)b
\tag{31}
\]

hold with fixed margins, then the repaired actual functional is positive for every \(x\ge Cb\), at all sufficiently large \(C\), uniformly up to \(\Delta=\infty\).

Indeed \(\phi_x(t_1)\ge0\) once \(x\) exceeds a fixed constant. The signed pair is then bounded below by \(-\lambda_C\mathcal R_Ce^{-2\pi t_2x}\). Divide this and (27) by the positive lower bound (21). At \(x=Cb\), every quotient is a fixed polynomial in \(C\) times an exponentially small factor. Each quotient decreases further for \(x>Cb\), because \(y_p>T\) and \(t_2>T\). The strict convergence inequality on \(b\) also guarantees that (22) is valid for both channels. This proves the entire half-line assertion with one charge threshold.

Equivalently, for any fixed probe and finite exponential weight rate, every \(b\) strictly above

\[
\max\left\{\sup_Cr_C-\frac1{12},\ 0,
\max_p\frac{U_p-L}{2\pi(y_p-T)},
\frac{W-R_{\rm temp}-L}{2\pi(t_2-T)}\right\}
\tag{32}
\]

is sufficient. This gives a uniform tail theorem, not a claim that the desired bridge begins that far out or that the repair weight is affordable near the raw negative window. The [feasibility analysis](signed-thermal-feasibility.md) treats that additional comparison.

Finally, making the probe arbitrarily cold does not remove the budget constraint. Uniformly for bounded strengths and roots, the exact balanced intercept has the cusp expansion

\[
\ell_C(t)=16n_C\log2-\frac\pi{6t}+O(e^{-\pi/t})
\qquad(t\downarrow0).
\tag{33}
\]

If \(K_A^m\) is instead included in the rate, add \(\epsilon_C\log K_A\) to (33). All signed-degree contributions to the coefficient of \(1/t\) cancel. Consequently the available probe budget tends to minus infinity as \(T\downarrow0\); a smaller decay slope comes with an exponential intercept cost.
