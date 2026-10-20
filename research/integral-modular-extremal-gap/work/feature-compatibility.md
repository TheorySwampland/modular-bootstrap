# Removing the mass compatibility condition on two fixed rows

For the full near-null eigenfunction extensions together with the threshold feature, derivative independence holds on the two fixed output spin rows $J=0,1$ whenever $C\ge2$. These rows already belong to the original band. The proof in [endpoint reserve](endpoint-reserve.md) strengthens the global and finite-row argument retained below. The endpoint derivatives also admit the uniform bound in [quantitative reservoir](quantitative-reservoir.md), and [finite-window observation](endpoint-gram.md) now supplies a polynomial first Lebesgue-observation radius at integer cutoff. The full actual-input reservoir and cascade estimates remain separate requirements.

Consequently the exact finite integer-design theorem in [augmented reserve](augmented-reserve.md), equation (33), applies to these deflation and threshold moments without a row-mass compatibility condition. Ordinary row masses are not among the moments matched by this corollary; their nearest-integer rounding errors are absorbed in the nonconstant feature targets.

The [entry](../ENTRY.md) was read in full. This proof uses the accepted kernel and finite-measure inverse in [Section 3](../input/paper/sections/03-local-repair.tex) and [Appendix B](../input/paper/appendices/B-inversion-repair.tex). The distribution argument below is derived here and has not received separate independent review. It does not prove convergence of an infinite correction sequence or a new bound on $\gamma_{\mathbb Z}$.

## Statement

Fix $C>0$, $0<\eta<1$, and let $\mathcal D=\mathcal D_{C,\eta}$ be the near-null spectral subspace of $P_C=I+R_C$. For $h\in\mathcal D$, use its analytic representative on each band row and define the exterior feature

$$
F_{h,\alpha;J}(E)=(R[h\,d\omega])_J(E)+\alpha z_{C,J}(E),
\qquad \alpha\in\mathbb R.
\tag{1}
$$

The integral over the source is restricted to $|j|<C$, $|j|<e<C$. The threshold feature on every physical input row is

$$
z_{C,J}(E)=c_J-t\!\left(\mathcal I_C
[(R_{\cdot,J}(\cdot,E))\,d\omega]_{\le C}\right).
\tag{2}
$$

This includes the scalar rank term in $R$. The change of parameter $h=(P_C-I)^{-1}f$ identifies (1) with the usual full extensions of near-null eigenfunctions.

**Theorem.** If $F_{h,\alpha;J}$ is constant in $E$ on every physical integer-spin row, then $h=0$ and $\alpha=0$. There is therefore a finite set of rows $\mathcal J_C$ such that the derivatives of all the features in (1) are linearly independent on $\mathcal J_C$.

**Two-row strengthening for $C\ge2$.** It suffices in the theorem to assume that $F_{h,\alpha;0}$ and $F_{h,\alpha;1}$ are constant on their respective physical rows. Thus one may take $\mathcal J_C=\{0,1\}$, independently of $C$, $\eta$, and the feature dimension. By analyticity the same conclusion follows from constancy on any nonempty open interval of each row. The proof is [endpoint reserve](endpoint-reserve.md): the separated $m=1$ upper frequencies recover the symmetric source combinations on row zero and the antisymmetric combinations on row one. The general proof below also covers $0<C<2$; there it selects a finite row set without a bound on its size.

## Threshold identity on a bounded function space

Write $z$ for the restriction of $z_C$ to the band. The bounded functional $t\mathcal I_C$ on finite measures is represented pointwise by $z$:

$$
t(\mathcal I_C\sigma)=\int z\,d\sigma
\qquad(\sigma\in\mathcal M_C).
\tag{3}
$$

This follows first for atoms from the inverse formula and then for finite measures by the integrable kernel bounds and Fubini. In particular, $z$ is bounded on the band. Applying (3) to the finite measure appearing in (2) gives, on every physical output row,

