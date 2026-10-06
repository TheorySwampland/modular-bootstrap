# Prescribed vacuum and sigma monodromy

The single-valued paired sigma construction cannot supply the prescribed Virasoro vacuum with a pure remainder at any real \(a>0\). This obstruction already holds for absolutely convergent signed real coefficients, so positivity and integrality are not the first unresolved steps in this ansatz.

The conclusion allows \(G\) to be an arbitrary holomorphic function on the punctured product \((\mathbb C\setminus\Lambda)^2\), with only the paired affine invariances required for modularity. It does not assume separate lattice periodicity, descent to a compact product, extension across the lattice, finite separation rank, or a growth-order bound. In fact the proof does not need the paired invariances: single-valued dependence on the two eta-integral coordinates already forces the incompatible scalar deck law.

A finite-dimensional constant monodromy representation also cannot repair the problem. A surviving sigma-based construction must have genuinely infinite deck monodromy, or automorphy factors outside the scalar sigma-power ansatz, and must still establish the exact censored boundary conditions. No positive real or integer vacuum completion is constructed here, and no conclusion about \(\kappa_*\) follows.

## Normalization

Retain the reviewed constants and functions from [the real deformation](../real-gap-deformation/REPORT.md) and [its negative-power extension](../pure-gap-extension/REPORT.md):

\[
\begin{gathered}
\zeta=e^{\pi i/3},\qquad
\Lambda=\mathbb Z+\zeta\mathbb Z,\qquad A>0,\qquad K=\frac{2\pi}{\sqrt3},\\
z(\tau)=\mathcal U(Q),\qquad Q=e^{2\pi i\tau/6},\qquad
\mathcal U(Q)=AQ+O(Q^7),\\
z(S\tau)=1-z(\tau),\qquad z(T\tau)=\zeta z(\tau),\\
z:\mathbb H\longrightarrow\mathbb C\setminus\Lambda
\quad\hbox{is a universal covering}.
\end{gathered}
\tag{1}
\]

Let

\[
\Phi(z,v)=\sigma_\Lambda(z)\sigma_\Lambda(v)e^{-Kzv},
\qquad
B(Q)=\frac{\sigma_\Lambda(\mathcal U(Q))}{AQ},
\qquad L(Q)=\log B(Q),\quad L(0)=0.
\tag{2}
\]

The logarithm is the global normalized holomorphic logarithm on the disk. On \(\mathbb H^2\), define

\[
\begin{aligned}
\mathcal L(\tau,w)
&=\frac{2\pi i}{6}(\tau+w)+L(Q)+L(W)-Kz(\tau)z(w),\\
D_s(\tau,w)&=\exp\{s\mathcal L(\tau,w)\},
\qquad W=e^{2\pi iw/6}.
\end{aligned}
\tag{3}
\]

In particular,

\[
e^{\mathcal L(\tau,w)}
=A^{-2}\Phi(z(\tau),z(w))\ne0.
\tag{4}
\]

For real \(s\), the reviewed physical-slice construction gives paired modular invariance of \(D_s\); negative \(s\) is permitted in this identity. The proposed primary numerator and full character kernel are

\[
\Theta(\tau,w)=\eta(\tau)\eta(w)D_s(\tau,w)G(z(\tau),z(w)),
\qquad
\mathcal Z(\tau,w)=\frac{\Theta(\tau,w)}{\eta(\tau)\eta(w)}.
\tag{5}
\]

Here \(G\) is single-valued and holomorphic on the full punctured product. There are many nonconstant functions with the required paired symmetries; no compact-scalar constancy claim is being made.

If the normalized pullback of \(G\) is regular at \(Q=W=0\) with nonzero constant term, choosing

\[
s_0=-3a-\frac14=-\frac c4,\qquad c=12a+1,
\tag{6}
\]

gives the desired leading primary exponent

\[
\frac1{24}+\frac{s_0}{6}=-\frac a2.
\]

Matching this exponent alone does not match the vacuum module.

## The boundary strip

Suppose first that the normalized pullback has a holomorphic bidisk expansion, so that at (6)

\[
\Theta(\tau,w)=q_\tau^{-a/2}q_w^{-a/2}H(Q,W).
\tag{7}
\]

The vacuum contribution is

\[
H_{\mathrm{vac}}(Q,W)=(1-Q^6)(1-W^6).
\tag{8}
\]

For a coefficient at \(Q^rW^t\), the chiral primary weights and shifted energies are

\[
h=\frac r6,\qquad \bar h=\frac t6,\qquad
p=-\frac a2+\frac r6,\qquad
q=-\frac a2+\frac t6.
\tag{9}
\]

Consequently purity requires the whole identity

