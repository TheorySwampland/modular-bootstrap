# Degree cost of exact mixed-kernel pole cancellation

Date: 2026-10-22. Status: an exact cancellation mechanism outside scalar modular multiplication is identified, together with its degree and swapping cost. The companion [mixed-kernel-pole-cancellation.md](mixed-kernel-pole-cancellation.md) proves positive real kernels for every fixed pole order at sufficiently large charge. No growing-order physical exclusion or improved spectral coefficient is asserted.

The [entry](../ENTRY.md) was read in full. This note executes no numerical producer, old certificate, or parameter search. The original contour functional and every remaining residue are retained.

## Scalar cancellation returns to a polynomial

First keep a common HMR parameter \(d\), common mixing parameter \(\gamma\), and common signed pair degree \(D\). A finite linear combination of balanced rational multipliers is then

\[
(Q,R)=s^{-2D}\mathcal R(j)
(Q_{d,\gamma},R_{d,\gamma}),
\qquad
\mathcal R(X)=\sum_i a_i\mathcal R_i(X),
\tag{1}
\]

where each \(\mathcal R_i\) is rational and grows like a positive constant times \(X^{2D}\) at infinity. In the positive-combination case \(a_i>0\), the leading coefficient cannot cancel. Positivity also ensures the usual real-kernel sign. The rational cancellation statement below remains algebraic without the sign assumption, but its degree conclusion is then weaker.

If all finite poles of \(\mathcal R\) cancel, it is a polynomial of degree at most \(2D\). For the positive combination its degree is exactly \(2D\), so its original balance is precisely the degree balance required by [the polynomial modular price](polynomial-modular-price.md). If \(D<0\), the only polynomial with this growth is zero, contradicting a nonzero positive combination. With signed coefficients, a cancellation of the leading degree can leave a different balance and requires a separate analysis; it is not classified by this reduction.

For the compact pole \(A=744+i\), the same conclusion follows from cancellation of the actual kernel pole at the selected near-vertical preimage: the base HMR kernel is nonzero there for all sufficiently large charge, so its scalar rational multiplier must be regular at \(j=A\). This removes that \(j\)-pole at every modular preimage. Thus, in a common scalar kernel, canceling only the dangerous preimage while retaining the other copies is not an available operation. Possible zeros of a different base kernel must be checked before applying this local argument to another pole.

## Two kernel rows change the cancellation equation

Fix \(0<\gamma<1/85\), and abbreviate

\[
R_0=R_d^\beta,
\qquad
R_\gamma=R_d^\beta+8\gamma dR_d^{\widetilde\alpha},
\qquad
D_A(X)=(X-A)(X-\bar A)=(X-744)^2+1.
\tag{2}
\]

Use the analytic inverse branch near the two near-vertical preimages, and define

\[
g_d(X)=-\frac{R_\gamma(z(X))}{R_0(z(X))}.
\tag{3}
\]

The denominator is nonzero on fixed neighborhoods of those points for sufficiently large \(d\). Reflection and the exact symmetry \(R(1-z)=R(z)\) imply conjugate Taylor data at \(A\) and \(\bar A\).

For each positive integer \(m\), let \(H_{m,d}\in\mathbb R[X]\) be the unique Hermite interpolant satisfying

\[
\deg H_{m,d}\le2m-1,
\qquad
H_{m,d}^{(k)}(A)=g_d^{(k)}(A),
\quad
H_{m,d}^{(k)}(\bar A)=g_d^{(k)}(\bar A),
\quad0\le k<m.
\tag{4}
\]

Then the actual mixed numerator

\[
H_{m,d}(j(z))R_0(z)+R_\gamma(z)
\tag{5}
\]

vanishes to order at least \(m\) at the selected mirror pair and at their lower-half-plane reflections. Therefore

\[
\frac{H_{m,d}(j)R_0+R_\gamma}{D_A(j)^m}
\tag{6}
\]

is regular at those points. This is exact at finite \(d\); it is not cancellation of a leading asymptotic coefficient alone.

The other modular preimages generally remain poles. For example, at another preimage \(p\) of \(A\), the order-\(m\) Laurent coefficient of (6) is

