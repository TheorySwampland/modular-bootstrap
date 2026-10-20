# Angular bandwidth of the leading MWK source

At energy \(E=ax\), the exact leading MWK source has angular bandwidth of order \(\sqrt a\). Its normalized cosine moment can be computed uniformly on that scale, including the vacuum null factors and the actual integer-spin sum:

$$
\boxed{
C_{a,m}(x)=(-1)^m
\left[
\exp\left(-\frac{2m^2}{\pi a\sqrt x}\right)
+O_T(a^{-1})
\right],
\qquad 0\le m\le T\sqrt a.
}
\tag{1}
$$

The error is uniform for \(x\) in a fixed compact subset of \((0,\infty)\) and fixed \(T\). In particular, harmonics \(m=o(\sqrt a)\) retain normalized moment of magnitude tending to one. This explains why the earlier growing angular families with \(m\le a^\eta\), \(\eta<1/4\), cannot be regarded as exhausting the angular content of the raw source.

This is a diagnostic of the leading untransported MWK density. It is not an obstruction to the actual all-spin compensator and does not estimate the complete inverse response. The [entry](../ENTRY.md) was read in full. The leading source formula and its null factors are those used in [angular-null-window.md](angular-null-window.md); the new calculation is the uniform integer-spin angular moment.

## Exact weight

For \(a>2\), define

$$
D_a(u)=\cosh(2\pi\sqrt{au})
-\cosh(2\pi\sqrt{(a-2)u}),
\qquad u\ge0.
\tag{2}
$$

The leading positive MWK numerator is
\(2D_a(E+J)D_a(E-J)\). Including the reference density at \(E=ax\), set

$$
w_{a,J}(x)
=\frac{2D_a(ax+J)D_a(ax-J)}
 {\sqrt{(ax)^2-J^2}},
\qquad |J|<ax,\quad J\in\mathbb Z.
\tag{3}
$$

At a possible physical endpoint \(|J|=ax\), use its limiting value zero. No mass is assigned to a nonzero-spin edge.

If \(p_L=\sqrt{E+J}\), \(p_R=\sqrt{E-J}\), and \(\theta_J\in[0,\pi/2]\) is their momentum angle, then \(\cos2\theta_J=J/E\). Thus

$$
\begin{aligned}
C_{a,m}(x)
&=\frac{\sum_{|J|\le ax}w_{a,J}(x)\cos(4m\theta_J)}
 {\sum_{|J|\le ax}w_{a,J}(x)},\\
4m\theta_J&=2m\arccos\frac{J}{ax}.
\end{aligned}
\tag{4}
$$

The sum includes both spin signs.

## Central Gaussian with the null factors

Put

$$
A_a(u)=2\pi\sqrt{au},\qquad
B_a(u)=2\pi\sqrt{(a-2)u},\qquad
\delta_a(u)=A_a(u)-B_a(u).
\tag{5}
$$

The useful exact factorization is

$$
D_a(u)=\frac12e^{A_a(u)}
 (1-e^{-\delta_a(u)})
 (1-e^{-A_a(u)-B_a(u)}).
\tag{6}
$$

For \(J=\sqrt a\,t\), uniformly on bounded \(t\)-intervals,

$$
A_a(ax+J)+A_a(ax-J)
=4\pi a\sqrt x-\alpha_xt^2+O(t^4/a),
\qquad
\alpha_x=\frac{\pi}{2x^{3/2}}.
\tag{7}
$$

The paired factors \(1-e^{-\delta_a(ax\pm J)}\) have an even central expansion. Their relative error is \(O((1+t^2)/a)\), and their leading product is
\((1-e^{-2\pi\sqrt x})^2\). The second pair in (6) differs from one exponentially little in the central region. Finally,

$$
\frac1{\sqrt{(ax)^2-J^2}}
=\frac1{ax}\bigl(1+O(t^2/a)\bigr).
\tag{8}
$$

Consequently the exact weights have the Gaussian approximation

