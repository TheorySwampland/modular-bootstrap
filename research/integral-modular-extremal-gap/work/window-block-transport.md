# A growing block of window responses

A rank-two Bessel differential system gives one rational transport for
linearly many interior Taylor coefficients. The construction uses
\(m=\lfloor .227a\rfloor\) Padé poles and
\(K=\lfloor10^{-4}a\rfloor\) additional turning-point factors.
Its whole-interval box margin exceeds \(0.00037\).

The high Taylor coefficients are used only on the physical source and
target. They are not asserted to be high derivatives of a genuine
Hilbert-space window. Summing them controls the actual compressed
windows throughout every shrinking macroscopic neighborhood of the
original scale. More precisely, for every \(\delta_a>0\) with
\(\delta_a\to0\), the same actual compensator satisfies

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\sup_{\beta-\delta_a\le\gamma\le\beta}
\frac{|\langle G_\gamma,h^{\mathrm B}\rangle|}
     {\sqrt{Q(G_\gamma)}}
\le 7.53921761558\ldots
<4\pi\sqrt\beta .
}
\tag{1}
$$

Here \(G_\gamma=\mathbf1_{\Omega_{\beta a}}V_{\gamma a}\), and
\(h^{\mathrm B}=\mathbf1_{\Omega_{\beta a}}R\nu^{\mathrm B}\)
contains the complete MWK clearing source, the unit atom, and the new
transport. The scalar source cutoff is retained in the actual source
and estimated in the complete augmented norm.

Equation (1) concerns every individual window in the displayed
continuum. It does not give a bound for growing signed combinations
divided by their exact energy norm. That remaining Gram estimate and
the threshold anchor are stated explicitly below.

The [entry](../ENTRY.md) was read in full. The inputs are the exact
[positive resolvent](resolvent-orthogonality.md), the
[Padé square-error bound](pade-error-rate.md), the actual
[denominator potential](pade-root-potential.md), and the sharp
[derivative-window energy](derivative-window-energy.md). No numerical
scan or approximation of the spectral measure is used.

## Fixed geometry and differential system

Keep

$$
\begin{gathered}
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
s=\frac{23}{100},\qquad z=\frac7{25},\\
c=\frac{51}{200},\qquad d=\frac1{40},\qquad
\xi(x)=\frac{x-c}{d},\qquad p_0=\frac{21}{5},\\
B=\beta a,\qquad \Lambda=4\pi B,\qquad
t=\frac EB-1,\qquad w=\Lambda^2t .
\end{gathered}
\tag{2}
$$

The variables \(t\) and \(\xi\) are affine functions of one another.
Use the exact polynomials from the positive-resolvent note:

$$
\begin{aligned}
\alpha(\Lambda)
&=\frac{I_{33}(\Lambda)-I_{34}(\Lambda)}
        {I_{32}(\Lambda)-I_{33}(\Lambda)},\\
A(t,\Lambda)&=1-\alpha t^{33},\\
N(t,\Lambda)&=\alpha-t^{33}-66\alpha\Lambda^{-1}t^{32},\\
\mathcal P_\Lambda(t)
&=(t-1)H_\Lambda(t)-\frac{2t}{\Lambda}K_\Lambda(t).
\end{aligned}
\tag{3}
$$

Thus \(\deg\mathcal P_\Lambda\le68\), and its coefficients are
bounded as \(\Lambda\to\infty\). Put

$$
d_{33}(\Lambda)=I_{33}(\Lambda)-I_{34}(\Lambda),\qquad
C(\Lambda)=\frac{\Lambda^{33}}{d_{33}(\Lambda)},\qquad
Z=\begin{pmatrix}j_{33}(w)\\ \Lambda j_{34}(w)\end{pmatrix}.
\tag{4}
$$

The entire interior window is exactly

$$
\widetilde v_B(E)=C(\Lambda)U_0(t,\Lambda)Z,
\qquad U_0=(-N,A).
\tag{5}
$$

