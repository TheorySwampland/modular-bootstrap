# Relaxed search interface

Date: 2026-10-20. Status: analytic interface for the enlarged class in [real-phase-relaxation.md](real-phase-relaxation.md). No search, old certificate replay, new continuous cover, or improved numerical bound was performed for this note. Its main new ingredient is an exact endpoint maximum for every positive-shape polynomial, giving inexpensive affine constraints that control whole negative-vacuum intervals.

## Fixed-root formulation

At a target vacuum root \(v\in(1/2,1)\), put \(w=1-v\), \(s_v=v(1-v)\), and

\[
\mu(v)=\frac1{12}\left[1+\frac{K(w)^2}{K(v)^2}\right],
\qquad N=\int d\nu,\qquad r=\frac18+3N.
\]

The relaxed feasibility problem retains the stationary equality \(\int f_v\,d\nu=b_v\), the two full angular families, and a negative-vacuum gap. The whole \(P_\nu\) family is removed. At fixed \(v\), every condition described below is affine in the positive shape weights.

The preceding [search source](upper-measure-search.py) maximizes \(M_\nu(v)\) and then locates an actual root. Its old negative-vacuum calculation is a diagnostic after optimization, not a constraint, and its mixed-real rows enforce the condition now removed. For a clean new feasibility search, imposing the stationary equality at the target avoids confusing a gap certified at the target with a gap at a different final root. If the existing objective is retained, the negative-vacuum envelope must be reevaluated at the resulting root.

## Scalar mass condition

Define

\[
\mathcal H(z)=1-\frac{4(1-z)K(z)^2}{\pi^2}.
\]

The relaxed primary condition is exactly the single mass bound

\[
N<\frac13\left[\frac{\mu(v)}{\mathcal H(w)}-\frac18\right].
\tag{1}
\]

The elementary estimates \(0<\mathcal H(w)<w<1/2\), \(\mu(v)>1/12\), give the convenient uniform sufficient condition

\[
N\le\frac1{72}
\quad\Longrightarrow\quad
r\mathcal H(w)<\frac1{12}<\mu(v)
\qquad(v>1/2).
\tag{2}
\]

The old search's default total bound \(N\le0.01\) already satisfies (2), including its independent relative tolerance \(0.001\), since \(0.01001<1/72\). Thus the new scalar condition is not a binding constraint at those masses and needs no repeated elliptic calculation. A more ambitious search may use the larger exact cap (1). This observation does not restore any discarded \(P\) condition.

## Regularized negative-vacuum phase

For each shape \(a=(J,B)\), write

\[
H_a(s)=\left[(1-s)^3-\frac{Js^2}{256}\right]^2
+\frac{B^2s^4}{65536},
\qquad
g(z)=\log\frac{16}{z}-\pi\frac{K(1-z)}{K(z)}.
\]

The function \(g\) has continuous value \(g(0)=0\). Indeed the elliptic cusp asymptotic gives \(\pi K(1-z)/K(z)=\log(16/z)+o(1)\). Its derivative is

\[
g'(z)=\frac1z\left[\frac{\pi^2}{4(1-z)K(z)^2}-1\right]>0,
\tag{3}
\]

because \(K(z)<\pi/[2\sqrt{1-z}]\) for \(0<z<1\). This proves the monotonicity directly from the same elliptic derivative identity used in the phase theorem.

The exact cancellation of the cusp logarithms gives

\[
\boxed{
\Phi^-_{0,\nu}(z)
=-\left(\frac1{12}+6N\right)\log(1-z)
-\frac{g(z)}6+16N\log2
+\int\log H_a(z(1-z))\,d\nu(a).
}
\tag{4}
\]

This expression is finite at zero and gives \(\Phi^-_{0,\nu}(0)=16N\log2\). It avoids evaluating a large vacuum phase and then cancelling \(\alpha\log z\) numerically. Put

\[
p_0(z)=-\frac1{12}\log(1-z)-\frac{g(z)}6,
\qquad
L_a(z)=16\log2+\log H_a(z(1-z))-6\log(1-z).
\]

Then \(\Phi^-_{0,\nu}(z)=p_0(z)+\int L_a(z)d\nu(a)\). The vacuum saddle value has the usual affine form

\[
\Psi_{0,\nu}(v)=\psi_0(v)+\int F_a(v)d\nu(a),
\]

