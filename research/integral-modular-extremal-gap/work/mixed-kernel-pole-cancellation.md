# Mixed HMR kernel cancellation

This note gives an exact two-row cancellation mechanism. For each fixed integer pole order, and sufficiently large HMR parameter, it cancels the selected near-vertical mirror pair at \(j=744\pm i\) while preserving strict positivity of the real kernel and fixed-charge swapping. The other four upper-half-plane poles remain. It does not prove an improved asymptotic gap, and it does not exchange the large-parameter limit with a pole order growing proportionally to the central charge.

The exact kernel normalization and branch are those of the [kernel review](../../modular-bootstrap-kappa-bound-2/work/full-spin-separation/hmr-design/kernel-review.md). The only imported positivity premise is the HMR theorem retained in the [accepted report](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/REPORT.md): for fixed \(0<\gamma<1/85\), both \(Q_d^\beta\) and \(Q_d^\beta+8\gamma dQ_d^{\widetilde\alpha}\) are strictly positive for sufficiently large real \(d\). The locally uniform asymptotic input is the [Barnes lemma](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/barnes/PROOF.md). No producer, optimizer, or numerical scan is run for this note.

## Exact construction

Put

\[
s=z(1-z),\qquad j=256\frac{(1-s)^3}{s^2},\qquad
A=744+i,\qquad D(j)=(j-A)(j-\overline A).
\tag{1}
\]

Write

\[
R_{0,d}=R_d^\beta,\quad
R_{\gamma,d}=R_d^\beta+8\gamma dR_d^{\widetilde\alpha},
\qquad
\rho_d(z)=\frac{R_{\gamma,d}(z)}{R_{0,d}(z)},
\tag{2}
\]

and use the corresponding notation for \(Q\). Select the local inverse branch \(z=z_+(j)\) near \(A\) which contains the upper-half-plane point with \(\operatorname{Re}z>1/2\) closest to the vertical line. The [compact-pole record](compact-pole-residue.md) gives

\[
z_+(A)=0.5002313181\ldots+0.2741829881\ldots i,
\qquad
s_+(A)=0.3251762574\ldots-0.0001268469\ldots i.
\tag{3}
\]

The selected local branch at \(\overline A\) is obtained by \(z\mapsto1-\overline z\). The square-root convention makes the ratio in (2) conjugate under this reflection. The leading beta amplitude is nonzero at these two points. Uniform analytic Barnes convergence therefore makes \(\rho_d(z_+(j))\) analytic in fixed neighborhoods of \(A\) and \(\overline A\), for all sufficiently large \(d\).

Fix \(m\ge1\). There is a unique real polynomial \(H_{m,d}\), of degree at most \(2m-1\), whose jets satisfy

\[
H_{m,d}^{(\ell)}(A)
=-\left.\frac{d^\ell}{dj^\ell}\rho_d(z_+(j))\right|_{j=A},
\qquad 0\le\ell<m,
\tag{4}
\]

and the conjugate conditions at \(\overline A\). Define the bare invariant pair

\[
\begin{aligned}
\mathcal R_{m,d}(z)
&=\frac{H_{m,d}(j(z))R_{0,d}(z)+R_{\gamma,d}(z)}{D(j(z))^m},\\
\mathcal Q_{m,d}(x)
&=\frac{H_{m,d}(j(x))Q_{0,d}(x)+Q_{\gamma,d}(x)}{D(j(x))^m}.
\end{aligned}
\tag{5}
\]

Equation (4) cancels the whole principal part at both selected points, exactly at finite \(d\). The multipliers are real on the original real and vertical paths, and are symmetric under \(z\mapsto1-z\). They preserve the boundary gluing equation. Because \(j(Tz)=j(z)\), \(Tz=z/(z-1)\), they also preserve the original covariance

\[
\mathcal R_{m,d}(z)=-(1-z)^{2d-2}\mathcal Q_{m,d}(Tz).
\tag{6}
\]

The denominator is strictly positive whenever \(j\) is real, so no new pole lies on either original contour. Positivity of \(H_{m,d}\) itself is not required.

For \(m=1\), the construction is particularly explicit:

\[
H_{1,d}(j)
=-\operatorname{Re}\rho_d(z_+(A))
-\operatorname{Im}\rho_d(z_+(A))(j-744).
\tag{7}
\]

## Positive algebraic limit

On a fixed compact set away from the kernel singular points, the exact ratio tends analytically to

\[
\rho_\infty(z)=r_\gamma(s)
=1-4\gamma-\frac{8\gamma}{s}.
\tag{8}
\]

Let \(u(j)=1/s_+(j)\), selecting the branch characterized by \(u(j)>1\) for positive real \(j\). It obeys

\[
j=256\frac{(u-1)^3}{u}.
\tag{9}
\]

