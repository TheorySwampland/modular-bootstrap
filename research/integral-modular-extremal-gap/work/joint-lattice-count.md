# Joint lattice count and modular rounding

Date: 2026-10-23. Status: a joint quadratic arithmetic certificate with complete modular source and tail bookkeeping is proved. Correlated marking can remove a shared uncertainty that hides a fractional contrast from separate coordinate tests. A six-dimensional exact example passes every optimally rounded scalar integer projection of one response vector but violates its joint lattice rounding condition. The corresponding optimally rounded response has a finite modular majorant interface. None of these results supplies a new asymptotic gap bound.

The [entry](../ENTRY.md) was read in full. This note extends the [localized counting criterion](localized-counting-hierarchy.md), using the [contact interpolation theorem](modular-contact-count-stability.md) and retaining the [sparse-charge restriction](charge-tuning-count.md). The companion [periodic modular cut](periodic-modular-count-cut.md) is stronger than the scalar quadratic special case below. The joint construction concerns information beyond independently testing a prescribed list of filters; the complete scalar localization hierarchy already characterizes integer measures. New deductions await separate review.

## Integer marking

Let \(\mu\) be an integer counting measure on the full physical primary domain

\[
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\}.
\]

At each unit copy independently draw an integer vector \(Y_{E,J}\in\mathbb Z^m\), with measurable mean \(h(E,J)\) and covariance \(V(E,J)\). Assume

\[
\int \mathbb E\|Y_{E,J}\|_2\,d\mu<\infty,
\qquad
\int\operatorname{tr}V(E,J)\,d\mu<\infty.
\tag{1}
\]

The sum of the marks is an integer vector almost surely, with

\[
s=\int h\,d\mu,
\qquad \Sigma=\int V\,d\mu.
\tag{2}
\]

If a quadratic polynomial \(p(x)=x^{\mathsf T}Qx+\ell^{\mathsf T}x+c\) is nonnegative on \(\mathbb Z^m\), then

\[
\boxed{\operatorname{tr}(Q\Sigma)+p(s)\ge0.}
\tag{3}
\]

This is its expectation under the marked integer sum. Truncation and the assumptions in (1) justify the identity for infinitely many primary copies. The marks are a proof device, not new physical states or an assumption about an operator algebra.

For categorical marks \(Y\in\{0,e_1,\ldots,e_m\}\), choose probabilities \(f_j\ge0\) with \(\sum_jf_j\le1\). Then

\[
h=f,\qquad V=\operatorname{diag}(f)-ff^{\mathsf T},
\quad
\Sigma=\operatorname{diag}(S)-\int ff^{\mathsf T}\,d\mu.
\tag{4}
\]

More general coupling of binary coordinates changes the cross moments while preserving their individual means. Every integer projection \(k\cdot Y\), \(k\in\mathbb Z^m\), gives

\[
k^{\mathsf T}\Sigma k
\ge\psi(k\cdot s),
\qquad \psi(t)=\{t\}(1-\{t\}).
\tag{5}
\]

These projection inequalities include all integer shifts of the usual one-dimensional strip quadratic. They are not the whole family (3).

### Shared uncertainty can cancel

Take the positive real measure \(\mu=\tfrac12\delta_A+2\delta_B\). At \(A\), choose the deterministic mark \((1,0)\). At \(B\), choose \((0,0)\) or \((1,1)\), each with probability one half. Then

\[
s=(3/2,1),\qquad
\Sigma=\frac12
\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\tag{6}
\]

Each coordinate passes its scalar counting test: its variance is \(1/2\), while the required lower bounds are \(1/4\) and zero. The contrast \(k=(1,-1)\) has mean \(1/2\) and variance zero, violating (5). The common uncertain background at \(B\) cancels exactly.

This is an example of positive real spectral data and chosen filters, not a modular spectrum. It shows why separately bounding each count's uncertainty can discard useful information. Here the contrast is itself the exact scalar indicator of \(A\), so it gives no separation from the complete arbitrary-filter hierarchy.

## Optimal lattice rounding

Fix a positive definite real matrix \(Q\). For \(x\in\mathbb R^m\), define

\[
\begin{aligned}
H_Q(x)&=\inf\left\{\mathbb E[N^{\mathsf T}QN]:
N\in\mathbb Z^m,\ \mathbb EN=x\right\},\\
\delta_Q(x)&=H_Q(x)-x^{\mathsf T}Qx.
\end{aligned}
\tag{7}
\]

