# A common curved reservoir for integer-spin repair

A front of constant canonical height repairs the actual deficit on every fixed compact macroscopic subset of the physical interior, including nonzero-spin rows. The sourcewise causal growth is largest on the scalar path. Consequently the same uniform initializer error rate used for the scalar repair suffices for all these spins, with a reserve margin of \(0.118481931569\ldots\).

The construction uses the exact integer-row operator and its causal inverse. Its cutoff follows the curved canonical-height front; it does not approximate that front by a fixed parabolic depth. The ordinary gap and protected atom are preserved, and both components of every tilted window cancel exactly.

This note restricts the source to a fixed macroscopic physical-interior collar. It does not claim uniform control arbitrarily close to the spin edge, where density prefactors require additional estimates. The [polynomial edge-collar extension](curved-window-edge-collar.md) supplies the corresponding extension and modular realization interface. No inverse-energy bound is proved here.

The [entry](../ENTRY.md) was reread in full. The fixed operator, ordinary-density construction, and exact two-channel identity are those of [integer-window-repair.md](integer-window-repair.md). The actual initializer and its complete anchor estimate are those of [annulus-reservoir-geometry.md](annulus-reservoir-geometry.md). Only the sourcewise Green estimate and the new curved-front geometry are developed below.

## Source and coordinate

Fix

$$
\kappa=.15,\qquad \beta=.36,\qquad
g=\kappa a,\qquad C=\beta a,\qquad
\lambda=4\pi.
\tag{1}
$$

For an integer-spin physical point, write

$$
z=\frac J2,\qquad
R=\sqrt{C^2-CE+z^2},\qquad
b_C(E,J)=\frac{E+\sqrt{E^2-J^2}}2.
\tag{2}
$$

The shaped band has \(R\ge0\), and its physical interior is \(R+|z|<C\). The quantity \(b_C\), which in fact depends only on \(E,J\), is the canonical height. The other chiral height is
\[
c_C=\frac{E-\sqrt{E^2-J^2}}2,
\]
so

$$
E=b_C+c_C,\qquad z^2=b_Cc_C,\qquad
R^2=(C-b_C)(C-c_C),\qquad 0\le c_C\le b_C<C.
\tag{3}
$$

Choose a fixed \(H\) and a fixed collar size \(\delta>0\) with

$$
\kappa(1+\kappa)<H<\frac{\beta}{1+\beta},
\tag{4}
$$

for example \(H=.18\). Let \(\mu\) be the positive ordinary deficit measure on any selected portion of

$$
g\le b_C\le Ha,\qquad R+|z|\le C-\delta a.
\tag{5}
$$

It may occupy all integer rows meeting this set. Their number is \(O(a)\). For the actual known-anchor initializer, take the positive part of the difference between a fixed canonical floor and its current numerator, restricted to (5). The protected atom is excluded from this ordinary measure.

For any sufficiently small fixed \(\eta>0\), the established complete initializer estimate gives, in this collar, a pointwise ordinary-density bound of the form

$$
\operatorname{poly}_{\delta}(a)
\exp[(R_0+\eta)a],
\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots.
\tag{6}
$$

The anchor is chosen before the charge limit. For \(H\) satisfying (4), it can be chosen so that the actual macroscopic-interior deficit above height \(Ha\) vanishes. The canonical main term has action \(4\pi\sqrt{b_C/a}\), while the complete initializer error and MWK remainder have smaller rates there. The collar makes the conversion between ordinary density and numerator polynomial. Thus (5) covers the relevant actual deficit in any fixed macroscopic-interior collar.

## Sourcewise causal growth

Use the fixed operators

$$
h=\frac12,\qquad N=98,\qquad M=R^{65},\qquad
K=S+S^{-1}-2\cos\!\left(h\sqrt{\lambda^2-\partial_R^2}\right).
\tag{7}
$$

The causal inverse \(G_N\) of \(K^N\) has a positive locally finite measure kernel. For a row difference \(j\), its exact positive expansion is

$$
G_{N,j}
=\sum_{k\ge0}
\binom{N+|j|+k-1}{|j|+k}
\binom{N+k-1}{k}
H_{h(N+|j|+2k)},
\tag{8}
$$

where

$$
dH_l(T)
=\delta_l(dT)
+\mathbf1_{T>l}
\frac{\lambda l I_1(\lambda\sqrt{T^2-l^2})}
{\sqrt{T^2-l^2}}\,dT.
\tag{9}
$$

Here \(T=R_s-R\) is the decreasing-depth time. Formula (8) follows by expanding the two factors of
\[
\bigl[2\cosh(h\sqrt{s^2-\lambda^2})-2\cos\theta\bigr]^{-N}
\]
before taking the row Fourier coefficient and inverse Laplace transform.

