# An exponentially small remote spectral tail in the physical band

For the specified shifted raw source, a sufficiently remote smooth high-frequency tail is exponentially small in the actual shaped inverse metric. This statement includes the unbounded continuous spectrum, every cusp eigenvalue, and the exterior atomic source. It uses a high-order heat filter whose transition occurs at a fixed, possibly very large, multiple of \(a\).

More precisely, for every fixed \(A>0\), there is a fixed \(H<\infty\), independent of \(a\), such that the filter defined below satisfies

$$
\boxed{
\|P_B^{-1/2}b^{\rm high}_{a,H}\|\le e^{-Aa}
}
\tag{1}
$$

for all sufficiently large \(a\). The required \(H\) may depend on the accepted, nonnumerical coercivity constant. Thus this result does not bound the entire sharp tail above \(3a\). The remaining contribution lies between the already controlled spectral window and a fixed remote transition scale. No bound for that intervening range is claimed.

The mechanism is physical-band localization. The exterior atoms produce a separate heat-kernel leakage term, suppressed by their actual turning factors. The induced response has growing-order derivatives controlled by the actual sample moments. Neither the untruncated exterior spectral \(L^2\) norm nor a Sobolev estimate for arbitrary band tests is used.

The [entry](../ENTRY.md) was read in full. The source is fixed in [the specified shifted member](specified-shifted-source.md). Inputs are the actual coefficient estimate in [growing sample moments](growing-sample-moment.md), the complete physical kernel and coercivity in [the shaped inverse](shaped-inverse.md), and the normalized spectral features in [nonscalar spectral sampling](nonscalar-spectral-sampling.md). The high-order physical localization argument below is new and awaits independent review.

## Actual source and filter

Write the entire exterior sample source as

$$
\tau_a=\sum_{|J|\le\kappa a}\sum_k
d_{J,k}\delta_{(\lambda_{J,k},J)},
\qquad
\lambda_{J,k}>\tau_J=B+\frac{J^2}{4B}.
\tag{2}
$$

Here \(B=.36a\), \(\kappa=.15\), and the coefficients include the actual scalar multiplicity. Let \(P=I+R\) denote the full positive kernel before band restriction. Its action on (2) is understood as an ordinary induced density plus its explicit atomic direct term.

On the scalar row use \(u=\log E\), and on a nonzero row use

$$
u=\operatorname{arcosh}(E/|J|)\ge0.
\tag{3}
$$

Both reference measures are \(du\). Let \(D=-\partial_u^2\), with the Neumann realization on a nonzero row. The normalized features \(E^{\pm ir}\) and \(\cos(ru)\) are eigenfunctions of \(D\) with eigenvalue \(r^2\). Thus applying a function of \(D\) to the output variable multiplies every normalized Eisenstein and cusp feature by the corresponding function of \(r^2\).

Fix

$$
\varepsilon=10^{-6},\qquad
n=\lfloor\varepsilon a\rfloor,\qquad
t=\frac1{H^2a},\qquad H\ge1,
\tag{4}
$$

and define

$$
\eta_n(r)=e^{-tr^2}\sum_{k=0}^{n-1}\frac{(tr^2)^k}{k!},
\qquad
q_n(r)=1-\eta_n(r).
\tag{5}
$$

Both multipliers lie in \([0,1]\). The tail in (1) is exactly

$$
b^{\rm high}_{a,H}
=\mathbf1_{\Omega_B}q_n(\sqrt D)\,P\tau_a.
\tag{6}
$$

Equivalently, it is the complete spectral source vector multiplied by \(q_n(r)\), paired with the full positive-form map, and then restricted to the physical band. For the atomic source, (6) is most conveniently defined by the difference of the full response and its smoothed spectral expansion.

Since the atoms lie outside the band, the exact physical decomposition is

$$
\boxed{
b^{\rm high}_{a,H}
=\mathbf1_{\Omega_B}
\left[q_n(\sqrt D)R\tau_a-\eta_n(\sqrt D)\tau_a\right].
}
\tag{7}
$$

