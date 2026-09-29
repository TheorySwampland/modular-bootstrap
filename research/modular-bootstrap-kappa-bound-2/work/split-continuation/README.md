# Integer split continuation

This investigation gives both a genuine finite split and a quantitative obstruction to fitting a chosen 122nd equation. An integer atom can be split into two distinct real energies while retaining all 121 old full-\(S\) equations, the pin at \(E=6\), purity, and the thermal cap. The chosen unfitted residual decreases by approximately **0.02587%**, but remains positive. More strongly, **no redistribution preserving each original atom's mass and spin can fit all 122 equations if every descendant energy stays within \(1/5\) of its original rational energy**. This includes arbitrarily many positive integer splits, not just the tested half-split.

The obstruction concerns a bounded neighborhood of this particular finite candidate. It is neither global infeasibility of the 122 equations nor a universal \(\kappa\) bound. No 122-equation root was constructed.

## Target

The starting object is the [certified exact 121-equation root](../nonlinear-crossing/README.md) at \(a=30\), \(\kappa=1/5\). Its real bulk energies differ from the immutable [rational CSV](../adaptive-crossing/adaptivepc121-integer.csv) by at most \(10^{-141}\), with fixed positive integer multiplicities and spins.

The additional point is deliberately the worst relative residual on the prior independent local grid:

\[
z_h=\frac{63}{512}+i\frac{1831}{2048}.
\]

The old exact root has

\[
\frac{R(z_h)}{\max\{V_{30}(z_h),V_{30}(Sz_h)\}}
\in[2.7969147534578010291576560614540\ldots]\times10^{-9}>0.
\]

The problem retains this nontrivial defect; it does not manufacture an easy extra point near an accidental zero.

## Certified finite split

The original bulk atom at \((E,J)=(45,1)\), with zero-based bulk index 85, has an even per-sign integer multiplicity n. It is replaced by two parity pairs of multiplicity \(n/2\) at energies separated by exactly \(1/5\). All other integer multiplicities and spins stay fixed. The 121 common energy coordinates adjust so that every old crossing equation remains exact.

[split-center.csv](split-center.csv) records exact rational energy centers, the fixed positive integers, and which physical energies share a common movable coordinate. The two split atoms share coordinate 85. [endpoint.py](endpoint.py) certifies a unique solution of the 121 old equations in a common-energy cube of radius \(10^{-113}\). The exact real energies are specified by these equations and the cube, not asserted to equal the recorded rational centers.

[endpoint.json](endpoint.json) proves

\[
\begin{aligned}
\|J^{-1}f\|_\infty&<1.167\times10^{-115},\\
q_{\rm contraction}&<1.080\times10^{-95},\\
\frac{\eta+q_{\rm contraction}r}{r}&<0.01167<1.
\end{aligned}
\]

The proof is the same exact-inverse Banach argument as the preceding nonlinear certificate. The Jacobian column for the shared energy coordinate is the sum of the two physical columns. Mixed common-coordinate derivatives still vanish; summing the positive physical Hessian majorants provides a valid bound for the merged column.

This spectrum has 238 signed-spin support points including the fixed unit pin. The smallest purity/gap margin is above 16.24998, and every physical energy moves by less than 0.120625 from its original rational center. Thus it lies strictly inside the forbidden \(1/5\) transport box described below. Its exact old anchor at \(2i\) implies \(P(1/2)<M_{30,6,2}(0)\).

At the extra point, interval evaluation throughout the common-energy cube proves

\[
0<\frac{R_{\rm split}(z_h)}{\max(V(z_h),V(Sz_h))}
\approx2.79619121492206405187\times10^{-9}
<\frac{R_{\rm old}(z_h)}{\max(V(z_h),V(Sz_h))}.
\]

The certified fractional improvement is approximately \(0.0002586916655\). This proves that real energy movement with integer splitting can reduce an additional residual while preserving the existing exact equations. It does not cancel that residual.