Thus \(\delta_Q\) is the least possible \(Q\)-weighted rounding variance at mean \(x\). The infimum is attained by a finite-support distribution. To see this, independent adjacent-integer rounding of the coordinates gives a finite competitor. Positive definiteness bounds the second moments of a minimizing sequence, which gives tightness and convergence of its first moments. Lower semicontinuity of the cost gives an attaining distribution. The finite convex function \(H_Q\) has a supporting affine function at \(x\). Every point in the attaining support lies on the equality set between that affine function and \(n^{\mathsf T}Qn\). Positive definiteness makes this lattice equality set finite.

The definition directly gives

\[
\begin{gathered}
\delta_Q(x+n)=\delta_Q(x)\quad(n\in\mathbb Z^m),
\qquad \delta_Q(x)=0\iff x\in\mathbb Z^m,\\
0\le\delta_Q(x)
\le\sum_{j=1}^m Q_{jj}\psi(x_j)
\le\frac{\operatorname{tr}Q}{4}.
\end{gathered}
\tag{8}
\]

The first upper bound uses independent adjacent-integer rounding, whose covariance is diagonal. The finite convexity of \(H_Q\) also proves continuity of \(\delta_Q\). Combining independent optimal roundings proves subadditivity,

\[
\delta_Q(x+y)\le\delta_Q(x)+\delta_Q(y).
\tag{9}
\]

The supporting-affine-function description gives an exact dual formula:

\[
\delta_Q(x)=
\sup_{\ell,c}\{-p(x):
p(n)=n^{\mathsf T}Qn+\ell^{\mathsf T}n+c\ge0
\text{ for every }n\in\mathbb Z^m\}.
\tag{10}
\]

Accordingly, (3) for all linear and constant terms with this fixed quadratic part is equivalent to

\[
\operatorname{tr}(Q\Sigma)\ge\delta_Q(s).
\tag{11}
\]

For \(m=1\), \(Q=1\), the optimal rounding uses the two adjacent integers, so \(\delta_Q=\psi\). For diagonal \(Q\), \(\delta_Q(x)=\sum_jQ_{jj}\psi(x_j)\), which is only a positive combination of coordinate conditions. Non-diagonal metrics can give different lattice cells and genuinely joint quadratic conditions.

### Direct response inequality

Let \(h:\Omega_g\to\mathbb R^m\) satisfy \(\int\|h\|_1\,d\mu<\infty\). For an integer measure, choose an optimal rounding independently at every unit copy. Equation (8) bounds the total rounding variance by a constant times \(\int\|h\|_1\,d\mu\), since \(\psi(t)\le|t|\). Also, summability of the vector means bounds the sum of their squares. Positive definiteness then bounds the sum of the marks' second moments, hence the expected number of nonzero integer marks. The marked sum is well-defined and (11) gives

\[
\boxed{
\int\delta_Q(h(E,J))\,d\mu
\ge\delta_Q\!\left(\int h\,d\mu\right).
}
\tag{12}
\]

One can alternatively apply subadditivity to finite sums and use continuity and absolute summability. Optimal finite lattice supports can be selected measurably, for example by selecting a supporting cell with a fixed lexicographic rule; for the countable integer spectrum only pointwise choices are needed.

This removes avoidable marking noise. In particular, artificial zero-mean random marks are not helpful when their pointwise means are already known: optimal rounding of a zero mean is identically zero.

## Full modular certificate

