# Measure dual and universal real barrier

Date: 2026-10-20. Status: a universal one-point dual certificate proves a floor for the explicitly \(P\)-positive shape-measure class defined below. A separate logarithmic-potential construction supplies a continuous angular dual ansatz, without a claim of optimality or dual attainment. The established spectral upper bound remains \(\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<0.11648080\).

The subsequent [direct real-phase replacement](real-phase-relaxation.md) removes the condition \(P_\nu>0\) from the exclusion theorem by retaining exact signs and controlling only the negative real phase. Therefore the floor proved here is not a floor for that enlarged positive-measure class. The one-point dual certificate and its narrower scope remain valid.

## Universal barrier

Use the strict-measure class \(\mathcal F_K\) from [upper-measure.md](upper-measure.md). Its defining conditions include a positive shape measure \(\nu\) of mass \(N>0\), a vacuum root \(v>1/2\), stationarity \(\int f_v\,d\nu=b_v\), and mixed-real positivity \(P_\nu(z)>0\) on \([0,1]\). Write

\[
s=v(1-v),\qquad j=256(1-s)^3/s^2,\qquad
f_v(a)=\frac{(2+s)j}{1-s}\operatorname{Re}\frac1{a-j}-1,
\]

\[
b_v=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2},
\qquad a=J+iB,\quad B>0.
\tag{1}
\]

For the single-shape real polynomial,

\[
H_a(s)=\frac{s^4}{256^2}|j(s)-a|^2,
\qquad \frac{j'(s)}{j(s)}=-\frac{s+2}{s(1-s)}.
\]

Consequently the following identity is exact:

\[
\partial_s\log H_a(s)=\frac{6+2f_v(a)}s.
\tag{2}
\]

Let \(p_z(a)\) denote the mixed-real kernel, so

\[
P_\nu(z)=1+\int p_z(a)\,d\nu(a),\qquad
p_z(a)=-72-12(1-z)(1-2z)\partial_s\log H_a(z(1-z)).
\]

At the reflected point \(z=1-v\), equation (2) gives

\[
-p_{1-v}(a)=A_vf_v(a)+B_v,
\qquad
A_v=\frac{24(2v-1)}{1-v}>0,
\quad B_v=\frac{72v}{1-v}>0.
\tag{3}
\]

Integrating and using stationarity therefore yields

\[
\boxed{P_\nu(1-v)=
\frac{2-3v+\pi^2/[2K(v)^2]-72vN}{1-v}.}
\tag{4}
\]

This identity uses neither an angular estimate nor any restriction on the shape rectangle. In particular, even the relaxed condition \(P_\nu(1-v)\ge0\) requires

\[
72vN\le 2-3v+\frac{\pi^2}{2K(v)^2}.
\tag{5}
\]

For strict positivity the inequality is strict. If the real margin is \(P_\nu\ge p>0\), the stronger right side is \(2-3v+\pi^2/[2K(v)^2]-p(1-v)\).

Define \(v_{\rm real}\) by

\[
3v_{\rm real}-2=\frac{\pi^2}{2K(v_{\rm real})^2}.
\tag{6}
\]

The left side minus the right side is strictly increasing on \((1/2,1)\): \(K(v)\) is strictly increasing, as follows directly from its positive integral representation. The difference is negative at \(v=2/3\) and tends to \(1\) as \(v\uparrow1\). Thus (6) has exactly one root. Since \(N>0\), equation (5) excludes every \(v\ge v_{\rm real}\), including equality.

The reflected coefficient

\[
\mu(v)=\frac1{12}\left[1+\frac{K(1-v)^2}{K(v)^2}\right]
\]

is strictly decreasing, so every strictly feasible positive-shape measure obeys

\[
\boxed{\mu(v)>\mu_{\rm real}:=\mu(v_{\rm real})>0.11491034.}
\tag{7}
\]

For the variational infimum this implies \(\inf_{\mathcal F_K}\mu(v)\ge\mu_{\rm real}\). A limit of strict candidates may approach the floor, so no strict inequality for the infimum or attainment claim is made. The same floor applies to the union over all allowed compact shape rectangles and to limits of such candidates.

### Exact dual witness

The relaxed real inequality is \(\int[-p_{1-v}]\,d\nu\le1\). Give it dual weight \(\beta=1/A_v\), and give every angular and other real constraint weight zero. Its pointwise pricing gap is the positive constant

\[
Q_v(a)=\beta[-p_{1-v}(a)]-f_v(a)
=\frac{B_v}{A_v}=\frac{3v}{2v-1}>0.
\tag{8}
\]

This is a globally valid certificate for every \(J\in\mathbb R\), \(B>0\). Its cost is \(1/A_v\). At \(v\ge v_{\rm real}\), equation (6) and monotonicity give \(b_v\ge1/A_v\), whereas integrating (8) against a nonzero positive measure gives \(b_v+(B_v/A_v)N\le1/A_v\). This contradiction is the dual form of (5). It supplies an explicit infeasibility range for the continuous measure problem; no finite shape grid or pricing optimizer is involved.

### Interval certificate

The new standalone [scalar certificate](measure-dual-real-barrier.py) and its [record](measure-dual-real-barrier.json) certify

\[
\begin{aligned}
0.9073695540971772063950773056703235947875
&<v_{\rm real}\\
&<0.9073695540971772063950773056703235947876,
\end{aligned}
\]

\[
\begin{aligned}
0.11491034167269644588995227176735269770
&<\mu_{\rm real}\\
&<0.11491034167269644588995227176735269772.
\end{aligned}
\tag{9}
\]

It uses 256-bit Arb arithmetic and 24 arithmetic/geometric iterations, with the last geometric and arithmetic iterates enclosing the AGM. The root equation is evaluated as \(3v-2-2\operatorname{AGM}(1,\sqrt{1-v})^2=0\), so \(\pi\) cancels. The rational endpoints have certified opposite signs. The root bracket is then propagated through the reflected AGM ratio. Reproduction requires only

```sh
uv run --with python-flint python research/integral-modular-extremal-gap/work/measure-dual-real-barrier.py
```

No earlier multiplier certificate or domain cover is replayed. This is a **method floor**, not a lower bound on \(\gamma_{\mathbb Z}\) or \(\gamma_{\mathbb R}\). It establishes no spectrum. It applies specifically to the stationarity and mixed-real positivity conditions in the stated positive-measure class. Enlarging an angular dictionary cannot cross it; a different sufficient real condition or a different functional class may do so.

## Continuous angular dual

The remaining question is how much the angular constraints raise the method floor. The exact potential construction and its proof are recorded separately in [measure-dual-potential.md](measure-dual-potential.md). The following formulation states what a further certificate would have to establish.

At fixed \(v\), set \(h_y(a)=G_a(y)-48\). Write the affine real-vacuum gap as

\[
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)=d_{v,z}+\int k_{v,z}(a)\,d\nu(a).
\]

