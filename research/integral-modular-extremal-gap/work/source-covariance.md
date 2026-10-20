# Actual rounding covariance

The actual rounding source has more structure than its total Hilbert norm. Its covariance is determined by cumulative fractional masses or, for independent unit-cell sampling, by the actual cell variances. With a deterministic reserve, the exact expected minimum linear correction cost is an inverse-Gram-weighted covariance trace. This retains source cancellation that is discarded by multiplying the worst frame constant by the total source norm.

There is an actual-input construction of such a deterministic radial reserve: freeze whole unit quantile cells inside disjoint PQR energy windows and randomize the remaining cells. It gives one fixed all-order frame and an exact source-dependent nonlinear sufficient criterion. Smallness of that criterion remains unproved.

There is also a concrete limitation of independent randomization. Any nonintegral discrete input has a source-bearing fractional plateau, or a non-Dirac unit cell. The first physical radial test gives a strictly positive source variance there. If all correcting observations are moved to a sufficiently late normalized reserve, the expected actual correction cost grows exponentially. This is a source statement, not only a poorly conditioned inverse; it does not exclude an exceptional favorable correlated choice.

The [entry](../ENTRY.md) was reread in full. The `polar_lift` helper developed the row-phase covariance, its Fourier factorization, and the scalar lower bound. This note adds the deterministic actual-reserve split and independent-cell formulation. All-order frame and nonlinear regularity inputs are those already proved in [actual radial sampling](actual-radial-sampling.md).

## Common row-phase rounding

Let \(\nu\) be the actual canonical positive input, with gap \(g>0\). On a spin row write

$$
N_J(E)=\nu_J((-\infty,E]),
\qquad
r_J(E)=\{N_J(E)\}.
\tag{1}
$$

For independent uniform \(\theta_J\in[0,1)\), define

$$
N_{Q,J}(E)=\lfloor N_J(E)+\theta_J\rfloor,
\qquad
H_J(E)=N_{Q,J}(E)-N_J(E).
\tag{2}
$$

Then

$$
H_J(E)
=\mathbf1_{\{\theta_J\ge1-r_J(E)\}}-r_J(E),
\tag{3}
$$

with the evident zero interpretation when \(r_J(E)=0\). Thus

$$
\boxed{
\operatorname{Cov}(H_J(E),H_J(F))
=K(r_J(E),r_J(F)),
\qquad
K(r,s)=\min(r,s)-rs.
}
\tag{4}
$$

Different rows have zero covariance. For finite real physical tests, integration by parts therefore gives

$$
\begin{aligned}
b(f)&=(Q-\nu)(f)
=-\sum_J\int H_J(E)\partial_Ef(E,J)\,dE,\\
C(f,h)&=\mathbb E[b(f)b(h)]\\
&=\sum_J\iint
K(r_J(E),r_J(F))
\partial_Ef(E,J)\partial_Eh(F,J)\,dE\,dF.
\end{aligned}
\tag{5}
$$

Absolute convergence follows from the exponential-polynomial form of the finite tests.

For a discrete row with increasing distinct energies \(E_\ell\) and cumulative masses \(c_\ell\), (5) becomes

$$
C(f,h)=
\sum_{J,\ell,m}
K(\{c_\ell\},\{c_m\})
\Delta_\ell f\,\Delta_m h,
\qquad
\Delta_\ell f=f(E_{\ell+1},J)-f(E_\ell,J).
\tag{6}
$$

Integer cumulative plateaus contribute nothing. This formula depends on the actual fractional masses, not only the support or a density estimate.

## Exact mass-coordinate factorization

For \(k\ne0\), the \(k\)-th phase Fourier coefficient of the source on row \(J\) is

$$
v_{J,k}(f)=
-\frac1{2\pi ik}
\int\left(e^{2\pi ikN_J(E)}-1\right)
\partial_Ef(E,J)\,dE.
\tag{7}
$$

Parseval gives

$$
\boxed{
C(f,h)=
\sum_{J\in\mathbb Z}\sum_{k\ne0}
v_{J,k}(f)\overline{v_{J,k}(h)}.
}
\tag{8}
$$

Let \(E_J(t)\) be the actual mass-coordinate quantile. Stieltjes integration by parts also gives

$$
v_{J,k}(f)
=\int_0^\infty f(E_J(t),J)e^{2\pi ikt}\,dt.
\tag{9}
$$

For an atomic row this follows by summing the integrals over its cumulative-mass intervals. All coefficients vanish if the original atomic weights are integral. Equations (7)--(9) retain cancellation along each whole row.

In the radial Hilbert space

$$
\|f\|_{\mathcal H}^2=\int_0^\infty E^3|f'(E)|^2\,dE,
\tag{10}
$$

the previous source estimate sharpens to

