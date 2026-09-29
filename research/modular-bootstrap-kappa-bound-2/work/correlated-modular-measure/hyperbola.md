# Hyperbola interpolation and atomic sample ambiguity

Date: 2026-09-29. Status: derived, source-checked, and [independently reviewed](hyperbola-review.md). This note tests hyperbola Heisenberg uniqueness and hyperbolic Fourier interpolation as a possible construction of correlated modular spectra. It records a concrete obstruction to using their lattice samples to determine atomic spectra, and identifies the hypotheses missing for a vacuum completion. It does not rule out other two-dimensional interpolation schemes or improve κ.

The main additional result is explicit: on every fixed nonzero integer-spin hyperbola, two different positive spectra, each consisting of one primary of multiplicity one, can have identical Fourier values on an entire square lattice. Both primaries can lie above any prescribed energy. The ambiguity survives the physical momentum sign symmetrization and occurs even at the lattice density where the classical theorem determines every finite absolutely continuous shell measure.

## Hyperbola normalization

Use the spectrum dictionary \(p_L^2=2h-a\), \(p_R^2=2\bar h-a\), and set

\[
u=\frac{p_L+p_R}{\sqrt2},\qquad
v=\frac{p_L-p_R}{\sqrt2}.
\]

This is an orthogonal change of variables, and

\[
Q=\frac{p_L^2-p_R^2}{2}=uv=J,
\qquad
\widehat E=\frac{p_L^2+p_R^2}{2}=\frac{u^2+v^2}{2}.
\tag{1}
\]

Thus the allowed real momentum set is \(\bigcup_{j\in\mathbb Z}\Gamma_j\), where \(\Gamma_j=\{uv=j\}\). For j≠0 parametrize a branch by \(P_r=(r,j/r)\), r>0. The energy is

\[
E_j(r)=\frac12\left(r^2+\frac{j^2}{r^2}\right)\ge |j|.
\tag{2}
\]

Use the Fourier convention

\[
\widehat\mu(\xi,\eta)=\int e^{-2\pi i(\xi u+\eta v)}\,d\mu(u,v).
\tag{3}
\]

For a finite measure supported on \(\Gamma_j\), its Fourier transform satisfies

\[
(\partial_\xi\partial_\eta+4\pi^2j)\widehat\mu=0
\tag{4}
\]

in distributions. Formula (4) expresses support on one fixed spin shell. It imposes no Fourier-side support condition on the union of spin shells.

Independent sign changes of \(p_L,p_R\), which leave a physical primary unchanged, generate the group

\[
G=\{1,S,-1,-S\},\qquad S(u,v)=(v,u).
\tag{5}
\]

For r>0 define the orbit measure

\[
\eta_r=\sum_{g\in G}\delta_{gP_r},\qquad
\mu_r=\frac14\eta_r.
\tag{6}
\]

Repeated orbit points are counted with their multiplicity. Thus \(\eta_r\) is a positive integer-weight measure of total mass four, while \(\mu_r\) is the standard sign-symmetric momentum representation of a single primary of multiplicity one. For a character Gaussian,

\[
\int e^{\pi i(zp_L^2+wp_R^2)}\,d\mu_r
=e^{\pi i[z(E_j(r)+j)+w(E_j(r)-j)]}.
\tag{7}
\]

In particular, \(\mu_r\) describes nonnegative chiral excitation coordinates \(x=(E_j(r)+j)/2\) and \(y=(E_j(r)-j)/2\), not an odd momentum component invisible to characters.

## Exact source theorem

[Hedenmalm–Montes-Rodríguez, *Heisenberg uniqueness pairs and the Klein-Gordon equation*](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p06-p.pdf), Theorem 1.2 and Corollary 1.3, determine a finite arc-length-absolutely-continuous measure on \(\Gamma_j\) from its Fourier values on a lattice cross precisely when the sampling spacings satisfy the critical product condition. Their transform uses \(e^{\pi i\langle x,\xi\rangle}\). In convention (3), the condition for

\[
\Lambda_{\alpha,\beta}
=(\alpha\mathbb Z\times\{0\})\cup(\{0\}\times\beta\mathbb Z)
\]

is

\[
4\alpha\beta|j|\le1.
\tag{8}
\]

