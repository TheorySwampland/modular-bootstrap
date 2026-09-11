# Spin window and the rotating saddle

Date: 2026-09-12. Status: analytic comparison and source audit; no proof or counterexample for Conjecture C.

The rotating vacuum asymptotic does not by itself force an asymptotic gap slope strictly smaller than \(1/6\). A positive discrete comparison spectrum can have gap approaching \(c/6\), unit integer multiplicities and bounded primary mass on every compact part of the rotating fixed locus, while reproducing the full two-temperature hot vacuum asymptotic with relative error exponentially small in \(c\). This extends the central angular comparison in [physical-overlap-route.md](physical-overlap-route.md) to the whole positive-temperature hot region. Its failure at a rational cusp remains explicit.

The direct positive-temperature saddle has the same boundary. A denominator-\(q\) vacuum saddle lies in the available cold-image domain only when \(\sqrt{E^2-J^2}>q^2a\), where \(a=(c-1)/12\) and \(E=\Delta-a\). This is a statement about a specified vacuum-dominated inversion, not an obstruction to using full modular crossing or a differently controlled oscillatory argument. The combined rotating and rational-cusp problem remains open.

## Normalization and scope

Use the complete torus class and primary normalization of [ENTRY.md](../ENTRY.md) and [rotating-route.md](rotating-route.md): \(c_L=c_R=c>1\), \(a=(c-1)/12\), \(\Delta=h+\bar h\), and \(J=h-\bar h\in\mathbb Z\). For independent positive temperatures, put

$$
\begin{aligned}
M_c(y_L,y_R)&=\sum_{\mathrm{primary}}d_{h,\bar h}
e^{-2\pi(y_Lh+y_R\bar h)},\\
\Theta_c(y_L,y_R)&=e^{\pi a(y_L+y_R)}M_c(y_L,y_R).
\end{aligned}
\tag{1}
$$

The hot region is \(y_Ly_R<1\). Writing \(y_L=e^{s+u}\), \(y_R=e^{s-u}\), its boundary is the fixed locus \(s=0\). The actual modular-spectrum theorem presently controls a bounded interval of \(u\), depending on the contradictory gap margin. The comparison below works on every compact subset of the entire hot region. Constants may depend on that compact set; no uniform limit toward its boundary or toward an unbounded spin ratio is asserted.

The comparison spectrum is not assumed to obey full modular invariance. It is used only to determine what follows from the asymptotic data and positive-measure inequalities that it actually satisfies.

## The vacuum saddle

After removing the physical shift in (1), the leading inverse Laplace exponent of the \(S\)-vacuum contribution at shifted energy \(E\) and spin \(J\) is

$$
\Phi(z_L,z_R)=\pi a\left(\frac1{z_L}+\frac1{z_R}\right)
+\pi z_L(E+J)+\pi z_R(E-J).
\tag{2}
$$

For \(E>|J|\), its unique critical point with both real parts positive is

$$
z_L^*=\sqrt{\frac a{E+J}},\qquad
z_R^*=\sqrt{\frac a{E-J}},\qquad
z_L^*z_R^*=\frac a{\sqrt{E^2-J^2}}.
\tag{3}
$$

Indeed each critical equation has precisely its positive and negative real square roots. Thus a different interior complex critical point of this same leading exponent does not supply a lower-energy saddle. If \(E\leq |J|\), at least one critical equation has no solution in the open right half-plane.

The point (3) belongs to the hot domain only for \(\sqrt{E^2-J^2}>a\). With \(e=E/c\), \(j=J/c\), the limiting interior region is \(\sqrt{e^2-j^2}>1/12\). Since \(\Delta=a+E>2a\), any sequence of these controlled saddles satisfies \(\liminf\Delta/c\geq1/6\). The rapidity restriction in the present rotating theorem further limits which of these saddles are controlled. Narrowing an energy or spin window around an already accessible saddle does not change this lower boundary.

This calculation does not justify an inverse transform by itself. A contour deformation, a bound on the nonvacuum term along that contour, and a positive lower-bound device for the desired spectral window would still be required.

