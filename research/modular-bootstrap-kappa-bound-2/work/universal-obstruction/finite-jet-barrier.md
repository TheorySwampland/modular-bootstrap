# Finite derivative barrier

Status: derived here on 2026-09-29 and passed two independent proof reviews, recorded [locally](finite-jet-review.md) and by the [new-construction branch](../new-construction/finite-jet-review.md). This is a limitation of a proposed obstruction method, not an existence theorem for the target class.

## Statement

Fix an integer \(N\ge0\) and \(0<\kappa<1\). For every sufficiently large real \(a\), there exists a finite Virasoro character sum \(Z_{a,N,\kappa}\) with the following properties:

* The vacuum has multiplicity one.
* Every nonvacuum primary has positive integer multiplicity, integer spin, and \(h,\bar h\ge a/2\).
* Its exact first primary energy is \(\widehat E_1=\kappa a\), attained by a scalar of multiplicity one.
* It is exactly invariant under \(T\).
* Every partial derivative of total order at most \(N\) of its \(S\)-crossing defect vanishes at \(\tau=i\).

The sum is finite, so local finiteness and thermal convergence hold. It does **not** satisfy full \(S\) invariance and is not a member of \(\mathcal U_{12a+1}\).

Consequently a fixed finite jet at the \(S\) fixed point, even together with exact spin integrality, positive integer multiplicity, the uncensored support condition, and an exact gap, cannot rule out any fixed \(\kappa<1\) at all sufficiently large real \(a\). In particular, this method cannot improve the already available nonlocal HMR obstruction. This claim concerns finite derivative information; it does not concern derivative order increasing without bound at fixed \(a\), other modular fixed points, or nonlocal functionals.

## Reduced equation

Continue the left and right inverse temperatures independently to \(u,v>0\), and write

\[
x=h-a/2,\qquad y=\bar h-a/2,\qquad E=x+y,\qquad J=x-y.
\]

The reduced primary partition sum is

\[
F(u,v)=V_a(u,v)+\sum_i d_i e^{-ux_i-vy_i},\qquad
V_a(u,v)=e^{a(u+v)/2}(1-e^{-u})(1-e^{-v}).
\]

Its modular transform is the involution

\[
(\mathsf SF)(u,v)=\frac{2\pi}{\sqrt{uv}}F(4\pi^2/u,4\pi^2/v).
\]

It suffices to match the full \(N\)-jet of the nonvacuum sum to \(\mathsf S V_a\) at \((u,v)=(2\pi,2\pi)\). Indeed, \(V_a+\mathsf S V_a\) is exactly \(\mathsf S\)-invariant, and composition with the analytic involution and its analytic nonzero prefactor preserves agreement of jets. Multiplying by the eta factors recovers the identical assertion for the original partition function. Real derivatives in the physical upper half plane and derivatives in the independent left/right variables determine the same finite jet by an invertible linear change of variables.

## Positive model and its moment limit

For \(a>2\), define

\[
\begin{aligned}
W_a(u)&=\sqrt{\frac{2\pi}{u}}e^{2\pi^2a/u}(1-e^{-4\pi^2/u}),\\
\rho_a(x)&=\sqrt2\,x^{-1/2}\left[\cosh(2\pi\sqrt{2ax})-\cosh(2\pi\sqrt{2(a-2)x})\right],\qquad x>0.
\end{aligned}
\]

The elementary Gaussian integral gives

\[
W_a(u)=\int_0^\infty e^{-ux}\rho_a(x)\,dx,
\qquad \rho_a(x)>0,
\qquad (\mathsf S V_a)(u,v)=W_a(u)W_a(v).
\]

This use of the isolated \(S\)-transform involves no modular completion, Poincaré sum, or MWK repair.

Put

\[
M_a=W_a(2\pi)^2=e^{2\pi a}(1-e^{-2\pi})^2.
\]

Let \(X,Y\) be independent with common probability density \(W_a(2\pi)^{-1}e^{-2\pi x}\rho_a(x)\), and define

\[
\xi=\frac{X-a/2}{\sqrt a},\qquad \eta=\frac{Y-a/2}{\sqrt a}.
\]

Their one-variable moment generating function is exactly

\[
\mathbb E e^{t\xi}=e^{-t\sqrt a/2}\frac{W_a(2\pi-t/\sqrt a)}{W_a(2\pi)}.
\]

For \(t\) in a fixed complex neighborhood of zero, expansion of the explicit right side is locally uniform and gives

\[
\mathbb E e^{t\xi}\longrightarrow e^{t^2/(4\pi)}.
\]

Thus all moments of \((\xi,\eta)\) converge to those of two independent centered Gaussians of variance \(1/(2\pi)\). The assertion follows either by differentiating the locally uniform analytic limit or by Cauchy's formula. No interchange of an uncontrolled spectral limit is needed.

## Cubature with integer spin

Let \(\mathcal P_N\) be the real polynomials of total degree at most \(N\), of dimension \(D=(N+1)(N+2)/2\), and let \(p(z)\in\mathbb R^D\) list its monomial basis, including the constant.

Take the product of two positive Gauss–Hermite quadratures with \(N+1\) nodes in each variable, normalized to the preceding Gaussian law. Denote its \(L=(N+1)^2\) nodes by \(z_i^0\) and positive weights by \(w_i\). It integrates every element of \(\mathcal P_N\) exactly. Moreover, the columns \(p(z_i^0)\) span \(\mathbb R^D\): a polynomial in \(\mathcal P_N\) vanishing on the product grid vanishes first as a degree-at-most-\(N\) polynomial in the first variable, and then in the second, so it is zero. Select \(D\) independent columns, indexed by \(I\).

Set preliminary nodes

