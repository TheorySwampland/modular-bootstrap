# Scalar crossing route

Date: 11 September 2026. Scope: the [authoritative Conjecture C](../input/source/notes/conjectures/conjectures.tex). This note tests scalar crossing against the hypothetical violating family in [angular-integral-route.md](angular-integral-route.md). It establishes an explicit exponential cancellation required of that family, but neither excludes the cancellation nor constructs a spectrum realizing it.

## Source record

The full text, §§1–8 and Appendices A–C, of Benjamin–Chang–Fitzpatrick–Ramella, *Properties of scalar partition functions of 2d CFTs*, was inspected. The [arXiv record](https://arxiv.org/abs/2505.18314) lists only v1, submitted 23 May 2025; the [versioned primary text](https://arxiv.org/html/2505.18314v1) was checked on the date above. Relevant locations are (3.19), (3.26), (3.32), (3.43), (4.6), (4.13), and Appendix C. Equation (3.26) explicitly assumes polynomial control of the scalar density after MWK subtraction to exchange Mellin and spectral integrals. The numerical example in §6 does not establish that assumption for the full class. For a discrete measure, its interpretation also requires distributional or smoothing control. The MWK remainder has a \(6\sqrt y\) cusp term in the vacuum-only case, so its spectral overlaps require regularization; it is not the ordinary square-integrable cutoff remainder used in the local angular argument.

The source formulas are used below with these limitations. In particular, none of the new density or thermal estimates assumes the Mellin interchange. Identifying them with the source's residue expansion would additionally require that step and control of its contour and residue sum.

## Convention

Throughout, \(c_L=c_R=c\), and

$$
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad
g_0=\left(\frac1{12}+\varepsilon\right)c,
\qquad E_0=g_0-a=\varepsilon c+\frac1{12}.
\tag{1}
$$

The paper's shifted primary dimension is denoted here by \(E\); it is not the physical dimension \(\Delta\). Assume a fixed \(\varepsilon>0\), a sequence \(c\to\infty\), and an all-spin primary gap \(g\geq g_0\). Write

$$
\rho_{c,0}=\sum_{\alpha:J_\alpha=0}d_\alpha\delta_{E_\alpha},
\qquad
M(1)=\sum_\alpha d_\alpha e^{-2\pi\Delta_\alpha}\leq Q=O_\varepsilon(1).
\tag{2}
$$

The bound on \(M(1)\) is supplied by [thermal-control.md](thermal-control.md). Eventually \(a>2\). The only light seeds in the vacuum completion then have

$$
(E,J;d)=(-a,0;1),\quad(1-a,1;-1),\quad
(1-a,-1;-1),\quad(2-a,0;1).
\tag{3}
$$

Negative entries in (3) implement the vacuum null states; they are not negative physical multiplicities.

## Convergence test

The logarithmic scalar kernel is

$$
\mathcal F(E,r)=
\frac{\log(1-e^{-2\pi r\sqrt{2E}})
-\log(1-e^{-2\pi r^{-1}\sqrt{2E}})}{r-r^{-1}}.
\tag{4}
$$

For real \(r>0\), its exponential decay at large \(E\) is controlled by \(2\pi\sqrt{2E}\min(r,r^{-1})\). Comparing this with the scalar Cardy exponential \(2\pi\sqrt{(c-1)E/3}\) gives the strict exponential convergence regime

$$
c<1+6\min(r,r^{-1})^2\leq7.
\tag{5}
$$

For \(c>7\), the reverse strict comparison holds at every real \(r>0\). The critical case \(c=7,r=1\) requires a prefactor or Tauberian argument beyond this exponential comparison and is left separate here; it is irrelevant to the large-\(c\) obstruction. The comparison concerns the far spectral tail at each fixed \(c\). Raising its lower endpoint from \(0\) to \(E_0=O(c)\) cannot repair divergence at \(E=\infty\).

The same exponential obstruction applies to each nonzero finite derivative combination at one real point. Here is the required noncancellation check. Set \(t=2\pi\sqrt{2E}\). Away from \(r=1\), differentiating the slower of the two \(n=1\) exponentials in the logarithmic expansion gives a polynomial in \(t\). Its degree is the highest derivative order, and its leading coefficient is nonzero; lower derivative orders cannot cancel it. At \(r=1\), put \(u=\log r\). The \(n=1\) term becomes

$$
e^{-t\cosh u}\frac{\sinh(t\sinh u)}{\sinh u}.
$$

It is even in \(u\). Its derivative of order \(2k\) at zero is \(e^{-t}Q_k(t)\), where \(Q_k\) has degree \(2k+1\) and leading coefficient \(1/(2k+1)\). After discarding combinations annihilated identically by this evenness, distinct highest degrees again prevent cancellation. Terms with \(n\geq2\) decay faster. This covers finite combinations at a single point, with arbitrary coefficients and finite order at each \(c\), even when that order grows with \(c\). It does not assert a barrier for arbitrary multipoint, integral, or infinite-order functionals. For this stated class, the raw kernel retains the same exponential tail and does not yield a convergent positive spectral sum when \(c>7\).

Complexifying this single parameter also does not improve absolute decay. For \(r=x+iz\) with \(x>0\),

$$
\min\!\left(\operatorname{Re}r,
\operatorname{Re}\frac1r\right)
=\min\!\left(x,\frac{x}{x^2+z^2}\right)\leq1.
\tag{6}
$$

If \(x\leq1\), the first entry proves the inequality; if \(x>1\), the second is smaller than one. Analytic continuation can assign a regulated value, but this argument supplies no positive, absolutely convergent spectral sum beyond (5). It does not rule out a different integral transform or an infinite functional with a separately proved tail estimate.

The arbitrary eta-power variant suggests taking \(w\) near \(c\) to change (5) to \(c<w+6\). Its positivity problem is explicit. Relative to the Virasoro primary expansion it multiplies each nonvacuum term by

$$
A_w(q)A_w(\bar q),\qquad
A_w(q)=\prod_{n\geq1}(1-q^n)^{w-1}
=1-(w-1)q+O(q^2).
\tag{7}
$$

For \(w>1\), a spin-one primary with \(h=\bar h+1\) contributes a negative scalar coefficient at weights \((h,h)\), through the \(\bar q\) term. Other states can overlap this coefficient, but positivity of the original primary measure does not guarantee positivity after (7). A hypothesis about an extended chiral algebra could change the relevant character decomposition; the full class in C supplies no such hypothesis. Therefore this change of weight does not preserve the positive scalar measure needed for the desired inference.

## A uniform bound on the transformed heavy term

Consider the well-defined sum appearing as the heavy contribution in the residue formula:

$$
T_c(y)=\sum_{\alpha:J_\alpha=0}d_\alpha
\sum_{n\geq1}b(n)\sqrt{2E_\alpha}
e^{-2\pi n^2E_\alpha/y},
\qquad
b(n)=\sum_{k\mid n}k\mu(k).
\tag{8}
$$

Fix \(0<y<1\). Multiplicativity gives

$$
b(n)=\prod_{p\mid n}(1-p),\qquad |b(n)|\leq n.
$$

For \(E\geq1\), therefore,

$$
\sum_{n\geq1}|b(n)|e^{-2\pi n^2E/y}
\leq K_y e^{-2\pi E/y},\qquad
K_y=\sum_{n\geq1}n e^{-(2\pi/y)(n^2-1)}<\infty.
\tag{9}
$$

Set \(k_y=2\pi(1/y-1)>0\). Equations (1), (2), and (9) imply

$$
|T_c(y)|\leq
\sqrt2K_yQe^{2\pi a}
\sup_{E\geq E_0}\sqrt E\,e^{-k_yE}.
\tag{10}
$$

For sufficiently large \(c\), \(E_0>1/(2k_y)\), so the supremum occurs at \(E_0\). Consequently

$$
\boxed{
|T_c(y)|\leq C_{\varepsilon,y}\sqrt c\,Q
\exp\!\left[2\pi a-2\pi E_0(1/y-1)\right].
}
\tag{11}
$$

In particular,

$$
\limsup_{c\to\infty}\frac1c\log|T_c(y)|
\leq\frac\pi6-2\pi\varepsilon(1/y-1).
\tag{12}
$$

This rate is negative for

$$
0<y<\frac{12\varepsilon}{1+12\varepsilon}.
\tag{13}
$$

Thus a fixed violating margin gives a uniform small term in part of the scalar equation. It does not make the other terms small. If the residue formula is justified, its remaining unknown part is the regularized modular integral together with a theory-dependent sum of zeta-zero residues. Equation (11) isolates those terms; it does not bound their coefficients. The bound uses neither integer multiplicities nor a conjecture about the zeros of zeta.

## Positive vacuum density

The scalar MWK continuum determined by (3) has a useful exact form. Define

$$
A_\pm=\frac{a-1\pm\sqrt{a(a-2)}}2,
\qquad a>2.
\tag{14}
$$

Combining the scalar and spinning seeds gives, for \(E>0\),

$$
\begin{aligned}
\rho^{\mathrm{vac}}_c(E)
={}&\sum_{m\geq1}
\frac{(16\pi^2)^mE^{m-1}}
{\Gamma(2m+1)\zeta(2m+1)}\\
&\quad\times
\left\{\zeta(2m)[a^m+(a-2)^m]
-2[A_+^m+A_-^m]\right\}.
\end{aligned}
\tag{15}
$$

This formula describes only the open positive-energy half-line. The virtual light delta functions and the threshold delta function are kept outside it. To verify the spinning coefficient, use

$$
2^{2-m}T_m(a-1)=2(A_+^m+A_-^m),
$$

where \(T_m\) is a Chebyshev polynomial. Gamma duplication gives the common factorial in (15). The series is absolutely convergent at every finite \(a,E>0\).

Every coefficient in (15) is strictly positive. Indeed, the vector

$$
(a,a-2,0,0)
$$

majorizes

$$
(A_+,A_+,A_-,A_-).
$$

The totals are \(2a-2\), the largest entry obeys \(A_+\leq a\), the first two obey \(2A_+\leq2a-2\), and the first three have sum at most \(2a-2\). Convexity of \(x^m\), \(m\geq1\), implies

$$
a^m+(a-2)^m\geq2(A_+^m+A_-^m).
$$

Multiplication of the left side by \(\zeta(2m)>1\) makes the bracket strictly positive, including at \(m=1\).

The leading asymptotic is also explicit. Replace the zeta factors in (15) by one and sum the remaining factorial series:

$$
\begin{aligned}
\rho^{(0)}_c(E)=\frac1E\big[&
\cosh(4\pi\sqrt{aE})
+\cosh(4\pi\sqrt{(a-2)E})\\
&-2\cosh(4\pi\sqrt{A_+E})
-2\cosh(4\pi\sqrt{A_-E})+2\big].
\end{aligned}
\tag{16}
$$

Since the errors in the zeta ratios are \(O(4^{-m})\), uniformly for \(a\geq2\),

$$
\rho^{\mathrm{vac}}_c(E)-\rho^{(0)}_c(E)
=O\!\left(E^{-1}e^{2\pi\sqrt{aE}}\right).
\tag{17}
$$

For \(E=ua\), with \(u\) in a compact subset of \((0,\infty)\),

$$
\begin{aligned}
\sqrt{aE}&=a\sqrt u,\\
\sqrt{(a-2)E}&=a\sqrt u-\sqrt u+O(a^{-1}),\\
\sqrt{A_+E}&=a\sqrt u-\tfrac12\sqrt u+O(a^{-1}),\\
\sqrt{A_-E}&=\tfrac12\sqrt u+O(a^{-1}).
\end{aligned}
$$

The first three large exponentials in (16) therefore combine to give

$$
\boxed{
\rho^{\mathrm{vac}}_c(ua)
\sim\frac{(1-e^{-2\pi\sqrt u})^2}{2ua}
e^{4\pi a\sqrt u}.
}
\tag{18}
$$

Uniformity on compact positive \(u\) intervals follows from (17) and the displayed expansions. The null-state factor remains strictly positive there.

## Gap-induced scalar cancellation

Let \(D_c\) denote the signed difference of the actual nonvacuum scalar measure and the continuum (15), restricted to \(E>0\):

$$
D_c=\rho_{c,0}-\rho^{\mathrm{vac}}_c(E)\,dE.
\tag{19}
$$

Under the violating gap, the actual measure vanishes on \((0,E_0)\). Therefore

$$
\boxed{
D_c\big|_{(0,E_0)}
=-\rho^{\mathrm{vac}}_c(E)\,dE.
}
\tag{20}
$$

This is a literal identity of locally finite signed measures, not an assumed pointwise estimate on a discrete density. In particular, the required correction is negative throughout this interval.

Fix \(0<u_1<u_2<12\varepsilon\). Eventually \([u_1a,u_2a]\subset(0,E_0)\). Integrating (18) and applying the ordinary endpoint Laplace estimate gives

$$
\boxed{
D_c([u_1a,u_2a])
\sim-
\frac{(1-e^{-2\pi\sqrt{u_2}})^2}
{4\pi a\sqrt{u_2}}
e^{4\pi a\sqrt{u_2}}.
}
\tag{21}
$$

Thus

$$
\lim_{c\to\infty}\frac1c
\log|D_c([u_1a,u_2a])|
=\frac\pi3\sqrt{u_2}.
\tag{22}
$$

Equations (20)–(22) quantify the negative correction that a scalar spectral argument must forbid, or control strongly enough to make impossible. They do not establish such a prohibition. Positivity of the actual scalar measure gives the lower constraint

$$
D_c\geq-\rho^{\mathrm{vac}}_c(E)\,dE;
$$

the gap saturates it on the interval in (20). Positivity does not make \(D_c\) itself positive or make its Laplace transform completely monotone.

The same observation explains the limitation of the Eisenstein scattering equation. On the unitary spectral line its scattering factor is a phase. It relates the positive- and negative-frequency overlap data, but gives neither an amplitude bound nor a sign for the inverse Mellin density. Multiplying a solution of this linear relation by a scalar preserves the relation. This is an obstruction to an inference from that relation alone, not a construction preserving the full positive integer torus spectrum.

When a regularized inverse Mellin expansion of \(D_c\) is justified, (20) forces its constant and Eisenstein terms collectively to produce the negative continuum above. Bounds on individual zeta-zero locations do not bound that collective amplitude. A bound on a finite number of residues also leaves a growing spectral tail uncontrolled. Inverse Laplace transformation is unbounded in the ordinary automorphic \(L^2\) norm, so the exponent in (22) must not be substituted for a remainder-norm exponent.

## Relation to the remainder criterion

The scalar equation cannot determine the full norm of a remainder: adding a Maass cusp form changes that norm while leaving the scalar Fourier mode unchanged. Such an addition need not preserve the physical spectrum and is used here only to identify the information omitted by angular averaging.

The missing hypothesis can nevertheless be weakened to the constant-plus-Eisenstein projection of the ordinary cutoff remainder. Its precise definition, cutoff independence, and the necessary lower bound

$$
\Gamma_{\mathrm{nc}}\geq2\pi\varepsilon,
\qquad 0<\varepsilon<1/12,
$$

are developed in [remainder-rate-route.md](remainder-rate-route.md). Thus a universal vanishing bound for that projected rate would suffice for C. It is unnecessary to control the cuspidal norm for this particular implication. The regularized MWK coefficients in the scalar paper and the ordinary cutoff coefficients are distinct objects; changing between them requires an explicit completion correction.

Neither (11) nor the positivity of (15) provides the needed upper bound. The first controls an explicitly transformed heavy sum at selected temperatures. The second makes the required signed cancellation visible. Neither controls the remaining modular integral and full Eisenstein amplitude uniformly in \(c\).

## Follow-up check

A bounded primary-source search found no applicable uniform large-\(c\) estimate in the following related work. This is not a claim of an exhaustive citation census.

* [Perlmutter, arXiv:2509.21672v1, 25 September 2025](https://arxiv.org/html/2509.21672v1): (4.21) concerns decay in the spectral parameter with theory-dependent constants. The convergent regime in (8.18)–(8.19) still requires \(c<7\); general-\(c\) continuation assumes convergence of a generalized Dirichlet series. Section 9 adds a random-matrix hypothesis. Moreover, the literal ordinary full-domain Eisenstein \(L^2\) norm in (4.18)–(4.20) diverges from its cusp term; that displayed estimate needs a truncation, weight, or regularization before use. None of these statements bounds the cutoff remainder uniformly in \(c\).
* [Nakayama–Okazaki, arXiv:2511.22822v2, 1 June 2026](https://arxiv.org/html/2511.22822v2): the supersymmetric index problem supplies no bound on the positive torus primary measure or its remainder.
* [Gu–Hou–Jiang, arXiv:2604.20839v2, 5 May 2026](https://arxiv.org/html/2604.20839v2), published in *Physical Review Letters* on 21 August 2026: the undeformed spectral coefficients remain input. Appendix C controls a deformed polar-completion tail, not those coefficients or the undeformed remainder norm.
* [Cooper, arXiv:2602.12265v2, 8 April 2026](https://arxiv.org/html/2602.12265v2), an adjacent paper rather than a direct citer: the Hecke equidistribution error in (20) contains the unknown factor \(\|f\|_2\). Applied to a remainder, this gives an estimate proportional to the quantity at issue. It supplies no independent upper bound on that norm.

## Verification and remaining question

An independent checker accepted the heavy-term estimate (9)–(13), the projected-norm normalization used in the linked criterion, and the algebra, positivity, and asymptotic estimates (15)–(18). The scalar-density cancellation and endpoint estimate (20)–(22) were also independently checked. No finite-spin truncation, continuous replacement of the actual spectrum, or assumed positive twist gap is used.

The concrete remaining question is whether full torus positivity and integrality can constrain the negative correction (20) beyond its immediate lower bound, or constrain the entire constant-plus-Eisenstein amplitude uniformly as \(c\to\infty\). The scalar formula and inspected follow-up estimates do not presently supply that step. The lower-spin localization theorem in the angular note remains the verified conclusion about actual states; no improved asymptotic state bound follows from this audit.
