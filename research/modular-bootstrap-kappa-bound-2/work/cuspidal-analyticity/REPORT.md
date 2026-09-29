# Critical regularity of an atomic cusp

Date: 2026-09-29. This note continues the [atomic cuspidal obstruction](../cuspidal-discreteness/REPORT.md) in the exact [target spectral coordinates](../../input/problem.md). The shifted primary energy is denoted \(E=\widehat E\) throughout.

## Result

Separate chiral analyticity strengthens ordinary smoothness substantially, but reaches the critical Maass exponential rate only as a boundary:

* Every homogeneous pure, gapped, scalar-free modular spectrum with absolute thermal convergence has all subcritical coefficient moments
  \[
  \sum_j |c_j|^2e^{(\pi-\epsilon)r_j}(1+r_j)^M<\infty
  \qquad(\epsilon>0,\ M\in\mathbb R).
  \tag{1}
  \]
* An exact orbital norm identity characterizes the missing critical moment. A logarithmic boundary cap for \((1+\Delta)F\) would force an atomic direction to vanish. Every nonzero atomic direction, if one exists, must have exponential summability abscissa exactly \(\pi\).
* For a difference of two actual target partitions at the same \(a\), positivity and the vacuum give the quantitative bound
  \[
  |c_j|\le \exp\!\left[-\frac{\pi r_j}{2}+O_a(\sqrt{r_j})\right]
  \tag{2}
  \]
  after a threshold that may depend on the pair. This still does not give the required critical moment.
* An explicit nonzero **atomless** signed modular direction has integer spins, \(E\ge |J|\ge1\), zero scalar component, all thermal total-variation norms finite, and the full chiral analytic extension, while both prior critical regularity criteria fail. Thus analytic extension, purity, a gap, and absolute thermal convergence do not imply those criteria without further use of atomicity.