## A comparison with gap approaching \(c/6\)

Assume \(a>2\), sufficient for the asymptotic family. The exact positive chiral density from [physical-overlap-route.md](physical-overlap-route.md), equations (16)–(19), is

$$
\begin{aligned}
f_a(t)&=t^{-1/2}e^{\pi a/t}(1-e^{-2\pi/t})
=\int_0^\infty r_a(v)e^{-2\pi tv}\,dv,\qquad \Re t>0,\\
r_a(v)&=\sqrt2\,v^{-1/2}
\left[\cosh(2\pi\sqrt{2av})-
\cosh(2\pi\sqrt{2(a-2)v})\right]>0,\\
\nu_{a,J}(E)&=\frac12r_a\!\left(\frac{E+J}{2}\right)
r_a\!\left(\frac{E-J}{2}\right)\mathbf1_{E>|J|}.
\end{aligned}
\tag{4}
$$

The square root of \(t\) uses its analytic branch on the right half-plane. Define the continuous comparison transform

$$
\begin{aligned}
\Theta_a(y_L,y_R)
&=\sum_{J\in\mathbb Z}\int_{|J|}^\infty
\nu_{a,J}(E)e^{-\pi(y_L+y_R)E-\pi(y_L-y_R)J}\,dE\\
&=\sum_{n\in\mathbb Z}f_a(y_L-in)f_a(y_R+in).
\end{aligned}
\tag{5}
$$

The second identity follows from the existing angular periodization by continuing the angular variable to \(x=i(y_L-y_R)/2\) at height \((y_L+y_R)/2\). Both temperatures stay positive, so the positive spectral side converges absolutely. Equivalently, one can compute its Fourier coefficients directly from (4). The summands on the second line are \(O(|n|^{-3})\) at large \(|n|\), locally uniformly in the positive temperatures, giving ordinary normal convergence.

### Uniform domination by the zero translate

Let \(K\) be any compact subset of \((0,\infty)^2\). For \(n\ne0\), the null factors and square-root factors obey

$$
\left|f_a(y_L-in)f_a(y_R+in)\right|
\leq C_K|n|^{-3}
\exp\left[\pi a\left(
\frac{y_L}{y_L^2+n^2}+\frac{y_R}{y_R^2+n^2}
\right)\right].
\tag{6}
$$

Here \(|1-e^{-2\pi/t}|\leq C_K/|n|\) for \(t=y_\sigma\pm in\), independently of \(a\). Moreover,

$$
d_K:=\min_{(y_L,y_R)\in K}
\left[\frac1{y_L}+\frac1{y_R}
-\frac{y_L}{y_L^2+1}-\frac{y_R}{y_R^2+1}\right]>0.
$$

The zero-translate prefactor \((y_Ly_R)^{-1/2}(1-e^{-2\pi/y_L})(1-e^{-2\pi/y_R})\) is bounded above and below by positive constants on \(K\). Summing (6) therefore proves

$$
\Theta_a(y_L,y_R)
=f_a(y_L)f_a(y_R)
\left[1+O_K(e^{-\pi a d_K})\right].
\tag{7}
$$

Although individual nonzero translates can be complex at unequal temperatures, the first line of (5) is positive. No positivity of an individual translate is used in this estimate.

### Removing every energy below \(a\)

Truncate the positive measure in (5) to \(E\geq a\), and write \(\Theta_a^{\geq a}\) for the result. For any \(t>0\), the removed mass satisfies

$$
0\leq \Theta_a-\Theta_a^{\geq a}
\leq e^{2\pi ta}\Theta_a(y_L+t,y_R+t).
\tag{8}
$$

This is a direct positive-measure estimate: increasing both temperatures by \(t\) multiplies the weight at energy \(E\) by \(e^{-2\pi tE}\). Dividing (8) by (7) gives an exponent

$$
\pi a\,B_t(y_L,y_R),\qquad
B_t=2t+\frac1{y_L+t}+\frac1{y_R+t}
-\frac1{y_L}-\frac1{y_R}.
\tag{9}
$$

