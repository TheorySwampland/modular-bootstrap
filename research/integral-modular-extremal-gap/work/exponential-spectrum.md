# Exponential sampling and the finite-annihilator obstruction

Date: 2026-10-20. Status: an exact obstruction to finite trigonometric support is proved below, without any temperedness assumption. An explicit de Branges sampling construction realizes positive integer multiplicities, integer spin, arbitrary gap, and the required momentum growth, but the obstruction proves that its lattice support cannot carry the desired modular spectrum. A finite imaginary vacuum form can be included in the abstract sampling metric; this does not supply ordinary Fourier covariance. No new admissible spectrum or bound on the extremal slope is claimed.

## Gaussian formulation

Fix \(a=(c-1)/12>2\). The restriction \(a>2\) keeps all four vacuum sources imaginary and suffices for the asymptotic problem. Use momenta

\[
x_1=\sqrt{2h-a},\qquad x_2=\sqrt{2\bar h-a},
\quad
E=\frac{x_1^2+x_2^2}{2},\qquad
J=\frac{x_1^2-x_2^2}{2}.
\tag{1}
\]

The physical primary measure is its separately even lift, with total orbit mass equal to the physical multiplicity:

\[
\mu=\sum_\alpha d_\alpha\,
\delta^{\rm ev}_{x_{1,\alpha}}\otimes\delta^{\rm ev}_{x_{2,\alpha}},
\qquad
\delta^{\rm ev}_z(f)=\tfrac12[f(z)+f(-z)].
\]

For an imaginary \(z\), this notation means evaluation of an entire test function, not a Borel measure on the real axis. The complete vacuum functional is

\[
P_a=
\bigl(\delta^{\rm ev}_{i\sqrt a}-\delta^{\rm ev}_{i\sqrt{a-2}}\bigr)
\otimes
\bigl(\delta^{\rm ev}_{i\sqrt a}-\delta^{\rm ev}_{i\sqrt{a-2}}\bigr).
\tag{2}
\]

Thus the four orbit sources have signs \(+,-,-,+\), and their energies are \(-a,1-a,1-a,2-a\). Put \(\mathcal M=\mu+P_a\). For

\[
\Phi_{t_1,t_2}(x)=e^{-\pi(t_1x_1^2+t_2x_2^2)},\qquad
\operatorname{Re}t_1,\operatorname{Re}t_2>0,
\]

the reduced partition function is \(\mathcal M(\Phi_{t_1,t_2})\), initially on the physical slice \(t_1=y-ix,t_2=y+ix\). With Fourier convention

\[
\widehat f(\xi)=\int_{\mathbb R^2}f(x)e^{-2\pi i x\cdot\xi}\,dx,
\]

the modular \(S\) relation is exactly

\[
\mathcal M(\Phi_{t_1,t_2})
=(t_1t_2)^{-1/2}
\mathcal M(\Phi_{1/t_1,1/t_2})
=\mathcal M(\widehat\Phi_{t_1,t_2}).
\tag{3}
\]

The square-root branch is positive for positive real temperatures. Thermal convergence and the uncensored support make both sides holomorphic for independent \(\operatorname{Re}t_j>0\). Equality on the physical slice extends to that whole domain: a holomorphic function of two variables vanishing on \(t_2=\overline{t_1}\) has all coefficients in its local power series equal to zero. This supplies the independent-temperature identity; it does not assume independent modular groups for the two chiralities.

### Translated Gaussian lemma

Equation (3) implies, for every \(u\in\mathbb R^2\) and \(t>0\),

\[
\boxed{\displaystyle
\mathcal M\bigl(e^{-\pi t|x-u|^2}\bigr)
=t^{-1}\mathcal M\bigl(e^{-2\pi i u\cdot x}e^{-\pi|x|^2/t}\bigr).}
\tag{4}
\]

