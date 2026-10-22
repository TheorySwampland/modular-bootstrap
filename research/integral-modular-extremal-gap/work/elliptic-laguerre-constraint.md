# Elliptic Laguerre constraint

This note gives an explicit moment formulation of exact modular invariance at the order-three elliptic point and a uniform, exponentially small **absolute** error when degree-growing jets are truncated to a finite energy band. It applies to the actual integral class and to its positive-real or positive-measure relaxation. It does not establish a new gap bound or construct a spectrum.

The first-order consequence, including the exponentially precise even/odd spin balance, is proved in [elliptic-parity-imbalance.md](elliptic-parity-imbalance.md). The integer compactness and limiting-construction criterion are already developed in [integrality-transfer.md](integrality-transfer.md); they are not reproved here. The new component is the explicit Laguerre source system, its uniform degree-growing absolute tail bound, and the resulting finite-band positivity problem.

## Convention

Write

\[
a=\frac{c-1}{12},\qquad E=\widehat E=\Delta-a,\qquad
F(\tau)=\sqrt{\operatorname{Im}\tau}\,|\eta(\tau)|^2Z(\tau).
\]

Let the nonvacuum counting measure be

\[
\mu=\sum_\alpha d_\alpha\delta_{(E_\alpha,J_\alpha)},
\qquad E_\alpha\ge |J_\alpha|,\quad J_\alpha\in\mathbb Z.
\]

For the uniform large-\(a\) estimate, assume

\[
E_\alpha\ge\kappa a
\tag{1}
\]

for a fixed \(\kappa>0\). All thermal sums converge. Neither parity symmetry nor integrality of \(d_\alpha\) is needed for the analytic identities and bounds below.

Set

\[
\rho=\frac12+i\frac{\sqrt3}{2},\qquad
y_*=\frac{\sqrt3}{2},\qquad b_*=2\pi y_*=\pi\sqrt3.
\]

The vacuum contribution is represented by four signed numerator atoms:

| \(E\) | \(J\) | Coefficient |
| --- | --- | --- |
| \(-a\) | \(0\) | \(1\) |
| \(1-a\) | \(1\) | \(-1\) |
| \(1-a\) | \(-1\) | \(-1\) |
| \(2-a\) | \(0\) | \(1\) |

At \(\rho\), the phase \((-1)^J\) turns all four vacuum contributions positive. This sign is retained throughout.

## Exact jet polynomial

Use the elliptic disk coordinate

\[
w=\frac{\tau-\rho}{\tau-\bar\rho},\qquad
\tau(w)=\frac{\rho-\bar\rho w}{1-w}.
\]

For coefficient calculations, regard \(z\) as independent of \(w\), then set \(z=\bar w\). The elementary primary kernel divided by its value at \(\rho\) is

\[
\begin{aligned}
K_{E,J}(w,z)
&=\left[\frac{1-wz}{(1-w)(1-z)}\right]^{1/2}\\
&\quad\times\exp\left[-b_*(E+J)\frac{w}{1-w}
-b_*(E-J)\frac{z}{1-z}\right].
\end{aligned}
\tag{2}
\]

The square root is its analytic branch with value one at the origin. In particular,

\[
\sqrt{\operatorname{Im}\tau(w)}\,
e^{-2\pi E\operatorname{Im}\tau(w)+2\pi iJ\operatorname{Re}\tau(w)}
=\sqrt{y_*}\,(-1)^J e^{-b_*E}K_{E,J}(w,\bar w).
\tag{3}
\]

Define real polynomials \(P_{mn}\) by

\[
K_{E,J}(w,z)=\sum_{m,n\ge0}P_{mn}(E,J)w^mz^n.
\]

The Laguerre generating function gives the explicit formula

\[
P_{mn}(E,J)=
\sum_{\ell=0}^{\min(m,n)}
(-1)^\ell\binom{1/2}{\ell}
L_{m-\ell}^{-1/2}\!\bigl(b_*(E+J)\bigr)
L_{n-\ell}^{-1/2}\!\bigl(b_*(E-J)\bigr).
\tag{4}
\]

Each polynomial has total degree at most \(m+n\), and

