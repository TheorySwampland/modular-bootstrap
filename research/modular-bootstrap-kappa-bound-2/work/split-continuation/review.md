# Independent split review

The bounded transport obstruction passes independent mathematical and arithmetic review: no mass-preserving same-spin redistribution within radius \(1/5\) of the original rational bulk energies can satisfy all 121 old equations and the chosen additional equation. The vacuum and gap pin stay fixed. This excludes arbitrary positive integer splitting in that transport box, including simultaneous splitting of many atoms.

The one-atom split coefficient also passes symbolic review. Independent 1,024-bit and 4,096-bit interval calculations also verify all 121 signs in [curvature.json](curvature.json): 61 atoms give a strictly negative quadratic coefficient for the chosen positive holdout residual, and 60 give a strictly positive coefficient. These signs hold throughout the isolating cube of the [exact 121-equation root](../nonlinear-crossing/README.md).

A separate certificate also proves a genuine integer split with fixed energy separation \(1/5\) that preserves all 121 old equations exactly and strictly decreases the extra residual. The extra residual remains positive.

The curvature signs are local descent statements. They do not prove that a finite split reaches the additional equation, preserves the spectral inequalities at that endpoint, or admits indefinite continuation. The obstruction is restricted to its specified transport box; it does not prove global 122-equation infeasibility. An endpoint outside that box would still require its own existence certificate.

The review read the unit's [entry](../../ENTRY.md) and [problem](../../input/problem.md) in full, the existing exact-root proof, and the current [model](model.py) and [curvature implementation](curvature.py). A second reviewer independently checked the split formula and endpoint certification strategy.

## Transport obstruction

The [obstruction implementation](obstruction.py) and [certificate](obstruction.json) agree with the independently reconstructed bounds below. Their recorded source and model hashes match the reviewed files.

Let \(f\) denote the 121 old scaled crossing equations, \(F\) the chosen extra scaled equation, and \(E^0\) the rational bulk-energy vector in the immutable CSV. The rational center need not solve the old equations exactly. Define exact quantities

\[
A=J_f(E^0),\qquad
w=J_F(E^0)A^{-1},\qquad
v=\lambda_{\mathrm{extra}}\max(V(z),V(Sz))>0,
\]

and the affine residual functional

\[
\mathcal L=\frac{F-wf}{v}.
\]

Its fixed vacuum and pin contribution is independent of every movable bulk energy. Let \(g_j(E)\) be the contribution from the jth original bulk row, including its full original multiplicity. Since \(wA=J_F(E^0)\),

\[
g_j'(E_j^0)=0
\]

for each j exactly. This cancellation follows from the inverse identity, not from rounded first-derivative residuals. The code's check that first-coefficient enclosures contain zero is only a consistency check.

Redistribute row j into descendants with the same spin and nonnegative relative weights \(\theta_{ja}\), with \(\sum_a\theta_{ja}=1\), at energies \(E_j^0+t_{ja}\), where \(|t_{ja}|\le r\). The functional changes by

\[
\sum_{j,a}\theta_{ja}\bigl[g_j(E_j^0+t_{ja})-g_j(E_j^0)\bigr].
\]

No condition on the weighted mean displacement is needed. For Taylor coefficients \(c_{kj}=g_j^{(k)}(E_j^0)/k!\), every descendant contribution is bounded by

\[
\sum_{k=2}^{N}|c_{kj}|r^k+T_j(r),
\]

where \(T_j\) bounds the remaining exponential series. Averaging over descendant weights and summing over j proves

\[
|\mathcal L_{\mathrm{new}}-\mathcal L(E^0)|
\le B(r):=\sum_j\sum_{k=2}^{N}|c_{kj}|r^k+\sum_jT_j(r).
\]

In particular, the bound permits arbitrary positive integer partitions and also the larger class of positive real mass partitions. All odd coefficients from order three onward are included, so unequal integer splitting needs no special treatment.

