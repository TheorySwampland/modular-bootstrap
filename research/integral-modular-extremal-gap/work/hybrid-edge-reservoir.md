# A hybrid repair of the spin-edge deficit

The fixed canonical-height front repairs the actual annular deficit outside a selected direct positive fill. The fill comprises an exponentially thin strip on every row and the remaining polynomial strip on sufficiently high-spin rows. The causal remainder then has a positive reserve margin on the whole donor, including its exponentially thin physical-edge region. No change of the front or integer-row annihilator is needed.

This is a statement about the prescribed band response. Every full tilted window vanishes on its causal part. The direct positive fill generally has nonzero window pairings; its complete inverse, threshold correction and exterior response require a separate estimate. No full inverse-energy cap is asserted here.

The [entry](../ENTRY.md) was reread for this batch. The construction and its exact support identities are those of [curved window edge collar](curved-window-edge-collar.md), using [integer window repair](integer-window-repair.md). The additional argument is a sharper proper-time estimate for sources close to a physical edge, followed by two comparisons with the actual donor reserve.

## Initializer and split

Fix a collar power \(L>0\), a floor fraction \(0\le\varepsilon<1\), and

$$
\kappa=.15,\qquad \beta=.36,\qquad H=.18,
\qquad D=\kappa a,\qquad C=\beta a,\qquad \lambda=4\pi.
\tag{1}
$$

Write \(r_{{\rm init},J}(E)\) for the actual initialized numerator. The argument uses the uniform complete initializer estimate

$$
|r_{\rm init}-\rho_a^{\rm MWK}|
\le\operatorname{poly}(a,E)e^{(R_0+\eta)a+o(a)},
\qquad R_0=\lambda\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots,
\tag{2}
$$

where \(0\le\eta<.05\). The fixed remote-anchor initializer in [annulus reservoir geometry](annulus-reservoir-geometry.md) supplies (2) with any sufficiently small fixed \(\eta>0\), after choosing that initializer once. Equation (13) of [minimum-energy anchor](minimum-energy-anchor.md) supplies (2) with \(\eta=0\) for its single specified initializer. Thus the proof applies to both versions without treating an estimating parameter as a change of the initializer.

Use the coordinates

$$
\begin{aligned}
b(E,J)&=\frac{E+\sqrt{E^2-J^2}}2,
&z&=\frac J2,\\
R&=\sqrt{C^2-CE+z^2},
&\delta&=E-|J|,\\
\ell&=C-R-|z|,
&d\omega_J(E)&=\frac{dE}{\sqrt{E^2-J^2}}.
\end{aligned}
\tag{3}
$$

The physical interior is \(R+|z|<C\), and \(\Omega_C=\{b<C\}\). The following identities hold there:

$$
\ell=\frac{C\delta}{C-|z|+R},
\qquad
d\omega_J=\frac{2R}{C\sqrt{E^2-J^2}}\,dR.
\tag{4}
$$

The latter formula uses the positive measure under the decreasing radial change of variable. Let the actual full annular deficit be

$$
d\mu_{a,J}
=\mathbf1_{\Omega_C\setminus\Omega_D}
  \bigl(\varepsilon\rho^{(1)}_{a,J}-r_{{\rm init},J}\bigr)_+
  \,d\omega_J.
\tag{5}
$$

This is an ordinary measure; the protected scalar atom is excluded. It need not have a nonzero leading rate and can vanish.

Choose the fixed strip exponent

$$
\chi=.8.
\tag{6}
$$

Assign directly to a positive fill the set

$$
\mathcal D_a
=\{0<\delta<e^{-\chi a}\}
\cup
\{0<\delta<a^{-L},\ |J|\ge2Ha\}.
\tag{7}
$$

The split of the actual measure is

$$
\mu_a^{\rm dir}=\mathbf1_{\mathcal D_a}\mu_a,
\qquad
\mu_a^{\rm c}=\mu_a-\mu_a^{\rm dir}
=\mu_a^{\rm bulk}+\mu_a^{\rm edge},
\tag{8}
$$

where the bulk has \(\delta\ge a^{-L}\), and the middle edge part has

$$
e^{-\chi a}\le\delta<a^{-L},
\qquad |J|<2Ha.
\tag{9}
$$

Sets of measure zero on the split boundaries may be assigned either way. The direct fill adds positive density and exactly supplies the missing floor on its selected set.

The accepted canonical and MWK bounds are

