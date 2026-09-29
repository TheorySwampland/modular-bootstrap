# Analytic crossing certificate

## Scope

A positive thermal cap and the pure bound \(E\ge |J|\) control the complex extension of full crossing. Tensor Chebyshev interpolation then turns finitely many crossing samples into a uniform certificate on a rectangle. The degree scales with the logarithm of the thermal cap, so the number of samples can grow polynomially with \(a\), even when a direct derivative bound grows exponentially.

The result applies to any nonnegative primary measure with the stated thermal cap; integrality is needed only when invoking the [local existence criterion](local-criterion.md). No parity ansatz or spin cutoff is imposed.

## Complex bound

Fix \(a,b>0\), \(s>0\), and \(M<\infty\), with support in \(X_b\) and \(P_\mu(s)\le M\). Write

\[
\begin{aligned}
A_{a,\mu}(p,q)
&=e^{\pi a(p+q)}(1-e^{-2\pi p})(1-e^{-2\pi q})
+\int e^{-\pi p(E+J)-\pi q(E-J)}\,d\mu,\\
C_{a,\mu}(x,y)
&=A_{a,\mu}(y-ix,y+ix)\\
&\quad-[(y-ix)(y+ix)]^{-1/2}
A_{a,\mu}((y-ix)^{-1},(y+ix)^{-1}).
\end{aligned}
\tag{1}
\]

The square-root factor is \((\sqrt p\sqrt q)^{-1}\), using the principal square roots on the right half-plane. For real \(x,y\) in the upper half-plane, \(C=R/\sqrt y\) exactly.

Consider the physical rectangle

\[
K=[x_0-h_x,x_0+h_x]\times[y_0-h_y,y_0+h_y],
\qquad h_x,h_y>0,\quad y_-=y_0-h_y>0.
\]

For \(\rho_x,\rho_y>1\), let

\[
A_\rho={\rho+\rho^{-1}\over2},\qquad
B_\rho={\rho-\rho^{-1}\over2}.
\]

Complexify the scaled coordinates \((x-x_0)/h_x\) and \((y-y_0)/h_y\) to their closed Bernstein ellipses \(E_{\rho_x}\), \(E_{\rho_y}\). Set

\[
\begin{aligned}
d&=y_0-h_yA_{\rho_y}-h_xB_{\rho_x},\\
D&=y_0+h_yA_{\rho_y}+h_xB_{\rho_x},\\
Q&=|x_0|+h_xA_{\rho_x}+h_yB_{\rho_y},\\
Y&=y_0+h_yA_{\rho_y},\\
d'&=\min\left\{{d\over d^2+Q^2},{D\over D^2+Q^2}\right\}.
\end{aligned}
\tag{2}
\]

