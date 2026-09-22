# Independent review of the weighted rate

This review checks [weighted-route.md](weighted-route.md), including its full source maximum, sufficient-model phase boundary, and bounded-degree thermal limitation. The claims are sound with the stated inherited MWK source and complete-repair assumptions. The review does not promote the conditional \(q>2\pi\) repair estimate to an established construction.

## Source maximum and phase boundary

The change of coordinates

\[
u=\frac{E+\sqrt{E^2-J^2}}2,\qquad
v=\frac{E-\sqrt{E^2-J^2}}2
\]

has \(0\le v\le u\le E\), \(\mathcal S(E,J)=2\sqrt u\), and

\[
B^2-BE+J^2/4=(B-u)(B-v)\le B(B-u).
\]

For \(E\le b<B\), the scalar point \((u,0)\) belongs to the same source band and dominates the original exponent. Every scalar energy in the band is allowed, including when spins are restricted to integers. Thus the all-spin maximum is exactly the one-dimensional maximum in equation (2), with no omitted spin-monotonicity hypothesis.

Write \(r=q/(4\pi)>0\). The scalar objective

\[
f(x)=\sqrt x+r\sqrt{\beta(\beta-x)}
\]

is strictly concave and has its unique maximum at \(x_0=\beta/(1+r^2\beta)\). If \(\kappa\ge x_0\), the truncated maximum is \(\sqrt{\beta(1+r^2\beta)}>\sqrt\beta\). If \(\kappa<x_0\), it equals \(f(\kappa)\). Also \(f(x)>\sqrt\beta\) for \(x_0\le x<\beta\), by strict concavity and \(f(\beta)=\sqrt\beta\). Consequently

\[
M_r(\kappa,\beta)<\sqrt\beta
\iff
f(\kappa)<\sqrt\beta.
\]

With \(t=\sqrt{\kappa/\beta}\), this is equivalent to

\[
\beta<r^{-2}\frac{1-t}{1+t},\qquad
\kappa<r^{-2}\frac{t^2(1-t)}{1+t}.
\]

The latter function has its unique internal maximum at \(t_*=(\sqrt5-1)/2\). The exact phase threshold and its scale are therefore

\[
K(q)=r^{-2}\frac{5\sqrt5-11}{2},\qquad
\beta_*(q)=r^{-2}(\sqrt5-2).
\]

This describes the entire negative-rate phase of this sufficient absolute-norm model. It is not an upper bound for all repairs. At its limiting equality point,

\[
\frac{\kappa_*}{x_0}
=t_*^2(1+t_*^3)<1,
\]

so the source maximum remains on the endpoint branch with a strict margin. Taking each fixed \(q>4\pi\) first and then increasing the starting scale yields the inherited golden-ratio open range; it does not establish its endpoint. The proposed \(q>2\pi\) family is explicitly conditional and would multiply this model threshold by four.

## All-spin integration

For the inherited reference measure, the cumulative **first moment** is exactly

\[
N(R)=\sum_J\int_{|J|}^R E\,d\omega_J(E)
=R+2\sum_{j=1}^{\lfloor R\rfloor}\sqrt{R^2-j^2}
\le3R^2\qquad(R\ge1).
\]

The scalar term is \(R\), since \(d\omega_0=dE/E\). Each nonzero-spin term follows by integrating \(E/\sqrt{E^2-j^2}\). The formula remains valid at integral \(R\); spin-edge singularities create no atoms. It controls every integer spin without a pointwise estimate of the divergent weight at an opening.

Keeping the \(E\) in the vacuum numerator bound

\[
|q^{\rm vac}_{a,J}(E)|\le1100aE
e^{2\pi\sqrt a\mathcal S(E,J)}
\]

therefore justifies the polynomial factor in the weighted-source upper bound, including near scalar zero. The inherited theta mass satisfies \(\|\nu_b^{\theta}\|\le108b\); its weighted contribution is at most \(108b e^{qB}\). Arbitrary theta amplitudes growing exponentially with \(a\) are outside this statement.

For the lower rate, put \(x_* = \min(\kappa,x_0)>0\) and restrict to a fixed-width scalar interval immediately below \(E=ax_*\). The first denominator-one bracket obeys

\[
1-e^{-2\pi(\sqrt a-\sqrt{a-2})\sqrt E}
\longrightarrow1-e^{-2\pi\sqrt{x_*}}>0;
\]

the second bracket tends to one. Thus its positive continuous density has the claimed exponent. The inherited vacuum remainder has half the leading vacuum exponent and cannot cancel this density for sufficiently large \(a\). Theta atoms are singular with respect to the continuous scalar measure and cannot cancel its total variation. This verifies the actual weighted-mass rate, rather than only the maximum of an upper-bound expression.

## Uniform bounded-degree proposition

Fix \(d\in\mathbb N\), \(\epsilon>0\), and \(0<\kappa<\beta<1\). Let \(\nu_{\kappa a}\) be the inherited gap source, and let

\[
v_{a,p}(E)=p(E/a)e^{-2\pi E},\qquad \deg p\le d,
\]

\[
D_a(p)=\sum_J\int_{\Omega_{\beta a}^{c}}
|p(E/a)|e^{-2\pi E}
\frac{\epsilon e^{2\pi\sqrt a\mathcal S(E,J)}}{(a+E+1)^{10}}
\,d\omega_J(E).
\]

There are positive constants \(C,c,A\), depending only on the fixed parameters and inherited source bounds, such that, simultaneously for all \(a\ge A\) and all polynomials with \(\max_m|[x^m]p|=1\),

