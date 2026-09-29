# A transverse Poisson constraint on integer-spin positivity

Date: 2026-09-29. Starting revision: `627d6ae`. The unit's [entry](../../ENTRY.md) and [precise problem](../../input/problem.md) were reread. This note proves a necessary Gaussian bound for every sufficiently decaying seed that vanishes on integer-spin hyperbolas and whose Fourier transform is nonnegative there above a finite gap. It does not assume a periodic multiplier, finite harmonic support, or positive mixture coefficients. A Hardy uncertainty theorem then excludes every nonzero nonnegative seed with the stated sufficiently narrow Gaussian envelope. These are functional-family results, not a new bound on κ.

## Rotated momentum

Use the Fourier convention \(\widehat g(p,q)=\int g(p',q')e^{-2\pi i(pp'+qq')}dp'dq'\), and the physical momentum convention \(p^2=2(h-A)\), \(q^2=2(\bar h-A)\), \(A=(c-1)/24\). Rotate both the seed and its Fourier transform by

\[
u=\frac{p+q}{\sqrt2},\qquad v=\frac{p-q}{\sqrt2}.
\]

The rotation is orthogonal, so it commutes with the Fourier transform. In these coordinates,

\[
E=\frac{u^2+v^2}{2},\qquad J=uv.
\tag{1}
\]

Every real pair automatically satisfies \(E\ge|J|\). Thus an integer-spin row is the discrete set \((u,v)=(j/y,y)\), \(j\in\mathbb Z\), at any fixed nonzero real \(y\). Every label on that row has energy at least \(y^2/2\).

Let \(G\) be a real, centrally even Schwartz function on \(\mathbb R^2\), and write \(F=\widehat G\). Central evenness makes \(F\) real. Assume

\[
G(u,v)=0\quad\text{whenever }uv\in\mathbb Z,
\qquad
|G(u,v)|\le C e^{-\pi(\alpha u^2+\beta v^2)}
\tag{2}
\]

for some finite \(C\) and positive \(\alpha,\beta\). In particular \(G(0,v)=G(u,0)=0\). For a modular application, the original seed also has the separate momentum evenness, complex-vacuum continuation, and absolute spectral-swapping properties required by [the Fourier formulation](../nonlocal-angular-dual/literature/fourier-cone.md). Those extra properties are not needed for the obstruction below. On integer-spin labels the action of \(\widehat G-G\) equals \(F\) exactly.

## Exact row identity

**Lemma.** For every \(y>0\),

\[
\sum_{j\in\mathbb Z}F(j/y,y)
=y\sum_{n\in\mathbb Z}\int_{\mathbb R}G(ny,v)e^{-2\pi ivy}\,dv,
\tag{3}
\]

and both sides converge absolutely. Furthermore,

\[
\boxed{\left|\sum_{j\in\mathbb Z}F(j/y,y)\right|
\le B_{\alpha,\beta,C}(y)
:=\frac{2Cy}{\sqrt\beta}
\frac{e^{-\pi\alpha y^2}}{1-e^{-3\pi\alpha y^2}}.}
\tag{4}
\]

**Proof.** At fixed \(y\), the partial Fourier transform

\[
H_y(u)=\int_{\mathbb R}G(u,v)e^{-2\pi ivy}\,dv
\]

is Schwartz in \(u\), with one-dimensional Fourier transform \(F(\cdot,y)\). The ordinary Poisson formula on a lattice of spacing \(1/y\) gives (3), including the factor \(y\). Absolute convergence follows from the Schwartz bounds. The \(n=0\) term vanishes because \(G(0,v)=0\). For every other integer,

\[
\left|\int G(ny,v)e^{-2\pi ivy}\,dv\right|
\le\frac C{\sqrt\beta}e^{-\pi\alpha n^2y^2}.
\]

Finally \(n^2\ge1+3(n-1)\) for \(n\ge1\), so summing a geometric majorant gives (4). ∎

The same estimate holds at negative \(y\) with \(|y|\). No spectral degeneracy or modular partition function is introduced in this identity: it is an exact sampling identity for the chosen seed.

## Necessary positivity bound

**Theorem.** Suppose, for some finite \(b\ge0\),

\[
F(u,v)\ge0\quad\text{whenever }uv\in\mathbb Z,
\quad (u^2+v^2)/2\ge b.
\tag{5}
\]

Then, for every \(|y|\ge\sqrt{2b}\) with \(y\ne0\) and every integer \(j\),

\[
\boxed{0\le F(j/y,y)\le B_{\alpha,\beta,C}(|y|).}
\tag{6}
\]

In particular, the scalar coefficient must obey

\[
0\le F(0,y)=O\!\left(|y|e^{-\pi\alpha y^2}\right)
\qquad(|y|\to\infty).
\tag{7}
\]

**Proof.** Every summand in (3) belongs to the support in (5), by (1). Hence all summands are nonnegative, and each is bounded by the total sum, whose absolute value satisfies (4). ∎

