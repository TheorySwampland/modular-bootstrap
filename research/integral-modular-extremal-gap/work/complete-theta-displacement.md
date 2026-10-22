# Complete theta displacement and positive cut

Date: 2026-10-22. Status: an explicit physical regularization interface for the complete theta contact measure. Solving the equilibrium equation at the displaced root radius preserves the whole-primary estimate without a displacement penalty. A fixed positive central cut has the small, uniform cost proved below. The integrated stationary Poisson reward is evaluated before any limiting operation.

The [entry](../ENTRY.md) was reread in full. This note uses the proved [complete contact](complete-theta-contact.md) and [whole-radius comparison](complete-theta-radius.md). It executes no numerical producer, scan, or older certificate. A new directed instance must still verify its scalar inequalities and the independent vacuum and real-phase conditions.

## Displaced equilibrium

Let the desired vacuum parameter determine
\[
t=e^{-2\pi K(v)/K(1-v)},\qquad \kappa>0,\qquad b>0.
\]
Choose fixed
\[
0<\rho<1,\qquad p=\rho t\le T:=\frac1{20000},\qquad
\frac3{10}\le m\le\frac8{25},\qquad R=\frac1{128}.
\tag{1}
\]
Construct the complete theta equilibrium at \(p\), including its background and root-map feedback at \(p\). Explicitly, replace the parameter called \(t\) by \(p\) throughout the contact equation:
\[
(I+\mathcal T_{p,m})f_p=\mathcal E_m\mathcal B_{\sqrt p},
\]
\[
a_k(f_p)=2\sum_{l\ge1}b_{kl}p^lM_l(f_p),\qquad
\mathcal T_{p,m}f_p=
\sum_{k\ge1}a_k(f_p)p^k\mathcal E_mD_k.
\tag{2}
\]
The line density is
\[
\eta_p(x)=\frac{\sqrt{m-x^2}}\pi f_p(x^2),\qquad
n=\int_0^{\sqrt m}\eta_p(x)\,dx,
\]
and the symmetric circular density is
\[
g_p(\theta)=
\frac{\sqrt{(1-u)(m-u)}}{2\pi}f_p(u),\qquad
u=\sin^2(\theta/2),\quad |\theta|\le\theta_m.
\tag{3}
\]
Its positive half is pushed through \(w=pe^{i\theta}\) and then through \(j(w)\). The vacuum coordinate remains \(t\); the density is not evaluated at the vacuum circle and then moved while keeping its old feedback equation.

All hypotheses of the contact and radius theorems hold at \(p\). Therefore the complete root-potential increment of this unit measure is at most \(\mathcal B_r(\phi)\) for every \(0<r\le R\), on both the folded and reflected contour. For strength \(Q>0\), the uncut full phase consequently satisfies
\[
\boxed{
\mathcal E_{Q\nu_p}(r,\phi)
\le-[2-Q(1-48n)]\mathcal B_r(\phi).
}
\tag{4}
\]
There is no primary displacement error in (4). This is an application of the same uniform theorem at a different admissible parameter, rather than a nonuniform continuity estimate near the moving root circle.

## Decreasing density

Put \(A_p=\sqrt p/(1+\sqrt p)^2\) and \(U=1/2\). The contact theorem gives
\[
\left\|f_p/A_p-f_C\right\|_U<e_*:=\frac3{40},
\qquad f_C(u)=\frac2\pi\Pi(u\mid m)\ge1.
\tag{5}
\]
For \(e=f_p/A_p-f_C\), the analytic norm also gives
\[
|e(u)|\le e_*,\qquad
|e'(u)|\le\frac{e_*}{U-m}\quad(0\le u\le m).
\]
The standard half-angle derivative estimate for
\(\sqrt{(1-u)(m-u)}f_C(u)\) then proves monotonicity whenever
\[
1-m-e_*\left[1+m+\frac{2m}{U-m}\right]>0.
\tag{6}
\]
Uniformly on the stated interval, its left side is at least \(943/3000>3/10\). Thus the full circular density (3) is positive and decreases away from zero. Positivity alone is not being used to infer this monotonicity.

Its normalized positive-half maximum is exactly
\[
D_p=\frac{g_p(0)}n
=\frac{\sqrt m\,f_p(0)}{2\pi n}.
\tag{7}
\]
A coarse analytic fallback is \(D_p<2\): use
\(f_p(0)<A_p(5/4+3/40)=53A_p/40\),
\(n>37A_pm/160\), \(\pi>3\), and \(\sqrt m>1/2\).
A directed producer should use its much sharper enclosed \(f_p(0)\) and \(n\); it may use the convenient rational bound \(D_p\le6/5\) once that scalar comparison passes.

## Positive central cut

