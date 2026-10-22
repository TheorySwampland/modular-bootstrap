# Exact integer-spin window transform and complete alias remainder

The actual tilted window has two components. Their exact cancellation is equivalent to vanishing of one transform applied to the response and to a power-weighted response. This gives an exact formulation of the integer-spin problem and identifies the complete remainder after smoothing and sampling a continuous repair.

The [continuous repair](continuous-window-repair.md) cancels both components and has a strict reserve margin. Its integer sampling is not yet controlled at the required accuracy. A favorable estimate for the donor aliases omits aliases of the added positive source. Keeping that source term prevents the available absolute estimate from proving a bound below the target.

The [entry](../ENTRY.md) was reread in full. The calculation extends [angular window moment](angular-window-moment.md), using the same [Poisson Bessel integral](https://dlmf.nist.gov/10.9.E4). The sampled positive-donor obstruction is recorded separately in [integer spin alias](integer-spin-alias.md). No inverse-energy bound is inferred from small window pairings alone.

## Two exact channels

Fix \(C>0\), \(n=32\), and put

$$
\lambda=4\pi,\qquad q=n+\tfrac32,\qquad
p=C^2-CE+\frac{J^2}{4},\qquad R=\sqrt p,\qquad z=\frac J2.
\tag{1}
$$

Inside the shaped band, the physical interior is \(R+|z|<C\). Let \(y\) be a finite real signed ordinary measure supported on a compact subset of this region, and symmetrize under \(J\mapsto-J\). Define

$$
\mathcal T y(\xi)
=\int e^{i\xi J/2}
G_q\!\left(\frac{p(\lambda^2-\xi^2)}4\right)dy,
\qquad G_q(w)={}_0F_1(;q;w).
\tag{2}
$$

Exact vanishing of every actual parity-even tilted-window pairing is equivalent to

$$
\boxed{\mathcal T y\equiv0,\qquad
\mathcal T(p^{q-1}y)\equiv0.}
\tag{3}
$$

Indeed, with \(u=\tanh\theta\), \(B=C\sqrt{1-u^2}\), and \(v=p-(Cu+z)^2\), the entire Hankel term is, up to the known factor \(B^{n+1}\),
\[
F_{n+1}(v)=v^{-(n+1)/2}I_{n+1}(\lambda\sqrt v).
\]
Its Fourier transform in \(Cu\) is a nonzero factor supported on \(|\xi|<\lambda\), multiplied by the first transform in (3). Compact physical-interior support makes the other, compact window term vanish on an open interval near \(u=1\). Exact window cancellation therefore first forces the entire channel to vanish there, then everywhere by analyticity, as in the angular-moment note.

For the compact component, set
\[
K_{n,R}(Z)=\mathbf1_{|Z|\le R}
(R^2-Z^2)^{n/2}I_n\!\left(\lambda\sqrt{R^2-Z^2}\right).
\]
Expanding \(I_n\) and integrating each polynomial term gives

$$
\int_{-R}^{R}e^{i\xi Z}K_{n,R}(Z)\,dZ
=\frac{\sqrt\pi(\lambda/2)^n}{\Gamma(q)}
R^{2n+1}G_q\!\left(\frac{R^2(\lambda^2-\xi^2)}4\right).
\tag{4}
$$

This holds for every real \(\xi\); the compact-channel transform has no frequency cutoff. Its additional weight is \(R^{2n+1}=p^{q-1}\). Moreover, \(R+|z|<C\) places the support of the compact term inside \(-1<u<1\). Vanishing on the physical tilt interval therefore implies vanishing of its whole Fourier transform. Conversely, the two conditions in (3) kill both components separately, hence the actual normalized window.

## An exact integer-row operator

Define

$$
L_q=p\,\partial_p^2+q\,\partial_p,\qquad
B_J=\cos\!\left[\frac J2\sqrt{\lambda^2-4L_q}\right].
\tag{5}
$$

Because \(L_qG_q(pA)=A\,G_q(pA)\), the propagator satisfies

$$
B_JG_q\!\left(\frac{p(\lambda^2-\xi^2)}4\right)
=\cos\!\left(\frac{J\xi}{2}\right)
G_q\!\left(\frac{p(\lambda^2-\xi^2)}4\right).
\tag{6}
$$

Thus a parity-paired integer row can be moved to the scalar row by the ordinary-measure adjoint \(B_J^*\), without a lattice approximation. For smooth compact data \(f\), a scalar measure \(B_J^*f\) and the measures \(-f/2\) on rows \(J,-J\) cancel the first channel exactly. Use supports for which the finite propagation described next remains inside the physical region.

This signed transfer has no exponential norm loss. The radial Friedrichs realization of \(L_q\) is symmetric and nonpositive in \(L^2(p^{q-1}dp)\), so \(\|B_J\|\le1\). In \(R=\sqrt p\),
\[
4L_q=\partial_R^2+\frac{2q-1}{R}\partial_R.
\]
Thus \(B_J\) is a positive-mass radial cosine propagator with finite propagation distance \(|J|/2\). Its ordinary-density adjoint is
\[
B_J^*f=p^{q-1}B_J(p^{1-q}f).
\]
On fixed macroscopic radial intervals away from zero, the weight conversion and each fixed Sobolev estimate cost polynomial factors in \(a\). These statements do not assert positivity.

Let \(M\) multiply by \(p^{q-1}\), and let \(\mathcal T_0\) denote the scalar transform. The second-channel residual of the same row transfer is exactly

$$
\mathcal T_0([M,B_J^*]f).
\tag{7}
$$

No available estimate makes (7) exponentially small while prescribing the actual scalar deficit and keeping every negative density below the reserve. Equation (6) resolves lattice aliasing for one channel; it does not solve (3).

## Complete sampled remainder

Write a smoothed continuous-spin response in \((R,z)\) as

$$
y=\phi*_z\bigl(f(R)\delta_0(z)-\nu_0(R,z)\bigr).
\tag{8}
$$

Here \(f\ge0\) envelopes the actual deficit, \(\nu_0\) is the signed continuous donor, and \(\phi\ge0\) is an angular bump. Convolution commutes with the causal operator and preserves both continuous identities. The positive source is allowed to spread: at fixed source depth, \(E=E_0+J^2/(4C)\ge E_0\). Thus the ordinary gap can be preserved while adding positive density inside the previously cleared shaped band. The protected scalar atom is separate from this continuous envelope.

The physical lattice has spacing \(h=1/2\) in \(z\), and ordinary row measures are sampled with the factor \(h\). Normalize \(\phi\) and the initial envelope so that the sampled \(J=0\) density still dominates the actual deficit. A polynomial normalization cost changes no rate. With \(\widehat g(k)=\int e^{-ikz}g(z)\,dz\),

$$
\widehat y(R,k)=\widehat\phi(k)
\bigl[f(R)-\widehat\nu_0(R,k)\bigr].
\tag{9}
$$

The reciprocal-lattice period is \(2\pi/h=\lambda\). Poisson summation expresses a sampled pairing against either kernel \(K_R(z+t)\) as

$$
\frac1{2\pi}\sum_{m\in\mathbb Z}
\int e^{i\xi t}\int
\widehat y(R,\xi+m\lambda)\widehat K_R(\xi)\,dR\,d\xi.
\tag{10}
$$

Parity removes an immaterial Fourier-sign reversal. The \(m=0\) term vanishes by the continuous construction. For the entire component, \(\widehat K_R\) is supported on \(|\xi|\le\lambda\). For the compact component, (4) applies at every \(\xi\). Every nonzero term contains both source and donor from (9).

For scaled source depth \(R_s\), donor depth \(R_d\), and \(L=R_s-R_d>0\), put
\[
\alpha(t)=\sqrt{(\lambda^2-t^2)_+}.
\]
The donor's causal Fourier bound has rate at most \(L\alpha(k)\). To see the exponent, Fourier transform the two conjugated causal factors in \(z\). Their radial equations have potential \(\lambda^2-k^2+O(a^{-2})\) on the fixed macroscopic slab. The retarded kernels are bounded by polynomial factors times \(\exp[aL\alpha(k)+o(a)]\); convolution of the two radial factors adds their propagation distances, rather than doubling the exponent. The transition near \(|k|=\lambda\) changes only the subexponential factor, and the high-frequency oscillatory estimate supplies polynomial tails after the fixed smooth derivatives are included. A compact Bessel smoothing bump of scaled halfwidth \(A\) and parameter \(\gamma\), with no exponential central-normalization loss, has Fourier upper rate

$$
-P(k),\qquad
P(k)=A\left[\gamma-\sqrt{(\gamma^2-k^2)_+}\right].
\tag{11}
$$

Fixed-order factors and derivatives are polynomial or subexponential. The two absolute rates in the \(m\ne0\) term are

$$
\begin{array}{ll}
\text{positive source:}&R_s\alpha(\xi)-P(\xi+m\lambda),\\
\text{donor:}&L\alpha(\xi+m\lambda)+R_d\alpha(\xi)-P(\xi+m\lambda).
\end{array}
\tag{12}
$$

Add the source mass rate \(s\) to both. Equation (12) retains the complete sampled response; controlling only its second line is insufficient.

## A donor estimate that does not close the full bound

Consider

$$
\beta=.36,\quad\kappa=.15,\quad
R_s=\sqrt{\beta(\beta-\kappa)},\quad
R_d=.7R_s,\quad A=.08,\quad\gamma=5.25.
\tag{13}
$$

The spread source is physical since \(R_s+A<\beta\). The first donor-alias maximum is

$$
\max_{0\le x\le\lambda}\left\{
.3R_s\sqrt{\lambda^2-x^2}
+.7R_s\sqrt{\lambda^2-(\lambda-x)^2}
-A\left[\gamma-\sqrt{(\gamma^2-x^2)_+}\right]
\right\}.
\tag{14}
$$

Adding canonical source rate \(S_\kappa=4\pi\sqrt\kappa\) to (14) gives a rigorous upper bound

$$
7.506271<4\pi\sqrt\beta=7.53982236861\ldots.
\tag{15}
$$

For \(x\ge\gamma\), tangent-bound the concave function \(F(t)=.3\sqrt{1-t^2}+.7\sqrt{2t-t^2}\), \(t=x/\lambda\), at \(t=13/20\). Its derivative there is positive, giving the global bound
\[
F(t)\le\frac{21}{10\sqrt{231}}+\frac{14}{\sqrt{351}}.
\]
After subtracting \(A\gamma=.42\), this proves (15). On \(0\le x\le\gamma\), the expression in braces in (14) is concave. Its derivative is positive at \(4\) and negative at \(4.5\); the tangent at \(4.5\), restricted to \([4,4.5]\), gives the smaller total bound \(7.488\).

However, the source line of (12), at \(\xi=0,m=1\), has value

$$
S_\kappa+\lambda R_s-A\gamma
=7.9021150842385\ldots,
\tag{16}
$$

above the target. The worst known initializer-envelope rate \(s=4\pi\sqrt{\kappa(1+\kappa)}\) makes this estimate larger still. Consequently (15) is not a full-window estimate below the target.

Equation (16) is not a lower bound on the actual signed source-alias integral. Oscillatory cancellation could improve it, but has not been established uniformly for the necessary tilt family. An excessive absolute majorant does not prove impossibility of the complete smoothing scheme. Likewise, the positive-donor lower bounds in the alias note do not by themselves exclude cancellation against sampled source aliases.

## Remaining realization

The continuous repair settles the two-component coefficient problem before sampling. Equation (6) handles integer spin for one channel. A successful construction must combine these advantages while prescribing the positive scalar envelope, controlling both terms in (12), and preserving the pointwise reserve.

Even exponentially small window remainders would still require a bound on the actual inverse energy. An integer-spin band response would then be realized by the ordinary inverse with its complete remote threshold anchor retained. Until those steps are proved, these constructions do not supply an exact modular spectrum or alter the established gap bound.
