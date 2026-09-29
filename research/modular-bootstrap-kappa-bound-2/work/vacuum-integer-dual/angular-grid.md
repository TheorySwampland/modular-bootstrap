# Growing angular grids with exact integer candidates

A rectangular family of full angular crossing values can remain exactly feasible for the actual Virasoro vacuum even when its size grows linearly with \(a\). The result below uses a fixed-width warm region inside the unit circle, angular resolution no finer than a sufficiently large multiple of \(a^{-1/2}\), and radial separation of the same order. It extends [the moving thermal theorem](thermal-resolution.md), while the [fixed angular theorem](../finite-sample-asymptotic/REPORT.md) permits arbitrary fixed observations.

The candidates are finite spectra with integer multiplicities and exact gap. They do not have full modular invariance. This is a limitation of the specified growing observation family, not a construction in \(\mathcal U_c\) or a sharp angular-resolution threshold.

## Parameter and theorem

Fix

\[
0<\ell<U<\frac{\sqrt3}{2},\qquad 0<\kappa\le1,
\qquad T=1/\ell.
\]

Put

\[
c_-={1\over U}(1-e^{-2\pi/U})^2,
\quad c_+={1\over\ell},
\quad K_0={4\over\ell},
\]

\[
\alpha={2\pi\over U(U^2+1/4)},
\qquad
\delta={2\pi(3/4-U^2)\over U}>0.
\tag{1}
\]

Choose constants \(C,c>0\) satisfying

\[
C^2\ge{U^3\over2\pi}\log\left(1+{128c_+\over c_-}\right),
\qquad
c^2\le{\alpha\over\log(1+32K_0/c_-)}.
\tag{2}
\]

For each real \(a\), choose any radial list and odd positive integer \(M=2r+1\) with

\[
\ell=v_1<v_2<\cdots<v_L\le U,
\qquad v_{k+1}-v_k\ge {C\over\sqrt a},
\qquad M\le c\sqrt a.
\tag{3}
\]

The requested points are

\[
w_{k,j}={j\over M}+iv_k,
\qquad -r\le j\le r,\quad 1\le k\le L.
\tag{4}
\]

**Theorem.** For every sufficiently large real \(a\), uniformly over all choices in (3), there is a finite primary measure with positive integer multiplicities, integer spin, purity, and a scalar unit atom at the exact gap \(b=\kappa a\), such that

\[
F_a(w_{k,j})=F_a(Sw_{k,j})
\qquad\text{for every point in (4)}.
\tag{5}
\]

Its non-gap support consists of at most \(LM\) points with spins \(-r,\ldots,r\) and energies

\[
E_{k,J}={a\over v_k^2}
+O\!\left(LM^2e^{-4\pi a/U}\right).
\tag{6}
\]

Opposite spins have equal energies and multiplicities. Since \(L=O(\sqrt a)\) and \(M=O(\sqrt a)\), the correction is \(O(a^{3/2}e^{-4\pi a/U})\), the support has \(O(a)\) points, and the grid contains \(O(a)\) physical observations. Under the parity ansatz, only \(L(M+1)/2\) real rows are independent; this still has order \(a\) when both grid dimensions do.

The point \(w_{1,0}=i\ell\) supplies exact crossing at the anchor \(iT\), so the candidate obeys the strict canonical cap

\[
P(1/T)<M_{a,\kappa a,T}(0).
\tag{7}
\]

A grid originally confined to a smaller interval \([v_-,U]\), with \(\ell<v_-\), can be covered by adjoining the extra angular layer \(v=\ell\). This strengthens the requested equations and adds only \(M\) observations; its fixed gap from the original radial interval eventually meets (3).

## Fourier normalization

Write

\[
V_a(z)=\sqrt y\,e^{2\pi ay}Q(z),
\quad Q(z)=|1-e^{2\pi iz}|^2,
\quad g_z(E,J)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}.
\]

For each radial layer use

\[
E_k^{(0)}=a/v_k^2,\quad D_k=e^{4\pi a/v_k},
\quad d_{k,J}={D_k\over M}z_{k,J},\qquad -r\le J\le r.
\tag{8}
\]

Here \(d_{k,J}\) is the actual multiplicity at a **single signed spin**. Opposite signs will be equal; no factor of two is hidden in (8).

Normalize the crossing row at \(w=j/M+iv\) by \(\sqrt v e^{2\pi a/v}\). Then apply the unnormalized inverse discrete Fourier transform in the angular row:

\[
(\mathcal F^{-1}h)_K=\sum_{j=-r}^r e^{-2\pi ijK/M}h_j.
\tag{9}
\]

The forward kernel in (8) carries \(1/M\), so the direct warm contribution becomes exactly

\[
G_{kl}\delta_{KJ},
\qquad
G_{kl}=\exp\left[-{2\pi a(v_k-v_l)^2\over v_kv_l^2}\right].
\tag{10}
\]

