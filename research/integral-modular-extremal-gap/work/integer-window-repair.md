# An exact integer-row window repair

The actual scalar deficit can be filled by a bounded ordinary response on integer-spin rows which cancels both components of every tilted window exactly. Its negative part lies on a fixed-width parabolic-depth slab and is exponentially smaller than the available canonical reserve. The finite gap and protected scalar atom are preserved. No sampling or angular approximation enters the construction.

This is an integer-row band response, not an atomic integral spectrum. Its ordinary inverse and complete threshold anchor still require a useful energy bound. Nonzero-spin deficits outside the donor slab and the new exterior response are not settled by the window identities.

The [entry](../ENTRY.md) was reread in full. The two exact channels are those in [integer-window-transform.md](integer-window-transform.md). The actual deficit and floor are defined in [scalar-annulus-redistribution.md](scalar-annulus-redistribution.md), and the complete initializer estimate and available reserve are those in [annulus-reservoir-geometry.md](annulus-reservoir-geometry.md). The new construction replaces the continuous-spin propagation of [continuous-window-repair.md](continuous-window-repair.md) by an exact causal operator on integer rows.

## A finite propagation annihilator

Fix

$$
n=32,\qquad q=n+\frac32,\qquad
\lambda=4\pi,\qquad h=\frac12,\qquad
m=2n+1=65,\qquad N=3n+2=98.
\tag{1}
$$

At fixed outer band \(C\), use
\[
R=\sqrt{C^2-CE+J^2/4}.
\]
The physical interior is \(R+h|J|<C\). Ordinary row measures will be written in \(dR\), with counting measure in \(J\). Define

$$
\begin{aligned}
\Phi_\xi(R,J)
&=e^{ihJ\xi}G_q\!\left(\frac{R^2(\lambda^2-\xi^2)}4\right),
\qquad G_q(w)={}_0F_1(;q;w),\\
M&:f(R,J)\longmapsto R^m f(R,J).
\end{aligned}
\tag{2}
$$

The two exact window channels test a response against \(\Phi_\xi\) and \(M\Phi_\xi\). Let \(S\) shift \(J\) by one, and put

$$
\begin{aligned}
\mathcal C_h&=\cos\!\left(h\sqrt{\lambda^2-\partial_R^2}\right),\\
K&=S+S^{-1}-2\mathcal C_h,\qquad Q=K^N M.
\end{aligned}
\tag{3}
$$

The radial cosine has the finite signed measure kernel

$$
d\mathcal C_h(r)
=\frac12\bigl(\delta_{-h}+\delta_h\bigr)(dr)
-\mathbf1_{|r|<h}
\frac{\lambda h\,J_1(\lambda\sqrt{h^2-r^2})}
{2\sqrt{h^2-r^2}}\,dr.
\tag{4}
$$

The apparent endpoint singularity is removable. Formula (4) follows by differentiating the sine propagator \(\frac12\mathbf1_{|r|<h}J_0(\lambda\sqrt{h^2-r^2})\) with respect to \(h\). In particular \(K\) is a finite-total-variation convolution operator in \(R,J\), is self-adjoint in ordinary measure, and has support
\[
|r|+h|j|\le h.
\]
Its \(N\)-th power has support \(|r|+h|j|\le Nh=49\) and fixed finite total variation. These constants depend on \(n,\lambda,h\), not on the charge.

For every real \(\xi\),

$$
\boxed{Q\Phi_\xi=Q(M\Phi_\xi)=0.}
\tag{5}
$$

To prove this, first take \(\alpha=\sqrt{\lambda^2-\xi^2}\ne0\). Since \(q-1=n+\frac12\), the elementary half-integer formula for \(I_{n+1/2}\) gives

$$
R^mG_q(R^2\alpha^2/4)
=e^{\alpha R}P_n(R,\alpha)
+e^{-\alpha R}\widetilde P_n(R,\alpha),
\tag{6}
$$