For fixed \(N\), the coefficients in (8) and the number of contributing terms are polynomial in \(1+T\). Every term has \(l\ge h|j|\). Therefore the exponential rate from a source \((R_s,z_s)\) to a causally reachable observation point \((R,z)\) is at most

$$
\lambda\tau(s,d),\qquad
\tau(s,d)=\sqrt{(R_s-R)^2-(z_s-z)^2}.
\tag{10}
$$

This statement includes the delayed atoms in (9): their weights are polynomial, and their exponential rate is no larger than (10). For example, the variation of a kernel on a unit time interval is bounded by a polynomial times the corresponding exponential with the interval's upper time endpoint.

The operator \(K^N\) has fixed finite total variation and shifts \((R,z)\) by a bounded amount. Applying it after a cutoff changes (10) by at most \(O(\sqrt a)=o(a)\), uniformly on bounded macroscopic regions, including near a characteristic boundary. Away from that boundary the change is only \(O(1)\). The power ratio \(R^{65}/R_s^{65}\) is bounded on the regions used below.

Consequently the sourcewise rate of the complete signed donor operation is bounded by

$$
\text{source rate}+\lambda\tau(s,d)+o(a).
\tag{11}
$$

The \(O(a)\) source rows, radial integrations, ordinary-measure conversions, and fixed-degree coefficients contribute only polynomial factors in the collar. This estimate retains the displacement in spin; replacing \(\tau\) by \(R_s-R\) would discard the useful geometry.

## Canonical height increases along a causal path

Introduce elliptic coordinates in the physical interior:

$$
R=C\cos\sigma\cos\delta_1,\qquad
z=C\sin\sigma\sin\delta_1,\qquad
|\delta_1|\le\sigma<\frac\pi2.
\tag{12}
$$

The canonical height is
\[
b_C=C\sin^2\sigma,
\]
and the other height is \(C\sin^2\delta_1\). The light-cone coordinates satisfy

$$
R+z=C\cos(\sigma-\delta_1),\qquad
R-z=C\cos(\sigma+\delta_1).
\tag{13}
$$

Along a future causal path, \(R\) decreases and \(|dz|\le-dR\). Thus both \(R+z\) and \(R-z\) are nonincreasing. Since \(0\le\sigma\pm\delta_1<\pi\), both angles in (13) are nondecreasing, and hence \(\sigma\) is nondecreasing. In particular, canonical height never decreases along the causal propagation.

The metric in these coordinates is

$$
dR^2-dz^2
=C^2(\sin^2\sigma-\sin^2\delta_1)
(d\sigma^2-d\delta_1^2).
\tag{14}
$$

Parameterizing a nonconstant causal path by its increasing \(\sigma\), its proper time is at most

$$
\begin{aligned}
\int C
\sqrt{\sin^2\sigma-\sin^2\delta_1}
\sqrt{1-(d\delta_1/d\sigma)^2}\,d\sigma
&\le C\int\sin\sigma\,d\sigma\\
&=\sqrt{C(C-b_s)}-\sqrt{C(C-b_d)}.
\end{aligned}
\tag{15}
$$

The physical diamond is convex, so the straight causal segment between source and donor stays in it. Applying (15) to that segment proves the endpoint estimate

$$
\boxed{
\tau(s,d)\le
\sqrt{C(C-b_s)}-\sqrt{C(C-b_d)}.
}
\tag{16}
$$

Equality is attained on the scalar path. The inequality extends continuously to the physical boundary as an action statement, but no boundary-density estimate is inferred from that extension.

## The optimal constant-height front

Choose a front \(b_C=B=ba\), where \(H<b<\beta\). Its canonical action is independent of spin:

$$
\mathcal S_{\rm can}
=2\pi\bigl(\sqrt{(E+J)/a}+\sqrt{(E-J)/a}\bigr)
=4\pi\sqrt b.
\tag{17}
$$

For a source of height at least \(\kappa a\), (16) bounds the donor cost by the scalar worst case. Combining (6), (11), and (16), the reserve margin is at least

$$
\Delta(b)-\eta,\qquad
\Delta(b)
=4\pi\left[
\sqrt b+\sqrt{\beta(\beta-b)}
-\sqrt{\beta(\beta-\kappa)}
-\sqrt{\kappa(1+\kappa)}
\right].
\tag{18}
$$

The quantity \(\sqrt b+\sqrt{\beta(\beta-b)}\) is strictly concave and has its unique maximum at

$$
b_*=\frac{\beta}{1+\beta}
=.264705882352\ldots.
\tag{19}
$$

At this common front,

$$
\boxed{
\Delta_*=
4\pi\left[
\sqrt{\beta(1+\beta)}
-\sqrt{\beta(\beta-\kappa)}
-\sqrt{\kappa(1+\kappa)}
\right]
=.118481931569\ldots>0.
}
\tag{20}
$$

