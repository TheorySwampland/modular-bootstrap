# Spinning seed route

Date: 11 September 2026. This note tests regularized Poincaré completion by seeds with a small chiral weight but a large total dimension. Such seeds can subtract scalar density near the black hole threshold. Nevertheless, in the standard Keller–Maloney regularization, **no finite signed collection of seeds above that total threshold can cancel the vacuum scalar continuum on any open interval**. The statement holds for every \(c>1\), at arbitrary integer seed spins.

Consequently, a positive partition function obtained by a finite correction of this kind has scalar support arbitrarily close to \((c-1)/12\), and retains a nonzero continuous component. No counterexample to Conjecture C, including a complete positive continuous family with a fixed positive gap margin, is constructed. An infinite resummation that changes the analytic character of the scalar density remains outside the obstruction.

## Seed and regularization

Use

\[
\xi=\frac{c-1}{24},\qquad
a=2\xi,\qquad
E=H+\bar H-a,\qquad
J=H-\bar H\in\mathbb Z
\]

for a seed, and \(e=h+\bar h-a\), \(j=h-\bar h\) for a state in the completed spectrum. The seed is called censored if \(H<\xi\) or \(\bar H<\xi\). This is a condition on a chiral weight, not on \(H+\bar H\).

For example,

\[
0<H<\xi,\qquad
\bar H>a+\varepsilon c-H
\]

can be censored while having total dimension above \(a+\varepsilon c\). More precisely, the above-threshold censored regime is

\[
E>0,\qquad |J|>E,
\]

with strict physical weights equivalent to \(|J|<E+a\). Thus a total gap above \(a\) does not imply an empty censored sector.

The reduced primary partition function is \(F(\tau)=\sqrt y\,|\eta(\tau)|^2Z(\tau)\). For the seed \(y^{1/2}e^{-2\pi yE}e^{2\pi ixJ}\), use the analytic continuation to \(s=1/2\) of

\[
\mathcal P_{E,J}(\tau;s)
=
\sum_{\gamma\in\Gamma_\infty\backslash PSL(2,\mathbb Z)}
(\operatorname{Im}\gamma\tau)^s
e^{-2\pi E\operatorname{Im}\gamma\tau}
e^{2\pi iJ\operatorname{Re}\gamma\tau}.
\tag{1}
\]

