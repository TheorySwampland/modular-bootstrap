# Extreme spin and the exterior boundary

Date: 12 September 2026. This note derives a thermal law at individual spins with \(|J|/c\to\infty\), extending beyond the fixed rapidity domain of [spin-sector-integer-route.md](spin-sector-integer-route.md). The small chiral temperature may tend to zero at an arbitrary rate. The proof uses the full convergent angular contour and an ordinary thermal bound at the smaller transformed temperature; no parity symmetry or positive infimum twist gap is assumed.

The result shows that these extreme-spin sectors still have very large normalized thermal mass in the range \(0<y<1/2\). It also localizes their twist in a joint large-charge and large-spin limit. It does not control the exterior generating function beyond its actual fugacity singularities, force a primary of dimension near \(c/12\), or resolve Conjecture C.

## Setup

Use the full torus conditions and suppose a family obeys

\[
a=\frac{c-1}{12},\qquad
\Delta_\alpha\geq g\geq(1/12+\varepsilon)c,
\qquad \varepsilon>0,\qquad a\longrightarrow\infty.
\tag{1}
\]

The estimates also hold for the positive real-weight relaxation with integer spin and the same support, convergence and full modular identities. Let \(Y\) be a fixed compact interval in \((0,1/2)\), with endpoints \(y_-\) and \(y_+\). Choose

\[
0<\tau_0\leq\min(y_-/4,1/4),\qquad
y\in Y,\quad 0<\tau\leq\tau_0,\quad
T=2y-\tau.
\tag{2}
\]

Then \(\tau<T<1\), and \(T\) stays in a fixed compact subset of \((0,1)\). Constants are uniform over (2), the spectra in (1), and arbitrarily small \(\tau\). Define

\[
P(z_L,z_R)=\int e^{-2\pi(z_Lh+z_R\bar h)}\,d\mu,
\qquad
M_J(y)=\int_{J_\alpha=J}e^{-2\pi y\Delta_\alpha}\,d\mu.
\tag{3}
\]

For positive spin use \(b=\tau-y<0\), so the tilted left and right temperatures are \((\tau,T)\). The exact contour formula is

\[
M_J(y)=e^{2\pi bJ}\int_{-1/2}^{1/2}
P(\tau-ix,T+ix)e^{-2\pi iJx}\,dx.
\tag{4}
\]

It follows from the normally convergent periodic angular series on \(|\Im w|<y\), as in the linked spin sector note. For negative spin, interchange the two chiral temperatures throughout the argument.

## Global angular estimate

Write

\[
z_L=\tau-ix,\quad z_R=T+ix,\quad
A=\Re z_L^{-1}=\frac{\tau}{\tau^2+x^2},\quad
B=\Re z_R^{-1}=\frac{T}{T^2+x^2},\quad
m=\min(A,B),\quad V=\tau^{-1}+T^{-1}.
\tag{5}
\]

The exact independent-variable \(S\) relation gives

\[
\begin{aligned}
P(z_L,z_R)+v(z_L,z_R)
={}&(z_Lz_R)^{-1/2}
e^{\pi a(z_L^{-1}+z_R^{-1}-2y)}\\
&\times\bigl[P(z_L^{-1},z_R^{-1})+v(z_L^{-1},z_R^{-1})\bigr],
\end{aligned}
\tag{6}
\]

where \(v(z_L,z_R)=(1-e^{-2\pi z_L})(1-e^{-2\pi z_R})\). Square roots are the analytic right-half-plane branches. Positivity and \(h,\bar h>0\) imply

\[
|P(z_L^{-1},z_R^{-1})|\leq P(A,B)\leq M(m),
\qquad M(t)=\int e^{-2\pi t\Delta}\,d\mu.
\tag{7}
\]

The reviewed [thermal bound](thermal-control.md) supplies

\[
M(t)\leq Q_\varepsilon\quad(t\geq1),\qquad
M(t)\leq C_\varepsilon t^{-1}e^{2\pi a(t^{-1}-t)}
\quad(0<t<1),
\tag{8}
\]

