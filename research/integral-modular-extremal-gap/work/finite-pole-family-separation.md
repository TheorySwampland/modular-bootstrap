# Separation of the complete finite determinant-pole family

After the exact removal of the real macroscopic model pole, the surviving determinant-pole family can be separated on genuine moving scales at subexponential cost. There is a fixed finite set \(\mathcal T\subset[t_0,T]\), with \(0<t_0<T\), such that the complete finite-pole source sum satisfies
\[
\boxed{
\max_{t\in\mathcal T}|\mathfrak P_a(t)|
\ge \exp[(R_{\rm origin}-o(1))a],
\qquad R_{\rm origin}>7.559623.
}
\]
Every nonreal pole is included, including the group next to the Stokes boundary. A primary complex moment is allowed to vanish: a finite family of its actual shift moments supplies a polynomial normalization and a nonzero polynomial amplitude.

This lower bound concerns the complete finite determinant-pole sum of the rational model. The full turning-cut source is not included in \(\mathfrak P_a\) and can still cancel it in the full diagnostic. No actual inverse obstruction is inferred here.

The [entry](../ENTRY.md) was read in full. The moving-scale decomposition is [the shrinking-scale reduction](shrinking-scale-pole-reduction.md). Its real macroscopic model pole is removed by [the exact real-pole identity](removable-real-determinant-pole.md), including spectral collisions. The combined origin amplitude is [the integrated origin column](integrated-origin-column.md). The nonreal amplitude inputs are [the sector theorem](sector-integrated-pole.md) and [the actual near-Stokes moment-jet theorem](near-stokes-moment-jet.md).

## The actual normalized column

The real determinant zero near \(2B\) is removable in \(Y\), and the exact stationary origin factor is cleared. The two nonstationary real origin poles are grouped into their already controlled combined column. Every remaining macroscopic determinant pole is eventually simple and nonreal.

