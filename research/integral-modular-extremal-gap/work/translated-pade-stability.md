# Finite-charge stability under a physical translation

The actual translated Padé target-zero measure is within \(O(m^{-1})\) of its coupled limiting measure in Wasserstein distance, uniformly over the physical shifts of the specified source. This stronger finite-charge statement controls a physical shift of order one, where weak convergence alone does not suffice.

For the two real origin poles, the complete positive row weight grows by at most \(C e^{9.19\delta}\). The leading MWK spin weight decays by at least \(e^{-38.935\delta}\). Consequently the full physical shift distribution, including its tail, can be used in an origin-pole calculation. This is a source-weight theorem; cancellation between the origin cluster and the other determinant poles still requires a separate argument.

The [entry](../ENTRY.md) was read in full. The candidate is [specified-shifted-source.md](specified-shifted-source.md). The finite-degree inputs are the real potential comparison and target zero-count comparison in [pade-coupled-potential.md](pade-coupled-potential.md), and the exact leading MWK density in [angular-source-bandwidth.md](angular-source-bandwidth.md). No spectral truncation or continuous replacement of the actual Padé polynomial is made.

## Uniform translated problem

Keep the specified \(m=\lfloor .227a\rfloor\), \(K=\lfloor .0001a\rfloor\), \(N/a\to\nu=.2272\), and write

$$
\begin{gathered}
p_0=4.2,\qquad b=p_0+r,\qquad
0\le r\le r_*:=\frac{\kappa^2}{4\beta d}=.625,\\
\delta=ad r,\qquad \ell=2m+1,\qquad
\tau_{a,r}=\frac1\ell\sum_{j=1}^{\ell}\delta_{x_{j,a,r}},\qquad
\eta_{a,r}=\frac1m\sum_{j=1}^{m}\delta_{z_{j,a,r}}.
\end{gathered}
\tag{1}
$$

Here the \(x_j\in(-1,1)\) are the actual target interpolation zeros and the \(z_j>b\) are the actual zeros of \(Q_{r,a}\). The translated spectral measure is still the complete discrete measure. Its target weight remains the unshifted \(\rho_{0,a}\) of the specified candidate.

Let \(\mathcal B_{E_b}\) and \(\mathcal B_F\) be the two balayage operators with \(E_b=[b,\infty\)) and \(F=[-1,1]\). Put \(T_b=\mathcal B_F\mathcal B_{E_b}\). Define \(\tau_b\) by

$$
\tau_b=\frac34\omega_F+\frac14T_b\tau_b,
\qquad \omega_F(dx)=\frac{dx}{\pi\sqrt{1-x^2}}.
\tag{2}
$$

All constants below are uniform for \(r\in[0,r_*]\). The accepted discrete norm comparison is uniform on this compact range: the target roots remain in \(F\), the translated spectral edge is at least \(p_0\), and the degree-to-charge ratio has not increased. The fixed target weight and its logarithmic derivative retain their uniform bounds.

## A finite-charge Wasserstein bound

For probability measures on \(F\), let \(W_1\) denote the usual dual Lipschitz distance. The actual measures satisfy

$$
\boxed{W_1(\tau_{a,r},\tau_b)\le\frac C m.}
\tag{3}
$$

Here is the quantitative step missing from a weak-limit argument. The real constrained-norm formula gives, uniformly for \(x\in F\),

$$
\log\left|\frac{Q_{r,a}(x)}{Q_{r,a}(0)}\right|
=\sum_{j=1}^{\ell}
\log\frac{\sqrt{b-x}+\sqrt{b-x_j}}
{\sqrt b+\sqrt{b-x_j}}+O(1).
\tag{4}
$$

The potential of \(\mathcal B_{E_b}\tau_{a,r}\) is twice the target average of the logarithm in (4). Since \(\ell=2m+1\), division by \(m\) leaves an error \(O(m^{-1})\), uniformly on \(F\). An additive constant is irrelevant in the following Fourier calculation.

For \(p>b\), put \(q(p)=p-\sqrt{p^2-1}\). The exact expansion

$$
\log(p-\cos\theta)
=\log\frac{p+\sqrt{p^2-1}}2
-2\sum_{k\ge1}\frac{q(p)^k}{k}\cos(k\theta)
\tag{5}
$$