Remark 1.6 of that paper explicitly gives singular two-atom ambiguities and explains why absolute continuity is essential. The result below adapts this mechanism to positive physical spectra and arbitrary high energy, retaining all independent momentum sign reflections.

The j=0 shell is the union of coordinate axes and is excluded from the hyperbola theorem. It corresponds to the degenerate equation \(\partial_\xi\partial_\eta\widehat\mu=0\).

## Positive atomic ambiguity

Fix \(j\in\mathbb Z\setminus\{0\}\), a square-lattice spacing c>0, and positive integers M≠N. Write \(\sigma=\operatorname{sgn}j\), and set

\[
d=\frac M c,\qquad k=\frac{|j|M}{N},\qquad
s=\frac{\sqrt{d^2+4k}-d}{2}>0,\qquad t=s+d.
\tag{9}
\]

Then \(st=k\), and

\[
P_t-P_s
=\left(t-s,j\left(\frac1t-\frac1s\right)\right)
=\left(\frac M c,-\frac{\sigma N}c\right)
\in c^{-1}\mathbb Z^2.
\tag{10}
\]

Every g in G preserves \(c^{-1}\mathbb Z^2\). Therefore, for every \((m,n)\in\mathbb Z^2\), the paired orbit points have the same Fourier phase:

\[
e^{-2\pi i\langle(cm,cn),gP_t\rangle}
=e^{-2\pi i\langle(cm,cn),gP_s\rangle}.
\]

Summing gives

\[
\boxed{\widehat\eta_t(cm,cn)=\widehat\eta_s(cm,cn),
\qquad \widehat\mu_t(cm,cn)=\widehat\mu_s(cm,cn).}
\tag{11}
\]

This is equality on the full square lattice, and hence also on its lattice cross.

The physical spectra are different. Two positive parameters r,r′ give the same sign orbit precisely when \(r'=r\) or \(rr'=|j|\). Here t>s and \(st=|j|M/N\ne|j|\). Equivalently,

\[
E_j(t)-E_j(s)
=\frac{t^2-s^2}{2}\left(1-\frac{j^2}{t^2s^2}\right)\ne0.
\tag{12}
\]

Both energies can be arbitrarily high. Since \(t>M/c\) and, by (10), \(|j|/s=|j|/t+N/c>N/c\),

\[
E_j(t)>\frac{M^2}{2c^2},\qquad
E_j(s)>\frac{N^2}{2c^2}.
\tag{13}
\]

Take N=M+1 and let M grow. The two distinct unit-primary spectra remain positive, pure, locally finite, and absolutely Gaussian-convergent, with support beyond any prescribed energy. These individual spectra are not claimed to be modular invariant.

In particular, take

\[
c=\frac1{2\sqrt{|j|}}.
\tag{14}
\]

The cross then saturates (8), so the continuous-density uniqueness theorem applies at exactly the sampling density where (11) fails to distinguish these atomic physical spectra. Taking smaller c shows that denser square-lattice samples do not repair atomic uniqueness.

