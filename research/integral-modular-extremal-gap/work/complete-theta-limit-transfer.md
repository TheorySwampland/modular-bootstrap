# Physical approach to the complete scalar threshold

Date: 2026-10-22. Status: every strict calibrated primary threshold in the stated local parameter box is physically approachable. The inward displacement, positive cut, full vacuum, and real-phase conditions have uniform margins. This removes a possible physical obstruction between the complete primary optimum and its limiting physical realization under the accepted HMR premises.

The construction uses the proved [contact measure](complete-theta-contact.md), [mass calibration](full-modular-calibration.md), [whole-radius comparison](complete-theta-radius.md), [displacement and cut](complete-theta-displacement.md), and [complete vacuum budget](complete-theta-vacuum.md). It does not repeat an earlier certificate or optimize a new fixed physical instance.

## Calibrated parameter

Use the physical scalar functions
\[
y=\frac{K(1-v)}{K(v)},\quad t=e^{-2\pi/y},\quad r=\sqrt t,
\quad
\kappa=\frac{4(2v-1)K(1-v)^2}{\pi^2},
\]
\[
b=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\]
Assume
\[
v\in[.897,.898],\quad r\in[.0067,.0069],
\quad y\in[.629,.64],\quad \kappa b>0,
\]
\[
m=m_*(t,\kappa)\in(.305,.315),\qquad
\kappa-M(t,m)-48c(t,m)=0,
\]
\[
\boxed{\kappa b<2c(t,m).}
\tag{1}
\]
Let \(n\) and \(R\) be the unit positive-half contact mass and integrated stationary reward at the boundary circle. The exact matching identity is
\[
R=c(1-48n)>0.
\tag{2}
\]
The nominal boundary strength is \(Q_0=\kappa b/R\). The following uniform bounds leave room for its physical regularization.

## Mass and density

Put \(A=r/(1+r)^2\). The contact estimate
\(\|f/A-f_C\|_{1/2}<3/40\) implies
\[
\frac nA\le n_C(m)+\frac{3m}{160},
\qquad n_C(m)=\frac{K(m)-E(m)}\pi.
\tag{3}
\]
Convexity of \((1-mu)^{-1/2}\) gives its chord upper bound on \(0\le u\le1\). Applying it under the elliptic integral yields
\[
n_C(m)\le\frac m{16}+\frac{3m}{16\sqrt{1-m}}.
\]
Thus, using \(\sqrt{1-m}>827/1000\),
\[
\boxed{
n<\frac{69/10000}{(1+69/10000)^2}
\frac{63}{200}\left(\frac{13}{160}+\frac{375}{1654}\right)
<\frac1{1500}.
}
\tag{4}
\]
The last inequality is rational. In particular
\[
Q_0<\frac2{1-48n}<\frac{250}{121}<\frac{21}{10}.
\tag{5}
\]

The same chord bound and the first two positive terms of the binomial series give
\[
f_C(0)=\frac{2K(m)}\pi
\le\frac12+\frac1{2\sqrt{1-m}},
\qquad
n_C(m)\ge\frac m4+\frac{3m^2}{32}.
\]
Consequently the normalized positive-half angular density at its maximum obeys
\[
D=\frac{\sqrt m f(0)}{2\pi n}
\le
\frac{\frac12+\frac1{2\sqrt{1-m}}+\frac3{40}}
{2\pi\sqrt m\left(\frac{37}{160}+\frac{3m}{32}\right)}.
\]
Using \(\pi>157/50\), \(\sqrt m>69/125\), and the parameter endpoints,
\[
\boxed{
D<
\frac{23/40+500/827}
{2(157/50)(69/125)(37/160+3(61/200)/32)}
<\frac43.
}
\tag{6}
\]
The density is decreasing by the displacement theorem, so this controls its entire positive half. Equations (4) and (6) are uniform over the calibrated arc interval and do not depend on a sampled density.

## Explicit regularization path

For a small fixed \(h>0\), set
\[
\rho=1-h,\qquad p=\rho t,
\qquad \varepsilon=\frac{h^3}{100},
\qquad \bar\delta=2\varepsilon=\frac{h^3}{50}.
\tag{7}
\]
Solve the complete equilibrium at \(p\), keeping the arc parameter \(m\), and then delete the central interval of width \(\varepsilon\). The primary displacement theorem applies directly at \(p\); it incurs no separate displacement penalty. Its decreasing-density estimate also holds there.

The background and operator depend continuously on \(p\) in the analytic norm, with uniformly bounded inverses. The integrated Poisson evaluation proves that the retained stationary reward \(D_h\) converges to \(R\). Its cut loss is bounded by
\[
P_{\max}\bar\delta n=O(h^2),
\qquad P_{\max}=\frac{2-h}{h}.
\tag{8}
\]
The uncut stationary difference is \(O(h)\), uniformly on a compact parameter box: the contact density is analytic near the center, even there, and has uniformly bounded mass away from that center. Splitting its Poisson integral into a fixed central interval and its complement gives the usual \(O(h)\) estimate; the analytic Fredholm density changes by \(O(h)\) as well. This argument retains the integrated central Poisson contribution.

