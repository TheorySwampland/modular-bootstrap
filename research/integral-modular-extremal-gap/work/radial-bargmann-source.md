# Radial source suppression from genuine jets

A finite signed source that annihilates the first odd Laguerre modes has a quantitative bound in a weighted radial physical trace dual. The decay is root exponential in the solved order, with an explicit dependence on the exponential trace weight. Approximate annihilation gives a weighted finite sum of the actual low-mode residuals, rather than an unnormalized derivative-error assumption.

The statement is radial. It does not identify an ambient Fourier representative for the full integer-spin trace quotient, and does not claim the corresponding mixed-angular estimate. The generic Cardy-sized total variation of a cutoff source is too large for the bound below to prove a small correction source by itself.

The [entry](../ENTRY.md) was read in full. The physical radial space and Fourier-odd lift are the finite odd-Laguerre span used in [actual radial sampling](actual-radial-sampling.md). The Bargmann estimate is derived below from its Gaussian kernel. No old sampling theorem or numerical certificate is replayed.

## Radial physical norm and source

Put
\[
\varphi_n(E)=e^{-2\pi E}L_n(4\pi E),\qquad
f(E)=\sum_{n\ {\rm odd}}c_n\varphi_n(E),
\tag{RBS-1}
\]
with a finite sum. For \(a>0\), \(\theta>0\), and \(s\ge0\), define
\[
\|f\|_{\mathcal H_{\theta,a}}^2
=\int_0^\infty(1+E)^s
e^{4\pi\theta\sqrt{aE}}|f'(E)|^2\,dE.
\tag{RBS-2}
\]
This is the scalar-row contribution to the anisotropic weighted physical trace norm; the complete sum over spin rows is at least (RBS-2) on radial tests.

Let \(b\) be a finite signed measure on nonnegative energies, with
\[
V_b=|b|([0,\infty))<\infty,\qquad
\epsilon_n=b(\varphi_n).
\tag{RBS-3}
\]
A signed measure on the physical integer-spin cone induces such a radial source by pushforward to energy. One may use its actual pushforward variation, or the larger variation before spin rows are combined. No statement about its action on nonradial tests is inferred.

Fix \(0<\chi<1\), and set
\[
\kappa=\chi\sqrt\pi\,\theta\sqrt a.
\tag{RBS-4}
\]
For an integer \(N\ge\max(1,2\kappa^{-2})\), define
\[
T_N(\kappa)=
\left[
\sqrt{N+1}
+\frac{N+1}{\kappa}
+\frac{\sqrt{N+1}}{\kappa^2}
+\frac1{\kappa^3}
\right]e^{-\kappa\sqrt{2N}}.
\tag{RBS-5}
\]

There is a constant \(C_\chi\), independent of \(a,N,b\), such that
\[
\boxed{
\begin{aligned}
\|b\|_{\mathcal H_{\theta,a}^*}
\le{}&
\frac{C_\chi\sqrt{1+\kappa}}{\theta^2a}
e^{\kappa^2/2}\\
&\times\left[
\sum_{\substack{n\le N\\n\ {\rm odd}}}
\sqrt{n+1}\,e^{-\kappa\sqrt{2n}}|\epsilon_n|
+V_b T_N(\kappa)
\right].
\end{aligned}}
\tag{RBS-6}
\]
The dual norm is the supremum over the finite physical radial span. The estimate consequently extends its source continuously to the completion of that space.

In particular, if the genuine odd source modes vanish through \(N\), only the last term remains. For fixed \(\chi,\theta>0\), its exponential factor is
\[
\exp\left[
\frac{\chi^2\pi\theta^2}{2}a
-\chi\theta\sqrt{2\pi aN}
\right].
\tag{RBS-7}
\]
The prefactor and \(T_N\)'s bracket must still be retained when parameters vary.

## Exponentially weighted Fourier-odd lift

Use standard oscillator coordinates \(X\in\mathbb R^2\):
\[
E=\frac{|X|^2}{4\pi},\qquad
F(X)=f(|X|^2/(4\pi)).
\tag{RBS-8}
\]
The unitary Fourier convention is
\[
\widehat F(\Xi)=(2\pi)^{-1}
\int_{\mathbb R^2}e^{-iX\cdot\Xi}F(X)\,dX.
\]
Each radial mode in (RBS-1) is an eigenfunction with eigenvalue \((-1)^n\), so \(\widehat F=-F\).

Write \(H=\|f\|_{\mathcal H_{\theta,a}}\), \(b_0=4\pi\theta\sqrt a\), and \(c_0=4\sqrt\pi\,\kappa=\chi b_0\). Since \(f\) decays at infinity,
\[
|f(E)|^2
\le H^2\int_E^\infty
(1+v)^{-s}e^{-b_0\sqrt v}\,dv
\le2H^2e^{-b_0\sqrt E}
\left(\frac{\sqrt E}{b_0}+\frac1{b_0^2}\right).
\tag{RBS-9}
\]
Polar integration in (RBS-8) gives
\[
\begin{aligned}
M^2&:=\|e^{\kappa|X|}F\|_2^2\\
&=4\pi^2\int_0^\infty e^{c_0\sqrt E}|f(E)|^2\,dE\\
&\le4\pi^2H^2
\left[
\frac8{b_0(b_0-c_0)^3}
+\frac4{b_0^2(b_0-c_0)^2}
\right].
\end{aligned}
\tag{RBS-10}
\]
Thus
\[
M\le\frac{C_\chi}{\theta^2a}H.
\tag{RBS-11}
\]
Fourier oddness gives the identical exponential-weight bound for \(\widehat F\). This uses the actual radial lift; no extension of an arbitrary mixed trace is assumed.

## Bargmann coefficient estimate

