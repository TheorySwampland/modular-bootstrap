# Constrained norm for the actual spectral packet

The positive constrained norm gives a uniform bound for the actual Padé denominator at every physical spectral node. The bound is an explicit product over the actual target interpolation zeros, with a polynomial prefactor. It requires neither a boundary limit for the denominator potential nor division by the individual Padé-root factors.

A Cauchy–Schwarz version bounds the complete positive-square divided-difference integral on any prescribed spectral subset. Applied before the physical source integral, it retains the full Legendre remainder kernel, hence both source and target contributions. The resulting leading-source action is maximized at the retained energy endpoint. Optimizing the remaining spectral and spin variables is treated separately in [packet-constrained-spin-cutoff.md](packet-constrained-spin-cutoff.md).

The [entry](../ENTRY.md) was read in full. The input is the actual discrete constrained-norm comparison in [pade-coupled-potential.md](pade-coupled-potential.md), uniform under physical translation as established in [translated-pade-stability.md](translated-pade-stability.md). The sample normalization and its polynomial Bessel bound are [joint-spectral-packet.md](joint-spectral-packet.md). This new note changes no source, denominator, projection, or scalar multiplicity.

## Actual constrained norm

Fix a physical nonzero-spin row and write
\[
\begin{gathered}
\delta=\frac{J^2}{4B},\quad r=\frac{\delta}{ad},\quad
b=p_0+r,\quad 0\le r\le .625,\\
q_n=p_{n,a}+r,\qquad
\mu_r=\sum_{n\ge1}h_{n,a}\delta_{q_n},\qquad
Q=Q_{r,a},\\
W(p)=\prod_{\ell=1}^{L}(p-x_\ell),\quad
L=2m+1,\quad -1<x_\ell<1.
\tag{1}
\end{gathered}
\]
The weights satisfy \(c\le h_{n,a}\le C\) uniformly over the complete actual spectrum. The polynomial \(Q\) is monic of degree \(m\) and orthogonal for \(d\mu_r/W\).

For a physical source coordinate \(\xi\), define
\[
\begin{gathered}
A=\sqrt{b-\xi},\qquad v_\ell=\sqrt{b-x_\ell},\\
\Pi_+(\xi)=\prod_{\ell=1}^{L}(A+v_\ell),\qquad
\Pi_-(\xi)=\prod_{\ell=1}^{L}(A-v_\ell),\qquad
\vartheta(\xi)=\frac{\Pi_-(\xi)}{\Pi_+(\xi)}.
\tag{2}
\end{gathered}
\]
Throughout the source, \(\xi\le-p_0<-1\), so \(A>v_\ell\). Uniform compactness of the source and translation ranges gives
\[
0<\vartheta(\xi)\le\theta_*^{L},\qquad \theta_*<1,
\tag{3}
\]
with a fixed \(\theta_*\).

Put
\[
\mathcal N_{a,r}(\xi)
=\min_{\substack{\deg P\le m\\P(\xi)=1}}
\int\frac{|P(p)|^2}{(p-\xi)W(p)}\,d\mu_r(p).
\tag{4}
\]
The minimizer is exactly \(Q(p)/Q(\xi)\). Indeed, every admissible difference from this polynomial is \((p-\xi)R(p)\), with \(\deg R<m\), and its cross term vanishes by the actual orthogonality. Hence
\[
\mathcal N_{a,r}(\xi)
=\frac{I_r(\xi)}{Q(\xi)^2},\qquad
I_r(\xi)=\int\frac{Q(p)^2}{(p-\xi)W(p)}\,d\mu_r(p).
\tag{5}
\]
The accepted discrete norm comparison and the exact continuous minimum give
\[
\boxed{
 c a\frac{2\pi}{A\Pi_+(\xi)^2[1-\vartheta(\xi)]}
\le\mathcal N_{a,r}(\xi)
\le
 C a\frac{2\pi}{A\Pi_+(\xi)^2[1-\vartheta(\xi)]}.
}
\tag{6}
\]
All constants are uniform over physical rows and source coordinates. This statement concerns the actual infinite discrete measure; the continuous norm is only the proved comparison formula.

## Bound at every actual node

