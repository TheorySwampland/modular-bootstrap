# Fixed-spin thermal capacity for an infinite packet

For every actual spectrum in the stated class, at fixed charge \(a>0\) and fixed integer spin \(J\), the primary thermal sum satisfies

$$
\boxed{\qquad
Q_J(y):=\sum_{\alpha:J_\alpha=J}d_\alpha e^{-2\pi yE_\alpha}
\sim\frac{\sqrt y}{\sqrt{2a}}e^{2\pi a/y}
\qquad(y\downarrow0).
\qquad}
\tag{1}
$$

The complete vacuum quartet and the uncensored support are essential inputs to the derivation below. No parity symmetry or integrality is needed. The estimate is canonical, retaining a thermal average in energy, and makes no assertion about a pointwise density in a short energy interval.

One consequence sharpens the preceding infinite-packet obstruction. At any fixed spin, a prescribed integer packet with counts

$$
p_n=\left\lceil A n^{-p}e^{4\pi\sqrt{an}}\right\rceil
\quad\text{at }E=n+x_0
\tag{2}
$$

cannot be contained in a positive modular spectrum if \(p<1\), or if \(p=1\) and \(A>1/2\). Moreover, for every actual reference spectrum its all-level planting norm is infinite when \(p<1\), and at \(p=1\) that norm is at least \(2A\). Starting the packet at any finite later index does not change these conclusions.

The [entry](../ENTRY.md) was reread in full. The spectral class is the [authoritative problem](../input/59-integral-modular-extremal-gap.md). The planting norm and its exact bounded relative-coefficient interpretation are in [gap-loss integer reserve](gap-loss-integer-reserve.md). The earlier spin-summed obstruction in [actual support planting norm](actual-support-planting-norm.md) detects the weaker critical-power range \(p<1/4\). Spin-resolved Cardy estimates have a broader Tauberian treatment in [Pal–Sun, 1910.07727](https://arxiv.org/abs/1910.07727); the fixed-spin canonical estimate and its normalization are proved directly here for the adopted class.

## Cold control with the complete vacuum

Use shifted energy \(E=\Delta-a\), and put

$$
\begin{aligned}
\widehat Z(x+iy)
&=\sqrt y\left[V_a(x,y)+Q(x,y)\right],\\
V_a(x,y)
&=e^{2\pi ay}
\left(1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y}\right),\\
Q(x,y)
&=\sum_\alpha d_\alpha e^{-2\pi yE_\alpha}
e^{2\pi i xJ_\alpha}.
\end{aligned}
\tag{3}
$$

The reduced function \(\widehat Z=\sqrt y|\eta|^2Z\) is invariant under the modular group. The defining support gives \(E_\alpha\ge|J_\alpha|\ge0\). Thus at any fixed \(y_0>0\), absolute thermal convergence gives

$$
|Q(x,y)|\le Q(0,y_0)<\infty
\qquad(y\ge y_0),
\tag{4}
$$

uniformly in the angle. In particular, with \(\eta_a=\min\{a,1\}>0\),

$$
\widehat Z(x+iy)
=\sqrt y\,e^{2\pi ay}
\left[1+O_Z(e^{-2\pi\eta_a y})\right]
\qquad(y\to\infty),
\tag{5}
$$

uniformly in \(x\). The two null terms and their product in (3) have not been removed; they enter the exponentially smaller term in (5). A possible scalar primary at \(E=0\) also belongs to that error. The constants may depend on this fixed spectrum and fixed charge. No uniform large-charge error is asserted.

On the standard fundamental domain, where \(y\ge y_0=\sqrt3/2\), the same argument gives

$$
|\widehat Z(x+iy)|\le C_Z\sqrt y\,e^{2\pi ay}.
\tag{6}
$$

This bound uses positivity only to replace the absolute primary sum by the thermal sum. It would also hold for any signed expansion with absolute thermal convergence and the same polar vacuum, with a different constant.

## A single dominant cusp

Take \(-1/2\le x\le1/2\), and let \(y\downarrow0\). On the short interval \(|x|\le\sqrt3y\), the transformed height under \(S\) is

$$
y_S=\frac{y}{x^2+y^2}\ge\frac1{4y}.
\tag{7}
$$