For \(z\in\mathbb C^2\), use the Gaussian transform
\[
\mathcal BF(z)=\pi^{-1/2}
\int_{\mathbb R^2}
e^{-|X|^2/2+\sqrt2X\cdot z-z\cdot z/2}
F(X)\,dX.
\tag{RBS-12}
\]
Writing \(z=u+iv\), Cauchy--Schwarz with the weight \(e^{\kappa|X|}\) gives
\[
|\mathcal BF(z)|
\le C\sqrt{1+\kappa}\,M
\exp\left[
\frac{|z|^2}{2}-\sqrt2\kappa|u|+\frac{\kappa^2}{2}
\right].
\tag{RBS-13}
\]
Indeed, completing the square leaves
\[
e^{-2\sqrt2\kappa|u|}
\int_{\mathbb R^2}e^{-|W|^2+2\kappa|W|}\,dW
\le C(1+\kappa)e^{\kappa^2-2\sqrt2\kappa|u|}.
\]
The Fourier transform rotates the Bargmann argument by \(i\). Since \(\widehat F=-F\), the same estimate holds with \(|v|\) in place of \(|u|\). Taking the better of the two, and using \(\max(|u|,|v|)\ge|z|/\sqrt2\), yields
\[
\boxed{
|\mathcal BF(z)|\le
C\sqrt{1+\kappa}\,M
e^{|z|^2/2-\kappa|z|+\kappa^2/2}.}
\tag{RBS-14}
\]

The normalized radial oscillator mode
\[
\psi_n(X)=\pi^{-1/2}e^{-|X|^2/2}L_n(|X|^2)
\]
has Bargmann image
\[
\mathcal B\psi_n(z)
=\frac{(-1)^n(z_1^2+z_2^2)^n}{2^n n!}.
\tag{RBS-15}
\]
This follows by integrating the Laguerre generating function against the Gaussian kernel in (RBS-12), or by expanding the two one-dimensional Hermite generating functions. In particular,
\[
\mathcal BF(z_1,0)
=\sqrt\pi\sum_{n\ {\rm odd}}
\frac{(-1)^n c_n z_1^{2n}}{2^n n!}.
\tag{RBS-16}
\]

Apply the one-variable Cauchy bound on \(|z_1|=\sqrt{2n}\), followed by \(n!n^{-n}e^n\le C\sqrt{n+1}\). Equation (RBS-14) gives
\[
\boxed{
|c_n|\le
C\sqrt{1+\kappa}\,M\sqrt{n+1}
e^{\kappa^2/2-\kappa\sqrt{2n}},
\qquad n\ge1.}
\tag{RBS-17}
\]
This estimates every coefficient in a finite physical radial test uniformly in its largest degree.

## Passage to the actual signed source

The elementary Fejér bound \(|\varphi_n(E)|\le1\) on \(E\ge0\) implies
\[
|b(f)|
\le
\sum_{\substack{n\le N\\n\ {\rm odd}}}|c_n|\,|\epsilon_n|
+V_b\sum_{\substack{n>N\\n\ {\rm odd}}}|c_n|.
\tag{RBS-18}
\]
For \(N\ge2\kappa^{-2}\), comparison with the decreasing function \(\sqrt x\,e^{-\kappa\sqrt{2x}}\) and its integral gives
\[
\sum_{n>N}\sqrt{n+1}\,e^{-\kappa\sqrt{2n}}
\le C T_N(\kappa).
\tag{RBS-19}
\]
The integral is explicit after \(r=\sqrt x\):
\[
2\int_{\sqrt N}^\infty r^2e^{-\sqrt2\kappa r}\,dr
=
2e^{-\sqrt2\kappa\sqrt N}
\left[
\frac{N}{\sqrt2\kappa}
+\frac{\sqrt N}{\kappa^2}
+\frac1{\sqrt2\kappa^3}
\right].
\]
Equations (RBS-11), (RBS-17), and (RBS-18) prove (RBS-6).

A canonical-tail initialization is not silently assigned zero \(\epsilon_n\). If \(M_a\) is an exact canonical reference, \(\mu\) solves its vacuum crossing jets through \(N\), and a prefix cutoff is \(R\), then the compact signed source
\[
b_R=\mu|_{E\le R}-M_a|_{E\le R}
\]
has, for odd \(n\le N\),
\[
\epsilon_n
=-\mu|_{E>R}(\varphi_n)
+M_a|_{E>R}(\varphi_n).
\tag{RBS-20}
\]
These are the actual unmatched tails. When finite, their estimates must enter the first sum in (RBS-6). The moving-temperature theorem controls the first tail through a small linear fraction of the available jet order; a separate bound for the chosen canonical reference remains necessary. Compact modular accuracy alone does not set (RBS-20) to zero.

## Cardy variation limitation

The estimate is a source-alignment bound, but its generic variation cost can be too large. Suppose at a cutoff \(R=N/\pi\) that a signed source is known only to satisfy
\[
V_b\le\operatorname{poly}(a,N)
\exp[4\sqrt{\pi aN}+O(a)].
\tag{RBS-21}
\]
Even granting exact low-mode annihilation, substituting this envelope into (RBS-6) produces an upper bound with exponential factor
\[
\exp\left[
\left(4\sqrt\pi-\chi\theta\sqrt{2\pi}\right)\sqrt{aN}
+O(a)
\right].
\tag{RBS-22}
\]
For the usual \(0<\theta<1\), this bound grows. This is a failure of this generic sufficient estimate, not a lower bound for the actual source norm and not an impossibility theorem for completion.

The concrete remaining opening is cancellation beyond total variation in the compact source, or a stronger estimate adapted to its actual distribution. The finite moment data do provide (RBS-6); they do not by themselves establish the small all-level mixed source required for integer nonlinear correction.
