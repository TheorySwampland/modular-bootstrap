# A residual obstruction independent of sample geometry

Status: derived and independently reviewed on 2026-09-29. A separate derivation check and the parent analyst's complete proof review passed, including the root construction, mixed-jet annihilation, minimax estimate, and conditional reserve embedding. This generalizes the [thermal observation example](../prefix-extension/schedule.md) to arbitrary locations and finite mixed jets in a fixed patch. It concerns positive real measures and signed corrections; it does not construct integer spectra.

For any finite set of old crossing observations, a finite scalar signed measure can preserve those observations and the thermal cap exactly while leaving a residual of size at least \(e^{-O(m)}\) at some point in one fixed thermal interval. Here \(m\) is the polynomial degree, bounded linearly by the number of ordinary samples and by the sum of the jet orders. Clustering the old samples does not worsen this estimate. A tail beginning at \(H\) then needs thermal variation at least \(e^{cH-O(m)}\) to correct this residual.

The observation where the lower bound holds may depend on the old data. The theorem does not claim one fixed new observation works for every possible sample geometry. A conditional embedding below turns the signed difference into vacuum-feasible positive perturbations when a seed has a quantified scalar reserve.

## Geometry and observation

Fix \(0<s<1\), \(b>0\), and a compact patch \(K\subset\mathbb H\) on which

\[
\min_{z\in K}\min(\operatorname{Im}z,\operatorname{Im}Sz)>s.
\]

Choose a fixed interval

\[
1<T_1<T_2<1/s.
\tag{1}
\]

If the new observation must stay in \(K\), also assume that \(K\) contains \(\{it:T_1\le t\le T_2\}\). Every sufficiently small rectangular neighborhood of \(i\) admits such an interval when \(s<1\). Otherwise the theorem uses the one fixed compact set obtained by adjoining that interval to \(K\).

Let the old points be \(z_j=x_j+iy_j\in K\), with

\[
Sz_j=x'_j+iy'_j,\qquad
y'_j=\frac{y_j}{x_j^2+y_j^2}.
\]

At point \(j\), prescribe every mixed derivative

\[
\partial_x^u\partial_y^v R(z_j),\qquad u+v\le d_j,
\tag{2}
\]

where \(d_j\) is a nonnegative integer. Repeated points and arbitrarily clustered points are permitted.

For scalar primaries the crossing kernel is

\[
k_z(E,0)=\sqrt y\,e^{-2\pi yE}
-\sqrt{y'}\,e^{-2\pi y'E}.
\tag{3}
\]