\[
\psi_0(v)=-\frac1{12}\log(256s_v)+\frac\pi6\frac{K(1-v)}{K(v)},
\qquad
F_a(v)=16\log2+\log H_a(s_v)-6\log s_v.
\tag{5}
\]

Thus an exact point constraint for gap \(\rho>0\) is

\[
\psi_0(v)-p_0(z)
+\int\left[
\log\frac{H_a(s_v)}{H_a(z(1-z))}
+6\log\frac{1-z}{s_v}
\right]d\nu(a)\ge\rho.
\tag{6}
\]

At \(z=0\), use \(p_0(0)=0\), \(H_a(0)=1\). No limiting numerical evaluation is necessary.

## Endpoint maximum lemma

For every \(J\ge0\), \(B>0\), the polynomial \(H_a\) decreases and then increases on \([0,1/4]\), allowing either portion to be absent. In particular,

\[
\boxed{\max_{s\in[s_-,s_+]}H_a(s)
=\max\{H_a(s_-),H_a(s_+)\}}
\quad(0\le s_-\le s_+\le1/4).
\tag{7}
\]

For \(s>0\), direct differentiation gives

\[
\frac{H_a'(s)}{s^3}
=\frac{J^2+B^2}{16384}
-6\frac{(1-s)^5}{s^3}
-\frac J{128}\frac{(1-s)^2(2-5s)}{s^2}.
\tag{8}
\]

Both subtracted functions are positive and strictly decreasing on \((0,1/4]\). The first assertion is immediate from its logarithmic derivative \(-5/(1-s)-3/s<0\). For the second, the logarithmic derivative is

\[
-\frac2{1-s}-\frac5{2-5s}-\frac2s<0.
\]

Thus \(H_a'(s)/s^3\) is strictly increasing, starts negative, and has at most one zero, which changes the derivative from negative to positive. This proves (7).

The exact global consequence is

\[
H_a(s)\le
\max\left\{1,\frac{(J-1728)^2+B^2}{4096^2}\right\}.
\tag{9}
\]

It replaces the old common estimate \((1+J_{\max}/4096)^2+(B_{\max}/4096)^2<128\) by a sharper bound for each actual shape. More importantly, (7) gives a much tighter bound on a short interval and entails no polynomial root isolation or interval dependency loss. The assumption \(J\ge0\) is used in the proof and is satisfied by the present shape domains.

## Continuous cell constraint

Take a real cell \([\ell,u]\subset[0,v]\). Define

\[
s_- =\min\{\ell(1-\ell),u(1-u)\},
\qquad
s_+=
\begin{cases}
1/4,&\ell\le1/2\le u,\\
\max\{\ell(1-\ell),u(1-u)\},&\text{otherwise},
\end{cases}
\]

\[
h_a[\ell,u]=\max\{H_a(s_-),H_a(s_+)\}.
\]

The monotonicities in (3) and (7) prove the whole-cell bound

\[
\sup_{z\in[\ell,u]}\Phi^-_{0,\nu}(z)
\le U_0[\ell,u]+\int U_a[\ell,u]d\nu(a),
\tag{10}
\]

where

\[
U_0[\ell,u]=-
\frac1{12}\log(1-u)-\frac{g(\ell)}6,
\]

\[
U_a[\ell,u]=16\log2-6\log(1-u)+\log h_a[\ell,u].
\]

This includes \(\ell=0\) exactly, with \(g(0)=0\); it is a continuous endpoint enclosure, not a grid sample. Comparing directly with the saddle, define

\[
d_0(v;\ell,u)=\psi_0(v)+\frac1{12}\log(1-u)+\frac{g(\ell)}6,
\]

\[
d_a(v;\ell,u)
=\log\frac{H_a(s_v)}{h_a[\ell,u]}
+6\log\frac{1-u}{s_v}.
\tag{11}
\]

Then the single affine row

\[
\boxed{d_0(v;\ell,u)+\int d_a(v;\ell,u)d\nu(a)\ge\rho}
\tag{12}
\]

proves the desired vacuum gap on the entire cell. A finite partition of \([0,v]\) proves the whole envelope. If the exact envelope has a strict margin, these rows eventually inherit any smaller margin as the mesh tends to zero, by continuity of (4) on the compact interval. Thus the cell method adds no limiting obstruction beyond the true strict envelope.

For a finite dictionary, all \(h_a\) values use only two polynomial evaluations per cell and atom. The base elliptic quantities \(g(\ell)\), \(\psi_0(v)\) are independent of the dictionary and can be cached. Refining only the cells with small gap is inexpensive, and every retained row is already a continuous-domain sufficient constraint when its scalar evaluations are rigorous. Floating-point LP rows remain exploratory until enclosed with directed arithmetic.

The shape terms in (11) should be combined before adding a strength tolerance. For independent weights \(n_a(1\pm\epsilon)\), the exact worst lower contribution is

\[
n_a\bigl[d_a-\epsilon|d_a|\bigr].
\tag{13}
\]

Thus use \(d_0+\sum_an_a(d_a-\epsilon|d_a|)\ge\rho\). In the usual upper-row convention, its coefficient is \(-d_a+\epsilon|d_a|\), with right side \(d_0-\rho\). Separately maximizing the negative phase and minimizing the saddle loses useful correlation in the same weights. A generic box \(n_a\in[n_a^-,n_a^+]\) instead contributes \(n_a^-d_a\) when \(d_a\ge0\), and \(n_a^+d_a\) otherwise.

For the measure closure theorem, a strict envelope at exact base weights is sufficient: a small independent box exists by continuity. It need not use the full angular tolerance. For a concrete finite family, one may apply (13) to the same box or to the smaller actual rounding boxes. If the certified vacuum root lies in an interval, direct interval evaluation of the combined coefficients in (11), together with a partition up to its upper endpoint, supplies a sufficient uniform enclosure.

## Elementary cusp refinement

The first AGM geometric bound gives

\[
K(z)\le\frac\pi{2(1-z)^{1/4}}.
\]

Combining this with (3), and integrating from zero, yields

\[
g(z)\ge2\log\frac2{1+\sqrt{1-z}}\ge\frac z2.
\tag{14}
\]

Consequently

\[
p_0(z)\le B_0(z):=
\frac16\log\frac{(1+\sqrt{1-z})^2}{4\sqrt{1-z}},
\qquad B_0(z)=\frac{z^2}{96}+O(z^3).
\tag{15}
\]

The function \(B_0\) is increasing. This gives an inexpensive whole-prefix bound with no elliptic evaluation near zero:

\[
\sup_{0\le z\le u}\Phi^-_{0,\nu}(z)
\le B_0(u)
+\int\left[
16\log2-6\log(1-u)
+\log\max\{1,H_a(u(1-u))\}
\right]d\nu(a),
\quad u\le\frac12.
\tag{16}
\]

When every \(H_a(u(1-u))\le1\), the final logarithm vanishes entirely. This preserves the quadratic size of the zero-mass cusp correction and is substantially sharper than assigning every shape the global factor \(128\). On the rest of the interval, (10) is more accurate because it uses the exact \(g\). No assumption about the sign of \(P_\nu\) enters either bound.

## Remaining bottleneck

The old [saved candidate](upper-measure-search.best.json) already records a negative-vacuum gap estimate of about \(0.0281004\), while its old scalar producer uses the much coarser global \(H<128\) estimate. The new endpoint lemma removes that artificial shape restriction; it does not assert that the next candidate's negative-vacuum gap is positive. A genuinely high interior maximum is still a substantive constraint and should enter the LP through (12).

The angular problem remains separate. Narrow widths can create narrow angular maxima even though the real cell envelope is cheap. Continuous angular checks are still required, and the finite angular dual obstruction from [upper-measure.md](upper-measure.md) remains relevant to shape pricing. This note supplies no replacement for those checks.

The old vacuum search interval \(0.1355\le r\le0.143\) is fixed in the source. It must be moved or expanded to contain the actual target vacuum nome as \(v\) increases; a root outside that interval cannot inherit its angular checks. The retained horizontal contour also requires \(t(v)>1/2\), hence

\[
e^{-\pi t(v)}<e^{-\pi/2},\qquad
\mu(v)=\frac{1+t(v)^2}{12}>\frac5{48}.
\tag{17}
\]

This is a boundary of the presently retained contour geometry, distinct from the removed mixed-real floor. It should not be presented as a lower bound on the sharp spectral constant or on every possible functional construction.