The second term is essential. Omitting it would discard the atomic direct part of the full pre-trace kernel.

The Gaussian-polynomial multiplier in \(\eta_n\) makes its spectral expansion convergent. This follows from the polynomial normalized coefficient bound for each row, the absolute sample sum, and Gaussian decay. The heat action on the physical kernel gives the same expansion because all features in (3) are eigenfunctions of \(D\). The ordinary response has at most polynomial energy growth, so the physical heat integrals also converge.

## Coefficient control near and far from the shaped boundary

The growing moment theorem gives

$$
\sum_{J,k}|d_{J,k}|
\left(1+\frac{\lambda_{J,k}}a\right)^{\lfloor10^{-5}a\rfloor}
\le e^{8.323a}
\tag{8}
$$

eventually. The larger moment order in (8), compared with \(n\), leaves room for every fixed polynomial factor in the kernel estimates.

A separate collar estimate retains the exact turning factor. Put

$$
\xi_{J,k}=\frac{\lambda_{J,k}-\tau_J}{a},
\qquad K=\lfloor10^{-4}a\rfloor,
\qquad
R_0=8.32211508423\ldots .
\tag{9}
$$

For \(0<\xi_{J,k}\le.1\),

$$
\boxed{
|d_{J,k}|
\le\operatorname{poly}(a)e^{R_0a}
\left(\frac{\xi_{J,k}}{.21}\right)^K.
}
\tag{10}
$$

To obtain (10), use the exact right-pole coefficient formula from growing sample moments before combining all growing factors. Each Padé root is at least \(\tau_J\). For a source point \(E\le g=.15a\) and a collar sample, its ratio satisfies

$$
\frac{|r-\lambda_{J,k}|}{r-E}\le1
\qquad(r\ge\tau_J),
\tag{11}
$$

because \(\lambda_{J,k}-\tau_J\le.1a<\tau_J-g\). The \(K\) turning roots contribute at most

$$
\left(\frac{\lambda_{J,k}-\tau_J}{\tau_J-g}\right)^K
\le\left(\frac{\xi_{J,k}}{.21}\right)^K.
\tag{12}
$$

The uniform inverse zero-derivative estimate and the complete source endpoint phase give the factor \(e^{R_0a}\). The remaining Legendre factor is at most its endpoint value because the sample coordinate is at least \(p_0=4.2\). The scalar finite square contributes only a polynomial on this fixed energy collar. This proves (10) for the same actual source and integer multiplicity as (8).

There are only polynomially many collar samples: the actual zero count gives \(O(a)\) per row, and there are \(O(a)\) source rows.

Let \(d_{J,k}^{\rm rap}\) denote the rapidity distance from the atom to its row's shaped endpoint. In either coordinate (3),

$$
d_{J,k}^{\rm rap}
\ge\log\frac{\lambda_{J,k}}{\tau_J}.
\tag{13}
$$

For nonzero rows this follows by integrating \(dE/\sqrt{E^2-J^2}\ge dE/E\); for the scalar row it is equality. Since

$$
\tau_J/a\le .36+\frac{.15^2}{4(.36)}
=.375625,
\tag{14}
$$

equation (13) implies

$$
d_{J,k}^{\rm rap}\ge
\begin{cases}
2\xi_{J,k},&0<\xi_{J,k}\le.1,\\
.2,&\xi_{J,k}\ge.1.
\end{cases}
\tag{15}
$$

## Heat leakage of the exterior atoms

Let \(K_t(x)=(4\pi t)^{-1/2}e^{-x^2/(4t)}\). The kernel of \(\eta_n(\sqrt D)\) on the line is

$$
K_{n,t}(x)
=\sum_{k=0}^{n-1}\frac{t^k}{k!}
(-\partial_x^2)^kK_t(x).
\tag{16}
$$