\[
\frac{R_\gamma(p)-
[R_\gamma/R_0](z(A))R_0(p)}
{[(A-\bar A)j'(p)]^m}.
\tag{7}
\]

If this coefficient vanishes, lower principal-part terms still have to be retained. Multiplication by a common balance factor or positive numerator multiplies the local expression and its derivative contributions in the usual way. Thus the complete original contour identity contains the residues at every remaining preimage, with the actual primary and vacuum winding numbers. The two-row construction cannot be analyzed by deleting the whole compact orbit.

The corresponding real kernel is formed with the same polynomial coefficients:

\[
Q_{\rm mix}
=\frac{H_{m,d}(j)Q_d^\beta+
Q_d^\beta+8\gamma dQ_d^{\widetilde\alpha}}
{D_A(j)^m}.
\tag{8}
\]

Positivity of (8) is a substantive additional condition because \(H_{m,d}\) need not be nonnegative. The fixed-order theorem in the companion establishes it on the whole real interval without adding a positive padding kernel. It does not establish a uniform threshold when \(m\) grows proportionally to the central charge.

## Balance and endpoint cost

Let \(q=\deg H_{m,d}\ge1\), and multiply (6) and (8) by \(s^b\), with integer \(b\). Include the usual second-channel factor \([256s]^{-k}\), \(k=0,1\), and choose

\[
d_k=\frac C8-\frac{3b}{2}+\frac{3k}{2}.
\tag{9}
\]

Here \(C\) is the physical central charge. Since \(s(Tz)=-s(z)/(1-z)^3\), the exact covariance is

\[
\boxed{
R_k(z)=-(-1)^{b+k}(1-z)^{C/4-2}Q_k(Tz).
}
\tag{10}
\]

In particular an odd balance power reverses the channel parity. The two complementary channels still have opposite parity. If both selected pole parts are to cancel, their Hermite polynomials must be constructed at their own actual values of \(d_k\); one shared finite-\(d\) polynomial is not presumed to interpolate both ratios.

At vertical infinity, \(s\sim-z^2\), \(j\sim256z^2\), and the nonzero leading beta kernel is proportional to \(z^{-2}\). The degree-\(q\) beta term in (5) dominates its degree-zero companion. Thus

\[
R_k(z)\asymp z^{2b+2q-4m-2-2k}.
\tag{11}
\]

The original thermal absolute majorant is bounded there. To retain its integrable endpoint power for both channels, it is sufficient and, for this leading term, necessary that

\[
b+q-2m\le0.
\tag{12}
\]

The largest compatible balance is therefore \(b=2m-q\). For the Hermite interpolants, the fixed-order theorem shows \(q=2m-1\) at sufficiently large \(d\). Consequently the maximal balance is just

\[
\boxed{b=1,\qquad d_k=C/8-3/2+3k/2.}
\tag{13}
\]

Keeping the former inverse-only balance \(s^{2m}\), with \(d=C/8-3m\), would instead make the first channel grow like \(z^{4m-4}\); it fails the fixed-charge vertical swapping bound. The nearly full numerator degree needed by the interpolation cannot be ignored.

For (13), the transport has the accepted \(z^{-2-2k}\) vertical decay and physical real-endpoint powers. Bare invariant division, \(b=0\), is also swappable and gives two extra powers of vertical decay. A common positive numerator may be included with its established balance and parameter shift; the additional cost in (12)–(13) is unchanged.

For the established fixed-order construction, a pole order \(m\) has therefore not produced an inverse degree of order \(m\) after interpolation. Whenever its top Hermite coefficient is nonzero, the maximal balance has net cusp degree differing from the original base by only one half-pair, or a threshold shift of \(3/2\) in the unscaled dimension. This degree fact alone does not classify every possible angular phase, but it rules out importing the earlier negative-mass phase formula unchanged.

## Positive interpolation remainder

The following analysis concerns the explicit Barnes-limit interpolation model, not an interchange of that limit with growing \(m\). The companion proves that the selected branch

\[
u(X)=\frac1{s_+(X)}>1,
\qquad X=256\frac{(u-1)^3}{u}
\quad(X>0)
\tag{14}
\]

is a complete Bernstein function with representation

\[
u(X)=1+\int_0^\infty\frac{X}{X+x}\rho(x)\,dx,
\qquad
\rho(x)=\frac{\operatorname{Im}u(-x+i0)}{\pi x}>0.
\tag{15}
\]

Let \(P_m\) be its conjugate Hermite interpolant at \(A,\bar A\), each with multiplicity \(m\). Polynomial division of \(1/(X+x)\), followed by (15), gives exactly

\[
\boxed{
P_m(X)-u(X)=D_A(X)^m\mathcal C_m(X),
\quad
\mathcal C_m(X)=\int_0^\infty
\frac{x\rho(x)}{(X+x)D_A(-x)^m}\,dx.
}
\tag{16}
\]

The limiting mixed Hermite polynomial is

\[
H_{m,\infty}=-1+4\gamma+8\gamma P_m.
\tag{17}
\]

On the selected branch, its cancellation remainder divided by \(D_A^m\) is therefore precisely \(8\gamma\mathcal C_m\). This is a positive Cauchy transform on the physical positive \(j\)-axis.

Put

\[
M_m=\int_0^\infty\frac{x\rho(x)}{D_A(-x)^m}\,dx>0.
\tag{18}
\]

The leading coefficient of \(P_m\) is \(M_m\). Since \(D_A(-x)=(x+744)^2+1\) is strictly increasing for \(x\ge0\), the probability measures proportional to the integrands in (18) converge to a point mass at zero. For example, comparison of \(x\ge\delta\) with any fixed subinterval of \((0,\delta)\) gives an exponentially decreasing mass ratio. Hence

\[
\boxed{
\frac{\mathcal C_m(X)}{M_m}\longrightarrow\frac1X
}
\tag{19}
\]

locally uniformly off the negative real axis, together with all fixed derivatives. On the positive real axis there is also the exact bound

\[
0\le-\frac{\mathcal C_m'(X)}{\mathcal C_m(X)}
\le\frac1X
\qquad(m\ge1).
\tag{20}
\]

After removal of the scalar normalization \(M_m\), this model therefore has no stationary logarithmic derivative proportional to \(m\). It does not retain the signed capacity variation of a bare denominator of order \(m\).

For a sharper size statement, (14) gives

\[
\rho(x)\sim\frac{\sqrt3}{2\pi\,256^{1/3}}x^{-2/3}
\quad(x\downarrow0),
\qquad D_0:=D_A(0)=553537.
\]

Laplace's endpoint estimate yields

\[
M_m\sim
\frac{\sqrt3\,\Gamma(4/3)}{2\pi\,256^{1/3}}
\left(\frac{D_0}{1488}\right)^{4/3}
m^{-4/3}D_0^{-m}.
\tag{21}
\]

This identifies the exponential normalization cost without evaluating any new contact instance.

## Padding and the unresolved joint limit

A simple way to force each separate numerator to be positive on every real \(j\)-value is to replace \(H_{m,\infty}\) by
\(H_{m,\infty}+c_mD_A^m\), for a sufficiently large positive constant \(c_m\). At \(X=744\), \(D_A(X)=1\) and (16)–(19) imply

\[
H_{m,\infty}(744)
\longrightarrow -1+4\gamma+8\gamma u(744)<0.
\tag{22}
\]

Indeed \(1<u(744)<4\), so the right side is at most \(-1+36\gamma<0\) for \(\gamma<1/85\). Thus this padding requires \(c_m\) bounded below by a positive constant. In the bare invariant construction it adds that constant times the original beta kernel, whereas the cancellation remainder has size \(M_m\) in (21). The polynomial degree also rises to \(2m\), so the maximally balanced construction must change from \(b=1\) to \(b=0\) to retain swapping. When \(m\) is proportional to charge in this limiting model, the padding kernel dominates exponentially. It cannot be discarded when assessing the full action.

The unpadded fixed-order construction avoids this particular cost through positivity of the complete mixed real kernel, rather than positivity of each displayed polynomial. Its unresolved issue is different: coefficientwise Barnes convergence and Hermite convergence at each fixed \(m\) do not give an estimate for \(m\asymp C\). High-order interpolation can amplify a small finite-\(d\) error. Equations (19)–(21) describe the limiting model only and are not a no-go theorem for every exact finite-\(d\), growing-order mixed kernel.

Every proposed joint scaling must control the exact real kernel, the primary and vacuum contour actions, and the principal parts at the other modular preimages in (7). The established universal upper bound remains unchanged.

The independent [crossing-jet order barrier](crossing-jet-order-barrier.md) excludes arbitrary real crossing-jet corrections supported on the same six compact poles when their order is at most \(\alpha C\), for a fixed positive \(\alpha\) and sufficiently small fixed inverse weight. That theorem concerns corrections to the preceding rational functional. The mixed-kernel construction here changes the original contour kernel and is not claimed to fall within that correction class. Orders beyond that barrier, other evaluation points, and the exact joint mixed-kernel limit remain separate questions.