where the two expressions are polynomials of degree at most \(n\) in \(R\), with coefficients depending on \(\alpha\). Multiplication by another \(R^m\) raises their degrees to at most \(3n+1=97\).

The operator \(K\) kills the free plane wave \(e^{\pm\alpha R+ihJ\xi}\), because
\[
\cos\!\left(h\sqrt{\lambda^2-\alpha^2}\right)=\cos(h\xi).
\]
On a polynomial in \(R\) times that plane wave, \(K\) lowers the polynomial degree by at least one. This follows either by expanding its entire constant-coefficient symbol around \(\pm\alpha\), or by commuting its finite convolution kernel through the polynomial. Consequently \(K^{98}\) kills both expressions required in (5). Analyticity extends the identity to \(\xi=\pm\lambda\). The functions \(R^mG_q(R^2\alpha^2/4)\) themselves are entire in \(R\), so the intermediate half-integer formula causes no boundary issue at zero.

Thus every compact ordinary response of the form

$$
y=Q^*v=M K^N v
\tag{7}
$$

annihilates both channels exactly, provided its physical support is admitted. The remaining task is to prescribe its low scalar part and control its donor density.

## An explicit causal inverse

Use decreasing \(R\) as future time, and write \(T=R_{\rm source}-R\). Let \(\theta\) be the Fourier variable dual to the integer row. For a Laplace variable \(s\) with \(\operatorname{Re}s>\lambda\), the symbol of \(K\) is

$$
\widehat K(s,\theta)
=2\cos\theta-2\cosh\!\left(h\sqrt{s^2-\lambda^2}\right).
\tag{8}
$$

Put \(\kappa_s=h\sqrt{s^2-\lambda^2}\), with positive real part. The coefficient on row \(J\) of its inverse is

$$
\frac{-e^{-|J|\kappa_s}}{2\sinh\kappa_s}
=-\sum_{\ell\ge0}
e^{-(|J|+2\ell+1)h\sqrt{s^2-\lambda^2}}.
\tag{9}
$$

The Fourier series identity here is the elementary Poisson kernel
\[
\sum_{J\in\mathbb Z}e^{-|J|\kappa_s}e^{iJ\theta}
=\frac{\sinh\kappa_s}{\cosh\kappa_s-\cos\theta}.
\]

For \(b>0\), define the positive measure

$$
dH_b(T)
=\delta_b(dT)
+\mathbf1_{T>b}
\frac{\lambda b\,I_1(\lambda\sqrt{T^2-b^2})}
{\sqrt{T^2-b^2}}\,dT.
\tag{10}
$$

Its Laplace transform is \(e^{-b\sqrt{s^2-\lambda^2}}\). One direct derivation starts with
\[
\int_b^\infty e^{-sT}
I_0(\lambda\sqrt{T^2-b^2})\,dT
=\frac{e^{-b\sqrt{s^2-\lambda^2}}}{\sqrt{s^2-\lambda^2}}
\]
and differentiates with respect to \(b\), including the endpoint term. The initial identity follows by the modified-Bessel series or by the scalar wave resolvent.

The exact causal inverse of \(K\) therefore has negative measure kernels

$$
dG_{1,J}(T)
=-\sum_{\ell\ge0}dH_{(|J|+2\ell+1)h}(T).
\tag{11}
$$

For each bounded time interval, only finitely many terms and rows occur. Its support obeys
\[
T\ge h(|J|+1).
\]
The Laplace and row Fourier transforms prove \(K G_1=\delta_{T=0,J=0}\). This convolution is well-defined even though \(K\) has radial support on both sides of zero: its range is \(h\), while \(G_1\) starts at time \(h\).

Let \(G_N=G_1^{*N}\), with convolution in time and row. Since \(N=98\) is even, \(G_N\) is a positive locally finite measure array, and

$$
K^N G_N=\delta,\qquad
\operatorname{supp}G_N
\subset\{T\ge h(|J|+N)\}.
\tag{12}
$$