\[
(x_i,y_i)=(a/2,a/2)+\sqrt a\,z_i^0.
\]

Alter only \(x_i\) by at most \(1/2\) to arrange \(x_i-y_i\in\mathbb Z\). The resulting rescaled nodes \(z_i(a)\) converge to \(z_i^0\). They have \(x_i,y_i>0\) and \(E_i=x_i+y_i=a+O_N(\sqrt a)\).

Reserve one scalar node

\[
x_g=y_g=\kappa a/2,\qquad d_g=1,
\]

and let \(z_g=((\kappa-1)\sqrt a/2,(\kappa-1)\sqrt a/2)\). The normalized target moment vector for the other nodes is

\[
b_a=\mathbb E p(\xi,\eta)-M_a^{-1}e^{-2\pi\kappa a}p(z_g).
\]

The second term tends to zero, including its polynomial factors of degree at most \(N\). Therefore \(b_a\to\sum_iw_i p(z_i^0)\). Fix \(p_i(a)=w_i\) for \(i\notin I\), and solve the invertible \(D\times D\) linear system

\[
\sum_i p_i(a)p(z_i(a))=b_a
\]

for \(i\in I\). All weights converge to the strictly positive \(w_i\), hence are positive for every sufficiently large real \(a\).

An equivalent choice, convenient numerically, is the weighted right inverse. If \(A_a\) has columns \(p(z_i(a))\), \(D_w=\operatorname{diag}(w_i)\), and \(w=(w_i)\), set

\[
p_a=w+D_w A_a^{\mathsf T}(A_aD_wA_a^{\mathsf T})^{-1}(b_a-A_aw).
\]

The Gram matrix is invertible because \(A_a\) has full row rank and \(w_i>0\). This solution also converges to \(w\), remains positive, and matches the target moments exactly; the same selected subset \(I\) can be used in the later integer correction.

At this stage the real multiplicities

\[
d_i^*=M_a p_i(a)e^{2\pi E_i}
\]

match all required moments exactly and satisfy \(d_i^*=\exp(4\pi a+O_N(\sqrt a))\).

## Integer multiplicity

Round each \(d_i^*\) to a positive integer \(d_i\), keeping the spin of every node fixed. The normalized moment error is bounded by

\[
O_{N,\kappa}\!\left(e^{-4\pi a+O_N(\sqrt a)}\right).
\]

For each \(i\in I\), allow a shift \(t_i\) in total energy by replacing

\[
(x_i,y_i)\mapsto(x_i+t_i/2,y_i+t_i/2).
\]

This preserves its integer spin. In normalized moments its contribution becomes

\[
G_{i,a}(t_i)=\frac{d_i e^{-2\pi(E_i+t_i)}}{M_a}
p\!\left(z_i(a)+\frac{t_i}{2\sqrt a}(1,1)\right).
\]

The Jacobian columns at zero converge to

\[
G_{i,a}'(0)\longrightarrow-2\pi w_i p(z_i^0),\qquad i\in I.
\]

These columns form an invertible matrix. On a fixed small neighborhood of zero, the first two derivatives of these finite-dimensional maps are uniformly bounded, while their inverse Jacobian norms are uniformly bounded for large \(a\). The quantitative inverse function theorem therefore corrects the rounded moment error by shifts

\[
t_i=O_{N,\kappa}\!\left(e^{-4\pi a+O_N(\sqrt a)}\right).
\]

The corrected integer spectrum matches \(b_a\) exactly. This step uses the continuous total energy allowed at a fixed integer spin, not a change in the rounded integer multiplicities.

## Conclusion and limitation

Moments in the affine rescaled variables span the same polynomial space as moments in \(x,y\). Consequently, the constructed finite sum has the same derivatives through total order \(N\) as \(\mathsf S V_a\) at \((2\pi,2\pi)\). Its bulk nodes remain at energy \(a+O_N(\sqrt a)\), strictly above \(\kappa a\) for large \(a\); the reserved scalar gives the exact gap. Distinct cubature nodes stay separated, and none coincides with the gap node. Integer spin gives exact \(T\) invariance of the character sum.

Full \(S\) invariance is necessarily absent: as \(u=v\to0\), a finite nonvacuum sum and the vacuum reduced term remain bounded, while \(\mathsf SF(u,u)\) contains the transformed vacuum growing exponentially in \(1/u\). Hence the construction cannot be mistaken for an actual solution even at one \(a\).

The dependence of the threshold in \(a\) on \(N\) is essential. Sending \(N\to\infty\) at fixed \(a\) is unsupported. The result identifies why integer finite-jet searches may have exact feasible points with the wrong large-central-charge gap; a full modular completion or a uniform infinite-order argument remains indispensable.

## Numerical illustration

The [reproducible script](check_finite_jet.py) uses 300-digit arithmetic, the weighted right inverse, integer rounding, and three Newton steps for the energy correction. Run it with `uv run --with mpmath python research/modular-bootstrap-kappa-bound-2/work/universal-obstruction/check_finite_jet.py`. The [stored output](finite-jet-check.json) includes integer \(a=30\) and noninteger \(a=30.125\), with \(N=2\), and a third-order check at the latter \(a\). All use \(\kappa=1/2\), which is above the known full-spectrum HMR endpoint.

At \(a=30.125,N=3\), all 16 bulk weights are positive and their minimum energy is \(19.9019258928\), above the exact reserved gap \(15.0625\). Rounding produces a normalized moment residual about \(10^{-137.24}\); energy shifts of size at most \(10^{-134.85}\) reduce it to about \(10^{-299.16}\). Direct evaluation of every reduced crossing derivative through degree three gives a maximum residual about \(10^{-295.10}\). These floating-point checks illustrate the mechanism; the preceding argument is the proof, and the output is not an exact certificate.
