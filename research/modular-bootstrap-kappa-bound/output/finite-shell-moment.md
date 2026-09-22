# Finite thermal moment interpolation

This note proves that any fixed finite family of the cutoff-C thermal windows can be matched exactly by a signed scalar shell output with exponentially small critical relative norm. It uses the fixed-order window theorem in [inverse-rate.md](inverse-rate.md), the vacuum source estimates specified there, and the scalar shell convention in [spatial-construction.md](../work/spatial-construction.md). It does not prove the complete shell-control criterion, the required inverse-energy upper bound, or a new feasible κ.

## Statement

Fix

\[
\kappa=\frac1{10},\qquad\beta=\frac15,\qquad\gamma=\frac14,
\qquad b=\kappa a,\quad B=\beta a,\quad C=\gamma a.
\]

Let \(\nu_a=-\mathbf1_{0<E\le b}\mu_a^{\rm vac}\) be the actual vacuum-only deletion source. For a fixed integer \(N\ge0\), put \(m=N+1\) and choose window orders \(\nu_j=32+j\), \(0\le j\le N\). Denote their cutoff-C thermal null functions by \(v_{j,a}(E)\). Each is the difference of the normalized order-\(\nu_j\) and order-\(\nu_j+1\) Bessel windows, exactly as in the sharp theorem.

There are signed scalar shell numerators \(r_a\), supported in \(\Omega_C\setminus\Omega_B\), such that for every sufficiently large a,

\[
\boxed{\langle v_{j,a},\nu_a+r_a\,d\omega\rangle=0
\quad(0\le j\le N).}
\tag{1}
\]

They also satisfy

\[
\boxed{\limsup_{a\to\infty}\frac1a
\log\|r_a/H_a\|_\infty<0,}
\tag{2}
\]

where \(H_{a,J}(E)=\epsilon_0(a+E+1)^{-10}e^{2\pi\sqrt a\mathcal S(E,J)}\) is the inherited critical integrated reserve, with \(\epsilon_0=(2^{20}66^6)^{-1}\). Equation (2) is a bound on the correction relative to this reserve; it is not a claim that H is a pointwise lower bound for the vacuum at spin edges.

The construction uses exactly m fixed-width scalar intervals at distinct fixed macroscopic energies. Its constants and starting scale depend on N and those intervals. No uniform result for \(N=N(a)\) is asserted.

## Explicit shell interval

Define

\[
F_\gamma(y)=\sqrt y+\sqrt{\gamma(\gamma-y)},\qquad
M_\gamma=F_\gamma(\kappa)
=\frac1{\sqrt{10}}+\sqrt{\frac3{80}}.
\tag{3}
\]

The maximum of \(F_\gamma\) is at \(y=\gamma/(1+\gamma)=\beta\). Every point in

\[
I=(1/5,21/100)
\]

has \(F_\gamma(y)>M_\gamma\). One elementary strict enclosure suffices: \(F_\gamma(y)>F_\gamma(21/100)=\sqrt{21}/10+1/10>11/20\), while \(M_\gamma<13/25\), because \(1/\sqrt{10}<8/25\) and \(\sqrt{3/80}<1/5\). Thus the margin is greater than \(3/100\), without relying on rounded decimals.

For a fully specified node choice, take

\[
y_i=\frac15+\frac{i+1}{100(N+2)},\qquad0\le i\le N.
\tag{4}
\]

They are increasing, distinct, and lie in I. Define the scalar numerator

\[
\rho_{i,a}(E,J)=\mathbf1_{J=0}\,E\,
\mathbf1_{[ay_i,ay_i+1]}(E).
\tag{5}
\]

It has exactly one unit of ordinary mass because \(d\omega_0=dE/E\). Its pointwise size is polynomial in a; an arbitrary unit-mass bump would not have supplied that guarantee. For sufficiently large a, these intervals are disjoint and lie strictly between B and C in the scalar row.

## Invertible leading matrix

Write

\[
x_i=1-y_i/\gamma,\qquad
G_\nu(x)=
\frac{x^{\nu/2}-x^{-(\nu+1)/2}}{\nu+1/2}
-\frac{x^{(\nu+1)/2}-x^{-(\nu+2)/2}}{\nu+3/2}.
\tag{6}
\]

The leading matrix is \(A_{ji}=G_{\nu_j}(x_i)\). It is invertible for every increasing choice of the distinct energies \(y_i\) in I.

Here is a self-contained sign argument. Put \(z=-\tfrac12\log x\). Then

\[
G_\nu(x)=4e^{z/2}\int_0^z
\sinh((\nu+1)t)\sinh(t/2)\,dt.
\tag{7}
\]

The kernel \(\sinh(nt)\) is strictly totally positive for \(n,t>0\). Indeed, expand it in positive odd powers. Finite Cauchy–Binet expresses every ordered minor of a truncated series as a sum of products of generalized Vandermonde determinants and positive coefficients. Those determinants are positive for increasing positive nodes and increasing powers. The term with powers \(1,3,\ldots,2m-1\) is already strictly positive. Passing to the convergent full series preserves that strict lower bound.