This implication remains valid for exponentially growing \(\mu\). Here is a direct justification that avoids choosing a hyperfunction convention. Differentiate (3) at positive temperatures. The resulting identities give Fourier invariance on all polynomial times Gaussian test functions: even monomials follow by temperature differentiation, and monomials odd in either coordinate have zero action on both sides by separate evenness. Expand a translated Gaussian in its Taylor series in \(u\). On the real axis, its absolute Taylor majorant is bounded by a Gaussian times \(e^{C_u|x|}\). The Fourier-side majorant has the same form, with another positive Gaussian width. Both are integrable because

\[
e^{-b|x|^2+C|x|}\le C_{b,C}e^{-b|x|^2/2},
\]

and the physical spectrum is Gaussian summable at every positive width. The finite evaluations in (2) also allow termwise summation. This proves (4) by dominated convergence. Only the given thermal summability is used; a polynomial total-variation bound is unnecessary.

Equation (4), rather than a formal identification of ordinary distributions, is the exact Fourier interface used below.

## Finite-annihilator theorem

**Theorem.** For a spectrum in \(\mathcal U_c\) with \(a>2\), its real primary momentum support is not contained in the zero set of any nonzero finite trigonometric polynomial

\[
p(x)=\sum_{j=0}^{N}c_j e^{-2\pi i u_j\cdot x},
\qquad u_j\in\mathbb R^2.
\tag{5}
\]

The frequencies may be incommensurable, and the primary weights may grow exponentially. The conclusion also holds for positive real multiplicities.

**Proof.** Suppose \(p\mu=0\). Combine repeated frequencies and multiply \(p\) by one nonvanishing exponential so that \(u_0=0\), \(c_0\ne0\), and every other \(u_j\ne0\). This leaves its real zero set unchanged. Sum (4) with coefficients \(c_j\). Since \(p\mu=0\),

\[
\sum_{j=0}^{N}c_j\,
\mathcal M\bigl(e^{-\pi t|x-u_j|^2}\bigr)
=t^{-1}P_a\bigl(p(x)e^{-\pi|x|^2/t}\bigr).
\tag{6}
\]

The right side is \(O(t^{-1})\) as \(t\to\infty\): \(P_a\) is a fixed finite set of entire evaluations. The primary part of the left side is uniformly bounded for \(t\ge1\), since

\[
\int e^{-\pi t|x-u_j|^2}\,d\mu(x)
\le\int e^{-\pi|x-u_j|^2}\,d\mu(x)<\infty.
\tag{7}
\]

For the unshifted full vacuum,

\[
P_a(e^{-\pi t|x|^2})
=e^{2\pi at}(1-e^{-2\pi t})^2.
\tag{8}
\]

At any imaginary source \(iv\), with \(v\in\mathbb R^2\), a real translation gives

\[
e^{-\pi t|iv-u|_{\rm alg}^2}
=e^{\pi t|v|^2-\pi t|u|^2}e^{2\pi i t u\cdot v},
\quad
|z|_{\rm alg}^2=z_1^2+z_2^2.
\tag{9}
\]

The mixed factor is purely oscillatory. The largest source norm in (2) is \(|v|^2=2a\), and the two null-descendant levels have smaller norms \(2a-2\) and \(2a-4\). Consequently,

\[
\left|P_a(e^{-\pi t|x-u_j|^2})\right|
\le4e^{(2\pi a-\pi|u_j|^2)t}.
\tag{10}
\]

Let \(\varepsilon=\min\{2\pi,\pi\min_{j\ge1}|u_j|^2\}>0\), omitting the second term if \(N=0\). Equations (8)–(10) yield

\[
\sum_jc_j P_a(e^{-\pi t|x-u_j|^2})
=c_0e^{2\pi at}+O(e^{(2\pi a-\varepsilon)t}).
\tag{11}
\]

This contradicts the bounded primary contribution and the \(O(t^{-1})\) right side of (6). \(\square\)

