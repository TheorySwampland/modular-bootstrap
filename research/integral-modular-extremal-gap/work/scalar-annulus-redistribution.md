# Scalar annulus redistribution with two exact window constraints

The actual scalar deficit of the small-band remote-anchor initializer can be removed inside a larger band by an explicit response with three sign regions. It adds the missing scalar density, removes an exponentially small fraction of an existing positive scalar reservoir, and adds an exponentially small fraction at a higher scalar reservoir. Two real unit-origin Bessel-window pairings vanish exactly.

For the current cutoffs, the deletion fraction has upper rate \(-.11848193156\ldots\), and the upper addition fraction has upper rate \(-.12595644478\ldots\), up to an arbitrarily small fixed loss from the initial anchor choice. This gives a concrete escape from the one-sided-removal obstruction: the additional positive upper region is necessary for the displayed two-window cancellation.

The response has an exact modular realization by the ordinary inverse and a complete remote threshold anchor. Its scalar band is above the prescribed floor, the gap atom is preserved, and its threshold remains zero. The useful inverse-energy bound for this particular signed response is not proved. If the actual deficit has its full exponential mass already near the inner edge, a tilted window restores the usual large lower energy rate despite the two exact radial cancellations. Nonzero-spin deficits and its new exterior response remain unresolved, so this is not a higher-gap initializer.

The [entry](../ENTRY.md) was read in full. The initial source and its available reservoir are those in [annulus reservoir geometry](annulus-reservoir-geometry.md). The exact windows and ordinary-measure completion are those in [threshold source reduction](threshold-source-reduction.md) and [shaped inversion](shaped-inverse.md). The sign and macroscopic window asymptotic are in [monotone annulus cost](annulus-monotone-cost.md). Only this new response and its two-constraint resource estimate are constructed here.

## Initializer and actual scalar deficit

Fix

$$
\kappa=.15,\qquad \beta=.36,\qquad
D=\kappa a,\qquad C=\beta a,\qquad g=\kappa a.
\tag{1}
$$

Choose any positive integer \(M_a\) satisfying

$$
\limsup_{a\to\infty}\frac1a\log M_a
\le S_\kappa:=4\pi\sqrt\kappa.
\tag{2}
$$

Start with the actual clearing source
\(\sigma_D=M_a\delta_{(g,0)}-\mu^{\rm MWK}|_{\Omega_D}\).
Use its ordinary inverse on \(\Omega_D\), and the accepted remote unit-threshold anchor for that smaller band. Include the canonical six-anchor correction, so the initialized function has the original vacuum, the protected atom \(M_a\delta_{(g,0)}\), zero continuum on \(\Omega_D\), and zero scalar threshold. Write its exterior continuous numerator as \(r_{\rm init}\).

The complete column estimate, including the direct anchor, gives the rate

$$
R_\kappa(q)=
\sqrt\kappa\sqrt{(4\pi)^2+q^2\kappa},
\qquad q>4\pi.
\tag{3}
$$

For every fixed \(\eta>0\), choose \(q\) sufficiently close to \(4\pi\), and then fix the corresponding remote anchor, so that

$$
R_\kappa(q)<R_0+\eta,
\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots .
\tag{4}
$$

This choice is made before \(a\to\infty\). It does not replace the initializer by the minimum-energy anchor confined to \(\Omega_C\).

Fix a scalar floor fraction \(0\le\varepsilon<1\), and define the actual deficit

$$
d_a(E)=
\left(\varepsilon\rho^{(1)}_{a,0}(E)
      -r_{{\rm init},0}(E)\right)_+,
\qquad g<E<C.
\tag{5}
$$

Choose \(\eta\) small enough, for example \(\eta<10^{-3}\). The known remote-anchor estimate and scalar canonical lower bound imply, for all sufficiently large \(a\),