\[
H(Q,W)
=(1-Q^6)(1-W^6)
+\sum_{\substack{r,t\ge\lceil3a\rceil\\r-t\in6\mathbb Z}}
d_{r,t}Q^rW^t.
\tag{10}
\]

The coefficients on the union of strips \(r<3a\) or \(t<3a\) are fixed by (8). There are infinitely many such constraints even though there are only finitely many censored row indices. In particular, for every \(a>0\),

\[
H(0,W)=1-W^6.
\tag{11}
\]

The direct obstruction below applies already to this complete vacuum boundary row. It does not depend on how many other low coefficients can be interpolated.

There is also a separate support warning: if this grid were retained, integer spin would put every shifted energy in \(-a+\tfrac13\mathbb Z\). A prescribed exact gap \(\kappa a\) would therefore require \(3(1+\kappa)a\in\mathbb Z\). That observation alone prevents this one grid from furnishing the all-real-\(a\) exact-gap family, but it is much weaker than the vacuum obstruction, which excludes a pure completion even at an individually compatible charge.

## Vacuum projection

Write

\[
v_a(w)=\frac{e^{-\pi iaw}(1-e^{2\pi iw})}{\eta(w)}.
\tag{12}
\]

**Lemma.** Let \(\mathcal Z\) have exactly the target vacuum and a possibly signed pure remainder,

\[
\mathcal Z(\tau,w)
=v_a(\tau)v_a(w)
+\sum_\alpha d_\alpha
\frac{q_\tau^{h_\alpha-c/24}q_w^{\bar h_\alpha-c/24}}
{\prod_{n\ge1}(1-q_\tau^n)\prod_{n\ge1}(1-q_w^n)},
\tag{13}
\]

where \(h_\alpha,\bar h_\alpha\ge a/2>0\) and
\(\sum_\alpha |d_\alpha|e^{-t(h_\alpha+\bar h_\alpha)}<\infty\) for every \(t>0\). Then

\[
\lim_{Y\to\infty}e^{-\pi cY/12}\mathcal Z(iY,w)=v_a(w)
\tag{14}
\]

locally uniformly in \(w\in\mathbb H\).

**Proof.** The normalized left vacuum tends to one. For a nonvacuum character,

\[
e^{-\pi cY/12}\chi_h(iY)
=e^{-2\pi Yh}\prod_{n\ge1}(1-e^{-2\pi Yn})^{-1}.
\]

Fix \(Y_0>0\) and a compact right-variable set. For \(Y\ge Y_0\), factoring out \(e^{-2\pi(Y-Y_0)h}\) bounds the nonvacuum sum by a finite compact-dependent constant times \(e^{-\pi a(Y-Y_0)}\). Its finiteness follows from the assumed absolute thermal sum, using the smaller of \(Y_0\) and the compact set's minimum height. This proves (14). \(\square\)

The lemma is the signed version of the vacuum projection in [the holomorphic-rank proof](../central-charge-rigidity/REPORT.md). It uses neither integrality nor positivity.

## A deck transformation incompatible with the vacuum

Set

\[
\gamma=ST^6S^{-1}
=\begin{pmatrix}1&0\\-6&1\end{pmatrix}
\quad\hbox{in }\operatorname{PSL}_2(\mathbb Z).
\tag{15}
\]

Equation (1) gives

\[
z(\gamma w)=z(w).
\tag{16}
\]

This is a non-upper-triangular deck transformation; it is a conjugate of a parabolic element.

Since the exponential in (4) is unchanged under \(w\mapsto\gamma w\), the holomorphic difference
\(\mathcal L(\tau,\gamma w)-\mathcal L(\tau,w)\) takes values in \(2\pi i\mathbb Z\). The domain \(\mathbb H^2\) is connected, so that difference is one constant \(2\pi i n_\gamma\). Hence for any fixed \(s\in\mathbb C\),

\[
D_s(\tau,\gamma w)=m_s(\gamma)D_s(\tau,w),
\qquad
m_s(\gamma)=e^{2\pi is n_\gamma}\ne0.
\tag{17}
\]

For real \(s\), its modulus is one. Single-valuedness of \(G\) and (16) then give

\[
\mathcal Z(\tau,\gamma w)
=m_s(\gamma)\mathcal Z(\tau,w).
\tag{18}
\]

**Theorem.** For \(a>0\), no kernel (5), for any fixed \(s\), has a signed absolutely convergent pure spectral expansion (13) with the prescribed unit vacuum.

**Proof.** Applying (14) to (18) would give

\[
v_a(\gamma w)=m_s(\gamma)v_a(w).
\tag{19}
\]

For \(w=iY\),

\[
\gamma(iY)=\frac{-6Y^2+iY}{1+36Y^2},
\qquad
\operatorname{Im}\gamma(iY)=\frac{Y}{1+36Y^2}.
\tag{20}
\]

