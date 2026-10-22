# Elliptic single-order cost

This note computes the exponential minimum hot-thermal mass for a concrete degree-growing integral elliptic subproblem. Retain the two forbidden jets \((n,0)\) and \((0,n)\), where \(n\not\equiv0\pmod3\) and \(n/a\to\alpha>0\). Their exact source, the integer-spin restriction, and positive integer multiplicities are all retained.

For every shifted gap slope \(0<\kappa\le1/2\), optimizing this family over the derivative-order slope gives a required mass exponent

\[
\frac b2+\frac{b^2}{2s},\qquad b=\pi\sqrt3,\quad 0<s<b.
\]

The universal thermal-cap exponent \(4\pi^2/s\) exceeds it by at least \(\pi/\sqrt3\). Thus this entire specified witness family cannot exclude a gap near the current shifted upper slope, which is below \(1/2\). This is an evaluated family obstruction, not a conclusion about arbitrary combinations of elliptic jets.

## Exact subproblem

Use \(E=\Delta-a\), and abbreviate

\[
L_n(x)=L_n^{-1/2}(x),\qquad b=\pi\sqrt3.
\]

The two raw forbidden-jet equations are

\[
\sum_\alpha(-1)^{J_\alpha}d_\alpha e^{-bE_\alpha}
L_n\bigl(b(E_\alpha+J_\alpha)\bigr)=-S_{n,a},
\tag{1}
\]

\[
\sum_\alpha(-1)^{J_\alpha}d_\alpha e^{-bE_\alpha}
L_n\bigl(b(E_\alpha-J_\alpha)\bigr)=-S_{n,a},
\tag{2}
\]

where the complete vacuum source is

\[
S_{n,a}=e^{ba}(1+e^{-b})
\left[L_n(-ba)+e^{-b}L_n\bigl(b(2-a)\bigr)\right].
\tag{3}
\]

The equality of the two sources follows from the four vacuum numerator atoms, not from a parity assumption on an unknown spectrum. For \(a>2\), both Laguerre values in (3) are positive.

Let \(\mathfrak M_{n,a}(\kappa;s)\) be the infimum of

\[
M(s)=\sum_\alpha d_\alpha e^{-sE_\alpha}
\]

over finite positive-integer spectra satisfying (1)–(2), integer spin, \(E\ge\max(\kappa a,|J|)\), and a prescribed unit scalar atom at \(E=\kappa a\). Thus the gap is attained exactly. The finite elliptic realization theorem ensures feasibility in general; below an explicit two-row construction attains the sharp exponential cost for this subproblem. These spectra are not asserted to satisfy the other modular equations.

## Weighted atom norm

Put

\[
K_{n,a}(\kappa;s)=
\sup_{E\ge\max(\kappa a,|J|),\ J\in\mathbb Z}
e^{-(b-s)E}\left|L_n\bigl(b(E+J)\bigr)\right|.
\tag{4}
\]

Equation (1) gives the exact lower bound

\[
\mathfrak M_{n,a}(\kappa;s)\ge\frac{S_{n,a}}{K_{n,a}(\kappa;s)}.
\tag{5}
\]

This bound uses the absolute atom norm and therefore does not replace the spin sign by an assumed positive sign.

The Laguerre generating function gives, for \(x\ge0\) and \(0<r<1\),

\[
|L_n(x)|\le(1-r)^{-1/2}r^{-n}
\exp\left(\frac{xr}{1+r}\right).
\tag{6}
\]

Indeed, on \(|z|=r\), the largest real part of \(-xz/(1-z)\) occurs at \(z=-r\). Set

\[
r_0=\frac{b-s}{b+s}.
\]

For \(r\le r_0\), using \(E+J\le2E\) in (6) gives

\[
K_{n,a}(\kappa;s)\le
(1-r)^{-1/2}r^{-n}
\exp\left\{\kappa a\left[
\frac{2br}{1+r}-(b-s)\right]\right\}.
\tag{7}
\]

The bracket is nonpositive. This supplies a global upper bound, including arbitrarily high energies and every spin row.

Let

\[
\alpha_0=\frac{\kappa(b^2-s^2)}{2b}.
\]

