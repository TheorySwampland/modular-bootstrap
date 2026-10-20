# Positive smoothing with a mixed polar source

An arbitrarily small retained part of the boosted polar source suffices for full positive absolutely continuous feasibility. For every \(0<\theta\le1\), the source
\[
v_\theta=(1-\theta)v_a+\theta\mathcal L_wv_a
\tag{1}
\]
has an exactly modular positive primary measure
\[
\eta_\theta=h_\theta\beta,\qquad
\frac{\theta}{2}\le h_\theta
\le \frac{3\theta}{2}
+K(1-\theta)^{3/2}\theta^{-1/2},
\qquad \beta=\mathcal L_w\nu.
\tag{2}
\]
It retains the boosted gap and integer spins. The constant \(K\) depends on the fixed input and boost, but not on \(\theta\).

The improvement enabling (2) is an all-angular sampling bound with exponent \(2/3\), including atoms at a spin edge. Uniform thermal bounds permit \(\theta\downarrow0\) and recovery of a canonical positive limit, but the limit can lose absolute continuity. Neither canonical positive smoothing nor integerization has been established by this argument.

The [entry](../ENTRY.md) was reread in full. The fixed-input signed representative and full capacity theorem are from [positive capacity](positive-capacity.md). The analytic bounds and actual-input counting estimate are from [one-sided sampling](one-sided-sampling.md). The `physical_cell` helper supplied the rapidity curvature argument and identified the remaining obstruction to pairing the boost generator with a saturated limit. The mixed-source existence and compactness statements below are new deductions. No independent review was performed.

## The stronger one-sided estimate

Use the fixed hypotheses and notation of [one-sided sampling](one-sided-sampling.md): \(\nu\) is a positive discrete canonical input at \(a\ge100\), with shifted gap \(g>0\); \(w\) is an even smooth nonnegative compact boost density, positive near zero, satisfying the accepted inverse-measure theorem; and
\[
\begin{gathered}
\beta=\mathcal L_w\nu,\qquad
\Gamma=2\pi\sqrt a,\qquad
S(E,J)=\sqrt{E+J}+\sqrt{E-J},\\
\xi=q\beta,\qquad
\mathcal N(f)=\int|q||f|\,d\beta.
\end{gathered}
\tag{3}
\]
The signed \(\xi\) is exactly canonical at \(a\), with bounded \(q\), a compact negative part, and an eventually positive tail.

Choose the proved boosted lower exponent \(\Gamma_b>\Gamma\), and fix
\[
H=e^{-dS},\qquad
0\le d<\Gamma_b-\Gamma,\qquad
\Gamma_H=\Gamma_b-d>\Gamma.
\tag{4}
\]
Then there is a finite constant \(C_H\), independent of the physical family, such that every finite real angular crossing test satisfies
\[
\boxed{
\int f_-\,d\nu
\le
C_H\mathcal N(f)^{1/3}
\left(\int Hf_-\,d\beta\right)^{2/3}.
}
\tag{5}
\]
These are fixed-parameter constants; no uniformity in the charge or boost width is asserted.

### Curvature in signed rapidity

The analytic propagation and interpolation argument in [one-sided sampling, equations (20)–(28)](one-sided-sampling.md) also controls any fixed energy derivative. In particular, for each \(\gamma<\Gamma\),
\[
|f|+|\partial_Ef|+|\partial_E^2f|
\le C_\gamma\mathcal N(f)(1+E)^p e^{-\gamma S}
\tag{6}
\]
at sufficiently high physical energies, uniformly in spin. To obtain the second derivative, use a fixed sufficiently high derivative in the same one-sided interpolation argument; its exponent loss can again be made arbitrarily small.

For \(j=|J|>0\), write
\[
E=j\cosh u,\qquad u\in\mathbb R,
\qquad F_J(u)=f(j\cosh u,J).
\tag{7}
\]
The function is even in \(u\). Lift each row measure evenly to signed rapidity, with half its mass at each sign; folding changes density constants only. The reference measure is \(du\). For \(J=0\), use \(E=e^u\) and \(F_0(u)=f(e^u,0)\).

The second rapidity derivative is
\[
F_J''=(E^2-j^2)\partial_E^2f+E\partial_Ef
\tag{8}
\]
in a nonzero row, and \(E^2\partial_E^2f+E\partial_Ef\) in the scalar row. On
\[
|s|\le \rho_E=\frac{c}{1+E},
\tag{9}
\]
the energy changes by \(O(1)\), and \(S\) changes by a bounded amount. Thus (6) bounds \(|F_J''(u+s)|\) by
\[
D=C\mathcal N(f)(1+E)^{p+2}e^{-\gamma S(E,J)}.
\tag{10}
\]
Increase its constant and polynomial degree so that it also satisfies
\[
|F_J(u)|\le D\rho_E^2.
\tag{11}
\]

