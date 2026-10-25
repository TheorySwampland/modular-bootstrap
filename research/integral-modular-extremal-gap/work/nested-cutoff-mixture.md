# Signed mixture of nested clearing cutoffs

No signed combination of a fixed finite set of distinct macroscopic clearing cutoffs makes the actual continuum nonnegative. This holds for arbitrary real coefficients summing to one, including coefficients of arbitrarily large exponential or faster growth. The charge threshold is independent of those coefficients.

Every initializer in the combination retains the same protected unit scalar at \(g=.15a\). Increasing the clearing cutoff removes more continuum and does not move that atom. A largest positive coefficient supplies a negative collar; all larger-cutoff continua vanish there, while every smaller-cutoff contribution has a strictly smaller exponential rate. The normalization of the coefficients bounds all opposing terms relative to that largest positive coefficient.

The result concerns a fixed finite set of separated scaled cutoffs. It does not settle a growing or dense family, where the separation of the relevant collar rates can disappear. No improved admissible gap follows.

The [entry](../ENTRY.md) was reread in full. The construction and threshold capacity are from [intrinsic initialization](intrinsic-initialization.md), the sign test and positive-form tail estimate are from [intrinsic annulus sign](intrinsic-annulus-sign.md), and the full source estimates are from [compact signed initialization](threshold-dual-control.md) and [shaped inversion](shaped-inverse.md). The argument below uses their actual completed kernel, every integer spin, and every vacuum denominator. The new deductions have not received independent review.

## A common protected atom

Fix

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
g=\kappa a,\qquad C=\beta a,\qquad
\nu=\delta_{(g,0)}.
\tag{NCM-1}
$$

Write \(I_D=\Omega_D\), \(P_D=1+R_{I_D}\), and \(P=1+R\). For every fixed \(d\in[\kappa,\beta)\), put \(D=da\) and define

$$
\begin{aligned}
u_D&=P_D^{-1}\rho_a^{\rm MWK}|_{I_D},\\
f_D&=P_D^{-1}(R\nu)|_{I_D},\\
q_D^0&=-u_D-f_D,\\
\tau_D&=6-t(\nu+q_D^0d\omega),\\
p_D&=q_{D,C}=q_D^0+\tau_D\theta_{D,C},\\
\theta_{D,C}
&=\frac{\eta_C-\eta_D}{\mathfrak c_D-\mathfrak c_C}.
\end{aligned}
\tag{NCM-2}
$$

The inverse densities are extended by zero outside \(I_D\). All atoms remain separate from the density Hilbert space. In particular, for \(D>g\), the protected atom lies inside the larger band and is still retained exactly. The continuum equation on that band is

$$
r_D=\rho_a^{\rm MWK}+Pp_D+R\nu,\qquad
r_D|_{I_D}=0,\qquad
t(\nu+p_Dd\omega)=6.
\tag{NCM-3}
$$

The complete positive-energy measure is \(\nu+r_Dd\omega\). The vacuum coefficient remains one, and \(p_D\) is supported in \(I_C\).

The same-atom extension retains the root-energy bound

$$
\sqrt{Q(p_D)}\le e^{aR(d)+o(a)},\qquad
R(d)=4\pi\sqrt{d(1+d)}.
\tag{NCM-4}
$$

Here is the atom accounting needed for this statement. The full leading-vacuum inverse has root-energy rate at most \(R(d)\). The full vacuum remainder has rate at most \(2\pi\sqrt d+4\pi d<R(d)\), since \(d<\beta<9/16\). The directional physical-column estimate gives

$$
\sqrt{Q(f_D)}
\le \exp\!\left\{4\pi a\sqrt{d(d-\kappa)}+o(a)\right\},
\qquad
4\pi\sqrt{d(d-\kappa)}<R(d).
\tag{NCM-5}
$$

Thus the atom inverse is not assumed to have polynomial energy when it lies inside the larger band. Its exponential cost is included and is smaller than the vacuum inverse cost.

For the threshold, the ordinary inverse price identity and the normalized physical price estimate give

$$
\begin{aligned}
t(\nu-f_Dd\omega)&=\zeta_D(g,0),\\
\tau_D&=6-\zeta_D(g,0)+t(u_Dd\omega),\\
|\zeta_D(g,0)|
&\le
\exp\!\left\{4\pi a
\left[\sqrt{d(d-\kappa)}-d\right]+o(a)\right\}.
\end{aligned}
\tag{NCM-6}
$$

