# Gaussian measure design and exact repair

Date: 2026-09-29. This branch seeks a Gaussian/Fourier certificate with the favorable complete-vacuum sign and global primary positivity. It uses the full spectrum and all-real-charge target in [the problem](../../../input/problem.md). The target \(\kappa<0.402044\) is not reached. The concrete result is an exactly checked finite-charge certificate that validates the design and repair procedure. Its gap ratio is far above the established asymptotic κ cap; it supplies no new bound on κ.

## Fourier family

Use the entire Gaussian representation in [the Fourier note](../../nonlocal-angular-dual/literature/fourier-cone.md). Put \(E=(p^2+q^2)/2\), \(t=4\pi E\), and

\[
f(p,q)=e^{-2\pi E}P(4\pi E),\qquad
P(t)=\sum_{n\text{ odd}}c_nL_n(t).
\tag{1}
\]

The two-dimensional Fourier transform uses \(e^{-2\pi i(pk+ql)}\). To verify its action directly, the Laguerre generating function gives

\[
\sum_{n\ge0}z^ne^{-\pi(p^2+q^2)}L_n(2\pi(p^2+q^2))
=\frac1{1-z}\exp\!\left[-\pi\frac{1+z}{1-z}(p^2+q^2)\right].
\]

Fourier transformation replaces \(z\) by \(-z\). Thus every term in (1) is Fourier odd. The function is entire, and its polynomial-times-Gaussian decay permits absolute spectral swapping for every target spectrum. Each finite polynomial is a finite-order distribution in Gaussian temperature at \((z,w)=(1,1)\). The polynomial degree can depend on \(A=(c-1)/24\); it need not remain fixed in an eventual large-charge construction.

The sufficient primary sign condition is simply

\[
P(t)\ge0\quad(t\ge T),\qquad g=\frac{T}{4\pi}.
\tag{2}
\]

It controls every real primary momentum, and hence every allowed integer spin. Define the normalized complete-vacuum value

\[
v_A[P]=P(-8\pi A)-2e^{-2\pi}P(4\pi(1-2A))
+e^{-4\pi}P(4\pi(2-2A)).
\tag{3}
\]

The actual vacuum is \(e^{4\pi A}v_A[P]\). Therefore (2) and \(v_A[P]>0\) exclude a gap \(E_1\ge g\), with both vacuum null-state subtractions retained. This is the same sign convention as the Fourier note: vacuum plus primary sum equals zero.

## Exact repair criterion

A sampled polynomial can have a small negative interval between sample points or near an almost-double tail root. A useful correction remains inside the Fourier-odd space:

\[
-L_1(t)=t-1>0\quad(t>1).
\]

For a proposed polynomial \(P_0\) with positive leading coefficient, and \(T>1\), define

\[
R_T(P_0)=\sup_{t\ge T}\left[-\frac{P_0(t)}{t-1}\right]_+.
\tag{4}
\]

