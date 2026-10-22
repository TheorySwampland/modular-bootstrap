# Uniform control of growing Hermite order

Date: 2026-10-22. Status: the exact mixed HMR construction has positive real kernels and the correct degree balance uniformly when both the HMR parameter and the interpolation order grow. Its normalized multiplier converges to an elementary profile on physical saddle neighborhoods, so the denominator's proposed extensive angular and stationary gain disappears there. The remaining modular-orbit residues are not removed by this result; no new spectral bound or complete physical no-go is claimed.

The [entry](../ENTRY.md) was read in full. The argument uses the exact finite-parameter formula in [finite-parameter-kernel-ratio.md](finite-parameter-kernel-ratio.md), the algebraic branch from [mixed-kernel-pole-cancellation.md](mixed-kernel-pole-cancellation.md), and the accepted compact Barnes estimate. No numerical producer, previous certificate, or parameter scan is executed.

## Exact finite-parameter input

Fix \(0<\gamma<1/85\), and put

\[
A=744+i,
\qquad D(j)=(j-744)^2+1,
\qquad D_0=D(0)=553537.
\tag{1}
\]

Let \(u(j)>1\) for real \(j>0\) be the selected branch of

\[
j=256\frac{(u-1)^3}{u},
\tag{2}
\]

continued to \(\mathbb C\setminus(-\infty,0]\). Define the actual finite-parameter function

\[
g_d(u)=-\frac{R_{\gamma,d}}{R_{0,d}}
=-1+\frac{4\gamma d}{d+1}(1+2u)
\frac{J_d(u/4)}{B_d(u/4)}.
\tag{3}
\]

The exact hypergeometric functions \(J_d,B_d\) are given in the companion ratio note. For all sufficiently large real \(d\), (3) is analytic with real coefficients on a fixed disk slightly larger than \(|u|\le3.9\), and

\[
g_d(u)\longrightarrow-1+4\gamma+8\gamma u
\tag{4}
\]

there, together with every fixed derivative on smaller disks. All square-root factors have canceled exactly before (3) is used.

Let \(H_{m,d}\) be the real polynomial of degree at most \(2m-1\) interpolating \(g_d(u(j))\) at \(A,\bar A\), each to order \(m-1\). This is the exact interpolant used in the mixed kernel; neither the data nor the polynomial is replaced by its \(d=\infty\) limit.

## A contour beyond the nearest branch point

Use the fixed circle

\[
\Gamma:\quad |j-744|=800,
\qquad \Lambda:=800^2-1=639999.
\tag{5}
\]

Its interior reaches the negative real axis only along \([-56,0]\). Throughout the slit disk, \(|j|\le1544\), and (2) gives

\[
|u|\ge3.9
\quad\Longrightarrow\quad
|j|\ge256\frac{(3.9-1)^3}{3.9}>1544.
\tag{6}
\]

Thus the entire selected inverse image lies inside the compact domain controlled by (3)–(4). The finite-parameter positive-real pole near \(j=1728\) lies outside this domain and does not enter the argument.

For \(0<x\le56\), write

\[
u_+(x)=u(-x+i0),
\qquad
w_d(x)=\frac1\pi\operatorname{Im}g_d(u_+(x)).
\tag{7}
\]

The selected algebraic value has positive imaginary part. The vertical segment between \(\operatorname{Re}u_+(x)\) and \(u_+(x)\) stays in \(|u|<3.9\). By (4), increase a fixed threshold \(d_0\) so that

\[
4\gamma<\operatorname{Re}g_d'(u)<12\gamma
\tag{8}
\]

on all these segments, for every \(d\ge d_0\). Since \(g_d\) is real on the real axis,

\[
\boxed{
\frac{4\gamma}{\pi}\operatorname{Im}u_+(x)
\le w_d(x)
\le\frac{12\gamma}{\pi}\operatorname{Im}u_+(x).
}
\tag{9}
\]

This is a positive jump for the actual finite-\(d\) function on the short cut. It does not assert a global Pick representation. Near zero,

\[
w_d(x)=
g_d'(1)\frac{\sqrt3}{2\pi\,256^{1/3}}x^{1/3}
+O(x^{2/3}),
\tag{10}
\]

