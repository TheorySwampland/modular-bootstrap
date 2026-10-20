# Geometry of the actual annulus reservoir

The coherent initializer built with the accepted remote anchor has an actual positive canonical reservoir above shaped radius \(.1725a\). This includes every saddle of the fixed tilted unit-origin tests on the annulus between \(.15a\) and \(.36a\). The full reservoir passes each such test with a strict exponential margin, including after a fixed canonical floor is reserved.

Those saddles move into nonzero-spin rows as the tilt changes. A donor pool confined near the untilted scalar saddle cannot pay all the resulting demands. More precisely, a threshold-free repair that fills a scalar deficit near \(.15a\), permits arbitrary further positive additions, and removes mass only near that scalar donor pool cannot have energy rate below the exterior cap unless the deficit is already suppressed by at least \(e^{-.09756484191\ldots a}\) relative to canonical order.

These statements concern the initializer with the known remote anchor. They do not assert the same estimates for the minimum-energy anchor confined to the annulus. Nor do the separate fixed-tilt capacity inequalities construct one removal measure meeting all tests simultaneously.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the complete column estimate in [shaped-inverse.md](shaped-inverse.md), the canonical density and MWK remainder in [quantitative-lower.md](quantitative-lower.md), and the tilted completion identity and shell estimate in [annulus-monotone-cost.md](annulus-monotone-cost.md). The [preceding threshold-budget note](annulus-threshold-budget.md) concerns a different, enlarged full-MWK source when it invokes an inverse-only energy bound. No estimate for that source or the rationally compensated source is imported here. The new deductions await independent review.

## Known remote-anchor initializer

Fix

$$
\kappa=\frac3{20},\qquad
\beta=\frac9{25},\qquad
D=\kappa a,\qquad C=\beta a,\qquad
X=\Omega_C\setminus\Omega_D.
\tag{1}
$$

Let \(M_a\) be a positive integer with
\(\limsup a^{-1}\log M_a\le S_\kappa=4\pi\sqrt\kappa\).
For a fixed \(q>4\pi\), choose the accepted remote anchor \(\mathcal A_D^{(q)}\), including its direct density, before taking \(a\to\infty\). Its remote support multiplier is fixed and may be large. Put

$$
\begin{aligned}
\nu_D&=M_a\delta_{(\kappa a,0)}
      -\mu^{\rm MWK}|_{\Omega_D},\\
w_D&=\mathcal I_D\nu_D,\\
G_a^{(q)}
&=F_a^{\rm MWK}+\mathscr C[w_D]
 +(6-t(w_D))\mathcal A_D^{(q)}.
\end{aligned}
\tag{2}
$$

The MWK threshold is \(-6\), so (2) has threshold zero. Its positive-energy band measure is exactly \(M_a\delta_{(\kappa a,0)}\), and the original vacuum is unchanged. Write \(r_a^{(q)}\) for its exterior continuous numerator.

The complete column estimate gives

$$
\left|r_a^{(q)}(E,J)-\rho^{\rm MWK}_{a,J}(E)\right|
\le
\operatorname{poly}_q(a,E)
\exp[(R_\kappa(q)+o(1))a],
\qquad (E,J)\notin\Omega_D,
\tag{3}
$$

where

$$
R_\kappa(q)=\sqrt\kappa\sqrt{(4\pi)^2+q^2\kappa}.
\tag{4}
$$

Here is the source-specific maximization behind (4). For an input point \(E=ax,\ J=aj\), let
\[
r=\frac{x+\sqrt{x^2-j^2}}2\le\kappa.
\]
Its canonical action is \(4\pi\sqrt r\). Since
\[
\kappa+\frac{j^2}{4\kappa}-x
=(\kappa-r)\left(1-\frac{j^2}{4\kappa r}\right)
\le\kappa-r,
\]
the weighted complete-column action is at most
\[
4\pi\sqrt r+q\sqrt{\kappa(\kappa-r)}.
\]
Its maximum over \(0\le r\le\kappa\) is (4). The actual MWK remainder has smaller action and the scalar origin is integrable. The prescribed atom sits at the scalar band endpoint, so its propagation exponent is zero and its contribution has rate at most \(S_\kappa<R_\kappa(q)\). The raw response and the six restoring anchors also have smaller rates.

Consequently, for every fixed \(\eta>0\), one can choose a fixed \(q>4\pi\) and its anchor so that

