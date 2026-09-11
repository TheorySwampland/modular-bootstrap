# Infinite completion obstruction

This note tests completion by a smooth function of \(j,\bar j\), a rational or algebraic function of two independent \(j\) variables, and a convergent infinite holomorphic block expansion. The conclusion is an exact obstruction at every fixed \(c>1\): the unique Virasoro vacuum and absence of nontrivial chiral primary force an infinite-dimensional separate left modular orbit. They also prevent the partition function from descending to an ordinary \(C^\infty\) function of the coarse coordinate \(j\) near \(j=1728\).

These statements exclude several proposed completion mechanisms without a coefficient search. In addition, no nonzero, pointwise convergent, nonnegative weighted sum of vacuum modular images can be modular invariant. They do not exclude a general infinite-dimensional modular completion, produce an eligible candidate, or establish Conjecture C. The original finite block obstruction is in [the construction note](construction-route.md); the present argument does not require a discrete character expansion for each transformed block.

## Spectral analytic domain

Fix \(c>1\), put \(a_0=(c-1)/24\), and use \(q=e^{2\pi i\tau}\). The relevant characters are

\[
\chi_{\mathrm{vac}}(\tau)
=\frac{q^{-a_0}(1-q)}{\eta(\tau)},
\qquad
\chi_h(\tau)=\frac{q^{h-a_0}}{\eta(\tau)}
\quad(h>0).
\]

Assume the exact spectrum has the form

\[
Z(\tau,\bar\tau)
=|\chi_{\mathrm{vac}}(\tau)|^2
+\sum_\alpha d_\alpha
\chi_{h_\alpha}(\tau)
\overline{\chi_{\bar h_\alpha}(\tau)},
\qquad
d_\alpha>0,\quad h_\alpha,\bar h_\alpha>0,
\]

and converges at every positive imaginary temperature. The physical class further requires integer multiplicities, discrete local finiteness, integral spin, and full modular invariance. The analytic conclusions below use positivity and convergence, together with the displayed vacuum and strict nonchiral support; integrality is not needed.

Use an independent upper half plane variable \(\sigma\), with physical restriction \(\sigma=-\bar\tau\), and define

\[
\mathcal Z(\tau,\sigma)
=\chi_{\mathrm{vac}}(\tau)\chi_{\mathrm{vac}}(\sigma)
+\sum_\alpha d_\alpha
\chi_{h_\alpha}(\tau)\chi_{\bar h_\alpha}(\sigma).
\tag{1}
\]

**Lemma 1.** Equation (1) is a normally convergent holomorphic function on all of \(\mathbb H\times\mathbb H\).

**Proof.** On a compact subset of the product, let \(y_0>0\) be a common lower bound for both imaginary parts. The eta denominators and the factors arising from the fixed exponent \(a_0\) are uniformly bounded there. Each primary term is consequently bounded by a constant times

\[
d_\alpha
e^{-2\pi(\operatorname{Im}\tau\,h_\alpha+
\operatorname{Im}\sigma\,\bar h_\alpha)}
\leq
d_\alpha e^{-2\pi y_0(h_\alpha+\bar h_\alpha)}.
\]

The last series is finite by the positive thermal trace. The Weierstrass criterion proves normal convergence. \(\square\)

In particular, the analytic domain forced by a positive spectrum is larger than a neighborhood of the physical slice. A formula that is smooth for \(\sigma=-\bar\tau\) can still fail this necessary condition.

## Vacuum projection

**Lemma 2.** Locally uniformly for \(\tau\in\mathbb H\),

\[
\lim_{Y\to\infty}
e^{-\pi cY/12}\mathcal Z(\tau,iY)
=\chi_{\mathrm{vac}}(\tau).
\tag{2}
\]

There is no uniform lower bound on \(\bar h_\alpha\) in this assertion.

**Proof.** The eta product gives

\[
e^{-\pi cY/12}\chi_{\mathrm{vac}}(iY)
=\prod_{n=2}^{\infty}(1-e^{-2\pi nY})^{-1}
\longrightarrow 1,
\]

and, for \(\bar h>0\),

