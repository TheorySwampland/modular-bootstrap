# Primary caustic of the smooth scalar-null family

Date: 2026-10-21. Status: an analytic obstruction to the actual primary sign of the large-fixed-\(s\) family in [smooth-null-root-family.md](smooth-null-root-family.md). Both exact complete-vacuum null branches fail. The proof controls the full integration contour, the nonzero coefficient of an Airy negative lobe, and the compensating direct term.

The [entry](../ENTRY.md) was reread in full. This note uses no numerical parameter scan, sampled sign test, previous check replay, or independent review. The earlier construction and its positive complete-vacuum pairing remain valid. No obstruction to the entire scalar-null positive semidefinite cone is claimed.

## Family and conclusion

Retain the notation and parameter choice of the preceding note:

\[
\beta=\frac13,\qquad d_0=\frac{11}{10},\qquad
\mathsf b_s=\frac{s+1}{(s+1)^2+1},\qquad
\mathsf e_s=\frac{s-\frac14}{(s-\frac14)^2+1},
\]

\[
\nu_s=\frac{29}{54\mathsf e_s-4\mathsf b_s},
\qquad
\mu_s=\frac{1+2\mathsf b_s\nu_s}{20}.
\tag{1}
\]

Fix a sufficiently large \(s\), independently of \(A\). Set
\(M=\lfloor\mu_sA\rfloor\), \(N=\lfloor\nu_sA\rfloor\), and choose either exact root \(d_A=d_A^\pm\) of

\[
e^A\bigl[Q_A(-A)-2e^{-\delta}Q_A(\delta-A)
+e^{-2\delta}Q_A(2\delta-A)\bigr]=0,
\qquad \delta=2\pi,
\tag{2}
\]

where

\[
Q_A(u)=(\beta A-u)(u+d_AA)^{2M}
\bigl[(sA-u)^2+A^2\bigr]^N,
\qquad
P_A=TQ_A-Q_A.
\tag{3}
\]

The two branches satisfy \(d_A=d_0+O(A^{-1/2})\). Their complete projected vacuum is strictly positive for large \(A\), as proved in the preceding note.

Nevertheless, there are constants \(s_0,A_0(s)\) such that, for every fixed \(s\ge s_0\), both branches have

\[
\boxed{\quad P_A(v)<0
\quad\hbox{on an interval of length comparable to }A^{1/3},
\qquad A\ge A_0(s).\quad}
\tag{4}
\]

This interval lies at

\[
v=Ay_A+O(A^{1/3}),\qquad
y_A=y_s+O(A^{-1/2}),\qquad \frac32<y_s<2.
\tag{5}
\]

In particular, it is strictly above the proposed threshold \(b=A/3\). The center \(y_A\) is defined from the actual finite-\(A\) coefficients below. The \(O(A^{1/2})\) drift of \(Ay_A\) is larger than the Airy width, so replacing it by the fixed center \(Ay_s\) would not justify (4).

## Exact Cartesian contour

Write

\[
\alpha_A=\frac{2M}{A},\qquad \nu_A=\frac NA,\qquad
R_A(z)=\alpha_A\log(z+d_A)
+\nu_A\log\bigl[(s-z)^2+1\bigr],
\qquad
\phi_A(z)=-z+R_A(z).
\tag{6}
\]

The logarithms initially denote the real branches near the negative argument used below. The original integrand is entire because its powers \(2M,N\) are integers.

For
\(\mathcal Hf(v)=\int_0^\infty J_0(2\sqrt{uv})f(u)\,du\),
angular integration gives the exact identity

\[
\mathcal H[e^{-u}Q_A](Ay)
=\frac{A\mathcal N_A}{\pi}
\int_{\mathbb R^2}
(\beta-Z)\exp\{A\Psi_A(X,Y;y)\}\,dX\,dY,
\qquad
\mathcal N_A=A^{2M+2N+1},
\tag{7}
\]

after shifting the first Cartesian coordinate by \(i\sqrt t\), where

\[
Z=(X+i\sqrt t)^2+Y^2,\qquad
h=\sqrt t-\sqrt y,
\qquad
\Psi_A=-y-(X+ih)^2-Y^2+R_A(Z).
\tag{8}
\]

For each finite \(A\), the contour shift is justified by Gaussian decay times a polynomial. It requires no asymptotic approximation. At the origin,

\[
\Psi_{0,A}(y):=\Psi_A(0,0;y)
=\phi_A(-t)-2\sqrt{ty}.
\tag{9}
\]

The real part of \(\Psi_A-\Psi_{0,A}\) is independent of \(y\). Changing the output \(y\) only changes its imaginary linear term in \(X\).

## Drifting caustic

Define

