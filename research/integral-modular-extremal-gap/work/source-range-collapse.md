# Collapse in the actual source range

The full angular centroid frame can be replaced by a condition on the actual collapse source and the curvature directions encountered by the moving nodes. No lower frame bound against the ambient physical trace norm is required. Even the raw observation operator need not have a bounded extension in that ambient norm.

The replacement has two forms. An endpoint theorem uses the actual least correction cost of the centroid discrepancy and inverse-Gram curvature costs only along the node motion intervals. A positive Peano operator bounds the source cost. A stronger, time-dependent version gives an absolutely continuous canonical collapse path using two weighted Peano leverage integrals. These quantities retain the actual source distribution and actual Gram matrix; a worst inverse-frame eigenvalue does not enter.

This is a source-specific mechanism, not yet an unconditional estimate for every canonical input. The Peano operators have finite ordinary trace, but their inverse-Gram traces can still be infinite. Exact modularity has not been shown to bound those relative traces. A correlated Narain block at the end gives a concrete example of exact cancellation without a full frame, while keeping its low-scalar limitation explicit.

The [entry](../ENTRY.md) was reread in full. The actual Peano decomposition, decaying curvature envelopes, and thermal argument are from [weighted collapse](weighted-cell-collapse.md). The Narain family is the one used in [positive Narain capacity](narain-capacity.md). The `polar_lift` helper supplied the positive source operator and the fixed-point-in-time argument that avoids an unnecessary fourth derivative.

## The observed physical space

Let \(\nu\) be an actual positive canonical modular measure with integer spins, gap lower bound \(g>0\), local finiteness, and convergence at every positive temperature. Use its original ordered unit cells \(\mu_i\), with means \(m_i\), hulls \([\ell_i,r_i]\), and spins \(J_i\). Let

$$
Q_c=\sum_i\delta_{(m_i,J_i)},
\qquad
0\le s_i\le\frac14
\min\{1,\ell_i-g,\ell_i-|J_i|\}.
\tag{1}
$$

The cells and scales remain fixed throughout the argument.

For the real full physical crossing span \(V\), define the actual observation seminorm

$$
\|f\|_{\rm obs}^2
=\sum_i s_i^2|\partial_Ef(m_i,J_i)|^2.
\tag{2}
$$

This sum is finite for every finite physical test. Such a test is a polynomial times \(e^{-2\pi E}\); the centroid count differs from the original row count by at most one, and the original measure has all-temperature convergence.

Complete \(V/\ker\|\cdot\|_{\rm obs}\) in (2). Its isometric image in \(\ell^2\) is the closed subspace

$$
\mathcal S=
\overline{\left\{
\bigl(s_i\partial_Ef(m_i,J_i)\bigr)_i:f\in V
\right\}}.
\tag{3}
$$

Every bounded source \(\sigma\) on this observed space has a unique minimal coefficient vector \(R\sigma\in\mathcal S\), with

$$
\sigma(f)=
\sum_i(R\sigma)_i s_i\partial_Ef(m_i,J_i),
\qquad
\|R\sigma\|_2=\|\sigma\|_{\rm obs,*}.
\tag{4}
$$

Write \(A_cu\) for the source represented by \(u\). Then \(A_cR=I\) on the observed dual and \(RA_c=I\) on \(\mathcal S\). This is a Riesz representation in the actual observation norm. It does not assert a lower bound for (2) in the ambient anisotropic norm.

An unobserved physical direction must annihilate every source to which (4) is applied. The definitions below enforce that requirement; they do not discard such directions.

## Exact finite-Gram interpretation

Choose nested finite physical spaces \(V_N\) exhausting \(V\), with basis \(f_1,\ldots,f_N\), and set

$$
(G_N)_{ab}=
\sum_i s_i^2
\partial_Ef_a(m_i,J_i)\,
\partial_Ef_b(m_i,J_i).
\tag{5}
$$

For a target vector \(z\in\mathbb R^N\), define its cost by

