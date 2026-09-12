# Spin sector and integer thermal test

Date: 12 September 2026. This note extends the [central local spin law](angular-integral-route.md) to individual integer spins proportional to the central charge, in an explicit temperature and rapidity region. The proof combines a convergent angular contour shift with the [rotating vacuum bound](rotating-route.md); it assumes neither parity symmetry nor a positive infimum twist gap. In that region every subexponential initial segment of the sectorwise Newton sign hierarchy is automatic for positive real spectral measures, and the previously established low-moment integer corrections have exponentially small upper envelopes. This gives a limitation of these particular tests, not a proof or counterexample for Conjecture C.

## Setup

Suppose a hypothetical family in the full torus class has

\[
a=\frac{c-1}{12},\qquad
g\geq(1/12+\varepsilon)c,\qquad c\longrightarrow\infty,
\tag{1}
\]

with fixed \(\varepsilon>0\), where every nonvacuum primary obeys \(\Delta_\alpha\geq g\). Fix

\[
0<U<\tfrac12\log(1+24\varepsilon).
\tag{2}
\]

Use

\[
M_J(y)=\sum_{\alpha:J_\alpha=J}d_\alpha e^{-2\pi y\Delta_\alpha},
\qquad
P(z_L,z_R)=\sum_\alpha d_\alpha e^{-2\pi(z_Lh_\alpha+z_R\bar h_\alpha)},
\tag{3}
\]

for \(y>0\) and \(\Re z_L,\Re z_R>0\). All-temperature convergence and \(h,\bar h>0\) make the second sum normally convergent on compact subsets of this product of right half-planes. All results before the integer-test application also hold for the positive real-weight relaxation with the same convergence, integer spin, gap, and full crossing.

For positive \(y\) and real \(b\) with \(|b|<y\), set

\[
t_L=y+b,\quad t_R=y-b,\quad
p=t_Lt_R=y^2-b^2,\quad
u=\tfrac12\log(t_L/t_R).
\tag{4}
\]

The controlled domain is

\[
\mathcal D_U=\{(y,b): y>0,\ |b|<y,\ p<3/4,\ |u|<U\}.
\tag{5}
\]

Every uniform estimate below is on a fixed compact subset of this open domain, and is uniform over the spectra satisfying (1). The endpoint \(p=3/4\), the rapidity endpoint, and temperatures depending on \(c\) outside such a compact set are not covered.

## Exact angular contour

For fixed \(y\), the series

\[
\mathcal P_y(w)=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}e^{2\pi i wJ_\alpha}
\]

is holomorphic in \(|\Im w|<y\), normally convergent on each closed smaller strip, and one-periodic. These facts follow directly from \(|J|<\Delta\) and integer spin. Integrating the periodic holomorphic function \(\mathcal P_y(w)e^{-2\pi iJw}\) around a rectangle gives the exact formula

\[
\boxed{
M_J(y)=e^{2\pi bJ}\int_{-1/2}^{1/2}
P(t_L-ix,t_R+ix)e^{-2\pi iJx}\,dx.
}
\tag{6}
\]

The two vertical sides cancel. Thus (6) is ordinary Fourier inversion and a justified contour shift of the entire convergent primary sum.

Write

\[
v(z_L,z_R)=(1-e^{-2\pi z_L})(1-e^{-2\pi z_R}).
\]

The independent-variable continuation of full \(S\), proved in [rotating-route.md](rotating-route.md), and the eta transformation give

\[
\begin{aligned}
P(z_L,z_R)+v(z_L,z_R)
={}&(z_Lz_R)^{-1/2}
\exp\!\left[\pi a\left(z_L^{-1}+z_R^{-1}-z_L-z_R\right)\right]\\
&\quad\times\left[P(z_L^{-1},z_R^{-1})+v(z_L^{-1},z_R^{-1})\right].
\end{aligned}
\tag{7}
\]

The square root means the product of the analytic square roots of the two right-half-plane variables, positive on positive real values. In particular, no conjugacy or parity premise enters (7).

## Global control of the shifted contour

At \(z_L=t_L-ix,z_R=t_R+ix\), let

\[
T_L=\frac{t_L}{t_L^2+x^2},\qquad
T_R=\frac{t_R}{t_R^2+x^2},\qquad
V=\frac1{t_L}+\frac1{t_R}.
\tag{8}
\]

The image rapidity stays within the original wedge:

\[
\left|\tfrac12\log(T_L/T_R)\right|\leq |u|.
\tag{9}
\]