$$
\begin{aligned}
\rho^{(1)}_{a,J}(E)
&\ge c(E^2-J^2)(a+E+1)^{-4}
       e^{\lambda\sqrt{ab(E,J)}},\\
|\rho^{\rm MWK}_{a,J}(E)-\rho^{(1)}_{a,J}(E)|
&\le\operatorname{poly}(a,E)e^{2\pi\sqrt{aE}}.
\end{aligned}
\tag{10}
$$

They give the already established bulk support \(D\le b\le Ha\), because
\[
\lambda\sqrt H-R_0=.112253825014\ldots>\eta.
\]
For (9), the row restriction alone gives
\[
b=\frac{|J|+\delta+\sqrt{2|J|\delta+\delta^2}}2
\le Ha+o(a).
\]
Both parts therefore lie at height \(D\le b\le Ha+o(a)\). On the edge part, \(|J|\asymp a\), and its distance from the corresponding exact edge point is \(o(a)\). More precisely, for \(J>0\),

$$
z_s\ge\kappa a-o(a),\qquad z_s\le Ha,
\qquad R_s\le C-z_s,
\qquad (C-z_s)-R_s=o(a).
\tag{11}
$$

The negative-spin statement is its reflection. Equation (2), the smaller MWK remainder rate on this source, and (4) yield

