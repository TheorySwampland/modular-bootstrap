# Exact finite-parameter HMR ratio

The ratio used in the [mixed-kernel construction](mixed-kernel-pole-cancellation.md) has an exact hypergeometric simplification. It is analytic with real reflection on every fixed disk \(|u|<4\), for sufficiently large HMR parameter, and this supports uniform contour arguments for growing Hermite degree. Globally it has a positive-real pole approaching \(j=1728\), followed by a genuine branch point there. Therefore the complete Bernstein representation of its algebraic large-parameter limit must not be imported as an exact finite-parameter identity.

All formulas below use the exact normalization and branches in the [kernel review](../../modular-bootstrap-kappa-bound-2/work/full-spin-separation/hmr-design/kernel-review.md). The only asymptotic input is the [accepted Barnes lemma](../../modular-bootstrap-kappa-bound-2/work/upper-bound-audit/barnes/PROOF.md), with ordinary Cauchy estimates on smaller compact sets. The arguments are analytic; no producer or parameter scan is run.

## Scalar reduction

Let

\[
a=2d+\frac32,\qquad q=-\frac1{4z(z-1)}=\frac{u}{4},
\qquad \theta=q\frac d{dq},\qquad
r=\sqrt z\sqrt{z-1},\qquad d>0.
\tag{1}
\]

Define

\[
\begin{aligned}
F_d(q)&={}_3F_2\left(-\frac12,\frac32,a;d+1,d+2;q\right),\\
B_d(q)&=\left(1+\frac{3\theta}{a}\right)F_d(q),\\
G_d(q)&={}_3F_2\left(-\frac12,-\frac12,a;d+2,d+2;q\right),\\
J_d(q)&={}_3F_2\left(\frac12,\frac12,a+1;d+2,d+2;q\right).
\end{aligned}
\tag{2}
\]

The beta kernel is exactly

\[
\frac{R_d^\beta(z)}{X(d)}=-\frac{2z-1}{r^3}B_d(q).
\tag{3}
\]

Converting the two shifted hypergeometric rows in the alpha-tilde kernel into derivatives of \(G_d\) shows that its bracket, after multiplication by \(d+1\), is

\[
\mathcal A_d(q)
=G_d(q)-\frac{(2d+3)(2d+5)}a\theta G_d(q)
-\frac6a\theta(\theta-1)G_d(q).
\tag{4}
\]

There is an exact factorization

\[
\boxed{\mathcal A_d(q)=(1-q)J_d(q).}
\tag{5}
\]

For completeness, let \(g_n\) be the coefficient of \(q^n\) in \(G_d\), and let \(h_n\) be the coefficient in \(J_d\). The Pochhammer relations give

\[
h_n=\frac4a(n-\tfrac12)^2(n+a)g_n.
\tag{6}
\]

Using \(h_{-1}=0\), direct subtraction yields

\[
h_n-h_{n-1}
=g_n\left[1-\frac{(2d+3)(2d+5)}a n
-\frac6a n(n-1)\right].
\tag{7}
\]

This proves (5) by power series, then by analytic continuation. Since \(1-q=(2z-1)^2/(4r^2)\), the entire alpha-tilde kernel simplifies to

\[
\frac{R_d^{\widetilde\alpha}(z)}{X(d)}
=\frac{(z-2)(z+1)(2z-1)}{2(d+1)r^5}J_d(q).
\tag{8}
\]

In particular, all square-root prefactors cancel from the ratio. For the actual mixing \(0<\gamma<1/85\), write

\[
\rho_d(z)=\frac{R_d^\beta(z)+8\gamma dR_d^{\widetilde\alpha}(z)}{R_d^\beta(z)}.
\]

Then

\[
\boxed{
g_d(u):=-\rho_d
=-1+\frac{4\gamma d}{d+1}(1+2u)
\frac{J_d(u/4)}{B_d(u/4)}.}
\tag{9}
\]

Equation (9) is an identity at the actual finite parameter in each channel. A change in \(d\) changes the function being interpolated; no shared interpolant between shifted channels is implied.

## Positive integral and beta zero

The new numerator admits a positive double Euler integral:

\[
J_d(q)
=\mathbb E\left[(1-qUV)^{-2d-5/2}\right],
\qquad
U,V\text{ independent with law }\operatorname{Beta}(1/2,d+3/2).
\tag{10}
\]

The principal branch is used. The integral follows by expanding the binomial series and taking the two beta moments. It is positive for real \(q<1\), and its value at \(q=1\) is finite and positive. Equivalently, the excess of \(J_d\) is \(1/2\).

Every nonconstant coefficient of \(F_d\), and hence of \(B_d\), is strictly negative. Thus

\[
B_d(q)=1-\sum_{n\ge1}t_n(d)q^n,
\qquad t_n(d)>0.
\tag{11}
\]

At fixed \(d\), the gamma-ratio asymptotic of these coefficients is