\[
P_{mn}(E,J)=P_{nm}(E,-J).
\]

The modular transformation \(g(\tau)=1-1/\tau\) fixes \(\rho\) and acts by

\[
w\longmapsto e^{-2\pi i/3}w.
\]

Therefore the exact forbidden-jet equations are

\[
\boxed{
\sum_\alpha(-1)^{J_\alpha}d_\alpha
e^{-b_*\Delta_\alpha}P_{mn}(E_\alpha,J_\alpha)
=-\mathcal V_{mn}(a),
\qquad m-n\not\equiv0\pmod3,
}
\tag{5}
\]

where the complete vacuum source is

\[
\begin{aligned}
\mathcal V_{mn}(a)
&=P_{mn}(-a,0)\\
&\quad+e^{-b_*}\left[P_{mn}(1-a,1)+P_{mn}(1-a,-1)\right]\\
&\quad+e^{-2b_*}P_{mn}(2-a,0).
\end{aligned}
\tag{6}
\]

No large-\(a\) approximation has been used in (2)–(6).

Conversely, for a spectrum with uncensored integer-spin support and all thermal convergence, all equations (5) imply exact modular invariance. Indeed, positivity and thermal convergence make the spectral expression real analytic on the upper half-plane. The equations say that its entire Taylor germ at \(\rho\) is invariant under \(g\). Real-analytic continuation gives \(F(g\tau)=F(\tau)\) everywhere. Integer spin gives \(T\)-invariance, and \(g=TS\), so \(S\)-invariance follows. This converse requires all jets; no finite degree is asserted to suffice.

## First-order source

The first polynomials are

\[
P_{10}=\frac12-b_*(E+J),\qquad
P_{01}=\frac12-b_*(E-J).
\]

Their sum and difference in (5) give

\[
\sum_\alpha(-1)^{J_\alpha}d_\alpha
\left(E_\alpha-\frac1{2b_*}\right)e^{-b_*\Delta_\alpha}
=\left(a+\frac1{2b_*}\right)(1+e^{-b_*})^2
-2e^{-b_*}(1+e^{-b_*}),
\tag{7}
\]

\[
\sum_\alpha(-1)^{J_\alpha}J_\alpha d_\alpha
e^{-b_*\Delta_\alpha}=0.
\tag{8}
\]

The total unsigned energy-weighted sum in (7) grows like a constant times \(a e^{\pi a/\sqrt3}\) under (1), whereas its signed value is only of order \(a\). Thus the normalized even/odd imbalance is exponentially small. The companion note supplies the constants and error bounds. Equations (4)–(6) retain the higher-order information omitted by that first-order statement.

## Uniform thermal cap

For \(0<s<2\pi\), let

\[
M_a(s)=\sum_\alpha d_\alpha e^{-sE_\alpha},\qquad
y=\frac{s}{2\pi},\qquad
r_a(s)=\frac{2\pi}{s}
\exp\left[-\kappa a\left(\frac{4\pi^2}{s}-s\right)\right].
\]

The exact imaginary-axis modular equation and (1) imply, whenever \(r_a(s)<1\),

\[
\boxed{
M_a(s)\le
\frac{2\pi/s}{1-r_a(s)}
\exp\left(\frac{4\pi^2a}{s}\right).
}
\tag{9}
\]

For completeness, write \(F(iy)=V(y)+H(y)\), where

\[
V(y)=\sqrt y\,e^{2\pi ay}(1-e^{-2\pi y})^2,
\qquad H(y)=\sqrt y\,M_a(2\pi y).
\]

For \(y<1\), positivity and the gap give \(H(1/y)\le r_a(s)H(y)\). Crossing gives

\[
H(y)=V(1/y)-V(y)+H(1/y).
\]

Move the last term to the left, discard the negative term \(-V(y)\), divide by \(\sqrt y\), and use \((1-e^{-2\pi/y})^2\le1\). This proves (9), uniformly over every spectrum in the specified class.

## Absolute tail bound

Fix \(0<r<1\) and define

\[
C(r)=\frac{\sqrt{1+r^2}}{1-r},\qquad
\beta_r=b_*\frac{1-r}{1+r}.
\]

On \(|w|=|z|=r\),