The unit-origin-window calculation for the actual vacuum inverse gives
\[
|t(u_Dd\omega)|\le e^{a[R(d)-4\pi d]+o(a)}.
\]
Since \(R(d)-4\pi d>0\), the fixed threshold and protected price are smaller. Hence \(|\tau_D|\le e^{a[R(d)-4\pi d]+o(a)}\). Exact orthogonality and the capacity difference now give

$$
Q(p_D)=Q(q_D^0)+
\frac{\tau_D^2}{\mathfrak c_D-\mathfrak c_C},
\qquad
\mathfrak c_D-\mathfrak c_C=e^{-8\pi da+o(a)},
\tag{NCM-7}
$$

which proves (NCM-4). The corresponding ordinary source-variation bound is \(e^{a[R(d)+4\pi d]+o(a)}\). The sign obstruction below does not use that variation bound.

All these estimates are uniform over a fixed finite list of values of \(d\), by taking the largest of finitely many charge thresholds. No uniformity for a shrinking interval of cutoffs is asserted.

## Exact nested projection

At fixed \(a,C,\nu\), \(p_D\) is the unique minimum-energy density supported in \(I_C\) satisfying (NCM-3). The affine constraint sets are nested as \(D\) increases. If \(B<D<C\), their difference has zero threshold and zero complete continuum on \(I_B\). Minimum-energy orthogonality therefore gives

$$
Q(p_B,p_D-p_B)=0,\qquad
Q(p_B,p_D)=Q(p_B).
\tag{NCM-8}
$$

This identity uses the same forcing \(\rho_a^{\rm MWK}+R\nu\) at both cutoffs. Moving the protected atom would change the affine constraint sets and would invalidate this argument.

There is also an explicit ordinary Schur formula. Put \(X=I_D\setminus I_B\), let \(\mathcal L=\mathcal L_{B,D}\) be the lift clearing \(I_B\), and let \(S=S_{B,D}\) be its positive Schur operator. Set

$$
\zeta=\zeta_B|_X,\qquad
\Gamma_{B,C}=\mathfrak c_B-\mathfrak c_C,\qquad
T=S-\frac{\zeta\otimes\zeta}{\Gamma_{B,C}}.
\tag{NCM-9}
$$

The [threshold-constrained cutoff flow](constrained-cutoff-flow.md) gives the corresponding differential and finite-shell identities for the global intrinsic initializer. Its rank-one denominator is \(\mathfrak c_B\); the denominator here is \(\Gamma_{B,C}=\mathfrak c_B-\mathfrak c_C\), because every density is confined to the same fixed outer support \(I_C\).

The nested capacity identity yields
\[
\langle\zeta,S^{-1}\zeta\rangle
=\mathfrak c_B-\mathfrak c_D
<\Gamma_{B,C}.
\]
Thus \(T\) is positive and invertible. If \(r=r_B|_X\) and \(h=T^{-1}r\), the exact increment is

$$
\boxed{
p_D-p_B=-\mathcal Lh+
\theta_{B,C}\langle\zeta,h\rangle.}
\tag{NCM-10}
$$

Indeed, this density has zero threshold, preserves \(I_B\), and changes the continuum on \(X\) by \(-Th=-r\). To identify it with the minimum-energy increment, let \(v\) be any threshold-zero density supported in \(I_C\) with zero complete response on \(I_D\). Then \(Q(\mathcal Lh,v)=0\), because \(\mathcal Lh\) is supported in \(I_D\), and \(Q(\theta_{B,C},v)=t(vd\omega)/\Gamma_{B,C}=0\). Together with the minimum property of \(p_B\), this proves the required orthogonality to the tangent space at \(p_D\).

Its exact energy follows either by direct pairing or the rank-one inverse formula:

$$
\boxed{
\begin{aligned}
Q(p_D)-Q(p_B)
&=Q(p_D-p_B)=\langle r,T^{-1}r\rangle\\
&=\langle r,S^{-1}r\rangle+
\frac{\langle\zeta,S^{-1}r\rangle^2}
{\mathfrak c_D-\mathfrak c_C}.
\end{aligned}}
\tag{NCM-11}
$$

Every displayed Schur pairing lies on an annulus away from the scalar origin.

For \(D_1<\cdots<D_m<C\), write \(p_j=p_{D_j}\), \(e_j=Q(p_j)\), and \(\Delta_j=p_j-p_{j-1}\). Equations (NCM-8) imply mutual orthogonality of the increments and their orthogonality to \(p_1\). For arbitrary real weights \(\sum_jw_j=1\), define \(s_j=\sum_{k=j}^m w_k\). Then