$$
\mathfrak e_N(z)=
\sup_{c\in\mathbb R^N}
\left(2c^{\mathsf T}z-c^{\mathsf T}G_Nc\right)
=
\begin{cases}
z^{\mathsf T}G_N^\dagger z,
&z\in\operatorname{Ran}G_N,\\
+\infty,
&z\notin\operatorname{Ran}G_N.
\end{cases}
\tag{6}
$$

The consistency clause is essential. A pseudoinverse by itself would silently erase an unobserved component of the source.

For a source \(\sigma\), let \(\sigma_N=(\sigma(f_a))_{a\le N}\). Then

$$
\|\sigma\|_{\rm obs,*}^2
=\sup_N\mathfrak e_N(\sigma_N),
\tag{7}
$$

where a finite supremum is also the criterion that \(\sigma\) extends to the observed dual. The costs increase with \(N\), since each additional feature imposes an additional equation on the same coefficient vector. For sufficiency, finite minimal solutions with uniformly bounded norms have a weakly convergent subsequence in \(\ell^2\); every fixed physical equation passes to the limit.

Define the curvature leverage

$$
\chi_k(x,J)
=\sup_N
\mathfrak e_N\!\left(
\bigl(\partial_E^kf_a(x,J)\bigr)_{a\le N}
\right),
\qquad k=2,3.
\tag{8}
$$

It is the squared observed-dual norm of the indicated evaluation, or \(+\infty\) if that evaluation is not a bounded source. These are costs for the actual centroid matrix, with no expectation or independently chosen matrix substituted.

## A positive operator for the actual defect

Retain the positive Peano densities

$$
P_i(x)=
\int(E-x)_+\,d\mu_i(E)-(m_i-x)_+.
\tag{9}
$$

The accepted actual-cell identities give

$$
P_i\ge0,\qquad
\sum_iP_i(x)\le x(2\lfloor x\rfloor+1),
\qquad
b(f):=(Q_c-\nu)(f)
=-\sum_i\int P_i(x)\partial_E^2f(x,J_i)\,dx.
\tag{10}
$$

Choose positive decaying envelopes \(\ell_k\) from [weighted collapse](weighted-cell-collapse.md), including the permitted translations, and put

$$
B_{k,i}=\int P_i(x)\ell_k(x)\,dx,
\qquad B_k=\sum_iB_{k,i}.
\tag{11}
$$

Both \(B_2\) and \(B_3\) are finite for every actual input in the anisotropic norm, without a finite ordinary variance assumption.

Let \(e_2(x,J)\) be the Riesz vector of second derivative evaluation in that ambient Hilbert space. Define the positive trace-class operator

$$
\mathcal C_2=
\sum_i\int
\frac{P_i(x)}{\ell_2(x)}
\,e_2(x,J_i)\otimes e_2(x,J_i)\,dx.
\tag{12}
$$

Since \(\|e_2(x,J_i)\|\le\ell_2(x)\),

$$
\operatorname{tr}\mathcal C_2\le B_2.
\tag{13}
$$

Cauchy–Schwarz in the positive Peano measure proves the operator inequality

$$
\boxed{\qquad
b\otimes b\le B_2\mathcal C_2.
\qquad}
\tag{14}
$$

This retains the actual cell locations and actual signs inside \(b\). Its positive upper bound is a sufficient estimate and may lose cancellations.

The inverse-Gram trace of (12) is defined without requiring a bounded ambient observation operator:

$$
T_2(0)=
\sum_i\int
\frac{P_i(x)}{\ell_2(x)}
\chi_2(x,J_i)\,dx.
\tag{15}
$$

Equivalently, it is the monotone limit of
\(\operatorname{tr}(G_N^\dagger C_{2,N})\), with value \(+\infty\) if the finite positive operator has a component outside \(\operatorname{Ran}G_N\). Here \(C_{2,N}\) is obtained by replacing \(e_2\) in (12) by the vector of its pairings with \(f_1,\ldots,f_N\).

Combining (6), (10), and Cauchy–Schwarz gives