For example, if \(t_L/t_R=r\geq1\), the ratio \(T_L/T_R=r(t_R^2+x^2)/(t_L^2+x^2)\) increases from \(1/r\) to \(r\) as \(x^2\) increases. Interchanging the two temperatures proves the other case.

Absolute values of primary terms at these complex arguments are bounded by the primary sum at \((T_L,T_R)\). The absolute vacuum null factor is likewise at most a compact-set constant times its positive-temperature counterpart. The rotating theorem, applied using (9), therefore bounds the right side of (7) by

\[
C_K\exp\!\left[\pi a\left(W(x)-2y\right)\right],
\qquad
W(x)=\max\left(T_L+T_R,T_L^{-1}+T_R^{-1}\right).
\tag{10}
\]

Indeed the positive reduced function at \((T_L,T_R)\) is bounded by a constant times the vacuum at the cold member of its inversion pair. Its exponential is \(\pi aW(x)\); all square-root and null prefactors are uniformly bounded on the compact temperature set in question.

Both candidate exponents are strictly smaller than \(V\) away from zero:

\[
\begin{aligned}
V-T_L-T_R
&=x^2\left[\frac1{t_L(t_L^2+x^2)}+
\frac1{t_R(t_R^2+x^2)}\right],\\
V-T_L^{-1}-T_R^{-1}
&=V(1-x^2-p).
\end{aligned}
\tag{11}
\]

On \(|x|\leq1/2\), the last expression is at least \(V(3/4-p)>0\). The direct vacuum subtracted from (7) is bounded, while \(V-2y=2y(p^{-1}-1)>0\). Consequently (10)–(11) give

\[
\boxed{
\frac{|P(t_L-ix,t_R+ix)|}{e^{\pi a(V-2y)}}
\leq C_K e^{-\kappa_K a x^2},
\qquad |x|\leq\tfrac12.
}
\tag{12}
\]

This controls the whole shifted period, including every rational angular point. No separate assumption about cancellation at rational spin residues is made. The strict condition \(p<3/4\) is precisely what controls the second branch of (11) at the edge of this period; the proof does not remove it.

Near \(x=0\), the transformed temperature product is greater than one, since its value at zero is \(p^{-1}>4/3\). The gap-dependent rotating bound then gives exponential vacuum dominance, uniformly in a fixed neighborhood of zero. Removing the direct vacuum in (7) gives

\[
P(t_L-ix,t_R+ix)
=B(x)\exp\!\left[\pi a\left(
\frac1{t_L-ix}+\frac1{t_R+ix}-2y\right)\right]
+O_K\!\left(e^{\pi a(V-2y)-\kappa_Ka}\right),
\tag{13}
\]

where

\[
B(x)=\frac{(1-e^{-2\pi/(t_L-ix)})(1-e^{-2\pi/(t_R+ix)})}
{\sqrt{(t_L-ix)(t_R+ix)}}.
\tag{14}
\]

The error in (13) is an absolute bound with the displayed normalization, sufficient for integration. It is not obtained by differentiating a real-temperature asymptotic.

## Individual spin proportional to central charge

Define

\[
j_y(b)=\frac12(t_L^{-2}-t_R^{-2})
=-\frac{2yb}{(y^2-b^2)^2}.
\tag{15}
\]

This is a strictly decreasing bijection from \((-y,y)\) to \(\mathbb R\). For a given \(a,y,J\), let \(b=b(y,J/a)\) be its unique solution to \(j_y(b)=J/a\). This choice has sign opposite to \(J\).

**Theorem.** Suppose the pairs \((y,b(y,J/a))\) remain in a fixed compact subset \(K\subset\mathcal D_U\). Then

\[
\boxed{
\begin{aligned}
M_J(y)
={}&\frac{(1-e^{-2\pi/t_L})(1-e^{-2\pi/t_R})}
{\sqrt p\,\sqrt{a(t_L^{-3}+t_R^{-3})}}\\
&\times\exp\!\left[\pi a(V-2y)+2\pi bJ\right]
\left[1+O_K(a^{-1})\right].
\end{aligned}
}
\tag{16}
\]

This is uniform over all such integer spins, which include a nonzero interval of \(J/a\) around zero at every fixed \(0<y<\sqrt3/2\). It is a statement about each spin, rather than a spin window whose width grows with \(c\).

To prove it, insert (13) into (6), and use (12) outside a fixed central neighborhood. The Taylor expansion of the exponent is

\[
\begin{aligned}
\frac1{t_L-ix}+\frac1{t_R+ix}
=V+i(t_L^{-2}-t_R^{-2})x
-(t_L^{-3}+t_R^{-3})x^2+O_K(x^3).
\end{aligned}
\tag{17}
\]