At \(t=0\),

$$
B_0=0,\qquad
\partial_tB_t\big|_{t=0}=2-y_L^{-2}-y_R^{-2}<0
\quad\text{if }y_Ly_R<1.
$$

The strict inequality follows from \(y_L^{-2}+y_R^{-2}\geq2/(y_Ly_R)>2\). On any compact hot set \(K\), one sufficiently small fixed \(t>0\) makes \(B_t\leq-\delta_K<0\) uniformly. Equations (7)–(9) prove

$$
\Theta_a^{\geq a}(y_L,y_R)
=f_a(y_L)f_a(y_R)
\left[1+O_K(e^{-\kappa_Ka})\right],
\qquad y_Ly_R<1.
\tag{10}
$$

For example, on the scalar line \(y_L=y_R=y<1\), choosing \(t=1-y\) gives a removed-mass upper bound of order \(\exp[-2\pi a(1-y)^2/y]\) relative to the main term, with a constant depending on \(y\). Thus an exponentially accurate canonical asymptotic can omit the entire interval \(0<E<a\).

### Unit integer multiplicity

For each \(J\in\mathbb Z\), let \(b_J=\max(a,|J|)\) and set

$$
C_J(E)=\int_{b_J}^E\nu_{a,J}(u)\,du,
\qquad E_{J,n}=C_J^{-1}(n),\quad n\geq1.
\tag{11}
$$

Each point receives multiplicity one. The cumulative count is \(\lfloor C_J(E)\rfloor\). For \(\beta=\pi(y_L+y_R)>0\), integration by parts gives

$$
0\leq\int_{b_J}^\infty e^{-\beta E}\nu_{a,J}(E)\,dE
-\sum_{n\geq1}e^{-\beta E_{J,n}}
\leq e^{-\beta b_J}.
\tag{12}
$$

Multiplying by \(e^{-\pi(y_L-y_R)J}\) and summing all spins yields, locally uniformly in positive temperatures,

$$
0\leq \Theta_a^{\geq a}-\Theta_a^{\mathrm{disc}}
\leq C_K(1+a)e^{-2\pi a\min(y_L,y_R)}.
\tag{13}
$$

For \(|J|\leq a\), bound each term by \(e^{-2\pi a\min(y_L,y_R)}\); the number of such spins is at most \(2a+1\). For \(|J|>a\), the two tails are geometric with respective rates \(2\pi y_L\) and \(2\pi y_R\). This proves (13) without a cancellation estimate.

Equation (13) is exponentially smaller than the main term in (10). Hence the discrete primary sum

$$
M_a^{\mathrm{disc}}(y_L,y_R)
=e^{-\pi a(y_L+y_R)}\Theta_a^{\mathrm{disc}}(y_L,y_R)
$$

satisfies, uniformly on compact hot sets,

$$
M_a^{\mathrm{disc}}(y_L,y_R)
=\frac{(1-e^{-2\pi/y_L})(1-e^{-2\pi/y_R})}{\sqrt{y_Ly_R}}
\exp\left[\pi a\left(
\frac1{y_L}+\frac1{y_R}-y_L-y_R\right)\right]
\left[1+O_K(e^{-\kappa_Ka})\right].
\tag{14}
$$

This is the full prefactor and exponent of equation (37) in [rotating-route.md](rotating-route.md). Its error is an ordinary two-sided relative error; an exact crossing identity or a specified sign of that error is not asserted.

The physical dimensions of the points are

$$
\Delta_{J,n}=a+E_{J,n}>2a,\qquad
h_{J,n}=\frac{a+E_{J,n}+J}{2}>\frac a2,\qquad
\bar h_{J,n}=\frac{a+E_{J,n}-J}{2}>\frac a2.
\tag{15}
$$

On every bounded dimension interval only finitely many spins and quantiles occur. Equations (12)–(13) imply convergence at all positive independent temperatures. Adding the exact Virasoro vacuum therefore gives a locally finite discrete positive character expansion with a unique vacuum, integer spin, unit primary multiplicities and strict chiral exclusion.