Every term of the positive sum (5) is at most the sum. Therefore, at every actual spectral node,
\[
\frac{h_{n,a}|Q(q_n)/Q(\xi)|^2}
{(q_n-\xi)W(q_n)}
\le\mathcal N_{a,r}(\xi).
\tag{7}
\]
Combining (6) and (7) gives the explicit finite-charge estimate
\[
\boxed{
\left|\frac{Q(q_n)}{Q(\xi)}\right|^2
\le
C a\frac{(q_n-\xi)W(q_n)}
{h_{n,a}A\Pi_+(\xi)^2[1-\vartheta(\xi)]}.
}
\tag{8}
\]
In particular,
\[
\boxed{
\left|\frac{Q(q_n)}{Q(\xi)}\right|
\le C\sqrt{a(q_n-\xi)}
\prod_{\ell=1}^{L}
\frac{\sqrt{q_n-x_\ell}}
{\sqrt{b-\xi}+\sqrt{b-x_\ell}}.
}
\tag{9}
\]
The constants in (9) are uniform in \(n\), including the complete unbounded node sequence. A collision between a Padé root and a spectral node simply makes the left side zero. There is no reciprocal root-separation factor.

## Bound for the square integral

For any prescribed spectral index set \(\mathcal I\) and coefficients \(c_n\), Cauchy–Schwarz in the exact positive weights gives
\[
\boxed{
\left|\sum_{n\in\mathcal I}c_n\frac{Q(q_n)}{Q(\xi)}\right|^2
\le
\mathcal N_{a,r}(\xi)
\sum_{n\in\mathcal I}
\frac{(q_n-\xi)W(q_n)}{h_{n,a}}|c_n|^2.
}
\tag{10}
\]
It is enough that the sum on the right converge. The infinite version follows by its finite-subset bound and Cauchy convergence. The same inequality also bounds the absolute sum: apply it to \(|c_n|\) and \(|Q(q_n)/Q(\xi)|\).

The exact interpolation-at-Padé-roots identity in [spectral-divided-difference.md](spectral-divided-difference.md) writes this actual spectral contraction as a \(Q^2\)-weighted divided-difference integral. Consequently (10) is a quantitative estimate for that integral at the prescribed root tuple. It does not assume a sign for the divided difference or any global convexity of its multiplier.

## Physical source multiplier