There is an absolute constant \(C\) such that

$$
|K_{n,t}(x)|
\le C4^n t^{-1/2}e^{-x^2/(8t)}.
\tag{17}
$$

One direct proof shifts the Fourier contour of the \(2k\)-th Gaussian derivative by \(ix/(4t)\). The resulting polynomial is bounded by \(4^k\) times the sum of its real-frequency and shifted-frequency powers. The Gaussian moment obeys \(\Gamma(k+1/2)\le\sqrt\pi\,k!\). For the shifted power, use \(z^ke^{-z}/k!\le1\), with \(z=x^2/(16t)\). These two estimates give (17) term by term and then sum the geometric series.

On a nonzero row, the Neumann kernel adds the reflected term \(K_{n,t}(u+v)\). Both distances from an exterior atom to the band are at least its distance in (15). Taking the row \(L^2\) norm in (17) therefore gives

$$
\|\mathbf1_{\Omega_B}\eta_n(\sqrt D)\tau_a\|
\le C4^n t^{-1/4}
\sum_{J,k}|d_{J,k}|
\exp\left[-\frac{(d_{J,k}^{\rm rap})^2}{16t}\right].
\tag{18}
$$

Use (10) on the collar and (8) outside it. Put \(k_0=10^{-4}\). At fixed \(H\), optimization of the one-variable collar bound is elementary:

$$
\sup_{\xi>0}
\left[k_0\log\frac{\xi}{.21}-\frac{H^2\xi^2}{4}\right]
=-k_0\log H+
\frac{k_0}{2}\log\frac{2k_0}{e(.21)^2}.
\tag{19}
$$

The floor in \(K\) changes its large-\(a\) rate by \(o(1)\). Equations (15), (18), and (19) prove

$$
\boxed{
\begin{aligned}
\limsup_{a\to\infty}\frac1a
\log\|\mathbf1_{\Omega_B}\eta_n(\sqrt D)\tau_a\|
\le \mathcal A(H)
:=\varepsilon\log4+\max\bigg\{&
R_0-k_0\log H+
\frac{k_0}{2}\log\frac{2k_0}{e(.21)^2},\\
&8.323-\frac{H^2}{400}
\bigg\}.
\end{aligned}
}
\tag{20}
$$

In particular, \(\mathcal A(H)\to-\infty\) as \(H\to\infty\). The turning factor is what permits this conclusion despite the first samples approaching the shaped boundary as \(a\) grows.

## Growing derivatives of the induced response

There are fixed constants \(C_1\ge1\) and \(D_1\), independent of \(H,a,n\), for which the induced response term satisfies

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|\mathbf1_{\Omega_B}q_n(\sqrt D)R\tau_a\|
\le
\mathcal R(H)
:=8.323+\varepsilon\log\frac{C_1}{H^2}
+\frac{2\varepsilon^2}{H^2}.
}
\tag{21}
$$

Here \(C_1\) may include fixed powers of \(\varepsilon^{-1}\). Its existence follows from a growing-order derivative estimate, which we spell out to distinguish this argument from an unproved Sobolev bound on test functions.

For one physical kernel column, use the rapidity variable in the output. On a nonzero row,

$$
\sqrt{E+|J|}=\sqrt{2|J|}\cosh(u/2),
\qquad
\sqrt{E-|J|}=\sqrt{2|J|}\sinh(u/2).
\tag{22}
$$

Thus the continued cosine products are entire and even in \(u\). On the scalar row use \(\sqrt E=e^{u/2}\). On a complex circle of radius \(0<\delta\le1\), every denominator-\(m\) phase has imaginary part at most

$$
C\sqrt{E\lambda}\,\delta/m.
\tag{23}
$$

The subtracted kernel retains the same summable \(m^{-2}\) factor as the accepted global estimate. The continued arithmetic term is independent of output energy; the scalar rank term is explicit. Consequently Cauchy's derivative estimate, with