If (5) initially vanishes only on the physical quadrant support, multiply its four coordinate-reflected copies. The product is still a nonzero finite trigonometric polynomial and vanishes on the separately even lift, so the same contradiction applies.

### Scope

The theorem excludes primary supports lying in a finite union of affine lattices, or in any finite trigonometric algebraic support condition. For one affine lattice, a nonzero dual-lattice frequency gives an annihilator \(e^{-2\pi i u\cdot(x-x_0)}-1\). Products handle finite unions, including incommensurable lattices. Likewise, a nontrivial polynomial equation in finitely many linear phases \(e^{2\pi i\ell\cdot x}\) supplies (5), provided its composition is not identically zero.

This is a different obstruction from the polynomial-growth argument in [quasicrystal-route.md](quasicrystal-route.md). It survives arbitrary exponentially large multiplicities and uses the unique leading imaginary vacuum source. It does not classify all nonlattice discrete supports or rule out de Branges spaces with genuinely nonperiodic phase functions. The required spin condition

\[
x_1^2-x_2^2\in2\mathbb Z
\]

is quadratic in the momenta and is not a finite trigonometric polynomial of the form (5); it is therefore not excluded.

### Polynomial coefficient extension

The same argument excludes a finite exponential polynomial

\[
p(x)=\sum_{j=0}^N P_j(x)e^{-2\pi i u_j\cdot x}
\tag{11a}
\]

with nonzero polynomial coefficients \(P_j\). This includes ordinary algebraic support conditions. Here is the additional argument needed, rather than an inference from the constant-coefficient theorem. Shift one frequency to zero and multiply \(p\) by the coefficientwise conjugate polynomial \(\overline{P_0}(x)\). Its zero-frequency coefficient is now \(P_0(x)\overline{P_0}(x)\), while the real support is still annihilated. Use the anisotropic Gaussian \(e^{-\pi t(s_1x_1^2+s_2x_2^2)}\), with \(s_1,s_2>0\). Polynomial multiplication on its Fourier side is translation differentiation by \((i/2\pi)\partial_u\) on its physical side.

If \(d=\deg P_0\) and \(P_{0,d}\) is its leading homogeneous part, the unshifted leading vacuum term is

\[
t^{2d}e^{\pi a(s_1+s_2)t}\left[
\frac14\sum_{\epsilon_1,\epsilon_2=\pm1}
\left|P_{0,d}(\sqrt a\,s_1\epsilon_1,\sqrt a\,s_2\epsilon_2)\right|^2
+O(t^{-1})\right].
\tag{11b}
\]

Choose \((s_1,s_2)\) so the bracket's leading coefficient is nonzero; a nonzero polynomial cannot vanish on the whole positive quadrant. Every other translation still loses \(\pi t(s_1u_{j,1}^2+s_2u_{j,2}^2)>0\) from its exponent. Every null-descendant vacuum term has a strictly smaller exponential rate. Gaussian derivatives paired with the real primary measure grow at most polynomially in \(t\), by the same fixed-width majorant as (7), whereas the polar right side is \(O(t^{-1})\). This again contradicts (11b).

Thus, for example, finitely many spin rows are impossible: their union is annihilated by \(\prod_{J\in\mathcal J}(x_1^2-x_2^2-2J)\). Infinitely many integer-spin rows remain allowed; \(\sin[\pi(x_1^2-x_2^2)/2]\) is not an exponential polynomial with linear frequencies and polynomial coefficients.

## Exact positive sampling construction