Thus off-axis point locations enter a scalar perturbation through \(y\) and \(y'\). Differentiating (3) does not remove that dependence; it only differentiates the two scalar compositions.

## Polynomial measure

Set

\[
\begin{aligned}
q_s&=e^{-2\pi s},&
r_j&=e^{-2\pi y_j},&
r'_j&=e^{-2\pi y'_j},\\
P(q)&=(q-q_s)\prod_j
\bigl[(q-r_j)(q-r'_j)\bigr]^{d_j+1},&
m&=1+2\sum_j(d_j+1).
\end{aligned}
\tag{4}
\]

All roots are in \((0,1)\), with multiplicities retained. Write

\[
P(q)=\sum_{\ell=0}^m p_\ell q^\ell,\qquad
N=\sum_{\ell=0}^m|p_\ell|
=\prod_{\rho\text{ a root}}(1+\rho)\le2^m.
\tag{5}
\]

The equality for \(N\) follows because the coefficients of a monic polynomial with positive roots alternate in sign.

The following constants depend on the fixed new-observation interval, not on the old sample locations:

\[
\begin{aligned}
q_-&=e^{-2\pi/T_1},&
q_+&=e^{-2\pi/T_2},&
L&=q_+-q_->0,\\
\theta&=L/4,&
\gamma&=\log(4/L),&
D&=2\pi(T_1-T_1^{-1}),\\
A&=\frac{\gamma+\log T_2}{D},&
E_m&=b+A(m+1).
\end{aligned}
\tag{6}
\]

In particular \(A>0\) and \(0<\theta<1/4\). Define the signed spin-zero measure

\[
\xi_m=N^{-1}\sum_{\ell=0}^m
p_\ell\,\delta_{(E_m+\ell,0)}.
\tag{7}
\]

It has total variation one and support in

\[
[b+A(m+1),\,b+A(m+1)+m]\times\{0\}.
\tag{8}
\]

Its Laplace transform is

\[
F_m(t):=\int e^{-2\pi tE}\,d\xi_m
=N^{-1}e^{-2\pi tE_m}P(e^{-2\pi t}).
\tag{9}
\]

Consequently \(F_m(s)=0\). At \(y_j\) and \(y'_j\), the function \(F_m\) has zeros of order at least \(d_j+1\), since \(t\mapsto e^{-2\pi t}\) has nonzero derivative. Multiplication by \(\sqrt t\) preserves these zero orders. Composing with \(y\) or \(y/(x^2+y^2)\) therefore gives

\[
\partial_x^u\partial_y^v
\int k_z\,d\xi_m\bigg|_{z=z_j}=0
\qquad(u+v\le d_j).
\tag{10}
\]

These are all mixed derivatives of the full complex crossing residual. The scalar perturbation has zero imaginary part on the physical upper half-plane, so no imaginary condition is omitted.

## Uniform new-observation signal

Every monic real polynomial of degree \(m\ge1\) satisfies

\[
\max_{q\in[q_-,q_+]}|P(q)|
\ge 2(L/4)^m=2\theta^m.
\tag{11}
\]

For completeness, the monic rescaling of \(T_m\) to this interval has precisely the displayed supremum norm and takes alternating extremal values at \(m+1\) points. If another monic polynomial had a smaller supremum norm, subtracting the rescaled Chebyshev polynomial would produce a polynomial of degree at most \(m-1\) with alternating signs at those \(m+1\) points, hence at least \(m\) distinct roots. This contradiction proves (11), without any separation hypothesis on the roots of \(P\).

Choose \(q_*\) where (11) holds, and define \(t_*\in[T_1,T_2]\) by \(q_*=e^{-2\pi/t_*}\). Put \(Q_*=e^{-2\pi t_*}\). Since the roots and \(Q_*\) all lie in \((0,1)\), \(|P(Q_*)|\le1\).

The ratio of the absolute direct term to the absolute inverted term in \(\int k_{it_*}\,d\xi_m\) is at most

\[
\begin{aligned}
\frac{t_*e^{-2\pi(t_*-1/t_*)E_m}|P(Q_*)|}
{|P(q_*)|}
&\le \frac{T_2}{2}e^{-DE_m}\theta^{-m}\\
&=\frac{\theta}{2}e^{-Db}T_2^{-m}
<\frac12.
\end{aligned}
\tag{12}
\]

The equality uses \(e^{-DA}=\theta/T_2\). This controls cancellation regardless of the signs of the two polynomial evaluations.

The reverse triangle inequality, (5), and (11) now give

\[
\boxed{
\left|\int k_{it_*}\,d\xi_m\right|
\ge c_b e^{-Cm},
\qquad
c_b=\frac{e^{-(2\pi/T_1)(b+A)}}{\sqrt{T_2}},
\quad
C=\frac{2\pi A}{T_1}+\log(8/L).
}
\tag{13}
\]

Indeed, half the inverted term is at least

\[
\frac{e^{-(2\pi/T_1)E_m}}{2\sqrt{T_2}\,N}
\,2\theta^m
\ge \frac{e^{-(2\pi/T_1)E_m}}{\sqrt{T_2}}
\left(\frac{\theta}{2}\right)^m.
\]

For \(n\) ordinary point samples, \(m=2n+1\). If \(Q=\sum_j(d_j+1)(d_j+2)/2\) is the number of complex derivative positions in the complete mixed jets, then \(m\le2Q+1\). Thus (13) also implies a lower bound exponential in that observation count. At one point with a complete jet of order \(d\), the sharper degree bound is \(m=2d+3\), even though the jet contains \(O(d^2)\) derivative positions.

## Tail cost

For a signed real measure \(\eta\), with arbitrary integer spins and support at \(E>H\), where \(H\ge0\), define

\[
\|\eta\|_s=\int e^{-2\pi sE}\,d|\eta|.
\]

Let

\[
\delta=2\pi(T_2^{-1}-s)>0,\qquad
B_T=\sqrt{T_2}+T_1^{-1/2}.
\tag{14}
\]

At every thermal point \(it\), \(T_1\le t\le T_2\), the angular phases are one, independently of spin. Hence

\[
\left|\int k_{it}\,d\eta\right|
\le B_T e^{-\delta H}\|\eta\|_s.
\tag{15}
\]

Any tail reproducing the new observation of \(\xi_m\), even without being asked to preserve the old observations, must therefore satisfy

\[
\boxed{
\|\eta\|_s\ge
\frac{c_b}{B_T}\exp(\delta H-Cm).
}
\tag{16}
\]

Approximation within half the signal gives the same bound with an additional factor \(1/2\). If \(\eta\) is the difference of two positive measures each with cap at most \(M\), then \(\|\eta\|_s\le2M\). No such uniformly capped correction can cover this family when \(H/m\to\infty\).

Because (8) has an upper endpoint linear in \(m\), the entire signed discrepancy lies below \(H\) for all sufficiently large stages of such a schedule. The obstruction is therefore compatible with freezing that entire discrepancy before attempting the tail correction.

## Positive measure interpretation

Write \(\xi_m=\xi_m^+-\xi_m^-\), and set

\[
\mu_m^\pm=\delta_{(b,0)}+\xi_m^\pm.
\tag{17}
\]

These are finite positive real measures, pure with integer spins and the same unit atom at the exact gap \(b\). They have identical thermal values at \(s\), identical old crossing observations, and identical old mixed jets. Their common cap is at most

\[
e^{-2\pi sb}+\frac12 e^{-2\pi sE_m}.
\tag{18}
\]

The factor \(1/2\) follows because \(F_m(s)=0\), so the two Jordan pieces have equal thermal mass, while their combined mass is at most \(e^{-2\pi sE_m}\).

The Jordan coefficients are generally noninteger. Their shared crossing values also need not equal the values required by the fixed vacuum. Thus (17) alone proves an obstruction for generic positive real measures with old sampled agreement. The next statement specifies when the discrepancy embeds in a vacuum-feasible finite prefix.

## Conditional vacuum embedding

Let \(\psi\) be a nonnegative bounded probability density supported on \([0,h]\), with \(0<h<1\). Convolve (7) with this density in the energy coordinate, keeping spin zero, and call the result \(\widetilde\xi_m\). Its packets have disjoint interiors. The transform becomes

\[
\widetilde F_m(t)=F_m(t)\phi(t),\qquad
\phi(t)=\int_0^h e^{-2\pi tu}\psi(u)\,du.
\tag{19}
\]

All old zeros and jet orders, and the zero signed cap, are preserved. Since \(\phi\) decreases on the positive real axis, \(\phi(t_*)/\phi(1/t_*)\le1\). Thus smoothing cannot increase the direct-to-inverted ratio in (12). Also \(\phi(1/t_*)\ge e^{-2\pi h/T_1}\), giving

\[
\left|\int k_{it_*}\,d\widetilde\xi_m\right|
\ge \widetilde c_b e^{-Cm},
\qquad
\widetilde c_b=c_b e^{-2\pi h/T_1}.
\tag{20}
\]

Suppose a positive real primary seed \(\nu_m\) has exact gap \(b\), obeys a common thermal cap \(P_{\nu_m}(s)\le M\), and, together with its fixed vacuum, satisfies the prescribed old vacuum-crossing equations and jets. The perturbation acts only on this primary measure. Assume its scalar component dominates

\[
\tau_m|\widetilde\xi_m|
\tag{21}
\]

for some \(\tau_m>0\). Then both primary measures

\[
\nu_m^\pm=\nu_m\pm\tau_m\widetilde\xi_m
\tag{22}
\]

are positive, retain the same exact gap and thermal cap, and satisfy every old vacuum-crossing equation and jet exactly.

Their full residuals at the new observation differ by \(2\tau_m\int k_{it_*}\,d\widetilde\xi_m\). Therefore at least one sign has

\[
|R_{\nu_m^\pm}(it_*)|
\ge \tau_m\widetilde c_b e^{-Cm}.
\tag{23}
\]

Any capped tail change that fixes this chosen seed while freezing energies at most \(H\) must consequently have

\[
\|\eta\|_s\ge
\frac{\tau_m\widetilde c_b}{B_T}
\exp(\delta H-Cm).
\tag{24}
\]

This is a statement about actual finite-prefix vacuum feasibility, conditional on the positive reserve (21). It does not substitute an arbitrary analytic function for a spectral residual.

A convenient sufficient reserve condition is a scalar density lower bound

\[
\rho_m(E)\ge r_0e^{-\lambda E},
\qquad r_0>0,\quad \lambda\ge0,
\tag{25}
\]

on the packet intervals, with \(r_0,\lambda\) independent of \(m\). Put \(B_\psi=\|\psi\|_\infty\). Since each normalized coefficient has magnitude at most one, (21) holds with

\[
\begin{aligned}
\tau_m&=\frac{r_0}{B_\psi}
\exp[-\lambda(E_m+m+h)]\\
&=\tau_0e^{-\lambda(A+1)m},
\qquad
\tau_0=\frac{r_0}{B_\psi}
e^{-\lambda(b+A+h)}.
\end{aligned}
\tag{26}
\]

The exponent in (24) becomes

\[
\delta H-[C+\lambda(A+1)]m+\log\tau_0.
\]

Thus the obstruction still holds for \(H/m\to\infty\). A discrete packet reserve can instead satisfy (21) directly with the unsmoothed measure \(\xi_m\); then (13), rather than (20), supplies the signal.

Positivity of a seed density without a quantitative lower bound does not justify this conclusion. For example, a reserve decaying as \(e^{-E^2}\) can force \(\tau_m\le e^{-c m^2+O(\log m)}\) for some \(c>0\), which can compete with a quadratic delay. To see this, one coefficient has magnitude at least \(1/(m+1)\), its packet begins above \(E_m\), and a fixed probability density has a positive essential supremum. In general the sufficient asymptotic condition is

\[
\delta H-Cm-\log(1/\tau_m)\longrightarrow+\infty.
\tag{27}
\]

Neither the thermal cap nor finite-prefix feasibility supplies (21) or (25) automatically. Even when this reserve exists, the perturbed multiplicities remain real in general. No claim of integer-spectrum feasibility, or of the impossibility of a residual-specific integer construction, follows.

The companion [vacuum-fiber calculation](vacuum-fiber.md) addresses a concrete 146-sample seed through its certified finite reserve. That fixed-stage embedding is separate from the uniform reserve hypothesis needed in (26)–(27).

## Consequence

Off-axis sampling, sample separation, and mixed jets do not by themselves remove the delayed-correction problem. The polynomial construction annihilates them exactly, and its later signal has a uniform exponential lower bound derived from a fixed-interval minimax estimate. A successful all-stage construction must use additional structure in its actual residuals, a sufficiently rapid observation schedule, or a reserve and correction mechanism whose cost meets (24). This note does not change the established interval for κ.