For each nonreal limiting parameter \(u=e^{i\theta}\), with \(\Re u>0\), the actual moment-jet theorem provides a fixed integer \(N_u\), a nonzero scalar \(B_{u,a}\), and a normalized polynomial \(p_{u,a}\) such that
\[
\mathfrak P_{u,a}(t)
=B_{u,a}e^{s_u\sqrt a\,t}
\left[e^{-C_ut^2}p_{u,a}(t)+\varepsilon_{u,a}(t)\right],
\quad
\sup_{t\in[t_0,T]}|\varepsilon_{u,a}(t)|=O(a^{-1/2}),
\tag{1}
\]
where
\[
s_u=4\pi(1+\cos\theta),\qquad
C_u=\frac{2\pi\sin^2\theta}{\beta u}.
\tag{2}
\]
The polynomials lie in a fixed finite-dimensional space and in a compact subset separated from zero. In the already controlled sector, take \(N_u=0\) and use the nonzero primary moment. In the near-Stokes group, use the finite order supplied by the moment-jet theorem. More explicitly, if \(\epsilon=a^{-1/2}\) and \(M_{u,a}\) is the normalized actual full-spin Laplace family, set
\[
A_{u,a}=\max_{0\le k\le N_u}
\epsilon^k|M_{u,a}^{(k)}(2\pi/u)|,
\qquad
b_{k,u,a}=\frac{\epsilon^kM_{u,a}^{(k)}(2\pi/u)}{A_{u,a}}.
\tag{3}
\]
The finite-jet theorem gives \(c_u\epsilon^{N_u}\le A_{u,a}\le C_u'\), and \(\max_k|b_{k,u,a}|=1\). The normalized polynomial is a linear combination
\[
p_{u,a}(t)=\sum_{k=0}^{N_u}b_{k,u,a}P_{k,u}(t),
\tag{4}
\]
with fixed polynomials whose degrees are distinct and whose leading coefficients are nonzero. Hence the coefficient vectors in (4) form a compact family of nonzero polynomials, with a uniform positive lower bound for any fixed polynomial norm.

The exact diagonal basis can be written using
\[
H_{k,u}(t)=[z^k]\exp(\lambda_{1,u}tz+\lambda_{2,u}z^2),
\quad
\lambda_{1,u}=\frac{\pi(1-u^2)}{\beta u^3}\ne0,
\quad
\lambda_{2,u}=\frac{\pi}{2\beta u^3}.
\tag{5}
\]
If the physical branch prefactor vanishes, \(P_{k,u}=H_{k,u}\). If the second-branch prefactor vanishes, then
\[
P_{k,u}(t)=tH_{k,u}(t)+\frac{H_{k-1,u}(t)}{1-u^2},
\qquad H_{-1,u}=0.
\tag{6}
\]
Their degrees are respectively \(k\) and \(k+1\), with leading coefficient \(\lambda_{1,u}^k/k!\). Formula (1) already includes the full physical spin tail and the signed MWK remainder in its stated error.

For the combined origin pair, the corresponding actual normalization is
\[
\mathfrak O_a(t)
=B_{0,a}e^{8\pi\sqrt a\,t}[1+o(1)],
\qquad
\lim_{a\to\infty}a^{-1}\log|B_{0,a}|=R_{\rm origin}>7.559623,
\tag{7}
\]
uniformly on \([t_0,T]\). Its nonzero sign and normalization were proved using the complete actual spin weights, rather than by retaining one origin residue.

## No growing imaginary slope

All leading slopes in (1) and (7) are real. This fact is essential for the fixed-grid argument. The unit-circle location gives exactly
\[
\frac{u+u^{-1}}2=\cos\theta\in\mathbb R.
\tag{8}
\]
For the actual finite-charge pole, \(u_a=u+O(a^{-1})\). Its correction to the linear slope is therefore \(O(a^{-1})\), and multiplication by \(t\sqrt a\) gives only \(O(a^{-1/2})\), uniformly on the fixed interval. In particular there is no residual oscillation of the form \(e^{i\sqrt a\,t\omega}\) with a nonzero fixed \(\omega\).

The potentially rapid phases depending on \(a\) alone are retained in \(B_{u,a}\) or in the bounded coefficient vectors (4). The functions of \(t\) that enter a slope block have only the fixed quadratic phases \(e^{-C_ut^2}\) and bounded-degree polynomial amplitudes. Compactness of those functions is therefore valid; it is not being inferred from compactness of a phase torus with unbounded frequency.

Distinct nonconjugate pole pairs have distinct real slopes. Within a conjugate pair, the slopes coincide, but
\[
C_{\bar u}=\overline{C_u},\qquad
\Im C_u=-\frac{2\pi}{\beta}\sin^3\theta\ne0.
\tag{9}
\]
The origin slope \(8\pi\) is strictly larger than every nonreal slope.

## Uniform separation inside a conjugate block

Fix any closed interval \(I\subset(t_0,T)\) of positive length. For a conjugate pair, consider all functions
\[
f_+(t)=e^{-C_ut^2}p_+(t),\qquad
f_-(t)=e^{-\overline{C_u}t^2}p_-(t),
\tag{10}
\]
where each polynomial belongs to its compact normalized family from (4). Every such pair is linearly independent on \(I\). Otherwise a nontrivial linear relation would equate a rational function of \(t\) with \(e^{(C_u-\overline{C_u})t^2}\). Analytic continuation and its growth, or logarithmic differentiation, exclude this because \(C_u-\overline{C_u}\ne0\) and neither polynomial is zero.

Compactness now gives a uniform lower bound for the smallest eigenvalue of the \(2\times2\) continuous Gram matrix on \(I\). The functions and their first derivatives are also uniformly bounded there. A sufficiently fine fixed grid \(\mathcal T_I\subset I\) therefore has the same positive discrete Gram bound, uniformly over the polynomial families. By the Cauchy–Binet identity, for each charge there are two distinct points of this fixed grid such that
\[
\left|\det
\begin{pmatrix}
f_+(t_1)&f_-(t_1)\\
f_+(t_2)&f_-(t_2)
\end{pmatrix}\right|\ge c_I>0.
\tag{11}
\]
The two selected points may depend on \(a\); the grid and the constant do not. The \(O(a^{-1/2})\) errors in (1) preserve the lower bound, after decreasing it by a fixed factor. For the origin block, one point suffices by (7).

This oversampling step is needed when a primary moment vanishes. Two preselected points need not distinguish every polynomial amplitude in (4); the fixed larger grid and its uniformly nonzero minor do.

## Ordered real slopes

Order the finitely many slope groups as
\[
s_1<s_2<\cdots<s_G=8\pi.
\tag{12}
\]
Choose disjoint positive-length intervals
\[
I_1<I_2<\cdots<I_G
\quad\text{inside }(t_0,T),
\tag{13}
\]
where every point of \(I_j\) is smaller than every point of \(I_{j+1}\). In each conjugate group choose the fixed oversampling grid from the preceding section; in the origin interval choose a fixed point. Let \(\mathcal T\) be their finite union.

For each large \(a\), select the two points supplied by (11) in each conjugate block and the one origin point. Form the square evaluation matrix of all actual normalized columns on these selected rows. Its entries have the form
\[
\mathcal M_{ij,a}=e^{s_j\sqrt a\,t_i}
[ f_{j,a}(t_i)+o(1)],
\tag{14}
\]
with the uniform nonzero block minors already established. The group index in the exponential is repeated for the two columns of a conjugate pair.

In the determinant expansion, the maximal value of
\(\sum_i s_{\pi(i)}t_i\)
assigns the ordered slope groups to their own ordered row blocks. This allocation is unique apart from permutations within equal-slope blocks. Every other allocation has a strictly smaller value, by a fixed positive amount. The gap is uniform because the slope set is fixed, the intervals are separated, and only finitely many selections from the grids are possible.

The leading coefficient of the determinant is the product of the actual block determinants. Its modulus is uniformly bounded below by (11) and (7). All other terms are exponentially smaller in \(\sqrt a\), while all amplitude entries are uniformly bounded. Thus
\[
|\det\mathcal M_a|
\ge c\exp\left[\sqrt a\sum_G s_G
\sum_{t_i\text{ in block }G}t_i\right].
\tag{15}
\]
The cofactor formula, using the bounded amplitudes and the finite range of \(s_j,t_i\), gives
\[
\boxed{\|\mathcal M_a^{-1}\|\le e^{C\sqrt a}.}
\tag{16}
\]
This argument uses the actual errors inside each block determinant before estimating the other allocations. It does not attempt to absorb a uniform \(o(1)\) matrix perturbation through an exponentially large inverse.

## The complete finite-pole sum

Let
\[
\mathfrak P_a(t)=\mathfrak O_a(t)+
\sum_{u\text{ nonreal}}\mathfrak P_{u,a}(t)
\tag{17}
\]
be precisely the actual finite determinant-pole source sum of the rational model. Every nonreal pole is included once; conjugate columns are retained separately in the matrix argument and sum to a real contribution for the real source. The origin pair is already combined as in (7). The real macroscopic model pole contributes zero by the exact removability theorem, including at spectral collisions.

On the selected sample rows, (17) is the exact matrix equation
\[
\bigl(\mathfrak P_a(t_i)\bigr)_i=\mathcal M_a\,\mathbf B_a,
\tag{18}
\]
where \(\mathbf B_a\) contains the scalar normalizations in (1) and (7). Equation (16) implies
\[
\max_{t\in\mathcal T}|\mathfrak P_a(t)|
\ge e^{-C'\sqrt a}\max_j|B_{j,a}|
\ge e^{-C'\sqrt a}|B_{0,a}|.
\tag{19}
\]
Together with (7), this proves the claimed lower rate
\[
\boxed{
\liminf_{a\to\infty}\frac1a\log
\max_{t\in\mathcal T}|\mathfrak P_a(t)|
\ge R_{\rm origin}>7.559623>4\pi\sqrt\beta.
}
\tag{20}
\]
The associated genuine scales are exactly \(\gamma_a=\beta-t/\sqrt a\), with \(t\) in the fixed finite set \(\mathcal T\). For large \(a\), they lie in the previously authorized shrinking genuine-window neighborhood. Their scale-normalization changes are \(e^{O(\sqrt a)}\) and do not change (20).

The complete moving-scale source still has the form
\[
\mathfrak b_a(t)=\mathfrak P_a(t)+\mathfrak C_a(t)+\mathfrak E_a(t),
\qquad
\sup_{t\in\mathcal T}|\mathfrak E_a(t)|\le e^{(7.522+o(1))a},
\tag{21}
\]
where \(\mathfrak C_a\) is the full unresolved nonscalar turning-cut source. Equation (20) shows that a subcap complete diagnostic would require cancellation with this cut on the fixed set of scales; it does not rule out that cancellation. Actual positive spectral principal parts at a real collision remain in the exact \(Y+Z\) ledger and have not been deleted by the removal of the rational model's real determinant pole.