This supremum is finite. Its finite stationary candidates are roots of \((t-1)P_0'(t)-P_0(t)\), together with the endpoint. For rational coefficients, exact real-root isolation and interval evaluation can bound it without a grid assumption.

Write \(s=e^{-2\pi}\). The vacuum cost of the correction is strictly positive:

\[
v_A[L_1]=(1-s)^2(1+8\pi A)+8\pi s(1-s)>0.
\tag{5}
\]

Consequently the explicit sufficient criterion

\[
R_T(P_0)\le\epsilon<\frac{v_A[P_0]}{v_A[L_1]}
\tag{6}
\]

produces a sign-favorable certificate

\[
P=P_0+\epsilon(t-1),\qquad
P\ge0\text{ on }[T,\infty),\qquad v_A[P]>0.
\]

This repair is not a proof that every sampled candidate can be corrected within its vacuum budget. It succeeds only after both inequalities in (6) are certified. The implemented verifier equivalently checks the corrected polynomial's entire half-line by exact root counting.

## Certified finite-charge example

At \(A=10\), hence \(c=241\), the [coefficient record](certificate.json) contains exact rational coefficients for an odd-Laguerre polynomial of degree 19. The correction is \(\epsilon=10^{-10}\). The exact rational threshold is

\[
T=\frac{11309733553}{50000000},\qquad
\frac{T}{4\pi}=18.0000000001221424\ldots.
\]

The rational polynomial has positive leading coefficient, positive value at \(T\), and exactly zero real roots in \([T,\infty)\). Therefore the primary coefficient is strictly positive on the entire required half-line, without a spin or energy cutoff. A 384-bit Arb evaluation proves

\[
v_{10}[P]=0.99999997457660317549\ldots>0.
\]

The corresponding finite-charge ratio is \(g/(2A)=0.90000000000610712\ldots\). This is a benchmark of the complete certification chain, not progress beyond the established universal gap bound and not an all-large-real-charge theorem.

The uncorrected sample candidate had a genuine narrow negative interval near \(t=266.1947\), despite a dense normalized residual of only about \(-4.54\times10^{-9}\). Exact root isolation found its two bounding simple roots, approximately 266.19411486 and 266.19522725. The correction removes this interval while spending only about \(2.51\times10^{-8}\) of the normalized vacuum budget. The uncorrected candidate is not used as a certificate.

## Design calculation

[The Python designer](design.py) uses a vacuum-normalized odd-Laguerre basis, sampled primary constraints, and linear sufficient tail constraints \(P^{(k)}(T_{\rm tail})\ge0\) for all derivative orders. In exact arithmetic those derivative constraints imply positivity for all \(t\ge T_{\rm tail}\), by Taylor expansion. Machine-precision feasibility alone does not verify them. The designer marks its output as design only and rejects a failed dense check.

The initial target runs at \(A=10\), \(\kappa=0.4\), and degrees 49 and 99 failed numerically in HiGHS, returning no candidate. This is not an infeasibility result. A nominal degree-49 candidate at \(\kappa=0.8\) had a normalized dense minimum near \(-0.0668\) and was rejected as a certificate. An attempt to repair and exactly audit that degree-49 polynomial was terminated after more than five minutes of computation without a returned result; it supplies neither a certificate nor an impossibility conclusion. These failures are preserved as design limitations, not interpreted as bounds on the functional family.

[The arbitrary-precision Wolfram designer](design.wl) requests 80-digit Simplex optimization, a supported configuration in the [official LinearOptimization documentation](https://reference.wolfram.com/language/ref/LinearOptimization). The local kernel did not reach the first print statement: it produced no output and remained at zero reported CPU for more than two minutes. That process was terminated. No Wolfram optimization result is asserted.

[The exact verifier](certify.py) reconstructs a candidate, converts its stored coefficients to exact rationals, applies the correction, isolates/counts all real polynomial roots above the threshold, and checks (3) with Arb. Run

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/gaussian-measure/certify.py
```

The replay exits zero and writes the coefficient record. The exact rational certificate remains valid independently of the original floating-point optimization. Regenerating a design may depend on the numerical library versions. The separate [record verifier](verify_record.py) reads the existing rational coefficients and uses only exact polynomial arithmetic and Arb, without rerunning optimization:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/gaussian-measure/verify_record.py
```

This independent replay also exits zero. It checks odd Laguerre indices, the complete half-line root count and sign, and the full vacuum inequality.

## Remaining issue

No charge-dependent family is certified at \(\kappa<0.402044\), and there is no asymptotic argument covering all sufficiently large real \(A\). The concrete continuation is to solve the Gaussian coefficient problem with reliable high precision, use the exact repair budget (6), and then identify an analytic degree-versus-charge family. Finite-charge feasibility by itself cannot establish the required asymptotic quantifiers. This branch has not proved a restricted impossibility theorem for the remaining Gaussian class.