For j=0 the ambiguity is simpler. Positive r and r′ with \(r'-r\in c^{-1}\mathbb Z\) give the same lattice samples for the corresponding sign-symmetric axis orbit measures, while \(E_0(r)=r^2/2\) can differ. Thus the degenerate scalar shell supplies no automatic remedy.

## Interpolation kernel and its hypothesis

[Bakan–Hedenmalm–Montes-Rodríguez–Radchenko–Viazovska, *Hyperbolic Fourier series*](https://arxiv.org/pdf/2110.00148), equation (1.10) and Theorem 8.7, give explicit reconstruction for

\[
U_\varphi(X,Y)=\int_{\mathbb R}\varphi(r)e^{i(Xr+Y/r)}\,dr,
\qquad\varphi\in L^1(\mathbb R),
\tag{15}
\]

provided

\[
\sum_{n\in\mathbb Z\setminus\{0\}}n^2
\bigl(|U_\varphi(\pi n,0)|+|U_\varphi(0,\pi n)|\bigr)<\infty.
\tag{16}
\]

Their kernels are \(R_n(X,Y)=\int e^{i(Xr+Y/r)}H_{-n}(r)\,dr\), where the explicitly constructed biorthogonal functions \(H_n\) lie in \(L^1\cap C^\infty\). In their notation the absolutely and uniformly convergent formula is

\[
\begin{aligned}
U_\varphi(X,Y)={}&U_\varphi(0,0)R_0(X,Y)\\
&+\sum_{n\ge1}\bigl[
U_\varphi(\pi n,0)R_n(X,Y)
+U_\varphi(0,-\pi n)R_n(-Y,-X)\\
&\hspace{33mm}
+U_\varphi(-\pi n,0)R_n(-X,-Y)
+U_\varphi(0,\pi n)R_n(Y,X)\bigr].
\end{aligned}
\tag{17}
\]

For the shell \(\Gamma_j\), j≠0, put \(u=\sqrt{|j|}r\), \(v=\sigma\sqrt{|j|}/r\). Its Fourier transform in (3) is obtained by substituting

\[
X=-2\pi\sqrt{|j|}\xi,\qquad
Y=-2\pi\sigma\sqrt{|j|}\eta
\]

in (15). Thus (17) is a concrete correlated kernel for an absolutely continuous shell density, with its characteristic samples on the critical square cross (14).

However, formula (17) cannot extend as a reconstruction from the same samples to every finite atomic shell measure. The two different measures in (11) have exactly the same data. Any reconstruction depending only on those data would return the same function for both, whereas their Fourier transforms differ off the lattice by Fourier uniqueness for finite measures. This is an information obstruction independent of convergence estimates or positivity of coefficients.

## Isolated vacuum source

There is a further, distinct issue with applying (17) to the required vacuum. For a>2 define the formal even imaginary-momentum functional in one chirality by

\[
\nu_a=\frac12(\delta_{i\sqrt a}+\delta_{-i\sqrt a})
-\frac12(\delta_{i\sqrt{a-2}}+\delta_{-i\sqrt{a-2}}).
\tag{18}
\]

Here each delta denotes evaluation on entire test functions, not a Borel measure on real momentum space. Its evaluation on \(e^{\pi izp^2}\) is exactly \(e^{-\pi iaz}(1-e^{2\pi iz})\). The two-variable vacuum source is \(\nu_a\otimes\nu_a\), and its elementary Fourier kernel in the original dual momenta is

\[
W_a(q_L,q_R)=v_a(q_L)v_a(q_R),
\quad
v_a(q)=\cosh(2\pi\sqrt a\,q)
-\cosh(2\pi\sqrt{a-2}\,q).
\tag{19}
\]

On the lightcone dual axis \((\xi,\eta)=(cn,0)\), one has \(q_L=q_R=cn/\sqrt2\), so

\[
W_a(cn,0)
=\left[\cosh(\sqrt2\pi\sqrt a\,cn)
-\cosh(\sqrt2\pi\sqrt{a-2}\,cn)\right]^2
\sim\frac14e^{2\sqrt2\pi\sqrt a\,c|n|}.
\tag{20}
\]

This is not the bounded Fourier transform of an \(L^1\) density and does not satisfy (16). Entire continuation of individual interpolation kernels does not establish convergence of a series with these source data. A new function-space and convergence theorem would be required, even before arranging atomic output.

The vacuum's four chiral numerator terms lie on complexified shells with integer labels J=0,±1: their squared momenta are \(-a+2\epsilon_L\) and \(-a+2\epsilon_R\), so \(Q=\epsilon_L-\epsilon_R\). Its scalar terms lie on the complexified axes. They do not form a finite absolutely continuous real-shell density of the class assumed in (15).

## Consequence

The checked primary theorem supplies a useful reconstruction kernel for continuous single-shell Klein–Gordon data with the decay condition (16). It does not provide an atomic modular completion, unit-mass preservation by moving nodes, or an infinite coupling between shells whose full Fourier transform again has integer-spin support. Vanishing or prescribed values on a lattice cross are different data from the Fourier-side support and Gaussian crossing required for the modular problem.

The explicit ambiguity (9)–(13) shows that lattice samples can lose physical spectral information even among positive integer spectra at fixed spin and arbitrarily high energy. It does not obstruct non-lattice sampling, additional data away from that lattice, a different two-dimensional interpolation theorem, or a construction that independently controls the full Fourier transform. No general impossibility of correlated modular measures is asserted.