$$
\boxed{
Q\!\left(\sum_{j=1}^m w_jp_j\right)
=e_1+\sum_{j=2}^m s_j^2(e_j-e_{j-1}).}
\tag{NCM-12}
$$

This exact energy accounting retains the signed coefficients. The following obstruction is stronger than a consequence of an energy upper bound: it excludes positivity without any bound on the coefficients or on the mixture energy.

## A finite family of collar tests

Fix once and for all

$$
\kappa\le d_1<d_2<\cdots<d_m<\beta,
\qquad D_j=d_ja.
\tag{NCM-13}
$$

Repeated cutoffs can first be combined into one coefficient. Define

$$
\begin{aligned}
u_b(x)&=4\pi\left[\sqrt{b(b-x)}-b\right],\\
L(b)&=4\pi\left[\sqrt{b(1+b)}-b\right],\\
M_d(b)&=L(b)-u_b(d)
=4\pi\left[\sqrt{b(1+b)}-\sqrt{b(b-d)}\right].
\end{aligned}
\tag{NCM-14}
$$

For each \(j\), choose a fixed \(b_j>d_j\), sufficiently close to \(d_j\), such that

$$
\begin{gathered}
b_j<\min\{\beta,\ d_j/(1-d_j),\ d_{j+1}\}
\quad(j<m),\\
b_m<\min\{\beta,\ d_m/(1-d_m)\},\\
M_{d_j}(b_j)>
\max\left\{4\pi\sqrt{b_j},\ \max_{i<j}R(d_i)\right\}.
\end{gathered}
\tag{NCM-15}
$$

The maximum over \(i<1\) is omitted. These choices exist because \(M_d(b)\to R(d)\) as \(b\downarrow d\), \(R\) is strictly increasing, and \(R(d)>4\pi\sqrt d\).

