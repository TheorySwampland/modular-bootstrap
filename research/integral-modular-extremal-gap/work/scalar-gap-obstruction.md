# Scalar gap obstruction and signed compensation

A homogeneous modular correction with a positive gap, zero threshold, and a nonzero nonnegative scalar row has scalar gap strictly smaller than
\[
g_* = 0.0840221347457977\ldots.
\tag{1}
\]
The spinning rows may have arbitrary signs and need only have absolute thermal convergence. In particular, a homogeneous correction whose entire scalar row is positive cannot be scaled to a gap \(g=\kappa A\) at large charge. This obstruction applies regardless of how much angular reserve is available.

The deterministic correction obtained by removing the low part of the automorphic constant does have an eventually positive scalar tail. Its scalar row must become negative between the gap and that tail. The complete kernel gives an explicit bound on where positivity resumes, while scalar crossing gives a lower bound on the negative mass. Thus a viable correction at a proportional gap must absorb a signed scalar response as well as its angular response.

The [entry](../ENTRY.md) was read in full. The accepted input is the full canonical completion and complete threshold-free repair in [the local repair section](../input/paper/sections/03-local-repair.tex). The preceding [scalar radius lift](scalar-radius-lift.md) and [positive scalar correction](scalar-positive-correction.md) fix the capacity problem to which the obstruction applies. The `physical_cell` helper developed the general scalar obstruction; the `charge_difference` branch supplied the complete-kernel tail estimate and quantitative negative-mass bound. Only this new note is written.

## Homogeneous setting

Let \(\sigma=(\sigma_J)_{J\in\mathbb Z}\) be real signed spectral measures with
\[
\operatorname{supp}\sigma_J\subseteq
\{E\ge |J|,\ E\ge g\},
\qquad g>0,
\tag{2}
\]
and assume joint absolute thermal convergence:
\[
\sum_J\int e^{-2\pi yE}\,d|\sigma_J|(E)<\infty
\qquad(y>0).
\tag{3}
\]
There is no threshold atom. Assume the reduced thermal function
\[
F(\tau)=\sqrt y
\sum_J\int e^{-2\pi yE+2\pi iJx}\,d\sigma_J(E),
\qquad \tau=x+iy,
\tag{4}
\]
is modular invariant. This is a homogeneous correction: it contains no polar vacuum.

The gap and (3) imply uniform exponential decay as \(y\to\infty\), with the same conclusion after any fixed number of derivatives. For example, fixing \(y_0>0\),
\[
|F(x+iy)|
\le
\sqrt y\,e^{-2\pi g(y-y_0)}
\sum_J\int e^{-2\pi y_0E}\,d|\sigma_J|(E)
\quad(y\ge y_0).
\tag{5}
\]
Continuity on the compact part of a fundamental domain and modularity therefore imply
\[
\|F\|_{L^\infty(\mathbb H)}<\infty.
\tag{6}
\]

If the scalar row is nonnegative, its Fourier coefficient satisfies
\[
0\le F_0(y)=\sqrt y\int e^{-2\pi yE}\,d\sigma_0(E)
\le \|F\|_\infty.
\tag{7}
\]
Putting \(y=R^{-1}\) gives
\[
\sigma_0([g,R])
\le e^{2\pi}\|F\|_\infty\sqrt R.
\tag{8}
\]
Thus scalar positivity forces polynomial scalar growth, even when the total variation of the spinning rows has much faster growth. This is the convergence point that allows a scalar sum rule to constrain all such corrections.

Define the ordinary modular average
\[
b(F)=\frac3\pi\int_{\mathcal F}F(\tau)\,\frac{dx\,dy}{y^2}.
\tag{9}
\]
It converges by (5).

## Convergent scalar crossing

