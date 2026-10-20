# Negative response forced by a modular mean

A homogeneous correction with gap \(g\), nonzero modular average, and absolute thermal convergence must have an exponentially large negative response in the full spectrum. In the natural polynomial response norm,
\[
d\rho_J^-(E)\le B_g^-\sqrt E\,d\omega_J(E),
\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}},
\]
the necessary cost is
\[
\boxed{B_g^-\ge C_*|I|\,g^{3/2}e^{\pi\sqrt3\,g}
\quad(g\ge1),}
\tag{1}
\]
where \(I\) is the ordinary modular integral and \(C_*>0\) is explicit below.

This applies to the actual complete correction \(S_g=C-\operatorname{Repair}_g[C|_{E\le g}]\), for which \(I=\pi/(3\sqrt2)\). The exponential dependence on \(g\) in the full repair response cannot be replaced by an \(e^{O(\sqrt g)}\) bound, even if only its negative part is estimated. The scalar-only lower bound from [the scalar gap obstruction](scalar-gap-obstruction.md) does not capture this compulsory full-spectrum cost.

The result leaves open whether a canonical Cardy reserve can absorb that cost at \(g=\kappa A\). It does not establish a useful bound for a normalized capacity coefficient or construct a positive spectrum at a proportional gap.

The [entry](../ENTRY.md) was read in full. The complete repair, its zero threshold, and its zero modular average are accepted from [the local repair section](../input/paper/sections/03-local-repair.tex). The `charge_difference` helper derived the mean and negative-part estimates; the main derivation retains the exact fundamental-domain width. The `physical_cell` helper identified the coefficient freedom discussed at the end. Only this new note is written.

## Spectral hypothesis

Let \(\rho_J\) be real signed measures satisfying
\[
\operatorname{supp}\rho_J\subseteq
\{E\ge g,\ E\ge |J|\},
\qquad g>0,
\tag{2}
\]
with no threshold atom, and suppose
\[
K_\beta:=
\sum_{J\in\mathbb Z}\int e^{-\beta E}\,d|\rho_J|(E)<\infty
\qquad(\beta>0).
\tag{3}
\]
Assume
\[
F(x+iy)=
\sqrt y\sum_J\int
e^{-2\pi yE+2\pi iJx}\,d\rho_J(E)
\tag{4}
\]
is modular invariant. Set
\[
I=\int_{\mathcal F}F(\tau)\,\frac{dx\,dy}{y^2},
\qquad
\mathcal F=
\{ |x|\le\tfrac12,\ |\tau|\ge1\}.
\tag{5}
\]
The gap and (3) imply uniform exponential decay at the cusp, so (5) is an ordinary convergent integral. No positivity of the scalar row or of \(F\) is assumed.

## Mean bound with exact geometry

Put \(y_0=\sqrt3/2\). The horizontal width of the fundamental domain at height \(y\) is
\[
w(y)=
\begin{cases}
1-2\sqrt{1-y^2},&y_0\le y\le1,\\
1,&y\ge1.
\end{cases}
\tag{6}
\]
For \(0<\beta<2\pi y_0\), (2)–(4) give
\[
|F(x+iy)|
\le\sqrt y\,K_\beta e^{-(2\pi y-\beta)g}
\qquad(y\ge y_0).
\tag{7}
\]
Consequently
\[
|I|\le K_\beta e^{\beta g}D_g,
\qquad
D_g:=
\int_{y_0}^\infty
w(y)y^{-3/2}e^{-2\pi gy}\,dy.
\tag{8}
\]
This is an exact bound, with no asymptotic approximation to the domain.

