# A nonlocal parity functional and its exponential balance

Date: 2026-10-20. Status: an exact two-sector functional architecture and its complete vacuum identity are proved below. It uses the integer-spin parity at the cusp \(1/2\), rather than a finite Laplacian lift of a thermal response. It supplies an exact scalar envelope criterion for an exponentially balanced construction. No new spectral exclusion is established.

For families retaining their largest constituent vacuum exponential rate, the complete vacuum weight gives a reflected-rate obstruction analogous to, but distinct from, [spin-functional.md](spin-functional.md). An exponentially accurate positive remainder is left open. The final envelope criterion specifies exactly what would have to be proved to use that opening; a comparison of leading exponential rates does not decide it.

The [entry](../ENTRY.md) was read in full. No previous certificate, numerical scan, or scalar optimization was run.

## Two modular crossing equations

Put
\[
a=\frac{c-1}{12},\qquad
E=h+\bar h-a,\qquad J=h-\bar h.
\]
The allowed primary cone is \(E\ge|J|\), \(J\in\mathbb Z\). The reduced partition function
\[
\mathcal Z(\tau)=\sqrt{\operatorname{Im}\tau}\,
|\eta(\tau)|^2 Z(\tau,\bar\tau)
\]
is modular invariant. Each primary contributes
\[
\sqrt y\,e^{-2\pi yE}e^{2\pi ixJ},
\qquad \tau=x+iy.
\]
The square root and eta factors cancel the absolute modular weight exactly.

At \(x=0\), \(S\)-crossing gives the thermal kernel
\[
B_y(E)=\sqrt y\,e^{-2\pi yE}
-\frac1{\sqrt y}e^{-2\pi E/y}.
\tag{1}
\]
There is an independent exact crossing equation on \(x=1/2\). The matrix
\[
M=\begin{pmatrix}1&-1\\2&-1\end{pmatrix}
\]
maps
\[
\frac12+iy\longmapsto\frac12+\frac{i}{4y}.
\]
Since every spin is integral, the corresponding kernel is
\[
(-1)^J C_y(E),\qquad
C_y(E)=\sqrt y\,e^{-2\pi yE}
-\frac1{2\sqrt y}e^{-2\pi E/(4y)}.
\tag{2}
\]
No parity symmetry of the spectrum is assumed: \((-1)^J\) is already real on each individual integer-spin primary.

The change of variable \(u=2y\) gives
\[
C_y(E)=\frac1{\sqrt2}B_u(E/2).
\tag{3}
\]
Thus an arbitrary real thermal crossing response \(F\), combined with an independent rescaled thermal response \(G(E)=g(E/2)\), defines the exact functional
\[
\boxed{K(E,J)=F(E)+(-1)^J G(E).}
\tag{4}
\]
An overall constant from (3) is absorbed into \(G\). Finite Gaussian evaluations and derivatives make all swapping automatic. More general contour responses require the usual fixed-charge weighted interchange bounds; radial rescaling preserves their form.

For \(E\ge1\), both an even and an odd integer spin are allowed. Consequently the complete primary sign test is exactly
\[
\boxed{
K(E,J)\ge0\quad(J\in\mathbb Z,\ |J|\le E)
\quad\Longleftrightarrow\quad
F(E)\ge|G(E)|.
}
\tag{5}
\]
This is a nonlocal dependence on spin, and it does not strengthen the condition to positivity for all real \(J\). At \(0\le E<1\), the condition is only \(F(E)+G(E)\ge0\). A gap \(g=\kappa a\), with fixed \(\kappa>0\), lies in the range (5) for all sufficiently large \(a\).

## Complete vacuum action

The vacuum and its null descendants give
\[
\begin{aligned}
\mathcal V_a[K]
={}&F(-a)-2F(1-a)+F(2-a)\\
&+G(-a)+2G(1-a)+G(2-a).
\end{aligned}
\tag{6}
\]
The plus signs in the second line are essential. The level-one nulls have odd spin, so their vacuum subtraction reverses the parity character. Replacing this line by the ordinary thermal vacuum difference would discard the new sector.