\[
\operatorname{Re}\frac{w}{1-w}\ge-\frac{r}{1+r}.
\]

Because \(E\pm J\ge0\), equation (2) and Cauchy's coefficient bound yield

\[
\boxed{
|P_{mn}(E,J)|\le
C(r)\,r^{-(m+n)}
\exp\left(\frac{2b_*r}{1+r}E\right).
}
\tag{10}
\]

This estimate is uniform in every allowed spin, including the light-cone edge. In particular,

\[
e^{-b_*E}|P_{mn}(E,J)|
\le C(r)r^{-(m+n)}e^{-\beta_rE}.
\]

Let the **raw** primary coefficient tail, with only the common factor \(\sqrt{y_*}\) omitted, be

\[
\mathcal T_{mn}(R)=
\sum_{E_\alpha>R}(-1)^{J_\alpha}d_\alpha
e^{-b_*E_\alpha}P_{mn}(E_\alpha,J_\alpha).
\]

For \(m+n\le N\), \(0<s<\beta_r\), and \(r_a(s)<1\), equations (9)–(10) give the finite-\(a\) estimate

\[
\boxed{
|\mathcal T_{mn}(R)|\le
\frac{C(r)(2\pi/s)}{1-r_a(s)}
r^{-N}\exp\left[
\frac{4\pi^2a}{s}-(\beta_r-s)R
\right].
}
\tag{11}
\]

The actual coefficient of \(F\) has the additional fixed factor \(\sqrt{y_*}\). The tail in the normalized equation (5) is \(e^{-b_*a}\mathcal T_{mn}(R)\). These are different absolute-error conventions; the stronger raw bound (11) is the one used below.

For \(N\le\alpha a\) and \(R=\lambda a\), choose

\[
s=\frac{2\pi}{\sqrt\lambda}<\beta_r.
\tag{12}
\]

Then the raw exponential rate is

\[
\boxed{
\limsup_{a\to\infty}\frac1a
\log\max_{m+n\le\alpha a}|\mathcal T_{mn}(\lambda a)|
\le
\Phi(\alpha,\lambda;r)
:=4\pi\sqrt\lambda-\beta_r\lambda-\alpha\log r.
}
\tag{13}
\]

Thus \(\Phi<0\) gives a genuinely exponentially small absolute tail for every retained raw elliptic coefficient, including degrees proportional to \(a\). It is stronger than a relative error divided by the exponentially large vacuum.

A clean explicit choice is

\[
\alpha=1,\qquad\lambda=16,\qquad r=\frac15,
\qquad s=\frac\pi2,\qquad\beta_r=\frac{2\pi}{\sqrt3}.
\]

For all \(m+n\le\lfloor a\rfloor\),

\[
\boxed{
|\mathcal T_{mn}(16a)|\le
\frac{\sqrt{26}}{1-4e^{-15\pi\kappa a/2}}
\exp\left[-a\left(
\frac{32\pi}{\sqrt3}-16\pi-\log5
\right)\right],
}
\tag{14}
\]

once the denominator is positive. The positive exponent constant exceeds \(6.16\). This example is an explicit admissible truncation, not a claim of optimal cutoff.

For a more efficient parameter search, write \(r=(b_*-\beta)/(b_*+\beta)\). When \(\alpha>0\) and

\[
\lambda>\frac43+\frac{2\alpha}{b_*},
\tag{15}
\]

the minimizing value of \(\beta\) in (13) is

\[
\beta_{\mathrm{opt}}=
\sqrt{b_*^2-\frac{2b_*\alpha}{\lambda}},
\]

which satisfies (12). The optimized raw rate is

\[
4\pi\sqrt\lambda
-\lambda\sqrt{b_*^2-\frac{2b_*\alpha}{\lambda}}
+\alpha\log
\frac{b_*+\sqrt{b_*^2-2b_*\alpha/\lambda}}
{b_*-\sqrt{b_*^2-2b_*\alpha/\lambda}}.
\tag{16}
\]

The condition (15) ensures that the displayed stationary point is admissible; negativity of (16) is the separate condition needed for an exponentially small raw error.

## Finite-band positivity problem

