# Curved window repair up to a polynomial spin-edge collar

The common canonical-height front repairs the actual deficit on every integer-spin row in the outer annulus, after removing an arbitrarily thin fixed polynomial collar of the physical spin edge. The donor stays at least a comparable distance from the edge and is exponentially smaller than the actual available canonical reserve. This extends the macroscopic-interior result of [curved window reservoir](curved-window-reservoir.md). It does not complete the omitted edge collar or prove the full inverse-energy cap.

The [entry](../ENTRY.md) was reread for this batch. The initializer is the specified small-band remote-anchor initializer of [annulus reservoir geometry](annulus-reservoir-geometry.md). The canonical lower bound and MWK remainder are those of [quantitative lower bound](quantitative-lower.md) and the accepted [vacuum estimate](../input/paper/appendices/D-global-estimates.tex). The exact integer-row operator is [integer window repair](integer-window-repair.md). Only the extension and its inverse interface are derived here.

## Actual source

Fix a collar power \(L>0\), a floor fraction \(0\le\varepsilon<1\), and

$$
\kappa=.15,\qquad \beta=.36,\qquad
D=\kappa a,\qquad C=\beta a,\qquad
H=.18,\qquad \lambda=4\pi.
\tag{1}
$$

Write \(r_{{\rm init},J}(E)\) for the continuous numerator of the fixed initializer. For each small fixed \(\eta>0\), choose its propagation coefficient and complete remote anchor once, as in the cited initializer note, so that its error relative to MWK has rate at most

$$
R_0+\eta,
\qquad R_0=\lambda\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots.
\tag{2}
$$

This is not an endpoint estimate for an unspecified anchor. Define the canonical height and radial coordinate by

$$
b(E,J)=\frac{E+\sqrt{E^2-J^2}}2,
\qquad z=J/2,
\qquad R=\sqrt{C^2-CE+J^2/4}.
\tag{3}
$$

Thus \(\Omega_C=\{b<C\}\) in the physical region, and the physical interior in these coordinates is \(R+|z|<C\). The actual source measure is

$$
\begin{aligned}
d\mu_{a,J}(E)
&=\mathbf1_{\Omega_C\setminus\Omega_D}
  \mathbf1_{E-|J|\ge a^{-L}}
  d_{a,J}(E)\,d\omega_J(E),\\
d_{a,J}(E)
&=\bigl(\varepsilon\rho^{(1)}_{a,J}(E)
             -r_{{\rm init},J}(E)\bigr)_+,
\qquad d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}.
\end{aligned}
\tag{4}
$$

Every row in the indicated band is included. The scalar protected atom is excluded from (4), which is an ordinary continuous measure.

The accepted bounds, uniformly for \(E=O(a)\), give

$$
\begin{aligned}
\rho^{(1)}_{a,J}(E)
&\ge c(E^2-J^2)(a+E+1)^{-4}
       e^{\lambda\sqrt{a b(E,J)}},\\
|\rho^{\rm MWK}_{a,J}(E)-\rho^{(1)}_{a,J}(E)|
&\le \operatorname{poly}(a,E)e^{2\pi\sqrt{aE}}.
\end{aligned}
\tag{5}
$$

On the collar retained in (4), the first prefactor has a polynomial lower bound depending on \(L\). Moreover \(E\le2b\), so the second action is at most \(\lambda\sqrt{ab}/\sqrt2\). Since
\[
\lambda\sqrt H-R_0=.112253825014\ldots>0,
\]
choose \(\eta\) below this margin. Equations (2) and (5) imply, uniformly on the retained collar, that the deficit vanishes for \(b\ge Ha\). On its remaining support the MWK remainder has rate at most \(2\pi\sqrt{2H}<R_0\). Consequently