\[
t_n(d)\sim
\frac{3\Gamma(d+1)\Gamma(d+2)}{a\pi\Gamma(a)}n^{-1/2}.
\tag{12}
\]

Consequently \(B_d\) strictly decreases from \(1\) to \(-\infty\) on \((0,1)\). It has exactly one zero there, denoted \(q_b(d)\), and this zero is simple. It is also the closest zero to the origin: for \(|q|<q_b\),

\[
\left|\sum_{n\ge1}t_nq^n\right|
\le\sum_{n\ge1}t_n|q|^n<1.
\tag{13}
\]

On \(|q|=q_b\), equality is possible only at \(q=q_b\), since all positive powers occur. The numerator in (9) cannot cancel this zero because \(J_d(q_b)>0\).

For sufficiently large \(d\), \(q_b>1/4\), and the zero corresponds on the selected algebraic branch to

\[
j_b(d)=64\frac{(4q_b(d)-1)^3}{q_b(d)}\in(0,1728).
\tag{14}
\]

Compact Barnes convergence implies \(B_d\to1\) on every closed disk strictly inside \(|q|<1\). Therefore

\[
q_b(d)\longrightarrow1,
\qquad j_b(d)\longrightarrow1728\text{ from below}.
\tag{15}
\]

The pole of \(g_d\) at \(q_b\) has negative residue:

\[
\operatorname*{Res}_{q=q_b}g_d(4q)
=\frac{4\gamma d}{d+1}
\frac{(1+8q_b)J_d(q_b)}{B_d'(q_b)}<0.
\tag{16}
\]

The derivative of \(j(q)\) is positive for \(q>1/4\), so the residue in the \(j\) coordinate is also negative. This disproves an exact representation analytic throughout the positive \(j\) axis, such as the negative-cut complete Bernstein representation of the limiting function. A negative residue at a real pole is compatible with the broader Pick class; (16) alone does not disprove that broader property.

## Actual branch point

The Abelian consequence of (12) is

\[
B_d(q)\sim-L_d(1-q)^{-1/2},
\qquad
L_d=\frac{3\Gamma(d+1)\Gamma(d+2)}{a\sqrt\pi\Gamma(a)}>0,
\quad q\to1^-.
\tag{17}
\]

Since \(J_d(1)>0\), (9) gives

\[
g_d(4q)
=-1-\kappa_d\sqrt{1-q}+o(\sqrt{1-q}),
\qquad
\kappa_d=\frac{36\gamma dJ_d(1)}{(d+1)L_d}>0.
\tag{18}
\]

The square-root term is nonzero, so the finite-parameter ratio also has a genuine branch point at \(q=1\), equivalently \(j=1728\). In particular,

\[
\lim_{q\to1^-}g_d(4q)=-1
\quad\text{for every fixed }d,
\qquad
\lim_{q\to1^-}\lim_{d\to\infty}g_d(4q)=-1+36\gamma.
\tag{19}
\]

This explicitly exhibits a nonuniform endpoint limit. Stirling's formula gives

\[
L_d\sim\frac{3}{2\sqrt2}\,4^{-d}.
\tag{20}
\]

Equation (20) alone does not determine the distance \(1-q_b(d)\): that would also require uniform control of the regular part of \(B_d\) in the shrinking boundary layer. No such pole-distance asymptotic is asserted here.

## Compact analytic control

The global obstruction does not affect a fixed compact contour separated from \(j=1728\). For any \(R<4\), (13) and (15) imply that (9) is a single analytic function of \(u\) on \(|u|\le R\), for all sufficiently large \(d\). Its coefficients are real, so it satisfies exact real reflection there.

Analytic Barnes convergence gives

\[
g_d(u)\longrightarrow-1+4\gamma+8\gamma u
\tag{21}
\]

uniformly on \(|u|\le R\); Cauchy's formula gives convergence of every fixed derivative on smaller disks. For example, the original alpha bracket is \(d^{-1}(1-q)+o(d^{-1})\), uniformly away from \(q=1\); division of the exact identity (5) then gives \(J_d\to1\). The beta convergence gives \(B_d\to1\).

For the contour \(|j-744|=800\), one has \(|j|\le1544\). The algebraic equation \(j=256(u-1)^3/u\) implies

\[
|u|\ge3.9
\ \Longrightarrow\
|j|\ge256\frac{(3.9-1)^3}{3.9}>1544.
\tag{22}
\]

Thus every selected inverse value on this contour has \(|u|<3.9\). The function \(g_d\) itself has no square-root ambiguity there: it is the analytic function (9). Only the algebraic map \(u(j)\) has to be followed across its negative-real cut. Real reflection and derivative convergence in (21) are therefore available uniformly on the compact domain needed for that contour argument, even though the exact ratio has the remote pole and cut described above.

These identities do not remove the four remaining modular-orbit poles of the mixed kernel, change the full vacuum null combination, or equate the parameters of the two complementary channels. They supply the exact finite-parameter analytic input needed to control the selected-branch Hermite construction.
