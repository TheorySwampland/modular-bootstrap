# A balanced weighted angular correction

Date: 2026-09-23. A tilted Rodrigues density on the four fixed spin rows \(\pm1,\pm2\) cancels the actual order-64 scalar-zero angular defect while preserving every ordinary row moment through degree \(\lfloor7a/10\rfloor\) and every energy-only pairing. Its relative reserve cost has upper logarithmic rate below \(-1/10\). In particular it preserves the order-32 thermal equation exactly.

Together with the [weighted scalar thermal correction](weighted-thermal-correction.md), this gives an explicit simultaneous correction of the two actual defects. The two directions have exactly zero cross-pairings, so no small matrix determinant is estimated. The result matches these two fixed witnesses; it does not control the full inverse energy, threshold, inverse-response row or spatial field.

## Actual profile and target

Use \(B=a/5\), \(C=a/4\), \(L=\lfloor7a/10\rfloor\), and the actual source-plus-output profile
\[
f_a=n_a+r_a+q_a^g
\]
from [spin shell cost](spin-shell-cost.md) and [spin shell rank](spin-shell-rank.md). It matches every ordinary row moment through L and the scalar row \(g_C(E,J)=\mathbf1_{J=0}\sqrt E\). The source is the actual continuous all-spin vacuum deletion; no source approximation or atom is added here.

Let \(U^{\rm th}_J(E)=v_{32,C}(E)\) on \(\Omega_C\). Let \(U^{\rm ang}=\mathbf1_{\Omega_C}\Psi\), where
\[
\Psi_J(E)=J^4v_{64,C}^{(4)}(E)
+6EJ^2v_{64,C}^{(3)}(E)+9J^2v_{64,C}''(E),
\qquad \Psi_0\equiv0.
\tag{1}
\]
The actual defects obey
\[
d_a^{\rm th}:=\langle U^{\rm th},f_a\rangle
=-e^{Sa+o(a)},\qquad
 d_a^{\rm ang}:=\langle U^{\rm ang},f_a\rangle
=K_{64}a^{5/2}e^{Sa}(1+o(1)),\quad K_{64}>0,
\]
\[
S=\frac{4\pi}{\sqrt{10}}+\pi\left(\sqrt{\frac35}-1\right).
\tag{2}
\]
These are the signed full-source conclusions of [spin shell thermal](spin-shell-thermal.md) and [spin shell angular](spin-shell-angular.md). In particular the second defect is unaffected by the prescribed scalar rank lift or by a later scalar thermal correction.

## Common weight and physical spinning density

Keep the scalar interval and parameters of the weighted thermal construction:
\[
\alpha=\frac{2001}{10000},\quad v_+=\frac{2499}{10000},\quad
\Delta=v_+-\alpha=\frac{249}{5000},\quad
l=\alpha a,\quad u=v_+a,\quad d=u-l,
\]
\[
\theta=\frac7{10},\quad N=L+1,\quad K=N+1,\quad
\sigma=\frac{4\pi}{\sqrt{v_+}+\sqrt\alpha},\quad
\tau=\sigma d,\quad c=\sigma\Delta.
\tag{3}
\]
On \(I=(l,u)\), define
\[
W_a(E)=e^{\sigma(E-l)}[(E-l)(u-E)]^K,
\quad Z_a=d^KK!,\qquad
h_a(E)=Z_a^{-1}\partial_E^NW_a(E).
\tag{4}
\]
The zero-extended h is an ordinary density with respect to dE. Since W vanishes to order K at both endpoints, integration by parts through N has no boundary term and
\[
\int_I p(E)h_a(E)\,dE=0\qquad(\deg p\le L).
\tag{5}
\]
For \(j=1,2\), put
\[
b^{[j]}_{a,J}(E)=
\begin{cases}
\frac12\sqrt{E^2-j^2}\,h_a(E)\mathbf1_I(E),&J=j\text{ or }J=-j,\\
0,&\text{otherwise},
\end{cases}
\qquad b_a=b_a^{[2]}-b_a^{[1]}.
\tag{6}
\]
Each individual row has ordinary density \(\pm h_a/2\), because its reference measure is \(dE/\sqrt{E^2-j^2}\). Thus every row preserves (5). Each even pair pushes forward to the same measure \(h_a(E)dE\) on energy. Therefore
\[
\boxed{\sum_J b_{a,J}(E)d\omega_J(E)=0,\qquad
\langle \varphi(E),b_a\rangle=0}
\tag{7}
\]
for every energy-only test for which the compact pairing is defined. In particular \(\langle U^{\rm th},b_a\rangle=0\). The g pairing is zero because b has no scalar row.