Composition with the weighted integration kernel \(\mathbf1_{t<z}\sinh(t/2)\) preserves strict positivity. In the ordered integral formula for the determinant, both determinants are nonnegative; on

\[
0<t_1<z_1<t_2<z_2<\cdots<t_m<z_m
\]

the step-kernel determinant is one and the hyperbolic-sine determinant is positive. This region has positive measure. Multiplying each column by \(4e^{z_i/2}>0\) gives \(\det A>0\), since increasing energy gives increasing z.

For existence alone, there is also a shorter independent check. With \(u=\sqrt x\), every \(G_\nu(u^2)\) is a Laurent polynomial. In a nontrivial finite linear relation, its largest order has a nonzero coefficient at the unique lowest power \(u^{-\nu-2}\), a contradiction. Thus every finite family is analytically independent on every open interval, already implying the existence of invertible evaluation nodes. The strict positivity argument additionally validates the explicit nodes (4).

## Exact bump matrix

Let

\[
K_{ji}(a)=\langle v_{j,a},\rho_{i,a}\,d\omega\rangle
=\int_{ay_i}^{ay_i+1}v_{j,a}(E)\,dE.
\tag{8}
\]

Set \(\lambda=4\pi\gamma a\), \(s_i=2\pi/\sqrt{x_i}\), and

\[
L_i=\int_0^1e^{-s_i u}\,du
=\frac{1-e^{-s_i}}{s_i}>0,
\]

\[
D_i(a)=\lambda x_i^{-1/4}
e^{-\lambda(1-\sqrt{x_i})}L_i.
\tag{9}
\]

Uniform fixed-order window asymptotics on each interval give

\[
K_{ji}(a)=D_i(a)\left[G_{\nu_j}(x_i)+O_N(a^{-1})\right].
\tag{10}
\]

The factor \(L_i\) is necessary. The exponent changes by order one across a fixed-width energy interval:

\[
-\lambda\left(1-\sqrt{x_i-\frac{u}{\gamma a}}\right)
=-\lambda(1-\sqrt{x_i})-\frac{2\pi u}{\sqrt{x_i}}+O_N(a^{-1}).
\]

Consequently \(K(a)\operatorname{diag}(D_i(a)^{-1})\to A\). This matrix and its inverse are uniformly bounded for all sufficiently large a. In particular K is exactly invertible, not merely a sampled or asymptotic moment matrix.

## Exact interpolation and cost

Define the exact target vector

\[
t_j(a)=-\langle v_{j,a},\nu_a\rangle,
\qquad c(a)=K(a)^{-1}t(a),
\qquad r_a=\sum_{i=0}^N c_i(a)\rho_{i,a}.
\tag{11}
\]

This proves (1) immediately. The coefficients are ordinary real numbers at the signed continuous initialization stage; no integer quadrature claim is being made for them.

For every selected fixed order, the vacuum source estimate gives

\[
|t_j(a)|\le C_Na^4
e^{4\pi(M_\gamma-\gamma)a}.
\tag{12}
\]

To check the endpoint and all-spin scope of this bound, the fixed-order window is at most \(C_Na\exp\{4\pi a[\sqrt{\gamma(\gamma-E/a)}-\gamma]\}\) through the source range. Multiply the actual vacuum estimate \(1100aE e^{2\pi\sqrt a\mathcal S(E,J)}\), use \(\mathcal S(E,J)\le2\sqrt E\), and integrate with \(\sum_J\int_0^b E\,d\omega_J\le3b^2\). The scalar factor E is retained, so the infinite mass of \(dE/E\) at zero is never integrated against a constant bound.

Combining (9)–(12) gives

\[
|c_i(a)|\le C_Na^3
\exp\left\{4\pi\left[M_\gamma-
\sqrt{\gamma(\gamma-y_i)}\right]a\right\}.
\tag{13}
\]

On interval i, the scalar reserve has exponential rate \(4\pi\sqrt{y_i}\), the bump numerator is \(O(a)\), and the reserve's denominator costs \(O(a^{10})\). Since the intervals are disjoint,

\[
\boxed{\|r_a/H_a\|_\infty
\le C_Na^{14}
\exp\left\{-4\pi\min_i
[F_\gamma(y_i)-M_\gamma]a\right\}.}
\tag{14}
\]

The positive margin proved above establishes (2). In particular, the explicit node choice has a decay exponent strictly larger than \(3\pi/25\). Choosing all nodes in a smaller fixed interval just above β makes the exponent arbitrarily close to

\[
4\pi\left[\sqrt{\gamma(1+\gamma)}-M_\gamma\right]
=0.617512219138117\ldots.
\tag{15}
\]

N is fixed before the interval, matrix constants, and sufficiently large a are selected. The determinant may be very small when N is large or nodes are close; that affects constants and the starting scale and is not omitted from the quantifier.

## Sign and exact rate