Suppose \(F_J(u)=-v<0\). Choose the sign of \(s\) for which \(F_J'(u)s\le0\). Taylor's theorem then gives
\[
F_J(u+s)\le-v+\frac D2s^2\le-\frac v2
\quad\hbox{for }0\le|s|\le\sqrt{v/D}.
\tag{12}
\]
Equation (11) keeps this interval inside (9). At a spin edge \(u=0\), evenness gives \(F_J'(0)=0\), and the same argument applies. Crossing \(u=0\) in the signed lift also causes no problem.

The rapidity density of \(H\beta\) is at least a constant times \(e^{\Gamma_HS(E,J)}\) throughout this short interval. Writing
\[
N=\mathcal N(f),\qquad
\varepsilon=\int Hf_-\,d\beta,
\]
equation (12) yields
\[
\varepsilon
\ge c e^{\Gamma_H S}\frac{v^{3/2}}{\sqrt D}.
\tag{13}
\]
Consequently
\[
f_-(E,J)
\le C N^{1/3}\varepsilon^{2/3}(1+E)^{p'}
\exp\!\left[-\frac{2\Gamma_H+\gamma}{3}S(E,J)\right].
\tag{14}
\]
Choose \(\gamma<\Gamma\) sufficiently close to \(\Gamma\) that \((2\Gamma_H+\gamma)/3>\Gamma\). The actual unit-cell counting bound at exponent \(\Gamma\), proved in the preceding note, makes (14) summable against \(\nu\) over the whole tail.

The remaining compact band has finitely many original levels. Each supplies a positive rapidity-density lower bound for its own boost on a neighborhood of its lift, because \(w\) is positive near zero. Compact derivative bounds and the same signed-rapidity Taylor argument prove (14), with level-dependent constants, at those finitely many points. Summing proves (5).

The exponent gain uses curvature and both rapidity directions. The local model \(u^2-t\) has negative value \(t\) at zero and negative area proportional to \(t^{3/2}\). Thus higher derivative bounds alone do not improve this quadratic-contact mechanism to a linear sampling inequality.

## Full positive feasibility for the mixed source

Use (5) with \(H=1\), and put
\[
Q=\|q\|_{L^\infty(\beta)},\qquad
L=C_1Q^{1/3}.
\tag{15}
\]
For \(p=\int f_+\,d\beta\), \(n=\int f_-\,d\beta\), the canonical budget obeys
\[
b_a(f)=\int f\,d\nu
\ge -L(p+n)^{1/3}n^{2/3}.
\tag{16}
\]
The exact boosted budget is
\[
b_w(f)=-\langle f,\mathcal L_wv_a\rangle
=\int f\,d\beta=p-n.
\tag{17}
\]
This identity uses exact modularity of the boosted full input.

Consider arbitrary \(c\ge0\) and \(\lambda>0\). Combining (16) and (17),
\[
cb_a(f)+\lambda b_w(f)
\ge
\lambda(p+n)-2\lambda n
-cL(p+n)^{1/3}n^{2/3}.
\tag{18}
\]
For \(u,n\ge0\), direct maximization in \(u/n\) gives
\[
cL u^{1/3}n^{2/3}-\lambda u
\le
\frac{2}{3\sqrt3}(cL)^{3/2}\lambda^{-1/2}n.
\tag{19}
\]
Therefore
\[
cb_a(f)+\lambda b_w(f)
\ge-M(c,\lambda)\int f_-\,d\beta,
\quad
M(c,\lambda)=
2\lambda+\frac{2}{3\sqrt3}(cL)^{3/2}\lambda^{-1/2}.
\tag{20}
\]
Applying this to \(-f\) gives the matching upper inequality. The full angular capacity theorem produces a nonnegative density \(k\le M(c,\lambda)\) representing every budget \(cb_a+\lambda b_w\) simultaneously.

For \(0<\theta\le1\), apply (20) with
\[
c=1-\theta,\qquad \lambda=\theta/2.
\]
Add the positive measure \((\theta/2)\beta\). Its resulting multiplier satisfies
\[
\frac{\theta}{2}\le h_\theta
\le
\frac{3\theta}{2}
+\frac{2\sqrt2}{3\sqrt3}
L^{3/2}(1-\theta)^{3/2}\theta^{-1/2},
\tag{21}
\]
and its full crossing budget is
\[
(1-\theta)b_a+\theta b_w=-\langle\,\cdot\,,v_\theta\rangle.
\tag{22}
\]
Equations (21)–(22) prove (1)–(2).

The construction gives the following exact properties:

* \(v_\theta+\eta_\theta\) is modular under the full group. All angular \(S\) constraints hold, and integer spin supplies \(T\) invariance.
* \(\eta_\theta\) is positive and absolutely continuous on the physical spin rows, with gap at least \(g_\beta=e^{-2T_*}g>0\).
* It has all-temperature convergence. For each fixed \(\theta>0\), its density is bounded above and below by positive multiples of the actual boosted density.
* The source differs from the canonical polar measure by at most
\[
\|v_\theta-v_a\|_{\rm TV}
\le8\theta.
\tag{23}
\]
Here \(\|v_a\|_{\rm TV}=4\), and the positive probability boost does not increase total variation.

For \(\theta>0\), \(v_\theta\) is generally not a canonical vacuum. It contains a boosted polar distribution in addition to the original canonical atoms. Thus these measures are not members of the problem's canonical discrete class, even though their positive primary part has the desired support and exact modularity with the stated source.

## Uniform thermal compactness as the mixture vanishes

The cap in (21) diverges as \(\theta\downarrow0\), but the thermal masses have bounds independent of \(\theta\).

For \(0<y<1\), the radial crossing test is
\[
f_y(E)=e^{-2\pi yE}-y^{-1}e^{-2\pi E/y}.
\tag{24}
\]
Choose \(y\) sufficiently small that
\[
\delta_y
=1-y^{-1}e^{-2\pi(1/y-y)g_\beta}>0.
\tag{25}
\]
Then \(f_y(E)\ge\delta_y e^{-2\pi yE}\) for \(E\ge g_\beta\). Exact crossing and (22) imply
\[
\int e^{-2\pi yE}\,d\eta_\theta
\le
\delta_y^{-1}
\bigl[(1-\theta)b_a(f_y)+\theta b_w(f_y)\bigr].
\tag{26}
\]
The right side is bounded independently of \(0<\theta\le1\). Both endpoint budgets are nonnegative because they are integrals against \(\nu\) and \(\beta\).

For any requested positive temperature \(t\), choose such a \(y<t\). Monotonicity in temperature and (26) then give
\[
\sup_{0<\theta\le1}
\int e^{-2\pi tE}\,d\eta_\theta<\infty.
\tag{27}
\]
This conclusion uses positivity, the fixed positive gap, and one radial equation at a suitable smaller temperature; it does not use the diverging density cap.

Consequently every sequence \(\theta_n\downarrow0\) has a vaguely convergent subsequence with a positive limit \(\eta_0\), supported on the same physical cone and above \(g_\beta\). The bounds (27) give local compactness and all-temperature summability of the limit. They also justify full crossing in the limit: each crossing kernel is bounded by a constant times \(e^{-2\pi tE}\) for some \(t>0\), and the uniform bound at \(t/2\) makes its exterior integral tend to zero uniformly as the cutoff increases. The compactly supported polar measures converge in total variation by (23). Therefore
\[
v_a+\eta_0
\quad\hbox{is exactly modular}.
\tag{28}
\]
No absolute-continuity conclusion follows. A bounded cap independent of \(\theta\) would give one, but (21) does not provide it. The limit may concentrate onto the original atomic input or another singular positive canonical measure. At a fixed input, canonical positive feasibility was already supplied by \(\nu\); the new result is the positive absolutely continuous path with explicit source and cap control.

There is a conditional arithmetic implication. If one could replace the mixed-source measures along \(\theta_n\downarrow0\) by exactly modular positive integer primary measures with the same sources and a common positive gap, then (26)–(27) would also hold for those measures. Uniform mass bounds on finite bands and integer multiplicities would make a subsequential limit locally finite and integral; the same tail argument would give the canonical vacuum. No such integerization theorem for these mixed-source inputs is established here. In particular, a positive eventual tail and the existence of the path (2) do not supply its required finite initialization.

## The remaining canonical direction

The saturation pattern from the preceding note has not been excluded. Working in rapidity improves the one-sided exponent, but it does not force a saturated analytic function to vanish identically.

There is also a specific obstruction to a tempting boost-generator argument. At a saturated interior level, the limiting function and its first derivative vanish, while its rapidity curvature is nonnegative. However the available decay is every exponent strictly below the input rate \(\Gamma\), whereas the input can grow at rate \(\Gamma\). Pairing the boost generator with \(\nu\) need not converge. A nonzero finite boost worsens the decay on one rapidity branch. Thus one cannot infer a polar derivative identity or its sign for the limiting function by formally passing the original finite-test identity to the limit.

The mixed source in (1) supplies a rigorously positive direction for the full capacity problem. An allowed canonical charge change \(A-a=o(a)\) has not been shown to supply that direction, and the limit \(\theta\downarrow0\) loses the proved density control. Establishing one of those two missing steps, or integerizing the mixed-source path with the necessary finite response control, remains necessary for the intended integrality transfer.