The width vanishes linearly at its lowest point:
\[
w(y_0+u)=2\sqrt3\,u+O(u^2).
\]
It follows directly by rescaling \(u=v/g\) that
\[
D_g\sim
\frac{\sqrt3}{2\pi^2y_0^{3/2}}\,
g^{-2}e^{-\pi\sqrt3\,g}.
\tag{9}
\]
For an explicit estimate valid at every \(g>0\), use
\[
w(y)\le8(y-y_0)\qquad(y\ge y_0).
\tag{10}
\]
On \([y_0,1]\), this follows by rationalizing \(1-2\sqrt{1-y^2}\); above \(1\), it follows from \(8(1-y_0)>1\). Substituting (10) in (8) gives
\[
D_g\le
\frac{2}{\pi^2y_0^{3/2}g^2}
e^{-\pi\sqrt3\,g},
\]
and hence
\[
K_\beta\ge
\frac{\pi^2}{2}y_0^{3/2}|I|\,g^2
e^{(\pi\sqrt3-\beta)g}.
\tag{11}
\]
The power \(g^2\) records the actual vanishing width of the domain near \(y_0\).

## Negative part from a physical crossing test

Write the thermally weighted Jordan masses as
\[
P_\beta=\sum_J\int e^{-\beta E}\,d\rho_J^+,
\qquad
N_\beta=\sum_J\int e^{-\beta E}\,d\rho_J^-,
\qquad
K_\beta=P_\beta+N_\beta.
\tag{12}
\]
Set \(y=\beta/(2\pi)<1\), and use the actual radial physical crossing kernel
\[
f_y(E,J)=
e^{-2\pi yE}-y^{-1}e^{-2\pi E/y}.
\tag{13}
\]
Modularity at \(\tau=iy\) gives
\[
\sum_J\int f_y\,d\rho_J=0.
\tag{14}
\]
There is no vacuum or threshold term in this equation.

On the full support \(E\ge g\),
\[
c_{\beta,g}e^{-\beta E}\le f_y(E,J)\le e^{-\beta E},
\]
where
\[
c_{\beta,g}:=
1-\frac{2\pi}{\beta}
\exp\left[-\left(\frac{4\pi^2}{\beta}-\beta\right)g\right].
\tag{15}
\]
Whenever \(c_{\beta,g}>0\), (14) implies
\[
N_\beta
\ge\sum_J\int f_y\,d\rho_J^-
=\sum_J\int f_y\,d\rho_J^+
\ge c_{\beta,g}P_\beta.
\]
Therefore
\[
\boxed{\displaystyle
N_\beta\ge
\frac{c_{\beta,g}}{1+c_{\beta,g}}K_\beta
\ge
\frac{c_{\beta,g}}{1+c_{\beta,g}}\,
\frac{|I|e^{-\beta g}}{D_g}.}
\tag{16}
\]
Thus the mean cannot be carried by large positive coefficients with a negligible negative part. This conclusion uses one exact physical crossing equation, with all spin rows retained.

## Gap-restricted polynomial envelope

Assume the negative measures have no atoms and obey
\[
d\rho_J^-(E)\le B_g^-\sqrt E\,d\omega_J(E)
\qquad(E\ge\max\{g,|J|\}).
\tag{17}
\]
If this domination fails for every finite \(B_g^-\), the claimed lower bound is automatic. Define
\[
L_\beta(g)=
\sum_J\int_{\max\{g,|J|\}}^\infty
\frac{\sqrt E}{\sqrt{E^2-J^2}}e^{-\beta E}\,dE.
\tag{18}
\]
Then \(N_\beta\le B_g^-L_\beta(g)\).

The following elementary estimate keeps the gap in the thermal weight:
\[
L_\beta(g)\le e^{-\beta g}\mathcal D_\beta(g),
\]
where
\[
\mathcal D_\beta(g)=
\frac{4\sqrt g}{\beta}
+\frac{2\sqrt\pi}{\sqrt\beta}
\left(1+\frac1{1-e^{-\beta}}\right).
\tag{19}
\]
To prove it, use
\[
\frac{\sqrt E}{\sqrt{E^2-j^2}}\le\frac1{\sqrt{E-j}}
\qquad(E>j\ge0).
\]
For \(j\le g\), put \(E=g+s\), count both spin signs, and bound the sum by
\[
2\sum_{n=0}^{\lfloor g\rfloor}(s+n)^{-1/2}
\le2s^{-1/2}+4\sqrt g.
\]
Integrating in \(s\) gives the first term of (19) and \(2\sqrt{\pi/\beta}\). For \(j>g\), put \(E=j+s\) and sum the remaining geometric series in \(j\), giving the last contribution. The integrable nonzero-spin edge singularity is included.