The stronger source asymptotic also determines the eventual coefficient signs. The leading source measure concentrates at \(E/a=\kappa\), since \(\kappa<\gamma/(1+\gamma)\). The denominator-one vacuum term is positive, and its remainder is exponentially smaller. Hence

\[
\frac{t_j(a)}{t_0(a)}
\longrightarrow
\frac{G_{\nu_j}(1-\kappa/\gamma)}
{G_{32}(1-\kappa/\gamma)},
\qquad
\lim a^{-1}\log t_0(a)=4\pi(M_\gamma-\gamma).
\tag{16}
\]

The target column lies strictly to the left of every shell column in energy. Strict positivity of all ordered evaluation determinants and Cramer's rule therefore give the alternating signs \((+,-,+,\ldots)\) for the limiting interpolation coefficients. All are nonzero. Positive diagonal column scaling in (10) preserves these eventual signs for the exact coefficients c(a). In particular, matching two adjacent windows uses a positive lower-energy bump and a negative higher-energy bump; the positive-shell obstruction is respected.

The same argument strengthens (13) to an exact logarithmic rate for each coefficient. Therefore

\[
\lim_{a\to\infty}a^{-1}\log\|r_a/H_a\|_\infty
=-4\pi\min_i[F_\gamma(y_i)-M_\gamma]<0.
\tag{17}
\]

Only fixed orders enter (16)–(17). There is no use of a fixed-order Bessel expansion at an order growing with a.

## Unmatched next window

For this square interpolation construction, a remaining energy obstruction can be proved rather than merely left open. Keep the same m shell intervals and add the next order \(\nu_m=32+m\). Write

\[
g_\kappa=\bigl(G_{32+j}(1-\kappa/\gamma)\bigr)_{j=0}^{m-1},
\qquad b=A^{-1}g_\kappa.
\]

The next-row extrapolation residual is

\[
\Delta_m=G_{32+m}(1-\kappa/\gamma)
-\sum_{i=0}^{m-1}b_iG_{32+m}(x_i).
\tag{18}
\]

It is nonzero. The augmented evaluation matrix with columns consisting of the m shell energies followed by κ has determinant \(\det(A)\Delta_m\). Moving κ to the first column requires m transpositions and leaves an ordered strictly positive evaluation determinant. Therefore \(\operatorname{sgn}\Delta_m=(-1)^m\).

Equations (10), (11), and source concentration (16) now imply

\[
\lim_{a\to\infty}a^{-1}
\log|\langle v_{m,a},\nu_a+r_a\,d\omega\rangle|
=4\pi(M_\gamma-\gamma).
\tag{19}
\]

The leading coefficient cannot vanish because it is a nonzero multiple of \(\Delta_m\). This statement concerns the exact finite-a interpolant, not merely the leading matrix.

For any Hilbert seed σ supported in \(\Omega_C\) whose complete output there is \(\nu_a+r_a\,d\omega\), pairing its output with the truncated next window and applying energy Cauchy–Schwarz gives

\[
|\langle v_{m,a},\nu_a+r_a\,d\omega\rangle|
\le\langle U_{m,a},P_CU_{m,a}\rangle^{1/2}
\langle\sigma,P_C\sigma\rangle^{1/2}.
\]

The window energy has upper rate \(-8\pi\gamma\). Consequently

\[
\boxed{\liminf_{a\to\infty}a^{-1}
\log\sqrt{\langle\sigma,P_C\sigma\rangle}
\ge4\pi M_\gamma.}
\tag{20}
\]

Thus this m-bump/m-window prescription never achieves the cheaper shell-control energy cap, for any fixed m, despite its exponentially small relative shell output. The result does not cover a growing number of bumps or a general signed distributed profile.

## Construction limit

These profiles exactly remove every chosen fixed finite thermal obstruction while remaining exponentially small relative to the shell reserve. Thus finite moment cancellation is affordable with signed output, and a finite fixed list of these witnesses cannot by itself establish impossibility of the signed shell-control problem.

The theorem does not provide an upper bound on \(\langle r_a-g,S^{-1}(r_a-g)\rangle\), the energy of the seed needed to realize this output; (20) proves that the next thermal mode retains the enlarged-cutoff lower exponent for this prescription. It also does not impose the actual threshold equation \(\langle S^{-1}\zeta,r_a\rangle=d_s\); the thermal windows vanish at the scalar origin and deliberately do not test that threshold. Adding a threshold row would require a separate conditioning estimate for the enlarged interpolation matrix. Consequently the complete spectrum construction and κ improvement remain unproved.

The next distinct problem is uniform interpolation as the number of controlled modes grows with a, together with the threshold and Schur-energy bounds. Constants that are harmless for each fixed N may then contribute at exponential order. The present theorem isolates that quantifier change rather than assuming it.

## Review

The independent [review](../work/finite-shell-review.md) derived the strict determinant sign, the fixed-width column factor, the coefficient rate, the alternating signs, and the unmatched-next-window obstruction without editing this note. Its review agreed with the elementary Laurent-polynomial independence check. No numerical quadrature, finite Schur matrix, or spectral node enumeration is used in the proof.