Dropping strict margins gives the relaxed inequalities

\[
\int h_y\,d\nu\le2,\qquad
\int(-p_z)\,d\nu\le1,\qquad
\int(-k_{v,z})\,d\nu\le d_{v,z}.
\tag{10}
\]

For nonnegative dual measures \(\lambda,\beta,\chi\), a finite continuous pricing gap

\[
Q(a)=\int h_y(a)\,d\lambda(y)
+\int[-p_z(a)]\,d\beta(z)
+\int[-k_{v,z}(a)]\,d\chi(z)-f_v(a)\ge0
\tag{11}
\]

implies

\[
b_v\le2\lambda(Y)+\beta([0,1])+
\int d_{v,z}\,d\chi(z).
\tag{12}
\]

Thus a cost below \(b_v\) certifies infeasibility at this fixed \(v\). The identities above supply one exact member of this dual cone. No strong-duality theorem is needed for such a witness.

For an interior angular point, put \(q=r^2e^{2i\theta}\), \(x=\cos\theta\), \(c_y=(1+r)^2/[r(1-x)]\), \(w_y=j(q)\), and \(u_y=j(r^2)\in\mathbb R\). The angular kernel decomposes exactly as

\[
G_a(y)=c_y\left[
\log|a-w_y|+\log|a-\bar w_y|-2\log|a-u_y|
+2\log\frac{|D(q)|}{D(r^2)}\right].
\tag{13}
\]

All real, stationary, and mass pricing terms are harmonic in \(a\) throughout the upper half-plane. Therefore

\[
Q=H+U_\sigma,\qquad
U_\sigma(a)=\int\log|a-w|\,d\sigma(w),\qquad
\Delta Q=2\pi\sigma\ge0,
\tag{14}
\]

where \(H\) is harmonic and \(\sigma\) is the positive weighted pushforward of the angular dual measure by the folded map \(j(q)\mapsto\operatorname{Re}j(q)+i|\operatorname{Im}j(q)|\). Each matching upper-half-plane source has weight \(c_y\,d\lambda(y)\). The reflected lower source is harmonic near the shape rectangle. This sign is essential: a nonnegative pricing gap is subharmonic.