Use momentum coordinates
\[
E=\frac{x_1^2+x_2^2}{2},\qquad
J=\frac{x_1^2-x_2^2}{2},
\]
and the Fourier convention
\[
\widehat f(\xi)=\int_{\mathbb R^2}
f(x)e^{-2\pi i x\cdot\xi}\,dx.
\]
Write \(\mathscr F(x)=F(|x|^2/2)\) and
\(\mathscr G(x)=G(|x|^2/2)\). Thermal crossing gives
\[
\widehat{\mathscr F}=-\mathscr F.
\]
Since \(G(E)=g(E/2)\), scaling the Fourier-odd radial function associated with \(g\) gives
\[
\widehat{\mathscr G}(x)=-2\mathscr G(2x),
\qquad
\mathscr G(x)=-\frac12\widehat{\mathscr G}(x/2).
\tag{7}
\]
These identities hold at the required imaginary vacuum points under weighted interchange.

For \(a>2\), define
\[
D_a(u)=\cosh(2\pi\sqrt{au})
-\cosh(2\pi\sqrt{(a-2)u}),
\]
\[
P_a(u)=\cosh(\pi\sqrt{au})
+\cosh(\pi\sqrt{(a-2)u}),
\qquad u\ge0.
\tag{8}
\]
Evaluating (7) at the four imaginary points associated with the vacuum and its nulls gives the exact identity
\[
\boxed{
\mathcal V_a[K]
=-\int_{\mathbb R^2}\left[
\mathscr F(x)D_a(x_1^2)D_a(x_2^2)
+\frac12\mathscr G(x)P_a(x_1^2)P_a(x_2^2)
\right]dx.
}
\tag{9}
\]
The thermal weight is the complete difference weight from the earlier Fourier identity. The parity weight is a positive sum weight with half the exponential argument. Both signs and the factor \(1/2\) follow from the exact modular rescaling, not from a saddle approximation.

Let
\[
w_{\rm th}(E)=\frac1{2\pi}\int_0^{2\pi}
D_a(2E\cos^2\theta)D_a(2E\sin^2\theta)\,d\theta,
\]
\[
w_{\rm par}(E)=\frac1{4\pi}\int_0^{2\pi}
P_a(2E\cos^2\theta)P_a(2E\sin^2\theta)\,d\theta.
\tag{10}
\]
Then
\[
\mathcal V_a[K]
=-2\pi\int_0^\infty
\bigl[F(E)w_{\rm th}(E)+G(E)w_{\rm par}(E)\bigr]\,dE.
\tag{11}
\]
For reference, the exact radial weights are
\[
\begin{aligned}
w_{\rm th}(E)
={}&I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})
+I_0(4\pi\sqrt{(a-2)E}),\\
w_{\rm par}(E)
={}&\frac12\bigl[
I_0(2\pi\sqrt{aE})
+2I_0(2\pi\sqrt{(a-1)E})
+I_0(2\pi\sqrt{(a-2)E})\bigr].
\end{aligned}
\tag{12}
\]
Equation (9), rather than the Bessel representation, will provide the uniform comparison.

## Uniform exterior dominance

**Lemma.** For every \(\kappa>0\), there is \(a_0(\kappa)\) such that
\[
w_{\rm th}(E)\ge w_{\rm par}(E)>0
\qquad(a\ge a_0(\kappa),\ E\ge\kappa a).
\tag{13}
\]