At fixed physical \(E\), one has
\(\partial_\Lambda t=-(t+1)/\Lambda\) and
\(\partial_\Lambda w=\Lambda(t-1)\). The Bessel identities
\(j_{33}'=-j_{34}/2\) and
\(j_{34}'=j_{33}/(2w)-34j_{34}/w\) therefore give

$$
\partial_\Lambda Z=\mathsf M(t,\Lambda)Z,\qquad
\mathsf M=
\begin{pmatrix}
0&-(t-1)/2\\[2pt]
(t-1)/(2t)&(34/t-33)/\Lambda
\end{pmatrix}.
\tag{6}
$$

Let

$$
\mathscr L
=\partial_\Lambda\big|_t-\frac{t+1}{\Lambda}\partial_t,
\qquad c_\Lambda=\frac{C'(\Lambda)}{C(\Lambda)} .
\tag{7}
$$

Define row vectors recursively by

$$
U_{k+1}=\mathscr L U_k+c_\Lambda U_k+U_k\mathsf M .
\tag{8}
$$

Then, with \(E\) fixed,

$$
\partial_\Lambda^k\widetilde v_B(E)=C(\Lambda)U_kZ.
\tag{9}
$$

Every coefficient of \(U_k\) is rational in \(t\), with its only
possible \(t\)-pole at zero. More precisely,

$$
T_k(t,\Lambda):=t^kU_k(t,\Lambda)
\quad\hbox{is polynomial in \(t\),}\qquad
\deg T_k\le33+2k .
\tag{10}
$$

The proof is induction in (8). Differentiating \(t^{-k}\) introduces
one extra \(t^{-1}\); multiplication by the matrix in (6) also
introduces at most one. After multiplying by \(t^{k+1}\), the
polynomial degree increases by at most two. No bound uniform in \(k\)
on the individual coefficients is inferred from (10); the analytic
bound needed below is proved separately.

## One common determinant

Direct substitution of (3), (6), and (8) gives

$$
\boxed{
\det(U_0,U_1)
=-\frac{\mathcal P_\Lambda(t)}{2t}.
}
\tag{11}
$$

The scalar \(c_\Lambda U_0\) makes no contribution to this
determinant. For example, the coefficient row
\(V_E\) defined by \(\partial_E\widetilde v_B=C V_EZ\) is

$$
\begin{aligned}
V_E&=
\left(
-\frac{4\pi N_t}{\Lambda}+\frac{2\pi A}{t},\,
\frac{4\pi A_t}{\Lambda}+2\pi N-\frac{136\pi A}{\Lambda t}
\right),\\
\det(U_0,V_E)&=-\frac{2\pi H_\Lambda(t)}t .
\end{aligned}
\tag{12}
$$

The fixed-\(E\) parameter calculation gives (11), with the same
zero-velocity polynomial \(\mathcal P_\Lambda\).

Where the common determinant is nonzero, write

$$
\begin{aligned}
U_k&=a_kU_0+b_kU_1,\\
b_k&=-\frac{2t\,\det(U_0,U_k)}{\mathcal P_\Lambda(t)},\\
a_k&=-\frac{2t\,\det(U_k,U_1)}{\mathcal P_\Lambda(t)}.
\end{aligned}
\tag{13}
$$

For the fixed-denominator derivative ratios

$$
r_k(E)=
\frac{\partial_\Lambda^k\widetilde v_B(E)}
     {\widetilde v_B(E)},
\tag{14}
$$

this gives the exact identity

$$
\boxed{r_k=a_k+b_kr_1.}
\tag{15}
$$

In particular \(a_0=1,b_0=0,a_1=0,b_1=1\).
All orders therefore use the same finite-degree determinant
\(\mathcal P_\Lambda\), together with turning-point powers.
Their poles at simple zeros of the fixed window remain simple.

For later use, \(\mathcal P_\Lambda\) is uniformly nonzero on every
fixed compact subinterval of \(-1<t<0\). Its coefficientwise limit is

$$
\mathcal P_0(t)=(t-1)H_0(t),\qquad
H_0(t)=(1-\alpha_0t^{33})^2
       +t(\alpha_0-t^{33})^2,\qquad
\alpha_0=\frac{67}{65}.
\tag{16}
$$

For \(t=-u^2\), \(0<u<1\), the potentially smaller factor of
\(H_0\) is

$$
1-u^{67}-\alpha_0(u-u^{66})>0.
\tag{17}
$$

Indeed, for \(u=e^{-v}\),

$$
\frac{1-u^{67}}{u-u^{66}}
=\frac{\sinh(67v/2)}{\sinh(65v/2)}
>\frac{67}{65}.
\tag{18}
$$

The other factor is positive. Thus \(H_0>0\) on \((-1,0)\);
coefficientwise convergence proves the asserted separation.

## Exact growing transport block

Use the same actual positive resolvent \(F_a\), monic denominator
\(Q_{m,a}\), numerator \(A_{m,a}\), and exceptional polynomial
\(L_a\) as in the Padé construction. Write \(k_a=\deg L_a\le68\).
Its exact logarithmic derivative decomposition is

$$
4\pi a\,r_1
=C_a+\frac{J_a}{L_a}+(q_a-\xi)F_a,
\qquad \deg J_a\le k_a-1.
\tag{19}
$$

The weighted Padé error \(Q_{m,a}F_a-A_{m,a}\) is orthogonal to
all degree-\(2m\) polynomials for
\(\varpi_a(\xi)\,d\xi=L_a(\xi)(q_a-\xi)\,d\xi\).

Take

$$
\lambda_0=\frac{227}{1000},\qquad
\rho=\frac1{10000},\qquad
m=\lfloor\lambda_0a\rfloor,\qquad
K=\lfloor\rho a\rfloor,
\tag{20}
$$

and define, up to an irrelevant nonzero constant factor,

$$
\boxed{
D_a(\xi)=L_a(\xi)\,
\mathcal P_\Lambda(t(\xi))\,t(\xi)^K Q_{m,a}(\xi),
\qquad
n=m+k_a+2K+68.
}
\tag{21}
$$

For all large \(a\),

$$
m\ge4K+k_a+135.
\tag{22}
$$

Equations (10), (13), and (19) show, for every \(0\le k\le K\),
that \(D_ar_k\) is a polynomial of degree at most \(n\), plus

$$
\varpi_a S_k Q_{m,a}F_a,\qquad
S_k=
\frac{\mathcal P_\Lambda t^K b_k}{4\pi a},
\qquad \deg S_k\le K+k+67\le2K+67.
\tag{23}
$$

Here “polynomial plus” refers to the rational terms in (19);
the displayed \(F_a\) term is retained separately. Replacing
\(Q_{m,a}F_a\) by \(A_{m,a}\) also gives a polynomial of degree
at most \(n\). Moreover \(n+\deg S_k\le2m\) by (22).
Ordinary Legendre projection therefore removes exactly the error
\(\varpi_a S_k(Q_{m,a}F_a-A_{m,a})\).
Consequently,

$$
\boxed{
r_k-\frac{\Pi_n(D_ar_k)}{D_a}
=
\frac{b_k}{4\pi a}\,\mathcal E_a,\qquad
\mathcal E_a=(q_a-\xi)
\left(F_a-\frac{A_{m,a}}{Q_{m,a}}\right),
\quad 0\le k\le K.
}
\tag{24}
$$

This is an exact linear-size block identity for the actual discrete
Padé approximant. It has no spectral truncation or entire remainder.
The degree cost is explicit: one turning-point factor per Taylor
order and two projection degrees per order, in addition to fixed
degrees.

The physical seed of order 32 is only finitely smooth at its moving
edge. High derivatives of that global seed eventually contain
distributions. Equation (24) is deliberately an identity for its
entire interior formula on source and target. Genuine windows are
recovered by the Taylor argument below, without treating these high
coefficients as Hilbert-space test vectors.

## Actual source and box

Set \(\epsilon_0=10^{-3}\) and keep the complete source

$$
\sigma=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\delta_{(\kappa a,0)},\qquad
\sigma_>=\mathbf1_{E>\epsilon_0a}\sigma .
\tag{25}
$$

The new compensator is

$$
\boxed{
w^{\mathrm B}_J(E)=
\frac{\sqrt{E^2-J^2}}{ad}\,
\frac{D_a(\xi(E/a))}{q_{\beta,J}(E)}
\int_{y>\epsilon_0a}
K_n(\xi(E/a),\xi(y/a))
\frac{q_{\beta,J}(y)}{D_a(\xi(y/a))}\,d\sigma_J(y),
}
\tag{26}
$$

on \(sa<E<za\), and zero elsewhere. Define the full actual source
\(\nu^{\mathrm B}=-\sigma+w^{\mathrm B}d\omega\).
The source in (25) is not replaced by its leading scalar density.

All factors are nonsingular on the integration and target intervals.
Those intervals correspond to fixed compact subsets of \(-1<t<0\),
so (16)–(18) apply to \(\mathcal P_\Lambda\).
The original factors of \(L_a\) and \(Q_{m,a}\) remain separated
from them. The actual \(q_{\beta,J}\) is positive there for all
sufficiently large \(a\).

The finite new determinant factor has zero exponential cost.
The extra turning factors have the source-to-left-target gain

$$
\frac Ka\log\frac{|t(\kappa)|}{|t(s)|}
\longrightarrow
\rho\log\frac{\beta-\kappa}{\beta-s}
=\rho\log\frac{21}{13}.
\tag{27}
$$

The projection degree has increased from \(m+O(1)\) to
\(m+2K+O(1)\). The same source monotonicity and target concavity
argument as in the root-potential note applies.
For example, the positive target curvature is at most

$$
\frac{\lambda_0}{d^2(p_0-1)^2}
+\frac{\rho}{(\beta-z)^2}
<35.5+.016<43,
\tag{28}
$$

whereas \(\Phi''<-43\). The turning-factor contribution also
reinforces the choice of the left target endpoint. On the source,
its derivative has the favorable sign, while
\((\lambda_0+2\rho)|g'|<2.3<7\pi/3<\Phi'\).
Thus the box margin is at least

$$
\begin{aligned}
\eta_{\mathrm B}
&\ge \eta_{\mathrm P}
-\rho\left[2g(\kappa)-\log(21/13)\right]\\
&>.0008-2(.0001)(2.114)
=.0003772>.00037.
\end{aligned}
\tag{29}
$$

This proves
\(|w^{\mathrm B}|\le\operatorname{poly}(a)
e^{-\eta_{\mathrm B}a}H_a\) on the full target.

The omitted low block is still present in \(\nu^{\mathrm B}\).
Choose the shaped column constant \(q=4\pi+10^{-6}\) and its
normalized anchor once before taking \(a\to\infty\).
The actual all-spin column bound and source entropy give

$$
\limsup\frac1a\log
\mathcal E_{\mathrm{aug}}
  (\mathbf1_{E\le\epsilon_0a}\sigma)
\le 4\pi\sqrt{\epsilon_0}+q\beta
<5<4\pi\sqrt\beta .
\tag{30}
$$

The unit atom is above this cutoff. The constant six-anchor term
has the still smaller rate \(q\beta<4.524\).
This is a complete augmented-norm bound, not only a window pairing.

## Uniform analytic coefficient bound

Fix the compact source and target set
\(\epsilon_0\le E/a\le\kappa\) or \(s\le E/a\le z\).
There is \(r>0\), independent of \(a,E\), such that the balanced
system (6), its prefactor, and \(U_0\) are holomorphic for

$$
|\Lambda'-\Lambda|\le ra,
\tag{31}
$$

and the generator and logarithmic prefactor derivative are bounded
there by a fixed constant. Choose \(r\) small enough that
\(\Lambda'/(4\pi a)\) stays in a fixed complex neighborhood of
\(\beta\), separated from zero and all source/target energies.
Then \(t'\) stays separated from zero and \(-1\).
The fixed-order asymptotic for \(I_\nu\), uniformly in a sector
about the positive real axis, gives

$$
d_{33}(\Lambda')
=\frac{67\,e^{\Lambda'}}
       {2\sqrt{2\pi}\,(\Lambda')^{3/2}}
\bigl(1+O(a^{-1})\bigr).
\tag{32}
$$

In particular this denominator is nonzero in (31), and its
logarithmic derivative is bounded.
The same holds for \(d_{32}\).
These fixed-order complex-sector estimates are
[DLMF §10.40(i), (iii)](https://dlmf.nist.gov/10.40);
no order grows in this analytic argument.

Let \(U(\Delta;\Lambda,E)\) be the coefficient row at \(\Lambda+\Delta\),
expressed in the original basis \(Z(\Lambda,E)\), including the
ratio of prefactors. The fundamental-matrix equation (6) gives

$$
U(\Delta;\Lambda,E)
=\sum_{k\ge0}\frac{\Delta^k}{k!}U_k,\qquad
|U(\Delta;\Lambda,E)|\le C e^{C|\Delta|}
\quad(|\Delta|\le ra).
\tag{33}
$$

The determinant in (11) is bounded away from zero on the compact
physical set, so the corresponding coefficient functions

$$
U(\Delta)=a(\Delta)U_0+b(\Delta)U_1,\qquad
b(\Delta)=\sum_{k\ge0}\frac{\Delta^k}{k!}b_k
\tag{34}
$$

obey the same bound, with changed constants.
Also \(r_1\) is uniformly bounded on these real source and target
intervals by the differentiated interior Bessel asymptotic.
Consequently

$$
R(\Delta,E):=
\frac{\widetilde v_{(\Lambda+\Delta)/(4\pi)}(E)}
     {\widetilde v_B(E)}
=a(\Delta)+b(\Delta)r_1(E)
\tag{35}
$$

is bounded by \(Ce^{C|\Delta|}\) on (31), uniformly in the physical
source and target points.

Let \(s_a=o(a)\), with \(s_a\ge0\). Cauchy on a circle of radius
\(2s_a+1\) in (33)–(34) gives

$$
\sup_{|\Delta|\le s_a}
\left|\sum_{k=0}^{K}\frac{\Delta^k}{k!}b_k(E)\right|
\le C e^{C(s_a+1)}
=e^{o(a)}.
\tag{36}
$$

Cauchy on the larger circle \(|\Delta|=ra\) gives the Taylor remainder

$$
\begin{aligned}
\sup_{|\Delta|\le s_a}
\left|R(\Delta,E)-\sum_{k=0}^K\frac{\Delta^k}{k!}r_k(E)\right|
&\le
Ce^{Cra}
\frac{(s_a/(ra))^{K+1}}{1-s_a/(ra)}\\
&=\exp[-a\,\omega_a],\qquad \omega_a\longrightarrow+\infty .
\end{aligned}
\tag{37}
$$

When \(s_a=0\), the remainder is zero. The last conclusion follows
from \(K/a\to\rho>0\) and \(s_a/a\to0\).
Thus the remainder is superexponentially small even when the
physical parameter neighborhood grows without bound, provided
its width is \(o(a)\).

## Whole-source window estimate

Take \(s_a=4\pi a\delta_a=o(a)\), so
\(\Delta=4\pi a(\gamma-\beta)\) lies in \([-s_a,0]\).
Every source and target point remains below \(\gamma a\) eventually;
there the entire interior formula in (35) equals the physical
window ratio.

Apply the exact block identity (24) term by term to the Taylor
polynomial in (37). Its projection residual is

$$
\frac{\mathcal E_a(E)}{4\pi a}
\sum_{k=0}^{K}\frac{\Delta^k}{k!}b_k(E).
\tag{38}
$$

By (36) this is at most \(e^{o(a)}|\mathcal E_a(E)|\),
uniformly throughout the source and the chosen parameter range.
The complete source estimate from the Padé error note gives

$$
\sum_J\int_{E>\epsilon_0a}
|v_B(E)\mathcal E_a(E)|\,d|\sigma_J|(E)
\le
\exp\left[
\bigl(\Phi(\kappa)-2\lambda_0g_*+o(1)\bigr)a
\right].
\tag{39}
$$

It includes every leading spinning row, the full MWK remainder,
and the prescribed scalar atom. No positivity of the Taylor
combination is required for this upper bound.

For the remainder (37), the Legendre kernel costs only
\(\operatorname{poly}(a)e^{ng(x)}\) on the source.
Moreover each right-hand root of \(Q_{m,a}\), and each turning
factor, has target/source modulus ratio at most one.
The remaining finite factor ratio is bounded.
Thus projection and full-source integration multiply (37) by at
most \(e^{Ca}\), which remains superexponentially small.

The actual-to-raw replacement for (26) is uniform in
\(\gamma\in[\beta-\delta_a,\beta]\).
The same complete replacement calculation as in the Padé note
has rate at most

$$
\Phi(\kappa)+(\lambda_0+2\rho)g(\kappa)-f_\beta(z)
<6.68<4\pi\sqrt\beta .
\tag{40}
$$

The varying window ratio changes this rate by \(o(1)\).
All used row-coupling corrections are bounded by the actual source
variation; they are not omitted.
Equations (30), (38)–(40) therefore yield

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\sup_{\beta-\delta_a\le\gamma\le\beta}
e^{4\pi\beta a}|\langle G_\gamma,h^{\mathrm B}\rangle|
\le R_0-2\lambda_0g_*
=7.53921761558\ldots .
}
\tag{41}
$$

The same estimate holds for the first genuine derivative
\(\dot G_\beta\), using \(b_1=1\) in (24).
For any fixed span of genuine derivatives of order at most eight,
the pairing with each basis vector obeys the same rate: its fixed
\(b_k\) is bounded on the source, and differentiated row-coupling
errors cost only polynomial factors.
The fixed-span energy comparison in the companion note then gives
this upper rate uniformly on that span's actual unit-energy sphere.
Its dimension is fixed in this last assertion.

## Actual normalization and remaining Gram problem

The sharp inverse upper rate proved in
[derivative-window-energy.md](derivative-window-energy.md) implies

$$
Q(G_\gamma)\ge
\frac{\|G_\gamma\|^2}{\|P_{\beta a}^{-1}\|}.
\tag{42}
$$

For \(\gamma\in[\beta-\delta_a,\beta]\), the usual positive
interior asymptotic on a fixed fraction \(E=t\beta a\), in one
nonzero spin row, is uniform in \(\gamma\). First let \(a\to\infty\)
at fixed \(t>0\), then let \(t\downarrow0\).
Exactly as in the derivative-energy proof, this gives
\(\inf_\gamma\|G_\gamma\|\ge e^{-o(a)}\) on the displayed range.
The inherited discarded-tail upper bound is uniform in
\(\gamma\) and gives \(Q(G_\gamma)\le
\operatorname{poly}(a)e^{-8\pi\gamma a}\).
Hence

$$
\boxed{
Q(G_\gamma)=e^{-8\pi\beta a+o(a)}
\quad\hbox{uniformly for }
\beta-\delta_a\le\gamma\le\beta .
}
\tag{43}
$$

Combining (41) and (43) proves (1).
This time the normalization is the exact actual energy norm.

For a growing list of windows in this range, put

$$
\mathsf G_a=(Q(G_{\gamma_i},G_{\gamma_j}))_{i,j},
\qquad
\mathbf I_a=(\langle G_{\gamma_i},h^{\mathrm B}\rangle)_i .
\tag{44}
$$

The exact inverse norm restricted to their span is

$$
\boxed{
\sup_{c^*\mathsf G_ac>0}
\frac{|c^*\mathbf I_a|}{\sqrt{c^*\mathsf G_ac}}
=
\sqrt{\mathbf I_a^*\mathsf G_a^\dagger\mathbf I_a}.
}
\tag{45}
$$

The pairing vanishes on the kernel, so the pseudoinverse formula
also covers dependent lists. Neither the diagonal estimates (43)
nor the coefficient bound (36) controls (45).
A proof must retain the actual small eigenvalues and the
correlation of \(\mathbf I_a\) with their eigenvectors.
Replacing the denominator by a coefficient \(\ell^1\) norm
would not give the required upper bound.

This loss is present even with two coalescing parameters:
their difference tends to zero in the actual energy norm while
the coefficient \(\ell^1\) norm stays equal to two. The pairing
difference has its own correlated cancellation, so this observation
is a conditioning issue, not an obstruction to a successful bound
for the actual source.

There is also a proper angular complement to the window family.
At each fixed \(B\), every \(G_\gamma\) belongs to the closed
subspace

$$
\mathcal R_B=
\{f\in\mathcal H_{\Omega_B}:
  f_J(E)=F(E)\text{ on every active row}\}.
\tag{46}
$$

Closedness follows from the orthogonal projection that averages
the active row values at each energy using their reference-measure
weights. This subspace is proper even within the spin-reflection
invariant sector. For \(B>3\), choose a nonzero smooth \(\chi\)
supported in \(2<E<3\), and put

$$
g_0(E)=E\chi(E),\qquad
g_{\pm1}(E)=-\frac12\sqrt{E^2-1}\,\chi(E),\qquad
g_J=0\quad(|J|\ge2).
\tag{47}
$$

Then \(g\ne0\) and \(\langle g,F\rangle=0\) for every
\(F\in\mathcal R_B\). Since \(P_B\) is positive and invertible,
\(f=P_B^{-1}g\) is a nonzero actual dual vector satisfying

$$
Q(f,G_\gamma)=0
\qquad\hbox{for every window parameter \(\gamma\)}.
\tag{48}
$$

At fixed \(B\), the energy and Hilbert norms are equivalent, so
taking more windows cannot remove this proper complement.
No bound on \(\langle f,h^{\mathrm B}\rangle\) is supplied by the
window estimates. This does not prove that the actual source has
a large component in that complement; it identifies a necessary
additional source estimate or angular family.

The full objective, including its independently normalized
threshold column, remains

$$
\mathcal J_{\beta a}(w^{\mathrm B})
=
\|P_{\beta a}^{-1/2}h^{\mathrm B}\|^2
+Q(\theta)|6-z_{\nu^{\mathrm B}}|^2 .
\tag{49}
$$

The exact uniform projection criterion in
[pade-error-rate.md, equation (47)](pade-error-rate.md)
applies with the new \(D_a,n\) and cutoff.
Ordinary row masses and the scalar square-root moment have not
been restored by this transport. Its weighted moments do not
annihilate the Schur correction or the threshold coordinate.
The fixed anchor in (30) and (49) is retained throughout.

The new result is the explicit admissible growing-block transport,
its exact shared Padé error, and the unit-energy bound (1) for an
entire shrinking macroscopic window neighborhood.
The full initializer, an improved \(\kappa\), and
\(\gamma_{\mathbb Z}\) remain unresolved.