There is no extra charge exponent from the \(98\) convolutions. Indeed, for some fixed \(c,d\),

$$
\sum_J\int_{[0,T]}e^{-\lambda t}|dG_{1,J}(t)|
\le c(1+T)^d.
\tag{13}
$$

To see this, the number of allowed pairs \((J,\ell)\) through time \(T\) is \(O((1+T)^2)\). Moreover \(I_1(x)/x\le I_0(x)/2\le e^x/2\), so each density in (10), after multiplication by \(e^{-\lambda t}\), has a polynomial integral bound. Weighted convolution now gives

$$
\boxed{
\sum_J |G_{N,J}|([0,T])
\le c_N(1+T)^{dN}e^{\lambda T}.
}
\tag{14}
$$

The exponential factor is \(e^{\lambda T}\), not \(e^{N\lambda T}\). The fixed polynomial degree can be large; only its independence of the charge is used.

## Prescribing the actual scalar deficit

Let

$$
d\mu=f(R)\,dR\,\delta_{J,0},\qquad
f\ge0,\qquad f\in L^\infty,\qquad
\operatorname{supp}f\subset[R_s^-,R_s^+]\subset(0,C).
\tag{15}
$$

No smoothing of \(f\) is required. Define

$$
W=G_N*(M^{-1}\mu).
\tag{16}
$$

In the decreasing-\(R\) convention, this means integrating \(R_{\rm source}=R+T\). Local finiteness of \(G_N\) makes every \(W_J\) an ordinary bounded radial density on bounded radial intervals. Equations (12) and (16) imply

$$
M K^N W=\mu,\qquad
R+h|J|\le R_s^+-Nh
\quad\text{on }\operatorname{supp}W.
\tag{17}
$$

Choose a donor depth \(R_d<R_s^-\), separated from the source by more than \(Nh+1\). Take \(0\le\chi\le1\), equal to zero for \(R\le R_d-1\) and one for \(R\ge R_d+1\). Put

$$
\boxed{
y=M K^N(\chi W)=\mu-\nu,\qquad
\nu=-M[K^N,\chi]W.
}
\tag{18}
$$

The source is unchanged because \(\chi=1\) on its support. Since \(K^N\) has radial range \(49\), the signed donor is supported on

$$
|R-R_d|\le50.
\tag{19}
$$

Both \(W\) and the application of \(K^N\) are ordinary density operations: a bounded function is convolved with finite measures and multiplied by bounded cutoffs. Thus \(\nu_J(R)\) is a bounded ordinary density on every row. No derivative of the actual deficit or differentiated characteristic measure appears.

The diamond support of \(K^N\), combined with (17), gives

$$
R+h|J|\le R_s^+
\quad\text{on }\operatorname{supp}y.
\tag{20}
$$

Hence all intermediate and final points remain in the physical interior if \(R_s^+<C\). Only finitely many rows occur. Also \(\chi W\) has compact support bounded away from \(R=0\), for the large-charge application below.

By (5), (7), and (18),

$$
\int \Phi_\xi\,dy=0,\qquad
\int M\Phi_\xi\,dy=0
\quad\text{for every real }\xi.
\tag{21}
$$

The exact two-channel equivalence therefore proves

$$
\boxed{
\int V_\theta\,dy=0
\quad\text{for every finite real }\theta.
}
\tag{22}
$$

This includes both actual Bessel components and their normalization. It is an identity on the integer rows themselves.

## Density cost

Assume \(R_s^\pm,R_d\asymp a\) and
\[
\|f\|_\infty\le\operatorname{poly}(a)e^{sa}.
\]
For the values of \(W\) used in the donor slab, the largest elapsed time is \(R_s^+-R_d+O(1)\). Equations (14), (16), and the fixed total variation of \(K^N\) give

$$
\boxed{
\sup_{R,J}|\nu_J(R)|
\le\operatorname{poly}(a)
\exp\!\left[sa+\lambda(R_s^+-R_d)+o(a)\right].
}
\tag{23}
$$

