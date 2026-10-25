# Approximate common cutoff filter

A product of the exact integer-row filters can cancel both channels at one cutoff exactly and suppress the channels at a second cutoff exponentially on a compact analytic region. It remains a finite-measure operation on integer rows. The suppression alone does not estimate a repair: the causal inverse needed to prescribe the actual deficit has a compensating growing-order cost. A source-weighted estimate below includes that cost and identifies the limited gain of the absolute analytic certificate.

A different discrete elimination has a more promising local result. Its frozen scalar energy operator has an exact causal signed-measure inverse whose growth rate is strictly smaller than either original Klein--Gordon inverse rate. The corresponding varying physical endpoint maps admit a causal inverse at a sufficiently large weight, but the useful sharp weight has not been established. Thus neither construction presently supplies an affordable common transport for the actual annulus.

The [entry](../ENTRY.md) was reread in full. The actual deficit and reservoir are those of [signed annulus redistribution](actual-signed-annulus-repair.md). The exact lattice operator and its fixed-order inverse are from [integer window repair](integer-window-repair.md); its growing-order Laplace bound is from [linear radial window jet](linear-radial-window-jet.md). These new deductions have not received independent review.

## Exact finite-measure operator

Keep \(n=32\), \(m=65\), \(h=1/2\), and \(\lambda=4\pi\). At cutoff \(c>0\), write

$$
R_c=\sqrt{c^2-cE+J^2/4},\qquad
M_c=(R_c/a)^m,\qquad
K_c=S_c+S_c^{-1}-2\mathcal C_h,
\tag{ACF-1}
$$

where \(S_c\) shifts \(J\) at fixed \(R_c\), and

$$
d\mathcal C_h(r)=\frac12(\delta_{-h}+\delta_h)(dr)
-\mathbf1_{|r|<h}
\frac{\lambda hJ_1(\lambda\sqrt{h^2-r^2})}
{2\sqrt{h^2-r^2}}\,dr.
\tag{ACF-2}
$$

The apparent endpoint singularity is removable. All factors act by finite measures, coordinate changes, or multiplication. Their adjoints preserve ordinary row densities on compact physical regions; there are no derivatives of spin delta measures.

For
\[
\Phi_c(\xi)=e^{i\xi J/2}
{}_0F_1\!\left(;n+\tfrac32;
\frac{R_c^2(\lambda^2-\xi^2)}4\right),
\]
the two window channels are \(\Phi_c\) and \(R_c^{65}\Phi_c\). The half-integer identity gives
\[
K_c^{98}M_c\Phi_c
=K_c^{98}M_c(R_c^{65}\Phi_c)=0.
\]
Consequently the actual physical operator

$$
\boxed{\mathcal Q_N=K_s^N M_sK_t^{98}M_t,\qquad N\ge98,}
\tag{ACF-3}
$$

annihilates both \(t\)-channels exactly, at every real frequency. Its range is \(O(N)\) in physical energy and integer spin on a common compact interior region. If
\[
B=2+2\|\mathcal C_h\|_{\rm TV},
\]
its operator variation is at most a fixed constant times \(B^{N+98}\) there. The normalized multipliers \(M_c\) are bounded above and below on that region and introduce no charge exponent.

## Cross action and analytic suppression

Let \(s=\sigma a\), \(t=\tau a\), \(E=ax\), \(J=aj\), and
\[
r_c=\sqrt{c^2-cx+j^2/4}.
\]
On the exact branch
\[
F_t^\epsilon
=\exp\!\left[a\left(\epsilon\alpha r_\tau+i\xi j/2\right)\right],
\qquad \alpha=\sqrt{\lambda^2-\xi^2},
\]
the principal cross-symbol is

$$
\begin{aligned}
\frac{K_sF_t^\epsilon}{F_t^\epsilon}
&=k_{\sigma|\tau}^\epsilon+O(a^{-1}),\\
k_{\sigma|\tau}^\epsilon
&=2\cosh Z-2\cos\!\left(\frac12\sqrt{\lambda^2-P^2}\right),\\
P&=\frac{\epsilon\alpha\tau r_\sigma}{\sigma r_\tau},\qquad
Z=\frac{i\xi}{2}
+\frac{\epsilon\alpha j(\sigma-\tau)}{4\sigma r_\tau}.
\end{aligned}
\tag{ACF-4}
$$