$$
\boxed{\qquad
\beta^2:=
\|Q_c-\nu\|_{\rm obs,*}^2
\le B_2T_2(0).
\qquad}
\tag{16}
$$

In particular, a finite relative trace proves that the actual defect has an \(\ell^2\) preimage. No lower frame estimate on unrelated physical directions is needed. Equation (7) can also give a finite or smaller \(\beta\) when the positive upper bound in (16) is too large.

## A source-specific endpoint theorem

For \(0<r\le1\), define

$$
\kappa(r)=
\sup_{\{i:s_i>0\}}
s_i^2
\sup_{|\delta|\le s_i r}
\sqrt{\chi_2(m_i+\delta,J_i)}.
\tag{17}
$$

Zero-scale cells require no curvature estimate for translation.

**Theorem 1.** Suppose the actual defect has finite cost \(\beta\), and for some \(r\le1\),

$$
2\beta\le r,\qquad
\beta\kappa(r)<\frac14.
\tag{18}
$$

Then there is \(u\in\mathcal S\), \(\|u\|_2\le2\beta\), such that

$$
Q_u=\sum_i\delta_{(m_i+s_i u_i,J_i)}
\tag{19}
$$

is positive, integral, exactly canonical modular, and has the same integer spins and gap lower bound \(g\). If \(\beta=0\), \(Q_c\) already solves the crossing equations and no curvature assumption is needed.

**Proof.** Taylor's formula, first on finite physical tests, gives

$$
F(u)=b+A_cu+N(u).
\tag{20}
$$

The actual curvature costs in (17) imply, in the observed dual,

$$
\|N(u)\|_{\rm obs,*}
\le\frac{\kappa(r)}2\|u\|_2^2,
\qquad
\|N(u)-N(v)\|_{\rm obs,*}
\le2\beta\kappa(r)\|u-v\|_2
\tag{21}
$$

on the ball of radius \(2\beta\). These inequalities also establish that the nonlinear remainder extends to that dual.

The map

$$
u\longmapsto-Rb-RN(u)
\tag{22}
$$

maps this ball in \(\mathcal S\) strictly into itself and has Lipschitz constant less than \(1/2\). Its fixed point solves \(F(u)=0\) on the entire physical span. The safe scales preserve the support and the uniformly bounded shifts preserve local finiteness and all-temperature convergence. Analytic continuation of the full Taylor constraints gives exact \(S\) invariance, and integer spin gives \(T\). \(\square\)

This theorem can use raw actual multiplicities through (2). It does not require normalizing their contribution to an ambient frame.

## Relative Peano cost along a whole collapse

For a path, the curvature evaluations must be controlled where the original cells move, not only near their centroids. Define

$$
\chi_{k,i}^{\,r}(x)=
\sup_{|\delta|\le s_i r}
\chi_k(x+\delta,J_i),
\qquad k=2,3.
\tag{23}
$$

All points in this definition with \(P_i(x)>0\) remain physical and above \(g\), by (1). Put

$$
\begin{aligned}
T_2(r)
&=\sum_i\int
\frac{P_i(x)}{\ell_2(x)}
\chi_{2,i}^{\,r}(x)\,dx,\\
T_3(r)
&=\sum_{\{i:s_i>0\}}s_i^2B_{3,i}
\int\frac{P_i(x)}{\ell_3(x)}
\chi_{3,i}^{\,r}(x)\,dx,\\
\Xi(r)&=\sqrt{B_2T_2(r)}.
\end{aligned}
\tag{24}
$$

An infinite term gives an infinite quantity. For a zero-scale cell the \(T_3\) term is omitted, whereas its possible contribution to the collapse force remains in \(T_2\).

The factor \(B_{3,i}\) in \(T_3\) is useful: it keeps the local cell weighting instead of replacing it by a global worst variance. At zero shift it is the inverse-Gram trace of the positive operator

$$
\mathcal C_3=
\sum_i s_i^2B_{3,i}
\int\frac{P_i(x)}{\ell_3(x)}
\,e_3(x,J_i)\otimes e_3(x,J_i)\,dx.
\tag{25}
$$