For \(a\ge300\) the complete common interval lies in the allowed shaped shell on all four rows. The largest lower boundary is
\(B+2^2/(4B)=a/5+5/a<l\), because \(a^2>50000\). Also \(u<C<C+j^2/(4C)\). These inequalities keep the support away from every spin opening. The numerators are Hilbert at each fixed scale, can be zero at the endpoints, and have no endpoint atoms. The assertion is not a support claim for every \(a\ge100\).

## Relative reserve bound

For \(E\in I\), \(|j|\le2\), and \(a\ge300\), the central second-difference estimate gives
\[
0\le2\sqrt E-\sqrt{E+j}-\sqrt{E-j}
\le\frac{j^2}{4(E-|j|)^{3/2}}.
\]
Since \(E-|j|>19a/100\), the exact reserve definition yields
\[
\boxed{e^{-80/a}\le\frac{H_{a,j}(E)}{H_{a,0}(E)}\le1.}
\tag{8}
\]
For the constant, \(\sqrt{19/100}>43/100\) and \(\pi<22/7\) give
\(2\pi/(19/100)^{3/2}<80\).
The four rows are disjoint and \(\sqrt{E^2-j^2}\le E\), so
\[
\|b_a/H_a\|_\infty
\le\frac12e^{80/a}\|E h_a/H_{a,0}\|_\infty.
\]
The common-weight Cauchy bound from [the weighted thermal theorem](weighted-thermal-correction.md), equations (8)–(11), applies to \(p_N=\partial_E^NW\) before its scalar g subtraction. It gives the finite estimate
\[
\boxed{
\|b_a/H_a\|_\infty\le
\frac{e^{80/a}}2\,
\frac{u(63a/50)^{10}}{\epsilon_0}\,
\frac d{2K}
\exp\left[-4\pi\sqrt\alpha\,a+\frac{\tau^2}{8K}\right].}
\tag{9}
\]
In particular its upper logarithmic rate is
\[
R_{\rm probe}=-4\pi\sqrt\alpha+\frac{c^2}{8\theta}.
\tag{10}
\]
The factors converting h to a physical numerator, including the factor one half on each row, have all been retained.

## Positive high derivative at fixed window order

A short extension of the exact adjacent-window calculation is needed because the angular row uses order 64, while the existing scalar thermal calculation uses order 32. For a fixed integer \(\nu\ge0\) and \(k>\nu+1\), set
\[
S_{\nu,k}(E)=(-1)^k v_{\nu,C}^{(k)}(E),\qquad X=1-4E/a.
\]
With the entire P and Q functions and normalizers of the canonical window, exact differentiation gives
\[
\boxed{S_{\nu,k}=(2\pi)^k
\left\{
\frac{Q_{k-\nu}-Q_{k+\nu+1}}{d_\nu}
-\frac{Q_{k-\nu-1}-Q_{k+\nu+2}}{d_{\nu+1}}
\right\}.}
\tag{11}
\]
The identities \(\partial_EP_m=-2\pi P_{m-1}\),
\(\partial_EQ_m=-2\pi Q_{m+1}\), and \(P_{-m}=Q_m\) justify (11). Both compact-seed terms survive; no individual Q term substitutes for the adjacent difference. These high derivatives are used only on I, strictly below C, where the window is analytic. No order-N global modular functional or global high-derivative regularity at the compact cutoff is asserted.

For \(\eta=k/a\) define
\[
D_\eta(X)=\sqrt{\eta^2+\pi^2X},\quad
q_\eta(X)=\frac\pi{\eta+D_\eta(X)},\quad
F_\eta(X)=D_\eta(X)+\eta\log q_\eta(X).
\]
The uniform large-order Q expansion and fixed-order normalizer expansion in [thermal projection lift](spin-shell-thermal-lift.md), equations (10)–(11), hold for every fixed order shift in (11). Their positive prefactor leaves
\[
\mathcal A_\nu(q)=
\frac{q^{-\nu}-q^{\nu+1}}{2\nu+1}
-\frac{q^{-\nu-1}-q^{\nu+2}}{2\nu+3}.
\]
For \(m=2\nu+1\), an exact factorization is
\[
\boxed{\mathcal A_\nu(q)=
\frac{q^{-\nu-1}(q-1)^3}{m(m+2)}
\sum_{r=0}^{m-1}(r+1)(m-r)q^r>0\quad(q>1).}
\tag{12}
\]
Consequently
\[
S_{\nu,k}(E)=(2\pi)^k a\mathcal J_{\nu,\eta}(X)
 e^{a(F_\eta(X)-\pi)}[1+O(a^{-1})],
\]
\[
\mathcal J_{\nu,\eta}(X)
=2\pi^{3/2}D_\eta(X)^{-1/2}\mathcal A_\nu(q_\eta(X))>0.
\tag{13}
\]
These expansions are uniform on the fixed compact ranges
\(2/3\le\eta\le3/4\) and
\(1/2500\le X\le499/2500\), whenever q stays above one. The cited primary uniform Bessel formulas are used only on positive compact argument ratios, as in the projection-lift proof.

