# A corridor frame barrier

The genuine PQR reserve used in [actual radial sampling](actual-radial-sampling.md) cannot by itself give a full angular frame in the proposed discrete-spin \(E^3\) norm. There are explicit physical Fourier-odd Gaussian packets with polynomially large norm whose derivative samples are exponentially small on every eventual proper high-spin cone, even with actual thermally summable multiplicities. A finite initialization, or deletion of a fixed finite jet subspace, does not change this conclusion.

For the radial problem, deleting low jets also leaves an explicit exponentially poorly observed direction whenever the normalized reserve onset is far above the deleted degree. The obstruction persists in a quantitative form when finitely many earlier observations are retained.

These are frame and inverse barriers. They do not give a lower bound for the actual rounding source, which could annihilate the poorly observed directions. Their construction implication is specific: full angular control needs unbounded bulk reserve or a source estimate that uses cancellation unavailable to a separate frame bound; radial finite initialization needs a comparison with the actual reserve onset and source. Neither comparison is supplied by an order-\(O(a)\) finite block alone.

The [entry](../ENTRY.md) was reread in full. The `polar_lift` helper developed the radial calculation below. Only this new note was edited in this batch.

## Full angular trace norm and source

Use

$$
p=\sqrt{E+J},\qquad q=\sqrt{E-J}.
\tag{1}
$$

Finite physical crossing tests are exactly the even-in-each-variable, Fourier-odd polynomial Gaussians in \((p,q)\), as established in [spinning innovation](spinning-innovation.md). The Fourier convention is \(e^{-2\pi i x\cdot\xi}\).

Consider the trace norm

$$
\|f\|_{\mathcal T_3}^2
=\sum_{J\in\mathbb Z}
\int_{|J|}^{\infty}E^3|\partial_Ef(E,J)|^2\,dE.
\tag{2}
$$

It quotients out any completed physical function with zero integer-spin traces. The packets below have a nonzero scalar-row trace, so they survive this quotient.

This norm does control every actual rowwise bounded-CDF rounding source, without random phases. If \(|H_J|\le1\) and \(H_J=0\) below \(\max(g,|J|)\), then

$$
\begin{aligned}
\sigma(f)&=-\sum_J\int H_J(E)\partial_Ef(E,J)\,dE,\\
|\sigma(f)|^2
&\le
\left(\frac2g+\frac1{2g^2}\right)\|f\|_{\mathcal T_3}^2.
\end{aligned}
\tag{3}
$$

Indeed, the squared Cauchy--Schwarz factor is bounded by

$$
\sum_J\int_{\max(g,|J|)}^\infty E^{-3}\,dE
\le\int_g^\infty(2E+1)E^{-3}\,dE.
\tag{4}
$$

The difficulty is the frame, not finiteness of this source norm.

## Exact physical packet

Let \(R\to\infty\) along \(R^2\in\mathbb N\). Define the one-dimensional even functions

$$
\begin{aligned}
u_R^+(x)
&=\left[e^{-\pi(x-R)^2}+e^{-\pi(x+R)^2}\right]\cos(2\pi Rx),\\
u_R^-(x)
&=\left[e^{-\pi(x-R)^2}-e^{-\pi(x+R)^2}\right]\sin(2\pi Rx).
\end{aligned}
\tag{5}
$$

They have exact Fourier eigenvalues

$$
\widehat{u_R^+}=u_R^+,\qquad
\widehat{u_R^-}=-u_R^-.
\tag{6}
$$

For a direct check, set

$$
h_R(x)=e^{-\pi(x-R)^2}e^{2\pi iRx}
+e^{-\pi(x+R)^2}e^{-2\pi iRx}.
\tag{7}
$$

Translation and modulation of a Gaussian give
\(\widehat h_R=e^{2\pi iR^2}\overline h_R=\overline h_R\).
Its real and imaginary parts are exactly (5), proving (6).

Consequently

$$
F_R(p,q)=u_R^-(p)u_R^+(q),
\qquad
f_R(E,J)=F_R(\sqrt{E+J},\sqrt{E-J})
\tag{8}
$$