Thus the uniform rate \(R_0+\eta\) is sufficient for every source spin in (5). No anisotropic improvement of that rate is required in this macroscopic-interior problem. The scalar path at source height \(\kappa a\) attains the worst action comparison, so the bound is sharp for this class of constant-height fronts.

In particular, the limiting source point \(R_s/a=\beta-\kappa,\ z_s/a=\kappa\) near the spin edge does not create an action deficit. It obeys the same inequality. The difficulty in a thinner edge collar concerns prefactors and ordinary-density conversion, not a failure of (20).

## Exact curved cutoff

Let

$$
\chi(R,J)=\mathbf1_{\{b_C(E(R,J),J)<B\}},
\qquad B=b_*a,
\tag{21}
$$

on the physical region, with an arbitrary bounded zero extension outside it. This sharp bounded cutoff is admissible: the operator \(K^N\) has a finite measure kernel, so its commutator with \(\chi\) requires no derivative of \(\chi\).

The branch in (21) matters. The quadratic expression

$$
D_B(R,z)=\frac{R^2}{C-B}+\frac{z^2}{B}-C
\tag{22}
$$

vanishes on the front, but \(D_B>0\) also includes a component where both chiral heights exceed \(B\). In the physical region, the correct low-height component is

$$
b_C<B
\quad\Longleftrightarrow\quad
D_B>0\ \text{and}\ |z|<B.
\tag{23}
$$

Indeed, after multiplication by \(B(C-B)\), the left side of (22) becomes \(C(B-b_C)(B-c_C)\). The additional condition in (23) removes the component \(b_C,c_C>B\).

For the actual multirow ordinary source, set

$$
W=G_N*(M^{-1}\mu),\qquad
y=M K^N(\chi W)=\mu-\nu,\qquad
\nu=-M[K^N,\chi]W.
\tag{24}
$$

The source satisfies \(\chi=1\) for large \(a\), because \(H<b_*\). Its canonical height is below the cutoff by a fixed macroscopic amount.

The cutoff region has \(R\ge C-B>0\). Hence \(\chi W\) has compact support bounded away from zero. The donor commutator is supported on a bounded stencil neighborhood of the curved front. Within the fixed collar, canonical height is a smooth function with uniformly bounded coordinate derivatives, so

$$
b_C=B+O_\delta(1)
\quad\text{on }\operatorname{supp}\nu.
\tag{25}
$$

The sourcewise causal cone is preserved by the final \(K^N\) operation. More explicitly, the delay of \(G_N\) gives
\[
R+h|J-J_s|\le R_s-Nh
\]
before that operation, while the stencil of \(K^N\) has radius \(Nh\). Thus every final point satisfies

$$
R+h|J|\le R_s+h|J_s|\le C-\delta a.
\tag{26}
$$

All donor points therefore stay in the same macroscopic physical-interior collar. Their reference-density conversions remain polynomial, and their height is \(b_*a+O(1)\). The donor and source regions are disjoint for large \(a\).

The exact annihilator identity from the integer repair note applies to the bounded compact function \(\chi W\), regardless of the shape of its cutoff. Therefore

$$
\int V_\theta\,dy=0
\qquad\text{for every finite real }\theta,
\tag{27}
$$

with both actual window components included. Convolution of the bounded source densities with locally finite measures, followed by the finite-measure operator \(K^N\), produces ordinary bounded row densities. No new atoms are introduced.

## Reserve and gap

Choose \(\eta<\Delta_*\), also small enough for the source support statement above. Equations (11), (16), and (25) show that the negative donor part is bounded by the canonical density times

$$
\exp[-(\Delta_*-\eta+o(1))a],
\tag{28}
$$

uniformly on its support. This remains true after summing the polynomial number of source rows and integrating their bounded energy ranges. The actual initializer agrees with its positive canonical density there to relative exponential accuracy, since the donor height \(b_*\) is strictly above \(\kappa(1+\kappa)\) and the collar excludes the spin edge. Consequently a fixed canonical floor survives every removal.

On the selected deficit region, \(y=\mu\) adds exactly the missing floor density. The part \(\nu_-\) is additional positive mass on the donor front. The donor has \(E\ge b_C=b_*a+O(1)>g\), and the source already has \(E\ge b_C\ge g\). Hence the ordinary gap \(g\) is unchanged. The protected scalar atom is untouched.

This repairs every selected actual deficit in a fixed macroscopic-interior collar with one common front and exact integer-row window identities. Deficits in a thinner spin-edge collar and the exterior of the modular realization remain separate tasks. The proper-time reserve margin does not itself estimate the ordinary inverse energy.