This is locally uniform on common interior regions and bounded complex-frequency sets away from a turning branch. It follows by applying the finite shifts to the phase and Taylor expanding their \(O(a^{-1})\) changes in scaled coordinates.

In particular, the cross operator is not a small multiplier on the exponentially growing channels. At \(j=0,\xi=0,\sigma>\tau\), set
\[
A^2=\frac{\tau(\sigma-x)}{\sigma(\tau-x)}>1.
\]
Then \(k_{\sigma|\tau}=2-2\cosh[(\lambda/2)\sqrt{A^2-1}]\). For \((\sigma,\tau)=(.36,.35)\), it is approximately \(-.880406\) at \(x=.15\) and \(-4.484933\) at \(x=.26470588\). Small action on slow polynomials does not control this channel.

Nevertheless (ACF-3) gives a genuine analytic approximation. The fixed half-integer formulas express either \(s\)-channel after its two fixed right factors as

$$
M_sK_t^{98}M_t\Psi_s
=F_s^+A_{+,a}+F_s^-A_{-,a},
\qquad
\Psi_s\in\{\Phi_s,R_s^{65}\Phi_s\}.
\tag{ACF-5}
$$

On a fixed common complex neighborhood avoiding the coordinate turning surfaces, the amplitudes \(A_{\pm,a}\) are analytic and polynomially bounded in \(a\). This statement is local in a bounded frequency set away from \(\alpha=0\). The cold frequency \(\xi=0\), used below, is included. No full-frequency norm estimate is inferred from it.

Conjugating \(K_s\) by \(F_s^\epsilon\) gives a constant-coefficient finite signed measure \(\mu_{\epsilon,\xi}\) in \((R_s,J)\). Its total mass is zero because \(K_sF_s^\epsilon=0\) exactly. Let

$$
b_{\epsilon,\xi}
=\int(|\Delta R|+|\Delta J|)\,
d|\mu_{\epsilon,\xi}|(\Delta R,\Delta J).
\tag{ACF-6}
$$

Suppose an amplitude is analytic on a scaled complex neighborhood of radius \(r\) around the relevant real support, with polynomial bound there. Iterated zero-mass differences followed by Cauchy's derivative estimate give

$$
\boxed{
\left|K_s^N(F_s^\epsilon A)\right|
\le \operatorname{poly}(a)|F_s^\epsilon|\,
N!\left(\frac{2b_{\epsilon,\xi}}{ra}\right)^N,
\qquad N\le\frac{ra}{2}.}
\tag{ACF-7}
$$

For clarity, each zero-mass convolution can be written using
\(A(z+\Delta)-A(z)\). Iterating this representation produces an \(N\)-th directional derivative and the product of the \(N\) displacement lengths. The total displacement is at most \(N/a\); the displayed restriction leaves radius \(r/2\) for Cauchy's bound. Integrating those displacement products gives \(b_{\epsilon,\xi}^N\).

Thus \(N/a\to\rho>0\) yields the raw suppression exponent
\[
g_{\rm raw}
=\rho\left[1-\log\left(\frac{2b_{\epsilon,\xi}\rho}{r}\right)\right],
\]
when it is positive. This is a finite-measure approximate common filter, rather than a formal common differential equation.

## Prescribing the source changes the estimate

Write \(G_{c,k}\) for the causal measure inverse of \(K_c^k\), with decreasing \(R_c\) as future time. Adjoints and changes of ordinary row measure are understood in the following operator identities. The inverse of \(\mathcal Q_N^*\) has the order

$$
\mu_t=M_s^{-1}G_{t,98}M_t^{-1}\mu,\qquad
W=G_{s,N}\mu_t,\qquad
\mathcal Q_N^*W=\mu.
\tag{ACF-8}
$$

Here \(\mu\) is the actual prescribed deficit measure. On the common physical region all these operations are locally finite ordinary measure operations. Choose a compact cutoff \(0\le\chi\le1\) equal to one on the source side of its transition. Then \(y=\mathcal Q_N^*(\chi W)\) agrees with the prescribed source away from the transition range and acquires a signed donor response near that range. Its \(t\)-channel pairings vanish exactly. Physical support and donor reserve must still be checked for the chosen cutoff and growing \(N\).