For \(n/a\to\alpha>0\), minimization of (7) gives the following exact exponential atom norm:

\[
\lim_{a\to\infty}\frac1a\log K_{n,a}(\kappa;s)
=\mathcal K(\alpha,\kappa;s),
\tag{8}
\]

\[
\mathcal K(\alpha,\kappa;s)=
\begin{cases}
\displaystyle
\alpha\log\frac{b+s}{b-s},&\alpha\ge\alpha_0,\\[6pt]
\displaystyle
-(b-s)\kappa+\alpha(1+e^{-\eta}+\eta),
&0<\alpha<\alpha_0,
\end{cases}
\tag{9}
\]

where, in the second branch,

\[
2b\kappa=2\alpha(1+\cosh\eta),\qquad\eta>0.
\]

The matching lower bound in (8) comes from atoms near the chiral edge \(J=E\). In the first branch take

\[
\frac Ea\longrightarrow e_*(\alpha,s)
=\frac{2\alpha b}{b^2-s^2}\ge\kappa;
\tag{10}
\]

in the second branch take \(E/a\to\kappa\). Choose an integer spin within a bounded distance of the selected edge energy. At these arguments the Laguerre polynomial lies strictly beyond its turning point. The negative real saddle gives the exponent in (9), so integer spin changes only subexponential factors.

For clarity, the needed saddle calculation follows directly from the generating function. If \(u=\alpha(1+r)^2/r>4\alpha\), then the coefficient integral at \(x=au\) has its unique maximum-modulus saddle at \(z=-r\), and

\[
L_n(au)=
\frac{(-1)^n(1+o(1))}{\sqrt{2\pi a\alpha(1-r)}}
\exp\left[a\left(\frac{ur}{1+r}-\alpha\log r\right)\right]
\tag{11}
\]

when \(n=\alpha a\). For general \(n/a\to\alpha\), use \(n/a\) in the saddle parameter; the stated exponential limit is unchanged. The angular second derivative is \(-\alpha(1-r)/(1+r)<0\), and all other arcs have strictly smaller real part. This also fixes the sign \((-1)^n\). Formula (11) at \(r=r_0\), or at the interior minimizer of (7), proves the lower bound.

## Source phase and integer attainment

Let \(t>0\) be determined by

\[
b=2\alpha(\cosh t-1).
\]

The positive real saddle for the negative Laguerre argument gives

\[
\lim_{a\to\infty}\frac1a\log S_{n,a}
=\mathcal S(\alpha)
:=b+\alpha(t+1-e^{-t}).
\tag{12}
\]

For example, with \(r=e^{-t}\), the saddle relation is \(b=\alpha(1-r)^2/r\), the exponent is \(br/(1-r)-\alpha\log r\), and its prefactor is \([2\pi a\alpha(1+r)]^{-1/2}\). The shifts by two in (3) change only bounded factors and cannot cancel the positive source.

The lower bound (5) is exponentially sharp even with positive integer multiplicities and both equations retained, apart from the unavoidable mass of the prescribed scalar atom. Precisely,

\[
\boxed{
\lim_{a\to\infty}\frac1a
\log\mathfrak M_{n,a}(\kappa;s)
=\max\{\mathcal F(\alpha,\kappa;s),-s\kappa\},
\qquad
\mathcal F:=\mathcal S-\mathcal K.
}
\tag{13}
\]

Without the prescribed scalar atom, and requiring only gap at least \(\kappa a\), the exponent is exactly \(\mathcal F\). The maximum in (13) matters for some very large order slopes, when \(\mathcal F<-s\kappa\); it will not affect the optimized answer below.

Here is an explicit attainment argument. Choose a positive integer \(J\) within a bounded distance above the edge energy selected in (10), or above \(\kappa a\) in the active-gap branch, with

\[
J+n\equiv1\pmod2.
\]

Place equal multiplicities at spins \(J\) and \(-J\), with a common energy \(E\ge J\). At \(E_0=J\), their common contribution to either equation is

\[
(-1)^Je^{-bE_0}
\left[L_n(2bE_0)+L_n(0)\right].
\tag{14}
\]