Let
\[
\lambda_n=E_n(B)+\delta,\qquad u_n=p_{n,a}-p_0>0,
\qquad \xi=\xi(E),
\tag{11}
\]
and keep the exact fixed genuine-jet ratio
\[
R_{j,J,n}=\frac{V_j(\lambda_n)}{ad\,\Pi'_B(E_n(B))}.
\tag{12}
\]
For each source energy, define
\[
c_n(E)=
\left(\frac{-ad u_n}{B+\delta-E}\right)^K
\mathcal K_N(q_n,\xi(E))R_{j,J,n}.
\tag{13}
\]
The actual sample contraction on \(\mathcal I\), after expanding its full source transform, is
\[
\mathfrak S_{j,a}^{\mathcal I}
=e^\Lambda\sum_{J\ne0}\int
\Pi_B(E-\delta_J)
\sum_{n\in\mathcal I_J}c_n(E)
\frac{Q_{r_J,a}(q_n)}{Q_{r_J,a}(\xi(E))}
\,d\mu_{a,J}^{>}(E).
\tag{14}
\]
Thus (10) supplies
\[
\boxed{
\begin{aligned}
|\mathfrak S_{j,a}^{\mathcal I}|
\le e^\Lambda\sum_{J\ne0}\int
&\Pi_B(E-\delta_J)\sqrt{\mathcal N_{a,r_J}(\xi(E))}\\
&\times\left[
\sum_{n\in\mathcal I_J}
\frac{(q_n-\xi(E))W_{r_J}(q_n)}{h_{n,a}}
|c_n(E)|^2
\right]^{1/2}d|\mu_{a,J}^{>}|(E).
\end{aligned}
}
\tag{15}
\]
For the leading source alone, the measure in (15) is its actual positive density. The full signed source is retained by total variation when that version of the estimate is used.

No source or target contour was removed in (13)–(15): \(\mathcal K_N\) is the exact projected Cauchy remainder, including its target projection. These formulas therefore bound the prescribed packet itself. They are not an estimate for an isolated determinant pole or turning-cut component.

The accepted sample bound gives
\[
|R_{j,J,n}|
\le C_j(1+a)^{D_j}(1+u_n)^{D_j}
\tag{16}
\]
for each fixed jet. For moving windows \(H=B-t\sqrt a\), with \(t\) in a fixed bounded interval, the same estimate carries the already proved factor \(e^{O(\sqrt a)}\). It does not alter the exponential rate below. Combining (9), (13), and (16), the entire denominator-dependent source multiplier is explicitly
\[
\boxed{
\left(\frac{d u_n}{\beta-E/a+\delta/a}\right)^K
\prod_{\ell=1}^{L}
\frac{\sqrt{b+u_n-x_\ell}}
{\sqrt{b-\xi(E)}+\sqrt{b-x_\ell}}
\,|\mathcal K_N(b+u_n,\xi(E))|,
}
\tag{17}
\]
up to the displayed polynomial sample factors and the physical \(\Pi_B\) factor. Formula (17) uses the actual target interpolation zeros at finite charge.

## Source endpoint reduction

Write \(x=E/a\), \(j=|J|/a\), and
\[
D=\frac{j^2}{4\beta},\quad r=D/d,\quad b=p_0+r,
\quad \xi(x)=\frac{x-c}{d},\quad
\gamma(x)=\operatorname{arcosh}\frac{c-x}{d}.
\tag{18}
\]
On any fixed spectral annulus, the standard positive exterior Legendre formula bounds the kernel, up to a polynomial factor, by
\[
\exp\{N[\gamma(x)-\operatorname{arcosh}(b+u)]\}.
\tag{19}
\]
The leading MWK entropy and the source product yield the following exact finite-target-zero upper action:
\[
\begin{aligned}
\mathcal H_{a}(x,j,u)={}&
2\pi\bigl(\sqrt{x+j}+\sqrt{x-j}\bigr)
+4\pi\sqrt{\beta(\beta-x+D)}\\
&+\frac Na\bigl[\gamma(x)-\operatorname{arcosh}(b+u)\bigr]
+\frac Ka\log\frac{d u}{\beta-x+D}\\
&+\frac1a\sum_{\ell=1}^{L}
\log\frac{\sqrt{b+u-x_\ell}}
{\sqrt{(\beta-x+D)/d}+\sqrt{b-x_\ell}}.
\end{aligned}
\tag{20}
\]
Here \(j\le x\le\kappa\) is the actual physical condition. The target zeros depend on \(a,r\), hence on the fixed row, and are held fixed when \(x\) varies within that row.

Every product factor in the last line of (20) increases with \(x\). The turning-factor term also increases with \(x\). For the remaining terms,
\[
\begin{aligned}
\partial_x\mathcal H_a
&\ge
\frac{2\pi}{\sqrt\kappa}
-\frac{2\pi\sqrt\beta}{\sqrt{\beta-\kappa}}
-\frac{N/a}{d\sqrt{p_0^2-1}}\\
&>5.7
\end{aligned}
\tag{21}
\]
for all sufficiently large \(a\), using \(N/a\le.228\). The first inequality uses convexity of \(y\mapsto y^{-1/2}\); the physical endpoint \(x=j\) has an infinite positive entropy derivative and causes no sign exception. Therefore
\[
\boxed{\sup_{j\le x\le\kappa}\mathcal H_a(x,j,u)
=\mathcal H_a(\kappa,j,u).}
\tag{22}
\]
The leading-density prefactor at \(E=|J|\) is integrated in the original physical variable; its integrable edge singularity costs only a polynomial factor. No comparison divides by the density at that edge. The number of physical rows and the number of actual nodes on a fixed spectral annulus are polynomial in \(a\), so (20)–(22) give the corresponding uniform leading-packet rate bound.

The remaining maximization over spin and spectral position is not performed here. In particular, (10) does not manufacture cancellation in the complete signed packet. It supplies a finite-charge bound for the actual prescribed tuple and an explicit source multiplier to which a justified spectral and spin estimate can be applied.