The shifted versions in (24) use the corresponding supremum of the actual finite-Gram evaluation costs. No matrix independence assumption enters.

**Theorem 2.** Suppose that, for some \(0<r\le1\),

$$
\boxed{\qquad
2\Xi(r)\le r,
\qquad
\alpha:=\sqrt{T_3(r)}+\kappa(r)r<\frac12.
\qquad}
\tag{26}
$$

Then there is an absolutely continuous \(u:[0,1]\to\mathcal S\), \(u(0)=0\), such that

$$
\nu_t=
\sum_i
\bigl(m_i+(1-t)(E-m_i)+s_i u_i(t),J_i\bigr)_*\mu_i
\tag{27}
$$

is exactly canonical modular for every \(t\), positive and supported above the same gap lower bound. Its endpoint consists of unit integer atoms, and

$$
\int_0^1\|u'(t)\|_2\,dt
\le\frac{\Xi(r)}{1-\alpha}<2\Xi(r)\le r.
\tag{28}
$$

The original input may be discrete, and may have infinite total ordinary cell variance.

### Actual force and relative derivative

Let \(q=1-t\), and use the positive force kernels

$$
K_{i,q}(x)=
\int |E-m_i|
\mathbf1_{\{x\text{ between }m_i
\text{ and }m_i+q(E-m_i)\}}\,d\mu_i(E).
\tag{29}
$$

Their exact identity is

$$
\int_0^1K_{i,q}(x)\,dq=P_i(x).
\tag{30}
$$

Set

$$
c(q)=
\sum_i\int K_{i,q}(x)
\sqrt{\chi_{2,i}^{\,r}(x)}\,dx.
\tag{31}
$$

Tonelli and Cauchy–Schwarz give

$$
\int_0^1c(q)\,dq
=\sum_i\int P_i(x)\sqrt{\chi_{2,i}^{\,r}(x)}\,dx
\le\Xi(r).
\tag{32}
$$

The actual force \(a_q(u)\) of the prescribed cell contraction therefore satisfies

$$
\|a_q(u)\|_{\rm obs,*}\le c(q)
\tag{33}
$$

for almost every \(q\), uniformly for \(\|u\|_2\le r\).

