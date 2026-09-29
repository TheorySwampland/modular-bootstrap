# A support obstruction for positive angular seeds

Date: 2026-09-29. Starting revision: `e3758ec`. The unit's [entry](../../../ENTRY.md) and [precise problem](../../../input/problem.md) were reread. This note tests a positive nonperiodic seed with an angular density that changes sign infinitely often. It proves that the entire finite-angular-measure class of nonnegative Gaussian seeds vanishing at integer spin fails global primary positivity, for every positive temperature. The proof removes the eventual-sign hypothesis of the [previous obstruction](../../signed-angular-repair/nonperiodic-seed/REPORT.md). It establishes no new bound on κ.

## Statement

Use

\[
A=\frac{c-1}{24},\quad a=2A,\quad
p^2=2(h-A),\quad q^2=2(\bar h-A),\quad
E=\frac{p^2+q^2}{2},\quad J=\frac{p^2-q^2}{2},
\]

and the Fourier kernel \(e^{-2\pi i(pk+ql)}\). Let \(t>0\), let \(\mu\) be a finite even real signed measure with all absolute moments finite, and define

\[
\psi(J)=\int_{\mathbb R}e^{2\pi i\nu J}\,d\mu(\nu),\qquad
g(p,q)=e^{-\pi t(p^2+q^2)}\psi(J).
\tag{1}
\]

Assume

\[
\psi(J)\ge0\quad(J\in\mathbb R),\qquad
\psi(n)=0\quad(n\in\mathbb Z),\qquad \psi\not\equiv0.
\tag{2}
\]

These assumptions make \(g\) a nonzero nonnegative Schwartz seed, even in each momentum, with a Gaussian envelope and zero action on every integer-spin hyperbola.

**Theorem.** For every finite \(B\), there is a real physical label \((E,J)\) with \(J\in\mathbb Z\), \(E\ge\max(B,|J|)\), and

\[
\boxed{\widehat g(E,J)<0.}
\tag{3}
\]

Consequently \(f=\widehat g-g\), whose primary action is \(\widehat g\) at integer spin, cannot be a globally nonnegative primary functional above any finite gap. There is no restriction on the sign pattern, support size, or number of oscillations of \(\mu\). Every choice of \(t\) and \(\mu\) depending on \(A\) is covered separately at its fixed charge.

