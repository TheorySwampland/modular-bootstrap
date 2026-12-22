# Independent review of fixed-charge spectral swapping

Date: 2026-09-29. Reviewed [the argument](swapping.md), the full [entry](../../ENTRY.md), the [target class](../../input/problem.md), the saved [HMR v2 source](../../input/arxiv/1905.01319v2/README.md), and the relevant round 14–21 reports. A separate subreview independently derived the finite-contour phase, orientation, and large-arc estimate.

**Verdict: the corrected fixed-charge absolute-swapping statement is supported for the target class.** Two qualifications were missing from the initial draft and have been incorporated into the reviewed version: thermal \(S\) invariance in its extension to positive measures, and the analytic-sheet restriction on a horizontal finite contour. Neither repair changes the target-class theorem or the intended round 21 contours. This review does not establish the large-charge kernel estimates, vacuum sign, primary sign, or any improved gap bound.

## Spectral majorant

The positivity argument uses actual state coefficients. After factoring out \(q^{-c/12}\), the complete vacuum has the nonnegative descendant series \(\prod_{n\ge2}(1-q^n)^{-2}\). A nonvacuum torus character has the nonnegative series \(q^\Delta\prod_{n\ge1}(1-q^n)^{-2}\). Consequently the absolute value of each complete character at \(x+iy\) is bounded by its value at \(iy\). Applying the triangle inequality separately to the two terms in each crossing vector is legitimate.

At \(y\ge1\), nonnegative state dimensions give the explicit choice

\[
C_Z=e^{-\pi c/6}\mathcal Z(i),\qquad
\mathcal Z(iy)\le C_Ze^{\pi cy/6}.
\]

Thermal convergence proves local uniform convergence in the upper half-plane: on a compact set, all primary terms are dominated by a convergent thermal sum at its positive minimum imaginary part. The same holds after the \(S\) map. The physical imaginary-axis equality therefore extends by the holomorphic identity theorem to the thermal continuation. No angular \(T\) invariance, integer spin, parity, or integer multiplicity is needed here.

The original extension to merely positive thermally convergent measures was too broad. For example, multiplicities \(d_n=\lceil e^{n^{3/4}}\rceil\) at \(\Delta=n\) give finite thermal sums at every positive temperature but a small-temperature logarithm growing as a positive constant times \(y^{-3}\), rather than the required \(O(y^{-1})\). Positivity and convergence alone do not imply the real-endpoint estimate. The corrected scope explicitly adds thermal \(S\) invariance and nonnegative support. The target class already supplies both.

## Kernel and real endpoint

All lower parameters in the five regularized hypergeometric factors of HMR equations (117) and (123) are positive for \(d>0\). Their expansions at zero, combined with their displayed prefactors, give \(R_d^\beta,R_d^{\widetilde\alpha}=O(z^{-2})\) at infinity. This is a fixed-parameter estimate and does not require a large-\(d\) lemma.

Writing \(A(z)=b(z)[256z(1-z)]^{-k}\), direct substitution gives

\[
\frac{A(Tz)}{A(z)}=(-1)^k(1-z)^{6M+3k},
\qquad 2d=c/4+6M+3k.
\]

Thus the transported covariance and its sign are exactly

\[
R(z)=-(-1)^k(1-z)^{c/4-2}Q(Tz).
\]

Since \(b\) is bounded at infinity, \(R(z)=O(|z|^{-2-2k})\). Apply covariance on the negative ray \(Tz\), with \(z\uparrow1\), to obtain \(Q(z)=O((1-z)^{c/4+2k})\). A cancellation in the leading coefficient improves the estimate. Multiplication by the common real symmetric factor also preserves the original gluing equation; the factor \((-1)^k\) belongs only to the covariance.

For \(z=1-\epsilon\), \(\pi/t=\log(16/\epsilon)+O(\epsilon\log(1/\epsilon))\). Multiplication of the thermal bound by the prefactor therefore gives \(O(\epsilon^{-c/4})\) for either crossing term. The absolute spectral integrand is \(O(\epsilon^{2k})\), which is integrable. This calculation includes the complete vacuum and applies for each fixed charge even if the chosen integer \(M\) grows along a family of charges.