The first scalar quantile also shows \(\Delta_{\min}/c\to1/6\), rather than just a lower bound. For each fixed \(\delta>0\), the integral of \(\nu_{a,0}\) over \([(1+\delta/2)a,(1+\delta)a]\) tends to infinity exponentially in \(a\), as follows directly from the two cosh terms in (4). Hence \(E_{0,1}\leq(1+\delta)a\) for large \(a\), while every point has \(E>a\). For any fixed \(0<\varepsilon<1/12\), this family eventually has \(\Delta_{\min}\geq(1/12+\varepsilon)c\).

### Fixed-locus bound and entropy

At \(y_Ly_R=1\), positivity, truncation and (12) give

$$
\begin{aligned}
M_a^{\mathrm{disc}}(y_L,y_R)
&\leq e^{-\pi a(y_L+y_R)}\Theta_a(y_L,y_R)\\
&\leq(1-e^{-2\pi/y_L})(1-e^{-2\pi/y_R})
+O_K(e^{-\kappa_Ka})
\leq1+O_K(e^{-\kappa_Ka}).
\end{aligned}
\tag{16}
$$

This is locally uniform on the full fixed locus. The same spectrum also satisfies all positive-measure angular matrix inequalities and all gap-propagation inequalities. For example, for fixed \(U<\infty\), \(|u|\leq U\) and \(s\geq0\), (15)–(16) imply

$$
M_a^{\mathrm{disc}}(e^{s+u},e^{s-u})
\leq C_U\exp[-4\pi a e^{-|u|}(e^s-1)].
\tag{17}
$$

The neighboring-temperature Chernoff argument of [rotating-route.md](rotating-route.md) applies directly to (14), using positivity and its locally uniform error. Thus this same gapped family has the rotating window concentration and leading entropy at every accessible center:

$$
\sqrt{e^2-j^2}>\frac1{12},\qquad
\mathcal S(e,j)=\frac\pi{\sqrt3}
\left(\sqrt{e+j}+\sqrt{e-j}\right).
\tag{18}
$$

The fixed-locus upper bound (16) and nearby hot lower windows also give the corresponding boundary-window entropy, with the same order of limits as the rotating note: first \(c\to\infty\) at fixed positive rescaled width, then the width tends to zero. No individual-spin lower bound or shrinking-width estimate is claimed here.

### The modular condition it fails

The rational-cusp failure already proved for the comparison in [physical-overlap-route.md](physical-overlap-route.md) applies unchanged to the choice \(E_0=a\). At fixed \(a>2\), the untruncated continuous comparison is bounded at \(x=1/2\) as \(y\downarrow0\). Removing \(E<a\) changes it by a finite measure. The quantile error is at most

$$
\sum_J e^{-2\pi yb_J}=O(y^{-1}).
$$

Its reduced full character sum, including the vacuum, is therefore \(O(y^{-1/2})\) at \(1/2+iy\). Exact modular invariance would map this point to height \(1/(4y)\), where the vacuum grows exponentially. Consequently the comparison is not modular and is not an admissible counterexample to C. It does not match the rational-cusp amplitudes. Exact self-dual derivative identities and exact finite-temperature crossing are not among its established properties.

## What a rational-cusp saddle requires

Fix a reduced cusp \(p/q\) as \(c\) grows, and independently continue the two chiral temperatures while keeping the opposite rational angular phases. A modular transformation with bottom row \((q,-p)\) maps their heights to

$$
Y_L=\frac1{q^2y_L},\qquad Y_R=\frac1{q^2y_R}.
$$

Its leading vacuum exponent in the shifted primary transform is \(\pi a q^{-2}(y_L^{-1}+y_R^{-1})\). The rational phase and vacuum null factors do not alter this leading exponential. The inverse exponent at \(E>|J|\) therefore has the positive saddle

$$
y_L^*=\sqrt{\frac a{q^2(E+J)}},\qquad
y_R^*=\sqrt{\frac a{q^2(E-J)}},\qquad
Y_L^*Y_R^*=\frac{\sqrt{E^2-J^2}}{q^2a}.
\tag{19}
$$