The theorem requires nonnegativity of the total seed, not positivity of the angular measure. A variant replaces \(\psi\ge0\) by the explicit double-zero condition \(\psi(n)=\psi'(n)=0\) for all integers; the same proof works for that variant. No no-go statement for arbitrary signed seeds with only simple zeros is intended.

## Signed Laplace support lemma

**Lemma.** Let \(\rho\) be a finite real signed measure on a compact interval \([0,K]\), and put

\[
L(E)=\int_{[0,K]}e^{-kE}\,d\rho(k).
\]

If, for some \(b>0\) and finite \(C,M\),

\[
|L(n)|\le C(1+n)^M e^{-bn}\qquad(n=0,1,2,\ldots),
\tag{4}
\]

then \(\rho\) is supported in \([b,K]\). If \(b>K\), the measure is zero. Cancellation between positive and negative parts does not invalidate this conclusion.

**Proof.** Push \(\rho\) forward under \(x=e^{-k}\), obtaining a finite real signed measure \(\eta\) supported in \([e^{-K},1]\). Its moments are \(m_n=L(n)\). With \(r=e^{-b}\), the series

\[
C_*(z)=\sum_{n=0}^\infty\frac{m_n}{z^{n+1}}
\tag{5}
\]

converges locally uniformly for \(|z|>r\). For \(|z|>1\), geometric expansion shows that it equals the Cauchy transform

\[
C_\eta(z)=\int\frac{d\eta(x)}{z-x}.
\]

The identity theorem gives equality throughout \(\{\operatorname{Im}z>0,\ |z|>r\}\), and likewise below the real axis. Since all \(m_n\) are real, \(C_*\) is real on the real interval \((r,\infty)\).

For completeness, the needed signed-measure inversion follows directly from the Poisson kernel. If \(\varphi\) is continuous and compactly supported in \((r,\infty)\), holomorphic continuation and reality imply

\[
\lim_{\epsilon\downarrow0}\int\varphi(x)\operatorname{Im}C_\eta(x+i\epsilon)\,dx=0.
\]

On the other hand, Fubini and the approximate-identity limit give

\[
\begin{aligned}
\int\varphi(x)\operatorname{Im}C_\eta(x+i\epsilon)\,dx
&=-\int d\eta(y)\int
\frac{\epsilon\varphi(x)}{(x-y)^2+\epsilon^2}\,dx\\
&\longrightarrow-\pi\int\varphi(y)\,d\eta(y).
\end{aligned}
\]

Dominated convergence is valid against total variation, since the inner integral has absolute value at most \(\pi\|\varphi\|_\infty\). Therefore \(\eta\) vanishes on \((r,\infty)\), including any possible atom at one. Pulling back gives \(\rho([0,b))=0\) in the sense of restriction of signed measures, which proves the support claim. The boundary \(k=b\) is allowed. ∎

## Scalar positivity forces compact angular support

The exact Gaussian transform of (1) gives

\[
L(E):=\widehat g(E,0)
=\int_{\mathbb R}\frac1{\sqrt{t^2+\nu^2}}
\exp\!\left[-\frac{2\pi tE}{t^2+\nu^2}\right]d\mu(\nu).
\tag{6}
\]

Suppose, towards contradiction, that \(\widehat g\) is nonnegative on every integer-spin label above some finite gap \(B\). Put \(C=\|\mu\|_{\mathrm{TV}}\). The exact [transverse Poisson constraint](../../signed-angular-repair/transverse-poisson.md) then gives

\[
0\le L(E)\le\frac{2C\sqrt{2E}}{\sqrt t}
\frac{e^{-2\pi tE}}{1-e^{-6\pi tE}}
\qquad(E\ge B,\ E>0).
\tag{7}
\]

The seed is Schwartz because the absolute moments of \(\mu\) bound all derivatives of \(\psi\). Its Gaussian envelope is \(C e^{-\pi t(p^2+q^2)}\). Hence all hypotheses of that Poisson constraint are satisfied. In rotated coordinates \(u=(p+q)/\sqrt2\), \(v=(p-q)/\sqrt2\), it samples the integer-spin row \((u,v)=(j/y,y)\), with \(y=\sqrt{2E}\).

Push the finite weighted measure \((t^2+\nu^2)^{-1/2}d\mu(\nu)\) forward under

\[
k(\nu)=\frac{2\pi t}{t^2+\nu^2}\in(0,2\pi/t].
\tag{8}
\]

This yields a finite real signed measure on \([0,2\pi/t]\) with Laplace transform (6). Equation (7), enlarged by a constant to cover the finitely many small integers, meets the lemma with \(b=2\pi t\). Therefore the pushforward is supported where \(k\ge2\pi t\).

Evenness of \(\mu\) is essential at this step: after folding to \(\nu\ge0\), the map (8) is one-to-one. Its positive weight is nonzero at every finite \(\nu\), so a zero restriction of the weighted pushforward cannot hide opposite masses at distinct \(|\nu|\). It follows that

\[
\boxed{\operatorname{supp}\mu\subseteq
\{\nu:\ t^2+\nu^2\le1\}.}
\tag{9}
\]

For \(t>1\), this already forces \(\mu=0\). At \(t=1\), only an atom at \(\nu=0\) is possible, and \(\psi(0)=0\) again forces zero. For \(0<t<1\), put

\[
R=\sqrt{1-t^2}<1.
\tag{10}
\]

Thus integer-spin Fourier positivity would force the entire angular measure into \([-R,R]\), regardless of how strongly its original tail oscillates.

## Double zeros eliminate the remaining measure

Since \(\psi\) is nonnegative, differentiable, and zero at every integer, each such point is a local minimum:

\[
\psi(n)=\psi'(n)=0\qquad(n\in\mathbb Z).
\tag{11}
\]

Push \(\mu\) and \(\nu\,d\mu(\nu)\) to the circle \(\mathbb R/\mathbb Z\). Their integer Fourier coefficients are respectively \(\psi(n)\) and \(\psi'(n)/(2\pi i)\), so both circle measures vanish. This uniqueness statement for finite measures follows from density of trigonometric polynomials in continuous circle functions.

Because \(\operatorname{supp}\mu\subset(-1,1)\), every residue \(x\in(0,1)\) has at most the two representatives \(x\) and \(x-1\). Write \(\mu_+\) for the restriction on \((0,1)\), and \(\mu_-\) for the translate by one of the restriction on \((-1,0)\). The two vanishing periodizations state, as identities of finite measures on \((0,1)\),

\[
\mu_++\mu_-=0,\qquad
x\,\mu_++(x-1)\,\mu_-=0.
\tag{12}
\]

Subtracting \(x\) times the first identity from the second gives \(\mu_-=0\), and then \(\mu_+=0\). The residue zero has only the representative \(\nu=0\), since the endpoints \(\pm1\) are excluded; the zeroth periodization sets that atom to zero. Hence \(\mu=0\), contradicting the nonzero seed. This completes the theorem.

The same conclusion holds for a nonnegative real \(\psi\) that is not even, provided it has a finite complex angular measure with the same absolute-moment condition. Replace \(\psi\) by \([\psi(J)+\psi(-J)]/2\). This average remains nonnegative and nonzero, and its measure is even and real by Fourier uniqueness. Its transformed kernel is \([\widehat g(E,J)+\widehat g(E,-J)]/2\). Nonnegativity of the original kernel on both allowed spin orientations would imply nonnegativity of this average, which has just been excluded. This operation imposes no parity assumption on the spectrum.

## A genuinely oscillatory attempted escape

Choose \(s,t,\beta>0\) and \(0<\epsilon<1\), and consider

\[
\psi(J)=e^{-sJ^2}\sin^2(\pi J)\,[1+\epsilon\cos(\beta J^2)].
\tag{13}
\]

This function is nonnegative and zero at every integer. The chirp factor makes the angular tail change sign infinitely often, so the earlier eventual-sign theorem does not apply.

For \(\operatorname{Re}z>0\), set

\[
w_z(\nu)=\sqrt{\frac\pi z}\,e^{-\pi^2\nu^2/z},\qquad
z=s-i\beta,
\]

using the square-root branch positive for positive real \(z\). The angular density of (13) is

\[
h(\nu)=w_s(\nu)+\epsilon\operatorname{Re}w_z(\nu),\qquad
\mu(\nu)=\frac12h(\nu)-\frac14[h(\nu-1)+h(\nu+1)].
\tag{14}
\]

Indeed \(\int w_z(\nu)e^{2\pi i\nu J}d\nu=e^{-zJ^2}\). All absolute moments of (14) converge. Write

\[
q=\frac{\pi^2s}{s^2+\beta^2},\quad
d=\frac{\pi^2\beta}{s^2+\beta^2},\quad
\theta=\frac12\arctan(\beta/s),\quad
C_z=\left|\sqrt{\pi/z}\right|.
\]

As \(\nu\to+\infty\), the shifted chirped Gaussian at \(\nu-1\) dominates the other envelopes. Precisely,

\[
\mu(\nu)=-\frac{\epsilon C_z}{4}e^{-q(\nu-1)^2}
\cos[\theta-d(\nu-1)^2]
+o\!\left(e^{-q(\nu-1)^2}\right).
\tag{15}
\]

The error estimate is additive, so it does not assert a ratio asymptotic at zeros of the cosine. It follows by comparing the shifts of the same Gaussian envelope and using \(\pi^2/s>q\) for the unchirped part. At

\[
\nu_n=1+\sqrt{\frac{\theta+n\pi}{d}},
\]

the leading cosine is \((-1)^n\), and the error divided by the positive envelope tends to zero. Thus \(\mu(\nu_n)\) alternates in sign for all sufficiently large \(n\). This verifies the claimed infinite sign change analytically.

The family also admits both a favorable vacuum and absolute spectral interchange. The complete four vacuum spins are \(0,1,-1,0\), so \(\mathcal V_A[g]=0\). The positive continuum identity gives

\[
\mathcal V_A[\widehat g-g]
=\int W_A(p)W_A(q)g(p,q)\,dp\,dq>0.
\tag{16}
\]

Here \(W_A\) is the positive exact Virasoro vacuum difference defined in the [continuum calculation](../../angular-vacuum-sign/continuum-vacuum/REPORT.md). The Gaussian momentum envelope makes this integral and its Fourier vacuum evaluation absolutely convergent.

The angular density satisfies \(|\mu(\nu)|\le C_1e^{-q\nu^2+C_2|\nu|}\). Applying the diagonal modular estimate from the [nonperiodic-seed interchange proof](../../signed-angular-repair/nonperiodic-seed/REPORT.md), a sufficient absolute-swapping condition is

\[
\boxed{q=\frac{\pi^2s}{s^2+\beta^2}>\frac{4\pi A}{t}.}
\tag{17}
\]

For example, choose any fixed \(0<t<1\) and

\[
\beta=s=\frac{\pi t}{16A}.
\tag{18}
\]

Then \(q=8\pi A/t\), giving a strict margin in (17) for every \(A>0\). The example therefore escapes both the earlier eventual-sign hypothesis and the isotropic Hardy range \(t\ge1\), while retaining a positive vacuum and controlled spectral swapping. The theorem above nevertheless forces negative primary action at arbitrarily high energy. No finite-charge scan is used in this conclusion.

## A coupled marginal normalization

The independent reviewer also tested a construction outside the separable angular class. In rotated coordinates with \(J=uv\), choose \(t,\gamma>0\) and set

\[
H(v)=v^4e^{-\pi\gamma v^2},\quad
Z_t(v)=\frac{1-e^{-\pi v^2/t}}{2\sqrt t},\quad
G_0(u,v)=e^{-\pi tu^2}H(v)\frac{\sin^2(\pi uv)}{Z_t(v)},
\quad G=\frac{G_0(u,v)+G_0(v,u)}2.
\tag{19}
\]

The removable value at \(v=0\) is defined by smooth continuation. The seed is nonnegative, Schwartz, and zero at integer spin. Symmetrization restores the separate original-momentum reflections required by the modular Fourier formulation. The denominator was chosen so that \(\int G_0(u,v)du=H(v)\), prescribing one marginal exactly.

This can genuinely satisfy the necessary scalar Poisson bound. If

\[
\gamma>t,\qquad \gamma t<1,\qquad \gamma^2>1+\gamma t,
\tag{20}
\]

the symmetrized seed has an isotropic envelope \(C e^{-\pi t(u^2+v^2)}\), and its scalar coefficient satisfies

\[
\widehat G(0,y)\sim\frac{y^4}{2\gamma^{9/2}}e^{-\pi y^2/\gamma}>0.
\tag{21}
\]

The opposite marginal contributes only \(O((1+y^4)e^{-\pi\gamma y^2/(1+\gamma t)})+O(e^{-\pi y^2/t})\), which is smaller under (20). Since \(1/\gamma>t\), the positive scalar tail also decays faster than the Poisson bound \(O(y e^{-\pi ty^2})\). For example, \(t=1/4\), \(\gamma=2\) satisfies every condition in (20). Scalar positivity and scalar decay alone therefore do not close this attempt.

The full fixed-spin calculation does close it. The [coupled derivation](coupled-review.md) integrates the \(u\)-Gaussian first and continues the remaining one-dimensional Fourier integral. Its normalization denominator introduces nearest poles at \(\sqrt t(\pm1-i)\). For every fixed integer \(j\ne0\), the unsymmetrized transform obeys

\[
\begin{aligned}
\widehat G_0(j/y,y)
={}&\frac{4\pi j^2}{y^2}e^{-2\pi\sqrt t\,y}
\operatorname{Im}\!\left(C_{t,\gamma}e^{-2\pi i\sqrt t\,y}\right)\\
&+O(y^{-4}e^{-2\pi\sqrt t\,y})+O(e^{-2\pi\eta y}),\\
C_{t,\gamma}={}&4\pi t^{3/2}(1-i)e^{2\pi i\gamma t}\ne0,
\qquad \sqrt t<\eta<\sqrt{2t}.
\end{aligned}
\tag{22}
\]

The exchanged term \(\widehat G_0(y,j/y)\) is Gaussian-small. Consequently the symmetrized transform has negative values along an unbounded sequence at that same fixed spin. This proof holds for all \(t,\gamma>0\), not only the scalar-compatible region (20). It excludes this coupled family before any issue of modular spectral swapping arises.

The coupled result was derived by the independent reviewer and checked separately by this report's author. The Gaussian prefactor, both lower-half-plane poles, the sign and value of the residue constant in (22), the uniform shifted-contour remainder, and the Gaussian suppression of the exchanged term all agree. The prescribed marginal removes the poles exactly only on the scalar axis; a nonzero fixed spin reintroduces their oscillating residue with amplitude of order \(y^{-2}\).

## Consequence and limit

For nonnegative Gaussian seeds of the separable form (1), changing to an angular density with infinitely many sign changes cannot repair the global sign. Positivity on the complete integer-spin support forces an angular support restriction incompatible with the double integer zeros of a nonzero nonnegative seed.

General coupled energy-spin dependence outside (1) remains outside this theorem. So do mixtures with different radial temperatures that cannot be factored into (1), signed total seeds with only simple integer zeros, angular representations that are not finite measures, and more general Fourier-odd functionals that do not arise from a nonnegative integer-spin-null seed. Their admissibility, spectral interchange, and global sign need separate proofs. This report excludes the stated separable class and the particular coupled construction (19); it does not exclude spectra in the unit's problem or improve the audited κ bound.

## Check record

The [independent review](coupled-review.md) approves the signed Laplace support lemma, the no-cancellation support pullback, the strict bandwidth endpoint, and the two-alias elimination. Its additional coupled calculation is independently checked above.

The [print-only verifier](verify.py) checks the chirped angular Fourier normalization, explicit alternating tail points with an envelope error bound, and direct real Fourier integrals against the exact nearest-pole contribution for the coupled seed in the scalar-compatible region. Its [saved stdout](verification.json) records 80-digit arithmetic. These computations verify normalization and residue signs; the global conclusions are the analytic theorem and contour estimate, not an extrapolation from finite samples.

Run `uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/oscillatory-seed/verify.py` from the repository root.