converts the error in (4) into an error for the reverse balayage. To see this without losing a power of \(m\), write \(h(\cos\theta)=h_0+2\sum_{k\ge1}h_k\cos(k\theta)\) for a Lipschitz function \(h\), and let \(e_k\) be the Fourier coefficients of the normalized potential error. Then

$$
\begin{aligned}
&\left|\int h\,d\left[
\mathcal B_F\eta_{a,r}-T_b\tau_{a,r}\right]\right|\\
&\qquad\le
2\left(\sum_{k\ge1}k^2|h_k|^2\right)^{1/2}
\left(\sum_{k\ge1}|e_k|^2\right)^{1/2}
\le\frac C m\operatorname{Lip}(h).
\end{aligned}
\tag{6}
$$

The last inequality is Parseval and \(\left|\frac d{d\theta}h(\cos\theta)\right|\le\operatorname{Lip}(h)\). It uses the uniform \(L^2\) bound for the potential error, rather than estimating its Fourier coefficients separately. The harmless mass correction from \(\ell/(2m)\) is also \(O(m^{-1})\).

The finite-degree reverse zero-count estimate gives

$$
W_1\!\left(
\tau_{a,r},
\left(1-\frac{m}{2\ell}\right)\omega_F
+\frac{m}{2\ell}\mathcal B_F\eta_{a,r}
\right)\le\frac C m.
\tag{7}
$$

Combining (6) and (7), and replacing \(m/(2\ell)\) by \(1/4\), yields the finite-charge fixed-point error

$$
W_1\!\left(\tau_{a,r},\frac34\omega_F+\frac14T_b\tau_{a,r}\right)
\le\frac C m.
\tag{8}
$$

The required contraction is particularly strong in this metric. Use the exact coupling

$$
p=b+(b-x)\tan^2 u,\qquad
y=\frac{p\cos\theta+1}{p+\cos\theta},
\quad
u\sim\operatorname{Unif}[0,\pi/2],\quad
\theta\sim\operatorname{Unif}[0,\pi].
\tag{9}
$$

With \(t=\tan^2u\),

$$
0\le\frac{\partial y}{\partial x}
=\frac{t\sin^2\theta}{(p+\cos\theta)^2}
\le\frac1{4(b-1)^2}
\le .024415.
\tag{10}
$$

Thus \(T_b\) contracts \(W_1\) by at most the last constant. Equations (2) and (8) prove (3), with a uniform constant. This argument gives an actual finite-\(a\) estimate; it does not identify the discrete spectral-root measure with a continuous measure in total variation.

The same coupling has \(\partial y/\partial b\le0\) and

$$
\left|\frac{\partial y}{\partial b}\right|
\le\frac1{(b-1)^2}.
\tag{11}
$$

Iteration of (2) therefore proves that \(\tau_b\) decreases in stochastic order as \(b\) increases. It also gives