Equation (15) cancels the linear phase against \(e^{-2\pi iJx}\) exactly. With \(C=t_L^{-3}+t_R^{-3}\), the resulting Gaussian integral is

\[
\int_{\mathbb R}e^{-\pi aCx^2}\,dx=(aC)^{-1/2}.
\tag{18}
\]

For an explicit error justification, restrict first to \(|x|\leq a^{-2/5}\); (12) makes the omitted integral exponentially small on the scale \(e^{-\kappa a^{1/5}}\). Expand the analytic amplitude through its linear term and the exponent through its cubic term on this interval. After putting \(x=z/\sqrt a\), the terms of relative order \(a^{-1/2}\) are odd polynomials in \(z\) and integrate to zero on the symmetric interval. The remaining integrals are bounded by \(a^{-1}\) times a fixed Gaussian polynomial moment. The Taylor remainders are uniform on \(K\), and the positive \(B(0)\) and \(C\) are bounded away from zero there. This proves the relative error in (16).

At \(J=O(\sqrt a)\), solving (15) gives \(b=-y^3J/(2a)+O_K(J^3/a^3)\). Formula (16) recovers the existing central Gaussian, including its normalization. At a fixed nonzero \(J/a\), it instead supplies a genuine spin large-deviation exponent

\[
\Phi(y,j)=\pi(V-2y)+2\pi b(y,j)j,
\qquad
\log M_J(y)=a\Phi(y,J/a)-\tfrac12\log a+O_K(1).
\tag{19}
\]

## Dimension localization at an individual spin

The theorem at neighboring temperatures also controls the dimension distribution conditional on one of these spins. Define

\[
D_*(y,j)=1+\tfrac12(t_L^{-2}+t_R^{-2}).
\tag{20}
\]

With \(j\) held fixed, the saddle condition makes the derivative through \(b(y,j)\) cancel, so direct differentiation of the explicit smooth exponent gives

\[
\partial_y\Phi(y,j)=-2\pi D_*(y,j),\qquad
\partial_y^2\Phi(y,j)=\frac{8\pi}{t_L^3+t_R^3}>0.
\tag{21}
\]

This differentiates (19)'s explicit exponent, not its asymptotic remainder. For example, the conditional upper tail satisfies

\[
\Pr_{J,y}\!\left(\Delta/a\geq D_*+\delta\right)
\leq e^{-2\pi a t(D_*+\delta)}
\frac{M_J(y-t)}{M_J(y)}.
\tag{22}
\]

For sufficiently small fixed \(t>0\), both saddle pairs remain in a compact subset of (5). Equations (19) and (21) make the logarithmic rate in (22) strictly negative. The lower tail uses \(y+t\). Thus the conditional probability outside any fixed neighborhood of \(D_*\) is exponentially small, uniformly on a fixed compact subset of (5).

In particular every such integer spin contains primaries in the corresponding dimension window for all sufficiently large \(c\). Define the finite multiplicity-weighted count

\[
N_{J,c}(\delta)=\sum_{\substack{\alpha:J_\alpha=J\\|\Delta_\alpha/a-D_*|<\delta}}d_\alpha.
\]

It obeys

\[
\left|a^{-1}\log N_{J,c}(\delta)-2\pi V\right|
\leq2\pi y\delta+O_{K,\delta}\!\left(\frac{\log a}{a}\right),
\tag{23}
\]

because \(\Phi+2\pi yD_*=2\pi V\). The charge limit is taken before \(\delta\downarrow0\). Since

\[
D_*=1+\frac{\cosh(2u)}p>\frac73,
\tag{24}
\]

this argument only forces dimensions above limiting ratio \(7/36\). It does not approach the gap coefficient required by Conjecture C. Its new content is the individual-spin conclusion for spins proportional to \(c\).

## Consequence for integer thermal tests

For each sector put

\[
G_J=\max(g,|J|),\qquad
L_J=e^{-2\pi yG_J},\qquad
A_J=\frac{M_J(y)}{L_J}.
\tag{25}
\]

The physical support has \(\Delta\geq G_J\); equality at \(G_J=|J|\) is not required. Thus \(z=e^{-2\pi y(\Delta-G_J)}\) is a valid cap variable in \((0,1]\).

The local theorem proves a useful positive lower rate for \(A_J\) throughout its domain, even using only \(G_J\geq |J|\). Set \(q=|b|\). Equations (15) and (19) give