$$
\limsup_{a\to\infty}\frac1a
\log\left(
\frac{|r_a^{(q)}-\rho^{\rm MWK}_a|}
     {\operatorname{poly}_q(a,E)}
\right)
\le R_0+\eta,
\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.21920570077\ldots.
\tag{5}
$$

This is a choice of one initializer family for each \(\eta\), not a bound at the endpoint \(q=4\pi\) for one unspecified anchor.

At a fixed scaled physical interior point with shaped radius
\[
r>\kappa(1+\kappa)=.1725,
\]
the leading canonical action \(4\pi\sqrt r\) exceeds \(R_0\). On any compact set of such points separated from the spin edge, choose \(\eta\) smaller than the action margin. The accepted MWK remainder and (5) then imply

$$
r_a^{(q)}(ax,aj)
=\rho^{(1)}_a(ax,aj)\,(1+O(e^{-c a+o(a)}))
\tag{6}
$$

for some \(c>0\), uniformly with the integer spins rounded by \(O(1)\). Thus a fixed fraction of the canonical density there is an actual available positive reservoir.

## Tilted saddle

For a fixed finite real \(\theta\), put

$$
c=\cosh\theta,\qquad
d=\frac{\beta}{c},\qquad
b_\theta=da,\qquad
V_\theta(E,J)
=\frac{U_{b_\theta}(E\cosh\theta+J\sinh\theta)
       +U_{b_\theta}(E\cosh\theta-J\sinh\theta)}2.
\tag{7}
$$

These are the actual threshold-normalized tests of the monotone-cost note. Their pairing with every admitted compact completion, including its threshold, vanishes.

Write \(E=ax,\ J=aj\), and introduce
\[
u=\sqrt{x+j},\qquad v=\sqrt{x-j},\qquad
w=xc+j\sinh\theta
=\frac{e^\theta u^2+e^{-\theta}v^2}{2}.
\]
For \(w<d\), the \(+\theta\) window branch is negative at macroscopic points. Its combined action with the canonical density is

$$
2\pi(u+v)+4\pi\sqrt{d(d-w)}-4\pi d.
\tag{8}
$$

Set \(z=\sqrt{d-w}\). Maximizing the positive terms in (8) is the elementary ellipsoid problem

$$
\max\left\{
u+v+2\sqrt d\,z:
e^\theta u^2+e^{-\theta}v^2+2z^2=2d
\right\}
=2\sqrt{d(c+d)}.
\tag{9}
$$

Since \(dc=\beta\), the maximal action and its normalized version are

$$
A_\theta=4\pi\left(\sqrt{\beta+d^2}-d\right),
\qquad
T_\theta=A_\theta+4\pi d
=4\pi\sqrt{\beta+d^2}.
\tag{10}
$$

The unique saddle of the \(+\theta\) branch is

$$
\begin{aligned}
x_\theta&=\frac{\beta\cosh2\theta}{c^2+\beta},&
j_\theta&=-\frac{\beta\sinh2\theta}{c^2+\beta},\\
r_\theta
&=\frac{x_\theta+\sqrt{x_\theta^2-j_\theta^2}}2
=\frac{\beta c^2}{c^2+\beta}.
\end{aligned}
\tag{11}
$$

The other branch has the reflected spin. In particular,

$$
\frac{\beta}{1+\beta}
\le r_\theta<\beta,\qquad
\frac{\beta}{1+\beta}
=.26470588235\ldots>.1725.
\tag{12}
$$

Thus both saddles lie in the annulus and in the actual positive reservoir of (6). For each fixed tilt, they remain physical interior points. The two canonical null factors are strictly positive there, and the window coefficient is strictly negative. The integer-spin Gaussian saddle therefore retains the negative leading sign.

The remaining terms have strictly smaller action. Outside the cold ellipsoid, the window costs \(e^{-4\pi d a}\), so the canonical normalized rate is at most \(4\pi\sqrt\beta<T_\theta\). The full MWK remainder obeys
\(2\pi\sqrt x\le 2\pi(u+v)/\sqrt2\); repeating (9) with this reduced coefficient gives rate at most
\[
4\pi\left(\sqrt{\beta/2+d^2}-d\right)<A_\theta.
\]
Removing the inner shaped band also loses a strict amount because its closure does not contain either maximizing saddle.

Consequently,

$$
\int_XV_\theta\,d\mu^{\rm MWK}
=-B_{\theta,a}(1+o(1)),
\qquad
B_{\theta,a}>0,\qquad
\frac1a\log B_{\theta,a}\longrightarrow A_\theta.
\tag{13}
$$

