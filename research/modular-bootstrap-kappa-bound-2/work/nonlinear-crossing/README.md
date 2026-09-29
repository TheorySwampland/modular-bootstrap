# Exact finite crossing by energy correction

At \(a=30\), there exists a finite positive integer spectrum with exact gap \(E_1=6\) satisfying **all 121 full-\(S\) equations in the saved adaptive manifest exactly**. Its multiplicities and spins equal those of the [previous rational-energy candidate](../adaptive-crossing/adaptivepc121-integer.csv). Its 121 bulk energies are the unique real solution in the coordinate cube

\[
\boxed{\|E-E^0\|_\infty\le10^{-141}},
\]

where \(E^0\) is the vector of bulk energies in that CSV, in its recorded order. This is an existence and uniqueness certificate for exact real energies, not another rounded residual claim.

The resulting spectrum still fails full modularity: a previously unfitted crossing residual remains positive and larger than \(10^{81}\) throughout the entire cube. Thus this result establishes neither an all-stage approximation sequence nor any new \(\kappa\) existence interval.

## Certificate

[certify.py](certify.py) reconstructs the 121 original equations, fixes every positive integer multiplicity and integer spin, and treats the 121 bulk energies as real variables. The scalar pin \((E,J,d)=(6,0,1)\) stays fixed. [certificate.json](certificate.json) records the exact input hashes, rational cube radius, interval bounds, and first Newton-step enclosure. The immutable input hashes are

* Integer CSV: `27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f`.
* Sample manifest: `7111093982326cf4e709514bae59766b0265f7710bf7d8155ba8036ed7e4f99b`.

The 8,192-bit Arb calculation proves

\[
\begin{aligned}
\eta&=\|J(E^0)^{-1}f(E^0)\|_\infty
<1.916\times10^{-143},\\
L&<9.942\times10^{17},\\
q&=10^{-141}L<9.942\times10^{-124},\\
\frac{\eta+q\,10^{-141}}{10^{-141}}&<0.01916<1.
\end{aligned}
\]

Here \(L\) is a certified inverse-Jacobian-weighted second-derivative bound defined below. Successful interval matrix inversion certifies that the exact center Jacobian is nonsingular. All inverse and correction entries are additionally required to be finite.

A separate [review](review.md) independently reconstructs the phases through complex exponentials, checks the derivative and contraction formulas, and replays the numerical bounds. The exact root is specified constructively by its rational isolating cube and defining analytic equations. The certificate does not falsely identify its real energies with a finite decimal approximation.

## Equation and derivative

Let the sample point be \(z_i=x_i+iy_i\), and write \(-1/z_i=u_i+iv_i\). For the jth bulk CSV row let \(n_j\) be the positive integer multiplicity of each sign, and set

\[
m_j=\begin{cases}n_j,&J_j=0,\\2n_j,&J_j>0.\end{cases}
\qquad
A_{ij}(E)=\sqrt{y_i}e^{-2\pi y_iE}\cos(2\pi x_iJ_j),\quad
B_{ij}(E)=\sqrt{v_i}e^{-2\pi v_iE}\cos(2\pi u_iJ_j).
\]

The fixed vacuum and gap pin are included in \(W_i\), and the positive row scale is

\[
\lambda_i=\exp\!\left[-\frac{2\pi a}{\min(y_i,v_i)}\right],\qquad
f_i(E)=\lambda_i\left[W_i+\sum_jm_j(A_{ij}(E_j)-B_{ij}(E_j))\right].
\]

Every \(\lambda_i\) is nonzero, so \(f_i=0\) is precisely the original full crossing equation. Equal opposite-spin multiplicities make the imaginary component identically zero; the transformed real coordinate remains present in \(B_{ij}\).

The Jacobian is

\[
J_{ij}(E)=2\pi\lambda_i m_j
\left[-y_iA_{ij}(E_j)+v_iB_{ij}(E_j)\right].
\]

All mixed second derivatives vanish, and

\[
\partial_{E_j}^2f_i(E)=4\pi^2\lambda_i m_j
\left[y_i^2A_{ij}(E_j)-v_i^2B_{ij}(E_j)\right].
\]

For \(|E_j-E_j^0|\le r\), a positive majorant is

\[
H_{ij}(r)=4\pi^2\lambda_i m_j
\left[y_i^{5/2}e^{-2\pi y_i(E_j^0-r)}
+v_i^{5/2}e^{-2\pi v_i(E_j^0-r)}\right].
\]

This uses \(|\cos|\le1\) and monotonicity of the real exponential. The implementation evaluates the entire bound by interval arithmetic.

## Contraction proof

Put \(C=J(E^0)^{-1}\), the exact inverse, and consider the closed cube \(Q=\{E:\|E-E^0\|_\infty\le r\}\). The Arb inverse encloses this exact matrix; it is not used as an arbitrary midpoint approximation. Define

