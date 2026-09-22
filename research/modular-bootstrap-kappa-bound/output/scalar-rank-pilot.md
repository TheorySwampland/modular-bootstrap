# Finite scalar field of the ordinary profile with a rank lift

Date: 2026-09-23. At \(a=100\), the profile with ordinary degree \(L=50\) on every row and the additional scalar rank lift has

\[
\boxed{
(R_Cf)_0(25)
=5.50758429642115067288236654755\cdot10^{201}
+\mathcal E,\qquad |\mathcal E|<3.54\cdot10^{183}.
}
\tag{1}
\]

Here f is the profile built from the actual vacuum source. The displayed radius includes the denominator-one-source approximation, numerical truncations, interval arithmetic, and rounding of the displayed center. This is a complete arithmetic-denominator evaluation at one output point.

The finite derivative argument also gives two separate lower bounds,

\[
\boxed{
\|(R_Cf)_0\|_{L^2((0,25),de/e)}>6.2877\cdot10^{165},
\qquad
\|(R_Cf)_0\|_{L^2((0,25),de/e)}>2.2954\cdot10^{29}e^{100\pi}.
}
\tag{2}
\]

Thus this finite profile fails the direct residual criterion \(\|R_Cf\|_{\mathcal H_C}\le e^{\pi a}\). No asymptotic failure, inverse-energy lower bound, or obstruction to a different correction follows.

The computation evaluates the algebraically defined finite profile. It does not certify its reserve inequality at \(a=100\); the rank-lift theorem gives an asymptotic reserve rate, with coarse finite constants.

## Profile and scaled augmented projection

Use [row rank lift](row-rank-lift.md) and its [direct field identity](row-rank-field.md):

\[
a=100,\quad b=10,\quad C=e=25,\quad
I=(45/2,24),\quad L=50,\quad N=L+1=51.
\tag{3}
\]

The profile is \(f=n+r+q\), where \(n=-\mathbf1_{0<E\le b}q_a^{\rm vac}\), r is the degree-50 ordinary energy interpolant on every input row, and q is the extra scalar correction of the rank-lift theorem. Every row mass and the scalar \(\sqrt E\) moment vanish. The direct continued-central and rank terms therefore vanish for both the actual-source and denominator-one-source versions.

On the shell use \(x=E/b\), with endpoints \(\ell=9/4\) and \(u=12/5\). Define

\[
p(x)=\Pi_{50}\sqrt x,\qquad
\psi(x)=\sqrt x-p(x),\qquad
\mathfrak n=\int_\ell^u\psi(x)^2\,dx.
\]

The augmented evaluation is exactly

\[
(\Xi K)(x)=(\Pi_{50}K)(x)
+\psi(x)\frac{\int_\ell^uK(t)\psi(t)\,dt}{\mathfrak n}.
\tag{4}
\]

There is no hidden factor b: \(\phi_{\rm physical}(E)=\sqrt b\,\psi(E/b)\), its squared norm is \(b^2\mathfrak n\), and \(\int K(E)\phi_{\rm physical}(E)dE=b^{3/2}\int K(bx)\psi(x)dx\).

Let \(\mathsf P_k(x)=P_k((2x-\ell-u)/(u-\ell))\). All coefficients of p are evaluated from finite half-integer shell integrals:

\[
c_k=\frac{2k+1}{u-\ell}\int_\ell^u\sqrt x\,\mathsf P_k(x)\,dx,
\qquad p=\sum_{k=0}^{50}c_k\mathsf P_k,
\]
\[
\mathfrak n=\frac{u^2-\ell^2}{2}
-(u-\ell)\sum_{k=0}^{50}\frac{c_k^2}{2k+1}.
\tag{5}
\]

For a polynomial \(P(x)=\sum P_rx^r\), the half-power rule is

\[
\int_\ell^uP(x)\sqrt x\,dx
=\sum_r\frac{2P_r}{2r+3}
\left(u^{r+3/2}-\ell^{r+3/2}\right).
\tag{6}
\]

The computed norm is

\[
\mathfrak n=5.10959497318588260\ldots\cdot10^{-190}.
\tag{7}
\]

Arb certifies its positivity and checks it against the canonical quantitative lower bound
\[
\mathfrak n\ge\frac{25}{384}
\left(\frac{u-\ell}{2}\right)^2
\frac{r_*^{102}}{51^3},
\qquad r_*=(31+\sqrt{960})^{-1}.
\]
It also checks all 51 ordinary orthogonality equations and the independent identity
\(\mathfrak n=\int_\ell^u x\,dx-\int_\ell^u p(x)\sqrt x\,dx\).
The small norm is explicitly evaluated; it is not replaced by an assumed constant.