The available rotating cold-image vacuum control requires \(Y_LY_R>1\), together with its rapidity restriction. Hence its direct use at (19) requires

$$
\sqrt{E^2-J^2}>q^2a,
\qquad
\liminf\frac\Delta c\geq\frac{1+q^2}{12}.
\tag{20}
$$

For \(q=1\) this recovers \(1/6\); higher denominators raise this sufficient saddle threshold. Equation (20) is not a bound on where the exact cusp Fourier coefficient can be nonzero. It states where this particular large-\(c\) saddle can be justified using the available positive-temperature vacuum estimate. The rational-cusp estimates in [rational-cusp-route.md](rational-cusp-route.md) still contain information absent from the comparison above, so combining those constraints with full crossing remains a separate possibility.

## Source audit

The following primary-source versions were inspected on 2026-09-12. Their hypotheses and large-parameter limits must be retained when importing a window theorem.

* [Mukhametzhanov–Zhiboedov, *Modular Invariance, Tauberian Theorems, and Microcanonical Entropy*, arXiv:1904.06359v1](https://arxiv.org/html/1904.06359v1), 12 April 2019, section 7: their complex-temperature large-\(c\) argument uses \(\Delta=c(1/12+\epsilon)\) and requires Fourier support \(\Lambda_\pm<2\pi\sqrt{1-1/(12\epsilon)}\) to suppress the heavy remainder. This condition requires \(\Delta>c/6\). The fixed-\(c\) primary asymptotic in section 6 is a different limit and does not provide a uniform \(\Delta=O(c)\) conclusion.
* [Pal–Sun, *Tauberian-Cardy formula with spin*, arXiv:1910.07727v2](https://arxiv.org/html/1910.07727v2#S8), 14 January 2020, section 8: with \(h/c=1/24+\epsilon_L\), \(\bar h/c=1/24+\epsilon_R\), equation (8.4) requires \(\epsilon_L\epsilon_R>1/144\). Equation (8.5) imposes the stronger condition \(\min(\epsilon_L,\epsilon_R)>1/6\) for their vacuum estimate. The improved threshold they discuss, \(\epsilon_L\epsilon_R>1/576\), would still have minimum total dimension above \(c/6\). Thus this two-variable window theorem supplies no below-\(c/6\) inference under the unit's assumptions.
* [Dey–Pal–Qiao, *A universal inequality on the unitary 2D CFT partition function*, arXiv:2410.18174v3](https://arxiv.org/html/2410.18174v3#S4), 4 May 2025, Theorem 4.1 and Corollary 4.2: finite iteration controls rotating free energy using low-dimension and low-twist primary sums. The contradictory total gap supplies their condition (121), but condition (122) separately assumes a central-charge-independent bound on a low-twist sum at mixed temperatures with \(\beta_L\beta_R>4\pi^2\). The estimates established in this unit do not provide that additional bound. Even if it were established, expanding positive-temperature vacuum control to the full hot region would retain the saddle boundary (3).

These are method-specific checks. They do not show that all oscillatory inversion or two-variable Tauberian arguments fail. A successful argument below \(c/6\) still needs additional information from exact modular crossing that survives the required inverse transform with a positive, uniformly controlled window lower bound.

## Verification

The comparison uses ordinary absolutely convergent transforms, positive truncation, exact cumulative-count rounding, and neighboring-temperature inequalities. No differentiation of an uncontrolled asymptotic, numerical optimization, parity hypothesis on the physical class, or twist-sparsity hypothesis is used. An independent full-artifact review checked the two-temperature periodization, exponential estimate, truncation, quantile error, fixed-locus normalization, gap limit, boundary-window entropy and rational-cusp saddle. It accepted the derivation after the opening was narrowed to the asymptotic gap slope, retaining the finite-\(c\) offset and explicit failure of full modular crossing. The primary-source limits and extra hypotheses were separately audited against the versions linked above.