The parity upper bound is immediate:
\[
w_{\rm par}(E)\le2e^{2\pi\sqrt{aE}}.
\tag{14}
\]
For the thermal lower bound, factor
\[
D_a(u)=2\sinh(A\sqrt u)\sinh(B\sqrt u),
\]
\[
A=\pi(\sqrt a+\sqrt{a-2}),\qquad
B=\pi(\sqrt a-\sqrt{a-2}).
\]
On \(\pi/6\le\theta\le\pi/3\), both \(x_i^2\ge E/2\). For \(a\ge4\),
\[
A\ge\pi(1+1/\sqrt2)\sqrt a,\qquad
B\ge\frac\pi{\sqrt a}.
\]
For all sufficiently large \(a\), uniformly over \(E\ge\kappa a\), one has \(A\sqrt{x_i^2}\ge1\). Hence
\[
D_a(x_i^2)\ge c_\kappa e^{A|x_i|},
\qquad
c_\kappa=(1-e^{-2})\sinh(\pi\sqrt{\kappa/2})>0.
\]
The chosen angular interval has normalized measure \(1/12\), and
\(|x_1|+|x_2|\ge\sqrt{2E}\) on it. Therefore
\[
w_{\rm th}(E)\ge
\frac{c_\kappa^2}{12}
\exp\!\left[\pi(1+\sqrt2)\sqrt{aE}\right].
\tag{15}
\]
The exponent in (15) is strictly larger than that in (14), uniformly for \(E\ge\kappa a\). This proves (13), including the unbounded energy tail.

Combining (5) and (13),
\[
F(E)w_{\rm th}(E)+G(E)w_{\rm par}(E)
\ge F(E)[w_{\rm th}(E)-w_{\rm par}(E)]\ge0
\tag{16}
\]
for every energy above the proposed gap. Thus the complete exterior part of (11) has the sign needed for a reflected-rate obstruction. The argument does not use interpolation between integer spins.

## Rate restriction for a regular finite family

Here is the precise asymptotic scope. Suppose \(F_a\) and \(G_a\) are finite sums of fixed contour shapes, with subexponential coefficients and polynomial prefactors. For each thermal constituent assume a symmetric phase \(U_i(t)=U_i(1/t)\), a vacuum height \(t_i\), and the fixed reflected-contour bound
\[
|F_{i,a}(ae)|
\le a^{C_i}\exp\{a[U_i(t_i)-2\pi e/t_i]+o(a)\},
\qquad 0\le e\le\kappa.
\tag{17}
\]
Its constituent vacuum level is
\[
V_i^{\rm th}=U_i(t_i)+2\pi t_i.
\]
For each parity constituent, the corresponding rescaled bound is
\[
|G_{j,a}(ae)|
\le a^{C_j}\exp\{a[U_j(t_j)-\pi e/t_j]+o(a)\},
\tag{18}
\]
with vacuum level
\[
V_j^{\rm par}=U_j(t_j)+\pi t_j.
\]
The \(o(a)\) terms are uniform on the stated interval. The functions need not share a shape, coefficient, mixing parameter, or saddle.

Let \(V\) be the largest of these constituent levels and define
\[
\begin{aligned}
\delta=V-\max\Bigg\{&
V_i^{\rm th}-\frac{2\pi}{t_i}
\bigl(\max(t_i-\sqrt\kappa,0)\bigr)^2,\\
&V_j^{\rm par}-\frac{\pi}{t_j}
\bigl(\max(t_j-\sqrt\kappa,0)\bigr)^2
\Bigg\}.
\end{aligned}
\tag{19}
\]
If every constituent with level \(V\) has \(t_i^2>\kappa\), then \(\delta>0\).

If the complete integer-spin primary condition holds above \(g=\kappa a\), equations (11) and (16) allow the exterior integral to be discarded. The elementary upper weights
\[
w_{\rm th}(ae)\le e^{4\pi a\sqrt e},
\qquad
w_{\rm par}(ae)\le2e^{2\pi a\sqrt e}
\]
bound the remaining interior integrals. Their exponents complete the square:
\[
U_i(t_i)-\frac{2\pi e}{t_i}+4\pi\sqrt e
=V_i^{\rm th}-\frac{2\pi}{t_i}(\sqrt e-t_i)^2,
\]
\[
U_j(t_j)-\frac{\pi e}{t_j}+2\pi\sqrt e
=V_j^{\rm par}-\frac{\pi}{t_j}(\sqrt e-t_j)^2.
\tag{20}
\]
Consequently
\[
\boxed{
\mathcal V_a[K_a]\le
\exp\{a(V-\delta)+o(a)\}.
}
\tag{21}
\]
In particular, the signs are incompatible with a positive vacuum action retaining logarithmic rate \(V\) when \(\delta>0\). Cancellation of finitely many inverse-charge saddle coefficients still retains that rate and is covered.