Multiplication and division by \(R^{65}\) cost only fixed powers on these intervals. The conversion back to ordinary energy density is
\[
|dE|=\frac{2R}{C}\,dR
\]
at fixed integer \(J\). Conversion from ordinary density to the reference numerator costs only polynomial factors on the compact physical-interior donor region. Thus (23) is a pointwise numerator bound as well.

## Application to the initialized scalar row

Fix

$$
\kappa=.15,\qquad \beta=.36,\qquad
g=\kappa a,\qquad C=\beta a,\qquad
R_*=\sqrt{\beta(\beta-\kappa)}.
\tag{24}
$$

For a fixed canonical floor fraction \(0\le\varepsilon<1\), take the actual scalar deficit
\[
d_a(E)=\bigl(\varepsilon\rho^{(1)}_{a,0}(E)-r_{a,0}(E)\bigr)_+
\]
of the specified remote-anchor initializer. The established estimate gives support in \((g,.18a)\) and the pointwise ordinary-density bound with rate

$$
R_0+\eta,\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots,
\tag{25}
$$

for any sufficiently small fixed \(\eta>0\), after the corresponding fixed anchor choice. Its ordinary measure \(d_a(E)dE/E\) is of the form (15). In particular,
\[
R_s^+\le R_*a.
\]
Use this actual measure as \(\mu\); if it vanishes, take the zero response. No positive envelope, radial padding, or low-spin spreading is needed.

Set

$$
R_d=.7R_*a,\qquad L=.3R_*.
\tag{26}
$$

The donor slab (19) and cone (20) have limiting physical support

$$
.2571\le E/a\le .276,\qquad
|J|/a\le 2L=.164972725018\ldots,
\qquad E/a-|J|/a\ge .111027274981\ldots.
\tag{27}
$$

The fixed radial width \(100\) changes these limits only by \(O(a^{-1})\). The least canonical action on this support is

$$
S_{\min}
=2\pi\left[\sqrt{.276+2L}+\sqrt{.276-2L}\right]
=6.266002854734\ldots.
\tag{28}
$$

Indeed, at fixed \(R/a\) the canonical action decreases with \(|J|\), as shown in the continuous repair note, so the cone endpoint determines the minimum.

The pointwise donor rate in (23) is at most

$$
R_0+\eta+4\pi L
=6.255759902696\ldots+\eta.
\tag{29}
$$

Thus the strict margin before the anchor loss is

$$
\boxed{
S_{\min}-R_0-4\pi L=.010242952037\ldots>0.
}
\tag{30}
$$

Choose \(\eta\) smaller than this margin and small enough for the stated scalar support estimate. The actual initializer agrees with its positive canonical density to relative exponential accuracy on this donor region: its shaped radius is strictly above \(.1725\), and it stays away from the spin edge. Consequently \(\nu_+\), the removed mass, is exponentially smaller than the available density after the fixed floor is reserved. The part \(\nu_-\) is additional positive mass.

On the original scalar deficit, \(y=\mu\) adds exactly the missing floor density. The donor has energy at least \(.2571a+O(1)>g\), so \(y\) vanishes below \(g\). Every part is an ordinary density; the protected atom at \(E=g,J=0\) is unchanged. On the donor rows the prescribed floor survives for all sufficiently large \(a\). Existing nonzero-spin deficits elsewhere are unchanged and are not claimed to be repaired here.

## Remaining modular step

The result is an explicit exact integer-row response with the actual scalar source, bounded signed donor density, canonical reserve control, and simultaneous cancellation of the whole tilted-window family. It removes the sampling and two-component matching obstruction for this band-design problem.

An ordinary inverse can realize a prescribed band response with a complete remote threshold anchor, but the resulting seed energy and exterior density must still be controlled for this particular response. Exact vanishing of (22) is not a coercive estimate for that inverse. No useful inverse-energy upper bound, full nonzero-spin repair, atomic multiplicity statement, or higher-gap modular spectrum is asserted here.