\[
e^{-\pi cY/12}\chi_{\bar h}(iY)
=e^{-2\pi Y\bar h}
\prod_{n=1}^{\infty}(1-e^{-2\pi nY})^{-1}
\longrightarrow 0.
\]

Fix \(Y_0>0\), and restrict \(\tau\) to a compact set whose imaginary part is at least \(y_0>0\). For \(Y\geq Y_0\), the absolute primary contribution is bounded by a constant times

\[
d_\alpha e^{-2\pi y_0h_\alpha-2\pi Y_0\bar h_\alpha}.
\]

This is summable by Lemma 1. Dominated convergence, applied also to the supremum over that compact set, proves (2). \(\square\)

**Corollary 2.1.** Such a partition function cannot satisfy separate left \(S\) invariance,

\[
\mathcal Z(-1/\tau,\sigma)=\mathcal Z(\tau,\sigma).
\tag{3}
\]

Indeed, (2) would imply \(\chi_{\mathrm{vac}}(-1/\tau)=\chi_{\mathrm{vac}}(\tau)\). The eta product and \(\eta(-1/\tau)=\sqrt{-i\tau}\eta(\tau)\) instead give, as \(t\to\infty\),

\[
\chi_{\mathrm{vac}}(it)\sim e^{\pi ct/12},
\qquad
\chi_{\mathrm{vac}}(i/t)
\sim 2\pi t^{-3/2}e^{\pi t/12}.
\tag{4}
\]