$$
\mathbb E\|b\|_{\mathcal H^*}^2
\le
\mathfrak V_\nu
:=
\sum_J\int_g^\infty
\frac{r_J(E)(1-r_J(E))}{E^3}\,dE
\le\frac1{2g}+\frac1{8g^2}.
\tag{11}
$$

The first inequality can be strict because the CDF error is projected onto the physical radial space.

## Independent unit-cell sampling

There is a second unbiased integerization. Partition each actual row into consecutive unit-mass measures \(\mu_i\), splitting atomic weights as needed. Their support hulls on a row have disjoint interiors. The fixed-row infinite-mass result already used in [thermal mean rounding](thermal-mean-rounding.md) ensures these cells exist and are bounded.

Independently sample \(X_i\) with law \(\mu_i\), and put one integer atom at \((X_i,J_i)\). Each cell retains its total mass, row and gap. The resulting \(Q\) is locally finite and thermally convergent, with rowwise CDF error at most one.

The source is centered and its exact covariance is

$$
\boxed{
C_{\rm cell}(f,h)
=\sum_i\operatorname{Cov}_{\mu_i}(f,h).
}
\tag{12}
$$

Equivalently, if \(F_i\) is the cell CDF,

$$
C_{\rm cell}(f,h)
=\sum_i\iint
\left[F_i(\min(E,F))-F_i(E)F_i(F)\right]
\partial_Ef(E,J_i)\partial_Eh(F,J_i)\,dE\,dF.
\tag{13}
$$

The kernel is confined to a single unit cell. It differs from the common row-phase kernel in (4), which correlates distinct cells and plateaus on the same row.

At any energy at most one cell on each row contributes. Therefore

$$
\mathbb E\|b\|_{\mathcal H^*}^2
\le
\mathfrak V_{\rm cell}
:=
\sum_i\int
\frac{F_i(E)(1-F_i(E))}{E^3}\,dE
\le\frac1{2g}+\frac1{8g^2}.
\tag{14}
$$

This also justifies the completed random source as an \(\mathcal H^*\)-valued square-integrable variable. Finite-test covariance in (12) is absolutely convergent by thermal convergence.

## A fixed actual reserve

The source and Gram generally depend on the same rounding choices. Replacing a random Gram by its expectation would be unjustified. The following construction avoids that dependence for the radial problem.

Use the disjoint PQR windows \(I_n\) of [actual radial sampling](actual-radial-sampling.md), starting above a fixed \(R\). Each window is assigned to one spin row and contains exponentially large actual mass. At most two original unit quantile cells are cut by its endpoints, so exponentially many whole unit cells lie inside it.

Reserve those whole cells. Replace each by one deterministic node inside its support hull, keeping its spin. Reserve one unit per window for the already established finite surgery. The actual window mass still supplies the normalized capacities and radial frame. Carry out the finite kernel-separating surgery once, deterministically.

Call the reserved real submeasure \(\nu_{\rm res}\) and its integer replacement \(Q_{\rm res}\). Randomize all remaining original unit cells independently as in (12), obtaining \(Q_{\rm rest}\). Then

$$
Q=Q_{\rm res}+Q_{\rm rest},
\qquad
\nu=\nu_{\rm res}+\nu_{\rm rest}.
\tag{15}
$$

The correcting nodes belong only to \(Q_{\rm res}\). Consequently their derivative map \(A\), Gram matrices and nonlinear chart are fixed before randomization.

There is also a useful deterministic bound on the reserve bias. Before the finite surgery, its aggregate radial CDF error is at most one: the energy windows are disjoint, only one row is used in each, and each selected whole cell retains mass one. Outside a window its completed selected cells have zero total discrepancy. Thus

$$
\|b_{\rm res}\|_{\mathcal H^*}
\le\frac1{\sqrt2 R}+\varepsilon,
\qquad
b_{\rm res}=(Q_{\rm res}-\nu_{\rm res})|_{\mathcal H},
\tag{16}
$$

where the finite surgery is chosen to have source norm at most \(\varepsilon\), as in the accepted construction. This choice does not control its frame constant.

The complete actual defect is

$$
b=b_{\rm res}+b_{\rm rest},
\qquad
\mathbb E b_{\rm rest}=0.
\tag{17}
$$

Its covariance is (12) restricted to the nonreserved cells. The canonical vacuum is unchanged, so (17) is the actual physical crossing defect, not an auxiliary measure error unrelated to crossing.

This proves that a deterministic all-order radial reserve can be combined with unbiased randomness of the remaining actual input. It introduces no new density hypothesis.

## Inverse-weighted actual covariance

For a finite radial physical block \(\Phi=(f_1,\ldots,f_m)\), let

$$
G_m=A_mA_m^{\mathsf T}
\tag{18}
$$

be the deterministic derivative Gram of the reserved nodes and movement scales. Then

