# Complete direct field at low output energy

The actual scalar square-root row profile has a complete, all-denominator direct-field bound on a fixed positive low-energy fraction. For its original degree \(L=\lfloor a/8\rfloor\), the field restricted to \(e\le2^{-22}a\) has Hilbert-norm rate strictly below \(\pi-31/840\). On the smaller band \(e\le2^{-60}a\), the rate is strictly below \(-1/16\).

The proof uses the actual vacuum bound, retains every input and output spin, and sums all kernel denominators. It estimates the direct field \(R_Cf\). It gives no bound for the inverse response, the full-band energy, or the threshold.

## Profile and complete denominator sum

Use the canonical setting of [row field evaluation](row-field-evaluation.md):

\[
a\ge100,\qquad b=\kappa a,\quad C=a/4,\quad
\kappa=1/10,\quad v=6/25,\quad U=va,
\quad\Delta=v-\kappa=7/50.
\tag{1}
\]

The source is the actual continuous vacuum deletion \(n=-\mathbf1_{0<E\le b}q_a^{\mathrm{vac}}\), with no denominator-one replacement. On every nonzero input row, let r be its energy-coordinate Legendre Riesz output of degree L on \((9a/40,6a/25)\). On the scalar row, use the projection in \(s=\sqrt E\) of degree \(2L+1\). Set

\[
f=n+r,\qquad p=L+1.
\]

Every ordinary input row mass vanishes, and the scalar projection reproduces \(\sqrt E\). Thus the direct continued-central term and scalar rank term both vanish, giving \(R_Cf=Q_Cf\). The continued terms inside the actual vacuum source remain included in the source estimate.

For a physical output \(z=(e,j)\), the source-only Rolle bounds in the cited theorem, equations (13)–(14), give for each denominator q

\[
|\epsilon_{q,z,J}(t)|
\le\frac{[16\pi^2e(U-t)]^p}{2(2p)!q^{2p}}.
\]

The canonical factor 2 cancels this factor \(1/2\), and \(|S(j,J;q)|/q\le1\). Summing from q=1, rather than bounding only a tail, proves

\[
\boxed{
|(R_Cf)_j(e)|\le
\frac{\zeta(2p)(16\pi^2e)^p}{(2p)!}
\sum_J\int_{|J|}^{b}(U-t)^p|n_J(t)|\,d\omega_J(t).}
\tag{2}
\]

The scalar lower endpoint is zero with its ordinary improper-integral meaning. The sum includes every physical source row \(|J|\le b\); rows with zero continuous mass do not contribute. Since \(p\ge1\), the denominator sum is absolutely convergent and \(\zeta(2p)<2\). This justifies the complete-field pairing and its interchange with the finite ordinary source measures.

## Joint source endpoint bound

The inherited actual vacuum inequality is

\[
|n_J(t)|\le1100at\,e^{4\pi\sqrt{at}},\qquad
\sum_J\int_{|J|}^{b}t\,d\omega_J\le3b^2.
\]

For any real \(p>0\), the function \((U-t)^p e^{4\pi\sqrt{at}}\) increases on \([0,b]\) if

\[
\frac pa\le\frac{2\pi(v-\kappa)}{\sqrt\kappa}
=\frac{7\pi\sqrt{10}}{25}.
\tag{3}
\]

Indeed its logarithmic derivative for t>0 is
\(2\pi\sqrt a/\sqrt t-p/(U-t)\), and \((v-x)/\sqrt x\) decreases for \(0<x\le\kappa\). Condition (3) is therefore sufficient uniformly. This preserves the dependence of the source exponential and the Rolle distance on the same source variable.

For \(p=\lfloor a/8\rfloor+1\), (3) holds for every \(a\ge100\). Equations (2)–(3) yield the explicit finite bound

\[
\boxed{
|(R_Cf)_j(e)|\le B_{a,p}(e):=
33a^3e^{S_0a}\zeta(2p)
\frac{[16\pi^2e a\Delta]^p}{\Gamma(2p+1)},
\qquad S_0=\frac{4\pi}{\sqrt{10}}.}
\tag{4}
\]