$$
d_a(E)=0\quad(.18a\le E<C),
\qquad
\int_g^C d_a(E)\,\frac{dE}{E}
\le \exp[(R_0+\eta+o(1))a].
\tag{6}
$$

Indeed, \(4\pi\sqrt{.18}>R_0+\eta\), so the initialized scalar density on that interval approaches its positive canonical density with relative exponential error. Below it, the deficit in (5) is bounded by the absolute initialization error relative to \(\rho^{(1)}\). The full MWK remainder is smaller there. The reference mass of \((g,.18a)\) is bounded.

Thus (6) concerns the existing signed initializer, rather than an assumed canonical-size defect. It is also compatible with a vanishing deficit.

## Two positive reservoirs

Set

$$
x_1=\frac{\beta}{1+\beta}
=.264705882352\ldots,
\qquad
x_2=.30,
\qquad
\ell=.40.
\tag{7}
$$

Choose fixed nonzero smooth functions \(0\le\chi_i\le1\), supported in bounded energy intervals of fixed length around zero. Define scalar reference densities

$$
\psi_{i,a}(E)
=\chi_i(E-x_i a)\rho^{(1)}_{a,0}(E),
\qquad i=1,2.
\tag{8}
$$

For large \(a\), the two supports are disjoint and lie above the deficit support and below \(C\). They are actual positive reservoirs of the initializer: uniformly on each support,

$$
r_{{\rm init},0}(E)
=\rho^{(1)}_{a,0}(E)(1+o(1)).
\tag{9}
$$

Their positive scalar energy keeps them away from any spin-edge issue.

Use the two exact windows \(U_C\) and \(U_{\ell a}\), and put

$$
W_1(E)=-U_C(E),\qquad
W_2(E)=-U_{\ell a}(E).
\tag{10}
$$

Both weights are strictly positive on the deficit and reservoir supports. For \(0<x<b\), define

$$
f_b(x)=4\pi\bigl(\sqrt{b(b-x)}-b\bigr),
\qquad
\Phi_\beta(x)=4\pi\sqrt x+f_\beta(x),
\qquad
\Delta(x)=f_\ell(x)-f_\beta(x).
\tag{11}
$$

The exact Bessel asymptotics give the logarithmic rates

$$
W_1(ax)=e^{af_\beta(x)+O(\log a)},
\qquad
W_2(ax)=e^{af_\ell(x)+O(\log a)}.
\tag{12}
$$

More is true for their ratio. On the fixed compact interval containing all three supports,

$$
\frac{d}{dE}\log\frac{W_2(E)}{W_1(E)}
=
2\pi\left[
\sqrt{\frac{\beta}{\beta-E/a}}
-\sqrt{\frac{\ell}{\ell-E/a}}
\right]+O(a^{-1})>0.
\tag{13}
$$

The bracket is uniformly positive because \(\ell>\beta\) and \(E/a\ge\kappa>0\). The error follows by differentiating the fixed-order Bessel asymptotic away from both turning points. Therefore the exact ratio \(W_2/W_1\), not just its leading exponent, increases across the three supports for all large \(a\).

## Exact three-region response

If \(d_a=0\), take the zero correction. Otherwise define the positive pairings

$$
\begin{aligned}
A_a&=\int W_1(E)d_a(E)\,\frac{dE}{E},&
R_a&=\frac{\int W_2(E)d_a(E)\,dE/E}{A_a},\\
B_{i,a}&=\int W_1(E)\psi_{i,a}(E)\,\frac{dE}{E},&
r_{i,a}&=\frac{\int W_2(E)\psi_{i,a}(E)\,dE/E}{B_{i,a}}.
\end{aligned}
\tag{14}
$$

By the exact ordering in (13),

$$
R_a<r_{1,a}<r_{2,a}.
\tag{15}
$$

Set