Using (5), modularity, and any integer translation needed for the transformed real part, one obtains

$$
y^{-1/2}\widehat Z(x+iy)
=\frac{\exp[2\pi ay/(x^2+y^2)]}{\sqrt{x^2+y^2}}
\left[1+O_Z(e^{-\pi\eta_a/(2y)})\right]
\tag{8}
$$

uniformly on this interval.

For the complementary angles, map \(x+iy\) to the fundamental domain by a matrix with lower row \((c,d)\). For small \(y\) its \(c\) cannot be zero. If \(|c|\ge2\), the resulting height is at most \(1/(4y)\). If \(|c|=1\), the nearest integer denominator on this half-period is \(d=0\); outside \(|x|<\sqrt3y\) this gives the same upper bound. Every other integer denominator only decreases that height. Hence the chosen fundamental-domain height obeys

$$
\frac{\sqrt3}{2}\le y_\gamma\le\frac1{4y},
\qquad
\left|y^{-1/2}\widehat Z(x+iy)\right|
\le\frac{C_Z}{y}e^{\pi a/(2y)}.
\tag{9}
$$

This controls every other rational cusp together; neither an unproved uniform angular vacuum dominance nor an infinite cusp sum is needed.

Fourier extraction is legitimate by absolute thermal convergence. It gives

$$
Q_J(y)
=\int_{-1/2}^{1/2}y^{-1/2}\widehat Z(x+iy)
e^{-2\pi iJx}\,dx-V_{a,J}(y),
\tag{10}
$$

where the exact vacuum coefficient is
\[
V_{a,J}(y)
=\mathbf1_{J=0}\left[e^{2\pi ay}+e^{2\pi(a-2)y}\right]
-\mathbf1_{|J|=1}e^{2\pi(a-1)y}.
\]
It stays bounded as \(y\downarrow0\) at fixed charge.

In the integral from (8), set \(x=v y^{3/2}\). After dividing by \(\sqrt y e^{2\pi a/y}\), its integrand is

$$
\mathbf1_{|v|\le\sqrt3/\sqrt y}
\frac{\exp[-2\pi a v^2/(1+yv^2)]}{\sqrt{1+yv^2}}
e^{-2\pi i(Jy^{3/2})v}.
\tag{11}
$$

Its absolute value is bounded by \(e^{-\pi a v^2/2}\). Dominated convergence gives the Gaussian Fourier transform, while (9) and the vacuum coefficient are exponentially smaller. More generally, uniformly for integer \(J\) satisfying \(|J|y^{3/2}\le T\), with any fixed \(T<\infty\),

$$
\boxed{
Q_J(y)
=\frac{\sqrt y}{\sqrt{2a}}e^{2\pi a/y}
\left[e^{-\pi J^2y^3/(2a)}+o_Z(1)\right].
}
\tag{12}
$$

Uniformity follows from convergence of the nonoscillatory factors in (11) in \(L^1(dv)\), so the difference of their Fourier transforms is uniformly bounded by the same vanishing norm. The Gaussian is bounded below on this compact scaled-spin interval, so an equivalent relative-error form is also valid there. Formula (1) follows at fixed \(J\). This statement retains thermal energy averaging, even though the spin is projected exactly.

## The critical packet comparison

Fix an integer \(J_0\), a finite onset \(R\), a constant \(x_0\) such that \(n+x_0\ge|J_0|\) for \(n\ge R\), and \(A,\sigma>0\), \(p\in\mathbb R\). Consider

$$
P=\sum_{n\ge R}
\left\lceil A n^{-p}e^{\sigma\sqrt n}\right\rceil
\delta_{(n+x_0,J_0)}.
\tag{13}
$$

It is locally finite and converges thermally at every positive temperature. Its fixed-spin transform satisfies

$$
P_{J_0}(y)
\sim
2A\sqrt\pi\left(\frac\sigma2\right)^{1-2p}
(2\pi y)^{2p-3/2}e^{\sigma^2/(8\pi y)}.
\tag{14}
$$