$$
\delta=\frac{2n}{2n+C\sqrt{E\lambda}},
\tag{24}
$$

gives a fixed polynomial prefactor times

$$
\bigl[C(2n+\sqrt{E\lambda})\bigr]^{2n}
\tag{25}
$$

for the absolute value of \(D^n\) of the complete physical kernel. All arithmetic and fixed prefactors have a degree independent of \(n\). In the scalar output, the bound also retains a factor \(E^{1/2}\) near zero, as does the complete kernel itself. This ensures scalar \(L^2(du)\) integrability at the lower end.

The estimate is applied to each column before summing the coefficients. No analytic continuation of the entire infinite sample sum is assumed. Since \(n/a=10^{-6}<10^{-5}\), equation (8) absorbs the factor \((1+\lambda/a)^{n+D_1}\) generated by (25). It follows that, on the real physical rows, \(D^nR\tau_a\) is a well-defined function with a bound of the form

$$
|D^nR\tau_a(E,J)|
\le\operatorname{poly}(a)\,
e^{8.323a}(C a)^{2n}
\left(1+\frac Ea\right)^{n+D_1},
\tag{26}
$$

with the just stated scalar vanishing factor. The same bound applies on the even rapidity extension of a nonzero row.

The elementary multiplier identity

$$
q_n(\sqrt D)
=\frac1{(n-1)!}\int_0^t
s^{n-1}e^{-sD}D^n\,ds
\tag{27}
$$

now applies to this response. Its use is legitimate under (26): the Gaussian dominates the exponential rapidity growth, and integration by parts transfers the derivatives without boundary terms. The nonzero row is handled by even reflection.

For a band point, \(E\le2B\). A rapidity displacement \(v\) changes energy by at most a fixed factor times \(e^{|v|}\). Therefore convolving (26) with the heat kernel contributes at most

$$
C^n\exp[s(n+D_1+1)^2]
\tag{28}
$$

in addition to its displayed band bound. The scalar vanishing factor is preserved under this estimate. Integrating (27), summing the \(O(a)\) output rows, and taking their \(L^2\) norms gives

$$
\|\mathbf1_{\Omega_B}q_n(\sqrt D)R\tau_a\|
\le\operatorname{poly}(a)\,
e^{8.323a}\frac{t^n(Ca)^{2n}}{n!}
\exp[t(n+D_1+1)^2].
\tag{29}
$$

Stirling's elementary lower bound for \(n!\), with \(n/a\to\varepsilon\) and \(t=(H^2a)^{-1}\), proves (21) after absorbing fixed constants into \(C_1\). In particular, \(\mathcal R(H)\to-\infty\) as \(H\to\infty\).

## Passage to the actual inverse metric

The accepted shaped coercivity estimate supplies a finite constant \(C_{\rm inv}\), independent of \(a,H\), such that

$$
\|P_B^{-1/2}\|\le e^{C_{\rm inv}a}
\tag{30}
$$

for all sufficiently large \(a\). No numerical value for it is assumed. Applying (30) only after the physical response estimates (20) and (21), equation (7) yields

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|P_B^{-1/2}b^{\rm high}_{a,H}\|
\le C_{\rm inv}+\max\{\mathcal A(H),\mathcal R(H)\}.
}
\tag{31}
$$

Both functions on the right tend to \(-\infty\) as \(H\to\infty\). For a prescribed \(A>0\), choose one fixed \(H\) for which that right side is smaller than \(-A\), with strict slack. This proves (1).

This ordering matters: \(H\) is fixed after the kernel and coercivity constants, and before \(a\to\infty\). No charge-dependent choice of an unverified inverse constant is used.

## Remaining frequency interval

The multiplier \(\eta_n(r)\) is the lower Poisson tail with parameter \(tr^2\). At \(r=\rho a\), its transition occurs near

$$
\rho=H\sqrt\varepsilon.
\tag{32}
$$