Combining (16)–(19) yields the exact necessary cost
\[
\boxed{\displaystyle
B_g^-\ge
\frac{c_{\beta,g}}{1+c_{\beta,g}}\,
\frac{|I|}{D_g\,\mathcal D_\beta(g)}.}
\tag{20}
\]
The factors \(e^{-\beta g}\) cancel. Choosing a fixed thermal parameter therefore gives a stronger polynomial factor than discarding the gap in (18).

In particular, take \(\beta=1\) and \(g\ge1\). Then \(c_{1,g}\ge1/2\), and
\[
\mathcal D_1(g)\le D_1\sqrt g,
\qquad
D_1=4+2\sqrt\pi
\left(1+\frac1{1-e^{-1}}\right).
\tag{21}
\]
Equations (11), (16), and (19) prove (1) with
\[
C_*=\frac{\pi^2y_0^{3/2}}{6D_1}.
\tag{22}
\]
Both the exponential rate and the one-sided character of this estimate are independent of the choice of complete repair.

## Application to the complete scalar correction

Let \(C\) be the homogeneous scalar measure \(E^{-1/2}\,dE\), whose reduced thermal function is \(1/\sqrt2\). Define
\[
S_g=C-\operatorname{Repair}_g[C|_{0<E\le g}].
\tag{23}
\]
The complete repair includes its threshold anchor. Its low measure is exactly the prescribed restriction of \(C\), and its scalar threshold is zero. Hence \(S_g\) satisfies (2) with zero threshold.

The accepted corrected completion has zero modular average, including the completion used for the threshold anchor. Thus
\[
I(S_g)=\frac{\pi}{3\sqrt2}.
\tag{24}
\]
Its negative part has a finite envelope constant in (17), by the accepted complete compact-seed response estimate. Consequently
\[
B_g^-(S_g)\ge
\frac{\pi C_*}{3\sqrt2}\,
g^{3/2}e^{\pi\sqrt3\,g}
\qquad(g\ge1).
\tag{25}
\]

The earlier scalar result forces a negative scalar interval and bounds its mass below by \(e^{O(\sqrt g)}\). Equation (25) concerns the full response and is substantially stronger in its exponential scale. It does not locate the response responsible for this larger norm in a particular spin row.

Suppose the mean is changed while the completed low spectrum and threshold are preserved. The difference of the two completed spectra is then a homogeneous gap-\(g\) measure. If its modular integral changes by \(\Delta I\), (20) applies to that difference with \(|I|=|\Delta I|\). A nonzero mean change therefore cannot be implemented by a correction with a subexponential polynomial response norm.

A separately constructed mean-zero correction is not excluded by this theorem. Establishing a useful scalar compensation with that property would require a new construction; subtracting a mean-changing auxiliary correction does not make its cost disappear.

## Capacity coefficient and remaining issue

The constant-direction capacity representation is
\[
\eta+c\kappa_g
\quad\hbox{canonical},\qquad
\kappa_g=C|_{E\le g},\qquad
\eta\ge r\omega_A\quad\hbox{on }\Omega_g.
\tag{26}
\]
Writing \(H_g=C|_{E>g}\), the corresponding threshold-free canonical candidate is
\[
\nu=\eta-cH_g.
\tag{27}
\]
For every \(t\ge0\),
\[
(\eta,c)\longmapsto(\eta+tH_g,c+t)
\tag{28}
\]
preserves (26), the reserve \(r\), and the actual candidate \(\nu\). Thus no upper bound on the raw ratio \(c/r\) can hold for all valid capacity representations. A quantitative selection theorem must impose a normalization or control the scalar deficit of \(\nu\), which is unchanged by (28).

At \(g=\kappa A\), (25) forces a polynomial response cost with rate at least \(\pi\sqrt3\,\kappa A\). A canonical envelope is exponentially large in \(A\) on such energies, so this estimate alone does not preclude payment by that envelope. It does show that the full signed compensation cannot be treated as an \(e^{O(\sqrt A)}\) perturbation in the polynomial response norm. An affordable normalized capacity selection or a concrete mean-zero compensation remains unresolved.