Put \(k(E)=2\sqrt2\pi\sqrt E\), and define
\[
K_r(E)=
\frac{\log(1-e^{-k(E)r})-\log(1-e^{-k(E)/r})}
{r-r^{-1}},
\qquad r>0.
\tag{10}
\]
The removable value at \(r=1\) is
\[
K_1(E)=h(E):=\frac{k(E)}{e^{k(E)}-1}.
\tag{11}
\]
The homogeneous scalar identity is
\[
\int K_r(E)\,d\sigma_0(E)=\frac{\pi b(F)}6.
\tag{12}
\]
This is the convergent homogeneous specialization of [Benjamin–Chang–Fitzpatrick–Ramella, equation (1.6)](https://arxiv.org/html/2505.18314v1#S1.E6). The statement used here has no regularized polar contribution.

For completeness, let
\[
\Theta_r(\tau)=
\sqrt y\sum_{n,w\in\mathbb Z}
e^{-\pi y(n^2r^2+w^2/r^2)+2\pi ixnw}.
\]
Poisson summation and the primitive lattice decomposition give
\[
\Theta_r=r+\mathcal P
\left[r\bigl(\vartheta(r^2/y)-1\bigr)\right],
\qquad
\Theta_r=\Theta_{1/r},
\tag{13}
\]
where \(\mathcal P\) sums over \(\Gamma_\infty\backslash PSL(2,\mathbb Z)\). Pair (13) with \(F\), unfold the nonconstant term, and use
\[
\int_0^\infty y^{-3/2}
e^{-2\pi Ey-\pi n^2r^2/y}\,dy
=\frac{e^{-k(E)nr}}{nr}.
\tag{14}
\]
The resulting pairing is
\[
(F,\Theta_r)
=r\int_{\mathcal F}F\,d\mu
-2\int\log(1-e^{-k(E)r})\,d\sigma_0(E),
\]
which proves (12). Absolute unfolding follows from (5) and the positive lattice representation in (13). The spectral interchange follows from (8).

The same proof applies to signed scalar measures whose total variation has polynomial cumulative growth. This includes the complete bounded-seed corrections below. It does not assert convergence for arbitrary signed scalar Cardy tails.

## Universal scalar ceiling

Write \(r=e^t\), and differentiate (12) twice at \(t=0\). If
\[
W(E)=
\frac{k(E)^2e^{k(E)}}{(e^{k(E)}-1)^2}
\left[k(E)\coth\frac{k(E)}2-3\right],
\tag{15}
\]
then
\[
K_{e^t}(E)=h(E)+\frac{t^2}{6}W(E)+O(t^4),
\qquad
\int W(E)\,d\sigma_0(E)=0.
\tag{16}
\]
Polynomial cumulative variation justifies this differentiation uniformly for \(t\) in a fixed small interval.

It is convenient to use the equivalent kernel
\[
x=\sqrt2\pi\sqrt E,\qquad
q(E)=-W(E)
=x^2\operatorname{csch}^2x\,(3-2x\coth x).
\tag{17}
\]
It extends continuously to \(q(0)=1\), and
\[
q(E)=\frac{d}{dx}\left[x^3\operatorname{csch}^2x\right].
\tag{18}
\]
The function \(x\coth x\) increases strictly from \(1\) to infinity. Hence \(q\) is positive below a unique root and negative above it. Explicitly,
\[
x_*\coth x_*=\frac32,\qquad
x_*=1.2878394549601655\ldots,\qquad
g_*=\frac{x_*^2}{2\pi^2}.
\tag{19}
\]

**Proposition.** Under (2)–(4), if \(\sigma_0\ge0\) and \(\sigma_0\ne0\), then
\[
\inf\operatorname{supp}\sigma_0<g_*.
\tag{20}
\]

Indeed, if its support were contained in \([g_*,\infty)\), then (16) and the strict positivity of \(W\) above \(g_*\) would force
\(\sigma_0=m\delta_{g_*}\) for some \(m>0\). But (12) at \(r=1\) would give the positive value \(mh(g_*)\), whereas
\[
\lim_{r\to\infty}mK_r(g_*)=0.
\]
The right-hand side of (12) is independent of \(r\), a contradiction.

No sign condition on any \(J\ne0\) row entered this proof. In particular, a larger angular envelope or a different operation on the homogeneous correction cannot evade (20) while retaining its hypotheses.

There is a nearby explicit example. Euler's expansion gives
\[
\eta(\tau)=
\sum_{n\in\mathbb Z}(-1)^n
q_{\rm mod}^{(6n-1)^2/24},
\qquad q_{\rm mod}=e^{2\pi i\tau}.
\]
Thus \(F_\eta=\sqrt y|\eta(\tau)|^2\) is modular and has
\[
E=a_n+a_m,\qquad J=a_n-a_m,\qquad
a_n=\frac{(6n-1)^2}{24},
\]
with coefficient \((-1)^{n+m}\). The spins are integers, since
\(a_n=1/24+n(3n-1)/2\). The scalar condition \(a_n=a_m\) forces \(n=m\), so its scalar measure is
\[
\sigma_{\eta,0}=\sum_{n\in\mathbb Z}
\delta_{(6n-1)^2/12}\ge0.
\tag{21}
\]
The full gap is \(1/12\), the threshold is zero, and thermal absolute convergence is immediate. Consequently the supremum of the possible homogeneous scalar gaps lies in
\[
\frac1{12}\le g_{\rm hom}^{\rm sup}\le g_*.
\tag{22}
\]
Optimality of (19) is not claimed.

## Complete-column identity

The same kernel has an exact identity on every canonical completion column. This independently keeps track of the direct term, scalar threshold, and constant added in the accepted inverse.

For an input \((t,j)\), write the full canonical completion as
\[
\mathcal P_{t,j}
=\delta_{(t,j)}+Q_{\cdot,j}(\cdot,t)\,d\omega
+c_j\delta_{(0,0)},
\qquad
c_0=-1,\quad c_j=2d(|j|)\ (j\ne0).
\tag{23}
\]
At scalar output and scalar input, the actual cosine formula reduces to
\[
Q_{0,0}(E,t)=
\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\left(\frac{4\pi\sqrt{Et}}m\right)-1\right].
\tag{24}
\]
There is no extra factor \(2\) in (24): it has already been removed by \(2(\cos^2z-1)=\cos(2z)-1\).