Assume \(d>s\) and \(d'>s\). On the product of ellipses, both \(p=y-ix\) and \(q=y+ix\) have real part in \([d,D]\) and imaginary part of magnitude at most \(Q\). Therefore

\[
\operatorname{Re}(1/p),\operatorname{Re}(1/q)\ge d',
\qquad
\operatorname{Re}(1/p),\operatorname{Re}(1/q)\le 1/d.
\]

For the lower bound, the minimum of \(r/(r^2+Q^2)\) on \([d,D]\) is at an endpoint; its only interior critical point is a maximum. Also \(|(pq)^{-1/2}|\le1/d\).

The function \(C\) is holomorphic on a neighborhood of these closed ellipses, and

\[
\boxed{
\begin{aligned}
|C|\le B:={}&
e^{2\pi aY}(1+e^{-2\pi d})^2
+M e^{-2\pi(d-s)b}\\
&+{1\over d}
\left[
e^{2\pi a/d}(1+e^{-2\pi d'})^2
+M e^{-2\pi(d'-s)b}
\right].
\end{aligned}}
\tag{3}
\]

For example, the first primary term is at most

\[
\int e^{-\pi d[(E+J)+(E-J)]}\,d\mu
\le e^{-2\pi(d-s)b}P_\mu(s).
\]

The remaining terms follow in the same way. This is where positivity and \(E\pm J\ge0\) replace any cutoff in the spin or energy variables.

## Interpolation bound

Take degrees \(m,n\ge1\) and the tensor Chebyshev–Lobatto points

\[
x_j=x_0+h_x\cos(j\pi/m),\qquad
y_k=y_0+h_y\cos(k\pi/n).
\tag{4}
\]

Let \(I_{m,n}C\) be the polynomial of degree at most \(m\) in the scaled \(x\) coordinate and at most \(n\) in the scaled \(y\) coordinate interpolating these values. If every sampled **absolute** reduced residual obeys \(|R(x_j+iy_k)|\le\delta\), then

\[
\boxed{
\sup_K|R|
\le \sqrt{y_+}
\left[
{4mn\delta\over\sqrt{y_-}}
+{8B\left(\rho_y\rho_x^{-m}+\rho_x\rho_y^{-n}\right)
\over(\rho_x-1)(\rho_y-1)}
\right],
\qquad y_+=y_0+h_y.
}
\tag{5}
\]

Here all samples are full complex residuals. Bounding each real and imaginary component by \(\delta/\sqrt2\) is sufficient. No imaginary component is discarded unless an independently established parity property makes it zero.

For completeness, expand the scaled function in a double Chebyshev series. Cauchy's estimate on the two Laurent annuli gives coefficients

\[
|c_{jk}|\le4B\rho_x^{-j}\rho_y^{-k}.
\]

At degree-\(m\) Lobatto nodes, every \(T_j\) aliases to a Chebyshev polynomial of degree at most \(m\), whose sup norm on \([-1,1]\) is at most one. The tensor alias has the same property. Thus each coefficient outside the degree rectangle contributes at most \(2|c_{jk}|\) to interpolation error. Summing the two geometric tails, with their intersection harmlessly counted twice, gives the second term of (5) before multiplication by \(\sqrt{y_+}\).

To bound the interpolant from the samples, the one-dimensional discrete cosine formula bounds its endpoint Chebyshev coefficients by the maximum sample magnitude and the other coefficients by twice that magnitude. Their sum is at most \(2m\) times the sample bound. Applying the formula in each variable gives \(4mn\). This deliberately elementary estimate avoids reliance on an asymptotic Lebesgue-constant formula; certified sharper constants can replace it.

## Explicit tolerance

For desired absolute uniform error \(\varepsilon>0\), it suffices to take

\[
\begin{aligned}
m&\ge
\max\left\{1,
{\log\!\left({32B\sqrt{y_+}\rho_y\over
\varepsilon(\rho_x-1)(\rho_y-1)}\right)\over\log\rho_x}
\right\},\\
n&\ge
\max\left\{1,
{\log\!\left({32B\sqrt{y_+}\rho_x\over
\varepsilon(\rho_x-1)(\rho_y-1)}\right)\over\log\rho_y}
\right\},\\
\delta&\le{\varepsilon\sqrt{y_-}\over8mn\sqrt{y_+}},
\end{aligned}
\tag{6}
\]

rounding degrees upward to integers. These choices assign at most half of the error budget to interpolation and half to the sampled values.

If \(b=\kappa a\), \(s=1/t\) for a fixed valid anchor, and \(M=M_{a,b,t}(0)\) or \(M_{a,b,t}(1)\), then \(\log M=O(a)\) at fixed positive \(\kappa\) for all sufficiently large \(a\). At fixed valid ellipse geometry, \(\log B=O(a)\). Thus

\[
m,n=O(a+\log(1/\varepsilon)),\qquad
\#\text{sample}=O((a+\log(1/\varepsilon))^2).
\tag{7}
\]

The constants depend on the patch and anchor; this does not claim a polynomial-time solver for the resulting integer feasibility problem.

## Local hierarchy

Choose \(t>1\) with \(q_b(t)<1\), \(s=1/t\), and a fixed rectangle with nonempty interior satisfying the strict complex-domain bounds above. Use \(M=M_{a,b,t}(0)\), or any certified larger cap. For each \(N\), take \(\varepsilon_N=1/N\) and construct (4)–(6).

Exact target-spectrum existence at fixed \(a,b\) is equivalent to the following: for every \(N\), a finite integer pure measure with an atom at \(E=b\) satisfies

\[
P_{\mu_N}(s)\le M,\qquad
|R_{\mu_N}(x_j+iy_k)|\le\delta_N
\quad\text{at all its stage-\(N\) nodes}.
\tag{8}
\]

Necessity follows by truncating an exact spectrum finely enough at the finite stage; truncation preserves the cap. Sufficiency follows from (5), which makes crossing tend uniformly to zero on the fixed patch, and the local criterion. The Chebyshev grids need not be nested.

The energies of these finite measures are unrestricted real variables subject to purity and the exact pin. To obtain a bounded-integer linear program on an energy grid, the existing [cutoff and energy-rounding estimate](../finite-grid.md) applies with this single fixed thermal cap. Upward energy rounding lowers the cap. Its mesh and coefficient margins still need to be accounted for; the polynomial count of crossing samples alone does not make the full MILP small.

## Absolute and relative error

The theorem's residual is \(R=F-F\circ S\), measured absolutely. A vacuum-relative statement is weaker at large \(a\). If samples are reported as \(|R(z)|/W_a(z)\le\eta\) for any positive reference weight \(W_a\), substitute

\[
\delta=\eta\max_{j,k}W_a(x_j+iy_k)
\]

into (5), or use the individual weighted values when forming the interpolant. A fixed small relative residual does not give the absolute accuracy required by this certificate.

At fixed \(a\), a relative residual tending to zero uniformly on a fixed compact patch does tend to zero absolutely, because \(W_a\) is bounded there. That limiting observation gives an existence criterion only when every accuracy is available at that same \(a\); it does not justify increasing \(a\) with accuracy or calling one finite relative fit a target spectrum.

## Concrete patch

For \(a=30\), \(b=6\), take \(t=2\), \(s=1/2\), and

\[
x_0=0,\qquad y_0=1,\qquad h_x=h_y=1/8,
\qquad \rho_x=\rho_y=2.
\]

The constants are exact:

\[
d=3/4,\quad D=5/4,\quad Q=1/4,\quad
d'=10/13,\quad Y=37/32,\quad
y_-=7/8,\quad y_+=9/8.
\]

Thus a thermal cap at \(s=1/2\) controls a nonempty patch around the self-dual point. The [reproducible Arb calculation](certificate.py) evaluates the constants, verifies specific integer degrees and rational sample tolerances, and writes [the numerical certificate](certificate.json). It checks the a priori interpolation budgets; it does not construct a spectrum satisfying the sample inequalities.

The cap is approximately \(1.06216\times10^{164}\), and the complex bound \(B\) is approximately \(1.41069\times10^{160}\). The certified sufficient budgets are:

| Uniform absolute target | Degree in each coordinate | Tensor sample count | Required absolute node tolerance |
| --- | ---: | ---: | ---: |
| \(1\) | 539 | 291,600 | \(1/2{,}905{,}210\) |
| \(10^{-6}\) | 559 | 313,600 | \(1/3{,}124{,}810{,}000{,}000\) |
| \(10^{-18}\) | 598 | 358,801 | approximately \(2.79639\times10^{-25}\) |
| \(10^{-30}\) | 638 | 408,321 | approximately \(2.45674\times10^{-37}\) |

These are conservative upper bounds on sufficient sample counts, not lower bounds and not fitted sample sets. The original 18-node witnesses do not satisfy this certificate. Changing the patch or using sharper analytic and interpolation bounds can reduce the count, while every-accuracy feasibility remains essential.