The eta modular law gives
\(|\eta(\gamma iY)|=|1-6iY|^{1/2}|\eta(iY)|\). Therefore the exact modulus ratio is

\[
\frac{|v_a(\gamma iY)|}{|v_a(iY)|}
=
\frac{
e^{\pi a(Y/(1+36Y^2)-Y)}
|1-e^{2\pi i\gamma(iY)}|
}{
(1-e^{-2\pi Y})(1+36Y^2)^{1/4}
}.
\tag{21}
\]

The null-factor modulus tends to
\(|1-e^{-\pi i/3}|=1\). Thus

\[
\frac{|v_a(\gamma iY)|}{|v_a(iY)|}
\sim\frac{e^{-\pi aY}}{\sqrt{6Y}}
\longrightarrow0.
\tag{22}
\]

Equation (19) would make this ratio the nonzero constant \(|m_s(\gamma)|\), a contradiction. \(\square\)

The theorem requires no boundary value of \(G\) at a lattice point. In particular, replacing an entire kernel by a function with arbitrary singularities at the omitted lattice does not escape it while the function remains single-valued on the punctured product. The correct leading exponent (6), a finite polar jet, or a prescribed finite set of vacuum coefficients cannot remove the obstruction.

## Finite monodromy also fails

There is a stronger necessary condition on an attempted escape. Put

\[
\gamma_n=ST^{6n}S^{-1}
=\begin{pmatrix}1&0\\-6n&1\end{pmatrix},
\qquad n=1,2,\ldots.
\tag{23}
\]

All these transformations fix \(z(w)\).

**Proposition.** The functions \(v_a(\gamma_n w)\), \(n\ge1\), are linearly independent for every \(a>0\).

**Proof.** Multiply a proposed finite linear relation by the common nonvanishing function \(\eta(w)\). For a fixed index \(n\), approach

\[
w=\frac1{6n}+iy,\qquad y\downarrow0.
\]

Then

\[
\gamma_n w=-\frac1{6n}+\frac{i}{36n^2y},
\]

so the eta transformation formula yields

\[
|\eta(w)v_a(\gamma_n w)|
\sim
(6ny)^{-1/2}
\exp\!\left(\frac{\pi a}{36n^2y}\right)
\longrightarrow\infty.
\tag{24}
\]

For every other index \(m\ne n\), the denominator \(1-6mw\) tends to the nonzero number \(1-m/n\). After the same eta transformation, both exponentials and the square-root factor in \(\eta(w)v_a(\gamma_mw)\) remain bounded. Thus the coefficient of the \(n\)-th term is zero. Doing this for each index proves independence. \(\square\)

Taking the vacuum projection of a relation among
\(\mathcal Z(\tau,\gamma_nw)\) shows that these functions on \(\mathbb H^2\) must likewise be linearly independent for every target kernel. Hence a target has an infinite-dimensional orbit even under this deck subgroup alone.

In particular, finitely many holomorphic components with a constant matrix monodromy representation cannot supply the target after multiplication by \(D_s\). The right deck translates would lie in their finite span, contradicting the proposition and (14). The same conclusion applies to a finite-branch continuation of \(G\) whose deck action merely permutes those branches. This does not assert a classification of arbitrary line bundles with variable automorphy factors.

## Escaping mechanism and target status

An escape must abandon the separate scalar or finite-dimensional constant deck law. If a cover-dependent holomorphic kernel \(\widetilde G(\tau,w)\) replaces \(G(z(\tau),z(w))\), its deck response must compensate the nonconstant vacuum ratio. At the level of the normalized left vacuum limit, the required response under (15) is

\[
m_s(\gamma)^{-1}\frac{v_a(\gamma w)}{v_a(w)},
\tag{25}
\]

whose modulus has the decay (22) for real \(s\). A scalar character, finite branch choice, or charge quantization cannot provide that response. The obstruction holds at every positive real \(a\), including rational and integral values.

A general cover-dependent kernel is a substantially larger construction problem: division of an already existing target by \(D_s\) would define one formally, but does not construct the target or solve its infinite boundary strips. Such a kernel needs infinitely many independent vacuum deck sections. Positivity, integrality, the proportional exact gap, and all-temperature convergence remain additional obligations.

This result is consistent with the earlier [finite-coset vacuum obstruction](../infinite-modular-measure/vacuum-interpolation.md). The new proof identifies the failed sigma mechanism directly, covers punctured single-valued kernels without any assumed regular \(Q,W\) expansion, and identifies the non-scalar deck behavior required of an escape. It is not a no-go theorem for general positive target spectra, and supplies neither a new \(\kappa\) interval nor an endpoint statement.

## Review

Independent review is pending.