This normalization is essential: the leading unknowns \(z_{k,J}\) have order one, while the physical per-sign weight is \(D_kz_{k,J}/M\).

## Cold matrix bound

For \(w=u+iv\), its S image has height

\[
Y={v\over u^2+v^2}>v,
\]

since \(|u|<1/2\) and \(v\le U<\sqrt3/2\). A normalized cold coefficient before the inverse Fourier transform has magnitude at most

\[
{1\over M}\sqrt{Y\over v}
\exp\left[2\pi a\left({2\over v_l}-{Y\over v_l^2}-{1\over v}\right)\right].
\]

The exponent is controlled by

\[
{Y\over v_l^2}-{2\over v_l}+{1\over v}
=Y\left({1\over v_l}-{1\over Y}\right)^2
+{1-u^2-v^2\over v}
\ge {3/4-U^2\over U}.
\tag{11}
\]

Also \(\sqrt{Y/v}\le1/\ell\). Each raw coefficient is therefore at most \(e^{-\delta a}/(M\ell)\). Summing the \(M\) terms in (9), then the \(LM\) input columns, gives the explicit operator bound

\[
\|\mathcal K_a\|_\infty\le {LM\over\ell}e^{-\delta a}
\tag{12}
\]

for the transformed cold matrix. Thus the full normalized matrix is

\[
A_a=G\otimes\mathrm{Id}_M-\mathcal K_a.
\tag{13}
\]

The inverse Fourier transform does not introduce an unaccounted norm factor: its factor \(M\) is already included in (12).

## Positive actual-vacuum source

Move the vacuum and the unit scalar pin to the right side of the normalized crossing equations. At angular row zero, the cold vacuum gives exactly

\[
c_v={1\over v}(1-e^{-2\pi/v})^2,
\qquad c_-\le c_v\le c_+.
\tag{14}
\]

At a nonzero angular row, its magnitude is at most

\[
K_0\exp\left[-{2\pi a u^2\over v(u^2+v^2)}\right]
\le K_0e^{-\alpha a j^2/M^2}.
\tag{15}
\]

The full physical vacuum phase is retained inside \(Q(Sw)\le4\). Therefore the sum of all nonzero angular cold-vacuum rows is at most

\[
2K_0\sum_{j\ge1}e^{-\alpha j^2/c^2}\le {c_-\over16},
\tag{16}
\]

by (2) and the geometric bound \(\sum_{j\ge1}r^{j^2}\le r/(1-r)\).

The normalized warm vacuum is bounded by \(4e^{-2\pi a(1/U-U)}\). The normalized pin crossing is bounded by \((1+1/\ell)e^{-2\pi a/U}\). Their inverse-Fourier errors are thus at most \(M\) times those bounds, which tend uniformly to zero because \(M=O(\sqrt a)\).

Let \(b_a\) be the exact transformed source, and let \(z^0_{k,J}=c_{v_k}\). Equations (14)–(16) give, for every sufficiently large real \(a\),

\[
\|b_a-z^0\|_\infty\le {c_-\over8}.
\tag{17}
\]

This is a bound for the actual vacuum source, not a replacement by a point source or a formal Cardy density.

## Uniform positive real solution

The radial Gaussian offdiagonal row sum obeys

\[
\sup_k\sum_{l\ne k}G_{kl}
\le2\sum_{n\ge1}e^{-2\pi C^2n^2/U^3}
\le {c_-\over64c_+}.
\tag{18}
\]

Since \(LM=O(a)\), (12) is eventually bounded by the same quantity. Consequently

\[
\|A_a-\mathrm{Id}\|_\infty\le {c_-\over32c_+}\le1/32.
\]

The unique exact solution \(z=A_a^{-1}b_a\) satisfies

\[
\|z-z^0\|_\infty
\le {c_-/8+c_-/32\over1-1/32}
={5c_-\over31}<{c_-\over4}.
\tag{19}
\]

The transformed matrix is real: the raw rows at \(j\) and \(-j\) have conjugate kernel coefficients, and the inverse Fourier sum pairs them. It commutes with simultaneous reflection of output and input spin indices. The transformed source is real and even. Uniqueness therefore makes \(z\) real and even, and (19) makes all its entries strictly positive. In particular, the per-sign real weights in (8) solve every full complex sampled equation.

## Integer count and nonlinear correction

Round each physical per-sign multiplicity to a nearest integer,

\[
n_{k,J}=\operatorname{round}(D_kz_{k,J}/M).
\tag{20}
\]

Use the same rounding choice for the two equal opposite-spin inputs, and retain the separate unit gap pin. For all sufficiently large real \(a\), every \(n_{k,J}\) is positive, and the normalized rounded coefficients

