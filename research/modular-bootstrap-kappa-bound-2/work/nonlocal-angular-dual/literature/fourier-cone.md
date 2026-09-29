# Angular Fourier certificate with controlled swapping

Date: 2026-09-29. This note extracts a functional design problem from the full angular Fourier formulation and proves a sufficient analytic class for the Virasoro spectrum in [the problem](../../../input/problem.md). It produces no new gap bound. The proof below is a derivation for this unit, not a theorem imported unchanged from a free-boson paper.

## Literature input

[Afkhami-Jeddi–Cohn–Hartman–Tajdini, arXiv:2006.04839v2](https://arxiv.org/html/2006.04839v2), Section 2.2, represents spinning modular functionals for a \(U(1)^c\times U(1)^c\) current algebra as Fourier-odd functions on \(\mathbb R^c\times\mathbb R^c\). Positivity is required only where the difference of squared radii is an even integer. Section 3.2 gives a compact-support convolution construction proving the self-dual-boson bound at \(c=1\); its higher-dimensional data are numerical. This is an angular, nonpolynomial construction, but its current-algebra vacuum and density differ from the present Virasoro problem. In particular, its sufficient Schwartz regularity cannot simply be copied here.

[Hartman–Mazáč–Rastelli, arXiv:1905.01319v2](https://arxiv.org/html/1905.01319v2), Section 2.4, identifies the spinless Virasoro problem with a Fourier-odd radial function on \(\mathbb R^2\), using \(\Delta=(c-1)/12+|p|^2/2\). Retaining the two separate chiral momenta gives the representation derived next. The central charge changes the vacuum evaluation, not the Fourier dimension.

## Exact variable map

Write

\[
A=\frac{c-1}{24},\qquad a=2A,\qquad
x=h-A,\quad y=\bar h-A,\qquad
p=\sqrt{2x},\quad q=\sqrt{2y}.
\]

Purity is precisely \((p,q)\in\mathbb R^2\), with independent sign reflections understood. Integer spin and shifted energy become

\[
J=\frac{p^2-q^2}{2}\in\mathbb Z,\qquad
\widehat E=\frac{p^2+q^2}{2}.
\]

Thus a proposed lower gap \(\widehat E\ge g\) restricts primary support to

\[
\mathcal H_g=\left\{(p,q)\in\mathbb R^2:
p^2-q^2\in2\mathbb Z,\ p^2+q^2\ge2g\right\}.
\tag{1}
\]

For the target \(g=\kappa a=2\kappa A\), the radius squared in (1) is \(4\kappa A\). No assumption that the spectrum is invariant under \(p\leftrightarrow q\), or equivalently \(J\leftrightarrow-J\), is needed.

Let \(z,w\) lie in the right half-plane, and set \(\tau=iz\), \(-\bar\tau=iw\). Removing the two eta factors gives

\[
F_A(z,w)=V_A(z,w)+\sum_\alpha d_\alpha
e^{-\pi(zp_\alpha^2+wq_\alpha^2)},
\]

\[
V_A(z,w)=e^{2\pi A(z+w)}(1-e^{-2\pi z})(1-e^{-2\pi w}).
\tag{2}
\]

Full \(S\) crossing is

\[
F_A(z,w)=\frac{1}{\sqrt z\sqrt w}F_A(z^{-1},w^{-1}),
\tag{3}
\]

where each square root is the analytic branch positive on the positive real axis. Writing \((zw)^{-1/2}\) below always means this product of branches. The complex-temperature identity follows from the real torus identity by local holomorphic uniqueness; normal convergence follows from the assumed Boltzmann convergence. Equivalently, expand around a physical pair and use that a holomorphic function vanishing on an open totally real plane has all Taylor coefficients zero.

## Sufficient nonpolynomial class

Use the Fourier transform

\[
\widehat f(k,l)=\int_{\mathbb R^2}e^{-2\pi i(pk+ql)}f(p,q)\,dp\,dq.
\]

For \(\Re z,\Re w>0\), define

\[
G_{z,w}(p,q)=e^{-\pi(zp^2+wq^2)},
\qquad
K_{z,w}=G_{z,w}-\widehat G_{z,w},
\]

\[
\widehat G_{z,w}(p,q)=\frac{1}{\sqrt z\sqrt w}
e^{-\pi(p^2/z+q^2/w)}.
\tag{4}
\]

Let \(\mu\) be a finite complex measure with compact support \(K\) in the product of right half-planes, and put

\[
f_\mu(p,q)=\int_K K_{z,w}(p,q)\,d\mu(z,w).
\tag{5}
\]

Impose the conjugation symmetry \(\mu(\overline B)=\overline{\mu(B)}\), so (5) is real on \(\mathbb R^2\). A real signed measure supported on positive real temperatures is a special case; complex temperatures permit angular sampling. Measures with continuous support generally give nonpolynomial functions.

**Lemma.** The function (5) is entire and even in each momentum, obeys \(\widehat f_\mu=-f_\mu\), and can be swapped through every spectrum in the problem at fixed \(c\).

**Proof.** Compactness gives positive constants

\[
\delta=\min_{(z,w)\in K}\min(\Re z,\Re w,\Re z^{-1},\Re w^{-1})>0,
\]

\[
C_K=1+\max_K|z^{-1/2}w^{-1/2}|<\infty.
\]

For real momenta,

\[
|K_{z,w}(p,q)|\le C_K e^{-\pi\delta(p^2+q^2)}.
\tag{6}
\]

The right-hand side is integrable on \(\mathbb R^2\). It also has finite spectral sum, because

\[
\sum_\alpha d_\alpha e^{-\pi\delta(p_\alpha^2+q_\alpha^2)}
=e^{2\pi\delta a}\sum_\alpha d_\alpha e^{-2\pi\delta\Delta_\alpha}<\infty.
\tag{7}
\]

Equations (6)–(7), multiplied by \(\|\mu\|_{\rm TV}\), justify both Fourier and spectral Fubini interchanges. Since \(G\) is even, \(\widehat{\widehat G}=G\), giving Fourier oddness. Uniform bounds on every compact subset of complex momentum space prove entire analyticity. Vacuum evaluation is a finite sum at fixed complex momenta and needs no spectral interchange. \(\square\)

The same proof allows compactly supported distributions of finite order in \((z,w)\), retaining the corresponding conjugation symmetry for reality: differentiate (4), then absorb the resulting fixed polynomial momentum factors into a slightly weaker Gaussian in (6). Such distributions include the usual derivative functionals. This extension does not justify an arbitrary infinite derivative series.

## Virasoro vacuum functional

For \(c>25\), put

\[
\xi_0=i\sqrt{2A},\qquad \xi_1=i\sqrt{2(A-1)}.
\]

At smaller \(c\), define the same quantities through \(\xi_0^2=-2A\), \(\xi_1^2=2(1-A)\); evenness makes their signs irrelevant. Define

\[
\mathcal V_A[f]=f(\xi_0,\xi_0)-f(\xi_1,\xi_0)
-f(\xi_0,\xi_1)+f(\xi_1,\xi_1).
\tag{8}
\]

The four terms retain both vacuum null-state subtractions. Indeed, (2) is exactly the same four evaluations of \(G\). Integrating (3) and using the lemma gives the exact sum rule

\[
\boxed{\mathcal V_A[f_\mu]+\sum_\alpha d_\alpha
f_\mu(p_\alpha,q_\alpha)=0.}
\tag{9}
\]

Consequently the two conditions

\[
f_\mu\ge0\text{ on }\mathcal H_g,
\qquad \mathcal V_A[f_\mu]>0
\tag{10}
\]

exclude every target spectrum with \(\widehat E_1\ge g\). Integrality of degeneracies is not used. A kernel symmetric under \(p\leftrightarrow q\) may be used without imposing spectral parity, since (10) remains a pointwise inequality for each orientation separately.

For an all-large-real-\(c\) bound, (10) must be proved for each sufficiently large real \(A\), with controlled \(A\)-dependent measures if desired. A finite list of central charges does not suffice. Excluding \(g=\kappa a\) for every \(\kappa>K\) would imply \(\kappa_*\le K\); endpoint realizability is a separate issue.

## Transfer limit and design consequence

A generic Schwartz function has neither a prescribed entire extension to (8) nor decay sufficient for every allowed primary density. The problem assumes convergence against every Gaussian in momentum, not against every inverse power. Even a smooth real function that decays faster than all powers can have a divergent sum on a spectrum whose multiplicities grow exponentially in momentum. Thus the free-boson Schwartz assertion is not a ready-made swapping theorem for Virasoro primaries. Equation (6) resolves both issues for the class (5).

The compact-body convolution construction in the free-boson paper also contains a nonanalytic compact-support term. It cannot be evaluated at the four complex vacuum momenta as written. Producing an entire regularization, keeping global positivity on every integer-spin hyperbola, controlling the spectral sum, and checking (8) are substantive remaining tasks. Fourier oddness alone settles none of them.

This representation gives a concrete design problem beyond a chosen finite polynomial filter: construct a Gaussian superposition whose sign is controlled on (1), while its four-point imaginary vacuum difference has the required sign. It does not establish greater separation power than finite evaluations. The existing [closed-cone theorem](../../convex-formulation/duality.md) already proves that infeasibility of the positive-measure relaxation at any fixed positive gap admits a finite-evaluation certificate. An infinite or nonlocal formula could make such a certificate discoverable or analytically controllable; it is not logically necessary for separation.

## Check record

[The independent review](recent/fourier-review.md) checks the analytic representation and swapping argument. [The numerical normalization check](verify_fourier.py) independently integrates a complex Gaussian and checks the four-term vacuum formula below, at, and above \(A=1\); its [recorded result](verify_fourier.json) passes at 80 decimal digits. Neither check asserts a new positivity certificate.