Every assertion here is for fixed finite \(\theta\). No estimate is claimed for tilts diverging with the charge.

## Actual reservoir pairing

Fix \(0\le\varepsilon<1\) as the fraction of canonical density reserved as a floor. There is one remote-anchor choice in (2) for which, for every fixed finite \(\theta\),

$$
\boxed{
\int_X V_\theta
\left(r_a^{(q)}-\varepsilon\rho^{(1)}_a\right)d\omega
=-(1-\varepsilon)B_{\theta,a}(1+o(1))<0.
}
\tag{14}
$$

This is an actual signed pairing of the known-anchor initializer. Its proof does not require the unproved enlarged-source condition \(\mathcal F_a<T_\beta\) from the threshold-budget note.

Indeed, the shaped geometry gives
\(E_{\pm\theta}\ge D/c\) on \(X\). The Bessel estimate therefore bounds the normalized action of the error in (5), after multiplying the pairing by \(e^{4\pi da}\), by

$$
R_0+\eta+4\pi d\sqrt{1-\kappa/\beta}.
\tag{15}
$$

Its gap below the canonical action is

$$
\Delta(d)=4\pi\sqrt{\beta+d^2}
-R_0-4\pi d\sqrt{1-\kappa/\beta}.
\tag{16}
$$

For \(0<d\le\beta\), this decreases with \(d\), because
\[
\frac{d}{\sqrt{\beta+d^2}}
\le\sqrt{\frac{\beta}{1+\beta}}
<\sqrt{1-\kappa/\beta}.
\]
The smallest gap is therefore

$$
\Delta(\beta)
=4\pi\sqrt{\beta(1+\beta)}
-R_0-4\pi\sqrt{\beta(\beta-\kappa)}
=.11848193156\ldots>0.
\tag{17}
$$

Choose \(\eta<\Delta(\beta)\), and then choose the fixed remote anchor as in (5). The complete initializer error is exponentially smaller than (13) for every fixed tilt. The MWK remainder is already smaller by the previous section. Subtracting the fixed floor leaves the coefficient \(1-\varepsilon\), proving (14).

There is also an available positive donor budget at the saddle itself. Write \(p=(r-\varepsilon\rho^{(1)})_+\). Restricting to a small fixed neighborhood of the relevant saddle and using (6) gives
\[
\int_X(V_\theta)_-p\,d\omega
\ge \exp[(A_\theta+o(1))a],
\]
by the same local saddle estimate as in (13). This argument uses actual positive mass at physical interior points and does not assume that the rest of the annulus is positive.

## Individual tilted capacity

Suppose a scalar cell at \(E=\kappa a+O(1)\), on the exterior side of the inner band, needs an added ordinary mass

$$
m_a=\exp[(S_\kappa-\delta+o(1))a].
\tag{18}
$$

For a tilt with \(d^2>\beta\kappa\), this point is cold and its normalized demand is

$$
D_\theta-\delta
=4\pi\left[\sqrt\kappa+\sqrt{d^2-\beta\kappa}\right]-\delta.
\tag{19}
$$

The full canonical donor budget has normalized action \(T_\theta\). At \(\delta=0\), its excess is strictly positive for every such fixed tilt. In fact,

$$
T_\theta-D_\theta
\ge T_0-D_0
=.47075322117\ldots>0.
\tag{20}
$$

To verify the minimum, differentiate with respect to \(z=d^2\):
\[
\frac{d}{dz}
\left(\sqrt{\beta+z}-\sqrt{z-\beta\kappa}\right)<0.
\]
Since \(z\le\beta^2\), the smallest margin occurs at \(\theta=0\). When the scalar cell is oscillatory, its normalized absolute demand is at most \(S_\kappa-\delta\), while \(T_\theta\ge4\pi\sqrt\beta>S_\kappa\).

Thus the actual reservoir contains enough mass for each fixed tilted budget separately, with a strict exponent margin. This does not establish simultaneous cancellation, positivity after one common removal, or a sufficiently small inverse energy. It does show why the signed problem differs from raising the density everywhere.

## A scalar donor pool is insufficient

Let

$$
x_0=\frac{\beta}{1+\beta}.
\tag{21}
$$