Delete \(0\le\theta<\varepsilon\) from the positive-half measure, for a fixed \(\varepsilon>0\). Let \(d\) be its removed unit mass. Any chosen upper bound \(D\ge D_p\) gives
\[
0\le d\le\delta n,\qquad \delta=D\varepsilon.
\tag{8}
\]
The removed symmetric density is even and decreasing, including its downward jump at the cut. Its cusp logarithmic potential has its angular minimum at zero at every radius. Deleting that potential can only lower the cusp angular increment, including at the root circle.

The analytic root-map increment need not have that sign. With
\[
L_{20}(q,p)=\sum_{k,l\ge1}k^2b_{kl}q^kp^l,
\]
its deleted contribution has absolute value at most
\[
8d\,(1-\cos(\phi/2))L_{20}(r^2,p).
\]
Because the coefficients are positive,
\[
\frac{(1+r)^2}{r}L_{20}(r^2,p)
\le\frac{(1+R)^2}{R}L_{20}(R^2,p).
\]
The full-series bounds from the radius theorem yield
\[
L_{20}(R^2,p)<\frac1{299}+\frac1{299^2},
\]
\[
C_{\rm cut}:=
8\frac{(1+R)^2}{R}L_{20}(R^2,p)<\frac72.
\tag{9}
\]
Since \(\mathcal B_r\ge D_r\ge r(1+r)^{-2}(1-\cos(\phi/2))\), the retained root-potential increment is at most
\[
\mathcal B_r+C_{\rm cut}d\,\mathcal B_r.
\]
Keep the complete background coefficient at its retained mass \(Q(n-d)\). The cut phase is therefore bounded by
\[
\boxed{
\mathcal E_{Q\nu_{p,\varepsilon}}(r,\phi)
\le-\{2-Q[1-48n+(48+C_{\rm cut})d]\}\mathcal B_r(\phi).
}
\tag{10}
\]
No higher-odd inflation factor is needed in (10): every retained odd theta factor remains inside the complete background.

If \(n_-\le n\le n_+\) and \(Q\le\bar Q\), a convenient sufficient condition is
\[
\boxed{\bar Q[1-48n_-+52\delta n_+]<2.}
\tag{11}
\]
Its bracket is positive in the small-mass range of the contact theorem. Equations (10)–(11) cover the entire primary interval, its cusp endpoint in the usual normalized sense, and the reflected angles.

## Uniform Poisson evaluation

The exact stationary reward of a root \(w=pe^{i\theta}\), at the prescribed vacuum nome \(t\), is
\[
h_t(w)=P_\rho(\theta)-1-\kappa
-2\operatorname{Re}\sum_{k,l\ge1}k b_{kl}t^kp^le^{il\theta}.
\tag{12}
\]
Indeed, \(H_t(w/t)-1=-2t\partial_t\log F(t,w)\), with \(w\) held fixed. The unit uncut reward is
\[
D_0=J_\rho(f_p)-(1+\kappa)n-\mathcal H_{t,p}(f_p),
\]
\[
\mathcal H_{t,p}(f)=
2\sum_{k,l\ge1}k b_{kl}t^kp^lM_l(f).
\tag{13}
\]
This keeps every modular harmonic in the stationary average.

Suppose a new producer has a polynomial
\(f_{\rm app}(u)=\sum_{j=0}^Jf_ju^j\) and proves
\[
\|f_p-f_{\rm app}\|_{1/2}\le E.
\tag{14}
\]
The exact positive-half moments are
\[
\beta_j=\frac{m^{j+1}}{4^{j+1}}
\frac{\binom{2j}{j}}{j+1},\qquad
n_{\rm app}=\sum_jf_j\beta_j,
\qquad n_\pm=n_{\rm app}\pm\frac m4E.
\tag{15}
\]
For the Poisson integral set
\[
d_\rho=\frac{1-\rho}{2\sqrt\rho},\qquad
c_\rho=\frac{1-\rho^2}{4\rho},
\]
\[
I_0=\frac{\sqrt{d_\rho^2+m}-d_\rho}{2d_\rho},\qquad
I_j=\beta_{j-1}-d_\rho^2I_{j-1}.
\tag{16}
\]
Then the polynomial integral and its infinite-density error obey
\[
J_{\rm app}=c_\rho\sum_jf_jI_j,\qquad
\boxed{|J_\rho(f_p)-J_{\rm app}|\le\frac{\sqrt m}{2}E.}
\tag{17}
\]
The error is uniform as \(\rho\uparrow1\). To prove it, write the positive-half density in angle coordinates and use
\(\sqrt{(1-u)(m-u)}\le\sqrt m\), together with
\(\int_0^\pi P_\rho(\theta)\,d\theta=\pi\).
There is no factor \((1-\rho)^{-1}\) multiplying the density error.

In particular, a directed normalized-density bound is
\[
D_p\le
\frac{\sqrt m\,[f_{\rm app}(0)+E]}{2\pi n_-}.
\tag{18}
\]
Only this scalar bound is needed to choose the cut probability in (8).