$$
\left\|\frac{d\mu_a^{\rm edge}}{dR\,d\#J}\right\|_\infty
\le\operatorname{poly}_{L,\eta}(a)
 e^{(R_0+\eta+\chi/2)a+o(a)}.
\tag{12}
$$

The loss \(\chi/2\) comes solely from \(\delta^{-1/2}\). There are \(O(a)\) source rows. At every finite \(a\), this ordinary source density is bounded and has positive distance from the physical edge.

## Fixed causal repair

Keep the accepted integer-row operators

$$
h=\frac12,\qquad N=98,\qquad M=R^{65},
\qquad
K=S+S^{-1}-2\cos\!\left(h\sqrt{\lambda^2-\partial_R^2}\right),
\tag{13}
$$

and the causal inverse \(G_N\) of \(K^N\). Let

$$
b_* =\frac{\beta}{1+\beta}=.264705882352\ldots,
\qquad B=b_*a,
\qquad \Xi=\mathbf1_{\{b<B\}},
\tag{14}
$$

with the low-height branch in the physical diamond and its bounded zero extension. The same bounded sharp cutoff works for both source parts. Define

$$
\begin{aligned}
W_a&=G_N*(M^{-1}\mu_a^{\rm c}),\\
y_a^{\rm c}&=MK^N(\Xi W_a)=\mu_a^{\rm c}-\nu_a,\\
\nu_a&=-M[K^N,\Xi]W_a
=\nu_a^{\rm bulk}+\nu_a^{\rm edge}.
\end{aligned}
\tag{15}
$$

The source lies a fixed macroscopic height below \(B\). The delay of \(G_N\) exactly pays for the final finite convolution range, so every contributing source and final donor satisfy

$$
R_s-R_d\ge|z_s-z_d|,
\qquad \ell_d\ge\ell_s.
\tag{16}
$$

The donor lies within a fixed \((R,z)\) neighborhood of the front. Uniformly up to its endpoints,

$$
b_d=B+O(\sqrt a),\qquad
R_d\ge C-B-O(1),\qquad |z_d|\le B+O(1).
\tag{17}
$$

The \(O(\sqrt a)\) height error allows for the tangency of the front to the physical edge. It changes its canonical action by \(o(a)\).

Equations (4) and (16) also give a uniform constant \(c_*>0\) such that

$$
\delta_d\ge c_*\delta_s.
\tag{18}
$$

Indeed \(\ell_s\ge\delta_s/2\), while \(\delta_d=\ell_d(C-|z_d|+R_d)/C\) and the last factor is bounded below by \(2(\beta-b_*)/\beta+o(1)>0\). Thus the edge donor still has \(\delta_d\ge c_*e^{-\chi a}\). The bulk donor retains a polynomial collar, as in the accepted proof.

The kernel \(K^N\) has fixed finite total variation. No derivative of \(\Xi\), or inverse width of the exponential strip, enters (15). Its outputs are ordinary bounded row densities at each finite \(a\); the causal part has no physical-edge pole. The compact support of \(\Xi W_a\) stays away from \(R=0\). The exact two-channel annihilator identity therefore gives

$$
\int V_\theta\,dy_a^{\rm c}=0
\quad\text{for every finite real tilt }\theta,
\tag{19}
$$

including both components of the full fixed-\(C\) window.

## Proper time from an edge source

The accepted sourcewise Green bound has exponential cost

$$
\lambda\tau(s,d)+o(a),
\qquad
\tau(s,d)=\sqrt{(R_s-R_d)^2-(z_s-z_d)^2}.
\tag{20}
$$

The allowance \(o(a)\) is uniform on the bounded macroscopic region and includes the final finite stencil. The delayed atoms of the Green measure satisfy the same upper bound. The number of source rows, kernel coefficients and radial integrations contribute polynomial factors. These statements remain valid for the bounded source in (12).

First consider an exact positive-edge source
\[
(R_s,z_s)=((\beta-s)a,sa),\qquad \kappa\le s\le H,
\]
and a causally reachable point on \(b=B\). In elliptic coordinates write
\[
R_d/a=\beta\cos\sigma_*\cos\alpha,
\qquad z_d/a=\beta\sin\sigma_*\sin\alpha,
\qquad
\sigma_*=\arcsin\sqrt{b_*/\beta}.
\]
Set \(\sigma_s=\arcsin\sqrt{s/\beta}\) and \(v=(\sigma_*+\alpha)/2\). Causality is exactly \(\sigma_s\le v\le\sigma_*\), and direct multiplication of the two light-cone differences gives

$$
\frac{\tau(s,d)}a
=2\sqrt\beta\sin(\sigma_*-v)
       \sqrt{\beta\sin^2v-s}.
\tag{21}
$$

For a fixed donor, the derivative of \(\tau^2/a^2\) with respect to \(s\) is \(-2(\beta-R_d/a-z_d/a)\le0\). Thus the largest edge-source cost occurs at the smallest source height. A useful analytic bound avoids maximizing (21) numerically. Put \(w=v-\sigma_s\) and \(\Delta=\sigma_*-\sigma_s\). Since
\[
\sin^2(\sigma_s+w)-\sin^2\sigma_s
=\sin(2\sigma_s+w)\sin w\le w,
\]
one obtains

$$
\frac{\tau(s,d)}a
\le2\beta(\Delta-w)\sqrt w
\le\frac{4\beta}{3\sqrt3}\Delta^{3/2}.
\tag{22}
$$

The maximum in the second inequality is at \(w=\Delta/3\). Consequently every actual source in (11), and every donor in (17), satisfies

$$
\frac{\tau(s,d)}a\le T_*+o(1),
\qquad
T_*=
\frac{4\beta}{3\sqrt3}
\left(
\arcsin\sqrt{b_*/\beta}
-\arcsin\sqrt{\kappa/\beta}
\right)^{3/2}
=.0522258506665\ldots.
\tag{23}
$$

To pass to the actual source, move it radially outward to its same-spin exact edge point; this can only increase its causal proper time. Its edge height is at least \(\kappa a-o(a)\). The finite front neighborhood and this \(o(a)\) height change are absorbed in (23). Reflection proves the same result for negative-spin sources.

The canonical action on the front is

$$
S_* =\lambda\sqrt{b_*}=6.465344342217\ldots,
\qquad
S_*-R_0-\lambda T_*=.589849246315\ldots.
\tag{24}
$$

## Reserve away from the edge

Fix the donor separation scale

$$
\varepsilon_0=.001.
\tag{25}
$$

On the donor subset \(\delta_d\ge\varepsilon_0a\), all canonical density factors in the radial coordinate have polynomial lower bounds. Equations (10) and (17) therefore give
\[
\frac{\rho^{(1)}_a\,d\omega}{dR\,d\#J}
\ge\operatorname{poly}(a)^{-1}e^{S_*a+o(a)}.
\]
Combining (12), (20) and (23), the edge donor's absolute ordinary density has rate at most \(R_0+\eta+\chi/2+\lambda T_*\). Its reserve margin is

$$
S_*-R_0-\frac\chi2-\lambda T_*-\eta
=.189849246315\ldots-\eta>0.
\tag{26}
$$

The initialized reserve agrees with the canonical density here to relative exponential accuracy, by (2) and (10).

## Reserve close to the edge

Consider a donor with \(\delta_d<\varepsilon_0a\). A positive-edge source in (11) cannot contribute to the negative-edge part of this region. In fact its light-cone coordinate obeys
\[
R_s-z_s\le C-2\kappa a+o(a),
\]
and causality makes \(R-z\) nonincreasing. At a negative-edge donor, however,
\[
R_d-z_d=C-\ell_d,
\qquad
\ell_d\le
\left(\frac{\beta}{2(\beta-b_*)}+o(1)\right)\delta_d
<.002a
\]
for large \(a\). This contradicts the preceding upper bound. Reflection handles a negative source.

It remains to consider source and donor near the same positive edge. Replace the actual source by its exact edge point \((C-s,s)\), now using the unscaled \(s=z_s\ge\kappa a-o(a)\). Its proper time satisfies the exact identity

$$
\tau_{\rm edge}^2
=\ell_d(C-2s-R_d+z_d),
\qquad
C\delta_d=\ell_d(C-z_d+R_d).
\tag{27}
$$

The first factor in parentheses is nonnegative on the causal cone. Their ratio is at most two whenever
\[
3(z_d-R_d)\le C+2s.
\]
This holds uniformly on (17) for large \(a\), since

$$
4\beta+2\kappa-6b_*
=.151764705882\ldots>0.
\tag{28}
$$

Thus the actual proper time is bounded by

$$
\tau(s,d)\le\sqrt{2C\delta_d}
\le a\sqrt{2\beta\varepsilon_0},
\tag{29}
$$

before the harmless \(o(a)\) allowance for the Green stencil in (20).

The exponential collar (18) gives \(E_d^2-J_d^2\ge\operatorname{poly}(a)^{-1}e^{-\chi a}\). From (10) and (4), the canonical ordinary radial density is consequently at least

$$
\frac{\rho^{(1)}_a\,d\omega}{dR\,d\#J}
\ge\operatorname{poly}(a)^{-1}
 e^{(S_*-\chi/2)a+o(a)}.
\tag{30}
$$

Its numerator is at least \(\operatorname{poly}(a)^{-1}e^{(S_*-\chi)a+o(a)}\). The actual initialized numerator still agrees with it to relative exponential accuracy: the error comparison has margin

$$
S_*-\chi-R_0-\eta
=.446138641442\ldots-\eta>0,
\tag{31}
$$

and the MWK remainder has the smaller rate at most \(S_*/\sqrt2+o(1)<S_*-\chi\).

The edge donor itself has ordinary density rate at most \(R_0+\eta+\chi/2+\lambda\sqrt{2\beta\varepsilon_0}\). Comparing with (30) gives

$$
\begin{aligned}
S_*-R_0-\chi
-\lambda\sqrt{2\beta\varepsilon_0}-\eta
&=.108947534351\ldots-\eta\\
&>0.
\end{aligned}
\tag{32}
$$

The two appearances of \(\chi/2\) have different origins: the source ordinary-density upper bound and the donor canonical-density lower bound. Both are included in (32).

## Resulting band response

The accepted bulk argument gives reserve margin \(.118481931569\ldots-\eta\) and remains unchanged. Equations (26) and (32) bound the additional edge donor. By linearity of (15), their sum spends an exponentially vanishing fraction of the actual reserve:

$$
\left|\frac{d\nu_a}{d\omega}\right|
\le o(1)\bigl(r_{\rm init}-\varepsilon\rho_a^{(1)}\bigr)
\quad\text{on its support}.
\tag{33}
$$

The expression on the right is positive there for sufficiently large \(a\). The constants may depend on the fixed floor, collar power and initializer choice. The strict common choice \(0\le\eta<.05\) is sufficient for every displayed comparison.

Define the full prescribed band correction by

$$
y_a^{\rm hyb}
=\mu_a^{\rm dir}+y_a^{\rm c}
=\mu_a-\nu_a.
\tag{34}
$$

The source term supplies the actual missing floor everywhere in the annulus, and (33) preserves the floor on the donor. The causal source has height at most \(Ha+o(a)\), while the donor has height \(b_*a+o(a)\), so those two supports are separated. All added or removed density has \(E\ge b\ge D\), the protected scalar atom is unchanged, and no new atom is introduced. The direct fill is positive even where its support overlaps the donor neighborhood.

At each finite charge the causal density is a legitimate band Hilbert-space input: its support is bounded, has finitely many rows, and remains at positive distance from the physical edge. This assertion introduces no estimate on its full inverse energy.

The window identity for the hybrid response is precisely

$$
\int V_\theta\,dy_a^{\rm hyb}
=\int V_\theta\,d\mu_a^{\rm dir}.
\tag{35}
$$

Thus the causal part of the remaining all-row deficit is now controlled up to an exponential collar with the original front. The complete modular realization must retain the direct fill's generally nonzero window and threshold coupling, as well as its exterior response. Those quantities are not set to zero by (19), and the actual weighted source moment needed for an inverse cap has not been bounded here.