\[
\widehat z_{k,J}={Mn_{k,J}\over D_k}
\]

still obey \(c_-/2\le\widehat z_{k,J}\le2c_+\), with uniform slack.

At zero energy displacement, rounding changes one raw normalized row by at most

\[
{LM\over2}(1+1/\ell)e^{-4\pi a/U}.
\]

Indeed \(1/v+v/v_l^2\ge2/v_l\ge2/U\), and the cold height is larger than v. After (9), the residual \(\mathcal R_a(0)\) satisfies

\[
\|\mathcal R_a(0)\|_\infty
\le {LM^2\over2}(1+1/\ell)e^{-4\pi a/U}.
\tag{21}
\]

Now displace every bulk energy by a real variable \(x_{l,J}\), keeping its integer multiplicity fixed. The transformed direct contribution remains exactly separated in spin, even away from zero displacement:

\[
\sum_lG_{kl}\widehat z_{l,K}e^{-2\pi v_kx_{l,K}}.
\tag{22}
\]

Thus its energy Jacobian at zero has entries

\[
-2\pi v_kG_{kl}\widehat z_{l,J}\delta_{KJ}.
\]

The diagonal magnitude is at least \(\pi\ell c_-\), while its offdiagonal-to-diagonal row ratio is at most

\[
{4c_+\over c_-}\cdot{c_-\over64c_+}=1/16.
\tag{23}
\]

Differentiating the cold terms adds factors at most \(2\pi/\ell\), since \(Y\le1/\ell\). Their derivative row norm is a fixed constant times \(LM e^{-\delta a}\). Hence the full Jacobian has a uniformly bounded inverse for all sufficiently large \(a\).

On \(\|x\|_\infty\le1\), direct second-derivative row sums are uniformly bounded by (18) and (22). Cold second-derivative row sums are a fixed constant times \(LM e^{-\delta a}\), with only the additional bounded factor \(e^{2\pi/\ell}\). Thus the Jacobian Lipschitz constant is uniform in the growing number of variables.

Apply the contraction argument from the thermal theorem using this inverse bound and (21). It gives an exact root with

\[
\|x\|_\infty=O(LM^2e^{-4\pi a/U}).
\]

The map, its zero-displacement Jacobian, and the initial residual preserve the real even-spin subspace. The contraction can therefore be performed in that subspace, ensuring \(x_{l,-J}=x_{l,J}\). Imaginary physical residuals vanish identically by parity, while all real sampled residuals are exactly zero. These statements follow from the full transformed equations, not from discarding imaginary constraints.

All bounds are uniform over the changing grids and all sufficiently large real \(a\). Discontinuous changes in rounded integers therefore do not restrict \(a\) to a subsequence.

## Purity, exact gap, and cap

The bulk has \(E\ge a/U^2-o(1)>a\), whereas \(b=\kappa a\le a\). Also \(|J|\le M/2=O(\sqrt a)\). Hence every bulk atom remains pure and strictly above the scalar unit gap pin. Distinct radial layers are separated in energy by order \(\sqrt a\), far more than the correction size. The finite character sum has positive integer multiplicities, full T invariance, local finiteness, and all-temperature convergence.

The anchor row at \(i\ell\) gives the thermal identity at \(iT\), \(T=1/\ell\). Since all bulk energies exceed b,

\[
P(T)<e^{-2\pi b(T-1/T)}P(1/T).
\]

Combining this strict inequality with exact thermal crossing and \(q_b(T)<1\) for large \(a\) gives (7), with the canonical cap from [integer compactness](../../output/integer-compactness.md).

Finite support prevents full modularity: as physical \(y\downarrow0\), the candidate's reduced primary sum has only a square-root prefactor times a finite sum, while the S-transformed vacuum grows exponentially in \(1/y\). The theorem therefore does not supply a spectrum in the target class.

## Meaning of the bound

This grid contains observations that vary with \(a\), so the result is not a consequence of merely solving each fixed finite system at a threshold that depends on its size. The constants in (1)–(2) give uniform control of growing angular and radial dimensions simultaneously.

The angular restriction is substantial. The real parts are the complete odd cyclic grid, the warm heights stay in a fixed region bounded away from the unit circle, and the allowed angular count has a sufficiently small coefficient in \(M\le c\sqrt a\). The theorem does not cover arbitrary \(O(a)\) point sets, denser angular samples, near-unit-circle observations, derivative constraints, or an infinite hierarchy at one fixed \(a\). It shows that even linearly growing collections of full angular values can remain asymptotically blind to the desired gap obstruction when their placement has this geometry.

## Review

The exponents, inverse-Fourier norms, positivity margins, real-even symmetry, and nonlinear correction are recorded for independent review in [angular-grid-review.md](angular-grid-review.md). The theorem uses no inherited repair or modular-completion assumption.