Every kernel is a finite signed sum of exponentials. For a term \(A e^{-bE}\), with \(b>0\), a valid degree-N remainder for \(|t|\le r\) is

\[
|A|e^{-bE_j^0}e^{br}\frac{(br)^{N+1}}{(N+1)!}.
\]

The implementation applies this bound separately to both sides of every crossing equation, includes the absolute row-functional weights, and divides by the fixed positive v. This is valid even when the low Taylor coefficients involve substantial cancellation. The degree is 48; no infinite series is truncated without a remainder bound.

The center is evaluated as \((F(E^0)-wf(E^0))/v\), including every old-center residual. The interval certificate proves

\[
\begin{aligned}
\mathcal L(E^0)&>2.79691475345\times10^{-9},\\
B(1/5)&<2.68870519687\times10^{-9},\\
\mathcal L(E^0)-B(1/5)&>1.08209556595\times10^{-10}.
\end{aligned}
\]

The analytic tail at radius \(1/5\) is below \(1.321\times10^{-53}\). Therefore \(\mathcal L_{\mathrm{new}}>0\) throughout the transport box. If all 121 old equations vanished, the normalized extra equation would equal this strictly positive functional and could not vanish.

The radius is measured from the original rational CSV centers. A radius stated relative to the unknown exact 121-equation root must be reduced by its localization uncertainty, for example to \(1/5-10^{-141}\). Conservation of each original mass, unchanged spin, and the fixed pin and vacuum are essential assumptions; there is no exclusion for arbitrary added mass or larger transport. The displayed unsuccessful tests at radius \(1/4\) and above only mean that this bound does not exclude them.

A separate 2,048-bit calculation reconstructed all exponentials and the vacuum through complex ball arithmetic, without importing `model.py` or `obstruction.py`. It reproduced every one of the 47 coefficient sums to the 40 printed significant digits, as well as the center, polynomial bound, remainder bound, and positive radius-\(1/5\) margin. A second reviewer independently checked the analytic remainder, the exact first-derivative cancellation, mass averaging, and the implementation's normalization.

## Parity and fixed prefix

The final README's parity extension is valid. For the real part of either side of a full crossing equation, the kernels of spin \(+J\) and \(-J\) both contain \(\cos(2\pi xJ)\). Descendants of the two signs may therefore move independently: after dividing each descendant mass by the original pair mass \(2n\), their combined nonnegative weights still sum to one, and the same transport estimate applies. A zero of the full complex equations must also be a zero of these real parts. Thus the transport obstruction does not require parity, although the certified endpoint does preserve it. The original group mass and spin conservation assumptions remain in force.

The frozen-prefix corollary also follows with the stated signs. A nonzero positive addition \(\nu\) supported at \(E\ge6\), with finite displayed thermal sums, has \(P_\nu(1/2)>0\) and

\[
2P_\nu(2)\le2e^{-18\pi}P_\nu(1/2)<P_\nu(1/2).
\]

Its contribution to \(R(2i)\) is therefore strictly negative. Since the old exact prefix already has \(R(2i)=0\), no positive addition keeping that prefix fixed can restore the anchor equation, regardless of spin or parity. This agrees with the [positive tail identity](../infinite-primal-mechanism/tail-completion.md) and does not exclude moving existing mass or using finite truncations of an unknown exact spectrum, which leave a positive anchor residual when a nonzero positive tail is removed.

## Formula

Write \(\alpha=n_1/n\), \(b=n_2/n=1-\alpha\), where \(n=n_1+n_2\) and both parts are positive integers. Let \(g_i(E)\) include the original multiplicity and, for nonzero spin, both members of the equal-multiplicity opposite-spin pair. The replacement contribution is

\[
\alpha g_i(E+bs)+b g_i(E-\alpha s).
\]

The same split must be applied to both signs of the spin; the multiplicities \(n_1,n_2\) are per sign. At coincidence,

\[
\partial_s f_i=0,\qquad
\partial_s^2 f_i=\alpha b\,g_i''.
\]