$$
\boxed{\qquad z_{C,J}(E)=c_J-(R[z\,d\omega])_J(E).\qquad}
\tag{4}
$$

Although $z\,d\omega$ need not have finite total variation in the scalar row, the right side converges: the kernel supplies a factor $\sqrt e$, integrable against a bounded function times $de/e$. No boundedness of $t$ on $\mathcal H_C$ is assumed.

The kernel also gives

$$
z_0(e)=-1+O(\sqrt e),\qquad
h_0(e)=O(\sqrt e),\qquad e\downarrow0.
\tag{5}
$$

More precisely, each function is analytic in $e$ plus a constant multiple of $\sqrt e$ in the scalar row, and is analytic in $e$ at every nonzero spin edge and at the upper cutoff. For $h\in\mathcal D$, use the bounded inverse of $R_C=P_C-I$ on $\mathcal D$ to obtain this regular representative.

If (1) is row-constant, set

$$
w=h-\alpha z
\tag{6}
$$

inside the original band and zero outside it. Then (4) implies that $Rw$ is constant in energy on every output row. Moreover,

$$
w_0(e)=\alpha+O(\sqrt e).
\tag{7}
$$

It remains to show that such a compactly supported $w$ must vanish.

## Kernel differential identity

For a fixed row define

$$
D_J=(E^2-J^2)\partial_E^2+E\partial_E
=\left(\sqrt{E^2-J^2}\,\partial_E\right)^2.
\tag{8}
$$

The actual kernel satisfies

$$
D_J^{\mathrm{out}}R_{J,j}(E,e)
=D_j^{\mathrm{in}}R_{J,j}(E,e).
\tag{9}
$$

Here is a direct check. In one denominator summand put $k=2\pi/m$ and

$$
x=k\sqrt{(E+J)(e+j)},\qquad
u=k\sqrt{(E-J)(e-j)}.
$$

Differentiation gives

$$
\begin{aligned}
D_J^E(\cos x\cos u)
={}&-\frac{x\sin x\cos u+u\cos x\sin u}{4}\\
&-\frac{k^2}{2}(Ee-Jj)\cos x\cos u
+\frac{xu}{2}\sin x\sin u.
\end{aligned}
\tag{10}
$$

Every term is invariant under $(E,J)\leftrightarrow(e,j)$. The subtracted constant and the continued arithmetic constant are annihilated by both differential operators. For the added scalar rank term, $D_0\sqrt E=\sqrt E/4$, so (9) holds there as well. The differentiated denominator sums converge normally on compact energy sets, with the same summable quadratic denominator decay. This proves (9) for the full kernel.

## A finite distribution obtained from the source

Define a compactly supported distribution $\sigma$ row by row through

$$
\langle\sigma_j,\psi\rangle
=\int_{|j|}^{C}w_j(e)D_j\psi(e)\,d\omega_j(e).
\tag{11}
$$

For the scalar row, $D_0\psi(e)=O(e)$ for a smooth test function at zero, so (7) makes (11) convergent. For nonzero rows, $d\omega_j$ is integrable at the spin edge.

Let $p_j(e)=\sqrt{e^2-j^2}$. Integration by parts yields the explicit distribution

$$
\sigma_j=(D_jw_j)\mathbf1_{(|j|,C)}d\omega_j
-p_j(C)w'_j(C)\delta_C
-p_j(C)w_j(C)\delta'_C.
\tag{12}
$$

There is no lower-edge term. At a nonzero edge, $w_j,w'_j$ are bounded and $p_j\to0$. At the scalar origin, $w_0=\alpha+b\sqrt e+O(e)$, so both $ew'_0$ and $ew_0\psi'$ tend to zero. The scalar interior density is finite because $D_0w_0=O(\sqrt e)$. Thus (12) consists of a finite signed measure with no origin atom and finitely many first derivatives of atoms at positive interior input energies $e=C>|j|$.

Since $D_j1=0$, its threshold coefficient vanishes exactly:

$$
t(\sigma)=\sum_jc_j\langle\sigma_j,1\rangle=0.
\tag{13}
$$

For fixed physical output $(E,J)$, use (9) in (11). The scalar input bound is integrable, including after the indicated derivatives. Although the rank term of this test is proportional to $\sqrt e$ and is not smooth at zero, the same integration by parts remains valid: $w_0e\,\partial_eR=O(\sqrt e)$ and $ew'_0R=O(e)$ at that endpoint. Thus (11) extends to this particular test and gives

$$
(R\sigma)_J(E)
=\sum_j\int_{|j|}^{C}w_j(e)D_j^eR_{J,j}(E,e)\,d\omega_j(e)
=D_J^E(Rw)_J(E)=0.
\tag{14}
$$

The last equality uses the hypothesized constancy of $Rw$ on all output rows.

The canonical modular-completion formula extends to (12) without completing the nonfinite measure $w\,d\omega$. Apply the accepted formula to its finite-measure part. For each cutoff $\delta'_C$, differentiate the completed unit-seed formula with respect to its input energy. The input point lies strictly above its spin edge, and the seed and induced kernel are analytic there. Local uniform thermal bounds justify this derivative and preserve modularity. The threshold derivative is zero because $c_j$ is independent of input energy. Therefore

$$
\mu_{\mathscr C[\sigma]}
=\sigma+(R\sigma)d\omega+t(\sigma)\delta_{(0,0)}
=\sigma
\tag{15}
$$

as a compact spectral distribution. This step uses only ordinary finite-measure completions and their finitely many parameter derivatives.

## Compact spectral distributions cannot be modular

For a compactly supported finite-order spectral distribution $\sigma$, its two-temperature transform

$$
Z(p,q)=\sum_j\left\langle\sigma_j(e),
e^{-\pi p(e+j)-\pi q(e-j)}\right\rangle
\tag{16}
$$

is entire in both variables. If $\sqrt y\,Z(y-ix,y+ix)$ is modular invariant, analytic continuation of its $S$ identity gives

$$
Z(p,q)=(pq)^{-1/2}Z(1/p,1/q)
\qquad(\operatorname{Re}p,\operatorname{Re}q>0),
\tag{17}
$$

with the branch positive for positive $p,q$. The continuation follows by holomorphic uniqueness from the physical slice $p=y-ix$, $q=y+ix$; locally this is the real plane in the holomorphic coordinates $(p+q)/2$, $(q-p)/(2i)$.

Fix $q>0$ and square (17). Both sides are single-valued holomorphic functions of $p\ne0$, so the identity theorem extends

$$
Z(p,q)^2=\frac1{pq}Z(1/p,1/q)^2
\tag{18}
$$

to the punctured plane. The right side is $O(1/|p|)$ as $|p|\to\infty$ in every direction, because its inner transform is entire at $p^{-1}=0$. The left side is entire in $p$. Liouville's theorem therefore forces it to vanish identically. Varying $q>0$ and applying holomorphic uniqueness gives $Z=0$ everywhere. Uniqueness of the Fourier–Laplace transform for compact finite-order distributions then gives $\sigma=0$.

Equivalently, continuing (17) once around $p=0$ changes the square-root sign but leaves both entire transforms single-valued, which gives the same vanishing. The two-variable transform is essential: the transform at $x=0$ alone could hide cancellation between different spins.

Apply this lemma to (15). Thus $\sigma=0$. Its interior part implies $D_jw_j=0$ on each open source interval. The independent cutoff distributions in (12) imply $w_j(C)=w'_j(C)=0$, since $p_j(C)>0$. Uniqueness for this nonsingular second-order equation near $C$, and continuation through the connected open interval, give $w_j=0$ in every source row. Taking the scalar limit in (7) gives $\alpha=0$, and then (6) gives $h=0$. This proves the global assertion.

## Selection of finitely many rows