Here q is uniformly larger than \(5/4\): in
\[
Xq^2+(2\eta/\pi)q=1
\tag{14}
\]
the left side at \(5/4\) is less than \(15/16\), using \(X<1/5\), \(\eta\le3/4\) and \(\pi>3\). Also \(q<3\pi/4\). Thus the smooth prefactor in (13) is bounded above and below by positive constants for each fixed \(\nu\), including \(\nu=64\).

Since \(\partial_\eta F_\eta=\log q_\eta\), (13) implies the uniform fixed-shift ratios
\[
\boxed{\frac{S_{64,N+r}(E)}{S_{64,N}(E)}
=(2\pi q_{N/a}(X))^r[1+O(a^{-1})],\qquad 0\le r\le4.}
\tag{15}
\]
All involved derivatives are eventually positive after the indicated sign adjustment. Positivity at every finite a is not being assumed.

## Angular denominator and its sign

Define the exact angular capacity of the balanced direction by
\[
\mathfrak B_a=\langle U^{\rm ang},b_a\rangle.
\]
The two spin squares and fourth powers differ by 3 and 15. Since all support lies below C,
\[
\mathfrak B_a=15\int_Iv_{64,C}^{(4)}h_a\,dE
+18\int_IEv_{64,C}^{(3)}h_a\,dE
+27\int_Iv_{64,C}''h_a\,dE.
\]
Integration by parts N times in the common weight gives the exact formula
\[
\boxed{\mathfrak B_a=\frac1{Z_a}\int_IW_a(E)
[15S_{64,N+4}-18E S_{64,N+3}+(18N+27)S_{64,N+2}]\,dE.}
\tag{16}
\]
In particular the product E contributes the term \(18N\); omitting it would change the leading coefficient.

Put \(y=E/a\), \(\eta=N/a\), \(q=q_\eta(1-4y)\). Equation (14) gives the exact identity
\[
\boxed{\eta-2\pi yq=\frac\pi2(q^{-1}-q)<0.}
\tag{17}
\]
By (15), the bracket in (16), divided by \(S_{64,N}\), is
\[
15(2\pi q)^4+(18N+27)(2\pi q)^2
-18E(2\pi q)^3+O(1)
=-36\pi^3a(q^3-q)+O(1).
\tag{18}
\]
The remainder is uniform on I: only E and N grow linearly, while each relative derivative-ratio error is \(O(a^{-1})\). Since \(q>5/4\), one has \(q^3-q>45/64\). The positive weight and (13) now prove, for all sufficiently large a,
\[
\boxed{\mathfrak B_a\le
-\frac{405\pi^3}{32}\,a\,\mathcal I_{64,a}<0,
\qquad
\mathcal I_{64,a}=\frac1{Z_a}\int_IW_a(E)S_{64,N}(E)\,dE>0.}
\tag{19}
\]
There is also a fixed upper bound \(-\mathfrak B_a\le C_1a\mathcal I_{64,a}\), by the same compact bounds. Thus the angular subtraction loses only a polynomial factor relative to this positive integral. No oscillatory cancellation is inferred from an absolute-value upper estimate.

## Capacity and actual angular correction

The midpoint lower bound for \(\mathcal I_{64,a}\) has exactly the same phase as the order-32 calculation. Set \(m_0=(\alpha+v_+)/2=9/40\), so \(X(m_0a)=1/10\), and
\[
s=\sqrt{\theta^2+\pi^2/10}.
\]
Restrict the positive integral to \(|E-m_0a|\le1\). The fixed-order change from 32 to 64 affects only the positive smooth prefactor in (13). The weight contributes \(e^{ca/2}(d^2/4)^K\), up to bounded factors, and \(S_{64,N}\) contributes \((2\pi)^Na\) times its displayed exponential. Dividing by \(Z_a=d^KK!\) and applying Stirling gives
\[
\liminf_{a\to\infty}a^{-1}\log|\mathfrak B_a|
\ge J_{\rm mid},
\]
\[
J_{\rm mid}=\frac c2+s+\theta\log\frac\pi{\theta+s}-\pi
+\theta\left[1+\log\frac{\pi\Delta}{2\theta}\right].
\tag{20}
\]
The extra a in (19) does not change this rate. This is a lower bound from a fixed-width positive interval, not a numerical saddle maximization.

