# Certified scalar field at one finite parameter

Date: 2026-09-23. The square-root Legendre profile at \(a=100\), \(L=12\), and scalar output \(e=C=25\) has the strictly positive actual-source direct field

\[
(R_Cf)_0(25)
=1.13665249607391708414977958645984397374143176908481638187000
\cdot10^{195}
+\mathcal E,\qquad |\mathcal E|<1.76\cdot10^{142}.
\tag{1}
\]

The displayed decimal is a rounded center; its rounding error is included in the stated radius. The result uses the complete arithmetic denominator sum and a separate enclosure of the actual vacuum source. It is an evaluated center with certified errors.

A separate derivative estimate gives the finite norm lower bound

\[
\boxed{\quad
\|(R_Cf)_0\|_{L^2((0,C),de/e)}
>1.66554\cdot10^{171}
>6.0802\cdot10^{34}e^{100\pi}.
\quad}
\tag{2}
\]

Consequently this particular finite profile does not meet the direct residual criterion \(\|R_Cf\|_{\mathcal H_C}\le e^{\pi a}\). This is neither an asymptotic failure statement nor an inverse-energy lower bound. It gives no obstruction to a different profile, a full spin-dependent correction, or the spectrum itself.

## Object and finite algorithm

The input is the actual-source square-root profile of [row polynomial cost](row-polynomial-cost.md), with

\[
a=100,\quad b=10,\quad C=25,\quad U=24,\quad
I=(45/2,24),\quad L=12,\quad D_{\rm scalar}=25.
\]

Write \(n=-\mathbf1_{0<E\le b}q_a^{\rm vac}\) and \(f=n+\widetilde r\). Every ordinary energy moment through degree 12 vanishes separately on each spin row. The scalar profile also matches every power of \(\sqrt E\) through degree 25, so \(\int\sqrt E\,f_0\,dE/E=0\). Thus the scalar rank term is exactly zero and \(R_Cf=Q_Cf\) on the scalar output row.

The [scalar field theorem](scalar-row-field.md), Eq. (24), defines the correlated denominator-one-source center

\[
V_{M,1}(e)=-\sum_J\int W_{M,J}(t;e)q^{(1)}_{a,J}(t)\,d\omega_J(t),
\]
\[
W_{M,J}=K_{M,J}-\Pi_JK_{M,J},\qquad
K_{M,J}(E;e)=2\sum_{n=13}^{M}
\frac{(-8\pi^2e)^n}{(2n)!}A_n(J)\mathscr P_n(E,J).
\tag{3}
\]

The arithmetic weights \(A_n(J)\) are the exact zeta/divisor expressions in that theorem. There is no denominator cutoff and no Kloosterman matrix. On every row, \(\Pi_J\) is the precise shell Legendre projection defining the correction. The source and its induced correction are kept together inside \(W_{M,J}\).

The implementation uses \(x=E/b\) on nonzero input rows. It generates \(\mathscr P_n(bx,J)/b^n\) by

\[
p_0=1,\quad p_1=x,\quad p_n=2xp_{n-1}-(J/b)^2p_{n-2}.
\tag{4}
\]

Its scalar coefficient is \(2(-8\pi^2eb)^nA_n(J)/(2n)!\). On the scalar input row it substitutes \(x=y^2\), where \(y=\sqrt{E/b}\). The projection interval is \([9/4,12/5]\) in x, or \([\sqrt{9/4},\sqrt{12/5}]\) in y. Each projection coefficient is a finite polynomial integral against \(P_k\) on \([-1,1]\), evaluated with outward-rounded Arb coefficients.

The denominator-one source is

