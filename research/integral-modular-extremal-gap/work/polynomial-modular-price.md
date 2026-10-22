# The complete price for a polynomial modular multiplier

The complete primary price applies to every real polynomial in the modular invariant, including real roots and coefficients of either sign. Its degree may vary without a prescribed bound along a charge sequence. The relevant condition is the actual angular phase and stationary equation; changing the coefficient basis or using a univariate sum of squares does not enlarge this class.

This extends the scope of [the global shape adjoint](global-shape-adjoint.md), which was stated for nonreal conjugate shapes. It is a method bound, not a new universal spectral bound or a theorem about every positive semidefinite functional. The [entry](../ENTRY.md) was read in full. No numerical producer or earlier certificate is executed.

## Polynomial statement

Fix the parameters and price from [the complete adjoint](full-modular-adjoint.md):

$$
0<t\le1/20000,\qquad 3/10\le m\le8/25,
\qquad K=K_{t,m},\quad M=M(t,m),\quad c=c(t,m).
\tag{1}
$$

The price is supported on $|\phi|\le2\arcsin\sqrt m<\pi$ and has a quadratic pole at zero. Let $P\in\mathbb R[X]$ be a nonzero polynomial satisfying $P(j(t))\ne0$, and let $\alpha>0$. Define

$$
\begin{aligned}
D&=\deg P,\qquad N=\frac{\alpha D}{2},\\
\Omega_P(\phi)
&=\alpha\log\left|\frac{P(j(te^{i\phi}))}{P(j(t))}\right|,\\
R_P&=\alpha t j'(t)\frac{P'(j(t))}{P(j(t))}-\kappa N.
\end{aligned}
\tag{2}
$$

At a zero on the angular contour, the logarithm takes the value $-\infty$. Its singularity is integrable against the price, since it is separated from zero by $P(j(t))\ne0$. At zero itself, the reflection symmetry gives $\Omega_P(\phi)=O(\phi^2)$.

The exact polynomial pricing inequality is

$$
\boxed{
\int\Omega_P(\phi)K(\phi)\,\frac{d\phi}{2\pi}
\ge
\alpha t j'(t)\frac{P'(j(t))}{P(j(t))}-MN.
}
\tag{3}
$$

Let $\mathcal B_t$ be the complete odd-theta background of the adjoint theorem, so $c=\int\mathcal B_tK\,d\phi/(2\pi)$. If the polynomial's full primary phase and stationary condition are

$$
\mathcal E_P(\phi)
:=\Omega_P(\phi)-(2+48N)\mathcal B_t(\phi)\le0,
\qquad R_P=\kappa b,
\tag{4}
$$

then

$$
\boxed{
\kappa b+[\kappa-M-48c]N\le2c.
}
\tag{5}
$$

In particular $\kappa b\le2c$ at the calibrated arc, or whenever $\kappa-M-48c\ge0$. The hypotheses retain the same degree-dependent background as the shape formulation. They do not assert that an arbitrary polynomial also meets the remaining physical vacuum, real-axis, or kernel conditions.

## Real roots on the price arc

The only new point is passage to a real shape. Use the accepted coefficient bound

$$
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n,
\qquad 0\le c_n\le100\,100^{n+1}.
\tag{6}
$$

For $0<\phi<\pi$, $|\sin n\phi|\le n\sin\phi$. Hence

$$
\left|\sum_{n\ge1}c_nt^n\sin(n\phi)\right|
\le\frac{\sin\phi}{t}
\sum_{n\ge1}n c_nt^{n+1}
\le\frac{\sin\phi}{t}\frac{100}{199^2}
<\frac{\sin\phi}{300t}.
\tag{7}
$$

The middle bound follows from $100\sum_{n\ge1}n(100t)^{n+1}\le100/199^2$. Therefore

$$
\operatorname{Im}j(te^{i\phi})<0
\qquad(0<\phi<\pi).
\tag{8}
$$

For each real $A\ne j(t)$, the function $j(te^{i\phi})-A$ has no zero on the compact price arc. Approximate $A$ by $A+i\varepsilon$. The paired angular increments converge smoothly on the whole arc, and their differences vanish quadratically at zero with a uniform coefficient for sufficiently small $\varepsilon$. Dominated convergence is therefore valid even at the quadratic price pole. The stationary rewards also converge because $j(t)-A\ne0$.

The nonreal-shape inequality consequently extends to the real pair