Use the complete crossing columns and vacuum of the [contact theorem](modular-contact-count-stability.md#two-response-certificate):

\[
K_{E,J}(\tau)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{y_S}\,e^{-2\pi y_SE+2\pi ix_SJ},
\]

\[
C_a(\tau)=\sqrt y\,e^{2\pi ay}|1-e^{2\pi i\tau}|^2
-\sqrt{y_S}\,e^{2\pi ay_S}|1-e^{2\pi iS\tau}|^2.
\tag{13}
\]

Take real swappable functionals \(A_1,\ldots,A_m,A_0\), and set

\[
h_j(E,J)=A_j[K_{E,J}],\qquad
d_j=-A_j[C_a],\qquad
W=A_0[K],\quad B=-A_0[C_a].
\tag{14}
\]

Suppose the complete pointwise comparison

\[
W(E,J)\ge\delta_Q(h(E,J))
\quad\text{for every }(E,J)\in\Omega_g
\tag{15}
\]

holds. Exact modularity fixes the vector mean to \(d\), so an integer spectrum requires

\[
\boxed{B\ge\delta_Q(d).}
\tag{16}
\]

Thus \(B<\delta_Q(d)\) excludes the integral class. A single explicit polynomial \(p\) in (10) is sufficient: \(B+p(d)<0\) implies the contradiction. No exact evaluation of the entire piecewise quadratic profile is then required.

Finite physical evaluations or finite derivatives are thermally integrable and swappable on the full support: derivative factors grow polynomially in \(E,J\), and \(|J|\le E\) allows their absorption into a slightly weaker positive thermal exponent. No spin truncation is used in (15). If numerical crossing is only approximate, its induced errors in \(B,d\) must be retained; the conditional strict certificate uses a lower bound on \(\delta_Q\) throughout the resulting mean-error box.

### Integer contact and tail cost

The contact theorem makes (15) concrete under an exposing hypothesis. Suppose an exposer \(W_*\ge0\) has finitely many contacts, local lower bounds \(W_*\ge b_i(E-E_i)^2\), a compact complementary floor \(b_0\), and a full-spin tail floor \(b_\infty e^{-2\pi t_\infty E}\). Prescribe any integer vector \(n_i\in\mathbb Z^m\) at contact \(i\), and impose

\[
h(E_i,J_i)=n_i,\qquad \partial_Eh(E_i,J_i)=0.
\tag{17}
\]

Finite physical Hermite interpolation supplies each component, with all evaluation points inside the thermal lens \(y,y_S>t_\infty\). Suppose its explicit bounds are

\[
|h_j(E,J)|\le M_j e^{-2\pi t_qE},\qquad
|\partial_E^2h_j(E,J)|\le L_j,
\quad t_q>t_\infty.
\tag{18}
\]

Since \(\psi(n+u)\le|u|\), equations (8), (17), and Taylor's formula give a valid global majorant \(\delta_Q(h)\le C_QW_*\), where one may take

\[
\boxed{
C_Q=\max\left\{
\max_i\frac{\sum_jQ_{jj}L_j}{2b_i},
\frac{\operatorname{tr}Q}{4b_0},
\frac{\sum_jQ_{jj}M_j}{b_\infty}
\right\}.
}
\tag{19}
\]

If the complete exposing budget is \(B_*=-A_*[C_a]\), the sufficient exclusion is \(C_QB_*<\delta_Q(d)\). It uses arbitrary signed integer contact levels and has no separate approximation error between a modular response and a zero-or-one filter. The coefficient conditioning, exact Hermite data, every spin row, the cold tail, and the full vacuum remain explicit. The conservative diagonal estimate in (19) can erase a useful correlation; a direct pointwise bound in (15) can preserve it.

For the scalar profile this direct construction is subsumed by the stronger [periodic modular cut](periodic-modular-count-cut.md). The latter should be preferred when only one effective response is being used. The present finite-metric construction matters when joint lattice geometry or a well-controlled correlated direction reduces the actual modular majorant cost.

## A rank-six lattice separation

Here is an exact finite response example showing that the joint condition (12) can detect information missed by every scalar quadratic projection of that same response vector. It uses the classical six-dimensional Delaunay ellipsoid discussed by [Dutour–Erdahl–Rybnikov, Section 6](https://arxiv.org/pdf/math/0702136). The needed inequalities are derived below, so the example does not rely on a classification theorem.

Let \(\mathbf1\in\mathbb R^5\), and set

\[
H=\begin{pmatrix}I_5+3\mathbf1\mathbf1^{\mathsf T}&5\mathbf1\\
5\mathbf1^{\mathsf T}&8\end{pmatrix},
\qquad c=\frac13(1,1,1,1,1,-2)^{\mathsf T}.
\tag{20}
\]

The top block is positive definite and its Schur complement is \(3/16\), so \(H\) is positive definite. The lattice quadratic

\[
p(n)=(n-c)^{\mathsf T}H(n-c)-\frac43
\tag{21}
\]

is nonnegative on \(\mathbb Z^6\). To prove this, write \(n=(x,z)\), \(s=\sum_{i=1}^5x_i\). Direct expansion gives

\[
p(n)=\sum_i x_i^2+3s^2+10sz+8z^2-4s-6z.
\tag{22}
\]

Cauchy's inequality \(\sum x_i^2\ge s^2/5\), followed by minimization over real \(s\), gives \(p(n)\ge(3z^2+4z-20)/16\). This is nonnegative for integers \(z\le-4\) or \(z\ge2\). For \(z=-3,-2,-1,0,1\), the integers \(s\) where the remaining quadratic \(3s^2+(10z-4)s+8z^2-6z\) is negative are respectively

\[
\{5,6,7\},\quad\{3,4,5\},\quad\{2,3\},\quad\{1\},\quad\{-1\}.
\]

On this finite list, the integer inequality \(\sum x_i^2\ge|s|\) gives \(p(n)\ge0\). This proves (21). Moreover, the five points \((e_i,0)\) and ten points \((e_i+e_j,-1)\), \(i<j\), all have \(p=0\). Their uniform mean is \(c\), so

\[
\delta_H(c)=4/3.
\tag{23}
\]

### A joint response missed by every scalar quadratic projection

Let

\[
A=(0,1,1,0,1,0),\qquad
D=(1,0,0,1,0,1),\qquad F=2A+D.
\tag{24}
\]

Choose six distinct allowed spectral locations on the scalar spin row. Give the first three locations mass \(1/2\) and the vector response values \(A/3,D/3,F/3\), respectively. Give the remaining three locations mass \(1/6\) and the deterministic integer response values \(-e_2,-e_3,-e_5\). This is a finite positive real measure with

\[
s=\int h\,d\mu=\frac13(1,1,1,1,1,1)^{\mathsf T}=c+e_6.
\tag{25}
\]

Every optimally rounded scalar quadratic projection passes. For \(k\in\mathbb Z^6\), write \(\alpha=k\cdot A\), \(\beta=k\cdot D\) modulo three. The three deterministic values contribute zero to the periodic variance. Therefore

\[
\int\psi(k\cdot h)\,d\mu
=\frac19\#\{\text{nonzero entries among }\alpha,\beta,2\alpha+\beta\}.
\tag{26}
\]

The target \(\psi(k\cdot s)\) is zero when \(\alpha+\beta=0\), and is \(2/9\) otherwise. In the latter case at least two of \(\alpha,\beta,2\alpha+\beta\) are nonzero. This proves

\[
\int\psi(k\cdot h)\,d\mu\ge\psi(k\cdot s)
\quad\text{for every }k\in\mathbb Z^6.
\tag{27}
\]

The joint profile nevertheless violates (12). The uniform roundings on the following three integer triangles have means \(A/3,D/3,F/3\), respectively:

\[
\begin{aligned}
\mathcal T_A&=\{e_2,e_3,e_5\},\\
\mathcal T_D&=\{e_1,e_4,e_6\},\\
\mathcal T_F&=\{2e_6,A,(1,1,1,1,1,-1)\}.
\end{aligned}
\tag{28}
\]

Each triangle has pairwise squared \(H\)-distance two, so its weighted variance is \(2/3\). These costs are optimal. The empty ellipsoids centered at

\[
c,\qquad e_6-c,\qquad (1,1,1,0,1,0)-c
\tag{29}
\]

are integral translates of the ellipsoid (21) or its reflection. Their centers have squared \(H\)-distance \(2/3\) from the respective means in (28). Taking the expectation of their nonnegative lattice quadratics gives the matching lower cost \(4/3-2/3=2/3\). Thus

\[
\delta_H(A/3)=\delta_H(D/3)=\delta_H(F/3)=2/3.
\tag{30}
\]

The integer response values contribute zero. Translation periodicity and (23) now give the strict joint violation

\[
\boxed{
\int\delta_H(h)\,d\mu=1
<\frac43=\delta_H(s).
}
\tag{31}
\]

This separation survives optimal pointwise rounding in every integer scalar direction; it is not caused by retaining removable artificial noise. It is still a finite positive real example, not a modular spectrum or a full-domain modular response. The contact interpolation theorem can match these finitely many response values, but it does not supply the needed modular spectrum, favorable vacuum prediction, or global majorant.

The example also does not separate the joint quadratic criterion from the stronger scalar periodic cut. For the projection \(k=e_2\), the scalar mean has fractional part \(1/3\), and the positive-mass fractional response values are \(1/3,0,2/3\). The [periodic cut](periodic-modular-count-cut.md) has values \(1,0,1/2\) there, so its integrated cost is \(3/4<1\). It already detects this example. The exact new conclusion is that all scalar quadratic projections of a prescribed response vector can miss joint lattice information; no claim of superiority over every scalar periodic or localized constraint is made.

## Sparse charge still matters

Changing the quadratic metric alone cannot repair the fixed-family arithmetic margin. Normalize \(\operatorname{tr}Q=1\), which loses no information because \(\delta_{\lambda Q}=\lambda\delta_Q\). For every positive definite \(Q\), including a charge-dependent choice,

\[
\delta_Q(d)
\le\sum_jQ_{jj}\psi(d_j)
\le\max_j\operatorname{dist}(d_j,\mathbb Z).
\tag{32}
\]

The [charge-tuning theorem](charge-tuning-count.md) therefore implies that any fixed finite vector of canonical vacuum evaluation or jet predictions has arbitrarily small normalized joint quadratic margin in every sufficiently late fixed-width charge window. This holds uniformly over the choice of \(Q\). Neither a non-diagonal metric nor a changing nearest-lattice cell creates a constant arithmetic separation from that fixed response vector.

Charge-dependent response families, increasing dimension, an error budget below the remaining small margin, and relations specific to the admissible spectrum remain possible. The new joint certificate identifies how correlated uncertainty and higher-dimensional lattice geometry could be used, while retaining the same unresolved need for a favorable complete modular budget. No assertion about the equality of integral and positive-real asymptotic slopes follows.