Choose a proposed shifted gap \(B>0\), a cutoff \(R>B\), and a degree \(N\). In spin row \(J\), put

\[
L_J=\max(B,|J|),\qquad
u_{J,k}=\sum_{L_J\le E_\alpha\le R\atop J_\alpha=J}
d_\alpha e^{-b_*\Delta_\alpha}E_\alpha^k,
\qquad 0\le k\le N.
\tag{17}
\]

Only the finitely many rows \(|J|\le R\) occur. Expand \(P_{mn}(E,J)=\sum_{k=0}^{m+n}p_{mn,k}(J)E^k\). For every forbidden jet with \(m+n\le N\), the exact spectrum gives the finite-band linear constraint

\[
\left|
\sum_{|J|\le R}(-1)^J
\sum_{k=0}^{m+n}p_{mn,k}(J)u_{J,k}
+\mathcal V_{mn}(a)
\right|
\le e^{-b_*a}\varepsilon_{a,N,R},
\tag{18}
\]

where \(\varepsilon_{a,N,R}\) is the explicit raw tail bound in (11). The equations may equivalently be multiplied by \(e^{b_*a}\), in which case their error is \(\varepsilon_{a,N,R}\) without normalization.

Positivity on \([L_J,R]\) gives the usual Hausdorff moment-matrix constraints. For example, when \(N=2d\), necessary constraints are

\[
(u_{J,p+q})_{p,q=0}^{d}\succeq0,
\tag{19}
\]

\[
\bigl[-u_{J,p+q+2}+(L_J+R)u_{J,p+q+1}
-L_JR\,u_{J,p+q}\bigr]_{p,q=0}^{d-1}\succeq0.
\tag{20}
\]

For \(N=2d+1\), use

\[
(u_{J,p+q+1}-L_Ju_{J,p+q})_{p,q=0}^{d}\succeq0,
\qquad
(Ru_{J,p+q}-u_{J,p+q+1})_{p,q=0}^{d}\succeq0.
\tag{21}
\]

These follow directly by integrating respectively \(p(E)^2\), \((E-L_J)(R-E)p(E)^2\), \((E-L_J)p(E)^2\), and \((R-E)p(E)^2\). They therefore give a concrete finite semidefinite relaxation: row positivity and support are combined with the signed Laguerre source equations and a proved absolute error budget.

For \(B=\kappa a\), \(N\) proportional to \(a\), and \(R=\lambda a\), this is an explicit asymptotic matrix feasibility problem. It retains a prospective sub-self-dual gap \(\kappa<1\), even though the controlled cutoff is larger than \(a\). Infeasibility for a specified parameter choice would exclude every actual spectrum with that gap. Feasibility alone does not produce an admissible spectrum.

The actual integral-node condition is stronger than (19)–(21): each row must admit a representation

\[
u_{J,k}=\sum_{\ell=1}^{M_J}
n_{J,\ell}e^{-b_*(a+E_{J,\ell})}E_{J,\ell}^k,
\qquad
n_{J,\ell}\in\mathbb Z_{>0},\quad
E_{J,\ell}\in[L_J,R].
\tag{22}
\]

Positive moment matrices do not impose the exponential relation between a node and its allowed integer weight in (22). Nor do they prevent a continuous limit. Passing from finite integral-node feasibility to an exact spectrum requires the compactness and thermal hypotheses of the existing [integrality transfer criterion](integrality-transfer.md).

## Scope

The exact source system (5) is a full modular formulation when all degrees are retained. The finite-band system (18)–(22), with (11) or (14), supplies a concrete way to retain high-order Fourier information with an absolute error guarantee. The proved result does not decide whether this system is feasible at any new proposed gap slope, does not establish asymptotic integrality equivalence, and does not close the current upper/lower bracket.

The next mathematical question is specific: determine whether the parity-signed Laguerre source can be realized by the positive row moment matrices with a gap \(B=\kappa a\) when the degree is proportional to \(a\), and then determine the additional cost of the integral-node representation (22). A successful exclusion requires an actual separating matrix or polynomial certificate; a successful existence argument requires actual integral nodes and the limiting criterion. Leading pressure or Gaussian agreement does not settle either requirement.
