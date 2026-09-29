# Atomicity and mixing source audit

The audited mixing and wavefront theorems do not presently force decay of the fixed-spin complex-temperature transform. Atomicity does give an exact positive mean-square obstruction to such decay. The natural automorphic representation formula has a moving crown vector and an unbounded horocycle functional, so Howe–Moore cannot supply the missing decay without additional work.

The [main report](REPORT.md) takes a different route: an explicitly justified thermal window in the variable \(\operatorname{arcosh}(E/|J|)\), a fixed-spin spectral cluster bound, and Wiener averaging yield a quantitative lower bound on every large dyadic critical spectral annulus. That result and its [independent review](ap-review.md) do not rely on an unsupported mixing or boundary-distribution implication.

## Atomic mean square

For fixed \(\sigma>0\) and spin \(J\), combine coincident energy points and put

\[
L_J(\sigma+iT)=\sum_E a_Ee^{-2\pi iET},
\qquad a_E=d(E,J)e^{-2\pi\sigma E}.
\]

Absolute thermal convergence gives \(\sum_E|a_E|<\infty\). Thus this is a uniformly almost-periodic function and

\[
\lim_{S\to\infty}\frac1{2S}\int_{-S}^{S}|L_J(\sigma+iT)|^2\,dT
=\sum_E|d(E,J)|^2e^{-4\pi\sigma E}.
\]

For this atomic case the proof requires no Tauberian theorem: expand the absolutely convergent double sum and use that the averaged exponential tends to one on the diagonal \(E=E'\) and zero off it. Domination is by \(|a_Ea_{E'}|\). The same conclusion holds for the average on \([0,S]\). Therefore pointwise Rajchman decay, or merely a vanishing long-time mean square, would force the entire fixed-spin sector to vanish. Integrality is unnecessary for this implication; it only makes a surviving atom's contribution at least \(e^{-4\pi\sigma E}\).

The historical primary source is Norbert Wiener, [Generalized harmonic analysis](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5459-11511_2006_Article_BF02546511.pdf), Acta Mathematica 55 (1930), especially §5 on mean squares and spectral jumps and §15 on Parseval's theorem for almost-periodic functions. The elementary derivation above avoids any dependence on the broader hypotheses of that paper.

## Exact mixing obstruction