Let \(A_q(u)\) be the actual averaged derivative operator of (27). The Peano density \(P_i^q\) of the contracted cell obeys \(0\le P_i^q\le P_i\). Applied to \(f'\), the Peano identity bounds the difference between its cell average and its value at the translated centroid by

$$
c_{3,i}\|f\|_{\rm obs},
\qquad
c_{3,i}:=\int P_i(x)
\sqrt{\chi_{3,i}^{\,r}(x)}\,dx.
\tag{34}
$$

Cellwise Cauchy–Schwarz yields

$$
\sum_i s_i^2c_{3,i}^2\le T_3(r).
\tag{35}
$$

The translation of each centroid is controlled by (17). Thus the whole actual derivative satisfies

$$
\boxed{\qquad
\|A_q(u)-A_c\|_{\ell^2\to{\rm obs},*}
\le\sqrt{T_3(r)}+\kappa(r)\|u\|_2.
\qquad}
\tag{36}
$$

This is a relative estimate in the actual source norm. A small difference in the ambient trace norm alone would not imply it.

### A fixed point at every time

Write \(F(t,u)=\nu_{t,u}-\nu\) on finite physical tests. The unshifted source is

$$
F(t,0)(f)=
\sum_i\int
[P_i^{1-t}(x)-P_i(x)]\partial_E^2f(x,J_i)\,dx.
\tag{37}
$$

Equations (23)–(24) give

$$
\|F(t,0)\|_{\rm obs,*}\le\Xi(r).
\tag{38}
$$

Integrating the finite-test derivative along a straight control segment and using (36) proves

$$
\begin{aligned}
\mathcal R_t(u)&:=F(t,u)-A_cu,\\
\|\mathcal R_t(u)-\mathcal R_t(v)\|_{\rm obs,*}
&\le\alpha\|u-v\|_2
\qquad(\|u\|_2,\|v\|_2\le r).
\end{aligned}
\tag{39}
$$

In particular the source extends to the observed dual. These bounds are obtained first on every finite physical family and then by (7); they do not require strong continuity of an unbounded ambient inverse.

For each \(t\), the map

$$
u\longmapsto-R\mathcal R_t(u)
\tag{40}
$$

is a contraction of the radius-\(r\) ball in \(\mathcal S\) into itself. Indeed, its norm is at most \(\Xi(r)+\alpha r<r\). Let \(u(t)\) be its unique fixed point in that ball. Then \(F(t,u(t))=0\), and \(u(0)=0\).

To obtain time regularity, hold \(u\) fixed. The integrated actual force gives

$$
\|F(t,u)-F(s,u)\|_{\rm obs,*}
\le\int_s^t c(1-v)\,dv
\qquad(s<t).
\tag{41}
$$

Comparing the two fixed-point equations yields

$$
\|u(t)-u(s)\|_2
\le\frac1{1-\alpha}
\int_s^t c(1-v)\,dv.
\tag{42}
$$

This proves absolute continuity and (28). It also avoids requiring a fourth derivative merely to obtain a Lipschitz vector field in the relative norm.

The cell hulls and safe scales preserve positivity and support. The actual rowwise CDF bound gives uniform thermal domination exactly as in weighted collapse. Hence the full physical crossing identities imply exact modularity at every time. At \(t=1\), every unit cell is a unit atom. The same local-finiteness argument applies when the original input is discrete. This proves Theorem 2.

## Actual future angular cost

Let

$$
C=\int_0^1c(q)\,dq\le\Xi(r).
\tag{43}
$$

If \(C>0\), use the time change

$$
\tau(t)=
\frac12\left[t+C^{-1}\int_0^t c(1-v)\,dv\right].
\tag{44}
$$

It has a Lipschitz inverse. Equation (42) gives

$$
\left\|\frac{du}{d\tau}\right\|_2
\le\frac{2C}{1-\alpha}<4\Xi(r)
\quad\hbox{almost everywhere}.
\tag{45}
$$

For any finite physical feature family, the actual force after this time change has the exhibited coefficient preimage \(du/d\tau\) in the actual averaged derivative chart. Consequently its least squared cost, and the Schur innovation cost after any old finite block is eliminated, obey

$$
\boxed{\qquad
\text{actual finite correction cost}
\le16B_2T_2(r).
\qquad}
\tag{46}
$$

This is uniform in angular and radial order. If the actual finite Gram is singular, the exhibited preimage proves consistency and the Moore–Penrose cost is appropriate. The \(+\infty\) convention in (6) continues to apply to arbitrary targets.

## What the positive estimate does and does not supply

If a conventional frame comparison with constant \(K\) happens to hold, then

$$
\chi_k(x,J)\le K\|e_k(x,J)\|^2.
\tag{47}
$$

The new quantities then obey

$$
T_2(r)\le KB_2,\qquad
T_3(r)\le K\sum_i s_i^2B_{3,i}^2,
\qquad
\kappa(r)\le
\sqrt K\,s_*^2
\sup_{\text{node motion intervals}}\|e_2\|.
\tag{48}
$$

Thus the earlier theorem is recovered. The reverse implication is not required: (16), (18), or (26) concern only the particular source and curvature directions used in the motion.

The new sufficient large-charge budgets can be stated directly as

$$
B_2T_2(r)\longrightarrow0,
\qquad
T_3(r)\longrightarrow0,
\qquad
\kappa(r)\sqrt{B_2T_2(r)}\longrightarrow0,
\tag{49}
$$

with a permitted radius containing \(2\sqrt{B_2T_2(r)}\). They replace a bound on the largest inverse-frame eigenvalue. The exact endpoint cost \(\beta\) from (7) may be preferable to the positive upper bound \(B_2T_2(0)\).

Positivity of covariance alone does not prove (49). To see the distinction, for a finite feature vector \(\Phi\) let \(d_i(E)=\Phi'(E)\) on a contracted cell. Its full derivative second moment splits as

$$
\int d_i d_i^{\mathsf T}\,d\mu_i
=
\left(\int d_i\,d\mu_i\right)
\left(\int d_i\,d\mu_i\right)^{\mathsf T}
+\operatorname{Cov}_{\mu_i}(d_i).
\tag{50}
$$

Centroid translations observe the first term. The centered collapse force naturally pairs with the fluctuations in the covariance term. An upper estimate using the full second moment cannot be silently replaced by an estimate using the squared mean. The relative Peano traces and the actual finite costs above make precisely the additional comparison that is needed.

No estimate in this note establishes finite \(T_2(r)\), finite \(\kappa(r)\), or the asymptotic bounds (49) for every positive canonical real spectrum. Nor does a positive scalar-blind Narain reserve by itself establish them for the complete canonical source.

## An exact correlated Narain block

There is a concrete example where the entire source cancels before any inverse-frame estimate is used. It clarifies both the promise and the limitation of correlations.

Write \(R=e^u\), and use the homogeneous positive Narain measure

$$
\Theta_u=
\sum_{n,w\in\mathbb Z}
\delta_{\left(
\frac{n^2e^{2u}+w^2e^{-2u}}2,\;nw
\right)}.
\tag{51}
$$

It has a unit scalar threshold atom and annihilates every physical crossing test. Let \(\rho\) be a probability measure on a compact radius-parameter interval \(I\), and fix \(u_*\in I\). The correlated path

$$
\Theta_t=
\int_I
\Theta_{\,u_*+(1-t)(u-u_*)}\,d\rho(u)
\tag{52}
$$

is positive and modular for every \(t\). Its endpoint is the integral spectrum \(\Theta_{u_*}\). The lattice labels each carry one unit of mass, and all labels use the same radius parameter. Thus their individual nonzero changes cancel exactly on the entire physical crossing span.

Compactness of \(I\) gives uniform positive-temperature domination, including derivatives in \(u\). Differentiating \(\Theta_u(f)=0\) twice therefore gives the exact positive-curvature identity

$$
\boxed{\qquad
\sum_{n,w}
\left[
(E_{n,w}^2-J_{n,w}^2)
\partial_E^2f(E_{n,w},J_{n,w})
+E_{n,w}\partial_Ef(E_{n,w},J_{n,w})
\right]=0.
\qquad}
\tag{53}
$$

Here \(E_u'=n^2e^{2u}-w^2e^{-2u}\), \(E_u''=4E\), and \((E_u')^2=4(E^2-J^2)\). This is an exact correlated cancellation, not a claim that the coefficients proportional to \(E_{n,w}\) form an \(\ell^2\) control vector under bounded movement scales; they generally do not.

The threshold and low scalar states matter for using (52) canonically. Choose \(I\) so that every nonzero-spin state lies above a desired \(g\), as in the Narain-capacity construction, and split

$$
\Theta_t=H_t+\kappa_t,
\tag{54}
$$

where \(H_t\) is above \(g\) and \(\kappa_t\) is a finite positive low-scalar measure. If an exactly canonical signed solution \(\eta+\rho_0\) has \(\eta\ge H_0\), with its signed defect confined to the low scalar band, then

$$
\eta_t=\eta-H_0+H_t,\qquad
\rho_t=\rho_0-\kappa_0+\kappa_t
\tag{55}
$$

is an exact canonical deformation with positive high part. At the endpoint the inserted high Narain block has integral multiplicities. The threshold coefficient is unchanged, because every \(\kappa_t\) has the same unit threshold atom.

Equation (55) neither integerizes the remaining high measure nor removes the low scalar defect. In particular, the homogeneous block is not an admissible positive-gap canonical spectrum by itself. Its verified contribution is an exact correlated operation that requires no full frame. A decomposition of a general actual canonical source into such controllable blocks, or an actual estimate of the relative Peano costs in (49), remains open.