$$
\boxed{
c_{1,a}=
\frac{A_a(r_{2,a}-R_a)}
 {B_{1,a}(r_{2,a}-r_{1,a})},
\qquad
c_{2,a}=
\frac{A_a(r_{1,a}-R_a)}
 {B_{2,a}(r_{2,a}-r_{1,a})}.
}
\tag{16}
$$

Both coefficients are strictly positive. The signed scalar response

$$
y_{a,0}
=d_a-c_{1,a}\psi_{1,a}+c_{2,a}\psi_{2,a},
\qquad
y_{a,J}=0\quad(J\ne0)
\tag{17}
$$

satisfies the two exact identities

$$
\boxed{
\int_{\Omega_C}U_C\,y_a\,d\omega=0,
\qquad
\int_{\Omega_C}U_{\ell a}\,y_a\,d\omega=0.
}
\tag{18}
$$

These follow by solving the two-by-two linear system; no leading approximation is substituted in (16) or (18). The total response is positive on the original scalar deficit, negative on the first reservoir, and positive on the upper reservoir.

## Quantitative resource bound

Because \(f_\beta\) decreases, (6) implies

$$
\limsup_{a\to\infty}\frac1a\log A_a
\le R_0+\eta+f_\beta(\kappa).
\tag{19}
$$

On each reservoir,

$$
\frac1a\log B_{i,a}\longrightarrow\Phi_\beta(x_i),
\qquad
\frac1a\log r_{i,a}\longrightarrow\Delta(x_i).
\tag{20}
$$

The deficit remains below \(.18a\), so
\(\limsup a^{-1}\log R_a\le\Delta(.18)<\Delta(x_1)\).
Also \(\Delta(x_1)<\Delta(x_2)\). It follows that

$$
\begin{aligned}
\limsup\frac1a\log c_{1,a}
&\le
R_0+\eta+f_\beta(\kappa)-\Phi_\beta(x_1),\\
\limsup\frac1a\log c_{2,a}
&\le
R_0+\eta+f_\beta(\kappa)-\Phi_\beta(x_2)
+\Delta(x_1)-\Delta(x_2).
\end{aligned}
\tag{21}
$$

The numerical margins are

$$
\begin{aligned}
R_0+f_\beta(\kappa)&=4.150492952676\ldots,\\
\Phi_\beta(x_1)-[R_0+f_\beta(\kappa)]
&=.118481931569\ldots,\\
\Phi_\beta(x_2)-[R_0+f_\beta(\kappa)]
&=.055370033042\ldots,\\
\Delta(x_2)-\Delta(x_1)&=.070586411740\ldots .
\end{aligned}
\tag{22}
$$

Hence

$$
\boxed{
\begin{aligned}
\limsup\frac1a\log c_{1,a}
&\le-.118481931569\ldots+\eta,\\
\limsup\frac1a\log c_{2,a}
&\le-.125956444782\ldots+\eta.
\end{aligned}
}
\tag{23}
$$

In particular, deleting \(c_{1,a}\psi_{1,a}\) uses an exponentially small fraction of the actual available positive density. Equations (5), (9), and (23) give

$$
r_{{\rm init},0}(E)+y_{a,0}(E)
\ge\varepsilon\rho^{(1)}_{a,0}(E)
\qquad(g<E<C)
\tag{24}
$$

for all sufficiently large \(a\). On the deficit support this is the definition of \(d_a\); on the deletion support it follows from \(c_{1,a}\to0\); elsewhere the density is unchanged or increased.

## Exact modular realization and threshold

The prescribed response \(y_a\) lies in the band Hilbert space and is supported away from the scalar origin. Let

$$
\lambda_a=P_C^{-1}y_a,
\qquad
\mathcal E_a^2
=Q(\lambda_a)=\langle y_a,P_C^{-1}y_a\rangle.
\tag{25}
$$

