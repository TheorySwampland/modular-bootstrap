# Heat-regularized thermal window

Date: 2026-09-22. This note extends the explicit witness in [the inverse-rate result](../output/inverse-rate.md). The new family has exponentially decaying tails, so its pairing with the critical vacuum majorant is finite. This closes the integrability gap left by the compact-window witness. It yields a strict analytic improvement of the previous cubic thermal lower test, but does not establish a κ upper bound near the current feasible endpoint.

## Result

Fix \(0<\kappa<\beta<1\), \(B=\beta a\), and a fixed heat parameter \(0<r<1\). Put

\[
u=\frac{1-r}{1+r}\in(0,1).
\]

Here \(u\) is a scalar heat parameter; it is unrelated to any spinning Hilbert vector in the inverse-rate note. Define, for \(x>0\), the unique \(s=s_u(x)\in(0,1)\) by

\[
x=\beta\frac{(1-s^2)(s+u)^2}{s^2(1-u^2)},
\qquad
\Phi_u(x)=\beta(s+s^{-1})-x\frac{us+1}{s+u},
\quad \Phi_u(0)=2\beta.
\tag{1}
\]

Let \(s_c\in(0,1)\) solve \(s_c^2(s_c+u)=u\), and set

\[
x_c=\beta\frac{s_c+u}{s_c(1-u^2)}>\beta,
\]

\[
D_u(x)=
\begin{cases}
\Phi_u(x),&x\le x_c,\\
-ux+\dfrac{\beta^2u}{x(1-u^2)-\beta},&x\ge x_c.
\end{cases}
\tag{2}
\]

For an exact gap repair in the same local modular class as the inverse-rate note, let

\[
\mathcal E_{\rm gap}(a)=\sup_{\Omega_B^c}
 \frac{|r_{{\rm gap},J}(E)|}{H_{a,J}(E)},
\qquad
H_{a,J}(E)=\frac{\epsilon}{(a+E+1)^{10}}
 e^{2\pi\sqrt a\,\mathcal S(E,J)},
\tag{3}
\]

where \(\epsilon>0\) is fixed. Under the original vacuum-source factorization and remainder estimates, the new thermal test proves

\[
\boxed{\liminf_{a\to\infty}a^{-1}\log\mathcal E_{\rm gap}(a)
 \ge R_u(\kappa,\beta),}
\tag{4}
\]

\[
R_u=2\pi\left[
 \max_{0\le x\le\kappa}\{2\sqrt x+\Phi_u(x)\}
 -\sup_{x\ge\beta}\{2\sqrt x+D_u(x)\}
\right].
\tag{5}
\]

The source maximum is exact. The exterior supremum uses a proved contour upper bound; it is not claimed to equal the true exterior rate for every \(u\). For sufficiently small fixed \(r>0\), it does equal that rate, and

\[
\boxed{
R_u(\kappa,\beta)=
-2\pi(1-\sqrt\kappa)^2
+\frac{\pi(1-\kappa^2)}{2\beta}r^2+O_{\kappa,\beta}(r^4).
}
\tag{6}
\]

Thus every \(0<\kappa<\beta<1\) has a sufficiently small fixed heat parameter giving a strictly stronger relative-error lower test than the cubic thermal witness. The lower rate remains negative for sufficiently small \(r\). A negative lower rate permits a small error and does not prove feasibility.

## Exact semigroup

Use the auxiliary Hankel transform and Laguerre functions from the inverse-rate note:

\[
(Hf)(E)=2\pi\int_0^\infty J_0(4\pi\sqrt{EF})f(F)\,dF,
\qquad \phi_n(E)=e^{-2\pi E}L_n(4\pi E),
\qquad H\phi_n=(-1)^n\phi_n.
\]