\[
\left|\langle v_{a,p},\nu_{\kappa a}\rangle\right|
\le C a^3e^{(4\pi\sqrt\kappa-2\pi\kappa)a},
\tag{R1}
\]

\[
c\,a^{-(d+21)/2}e^{2\pi a}
\le D_a(p)\le C a e^{2\pi a}.
\tag{R2}
\]

In particular, without any restriction on the dependence of the coefficients on \(a\),

\[
\boxed{\sup_{\substack{p\ne0\\\deg p\le d}}
\frac{|\langle v_{a,p},\nu_{\kappa a}\rangle|}{D_a(p)}
\le C a^{(d+27)/2}
e^{-2\pi(1-\sqrt\kappa)^2a}.}
\tag{R3}
\]

The quotient is homogeneous, so normalization imposes no restriction on nonzero tests.

### Numerator proof

On \([0,\kappa]\), coefficient normalization and \(\kappa<1\) give \(|p(x)|\le d+1\). The scalar bound \(\mathcal S(E,J)\le2\sqrt E\), monotonicity of \(4\pi\sqrt x-2\pi x\) for \(0<x<1\), and the exact all-spin moment above give

\[
\begin{split}
|\langle v_{a,p},\nu_{\kappa a}\rangle|
\le(d+1)\bigl[&3300\kappa^2a^3
e^{(4\pi\sqrt\kappa-2\pi\kappa)a}\\
&+108\kappa a\bigr].
\end{split}
\]

The second term bounds the theta atoms using \(e^{-2\pi E}\le1\). Since the displayed exponential rate is positive, this proves (R1). No sign of the source or of the polynomial is assumed.

### Uniform saddle proof

Restrict the denominator to the scalar interval \(E=a+\sqrt a\,z\), \(-1\le z\le1\). It is exterior once \(a-\sqrt a>\beta a\). For \(a\ge4\),

\[
\frac{dE}{E}\ge\frac{dz}{2\sqrt a},\qquad
(a+E+1)^{-10}\ge(4a)^{-10},
\]

and the exponent has the exact identity

\[
-2\pi E+4\pi\sqrt{aE}
=2\pi a-2\pi(\sqrt E-\sqrt a)^2
\ge2\pi a-2\pi.
\]

Set \(P(z)=p(1+z/\sqrt a)=\sum_{k=0}^d b_kz^k\). Expanding \(p(x)=P(\sqrt a(x-1))\), for \(a\ge1\), gives

\[
1=\max_m|[x^m]p|
\le2^{d+1}a^{d/2}\max_k|b_k|.
\]

On the fixed finite-dimensional space of degree-at-most-\(d\) polynomials, there is a constant \(L_d>0\) such that

\[
\int_{-1}^1|P(z)|\,dz\ge L_d\max_k|b_k|.
\]

This constant is uniform over all coefficient choices: otherwise a sequence with coefficient maximum one and vanishing integral would have a convergent coefficient subsequence whose nonzero limit polynomial vanishes almost everywhere, a contradiction. Consequently

\[
\int_{-1}^1|p(1+z/\sqrt a)|\,dz
\ge L_d2^{-d-1}a^{-d/2}.
\]

Combining the last estimates yields (R2)'s lower bound, with the explicit admissible prefactor \(c=\epsilon e^{-2\pi}L_d2^{-d-2}4^{-10}\). A polynomial may develop a root of multiplicity at most \(d\) at the saddle, or may vary its roots arbitrarily with \(a\); the uniform estimate already covers both cases.

For the upper bound, \(\Omega_{\beta a}^c\) implies \(E>\beta a\). On \([\beta a,16a]\), the reference mass is at most \(N(16a)/(\beta a)\le768a/\beta\), the polynomial is bounded by \((d+1)16^d\), and the exponent is at most \(2\pi a\). Above \(16a\), the exponent is at most \(-\pi E\). Integration by parts against \(N(R)\le3R^2\) bounds the polynomially weighted exponential tail. This proves (R2)'s upper bound and, in particular, thermal convergence of every denominator.

### Consequence for genuine thermal null tests

The normalized-polynomial family is larger than the set of actual modular null tests, so (R3) applies to every linear combination of a fixed finite number of self-dual thermal derivatives, with arbitrary \(a\)-dependent coefficients, whenever it belongs to that set. For \(d\ge3\), the cubic test in [round 18, section 6](../input/source/round-18/analysis.md) supplies the matching exponential lower rate. Its coefficient normalization merely rescales numerator and denominator together. Hence, for the genuine null-test family containing this cubic, the optimal quotient's exact exponential rate is

\[
\lim_{a\to\infty}\frac1a\log\sup_{p\ {\mathrm{allowed}}}
\frac{|\langle v_{a,p},\nu_{\kappa a}\rangle|}{D_a(p)}
=-2\pi(1-\sqrt\kappa)^2.
\]

This conclusion concerns the strength of this class of dual lower tests. It is not an upper bound on the actual repair error. It does not cover derivative degree growing with \(a\), changes of temperature, or spin-dependent test functions. Constants may deteriorate with \(d\), \(\beta\to1\), or \(\kappa\to0\); those parameters were fixed before the limit.

## Review record

Lacia checked the phase optimization and the uniform coefficient argument independently. A separate `shell_check` subagent checked the all-spin measure, scalar lower rate, theta contribution, and polynomial exponents, obtaining the same bounds. No floating-point experiment or actual spectral enumeration was needed. Only this review file was written; the reviewed note and input archive were unchanged.