\[
k_A(t)=-\phi_A'(-t),\qquad
\mathcal C_A(t)=k_A(t)+2t\phi_A''(-t).
\tag{10}
\]

The required caustic is the root \(t_A\) of \(\mathcal C_A(t_A)=0\) near the explicit limit described below. Put

\[
k_A=k_A(t_A)>0,\qquad y_A=t_Ak_A^2,
\]

\[
c_A=-\frac23\sqrt{t_A}
\left[3\phi_A''(-t_A)-2t_A\phi_A'''(-t_A)\right]>0.
\tag{11}
\]

At \(y=y_A\), the \(X\)-linear and \(X\)-quadratic terms vanish exactly, the \(Y\)-quadratic term is \(-k_AY^2\), and the \(X\)-cubic term is \(-ic_AX^3\).

To prove existence and nondegeneracy, first take \(A\to\infty\) and then \(s\to\infty\). Up to the irrelevant additive constant \(2\nu_s\log s\), the phase converges locally with all derivatives to

\[
\phi_\infty(z)=-Kz+\alpha\log(z+d),
\qquad
K=\frac{54}{25},\quad
\alpha=\frac{27}{125},\quad d=\frac{11}{10}.
\tag{12}
\]

The caustic equation becomes

\[
K-\frac{\alpha}{d-t}
-\frac{2\alpha t}{(d-t)^2}=0.
\]

Its relevant root is

\[
z_*=d-t_*=\frac{\sqrt{89}-1}{20},\qquad
t_*=\frac{23-\sqrt{89}}{20},\qquad
k_*=K-\frac{\alpha}{z_*},\qquad
y_*=t_*k_*^2.
\tag{13}
\]

The inequalities \(9<\sqrt{89}<19/2\) give

\[
\frac{27}{40}<t_*<\frac7{10},\qquad
\frac25<z_*<\frac{17}{40},\qquad
\frac32<y_*<2.
\tag{14}
\]

Moreover,

\[
\mathcal C_\infty'(t_*)
=3\phi_\infty''(-t_*)-2t_*\phi_\infty'''(-t_*)
=-\frac{3\alpha}{z_*^2}-\frac{4\alpha t_*}{z_*^3}<0.
\tag{15}
\]

The implicit function theorem first gives \(t_s,y_s\) for every sufficiently large fixed \(s\), with \(t_s\to t_*\), \(y_s\to y_*\). Applying it to the actual \(\alpha_A,\nu_A,d_A\) then gives
\(t_A=t_s+O(A^{-1/2})\), \(y_A=y_s+O(A^{-1/2})\), together with (11). This applies separately to either exact-null branch, including a sequence that alternates between them.

## Global modulus control

This step excludes a larger saddle or remote portion of the contour from invalidating the local Airy sign.

Temporarily suppress the subscript \(A\), put \(t=t_A\), \(z=d_A-t>0\), and let \(w=X^2+Y^2\). Since

\[
|Z+d_A|^2=(w+z)^2+4tX^2
\le(w+z)^2+4tw
\]

and

\[
|(s-Z)^2+1|
\le |s-Z|^2+1
\le(s+t-w)^2+4tw+1,
\]

the exact modulus excess obeys

\[
\operatorname{Re}(\Psi_A-\Psi_{0,A})
\le B_A(w),
\tag{16}
\]

\[
B_A(w)=
-w+\frac{\alpha_A}{2}
\log\frac{(w+z)^2+4tw}{z^2}
+\nu_A\log
\frac{(s+t-w)^2+4tw+1}{(s+t)^2+1}.
\tag{17}
\]

Only this global upper bound uses the triangle inequality. The local Taylor expansion below uses the exact phase.

On every bounded \(w\)-interval, as \(A\to\infty\) and then \(s\to\infty\),

\[
B_A(w)\longrightarrow
G_\infty(w)
=-Kw+\frac\alpha2
\log\frac{w^2+2(d+t_*)w+z_*^2}{z_*^2}.
\tag{18}
\]

Let \(a_*=d+t_*\). The caustic equation gives \(Kz_*^2=\alpha a_*\). Hence \(G_\infty'(0)=0\), while

\[
\frac{d}{dw}
\frac{w+a_*}{w^2+2a_*w+z_*^2}
=\frac{z_*^2-2a_*^2-2a_*w-w^2}
{(w^2+2a_*w+z_*^2)^2}<0
\quad(w\ge0).
\tag{19}
\]

Thus \(G_\infty(w)<0\) for every \(w>0\).

There are two additional points needed to turn this compact limiting statement into a global finite-\(s\) estimate.

First, near the origin the exact phase has no real \(X^2\) term. Its \(Y^2\) coefficient is \(-k_A<0\). The limiting \(X^4\) coefficient is

\[
\frac{\alpha(z_*^2-2a_*^2)}{2z_*^4}<0.
\tag{20}
\]

The real part is even separately in \(X,Y\). Continuity of its derivatives therefore gives a fixed small neighborhood and \(c>0\), for every sufficiently large fixed \(s\) and then large \(A\), on which

\[
\operatorname{Re}(\Psi_A-\Psi_{0,A})
\le-c(X^4+Y^2).
\tag{21}
\]

Mixed \(X^2Y^2\) and higher terms are absorbed by decreasing the neighborhood. In particular, any small positive error introduced by the global triangle bound (17) near \(w=0\) is irrelevant.

Second, no positive maximum escapes to large \(w\). The parameters can be confined to
\(0<t<1\), \(z\) in a fixed compact subset of \((0,\infty)\), bounded positive \(\alpha_A\), and

\[
\frac{11}{20}\le\frac{\nu_A}{s}\le\frac{13}{20}.
\tag{22}
\]

For \(w\le s/2\),

\[
\log\frac{(s+t-w)^2+4tw+1}{(s+t)^2+1}
\le-\frac{2w}{s+t}+\frac{16w+4}{s^2}.
\tag{23}
\]

For sufficiently large \(s\), multiplication by \(\nu_A\) bounds this by
\(-w/2+O(s^{-1})\). Consequently

\[
B_A(w)\le-\frac32w+C\log(1+w)+C
\qquad(w\le s/2),
\tag{24}
\]

with constants independent of sufficiently large \(s,A\). This handles \(R\le w\le s/2\) once \(R\) is chosen large.

For \(w=sc\), \(c\ge1/2\), the ratio in (17) is at most

\[
(1-c)^2+\frac{4(1+c)}s.
\tag{25}
\]

Put \(v=\nu_A/s\) and
\(\widetilde g_s(c)=-c+v\log[(1-c)^2+4(1+c)/s]\).
For \(1/2\le c\le3/2\) and \(s\ge40\), the logarithm's argument is at most \(1/2\), so \(\widetilde g_s(c)\le-1/2\).
For \(c\ge3/2\), put \(r=c-1\ge1/2\). The same argument is at most \(2r^2\), giving

\[
\widetilde g_s(c)
\le-1-r+2v\log r+v\log2
\le-1-2v+2v\log(2v)+v\log2<-1.
\tag{26}
\]

The last strict inequality holds throughout (22); for example,
\(\log(13/10)<3/10\) and \(\log2<7/10\) bound its right side by \(-251/200\).
For sufficiently large \(c\), uniformly in (22), the stronger bound
\(\widetilde g_s(c)\le-c/2\) holds.
The remaining term in (17) is only \(O(\log(1+sc))\), so these estimates control the entire region \(w\ge s/2\).

Combining (18)–(26) shows that the origin is the unique global maximum of the exact contour modulus. Outside any fixed neighborhood it has a strict negative gap, and at large radius it has a negative linear bound in \(w\). These estimates persist under the \(O(A^{-1/2})\) changes of \(d_A\) on both exact-null branches. They hold uniformly for every output \(y\), because the modulus excess does not depend on \(y\).

## Airy term with positive coefficient

Now use \(t=t_A\) in the contour and set

\[
y=y_A+\zeta A^{-2/3}
\tag{27}
\]

with bounded real \(\zeta\). The exact phase has the local expansion

\[
\Psi_A-\Psi_{0,A}(y)
=i\frac{\zeta}{\sqrt{y_A}}A^{-2/3}X
-ic_AX^3-k_AY^2
+O\!\left(
X^4+|X|Y^2+Y^4+A^{-4/3}|X|
\right).
\tag{28}
\]

The coefficients and the error bound are uniform on the parameter neighborhoods already used. Scale \(X=A^{-1/3}\xi\), \(Y=A^{-1/2}\eta\). The transverse Gaussian integral contributes \(\sqrt{\pi/k_A}\); the remaining oscillatory integral is

\[
\int_{\mathbb R}
\exp\!\left[
i\left(\frac{\zeta}{\sqrt{y_A}}\xi-c_A\xi^3\right)
\right]d\xi
=\frac{2\pi}{(3c_A)^{1/3}}
\operatorname{Ai}(-\gamma_A\zeta),
\qquad
\gamma_A=\frac1{\sqrt{y_A}(3c_A)^{1/3}}.
\tag{29}
\]

This is the real oscillatory [Airy integral](https://dlmf.nist.gov/9.5.E1). The uniform coalescing-saddle reduction is also described in [DLMF §2.4(v)](https://dlmf.nist.gov/2.4#v).

Here the global justification is supplied by the preceding section: outside a fixed small disk the contribution is exponentially suppressed. Inside that disk, the \(Y\) integral is a uniform nondegenerate Gaussian integral. The residual \(X\) phase has nonzero cubic derivative. Outside a bounded scaled \(\xi\)-interval its derivative is bounded below by a constant times \(X^2\), once the interval contains the two local stationary points for bounded \(\zeta\). Integration by parts controls that tail, and then letting the scaled interval increase gives (29). The negative \(X^4\) real part in (21) supplies damping; it does not change the cubic limit.

Substituting the amplitude \(\beta-Z=\beta+t_A+o(1)\) and the Jacobian in (7) gives

\[
\boxed{
\mathcal H[e^{-u}Q_A](Ay)
=\mathcal N_A A^{1/6}
e^{A\Psi_{0,A}(y)}
\left[
C_A\operatorname{Ai}(-\gamma_A\zeta)+o(1)
\right],
}
\tag{30}
\]

\[
C_A=
\frac{2\sqrt\pi\,(\beta+t_A)}
{\sqrt{k_A}(3c_A)^{1/3}}>0.
\tag{31}
\]

The error is uniform for bounded \(\zeta\). The coefficient stays bounded away from zero. In particular, neither the scalar-null equation nor the factor \(\beta A-u\) cancels this Airy term: the latter is evaluated at the negative saddle \(u=-At_A\), where its scaled value is \(\beta+t_A>0\).

The Airy function has open negative intervals on the negative real axis; its zeros and alternating derivative signs are recorded in [DLMF §9.9](https://dlmf.nist.gov/9.9). Choose a compact interval \(I\subset(0,\infty)\) on which \(\operatorname{Ai}(-q)<0\), bounded away from zero. For \(\gamma_A\zeta\in I\), (30) is strictly negative and bounded below in magnitude by its positive displayed exponential and polynomial factors.

## Exponential comparison with the direct term

The actual primary polynomial includes \(-Q_A\), so negativity of its Hankel transform alone would not suffice. At a physical argument,

\[
e^{-Ay}Q_A(Ay)
=\mathcal N_A(\beta-y)e^{A\phi_A(y)}.
\tag{32}
\]

The caustic transform has a strictly larger exponential rate. In the limiting phase (12), its gap at \(y_*\) is

\[
\begin{aligned}
\Delta_\infty
&=\phi_\infty(-t_*)-2\sqrt{t_*y_*}
-\phi_\infty(y_*)\\
&=K(y_*-t_*)
+\alpha\log\frac{z_*}{y_*+d}
+\frac{2\alpha t_*}{z_*}.
\end{aligned}
\tag{33}
\]

The elementary bounds (14) prove a margin without numerical evaluation:
\(K>2\), \(y_*>3/2\), \(t_*<3/4\),
\(z_*>2/5\), \(y_*+d<31/10\), and \(\alpha<1/4\).
Thus the first term exceeds \(3/2\), the logarithmic term exceeds \(-3/4\), and the last term is positive. Therefore

\[
\Delta_\infty>\frac34.
\tag{34}
\]

The additive constant \(2\nu_s\log s\) cancels from this difference. Local convergence of the phases, followed by the finite-\(A\) parameter convergence, gives, for all sufficiently large fixed \(s\), large \(A\), and bounded \(\zeta\) in (27),

\[
\Psi_{0,A}(y)-\phi_A(y)>\frac14.
\tag{35}
\]

On the selected Airy negative interval, equations (30)–(35) yield

\[
\frac{|e^{-Ay}Q_A(Ay)|}
{|\mathcal H[e^{-u}Q_A](Ay)|}
=O\!\left(A^{-1/6}e^{-A/4}\right).
\tag{36}
\]

Since

\[
e^{-Ay}P_A(Ay)
=\mathcal H[e^{-u}Q_A](Ay)-e^{-Ay}Q_A(Ay),
\tag{37}
\]

the positive compensation \(-Q_A(Ay)\) cannot reverse the negative Airy sign. This proves (4), with interval endpoints

\[
v=Ay_A+\frac{q}{\gamma_A}A^{1/3},
\qquad q\in I.
\tag{38}
\]

## Scope

The obstruction applies to the actual charge-dependent polynomial (3), at every sufficiently large charge, for both exact complete-vacuum null branches and all sufficiently large fixed \(s\). It preserves all three vacuum terms in (2). The positive complete-vacuum pairing proved for this family therefore does not produce an upper-gap functional.

The argument does not exclude arbitrary positive semidefinite mixtures, other root distributions, or joint limits in which \(s\) varies with \(A\). Different summands can have different caustic centers and exponential weights; no assertion about their combined sign follows from the single-family Airy calculation alone.
