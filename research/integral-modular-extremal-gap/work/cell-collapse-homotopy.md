# A coupled unit-cell collapse

An actual positive canonical measure can be converted into unit integer atoms by continuously collapsing its original unit cells while moving their centers together. A right-inverse differential equation preserves every physical crossing constraint throughout the collapse. Earlier cells remain available; there is no frozen prefix or receding-reservoir step.

The sufficient quantities are the actual total cell variance and the derivative frame of the actual cell centroids. Under the explicit conditions below, the endpoint is exactly modular with the same canonical vacuum, gap lower bound and integer spins. The construction also bounds every finite future Schur velocity by one common squared movement budget.

For a family of actual canonical measures with a uniform Cardy density starting at the proportional gap, the accepted anisotropic frame verifies these conditions in the range

$$
\kappa<\frac{1+2\sqrt2}{8}.
\tag{1}
$$

The density hypothesis is substantial. It is not known for arbitrary discrete real input, and this note does not construct a canonical measure satisfying it at an extremal gap. The result is a conditional constructive integerization theorem, with a stronger variance-based charge comparison than the previous cumulative-rounding estimate.

The [entry](../ENTRY.md) was reread in full. Inputs are the all-angular derivative reproducer in [the trace quotient](trace-quotient.md), the actual unit-cell convention in [rounding covariance](source-covariance.md), and the continuous and discrete anisotropic frame in [source comparison](source-frame.md). The coupled collapse and its all-order velocity estimate are new deductions.

## Actual cell and centroid frame

Let \(\nu\) be a positive exactly modular primary measure with the canonical vacuum, integer spins, physical support

$$
E\ge |J|,\qquad E\ge g>0,
\tag{2}
$$

and convergence at every positive temperature. Split each actual row into consecutive unit-mass measures \(\mu_i\), splitting atomic weights as necessary. Write

$$
J_i\in\mathbb Z,\quad
m_i=\int E\,d\mu_i(E),\quad
Z_i=E-m_i,\quad
v_i=\int Z_i^2\,d\mu_i(E).
\tag{3}
$$

Each cell has bounded support hull \([\ell_i,r_i]\), and hull interiors on a row are disjoint. The fixed-row infinite-mass result used in the earlier rounding constructions ensures there is no unfinished final cell.

Use a real Hilbert completion \(\mathcal H\) of the full physical trace quotient. Assume its row representatives satisfy

$$
\sup_{J,E\ge|J|}|\partial_E^2 f(E,J)|
\le L\|f\|_{\mathcal H}.
\tag{4}
$$

Both the polynomial trace norm and the anisotropic norm used later have this property, with constants independent of physical derivative order.

Choose fixed nonnegative movement scales satisfying

$$
0\le s_i\le
\frac14\min\{1,\ell_i-g,\ell_i-|J_i|\},
\qquad s_*=\sup_i s_i.
\tag{5}
$$

Cells touching a boundary may have scale zero. The argument can use a selected subset of cells for translations; all original cells are still collapsed.

The centroid derivative source operator is

$$
A_c:\ell^2\longrightarrow\mathcal H^*,
\qquad
(A_cu)(f)=\sum_i s_i u_i\,\partial_Ef(m_i,J_i).
\tag{6}
$$

Assume it is bounded and onto, with a right inverse \(R\) satisfying

$$
A_cR=I,\qquad \|R\|\le\sqrt K.
\tag{7}
$$

Equivalently, its derivative observation map is bounded above and has lower frame bound \(1/K\). This is a frame on the full angular physical quotient, not only a radial one.

The two variance quantities are

$$
V=\sum_i v_i,\qquad
M=\sum_i s_i^2v_i\le s_*^2V.
\tag{8}
$$

They refer to the original actual cells, including the nonmoving ones.

## Exact coupled collapse

**Theorem 1.** Suppose \(V<\infty\), and put

$$
r=\sqrt K\,L V,\qquad
\alpha=\sqrt K\,L\bigl(\sqrt M+s_*^2r\bigr).
\tag{9}
$$

If

$$
r\le1,\qquad \alpha<\frac12,
\tag{10}
$$

then there is a continuously differentiable path \(u:[0,1]\to\ell^2\), \(u(0)=0\), such that

$$
Y_i(t,E)
=m_i+(1-t)(E-m_i)+s_i u_i(t)
\tag{11}
$$

defines an exactly modular positive primary measure

$$
\nu_t
=\sum_i (Y_i(t,\cdot),J_i)_*\mu_i
\tag{12}
$$

with the same canonical vacuum, gap lower bound \(E\ge g\) and integer spins for every \(0\le t\le1\). This need not preserve the attained minimum exactly. Exact attainment at \(g\) is preserved if a designated unit cell supported at \(E=g\) is retained with \(s_i=0\), while the stated frame hypotheses hold for the remaining coordinates. At the endpoint,