Here \(\Gamma(2p+1)=(2p)!\) for this original profile. The Gamma notation also accommodates the half-integer p used below; its argument there is still an integer factorial. Replacing \(\zeta(2p)\) by 2 gives a formula involving only elementary constants and a finite factorial.

## Hilbert bound including the scalar origin

Let \(\Pi_R\) restrict the output to \(\Omega_C\cap\{e\le R\}\). A finite estimate valid for every \(R>0\), including \(R<1\), is

\[
\sum_{j\in\mathbb Z}\int_{|j|}^{R}e\,d\omega_j(e)
=R+2\sum_{1\le j\le\lfloor R\rfloor}\sqrt{R^2-j^2}
\le R(2\lfloor R\rfloor+1).
\tag{5}
\]

This comparison uses the larger physical cone up to R. For \(p\ge1/2\), multiply the integrand by \(e^{2p-1}\le R^{2p-1}\). Since (4) retains its factor \(e^p\),

\[
\boxed{
\|\Pi_RR_Cf\|_{\mathcal H_C}
\le\sqrt{2\lfloor R\rfloor+1}\ B_{a,p}(R).}
\tag{6}
\]

There is no integration of a constant error against \(de/e\). The scalar contribution is finite because \(\int_0^R e^{2p}\,de/e=R^{2p}/(2p)\). Output spin edges are included by (5). No input spin or allowed output spin has been omitted.

The original cumulative estimate \(3R^2\) is only needed at the source scale \(b\ge10\); it is not applied at the potentially very small output scale R.

## Rate criterion and rational band

Suppose \(p/a\to\eta>0\), and put \(R=\delta a\), where \(\delta>0\) is fixed. The elementary factorial lower bound \(N!\ge(N/\mathrm e)^N\), applied to \(N=2p\), gives from (4)–(6)

\[
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|\Pi_{\delta a}R_Cf\|
\le\mathcal E_\eta(\delta):=
S_0+2\eta\left[1+
\log\frac{2\pi\sqrt{\delta\Delta}}{\eta}\right].}
\tag{7}
\]

All omitted factors have logarithm \(o(a)\). No asymptotic source replacement or numerical integration is involved. In particular, a sufficient explicit condition for a target rate T is

\[
\boxed{
0<\delta<
\frac{\eta^2}{4\pi^2\Delta}
\exp\left(\frac{T-S_0}{\eta}-2\right).}
\tag{8}
\]

For the original square-root profile, \(\eta=1/8\). Choose

\[
\delta_\pi=2^{-22}.
\]

Then

\[
16\pi\sqrt{\Delta\delta_\pi}
=\frac{\pi\sqrt{7/50}}{128}
<\frac{33}{3584}<\frac1{100},
\]

using \(\pi<22/7\) and \(\sqrt{7/50}<3/8\). Since \(\log100>9/2\),

\[
\boxed{
\limsup a^{-1}\log\|\Pi_{2^{-22}a}R_Cf\|
\le\mathcal E_{1/8}(2^{-22})
<S_0-\frac78<\pi-\frac{31}{840}.}
\tag{9}
\]

The last margin follows from \(\sqrt{1/10}<19/60\) and \(\pi<22/7\), which give \(S_0-\pi<88/105\). These are asymptotic strict rates; (4) and (6) are the finite-a formulas and remain valid at every \(a\ge100\).

A smaller positive fraction gives decay of the norm itself. Let \(\delta_-=2^{-60}\). Then

\[
16\pi\sqrt{\Delta\delta_-}<2^{-25},\qquad
\log2>\frac{69}{100},\qquad S_0<4.
\]

Consequently

\[
\boxed{
\limsup a^{-1}\log\|\Pi_{2^{-60}a}R_Cf\|
<4-\frac{65}{16}=-\frac1{16}.}
\tag{10}
\]

