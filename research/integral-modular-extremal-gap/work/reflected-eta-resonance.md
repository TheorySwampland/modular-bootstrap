# Eta amplification at the reflected resonance

Date: 2026-10-20. Status: an actual fixed-frequency estimate for the signed source with \(\epsilon=1/100\). At the reflected primary slope, the normalized joint carrier and source transform grows exponentially at the first remote-shell resonance. This prevents an absolute-value localization argument on the vertical contour through the reflected real saddle. It does not determine the primary action's sign or prove that a complex saddle dominates the inverse integral.

The [entry](../ENTRY.md) was read in full for this batch. Use the exact fixed law and dressed functional of [Actual sign of the signed eta family](signed-eta-sign.md). The established vacuum sign and the necessary multiplier window in [A fatal primary for the shifted cubic](shifted-cubic-primary.md) remain unchanged.

## Statement

Write
\[
a=10^{-4},\qquad A=\log100,\qquad B=10^6,\qquad Q=e^{-3750},
\]
\[
w_s(x)=-\frac{(0.98-0.02x)e^{-2x}}{2x^2\cosh x}
\,\mathbf1_{[a,A]}(x),\qquad
w_B(x)=\frac Q{\cosh x}\,\mathbf1_{[B,B+1]}(x),
\]
\[
m(z)=\int_0^\infty(w_s+w_B)(x)(\cosh(zx)-1)\,dx.
\tag{1}
\]
The vacuum saddle satisfies
\[
1.00373<z_v<1.00374,\qquad
\beta_v=2\pi e^{2m'(z_v)},\qquad
z_v=\mathcal A(\beta_v),
\]
\[
\mathcal A(\beta)=1+4\beta\sum_{n\ge1}\frac n{e^{n\beta}-1}.
\tag{2}
\]
Define the reflected data
\[
z_0=-z_v,\qquad \sigma_0=-m'(z_v),\qquad
\beta_0=\frac{4\pi^2}{\beta_v},\qquad
\gamma=\frac{1+(\beta_v/2\pi)^2}{12},
\qquad t_B=\frac{2\pi}{B}.
\tag{3}
\]
In particular \(\gamma>1/6\). For real \(c>1\), the actual primary carrier is
\[
H_{c,\gamma}(\zeta)=
\int_{\mathbb R}e^{-\zeta s}e^s
\mathcal D(2\pi e^{2s/c})^{2(c-1)}
e^{-\gamma c\,2\pi e^{2s/c}}\,ds,
\qquad
\mathcal D(\beta)=\prod_{n\ge1}(1-e^{-n\beta}).
\tag{4}
\]
Then
\[
\boxed{
\lim_{c\to\infty}\frac1c
\log\left|
e^{c[m(z_0+it_B)-m(z_0)]}
\frac{H_{c,\gamma}(z_0+it_B)}{H_{c,\gamma}(z_0)}
\right|
>\frac3{100}t_B^2>0.
}
\tag{5}
\]
The frequency is fixed before the charge tends to infinity. Thus (5) concerns the actual carrier transform, not only its quadratic Taylor coefficient at zero frequency.

## Source gain

Let
\[
K_s=\int_a^A |w_s(x)|x^2\cosh(z_vx)\,dx.
\]
Since \(z_v>1\), the ratio \(\cosh(z_vx)/\cosh x\) is at least one. Exact integration gives
\[
\begin{aligned}
K_s
&\ge\frac12\int_a^A(0.98-0.02x)e^{-2x}\,dx\\
&=(0.2425-0.005a)e^{-2a}
 -(0.2425-0.005A)e^{-2A}\\
&>0.2424.
\end{aligned}
\tag{6}
\]
For the last strict inequality, use \(e^{-2a}>1-2a\), \(e^{-2A}=10^{-4}\), and \(0<0.2425-0.005A<0.2425\).

Put
\[
D_s(t)=\int_a^A w_s(x)\cosh(z_vx)(1-\cos(tx))\,dx.
\]
Since \(A<5\) and \(t_B<10^{-5}\), the elementary cosine remainder yields
\[
\begin{aligned}
D_s(t_B)
&\le-\frac{t_B^2}{2}
\left(1-\frac{t_B^2A^2}{12}\right)K_s\\
&<-\frac{121}{1000}t_B^2.
\end{aligned}
\tag{7}
\]

The remote-shell mass under this tilt is small. Write
\[
R=m_B'(z_v),\qquad
M_B=\int_B^{B+1}w_B(x)\cosh(z_vx)\,dx.
\]
The monotonicity of \(\mathcal A\) and elementary exponential bounds give
\[
9<\beta_v<10.
\tag{8}
\]
Indeed \(\mathcal A(9)-1>36e^{-9}>0.00374\), whereas
\(\mathcal A(10)-1<0.0021<0.00373\), with the latter bound obtained from \(\sigma_1(n)\le n^2\).
It follows that \(m'(z_v)=\frac12\log(\beta_v/2\pi)<1/2\).
Also, using \(\sinh(zx)\le zx\cosh(zx)\) and
\(\cosh(zx)/\cosh x\le e^{(z-1)x}\),
\[
|m_s'(z_v)|
<\frac{z_v}{2}\int_0^\infty e^{-(3-z_v)x}\,dx
=\frac{z_v}{2(3-z_v)}<\frac13.
\]
Consequently \(R<1\), and
\[
M_B\le\frac{2R}{B}<\frac2B.
\tag{9}
\]
Here \(\cosh(z_vx)\le2\sinh(z_vx)\) on the remote interval.

At \(t=t_B\), write \(x=B+y\), with \(0\le y\le1\). Then
\(1-\cos(t_Bx)=1-\cos(t_By)\le t_B^2/2\), so
\[
D_B(t_B)
:=\int_B^{B+1}w_B(x)\cosh(z_vx)(1-\cos(t_Bx))\,dx
<\frac{t_B^2}{B}.
\tag{10}
\]
Evenness of \(m\), together with (7) and (10), proves
\[
\boxed{
\operatorname{Re}[m(z_0+it_B)-m(z_0)]
>
\left(\frac{121}{1000}-10^{-6}\right)t_B^2.
}
\tag{11}
\]

## Carrier inverse

Set
\[
L(\beta)=\log\mathcal D(\beta),\qquad
\Phi(\sigma)=\sigma+2L(2\pi e^{2\sigma})
-\gamma\,2\pi e^{2\sigma},\qquad
a_0(\beta)=e^{-2L(\beta)}.
\tag{12}
\]
Thus
\[
H_{c,\gamma}(\zeta)
=c\int_{\mathbb R}
a_0(2\pi e^{2\sigma})
e^{c[\Phi(\sigma)-\zeta\sigma]}\,d\sigma.
\tag{13}
\]
The phase is strictly concave on the real line. The eta transformation gives
\[
\Phi'(\sigma_0)=z_0,\qquad
\kappa_0:=-\Phi''(\sigma_0)
=\kappa_v+\frac{2\beta_v}{3},\qquad
\kappa_v=-2\beta_v\mathcal A'(\beta_v)>0.
\tag{14}
\]
From (8),
\[
3.9<\beta_0<4.4,\qquad 0<\gamma<0.3,\qquad
6<\kappa_0<8.
\tag{15}
\]
For the upper curvature bound, \(e^{-\beta_v}<1/8000\) gives
\[
\left|\sum_{n\ge1}\sigma_1(n)e^{-n\beta_v}\right|<\frac1{7000},
\qquad
\left|\sum_{n\ge1}n\sigma_1(n)e^{-n\beta_v}\right|<\frac1{7000}.
\]
Hence \(\kappa_v<8\cdot10\cdot11/7000<1\).

There is a useful explicit inverse disk. For
\[
|\sigma-\sigma_0|\le10^{-3},
\]
write \(\beta=2\pi e^{2\sigma}\). Then
\[
\operatorname{Re}\beta>3.8,\qquad |\beta|<4.5,\qquad
|e^{-\beta}|<\frac1{40}.
\]
With \(S(\beta)=\sum_{n\ge1}\sigma_1(n)e^{-n\beta}\), the generating functions for \(\sum n^jq^n\) imply
\[
|S|<\frac1{30},\qquad |S'|<\frac1{25},\qquad
|S''|<\frac1{20}.
\tag{16}
\]
Writing \(Z=\Phi'\), direct differentiation gives
\[
Z''(\sigma)
=16\beta S+48\beta^2S'+16\beta^3S''-8\gamma\beta.
\]
Therefore
\[
|Z''(\sigma)|
<
16\frac{4.5}{30}
+48\frac{4.5^2}{25}
+16\frac{4.5^3}{20}
+8(0.3)(4.5)
=124.98<125.
\tag{17}
\]
In particular \(|Z'|>6-0.125>11/2\) on this disk.

On its boundary the linear term of \(Z(\sigma)-z_0\) has modulus greater than \(0.006\), and its remainder has modulus at most \(0.0000625\). Rouché's theorem consequently gives a unique analytic inverse
\[
Z(\sigma_\zeta)=\zeta,\qquad \sigma_{z_0}=\sigma_0,
\qquad |\zeta-z_0|<\frac1{200}.
\tag{18}
\]
Define
\[
k(\zeta)=\Phi(\sigma_\zeta)-\zeta\sigma_\zeta,\qquad
\kappa(\zeta)=-\Phi''(\sigma_\zeta).
\]
Then
\[
k'(\zeta)=-\sigma_\zeta,\qquad
k''(\zeta)=\frac1{\kappa(\zeta)},\qquad
|k''(\zeta)|<\frac2{11}.
\tag{19}
\]
Because \(k'(z_0)\) is real, integration twice along the vertical segment gives the lower bound
\[
\boxed{
\operatorname{Re}[k(z_0+it)-k(z_0)]
>-\frac{t^2}{11}
\qquad(0<|t|<1/200).
}
\tag{20}
\]
No fourth-derivative remainder is needed.

## Actual transform

For \(|t|\le10^{-5}\), the carrier has the actual saddle expansion
\[
\boxed{
H_{c,\gamma}(z_0+it)
=\sqrt{2\pi c}\,
\frac{a_0(2\pi e^{2\sigma_{z_0+it}})}
{\sqrt{\kappa(z_0+it)}}
e^{ck(z_0+it)}
\left(1+O(c^{-1})\right).
}
\tag{21}
\]
The square root agrees with the positive real value at \(t=0\), and the estimate is uniform on this fixed frequency interval.

Here is the contour justification for (21). At real tilt \(z_0\), strict concavity makes \(\sigma_0\) the unique global maximum. On the real part of the disk used above, the curvature is at least \(6-0.125\). Thus the real phase has a loss exceeding \(7\cdot10^{-7}\) outside \(|\sigma-\sigma_0|<5\cdot10^{-4}\). The hot and cold endpoints have decay of the form \(\exp(-C/\beta)\) and \(\exp(-C\beta)\), respectively, after increasing \(c\) by a fixed amount; these also control the amplitude in (13).

For \(|t|\le10^{-5}\), (17)–(18) imply
\[
|\sigma_{z_0+it}-\sigma_0|<2\cdot10^{-6}.
\]
Throughout the original disk, (15) and (17) give \(|Z'|<9\). A contour deformation confined to the disk, with connectors at distance \(5\cdot10^{-4}\) from the real saddle, therefore changes their real phase by less than \(10^{-7}\). The integrand is analytic there, since \(\operatorname{Re}\beta>0\). Meanwhile (20) puts the complex saddle's real phase loss below \(10^{-11}\). Hence the connecting pieces and the original exterior contour are uniformly exponentially smaller than the complex saddle.

The local analytic quadratic coordinate at \(\sigma_{z_0+it}\) now reduces the remaining integral to a Gaussian integral with a nonzero analytic amplitude. The curvature is bounded away from zero by (19). Expansion in that coordinate gives the displayed prefactor and relative \(O(c^{-1})\) error; the odd first correction integrates to zero. This proves (21) for the actual carrier integral at the stated fixed frequencies.

The nonzero prefactors in (21) contribute zero to \(c^{-1}\) times the logarithm of the modulus. Combining (11), (20), and (21), the limit in (5) equals
\[
\operatorname{Re}\{m(z_0+it_B)-m(z_0)
+k(z_0+it_B)-k(z_0)\}
>
\left(\frac{121}{1000}-10^{-6}-\frac1{11}\right)t_B^2
>\frac3{100}t_B^2.
\tag{22}
\]
This proves the claim.

## Consequence

The vacuum carrier suppresses this resonance, whereas its reflected primary carrier does not. The estimate (5) holds for the same fixed signed law and is independent of the odd multiplier. For shifted cubics with \(r>z_v\), multiplication by \(p_r(z_0+it_B)/p_r(z_0)\) only introduces a fixed nonzero factor and leaves the exponential rate unchanged.

Continuity gives a neighborhood of \(t_B\) on which the joint exponential rate remains positive. Consequently an absolute-value estimate centered on \(t=0\) along the vertical line \(\operatorname{Re}\zeta=-z_v\) cannot establish domination by that real saddle. This is a concrete obstruction to reusing the vacuum contour proof at the reflected primary.

The signed inverse integral can still exhibit oscillatory cancellation, and another contour can have different estimates. No negative primary action, complex-saddle dominance theorem, or exclusion of the remaining shifted-cubic interval is inferred from (5). The current result identifies precisely the failed contour estimate that such a sign proof would have to replace.

The later [positive-average obstruction](gamma-average-obstruction.md) excludes the fixed-polynomial family at thresholds at or below \((1/12+10^{-5})c\) by changing the carrier through a positive energy average; the sign of the reflected point-primary action remains unknown.

Only the displayed rational inequalities were checked with exact arithmetic. No parameter scan or certificate replay was used.