Their exponential rates differ because \(c>1\). The eta product and modular transformation are recorded in [DLMF 23.17.8](https://dlmf.nist.gov/23.17.E8) and [DLMF 23.18.5–6](https://dlmf.nist.gov/23.18#E5); DLMF uses the nome \(e^{\pi i\tau}\), whereas this note uses \(q=e^{2\pi i\tau}\).

Full physical \(S\) invariance only requires the simultaneous transformation \((\tau,\sigma)\mapsto(-1/\tau,-1/\sigma)\). Equation (3) is an additional property, not an axiom of the original class.

## Infinite separate modular orbit

The next argument was independently derived by the lead and checked here. It strengthens the transformed-vacuum asymptotic obstruction by avoiding any assumption about character expansions of the other functions in an orbit.

**Proposition 3.** For every \(c>1\), the functions

\[
f_n(\tau)=
\chi_{\mathrm{vac}}\!\left(-\frac1{\tau+n}\right),
\qquad n\in\mathbb Z,
\tag{5}
\]

are linearly independent over \(\mathbb C\).

**Proof.** Suppose a finite relation \(\sum_{m\in I}A_mf_m=0\) holds. Fix \(n\in I\) and set \(\tau=-n+it\), where \(t\downarrow0\). The distinguished term obeys

\[
f_n(-n+it)=\chi_{\mathrm{vac}}(i/t)
\sim e^{\pi c/(12t)}.
\tag{6}
\]

For \(m\neq n\), write \(k=m-n\neq0\). Directly from the character formula,

\[
f_m(\tau)=
\frac{
\exp\!\left(\frac{2\pi ia_0}{\tau+m}\right)
\left(1-\exp\!\left[-\frac{2\pi i}{\tau+m}\right]\right)
}{
\eta\!\left(-\frac1{\tau+m}\right)
}.
\tag{7}
\]

The numerator is bounded as \(\tau+m=k+it\to k\neq0\). The eta transformation gives

\[
\eta\!\left(-\frac1{\tau+m}\right)
=\sqrt{-i(\tau+m)}\,e^{\pi im/12}\eta(\tau).
\]

Since \(|\tau+m|\) stays away from zero and

\[
|\eta(-n+it)|^{-1}
=|\eta(it)|^{-1}
\sim \sqrt t\,e^{\pi/(12t)},
\]

we have

\[
|f_m(-n+it)|
=O_{c,m,n}\!\left(\sqrt t\,e^{\pi/(12t)}\right)
\quad(m\neq n).
\tag{8}
\]

After division by (6), every other term tends to zero. Thus \(A_n=0\). Repeating for the finitely many \(n\in I\) proves independence. \(\square\)

**Corollary 3.1.** For any spectrum satisfying the assumptions of Lemma 1, the holomorphic functions

\[
\mathcal Z_n(\tau,\sigma)
=\mathcal Z\!\left(-\frac1{\tau+n},\sigma\right),
\qquad n\in\mathbb Z,
\tag{9}
\]

are linearly independent. In particular, the separate left modular orbit of \(\mathcal Z\) spans an infinite-dimensional space.

**Proof.** Apply the right vacuum projection (2) to any finite constant-coefficient relation among the functions (9). It would give the corresponding relation among (5), contradicting Proposition 3. \(\square\)

This is a necessary structural property of an infinite block completion. Increasing the number of terms while keeping their separate modular orbit in a fixed finite-dimensional space cannot evade the obstruction.

## Meromorphic and algebraic function of \(j\)

We use two standard geometric facts: \(j:\mathbb H\to\mathbb C\) is surjective, and the quotient near the order-two elliptic point \(i\) has a local coordinate proportional to the square of a coordinate upstairs. These are given in Milne, *Modular Functions and Modular Forms*, version 1.31 (22 March 2017), printed pages 36 and 49, especially Proposition 4.3 and Remark 4.4. The normalization is \(j(i)=1728\). See the [author PDF](https://www.jmilne.org/math/CourseNotes/MF.pdf) and [version record](https://www.jmilne.org/math/CourseNotes/mf.html).

**Proposition 4.** No \(\mathcal Z\) satisfying Lemma 1 and Lemma 2 is a globally single-valued meromorphic function of \(j(\tau),j(\sigma)\).

More precisely, suppose a globally single-valued meromorphic function \(G(z,w)\) on \(\mathbb C^2\) has a well-defined meromorphic pullback to \(\mathbb H^2\), and the physical partition function agrees on a nonempty open physical patch with

\[
G(j(\tau),\overline{j(\tau)}).
\tag{10}
\]

Then this is impossible.

**Proof.** On a physical patch avoiding the polar set, the meromorphic pullback \(G(j(\tau),j(\sigma))\) agrees with \(\mathcal Z\) on \(\sigma=-\bar\tau\). This is a uniqueness set for holomorphic functions of the two independent variables: write \(\tau=x+iy,\sigma=-x+iy\), complexify \(x,y\), and apply the one-variable identity theorem successively. Thus the two meromorphic functions agree on \(\mathbb H^2\). All pullback poles must be removable because \(\mathcal Z\) is holomorphic. Single-valuedness and \(j(-1/\tau)=j(\tau)\) now give (3), contradicting Corollary 2.1. \(\square\)

Consequently, an entire function \(G\), including an infinite series normally convergent on \(\mathbb C^2\), cannot give the required partition function. The same conclusion holds for a normally convergent series of holomorphic functions on \(\mathbb H^2\) whose sum is separately \(S\) invariant. This last statement requires neither a global \(j\) representation nor algebraicity.

**Proposition 5.** No \(\mathcal Z\) satisfying Lemma 1 and Lemma 2 is algebraic over \(\mathbb C(j(\tau),j(\sigma))\).

**Proof.** Suppose

\[
P(j(\tau),j(\sigma),\mathcal Z(\tau,\sigma))=0
\tag{11}
\]

for a nonzero polynomial of degree \(D\) in its last variable with coefficients rational in the first two. Its pullback is still a nonzero polynomial over the common field \(\operatorname{Mer}(\mathbb H^2)\), since the two \(j\) variables range independently over \(\mathbb C^2\).

Every function \(\mathcal Z_n\) in (9) is an element of that field and solves the same equation (11), since \(j(-1/(\tau+n))=j(\tau)\). A degree-\(D\) polynomial over a field has at most \(D\) distinct roots in that field. This contradicts the infinite family of linearly independent functions in Corollary 3.1. \(\square\)

The proof covers finite algebraic branch extensions, even when branching at elliptic values prevents an ordinary smooth representation in the coarse \(j\) coordinate. A more general completion with finite branch monodromy is excluded whenever that hypothesis actually guarantees finitely many analytic branches of the separate left orbit at a common generic point. “A function of \(j,\bar j\)” alone does not guarantee this: its complexification can have an infinite branch orbit.

### Denominator test

For \(A>0\),

\[
R(\tau,\bar\tau)=\frac1{|j(\tau)|^2+A}
\tag{12}
\]

is smooth on the entire physical upper half plane and decays at the cusp. Nevertheless, its complexification

\[
\mathcal R(\tau,\sigma)
=\frac1{j(\tau)j(\sigma)+A}
\tag{13}
\]

has poles inside \(\mathbb H^2\). Choose a nonzero generic \(z\) such that neither \(z\) nor \(-A/z\) is an elliptic critical value, and use surjectivity to choose \(\tau,\sigma\) with \(j(\tau)=z\), \(j(\sigma)=-A/z\). The denominator vanishes there and its gradient is nonzero. Equation (13) has a genuine simple pole.

Thus (12) cannot itself be an eligible spectral partition function, or be added as a nonzero correction to a product-domain holomorphic partition function without a further correction canceling those poles. Exact cancellation returns a holomorphic function still subject to Proposition 4 if the resulting formula remains single-valued in the independent \(j\) variables.

Likewise, \(1/j(\tau)\) has poles over \(j=0\), and an inverse-\(j\) expansion valid only sufficiently far into the cusp does not establish convergence on all of \(\mathbb H^2\). A positive integer cusp expansion, if one could arrange it formally, would not remove this analytic requirement.

## Smooth coarse coordinate obstruction

There is a stronger local obstruction for the broad proposal to choose an ordinary smooth function on the \(j\) plane and then pull it back.

**Proposition 6.** Suppose the physical partition function satisfies the spectral hypotheses of Lemma 1 and Lemma 2. It cannot have the form

\[
Z(\tau,\bar\tau)=G(j(\tau),\overline{j(\tau)})
\tag{14}
\]

near \(\tau=i\), with \(G\) an ordinary \(C^\infty\) function of the two real coordinates on a neighborhood of \(1728\in\mathbb C\).

**Proof.** Choose a holomorphic local coordinate \(u=u(\tau)\) at \(i\) such that

\[
j(\tau)-1728=u^2,
\qquad
u(-1/\tau)=-u(\tau).
\]

For the independent variable choose

\[
v(\sigma)=\overline{u(-\bar\sigma)}.
\]

It is holomorphic near \(i\), satisfies \(j(\sigma)-1728=v^2\), and on the physical slice satisfies \(v=\bar u\). By Lemma 1, the actual complexified partition function has a convergent power series

\[
H(u,v)=\sum_{p,q\geq0}b_{pq}u^pv^q.
\tag{15}
\]

For every \(N\), the smooth Taylor theorem for \(G\) gives

\[
G(1728+u^2,1728+\bar u^2)
=
\sum_{p+q\leq N}a_{pq}u^{2p}\bar u^{2q}
+o(|u|^{2N}).
\tag{16}
\]

Comparing this with the real analytic series \(H(u,\bar u)\) shows that every coefficient \(b_{pq}\) with \(p\) or \(q\) odd vanishes. To see that this comparison does not assume analyticity of \(G\), fix any coefficient, choose \(2N\) larger than its total degree, and compare the unique Taylor polynomial of the real analytic function through that degree. A flat remainder contributes no coefficient.

Thus \(H(-u,v)=H(u,v)\), giving separate left \(S\) invariance near \((i,i)\). Both sides are globally holomorphic on \(\mathbb H^2\); the identity theorem extends this equality to (3). Corollary 2.1 gives the contradiction. \(\square\)

Ordinary smoothness in the coarse coordinate is stronger than smoothness of a physical modular invariant on \(\mathbb H\). For example, in these local coordinates the invariant term

\[
u\bar u=|j(\tau)-1728|
\]

is real analytic in \(\tau,\bar\tau\) near \(i\) and invariant under the simultaneous sign change \(u,\bar u\mapsto-u,-\bar u\). As a function on the coarse \(j\) plane, it is not differentiable at \(1728\). Such behavior introduces no singularity in the physical upper half plane.

For an actual modular partition function, simultaneous \(S\) invariance makes \(b_{pq}=0\) whenever \(p+q\) is odd. Proposition 6 says that at least one coefficient with both \(p\) and \(q\) odd must be nonzero. No bound on the first such total degree is established here.

The strict nonchiral hypothesis matters. If a right vacuum sector contains additional left chiral characters, projection (2) yields their full sum, and that sum can transform in a finite-dimensional modular space. Such spectra are outside the class in the entry document.

## Positive vacuum orbit sum

The orbit condition in Corollary 3.1 suggests using infinitely many vacuum modular images directly. The simplest positive average already diverges.

**Proposition 7.** At every fixed \(\tau\in\mathbb H\) and \(c>1\), the unweighted nonnegative series

\[
\sum_{\gamma\in\Gamma_\infty\backslash\operatorname{PSL}_2(\mathbb Z)}
|\chi_{\mathrm{vac}}(\gamma\tau)|^2
\tag{17}
\]

diverges. Here \(\Gamma_\infty=\langle T\rangle\); the summand is well defined on left cosets because the vacuum character has a unit-modulus \(T\) multiplier.

**Proof.** Left cosets are distinguished by their primitive lower row up to an overall sign. Restrict to rows \((p,d)\), with \(p\) prime and \(1\leq d\leq p-1\). Choose the upper-left entry \(a\in\{1,\ldots,p-1\}\) satisfying \(ad\equiv1\pmod p\), and set \(b=(ad-1)/p\). Then

\[
\gamma\tau=\frac{a\tau+b}{p\tau+d}
=\frac ap-\frac1{p(p\tau+d)}.
\tag{18}
\]

As \(d\) varies, inversion modulo \(p\) permutes the nonzero residues. For all sufficiently large primes, at least \(p/3\) choices have \(a/p\in[1/4,3/4]\). On these choices the second term in (18) has magnitude at most \(1/(p^2\operatorname{Im}\tau)\), so

\[
|1-e^{2\pi i\gamma\tau}|^2\geq C_0>0
\]

for all sufficiently large \(p\), uniformly in the selected \(d\).

The modulus of the eta transformation gives

\[
|\eta(\gamma\tau)|^2
=|p\tau+d|\,|\eta(\tau)|^2
\leq p(|\tau|+1)|\eta(\tau)|^2.
\]

Also, because \(c>1\) and \(\operatorname{Im}(\gamma\tau)>0\),

\[
|e^{2\pi i\gamma\tau}|^{-(c-1)/12}\geq1.
\]

The character formula therefore yields

\[
|\chi_{\mathrm{vac}}(\gamma\tau)|^2
\geq\frac{C_\tau}{p}
\]

for every selected row. Each sufficiently large prime contributes at least \(C_\tau/3\). There are infinitely many primes, proving divergence of the nonnegative subseries and hence of (17). \(\square\)

This is an obstruction to the unweighted positive orbit average only. It does not rule out a different invariant seed or a regularized construction. Any such construction would still have to establish a complete, positive integer, locally finite spectrum with strict \(h,\bar h>0\); none is supplied by the divergent series.

### Nonnegative weighted sum

A uniform cusp estimate strengthens Proposition 7 to arbitrary fixed nonnegative weights. The lead derived this strengthening; the bounds and the coset reindexing were independently checked here.

**Proposition 8.** Let \(c>1\), and assign a fixed finite real number \(w_\gamma\geq0\) to each left coset \(\gamma\in\Gamma_\infty\backslash\operatorname{PSL}_2(\mathbb Z)\). Suppose

\[
F_w(\tau)=\sum_\gamma
w_\gamma|\chi_{\mathrm{vac}}(\gamma\tau)|^2
\tag{19}
\]

converges at every \(\tau\in\mathbb H\) and is invariant under \(\operatorname{PSL}_2(\mathbb Z)\). Then every \(w_\gamma\) is zero.

**Proof.** Write the identity coset as \(e\). Every other left coset has a representative

\[
\gamma=
\begin{pmatrix}a&b\\k&d\end{pmatrix},
\qquad
k\geq1,\quad \gcd(k,d)=1,\quad0\leq a<k.
\]

For \(y\geq1\), strip the common eta denominator by setting

\[
B_\gamma(y)
=|\eta(iy)|^2|\chi_{\mathrm{vac}}(\gamma iy)|^2
=
\frac{
e^{4\pi a_0\operatorname{Im}(\gamma iy)}
|1-e^{2\pi i\gamma iy}|^2
}{|kiy+d|}.
\tag{20}
\]

We first prove a constant \(D_c<\infty\), independent of the nonidentity coset and of \(y\geq1\), such that

\[
B_\gamma(y)\leq D_c B_\gamma(1).
\tag{21}
\]

The denominator ratio obeys \(|ki+d|/|kiy+d|\leq1\), and

\[
0<\operatorname{Im}(\gamma iy)
=\frac{y}{k^2y^2+d^2}\leq1.
\]

Since \(a_0>0\), the ratio of the exponential factors in (20) is at most \(e^{4\pi a_0}\). It remains to bound the numerator ratio uniformly.

Set

\[
\omega=e^{2\pi ia/k},
\qquad
z_y=-\frac{2\pi i}{k(kiy+d)}.
\]

Then \(e^{2\pi i\gamma iy}=\omega e^{z_y}\), \(\operatorname{Re}z_y<0\), and

\[
|1-e^{z_y}|
\leq |z_y|
\leq\frac{2\pi}{k^2}.
\tag{22}
\]

The first inequality follows from \(e^z-1=z\int_0^1e^{tz}\,dt\) for \(\operatorname{Re}z\leq0\).

If \(k\geq2\), coprimality gives \(1\leq a\leq k-1\), and

\[
s=|1-\omega|
\geq2\sin(\pi/k)\geq\frac4k.
\]

Using (22) both at \(y\) and at \(1\) gives

\[
\frac{|1-\omega e^{z_y}|}{|1-\omega e^{z_1}|}
\leq
\frac{s+2\pi/k^2}{s-2\pi/k^2}
\leq
\frac{1+\pi/4}{1-\pi/4}
=R.
\tag{23}
\]

If \(k=1\), the chosen representative has \(a=0\), so \(\omega=1\). In this case

\[
z_1=-\frac{2\pi}{d^2+1}
-\frac{2\pi i d}{d^2+1},
\qquad
|z_1+\pi|=\pi.
\]

The entire function

\[
\phi(z)=
\begin{cases}
(1-e^z)/z,&z\neq0,\\
-1,&z=0
\end{cases}
\]

has no zero on the compact circle \(|z+\pi|=\pi\): the circle meets the imaginary axis only at \(0\), while the other zeros of \(1-e^z\) are \(2\pi in\), \(n\neq0\). Therefore

\[
\kappa=\min_{|z+\pi|=\pi}|\phi(z)|>0.
\]

For every integer \(d\) and \(y\geq1\),

\[
|1-e^{z_y}|
\leq|z_y|
\leq|z_1|
\leq\kappa^{-1}|1-e^{z_1}|.
\tag{24}
\]

Equations (23) and (24) prove (21) with

\[
D_c=e^{4\pi a_0}\max\{R^2,\kappa^{-2}\}.
\tag{25}
\]

Convergence of (19) at \(i\) and nonnegativity now allow (21) to be summed over all nonidentity cosets:

\[
\begin{aligned}
0
&\leq F_w(iy)-w_e|\chi_{\mathrm{vac}}(iy)|^2\\
&\leq
D_c\frac{|\eta(i)|^2}{|\eta(iy)|^2}F_w(i)
\leq
D_c e^{\pi(y-1)/6}F_w(i).
\end{aligned}
\tag{26}
\]

The last inequality follows directly from the eta product, since each factor \(1-e^{-2\pi ny}\) increases with \(y\). Since \(|\chi_{\mathrm{vac}}(iy)|^2\sim e^{\pi cy/6}\) and \(c>1\), equation (26) isolates the identity weight:

\[
\lim_{y\to\infty}e^{-\pi cy/6}F_w(iy)=w_e.
\tag{27}
\]

For any \(\delta\in\operatorname{PSL}_2(\mathbb Z)\), right multiplication by \(\delta\) permutes the left cosets. Thus

\[
F_w(\delta\tau)
=\sum_\beta
w_{\beta\delta^{-1}}
|\chi_{\mathrm{vac}}(\beta\tau)|^2.
\tag{28}
\]

Here subscripts denote left cosets; in particular the identity weight in (28) is \(w_{\Gamma_\infty\delta^{-1}}\). This reindexing is valid for the convergent nonnegative series, and the reindexed series is finite at \(i\) because \(F_w(\delta i)\) is finite. Applying (27) to (28) and using modular invariance gives

\[
w_{\Gamma_\infty\delta^{-1}}=w_e
\qquad\text{for every }\delta.
\tag{29}
\]

Every weight is therefore the same. A positive common value contradicts Proposition 7 and convergence at \(i\); a zero common value gives the zero sum. \(\square\)

This result needs no integrality or spectral expansion for \(F_w\). It excludes exactly convergent nonnegative sums of the fixed vacuum seed with constant weights. It makes no assertion about a weight depending on \(\tau\), a different seed, a signed combination, or a regularized value of a divergent series.

## Construction consequence

| Proposed mechanism | Exact obstruction | Remaining scope |
| --- | --- | --- |
| Rational function of \(j,\bar j\) with physical denominator bounded away from zero | Product-domain poles, or separate \(S\) invariance after their removal | Physical smoothness alone does not establish a spectral trace. |
| Entire or normally convergent single-valued \(j\) completion | Separate \(S\) invariance contradicts vacuum projection | An infinite number of terms does not change this invariance. |
| Algebraic branch completion in independent \(j\) variables | Finite analytic branch orbit contradicts Proposition 3 | A general infinite branch orbit remains possible. |
| Ordinary \(C^\infty\) function on the coarse \(j\) plane near \(1728\) | Local separate \(S\) invariance forced by its Taylor series | A physical real analytic invariant can have nonsmooth coarse descent. |
| Convergent nonnegative weighted vacuum orbit sum | Cusp extraction and invariance force equal weights; the resulting nonzero raw sum diverges | A different seed or regularization and its spectral coefficients require new work. |
| General infinite holomorphic block completion | Must have an infinite-dimensional separate modular orbit | No gap bound or impossibility theorem for this remaining class is proved. |

All the exclusions above hold for every \(c>1\), so none of the excluded ansätze can provide an unbounded-\(c\) counterexample sequence. The unresolved construction problem is to obtain a globally convergent infinite-orbit completion with the exact isolated vacuum and strictly nonchiral positive integer discrete spectrum, and then prove its first-primary gap exceeds \((1/12+\varepsilon)c\) along an unbounded sequence. No such candidate is established in this note.

## Source and review record

* Sources checked on 2026-09-11: Milne, version 1.31 dated 2017-03-22; NIST DLMF, version 1.2.7 released 2026-06-15. The citations above support the standard modular-function and eta identities. The obstruction arguments are written out here; no literature novelty claim is made.
* The product-domain convergence, dominated vacuum projection without a twist gap, and ordinary \(C^\infty\) coarse-coordinate argument were independently checked by a separate reviewer. All were accepted after explicitly distinguishing the independent product domain from the physical slice.
* The infinite vacuum-orbit argument was independently derived by the lead and rechecked here, including the unequal cusp exponential rates. An additional reviewer accepted it and simplified the algebraic corollary to the common-field root count used above.
* The unweighted positive orbit divergence was independently checked, including the coset enumeration, the uniform estimate along selected prime denominators, and the central-charge exponent. The claim was accepted without correction.
* The nonnegative weighted strengthening was derived by the lead and independently accepted here. The uniform bound for \(k\geq2\), the cusp coefficient extraction, and the right coset permutation were checked directly. A further reviewer checked the \(k=1\) compact-circle estimate, including \(d=0\) and \(|d|\to\infty\), and the eta-product ratio; all were accepted without correction.
* Final status: the stated obstruction lemmas and propositions are accepted within their explicit hypotheses. No eligible infinite completion or Conjecture C result is claimed.