$$
Q=\nu_1=\sum_i\delta_{(m_i+s_i u_i(1),J_i)}
\tag{13}
$$

has unit integer masses. Moreover,

$$
\begin{aligned}
\|u'(t)\|_2&\le2\sqrt K\,L(1-t)V,\\
\|u(t)\|_2&\le r(2t-t^2)\le r,\\
\int_0^1\|u'(t)\|_2\,dt&\le r,\\
\int_0^1\|u'(t)\|_2^2\,dt&\le\frac43 K L^2V^2.
\end{aligned}
\tag{14}
$$

If \(V=0\), every original unit cell is already a point mass and the constant path suffices.

### Source and derivative

For \(t\in[0,1]\) and \(u\in\ell^2\), define the physical source change

$$
F(t,u)(f)
=\sum_i\int
\left[
f(m_i+(1-t)Z_i+s_i u_i,J_i)
-f(m_i+Z_i,J_i)
\right]d\mu_i.
\tag{15}
$$

This expression extends continuously to \(\mathcal H^*\). To see it without summing unrelated point evaluations, expand both terms about \(m_i\). The linear centered terms integrate to zero, leaving \(A_cu\) and a remainder bounded by

$$
\frac L2\left[\bigl(1+(1-t)^2\bigr)V+s_*^2\|u\|_2^2\right].
\tag{16}
$$

Thus the infinite source is defined in one common Hilbert space. On finite physical tests it agrees with the ordinary thermally convergent measure difference.

The derivative in the control direction is

$$
(A_t(u)h)(f)
=\sum_i s_i h_i
\int \partial_Ef(m_i+(1-t)Z_i+s_i u_i,J_i)\,d\mu_i.
\tag{17}
$$

Equation (4), Jensen's inequality, and Cauchy--Schwarz give

$$
\boxed{
\|A_t(u)-A_c\|
\le L\left[(1-t)\sqrt M+s_*^2\|u\|_2\right].
}
\tag{18}
$$

The inhomogeneous velocity of the cell collapse is

$$
a_t(u)(f)
=\sum_i\int
Z_i\,\partial_Ef(m_i+(1-t)Z_i+s_i u_i,J_i)\,d\mu_i.
\tag{19}
$$

Its first centered moment vanishes cell by cell. Subtracting
\(\partial_Ef(m_i+s_i u_i,J_i)\) inside each integral yields

$$
\boxed{
\|a_t(u)\|_{\mathcal H^*}
\le L(1-t)V.
}
\tag{20}
$$

This is the variance gain. It uses the actual cell cancellation before taking absolute values. In particular, it does not replace the collapse source by a generic bounded-CDF discrepancy.

These maps are locally Lipschitz. For example,