\[
T(E)=E-Cf(E),\qquad
L=\max_i\sum_k |C_{ik}|\sum_j H_{kj}(r).
\]

For \(E\in Q\), the one-variable mean-value estimate in each column gives

\[
\|DT(E)\|_\infty
=\|C[J(E^0)-J(E)]\|_\infty
\le rL=q.
\]

Also \(\|T(E^0)-E^0\|_\infty=\eta\). Hence

\[
\|T(E)-E^0\|_\infty\le\eta+qr<r.
\]

The certificate proves both \(q<1\) and the strict containment inequality. Banach's fixed-point theorem gives a unique \(E^*\in Q\) fixed by \(T\). Since C is invertible, \(T(E^*)=E^*\) is equivalent to \(f(E^*)=0\). Conversely, every root in Q is a fixed point, so uniqueness concerns this cube, not all possible finite spectra.

The radius is chosen using an approximate logarithm only as a search heuristic. Its final value is the exact rational \(10^{-141}\), and the logically decisive comparisons are rigorous Arb inequalities. The proof does not depend on the accuracy of that heuristic logarithm.

## Spectral property

The smallest bulk margin at the rational center is

\[
\min_j\left[E_j^0-\max\{6,|J_j|\}\right]=\frac{65}{4}.
\]

Since \(10^{-141}<65/4\), every point in Q preserves purity and has all bulk energies strictly above the fixed gap pin. Positive integer multiplicities and spins never change, parity remains exact, and integer spin gives exact T invariance. Finite support preserves local finiteness and thermal convergence at every positive temperature. Coincident states, if any, can be combined by adding their positive integer multiplicities.

The sample manifest includes \(z=2i\). At the exact root, the anchor identity yields

\[
P(1/2)-2P(2)=\sqrt2[V_{30}(2i)-V_{30}(i/2)].
\]

Because all energies are at least 6 and some positive bulk mass is strictly above 6,

\[
2P(2)<2e^{-18\pi}P(1/2).
\]

Therefore \(P(1/2)<M_{30,6,2}(0)\) follows analytically. The script additionally certifies the same strict cap throughout Q by direct interval summation.

At the unfitted point \(z=63/512+(1831/2048)i\), direct interval evaluation with every bulk energy allowed to vary independently over Q encloses the residual near

\[
R(z)=2.13171861703923703062766571501\ldots\times10^{81}>0.
\]

This positive enclosure applies to the exact root and proves that solving all 121 selected equations has not solved full crossing. The energy corrections are too small to change the previously observed holdout behavior materially.

## Additional constraint

The nonsingular 121 by 121 energy Jacobian makes this root locally isolated when the integer support is fixed. There is no remaining local energy parameter with which to impose an arbitrary 122nd equation. Additional support or another genuine variable is needed.

Indeed, the contraction bound also gives \(\|I-CJ(E^*)\|_\infty<1\), so the Jacobian at the exact root is invertible, as required for the implicit-function calculation below.

Merely splitting an integer atom into two atoms at the same energy produces proportional Jacobian columns, so it adds no first-order rank at the coincident configuration. A weighted-mean-preserving split shows what the next nonlinear mechanism would have to use. Write \(n=n_1+n_2\), with positive integer parts, and replace an energy \(E\) by

\[
E_1=E+\frac{n_2}{n}s,\qquad
E_2=E-\frac{n_1}{n}s.
\]

Its linear variation cancels. Relative to the old column's second derivative, the quadratic coefficient is \(n_1n_2/(2n^2)\). Applying the implicit-function theorem to retain the 121 old equations, the remaining holdout residual has quadratic coefficient

\[
\beta_j=\frac{n_1n_2}{2n^2}
\left[H^{\rm signed}_{\mathrm{holdout},j}
-J_{\mathrm{holdout}}J(E^*)^{-1}
H^{\rm signed}_{\mathrm{sample},:,j}\right],
\]

where \(H^{\rm signed}\) denotes the actual signed second derivative, not the positive majorant used in the contraction proof. Every derivative is evaluated at \(E^*\); sample derivatives carry the same positive row scaling as f, and the holdout derivatives use one consistent normalization. A favorable sign can supply a local direction that decreases the unfitted residual. It does not by itself prove that a finite split reaches zero, remains pure, or supports indefinitely many additional equations. This batch stops at the exact 121-equation certificate; no split-atom fit or all-stage continuation is claimed.

## Reproduction

From the repository root, replay the certificate using

```sh
uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/nonlinear-crossing/certify.py
```

The default precision is 8,192 bits. The calculation verifies immutable input digests before doing any arithmetic and writes only this directory's certificate. An optional `--precision <bit-count>` permits an independent higher-precision replay.