Let \(A\) be the old 121 by 121 energy Jacobian at its exact root. Its nonsingularity follows from the existing contraction certificate. The implicit function theorem supplies 121 common base energies \(x(s)\) retaining every old equation for sufficiently small \(s\). Differentiation gives

\[
x'(0)=0,\qquad
x''(0)=-\alpha b\,A^{-1}g_{\mathrm{sample}}''.
\]

For the added residual \(G\), the coefficient of \(s^2\) is therefore

\[
\beta=\frac{\alpha b}{2}
\left[g_{\mathrm{extra}}''-J_{\mathrm{extra}}A^{-1}g_{\mathrm{sample}}''\right].
\]

This equals the implemented factor \(n_1n_2/(2n^2)\). All sample derivatives must use the same positive row scale; a positive normalization of the added equation does not change the coefficient's sign.

If \(n\) is odd and the split uses floor and ceiling halves, its cubic coefficient is generally nonzero:

\[
\frac{\alpha b(b-\alpha)}6
\left[g_{\mathrm{extra}}'''-J_{\mathrm{extra}}A^{-1}g_{\mathrm{sample}}'''\right].
\]

Thus an unequal integer split must not be treated as an analytic function of \(s^2\) across zero. Its asymmetry may be numerically tiny, but is mathematically present.

## Arithmetic

The independent calculation parsed the immutable CSV and sample manifest directly. It rebuilt every primary derivative from

\[
\operatorname{Re}\exp[-2\pi y E+2\pi i xJ]
\]

and rebuilt the vacuum with \((1-q)(1-\bar q)\), using complex ball arithmetic. It did not import the split or nonlinear model. Every bulk energy was independently enclosed by its rational CSV center plus the interval \([-10^{-141},10^{-141}]\). Both transformed coordinates of \(-1/z\) were retained. The sample rows used the documented positive row scaling before inversion.

All 121 computed quadratic coefficient enclosures overlap the saved enclosures after conversion to the same holdout normalization, and all 121 signs agree. The independent unscaled holdout residual encloses \(2.1317186170392370\ldots\times10^{81}\). Its positive vacuum normalization encloses \(7.6216789031693301\ldots\times10^{89}\), yielding the recorded relative residual \(2.7969147534578010\ldots\times10^{-9}\).

As a separate center check, a 4,096-bit point calculation gives the same 61 negative and 60 positive signs. A direct 4,096-bit interval matrix inverse over the original cube produces much wider enclosures and does not determine the signs; this also occurs when evaluating the canonical model at that precision. Replacing that inverse by the rigorous preconditioned solve `J.solve(I, algorithm="precond")` gives a successful independent 4,096-bit interval verification over the full cube, again with 61 negative and 60 positive coefficients. The inconclusive default-inverse run does not contradict either successful certificate: increasing precision alone does not guarantee a tighter enclosure from a matrix algorithm. The actual sign claim rests on the successful interval inequalities over the full cube, not on the point check.

For example, bulk index 114, with rational-center energy 52 and absolute spin 10, has unnormalized coefficient

\[
\beta=-3.57584501373105955\ldots\times10^{80}.
\]

Its quadratic predictor gives a split near 2.4416060673. This is a heuristic scale, not a certified endpoint; eliminating the old equations also moves the common energies, and the quadratic prediction omits higher derivatives.

## Certified finite split

The [endpoint certificate](endpoint.json), [rational center](split-center.csv), and [implementation](endpoint.py) establish an exact old-121-equation solution after splitting bulk index 85, whose original energy is 45 and absolute spin is 1. The original per-sign multiplicity is even, so its two positive integer parts are exactly equal. The two energies have fixed separation \(s=1/5\). Both signs of the spin are split identically.

