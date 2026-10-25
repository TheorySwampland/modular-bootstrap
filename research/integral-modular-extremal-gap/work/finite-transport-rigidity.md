# Finite transport rigidity for discrete modular spectra

A nonzero compact change of a discrete thermal head cannot be completed by paired energy movements with finite total radial transport. The conclusion follows from Fourier invariance: finite transport makes the Fourier transform continuous, whereas a discrete energy measure lifts to a singular measure on circles. An independent elementary argument below proves the exponential-transport case by analyticity at zero inverse temperature.

In particular, the exponentially shrinking local inverse boxes of unit-copy grids placed at energy proportional to their order cannot support a genuine increase of the gap through all orders. This is an obstruction to the actual correlated correction, not a comparison of separate absolute response bounds.

The [entry](../ENTRY.md) was reread in full. The analytic-flatness principle already appears in [original-charge capacity](original-capacity.md#original-moment-preservation), where exact original cell moments imply analyticity at zero. The new conditions concern the actual paired energy movements and require no preservation of individual cell moments. The radial Fourier convention is that of [physical innovation](physical-innovation.md). The application is to the [mixed integer grid](integer-jet-circuit-reserve.md) and its unit-copy variant. No established producer was rechecked.

## Transport hypothesis

Fix the charge. Let \(\mu_*\) and \(\mu\) be positive primary measures with the same complete canonical vacuum, a common positive shifted gap \(g_0>0\), local finiteness, and absolute thermal convergence at every positive temperature. Integer multiplicities may be imposed. Suppose their difference has the form

$$
\eta=\mu-\mu_*
=\sigma+\sum_i d_i
\left[\delta_{(E_i',J_i)}-\delta_{(E_i,J_i)}\right],
\qquad d_i>0,
\tag{ETO-1}
$$

where \(\sigma\) is a compactly supported finite signed measure in the positive-energy domain. Each pair keeps its spin and multiplicity; coincident labeled copies are allowed. Both endpoints remain physical and above \(g_0\), and both endpoint measures of the paired sum are locally finite. The series is understood by its stated pairing, consistently with the difference of the two spectra.

## Finite radial transport

For this stronger theorem, suppose both energy measures are discrete and \(\sigma\) is finite atomic. Assume

$$
\boxed{
\mathcal R:=\sum_i d_i
\left|\sqrt{2E_i'}-\sqrt{2E_i}\right|<\infty.}
\tag{FTR-1}
$$

**Theorem.** If both spectra are thermally modular, their total energy measures are identical. The same conclusion holds if \(\mu_*\) is modular and \(\mu\) has every genuine thermal crossing jet zero at the self-dual point. Thus a genuine gap increase is impossible under (FTR-1).

Here is a distributional proof that retains all correlations in the paired sum. Let \(\omega_r\) be uniform probability measure on the radius-\(r\) circle in \(\mathbb R^2\). Lift the signed energy measure to

$$
T=T_\sigma+\sum_i d_i(\omega_{r_i'}-\omega_{r_i}),
\qquad r_i=\sqrt{2E_i},\quad r_i'=\sqrt{2E_i'}.
\tag{FTR-2}
$$

For every Schwartz test function \(\varphi\),

$$
|\omega_{r_i'}(\varphi)-\omega_{r_i}(\varphi)|
\le |r_i'-r_i|\,\|\nabla\varphi\|_\infty.
\tag{FTR-3}
$$

Consequently (FTR-2) defines a radial tempered distribution of order at most one. Locally it agrees with the signed circle measure obtained from the two locally finite discrete spectra. Neither positive spectrum separately needs to define a tempered measure.

Use \(\widehat\varphi(\xi)=\int e^{-2\pi ix\cdot\xi}\varphi(x)\,dx\). The Fourier transform of \(\omega_r\) is \(J_0(2\pi r|\xi|)\). Its integral representation gives, for real \(\xi\),

$$
\left|J_0(2\pi r_i'|\xi|)-J_0(2\pi r_i|\xi|)\right|
\le2\pi|\xi|\,|r_i'-r_i|.
\tag{FTR-4}
$$

The Fourier series of paired differences therefore converges locally uniformly to a continuous function \(G(\xi)\), with at most linear growth. It represents \(\widehat T\): interchanging the paired sum with a Schwartz integral is justified by \(2\pi\mathcal R\int |\xi||\varphi(\xi)|\,d\xi<\infty\).

Put \(P(y)=\int e^{-2\pi yE}\,d\eta\). For the radial Gaussian \(g_y(x)=e^{-\pi y|x|^2}\),

$$
T(g_y)=P(y),\qquad
\widehat T(g_y)=T(\widehat g_y)=y^{-1}P(1/y).
\tag{FTR-5}
$$

The unchanged complete vacuum gives \(P(y)=y^{-1}P(1/y)\), so the radial tempered distribution \(T-\widehat T\) annihilates every \(g_y\), \(y>0\). If only all thermal jets are given, analyticity near \(y=1\), followed by analytic uniqueness on the positive half-plane, supplies this same reciprocity.

Radial tempered distributions are separated by these Gaussians. To verify the needed uniqueness, push a radial tempered distribution \(S\) to the squared radius by setting \(U(\psi)=S(\psi(|x|^2))\). This defines a tempered distribution supported on \([0,\infty)\). Its Laplace transform is holomorphic for positive real part, using a smooth cutoff on the irrelevant negative half-line. If its values on every positive real parameter vanish, analytic uniqueness makes it zero on each vertical line. Fourier injectivity then makes \(e^{-ct}U=0\), hence \(U=0\), for any \(c>0\). Every radial Schwartz function is a Schwartz function of \(|x|^2\) on the half-line, with a smooth Schwartz extension to the line; radial averaging handles the remaining test functions. Thus \(S=0\). Applying this to (FTR-5) proves \(T=\widehat T\).

But \(T\) is locally a measure supported on a countable union of circles, a set of planar Lebesgue measure zero, whereas \(\widehat T=G\) is a continuous density. Equality forces \(T=0\). Testing radial functions recovers zero signed energy measure, proving the theorem.

The common positive gap implies

$$
|\sqrt{2E_i'}-\sqrt{2E_i}|
=\frac{2|E_i'-E_i|}{\sqrt{2E_i'}+\sqrt{2E_i}}
\le\frac{|E_i'-E_i|}{\sqrt{2g_0}}.
\tag{FTR-6}
$$

Thus finite total energy transport is already sufficient. Atomicity is used in the final singular-measure argument; a continuous Fourier-fixed density need not vanish. The conclusion is thermal: spin redistribution that leaves the total energy measure unchanged is not excluded here.

## Exponential variant

There is also a direct Laplace proof under a stronger transport condition, allowing \(\sigma\) to be an ordinary compact finite signed measure without assuming it atomic. Suppose that for some \(s>0\),

$$
\boxed{
\mathcal T_s:=
\sum_i d_i|E_i'-E_i|
e^{s\max(E_i,E_i')}<\infty.}
\tag{ETO-2}
$$

The condition is on the final net movement of each labeled group, not on a bound for one intermediate step.

**Theorem.** If both spectra are thermally modular, then the total energy pushforward of \(\eta\) is zero. The same conclusion holds if \(\mu_*\) is modular and \(\mu\) has every genuine thermal crossing jet zero at the self-dual point. Consequently no surgery satisfying (ETO-1)–(ETO-2) can strictly raise the primary gap of \(\mu_*\).

This is a thermal conclusion. Redistribution among spins at an unchanged total energy measure is not excluded by this theorem.

## Analyticity and reciprocity

Use the raw inverse-temperature variable \(\beta=2\pi y\), and define

$$
L(\beta)=\int e^{-\beta E}\,d\eta(E,J).
\tag{ETO-3}
$$

For an individual paired movement and complex \(\beta\), the fundamental theorem of calculus gives

$$
\left|e^{-\beta E_i'}-e^{-\beta E_i}\right|
\le |\beta|\,|E_i'-E_i|
e^{|\operatorname{Re}\beta|\max(E_i,E_i')}.
\tag{ETO-4}
$$

On every compact subset of \(|\operatorname{Re}\beta|<s\), (ETO-2) therefore gives normal convergence of the paired series. The compact part \(\sigma\) has an entire transform. Thus \(L\) is holomorphic in a neighborhood of \(\beta=0\). For \(\operatorname{Re}\beta>0\), the series agrees with the ordinary thermally convergent transform of \(\eta\).

The complete vacuum cancels between the two spectra, including both null-state terms. Homogeneous thermal reciprocity is consequently

$$
L(\beta)=\frac{2\pi}{\beta}
L\!\left(\frac{4\pi^2}{\beta}\right),
\qquad \beta>0.
\tag{ETO-5}
$$

If only all self-dual thermal jets are assumed, the crossing defect is holomorphic near \(y=1\), because both primary transforms converge for every positive temperature. Its Taylor series vanishes there. Analytic uniqueness along \(y>0\) gives the same identity (ETO-5). Equivalently, one can use the exact Cayley odd-Laguerre generating identity; no comparison between differently normalized growing derivative blocks is needed.

Fix \(\beta_0>0\). Absolute thermal convergence and the common gap imply, for real \(B\ge\beta_0\),

$$
|L(B)|
\le e^{-(B-\beta_0)g_0}
\int e^{-\beta_0 E}\,d|\eta|
\le C e^{-g_0B}.
\tag{ETO-6}
$$

Substituting into (ETO-5) yields

$$
L(\beta)
=O\!\left(\beta^{-1}e^{-4\pi^2g_0/\beta}\right)
\qquad(\beta\downarrow0).
\tag{ETO-7}
$$

An analytic function with this flatness has no first nonzero Taylor coefficient. Hence \(L\equiv0\) near zero, and then throughout the positive half-plane by analytic uniqueness. Uniqueness of the Laplace transform gives zero total energy pushforward. For example, weight the signed energy measure by \(e^{-\beta_0 E}\); it becomes finite, and its Fourier transform is the identically zero function \(L(\beta_0+it)\).

A genuine gap increase contradicts this conclusion. At the old lowest primary energy the new spectrum has no mass, so the energy pushforward of \(\eta\) has a nonzero negative atom there. Finite higher-energy additions and later tail movements cannot remove that discrepancy while leaving the energy pushforward zero.

In particular, every successful nonzero thermal change admitting a paired decomposition of this form must satisfy

$$
\boxed{\mathcal T_s=\infty\quad\text{for every }s>0.}
\tag{ETO-8}
$$

## Unit-copy grid

For fixed \(q\ge2\), write \(h=\log q/(2\pi)\). Replace the multiplicity \(Mq^j\) in the circuit note's grid by one copy at every node

$$
(E_N+jh,k),\qquad 0\le j,k\le N,
\qquad E_N=Ra+vN.
\tag{ETO-9}
$$

Assume the placement and movement inset preserve the gap and physical spin cone. There are \((N+1)^2\) copies at level \(N\), and every endpoint under a uniformly bounded movement obeys

$$
\max(E_i,E_i')\le Ra+(v+h)N+O(1).
\tag{ETO-10}
$$

The unit-copy energy Jacobian, in the circuit note's normalized tensor moments, is

$$
\left(T_NV_N\operatorname{diag}(q^{-j})\right)\otimes V_N.
\tag{ETO-11}
$$

Thus its inverse is bounded by \(\widetilde D_N=q^ND_N\), where \(D_N\) is (ICR-13). The old Hessian bound \(H_N\) remains valid, since the extra factors \(q^{-j}\) are at most one. A sufficient local movement radius is therefore

$$
\widetilde\rho_N
=\min\{r,(4\widetilde D_NH_N)^{-1}\}
\le C_q(N+1)^{-3}e^{-\alpha_qN},
\qquad
\alpha_q=\log\!\left[16qe^2\max(1,(\log q)^{-1})\right]>0,
\tag{ETO-12}
$$

after increasing the constant to cover the finitely many early orders. This is the guaranteed local inverse box, not an upper bound on every feasible movement.

Any final movement sequence satisfying \(|E_i'-E_i|\le\widetilde\rho_N\) on the level-\(N\) grid has

$$
\mathcal T_s
\le C_{a,q}\sum_N (N+1)^2\widetilde\rho_N
e^{s(v+h)N}<\infty
\qquad\left(0<s<\frac{\alpha_q}{v+h}\right).
\tag{ETO-13}
$$

The transport theorem therefore applies to the entire collection at once. There is no estimate of a compact source's coefficient separately from the earlier controllers: every inherited correlation is already included in the same analytic transform.

## Inherited-defect consequence

Start from a prepared canonical integer spectrum containing all sufficiently late unit grids. Replace its finite head by a proposed higher-gap integer head, and absorb any finitely many startup movements into \(\sigma\). Suppose the level-\(N\) controller preserves all lower mixed crossing jets, cancels its next odd block, and stays inside \(\widetilde\rho_N\). Freeze each grid after use.

If this succeeded at every level, the limit would remain positive, integral, locally finite, and thermally summable: the grid energies escape to infinity and the movements are uniformly bounded. Every fixed mixed jet passes to the limit by thermal domination. The limiting spectrum would have the original complete vacuum and all crossing jets zero, hence would be modular. Its thermal difference from the prepared reference would satisfy (ETO-2), contradicting the strict head-gap increase.

Consequently some inherited block must fail the certified correction budget along any such all-level attempt. Indeed, if every inherited block lay inside its sufficient inverse radius, the prescribed local inverse would construct the forbidden sequence. This conclusion is independent of cancellations among earlier frozen controllers. Revisiting grids does not evade it when the final net movements converge and satisfy the same envelope; even feasibility at every finite level inside fixed boxes gives a limiting sequence by diagonal compactness and the same thermal domination.

The necessary rate is more general. Let level \(N\) contain \(e^{o(N)}\) donor copies, with endpoint energies at most \(cN+O(1)\). Put \(u_N=\max_i|E_i'-E_i|\), with \(\log0=-\infty\), and assume the movements are bounded. Every genuine nonzero thermal change must obey

$$
\boxed{\limsup_{N\to\infty}\frac1N\log u_N\ge0.}
\tag{ETO-14}
$$

Otherwise \(u_N\le e^{-\alpha N}\) eventually for some \(\alpha>0\); taking \(0<s<\alpha/c\) makes the weighted transport summable, contradicting (ETO-8). Polynomial counts and fixed-charge Cardy counts on linear energy bands are included. This is a subsequence requirement, not a lower bound on every individual movement.

For the discrete unit grids, finite radial transport gives a stronger necessary budget. Since their energies are comparable to \(N\) at fixed charge and there are \((N+1)^2\) copies, bounded movements satisfy

$$
\mathcal R\le C_a\sum_N (N+1)^{3/2}u_N.
\quad\text{Hence a nonzero thermal change requires}\quad
\boxed{\sum_N (N+1)^{3/2}u_N=\infty.}
\tag{FTR-7}
$$

In particular, even a polynomial envelope \(u_N=O(N^{-5/2-\epsilon})\), with fixed \(\epsilon>0\), is too small for this discrete surgery. This concerns the sum of the paired movements and does not require the coefficients of different grids to have independent signs.

## Cardy consequence for a larger donor packet

The actual canonical count bound (ICR-23) also limits an escape using many more donor copies. Suppose the level-\(N\) packet selects \(M_N\) labeled copies below energy \(X_N\) in the fixed reference spectrum, and its net movement satisfies

$$
u_N\le\exp[-\alpha N+o(N)],\qquad \alpha>0.
\tag{FTR-8}
$$

The canonical count estimate gives

$$
\log M_N\le4\pi\sqrt{aX_N}+O_{a,g_0}(\log(2+X_N)).
\tag{FTR-9}
$$

If \(\limsup_N aX_N/N^2<\alpha^2/(16\pi^2)\), there is a strict exponential margin making \(\sum_N M_Nu_N<\infty\). Total energy transport is then finite, so a nonzero thermal change is impossible. Consequently any successful surgery in this paired setup with the exponential movement envelope must satisfy

$$
\boxed{\limsup_{N\to\infty}\frac{aX_N}{N^2}
\ge\frac{\alpha^2}{16\pi^2}.}
\tag{FTR-10}
$$

This is a necessary energy scale for obtaining enough actual donor copies, not a sufficient construction or an arithmetic lower bound on a unit grid's mass. Polynomially many copies with exponentially small shifts have finite total energy transport regardless of their placement. Moving those same sparse packets farther outward therefore does not remove the obstruction. Linear-energy unit-copy planting and its finite-order inverse remain valid.

The result is at fixed charge. It does not rule out larger movements outside the certified local boxes, a different controller schedule with nonsummable weighted transport, noncompact source modification, or a construction whose reference is itself changing. The moving-temperature upper tail bound does not supply such an escape by itself. The finite unit-grid inverse remains valid; what fails is the proposed all-level gap-changing use of its exponentially shrinking radii.