The initial series converges for \(\operatorname{Re}s>1\). The regularization and scalar Fourier coefficients used here are those of [Keller–Maloney, arXiv:1407.6008v1, 22 July 2014, equations (38)–(39), (51), (72), and (76)](https://arxiv.org/pdf/1407.6008v1). In particular, this note is about that specified completion. Adding an independent modular function after the continuation changes the construction.

Separate the identity seed from the induced spectrum:

\[
\mathcal P_{E,J}(\tau;1/2)
=
\sqrt y\,e^{-2\pi yE}e^{2\pi ixJ}
+
\sqrt y\sum_{j\in\mathbb Z}e^{2\pi ijx}
\int_{|j|}^{\infty}
e^{-2\pi ye}\,d\mu_{E,J}(e,j).
\tag{2}
\]

The lower limit in (2) describes the support of the induced spectrum. The identity seed itself can lie outside this region. The scalar measure, including its threshold distribution, will suffice for the obstruction, so no positivity claim about an unevaluated nonzero-spin regularization is needed.

## Exact scalar formula

Let \(\sigma_p(n)=\sum_{d\mid n}d^p\), let \(T_m\) denote the Chebyshev polynomial of the first kind, and put

\[
c_m=\frac{2^{3m+1}\pi^{2m}}{(2m)!}.
\]

For \(J\neq0\), the induced scalar measure is

\[
d\mu_{E,J}(e,0)
=
2\sigma_0(|J|)\delta_0(de)
+r_{E,J}(e)\mathbf1_{e>0}\,de,
\]

where

\[
r_{E,J}(e)=
\sum_{m=1}^{\infty}
\frac{c_m}{\zeta(2m+1)}
\frac{\sigma_{2m}(|J|)}{|J|^m}
T_m\!\left(-\frac{E}{|J|}\right)e^{m-1}.
\tag{3}
\]

For \(J=0\), the corresponding formula is

\[
d\mu_{E,0}(e,0)
=-\delta_0(de)+r_{E,0}(e)\mathbf1_{e>0}\,de,
\]

\[
r_{E,0}(e)=
\sum_{m=1}^{\infty}
\frac{c_m}{\zeta(2m+1)}
2^{m-1}\zeta(2m)(-E)^m e^{m-1}.
\tag{4}
\]

The identity seed in (2) is not included in these formulas for the induced measure.

In particular, a positive-energy spinning seed has the exact threshold value

\[
\boxed{
r_{E,J}(0)=
-\frac{8\pi^2 E}{\zeta(3)}
\frac{\sigma_2(|J|)}{J^2}<0
\quad(E>0,\ J\neq0).
}
\tag{5}
\]

It can therefore subtract vacuum scalar density immediately above threshold. Nonnegative coefficients of the seed list do not imply nonnegative induced continuum coefficients.

There is a useful equivalent expression in the censored above-threshold regime \(0<E<K=|J|\). Let

\[
c_s(J)=\sum_{\substack{d\bmod s\\(d,s)=1}}
e^{2\pi iJd/s}
\]

be the Ramanujan sum. Then

\[
r_{E,J}(e)
=
\frac2e\sum_{s=1}^{\infty}\frac{c_s(J)}s
\left[
\cosh\!\left(\frac{2\pi}{s}\sqrt{(K-E)e}\right)
\cos\!\left(\frac{2\pi}{s}\sqrt{(K+E)e}\right)
-1
\right].
\tag{6}
\]

The factor multiplying the growing hyperbolic function is oscillatory. Equation (6) follows either by expanding (3), or from the scalar expression in [Li, arXiv:2604.14492v2, 22 August 2026, equation (6)](https://arxiv.org/html/2604.14492v2#S2), with \(e=2t\) and the density Jacobian \(r(e)=\tilde\rho(e/2)/2\). The Ramanujan Dirichlet identity needed for the expansion is \(\sum_s c_s(J)s^{-2m-1}=\sigma_{-2m}(|J|)/\zeta(2m+1)\).

All apparent square roots in (6) occur inside even entire functions, so there is no branch ambiguity in the product.

## Analyticity

**Lemma 1.** For every fixed real \(E\) and integer \(J\), the continuous function \(r_{E,J}\) extends to an entire function of the complex variable \(e\).

**Proof.** If \(J\neq0\), write \(K=|J|\) and

\[
\lambda_{d,\pm}
=\frac{d^2}{K^2}
\left(-E\pm\sqrt{E^2-K^2}\right),
\qquad d\mid K.
\tag{7}
\]

The two choices of square root only exchange the signs. The elementary Chebyshev identity gives

\[
\frac{\sigma_{2m}(K)}{K^m}
T_m(-E/K)
=
\frac12\sum_{d\mid K}
\left(\lambda_{d,+}^m+\lambda_{d,-}^m\right).
\tag{8}
\]

There are finitely many bases \(\lambda_{d,\pm}\). Since \(c_m\) has a factorial denominator and \(\zeta(2m+1)>1\), (3) converges normally on every compact \(e\) set. The same factorial estimate proves the assertion for (4), using the boundedness of \(\zeta(2m)\) for \(m\geq1\). \(\square\)

The sum over modular denominators in (6) is also locally normal. On a compact complex \(e\) set the bracket is \(O(|e|/s^2)\), uniformly in \(s\). Since \(|c_s(J)|\leq\phi(s)\leq s\), dividing by \(e\) leaves a summable \(O(s^{-2})\) bound. This verifies directly that the apparent singularity at \(e=0\) is removable.

For physical above-threshold censored seeds one can also bound growth along the positive real axis. Set

\[
A=2\pi\sqrt{K-E},
\qquad B=2\pi\sqrt{K+E}.
\]

The function \(u\mapsto\cosh(Au)\cos(Bu)\) has value one and first derivative zero at \(u=0\), and its second derivative is bounded in absolute value by \((A+B)^2e^{Au}\) for \(u\geq0\). Substitution into (6) yields

\[
|r_{E,J}(e)|\leq C_{E,J}e^{2\pi\sqrt{(K-E)e}},
\qquad e\geq0.
\tag{9}
\]

Because \(K-E=a-2\min(H,\bar H)<a\), this grows more slowly than the leading vacuum scalar continuum, whose exponent is \(4\pi\sqrt{ae}\). Thus physical mixed seeds cannot cancel that leading term in any finite sum. The next proof gives a stronger statement without needing a physical-weight bound or restricting the spin regime.

## Finite correction obstruction

The MWK vacuum combination is

\[
F_{\mathrm{vac}}
=
\mathcal P_{-a,0}
-\mathcal P_{1-a,1}
-\mathcal P_{1-a,-1}
+\mathcal P_{2-a,0}.
\tag{10}
\]

Its identity terms give the exact Virasoro vacuum factor. Its induced scalar measure has threshold coefficient \(-6\), and its continuous part is

\[
r_{\mathrm{vac}}
=r_{-a,0}-2r_{1-a,1}+r_{2-a,0}.
\tag{11}
\]

**Proposition 2.** Let \(a>0\). For a finite collection of real weights \(w_\ell\), real shifted seed energies \(E_\ell\geq0\), and integer spins \(J_\ell\), the entire function

\[
r(e)=r_{\mathrm{vac}}(e)
+\sum_{\ell=1}^N w_\ell r_{E_\ell,J_\ell}(e)
\tag{12}
\]

cannot vanish on any nonempty open interval of the real axis.

The weights in this proposition may be signed. The number of seeds, their weights, and their spins may all depend on \(c\); the collection only needs to be finite at each fixed \(c\).

**Proof.** For an entire scalar density \(r\) of the displayed kind, normalize its Taylor coefficients by

\[
b_m(r)=
\frac{\zeta(2m+1)}{c_m}[e^{m-1}]r(e),
\qquad
G_r(z)=\sum_{m=1}^{\infty}b_m(r)z^m.
\tag{13}
\]

For a fixed seed the latter series has a positive radius of convergence. Equation (8) gives, for \(J\neq0\),

\[
G_{E,J}(z)
=
\frac12\sum_{d\mid |J|}\sum_{\pm}
\frac{\lambda_{d,\pm}z}{1-\lambda_{d,\pm}z}.
\tag{14}
\]

If \(E\geq0\), every base in (7) has nonpositive real part. For \(E<|J|\), the two bases have real part \(-d^2E/J^2\); for \(E\geq|J|\), both are nonpositive real numbers. Therefore (14) is holomorphic on a neighborhood of the entire positive real axis.

For a scalar seed, (4) similarly gives

\[
G_{E,0}(z)
=
\frac12\sum_{n=1}^{\infty}
\frac{-2Ez}{n^2+2Ez}.
\tag{15}
\]

For \(E\geq0\), this converges normally near the positive real axis and has no pole there.

For the vacuum, equations (3), (4), and (11) give

\[
b_m(r_{\mathrm{vac}})
=2^{m-1}\zeta(2m)
\left[a^m+(a-2)^m\right]
-2T_m(a-1).
\]

Using the elementary generating function for \(T_m\), its continuation is

\[
\begin{aligned}
G_{\mathrm{vac}}(z)
={}&
\frac12\sum_{n=1}^{\infty}
\left[
\frac{2az}{n^2-2az}
+
\frac{(2a-4)z}{n^2-(2a-4)z}
\right]\\
&-2\left[
\frac{1-(a-1)z}{1-2(a-1)z+z^2}-1
\right].
\end{aligned}
\tag{16}
\]

At the positive point \(z_0=1/(2a)\), the first summand with \(n=1\) has a simple pole of residue \(-1/(4a)\). No other term has a pole there. The terms with \(n\geq2\) have nonzero denominators; the second fraction in the sum would require \(n^2=1-2/a<1\); and the Chebyshev denominator has value

\[
1-2(a-1)z_0+z_0^2
=\frac1a+\frac1{4a^2}>0.
\]

The normally convergent tails of the sum are holomorphic near \(z_0\). In fact, (16) has no earlier singularity along \(0<z<z_0\), so its germ at zero can be continued along this segment to the pole.

If (12) vanished on an open interval, Lemma 1 and the identity theorem would make it identically zero. Its Taylor coefficients would all vanish, giving

\[
G_{\mathrm{vac}}(z)+
\sum_{\ell=1}^N w_\ell G_{E_\ell,J_\ell}(z)=0
\]

near zero and hence along the continuation to \(z_0\). Every correction is holomorphic there, while (16) has a nonzero pole. This contradiction proves the proposition. \(\square\)

**Corollary 2.1.** Suppose the standard finite completion

\[
F=F_{\mathrm{vac}}+
\sum_{\ell=1}^N w_\ell\mathcal P_{E_\ell,J_\ell},
\qquad E_\ell\geq0,
\tag{17}
\]

has a nonnegative full primary spectral measure. Its nonvacuum gap cannot exceed \(a=(c-1)/12\), and its scalar measure is not purely atomic.

**Proof.** The induced continuous scalar density is the real analytic function (12). It is nonnegative on \(e>0\), since an atomic measure cannot repair a negative continuous density on an open interval. By Proposition 2, it cannot be zero on any interval \(0<e<\delta\). Hence its positive scalar support meets every such interval. Those scalars have dimension \(a+e\), proving the gap statement. A nonzero continuous density also excludes a purely atomic scalar measure. \(\square\)

Any additional scalar seed atoms can only add another obstruction to a proposed high gap. The result already follows from the induced continuum alone, irrespective of the threshold delta coefficient.

## Threshold constraint

For a finite collection of spinning seeds with positive weights and \(E_\ell>0\), the total scalar atom at \(e=0\) has coefficient

\[
D_0=-6+2\sum_\ell w_\ell\sigma_0(|J_\ell|).
\tag{18}
\]

A gap strictly above \(a\) requires \(D_0=0\), not merely \(D_0\geq0\). Thus the weights would need to satisfy

\[
\sum_\ell w_\ell\sigma_0(|J_\ell|)=3.
\tag{19}
\]

For positive integer weights this permits at most three seed copies, counted with multiplicity. If the seed list consists entirely of spin-parity pairs with equal integer multiplicities, the left side is even and cannot equal three. Such a positive completion necessarily either fails positivity at threshold or retains a scalar atom at dimension \(a\).

Even when (19) can be arranged without parity symmetry, Proposition 2 prevents opening an interval above that atom's removed location. Equation (5) allows cancellation of finitely many Taylor coefficients near threshold, but the moment pole in (16) prevents cancellation of the full analytic function.

## Existing spinning completion and its scope

The seed mechanism is concrete. [Di Ubaldo–Perlmutter, arXiv:2308.01787v1, 3 August 2023, equations (5)–(6), (13), (32), and Appendix B](https://arxiv.org/html/2308.01787v1) use a parity pair with weights \((H,\bar H)=(5\xi/4,3\xi/4)\), each of degeneracy two, with \(\xi\in2\mathbb Z_{>0}\). Its total seed dimension is \(a\), and its completed scalar threshold atom has coefficient \(-6+8\sigma_0(\xi/2)>0\). Their claimed positive construction therefore has threshold gap \(a\), not a fixed positive margin.

[Li, arXiv:2604.14492v2, 22 August 2026, §2.3–2.4](https://arxiv.org/html/2604.14492v2#S2.SS3) moves the pair to \((17\xi/12,3\xi/4)\), with total dimension \(13\xi/6>a\), while retaining the scalar threshold. Its seed spin \(2\xi/3\) is integral on an unbounded arithmetic sequence. The revised paper distinguishes semiclassical positivity from complete finite-\(\xi\) control: its numerical test evaluates a convergent remainder but leaves the analytically continued constant unevaluated. This note does not upgrade that evidence to a proof of positivity for every spin and energy.

The finite-correction obstruction applies whether or not those positivity claims are strengthened. Raising the added seed's total dimension leaves the induced scalar continuum at the original threshold. It cannot produce a positive continuous counterexample with a fixed gap margin by finitely many further above-threshold seeds.

## Infinite resummation

Proposition 2 does not automatically extend to an infinite seed list. A series of entire densities can have a nonanalytic or distributional limit. This is precisely a mechanism by which an infinite completion might replace a continuum with atomic support, and it must not be excluded by assuming the desired conclusion about convergence.

There is nevertheless a useful conditional obstruction. Suppose all spinning seeds have

\[
E_\ell\geq\delta>0,\qquad w_\ell\geq0,
\]

and the sum of their continuous scalar contributions converges termwise at \(e=0\). Equation (5), whose terms all have the same sign, forces

\[
\sum_\ell
w_\ell E_\ell
\frac{\sigma_2(|J_\ell|)}{J_\ell^2}<\infty.
\tag{20}
\]

Since \(\sigma_2(|J|)/J^2\geq1\), infinitely many positive integer weights violate (20). Scalar seeds have the same sign and a comparable bound: equation (4) gives

\[
r_{E,0}(0)=-\frac{8\pi^2\zeta(2)}{\zeta(3)}E.
\]

Including scalar seeds therefore also forces \(\sum_{J_\ell=0}w_\ell E_\ell<\infty\). In particular, a normally convergent scalar-density completion near \(e=0\) with a positive integer seed list and a fixed positive total margin reduces to a finite list, and Corollary 2.1 then applies.

This assumption is not a consequence of convergence of the original positive thermal trace. It concerns a separately regularized sum of induced signed densities. A different infinite regularization could combine oscillatory continuous terms into singular distributions and would require a new analysis. Formal addition of the individual positive threshold delta coefficients is likewise insufficient to rule out such a singular limit, because an accompanying signed continuum can concentrate at the same point.

No globally defined infinite completion with this singular behavior, positive full measure, and gap above \(a+\varepsilon c\) has been obtained here. The original discrete integer counterexample problem remains more restrictive.

## Verification record

* The primary formulas were checked against Keller–Maloney v1, especially (51), (72), and (76), and against Li v2 equation (6). The conversion \(e=2t\) includes the density Jacobian and preserves the threshold delta coefficient.
* An independent agent reconstructed the scalar resummation, its negative threshold value, and the finite-seed obstruction. A further independent checker supplied and checked the moment generating function proof. The lead independently derived the vacuum-growth obstruction for physical overspinning seeds.
* The moment pole proof was rechecked here: all \(E\geq0\) seed poles avoid the positive axis, the vacuum residue is nonzero for every \(a>0\), and the scalar continuum is entire before applying the identity theorem.
* The complete artifact was independently read and accepted. The lead's final review requested explicit inclusion of scalar seeds in the conditional infinite-list argument; their threshold coefficient from (4) is now displayed, completing that quantifier.
* The distinction between scalar-sector control, fixed-spin semiclassical evidence, and full positivity is explicit. No finite cutoff or formal series is treated as an eligible spectrum.
* Status: the finite-correction obstruction and the conditional infinite-list statement are accepted within the specified regularization and convergence hypotheses. No complete fixed-margin positive continuous or atomic family is established.