$$
W_1(\tau_b,\tau_{b'})
\le .025|b-b'|.
\tag{12}
$$

These order and quantitative statements will control translations of the positive error product.

## Positive product at an origin evaluation point

Fix either real origin determinant pole \(\zeta_{i,a}\), \(i\in\{-,+\}\), from [shifted-radial-residual.md](shifted-radial-residual.md). Put

$$
q_{i,a}=\frac{\zeta_{i,a}/a-c}{d}=-10.2+O(a^{-1}),
\qquad q_{i,a,r}=q_{i,a}+r,
\qquad A_i=\sqrt{p_0-q_{i,a}}.
\tag{13}
$$

Thus \(b-q_{i,a,r}=A_i^2\) is independent of the shift. Let \(\xi=\xi(E)\) be a retained physical source point and define the positive spectral square integral

$$
I_r(z)=\int
\frac{Q_{r,a}(p)^2}{(p-z)W_{r,a}(p)}\,d\mu_{a,r}(p).
\tag{14}
$$

The exact constrained-norm comparison, applied at \(q_{i,a,r}\) and \(\xi\), gives the following two-sided comparison with fixed constants:

$$
\boxed{
\frac{|W_r(q_{i,a,r})|I_r(q_{i,a,r})}
{|Q_r(q_{i,a,r})Q_r(\xi)|}
\asymp
a\prod_{j=1}^{\ell}
\frac{A_i-\sqrt{b-x_j}}
{\sqrt{b-\xi}+\sqrt{b-x_j}}.
}
\tag{15}
$$

For example, this follows by multiplying the constrained norm at \(q_{i,a,r}\) by the denominator ratio in (4); the positive ratio \(I_r(q_{i,a,r})/I_r(\xi)\) is uniformly bounded above and below. The factors \(1-\prod(A-b_j)/(A+b_j)\) in the exact continuous formula are uniformly separated from zero. All evaluation points stay in a fixed compact set to the left of the spectral support.

For the logarithm of one factor, set

$$
h_{b,\xi}(x)
=\log\frac{A_i-\sqrt{b-x}}
{\sqrt{b-\xi}+\sqrt{b-x}}.
\tag{16}
$$

It is uniformly Lipschitz in \(x\in F\). It increases with \(x\), and its derivative with respect to \(b\), at fixed \(\xi,A_i\), is

$$
\partial_b h_{b,\xi}(x)
=-\frac1{2\sqrt{b-x}[A_i-\sqrt{b-x}]}
-\frac1{2\sqrt{b-\xi}\sqrt{b-x}}<0.
\tag{17}
$$

Equation (3) changes the logarithm of the product in (15) by only \(O(1)\) when \(\tau_{a,r}\) is replaced by \(\tau_b\). Stochastic decrease of \(\tau_b\), together with (17), consequently proves

$$
\prod_{j=1}^{\ell}
\frac{A_i-\sqrt{b-x_{j,a,r}}}
{\sqrt{b-\xi}+\sqrt{b-x_{j,a,r}}}
\le C
\prod_{j=1}^{\ell}
\frac{A_i-\sqrt{p_0-x_{j,a,0}}}
{\sqrt{p_0-\xi}+\sqrt{p_0-x_{j,a,0}}}.
\tag{18}
$$

Moreover, (12) and the bounded derivatives of (16) give a reverse comparison \(C_D^{-1}\) whenever \(0\le\delta=ad r\le D\), with \(D\) fixed. This is a uniform finite-physical-shift statement, not an inference from \(r\to0\) alone.

## Complete origin row weight

Let \(P_\delta(E)=(B+\delta-E)^KQ_{r,a}(\xi(E))\), and retain the actual translated Padé error \(e_r\) from the exact row decomposition. Write

$$
\mathcal K_N(q,\xi)
=\frac1{\xi-q}-\Pi_N\!\left(\frac1{\,\cdot-q}\right)(\xi).
\tag{19}
$$

For physical \(J,E\), \(\delta=J^2/(4B)\) satisfies \(\delta\le E^2/(4B)\le\kappa E/(4\beta)\). Therefore \(q_{i,a,r}<\xi(E)<-1\) for large \(a\), uniformly on the retained source. The kernel in (19) is positive. Define the full positive row weight, before multiplying the finite pole residue, by

$$
\mathscr H_{i,a,r}(E)
=\frac{\Pi_B(E-\delta)}{|P_\delta(E)|}
|P_\delta(\zeta_{i,a}+\delta)e_r(q_{i,a,r})|
\mathcal K_N(q_{i,a,r},\xi(E)).
\tag{20}
$$

Then

$$
\boxed{
\mathscr H_{i,a,r}(E)
\le C e^{9.19\delta}\mathscr H_{i,a,0}(E).
}
\tag{21}
$$

There is also a lower comparison \(C_D^{-1}\mathscr H_{i,a,0}\) for \(0\le\delta\le D\).

To prove (21), the Padé part of (20) is exactly the left side of (15), times the positive factor \(q_a+r-q_{i,a,r}=q_a-q_{i,a}\), a fixed normalization, and
\[
\left(\frac{B-\zeta_{i,a}}{B+\delta-E}\right)^K.
\]
This turning-factor ratio decreases with \(\delta\). Equation (18) therefore controls the complete growing polynomial and error factor, including its dependence on the actual translated target zeros.

The positive-zero product action gives

$$
\frac{\Pi_B(E-\delta)}{\Pi_B(E)}
\le C\exp\left[
\left(2\pi\sqrt{\frac\beta{\beta-\kappa}}+o(1)\right)\delta
\right],
\qquad 2\pi\sqrt{\frac\beta{\beta-\kappa}}<8.227.
\tag{22}
$$

Finally, if \(q=-v\) and \(\xi=-u\), the exact kernel is

$$
\mathcal K_N(-v,-u)
=\frac{N+1}{v-u}
\left[P_{N+1}(u)Q_N^{\mathrm{Leg}}(v)
-P_N(u)Q_{N+1}^{\mathrm{Leg}}(v)\right]>0.
\tag{23}
$$

Here \(v\ge10.2-r_*+O(a^{-1})=9.575+O(a^{-1})\). The standard positive Legendre integral, or its uniform fixed-compact asymptotic, gives

$$
\frac{\mathcal K_N(q_{i,a,r},\xi)}
{\mathcal K_N(q_{i,a},\xi)}
\le C\exp\left[
\left(\frac\nu{d\sqrt{9.575^2-1}}+o(1)\right)\delta
\right],
\qquad \frac\nu{d\sqrt{9.575^2-1}}<.955.
\tag{24}
$$

The denominator ratio in (23) is uniformly bounded because \(\delta/E\le\kappa/(4\beta)<1\). Its positive bracket is uniformly separated from zero after division by \(P_N(u)Q_N^{\mathrm{Leg}}(v)\). Equations (18), (22), and (24) prove (21), since the two displayed exponents sum to \(9.180979\ldots<9.19\).

## The full physical spin tail

Let \(\rho^{(1)}_{a,J}(E)\) be the exact leading positive MWK density, with its vacuum null factors. The global bound already proved for that density is

$$
0\le\rho^{(1)}_{a,J}(ax)
\le\frac C a e^{4\pi a\sqrt x}
\exp\left[-\frac\pi{2x^{3/2}}\frac{J^2}a\right]
\le C\rho^{(1)}_{a,0}(ax)e^{-q_x\delta_J},
\quad q_x=\frac{2\pi\beta}{x^{3/2}}.
\tag{25}
$$

This bound includes the spin edges because the null factors cancel their denominators. Uniformly for \(x\in[\epsilon_0,\kappa]\),

$$
q_x\ge q_\kappa=38.935475\ldots .
\tag{26}
$$

For every fixed \(c<q_\kappa\), integer Gaussian summation and (25) imply

$$
\begin{aligned}
\sum_J e^{c\delta_J}\rho^{(1)}_{a,J}(ax)
&\le C_c\sqrt a\,\rho^{(1)}_{a,0}(ax),\\
\sum_{\delta_J>D}e^{c\delta_J}\rho^{(1)}_{a,J}(ax)
&\le C_c e^{-\frac12(q_\kappa-c)D}
\sqrt a\,\rho^{(1)}_{a,0}(ax).
\end{aligned}
\tag{27}
$$

The harmless factor \(1/2\) in the second line absorbs the Gaussian counting factor uniformly for \(D\ge0\). Every fixed band \(0<D_1\le\delta_J\le D_2\) conversely has at least \(c_{D_1,D_2}\sqrt a\,\rho^{(1)}_{a,0}(ax)\) mass for all large \(a\), by the central Gaussian expansion.

Combining (21) and (27), any origin coefficient bounded by a fixed polynomial in \(\delta\) times \(e^{c_0\delta}\), with \(c_0<q_\kappa-9.19\), has a uniformly controlled full spin tail. In particular a companion-branch bound with exponent \(6.43\) has the strict gap

$$
q_\kappa-9.19-6.43>23.31.
\tag{28}
$$

The same conclusion holds for integrated source terms after multiplication by a weight with bounded physical logarithmic derivative. The signed MWK remainder is handled by the accepted physical-interval integral envelope; no pointwise ratio to the leading density at a spin edge is required. Its entropy is at most half the leading entropy, and even that Gaussian loss has \(q_\kappa/2>19.46>9.19+6.43\).

The actual scalar row has the prescribed square determinant factor and is not replaced by the nonscalar zero-shift continuation in this argument. The large scalar atom, the low block, and the threshold term retain their separate exact source identities. Equations (3), (21), and (27) establish the uniformity needed for a finite-shift origin-cluster calculation. They do not, by themselves, separate that cluster from the other complex determinant-pole contributions in the complete genuine radial response.