$$
\boxed{
\mathbb E\left[b_m^{\mathsf T}G_m^{-1}b_m\right]
=(b_m^{\rm res})^{\mathsf T}G_m^{-1}b_m^{\rm res}
+\operatorname{tr}(G_m^{-1}C_m).
}
\tag{19}
$$

For common row phases, the covariance term is

$$
\operatorname{tr}(G_m^{-1}C_m)
=\sum_{J,k\ne0}
\|G_m^{-1/2}v_{J,k}\|^2.
\tag{20}
$$

For the independent-cell construction, it is

$$
\boxed{
\operatorname{tr}(G_m^{-1}C_m)
=\frac12\sum_{i\ {\rm nonreserved}}\iint
\left\|G_m^{-1/2}
\left[\Phi(x,J_i)-\Phi(y,J_i)\right]\right\|^2
\,d\mu_i(x)d\mu_i(y).
}
\tag{21}
$$

The latter is a local actual-variance expression. In particular, define the observed derivative leverage

$$
\ell_m(t,J)=
\partial_E\Phi(t,J)^{\mathsf T}
G_m^{-1}\partial_E\Phi(t,J).
\tag{22}
$$

For a cell with support hull \(I_i\), width \(h_i\), and energy variance \(V_i\), its term in (21) is bounded by either

$$
V_i\sup_{t\in I_i}\ell_m(t,J_i)
\tag{23}
$$

or the more localized expression

$$
h_i\int_{I_i}
F_i(t)(1-F_i(t))\ell_m(t,J_i)\,dt.
\tag{24}
$$

Equation (23) follows from the fundamental theorem of calculus and
\(\frac12\mathbb E|X-Y|^2=V_i\). For (24), apply Cauchy--Schwarz along the interval between \(X\) and \(Y\), then use
\(\mathbb P(\min(X,Y)\le t\le\max(X,Y))=2F_i(t)(1-F_i(t))\).

If an ordinary density on the entire cell is bounded below by \(\rho_i>0\), then

$$
V_i\le\frac1{12\rho_i^2},
\qquad
\text{cell cost}\le
\frac{\sup_{I_i}\ell_m}{12\rho_i^2}.
\tag{25}
$$

For the variance bound, write \(h=|I_i|\le1/\rho_i\), and compare the second moment about the interval midpoint with the density floor plus any remaining mass placed at endpoints:

$$
V_i\le\frac{h^2}{4}-\frac{\rho_i h^3}{6}
\le\frac1{12\rho_i^2}.
\tag{26}
$$

This is a genuine density gain for unit-cell sampling. An eventual density bound controls only the cells beyond its onset; it says nothing about the finite earlier sum in (21).

## All-order criterion

Take a nested sequence of finite radial blocks exhausting the physical space. The quantities on the left of (19) are nondecreasing: each is the minimum squared movement needed to solve that finite set of linear equations.

The fixed reserve frame has a right inverse \(A^\dagger\) with norm at most \(\sqrt K\). Monotone convergence and the minimum-norm characterization therefore give the exact all-order quantity

$$
\boxed{
\mathfrak D
:=
\lim_m\left[
(b_m^{\rm res})^{\mathsf T}G_m^{-1}b_m^{\rm res}
+\operatorname{tr}(G_m^{-1}C_m)
\right]
=\mathbb E\|A^\dagger b\|_2^2.
}
\tag{27}
$$

It is finite for this construction. For example,

$$
\mathfrak D
\le K\left[
\left(\frac1{\sqrt2 R}+\varepsilon\right)^2
+\mathfrak V_{\rm cell}
\right]<\infty.
\tag{28}
$$

The importance of (27) is its exact source dependence; the coarse bound (28) is not the proposed smallness estimate.

Use the fixed reserve's \(C^{1,1/2}\) nonlinear map \(\mathcal F\), with the constant \(C_H\) established in the earlier note, and set

$$
r=\min\left\{1,\frac1{4KC_H^2}\right\}.
\tag{29}
$$

The contraction argument only needs

$$
\|A^\dagger b\|_2\le r/2,
\tag{30}
$$

rather than the larger sufficient bound \(\sqrt K\|b\|_{\mathcal H^*}\le r/2\). Hence

$$
\boxed{\ \mathfrak D<r^2/4\ }
\tag{31}
$$

implies that some realization of the remaining unit cells admits an exact all-radial-jet nonlinear correction using only the fixed reserve. Indeed, Markov's inequality gives positive probability of (30), and the same deterministic contraction applies on that event.

No small bound proving (31) for the actual canonical input has been established. Equations (21)--(25) identify a usable sufficient estimate: sum actual unit-cell variances weighted by observed derivative leverage, include the deterministic reserve bias, and compare with the fixed nonlinear radius. This is more specific than bounding the total source through the worst frame direction.