The first term is exponentially larger than the second and has sign \((-1)^n\), so (14) has the required negative sign. The same remains true under a sufficiently small upward energy movement. The prescribed scalar atom changes the target by an exponentially subleading amount compared with (3).

Let \(g(E)>0\) be minus the paired contribution, and let \(T>0\) be the source after including that scalar atom. Choose

\[
d=\left\lceil\frac{T}{g(E_0)}\right\rceil.
\]

The integer \(d\) is exponentially large. The saddle calculation, differentiated at fixed \(J\), gives

\[
\frac{d}{dE}\log g(E)
\longrightarrow-\frac{b}{1+r}<0
\]

near \(E_0\), where \(r\) is the relevant saddle radius. Therefore an upward displacement \(E-E_0=O(d^{-1})\) solves \(d\,g(E)=T\) exactly. Both equations hold because the atom pair is symmetric. The paired hot mass \(2d e^{-sE}\) has exponent \(\mathcal F\). Adding the prescribed scalar contribution \(e^{-s\kappa a}\) gives exactly the maximum in (13); the factor two and the integer rounding have no exponential cost.

This construction has finite support, positive integer multiplicities, integer spin, uncensored support, an attained prescribed gap, and all thermal convergence. It only solves the specified two elliptic equations.

## Optimized phase below one-half

Suppose \(0\le\kappa\le1/2\). In the active-gap branch, differentiation of (13) gives

\[
\partial_\alpha\mathcal F=t-\eta>0.
\]

Indeed,

\[
\cosh t=1+\frac{b}{2\alpha},\qquad
\cosh\eta=\frac{b\kappa}{\alpha}-1,
\]

and their difference is positive when \(\kappa\le1/2\). In the inactive-gap branch,

\[
\partial_\alpha\mathcal F
=t-\log\frac{b+s}{b-s}.
\]

The unique maximum therefore occurs at

\[
\alpha_*=
\frac{b(b^2-s^2)}{4s^2},
\qquad
e_*(\alpha_*,s)=\frac{b^2}{2s^2}\ge\frac12.
\tag{15}
\]

It lies in the inactive-gap branch since \(\alpha_*/\alpha_0=b^2/(2s^2\kappa)\ge1\). Substitution gives

\[
\boxed{
\sup_{\alpha>0}\mathcal F(\alpha,\kappa;s)
=\frac b2+\frac{b^2}{2s},
\qquad 0\le\kappa\le\frac12.
}
\tag{16}
\]

The right-hand side is positive, so replacing \(\mathcal F\) by the actual anchored cost exponent \(\max\{\mathcal F,-s\kappa\}\) leaves this supremum unchanged. This identifies the actual phase responsible for the failure of this family: its optimal thermal-cost atoms occur at shifted energy at least \(a/2\), on the chiral edge. Moving a proposed gap anywhere below \(a/2\) leaves the optimized cost unchanged.

For the actual modular class with fixed \(\kappa>0\), the universal thermal cap is

\[
M_a(s)\le
\frac{2\pi/s}{1-r_a(s)}e^{4\pi^2a/s},
\qquad
r_a(s)=\frac{2\pi}{s}
e^{-\kappa a(4\pi^2/s-s)}.
\]

Since \(b^2=3\pi^2\), its exponent exceeds (16) by

\[
\boxed{
\frac{4\pi^2}{s}
-\left(\frac b2+\frac{b^2}{2s}\right)
=\frac{5\pi^2}{2s}-\frac b2
>\frac\pi{\sqrt3},\qquad 0<s<b.
}
\tag{17}
\]

Thus optimizing the order and hot temperature cannot turn this single-order holomorphic/antiholomorphic family into an exclusion at any \(0<\kappa\le1/2\). The conclusion is uniform in the leading exponential sense and includes the current target neighborhood \(\kappa\simeq0.39577\).

## Scope

The explicit two-row spectra show that this family's failure is a true feasibility-versus-cost statement with integer atoms, not merely a weak upper estimate on a dual polynomial. They need not obey thermal caps at other temperatures or any additional modular equation. Imposing many different orders simultaneously, using mixed jets, or coupling elliptic and self-dual constraints may have a higher minimum cost. None of those stronger systems is decided by this calculation.