Consider any threshold-free Hilbert seed \(\eta_a\) supported in \(\Omega_C\), with zero complete response on \(\Omega_D\). Write
\[
y_a=(P_C\eta_a)|_X,\qquad
\mathcal E_a=\sqrt{Q(\eta_a)}.
\]
The direct seed density is included in \(y_a\). Allow its positive part to be arbitrary. Suppose its negative part is supported in a donor set \(Y_a\subset X\) satisfying, uniformly on that set,
\[
E/a\longrightarrow x_0,\qquad J/a\longrightarrow0,
\]
and is bounded by canonical-order mass there. For the actual initializer, this last condition follows from preserving the floor, because (6) holds near \((x_0,0)\).

The normalized absolute removal capacity is at most

$$
R_\theta
=4\pi\left[
\sqrt{x_0}+\sqrt{(d^2-\beta x_0)_+}
\right].
\tag{22}
$$

Assume the repair adds at least the mass (18) on the low scalar cell. The exact completion pairing gives

$$
\int_X(V_\theta)_-(y_a)_+\,d\omega
\le
\int_X(V_\theta)_-(y_a)_-\,d\omega
+\int_X(V_\theta)_+(y_a)_+\,d\omega
+\left|\int_{\Omega_C^c}V_\theta R\eta_a\,d\omega\right|.
\tag{23}
$$

The first term is bounded by the donor capacity (22). The other two terms are bounded by
\(\operatorname{poly}_\theta(a)e^{-4\pi d a}\mathcal E_a\), using the accepted positive-part estimate, band norm, and exterior shell estimate. Additional positive changes in cold regions only increase the left side. Thus, if
\[
\varrho=\limsup_{a\to\infty}a^{-1}\log\mathcal E_a,
\]
then necessarily

$$
\boxed{
D_\theta-\delta\le\max\{R_\theta,\varrho\}.
}
\tag{24}
$$

This includes arbitrary additional positive changes anywhere in \(X\) and arbitrary signed exterior response controlled by the seed energy.

Let \(C_{\rm cap}=4\pi\sqrt\beta\), and choose the fixed tilt determined by

$$
\begin{aligned}
d_*^2
&=\beta x_0+(\sqrt\beta-\sqrt{x_0})^2
=2\beta\left(1-\frac1{\sqrt{1+\beta}}\right),\\
\theta_*&=\operatorname{arcosh}\left(\frac{\beta}{d_*}\right)
=.49274502984\ldots.
\end{aligned}
\tag{25}
$$

Then the scalar donor capacity is exactly

$$
R_{\theta_*}=C_{\rm cap}
=7.53982236861\ldots,
\qquad
D_{\theta_*}=7.63738721053\ldots.
\tag{26}
$$

It follows that

$$
\boxed{
\varrho<C_{\rm cap}
\quad\Longrightarrow\quad
\delta\ge
4\pi\left[\sqrt\kappa
 +\sqrt{d_*^2-\beta\kappa}-\sqrt\beta\right]
=.09756484191\ldots.
}
\tag{27}
$$

Thus a canonical-order low deficit, or one suppressed by less than this exponent, cannot be repaired below the proposed energy cap using only that narrow scalar donor pool.

The same obstruction holds if the seed is supported in \(\Omega_{MC}\) for any fixed multiplier \(M\ge1\), as occurs when a remote anchor realizes the threshold-free correction. In that case, define \(Q(\eta)\) on a band containing the entire seed and replace the exterior term \(R\eta\) in (23) by the **complete** numerator \(\mathcal A_\eta=\eta+R\eta\). Positivity bounds its norm on each observation shell by a polynomial times \(\sqrt{Q(\eta)}\): for shells meeting the seed, take the containing-band cutoff to include \(\Omega_{MC}\); beyond that fixed support, \(\mathcal A_\eta=R\eta\). The first finitely many shells therefore cost only an \(M\)-dependent polynomial, and the later shells have the same convergent window decay. Thus the exterior pairing remains bounded by \(\operatorname{poly}_{M,\theta}(a)e^{-4\pi d a}\sqrt{Q(\eta)}\), while the complete band response satisfies the same polynomial norm bound. Equations (24)–(27) follow unchanged. The multiplier must be fixed before the charge limit. In particular, canceling two radial windows and then adding a complete remote anchor does not evade this tilted scalar-donor obstruction when the stated deficit lower bound holds.

The obstruction does not establish that the current initializer has a deficit of the assumed size. It applies if such a deficit must be filled. It also does not exclude donor mass near the moving nonzero-spin saddles in (11), or a removal spread across the annulus. Those possibilities retain the strict individual capacities proved above.