Choose the exact strength \(Q_h=\kappa b/D_h\). Then
\[
Q_h\longrightarrow Q_0,
\qquad n(p,m)\longrightarrow n(t,m),
\]
and the complete cut primary budget tends to
\[
Q_h[1-48n(p,m)+52\bar\delta n(p,m)]
\longrightarrow\frac{\kappa b}{c}<2.
\tag{9}
\]
Hence it is strictly below two for all sufficiently small fixed \(h\). This gives damping at every required primary radius and on the reflected contour.

For those \(h\), the remaining uniform conditions can be arranged as
\[
\rho\ge\frac{999}{1000},\qquad
Q_h<\frac{21}{10},\qquad
N_0=Q_h n(p,m)<\frac1{700}.
\tag{10}
\]
The mass bound follows from (4) and \((21/10)/1500<1/700\). Since the uncut density is below \(4/3\), taking \(\bar\delta<1/21\) gives retained normalized density below \(7/5\). Also
\[
\bar\delta\le\frac3{250}(1-\rho)^2
\tag{11}
\]
for the small \(h\) in (7). Its vacuum cut cost is \(O(\bar\delta/h^2)=O(h)\). Thus the two relevant singular losses are controlled simultaneously; the cut is not held fixed while the roots approach the stationary circle.

## Uniform vacuum and real sign

The [six-term complete vacuum estimate](complete-theta-vacuum.md) remains valid with \(N_0<1/700\). The complete-field cap is unchanged because it uses only \(Q_h<21/10\) and \(\Lambda(\sqrt p)<1/140\). Every other contribution scales linearly with the mass upper bound. Therefore
\[
\boxed{
G_{\rm vacuum}
<\frac52\left[\frac{597}{1000}
+\frac87\left(\frac8{125}+\frac1{800}
+\frac1{50}+\frac{17}{500}+\frac1{250}\right)\right]
=\frac{1033}{560}<\frac{37}{20}<2.
}
\tag{12}
\]
All odd factors, the analytic root map, discriminant, exterior root term, and central cut remain in this estimate.

The support bounds of the same theorem still give \(|\mathcal A|<23300\), positive real part, a strictly positive retained width, and the endpoint envelope \(H_{\mathcal A}<34\). The retained density bound \(7/5\) now yields
\[
\int\log|1-\rho e^{i\theta}|\,d\omega
\ge\frac75\frac\pi2\left(\frac12\log\rho-1\right)
>-\frac94.
\tag{13}
\]
For example use \(\rho\ge999/1000\), \(\log\rho\ge-1/999\), and \(\pi<22/7\).

The real-envelope coefficient \(\mathfrak B\) defined in the vacuum note still lies in \((-4,0)\). Replacing its former chord loss \(-4\) by \(-9/2\) gives, over the entire interval \(0\le z\le v\),
\[
\begin{aligned}
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)
&\ge-\frac14\log v+N(\mathfrak B-9/2)\\
&>\frac{51}{2000}-\frac{17}{1400}
=\frac{187}{14000}>\frac1{80}>0.
\end{aligned}
\tag{14}
\]
The coefficient multiplying \(N\) is negative, so replacing retained mass by \(1/700\) is in the correct direction.

The negative-primary scalar margin is uniformly greater than
\[
\frac{1+(629/1000)^2}{12}
-\left(\frac18+\frac3{700}\right)\frac{103}{1000}
>\frac1{10}.
\tag{15}
\]
The mixing estimate depends only on \(v\) and is unchanged: it remains below \(9/800<1/85\).

## Threshold consequence

For each strict parameter in (1), choose \(h\) small enough to satisfy (9)–(11), then hold it fixed. The retained measure has compact support of positive width and all primary, vacuum, real-phase, and mixing inequalities are strict. The finite positive rational approximation and two-channel HMR transfer from [complete-theta-physical.md](complete-theta-physical.md) therefore apply. They retain the complete eta-dressed vacuum \(F_0-2F_1+F_2\), the full primary half-line, integer ceiling powers, and fixed-charge swapping.

All approximation, cut, contour, and strength choices precede the large-charge limit. In particular this construction is not a charge-dependent cut approaching a real root.

Suppose the scalar analysis identifies a threshold \(v_*\) in the interior of the local box, with \(\kappa b<2c\) for \(v<v_*\) sufficiently close to it. The preceding construction applies separately to every such fixed \(v\). Since \(\mu(v)=[1+y(v)^2]/12\) is continuous,
\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\mu(v_*).}
\tag{16}
\]
This limiting conclusion requires no finite family to attain the equality case. It closes physical approach to the complete primary threshold in this box, under the same accepted HMR premises as the explicit certificate. It does not identify the sharp spectral constant or extend optimality to functionals outside the defined shape-mixture method.