The next estimate retains \(\mu_t\), hence the actual source, instead of replacing it by a worst-case mass envelope. Consider the positive cold branch \(\xi=0,\epsilon=1\), for which \(F_s=e^{\lambda R_s}\), and put \(b_1=b_{+,0}\). Suppose every \(s\)-propagation used by \(\chi W\) has elapsed radial time at most \(T=ta\). The exact total-row Laplace transform gives, for every \(z>\lambda\),

$$
\begin{aligned}
D(z)&=4\sinh^2\!\left(\frac14\sqrt{z^2-\lambda^2}\right),\\
\sum_J|G_{s,N,J}|([0,T])
&\le e^{zT}D(z)^{-N},\\
\int_{\operatorname{supp}\chi}e^{\lambda R_s}\,d|W|
&\le e^{(z-\lambda)T}D(z)^{-N}
\int e^{\lambda R_s}\,d|\mu_t|.
\end{aligned}
\tag{ACF-9}
$$

Only the causal ancestors of the compact support need be included in the last integral. The third line follows pointwise from
\(e^{\lambda(R_{\rm source}-u)}
=e^{\lambda R_{\rm source}}e^{-\lambda u}\).
It uses the exact total-row measure bound, and does not combine a worst cone growth with a separate angular worst case.

Let \(\mathcal J_{s,+}(y)\) denote the contribution of the positive branch in (ACF-5) to the identity \(\langle\Psi_s,y\rangle=\langle\mathcal Q_N\Psi_s,\chi W\rangle\). Combining (ACF-7) with that adjoint pairing gives the source-normalized cold-branch bound

$$
\boxed{
|\mathcal J_{s,+}(y)|
\le
\operatorname{poly}(a)\,
N!\left(\frac{2b_1}{ra}\right)^N
e^{(z-\lambda)ta}D(z)^{-N}
\int e^{\lambda R_s}\,d|\mu_t|.}
\tag{ACF-10}
$$

For the negative branch the same argument uses \(e^{-\lambda R_s}\) and replaces \(z-\lambda\) by \(z+\lambda\). The actual window is the sum of those two branch pairings. The fixed-order \(t\)-transport and its physical support are still present in \(\mu_t\); they have not been discarded as a normalization factor.

If \(N/a\to\rho\), the exponential multiplier in (ACF-10) is

$$
\mathcal E(\rho,z)
=\rho\left[
\log\left(\frac{2b_1\rho}{r}\right)-1-\log D(z)
\right]+(z-\lambda)t.
\tag{ACF-11}
$$

In the small-\(\rho\) interior regime, \(D(z)\sim\lambda(z-\lambda)/2\), and the optimizing scale is \(z-\lambda\sim\rho/t\). The leading expression is therefore
\[
\mathcal E(\rho,z)
=\rho\log\left(\frac{4b_1t}{\lambda r}\right)+O(\rho^2).
\]
The raw \(\rho\log\rho\) improvement has canceled against the causal inverse cost.

There is also a simple ceiling for this particular absolute analytic certificate. Causal support requires \(t\ge\rho/2\), and
\[
\log D(z)<\frac z2.
\]
Hence

$$
\mathcal E(\rho,z)
\ge
\rho\left[
\log\left(\frac{2b_1\rho}{r}\right)-1-\frac\lambda2
\right],
\qquad
\sup_{\rho,z}\bigl(-\mathcal E(\rho,z)\bigr)
\le\frac{r e^{\lambda/2}}{2b_1}<r.
\tag{ACF-12}
$$

For the last strict inequality, the two row atoms and two radial endpoint atoms of the conjugated kernel imply
\[
b_1\ge2+\cosh(\lambda/2).
\]
Allowing all positive \(\rho\) in the supremum only enlarges the permitted gain, so (ACF-12) remains valid with the analytic support restriction.

For the direct local neighborhoods used in (ACF-5), the fixed cross multiplier has a turning surface. A neighborhood confined to the common physical branch has a scaled radius bounded by a macroscopic radial distance, at most \(.36\) in the working band. Thus this certificate does not supply the suppression \(8.6743863738-7.5398223686=1.1345640052\ldots\) needed to reduce the attained cold deficit scale to the proposed cap. This is a limitation of the stated absolute derivative and inverse bounds. It is not an impossibility theorem for \(\mathcal Q_N\), for a signed-moment estimate, or for another common filter.