There are 121 common energy coordinates; the two descendants share one common coordinate and have fixed offsets. Consequently the corresponding old-equation Jacobian column is the sum of the two physical-energy columns. Every mixed derivative with respect to different common coordinates remains zero. Summing the two physical diagonal-Hessian majorants gives a valid majorant for their common coordinate. An interval box that instead varies the two physical energies independently is larger than the common-coordinate cube, so it safely encloses the additional residual and purity margin.

The contraction proof certifies a unique common-energy root within radius \(10^{-113}\) of the stored rational center, with

\[
\eta<1.167\times10^{-115},\qquad
q<1.080\times10^{-95},\qquad
\frac{\eta+qr}{r}<0.01167<1.
\]

This uniqueness holds at the fixed separation in the specified common-coordinate cube. It does not assert uniqueness among arbitrary 122-energy spectra or a validated connecting path from the unsplit root.

A separate 2,048-bit complex-exponential reconstruction read `split-center.csv` directly. It verified the pin, spin and integer-mass partition, coordinate tags, and exact rational separation before assembling its own old-equation Jacobian. Its center Newton step, extra residual, and purity margin reproduce the saved 40-significant-digit enclosures. Using the looser cosine-free Hessian bound gives \(q<1.137\times10^{-95}\), which independently proves the same strict contraction and self-map.

Throughout the certified cube, every bulk energy exceeds both energy 6 and its absolute spin by more than 16.2499. The unit scalar pin remains fixed at energy 6. Positive integer multiplicities and integer spins are unchanged apart from the verified partition. Thus purity, exact gap, exact T invariance, finite support, and thermal convergence are preserved. The retained equation at \(2i\), together with the strict bulk gap, proves the same strict thermal cap by the [existing anchor argument](../nonlinear-crossing/README.md#spectral-property).

The new normalized extra residual obeys

\[
R_{\mathrm{new}}=2.79619121492206405\ldots\times10^{-9}>0,
\]

and is strictly below the complete isolating interval for the unsplit exact root. Its fractional decrease is

\[
\frac{R_{\mathrm{old}}-R_{\mathrm{new}}}{R_{\mathrm{old}}}
=0.00025869166546548\ldots.
\]

The largest physical energy displacement from the original rational centers is below 0.120625, including the isolating radius, so this split lies inside the separately excluded radius-\(1/5\) transport box. Its failure to satisfy the added equation is consistent with that obstruction. The failed numerical continuation trials beyond the certified point are exploratory output; solver failure is not an infeasibility proof.

## Additional equation criterion

The simplest rigorous endpoint test uses the 122 actual atom energies as independent variables after a nonzero split. Keep the gap pin fixed and retain all old equations plus the chosen holdout equation. Fix the integer multiplicities and spins, including the positive integer partition of the split row. The Jacobian then has 122 columns, while all mixed energy second derivatives vanish exactly as in the existing proof.

For a rational candidate center \(E_0\), certify the inverse \(C=J(E_0)^{-1}\). With a cube radius \(r\) and componentwise absolute Hessian majorants \(H_{ij}(r)\), prove

\[
\eta=\|Cf(E_0)\|_\infty,\qquad
L=\max_k\sum_i|C_{ki}|\sum_jH_{ij}(r),\qquad
rL<1,\qquad \eta+r^2L<r.
\]

These inequalities prove a unique exact 122-equation root in the cube. The cube must also keep every movable energy strictly above the fixed gap and above its absolute spin. Integer multiplicity, integer spin, parity, local finiteness, and thermal convergence are then immediate. Because the old sample includes \(2i\), its exact anchor equation and the strict bulk gap also give the same strict thermal cap analytically.

The transformation from a common mean and split \((E,s)\) to \((E+bs,E-\alpha s)\) has determinant \(-1\). Thus using the physical energies loses no local rank information and avoids mixed Hessians. A direct endpoint certificate proves the finite solution even without a certified connecting branch. Claiming continuation along a branch would additionally require overlapping validated boxes or another connecting argument.

No finite spectrum at this positive central charge is fully modular, by the existing cusp-asymptotic argument. A successful endpoint would therefore establish only one further exact sampled equation.