Equation (21) is a theorem about the stated regular finite family and its retained constituent rate. It is not a universal obstruction to parity functionals, charge-dependent exponential amplitudes, exponentially precise cancellation, or growing angular families. The exact cone condition (5) remains available in those settings, but the conclusion must then be reconsidered at the actual surviving vacuum scale.

## Exact exponential-balance criterion

The new sector supplies a concrete formulation of the remaining possibility. Fix \(a\), a proposed gap \(g\ge1\), and two responses with
\[
F(E)\ge0\quad(E\ge g),\qquad
V_F:=F(-a)-2F(1-a)+F(2-a)<0,
\]
\[
V_G:=G(-a)+2G(1-a)+G(2-a)>0.
\]
Define
\[
q_a(g)=\inf_{\substack{E\ge g\\G(E)\ne0}}
\frac{F(E)}{|G(E)|},
\qquad
R_a=-\frac{V_F}{V_G}>0.
\tag{22}
\]
For
\[
K_r(E,J)=F(E)+r(-1)^J G(E),\qquad r\ge0,
\]
the primary cone and the vacuum sign are exactly
\[
r\le q_a(g),\qquad r>R_a.
\]
Thus
\[
\boxed{
\text{A positive-vacuum parity coupling exists}
\quad\Longleftrightarrow\quad q_a(g)>R_a.
}
\tag{23}
\]
This criterion permits \(R_a\) and the selected relative amplitude to be exponential in \(a\). It retains all real energies in the envelope infimum.

Writing \(r=R_a(1+\epsilon_a)\), the residual vacuum is exactly
\[
\mathcal V_a[K_r]=|V_F|\,\epsilon_a.
\tag{24}
\]
For a pair of regular single-saddle responses satisfying (17)–(18), normalize \(rG\) so that its constituent vacuum level equals that of \(F\). Repeating the interior bound at this balanced level gives the necessary restriction
\[
0<\epsilon_a
\le\exp\{-a\delta_{\rm bal}+o(a)\},
\]
\[
\delta_{\rm bal}
=\min\left\{
\frac{2\pi}{t_F}(\max(t_F-\sqrt\kappa,0))^2,
\frac{\pi}{t_G}(\max(t_G-\sqrt\kappa,0))^2
\right\},
\tag{25}
\]
when \(\log|V_F|\) and \(\log V_G\) retain their respective constituent levels. The normalization can itself be exponential; the estimate concerns the surviving relative remainder, not a ban on that normalization.

In particular, if \(\kappa<\min(t_F^2,t_G^2)\) and the window in (23) is positive, its relative width can be at most exponentially small under these envelope hypotheses. A leading-rate comparison only gives the scale of the required cancellation. It does not decide whether
\[
\frac{q_a(g)}{R_a}-1
\]
is positive or negative at that scale. Determining this signed envelope excess is an actionable analytic target for a genuinely different exclusion. No pair with a proven positive excess is constructed here.

## Finding

The cusp-\(1/2\) equation gives a valid nonlocal integer-spin architecture with an exact and simple sign cone. Its full vacuum null contribution is favorable in sign but has a smaller Fourier exponential scale. The regular retained-rate version therefore encounters a precise obstruction rather than producing a major new upper bound.

The remaining opening is explicit: establish the strictly positive envelope excess in (23), with the required exponential accuracy, or use a family outside the finite reflected-contour class. The accompanying [integer-spin obstruction note](spin-integer-obstruction.md) treats fixed polynomial angular degrees, growing-degree interpolation, and the limits of simultaneous global \(T\)-invariance and \(S\)-oddness. Its projection statements do not invalidate working in the physical \(T\)-invariant quotient or in coupled modular sectors such as (4).

This batch supplies no replacement for the current full modular bound \(0.11631756\), and it makes no determination of the sharp constant.