To derive this, replace the sum by its Laplace integral and put \(n=r^2\). The integrand becomes \(2A r^{1-2p}e^{\sigma r-2\pi yr^2}\), with saddle \(r=\sigma/(4\pi y)\) and Gaussian width of order \(y^{-1/2}\). In the original \(n\) coordinate the width is of order \(y^{-3/2}\), so the mesh-one sum has the same leading term. The omitted finite prefix is negligible; the fixed shift gives \(e^{-2\pi yx_0}=1+o(1)\); ceilings contribute only \(O(y^{-1})\). These statements hold for every fixed real \(p\).

At the critical exponent \(\sigma=4\pi\sqrt a\), equations (1) and (14) give

$$
\boxed{
\frac{P_{J_0}(y)}{Q_{J_0}(y)}
\sim 2A a^{1-p}y^{2p-2}.
}
\tag{15}
$$

If an actual positive spectrum contains \(P\), this ratio is at most one. It follows that

$$
\sigma\le4\pi\sqrt a;
\qquad
\sigma=4\pi\sqrt a
\Longrightarrow
\left[p>1\ \text{or}\ (p=1\text{ and }A\le1/2)\right].
\tag{16}
$$

For \(\sigma>4\pi\sqrt a\), the ratio already diverges exponentially in \(1/y\). At the critical exponent and \(p<1\), it diverges polynomially. Equation (16) is only necessary: the boundary value \(A=1/2,p=1\) and all subcritical cases are not claimed feasible by this comparison alone.

## All-level planting norm

The sharper obstruction also concerns the exact bounded relative-coefficient norm, not merely literal inclusion. For an actual positive reference \(\nu\), define

$$
\Lambda_\nu(P)=\sup_F\frac{|P(F)|}{\nu(|F|)}
\tag{17}
$$

over the full physical crossing span. If this is finite, the same Hahn–Banach argument gives a real \(u\in L^\infty(\nu)\), with \(\|u\|_\infty=\Lambda_\nu(P)\), such that \(P+u\nu\) has zero crossing response. This argument applies to (13): its action on every physical test is defined by absolute thermal convergence; finite total variation is not required.

Let \(H\) be that homogeneous modular signed spectrum, without a vacuum. It has uncensored support and absolute thermal convergence. On the fundamental domain its reduced function is bounded by \(C_H\sqrt{y_\gamma}\), since its absolute primary thermal sum decreases with height. For \(x\in[-1/2,1/2]\) and sufficiently small \(y\), every modular image height is at most \(1/y\). Thus the ordinary Fourier coefficient obeys

$$
|H_{J_0}(y)|\le\frac{C_H}{y}.
\tag{18}
$$

On the other hand,
\[
P_{J_0}(y)=H_{J_0}(y)-(u\nu)_{J_0}(y)
\le C_H/y+\|u\|_\infty\nu_{J_0}(y).
\]
The reference transform in (1) grows exponentially. Consequently

$$
\Lambda_\nu(P)
\ge\limsup_{y\downarrow0}
\frac{P_{J_0}(y)}{\nu_{J_0}(y)}.
\tag{19}
$$

Combining (15) and (19) proves

$$
\boxed{
\begin{aligned}
\Lambda_\nu(P)&=\infty,
&&\sigma>4\pi\sqrt a,
\ \text{or }\sigma=4\pi\sqrt a,\ p<1,\\
\Lambda_\nu(P)&\ge2A,
&&\sigma=4\pi\sqrt a,\ p=1.
\end{aligned}}
\tag{20}
$$

All statements hold for every actual reference at fixed charge, every fixed spin, and every finite starting index. A finite extra packet, including a new low-energy unit, does not alter the divergent or critical asymptotic ratio.

The companion [infinite packet inclusion theorem](infinite-packet-inclusion.md) supplies actual integer spectra containing such scalar packets at every rate \(\sigma=q\sqrt a\) with fixed \(q<4\pi\), and at the critical rate when \(p>5\), after the stated onset. The strict exponential threshold is therefore reached from below by actual inclusions. The interval of critical powers between the necessary bound here and that sufficient moment budget remains unresolved; the power \(5\) is not a proposed sharp boundary.

This strengthens the earlier total-thermal critical-power obstruction by using exact spin projection. It does not give a finite-packet obstruction, an upper bound on the primary gap, or a charge-uniform statement for arbitrary families of spectra. The proof uses only the complete vacuum, modularity, physical support and thermal convergence; its conclusions apply to the positive-real class as well. No numerical experiment or independent audit was performed.