Bounded density on finitely many regular compact angular curves, away from the singular angular normalization, gives a continuous logarithmic potential. More generally, a uniform ball-mass bound \(\sigma(B(a,t))\le Ct^\alpha\) for some \(\alpha>0\) suffices. Nonatomicity alone does not suffice. For continuous \(Q\), if \(S=K\cap\operatorname{supp}\sigma\), the exact global verification is

\[
Q\ge0\text{ on }K\quad\Longleftrightarrow\quad
Q\ge0\text{ on }\partial K\cup S.
\tag{15}
\]

The harmonic minimum principle applies on each component of \(K^\circ\setminus S\). Checking only the outer rectangle is insufficient. With \(-\Delta g_K=2\pi\delta\) and zero Dirichlet boundary values, the equivalent Green-potential condition is

\[
Q=h_\partial-\int g_K(\cdot,w)\,d\sigma(w)\ge0.
\tag{16}
\]

These standard potential identities use the \(+\log|a-w|\) sign convention; [Saff's potential-theory survey, Sections 1–3](https://arxiv.org/pdf/1010.3760), uses the opposite sign for logarithmic energy. The specialized dual formulas here follow directly from (13).

The source cannot be made arbitrarily concentrated at fixed weight and bounded pricing gap. If \(Q\ge0\), \(Q\le M\) on a circle of radius \(R\) contained in \(K^\circ\), and the circle is centered at \(a_0\), Poisson–Jensen gives

\[
\sigma(B(a_0,\epsilon))\le\frac{M}{\log(R/\epsilon)}.
\tag{17}
\]

This explains why replacing an inadmissible positive grid-dual atom by an arbitrarily short smooth arc does not automatically produce a valid certificate.

## Circle construction

Choose a disk \(|w-a_0|\le R\) with \(R<\operatorname{Im}a_0\), inside an admissible regular inverse branch \(q=\chi(w)\) of \(j\). Its inverse image must lie in an allowed angular domain. For \(w_\phi=a_0+Re^{i\phi}\), write \(q_\phi=\chi(w_\phi)\), \(r_\phi=\sqrt{|q_\phi|}\), and choose a continuous angular chart with \(q_\phi=r_\phi^2e^{2i\theta_\phi}\). Define

\[
c_\phi=\frac{(1+r_\phi)^2}{r_\phi(1-\cos\theta_\phi)},\qquad
u_\phi=j(|q_\phi|),\qquad
L=\left\langle c_\phi^{-1}\right\rangle,
\quad d\lambda=\frac{m}{2\pi c_\phi}\,d\phi.
\]

Here \(m\ge0\), and brackets denote uniform angular average. The integrated angular column is explicitly

\[
\begin{aligned}
A_{a_0,R}(a)={}&\log\max\{R,|a-a_0|\}+\log|a-\bar a_0|\\
&-2\langle\log|a-u_\phi|\rangle
+2\log|D(\chi(a_0))|\\
&-2\langle\log D(|q_\phi|)\rangle-48L,
\end{aligned}
\tag{18}
\]

with exact cost \(2mL\) and contribution \(mA_{a_0,R}\) to (11). The first term is the potential of uniform circle charge. The reflected circle lies below the real axis, and the remaining integrals are smooth one-dimensional integrals. Thus a finite collection of centers, radii, and nonnegative masses, together with finitely many real dual weights, gives a concrete continuous angular dual ansatz. Its pricing verification reduces to the rectangle boundary and the chosen circle arcs within it, with controlled quadrature for the smooth terms.

No choice of nonzero circle coefficients has been certified in this batch. The small exploratory [curvature/real LP](measure-dual-search.py) and [output](measure-dual-search.json) are finite-grid diagnostics only. They are not inputs to the universal real witness or evidence of the optimum.

Two structural restrictions guide further work. First, if a valid dual and a finite atomic primal measure attain equality, complementary slackness removes angular dual mass from a neighborhood of the angular zeros corresponding to each interior primal atom. The pricing gap is then harmonic near that atom. Nonnegativity and contact force a whole zero-gap component, rather than an isolated contact point. An attained atomic optimum therefore needs flat pricing regions separated by source curves, subject to the precise attainment hypotheses in the companion note. Second, at fixed relative strength tolerance \(\epsilon>0\), the robust kernel \(h+\epsilon|h|\) adds positive Laplacian sources along zero levels of \(h\). Integrating these can fill a two-dimensional region. Equation (15) with only the original circle sources applies to the exact \(\epsilon=0\) relaxation, and must not be transferred unchanged to a fixed strength box.

The concrete conclusion of this batch is the universal floor (7) for the stated proof class. The circle construction defines a possible next certification problem. Neither result identifies the optimal positive-shape measure or the sharp modular spectral constant.