Howe–Moore concerns matrix coefficients of **fixed vectors in a unitary Hilbert representation without invariant vectors**. The original primary source is Roger Howe and Calvin Moore, [Asymptotic properties of unitary representations](https://doi.org/10.1016/0022-1236(79)90078-8), JFA 32 (1979), 72–96. An accessible primary proof with explicit scope is Corina Ciobotaru, [A unified proof of the Howe–Moore property](https://arxiv.org/abs/1403.0223), Definition 2.2 and Theorem 1.1.

Use the conventional crown coordinates \((z,w)\in\mathbb H\times\overline{\mathbb H}\), with the second factor the lower half-plane. Complex temperature \(s=\sigma+iT\) corresponds to

\[
p_T(x)=(x-T+i\sigma,\ x+T-i\sigma).
\]

The diagonal real-group invariant distance obeys

\[
\cosh d_{\mathbb H}(z,\overline w)=1+\frac{2T^2}{\sigma^2}.
\]

Thus this path is not contained in any fixed diagonal \(G\)-orbit. More explicitly, set \(H_0=\operatorname{diag}(1/2,-1/2)\),

\[
R=(\sigma^2+T^2)^{1/2},
\quad
\theta=\arg(\sigma+iT),
\quad
a_R=\operatorname{diag}(\sqrt R,1/\sqrt R).
\]

Then

\[
p_T(x)=n_xa_R\exp(i\theta H_0)\cdot(i,-i),
\qquad
\theta\longrightarrow\pm\pi/2.
\]

The crown model and its parametrization are in [Krötz, §3 and Proposition 4.1](https://arxiv.org/abs/0705.1243); the formulas here follow by direct matrix action. If

\[
v_\theta(g)=F^{\rm hol}\!\left(g\exp(i\theta H_0)\cdot(i,-i)\right),
\qquad
\ell_J(f)=\int_0^1f(n_x)e^{-2\pi iJx}\,dx,
\]

then the exact right-translation identity is

\[
\sqrt{\sigma+iT}\,L_J(\sigma+iT)
=\ell_J\!\left(\mathcal R(a_R)v_\theta\right).
\]

The vector varies toward the crown boundary, while the other argument is a distribution rather than a Hilbert vector. Even uniform boundedness of moving Hilbert vectors would not suffice: \(v_g=\pi(g)^{-1}w\) has constant norm but \(\langle\pi(g)v_g,w\rangle=\|w\|^2\).

The unboundedness of a nonzero horocycle functional can also be seen directly from mixing. On smooth vectors of a nontrivial cuspidal irreducible representation,

\[
\ell_J(\pi(n_t)v)=e^{2\pi iJt}\ell_J(v).
\]

If \(\ell_J\) extended continuously to its Hilbert space, its Riesz vector would give a nonzero unipotent matrix coefficient of constant modulus, contradicting Howe–Moore. Thus replacing the period by a fixed Hilbert vector is an additional hypothesis, not a harmless notational rewrite. Smoothing the period and exchanging the smoothing limit with \(T\to\infty\) would require a uniform estimate not supplied by mixing.

## Product-group obstruction

The opposite translations do define a real one-parameter subgroup \((n_{-T},n_T)\) of \(G\times G\). However, a nonzero atomic \(F^{\rm hol}\) fails to be a vector of the natural right-regular Hilbert space on

\[
\Gamma_{\rm diag}\backslash
\bigl(\mathbb H\times\overline{\mathbb H}\bigr).
\]

Indeed, fix \(z\in\mathbb H\) and \(\eta>0\). The physical atomic formula gives

\[
F^{\rm hol}(z,t-i\eta)
=\left(\frac{z-t+i\eta}{2i}\right)^{1/2}P_{z,\eta}(t),
\]

where \(P_{z,\eta}\) is an absolutely and uniformly convergent pure-point exponential sum in \(t\). Its coefficient bound follows from \(E\pm J\geq0\) and thermal convergence at \(\min(\operatorname{Im}z,\eta)\). Combining equal frequencies preserves absolute convergence. If the slice is nonzero, the atomic mean-square identity gives positive mean square for \(P_{z,\eta}\). Since the squared modulus of the square-root factor is comparable to \(|t|\) at infinity, the integral of \(|F^{\rm hol}(z,t-i\eta)|^2\) over the real \(t\)-line diverges.

A fundamental domain for the diagonal \(\Gamma\)-action may take \(z\) in its modular fundamental domain and \(w\) unrestricted. Nonzero holomorphy gives a positive-measure set of nonzero slices. Tonelli's theorem then proves divergence of the product hyperbolic \(L^2\) norm. This is an atomicity-specific obstruction to the obvious product-group mixing realization; it does not exclude every possible auxiliary Hilbert realization.

## Wavefront scope

A precise primary theorem prevents a shortcut from fixed-eigenfunction microlocal constraints to an unrestricted cusp sum. Benjamin Harris, Hongyu He, and Gestur Ólafsson, [Wave Front Sets of Reductive Lie Group Representations](https://arxiv.org/abs/1308.1863), Theorem 1.2, prove for a tempered unitary representation

\[
\operatorname{WF}(\pi)=\operatorname{SS}(\pi)
=\operatorname{AC}\bigl(\operatorname{O\!-\!supp}\pi\bigr).
\]

Here the right side is the asymptotic cone of the union of coadjoint orbits attached to the irreducible spectral support. Their §8.1, arXiv pp. 34–35, works this out for \(SL_2(\mathbb R)\). A single principal-series representation has nilpotent wavefront set, but an unbounded family of principal-series parameters has a larger cone.

For example, their hyperbolic orbit is \(\mathcal O_\nu=\{x^2+y^2-z^2=\nu^2\}\). For any unbounded sequence \(\nu_j>0\),

\[
\operatorname{AC}\left(\bigcup_j\mathcal O_{\nu_j}\right)
=\{x^2+y^2-z^2\geq0\}.
\]

Every hyperbolic direction occurs by rescaling a fixed hyperbolic point onto the successive orbits; no elliptic direction can occur, and closure supplies the null cone. Thus an infinite tempered cuspidal direct sum with unbounded spherical spectral parameter is not subject to the nilpotent-only wavefront restriction of a single infinitesimal character. This concerns the **representation's** wavefront set; it neither computes the wavefront set of our particular boundary value nor proves that an atomic inverse Laplace transform exists.

There is also a separate regularity issue. A Cardy-type bound does not itself give an ordinary distributional boundary value. The elementary integer-coefficient series

\[
f(z)=\sum_{n\geq1}\lceil e^{\sqrt n}\rceil e^{2\pi inz}
\]

converges in \(\mathbb H\) and obeys \(O(y^{-1}e^{C/y})\) as \(y\downarrow0\), uniformly in \(\operatorname{Re}z\). Yet its periodic boundary value cannot be a distribution because its Fourier coefficients exceed every polynomial. Distributions on the compact circle have polynomially bounded Fourier coefficients, directly from their finite-order seminorm bound. This example is not modular; its purpose is to show exactly why integrality, thermal convergence, and Cardy growth alone do not authorize ordinary boundary-distribution machinery.

## Quantum modular scope

Stephen Miller and Wilfried Schmid, [The Highly Oscillatory Behavior of Automorphic Distributions for \(SL(2)\)](https://arxiv.org/abs/math/0402382), Theorem 2.11, identify their automorphic distributions with forms of a **fixed Laplace eigenvalue**. Theorem 3.4 gives Hölder regularity of their primitives, and equation (3.14) gives cancellation of spin Fourier coefficients. The boundary variable and its integer Fourier frequency are not the energy variable of the fixed-spin inverse Laplace problem. These results therefore give neither the required Rajchman estimate nor uniform control over an arbitrary spectral sum.

Likewise, John Lewis and Don Zagier, [Period functions for Maass wave forms. I](https://arxiv.org/abs/math/0101270), Chapter I, Theorem 1, fixes the spectral parameter \(s\). Its holomorphic periodic function satisfies a polynomial boundary bound and a nontrivial modular period relation. Replacing the Bessel functions of a Maaß form by its holomorphic \(q\)-series leaves this period relation; it does not produce an exactly modular atomic partition function.

For context, the precise inverse-Laplace discreteness issue is explicitly left open in [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, §4.4, final paragraph](https://arxiv.org/abs/2107.10744). The current pure cone and gap hypotheses are additional restrictions, so that statement is not evidence that the exact present class has been proved impossible or classified.

The resulting usable implication is conditional and sharp: a valid vanishing mean-square estimate for each \(L_J(\sigma+iT)\) would annihilate every atomic spin sector. None of the primary results above establishes that estimate under the current hypotheses.
