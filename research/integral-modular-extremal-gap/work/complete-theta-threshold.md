# The complete shape-mixture scalar threshold

Date: 2026-10-22. Status: the complete primary shape-mixture problem has a unique scalar threshold, all larger vacuum parameters are excluded, and its threshold is physically approachable under the retained HMR premises. A fixed-center directed certificate proves
\[
\boxed{
0.8971889416303<v_*<0.8971890221988,
}
\]
\[
\boxed{
0.1163142947920<\mu_*:=\mu(v_*)<0.1163143057243.
}
\tag{1}
\]
The physical approach established below gives the new universal upper bound
\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\mu_*<0.11631431.}
\tag{2}
\]
The interval in (1) encloses the optimum of the specified method, not the unknown spectral constant. It does not give a new lower bound on \(\gamma_{\mathbb Z}\).

The [new producer](complete-theta-threshold-scalar.py) and its [record](complete-theta-threshold-scalar.json) use one prescribed valid center, not a parameter scan. An initial input-encoding error and its correction are recorded explicitly at the end of this note.

## Defined optimization problem

For a vacuum parameter \(v\in(1/2,1)\), define
\[
y(v)=\frac{K(1-v)}{K(v)},\qquad
t(v)=e^{-2\pi/y(v)},\qquad
\mu(v)=\frac{1+y(v)^2}{12},
\]
\[
\kappa(v)=\frac{4(2v-1)K(1-v)^2}{\pi^2},
\qquad
b(v)=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\tag{3}
\]
Consider the complete shape-measure phase and exact stationary equation of [global-shape-adjoint.md](global-shape-adjoint.md). The positive measure may use arbitrary nonreal complex \(j\)-shapes and arbitrary root radii, provided its pairings exist. At a calibrated arc parameter \(m_*(v)\), the necessary primary inequality is
\[
\kappa(v)b(v)\le2c(t(v),m_*(v)),
\]
\[
\kappa(v)-M(t(v),m_*(v))-48c(t(v),m_*(v))=0.
\tag{4}
\]
The background price \(c\) includes the entire odd theta product. The [complete contact measure](complete-theta-contact.md) attains the same threshold in the integrated boundary limit and obeys the [whole-radius primary inequality](complete-theta-radius.md). The [capacity variation theorem](complete-contact-variation.md) identifies its unique best arc at fixed \((t,\kappa)\).

Define the calibrated scalar excess
\[
\mathscr F(v)=\kappa(v)b(v)-2c(t(v),m_*(v)).
\tag{5}
\]
This note identifies its unique zero near the achieved construction and excludes every larger \(v\), including those outside the local calibration rectangle.

The same necessary obstruction also applies to the real polynomial multipliers covered by [polynomial-modular-price.md](polynomial-modular-price.md): their exact phase and stationary hypotheses, degree-dependent background, and condition \(P(j(t))\ne0\) must be retained. That extension does not turn this into an optimality theorem for every positive functional or for spectra.

## Physical scalar monotonicity