$$
\begin{aligned}
\|A_t(u)-A_{t'}(u')\|
&\le L\left[|t-t'|\sqrt M+s_*^2\|u-u'\|_2\right],\\
\|a_t(u)-a_t(u')\|_{\mathcal H^*}
&\le L\sqrt M\,\|u-u'\|_2.
\end{aligned}
\tag{21}
$$

The analogous time estimate for \(a_t\) is \(L V|t-t'|\).

### Right-inverse flow

For \(\|u\|_2\le r\), equations (7), (9), and (18) imply

$$
\|(A_t(u)-A_c)R\|\le\alpha<1/2.
\tag{22}
$$

Hence

$$
R_t(u)=R\,[A_t(u)R]^{-1}
\tag{23}
$$

is a right inverse of \(A_t(u)\), with
\(\|R_t(u)\|\le2\sqrt K\). The inverse can be defined by its convergent Neumann series. It depends on all the cells through their common derivative map.

Solve the explicit coupled differential equation

$$
\boxed{
u'(t)=R_t(u(t))\,a_t(u(t)),
\qquad u(0)=0.
}
\tag{24}
$$

The local Banach-space existence theorem applies by (21)--(23). Equation (20) gives the first bound in (14); integration gives all the remaining bounds. The trajectory stays in the radius-\(r\) ball, and the strict margin in (22) extends it to \(t=1\).

The exact source identity is

$$
\frac{d}{dt}F(t,u(t))
=-a_t(u(t))+A_t(u(t))u'(t)=0.
\tag{25}
$$

Since \(F(0,0)=0\), the complete physical source vanishes throughout the path. This is simultaneous over every physical derivative order and every angular direction.

### Positivity and thermal tightness

The unshifted part of (11) is a convex combination of \(E\) and \(m_i\), so it remains inside the original cell hull. Equation (5) and \(\|u(t)\|_2\le1\) keep the translated support inside the required cone and above the gap lower bound.

Before the translations, each original ordered unit cell still has total mass one and remains in its hull. Its row CDF discrepancy from \(\nu\) is therefore at most one. The translations are uniformly bounded by \(s_*r\). Consequently,

$$
\nu_t([0,E]\times\mathbb Z)
\le
\nu([0,E+s_*r]\times\mathbb Z)
+2(E+s_*r)+1.
\tag{26}
$$

This proves local finiteness and a common positive-temperature bound. Applying that bound at half a given temperature proves uniform thermal tail tightness. No uniform upper bound on the original cell widths is needed.

The physical Taylor identities in (25), together with these thermal bounds, imply exact \(S\)-invariance by analytic uniqueness. Integer spin gives \(T\)-invariance. The endpoint (13) is therefore an admissible integral spectrum with the original canonical vacuum.

## Every future Schur velocity

The construction directly controls the actual future linear corrections. Fix any finite independent physical feature list \(\Psi\), including any desired angular orders. At time \(t\), let

$$
\begin{aligned}
A_{\Psi,t,i}
&=s_i\int \Psi'(Y_i(t,E),J_i)\,d\mu_i(E),\\
b_{\Psi,t}
&=\sum_i\int Z_i\,\Psi'(Y_i(t,E),J_i)\,d\mu_i(E).
\end{aligned}
\tag{27}
$$

The velocity \(u'(t)\) solves \(A_{\Psi,t}u'(t)=b_{\Psi,t}\). Its minimum squared cost obeys

$$
\boxed{
b_{\Psi,t}^{\mathsf T}
(A_{\Psi,t}A_{\Psi,t}^{\mathsf T})^{-1}
b_{\Psi,t}
\le4K L^2(1-t)^2V^2.
}
\tag{28}
$$

The Gram is positive because \(A_t(u)\) is onto the complete physical source space. Applying the exact block Schur identity to any old/new decomposition of \(\Psi\) gives the same bound on the sum of its actual old cost and actual new innovation cost.

The right side is independent of the number and angular order of the selected features. The source in (28) is the actual collapse velocity of the positive measure at that time, and the Gram is the averaged derivative Gram of that same measure. At \(t=1\) the measures have collapsed to atoms and this becomes their actual derivative sampling chart. Thus the all-order comparison is part of the coupled construction, not a bound imposed afterward on independent rounding noise.

## An actual density bound for total variance

The following elementary estimate converts an ordinary density lower bound into the quantity in (8).

Suppose the actual measure contains ordinary row densities satisfying

$$
\rho_J(E)\ge \rho_0(E)
\quad\text{for }E\ge\max\{g,|J|\},
\tag{29}
$$

where \(\rho_0\) is increasing and \(\rho_0(g)\ge1\). Additional atoms are permitted. Every nontrivial unit-cell width \(h_i=r_i-\ell_i\) satisfies
\(h_i\le1/\rho_0(\ell_i)\le1\), and \(v_i\le h_i^2/4\). Since the hull interiors on a row are disjoint,

$$
\begin{aligned}
V
&\le\frac14\sum_i h_i^2\\
&\le\frac14
\sum_J\int_{\max(g,|J|)}^\infty
\frac{dE}{\rho_0(\max\{g,E-1\})}\\
&\le\frac14\int_g^\infty
\frac{2E+1}{\rho_0(\max\{g,E-1\})}\,dE.
\end{aligned}
\tag{30}
$$

For the second line, on a cell hull \(h_i\le1/\rho_0(\ell_i)\), and \(\ell_i\ge\max\{g,E-1\}\). Zero-width cells contribute nothing. This bound depends on the actual cell widths and a lower density; no upper density or control of individual atomic multiplicities is needed.

## A proportional-gap conditional theorem

Let \(A=(c-1)/12\to\infty\), \(g=\kappa A\), and fix \(q>0\). Assume there is a family of actual positive exactly canonical modular primary measures \(\nu_A\), with gap at least \(g\), whose ordinary densities satisfy

$$
\boxed{
\rho_{A,J}(E)
\ge A^{-p}(1+E)^{-p}
\exp\!\left[
q\sqrt A\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)
\right]
}
\tag{31}
$$

for every integer row and every \(E>\max\{g,|J|\}\), for a fixed \(p\). The onset at \(g\), uniformity in spin, and canonical vacuum are explicit parts of this hypothesis.

Since \(\sqrt{E+J}+\sqrt{E-J}\ge\sqrt{2E}\), equation (30) gives

$$
V_A\le
\exp\!\left[-q\sqrt{2\kappa}\,A+o(A)\right].
\tag{32}
$$

Indeed, use
\(\rho_0(E)=A^{-p}(1+E)^{-p}e^{q\sqrt{2AE}}\), which is increasing on \(E\ge g\) for sufficiently large \(A\). Changing \(E\) to \(E-1\) costs only a bounded exponential factor there; the remaining Laplace integral has a polynomial prefactor.

Choose

$$
0<2\pi\theta<q
\tag{33}
$$

and use the anisotropic Hilbert norm

$$
\|f\|_W^2
=\sum_J\int_{|J|}^\infty
(1+E)^s
e^{2\pi\theta\sqrt A(\sqrt{E+J}+\sqrt{E-J})}
|\partial_Ef(E,J)|^2\,dE,
\qquad s\ge8.
\tag{34}
$$

Its curvature constant \(L\) in (4) is bounded independently of \(A\), by the accepted differentiated reproducer.

The actual unit-cell centroids supply the discrete frame required in Theorem 1. Here are the details connecting the density to those nodes. On the shaped exterior of \(\Omega_{\kappa A}\), partition rows into macro-cells of width

$$
h(E)=e^{-u\sqrt{AE}},
\qquad
0<u<\frac{q-2\pi\theta}{\sqrt2}.
\tag{35}
$$

Use a fixed number of separated subclusters in the upper half of each macro-cell. At most two original unit cells are cut by a subcluster's endpoints. All whole cells inside it have centroids there and left endpoints a fixed fraction of \(h\) above the relevant gap and spin boundaries. Their raw scales from (5) are therefore at least a fixed multiple of \(h\).

The available squared movement capacity is at least \(c\rho_{\min}h^3\). Relative to the norm weight integrated over the macro-cell, its leading reserve is

$$
\frac{\rho_{\min}h^2}{W_J(E)}
\ge\operatorname{poly}(A,E)^{-1}
\exp\!\left[
\bigl((q-2\pi\theta)\sqrt2-2u\bigr)\sqrt{AE}
\right].
\tag{36}
$$

It tends to infinity uniformly from the proportional onset. Normalize only the usable squared scales downward so that each subcluster has its prescribed share of the weight integral. This gives \(s_i\) satisfying (5), with a bounded upper observation operator. These are actual original unit cells and their centroids, rather than freely assigned nodes.

The fixed-order interpolation theorem of [source comparison](source-frame.md) then gives

$$
K_A\le
\exp\!\left[(k(\kappa,\theta)+o(1))A\right],
\qquad
k(\kappa,\theta)
=4\pi\sqrt\kappa
\left(\sqrt{4\kappa+\theta^2}-\theta\right).
\tag{37}
$$

Its interpolation order is fixed after \(\kappa,\theta,u\) are fixed, and does not restrict physical derivative or angular order.

If

$$
\boxed{
k(\kappa,\theta)<q\sqrt{2\kappa},
}
\tag{38}
$$

then \(K_AV_A\to0\) exponentially. Since \(M_A\le s_*^2V_A\) and \(s_*\le1/4\), both conditions in (10) hold for sufficiently large \(A\). Theorem 1 therefore produces an exactly canonical integral spectrum with the same gap lower bound \(\kappa A\). Its scaled movement satisfies

$$
\|u_A(1)\|_2
\le
\exp\!\left[
-\left(q\sqrt{2\kappa}-\frac12k(\kappa,\theta)\right)A
+o(A)
\right].
\tag{39}
$$

This is an all-angular result conditional on (31).

If the density hypothesis is available for every fixed \(q<2\pi\), one can take \(q\uparrow2\pi\) and \(\theta\uparrow1\). In that limit (38) becomes

$$
4\pi\sqrt\kappa
\left(\sqrt{4\kappa+\theta^2}-\theta\right)
<2\pi\sqrt{2\kappa}
\quad\Longleftrightarrow\quad
\kappa<\frac{1+2\sqrt2\,\theta}{8}.
\tag{40}
$$

Thus every fixed
\(\kappa<(1+2\sqrt2)/8\) is covered, provided an actual canonical density with the stated uniform onset exists. The corresponding conversion from shifted gap to the primary-gap ratio is \((1+\kappa)/12\); no existence assertion at that ratio is made here.

## Remaining input

The mechanism is constructive once the actual variance and derivative-frame inequalities are supplied. It collapses all original unit cells together, keeps modularity exact along a positive path, and bounds all future Schur velocities in the same changing chart. It does not require an independent rounding source to fall inside a later correction ball.

The general discrete real input need not have a finite unweighted total cell variance, and the available positive smoothing changes the polar vacuum. An eventual density at each fixed charge also does not imply the uniform proportional onset in (31). Constructing a positive canonical initializer with that onset, or verifying the abstract variance-frame conditions directly for a suitably correlated actual-cell design, remains unresolved. Accordingly, this conditional theorem does not determine \(\gamma_{\mathbb Z}\).