with constants uniform for sufficiently large \(a\). Consequently the exponential part of the absolute bound in (6) is \(e^{\pi a(W-2y)}\), where

\[
W=A+B+2\max(m^{-1}-m,0).
\tag{9}
\]

The smaller-temperature bound loses a factor of two in a hot channel. At the extreme-spin saddle this loss still leaves a strict exponential gap over the whole period.

Indeed, \(A\geq B\) is equivalent to \(x^2\leq\tau T\), since \(\tau<T\). On that region

\[
B\geq\frac1{T+\tau}=\frac1{2y}>1.
\tag{10}
\]

Thus a hot minimum \(m<1\) must be \(A\). In that case

\[
W=B-A+\frac2A=B-A+2\tau+\frac{2x^2}{\tau},
\]

and, throughout \(|x|\leq1/2\),

\[
V-W
=\frac{1-2x^2}{\tau}+T^{-1}-B+A-2\tau
\geq\frac1{2\tau}-2\tau
\geq\frac1{4\tau}.
\tag{11}
\]

If \(m\geq1\), then \(W=A+B\), and

\[
V-W
=\frac{x^2}{\tau(\tau^2+x^2)}
+\frac{x^2}{T(T^2+x^2)}
\geq\frac12\min\left(\frac{x^2}{\tau^3},\frac1\tau\right).
\tag{12}
\]

Both inequalities are exact estimates of the whole transformed primary sum. No assumption about random spins or rational-cusp cancellation enters them.

To control prefactors, set

\[
B_0=\frac{(1-e^{-2\pi/\tau})(1-e^{-2\pi/T})}{\sqrt{\tau T}}.
\tag{13}
\]

It is bounded above and below by positive constants times \(\tau^{-1/2}\). Moreover

\[
\frac{|z_Lz_R|^{-1/2}}{B_0}
\leq C_Y\frac{\sqrt\tau}{(\tau^2+x^2)^{1/4}}\leq C_Y.
\]

The only remaining possible loss in (8) is \(m^{-1}\) in the hot branch. There \(m=A\), so \(m^{-1}\leq C/\tau\); the strict gap (11) absorbs this factor uniformly into a smaller \(e^{-ca/\tau}\) bound. The direct vacuum in (6) is likewise exponentially smaller than \(B_0e^{\pi a(V-2y)}\). Therefore

\[
\boxed{
\frac{|P(\tau-ix,T+ix)|}{B_0e^{\pi a(V-2y)}}
\leq C_{\varepsilon,Y}
\exp\left[-c_Ya\min\left(\frac{x^2}{\tau^3},\frac1\tau\right)\right].
}
\tag{14}
\]

This is uniform for all \(0<\tau\leq\tau_0\). In particular no comparison between \(\log(1/\tau)\) and \(a\) is assumed.

## Vacuum control and a shrinking complex neighborhood

On \(|x|\leq\tau\), one has \(x^2\leq\tau T\), so (10) applies. Also \(A\geq1/(2\tau)>1\). Both transformed temperatures are therefore at least \(1/(2y_+)>1\), after decreasing \(\tau_0\) if necessary. The gap-propagation estimate gives the pointwise relative error

\[
\begin{aligned}
P(\tau-ix,T+ix)
={}&B_y(\tau-ix)
e^{\pi a[(\tau-ix)^{-1}+(T+ix)^{-1}-2y]}\\
&\times[1+R_a(x)],\qquad
|R_a(x)|\leq C_{\varepsilon,Y}e^{-\kappa_{\varepsilon,Y}a},
\end{aligned}
\tag{15}
\]

where

\[
B_y(z)=\frac{(1-e^{-2\pi/z})(1-e^{-2\pi/(2y-z)})}
{\sqrt z\sqrt{2y-z}}.
\tag{16}
\]

The direct vacuum is included in \(R_a\): on this interval its ratio to the displayed term is \(O(e^{-ca/\tau})\). The estimate uses the actual chiral weights and an absolute thermal sum, so it does not need a positive lower bound on either \(h\) or \(\bar h\) separately.