The unrestricted atomic question remains unresolved. Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, [*Harmonic analysis of 2d CFT partition functions*, §4.4](https://arxiv.org/html/2107.10744v3), already identify the possibility that an infinite cusp sum has delta-function inverse spectral data as an obstruction to unconditional scalar determination. Their setting is broader than the pure cone here. The present result narrows the analytic issue; it does not claim a classification of atomic cusp directions or a new bound on \(\kappa_*\).

The proofs were checked in an [independent review](review.md). The [source audit](source.md) separates open-domain holomorphy from the stronger boundary norm assumptions in the crown literature. The [continuous counterexample](counterexample.md) includes its full construction and convergence proof.

## Hypothesis

Let

\[
F(x+iy)=\sqrt y\sum_{E,J}d(E,J)e^{-2\pi yE+2\pi ixJ},
\qquad J\in\mathbb Z,\quad E\ge |J|,\quad E\ge b>0,
\tag{3}
\]

with locally finite pure-point support, signed or complex coefficients, and

\[
P_{\mathrm{abs}}(t):=\sum_{E,J}|d(E,J)|e^{-2\pi tE}<\infty
\qquad(t>0).
\tag{4}
\]

Assume full modular invariance and identically zero spin-zero Fourier coefficient. No parity, OPE, rationality, spectral simplicity, or smooth parameter-family hypothesis is used.

The [previous proof](../cuspidal-discreteness/REPORT.md) shows that \(F\) is smooth, square integrable, exponentially decaying at the cusp, and belongs to the spherical cuspidal subspace. Write its orthonormal expansion as

\[
F=\sum_jc_ju_j,\qquad
\Delta u_j=(1/4+r_j^2)u_j,
\]

\[
u_j(x+iy)=\sqrt y\sum_{n\ne0}\rho_j(n)
K_{ir_j}(2\pi|n|y)e^{2\pi inx}.
\tag{5}
\]

All coefficient sums below use the real parameters \(r_j\ge0\), unless explicitly stated otherwise. The finitely many possible exceptional parameters \(r_j=i\sigma_j\), \(0<\sigma_j<1/2\), are handled separately. Spectral multiplicities are allowed.

The prior sufficient vanishing condition is

\[
\sum_j|c_j|^2e^{\pi r_j}(1+r_j)^{3+\epsilon}<\infty
\quad\text{for some }\epsilon>0.
\tag{6}
\]

Indeed \(|\rho_j(n)|\le C_n\sqrt{1+r_j}\,e^{\pi r_j/2}\), and the cuspidal Weyl bound gives \(\sum_j(1+r_j)^{-2-\epsilon}<\infty\). Cauchy–Schwarz then yields \(\sum_j|c_j\rho_j(n)|<\infty\) at every nonzero spin. The inverse Bessel integral is an absolutely continuous energy measure under that condition; uniqueness of the Laplace transform contradicts a nonzero pure-point measure. This is why the exact exponent \(\pi\), including its normalization, matters.

All arguments through the boundary identity below also apply to a signed locally finite energy measure in place of the atomic sum, with the same total-variation thermal bound. Atomicity first enters through criterion (6).

## Complex domain

Put \(p=(E+J)/2\), \(q=(E-J)/2\). Purity gives \(p,q\ge0\), so (4) gives normal convergence of

\[
\mathcal F(z,w)=
\sqrt{\frac{z+w}{2i}}\sum_{E,J}d(E,J)
e^{\pi i(E+J)z+\pi i(E-J)w},
\qquad z,w\in\mathbb H.
\tag{7}
\]

The square root is the holomorphic branch on the right half-plane. The physical slice is \(w=-\bar z\). Normal convergence follows by bounding each exponential by \(e^{-2\pi E\min(\Im z,\Im w)}\). Holomorphic uniqueness extends modular invariance from the physical slice to (7).

For a real matrix \(g=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\), define \(g^\#=\left(\begin{smallmatrix}A&-B\\-C&D\end{smallmatrix}\right)\). The real group acts by

\[
(z,w)\longmapsto(gz,g^\#w).
\]

Replacing \(w\) by \(-w\) identifies this domain with the conventional crown \(\mathbb H\times\overline{\mathbb H}\), where the second factor is the lower half-plane. Let \(G=\mathrm{PSL}_2(\mathbb R)\), \(K=\mathrm{SO}(2)\), \(\Gamma=\mathrm{PSL}_2(\mathbb Z)\), and

\[
H_0=\operatorname{diag}(1/2,-1/2),\qquad
a_s=\exp(sH_0),\qquad
\zeta_\phi=ie^{i\phi}.
\]

The crown orbits have representatives \((\zeta_\phi,\zeta_\phi)\), \(0\le\phi<\pi/2\). This normalization is half the diagonal generator used in [Krötz, Proposition 4.1](https://arxiv.org/abs/0705.1243); the boundary angle here is \(\pi/2\).

## Interior orbital norm

Normalize Haar measure so that \(K\) has volume one, and set

\[
F_\phi(g)=\mathcal F(g\zeta_\phi,g^\#\zeta_\phi),\qquad
\mathcal N_F(\phi)=\int_{\Gamma\backslash G}|F_\phi(g)|^2\,dg.
\tag{8}
\]

The integral is finite at every interior angle. This needs a cusp estimate because the automorphic quotient is noncompact.

Write \(g=n_xa_{\log y}k_\theta\), where

\[
k_\theta=
\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix},
\quad
\delta=\cos\phi,\quad
m_\phi=\frac{\delta}{1+|\sin\phi|}.
\]

Direct Möbius calculation gives

\[
\Im(k_\theta\zeta_\phi)=
\frac{\delta}{1+\sin(2\theta)\sin\phi},
\qquad
\Im(k_\theta^\#\zeta_\phi)=
\frac{\delta}{1-\sin(2\theta)\sin\phi}.
\tag{9}
\]

Both are at least \(m_\phi\). Translations cancel in the sum of the two chiral coordinates, and

\[
\left|\frac{g\zeta_\phi+g^\#\zeta_\phi}{2i}\right|
\le \frac y\delta.
\]

Consequently

\[
|F_\phi(g)|^2\le
\frac y\delta P_{\mathrm{abs}}(m_\phi y)^2
\le
\frac y\delta P_{\mathrm{abs}}(m_\phi/2)^2e^{-2\pi m_\phi by}
\qquad(y\ge1).
\tag{10}
\]

The last expression is integrable against \(dx\,dy\,d\theta/y^2\). The remaining fundamental-domain part is compact. These estimates are locally uniform in \(\phi\); the real part of the geodesic parameter is a unitary right translation. Pointwise holomorphy and local \(L^2\) boundedness therefore show that

\[
U(s)(g)=\mathcal F(g a_s i,g^\# a_s i)
\tag{11}
\]

is an \(L^2(\Gamma\backslash G)\)-valued holomorphic map on \(|\Im s|<\pi/2\).

As \(\phi\) approaches \(\pi/2\), \(m_\phi\) tends to zero. Finiteness of each value \(P_{\mathrm{abs}}(m_\phi/2)\) supplies no uniform small-temperature bound. This is the boundary that the analytic argument must address.

## Orbital Parseval identity

The exact identity is

\[
\boxed{\quad
\mathcal N_F(\phi)=\sum_j|c_j|^2W_{r_j}(\phi),\qquad
W_r(\phi)=\mathsf P_{-1/2+ir}(\cos2\phi)
={}_2F_1\!\left(\tfrac12-ir,\tfrac12+ir;1;\sin^2\phi\right).
\quad}
\tag{12}
\]

Here \(\mathsf P\) is the Ferrers function. Possible exceptional parameters are included in (12). The factor \(2\phi\) is essential.

For completeness, decompose the \(G\)-span of the spherical cuspidal subspace into orthogonal irreducible copies and let \(Q_j\) be the bounded projection onto one copy. For real \(s\), \(Q_jU(s)=c_jR_j(a_s)u_j\). The spherical vector in each copy has a holomorphic geodesic continuation to the same strip. Bounded projection and the Hilbert-valued identity theorem continue this equality. The orthogonal complement likewise annihilates \(U(s)\), since it vanishes for real \(s\). Distinct orthogonal spherical vectors generate orthogonal copies even at a repeated Laplace eigenvalue.

The real spherical matrix coefficient is \(\mathsf P_{-1/2+ir}(\cosh t)\). Continuing both entries of the inner product to \(a_{i\phi}\) gives

\[
\|R_j(a_{i\phi})u_j\|_2^2=\mathsf P_{-1/2+ir_j}(\cos2\phi).
\]

Parseval now proves (12). This argument starts with the thermal formula's \(L^2\)-valued continuation; it does not assume absolute or pointwise convergence of an infinite continued spectral expansion. [Krötz–Stanton, equations (8.10)–(8.12)](https://arxiv.org/abs/math/0210111) provide the corresponding analytic Plancherel precedent for a noncompact automorphic quotient; the precise source scope is recorded in [source.md](source.md).

The [Mehler–Dirichlet integral](https://dlmf.nist.gov/14.12.E1) specializes to

\[
W_r(\phi)=\frac{\sqrt2}{\pi}
\int_0^{2\phi}\frac{\cosh(ru)}{\sqrt{\cos u-\cos2\phi}}\,du,
\qquad 0<\phi<\pi/2.
\tag{13}
\]

For a fixed positive interior angle, the endpoint Laplace estimate is

\[
W_r(\phi)\sim
\frac{e^{2\phi r}}{\sqrt{2\pi r\sin2\phi}}
\qquad(r\to\infty).
\tag{14}
\]

Choosing \(2\phi>\pi-\epsilon\) in (12) proves (1); the positive exponential margin absorbs every fixed polynomial. Thus the full chiral extension yields an exponential improvement over smooth spectral decay.

## Exact boundary test

Set \(L_\phi=\log(1/\cos\phi)\). The [zero-balanced hypergeometric limit](https://dlmf.nist.gov/15.4.E21), with \(\Gamma(1/2+ir)\Gamma(1/2-ir)=\pi/\cosh(\pi r)\), gives

\[
\frac{W_r(\phi)}{L_\phi}\longrightarrow
\frac2\pi\cosh(\pi r)
\qquad(\phi\uparrow\pi/2)
\tag{15}
\]

for each fixed real \(r\). The integral (13) also gives the uniform bound

\[
0<W_r(\phi)\le \cosh(\pi r)W_0(\phi).
\tag{16}
\]

Dominated convergence when the critical sum is finite, and finite partial sums when it is infinite, prove the exact extended-real identity

\[
\boxed{
\lim_{\phi\uparrow\pi/2}\frac{\mathcal N_F(\phi)}{L_\phi}
=\frac2\pi\sum_{r_j\in\mathbb R}|c_j|^2\cosh(\pi r_j)
+\frac2\pi\sum_{r_j=i\sigma_j}|c_j|^2\cos(\pi\sigma_j).
}
\tag{17}
\]

The exceptional sum is finite and positive. Even one nonzero Maass eigenform has logarithmically divergent squared orbital norm; finiteness of the norm at each interior angle is a different condition from a logarithmic boundary bound.

The same argument applies to \((1+\Delta)^kF\). Its complexification is obtained by differentiating (7), and polynomial energy factors are absorbed at a slightly lower positive temperature. For example, for one summand \(f_{E,J}=\sqrt y e^{-2\pi yE+2\pi ixJ}\),

\[
\Delta f_{E,J}=
\left[\frac14+2\pi yE-4\pi^2y^2(E^2-J^2)\right]f_{E,J}.
\tag{18}
\]

The orbit bound (10), with extra polynomial factors, is still integrable in the cusp. Applying (17) to \((1+\Delta)F\) inserts \((1+\lambda_j)^2\asymp(1+r_j)^4\) into the critical sum. Therefore

\[
\mathcal N_{(1+\Delta)F}(\phi)=O(L_\phi)
\quad\Longrightarrow\quad F=0
\tag{19}
\]

for the atomic class, by (6) with \(\epsilon=1\). Every nonzero atomic direction must instead satisfy

\[
\frac{\mathcal N_{(1+\Delta)F}(\phi)}{L_\phi}\longrightarrow+\infty.
\tag{20}
\]

A further exact consequence combines (1) and (6). If \(F\ne0\) is atomic and

\[
\alpha_*=\sup\left\{\alpha\in\mathbb R:
\sum_j|c_j|^2e^{\alpha r_j}<\infty\right\},
\]

then

\[
\boxed{\alpha_*=\pi.}
\tag{21}
\]

All \(\alpha<\pi\) are allowed by (1). Any finite sum at an \(\alpha>\pi\) would absorb the polynomial in (6) and force \(F=0\). This does not decide whether the unweighted sum at \(\alpha=\pi\) is finite.

## Additional bound for a target difference

Suppose \(F\) is the reduced difference of two actual positive target partitions at the same \(a\), and their scalar spectra agree so that \(F\) is cuspidal. Their vacuum modules cancel. Positivity gives \(P_{\mathrm{abs}}(t)\le P_1(t)+P_2(t)\), and the thermal modular relation with the common vacuum implies

\[
P_{\mathrm{abs}}(t)\le C_{\mathrm{pair}}t^{-1}e^{2\pi a/t}
\qquad(t>0).
\tag{22}
\]

For small \(t\), this follows from vacuum dominance at reciprocal temperature. On a compact temperature interval the ratio is bounded, and at large \(t\) both positive primary gaps give exponential decay. The prefactor generally depends on the pair; no uniform cap depending on \(a\) alone is assumed.

Let \(y_0=\sqrt3/2\), the minimum fundamental-domain height. Equations (10) and (22), integrated over that domain, give

\[
\mathcal N_F(\phi)
\le C_{\mathrm{pair}}\delta^{-1}m_\phi^{-2}
e^{4\pi a/(m_\phi y_0)}
\le C'_{\mathrm{pair}}\delta^{-3}
\exp\!\left(\frac{8\pi a}{y_0\delta}\right).
\tag{23}
\]

To extract a coefficient of parameter \(r\), choose \(\phi=\pi/2-r^{-1/2}\), hence \(\delta\asymp r^{-1/2}\). In (13), restrict the integral to

\[
2\phi-r^{-1}\le u\le2\phi-(2r)^{-1}.
\]

On that interval \(\cos u-\cos2\phi\le C\delta/r\) and \(\cosh(ru)\ge c e^{2\phi r}\), so

\[
W_r(\phi)\ge c\frac{e^{2\phi r}}{\sqrt{r\delta}}.
\tag{24}
\]

Using the single nonnegative summand in (12) and then (23) proves

\[
|c_j|^2\le C_{\mathrm{pair}}r_j^{7/4}
\exp[-\pi r_j+C_a\sqrt{r_j}],
\tag{25}
\]

for sufficiently large \(r_j\). This yields (2). The positive \(O_a(\sqrt r)\) error cannot be discarded and supplies no critical summability.

## Counterexample to the analytic implication

The [full construction](counterexample.md) chooses a separated subsequence of simultaneous Hecke–Maass eigenforms with \(r_j\ge2^j\), \(r_{j+1}-r_j\ge1\), and normalized first Fourier coefficient \(\rho_j(1)>0\). Set

\[
b_j=\frac1j,\qquad c_j=\frac{b_j}{\rho_j(1)},\qquad
A_n(u)=\sum_j b_j\lambda_j(n)\cos(r_ju).
\tag{26}
\]

The uniform elementary Hecke bound \(|\lambda_j(n)|\le d(|n|)\sqrt{|n|}\), together with a Gaussian Gram-matrix estimate for separated frequencies, makes \(A_n\) an \(L^2_{\mathrm{loc}}\) function with a uniform bound on every unit interval. Push \(A_n(u)\,du\), \(u\ge0\), forward by \(E=|n|\cosh u\). This gives the atomless signed measure

\[
d\mu_n(E)=\mathbf1_{E>|n|}
\frac{A_n(\operatorname{arcosh}(E/|n|))}{\sqrt{E^2-n^2}}\,dE.
\tag{27}
\]

The Gaussian estimate also proves convergence of finite cusp sums in every thermal total-variation norm and in automorphic \(L^2\). Consequently the limit is nonzero, fully modular, scalar-free, pure, gapped, and holomorphic on all of \(\mathbb H\times\mathbb H\). The actual orthonormal coefficients are (26). All inverse energy measures have real coefficients; parity symmetry is unnecessary.

The example even obeys the global polynomial thermal cap \(P_{\mathrm{abs}}(t)\le Ct^{-2}\). Indeed the construction bounds it by a constant times \(\sum_{n\ge1}d(n)\sqrt n\sum_{k\ge0}e^{-2\pi tn\cosh k}\); use \(d(n)\sqrt n\le2n\) and \(\sum_{n\ge1}ne^{-sn}=1/[4\sinh^2(s/2)]\le s^{-2}\). Summing \(\operatorname{sech}^2k\) proves the claim. In particular it satisfies a bound of the form (22) for every fixed \(a>0\), because \(t^{-1}e^{-2\pi a/t}\le1/(2\pi ae)\). This does not assert that it is a difference of positive target partitions; it shows that their available thermal upper bound also cannot supply the missing regularity by itself.

Nevertheless

\[
\sum_j|c_j\rho_j(1)|=\sum_j\frac1j=\infty,
\qquad
\sum_j|c_j|^2e^{\pi r_j}(1+r_j)^q=\infty
\quad(q>1).
\tag{28}
\]

The second assertion uses the previously proved upper bound \(\rho_j(1)\le C\sqrt{1+r_j}e^{\pi r_j/2}\). Every subcritical weighted norm is finite. Neither unweighted critical divergence nor atomicity is asserted for this example.

Thus all the analytic, thermal, support, and modular properties used in the crown proof coexist with failure of the proposed vanishing criteria. The extra step needed to settle the atomic problem must use its pure-point structure or a new boundary estimate derived from that structure. A boundary norm condition cannot be inferred by applying an individual-eigenfunction estimate term by term to an unrestricted infinite sum.
