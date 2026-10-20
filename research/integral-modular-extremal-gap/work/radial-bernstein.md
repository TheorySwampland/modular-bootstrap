# An exact radial Bernstein identity

Every finite physical odd radial test satisfies an exact weighted derivative identity, independent of its jet order. It gives a radial sampling estimate on a sufficiently fine eventual energy mesh, with a compact-prefix observation retained. Neither the removal of that observation for the actual nodes nor continuity of the complete rounding source is proved here.

The [entry](../ENTRY.md) was reread in full. The `polar_lift` helper supplied the complete derivation below during the actual-source analysis in [thermal pair obstruction](thermal-pair-obstruction.md). This note records that finished result; it does not initiate a separate construction.

## Exact identity

Let

$$
f(E)=e^{-2\pi E}\sum_{\substack{n\ge0\\n\ {\rm odd}}}
c_nL_n(4\pi E),
\qquad g=f',
\tag{1}
$$

where the sum is finite. Then

$$
\boxed{
\int_0^\infty E^3|g'(E)|^2\,dE
=4\pi^2\int_0^\infty E^3|g(E)|^2\,dE.
}
\tag{2}
$$

The assertion includes all cross terms between different odd Laguerre modes.

Use the Fourier normalization $e^{-2\pi ix\cdot\xi}$ on $\mathbb R^2$ and put

$$
F(x)=f(|x|^2/2).
\tag{3}
$$

The Laguerre--Hankel parity of the physical radial tests gives $\widehat F=-F$. Define

$$
\begin{aligned}
I_0&=\int_{\mathbb R^2}|x|^2|F|^2\,dx,\\
I_1&=\int_{\mathbb R^2}|\nabla F|^2\,dx,\\
I_4&=\int_{\mathbb R^2}|x|^4|\nabla F|^2\,dx,\\
H_2&=\int_{\mathbb R^2}|x|^2|\operatorname{Hess}F|^2\,dx.
\end{aligned}
\tag{4}
$$

Plancherel first gives $I_1=4\pi^2I_0$. Applied to $x_k\partial_i\partial_jF$, it gives

$$
H_2
=4\pi^2
\sum_{i,j,k}\int_{\mathbb R^2}
\left|\partial_k(\xi_i\xi_jF(\xi))\right|^2\,d\xi.
\tag{5}
$$

The differentiated polynomial term contributes $6I_0$. Its cross term with $\xi_i\xi_j\partial_kF$ is

$$
2\int_{\mathbb R^2}|\xi|^2\xi\cdot\nabla|F|^2\,d\xi
=-8I_0.
\tag{6}
$$

The remaining derivative term is $I_4$. Therefore

$$
H_2=4\pi^2(I_4-2I_0),
\qquad
H_2+2I_1=4\pi^2I_4.
\tag{7}
$$

With $r=|x|$ and $E=r^2/2$, radial differentiation and one integration by parts give

$$
\int_0^\infty E^3|g|^2\,dE=\frac{I_4}{16\pi},
\qquad
\int_0^\infty E^3|g'|^2\,dE=\frac{H_2+2I_1}{16\pi}.
\tag{8}
$$

Equation (2) follows. The proof also works for a finite Fourier-even radial combination, but only the odd physical space is needed here.

## Sampling with a prefix observation

Write

$$
\mathcal B_3(g)=\int_0^\infty E^3|g(E)|^2\,dE.
\tag{9}
$$

Suppose distinct scalar observation energies $x_n\to\infty$ have eventual consecutive gaps

$$
h_n=x_{n+1}-x_n\le h<\frac12.
\tag{10}
$$

On an interval $[x_n,x_{n+1}]$, subtract the linear interpolant of $g$. The error vanishes at both endpoints. The sharp interval Poincaré inequality and the fact that the interpolant derivative is the average of $g'$ give