For every integer \(\ell\ge1\), integration by parts using (18) gives
\[
I_\ell:=
\int_0^\infty E^{\ell-1}q(E)\,dE
=
\frac{2(1-2\ell)(2\ell+1)!\,\zeta(2\ell+1)}
{(8\pi^2)^\ell}.
\tag{25}
\]
Expanding (24), first for \(|t|<1/2\), and using
\(\sum_m\varphi(m)m^{-2\ell-1}=\zeta(2\ell)/\zeta(2\ell+1)\), yields
\[
\int_0^\infty q(E)Q_{0,0}(E,t)\,\frac{dE}{E}
=2\sum_{\ell\ge1}
(-1)^\ell(1-4\ell^2)(2t)^\ell\zeta(2\ell)
=1-q(t).
\tag{26}
\]
The final equality follows by expanding \(\coth x\) in (17).

For \(j\ne0\), define
\[
t_\pm=\frac{t\pm\sqrt{t^2-j^2}}2,
\qquad t_+t_-=\frac{j^2}{4}.
\tag{27}
\]
The scalar output kernel is the sum of the two cosine-minus-one kernels at \(t_+\) and \(t_-\), with the Ramanujan coefficient \(c_m(j)/m\). For one such argument \(z\), the counterpart of (26) is
\[
\begin{aligned}
G_j(z)
&:=\int_0^\infty q(E)
\sum_{m\ge1}\frac{c_m(j)}m
\left[\cos\left(\frac{4\pi\sqrt{Ez}}m\right)-1\right]
\frac{dE}{E}\\
&=\sum_{d\mid |j|}\mathfrak r(z/d^2),\\
\mathfrak r(z)
&=\frac{2w(3-6w-w^2)}{(1+w)^3},
\qquad w=2z.
\end{aligned}
\tag{28}
\]
Here the Ramanujan Dirichlet series cancels the zeta factor in (25). The elementary identity
\[
\mathfrak r(z)+\mathfrak r(1/(4z))=-2
\tag{29}
\]
and the divisor pairing \(d\leftrightarrow |j|/d\) therefore give
\[
\int_0^\infty q(E)Q_{0,j}(E,t)\,\frac{dE}{E}
=G_j(t_+)+G_j(t_-)
=-2d(|j|).
\tag{30}
\]