$$
\begin{aligned}
\mathcal A_t(\phi;A)
&=2\log\frac{|j(te^{i\phi})-A|}{|j(t)-A|},\\
h_t(A)&=\frac{2t j'(t)}{j(t)-A}-\kappa,
\end{aligned}
\tag{9}
$$

with precisely the same bound

$$
\int\mathcal A_t(\phi;A)K(\phi)\,\frac{d\phi}{2\pi}
\ge h_t(A)+\kappa-M.
\tag{10}
$$

This limiting argument is performed separately for each fixed real root. It requires no uniform separation of roots along a subsequent charge sequence.

## Exact factorization

Write the real factorization as

$$
P(X)=C
\prod_{\ell}(X-r_\ell)^{d_\ell}
\prod_k[(X-A_k)(X-\overline{A_k})]^{e_k},
\quad r_\ell\in\mathbb R,\quad \operatorname{Im}A_k>0,
\tag{11}
$$

where $d_\ell,e_k$ are positive integers and $C\ne0$. Assign mass $\alpha d_\ell/2$ to each real shape and $\alpha e_k$ to each nonreal conjugate pair. Their total mass is exactly $N=\alpha D/2$. The logarithm of the constant cancels in the ratio in (2), and

$$
\Omega_P=\sum_{\ell}\frac{\alpha d_\ell}{2}\mathcal A_t(\cdot;r_\ell)
+\sum_k\alpha e_k\mathcal A_t(\cdot;A_k),
\qquad
R_P=\sum_{\ell}\frac{\alpha d_\ell}{2}h_t(r_\ell)
+\sum_k\alpha e_k h_t(A_k).
\tag{12}
$$

Applying (10) and the global nonreal-shape price term by term proves (3). Integrating (4) against $K$ then proves (5).

No sign condition on the coefficients of $P$ was used. Real roots of odd multiplicity simply carry half-integer pair multiplicity before multiplication by $\alpha$. If physical positivity requires $P\ge0$ on a particular real interval, that is an additional restriction on the same class. In particular every real univariate sum of polynomial squares is included, regardless of its displayed Gram representation.

## Growing degree and approximate phase

The inequality is finite-degree and exact. Suppose $P_a$, $\alpha_a$, $t_a$ and $\kappa_a$ vary with charge, with all price parameters in their stated range. No bound on $D_a$, $N_a$, coefficient size, or the root distance from $j(t_a)$ is needed to apply (5) at each charge.

For an asymptotic interface, assume instead

$$
\mathcal E_{P_a}(\phi)\le\varepsilon_a(1-\cos\phi),
\qquad
|R_{P_a}-\kappa_a b_a|\le\eta_a,
\qquad \varepsilon_a,\eta_a\ge0.
\tag{13}
$$

The established price bound gives

$$
J_1(t,m):=\int(1-\cos\phi)K(\phi)\,\frac{d\phi}{2\pi}
\le\frac{26}{25}\sqrt m<\frac{78}{125}.
\tag{14}
$$

Thus

$$
\boxed{
\kappa_a b_a+[\kappa_a-M_a-48c_a]N_a
\le2c_a+\eta_a+\frac{78}{125}\varepsilon_a.
}
\tag{15}
$$

If the mass coefficient is nonnegative and $\varepsilon_a+\eta_a\to0$, the limiting scalar price follows without a root-measure compactness assumption. Exact calibration is useful here: a merely small signed calibration error cannot be discarded when $N_a$ is unbounded.

A uniform angular error $\mathcal E\le\varepsilon_a$ alone is insufficient for this argument because $\int K=\infty$. Equation (13) specifies the origin behavior needed for a valid price pairing. This is an error requirement of the method, not a new spectral assumption.

## Holomorphic modular scope

Every weight-zero full-modular function holomorphic on the upper half-plane and meromorphic at the cusp is a polynomial in $j$. Indeed $j$ identifies the compact modular curve $X(1)$ with the projective line; a function with its only possible pole at the cusp becomes a meromorphic function with its only pole at infinity, hence a polynomial. This standard modular-curve fact is recorded in [Sutherland's lecture 19, sections 19.1 and 19.3](https://math.mit.edu/classes/18.786/2024/LectureNotes19.pdf). If the multiplier obeys real reflection, the polynomial has real coefficients, as follows by evaluating it on a real interval of $j$-values.

Consequently, within the same complete primary phase and stationary interface, a holomorphic modular scalar multiplier with finite cusp pole order does not escape (5) by being presented without a factorization. Charge-dependent pole orders are covered by (15). An exact zero at the normalization point is outside (2); any proposed saddle there requires its own nonlogarithmic analysis. Approaching that point through nonzero values is already covered at each charge.

Nonholomorphic multipliers, a different kernel law, essential cusp singularities, or multivariable positive semidefinite functional constructions need not have this phase interface and are not classified here. The polynomial result extends the established method price; it does not establish the sharp constant of the spectral problem.