The elliptic integral is positive and increases with its parameter. Thus \(y'(v)<0\), \(t'(v)<0\), and \(\mu'(v)<0\). Differentiating its defining integral also gives
\[
0<\frac{K'(u)}{K(u)}\le\frac1{2(1-u)}.
\]
Therefore
\[
\frac{\kappa'}\kappa
=\frac2{2v-1}-2\frac{K'(1-v)}{K(1-v)}
\ge\frac1{v(2v-1)}>0.
\tag{6}
\]
The scalar reward simplifies exactly to
\[
\kappa b=\frac\kappa{24}-\frac{y^2}{12},
\qquad
(\kappa b)'=\frac{\kappa'}{24}-\frac{yy'}6>0.
\tag{7}
\]

Write \(D=t\partial_t\), holding \(m\) fixed. The new [nome variation theorem](complete-theta-nome-variation.md) proves, uniformly for \(0<t\le1/20000\), \(.30\le m\le.32\),
\[
Dc\ge\frac{61}{150}c,\qquad
|DM|<\frac1{125}\left(\frac{t}{1/20000}\right)^2,
\]
\[
W:=Dc+nDM>\frac{271}{700}c>0,
\qquad DM+48Dc>\frac{1616}{1575}\sqrt t>0.
\tag{8}
\]
The complete root map and every theta factor remain in these estimates.

Using \(c_m=-M_mn\) and \(q_m=-M_m(1-48n)>0\), where \(q=\kappa-M-48c\), differentiation of the calibration equation gives
\[
\frac{d}{dv}c(t(v),m_*(v))
=\frac{W\,t'(v)/t(v)-n\kappa'(v)}{1-48n}<0.
\tag{9}
\]
Consequently
\[
\boxed{
\mathscr F'(v)
=(\kappa b)'(v)
+\frac{2[n\kappa'(v)-W\,t'(v)/t(v)]}{1-48n}>0.
}
\tag{10}
\]
This is strict monotonicity of the exact calibrated problem, rather than of a finite numerical surrogate.

## Exclusion of every larger parameter

At fixed \(m\), equations (6) and (8) give
\[
q_v=\kappa'-(DM+48Dc)t'/t>0.
\tag{11}
\]
The calibrated branch therefore decreases in \(m\) as \(v\) increases. Starting at the zero certified below, it continues until it reaches \(m=.30\). It cannot leave through \(m=.32\), and \(q_m>0\) prevents an internal branch singularity.

As \(v\uparrow1\), \(t\to0\), \(\kappa\to1\), \(c(t,m)=O(\sqrt t)\), and
\(M(t,m)=m^{-1/2}-1+O(t^2)\). Hence
\[
q(v,.30)\longrightarrow2-\sqrt{10/3}>0.
\]
The branch reaches \(.30\) at a parameter strictly below one. Before that crossing, \(\mathscr F\) strictly increases, so every \(v>v_*\) is excluded by (4).

After the crossing, keep \(m=.30\) fixed. Then \(q(v,.30)\ge0\), while \(c(t(v),.30)\) decreases and \(\kappa b\) increases. The necessary inequality for any nonnegative shape mass \(N\) is
\[
\kappa b+q(v,.30)N\le2c(t(v),.30).
\tag{12}
\]
Its left-minus-right excess was already positive at the crossing and remains positive. Dropping the nonnegative mass term in (12) therefore excludes all remaining larger \(v<1\).

Thus no remote scalar branch restores feasibility. Since \(\mu(v)\) decreases, parameters below \(v_*\) cannot improve its reflected coefficient. The [physical limiting construction](complete-theta-limit-transfer.md) approaches \(v_*\) from below, so \(\mu_*\) is the infimal coefficient in the closure of the defined complete shape-mixture method.

## One fixed center

The valid computation was specified at
\[
v_c=\frac{89719}{100000}=.89719,
\qquad m_0=\frac{778}{2500}=.3112,
\]
with the fixed derivative cover
\[
I=[.89718,.89721].
\tag{13}
\]
There is one primal and one adjoint solve at this same center. The cover is evaluated as one interval for scalar derivatives; it is not searched or refined.

The positive background density is enclosed by the complete odd-factor Taylor expansion and finite Neumann sum, with all omitted terms bounded exactly as in [the physical certificate](complete-theta-physical.md). The retained odd factors are \(1,3,5,7,9\), the line degree is 80, and the root-logarithm total degree is 8. The primal density error is below
\[
E_f<2.141209\times10^{-13}.
\tag{14}
\]

The adjoint is computed independently from its exact response equation. The finite ideal Fourier coefficients are available without angular quadrature:
\[
J_k=\frac{\sqrt m}{2}
\sum_{j\ge1}(D_k)_j
\frac{\binom{2j-2}{j-1}}{4^{j-1}}m^{j-1},
\qquad (F_m)_k=2-\frac{2J_k}{k}.
\tag{15}
\]
The conductor moment \(A_l\) is the finite polynomial obtained by integrating \(T_l(1-2u)\) against the normalized arcsine charge. These identities give the exact finite forcing and response coefficients.

For the full tails, the producer restores \(c_1,\ldots,c_7\) exactly in every mixed Euler derivative of the coefficientwise Cauchy majorant. At \((q,w)=(T,6T)\), \(T=1/20000\), let \(\overline L_{02},\overline L_{12}\) be the resulting positive-series bounds and let superscript `tail` mean subtraction of the known terms with \(k+l\le8\). With \(\zeta_-=29/5\), use
\[
\alpha_e=\frac{4m}{(1-m)\zeta_-}\overline L_{02},
\quad
\beta_e=\frac{4m}{(1-m)\zeta_-}\overline L_{02}^{\rm tail},
\]
\[
B_e=\frac{34/3}{(1-m)\zeta_-}\overline L_{12},
\quad
E_0=\frac{34/3}{(1-m)\zeta_-}\overline L_{12}^{\rm tail}.
\]
These bound the complete operator, omitted operator, forcing norm, and omitted forcing. The degree-eight Neumann approximation satisfies
\[
\|e-e_{\rm app}\|_1
\le\frac{E_0+B_e\alpha_e^9+B_e\beta_e/(1-\alpha_e)}{1-\alpha_e}
<1.451510\times10^{-9}.
\tag{16}
\]
Every quantity preceding the last inequality is an exact rational bound in the record.

The cap is evaluated using
\[
M=M_m-\sum_l h_lA_l,
\qquad
h_l=\sum_k k b_{kl}t^{k+l}
[4-(F_m)_k-(\delta F_e)_k].
\tag{17}
\]
The known coefficients are evaluated directly; the omitted cap sum is bounded by
\[
\frac{17}{3}L_{10}^{\rm tail}
+\frac{2mB_e}{1-\alpha_e}L_{00}^{\rm tail}
+2mE_e\overline L_{00},
\tag{18}
\]
at the complete diagonal bound \((T,T)\). The resulting cap error is less than \(4.702647\times10^{-13}\).

No singular two-variable price integral is numerically interchanged. Instead use the exact integrated boundary identities
\[
J=\frac{\sqrt m}{2}f(0),\qquad
\mathcal H=2\sum_{k,l\ge1}k b_{kl}t^{k+l}M_l(f),
\]
\[
R=J-(1+\kappa)n-\mathcal H,
\qquad
\boxed{c=J-(1+M)n-\mathcal H.}
\tag{19}
\]
In particular the central Poisson contribution is included explicitly.

## Calibrated center enclosure

The new record proves
\[
-0.000133120960603<q(v_c,m_0)<-0.000133120951034.
\]
The established bounds \(-M_m>12/5\) and \(1-48n>7/8\) give \(q_m>21/10\). Thus
\[
|m_0-m_*(v_c)|<6.339094\times10^{-5}.
\tag{20}
\]
This is a bound on the implicit calibrated root, not a numerical search for it.

Let \(\mathcal C_0=2R/(1-48n)\) at the fixed center. The exact capacity-loss estimate from [complete-contact-variation.md](complete-contact-variation.md) gives
\[
\mathcal C_0
\le2c(t(v_c),m_*(v_c))
\le\mathcal C_0+\frac92A|m_0-m_*(v_c)|^2.
\tag{21}
\]
The upper loss is below \(1.209571\times10^{-10}\). Outward evaluation therefore proves
\[
\boxed{
2.3036159355099\times10^{-7}
<\mathscr F(v_c)
<2.3048292596444\times10^{-7}.
}
\tag{22}
\]
The center lies on the excluded side of the primary threshold. Its reflected coefficient is not asserted to be a feasible physical bound.

## Derivative cover and root

For an explicit upper derivative bound, direct differentiation of every theta factor gives
\[
D\mathcal B_t\le\frac{13}{25}\mathcal B_t.
\tag{23}
\]
Indeed its ratio to the first-factor lower bound is at most
\[
\frac{(1+r)^2}{2(1-r)^2}
\sum_{j\ {\rm odd}}j^3r^{j-1}<\frac{13}{25}
\qquad(r\le1/140).
\]
The odd sum is the exact rational function
\([S_3(r)-8S_3(r^2)]/r\), and the final comparison is rational at \(r=1/140\). Combining (23) with \(|DK|<(2/25)K_m\), \(K\ge(24/25)K_m\), and \(n/c<205/84\) yields
\[
\frac{271}{700}c<W<\frac{109}{175}c.
\tag{24}
\]

For the cost itself, use the complete-background estimates
\[
\frac6{25}A\sqrt m\le c\le
\frac{26}{25}\frac r{(1-r)^2}
\frac{1+6r^2+r^4}{(1-r^2)^3}\sqrt m
\left[\frac14+\frac{m}{32(1-m)}\right].
\tag{25}
\]
The calibrated interval \(.305<m<.315\) and the physical mass bound \(n<1/1500\) apply throughout the fixed cover. Evaluate the scalar functions on the single interval \(I\). Their derivatives are computed from
\[
K'(u)=\frac{E(u)}{2u(1-u)}-\frac{K(u)}{2u},
\]
with no finite differences. Equations (10), (24), and (25) give the directed uniform cover
\[
\boxed{
0.2177716756447<\mathscr F'(v)<0.2355914210364
\qquad(v\in I).
}
\tag{26}
\]

Write the enclosures in (22) and (26) as \(f_-<\mathscr F(v_c)<f_+\) and \(d_-<\mathscr F'<d_+\). The mean value theorem gives
\[
v_c-\frac{f_+}{d_-}<v_*<v_c-\frac{f_-}{d_+}.
\tag{27}
\]
Both endpoints lie inside \(I\), so their opposite signs establish existence as well as localization. Strict monotonicity proves uniqueness. The actual unrounded enclosure is
\[
0.89718894163037339467<v_*<0.89718902219872183196.
\tag{28}
\]
Evaluating the decreasing function \(\mu(v)\) at these outward endpoints gives
\[
0.11631429479202342771<\mu_*<0.11631430572424390371.
\tag{29}
\]
The displayed decimal endpoints in (28)–(29) are rounded outward; the record retains their Arb enclosures.

## Physical approach and scope

The [uniform limit-transfer theorem](complete-theta-limit-transfer.md) applies throughout the local threshold box. Its contact mass is below \(1/1500\), and its uncut normalized density is below \(4/3\). For every fixed \(v<v_*\) sufficiently close to the root, take
\[
\rho=1-h,\qquad \varepsilon=h^3/100
\]
with a sufficiently small fixed \(h>0\), solve the complete equilibrium at \(p=\rho t\), and impose exact retained stationarity. The complete primary budget tends to \(\kappa b/c<2\), while the stationary cut loss is \(O(h^2)\) and the vacuum cut loss is \(O(h)\).

The remaining physical conditions have uniform margins:
\[
G_{\rm vacuum}<\frac{1033}{560}<1.85,
\qquad
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)>\frac{187}{14000}>\frac1{80},
\]
\[
\hbox{negative-primary scalar margin}>\frac1{10},
\qquad G_0(v)<\frac1{85}.
\tag{30}
\]
Finite positive approximation, the independent strength box, integer ceilings, the full primary half-line, and the complete eta-dressed vacuum transfer then proceed with all choices fixed before the large-charge limit. Letting \(v\uparrow v_*\) proves (2).

Thus the complete shape-mixture primary optimum has no remaining physical obstruction in this neighborhood under the accepted HMR premises. Equality need not be attained by a finite positive-width family. The result is a method optimum in closure and a universal upper bound, not a construction of spectra attaining \(\mu_*\).

## Execution record

The valid certificate uses 256-bit Arb arithmetic, exact rational infinite-series bounds, and one fixed-center primal–adjoint solve. It has status `PASS`, with all nine conditions true. Its source SHA-256 is `8c811a376e96c6c572276ee35a5f6e7afd1bfe86cc8ba3c2b18c40c0d42af033`.

There were two program invocations, not one. The first encoded the intended decimal center \(.89719\) as \(89719/10^6=.089719\), instead of \(89719/10^5\), and stopped before producing a certificate. Its [exact source](complete-theta-threshold-input-error.py) and [error record](complete-theta-threshold-input-error.json) are preserved. The denominator was corrected and the announced-domain check moved before the solve. The second invocation evaluated the original intended center once and passed. The arc, derivative cover, truncation orders, and mathematical design were unchanged; this was an input correction, not a parameter retune or a feasibility search.