Then \(\mathscr C[\lambda_a\,d\omega]\) has exactly the band numerator \(y_a\). Its ordinary-measure regularity follows from the accepted inverse. Set \(z_a=t(\lambda_a\,d\omega)\), and take an accepted remote unit-threshold anchor \(\theta_C\) with zero complete numerator on \(\Omega_C\). The corrected seed

$$
\eta_a=\lambda_a-z_a\theta_C
\tag{26}
$$

has threshold zero and still has exactly the band numerator (17). Its exterior includes the direct anchor density. Adding its full completion to the initializer preserves the vacuum, protected gap atom, and all existing nonzero-spin band measures, while establishing the scalar floor (24).

The first exact constraint in (18) controls the additional threshold cost without an independent inverse norm. The complete unit-origin identity yields

$$
z_a=-\int_{\Omega_C^c}U_C R\lambda_a\,d\omega,
\qquad
|z_a|\le\operatorname{poly}(a)e^{-4\pi C}\mathcal E_a.
\tag{27}
$$

For every fixed \(q_C>4\pi\), choose the corresponding remote anchor, whose energy satisfies
\(\sqrt{Q(\theta_C)}\le\operatorname{poly}(a)e^{q_CC}\).
The quadratic-form triangle inequality gives

$$
\boxed{
\sqrt{Q(\eta_a)}
\le\operatorname{poly}(a)
e^{(q_C-4\pi)C}\mathcal E_a.
}
\tag{28}
$$

Thus a strict useful inverse-energy bound for this response would pass to its complete threshold-free realization after an allowed fixed anchor choice. Equation (28) includes the direct anchor rather than discarding it.

## Remaining energy problem

The quantity \(\mathcal E_a\) in (25) belongs to the new response (17). It is distinct from the full-MWK/floor source in the threshold-budget note and from the rationally compensated source studied elsewhere. None of their unknown inverse rates is substituted for it.

The absolute-column estimate only gives the limiting majorant

$$
\limsup\frac1a\log\mathcal E_a
\le
R_0+\eta+4\pi\sqrt{\beta(\beta-\kappa)}
=8.67438637384\ldots+\eta,
\tag{29}
$$

under the freely chosen propagation coefficient limit. For this density source, the estimate uses the inverse identity
\[
P_C^{-1}y_a=y_a-P_C^{-1}R_Cy_a.
\]
The direct term has only its Hilbert-space norm cost, controlled by the pointwise initializer estimate underlying (6), together with (8) and (23). The second term is the integral of the accepted inverse kernel columns against the actual density. Thus (29) does not assign a Hilbert norm to a bare spectral atom. The removal and upper addition obey the same majorant because of their exact weighted sizes in (16); an absolute sum does not use (18). This remains above the remote canonical cap \(4\pi\sqrt\beta=7.53982236861\ldots\).

## Conditional lower energy rate

The two exact radial cancellations do not guarantee a useful inverse rate. The following obstruction applies to this particular response if the actual deficit carries its exponential mass near the inner edge. Suppose that for some \(s\in\mathbb R\) and some \(h_a>0\) with \(h_a=o(a)\),

$$
\int_g^C d_a(E)\,\frac{dE}{E}
=e^{(s+o(1))a},
\qquad
\int_g^{g+h_a}d_a(E)\,\frac{dE}{E}
=e^{(s+o(1))a}.
\tag{30}
$$

This is an additional hypothesis on the already defined deficit (5), not a conclusion of its upper bound (6). It allows the rest of the deficit to extend through its known support.

Under (30), monotonicity of \(f_\beta\) and the inner-edge lower mass give
\[
A_a=e^{[s+f_\beta(\kappa)+o(1)]a}.
\]
The exponential separation of \(R_a,r_{1,a},r_{2,a}\) therefore makes (16) imply

$$
\frac1a\log c_{1,a}
\longrightarrow s+f_\beta(\kappa)-\Phi_\beta(x_1).
\tag{31}
$$

Choose any sufficiently small fixed \(\theta>0\), and define

