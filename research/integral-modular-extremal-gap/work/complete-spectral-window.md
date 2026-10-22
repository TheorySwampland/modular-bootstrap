# Complete signed source in a finite spectral window

For the current shifted raw transport, the complete scalar and nonscalar exterior sample source has a full shaped inverse-energy bound throughout the window \(|r|\le2.4a\), including every cusp eigenvalue \(r_\ell\le2.4a\):

$$
\boxed{
\|P_B^{-1/2}b^{\rm sample}_{a,2.4a}\|
\le e^{7.487a}
}
\tag{1}
$$

for all sufficiently large \(a\). This is below the required exponent \(4\pi\sqrt{.36}=7.5398223686\ldots\) by more than \(0.0528\).

The scalar improvement comes from rotating its branch integral all the way to the imaginary axis. The actual positive-zero product absorbs the growing polynomial denominator on that axis. This removes the earlier exponential loss from an angle bounded away from \(\pi/2\). Combining the result with the new nonscalar theorem gives (1) for the complete sample source.

The estimate is still spectrally truncated. The high-frequency response in the actual band metric remains unbounded by the present argument. The separate low source and scalar-cut coordinate also retain their own estimates; they are not included in the definition of \(b^{\rm sample}\).

The [entry](../ENTRY.md) was read in full. The inputs are the actual scalar branch identity in [signed scalar Mellin sampling](scalar-signed-mellin.md), its full inverse-energy normalization in [finite Eisenstein sampling](low-eisenstein-sampling.md), and the new product absorption and nonscalar theorem in [nonscalar spectral sampling](nonscalar-spectral-sampling.md). This synthesis and the endpoint scalar rotation await independent review.

## Scalar endpoint rotation

Retain the exact scalar source

$$
\sigma_a=\mu_a-M\delta_g,\qquad
\nu_a=(\mathcal T_a^*-I)\sigma_a,
\qquad
A_a(s)=\sum_kd_kE_k^s,
\tag{2}
$$

with its prescribed cut-cancelling integer \(M\). All finite reproduced coordinates vanish. Write

$$
\begin{aligned}
G_a(t)&=\frac{H_a(t)}{\Pi_B(-t)},\\
H_a(t)&=-P_a(-t)
\int\frac{\Pi_B(E)}{P_a(E)}
\ell_N(E,t)\,d\sigma_a(E).
\end{aligned}
\tag{3}
$$

The established exact complex-power identity is

$$
A_a(s)=\int E^s\,d\nu_a(E)
+\frac{\sin(\pi s)}{\pi}\int_0^\infty t^sG_a(t)\,dt.
\tag{4}
$$

Keep \(P_a=F_aW_a\), with fixed-degree \(F_a\), \(D_a=\deg W_a=(.2271+o(1))a\), and every root of \(W_a\) at least \(B=.36a\). Let

$$
n_a=\#\{k:E_k\le2B\}=(1.44+o(1))a.
\tag{5}
$$

For real \(y\), the product and polynomial bounds are

$$
\begin{aligned}
|\Pi_B(-iy)|
&\ge\left(1+\frac{y^2}{B^2}\right)^{n_a/8},\\
\frac{|W_a(-iy)|}{W_a(0)}
&\le\left(1+\frac{y^2}{B^2}\right)^{D_a/2}.
\end{aligned}
\tag{6}
$$

The first bound follows by keeping only the zeros below \(2B\), then using \(\log(1+x/4)\ge\frac14\log(1+x)\). Their exponent difference is strictly positive:

$$
\frac{n_a}{4}-D_a=(.1329+o(1))a.
\tag{7}
$$

Every fixed polynomial moment of the remaining decaying power has only polynomial cost in \(a\). The complete monotonicity estimate

$$
|\ell_N(E,iy)|\le\ell_N(E,0)
\tag{8}
$$

and the fixed-factor polynomial ratio bound therefore imply, uniformly for \(0\le\alpha\le1/2\),

$$
\int_0^\infty y^\alpha|G_a(iy)|\,dy
\le\operatorname{poly}(a)
\int \Pi_B(E)\frac{W_a(0)}{W_a(E)}
\ell_N(E,0)\,d|\sigma_a|(E).
\tag{9}
$$

The full scalar MWK source and the actual gap atom have the same endpoint upper rate. The established increasing source phase gives

$$
\boxed{
\sup_{0\le\alpha\le1/2}
\int_0^\infty y^\alpha|G_a(iy)|\,dy
\le e^{(C_{\rm cut}+o(1))a},
\qquad
C_{\rm cut}=3.716289759211\ldots .
}
\tag{10}
$$

In particular, the gap multiplicity has not been replaced by a small rounding error in this estimate.

For \(s=\alpha+ir\), \(r\ge0\), rotate the ray in (4) directly to \(t=iy\). There is no pole in the closed right quadrant. The small arc vanishes because \(\alpha>-1\). On the outer arc, the finite-product estimate