Define \(T_r\phi_n=r^n\phi_n\). This is a positive heat semigroup up to a scalar normalization, and it commutes with \(H\). In particular \(HT_r=T_{-r}\). The [Hille–Hardy formula, DLMF 18.18.27](https://dlmf.nist.gov/18.18.E27), inspected on 2026-09-22, gives

\[
K_r(E,F)=\frac{4\pi}{1-r}
 e^{-2\pi(1+r)(E+F)/(1-r)}
 I_0\!\left(\frac{8\pi\sqrt{rEF}}{1-r}\right),
\tag{7}
\]

\[
K_{-r}(E,F)=\frac{4\pi}{1+r}
 e^{-2\pi(1-r)(E+F)/(1+r)}
 J_0\!\left(\frac{8\pi\sqrt{rEF}}{1+r}\right).
\tag{8}
\]

Let \(\nu=32\) remain fixed and retain the compact window

\[
f_{\nu,B}(F)=\mathbf1_{[0,B]}(F)
 (1-F/B)^{\nu/2}I_\nu(4\pi B\sqrt{1-F/B}).
\]

Set

\[
d_{\nu,r}=\bigl[(T_r-T_{-r})f_{\nu,B}\bigr](0),
\]

\[
v_{B,r}=\frac{(T_r-T_{-r})f_{\nu,B}}{d_{\nu,r}}
 -\frac{(T_r-T_{-r})f_{\nu+1,B}}{d_{\nu+1,r}}.
\tag{9}
\]

For all sufficiently large \(B\), these denominators are positive. Exactly,

\[
Hv_{B,r}=-v_{B,r},\qquad v_{B,r}(0)=0.
\tag{10}
\]

The normalization at zero must be applied after heat evolution: \(T_r\) preserves Hankel parity but does not preserve the value at zero. Subtracting an arbitrary fixed \(\phi_1\) after the fact would insert an avoidable Gaussian contribution into the exterior estimate.

Write \(\omega=2\pi\), \(c=2\omega B\), and \(K=e^c/\sqrt{2\pi c}\). Watson expansion at the compact-window origin gives

\[
f_{\nu,B}(F)=K e^{-\omega F}
\left[1+\frac{a_{1,\nu}-(\nu-\tfrac12)\omega F-\omega^2F^2/2}{c}
+O(c^{-2})\right],
\quad a_{1,\nu}=-\frac{4\nu^2-1}{8},
\]

in the exponentially weighted integrals needed at zero. Substituting into (7)–(8) gives

\[
\boxed{d_{\nu,r}=\frac{r(\nu+1/2)e^c}{\sqrt{2\pi}\,c^{3/2}}
 (1+O_{\nu,r}(c^{-1})).}
\tag{11}
\]

This costs only a polynomial factor compared with the previous window normalization. The fixed-order modified-Bessel asymptotic used here is the same one documented in the inverse-rate note.

## Thermal closure with the critical weight

The compact-window Laguerre coefficients have the polynomial decay proved in the inverse-rate note. After applying \(T_r\), they acquire the factor \(r^n\). The resulting odd coefficients \(b_n\) obey \(|b_n|\le C_B r^n(1+n)^{-12}\).

For any fixed \(r^2<\sigma<1\), Cauchy–Schwarz and the diagonal Hille–Hardy kernel imply

\[
\left|\sum_{n>N}b_n\phi_n(E)\right|
\le C_{B,\sigma}\left(\frac r{\sqrt\sigma}\right)^N
 e^{-2\pi\delta_\sigma E},
\qquad
\delta_\sigma=\frac{1-\sqrt\sigma}{1+\sqrt\sigma}>0.
\tag{12}
\]

To see the exponential factor, use \(I_0(t)\le e^t\) in
\(\sum_n\sigma^n\phi_n(E)^2\), whose diagonal exponent is at most \(-4\pi\delta_\sigma E\). The partial sums are adjusted by subtracting their value at zero times \(\phi_1\), as in the inverse-rate note. They remain finite exact odd thermal functionals with coefficient sum zero. Their derivatives converge locally, so their errors vanish as \(O(E)\) at the scalar origin.

For every fixed \(a\), (12) dominates the critical majorant in (3), whose growth is only \(e^{4\pi\sqrt{aE}}\). The cumulative all-spin bound \(N(R)\le3R^2\) therefore permits dominated convergence through the full thermal pairing. Thus \(v_{B,r}\) defines an exact thermal null functional even for a repair whose exterior is bounded by a finite multiple of \(H_a\). No polynomial-growth assumption on that exterior is needed here. Its scalar threshold is killed by (10).

This argument takes the Laguerre limit at each fixed \(B,a,r\). Uniformity of the coefficient constant \(C_B\) as \(B\to\infty\) is unnecessary and is not assumed.

## Bromwich formula

For \(\alpha_+=\omega/u\), \(\alpha_-=\omega u\), define

\[
F_\alpha(s)=\frac{\alpha s+\omega^2}{s+\alpha}.
\]

An exact integral retaining the oscillatory cancellation in (8) is

\[
(T_{\pm r}f_{\nu,B})(E)=
\frac{(\omega+\alpha_\pm)\omega^\nu}{2\pi i}
\int_{\Re s=\sigma>0}
\frac{\exp\{B(s+\omega^2/s)-EF_{\alpha_\pm}(s)\}}
{s^{\nu+1}(s+\alpha_\pm)}\,ds.
\tag{13}
\]

For a direct derivation, the inverse Laplace series gives

\[
f_{\nu,B}(F)=\omega^\nu
 \mathcal L^{-1}\!\left[s^{-\nu-1}e^{\omega^2B/s}\right](B-F)
\quad(0\le F\le B).
\]

Convolve this with the heat kernel and use

\[
\int_0^\infty e^{-(s+\alpha)F}
 I_0(2\sqrt{\alpha^2-\omega^2}\sqrt{EF})\,dF
=\frac1{s+\alpha}\exp\!\left(\frac{(\alpha^2-\omega^2)E}{s+\alpha}\right).
\]

For \(\alpha<\omega\), the Bessel factor is \(J_0\), by its entire continuation. The convolution identity gives (13), including all normalization factors.

After setting \(s=\omega z\), \(B=\beta a\), and \(E=xa\), the exponential phase becomes

\[
2\pi a\,\Psi_h(z;x),\qquad
\Psi_h(z;x)=\beta(z+z^{-1})-x\frac{hz+1}{z+h},
\quad h=u\text{ or }1/u.
\tag{14}
\]

The two phases satisfy

\[
\Psi_{1/u}(1/z;x)=\Psi_u(z;x).
\tag{15}
\]

Consequently one cannot keep \(T_rf\) and discard \(T_{-r}f\) when computing the leading interior term: they have identical exponential rates.

## Interior saddle

The positive saddle of \(\Psi_u\) is the \(s\) in (1). Uniqueness follows because

\[
\frac{d}{ds}\log\frac{(1-s^2)(s+u)^2}{s^2}
=-\frac{2s}{1-s^2}-\frac{2u}{s(s+u)}<0.
\]

It is the global positive-real minimum, and its second derivative is positive. The positive saddle for \(h=1/u\) is reciprocal to it.

For \(z=\sigma+iy\), writing \(w=y^2\),

\[
\Re\Psi_u(\sigma+iy;x)=
\beta\sigma-ux+
\frac{\beta\sigma}{\sigma^2+w}
-\frac{x(1-u^2)(\sigma+u)}{(\sigma+u)^2+w}.
\tag{16}
\]

Its dependence on \(w\ge0\) has no interior maximum. Therefore

\[
\sup_y\Re\Psi_u(\sigma+iy;x)
=\max\{\Psi_u(\sigma;x),\ \beta\sigma-ux\}.
\tag{17}
\]

At the positive saddle, the first term is strictly greater than the second precisely when \(s^2(s+u)>u\), equivalently \(x<x_c\). Thus the vertical contour has a unique dominant saddle throughout \(0<x<x_c\). This includes the entire source interval \(0<x\le\kappa<\beta\). Outside this regime, using only the positive saddle would be an unjustified omission of oscillatory contributions.

The adjacent-order normalization in (9) also has to be retained. At reciprocal saddles the amplitude ratio of \(T_rf_{\nu,B}\) to \(T_{-r}f_{\nu,B}\) is \(s^{2\nu+1}\). After (11), the surviving adjacent-order factor is a positive multiple of

\[
G_\nu(s)=
\frac{s^{\nu+1/2}-s^{-\nu-1/2}}{\nu+1/2}
-\frac{s^{\nu+3/2}-s^{-\nu-3/2}}{\nu+3/2}>0.
\tag{18}
\]

The positivity follows from strict increase of \(n\mapsto\sinh(n|\log s|)/n\). Hence the cancellation changes the prefactor, but does not remove the leading exponential. Ordinary one-dimensional saddle integration gives, uniformly on compact subsets of \((0,x_c)\),

\[
v_{\beta a,r}(xa)=a A_{\beta,u,\nu}(x)
 e^{2\pi a(\Phi_u(x)-2\beta)}(1+O(a^{-1})),
\qquad A_{\beta,u,\nu}(x)>0.
\tag{19}
\]

The proof uses a local quadratic expansion at the saddle and the strict gap in (17) to bound the rest of the vertical contour; the fixed power \(s^{-\nu-1}(s+\alpha)^{-1}\) is integrable at vertical infinity. All parameters \(\beta,u,\nu,x\) are fixed in this asymptotic statement.

## Exterior contour bound

Taking the infimum in (17) yields

\[
D_u(x)=\inf_{\sigma>0}
\max\left\{\beta(\sigma+\sigma^{-1})-x\frac{u\sigma+1}{\sigma+u},
\ \beta\sigma-ux\right\}.
\tag{20}
\]

For \(x\le x_c\), the minimizing contour passes through the positive saddle. For \(x>x_c\), the two entries are equal at

\[
\sigma=\frac{\beta u}{x(1-u^2)-\beta},
\]

which proves the explicit formula (2). On that contour, direct absolute integration of the prefactor in (13) gives only polynomial factors in \(a\) and \(1+x\). The \(h=1/u\) transform has the simpler positive-saddle upper rate \(\Phi_u(x)\le D_u(x)\). Combining the two transforms and normalizations therefore gives

\[
|v_{\beta a,r}(xa)|\le \operatorname{poly}_{\beta,u,\nu}(a,1+x)
 e^{2\pi a(D_u(x)-2\beta)},\qquad x\ge\beta,
\tag{21}
\]

for sufficiently large \(a\). At infinity \(D_u(x)=-ux+O(x^{-1})\), so (21) has an exponentially integrable tail against (3). This is a bound on the full oscillatory function; it does not assume that its sign or leading saddle continues unchanged beyond \(x_c\).

## Source and relative error

The scalar leading vacuum term and (19) give

\[
\lim_{a\to\infty}a^{-1}\log
 \left|\sum_J\int v_{\beta a,r}(E)\,d\nu_{\kappa a,J}(E)\right|
=2\pi\left[
\max_{0\le x\le\kappa}(2\sqrt x+\Phi_u(x))-2\beta\right].
\tag{22}
\]

This uses exactly the signed-source cancellation analysis of the inverse-rate note: the leading denominator-one vacuum contribution is nonnegative, \(v\) is uniformly positive on every macroscopic source interval, and the scalar row supplies the matching lower rate. The exponent at \(x=0\) is zero after normalization, and small positive \(x\) gives positive total exponent. Thus sufficiently low energy cannot cancel the macroscopic leading term. The non-leading vacuum remainder replaces \(2\sqrt x\) by \(\sqrt x\), whose maximum is strictly smaller; the theta contribution is polynomial. The scalar near-zero numerator and \(v(0)=0\) handle the endpoint.

Using \(\mathcal S(E,J)\le2\sqrt E\), (21), and the cumulative all-spin measure bound proves

\[
\limsup_{a\to\infty}a^{-1}\log
 \sum_J\int_{\Omega_B^c}|v_{\beta a,r}(E)|H_{a,J}(E)\,d\omega_J(E)
\le2\pi\left[\sup_{x\ge\beta}(2\sqrt x+D_u(x))-2\beta\right].
\tag{23}
\]

The thermal identity from (12) gives the source pairing plus the exterior repair pairing equal to zero. Dividing its absolute value by the finite integral in (23) proves (4)–(5). The conclusion applies to the complete repair, including correlated inverse and anchor terms. It is a necessary condition on the relative error, and does not presume the construction uses the same thermal witness.

## Strict improvement near the cubic test

Let \(r\downarrow0\) after taking the large-\(a\) limit for each fixed \(r>0\). At \(r=0\), the heat operator would kill every odd mode; the normalized expression in (9) is therefore not defined exactly at zero. Its phase has a well-defined analytic limit, which is all that is used here.

The positive saddle satisfies \(s=1-rx/(2\beta)+O(r^2)\). The common saddle phase is even in \(r\), by (15), and the implicit-function theorem gives, uniformly for \(x\) in a fixed compact interval,

\[
\Phi_u(x)=2\beta-x-\frac{r^2x^2}{4\beta}+O_\beta(r^4).
\tag{24}
\]

The source maximum remains at \(x=\kappa\) for sufficiently small \(r\), because \(\kappa<1\). The exterior maximum is near

\[
x_r=1-\frac{r^2}{\beta}+O(r^4)>\beta,
\]

and has value

\[
\sup_{x\ge\beta}(2\sqrt x+D_u(x))
=2\beta+1-\frac{r^2}{4\beta}+O(r^4).
\tag{25}
\]

Here is a uniform localization check for that supremum. Choosing \(\sigma=1\) in (20) gives

\[
D_u(x)\le\max\{2\beta-x,\ \beta-ux\}.
\]

For \(u\) sufficiently close to one, this keeps every maximizing \(x\) in a fixed compact interval independent of \(r\). Meanwhile \(x_c\to\infty\), so throughout that interval \(D_u=\Phi_u\). Strict concavity of \(2\sqrt x+\Phi_u(x)\) gives the unique maximum near one. Its scalar row is exterior and (19) is positive there, so the upper exterior rate is also attained. This proves (25), rather than relying on a sampled maximum.

Subtracting (25) from the source expansion proves (6). Since \(1-\kappa^2>0\), the improvement is strict for every sufficiently small fixed positive \(r\). This is a theorem about the test's asymptotic rate; it does not depend on the floating-point experiments below.

## Finite exploration

The reproducible program [heat-window.py](heat-window.py) and full [heat-window.json](heat-window.json) use pinned SciPy 1.17.0 and NumPy 2.5.3. They enumerate the unique stationary point of the concave positive-saddle branch and all real stationary candidates of the exterior rational branch. The latter are roots, in \(w=\sqrt x\), of

\[
(1-uw)((1-u^2)w^2-\beta)^2
-\beta^2u(1-u^2)w=0.
\]

The script then samples 43 values of \(u\in[0.15,0.99]\) and locally refines the best bracket. These are floating-point stationary-point and parameter calculations, not interval certificates and not a proof of a global optimization over \(u\) or \(\beta\).

| κ | β | explored u | lower-rate display \(R_u\) |
| --- | --- | --- | --- |
| 0.09 | 0.236 | 0.72508 | −2.923200420 |
| 0.10 | 0.236 | 0.72508 | −2.782431648 |
| 0.20 | 0.40 | 0.59074 | −1.694478605 |
| 0.30 | 0.50 | 0.52930 | −1.044688788 |
| 0.411 | 0.60 | 0.47895 | −0.575399430 |

All sampled bounds in the requested κ range remain negative. Increasing β within the sampled set sometimes strengthens the lower test, but still leaves a negative bound; for example \(\kappa=0.411,\beta=0.97055\) gives about \(-0.48666\). This is not a global β optimization. The constructor may choose β, so a construction upper bound covering all such choices would require an appropriate uniform statement over β, which is absent here.

The same finite exploration finds a positive bound near \((\kappa,\beta,u)=(0.8,0.9,0.38)\), but that κ is already above the stronger universal bound studied by the main research team. It is not used as a new universal obstruction.

```sh
uv run --with scipy==1.17.0 --with numpy==2.5.3 research/modular-bootstrap-kappa-bound/work/heat-window.py
```

## Next family

The current shortfall is explicit: the contour majorant must also cover the oscillatory exterior branch in (2). Weak heat damping makes its far-energy contribution large; stronger damping moves the test back toward the cubic thermal profile. The exact witness and convergent pairing are now available, so that limitation can be studied quantitatively rather than treated as an integrability gap.

A concrete extension is to let \(\nu/(2\pi a)\to\eta>0\). The exact contour formula (13) then has the phase

\[
\Psi_{h,\eta}(z;x)=
\beta(z+z^{-1})-x\frac{hz+1}{z+h}-\eta\log z.
\tag{26}
\]

For \(z=\sigma+iy\), the contour supremum gains the term
\(-\tfrac12\eta\log(\sigma^2+y^2)\), which suppresses large imaginary displacement and may improve the exterior estimate. The positive zero-energy saddle becomes

\[
z_0=\frac{\eta+\sqrt{\eta^2+4\beta^2}}{2\beta}>1.
\]

The reciprocal-phase identity (15) no longer holds, because \(\log z\) changes sign under inversion. The two transforms may have different exponential rates, and the adjacent-order threshold cancellation must be proved anew. The fixed-order proof above therefore does not justify substituting \(\nu\propto a\) into its formulas. The source saddle, its sign after normalization, and a valid exterior contour envelope are the next explicit targets.

## Growing-order extension

The next-family source and contour analysis can now be made precise. Fix \(\eta>0\), take

\[
\nu_a=\lceil2\pi\eta a\rceil,
\qquad \delta_a=\nu_a-2\pi\eta a\in[0,1),
\]

and use the exact definition (9) with orders \(\nu_a,\nu_a+1\). The ceiling makes the remaining contour prefactor integrable uniformly in the rounding error. For every fixed \(a\) this is still an exact threshold-free, Hankel-odd, exponentially decaying thermal functional, so the critical-weight closure argument remains valid. This assertion does not require a fixed-order Bessel asymptotic: it follows from the exact contour formula and the semigroup.

Put

\[
\Psi_{u,\eta}(z;x)=\beta(z+z^{-1})-x\frac{uz+1}{z+u}-\eta\log z,
\]

and define its positive saddle \(z_x\) by

\[
\boxed{\beta(z_x-z_x^{-1})
 +\frac{x(1-u^2)z_x}{(z_x+u)^2}=\eta.}
\tag{27}
\]

For \(0\le x<\beta\), this saddle is unique. Indeed the derivative of the left side is at least \(\beta+(\beta-x)/z^2>0\). For \(x>0\), \(z_x<z_0\), where \(z_0\) is the zero-energy saddle in (26). Write

\[
S_\eta(x)=\Psi_{u,\eta}(z_x;x),\qquad
S_0^{(\eta)}=S_\eta(0).
\]

For every positive vertical line and every \(0<x<\beta\), the phase peaks strictly at its real point. Indeed, with \(w=y^2\),

\[
\begin{aligned}
\Re\Psi_{u,\eta}(\sigma+iy;x)-\Psi_{u,\eta}(\sigma;x)
={}&-\frac{\beta w}{\sigma(\sigma^2+w)}
+\frac{x(1-u^2)w}{(\sigma+u)((\sigma+u)^2+w)}\\
&-\frac\eta2\log(1+w/\sigma^2).
\end{aligned}
\tag{28}
\]

For \(w>0\), the ratio of the positive term to the magnitude of the first negative term is

\[
\frac x\beta\frac{(1-u^2)\sigma(\sigma^2+w)}{(\sigma+u)((\sigma+u)^2+w)}
<\frac x\beta<1.
\tag{29}
\]

Thus the unique positive saddle dominates the whole source contour for every \(0<x<\beta\), every \(\eta\ge0\), and every \(0<u<1\). This direct comparison, supplied by the independent review, is stronger than a condition based on monotonicity of the vertical derivative. For the plus transform the vertical phase decreases automatically. No additional κ/β restriction is needed.

For every \(\eta>0\) and \(0<x<\beta\), the minus-transform saddle exponent is strictly larger than the plus-transform exponent. Here is a proof that includes \(z_x<1\). Let

\[
g(z)=\beta(z-z^{-1})+\frac{x(1-u^2)z}{(z+u)^2}.
\]

It is increasing for \(x<\beta\), and \(g(z)+g(1/z)>0\). If \(g(z_\eta)=\eta\) and \(g(z_{-\eta})=-\eta\), then \(z_\eta z_{-\eta}<1\). Reciprocal substitution gives the plus exponent equal to the minus exponent with \(\eta\) replaced by \(-\eta\), and differentiation of their difference gives \(-\log(z_\eta z_{-\eta})>0\). They agree at \(\eta=0\), proving strict dominance for positive \(\eta\).

The threshold and adjacent-order cancellation remain explicit. Put

\[
D_0=\frac{(1-u^2)(z_0-1)}{(1+uz_0)(z_0+u)}>0,
\quad A_-(z)=\frac{1+u}{z+u},
\quad Q_x=\partial_z^2\Psi_{u,\eta}(z_x;x)>0.
\]

The zero-energy normalization has leading form

\[
d_{\nu_a,r}\sim
\frac{z_0^{-\delta_a-1}D_0}{\sqrt{2\pi(2\pi a)Q_0}}
 e^{2\pi aS_0^{(\eta)}}.
\tag{30}
\]

The adjacent normalized difference satisfies

\[
\begin{aligned}
v_{\beta a,r,\eta}(xa)\sim{}&
\frac{A_-(z_x)}{D_0}
\left(\frac{z_0}{z_x}\right)^{\delta_a+1}
\sqrt{\frac{Q_0}{Q_x}}
\left(\frac{z_0}{z_x}-1\right)\\
&\times e^{2\pi a(S_\eta(x)-S_0^{(\eta)})}.
\end{aligned}
\tag{31}
\]

Every displayed prefactor is positive and bounded away from zero on fixed compact macroscopic source intervals, uniformly in \(\delta_a\in[0,1)\). Thus growing order does not erase the source overlap after threshold cancellation. Formula (31) uses fixed \(\eta>0\); setting \(\eta=0\) would make \(D_0=0\) and requires the separate fixed-order argument.

## Growing-order exterior envelope

The exact usable upper rate is

\[
\begin{aligned}
D_{u,\eta}(x)=\inf_{\sigma>0}\sup_{w\ge0}
\bigg[&\beta\sigma-ux+
\frac{\beta\sigma}{\sigma^2+w}
-\frac{x(1-u^2)(\sigma+u)}{(\sigma+u)^2+w}\\
&-\frac\eta2\log(\sigma^2+w)\bigg].
\end{aligned}
\tag{32}
\]

This includes the oscillatory contour contribution and never substitutes its positive saddle without checking dominance. For any fixed \(\sigma\), the inner supremum is attained at \(w=0\) or a positive root of the cubic

\[
-\beta\sigma B_w^2+x(1-u^2)(\sigma+u)A_w^2
-\frac\eta2 A_wB_w^2=0,
\quad A_w=\sigma^2+w,\quad B_w=(\sigma+u)^2+w.
\tag{33}
\]

The plus-transform upper exponent is no larger than (32). To prove this globally, let \(z=e^t\), \(t\ge0\), \(m=(uz+1)/(z+u)\le1\), \(A=2\beta\cosh t\), and \(L=\eta t\). The two reciprocal minus-phase values are \(A-xm-L\) and \(A-x/m+L\). The plus pair includes \(A-x/m-L\), which is no larger than either. Taking infima proves the positive-real plus minimum is no larger than the minus minimum, and the latter is no larger than (32). The plus vertical-contour maximum occurs at \(w=0\), so this comparison applies to its complete contour bound.

The source rate and exterior upper rate are therefore

\[
2\pi\left[\max_{0\le x\le\kappa}(2\sqrt x+S_\eta(x))-S_0^{(\eta)}\right],
\]

\[
2\pi\left[\sup_{x\ge\beta}(2\sqrt x+D_{u,\eta}(x))-S_0^{(\eta)}\right],
\]

respectively. The source equality holds throughout \(0<x\le\kappa<\beta\) by (28)–(29) and inherits the same vacuum remainder argument as (22). Subtraction gives the growing-order necessary relative-error lower rate

\[
\boxed{
R_{u,\eta}=2\pi\left[
\max_{0\le x\le\kappa}(2\sqrt x+S_\eta(x))
-\sup_{x\ge\beta}(2\sqrt x+D_{u,\eta}(x))
\right].}
\tag{34}
\]

There is no remaining uncontrolled infinite-energy optimization in this variational formula. Each contour slope with respect to \(x\) lies between \(-1/u\) and \(-u\); supremum and infimum preserve those one-sided slope bounds. Consequently \(2\sqrt x+D_{u,\eta}(x)\) strictly decreases for \(x>1/u^2\), and its supremum is on \([\beta,1/u^2]\). For uniform tail domination before taking the large-a limit, \(f_{\nu,B}(F)\le I_\nu(4\pi B)\), the exact heat kernels, and (30) give a fixed-parameter bound of the form \(\operatorname{poly}(a)e^{-2\pi uE}\) for the normalized witness. It dominates the critical majorant at arbitrarily large \(E/a\). On compact \(x\)-intervals, finite contour covers give the rate (32). Thus (34) is an analytic variational lower bound, not a statement inferred from a numerical minimax.

## Growing-order exploration and limitation

The same program now includes the exact cubic in (33), a sampled-and-refined minimization over \(\log\sigma\), and a sampled-and-refined exterior maximization over \([\beta,1/u^2]\). The latter nested optimizations are floating-point exploration; a failure to find a better branch is not a verified global optimum. The recorded `source_vertical_derivative_sufficient_check` is the earlier, stronger derivative criterion retained as a diagnostic; it is not a restriction on the source theorem, whose direct vertical comparison (28)–(29) holds for every x < β.

At \(\kappa=0.1,\beta=0.236\), a small-order refinement gives:

| η | explored u | lower-rate display \(R_{u,\eta}\) |
| --- | --- | --- |
| 0.0005 | 0.723597 | −2.781481961 |
| 0.001 | 0.722340 | −2.780812293 |
| 0.003 | 0.717969 | −2.778945868 |
| 0.005 | 0.714115 | −2.777735674 |
| 0.010 | 0.705607 | −2.776232112 |
| 0.020 | 0.691186 | −2.777077660 |

This slightly strengthens the fixed-order explored value around \(-2.78243\), while remaining far below zero. Increasing \(\eta\) at fixed \(u\) can improve the oscillatory tail but worsen the positive-saddle tail. At a unique smooth active branch, envelope differentiation makes this tradeoff precise:

\[
\partial_\eta R_{u,\eta}
=2\pi\log\frac{\sqrt{\sigma_*^2+w_*}}{z_{x_{\rm source}}}.
\tag{35}
\]

At tied branches this is a subgradient statement. No global monotonicity in \(\eta\) is asserted.

The source sign and normalization are proved, and the exterior variational bound is explicit. The outstanding quantitative issue is whether a globally controlled contour envelope, a different analytic window, or a different combination of growing-order windows yields a materially stronger relative-error obstruction. Current negative tests neither prove feasibility beyond the old κ interval nor exclude a constructive cancellation using many signed shell moments.

```sh
uv run --with scipy==1.17.0 --with numpy==2.5.3 research/modular-bootstrap-kappa-bound/work/heat-window.py --growing
uv run --with scipy==1.17.0 --with numpy==2.5.3 research/modular-bootstrap-kappa-bound/work/heat-window.py --refine
```

Each mode preserves result fields written by the other modes, so rerunning the fixed-order calculation does not erase the growing-order record.
