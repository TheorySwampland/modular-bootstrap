# The modular adjoint for every nonreal shape

The continuous angular adjoint extends from a small cusp-root disk to every nonreal complex \(j\)-shape. Large shapes have a unique root in the already controlled cusp disk. The remaining compact shape region has a large strict pricing surplus by direct analytic estimates. Consequently the calibrated mass-free primary inequality has no restriction on the shape radii.

The [entry](../ENTRY.md) was reread in full. The proof uses the complete coefficient bounds and angular price from [full-modular-adjoint.md](full-modular-adjoint.md). It introduces no numerical producer or parameter scan. This removes a restriction from the primary dual; it is not an optimality theorem for arbitrary physical functionals or spectra.

## Direct shape coordinate

Fix \(0<t\le1/20000\), \(3/10\le m\le8/25\), and use the established price \(K=K_{t,m}\), cap \(M=M(t,m)\), and background price \(c=c(t,m)\). For a nonreal shape \(\mathcal A\), define

\[
\begin{aligned}
\mathcal A_t(\phi;\mathcal A)
={}&\log|j(te^{i\phi})-\mathcal A|
+\log|j(te^{i\phi})-\overline{\mathcal A}|\\
&-2\log|j(t)-\mathcal A|,
\end{aligned}
\]

\[
h_t(\mathcal A)
=2\operatorname{Re}\frac{t j'(t)}{j(t)-\mathcal A}-\kappa .
\tag{1}
\]

When \(\mathcal A=j(w)\) lies in the small-root parametrization, these are exactly the paired angular increment and stationary reward in the earlier adjoint. This follows by differentiating
\(j(q)-j(w)=(w-q)F(q,w)/(qw)\).
Thus no extension of the physical phase definition is being made.

Write

\[
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n,
\qquad
U(q)=\sum_{n\ge1}c_nq^{n+1},
\quad c_n\le100\,100^{n+1}.
\tag{2}
\]

The latter is the previously proved coefficient bound. In particular

\[
U(s)\le\frac{100(100s)^2}{1-100s}
\qquad(0<s<1/100).
\tag{3}
\]

## Large shape

Suppose \(|\mathcal A-744|\ge3000\), and set \(S=1/2000\). On \(|q|=S\),

\[
|1+U(q)|\le1+U(S)
\le1+\frac5{19}=\frac{24}{19}
<\frac32\le|\mathcal A-744|S.
\tag{4}
\]

Rouché's theorem applied to

\[
q[j(q)-\mathcal A]
=1-(\mathcal A-744)q+U(q)
\]

therefore gives exactly one zero \(w\) in \(|w|<S\), counted with multiplicity. It is nonzero and nonreal: the constant term is one, and \(j\) is real on the nonzero real portion of this disk. Thus \(\mathcal A=j(w)\) is covered by the existing cusp-root adjoint, and

\[
\int\mathcal A_t(\phi;\mathcal A)K(\phi)\,\frac{d\phi}{2\pi}
\ge h_t(\mathcal A)+\kappa-M.
\tag{5}
\]

This argument does not require a global choice of modular fundamental domain or a global univalence assertion for \(j\).

## Compact shape

Now suppose \(|\mathcal A-744|\le3000\). Put

\[
H_{\mathcal A}(q)=q[j(q)-\mathcal A]
=1-(\mathcal A-744)q+U(q),
\qquad W(q)=3000q+U(q).
\tag{6}
\]

For \(|q|\le t\), \(|H_{\mathcal A}(q)-1|\le W(t)<1\). Its analytic logarithm normalized to zero at the cusp is therefore well-defined. If
\(\log H_{\mathcal A}(q)=\sum_{k\ge1}\ell_kq^k\), coefficientwise absolute values are majorized by \(-\log(1-W(q))\).

Set \(D=q\partial_q\). At \(t\le1/20000\), the geometric series in (3) gives the rational bounds

\[
W(t)<\frac{153}{1000},\qquad
DW(t)<\frac{156}{1000},\qquad
D^2W(t)<\frac{161}{1000}.
\tag{7}
\]

For example the three contributions from \(U\) are bounded by
\(100x^2/(1-x)\),
\(100x^2(2-x)/(1-x)^2\), and
\(100x^2(4-3x+x^2)/(1-x)^3\), with \(x=1/200\). Consequently

\[
\sum_{k\ge1}k|\ell_k|t^k
\le\frac{DW}{1-W}<\frac15,
\]

\[
\sum_{k\ge1}k^2|\ell_k|t^k
\le\frac{D^2W}{1-W}
+\frac{(DW)^2}{(1-W)^2}<\frac14.
\tag{8}
\]

Let \(J_k=\int(1-\cos k\phi)K(\phi)d\phi/(2\pi)\). The established positive-price bound gives

\[
0\le J_k\le\frac{26}{25}k^2\sqrt m
<\frac{78}{125}k^2.
\tag{9}
\]

Pairing the conjugate logarithms in (6), whose coefficients are conjugate, yields

\[
\begin{aligned}
\int\mathcal A_t K\,\frac{d\phi}{2\pi}
&=-2\operatorname{Re}\sum_{k\ge1}\ell_kt^kJ_k\\
&>-\frac{39}{125}.
\end{aligned}
\tag{10}
\]

On the other hand, differentiating (6) in the reward gives

\[
h_t(\mathcal A)+\kappa
=-2+2\operatorname{Re}\frac{tH_{\mathcal A}'(t)}{H_{\mathcal A}(t)}
<-\frac85.
\tag{11}
\]

The cap is positive. Indeed its boundary slack is at least three quarters of the ideal slack, and the analytic cap function vanishes at the origin. Averaging that boundary inequality gives
\(M\ge(3/4)(m^{-1/2}-1)>0\).
Thus the compact shapes have the uniform pricing surplus

\[
\boxed{
\int\mathcal A_t K\,\frac{d\phi}{2\pi}
-h_t(\mathcal A)-\kappa+M
>\frac{161}{125}+M>1.
}
\tag{12}
\]

In particular they also satisfy (5), with a large strict margin.

## Global primary dual

Equations (5) and (12) cover every nonreal complex \(\mathcal A\). Let \(\nu\) be any finite positive shape measure with finite pairings, mass \(N\), and stationary reward \(\int h_t\,d\nu=\kappa b\). If its complete primary phase is nonpositive at the reference radius, integration against the positive price gives

\[
\boxed{
\kappa b+[\kappa-M(t,m)-48c(t,m)]N
\le2c(t,m).
}
\tag{13}
\]

There is now no cusp-root restriction in this inequality. Finite collections of nonreal positive-width shapes are included directly. Continuous contact limits are included with the radial and central regularizations already required by the adjoint theorem; the order of their stationary limit is unchanged.

At the unique calibrated parameter of [full-modular-calibration.md](full-modular-calibration.md), (13) becomes \(\kappa b\le2c\) for all these shapes. The positive complete-background contact family has the same limiting threshold and, by [complete-theta-radius.md](complete-theta-radius.md), satisfies the primary condition at every required radius. The [capacity variation](complete-contact-variation.md) identifies its unique best arc. Thus distant or differently parametrized nonreal shapes cannot improve this fixed-parameter primary threshold within the complete shape-measure formulation.

## Near equality

There is also an exact nonnegative decomposition. At calibration, let

\[
\delta=2c-\kappa b,\qquad
s(\mathcal A)=\int\mathcal A_tK\,\frac{d\phi}{2\pi}
-h_t(\mathcal A)-\kappa+M.
\]

Writing \(\mathcal E_\nu\le0\) for the complete reference-circle phase,

\[
\boxed{
\delta=\int s(\mathcal A)\,d\nu(\mathcal A)
+\int[-\mathcal E_\nu(\phi)]K(\phi)\,\frac{d\phi}{2\pi}.
}
\tag{14}
\]

In particular,

\[
\nu\{\mathcal A:|\mathcal A-744|\le3000\}
\le\frac{\delta}{161/125+M}.
\tag{15}
\]

On the complementary shape region use the unique small root from (4). The old exact pricing surplus is strictly positive at each strictly interior or exterior radius, and on the boundary outside the contact arc. Hence every compact root set separated from that arc has a positive minimum surplus, and its mass is likewise bounded by a constant times \(\delta\). This locates a near-saturating measure near the contact circle and arc, while retaining the singular central stationary limit.

These are primary-dual and capacity statements. They neither optimize all possible physical functional constructions nor construct spectra attaining a corresponding gap. The universal spectral constant remains a separate unresolved objective.