For all sufficiently large a define
\[
\boxed{t_a^{\rm ang}=-\frac{d_a^{\rm ang}}{\mathfrak B_a}\,b_a.}
\tag{21}
\]
It cancels the actual angular defect exactly, preserves every ordinary row moment through L and g, and leaves every energy-only pairing unchanged. In particular it does not change the actual thermal defect.

The same strict arithmetic margin already proved in the weighted thermal theorem applies:
\[
\mathcal C_{\rm mid}:=J_{\rm mid}-R_{\rm probe},
\qquad
\boxed{\mathcal C_{\rm mid}-S>
\frac{255029}{1750000}>\frac1{10}.}
\tag{22}
\]
Combining (2), (9), (20) and (21) therefore proves
\[
\boxed{\limsup_{a\to\infty}a^{-1}\log
\|t_a^{\rm ang}/H_a\|_\infty
\le S+R_{\rm probe}-J_{\rm mid}<-\frac1{10}.}
\tag{23}
\]
No finite-scale onset is certified. The support is valid for \(a\ge300\); the nonzero denominator and cost statement hold eventually after the additional analytic starting scale.

## Simultaneous exact cancellation

Let \(t_a^{\rm th}\) be the scalar correction of the weighted thermal theorem, computed from the actual \(d_a^{\rm th}\) in (2). It preserves the ordinary rows and g, cancels \(d_a^{\rm th}\), and has relative rate below \(-1/10\). The exact cross-pairings are
\[
\langle U^{\rm ang},t_a^{\rm th}\rangle=0,
\qquad
\langle U^{\rm th},t_a^{\rm ang}\rangle=0.
\]
Consequently
\[
\boxed{\langle U^{\rm th},f_a+t_a^{\rm th}+t_a^{\rm ang}\rangle=0,
\qquad
\langle U^{\rm ang},f_a+t_a^{\rm th}+t_a^{\rm ang}\rangle=0.}
\tag{24}
\]
The corrections can be applied in either order with the same coefficients. Their supports are disjoint, so the additional relative norm is the maximum of their separate norms. Both have rate below \(-1/10\). After adding them to the ordinary output and its scalar rank lift, the total output still has relative rate strictly below \(-391/10000\), by the baseline reserve estimate and the triangle inequality.

The new spinning correction changes exactly the rows that were fixed in the previous angular obstruction. Thus exact cancellation is compatible with that obstruction. It supplies a cheap correction for these two fixed witnesses and preserves all the stated ordinary constraints, but does not match the rest of the growing null family or prove a full inverse-energy, threshold or spectral-feasibility statement.

## Finite arithmetic replay

The following standard-library replay checks the adjacent factorization at the two used orders and the finite support, reserve and sign comparisons. It does not test or replace the uniform asymptotic, actual-source theorem or midpoint lower bound.

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
for nu in (32, 64):
    m = 2*nu + 1
    out = [0]*(m+3)
    for r in range(m):
        for j, c in enumerate((-1, 3, -3, 1)):
            out[r+j] += (r+1)*(m-r)*c
    expected = [0]*(m+3)
    expected[0], expected[1] = -m, m+2
    expected[m+1], expected[m+2] = -(m+2), m
    assert out == expected
assert F(300, 10000) > F(5, 300)
assert F(2001, 10000)-F(2, 300) > F(19, 100)
assert F(43, 100)**2 < F(19, 100)
assert 2*F(22, 7)/(F(19, 100)*F(43, 100)) < 80
assert F(1, 5)*F(5, 4)**2 + F(1, 2)*F(5, 4) == F(15, 16)
assert F(5, 4)**3-F(5, 4) == F(45, 64)
assert 36*F(45, 64)/2 == F(405, 32)
assert F(255029, 1750000) > F(1, 10)
print('PASS: two polynomial identities and eight rational comparisons')
PY
```

## Review

Two independent full-note reviews passed equations (1)–(24), including the actual-source targets, four-row normalization and support, finite reserve conversion, general fixed-order prefactor, uniform high-derivative ratios, exact product-rule contribution, negative angular coefficient, midpoint capacity and simultaneous cancellation. The complete root review also passed. One missing LaTeX backslash in (19) was corrected; no mathematical correction remains. The embedded exact comparisons were replayed, and local links, whitespace and control characters were checked. The note is frozen after review. No source replacement, quadrature, parameter scan, or inverse computation is used. The exact rate margin in (22) is inherited from the already reviewed weighted thermal theorem.