This branch is a Pick function on the upper \(j\)-half-plane. Indeed, the only finite critical values of the rational map (9) are \(0\) and \(1728\). Its selected positive-real inverse has positive derivative. It therefore continues as a single analytic root throughout the simply connected upper half-plane, where it cannot cross the real \(u\)-axis: a real \(u\) would give a real \(j\). Its imaginary part remains positive. The selected root at \(j=1728\) is \(u=4\), which is simple; the other roots collide there. Reflection consequently extends the selected branch to \(\mathbb C\setminus(-\infty,0]\).

The expansions are

\[
u(j)=1+\left(\frac j{256}\right)^{1/3}+O(j^{2/3})
\quad (j\to0),
\qquad
u(j)=\frac{\sqrt j}{16}+\frac32+O(j^{-1/2})
\quad (j\to\infty).
\tag{10}
\]

A once-subtracted Cauchy formula now gives the positive representation

\[
u(j)=1+\int_0^\infty\frac{j}{j+x}\,\varrho(x)\,dx,
\qquad
\varrho(x)=\frac{\operatorname{Im}u(-x+i0)}{\pi x}>0.
\tag{11}
\]

The density is \(O(x^{-2/3})\) at zero and \(O(x^{-1/2})\) at infinity, which justifies this formula and the integrations below. Positivity on the cut can also be seen directly: for \(j=-x<0\), the cubic has a real root \(u_0\in(0,1)\), and the selected conjugate pair has real part \((3-u_0)/2\) and nonzero imaginary parts.

Let \(P_m\) be the real Hermite interpolant of \(u\) at \(A,\overline A\), with multiplicity \(m\) at each point. Interpolation of \(j/(j+x)=1-x/(j+x)\), followed by (11), gives the exact identity

\[
P_m(j)-u(j)
=D(j)^m\int_0^\infty
\frac{x\varrho(x)}{(j+x)D(-x)^m}\,dx.
\tag{12}
\]

In particular, for every real \(j>0\),

\[
P_m(j)>u(j)>1.
\tag{13}
\]

The coefficient of \(j^{2m-1}\) in \(P_m\) is

\[
\int_0^\infty\frac{x\varrho(x)}{D(-x)^m}\,dx>0.
\tag{14}
\]

For fixed \(m\), analytic Barnes convergence and Cauchy's derivative formula imply coefficientwise convergence

\[
H_{m,d}\longrightarrow H_{m,\infty}
:=-1+4\gamma+8\gamma P_m.
\tag{15}
\]

Thus \(H_{m,d}\) has degree exactly \(2m-1\) and positive leading coefficient, for all sufficiently large \(d\). In the simple-pole case,

\[
P_1(j)=\operatorname{Re}u(A)+\operatorname{Im}u(A)(j-744),
\tag{16}
\]

whose slope is strictly positive by the Pick property. This also follows from the signs in (3).

## Exact real-kernel positivity

For each fixed \(m\), there is \(d_m\) such that

\[
\boxed{\mathcal Q_{m,d}(x)>0
\quad\text{for every }0<x<1\text{ and every }d>d_m.}
\tag{17}
\]

Here is a proof which avoids using a compact Barnes estimate at an open endpoint. Positive leading coefficient and coefficientwise convergence in (15) give one finite \(J>1728\), independent of sufficiently large \(d\), such that \(H_{m,d}(j)\ge0\) for all \(j\ge J\). On that part of the real contour, (17) follows immediately from the imported strict positivity of \(Q_{0,d}\) and \(Q_{\gamma,d}\).

The preimage of \([1728,J]\) under \(x\mapsto j(x)\), with \(0<x<1\), is a compact subset of \((0,1)\). On this compact set, covariance and analytic Barnes convergence give

\[
\frac{Q_{\gamma,d}(x)}{Q_{0,d}(x)}
\longrightarrow r_\gamma(s(Tx)),
\qquad s(Tx)<0.
\tag{18}
\]

Using (13), the limiting numerator ratio satisfies

\[
H_{m,\infty}(j(x))+r_\gamma(s(Tx))
=8\gamma\left(P_m(j(x))-\frac1{s(Tx)}\right)>8\gamma.
\tag{19}
\]

Uniform convergence preserves a positive margin on this compact set, proving (17). The exact finite-\(d\) theorem therefore uses only compact Barnes convergence and the already imported global HMR positivity premise. It requires no unproved uniform ratio bound near \(x=0\) or \(x=1\).

## Transport and swapping

For the bare choice (5), retain \(d=c/8\) in the ordinary channel. If a common positive polynomial transport of total pair degree \(M\) is present, retain \(d=c/8+3M\). Its multiplier does not affect the positivity or selected-pole cancellation.

For a complementary pair, use the actual two parameters

\[
d_k=c/8+3M+3k/2,\qquad k=0,1,
\tag{20}
\]

and multiply each bare kernel by the common positive transport and \([256s]^{-k}\). **Construct \(H_{m,d_k}\) separately in each channel.** A polynomial constructed at \(d_0\) need not cancel a pole of the \(d_1\) kernel. Both channels then retain their original parities and normalization factors \(X(d_k)\).