Consequently a positive scalar tail with decay slower than the Gaussian in (7) forces negative action at some other integer spin at arbitrarily large energy. A negative scalar tail already violates (5). This conclusion applies to signed seeds as well as nonnegative seeds. It also applies separately at every fixed charge when \(G,C,\alpha,\beta,b\) depend arbitrarily on that charge; no parameter-uniform tail threshold is required.

There is a quantitative version even without assuming (5). If \(F(0,y)>B_{\alpha,\beta,C}(y)\), absolute convergence and (4) imply

\[
\sum_{j\in\mathbb Z}[-F(j/y,y)]_+
\ge F(0,y)-B_{\alpha,\beta,C}(y)>0.
\tag{8}
\]

Thus a positive scalar surplus supplies a lower bound for the total negative action on that integer-spin row. Every such negative label has \(E\ge y^2/2\). This estimates an ordinary sum of coefficients and makes no claim about the presence of those labels in an actual spectrum.

## Nonnegative seed with a narrow Gaussian envelope

**Theorem.** Add \(G\ge0\) and \(G\not\equiv0\) to (2). If

\[
\boxed{\alpha\beta\ge1,}
\tag{9}
\]

then (5) is impossible for every finite \(b\). In particular, no such seed gives a globally nonnegative primary functional above any finite gap, even if its complete vacuum is favorable and its spectral swapping is separately justified.

**Proof.** Let

\[
H(v)=\int_{\mathbb R}G(u,v)\,du.
\]

This is a nonzero nonnegative Schwartz function. Its Gaussian bound and Fourier transform are

\[
0\le H(v)\le\frac C{\sqrt\alpha}e^{-\pi\beta v^2},
\qquad \widehat H(y)=F(0,y).
\tag{10}
\]

Also \(H(0)=0\), because the whole seed vanishes on the axis \(v=0\). If (5) held, (7), with an enlarged constant on a compact interval, would give

\[
|\widehat H(y)|\le C'(1+|y|)e^{-\pi\alpha y^2}
\quad(y\in\mathbb R).
\tag{11}
\]

Apply the one-dimensional polynomial Hardy theorem, in the same \(2\pi\) Fourier normalization, with degree allowance one. It states that Gaussian exponents with product greater than one force the function to vanish; at product one they force a polynomial of degree at most one times the original Gaussian. The precise published result is Bonami–Demange–Jaming, Proposition 3.4, described in [the source record](source/README.md). Its hypotheses follow directly from (10)–(11), since the first bound also permits the factor \(1+|v|\).

If \(\alpha\beta>1\), this gives \(H=0\). If \(\alpha\beta=1\), it gives \(H(v)=P(v)e^{-\pi\beta v^2}\), with \(\deg P\le1\). The sharper first bound in (10) makes \(P\) bounded on the whole real line, hence constant. Then \(H(0)=0\) again gives \(H=0\). Both contradict the nonzero nonnegative seed. ∎

The nonnegativity assumption is used only to turn \(H=0\) into \(G=0\). It cannot be discarded without an additional assumption preventing cancellation in the marginal. For the isotropic envelope \(\alpha=\beta=t\), the forbidden range is \(t\ge1\). This includes arbitrary nonperiodic energy-spin dependence inside that envelope, with no bound on the degree, number of Gaussian terms, or number of sign changes in an angular representation. Signed representations whose total seed remains nonnegative are included. A temperature or shape moving with \(A\) does not escape the theorem while (9) holds at that charge.

## Scope and remaining possibility

The row constraint and negative-mass estimate are elementary consequences of Poisson summation. Only the stronger envelope theorem imports the explicitly identified polynomial Hardy result. None of these statements uses a presumed continuous modular spectrum or replaces integer spin by real-spin positivity.

The theorem leaves seeds with \(\alpha\beta<1\), seeds with slower spatial decay, and sign-changing total seeds with vanishing marginal outside its no-go scope. The exact row bound (6) still constrains the first and third classes whenever (2) holds. A successful T-null seed must control the complete joint integer-spin support while satisfying this bound; checking each fixed-spin tail separately is insufficient. The [nonperiodic-seed analysis](nonperiodic-seed/REPORT.md) applies the row theorem to unbounded angular measures with an eventual sign, without requiring (9).

No κ bound or exclusion of the target spectral class follows from these family restrictions. The imported uncertainty theorem concerns the selected Fourier seed; it does not impose an extra assumption on the spectra in the problem.

## Verification

The [verifier](verify_transverse.py) checks the exact normalization of (3), the Gaussian row bound, and the negative-mass inequality for the T-null seed \(e^{-\pi t(u^2+v^2)}\sin^4(\pi uv)\). Its Fourier transform and partial Fourier transform are finite explicit Gaussian sums, so no oscillatory quadrature is needed. The sampled rows have a positive scalar coefficient exceeding (4), while other integer-spin coefficients are negative. Both infinite sums have explicit omitted-tail bounds. [The recorded run](transverse-verification.json) passes at 180 decimal digits in six parameter-row choices. These are numerical normalization diagnostics; the general theorem is the analytic argument above.

The complete theorem, including the critical Hardy case and the imported Fourier normalization, passed [independent review](transverse-review.md).

Run from the repository root:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/signed-angular-repair/verify_transverse.py
```