For elementary verification of the logarithmic margins, \(\mathrm e<11/4\) and \(11^9<10000\cdot4^9\) imply \(\log100>9/2\). Also
\(\log2=2\sum_{k\ge0}(1/3)^{2k+1}/(2k+1)>842/1215>69/100\). Finally, \((22/7)^2<10\) implies \(S_0<4\). Thus no decimal evaluation is needed for (9)–(10).

## A refined mixed-degree comparison

For comparison, define the same row Riesz construction with nonzero-row energy degree and scalar square-root degree both equal to

\[
L_E=D_s=\lfloor a/2\rfloor,\qquad
m=D_s+1,\qquad p=m/2.
\tag{11}
\]

This specifies the mixed family in [refined row cost, equations (4)–(6)](row-cost-refinement.md), whose actual-source relative-reserve rate is separately proved to be below \(-47/1000\). Its outputs are ordinary and Hilbert, with zero row masses and zero scalar rank overlap. The cost theorem is a separate premise; the argument below adds its low-output direct-field estimate.

The scalar projection has m interpolation nodes. For either parity of m, the product-to-sum formula bounds its mth derivative in s by
\(\tfrac12(16\pi^2e/q^2)^{m/2}\). This uses
\(x^{m/2}+y^{m/2}\le(x+y)^{m/2}\) for nonnegative x,y and \(m\ge2\). Rolle's remainder therefore gives the scalar bound in (2), with the possibly half-integer \(p=m/2\).

The nonzero-row projection has energy degree m−1, so its stronger remainder is
\(A^{2m}/[2(2m)!]\), where
\(A=4\pi\sqrt{e(U-t)}/q\). It is at most \(A^m/(2m!)\) whenever \(A\le m+1\), because

\[
\frac{(2m)!}{m!}=\prod_{k=m+1}^{2m}k\ge(m+1)^m.
\]

For all output energies \(e\le\delta a\), this comparison is ensured by

\[
\delta\le\frac1{64\pi^2v}:
\qquad A\le4\pi a\sqrt{\delta v}\le a/2<m+1.
\tag{12}
\]

Hence the common finite bound (4), summed with \(\zeta(2p)=\zeta(m)\), and the full-spin Hilbert estimate (6) hold for this refined family too. Condition (3) holds at every \(a\ge100\), and now \(p/a\to1/4\). This argument does not incorrectly differentiate the higher-degree energy projection only p times; it first uses its actual mth-order remainder and then compares factorials.

The explicit choice \(\delta_{\rm ref}=2^{-15}\) satisfies (12), and

\[
8\pi\sqrt{\Delta\delta_{\rm ref}}
=\frac{\pi\sqrt7}{160}<\frac1{16}.
\]

Using \(\log2>69/100\) in (7) gives

\[
\boxed{
\limsup a^{-1}\log\|\Pi_{2^{-15}a}R_Cf_{\rm ref}\|
<S_0-\frac{22}{25}<\pi-\frac{22}{525}.}
\tag{13}
\]

Thus this conservative mixed-degree comparison enlarges the certified positive energy fraction by a factor of 128 over (9). It is still a low-output-band result.

## Scope

Equations (4) and (6) are explicit complete-field finite bounds, not bounds for a denominator tail or for source-replacement uncertainty. They include the actual source, its induced interpolant, every arithmetic denominator, and every physical spin. The constants remain valid when the output band is scalar-only at a finite a.

The complement \(e>\delta a\) is uncontrolled by these small-band conclusions. Restricting the direct field also does not commute with the full canonical inverse. No estimate of \(P_C^{-1}f\), \(R_CP_C^{-1}f\), full compact energy, or threshold follows from (9), (10), or (13) alone.

## Review

An independent derivation checked the complete denominator sum, source-endpoint monotonicity, all finite-a conditions, low-output Hilbert measure, refined parity comparison, and three strict rational margins. The same reviewer then read the complete assembled proof and its separate refined-cost premise; a full root review also passed equations (1)–(13). The displayed rational comparisons were replayed with exact standard-library fractions. No quadrature, source replacement, or numerical field value was used.