The power series in (26) and (28) initially converge near zero. Their integral expressions continue holomorphically through a connected neighborhood of the positive real axis: on compact sets with
\(\lvert\operatorname{Im}\sqrt z\rvert<1/\sqrt2\), the exponential decay of \(q\) dominates the cosine growth. This justifies continuation to every physical input in (26)–(30), including \(t=|j|\). It is unnecessary for both \(t_+\) and \(t_-\) to lie in the initial power-series disk.

Equations (23), (26), (30), and \(q(0)=1\) now prove the exact full-column relation
\[
\int q(E)\,d(\mathcal P_{t,j})_0(E)=0.
\tag{31}
\]
For the corrected kernel \(R=Q+12g\otimes g\), the added scalar measure is a multiple of
\[
C_0(dE)=E^{-1/2}\,dE.
\]
It is also annihilated, because
\[
\int_0^\infty q(E)E^{-1/2}\,dE
=\frac{\sqrt2}{\pi}
\left[x^3\operatorname{csch}^2x\right]_{0}^{\infty}=0.
\tag{32}
\]

The bounds on the full compact-input kernel justify integrating (31) against finite signed bounded seeds. Consequently (31) survives the complete inverse and threshold anchor. It also survives limits in scalar variation weighted by \(|q|\). This calculation does not drop the threshold atom from a column before it cancels.

## Eventual scalar tail of the deterministic correction

Let \(C\) denote the scalar measure \(C_0\), with zero spinning rows. Its reduced thermal transform is \(1/\sqrt2\). Set
\[
\kappa_g=C|_{0<E\le g},\qquad
H_g=C|_{E>g},\qquad
S_g=C-\operatorname{Repair}_g[\kappa_g].
\tag{33}
\]
The accepted complete repair has precisely the prescribed low measure and zero threshold. Thus \(S_g\) is homogeneous, has zero measure at \(0\le E\le g\), and has no threshold atom.

Let \(\sigma_g\) be the complete seed of that repair, including its threshold anchor. For \(g\ge2\), the accepted estimates give
\[
\operatorname{supp}\sigma_g\subseteq\{E\le3g\},
\qquad
V_g:=\|\sigma_g\|_{\rm TV}
\le 2\sqrt g\,e^{C g}.
\tag{34}
\]
Every constant \(C\) in an exponential estimate below is independent of \(g\), and may increase between displays. Define
\[
U_g=\int t^{1/4}\,d|\sigma_{g,0}|(t),
\qquad
K_g=\sum_{j\ne0}|j|\,\|\sigma_{g,j}\|_{\rm TV}.
\tag{35}
\]
In particular \(U_g\le(3g)^{1/4}V_g\) and \(K_g\le3gV_g\).

The actual corrected scalar kernel is smaller at large \(E\) than the generic \(O(\sqrt{Et})\) bound:
\[
|R_{0,0}(E,t)|
\le C(Et)^{1/4}\sqrt{\log(2+Et)}.
\tag{36}
\]
To prove this, put \(X=4\pi\sqrt{Et}\), \(a_m=\varphi(m)/m\), and \(\alpha=6/\pi^2\). Möbius inversion gives
\[
A(u):=\sum_{m\le u}a_m=\alpha u+O(\log(2+u)).
\]
Also,
\[
\int_0^\infty[\cos(X/u)-1]\,du=-\frac{\pi X}{2}.
\]
Thus the continuous main term of (24) is \(-3X/\pi=-12\sqrt{Et}\), exactly canceled by the rank-one term in \(R_{0,0}\).