## Split curvature

For a per-sign multiplicity \(n=n_1+n_2\), let the two energies be

\[
E_1=e+\frac{n_2}{n}s,\qquad
E_2=e-\frac{n_1}{n}s.
\]

This preserves the weighted mean and cancels the first derivative in s at coincidence. Write J for the 121-equation energy Jacobian at the exact old root, \(H_{:,j}\) for the signed second derivative of its jth original atom contribution, and \(J_h,H_{h,j}\) for the corresponding extra-point derivatives. After adjusting the common energies to preserve the old equations, the extra residual has quadratic coefficient

\[
\beta_j=\frac{n_1n_2}{2n^2}
\left(H_{h,j}-J_hJ^{-1}H_{:,j}\right).
\]

Each sample derivative includes its original positive row normalization. The displayed coefficient may then be divided by the fixed extra-point vacuum normalization. For odd n with a floor/ceiling split, the cubic term need not vanish; the calculation does not assume analyticity in \(s^2\).

[curvature.py](curvature.py) evaluates the formula over the entire certified old-root energy cube. [curvature.json](curvature.json) certifies 61 negative and 60 positive coefficients. Favorable local signs therefore exist, but their magnitudes do not justify extrapolating to a zero of the extra equation. For the selected atom, the normalized coefficient is approximately \(-1.9346917863\times10^{-11}\). A quadratic zero estimate would require separation about 12.02 and a common-energy correction of infinity norm about 232, well beyond a controlled small-step argument.

[continue.py](continue.py) made two bounded numerical attempts, with at most 16 Newton iterations per fixed separation. The selected atom converged for \(s=0.02,0.05,0.1,0.2\); the attempt at 0.3 stopped at the iteration limit. The largest-curvature atom, at \((52,10)\), did not converge at 0.02. These failures are numerical diagnostics, not proofs that a branch ends or that a 122-equation root is absent. In particular, a fold could require a different continuation parameter. The saved [first branch](branch-85.json) supplies the rational center used in the rigorous endpoint certificate; the [second branch](branch-114.json) records the unsuccessful attempt.

## Transport obstruction

Let \(E^0\) be the original rational energies. Write f for the 121 row-scaled residuals, h for the similarly scaled extra residual, and let

\[
J=Df(E^0),\qquad
w=Dh(E^0)J^{-1},\qquad
v_h=\lambda_h\max(V(z_h),V(Sz_h))>0.
\]

The exact scalar linear functional

\[
\mathcal L(F)=\frac{h-wf}{v_h}
\]

annihilates every first energy derivative at \(E^0\). If the old 121 equations hold, \(\mathcal L(F)\) equals the vacuum-relative extra residual. The computation includes the small old residual \(f(E^0)\); it does not mistake the rational center for the exact old root.