There is a useful exact degree check. Let \(a_{m,d}>0\) be the leading coefficient of \(H_{m,d}\). At fixed \(d\), the beta kernel and invariant satisfy

\[
R_{0,d}(z)=-2X(d)z^{-2}(1+O(z^{-1})),
\qquad j(z)=256z^2(1+O(z^{-1})).
\tag{21}
\]

The other row divided by \(D^m\) is \(O(z^{-4m-2})\). Consequently the leading term of the combined bare kernel is nonzero:

\[
\mathcal R_{m,d}(z)
=-\frac{X(d)a_{m,d}}{128}z^{-4}(1+o(1)).
\tag{22}
\]

This improvement over the original \(z^{-2}\) tail holds for every fixed \(m\). After the channel multiplier the tail is \(O(z^{-4-2k})\), and covariance improves the corresponding real-endpoint power by two. Near either cusp, \(H_{m,d}(j)/D(j)^m=O(j^{-1})\) and \(D(j)^{-m}=O(j^{-2m})\). The accepted [fixed-charge swapping proof](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/swapping.md) therefore applies with stronger endpoint majorants. All constants and the finite pole order are fixed before the thermal sum is interchanged.

One may instead multiply (5) by \(s\) and set \(d=c/8+3M-3/2\). This retains the ordinary \(z^{-2}\) tail, but changes covariance parity because

\[
s(Tz)=-\frac{s(z)}{(1-z)^3}.
\tag{23}
\]

The resulting covariance has a plus sign, so this is an odd channel, naturally labelled \(k=-1\). A complementary partner must retain the corresponding shifted parameter and parity. Multiplication by \(s^{2m}\) with the old balanced parameter \(d=c/8+3M-3m\) would instead make the leading vertical tail \(z^{4m-4}\); it does not preserve the required swapping bound.

## Remaining pole and large-order boundary

The other two inverse branches of (9) have distinct values of \(u(A)\). At either of their points over \(A\), the limiting numerator in (5), divided by the beta kernel, equals

\[
8\gamma\bigl(u_+(A)-u_{\rm other}(A)\bigr)\ne0.
\tag{24}
\]

For fixed \(m\), the four unselected upper-half-plane poles therefore remain of order \(m\), for all sufficiently large \(d\). Their residues must still be retained. The construction removes the specific dominant mirror pair; it does not produce an everywhere holomorphic kernel.

There is also a precise limitation of the limiting interpolation mechanism. On the selected branch, (12) gives

\[
\frac{H_{m,\infty}(j)+r_\gamma(s_+(j))}{D(j)^m}
=8\gamma\int_0^\infty
\frac{x\varrho(x)}{(j+x)D(-x)^m}\,dx.
\tag{25}
\]

Here \(D(-x)=(x+744)^2+1\) is strictly increasing for \(x\ge0\). Normalizing the positive measure \(x\varrho(x)D(-x)^{-m}dx\) makes it concentrate at \(x=0\) as \(m\to\infty\). Thus the ratio of the integral in (25) at any two fixed arguments \(j,j_0\) off the negative real cut tends to \(j_0/j\). Its normalized logarithmic angular variation divided by \(m\) tends to zero. This is a statement about the algebraic Barnes limit and its Hermite interpolants.

Neither (15) nor the fixed-order positivity proof controls the joint regime \(m\asymp d\). Establishing a uniform finite-\(d\) analogue of (25), or identifying a different joint-limit behavior, is the outstanding step. The present exact construction is consequently a new legal finite-order cancellation mechanism, not an asymptotic improvement certificate.

## Contiguity side result

An exact identity encountered before the two-row construction is useful for future different-parameter combinations. Let

\[
a=2d+\frac32,\quad \theta=q\frac d{dq},\quad
F_d(q)={}_3F_2\left(-\frac12,\frac32,a;d+1,d+2;q\right),
\quad B_d=\left(1+\frac{3\theta}{a}\right)F_d.
\tag{26}
\]

The exact beta formula is

\[
\frac{R_d^\beta(z)}{X(d)}
=-\frac{2z-1}{(\sqrt z\sqrt{z-1})^3}B_d(q),
\qquad q=-\frac1{4z(z-1)}.
\tag{27}
\]

Comparing hypergeometric coefficients gives the differential contiguity identity

\[
\begin{aligned}
&(\theta+d+1)(\theta+d+2)(a+3\theta)B_{d+1}\\
&\qquad=\frac{(d+1)(d+2)}{(a+1)(a+2)}
(\theta+a)(\theta+a+1)(a+2+3\theta)B_d.
\end{aligned}
\tag{28}
\]

It holds first near \(q=0\), then by analytic continuation. This identity does not by itself provide a permitted positive scalar combination: its differential operators must not be treated as invariant rational multipliers. No generic linear-independence claim is needed for the two-row construction above.