For a genuinely random Gram \(G_\omega\), the identity (19) cannot be used as written. A deterministic lower proxy \(G_-\le G_\omega\) does imply the upper bound

$$
\mathbb E[b^{\mathsf T}G_\omega^{-1}b]
\le
\mathbb E[b^{\mathsf T}G_-^{-1}b].
\tag{32}
$$

Replacing \(G_\omega\) by its expectation has no such justification.

## A source-bearing plateau and cell

Assume \(g>3/(4\pi)\), and take the first physical radial test

$$
f_0(E)=(1-4\pi E)e^{-2\pi E}.
\tag{33}
$$

Its derivative is positive throughout the support. If one actual row has cumulative fractional part \(r_0\in(0,1)\) on \([L,U]\), then the nonnegative kernel (4) and the common derivative sign give

$$
\boxed{
\operatorname{Var}b(f_0)
\ge
r_0(1-r_0)\,[f_0(U)-f_0(L)]^2>0.
}
\tag{34}
$$

Every genuinely nonintegral locally finite discrete input has such a plateau in some row: after a first nonintegral cumulative mass, there is a nonempty interval before the next distinct energy.

For independent unit-cell sampling, any non-Dirac cell \(\mu_i\) gives instead

$$
\boxed{
\operatorname{Var}b(f_0)
\ge
\operatorname{Var}_{\mu_i}f_0
\ge
\left(\inf_{I_i}f_0'\right)^2
\operatorname{Var}_{\mu_i}E>0.
}
\tag{35}
$$

A nonintegral input has at least one non-Dirac unit quantile cell. In the fixed-reserve construction, choose the onset above one such bounded cell, so it remains in the randomized part.

These statements use actual fractional mass or actual cell variance. No generic dual source is substituted.

## Actual mean-square late-reserve cost

For any linear solution and any physical test,

$$
\|A_\omega^\dagger b_\omega\|_2^2
\ge
\frac{|b_\omega(f)|^2}{\mathcal S_\omega(f)},
\qquad
\mathcal S_\omega(f)=\|A_\omega^*f\|_2^2.
\tag{36}
$$

Suppose the normalized correcting frame lies entirely above \(R\), with at most \(q_0\) extra observations of bounded weight there. The previously proved scalar envelope is uniform over its allowed cluster locations:

$$
\mathcal S_\omega(f_0)
\le
U_R
:=
C\bigl[(1+R)^5+q_0(1+R)^2\bigr]e^{-4\pi R}.
\tag{37}
$$

Equations (34)--(37) give, for common row phases,

$$
\boxed{
\mathbb E\|A_\omega^\dagger b_\omega\|_2^2
\ge
\frac{r_0(1-r_0)[f_0(U)-f_0(L)]^2}{U_R}.
}
\tag{38}
$$

For independent cells, replace the numerator by the positive quantity in (35). A deterministic reserve bias cannot decrease this variance contribution to \(\mathbb E|b(f_0)|^2\).

At fixed input, a fixed earlier fractional plateau or non-Dirac cell makes this lower bound exponentially large as the normalized onset \(R\) recedes, provided the number of added observations does not offset that exponential. This prevents a mean-square smallness proof by simply moving the same normalized reserve farther out. It does not rule out a specially correlated favorable realization or the use of larger actual movement capacities.

## Finite initialization retains covariance structure

For fixed old and new Gram blocks, put

$$
L=G_{no}G_{oo}^{-1},
\qquad
b_{\rm new}^{\rm proj}=b_n-Lb_o.
\tag{39}
$$

This is the source after the minimum linear correction of the old block, expressed on the derivative-orthogonal new features. Its covariance is exactly

$$
C_{\rm proj}
=C_{nn}-LC_{on}-C_{no}L^{\mathsf T}
+LC_{oo}L^{\mathsf T},
\tag{40}
$$

Writing \(\bar b_{\rm proj}=\mathbb E b_{\rm new}^{\rm proj}\), its expected new Schur cost is

$$
\bar b_{\rm proj}^{\mathsf T}S^{-1}\bar b_{\rm proj}
+\operatorname{tr}(S^{-1}C_{\rm proj}),
\qquad
S=G_{nn}-G_{no}G_{oo}^{-1}G_{on}.
\tag{41}
$$

The positive first-test lower bound need not survive this projection. Projected test derivatives can change sign, and actual covariance can cancel. Equation (40) is the covariance of a linear residual, not a claim about conditioning a non-Gaussian phase distribution. If the Gram depends on the same phases, \(L\) is random and the unconditional covariance cannot simply be substituted into (40).

The remaining actual estimate is now explicit: control the inverse-weighted covariance of the initialized source, including the deterministic reserve bias and the same nonlinear chart. Neither positivity of an eventual density nor an unweighted total source bound establishes that comparison. No exact canonical integerization or value of \(\gamma_{\mathbb Z}\) follows here.