## Complete scalar polynomial center

The arithmetic kernel is the [exact scalar denominator sum](scalar-row-field.md). With \(M=800\), form

\[
K_{M,J}(E;e)=2\sum_{n=51}^{800}
\frac{(-8\pi^2e)^n}{(2n)!}A_n(J)\mathscr P_n(E,J).
\tag{8}
\]

The weights \(A_n(J)\) use finite divisor sums and Arb zeta values. All terms through degree 50 are reproduced by both \(\Pi_{50}\) and \(\Xi\), so their residuals vanish exactly. On nonzero input rows use \(W=K-\Pi_{50}K\). On the scalar row use \(W=K-\Xi K\). The center is

\[
V_{800,1}(25)=-\sum_J\int W_J(E;25)\,
q^{(1)}_{a,J}(E)d\omega_J(E).
\tag{9}
\]

Writing \(K(x)=K_{M,0}(bx;e)\), the scalar coefficient \(\int K\psi\) is evaluated as \(\int(K-\Pi_{50}K)\sqrt x\,dx\) and independently checked against \(\int K\sqrt x-\int Kp\). Substituting \(x=y^2\) makes its residual a finite polynomial:
\[
W_0(by^2)=
(K-\Pi_{50}K)(y^2)
-(y-p(y^2))\frac{\int(K-\Pi_{50}K)\sqrt x\,dx}{\mathfrak n}.
\]
The scalar source measure is \(2dy/y\), with an exact fourth-order zero in the source polynomial.

The implementation imports only the frozen polynomial helpers in [the earlier pilot](scalar-field-pilot.py). It uses the same positive sinhc source truncations, of orders 600 and 120, and the same exact integer or half-integer source integration. It computes \(J=0,\ldots,9\), doubling every positive row; \(J=\pm10\) have zero continuous source mass. No general quadrature, Kloosterman matrix, denominator cutoff, or inverse is evaluated.

At 4096-bit Arb precision, the finite center retains 2698 relative accuracy bits. The largest integrated polynomial degree remains 4484. A complete run takes about eight seconds on the execution host.

## Error for the new profile

The projection error constants are rederived for \(\Xi\). The canonical rank-lift estimates imply

\[
|\psi(t/b)|\frac{\int_\ell^u|\psi|dx}{\mathfrak n}
\le192\sqrt3\,N\rho_E(t/a)^N.
\]

Together with the ordinary evaluation bound, this gives
\[
\|\Xi|_{t/b}\|\le334N^2\rho_E(t/a)^N.
\tag{10}
\]
The same bound dominates the ordinary nonzero-row evaluations. In particular
\(\Lambda=334N^2 62^N\) is valid throughout the source interval.

Put \(m=801\) and \(d_m=\zeta(2m)(16\pi^2e)^m/(2m)!\). As in the scalar theorem, but now using (10),
\[
|W_{M,J}(t;e)|
\le \frac{8\pi^4}{3}e(b+U\Lambda)
+d_m(b^m+U^m\Lambda).
\tag{11}
\]
This combines the complete real kernel bound with its Taylor remainder before and after the augmented projection. The old square-root polynomial projection constant is not used.