There is also a holomorphic version. For some fixed \(0<r_0<1\), the disc \(|z-\tau|\leq r_0\tau\) stays in the right half-plane, its first transformed real temperature is at least \(c_Y/\tau\), and its second remains strictly above one. Exact \(S\) and (7)–(8) therefore give

\[
\ell_y(z):=\log P(z,2y-z)
=\pi a\left(z^{-1}+(2y-z)^{-1}-2y\right)
+\log B_y(z)+r_a(z),
\tag{17}
\]

with an analytic logarithm real on the positive real slice and \(|r_a(z)|\leq C e^{-\kappa a}\). On a smaller such disc, Cauchy estimates give, for each fixed \(n\geq1\),

\[
|r_a^{(n)}(\tau)|\leq C_n\tau^{-n}e^{-\kappa a},
\qquad
\partial_\tau^n\log B_y(\tau)=O_{Y,n}(\tau^{-n}).
\tag{18}
\]

The left null-factor derivatives contain powers of \(\tau^{-1}\) multiplied by \(e^{-c/\tau}\), which obey these bounds; the right temperature remains in a compact interval. Thus the shrinking analytic scale is retained explicitly, rather than hidden in a constant.

For example the exact canonical spin mean and variance at this tilt satisfy

\[
\begin{aligned}
m(\tau)
&=-\frac{\ell_y'(\tau)}{2\pi}
=\frac a2(\tau^{-2}-T^{-2})+O_Y(\tau^{-1}),\\
\sigma^2(\tau)
&=\frac{\ell_y''(\tau)}{4\pi^2}
=\frac a{2\pi}(\tau^{-3}+T^{-3})+O_Y(\tau^{-2}).
\end{aligned}
\tag{19}
\]

Every fixed higher derivative of \(\ell_y\) is \(O_{Y,n}(a\tau^{-n-1})\). In particular an exact mean saddle near the leading saddle below exists, and differs from it by \(O_Y(\tau^2/a)\): the mean error is \(O(\tau^{-1})\), while its derivative has magnitude comparable to \(a\tau^{-3}\). One may enlarge the edge interval by a fixed factor to contain that displacement. The leading-saddle formula that follows keeps its own prefactor explicitly and does not require this replacement.

## Uniform individual-spin theorem

For \(J>0\), choose the unique \(\tau\in(0,y)\) satisfying

\[
\boxed{\frac Ja=\frac12\left(\tau^{-2}-(2y-\tau)^{-2}\right).}
\tag{20}
\]

The right side decreases strictly from infinity to zero. In particular \(J/a\to\infty\) implies

\[
\tau\sim\sqrt{\frac a{2J}},
\tag{21}
\]

uniformly for \(y\in Y\).

**Theorem.** Whenever the solution of (20) satisfies \(\tau\leq\tau_0\),

\[
\boxed{
\begin{aligned}
M_J(y)
={}&\frac{(1-e^{-2\pi/\tau})(1-e^{-2\pi/T})}
{\sqrt{\tau T}\sqrt{a(\tau^{-3}+T^{-3})}}\\
&\times e^{\pi a(\tau^{-1}+T^{-1}-2y)+2\pi(\tau-y)J}
\left[1+O_Y\!\left(\frac\tau a\right)
+O_{\varepsilon,Y}(e^{-\kappa a})\right].
\end{aligned}
}
\tag{22}
\]

The same formula holds for \(M_{-J}(y)\), with the same leading expression and error bounds. The theorem is uniform for arbitrary functions \(\tau(a)\in(0,\tau_0]\), including temperatures smaller than any prescribed exponential in \(a\). No parity relation between the actual two sectors is assumed.

To prove (22), insert (15) into the exact contour (4). Put

\[
x=\tau u,\qquad N=\frac a\tau,\qquad q=\frac\tau T.
\]

After normalization by the value at zero, the leading exponent is

\[
\pi N\left[
\frac1{1-iu}-1
+q\left(\frac1{1+iqu}-1\right)
-i(1-q^2)u
\right].
\tag{23}
\]

Equation (20) cancels its linear term exactly. Its quadratic term is \(-\pi N(1+q^3)u^2\). The normalized amplitude \(B_y(\tau-i\tau u)/B_y(\tau)\) has uniformly bounded derivatives on a fixed small complex \(u\)-disc: its only small-temperature exponential is \(e^{-2\pi/[\tau(1-iu)]}\), whose differentiated powers are uniformly controlled there.

On a symmetric interval \(|u|\leq N^{-2/5}\), the odd amplitude and cubic-exponent corrections integrate to zero against the centered Gaussian. The remaining error has relative size \(O_Y(N^{-1})\). The Gaussian width in the original angular variable is

\[
\frac{\tau}{\sqrt{N(1+q^3)}}
=\frac1{\sqrt{a(\tau^{-3}+T^{-3})}}.
\tag{24}
\]

The remaining part of \(|x|\leq\tau\) is controlled by the same Gaussian estimate. The pointwise error in (15) is integrated against the absolute vacuum profile, whose integral has the width (24); it therefore remains a relative \(O(e^{-\kappa a})\) error.

For \(|x|>\tau\), (14) gives an absolute error of order \(e^{-cN}\) after normalization by the tilted value. Division by the local width costs at most

\[
\frac{\sqrt N}{\tau}=\frac{N^{3/2}}a.
\tag{25}
\]

For \(a\) bounded below, this polynomial is absorbed by \(e^{-cN}\), uniformly even at arbitrarily small \(\tau\). This is why a lost angular prefactor cannot invalidate the stated rate. The negative-spin formula follows by interchanging the two chiral arguments in the proof. This completes the theorem.

## Twist at a superlinear spin

Define the positive spin-cap thermal mass

\[
A_J(y)=e^{2\pi y|J|}M_J(y)
=\int_{J_\alpha=J}e^{-2\pi y(\Delta_\alpha-|J|)}\,d\mu.
\tag{26}
\]

Consider any integer-spin sequence with \(|J|/a\to\infty\). Formula (22) implies, uniformly on \(Y\),

\[
\log\left[\sqrt{|J|}\,e^{-2\pi\sqrt{2a|J|}}A_J(y)\right]
=\pi a\left(\frac1{2y}-2y\right)+O_Y(a\tau+1).
\tag{27}
\]

To see the cancellation, the spin-cap exponent in (22) is

\[
\pi a\left(\frac2\tau+\frac1T-\frac\tau{T^2}-2y\right),
\]

while \(\sqrt{2a|J|}=a\tau^{-1}\sqrt{1-(\tau/T)^2}\). Their leading difference is \(\pi a(T^{-1}-2y)+O_Y(a\tau^3)\). Replacing \(T\) by \(2y\) costs \(O_Y(a\tau)\). The prefactor in (22), multiplied by \(\sqrt{|J|}\), is bounded above and below by positive constants and tends to \((1-e^{-\pi/y})/(2\sqrt y)\). Thus (27) retains no uncontrolled \(\log|J|\) remainder, even when \(|J|\) grows exceptionally quickly.

The conditional canonical distribution in this spin sector consequently obeys

\[
\boxed{
\frac{\Delta-|J|}{a}
\longrightarrow 1+\frac1{4y^2},
\qquad a\to\infty,\quad |J|/a\to\infty,
}
\tag{28}
\]

with exponentially small probability outside each fixed neighborhood. For example, its upper tail at \(d_*=1+(4y^2)^{-1}\) is bounded by

\[
e^{-2\pi ta(d_*+\delta)}\frac{A_J(y-t)}{A_J(y)}.
\]

Choose a small fixed \(t>0\) with both temperatures in \((0,1/2)\). The \(\sqrt{|J|}\) and \(e^{-2\pi\sqrt{2a|J|}}\) factors cancel in the ratio. The exponent in (27) has derivative \(-2\pi d_*\), so its logarithmic rate is \(-2\pi t\delta+O(t^2)+o(1)<0\). The lower tail is analogous. This uses neighboring values, not differentiation of the asymptotic error.

Every sufficiently large spin along such a sequence therefore contains a primary in the corresponding twist window. Taking the charge and spin limit first, then \(y\uparrow1/2\), gives

\[
\limsup\frac{\Delta_{\min}(J)-|J|}{a}\leq2,
\tag{29}
\]

where \(\Delta_{\min}(J)\) is the infimum of primary dimensions, or of the relaxed support, at spin \(J\); in the original discrete class it is attained. The law guarantees that this sector is nonempty eventually. Its dimensions are still at least \(|J|\gg c\), so (29) gives no all-spin primary gap bound near \(c/12\).

## Integer test and remaining boundary

Equation (27) also gives the definite rate

\[
\boxed{
\frac{\log A_J(y)}{\sqrt{a|J|}}\longrightarrow2\pi\sqrt2,
\qquad |J|/a\to\infty.
}
\tag{30}
\]

Thus moving to these extreme-spin sectors does not produce small normalized mass. Applying the [sectorwise Newton theorem](newton-integer-route.md) with the valid cap \(\Delta\geq|J|\), every coefficient sign through degree \(A_J(y)+1\) is already nonnegative for positive real weights. The energy, power and third-moment corrections bounded by a constant times \(A_J^{-1}\) in the earlier spin note retain correspondingly small upper envelopes. These are consequences of the new actual sector law, not an assertion about every possible graded exterior constraint.

The shrinking-domain derivative estimate (18) is also available for a future exterior saddle: the canonical mean is of order \(a/\tau^2\), the variance is of order \(a/\tau^3\), and the angular width is of order \(\sqrt{\tau^3/a}\). An extension of a dense two-variable coefficient argument must retain these scales and its exact generating function. No new theorem about coefficients beyond the finite-fugacity cap is asserted here.

The restriction \(y<1/2\) has a specific role. It keeps the second transformed chiral temperature strictly above one while the first diverges. At \(y\geq1/2\), the total dimension gap gives no comparable exponential bound on the sum with one transformed temperature large and the other at or below one. Small positive chiral weights can accumulate without a positive infimum twist gap. The present proof supplies no uniform replacement in that regime.

For each fixed \(c>1\), the same saddle argument in the stated \(y\)-range has a weaker unconditional variant: the relative error in (22) tends to zero as \(|J|\to\infty\), without a violating-gap assumption. In the central angular region the first transformed temperature tends to infinity and the other is bounded below by a fixed positive number; every nonvacuum \(h>0\), and a finite ordinary thermal sum provides a common dominator. Dominated convergence therefore removes the transformed nonvacuum term. The global estimate uses the finite number \(M(1)\) in place of a uniform \(Q_\varepsilon\). Its constants and onset can depend on the entire fixed spectrum. This fixed-charge limit does not supply a rate uniform in \(c\) and is not substituted for the joint theorem above.

No parity hypothesis, finite spin cutoff, formal Fourier extraction or near-chiral sparsity condition was used. The unresolved exterior transition still concerns information that survives beyond the controlled fugacity disc or the cold-image temperature range; the extreme-spin regime proved here does not furnish such an obstruction. Conjecture C remains unresolved.

## Verification

An independent complete-artifact review accepted the full angular branch estimate, uniform extreme-spin asymptotic, shrinking holomorphic derivative bounds, exact-saddle displacement, local-width error comparison, normalized mass, conditional twist and fixed-charge dominated-convergence variant. Review requested the strict inequality \(\tau<T\); the stated choice \(\tau_0\leq y_-/4\) incorporates that correction. Relative links, control characters, display delimiters and the equation sequence were checked locally. All primary transforms converge normally in their stated domains, and every angular error is compared with the actual shrinking saddle width. No external classification theorem or numerical optimizer is used.
