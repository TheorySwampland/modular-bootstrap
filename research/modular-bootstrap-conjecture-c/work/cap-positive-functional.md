# Primary positivity on the fundamental domain

Date: 12 September 2026. Scope: ordinary integral functionals on the standard modular fundamental domain whose action is nonnegative on every allowed primary in the complete physical tail. The result permits complex weights, signed cancellation between heights, unbounded height support, and dependence on the central charge. It uses integer spin without a parity assumption.

This note proves a support restriction on those weights. It does not prove Conjecture C, give a physical remainder norm upper bound, or exclude general crossing functionals, distributions, or quadratic spectral estimates. It strengthens the height-by-height cap test recorded in the [global reassessment](research-log.md#sixteenth-continuation-global-reassessment-and-strict-integer-feasibility).

## Result

Let

\[
\mathcal F=\{x+iy:|x|\leq1/2,\ y\geq\sqrt{1-x^2}\},
\qquad y_0=\sqrt3/2.
\tag{1}
\]

Boundary identifications do not affect the integrals. Fix \(a>0\) and a finite real threshold \(E_0\). Let \(w\) be a measurable complex function on \(\mathcal F\), with one absolute damped moment:

\[
\int_{\mathcal F}|w(x,y)|y^{-3/2}e^{-2\pi b y}\,dx\,dy<\infty
\quad\text{for some finite }b\in\mathbb R.
\tag{2}
\]

For \(E\geq b\), define the ordinary primary kernel

\[
K_J(E)=\int_{\mathcal F}
w(x,y)y^{-3/2}e^{-2\pi E y}e^{2\pi iJx}\,dx\,dy.
\tag{3}
\]

**Theorem.** Suppose that

\[
K_J(E)\in[0,\infty)
\quad\text{whenever }J\in\mathbb Z,\quad
E\geq\max(E_0,b),\quad |J|<E+a.
\tag{4}
\]

Then

\[
\boxed{w(x,y)=0\quad\text{for almost every }(x,y)\in\mathcal F
\text{ with }y<1.}
\tag{5}
\]

In particular, a weight supported entirely in the cap \(y<1\) must vanish. Adding weights at larger heights cannot rescue a nonzero cap component under the same hypothesis (4). No sign is assumed for \(w\), its real part, or its angular Fourier coefficient at any separate height.

The height is sharp within this class. If \(w(x,y)=\psi(y)\), with nonzero nonnegative smooth \(\psi\) compactly supported in \((1,1+\epsilon)\), then the entire angular circle is present and

\[
K_J(E)=\mathbf1_{\{J=0\}}
\int_1^{1+\epsilon}\psi(y)y^{-3/2}e^{-2\pi Ey}\,dy\geq0.
\tag{6}
\]

Thus the conclusion cannot be increased to any fixed height strictly above one.

If, in addition, \(w\) is real analytic on the connected interior of \(\mathcal F\), it must vanish everywhere there: continuity turns almost-everywhere vanishing on the open cap into pointwise vanishing, and the real analytic identity theorem extends it to that interior. Thus no nonzero real analytic weight satisfying (2) can obey (4). The ordinary nonnegative examples in (6) are smooth, but not real analytic across their support boundary.

## Physical normalization

For the reduced partition function

\[
F(\tau)=\sqrt y\,|\eta(\tau)|^2Z(\tau),
\qquad a=\frac{c-1}{12}>0,
\]

one nonvacuum primary of shifted energy \(E=\Delta-a\) and spin \(J\) contributes

\[
p_{E,J}(x,y)=\sqrt y\,e^{-2\pi Ey}e^{2\pi iJx}.
\tag{7}
\]

Its action under \(\int_{\mathcal F}wF\,d\mu_{\mathrm{hyp}}\), with \(d\mu_{\mathrm{hyp}}=dx\,dy/y^2\), is exactly (3). The strict physical condition \(h,\bar h>0\) is \(|J|<E+a\). A proposed total gap \(g\) corresponds to \(E_0=g-a\).

The theorem is pointwise in \(c\). It allows \(w=w_c\), any finite threshold depending on \(c\), and no uniformity in the size of the moment (2). Its proof uses only sufficiently large energies at each fixed \(c\), so increasing a finite gap threshold does not change the conclusion.

The complex formulation does not impose parity on the spectrum. For a real-valued functional written as the real part of an integral, first replace its weight by the corresponding Hermitian angular projection. Indeed, physical character sums obey \(F(-x+iy)=\overline{F(x+iy)}\). The projection

\[
w_{\mathrm H}(x,y)=\frac{w(x,y)+\overline{w(-x,y)}}2
\tag{8}
\]

has real primary kernels equal to the real parts of those of \(w\). The conclusion applies to \(w_{\mathrm H}\), which carries the whole real action. An unprojected component with zero real action need not vanish.

## Positive spin probe and geometry

For each integer \(n\geq1\),

\[
\cos^{2n}(\pi x)
=\sum_{j=-n}^n t_{n,j}e^{2\pi ijx},
\qquad
t_{n,j}=4^{-n}\binom{2n}{n-j}>0.
\tag{9}
\]

For every fixed integer \(k\), there is \(c_k>0\) such that

\[
t_{n,k}\geq c_k n^{-1/2}
\quad\text{for all sufficiently large }n.
\tag{10}
\]

Here no uniform estimate for \(k\) growing with \(n\) is needed. To verify (10) directly, the central coefficient is

\[
t_{n,0}=\frac1\pi\int_{-\pi/2}^{\pi/2}\cos^{2n}t\,dt.
\]

On \(|t|\leq n^{-1/2}\), \(\cos t\geq1-1/(2n)\), so the integral gives a constant times \(n^{-1/2}\) as a lower bound. For fixed \(|k|\), the ratio

\[
\frac{t_{n,k}}{t_{n,0}}
=\prod_{\ell=1}^{|k|}\frac{n-\ell+1}{n+\ell}
\longrightarrow1.
\]

The relevant geometric inequality is

\[
y-\frac1\pi\log\cos(\pi x)\geq1
\quad ((x,y)\in\mathcal F,\ |x|<1/2).
\tag{11}
\]

For \(0\leq t<\pi/2\), integration of \(\tan t\geq t\) gives \(-\log\cos t\geq t^2/2\). Consequently,

\[
\begin{aligned}
y-\pi^{-1}\log\cos(\pi x)
&\geq\sqrt{1-x^2}+\frac\pi2x^2\\
&\geq1+\left(\frac\pi2-1\right)x^2
\geq1.
\end{aligned}
\]

At \(|x|=1/2\), the cosine power vanishes and the resulting exponential inequality still holds. Thus

\[
e^{-2\pi n y}\cos^{2n}(\pi x)\leq e^{-2\pi n}
\quad\text{on }\mathcal F.
\tag{12}
\]

This is an estimate on the entire fundamental domain, rather than a Fourier sign condition at each height.

## A finite-moment support lemma

We will use an elementary fact about complex measures. Let \(\nu\) be a finite complex measure on \([0,B]\), let \(0<r<B\), and write

\[
m_n=\int_0^B s^n\,d\nu(s).
\]

If for some finite constants \(C,q\),

\[
|m_n|\leq Cn^q r^n
\quad\text{for all sufficiently large integers }n,
\tag{13}
\]

then \(\nu\) is supported on \([0,r]\). No positivity of \(\nu\) is required.

For completeness, the series

\[
G(\zeta)=\sum_{n\geq0}\frac{m_n}{\zeta^{n+1}}
\tag{14}
\]

is holomorphic on \(|\zeta|>r\). The finitely many initial moments not covered by (13) contribute only a polynomial in \(\zeta^{-1}\), so they do not change this domain. For \(|\zeta|>B\), absolute summation identifies it with the Cauchy transform \(\int(\zeta-s)^{-1}d\nu(s)\). Analytic continuation gives the same identity in both the upper and lower parts of \(|\zeta|>r\) away from the real support.

Let \(I\) be a compact interval contained in \((r,B)\). Since (14) is holomorphic across \(I\),

\[
G(t+i\eta)-G(t-i\eta)\longrightarrow0
\]

uniformly for \(t\in I\) as \(\eta\downarrow0\). On the other hand, the same difference equals

\[
-2i\eta\int_0^B\frac{d\nu(s)}{(t-s)^2+\eta^2}.
\tag{15}
\]

After division by \(-2\pi i\), this is the Poisson approximate identity applied to \(\nu\). Integration against any smooth test supported inside \(I\) and passage to the limit shows that \(\nu\) vanishes there. The same argument in a neighborhood of \(B\), which is also inside \(|\zeta|>r\), excludes an atom at \(B\). Exhausting \((r,B]\) proves the lemma.

## Proof of the theorem

Choose an integer

\[
n_0\geq\max(0,b,E_0)
\]

and define the finite number

\[
C_w=\int_{\mathcal F}|w(x,y)|y^{-3/2}
e^{-2\pi n_0y}\,dx\,dy.
\tag{16}
\]

For \(E=n+n_0\), every spin \(|j|\leq n\) satisfies the strict physical inequality \(|j|<E+a\). Thus all the actions \(K_j(n+n_0)\) appearing in (9) are real and nonnegative. For each fixed integer \(k\), and all sufficiently large \(n\),

\[
\begin{aligned}
0\leq t_{n,k}K_k(n+n_0)
&\leq\sum_{j=-n}^n t_{n,j}K_j(n+n_0)\\
&=\int_{\mathcal F}w(x,y)y^{-3/2}e^{-2\pi n_0y}
e^{-2\pi ny}\cos^{2n}(\pi x)\,dx\,dy\\
&\leq C_we^{-2\pi n}.
\end{aligned}
\tag{17}
\]

The last inequality follows by taking the absolute value of the integral, which the preceding equality makes real and nonnegative, then applying (12). Only a finite Fourier sum is interchanged with the integral.

Combining (10) and (17) gives

\[
0\leq K_k(n+n_0)\leq C_k\sqrt n\,e^{-2\pi n}.
\tag{18}
\]

Extend \(w\) by zero outside the horizontal slice of \(\mathcal F\). Fubini defines a finite complex height measure

\[
d\lambda_k(y)=
e^{-2\pi n_0y}y^{-3/2}
\left(\int_{-1/2}^{1/2}w(x,y)e^{2\pi ikx}\,dx\right)dy
\quad(y\geq y_0).
\tag{19}
\]

Push it forward by \(s=e^{-2\pi y}\), obtaining \(\nu_k\) on \([0,e^{-2\pi y_0}]\). Its moments are exactly

\[
\int s^n\,d\nu_k(s)=K_k(n+n_0).
\tag{20}
\]

The support lemma with \(r=e^{-2\pi}\), \(q=1/2\) and (18) says that \(\nu_k\) vanishes for \(s>e^{-2\pi}\). Therefore \(\lambda_k\) vanishes on \(y<1\).

There are only countably many integers \(k\). Outside one null set of heights, every angular Fourier coefficient of the zero-extended \(w(\cdot,y)\) vanishes for \(y_0\leq y<1\). This angular function is integrable for almost every such height by (16). Fourier uniqueness, or convergence of its Fejér means in \(L^1\), gives \(w(\cdot,y)=0\) almost everywhere. This proves (5).

## Consequence and limit

The earlier cap argument assumed nonnegative angular Fourier coefficients separately at each height. The theorem instead assumes positivity only after the full energy-dependent height integration, on the physical region with integer spin. Arbitrary signed cancellations between heights cannot evade the support restriction for this ordinary kernel class. An additional cold component at \(y\geq1\) is included in the proof.

This is a restriction on attempting to estimate the modular remainder by a primary-positive ordinary linear weight on the fundamental domain. It supplies no bound on the remainder itself. A spectrum-dependent overlap such as \(\int\overline RQ\,d\mu_{\mathrm{hyp}}\) need not have the primary-by-primary sign in (4), and is not covered.

Nor can an arbitrary crossing functional be folded to \(\mathcal F\) and then assumed to retain (3)–(4). The complete modular sum is invariant, while a single primary kernel (7) is not. Integral functionals on an unfolded strip, transformed primary kernels, distributional derivatives, or nonlinear positive spectral expressions require their own sign and interchange arguments. The result does not exclude those mechanisms.

No assumption that an admissible spectrum exists at every \(c\), no OPE relation, and no additional chiral gap has entered the proof. Conjecture C remains unresolved.

## Review

Complete independent review accepted (1)–(20), the Hermitian projection, the unbounded-height moment reduction, the support lemma for complex measures, physical-band strictness and the scope of the conclusion. The reviewer requested explicit treatment of finitely many initial moments and a smooth compactly supported sharpness example; both clarifications are included. Final review also accepted the immediate real analytic corollary and its Hermitian qualification for real functionals. The proof uses no numerical experiment or external classification theorem.