is a real, even-in-each-variable, Fourier-odd Schwartz function. It belongs to the completion of the finite physical tests in (2).

Here is also the approximation fact needed to apply a purported inequality originally stated only for finite tests. Expand the translated and modulated Gaussians in Hermite functions, retain finitely many even Hermite modes, and project onto total Fourier eigenvalue \(-1\). These finite polynomial Gaussians converge to (8) in Schwartz topology. For every fixed \(R\), their functions and the required derivatives also admit a common strictly Gaussian majorant. One way to see the latter is Cauchy--Schwarz against Mehler's identity:

$$
\sum_{n\ge0}r^n|\varphi_n(x)|^2
=\frac{\sqrt2}{\sqrt{1-r^2}}
\exp\left[-2\pi\frac{1-r}{1+r}x^2\right],
\qquad 0<r<1.
\tag{9}
$$

The coherent-state Hermite coefficients of (7) have factorial decay, so their squared sum with the reciprocal factor \(r^{-n}\) is finite. Derivatives are handled by the Hermite raising and lowering formulas. Evenness handles \(\varphi'(x)/x\) at zero by the corresponding second-derivative bound. This proves convergence both in (2) and in every derivative sample norm with all-temperature summable weights.

## A polynomial lower norm

On the scalar row put \(r=\sqrt E\). The packet becomes

$$
f_R(E,0)
=\frac12W_R(r)\sin(4\pi Rr),
\qquad
W_R(r)=e^{-2\pi(r-R)^2}-e^{-2\pi(r+R)^2}.
\tag{10}
$$

Therefore

$$
\partial_Ef_R(E,0)
=\frac{W_R'(r)}{4r}\sin(4\pi Rr)
+\frac{\pi R}{r}W_R(r)\cos(4\pi Rr).
\tag{11}
$$

On \(r\in[R-1/2,R+1/2]\), the first term is \(O(R^{-1})\), while \(W_R\) is bounded below by a fixed positive constant for large \(R\). The integral of the squared cosine on this interval is bounded below independently of \(R\). Since \(E^3\,dE=2r^7\,dr\),

$$
\boxed{\ \|f_R\|_{\mathcal T_3}^2\ge cR^7.\ }
\tag{12}
$$

Its mass on every fixed bounded energy interval tends to zero exponentially. After normalization by its full norm, this implies weak convergence to zero in the completion of (2): use strong convergence on a fixed prefix, then Cauchy--Schwarz against the small tail of an arbitrary fixed norm vector.

## Exponential invisibility on a high-spin cone

Let the observation set \((E_i,J_i)\) have nonnegative weights \(a_i\), with

$$
\sum_i a_i e^{-\beta E_i}<\infty
\quad\text{for every }\beta>0.
\tag{13}
$$

Actual integer multiplicities times uniformly bounded squared movement scales satisfy (13). Suppose that outside a bounded energy region the observations obey

$$
|J_i|\ge\delta E_i
\qquad\text{for some fixed }0<\delta\le1.
\tag{14}
$$

Arbitrary additional observations in a compact region are allowed.

Elementary differentiation of (5), including the even extension at zero, gives for \(R\ge4\) and \(x\ge0\)

$$
|u_R^\pm(x)|
+\left|\frac{(u_R^\pm)'(x)}{2x}\right|
\le C(1+R)^2e^{-\frac\pi2(x-R)^2}.
\tag{15}
$$

For \(x\ge1\), differentiate the Gaussian and trigonometric factors directly and absorb their polynomial factors into the weakened Gaussian. For \(x\le1\), apply the second-derivative bound and evenness. It follows that

$$
|\partial_E f_R(E,J)|^2
\le C(1+R)^8
\exp\left[-\pi\left((p-R)^2+(q-R)^2\right)\right].
\tag{16}
$$

On (14), define

$$
\alpha=\frac{\sqrt{1+\delta}+\sqrt{1-\delta}}2<1.
\tag{17}
$$

Then \(p+q\le2\alpha\sqrt E\), and

$$
(p-R)^2+(q-R)^2
\ge2E+2R^2-4\alpha R\sqrt E.
\tag{18}
$$

Set

$$
\beta_\delta=\pi(1-\alpha^2)>0,
\qquad
c_\delta=\frac{2\pi(1-\alpha^2)}{1+\alpha^2}>0.
\tag{19}
$$

Completing the square in \(\sqrt E\) gives

$$
-\pi\left((p-R)^2+(q-R)^2\right)+\beta_\delta E
\le-c_\delta R^2.
\tag{20}
$$

Thus the tail sample sum satisfies

$$
\sum_{\text{tail }i}a_i|\partial_Ef_R(E_i,J_i)|^2
\le C(1+R)^8e^{-c_\delta R^2}
\sum_i a_i e^{-\beta_\delta E_i}.
\tag{21}
$$

The compact observations obey an estimate of the same form with another positive exponential constant: their momenta are bounded, and their total weight is finite by (13).

Combining (12) and (21),

$$
\frac{\sum_i a_i|\partial_Ef_R(E_i,J_i)|^2}
{\|f_R\|_{\mathcal T_3}^2}
\longrightarrow0.
\tag{22}
$$

The finite-test approximation following (9) therefore proves:

> No finite constant \(K\) can satisfy
> \[
> \|f\|_{\mathcal T_3}^2
> \le K\sum_i a_i|\partial_Ef(E_i,J_i)|^2
> \]
> for all finite physical tests under (13)--(14), even on the integer-spin trace quotient.

The conclusion survives deletion of any fixed finite-dimensional physical subspace \(V\). Normalize \(f_R\) in (2), and subtract its orthogonal projection onto \(V\). Weak convergence makes the projection coefficients tend to zero. The remaining vectors have norms tending to one; their sample norms still tend to zero, since every fixed vector in \(V\) has finite sample norm. If needed, approximate by finite physical tests and subtract their projections as well.

This includes the actual bounded-twist PQR corridor, where \(E-|J|\) stays bounded while \(E\to\infty\), as well as any widening corridor with \(E-|J|=o(E)\). The original radial theorem is unaffected: its tests have no independent angular localization.

## A radial low-jet complement

Now return to the radial norm \(\mathcal H\) of [actual radial sampling](actual-radial-sampling.md). Write

$$
f_n(E)=e^{-2\pi E}L_n(4\pi E),
\qquad n\text{ odd},
\qquad
V_N=\operatorname{span}\{f_1,f_3,\ldots,f_{2N-1}\}.
\tag{23}
$$

The exact Gram is banded:

$$
\langle f_n,f_m\rangle_{\mathcal H}=0
\quad(|n-m|>3),
\qquad
\|f_n\|_{\mathcal H}^2
=\frac{2n^3+3n^2+7n+3}{32\pi^2}.
\tag{24}
$$

To prove this put \(x=4\pi E\), \(\psi_n=e^{-x/2}L_n(x)\). Integration by parts gives

$$
\langle f_n,f_m\rangle_{\mathcal H}
=\frac1{16\pi^2}
\langle\psi_n,-\partial_xx^3\partial_x\psi_m\rangle_{L^2(dx)}.
\tag{25}
$$

The Laguerre equation yields

$$
-\partial_xx^3\partial_x\psi_n
=\left(n+\frac32\right)x^2\psi_n
-\frac14x^3\psi_n
-2nx\psi_n+2nx\psi_{n-1}.
\tag{26}
$$

Multiplication by \(x\) changes Laguerre index by at most one. This proves the bandwidth. Taking the diagonal using the same three-term recurrence gives the norm in (24). In particular,

$$
f_{2N+3}\in V_N^\perp.
\tag{27}
$$

## Quantitative late-onset loss

Suppose the normalized cluster observations in the accepted radial chart start above \(R\). Their total weight per cluster is \(X^3h\), with the accepted bounded-overlap geometry and \(h\le1\). Allow \(q\) additional observations above \(R\), each of weight at most one.

The elementary finite-series estimates

$$
|L_n(x)|\le e^{2\sqrt{nx}},
\qquad
|L_n'(x)|\le n e^{2\sqrt{nx}}
\tag{28}
$$

follow from \(\binom nk\le n^k/k!\) and the modified-Bessel power series, bounded by its elementary exponential majorant. Consequently

$$
|f_n'(E)|^2
\le Cn^2e^{-4\pi E+8\sqrt{\pi nE}}.
\tag{29}
$$

For

$$
R\ge\frac{16n}{\pi}+2,
\tag{30}
$$

the exponent decreases at a uniform positive rate above the onset. Summing the normalized cluster weights is bounded by the corresponding polynomially weighted tail integral. The extra observations contribute their pointwise bound. Thus

$$
\mathcal S(f_n)
\le
Cn^2\bigl[(1+R)^3+q\bigr]
e^{-4\pi R+8\sqrt{\pi nR}}.
\tag{31}
$$

If \(K_N\) is a lower-frame constant on \(V_N^\perp\), take \(n=2N+3\) in (24), (27), and (31):

$$
\boxed{
K_N\ge
\frac{cn}{(1+R)^3+q}
e^{4\pi R-8\sqrt{\pi nR}}.
}
\tag{32}
$$

Under (30), the exponential factor is at least \(e^{2\pi R}\). Deleting a finite low radial block therefore does not remove the late-reserve loss when the onset is sufficiently larger than the deleted degree.

## Retaining a finite prefix

Earlier nodes can help, so they must be included explicitly. Suppose \(m\) distinct prefix energies remain available with arbitrary positive weights. Consider the \(m+1\) dimensional space

$$
\operatorname{span}
\{f_{2N+3},f_{2N+5},\ldots,f_{2N+2m+3}\}
\subset V_N^\perp.
\tag{33}
$$

Some nonzero vector \(f\) in this space has derivative zero at all \(m\) prefix energies. Normalize its Laguerre coefficient vector to Euclidean norm one. Orthogonality gives

$$
\|f\|_{L^2(dE)}^2=\frac1{4\pi}.
\tag{34}
$$

Radial Plancherel and weighted Hardy imply

$$
\int E|f'|^2=4\pi^2\int E|f|^2
\le4\pi^2\|f\|_{\mathcal H}^2,
\qquad
\|f\|_{L^2(dE)}^2
\le4\int E^2|f'|^2
\le8\pi\|f\|_{\mathcal H}^2.
\tag{35}
$$

Hence \(\|f\|_{\mathcal H}^2\ge1/(32\pi^2)\). With \(d=2N+2m+3\), Cauchy--Schwarz over the coefficients and (29)--(31) give

$$
\boxed{
K_{N,m}\ge
\frac{c\,e^{4\pi R-8\sqrt{\pi dR}}}
{(m+1)d^2[(1+R)^3+q]},
\qquad
R\ge\frac{16d}{\pi}+2.
}
\tag{36}
$$

Multiplicity at a prefix energy does not change the vanishing of this test's derivative there. The count \(m\) is the number of distinct energies, not total mass.

These radial inequalities concern the normalized chart weights. They do not rule out improved weights using additional actual capacities, a much larger prefix, or a particularly small actual source on the displayed directions.

## Consequence for the actual comparison

The full angular proposal has a definite failure mechanism: a source-controlling norm is available in (3), but a frame on the genuine near-edge PQR reserve fails by (22). This is not a missing uniqueness argument or an ambient trace-null issue.

The radial proposal has a sharper required scale than finite-rank existence: the controlled jet degree and retained finite observation set must be compared with the actual onset, as quantified by (32) and (36), or the actual source must be shown to have compensating decay on those directions. The established order-\(O(a)\) initialization has no such comparison with the present fixed-charge PQR onset.

No actual lower bound on the complete residual follows here, and no same-charge integerization is proved. The remaining task is an actual source estimate against its observed derivative norm, or a bulk-reserve mechanism that defeats these explicitly localized tests.