\[
q^{(1)}_{a,J}(E)=32\pi^4(E^2-J^2)\chi(E+J)\chi(E-J),
\qquad
\chi(u)=\operatorname{sinhc}(\alpha_a\sqrt u)
\operatorname{sinhc}(\alpha'_a\sqrt u),
\tag{5}
\]
\[
\alpha_a=\pi(\sqrt a+\sqrt{a-2}),\qquad \alpha'_a=2\pi^2/\alpha_a.
\]

Each sinhc factor is replaced by its positive power series through order 600 or 120, respectively. These are finite polynomial source integrals. For \(J\ne0\), the scaled measure is \(dx/\sqrt{x^2-(J/b)^2}\); monomial integrals use [row field evaluation](row-field-evaluation.md), Eq. (34), with upper endpoint 1. On the scalar row the measure is \(2\,dy/y\), and the source polynomial retains an exact \(y^4\) factor. There is no divergent scalar mass in a computed pairing.

Both source and scalar-output kernel are even in J. The code evaluates \(J=0,\ldots,9\), counts every positive J twice, and omits only the zero-length continuous source intervals at \(J=\pm10\). It uses \(M=800\). The largest residual polynomial degree is 1600, the largest source polynomial degree is 2884, and the largest integrated polynomial degree is 4484.

## Error decomposition

All arithmetic constants, zeta values, coefficients, and finite integrals are enclosed by Arb at 4096-bit precision, using python-flint 0.9.0, FLINT 3.6.0, and one thread. Four errors remain separate:

| Error | Certified upper bound |
| --- | ---: |
| Internal finite-polynomial arithmetic radius | \(1.84\cdot10^{-861}\) |
| Replacement of the four sinhc factors by finite polynomials | \(1.60\cdot10^{-55}\) |
| All-denominator scalar-field Taylor tail after \(M=800\) | \(1.16\cdot10^{-220}\) |
| Actual-source field minus the complete denominator-one-source field | \(1.76\cdot10^{142}\) |

The JSON separately records each bound. Its finite center is serialized with 320 significant digits, so the additional serialization radius is much smaller than the source-polynomial error. Row contribution displays use shorter outward enclosures. The recorded internal accuracy bit counts describe the calculation before decimal serialization.

Put \(m=M+1\),

\[
\Lambda=26^2\,124^{25},\qquad
d_m=\frac{\zeta(2m)(16\pi^2e)^m}{(2m)!}.
\]

The complete kernel bound and the scalar Taylor remainder give

\[
|W_{M,J}(t;e)|\le
\frac{8\pi^4}{3}e(b+U\Lambda)
+d_m(b^m+U^m\Lambda).
\tag{6}
\]

The first term is [row field evaluation](row-field-evaluation.md), Eq. (36a); the second is the Taylor remainder before and after projection. Omitting the terms through degree 12 in (3) does not affect the residual, because every relevant projection reproduces them exactly.

The summed source weight is the elementary positive integral

\[
\mathfrak M
=\sum_{|J|<b}\int_{|J|}^b(E^2-J^2)\,d\omega_J(E)
=\frac{b^2}{2}
+\sum_{j=1}^{9}\left[b\sqrt{b^2-j^2}
-j^2\operatorname{arcosh}(b/j)\right].
\tag{7}
\]

The sinhc product truncation has uniform error below \(4.273\cdot10^{-122}\), by Eq. (31)–(32) of the same input. Multiplying it by \(32\pi^4\mathfrak M\) and (6) proves the source-polynomial error in the table.

For the field Taylor error, positivity and \(\operatorname{sinhc}(t)\le e^t\) give the independent bound

\[
\|q^{(1)}d\omega\|_{\rm TV}
\le32\pi^4\mathfrak M
\exp\!\left[2(\alpha_a+\alpha'_a)\sqrt b\right].
\tag{8}
\]

Multiplication by \(d_m(b^m+U^m\Lambda)\) proves the listed all-denominator Taylor error. This does not assume an ordering between \(q^{(1)}\) and the signed actual source.

Finally, with the exact endpoint extrapolation factors of [row field evaluation](row-field-evaluation.md), Eq. (35), put

\[
\mathfrak B=\max\left\{13^2\rho_E(1/10)^{12},
26^2\rho_s(\sqrt{1/10})^{25}\right\}.
\]

The code verifies the larger term and both endpoint-monotonicity inequalities. Its actual-source uncertainty is

\[
\mathcal E_{\rm vac}
=\frac{8\pi^4}{3}eU\,
1536ab^2e^{2\pi\sqrt{ab}}(1+\mathfrak B)
<1.752\cdot10^{142}.
\tag{9}
\]

This is the complete-field version of Eq. (36a), with the endpoint estimate behind Eq. (42a). It includes the inherited uncertainty in the continued nonzero-spin vacuum term. Increasing numerical precision does not remove this analytical uncertainty. At the present point it is about \(6.393\cdot10^5e^{100\pi}\), yet it is more than fifty decimal orders smaller than the evaluated center.

## Signed contribution

Values below are per single signed input row; every positive J has multiplicity two. The JSON records outward intervals.

| \(|J|\) | Contribution |
| ---: | ---: |
| 0 | \(+1.13665249607391786\cdot10^{195}\) |
| 1 | \(-4.74085264714316814\cdot10^{182}\) |
| 2 | \(+3.81230294243259505\cdot10^{182}\) |
| 3 | \(+8.88083173929176291\cdot10^{181}\) |
| 4 | \(+3.63241404906894751\cdot10^{180}\) |
| 5 | \(+2.58447846857940958\cdot10^{178}\) |
| 6 | \(+1.85148467754996798\cdot10^{175}\) |
| 7 | \(-9.06142372778544113\cdot10^{170}\) |
| 8 | \(-1.37523197303476297\cdot10^{166}\) |
| 9 | \(-4.41758557717012958\cdot10^{157}\) |

The scalar input row dominates this point. The computation retains the signed row sum.

## Finite norm consequence

Let \(F(e)=(R_Cf)_0(e)\). Since the scalar rank term is zero, differentiation of the scalar cosine product and \(|\sin x|\le|x|\) give

\[
|\partial_e c_q(e;E,J)|\le\frac{4\pi^2E}{q^2}.
\]

The canonical prefactor 2, \(|c_q(J)|\le q\), and absolute summation imply

\[
|F'(e)|\le
8\pi^2\zeta(2)U\,\|f\,d\omega\|_{\rm TV}
=:\mathcal B,\qquad 0\le e\le C.
\tag{10}
\]

The actual-source total-variation bound is Eq. (29)–(31) of [row polynomial cost](row-polynomial-cost.md). With its exact finite constants, the script obtains

\[
\|f\,d\omega\|_{\rm TV}<8.492\cdot10^{236},
\qquad\mathcal B<2.647\cdot10^{240}.
\]

Let A be a downward-rounded lower endpoint of (1), and choose a downward-rounded \(\delta\le A/(2\mathcal B)\). The code verifies \(0<\delta<C/2\) and records
\(\delta=2.14713057985655\ldots\cdot10^{-46}\).
For \(C-\delta\le e\le C\), \(F(e)\ge A/2\), so

\[
\|F\|_{L^2((0,C),de/e)}
\ge\frac A2\sqrt{\frac{\delta}{C}}.
\tag{11}
\]

This proves (2). The certified logarithm of the lower bound is \(394.2522046060\ldots\), exceeding \(100\pi\) by \(80.0929392471\ldots\). The interval stays away from the scalar origin; no constant numerical error is integrated against \(de/e\) near zero. Only a lower norm bound is established.

## Reproduction and review

The implementation is [scalar-field-pilot.py](scalar-field-pilot.py), and the primary result is [scalar-field-pilot.json](scalar-field-pilot.json). Run from the unit directory:

    uv run --no-project --with python-flint==0.9.0 python -B output/scalar-field-pilot.py

The finite self-check verifies 48 exact rational Chebyshev/product-to-sum identities, reproduction of the full small monomial basis in both projection coordinates, source moment normalization, and the finite source polynomial identity. It runs before the main computation. The main run needs about five seconds on the execution host and performs no quadrature, Kloosterman sum, or matrix inversion.

The certificate records hashes of five analytical inputs and the script. The default computation records the actual input versions; it does not enforce a separate predetermined source manifest. Replay checks the saved script hash, input hashes, parameters, and nondecreasing precision before checking enclosure overlaps.

The [stronger precision replay](scalar-field-pilot-replay.json) is generated with

    uv run --no-project --with python-flint==0.9.0 python -B output/scalar-field-pilot.py --bits 4608 --replay output/scalar-field-pilot.json --output output/scalar-field-pilot-replay.json

An independent reviewer read the complete script and analytical dependencies, checked the source sign, both coordinate measures, the scalar Taylor prefactor, both source errors, and the derivative-to-norm argument. Its separate 4096-bit reproduction agreed in every field except timing. Root independently read the full proof and code. Neither review inferred inverse energy or asymptotic behavior from this finite direct-field computation.