$$
w_{a,J}(x)
=\frac{e^{4\pi a\sqrt x}}a
\frac{(1-e^{-2\pi\sqrt x})^2}{2x}
e^{-\alpha_xJ^2/a}
\left[1+O\left(\frac{1+t^2+t^4}{a}\right)\right]
\tag{9}
$$

in Gaussian-weighted discrete \(L^1\). This last qualification includes the tails: one need not assert a relative approximation at an extreme spin edge.

For completeness, the exact null factors give a convenient global dominating bound. Since

$$
\frac{1-e^{-\delta_a(u)}}{\sqrt u}
\le2\pi(\sqrt a-\sqrt{a-2})=O(a^{-1/2}),
\tag{10}
$$

the denominator in (3) is canceled at each edge. The elementary concavity bound

$$
\sqrt{1+s}+\sqrt{1-s}\le2-\frac{s^2}{4},
\qquad |s|\le1,
\tag{11}
$$

then gives

$$
0\le w_{a,J}(x)
\le \frac Ca e^{4\pi a\sqrt x}
e^{-\alpha_xJ^2/a}.
\tag{12}
$$

The constants are uniform on the chosen compact \(x\)-interval. Taylor expansion on, for example, \(|J|\le ax/2\), followed by (12) on its complement, justifies (9) with total relative error \(O(a^{-1})\).

The denominator in (4) is therefore

$$
\sum_Jw_{a,J}(x)
=e^{4\pi a\sqrt x}a^{-1/2}
\frac{(1-e^{-2\pi\sqrt x})^2}
 {\sqrt2\,x^{1/4}}
\bigl[1+O(a^{-1})\bigr].
\tag{13}
$$

In particular, the vacuum null factor remains nonzero and explicit throughout the calculation.

## Uniform harmonic scale

For \(|J|\le ax/2\),

$$
4m\theta_J
=m\pi-\frac{2mJ}{ax}
+O\left(\frac{m|J|^3}{a^3}\right).
\tag{14}
$$

When \(m\le T\sqrt a\) and \(J=\sqrt a\,t\), the last error is \(O_T(|t|^3/a)\). The Gaussian bound makes its contribution to the normalized moment \(O_T(a^{-1})\). Using (9), it remains to evaluate the exact Gaussian integer sum

$$
\begin{aligned}
&\sum_{J\in\mathbb Z}
\exp\left(-\frac{\alpha_xJ^2}{a}
+\frac{2imJ}{ax}\right)\\
&\qquad=
\sqrt{\frac{\pi a}{\alpha_x}}
\sum_{k\in\mathbb Z}
\exp\left[
-\frac{a}{4\alpha_x}
\left(\frac{2m}{ax}-2\pi k\right)^2
\right].
\end{aligned}
\tag{15}
$$

This is the Gaussian Poisson identity. The \(k=0\) term, divided by the zero-frequency sum, is

$$
\exp\left(-\frac{m^2}{a x^2\alpha_x}\right)
=\exp\left(-\frac{2m^2}{\pi a\sqrt x}\right).
\tag{16}
$$

All nonzero aliases are \(O(e^{-ca})\), uniformly for \(m\le T\sqrt a\). The omitted physical-spin tails also have exponentially small Gaussian mass. Equations (13)–(16) prove (1).

Thus, for any integer sequence with \(m/\sqrt a\to t\),

$$
(-1)^m C_{a,m}(x)
\longrightarrow
\exp\left(-\frac{2t^2}{\pi\sqrt x}\right).
\tag{17}
$$

This limit concerns normalized moments of the raw leading source at a fixed scaled energy. The compensated source adds a different signed density on its target interval, and inverse-energy duality weights its angular directions by the actual operator. Neither effect is included in (17). The [complete low spectral reduction](full-boundary-frame.md) identifies an \(O(a^2)\)-dimensional space where the remaining full source estimate must be made; the angular limit alone does not determine the projection onto that space.