$$
\int_{x_n}^{x_{n+1}}|g-\operatorname{lin}g|^2
\le\frac{h_n^2}{\pi^2}
\int_{x_n}^{x_{n+1}}|g'|^2.
\tag{11}
$$

The relative variation of $E^3$ over sufficiently late cells is arbitrarily small. For any suitable $\varepsilon>0$, summing (11) and separating the interpolant with the inequality
$|u+v|^2\le(1+\varepsilon)|u|^2+(1+\varepsilon^{-1})|v|^2$
therefore yields

$$
\int_R^\infty E^3|g|^2
\le
4h^2(1+\varepsilon)\mathcal B_3(g)
+C_\varepsilon\sum_{n\ge n_0}b_n|g(x_n)|^2,
\tag{12}
$$

where $R=x_{n_0}$ is sufficiently large and the positive weights satisfy

$$
b_n\asymp x_n^3(h_{n-1}+h_n).
\tag{13}
$$

Equation (2) was used to replace the derivative integral. Choose $\varepsilon$ so that $4h^2(1+\varepsilon)<1$. Moving that term to the left gives

$$
\boxed{
\mathcal B_3(g)
\le C\left[
\int_0^R E^3|g(E)|^2\,dE
+\sum_{n\ge n_0}b_n|g(x_n)|^2
\right].
}
\tag{14}
$$

This estimate is uniform in physical jet order. For comparison with an actual movement Gram, a selected scalar node of multiplicity $m_n$ and movement scale $s_n$ must additionally satisfy a capacity estimate such as

$$
m_ns_n^2\ge\lambda b_n,\qquad \lambda>0.
\tag{15}
$$

A bound on mesh size alone does not give (15).

## The compact kernel

Complete the finite physical radial derivatives in $\sqrt{\mathcal B_3}$. Equation (2) extends to this completion, providing a weighted $H^1$ bound. On every interval $[\epsilon,R]$ away from zero, the ordinary compact Sobolev embedding applies.

There is also uniform control at the origin. A local trace bound near $E=1$ and Cauchy--Schwarz give

$$
|g(E)|\le C\sqrt{\mathcal B_3(g)}(1+E^{-1}),
\qquad 0<E\le1,
\tag{16}
$$

and hence

$$
\int_0^\epsilon E^3|g(E)|^2\,dE
\le C\epsilon^2\mathcal B_3(g).
\tag{17}
$$

Together these estimates make the prefix observation in (14) compact.

Consequently, (14) gives a finite-dimensional kernel of the tail derivative-sampling map and a frame estimate modulo that kernel. It does not prove that the kernel is zero. A full frame requires either proving that no nonzero element of the completed physical space vanishes at all actual sampled derivatives, or adding finitely many observations which separate the kernel. Neither conclusion has been established here for the actual thermal-mean nodes.

## Actual-source limitation

For a discrepancy supported on at most $N$ spin rows, with a bounded cumulative error of one on each row and support above $g_*>0$, radial integration by parts gives

$$
\begin{aligned}
|\sigma(f)|
&\le N\int_{g_*}^\infty|f'(E)|\,dE\\
&\le\frac{N}{\sqrt2\,g_*}\sqrt{\mathcal B_3(f')}.
\end{aligned}
\tag{18}
$$

For the complete radial source, all rows contribute. The available rowwise CDF estimate only gives

$$
|H(E)|\le2E+1.
\tag{19}
$$

The direct Cauchy--Schwarz bound would require

$$
\int_{g_*}^\infty\frac{(2E+1)^2}{E^3}\,dE<\infty,
\tag{20}
$$

which fails logarithmically. Absolute convergence of each finite physical test does not imply uniform continuity of the source in this norm. The positive Peano representation does not remove this issue by its bounded-kernel estimate alone.

Thus the finished result is the exact identity (2) and sampling estimate (14), with their compact-kernel and capacity qualifications. A full angular frame, continuity of the complete actual rounding source, and a nonlinear all-order correction remain unproved.