The source polynomial error follows by multiplying the four-factor sinhc tail by (11) and the exact positive mass
\(\sum_J\int(E^2-J^2)d\omega_J\).
The field Taylor error uses the independent positive bound
\[
\|q^{(1)}d\omega\|_{\rm TV}
\le32\pi^4\!\sum_J\int(E^2-J^2)d\omega_J\,
e^{2(\alpha_a+\alpha'_a)\sqrt b}.
\]

For the actual-source error, retain
\[
|q_a^{\rm vac}-q^{(1)}_{a}|
\le512at\,e^{2\pi\sqrt{at}}
\]
from the inherited vacuum estimate, including the nonzero-spin continued source uncertainty. Let
\[
R=\rho_E(1/10)=\frac{53+20\sqrt7}{3}.
\]
The augmented source phase is increasing, since its minimum derivative on the source interval is
\[
\frac{\pi}{\sqrt{1/10}}
-\frac{51/100}{\sqrt{(9/40-1/10)(6/25-1/10)}}
>6.079.
\tag{12}
\]
Consequently the complete correlated field error is bounded by
\[
\mathcal E_{\rm vac}
\le\frac{8\pi^4}{3}e\,
1536ab^2e^{2\pi\sqrt{ab}}\left[b+334UN^2R^N\right].
\tag{13}
\]
This uses the actual source and the correction it induces, as one linear pairing. It does not substitute a different correction while retaining the old source.

| Error | Certified upper bound |
| --- | ---: |
| Internal finite-center arithmetic radius | \(1.97\cdot10^{-611}\) |
| Finite sinhc source replacement | \(2.438\cdot10^{-13}\) |
| All-denominator field Taylor tail | \(1.768\cdot10^{-178}\) |
| Actual-source field minus complete denominator-one-source field | \(3.535\cdot10^{183}\) |

These four quantities are recorded separately. The finite center is serialized with 320 significant digits, making its decimal rounding negligible compared with the finite source truncation. No claim of arbitrary-accuracy actual vacuum evaluation is made.

## Signed cancellation and finite comparison

Each entry is the contribution of one signed input row; positive rows have multiplicity two.

| \(|J|\) | Contribution |
| ---: | ---: |
| 0 | \(+2.72136558570108144\cdot10^{202}\) |
| 1 | \(-8.79922306999580927\cdot10^{201}\) |
| 2 | \(-1.92576295940270063\cdot10^{201}\) |
| 3 | \(-1.26714031328007409\cdot10^{200}\) |
| 4 | \(-1.35031153762305960\cdot10^{198}\) |
| 5 | \(+1.45344622523618359\cdot10^{196}\) |
| 6 | \(+5.74962738964194414\cdot10^{193}\) |
| 7 | \(+1.07822170550034523\cdot10^{190}\) |
| 8 | \(+1.96318716754708672\cdot10^{184}\) |
| 9 | \(-6.09515715796353700\cdot10^{176}\) |

There is substantial cancellation between the scalar row and the first two nonzero spin rows. The signed total in (1) remains positive. At this same output point, the [earlier degree-12 square-root profile](scalar-field-pilot.md) gave approximately \(1.13665\cdot10^{195}\). Thus increasing to degree 50 by this rank lift does not reduce this particular point value. This point comparison does not order the complete field norms or inverse energies.

## Finite norm lower bound

The actual profile has a finite total-variation bound obtained from the ordinary and rank-lift numerator estimates:

\[
T_f\le3300ab^2e^{S_0a}
+\frac{3v^2a}{1/5}\left[
1760a^2N^2R^{50}
+64880640a^2N^{3/2}R^{51}
\right]e^{S_0a},
\qquad S_0=4\pi/\sqrt{10}.
\tag{14}
\]

This gives \(T_f<6.779\cdot10^{267}\). Since the rank moment is exactly zero, the complete scalar derivative bound is
\[
|F'(e)|\le8\pi^2\zeta(2)U T_f
<2.113\cdot10^{271},\qquad F=(R_Cf)_0.
\tag{15}
\]

The proof is the real sine inequality applied to the scalar kernel, followed by absolute denominator summation. It concerns the actual profile, not merely the denominator-one center.

Let A be the positive certified lower endpoint in (1), B the derivative upper bound, and take a downward-rounded \(\delta\le A/(2B)\). The code obtains
\(\delta=1.30337122867035\ldots\cdot10^{-70}<C/2\).
On \([C-\delta,C]\), \(F\ge A/2\), giving
\[
\|F\|_{L^2((0,C),de/e)}
\ge\frac A2\sqrt{\delta/C}.
\tag{16}
\]
Its certified logarithm exceeds \(100\pi\) by \(67.6058781706\ldots\). This proves (2) using an interval strictly away from the scalar origin.

## Reproduction and review

The source is [scalar-rank-pilot.py](scalar-rank-pilot.py), with [primary certificate](scalar-rank-pilot.json) and [stronger precision replay](scalar-rank-pilot-replay.json). From the unit directory:

    uv run --no-project --with python-flint==0.9.0 python -B output/scalar-rank-pilot.py
    uv run --no-project --with python-flint==0.9.0 python -B output/scalar-rank-pilot.py --bits 4608 --replay output/scalar-rank-pilot.json --output output/scalar-rank-pilot-replay.json

The certificates record the script and analytical dependency hashes, both projection-normalization checks, all signed row contributions, every error term, the finite derivative argument, and arithmetic versions. The replay requires matching source versions and parameters before checking interval overlaps. It uses one thread and performs no quadrature or inverse computation.

The code and mathematical derivation were independently read, including the factor-b cancellation in the augmented projection, half-power shell integrals, residual norm, source sign, scalar measure, new evaluation norm, source endpoint phase, Taylor prefactor, and actual-profile total variation. The independent run reproduced the finite center. Final metadata and stronger-precision checks are recorded with the frozen certificates.