$$
d_\theta=\frac{\beta}{\cosh\theta},
\qquad
v_\theta(x)=4\pi\sqrt{d_\theta^2-\beta x},
\qquad
V_\theta(E,0)=U_{d_\theta a}(E\cosh\theta).
\tag{32}
$$

Use the full even tilted test from the reservoir-geometry note; (32) is its scalar restriction. Take \(\theta\) small enough that \(d_\theta^2>\beta x_2\). Then every support in (17) lies strictly in the negative, macroscopic region of this actual tilted window, and
\[
-V_\theta(ax,0)
=e^{[v_\theta(x)-4\pi d_\theta+o(1)]a}
\]
uniformly on those supports. After removing the common factor \(e^{-4\pi d_\theta a}\), the deficit contribution has lower rate \(s+v_\theta(\kappa)\), while the negative donor contribution has exact rate

$$
s+v_0(\kappa)-v_0(x_1)+v_\theta(x_1).
\tag{33}
$$

Here (31) and the canonical mass of \(\psi_{1,a}\) were used; the constant \(-4\pi\beta\) in \(f_\beta\) cancels. The first rate strictly exceeds (33), because

$$
\frac{d}{dx}\bigl[v_\theta(x)-v_0(x)\bigr]
=-2\pi\beta\left[
\frac1{\sqrt{d_\theta^2-\beta x}}
-\frac1{\sqrt{\beta^2-\beta x}}
\right]<0.
\tag{34}
$$

The upper positive lobe has the same sign as the deficit in this tilted pairing and cannot cancel it. Consequently,
\[
\left|\int_{\Omega_C}V_\theta y_a\,d\omega\right|
\ge e^{[s+v_\theta(\kappa)-4\pi d_\theta+o(1)]a}.
\]

Apply the exact complete-window identity to \(\lambda_a=P_C^{-1}y_a\). Its threshold need not vanish, but (27) retains that term and makes it smaller than the exterior cost:

$$
\begin{aligned}
\left|\int_{\Omega_C}V_\theta y_a\,d\omega\right|
&\le |z_a|
 +\left|\int_{\Omega_C^c}V_\theta R\lambda_a\,d\omega\right|\\
&\le\operatorname{poly}_\theta(a)
e^{-4\pi d_\theta a}\mathcal E_a.
\end{aligned}
\tag{35}
$$

The last step uses \(d_\theta<\beta\) and the accepted tilted exterior-shell estimate. Thus, for every such fixed \(\theta\),
\[
\liminf_{a\to\infty}a^{-1}\log\mathcal E_a
\ge s+v_\theta(\kappa).
\]
Letting \(\theta\downarrow0\) after this limit gives

$$
\boxed{
\liminf_{a\to\infty}a^{-1}\log\mathcal E_a
\ge s+4\pi\sqrt{\beta(\beta-\kappa)}.
}
\tag{36}
$$

The same lower bound holds directly for the threshold-free realization \(\eta_a\) in (26): use its complete exterior response \(\eta_a+R\eta_a\) and the fixed-remote-support shell estimate recorded in the reservoir-geometry note. Its support multiplier is fixed after choosing the anchor, so the multiplier changes only polynomial constants.

For an inner-edge deficit of mass rate \(s=S_\kappa-\delta\), (36) becomes \(8.3221150842385\ldots-\delta\). A strict energy rate below \(4\pi\sqrt\beta\) therefore requires \(\delta>.7822927156230\ldots\) for this construction. This conditional obstruction does not prove that the actual initializer has such a deficit or exclude responses whose negative part also uses other scalar or spinning reservoirs.

The new result is therefore an explicit, feasible nonmonotone scalar band correction with two exact physical-window cancellations and ample actual reservoir margin. It does not close the signed inverse estimate, repair nonzero-spin deficits, or bound the new exterior relative to the canonical reserve. Those are the remaining requirements for turning this construction into a larger-gap positive initializer.