## Physical row elimination

A common operator with bounded row order could avoid the growing propagation range in (ACF-3). Here is the exact discrete algebra and the inverse it introduces.

Let \(S f(E,J)=f(E,J+1)\), and let \(T_bf(E,J)=f(E+b,J)\). Put
\[
a_C(J)=\frac{2J+1}{4C},\qquad
b_C(J)=\frac{1-2J}{4C},
\]
and let \(\mathcal A_C\) denote the radial cosine at fixed row. In physical coordinates,

$$
\begin{aligned}
K_C&=T_{a_C}S-2\mathcal A_C+T_{b_C}S^{-1},\\
\mathscr P_C:=T_{-a_C}K_CS
&=S^2+B_CS+C_C,\\
B_C&=-2T_{-a_C}\mathcal A_C,\qquad
C_C=T_{-J/C}.
\end{aligned}
\tag{ACF-13}
$$

In particular, the energy operator \(B_C\) is explicit:

$$
\begin{aligned}
(B_Cf)(E,J)
&=-2\int f\!\left(
E-a_C-\frac{2R'_Cr+r^2}{C},J
\right)d\mathcal C_h(r),\\
R'_C&=R_C(E,J+1).
\end{aligned}
\tag{ACF-14}
$$

Its two endpoint atoms have coefficient \(-1\) and maps

$$
L_C(E,J)=E-\frac{J+1}{2C}-\frac{R'_C}{C},
\qquad
U_C(E,J)=E-\frac{J+1}{2C}+\frac{R'_C}{C}.
\tag{ACF-15}
$$

On a compact common region with \(E>|J+1|\), \(E<\min(s,t)\), and \(s>t\), these endpoints are strictly ordered:
\[
L_s<L_t<U_t<U_s.
\]
The maps are increasing in energy for large charge. Thus \(d^*=B_s^*-B_t^*\) has an isolated most-backward atom, the negative pushforward by \(L_s\). Factoring out that map leaves a causal residual: its other atoms have strictly positive delays, and its continuous part has bounded density near zero delay. On a fixed finite interval, a sufficiently large exponential weight makes its Volterra Neumann series convergent. This supplies a local causal finite-measure inverse at some finite weight. It does not identify a useful asymptotic weight or control the upper-boundary donor.

The formal left-division calculation displays why this inverse matters. With \(\sigma\) denoting row shift on coefficient operators, put
\[
d=B_s-B_t,\qquad e=C_s-C_t,\qquad
u=d^{-1}e,\qquad v=B_t-\sigma(u),\qquad
w=C_t-vu.
\]
Then \(\mathscr P_s-\mathscr P_t=d(S+u)\), and
\[
\mathscr P_t=(S+v)(S+u)+w.
\]
A bounded-row-order common left multiple can therefore be sought using \(d^{-1}\) and a further inverse of \(w\). This is an operator elimination, not yet a compact physical common filter. In particular, \(d1=0\), so a global ordinary inverse without a causal boundary condition is unavailable.

## Frozen causal inverse

The first inverse has a sharp scalar result. Freeze the scaled energy at \(x\), take \(j=0\), and suppose \(\sigma>\tau>x\). Define

$$
v_s=2\sqrt{1-x/\sigma},\qquad
v_t=2\sqrt{1-x/\tau},\qquad v_s>v_t>0.
\tag{ACF-16}
$$

The frozen energy-Laplace symbol is the entire function

$$
d_0(z)=
-2\cosh\!\left(\frac12\sqrt{v_s^2z^2-\lambda^2}\right)
+2\cosh\!\left(\frac12\sqrt{v_t^2z^2-\lambda^2}\right).
\tag{ACF-17}
$$

Its inverse is an actual causal locally finite signed measure. Existence first follows at a large weight by factoring out its isolated leftmost endpoint atom, as above. Its precise growth can be read from the following zero calculation.

Put \(A=v_s^2\), \(B=v_t^2\). Equality of the two cosh terms shows that every nonzero zero, with \(u=z^2\), satisfies for some integer \(k\ge1\)

$$
(A-B)^2u^2+
2k^2\lambda^2(A+B)u+
k^2(k^2-4)\lambda^4=0.
\tag{ACF-18}
$$

For \(k=1\), there is exactly one positive root; for \(k\ge2\), all roots are nonpositive. The only zero in \(\operatorname{Re}z>0\) is therefore the simple positive root

$$
\boxed{
p_*^2=
\frac{3\lambda^2}
{A+B+\sqrt{(A+B)^2+3(A-B)^2}},
\qquad
0<p_*<\lambda/v_s<\lambda/v_t.}
\tag{ACF-19}
$$

Existence and simplicity follow directly from the strictly decreasing equation
\[
\sqrt{\lambda^2-Ap_*^2}+
\sqrt{\lambda^2-Bp_*^2}=\lambda.
\]
The possible roots with \(k=0\) give only \(z=0\).

To pass from the symbol to a measure bound, set \(\ell_c=v_c/2\). The massless comparison has symbol and exact causal inverse

$$
\begin{aligned}
d_{\rm free}(z)
&=-4\sinh\!\left(\frac{\ell_s+\ell_t}{2}z\right)
\sinh\!\left(\frac{\ell_s-\ell_t}{2}z\right),\\
G_{\rm free}
&=-\sum_{m,n\ge0}
\delta_{\ell_s+m(\ell_s+\ell_t)+n(\ell_s-\ell_t)}.
\end{aligned}
\tag{ACF-20}
$$

This atom train has polynomial variation through time \(T\). Let \(R_*=1/d_0'(p_*)<0\). On every closed positive half-plane,

$$
F(z)=\frac1{d_0(z)}
-\frac1{d_{\rm free}(z)}
-\frac{R_*}{z-p_*}
\quad\hbox{is analytic and}\quad
F(z)=O((1+|z|)^{-1}).
\tag{ACF-21}
$$

Indeed, the pole subtraction removes the sole right-half-plane zero. At large \(|z|\), the massive and massless symbols differ by \(O(e^{\ell_s\operatorname{Re}z}/|z|)\). The two sinh factors of \(d_{\rm free}\) are bounded away from zero on every positive vertical line. The same lower bound holds for \(d_0\) at sufficiently large \(|z|\), and its remaining compact part is controlled after the pole is removed.

Fourier Plancherel on a positive vertical line, with analytic continuation to its right, now gives a causal density whose weighted \(L^2\) norm is finite for every positive weight. Cauchy--Schwarz converts that norm to variation on \([0,T]\). Uniqueness against the already constructed large-weight causal inverse yields

$$
\boxed{
\begin{aligned}
G_0&=R_*e^{p_*T}dT+G_{\rm rem},\\
|G_{\rm rem}|([0,T])&\le C_\epsilon e^{\epsilon T}
\quad(\epsilon>0),\\
|G_0|([0,T])&\sim\frac{|R_*|}{p_*}e^{p_*T}.
\end{aligned}}
\tag{ACF-22}
$$

In particular \(|G_0|([0,T])\le C e^{p_*T}\). This is a sharp signed-measure estimate, not only a formal pole location.

For nearly equal cutoffs \(c\), the new rate tends to
\[
p_*(x)=\frac{\pi\sqrt3}{\sqrt{1-x/c}},
\]
whereas the original scalar Klein--Gordon energy rate is
\[
\frac{\lambda}{v_c}
=\frac{2\pi}{\sqrt{1-x/c}}.
\]
The ratio is \(\sqrt3/2<1\). Therefore this frozen inverse need not add a leading propagation exponent when composed with the original Green transport.

## Unfinished physical transport

The frozen result does not prove the same rate for the actual operators (ACF-14). Their endpoint maps vary slowly, but shifted delta measures are not close in total variation: distinct shifts have distance two. Thus a coefficient-freezing error of size \(O(a^{-1})\) in the maps is not an \(O(a^{-1})\) perturbation in the measure operator norm used above.

A source-sensitive estimate using regularity of the actual deficit, or a direct analysis after straightening the isolated endpoint map, could retain the needed signed cancellation. Neither is proved here. The second elimination inverse \(w^{-1}\), the nonzero-spin region, the compact cutoff boundary terms, the positive donor reserve, and the complete inverse energy also remain uncontrolled.

The established output is an exact finite-measure approximate filter with its source-normalized cost, and a sharp causal-measure theorem for the first frozen scalar elimination operator. There is presently no completed common integer-row transport meeting the actual annulus budget.