Split the sum and integral at \(M=\max\{1,\sqrt{X\log(2+X)}\}\). The head contributes \(O(M)\). Abel summation of the remainder contributes
\[
O\left(\log(2+M)+
X\int_M^\infty\frac{\log(2+u)}{u^2}\,du\right)
=O\left(\log(2+M)+\frac{X\log(2+M)}M\right).
\]
This proves (36) for \(X\ge1\); the small-\(X\) estimate follows directly from (24) and the rank-one term.

For nonzero input spin, \(|c_m(j)|\le |j|\) and the same full scalar-output cosine formula give
\[
|R_{0,j}(E,t)|
=|Q_{0,j}(E,t)|
\le C|j|\log(2+Et).
\tag{37}
\]
Indeed, sum \((|j|/m)\min\{1,Et/m^2\}\), splitting at \(m\asymp\sqrt{Et}\). The continued arithmetic term vanishes at scalar output.

Above \(3g\), no direct term from the complete seed remains. If \(r_{g,0}\) is the repair numerator relative to \(dE/E\), (36)–(37) imply
\[
\frac{|r_{g,0}(E)|}{\sqrt E}
\le C\left[
U_gE^{-1/4}\sqrt{\log(2+3gE)}
+K_gE^{-1/2}\log(2+3gE)
\right].
\tag{38}
\]
It follows that, for some
\[
3g<L_g\le e^{C'g}\qquad(g\ge2),
\tag{39}
\]
the entire scalar tail is positive:
\[
S_{g,0}(dE)\ge\frac12E^{-1/2}\,dE
\qquad(E\ge L_g).
\tag{40}
\]
For each fixed smaller \(g>0\), the same argument gives a finite \(L_g\), without the uniform estimate (39).

The seed in (34) is the full seed. Omitting its anchor would invalidate both the spectral gap in (33) and the estimate being applied to the actual correction.

## Forced negative scalar mass

The corrected completion used in the accepted inverse has modular average zero. Its threshold anchor is another corrected completion and has the same property. Therefore the complete repair in (33) has average zero, and
\[
b(S_g)=\frac1{\sqrt2}.
\tag{41}
\]
Its scalar measure has polynomial total variation by the compact-seed bounds, so the scalar crossing identity applies without regularization. Equations (11), (12), and (16) give
\[
\int h\,dS_{g,0}=\frac{\pi}{6\sqrt2}=:m,
\qquad
\int W\,dS_{g,0}=0.
\tag{42}
\]

For \(g\ge g_*\), the scalar row of \(S_g\) cannot be nonnegative, by (20) and (40). In view of (40), all of its negative part is contained in the bounded interval \((g,L_g)\).

A quantitative bound follows for \(g>g_*\). Regard \(h,W\) as functions of \(k\), and put
\[
\mathcal R(k)=\frac{W(k)}{h(k)}
=\frac{k}{1-e^{-k}}
\left[k\coth(k/2)-3\right].
\tag{43}
\]
Both factors are positive and strictly increasing for \(k>k_*=2x_*\), since
\[
\frac{d}{dk}\frac{k}{1-e^{-k}}
=\frac{1-(1+k)e^{-k}}{(1-e^{-k})^2}>0,
\qquad
\frac{d}{dk}[k\coth(k/2)-3]
=\frac{\sinh k-k}{2\sinh^2(k/2)}>0.
\tag{44}
\]
Writing \(k_g=2\sqrt2\pi\sqrt g\), (42) gives
\[
\int W\,dS_{g,0}^-
=\int W\,dS_{g,0}^+
\ge \mathcal R(k_g)\int h\,dS_{g,0}^+
\ge m\mathcal R(k_g).
\tag{45}
\]

Moreover,
\[
W(k)=\sum_{n\ge1}nk^2(nk-3)e^{-nk},
\]
so
\[
W'(k)=-
\sum_{n\ge1}nk\bigl[(nk-3)^2-3\bigr]e^{-nk}<0
\qquad(k\ge3+\sqrt3).
\tag{46}
\]
Consequently, whenever
\[
g\ge \frac{(3+\sqrt3)^2}{8\pi^2}
=0.2836018539271659\ldots,
\]
the finite negative scalar mass obeys
\[
\boxed{\displaystyle
\|S_{g,0}^-\|_{\rm TV}
\ge \frac{\pi}{6\sqrt2}
\frac{e^{2\sqrt2\pi\sqrt g}-1}{2\sqrt2\pi\sqrt g}.}
\tag{47}
\]
This is a lower bound on the actual scalar negativity of the deterministic complete repair. At \(g=\kappa A\), its scale is exponential in \(\sqrt A\). It is not an exponential-in-\(A\) obstruction to a Cardy reserve.

There is also a useful location-dependent bound. For \(B\ge g_*\), define
\[
T(B):=\int_B^\infty W(E)E^{-1/2}\,dE
=\frac{\sqrt2}{\pi}x_B^3\operatorname{csch}^2x_B,
\qquad x_B=\sqrt2\pi\sqrt B.
\tag{48}
\]
Suppose a threshold-free homogeneous correction in a class where (16) is justified has scalar row at least \(C\) on \([g,B]\), with \(B>g>g_*\), and all scalar negativity is above \(B\) and bounded by \(MC\). Then
\[
M T(B)\ge T(g)-T(B),
\qquad
M\ge\frac{T(g)}{T(B)}-1.
\tag{49}
\]
For large separated endpoints, the ratio has the scale
\[
\frac{T(g)}{T(B)}
\sim
\left(\frac gB\right)^{3/2}
\exp\left(2\sqrt2\pi(\sqrt B-\sqrt g)\right).
\tag{50}
\]
Pushing negative scalar compensation farther out therefore requires a larger amplitude relative to the constant density. This comparison uses \(C\), not the much larger canonical Cardy envelope.

## Consequence for the capacity construction

The accepted constant-direction capacity representation has the form
\[
\eta+c\kappa_g
\quad\hbox{canonical},\qquad
\eta\ge r\omega_A\ \hbox{on }\Omega_g,
\qquad r>0.
\tag{51}
\]
Subtracting \(cC\) gives the threshold-free canonical measure
\(\nu=\eta-cH_g\), whose only possible negative row is scalar.

If \(c>0\), adding the deterministic \(cS_g\) gives exactly
\[
\nu+cS_g
=\eta-c\,\operatorname{Repair}_g[\kappa_g]|_{\Omega_g}
\quad\hbox{on }\Omega_g.
\tag{52}
\]
Its low spectrum and threshold vanish. Thus one can still succeed if the actual signed repair response is absorbed by the reserve. The obstruction (20) says that, at a macroscopic gap, one cannot replace this task by finding a homogeneous correction which is nonnegative on its entire scalar row.

Neither the sign \(c\le0\) nor a useful large-charge bound on \(c/r\) is established here. Equations (36)–(47) identify the actual scalar response which must be paid for, including its eventual positivity and unavoidable finite negative interval. They do not prove that the capacity reserve can pay for it.

Finally, the ceiling (20) is not a bound on a canonical spectrum. Its proof uses a homogeneous modular function which decays at the cusp. A canonical vacuum produces polar growth and a scalar Cardy tail; the ordinary \(q\) pairing generally diverges at large charge. Applying (20) directly to that canonical spectrum would discard precisely the polar contribution and convergence issue that distinguish the two problems.