$$
\left|1+\frac{t}{E_k}\right|^2
\ge1+\frac{|t|^2}{E_k^2}
\qquad(\operatorname{Re}t\ge0)
\tag{11}
$$

gives the same polynomial degree surplus as (7). It dominates the degree of \(P_a\), the fixed regularization powers, and the arc length for all sufficiently large \(a\). Together with \(|\ell_N(E,t)|\le\ell_N(E,0)\), this makes the outer arc vanish at fixed \(a,r\), uniformly in its angle.

Consequently

$$
\int_0^\infty t^{\alpha+ir}G_a(t)\,dt
=e^{i\pi(1+\alpha)/2}e^{-\pi r/2}
\int_0^\infty y^{\alpha+ir}G_a(iy)\,dy.
\tag{12}
$$

For \(r<0\), rotate to the conjugate ray. Since \(|\sin(\pi(\alpha+ir))|\le e^{\pi|r|}\), equations (10) and (12) imply

$$
\left|
\frac{\sin(\pi s)}{\pi}
\int_0^\infty t^sG_a(t)\,dt
\right|
\le\exp\left[(C_{\rm cut}+o(1))a+\frac\pi2|r|\right].
\tag{13}
$$

The direct moment in (4) retains its established uniform total-variation rate \(T_{\rm box}=4\pi\sqrt{.28}\). Thus, for every fixed \(\rho>0\),

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\substack{0\le\alpha\le1/2\\|r|\le\rho a}}
|A_a(\alpha+ir)|
\le\Lambda(\rho)
:=\max\left\{
T_{\rm box},\ C_{\rm cut}+\frac\pi2\rho
\right\}.
}
\tag{14}
$$

This improves the earlier interior-angle estimate without altering the transport or its source.

## Joint scalar and nonscalar spectral vector

For each nonzero source row, retain the exact shifted samples and define

$$
A_J(r)=\sum_k d_{J,k}
\cos\left(r\operatorname{arcosh}\frac{\lambda_{J,k}}{|J|}\right).
\tag{15}
$$

The nonscalar theorem proves the same uniform rate \(\Lambda(\rho)\) for these signed sums. Its normalized coefficient bound is

$$
\sum_{r_\ell\le R}|c_{\ell,J}|^2
+\frac1{4\pi}\int_{-R}^{R}|\gamma_J(r)|^2\,dr
\le C|J|^3(R+1),
\tag{16}
$$

where

$$
c_{\ell,J}=|\Gamma(ir_\ell)|\rho_\ell(J),
\qquad
\gamma_J(r)=
\frac{2(2|J|)^{ir}\sigma_{-2ir}(|J|)}{\zeta(-2ir)}.
\tag{17}
$$

Equation (16) follows directly from the full positive form applied to a short rapidity interval; it simultaneously includes the cusp and Eisenstein contributions.

The exact complete exterior source vector is therefore

$$
\begin{aligned}
V_a^{\rm E}(r)
&=A_a(-ir)+K(r)A_a(ir)
+\sum_{J\ne0}\gamma_J(r)A_J(r),\\
V_{a,\ell}^{\rm C}
&=\sum_{J\ne0}c_{\ell,J}A_J(r_\ell).
\end{aligned}
\tag{18}
$$

All used source rows occur in these sums. The scalar source has no cuspidal component.

Let \(b^{\rm sample}_{a,R}\) be the band vector obtained by retaining \(|r|\le R\) and \(r_\ell\le R\) in the pairing of (18) with the full normalized pre-trace map. The actual positive form gives

$$
\begin{aligned}
\|P_B^{-1/2}b^{\rm sample}_{a,R}\|^2
\le{}&
\frac1{4\pi}\int_{-R}^{R}|V_a^{\rm E}(r)|^2\,dr\\
&+\sum_{r_\ell\le R}|V_{a,\ell}^{\rm C}|^2.
\end{aligned}
\tag{19}
$$

The number of source rows is \(O(a)\). Applying Cauchy–Schwarz over these rows, followed by (16), adds only a polynomial factor when \(R=\rho a\). The scalar term likewise adds only a polynomial factor, since \(|K(r)|=1\). Equations (14)–(19) prove

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|P_B^{-1/2}b^{\rm sample}_{a,\rho a}\|
\le\Lambda(\rho).
}
\tag{20}
$$

At \(\rho=2.4\),

$$
\Lambda(2.4)
=3.716289759211\ldots+1.2\pi
=7.4862009435\ldots<7.487,
\tag{21}
$$

which proves (1), including the joint scalar and nonscalar continuous spectrum and all cuspidal terms in the stated window.

The sample coefficients were combined before taking their norms. Their diagonal sampling obstruction is therefore compatible with (20). Conversely, the complete scalar exterior feature retains a positive atomic high-frequency mean square, as proved in [the atomic tail calculation](scattering-atomic-tail.md). Sending \(R\) to infinity in (19) cannot finish the full inverse estimate. The unresolved quantity is the norm of the omitted response after restriction to the shaped physical band.