## Vertical cusp

The inverse-lambda branch starting at \(\tau(1/2)=i\) maps \(z=1/2+iT\), \(T>0\), to the right half of the unit semicircle and approaches the cusp \(1\). Schwarz symmetry gives \(\tau(\overline z)=-\overline{\tau(z)}\); combining it with \(\tau(1-z)=-1/\tau(z)\) proves \(|\tau|=1\).

For \(w=1/(1-\tau)=1/2+iV\), direct algebra gives

\[
\frac1{\operatorname{Im}\tau}=V+\frac1{4V}.
\]

The lambda transformations under \(\tau\mapsto\tau-1\) and \(\tau\mapsto-1/\tau\) give \(\lambda(w)=1/(1-z)\), with the correct sign and sheet. Hence

\[
e^{\pi V}=16|1-z|(1+O(|z|^{-1})).
\]

Using \(|z(1-z)|=|1-z|^2\) on this vertical line, the quantity at issue can be written exactly as

\[
\left(\frac{e^{\pi V}}{16|1-z|}\right)^{c/6}
e^{\pi c/(24V)}\longrightarrow1.
\]

This verifies the cancellation claimed in equation (9), including its constant. The crossed argument has the same imaginary part. The resulting absolute spectral tail is \(O(T^{-2-2k})\). No unproved phase cancellation between primary contributions enters this estimate. Together with the real endpoint and local convergence, this proves an integrable absolute majorant and hence Tonelli/Fubini interchange and absolute convergence of the sum of functional actions.

## Finite contour

The phase in the finite formula is correct. On the upper boundary of the negative ray, \(\tau(Tu+i0)=1+it(u)\). The prefactor contributes \(e^{-i\pi c/12}\), \(\eta^{-2}\) contributes \(e^{-i\pi/6}\), and the primary exponential contributes \(e^{2\pi i(\Delta-(c-1)/12)}\). Their product is \(e^{2\pi i(\Delta-c/8)}\).

Deforming the vertical contour through an upper-half-plane arc \(\Gamma:z_0\to Tz_0\), followed by the ray \(Tz_0\to-\infty\), gives the displayed positive \(\operatorname{Re}\int_\Gamma Rf\) term. The derivative \(T'(u)=-(1-u)^{-2}\) cancels the covariance minus sign, giving the factor \(+(-1)^k\cos(2\pi(\Delta-c/8))\). Thus there is no missing channel sign or contour-orientation sign.

The original prescription \(\Gamma=\lambda(x+it(z_0))\), \(0\le x\le1\), was not justified for arbitrary \(z_0\). The principal upper-\(z\) sheet corresponds to the ideal triangle above the semicircle \(|\tau-1/2|=1/2\). The horizontal segment stays in that triangle when \(t(z_0)>1/2\). At equality it touches the branch cut at \(\lambda((1+i)/2)=2\); below it the segment crosses into another sheet. The corrected note permits an arbitrary compact upper-half-plane arc and restricts the horizontal alternative to \(t(z_0)>1/2\).

The closing arc is harmless. Uniformly on a large upper-half-plane semicircle, the same cusp coordinate has bounded real part and \(\operatorname{Im}w=\pi^{-1}\log(16|z|)+O(|z|^{-1})\). From \(\tau=1-1/w\) and the eta transformation,

\[
f_\Delta(z)=O\!\left(\frac{|z|^{-(c-1)/6}}{\log|z|}\right)
\]

for each fixed real \(\Delta\). This is stronger than the sufficient bound quoted in the note. Multiplying by \(R=O(|z|^{-2-2k})\) and an arc length \(O(|z|)\) makes the closing contribution vanish for \(c>1\). Spectral interchange on the resulting finite contour follows independently from the two real-endpoint estimates and compact thermal convergence; it does not require summing individual large-arc estimates.

## Audit boundary

The corrected proof settles the fixed-charge spectral interchange required by this transported pair. Its constants may depend on the fixed charge, fixed kernel, and fixed spectrum. It supplies neither a spectrum-independent starting charge for positivity nor a sign theorem at any charge. The remaining large-charge and all-dimension sign obligations must continue to be tracked separately.