Use the sign-compatible cutoff-derivative window at \(b_j\), with its fixed parameter \(\lambda_j\) strictly between \(L'(b_j)\) and \(\partial_bu_b(d_j)|_{b=b_j}\). Write \(W_{j,a}=a\lambda_jU_{b_ja}-\partial_bU_{b_ja}=w_{j,a}+\delta_{j,a}\), with the same compact turning cutoff as in intrinsic annulus sign. The admitted estimates are

$$
\begin{aligned}
w_{j,a}&\ge0\quad(E\ge D_j),&
\operatorname{supp}w_{j,a}&\subset\{E<b_ja\},\\
\mathcal L_{j,a}
:=-\int w_{j,a}\rho_a^{\rm MWK}d\omega
&=e^{aL(b_j)+o(a)}>0,&
Q(\delta_{j,a})&\le e^{-8\pi b_ja+o(a)}.
\end{aligned}
\tag{NCM-16}
$$

Define the nonnegative ordinary collar test

$$
\varphi_{j,a}=\mathbf1_{I_{D_j}^{\,c}}w_{j,a}.
\tag{NCM-17}
$$

Its support is contained in \(I_C\setminus I_g\). The indicator is used only for an ordinary response pairing; no differential-window identity or small-energy assertion is applied to this truncated test.

For the matching initializer \(p_j\), the complete continuum is zero on \(I_{D_j}\). The exact full-window identity therefore gives

$$
\begin{aligned}
\int\varphi_{j,a}r_{D_j}d\omega
={}&-\mathcal L_{j,a}-6a\lambda_j-w_{j,a}(g,0)\\
&-\int\delta_{j,a}\,d[P(\nu+p_jd\omega)].
\end{aligned}
\tag{NCM-18}
$$

The protected term is negligible even when \(g<D_j\): its absolute value is at most \(e^{a u_{b_j}(\kappa)+o(a)}\), with \(u_{b_j}(\kappa)<0\). There is no need to assert its sign. The tail pairing has absolute value at most
\[
e^{-4\pi b_ja+o(a)}\bigl(1+\sqrt{Q(p_j)}\bigr).
\]
Its exponent is strictly smaller than \(L(b_j)\), since
\[
R(d_j)-4\pi b_j<L(b_j).
\]
Consequently

$$
\boxed{
\int\varphi_{j,a}r_{D_j}d\omega
=-\mathcal L_{j,a}(1+o(1)).}
\tag{NCM-19}
$$

For a smaller cutoff \(i<j\), the local positive-form observation estimate gives
\[
\|Pp_i\|_{L^2(\operatorname{supp}\varphi_{j,a},d\omega)}
\le\operatorname{poly}(a)\sqrt{Q(p_i)}.
\]
The physical reference volume of this collar is polynomial. On \(E<b_ja\), the full vacuum has local ordinary mass at most \(e^{4\pi\sqrt{b_j}\,a+o(a)}\); its remaining denominators and continued contribution have smaller rates. The fixed protected column has polynomial local mass. Finally,
\[
\|\varphi_{j,a}\|_\infty
\le e^{a u_{b_j}(d_j)+o(a)}.
\]
Thus

$$
\left|\int\varphi_{j,a}r_{D_i}d\omega\right|
\le
\exp\!\left\{
a\left[u_{b_j}(d_j)+
\max\{R(d_i),4\pi\sqrt{b_j}\}\right]+o(a)
\right\}
\quad(i<j).
\tag{NCM-20}
$$

By (NCM-15), this rate is strictly smaller than \(L(b_j)\). In particular, there is a number \(\epsilon_j(a)\to0\), depending only on the fixed cutoff list, such that

$$
\left|\int\varphi_{j,a}r_{D_i}d\omega\right|
\le\epsilon_j(a)\mathcal L_{j,a}
\quad(i<j).
\tag{NCM-21}
$$

For \(i>j\), \(b_j<d_i\), so every physical point in the test support belongs to \(I_{D_i}\). Hence

$$
\int\varphi_{j,a}r_{D_i}d\omega=0
\quad(i>j).
\tag{NCM-22}
$$

Equations (NCM-19)--(NCM-22) form a finite triangular family of negative tests, with exponentially smaller entries below the diagonal. Their error bounds are uniform over the fixed finite set of indices.

## Arbitrary signed coefficient obstruction

**Theorem.** For the fixed cutoff list (NCM-13), there exists \(a_0\), depending on that list but not on any coefficients, such that for every \(a\ge a_0\) and every real vector \(w=(w_1,\ldots,w_m)\) with \(\sum_jw_j=1\), the initializer

$$
\chi_w=\nu+\left(\sum_{j=1}^m w_jp_j\right)d\omega
\tag{NCM-23}
$$

has a negative continuum part in \(I_C\setminus I_g\).

**Proof.** Put \(M=\max_j(w_j)_+\), and choose an index \(j\) with \(w_j=M\). Since the weights sum to one,

$$
M\ge\frac1m,\qquad
\sum_{w_i>0}w_i\le mM,\qquad
\sum_{w_i<0}|w_i|
=\sum_{w_i>0}w_i-1\le mM.
\tag{NCM-24}
$$

In particular, every \(|w_i|\le mM\). This bound is valid without an upper bound on \(M\).

Linearity and \(\sum_iw_i=1\) identify the actual mixture continuum with \(r_w=\sum_iw_i r_{D_i}\); the original vacuum and the protected unit atom are both retained. Pair with the test belonging to the selected index. Equations (NCM-19)--(NCM-22) yield

$$
\int\varphi_{j,a}r_wd\omega
\le
-M\mathcal L_{j,a}(1-o(1))
+m^2M\epsilon_j(a)\mathcal L_{j,a}<0
\tag{NCM-25}
$$

for all sufficiently large \(a\), uniformly over \(j\) and \(w\). The test is nonnegative and supported in \(I_C\setminus I_g\), so the continuum cannot be nonnegative there. This proves the theorem. \(\square\)

The coefficients may depend arbitrarily on the charge. Exponential coefficient growth, cancellation of large total source variation, and a large mixture energy do not evade (NCM-25), because the proof normalizes by the largest positive coefficient before estimating the other terms.

In particular, no such finite mixture can produce a positive annulus while meeting the desired source-variation rate below \(4\pi\sqrt\beta=7.5398223686\ldots\). The stronger conclusion is that it cannot produce that positive annulus at any source-variation cost.

## Remaining cutoff regime

The proof uses a separate fixed collar above every cutoff and a strict positive gap between \(R(d_j)\) and every earlier \(R(d_i)\). If the number of cutoffs grows or neighboring scaled cutoffs coalesce with the charge, the errors in (NCM-21) need not be small relative to the number and placement of the coefficients. A continuous signed cutoff measure also need not have a largest positive atom to which (NCM-24) applies.

The exact nested projection and Schur identities remain available for such investigations, but this note proves no uniform shrinking-collar estimate and no obstruction or construction for dense cutoff averaging. Those possibilities, as well as initializers outside the span of these nested minimum-energy profiles, remain separate questions.
