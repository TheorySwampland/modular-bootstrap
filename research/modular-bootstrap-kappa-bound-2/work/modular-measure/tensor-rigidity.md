# A Fourier eigenmeasure tensor is forced to eta

Status: derived by the eigenmeasure-gap subagent on 2026-09-29 and independently checked by `/root/direct_primal_route/eigenmeasure_gap/tensor_audit`. The parent direct-primal-route subagent checked the character and cusp argument below. This result permits nonperiodic measures and arbitrary signed masses, but assumes a single separable tensor.

## Statement

Let \(\mu\) be an even signed or complex measure on \(\mathbb R\), with

\[
\int e^{-\pi t p^2}\,d|\mu|(p)<\infty
\qquad(t>0),
\]

and assume its nonzero Gaussian transform

\[
f(z)=\int e^{\pi izp^2}\,d\mu(p)
\]

satisfies

\[
f(-1/z)=\epsilon\sqrt{-iz}\,f(z),
\qquad \epsilon\in\{1,-1\}.
\tag{1}
\]

A tempered even Fourier eigenmeasure gives (1), with the standard Gaussian Fourier formula. More generally, it is enough to assume (1) directly whenever a non-tempered transform has been defined in some larger test-function space.

Use the distinct normalizations

\[
\Theta(z)=|f(z)|^2,
\qquad
\mathcal F(z)=\sqrt y\,\Theta(z),
\qquad
Z(z)=\frac{\Theta(z)}{|\eta(z)|^2}.
\]

Here Θ is the primary Fourier–Laplace transform, while \(\mathcal F\) is the modular-invariant reduced function once T invariance is imposed. If \(\Theta(z+1)=\Theta(z)\), then

\[
\boxed{f(z)=C\eta(z),\qquad C\ne0.}
\tag{2}
\]

Thus its full modular tensor has shifted gap exactly \(1/12\), and cannot inherit an arbitrarily large central hole from its Fourier eigenmeasure. The conclusion concerns \(\mu\otimes\overline\mu\); arbitrary nonseparable correlations are addressed separately by the [finite Weil obstruction](finite-weil-obstruction.md) when a finite lattice level exists.

## Character and cusp argument

Absolute Gaussian convergence makes f holomorphic on the upper half-plane and bounded as \(y\to\infty\). Dominated convergence also gives \(f(iy)\to\mu(\{0\})\).

The equation \(|f(z+1)|=|f(z)|\) makes \(f(z+1)/f(z)\) holomorphic across every zero: the identity of the two moduli gives equal zero orders. This quotient has modulus one, so the open mapping theorem implies

\[
f(z+1)=\zeta f(z),\qquad |\zeta|=1.
\]

Eta is nonzero on the upper half-plane and obeys

\[
\eta(-1/z)=\sqrt{-iz}\eta(z),
\qquad
\eta(z+1)=e^{\pi i/12}\eta(z),
\]

as recorded in [DLMF §23.18](https://dlmf.nist.gov/23.18). Hence \(g=f/\eta\) transforms with weight zero by a character of \(\mathrm{PSL}_2(\mathbb Z)\):

\[
g(Sz)=\epsilon g(z),\qquad
g(Tz)=\xi g(z),\qquad \xi=\zeta e^{-\pi i/12}.
\]

The relations \(S^2=(ST)^3=1\) imply that the character has order dividing six. Explicitly, \(\epsilon^2=1\) and \((\epsilon\xi)^3=1\) give \(\xi^6=1\). Therefore \(g^6\) is a holomorphic modular function of weight zero.

At the cusp, boundedness of f and \(\eta=q^{1/24}(1+O(q))\) imply

\[
g^6=O(|q|^{-1/4}).
\tag{3}
\]

A 1-periodic holomorphic function has integer Laurent powers in q. The bound (3) excludes every negative integer power, so \(g^6\) is holomorphic at the cusp as well. It extends to the compact modular curve and is constant. Since f is nonzero, that constant is nonzero; connectedness then makes g itself constant. This proves (2) and also forces \(\epsilon=1\), \(\zeta=e^{\pi i/12}\).

## Exact spectral interpretation

Euler's pentagonal expansion gives

\[
\eta(z)=\sum_{n\in\mathbb Z}(-1)^n
q^{(6n-1)^2/24}
=\frac12\sum_{m\in\mathbb Z}\chi_{12}(m)q^{m^2/24},
\tag{4}
\]

where \(\chi_{12}(m)\) is zero when \(\gcd(m,12)>1\), is +1 for \(m\equiv1,11\pmod{12}\), and is −1 for \(m\equiv5,7\pmod{12}\). Evenness and uniqueness of the Laplace transform of \(p^2\), after any fixed positive Gaussian tilt, identify the measure itself:

\[
\mu=\frac C2\sum_{m\in\mathbb Z}\chi_{12}(m)
\delta_{m/\sqrt{12}}.
\tag{5}
\]

The least squared momentum is \(p^2=1/12\). The tensor has \(E=(p_L^2+p_R^2)/2\), so its first shifted energy is E=1/12. After folding signs of the momenta, \(|\eta|^2\) has signed integer coefficients: its terms have

\[
(x,y)=(1/24+n,1/24+m),
\quad n,m\in\mathbb Z_{\ge0},
\quad J=n-m\in\mathbb Z.
\]

These coefficients are not all nonnegative. The primary transform is \(\Theta=|C|^2|\eta|^2\), the invariant reduced function is \(\mathcal F=|C|^2\sqrt y|\eta|^2\), and the partition function is the constant \(Z=\Theta/|\eta|^2=|C|^2\). This is an exact low-gap signed homogeneous example, with no target Virasoro vacuum.

## Scope

Odd parts of a measure are invisible to this Gaussian transform; requiring evenness in the statement makes (5) meaningful. Fourier eigenmeasures with eigenvalues \(\pm i\) are odd and give the zero Gaussian transform, so they do not yield a nonzero tensor of the displayed type. The result permits infinite, nonperiodic supports before the assumptions force (5), but does not address an infinite sum of different tensors with cancellations between their T defects. It imposes no restriction on all-real-a target existence outside this separable mechanism.