For the jth original atom, let \(g_j(E)\) be its contribution to \(\mathcal L\), including its full original parity-pair multiplicity. Then \(g_j'(E_j^0)=0\) exactly. For a radius r, a degree-48 Taylor expansion gives

\[
|g_j(E_j^0+\delta)-g_j(E_j^0)|
\le\sum_{k=2}^{48}|c_{kj}|r^k+T_j(r),
\qquad |\delta|\le r.
\]

Every \(g_j\) is a finite linear combination of real exponential kernels. For a term \(Ae^{-b\delta}\), the tail is bounded by

\[
|A|e^{br}\frac{(br)^{49}}{49!},\qquad b>0.
\]

The implementation preserves cancellation in the Taylor coefficients and uses absolute amplitudes only to bound the remainder.

Now redistribute any original atom into arbitrary positive descendants of the same spin, with total multiplicity equal to the original mass and each energy in \([E_j^0-r,E_j^0+r]\). Their normalized masses are nonnegative and sum to one. Averaging the preceding inequality gives the same bound for that entire group, regardless of how many descendants it has. Summing over original atoms therefore gives

\[
|\mathcal L(F_{\rm new})-\mathcal L(F_0)|
\le B(r):=\sum_j\sum_{k=2}^{48}|c_{kj}|r^k+\sum_jT_j(r).
\]

This applies to arbitrary positive mass distributions in these assigned energy intervals; integer spectra and one-atom half-splits are special cases. The vacuum and gap pin remain fixed. The claim permits redistribution within each original group, not arbitrary transfer of multiplicity between unrelated groups or new net mass.

The obstruction uses the real parts of the crossing equations. The real kernels for \(+J\) and \(-J\) coincide, so descendants of a nonzero-spin pair can also be averaged using their total original pair mass even if the two signs move differently. Thus the obstruction does not require the descendants to preserve parity: vanishing of the full complex equations would in particular force the excluded real equations to vanish. The constructed finite split itself does preserve parity.

[obstruction.py](obstruction.py) and [obstruction.json](obstruction.json) certify, at \(r=1/5\),

\[
\begin{aligned}
\mathcal L(F_0)&>2.79691475345780\times10^{-9},\\
B(1/5)&<2.68870519686215\times10^{-9},\\
\sum_jT_j(1/5)&<1.321\times10^{-53},\\
\mathcal L(F_{\rm new})&>1.0820955659565\times10^{-10}>0.
\end{aligned}
\]

Consequently no spectrum in this transport box satisfies both the 121 old equations and the chosen extra equation. At radius \(1/4\), this particular bound is inconclusive; it does not prove feasibility or a sharp transition. The radius is measured from the rational centers. A radius \(1/5-10^{-141}\) measured from the exact old energies is contained in the same forbidden box.

## Frozen prefix

The exact old root also cannot be completed by leaving every existing atom fixed and appending only positive mass above the gap. The [thermal tail identity](../infinite-primal-mechanism/tail-completion.md) gives, for any nonzero positive addition \(\nu\) supported at \(E\ge6\),

\[
R_{\mu+\nu}(2i)=R_\mu(2i)
-\left[2^{-1/2}P_\nu(1/2)-2^{1/2}P_\nu(2)\right]<0,
\]

provided the displayed thermal sums are finite. Indeed, \(2P_\nu(2)\le2e^{-18\pi}P_\nu(1/2)<P_\nu(1/2)\), while the old root has \(R_\mu(2i)=0\). Later positive additions cannot undo this sign. Genuine continuation must therefore move or redistribute existing mass, or change the finite-stage design before freezing a prefix. This does not obstruct truncations of an unknown exact spectrum: removing a nonzero positive tail leaves a strictly positive anchor residual.

## Verification and scope

The [independent review](review.md) reconstructs the phases and vacuum through complex arithmetic. It verifies the curvature signs at 1,024 and 4,096 bits and reproduces every degree-48 coefficient sum and the obstruction margin at 2,048 bits. Explicit preconditioned interval linear solves avoid the excessive enclosure width encountered with one default high-precision inversion path. Such excessive width is inconclusive arithmetic, not a mathematical contradiction.

All scripts write only this directory; the original rational candidate and exact-root certificate remain immutable. Exact input, source-script, and model hashes appear in the certificates. To replay from the repository root:

```sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/split-continuation/curvature.py
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/split-continuation/obstruction.py
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/split-continuation/endpoint.py
```

The first command must precede the endpoint replay because the endpoint records the current curvature-certificate digest. Optional numerical discovery is `continue.py --index <bulk-index>`; only indices 85 and 114 were used here.

This batch proves small exact mass-conserving motion and a definite local barrier for one meaningful additional observation. It leaves open a successful larger displacement, other mass allocations, extra support prepared differently, and any all-stage construction. The residual remains much larger than the gap pin's relative scale. Neither the finite decrease nor the local obstruction determines \(\kappa_*\) or endpoint attainability.