$$
\operatorname{supp}\mu_a\subset\{D\le b\le Ha\},
\qquad
\left\|\frac{d\mu_a}{dR\,d\#J}\right\|_\infty
\le\operatorname{poly}_{L,\eta}(a)
       e^{(R_0+\eta+o(1))a}.
\tag{6}
$$

Here \(d\#J\) is counting measure on integer rows. The density conversion is
\[
d\omega_J=\frac{2R}{C\sqrt{E^2-J^2}}\,dR.
\]
Its coefficient and inverse cost only powers of \(a\) on (6). There are \(O(a)\) source rows. No assumed positive lower size for the actual deficit enters (6); it can vanish.

## Exact collar preservation

Use the fixed operators of the integer repair, with \(M=R^{65}\), \(N=98\), and \(h=1/2\). Let \(G_N\) be the causal inverse of \(K^N\), and choose the common front

$$
x_* =\frac{\beta}{1+\beta}=.264705882352\ldots,
\qquad b_d=x_*a,
\qquad \chi=\mathbf1_{b<b_d}.
\tag{7}
$$

The low-height component is meant in (7). Equivalently, in the physical diamond one may use
\[
\frac{R^2}{C-b_d}+\frac{z^2}{b_d}-C>0,
\qquad |z|<b_d.
\]
The quadratic inequality without its branch condition would select an additional component. A bounded sharp cutoff is sufficient because \(K^N\) is a finite-total-variation convolution operator; no derivative estimate on \(\chi\) is used.

Set

$$
W_a=G_N*(M^{-1}\mu_a),
\qquad
y_a=M K^N(\chi W_a)=\mu_a-\nu_a,
\qquad
\nu_a=-M[K^N,\chi]W_a.
\tag{8}
$$

The last identity uses \(\chi\mu_a=\mu_a\). These are ordinary bounded row densities. The two exact window channels vanish, hence every full fixed-\(C\) tilted window pairs to zero with \(y_a\). There is no angular sampling step.

The delay of the causal Green kernel is \(Nh\), while the convolution range of \(K^N\) is the diamond of radius \(Nh\). For each contributing source point \((R_s,z_s)\), every output therefore satisfies

$$
R_s-R\ge|z-z_s|,
\qquad
R+|z|\le R_s+|z_s|.
\tag{9}
$$

This is an exact support statement, including the translated atoms in the Green measure. It follows by subtracting the possible radial and row shifts of \(K^N\) from \(R_s-R'\ge |z'-z_s|+Nh\).

Put \(\delta=C-R-|z|\). The identity

$$
\delta=\frac{C(E-|J|)}{C-|z|+R}
\tag{10}
$$

shows that every retained source has \(\delta_s\ge a^{-L}/2\). Equation (9) gives \(\delta\ge\delta_s\) at its outputs. The commutator donor is within a fixed distance of the front in \((R,z)\), and there \(R\ge(C-b_d)-O(1)\). Thus, for a constant \(c_*>0\) independent of \(a\),

$$
E-|J|\ge c_*a^{-L}
\quad\hbox{on }\operatorname{supp}\nu_a.
\tag{11}
$$

The front is tangent to the physical boundary at its endpoints. Consequently a fixed radial-row neighborhood need only have \(b=b_d+O(\sqrt a)\), rather than \(b=b_d+O(1)\), uniformly near those endpoints. This is still \(b/a=x_*+o(1)\), and (11) keeps every density conversion and canonical prefactor polynomial. The support of \(\chi W_a\) is compact and bounded away from \(R=0\), so the exact annihilator identities remain legitimate.

## Actual reserve and preserved gap

The proper-time inequality of the curved reservoir note applies to each source and donor, with an \(o(a)\) allowance for the fixed commutator range. It gives

$$
\begin{aligned}
\left|\frac{d\nu_a}{d\omega}\right|
&\le\operatorname{poly}_{L,\eta}(a)
 \exp\!\left[
 \left(R_0+\eta+
 \lambda\bigl(\sqrt{\beta(\beta-\kappa)}
              -\sqrt{\beta(\beta-x_*)}\bigr)+o(1)\right)a
 \right]\\
&=\operatorname{poly}_{L,\eta}(a)
      e^{(6.346862410647\ldots+\eta+o(1))a}.
\end{aligned}
\tag{12}
$$

By (5) and (11), the canonical numerator on the entire donor has rate
\[
\lambda\sqrt{x_*}=6.465344342216\ldots.
\]
The initializer error and MWK remainder are also smaller there. Hence, for any fixed

$$
0<\eta<.118481931569\ldots,
\tag{13}
$$

also satisfying the support margin used in (6), the donor obeys
\[
\left|d\nu_a/d\omega\right|
\le o(1)\bigl(r_{\rm init}-\varepsilon\rho^{(1)}_a\bigr)
\]
uniformly on its support. The available expression on the right is positive there for sufficiently large \(a\). Adding \(y_a\) therefore brings the retained part of \(\Omega_C\setminus\Omega_D\) to at least the chosen canonical floor. The donor's negative part spends an exponentially vanishing fraction of the actual reserve.

Source and donor supports are separated: their canonical heights are at most \(Ha\) and \(x_*a+o(a)\), respectively. The source has \(E\ge b\ge D\), and the donor has \(E\ge x_*a+o(a)>D\). The correction is ordinary, leaves the protected scalar atom intact, and adds no density below the gap. Vacuum and threshold preservation follow after the complete lift below. The initial spectrum on the omitted collar \(0<E-|J|<a^{-L}\) can still have a negative part; it has not been repaired by this statement.

## Full inverse interface

The critical weighted mass retains the actual source and its spin dependence:

$$
\mathcal M_a
=\sum_J\int e^{\lambda R(E,J)}\,d\mu_{a,J}(E).
\tag{14}
$$

The sourcewise Green estimate and positive Fubini give
\[
\int e^{\lambda R}\,d|\nu_a|
\le\operatorname{poly}_{L,\eta}(a)\mathcal M_a.
\]
For this estimate one can use the weaker bound \(\tau\le R_s-R\); the weights \(e^{\lambda R}\) and \(e^{\lambda(R_s-R)}\) cancel to the source weight. It is an integrated measure bound, valid also for the translated atoms of the Green kernel. In fact

$$
\int e^{\lambda R}\,d\nu_a=\mathcal M_a,
\qquad
\mathcal M_a\le\int e^{\lambda R}\,d|\nu_a|
\le\operatorname{poly}_{L,\eta}(a)\mathcal M_a.
\tag{15}
$$

Indeed, \(K^N(R^{65}e^{\lambda R})=0\), because \(K\) kills the free plane wave and lowers its polynomial degree, while \(N>65\). Compact support in (8) proves \(\int e^{\lambda R}\,dy_a=0\). Thus the critical absolute weighted mass has no exponential cancellation.

Let \(Y_a=dy_a/d\omega\), \(P_C\) be the actual band operator, and
\[
v_a=P_C^{-1}Y_a,
\qquad \mathcal E_a^2=\langle Y_a,P_C^{-1}Y_a\rangle.
\]
For every fixed \(q>\lambda\), the accepted inverse-column estimate, applied to the identity \(v_a=Y_a-P_C^{-1}\mathcal R_CY_a\), gives

$$
\mathcal E_a
\le\operatorname{poly}_{q,L,\eta}(a)
\left[
 e^{(6.346862410647\ldots+\eta+o(1))a}
 +e^{(q-\lambda)\sqrt{\beta(\beta-\kappa)}a}\mathcal M_a
\right].
\tag{16}
$$

The first term bounds the direct Hilbert norm, including both source and donor. For the second, all outputs are in the causal future of their sources, so \(R\le R_s\le a\sqrt{\beta(\beta-\kappa)}\), and (15) bounds the weighted total variation. Polynomial collar constants cause no new charge exponent. No endpoint column estimate at \(q=\lambda\) is asserted.

The zero untilted window moment implies, for the actual threshold \(t(v_a)\),
\[
|t(v_a)|\le\operatorname{poly}(a)e^{-\lambda C}\mathcal E_a.
\]
Using the complete remote unit-threshold anchor \(\vartheta_C\), including its direct density, the lift \(v_a-t(v_a)\vartheta_C\) preserves the full band response and has zero threshold. For every fixed anchor parameter \(q_C>\lambda\), its energy root is at most
\[
\operatorname{poly}_{q_C}(a)
e^{(q_C-\lambda)C}\mathcal E_a.
\]
The vacuum is unchanged. Therefore a strict bound
\[
\limsup a^{-1}\log\mathcal M_a
<4\pi\sqrt\beta=7.539822368615\ldots
\]
would suffice for the desired strict inverse and anchor energy cap, after choosing fixed \(q,q_C\) sufficiently close to \(\lambda\). A converse for this multisource curved repair is not proved here.

The existing actual-deficit envelope gives only
\[
\limsup a^{-1}\log\mathcal M_a
\le R_0+\eta+\lambda\sqrt{\beta(\beta-\kappa)}
=8.674386373845\ldots+\eta.
\]
This is an upper bound, not an attained deficit rate. It exceeds the energy cap and leaves that part unresolved. The omitted spin-edge collar, the complete exterior reserve, and later integral replacement also remain separate obligations.