Abstract de Branges sampling does allow the required growth and integrality. The following elementary construction makes the distinction from ordinary Fourier covariance explicit. The de Branges definition and reproducing-kernel formulas used here are those in [Carneiro–Littmann, Section 1.2](https://arxiv.org/html/1508.02436#S1.SS2). No Gaussian approximation theorem from that paper is being applied to the gauge below.

Choose \(L>0\), nodes \(\lambda_n=L(n+1/2)\), and positive integers \(d_n\) satisfying \(\log d_n=O(1+|n|)\). Define

\[
g(z)=\frac12\sum_{n\in\mathbb Z}\log\frac{L}{d_n}\,
\operatorname{sinc}^4\!\left(\frac zL-n-\frac12\right),
\qquad \operatorname{sinc}z=\frac{\sin\pi z}{\pi z}.
\tag{12}
\]

On every compact set the summands are \(O_K(|n|^{-3})\), so this is real entire and

\[
g(\lambda_n)=\tfrac12\log(L/d_n).
\]

The function \(\mathscr E(z)=e^{g(z)}e^{-i\pi z/L}\) is Hermite–Biehler because

\[
\left|\frac{\mathscr E^*(z)}{\mathscr E(z)}\right|
=e^{-2\pi\operatorname{Im}z/L}<1
\qquad(\operatorname{Im}z>0).
\]

Directly from the bounded-type quotient conditions in the space definition,

\[
\mathcal H(\mathscr E)=e^gPW_{\pi/L}
\]

isometrically. Shifted Shannon Parseval therefore gives the exact formula

\[
\boxed{\displaystyle
\int_{\mathbb R}|F(x)|^2e^{-2g(x)}\,dx
=\sum_{n\in\mathbb Z}d_n|F(\lambda_n)|^2,
\qquad F\in e^gPW_{\pi/L}.}
\tag{13}
\]

Indeed, write \(F=e^gh\), use \(\int|h|^2=L\sum|h(\lambda_n)|^2\), and substitute (12). The kernel diagonal is \(K(\lambda_n,\lambda_n)=1/d_n\). Thus prescribed positive integral masses are achieved exactly, not by rounding a quadrature rule.

### Gap, spin, and growth

Take symmetric masses

\[
d_n=\left\lceil e^{2\pi\sqrt a\,|\lambda_n|}\right\rceil,
\qquad d_n=d_{-n-1},
\tag{14}
\]

so \(g\) is even. Tensor two copies and put

\[
E_{mn}=\frac{\lambda_m^2+\lambda_n^2}{2},\qquad
J_{mn}=\frac{\lambda_m^2-\lambda_n^2}{2}.
\tag{15}
\]

Its positive atomic weights are \(d_md_n\). Momentum signs can be folded and coincident weight pairs merged; the resulting physical multiplicities are still positive integers. This construction has:

* \(E_{mn}\ge L^2/4\), so its shifted gap can be chosen arbitrarily large.
* \(J_{mn}\in\mathbb Z\) whenever \(L^2\in\mathbb Z\), because \((m-n)(m+n+1)\) is even.
* Local finiteness and thermal convergence at every positive temperature.
* The exact cumulative exponential type

    \[
    \lim_{R\to\infty}\frac1R
    \log\!\sum_{E_{mn}\le R^2}d_md_n=4\pi\sqrt a.
    \tag{16}
    \]

For the upper bound in (16), \(|\lambda_m|+|\lambda_n|\le2R\), and the number of nodes is polynomial in \(R\). For the lower bound, choose both positive coordinates within \(L\) below \(R\). Their product weight has logarithm \(4\pi\sqrt a R-O_{a,L}(1)\). This matches the required primary momentum growth, although it does not match the full modular identity or its vacuum coefficient.

The finite-annihilator theorem proves that no change of the positive weights on this fixed lattice support, including a different entire gauge, can turn it into an admissible modular spectrum with just (2). Thus (13) is a useful exact sampling construction and an explicit failed modular seed, not a candidate lower bound.

## Finite polar form

A finite imaginary source is not in itself an obstruction to an abstract de Branges metric. Let \(\mathcal H\) be such a space. For \(u>0\), add the Hermitian form

\[
q_u(F,G)=b\{F(iu)\overline{G(-iu)}+F(-iu)\overline{G(iu)}\},
\qquad b\in\mathbb R.
\tag{17}
\]

The cross evaluation is essential. For \(B_w(z)=(z-\bar w)/(z-w)\),

\[
B_w(iu)\overline{B_w(-iu)}=1.
\]

Hence (17) preserves the zero-moving isometry axiom whenever the transformed functions are defined, as well as the conjugation axiom. At a coincident zero \(w=\pm iu\), the same identity follows by its removable limit. Each pair has rank at most two and at most one negative direction. A finite sum gives an almost-Pontryagin metric; nondegeneracy reduces to the finite evaluation Gram condition \(\det(I+GC)\ne0\). The relevant indefinite de Branges axioms and point-evaluation perturbation framework are stated in [Kaltenbäck–Woracek, Sections 1–2](https://haraldworacek.github.io/homepage/Downloads/JournalPapers/2003/22.pdf). Equation (17) is the direct imaginary-pair deduction used here.

For the lattice gauge (12), the replacement

\[
g(z)\longmapsto g(z)-M\cos^2(\pi z/L)
\tag{18}
\]

leaves every real sampling weight unchanged. At \(iu\), however, it multiplies the evaluation kernel diagonal by \(e^{-2M\cosh^2(\pi u/L)}\). The Gram matrix of any fixed finite imaginary evaluation set therefore tends to zero. Choosing \(M\) with \(\|G\|\,\|C\|<1\) makes its prescribed finite polar form a small perturbation of a positive Hilbert metric.

The complete two-variable source (2) can similarly be added as one finite-rank Hermitian form on the tensor sampling space. Tensoring two separately polar-perturbed chiral metrics would introduce additional vacuum–continuum cross terms and would not represent the stipulated single quartet.

This metric construction does not move the lattice nodes or establish (4). In particular, the real-entire gauge and (18) can have very large growth away from the real axis. The physical Gaussian test family need not belong to the gauged Paley–Wiener space, and its ordinary Fourier transform need not preserve that space. A conjugated Fourier operator would change the modular transformation being required. The exact obstruction above applies independently of these abstract metric choices.

## Literature interface

The literature does not currently supply a transfer from these sampling facts to the target spectrum:

* The positive-definite theorem of [Chung–Kim](https://www.jstage.jst.go.jp/article/kyotoms1969/31/5/31_5_829/_article) concerns infra-exponentially tempered measures. The exponential-growth setting is instead covered by the Fourier ultra-hyperfunction representation theorem of [Yoshino–Suwa](https://doi.org/10.1080/17476930500483240). Neither representation theorem enforces a discrete support, integer masses, or selfduality with the specified polar defect.
* [Vedana, Theorems 1–2](https://arxiv.org/html/2608.10121v1#S2), permits exponentially growing Fourier coefficients and finite-strip complex poles, but its real measure side is still strongly tempered. The desired selfdual measure has exponential growth on both sides. Its classification therefore does not directly produce the required spectrum.
* The usual canonical-system inverse theorem uses a Poisson-finite Herglotz spectral measure; see [Romanov, Section 9](https://arxiv.org/pdf/1408.6022). Multiplication of \(\mathscr E\) by a real-entire gauge changes the normalization of sampling kernels while leaving \(\mathscr E^*/\mathscr E\) unchanged. The raw masses in (13) must not be identified with a new Herglotz measure without checking that normalization.
* Weakly holomorphic chiral partition functions, such as the formal extremal functions described by [Ono–Rolen](https://arxiv.org/abs/1807.00444), furnish useful one-variable modular series. A tensor square also produces chiral primary terms with the opposite weight zero. These violate the uncensored support condition and are not removed by the unit vacuum normalization.

The concrete remaining direction is a nonlattice sampling phase with no finite trigonometric annihilator, together with ordinary Fourier covariance on the translated Gaussian family (4). The integer weights and finite polar metric can be treated separately as above, but a theorem coupling them to that covariance is missing. No general de Branges or nonlattice construction is excluded by the present theorem.

No heavy numerical process or repeated certificate was run for this note.