## Stationary logarithm tail

Let \(\mathcal I\) be a finite set of known root-logarithm coefficients, for example all \(k+l\le8\). Evaluate
\[
\mathcal H_{\rm app}=
2\sum_{(k,l)\in\mathcal I}k b_{kl}t^kp^lM_l(f_{\rm app}).
\]
Choose rational upper radii \(t\le S_0:=R^2\), \(p\le T\), and a complete positive-series upper bound \(\bar L_{10}(S_0,T)\). Define
\[
L_{10}^{\rm tail}=
\bar L_{10}(S_0,T)
-\sum_{(k,l)\in\mathcal I}k b_{kl}S_0^kT^l.
\tag{19}
\]
Every omitted coefficient is nonnegative, so this subtraction bounds the whole tail at the smaller actual arguments. Positivity of the true measure and (14) give
\[
\boxed{
|\mathcal H_{t,p}(f_p)-\mathcal H_{\rm app}|
\le E_H: =
2n_+L_{10}^{\rm tail}
+\frac m2E\bar L_{10}(S_0,T).
}
\tag{20}
\]
This permits signed polynomial coefficients in \(f_{\rm app}\); no positivity of that approximating polynomial is assumed.

## Retained stationary reward

The pointwise correction satisfies
\[
|H_t(w/t)-1|
\le2\bar L_{10}(S_0,T)<\frac2{299}.
\tag{21}
\]
If \(1+\kappa>2\bar L_{10}(S_0,T)\), then the stationary reward removed by the cut is at most
\[
P_{\max}d,\qquad P_{\max}=\frac{1+\rho}{1-\rho}.
\]
Therefore a directed lower bound for the exact retained unit reward is
\[
\boxed{
D_*=
J_{\rm app}-\frac{\sqrt m}{2}E
-(1+\kappa)n_+
-\mathcal H_{\rm app}-E_H
-P_{\max}\delta n_+.
}
\tag{22}
\]
Whenever \(D_*>0\), choose the exact retained strength
\[
Q=\frac{\kappa b}{D_{\rm exact}},\qquad
\bar Q=\frac{\kappa b}{D_*},\qquad
\bar N=\bar Qn_+.
\tag{23}
\]
This imposes vacuum stationarity at the prescribed \(v\), while \(Q\le\bar Q\) and the retained physical mass is at most \(\bar N\). Equation (11) is then a directly usable sufficient primary condition.

The central Poisson contribution is preserved. The contact solution depends continuously on \(p\) in the analytic norm because its background and operator do, and the inverses are uniformly bounded. Hence \(f_p\to f_t\) as \(p\uparrow t\). Formula (17), or the polynomial recurrence followed by its uniform error, gives
\[
J_\rho(f_p)\longrightarrow\frac{\sqrt m}{2}f_t(0)
=\pi g_t(0).
\tag{24}
\]
This is the integrated positive-half reward. The full symmetric density gives twice this value. No pointwise substitution of the boundary Poisson kernel is made. For a joint vanishing-cut limit, \(P_{\max}\delta\to0\) requires \(\varepsilon=o(1-\rho)\); the fixed choices below already impose the needed separation quantitatively.

## Fixed usable budget

The proposed single directed instance uses
\[
\boxed{\rho=1-10^{-8},\qquad\varepsilon=10^{-24}.}
\tag{25}
\]
If the new scalar comparison (18) proves \(D_p<6/5\), take \(\delta=(6/5)10^{-24}\). Then
\[
P_{\max}=199999999,\qquad
P_{\max}\delta<\frac{12}{5}\,10^{-16},\qquad
52\delta=\frac{312}{5}\,10^{-24}.
\tag{26}
\]
Thus the cut removes less than \((12/5)10^{-16}n_+\) from the unit stationary reward, and its sufficient primary-budget addition is \((312/5)10^{-24}\bar Qn_+\). These are fixed mathematical choices, made before finite atomic approximation or the large-charge limit.

For \(0<\kappa\le1\), the density-enclosure contribution in (22), apart from the explicitly separated logarithm tail, is less than \(E/2\): use \(\sqrt m/2<2/7\), \(m/4\le2/25\), \(\bar L_{10}<1/299\), and (26). The exact Poisson recurrence consequently retains its accuracy even at this very small radial offset.

The analytic fallback \(D_p<2\) remains available if desired, with \(\delta=2\varepsilon\); a sharper normalized-density requirement imposed elsewhere must still be checked independently. The cut produces compact support with strictly positive shape width, since \(p<t\), \(\varepsilon>0\), and the accepted root-map bounds give a strictly positive imaginary part away from the real root. The complete vacuum and real-phase estimates, the new scalar execution, and finite positive approximation are separate interfaces. This note alone makes no new numerical claim for the spectral constant.