\[
\begin{aligned}
\Phi(y,j)+2\pi y|j|
&=2\pi y\left[
\frac{y+3q}{(y-q)(y+q)^2}-1\right]\\
&\geq 2\pi y(p^{-1}-1)>0.
\end{aligned}
\tag{26}
\]

The inequality follows by comparing the displayed fraction with \(p^{-1}\): their ratio is \((y+3q)/(y+q)\geq1\). Therefore, uniformly on a fixed compact subset,

\[
\boxed{
\log A_J\geq2\pi ay(p^{-1}-1)-\tfrac12\log a-O_K(1).
}
\tag{27}
\]

In particular all these sectors have exponentially large normalized mass. The prescribed total gap can make the exponent larger than this simple spin-cap lower bound.

Apply the [Newton coefficient theorem](newton-integer-route.md) separately to the positive measure at this spin, with moments and a generating identity valid for \(|t|<1\):

\[
S_{n,J}=e^{2\pi nyG_J}M_J(ny),\qquad
\exp\!\left(\sum_{n\geq1}\frac{(-1)^{n-1}}nS_{n,J}t^n\right)
=\sum_{k\geq0}e_{k,J}t^k.
\tag{28}
\]

Every positive real spectral measure with this cap obeys

\[
e_{k,J}\geq\binom{A_J}{k}\geq0,
\qquad 0\leq k\leq A_J+1.
\tag{29}
\]

Consequently every subexponential order schedule \(\log k(c)=o(c)\) is automatic in every sector controlled by (16), uniformly on its fixed compact domain. This extends the dimension-only limitation to an explicit set of individual spins proportional to \(c\). It says nothing about sectors outside the domain, and it does not exclude stronger joint constraints using these same moments.

The known low-moment cuts have similarly small upper envelopes here. With \(\beta=2\pi y\), the [integer mass-and-energy improvement](nonlinear-source-route.md) has correction \(D_{E,J}=L_J\theta\log(1/\theta)/\beta\), where \(\theta=\{A_J\}\), so

\[
0\leq\frac{D_{E,J}}{M_J(y)}
\leq\frac1{e\beta A_J}.
\tag{30}
\]

For fixed real \(r>1\), the two-temperature correction to the cap bound is \(L_J^r(\theta-\theta^r)\), and its size relative to \(L_J^{r-1}M_J(y)\) is at most

\[
\frac{(r-1)r^{-r/(r-1)}}{A_J}.
\tag{31}
\]

For the [sharp third-moment inequality](third-thermal-moment-route.md), let \(F_3(s)\) denote the linked theorem's sharp normalized lower bound on the third moment when the normalized second moment is \(s\), and define

\[
s_J=\frac{M_J(2y)}{M_J(y)^2}.
\]

The cap itself gives \(M_J(2y)\leq L_JM_J(y)\), hence \(s_J\leq A_J^{-1}\). No local law at temperature \(2y\) is needed. For \(A_J>1\), its relative improvement over Cauchy–Schwarz is bounded by

\[
\frac{F_3(s_J)-s_J^2}{s_J^2}
\leq\frac{4s_J}{27(1-s_J)}
\leq\frac4{27(A_J-1)}.
\tag{32}
\]

Equations (27), (30)–(32) show exponential suppression of these particular gains throughout the controlled spin range; any of the gains can also vanish. These are bounds on specified necessary inequalities, not a comparison theorem for every nonlinear use of integrality.

## Remaining scope

The tilted theorem requires the same gap-dependent rapidity wedge as the rotating theorem and the additional strict condition \(t_Lt_R<3/4\) that makes angular inversion globally controllable. It does not establish a local law for every spin or all temperatures below one. In particular the far-spin region outside the wedge, the central spin range at heights at or above \(\sqrt3/2\), and coupled integer constraints remain open directions.

The angular and two-temperature identities in the proof use full \(S\), integer spin, positivity and convergence. Integer multiplicities enter only in the stated test application; the asymptotic law and its large normalized sector mass already hold in the positive real-weight relaxation. No high-gap modular example is constructed, and no asymptotic upper bound for the complete torus gap follows.

## Verification

An independent reviewer accepted the contour shift, square-root convention, global shifted-angular bound, uniform saddle expansion, conditional concentration and all three integer-test applications. A separate algebra check accepted the angular inequalities, Gaussian coefficient and positive Newton rate. The full written note also received an independent read; its requested clarifications define the lower gap and the multiplicity-weighted count explicitly. Relative links and display-math delimiters were checked locally. All formulas are derived from the exact convergence and crossing statements above and the linked reviewed notes; no external numerical fit, formal Fourier extraction, or additional source theorem is used.