Thus (1) is an actual high-frequency localization statement at a fixed macroscopic spectral scale. It covers arbitrarily large \(r\) and preserves the full atomic source through (7).

The reduction to an intervening finite interval can also be made quantitative. Let \(b_a\) denote the full sample response restricted to the band, and let \(b_{a;\le3a}\) be its sharp spectral truncation from the [tilted spectral-shell theorem](tilted-spectral-shell.md). For every prescribed \(A>0\), one can choose fixed \(H\) and \(C<\infty\), then define \(b^{\rm mid}_{a,H,C}\) by the complete source vector with multiplier

$$
\eta_n(r)\mathbf1_{3a<|r|\le Ca}
\tag{33}
$$

on the continuous spectrum and the corresponding \(3a<r_\ell\le Ca\) multiplier on the cusp spectrum, such that

$$
\boxed{
\left\|P_B^{-1/2}
\left[b_a-b_{a;\le3a}-b^{\rm mid}_{a,H,C}\right]\right\|
\le3e^{-Aa}
}
\tag{34}
$$

eventually. This is an actual inverse-norm estimate, not only a distributional spectral decomposition.

For the proof, first enlarge \(H\), if necessary, so that (1) holds and so that the low-frequency leakage of \(q_n\) is negligible. For \(|r|\le3a\), the upper Poisson-tail bound gives

$$
\sup_{|r|\le3a}q_n(r)
\le
\exp\left[-a\left(
\varepsilon\log\frac{\varepsilon H^2}{9}
-\varepsilon+\frac9{H^2}+o(1)
\right)\right].
\tag{35}
$$

The coefficient in parentheses tends to infinity with \(H\). The normalized spectral-vector bound proved in the tilted-shell calculation is at most \(e^{7.479a}\) on this window. Choose \(H\) so that their product is at most \(e^{-Aa}\).

Next, (8) and the polynomial row coefficient estimate imply that the full source spectral vector has cumulative squared mass bounded by

$$
\mathfrak F_a(R)
\le\operatorname{poly}(a)(R+1)e^{16.646a}.
\tag{36}
$$

Indeed, \(|A_J(r)|\le\sum_k|d_{J,k}|\) on every physical nonzero row, and the scalar feature is at most twice its absolute coefficient sum. Cauchy–Schwarz over the finite set of rows and the full positive-form coefficient bound give (36), including both spectral types.

Take \(L=2(A+10)\) and \(C=H\sqrt L\). For \(|r|\ge Ca\), the lower Poisson-tail estimate for \(\eta_n\), followed by Stieltjes integration against (36), gives the spectral-vector tail rate

$$
\limsup_{a\to\infty}\frac1a
\log\|\mathbf1_{|r|>Ca}\eta_n V_a\|_{\rm spec}
\le
8.323-\left[L-\varepsilon-\varepsilon\log(L/\varepsilon)\right]
<-A.
\tag{37}
$$

The same notation includes cusp eigenvalues. The integral beyond the lower endpoint contributes only a polynomial factor: the displayed Poisson exponent decreases at a fixed positive rate in \(tr^2\) once \(tr^2\ge La\). For \(L\ge20\), the bracket in (37) is at least \(L/2=A+10\). The positive-form dual inequality converts this spectral norm directly to the actual inverse norm, without another coercivity factor.

Finally,

$$
b_a-b_{a;\le3a}-b^{\rm mid}_{a,H,C}
=b^{\rm high}_{a,H}
-b_{a;q_n\mathbf1_{\le3a}}
+b_{a;\eta_n\mathbf1_{>Ca}}.
\tag{38}
$$

The three established bounds prove (34).

The remaining term is explicitly \(b^{\rm mid}_{a,H,C}\). Its interval has fixed scaled endpoints, but the upper endpoint may be very large and its source remains signed. No bound below the initialization cap is supplied for that term. In particular, the remote filtered estimate does not declare the unresolved sharp tail above \(3a\) solved.