The parameter space $\mathcal D\oplus\mathbb R$ is finite-dimensional. Let $K_N$ consist of parameters $(h,\alpha)$ for which $\partial_EF_{h,\alpha;J}$ vanishes identically for every integer row $|J|\le N$. These are nested finite-dimensional linear subspaces. The global assertion says $\bigcap_NK_N=\{0\}$.

Their dimensions cannot decrease infinitely often. If no $K_N$ were zero, the sequence would eventually stabilize at a nonzero space, contradicting the zero intersection. Therefore some finite $N$ has $K_N=0$. Increasing $N$ includes all original band rows and proves the finite-row assertion. By analyticity, independence holds on any nonempty open energy interval in each selected physical row, including remote reservoir intervals.

For $C\ge2$, the two-row strengthening replaces this selection by the explicit set $\{0,1\}$; no enlargement is needed. Apply [augmented reserve](augmented-reserve.md) to these two rows and to the full family (1). Its derivative matrix has no row-constant relation. The exact finite integer design can therefore match an arbitrary fixed prescribed vector of these moments, including a preceding lower-band defect, while rounding the reservoir row masses to nearest integers. No separate mass equation is imposed or required. The previously proved individual movement bound remains

$$
\max_i|\Delta E_i|\le e^{-4\pi\sqrt a R+o(R)}
\tag{19}
$$

along a sufficiently distant sequence at fixed $a,C,\eta$. For $0<C<2$, the same conclusion follows on the finite row set supplied by the general argument.

## Original-row characterization and remaining limit

For completeness, there is an exact characterization of the possible relation on the original rows. Regard $c=(c_J)$ as a bounded row-constant function on the band. Although $c\notin\mathcal H_C$, $R_Cc\in\mathcal H_C$ is well defined. Put

$$
s=P_C^{-1}R_Cc,
\qquad
K=\{\text{row-constant functions with scalar coefficient zero}\}
\subset\mathcal H_C.
\tag{20}
$$

Equation (4) implies $z=c-s$ on the band: $c-z=R_Cz\in\mathcal H_C$ and applying $P_C$ to this difference gives $R_Cc$. A relation on just those rows is equivalent to

$$
R_Ch\in\mathcal D\cap(K+\operatorname{span}\{s\}).
\tag{21}
$$

The scalar limit fixes the constant row value $d_0=-\alpha$, and the detailed relation is $R_Ch=k+\alpha s$ with $k=d-\alpha c\in K$. Also $s\notin K$. Otherwise $z_0\equiv-1$ and $z$ would be row-constant, while (4) in the scalar row would have the nonzero square-root term

$$
(R_Cz)_0(E)=12\sqrt E\int_0^C(-1)\sqrt e\,\frac{de}{e}+O(E)
=-24\sqrt C\sqrt E+O(E),
$$

contradicting $c_0-z_0=0$.

For $C\ge2$, the two-row theorem proves that the intersection in (21) is trivial at the originally chosen fixed $\eta$, since the original band contains both observed rows. Thus no auxiliary choice of $\eta$ is needed to remove this relation. The characterization (20)–(21) remains useful independently of the endpoint proof.

The row count is now two for every $C\ge2$. The [quantitative endpoint-jet bound](quantitative-reservoir.md) controls source derivatives through order $O(C)$ with loss $e^{O(C)}$, and [endpoint reserve](endpoint-reserve.md) converts them to separated frequency endpoint coefficients. The later [finite-window theorem](endpoint-gram.md) gives the original function and radius-derivative Gram a lower bound $\exp[-O(C\log(CR))]$ on every fixed relative interval with $R\ge A(C+2)^P$, for integer $C$. The constants are uniform in the source vector and feature dimension. Thermal comparison and finite-band truncation must still turn this Lebesgue bound into a uniform actual-input reservoir estimate; its inverse loss does not close the cascade budget. The complete response and convergence of the infinite integral-spectrum construction remain separate tasks.