with a uniform error for \(d\ge d_0\), and \(g_d'(1)\) bounded above and below by positive constants.

## Exact Hermite decomposition

Start with the ordinary interpolation contour enclosing \(A,\bar A\) but not zero, and deform it to (5) with the negative cut removed. For every \(|j-744|>800\), this gives the exact identity

\[
\boxed{
\frac{H_{m,d}(j)}{D(j)^m}
=\mathcal C_{m,d}(j)+E_{m,d}(j),
}
\tag{11}
\]

where

\[
\mathcal C_{m,d}(j)=
\int_0^{56}\frac{w_d(x)}{(j+x)D(-x)^m}\,dx,
\]

\[
E_{m,d}(j)=\frac1{2\pi i}
\int_\Gamma
\frac{g_d(u(\zeta))}{D(\zeta)^m(j-\zeta)}\,d\zeta.
\tag{12}
\]

The outer contour uses the corresponding upper and lower limits at its negative-axis intersection. The cut contribution in (11) has the positive sign shown: the upper-minus-lower jump is subtracted when the original contour is enlarged. A small circle around zero contributes zero before any large-order limit is taken.

Uniform boundedness of (3) on this compact domain supplies a constant \(K\), independent of \(d\ge d_0\) and of \(m\), such that

\[
\boxed{
|E_{m,d}(j)|
\le\frac{K\Lambda^{-m}}
{\operatorname{dist}(j,\Gamma)}.
}
\tag{13}
\]

Here \(|D(\zeta)|\ge800^2-1=\Lambda\) on \(\Gamma\). This outer bound is smaller than the short-cut scale, since \(D_0<\Lambda\). The comparison would fail if one kept an interpolation contour of radius less than \(744\) and estimated only a compact Barnes error on that smaller contour.

## Uniform normalization

Define the positive scalar

\[
W_{m,d}=\int_0^{56}\frac{w_d(x)}{D(-x)^m}\,dx.
\tag{14}
\]

Equations (9)–(10) and \(D(-x)=D_0+1488x+x^2\) give constants \(c_1,c_2>0\) such that

\[
\boxed{
c_1D_0^{-m}m^{-4/3}
\le W_{m,d}\le
c_2D_0^{-m}m^{-4/3},
\qquad d\ge d_0,\quad m\ge1.
}
\tag{15}
\]

The constants may be enlarged to cover finitely many small \(m\). The same endpoint estimate bounds the first moment of the normalized measure in (14) by \(O(1/m)\), uniformly in \(d\). Consequently, on every compact set \(K_j\) outside the circle in (5),

\[
\frac{\mathcal C_{m,d}(j)}{W_{m,d}}
=\frac1j+O_{K_j}(m^{-1}).
\tag{16}
\]

Combining (13), (15), and (16), with \(\chi=D_0/\Lambda<1\), proves

\[
\boxed{
\frac{H_{m,d}(j)}{D(j)^mW_{m,d}}
=\frac1j+
O_{K_j}\bigl(m^{-1}+m^{4/3}\chi^m\bigr).
}
\tag{17}
\]

All constants are independent of \(d\ge d_0\). Cauchy's formula gives the same locally uniform convergence for every fixed derivative. Thus (17) is an actual joint estimate, including \(m\) proportional to \(d\); it is not a fixed-degree limit followed by a second limit.

For comparison between shifted channels, the local expansion (10) also gives uniformly

\[
W_{m,d}=
g_d'(1)\frac{\sqrt3\,\Gamma(4/3)}{2\pi\,256^{1/3}}
\left(\frac{D_0}{1488}\right)^{4/3}
D_0^{-m}m^{-4/3}
\bigl(1+O(m^{-1/3})\bigr).
\tag{18}
\]

In particular \(W_{m,d+3/2}/W_{m,d}\to1\) when both \(m,d\to\infty\), without a restriction on their relative rates.

## Actual growing-order positivity and degree

For real \(j\ge1728\), the positive term in (11) satisfies

\[
\mathcal C_{m,d}(j)\ge\frac{W_{m,d}}{j+56},
\qquad
\operatorname{dist}(j,\Gamma)=j-1544.
\]

Since \((j+56)/(j-1544)\) is uniformly bounded on this half-line, (13)–(15) imply

\[
\boxed{
H_{m,d}(j)>0\quad(j\ge1728),
\qquad d\ge d_0,\quad m\ge m_0,
}
\tag{19}
\]

for one fixed \(m_0\). The exact mixed real kernel is

\[
Q_{m,d}(x)=
\frac{H_{m,d}(j(x))Q_{0,d}(x)+Q_{\gamma,d}(x)}
{D(j(x))^m}.
\tag{20}
\]

After increasing \(d_0\) to include the imported global HMR positivity threshold, (19) proves

\[
\boxed{Q_{m,d}(x)>0\quad(0<x<1),
\qquad d\ge d_0,\quad m\ge m_0.}
\tag{21}
\]

No compact real interval or endpoint is omitted. For the finitely many orders below \(m_0\), the preceding fixed-order theorem can be included by a further increase of \(d_0\), if desired.

Taking the coefficient of \(j^{-1}\) in (11) yields

\[
[j^{2m-1}]H_{m,d}
=W_{m,d}+O(\Lambda^{-m})>0
\tag{22}
\]

under the same large-parameter conditions. Thus the exact degree is \(2m-1\), uniformly in the growing-order regime. The [degree and swapping argument](mixed-kernel-degree.md) applies with its full cost: the maximal extra balance remains \(s^1\), with parameter shift \(-3/2\), and its channel parity is reversed. The old inverse-only balance \(s^{2m}\) is not recovered. Bare invariant division retains the standard parity and stronger vertical decay.

## Exact kernel profile at physical saddles

Let \(K_z\) be a compact physical saddle neighborhood, on the chosen analytic germs of the kernels, such that its \(j\)-image lies outside (5) and the limiting beta amplitude is nonzero. The accepted compact Barnes estimate then bounds the exact ratio \(R_{\gamma,d}/R_{0,d}\) uniformly there for all sufficiently large \(d\). Since \(|D(j)|>\Lambda\), its additional term after division by \(D(j)^mW_{m,d}\) is exponentially small. Equation (17) therefore gives for the actual bare mixed kernel

\[
\boxed{
\frac{R_{m,d}(z)}{W_{m,d}R_{0,d}(z)}
\longrightarrow\frac1{j(z)}
}
\tag{23}
\]

locally uniformly with every fixed derivative as \(d,m\to\infty\), with no order-of-limits restriction. With the maximal extra balance, the right side is \(s(z)/j(z)\). A common positive numerator multiplies both sides and does not change this ratio statement.

The reflected primary and real vacuum saddles of the established contact construction satisfy the separation required in this paragraph. For example, \(v\in[.89718,.89720]\) implies \(s_v<.093\) and

\[
j(v)=j(1-v)
>256\frac{(.907)^3}{(.093)^2}>20000>1544.
\tag{24}
\]

Small fixed saddle neighborhoods therefore lie outside (5). Equation (23) applies on those neighborhoods while leaving every remote pole in place.

For the complementary pair, construct the interpolant separately at each actual \(d_k\), retain its correct parity and \([256s]^{-k}\), and normalize by the positive \(W_{m,d_0}\). Equation (18) makes the relative normalizations tend to one. The limiting local amplitude is the beta amplitude times the elementary profile in (23), with the actual complementary factor. No common finite-\(d\) interpolant or parameter has been substituted.

## Consequence and remaining action

After the positive scalar normalization is removed, (23) has bounded logarithmic derivatives on these physical saddle neighborhoods. In particular it supplies no angular or stationary contribution proportional to the central charge when \(m\asymp C\). The inverse denominator's proposed extensive gain is canceled by its exact high-degree interpolation numerator. This conclusion is now proved at the actual finite parameters in the joint regime, rather than inferred from the algebraic Barnes-limit model.

This is not yet a sign theorem for the whole functional. The four unselected upper-half-plane poles remain, and their orders still grow with \(m\). Their complete principal parts, the actual deformation windings, and the full null factor \((1-e^{2\pi i\tau})^2\) in the vacuum must be retained. Those residues may dominate a local saddle even though (23) holds near it. No new spectral bound and no general physical no-go for all mixed kernels follow from local profile convergence alone.

The established universal upper bound remains unchanged. The new results are exact growing-order real-kernel positivity, the retained degree and swapping cost, and collapse of the proposed local phase gain with no hidden exchange of limits.

The separate [real-temperature repair obstruction](real-temperature-repair-obstruction.md) concerns positive real-thermal evaluation corrections to the preceding raw compact-pole functional; it does not identify those corrections with the changed mixed kernels studied here.
