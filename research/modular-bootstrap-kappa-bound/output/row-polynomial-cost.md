# Polynomial moment cost on separate spin rows

Date: 2026-09-23. Ordinary energy moments can be matched independently on every source spin row, using one common physical shell and an explicit Legendre Riesz formula. At the benchmark, degree \(L=\lfloor a/4\rfloor\) on each row gives an actual-source relative-cost rate strictly below \(-3/4\). The number of independent conditions is quadratic in a.

A second construction changes only the scalar interpolation coordinate to \(\sqrt E\). It matches the energy moments through \(L=\lfloor a/8\rfloor\) on every row and the scalar square-root moment, with relative-cost rate strictly below \(-23/40\). Their direct coefficient bounds also control the complete inverse response relative to the reserve on the far region \(E\ge2a\). These are independent polynomial moment families; their rows are not asserted to be modular null functions, and they do not automatically preserve the earlier thermal or angular union.

## Object and statement

Use
\[
\kappa=\frac1{10},\quad \beta=\frac15,\quad\gamma=\frac14,
\qquad b=\kappa a,\quad B=\beta a,\quad C=\gamma a,
\qquad a\ge100.
\]
Let \(n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}\) be the actual continuous vacuum-only deletion numerator, on every physical integer spin. No denominator-one replacement is made. Theta atoms, scalar threshold atoms, and an added marker are not part of this source. The ordinary reference measures are
\[
d\omega_0(E)=\frac{dE}{E},\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}\quad(J\ne0).
\]
Write
\[
\alpha=\frac9{40},\qquad v=\frac6{25},\qquad
I_a=(\alpha a,va),\qquad d_a=(v-\alpha)a=\frac{3a}{200},
\qquad m_a=\lfloor b\rfloor.
\tag{1}
\]
The reserve is
\[
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
\exp\!\left[2\pi\sqrt a\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)\right],
\qquad \epsilon_0=(2^{20}66^6)^{-1}.
\tag{2}
\]
Define the positive exponent gap and a constant independent of a and L:
\[
\Delta_{\rm row}
=2\pi\left(\sqrt{\frac{13}{40}}+\sqrt{\frac18}
             -2\sqrt{\frac1{10}}\right)>\frac95,
\qquad
C_{\rm row}=\frac{1760(5/4)^{10}}{\epsilon_0}.
\tag{3}
\]

**Theorem.** For every integer \(L\ge0\), there is an explicitly defined real Hilbert numerator \(r_a\), zero almost everywhere outside
\[
E\in I_a,\qquad J\in\mathbb Z,\quad |J|\le b,
\]
such that for every physical integer row J and every real polynomial p of degree at most L,
\[
\boxed{\int p(E)\,[n_{a,J}(E)+r_{a,J}(E)]\,d\omega_J(E)=0.}
\tag{4}
\]
The equality on rows \(|J|>b\) is automatic because both numerators vanish. On the scalar row the constant test in (4) is an ordinary finite-mass equality, not a Hilbert pairing. All the integrals in (4) are absolutely convergent.

The same output satisfies the finite bound
\[
\boxed{\|r_a/H_a\|_\infty
\le C_{\rm row}a^{12}(L+1)^2\,62^L e^{-\Delta_{\rm row}a}.}
\tag{5}
\]
Thus for \(L(a)=\lfloor\eta a\rfloor\),
\[
\limsup_{a\to\infty}\frac1a\log\|r_a/H_a\|_\infty
\le\eta\log62-\Delta_{\rm row}.
\tag{6}
\]
In particular,
\[
\boxed{L(a)=\lfloor a/4\rfloor
\quad\Longrightarrow\quad
\limsup_{a\to\infty}a^{-1}\log\|r_a/H_a\|_\infty<-\frac34.}
\tag{7}
\]
As usual a zero norm has logarithm \(-\infty\). The theorem gives a finite expression for every \(a\ge100\); it does not assert that (5) is already numerically small at the lower endpoint.

## Physical shell and source domain

For the shaped band \(\Omega_T\), the boundary on a physical row with \(|J|<2T\) is \(E=T+J^2/(4T)\). For every \(|J|\le a/10\),
\[
B+\frac{J^2}{4B}\le\frac{17a}{80}
<\frac{18a}{80}=\alpha a,
\qquad
va=\frac{6a}{25}<C\le C+\frac{J^2}{4C}.
\tag{8}
\]
The shell is therefore strictly inside \(\Omega_C\setminus\Omega_B\), with
\[
E-|J|>\left(\frac9{40}-\frac1{10}\right)a=\frac a8.
\]
The construction may be assigned zero values at its two energy endpoints. The closed support can contain those endpoints, which also lie strictly between the shaped cutoffs. It creates no endpoint atoms.

The inherited [actual vacuum estimate](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md), (V5), gives
\[
|n_{a,J}(E)|\le1100aE\,e^{4\pi\sqrt{aE}}
\quad(0<E\le b,\ E\ge|J|).
\]
Hence the total variation \(M_J\) of the ordinary source on one row obeys
\[
\begin{aligned}
M_J
&:=\int_{|J|\le E\le b,\ E>0}|n_{a,J}(E)|\,d\omega_J(E)\\
&\le1100a\,e^{4\pi\sqrt\kappa\,a}
\int_{|J|}^{b}E\,d\omega_J(E)\\
&=1100a\sqrt{b^2-J^2}\,e^{4\pi\sqrt\kappa\,a}
\le110a^2e^{4\pi\sqrt\kappa\,a}.
\end{aligned}
\tag{9}
\]
For \(J=0\), the exact middle integral is b, so the same formula holds. This retains the scalar numerator factor E and never treats \(dE/E\) as a finite measure. On a row \(|J|=b\), the source has zero continuous mass; there is no atom to add.

All polynomial source moments are consequently finite. The source itself is Hilbert: at the scalar origin the estimate is \(O(E)\), and on every nonzero row the edge measure has an integrable square-root singularity. Only finitely many rows occur at fixed a. For the scalar constant test, however,
\[
\int_0^C1^2\,\frac{dE}{E}=\infty.
\]
It must be excluded from a Hilbert test space, even though its ordinary pairing with the present source and output is finite. Scalar powers \(E^p\), \(p\ge1\), and every polynomial on a nonzero spin row are legitimate finite-band Hilbert tests.

## Explicit row Riesz formula

Let \(P_k\) denote the Legendre polynomial normalized by \(P_k(1)=1\), and set
\[
t_a(E)=\frac{400E/a-93}{3}.
\]
This sends \(I_a\) to \((-1,1)\). Orthogonality gives
\[
\int_{I_a}P_k(t_a(E))P_\ell(t_a(E))\,dE
=\frac{d_a}{2k+1}\,\delta_{k\ell}.
\tag{10}
\]
Therefore the Lebesgue reproducing kernel for degree L polynomials is
\[
\mathcal K_{a,L}(E,F)
=\frac1{d_a}\sum_{k=0}^{L}(2k+1)
P_k(t_a(E))P_k(t_a(F)).
\tag{11}
\]
For every polynomial p of degree at most L,
\[
\int_{I_a}p(E)\mathcal K_{a,L}(E,F)\,dE=p(F).
\tag{12}
\]
This is an identity of polynomials in F, so it also holds throughout the source interval outside the shell.

For each \(|J|\le b\), define the exact signed source coefficients
\[
\mu_{J,k}
=\int_{|J|\le F\le b,\ F>0}
P_k(t_a(F))\,n_{a,J}(F)\,d\omega_J(F),
\]
\[
f_J(E)=-\frac1{d_a}\sum_{k=0}^{L}(2k+1)\mu_{J,k}P_k(t_a(E)),
\qquad E\in I_a,
\]
\[
\boxed{r_{a,J}(E)=\sqrt{E^2-J^2}\,f_J(E)\,\mathbf1_{I_a}(E),}
\tag{13}
\]
with \(\sqrt{E^2}=E\) on the scalar row, and \(r_{a,J}=0\) for \(|J|>b\).

The density conversion is exact:
\[
r_{a,J}(E)\,d\omega_J(E)=f_J(E)\,dE.
\tag{14}
\]
Equations (12)–(14) prove (4), including its sign. The source coefficients use the actual numerator and are defined by finite ordinary integrals. No numerical values for these coefficients are supplied here.

The function \(f_J\) is the Riesz representative of the target on the finite polynomial subspace of the unweighted space \(L^2(I_a,dE)\), and is the minimum-\(L^2(dE)\) density among those satisfying the same finite moments. No source functional on the whole infinite-dimensional \(L^2\) space is asserted. This does not assert minimum physical Hilbert energy or minimum relative reserve cost. Its finite orthogonal expansion avoids an unspecified inverse moment matrix. The corresponding numerator \(r_{a,J}\) is bounded on a compact shell away from all physical spin edges, and hence is Hilbert.

## Uniform extrapolation and relative cost

On the source interval \(0\le F\le b\),
\[
-31\le t_a(F)\le-\frac{53}{3}.
\tag{15}
\]
The Legendre integral representation gives
\[
|P_k(t)|\le1\quad(|t|\le1),\qquad
|P_k(t)|\le\bigl(|t|+\sqrt{t^2-1}\bigr)^k\quad(|t|\ge1).
\]
Indeed the Laplace formula
\[
P_k(t)=\frac1\pi\int_0^\pi
\bigl(t+\sqrt{t^2-1}\cos\phi\bigr)^k\,d\phi
\]
is a polynomial identity after integration; for \(|t|\le1\) use the imaginary square root and bound the modulus of the integrand by one. The representation is [DLMF 18.10.5](https://dlmf.nist.gov/18.10.E5), continued as a polynomial identity; the normalization and orthogonality are recorded in [DLMF §18.3](https://dlmf.nist.gov/18.3). Both were inspected on 2026-09-23.

Since \(31+\sqrt{960}<62\), (9) and (15) imply
\[
|\mu_{J,k}|\le M_J62^k.
\tag{16}
\]
Using \(\sqrt{E^2-J^2}\le va\), \(va/d_a=16\), and \(\sum_{k=0}^L(2k+1)=(L+1)^2\),
\[
|r_{a,J}(E)|
\le16M_J(L+1)^2\,62^L
\le1760a^2(L+1)^2\,62^L
e^{4\pi\sqrt\kappa\,a}.
\tag{17}
\]
There is no factor for the number of spin rows: the relative supremum norm takes a maximum over disjoint rows, rather than a sum.

On the correction shell, the reserve exponent increases with E and decreases with \(|J|\). A uniform lower bound for its exponent over the allowed rows is therefore
\[
2\pi a\left(\sqrt{\alpha+\kappa}+\sqrt{\alpha-\kappa}\right)
=2\pi a\left(\sqrt{\frac{13}{40}}+\sqrt{\frac18}\right).
\]
Also \(a+E+1\le5a/4\) for \(a\ge100\). Thus
\[
H_{a,J}(E)\ge
\frac{\epsilon_0}{(5a/4)^{10}}
\exp\!\left[2\pi a\left(\sqrt{\frac{13}{40}}+\sqrt{\frac18}\right)\right].
\tag{18}
\]
Division of (17) by (18) proves (5).

The strict numerical margins can be checked without quadrature or a decimal logarithm. The rational comparisons
\[
\sqrt{\frac{13}{40}}>\frac{57}{100},\qquad
\sqrt{\frac18}>\frac{353}{1000},\qquad
\sqrt{\frac1{10}}<\frac{317}{1000},\qquad
\pi>\frac{157}{50}
\]
give
\[
\Delta_{\rm row}>\frac{45373}{25000}>\frac95.
\tag{19}
\]
Moreover
\[
e^{7/10}>
1+\frac7{10}+\frac{(7/10)^2}{2}+\frac{(7/10)^3}{6}
=\frac{12013}{6000}>2.
\]
Hence \(\log62<\log64=6\log2<21/5\). The polynomial prefactor in (5) contributes zero after division of its logarithm by a, and
\[
\frac14\log62-\Delta_{\rm row}
<\frac{21}{20}-\frac95=-\frac34.
\]
This proves (7).

In the full space with independently variable signed spin rows, the ordinary family (4) has \((2m_a+1)(L+1)\) independent conditions: polynomial restrictions on one open row interval are independent, and different rows have disjoint supports. An imposed spin-even sector would duplicate the positive and negative row constraints and reduce that sector's dimension. Removing only the scalar constant in the full space gives a Hilbert family of dimension
\[
(2m_a+1)(L+1)-1
\sim\frac{a^2}{20}\qquad(L=\lfloor a/4\rfloor).
\tag{20}
\]
The extra ordinary scalar mass equality remains available separately.

## Scalar square-root extension

There is a separate construction that retains every row condition (4) and also sets the scalar rank overlap to zero. On nonzero spin rows keep (13). On the scalar row use \(s=\sqrt E\) and
\[
A=\sqrt{\alpha a},\qquad V=\sqrt{va},\qquad
d_s=V-A,\qquad
\tau(s)=\frac{2s-A-V}{d_s},\qquad D=2L+1.
\]
The pushforward of the actual scalar source is the finite signed measure
\[
d\widetilde\nu_0(s)=2n_{a,0}(s^2)\frac{ds}{s},
\qquad 0<s\le\sqrt b.
\tag{21}
\]
It has the same total variation \(M_0\) as the original scalar source. At the origin its density is \(O(s)\), so no endpoint mass or divergent constant pairing is introduced.

Define
\[
\widetilde\mu_k=\int P_k(\tau(s))\,d\widetilde\nu_0(s),
\qquad
\widetilde f(s)=-\frac1{d_s}\sum_{k=0}^{D}(2k+1)
\widetilde\mu_kP_k(\tau(s)),
\]
\[
\boxed{\widetilde r_{a,0}(E)
=\frac{\sqrt E}{2}\widetilde f(\sqrt E)\mathbf1_{I_a}(E).}
\tag{22}
\]
The identity
\(\widetilde r_{a,0}\,dE/E=\widetilde f(s)\,ds\)
and the same reproducing-kernel proof give
\[
\int E^{k/2}[n_{a,0}(E)+\widetilde r_{a,0}(E)]\,\frac{dE}{E}=0
\qquad(0\le k\le2L+1).
\tag{23}
\]
This includes the original scalar energy powers through L and \(g_C(E,0)=\sqrt E\). Positive scalar half-powers are Hilbert tests; only k=0 remains an ordinary condition.

Here \(A/V=\sqrt{15/16}\). The exact comparison
\[
16\cdot61^2-15\cdot63^2=1
\]
implies
\[
\frac{A+V}{V-A}<62,\qquad
\frac{V}{2(V-A)}<\frac{63}{4}<16.
\tag{24}
\]
Throughout \(0\le s\le\sqrt b<A\), the magnitude of \(\tau(s)\) is less than 62. Its Legendre exterior factor is therefore less than 124. The source bound (9), the second inequality in (24), and the reserve lower bound (18) give a bound for the complete modified output:
\[
\boxed{\|\widetilde r_a/H_a\|_\infty
\le C_{\rm row}a^{12}(2L+2)^2\,124^{2L+1}
e^{-\Delta_{\rm row}a}.}
\tag{25}
\]
This also dominates the unchanged nonzero-row bound because \(L\le2L+1\). Taking \(L=\lfloor a/8\rfloor\), and using
\(\log124<\log128=7\log2<49/10\), proves
\[
\boxed{\limsup_{a\to\infty}a^{-1}
\log\|\widetilde r_a/H_a\|_\infty
<\frac{49}{40}-\frac95=-\frac{23}{40}<-\frac12.}
\tag{26}
\]
The ordinary family now has
\[
2m_a(L+1)+(2L+2)=2(m_a+1)(L+1)
\sim\frac{a^2}{40}
\]
independent conditions. The Hilbert subfamily has one fewer condition. This square-root construction is a replacement of the scalar interpolant at its stated degree; it is not obtained by adding the earlier binomial correction, which would generally spoil separate-row moments.

## Direct kernel consequence and limitation

For either construction let \(f=n_a+r_a\), using \(\widetilde r_a\) in the square-root case. Every ordinary row mass vanishes. The canonical energy-independent central kernel is
\[
\mathcal Q^{\rm cen}_{jJ}(e,E)
=2\mathbf1_{jJ\ne0}Z_{j,J}(1/2),
\]
as in [concentration-transfer.md](concentration-transfer.md), equation (5). Thus its direct action on the constructed numerator vanishes exactly:
\[
(\mathcal Q^{\rm cen}f)_j(e)
=2\sum_{J\ne0}Z_{j,J}(1/2)\int f_J(E)\,d\omega_J(E)=0.
\tag{27}
\]
The input sum is finite. This conclusion uses the ordinary mass equations and does not promote the scalar constant to a Hilbert vector.

For the square-root construction, (23) also gives
\[
\langle g_C,f\rangle=0,\qquad
12|g_C\rangle\langle g_C|f=0.
\tag{28}
\]
Consequently the central and scalar rank pieces both vanish when the canonical kernel acts directly on this f. Neither conclusion automatically holds for the inverse seed \(\sigma=P_C^{-1}f\): no invariance of the row-moment annihilator under \(P_C^{-1}\) is established.

The matched tests are ordinary polynomial rows and scalar half-power rows, not a modular-null family. There is no assertion that they contain or preserve the earlier thermal-angular union. The argument proves an explicit full-spin moment envelope with a negative relative-reserve exponent. It does not yet control the remaining direct kernel residual, full Schur energy, true inverse threshold, or complete spectrum construction.

## Input size and far observation

The coefficient estimate before division by the reserve gives a stronger size bound than multiplying the relative-cost estimate by the maximum of H. Put \(S_0=4\pi\sqrt\kappa\), and define
\[
R_{\rm poly}(a,L)=1760a^2(L+1)^2\,62^L e^{S_0a},
\]
\[
R_{\rm sqrt}(a,L)=1760a^2(2L+2)^2\,124^{2L+1}e^{S_0a}.
\tag{29}
\]
Equation (17) proves \(\|r_a\|_\infty\le R_{\rm poly}\). For the scalar square-root variant, apply the same actual coefficient estimate to (22), using \(V/[2(V-A)]<16\) and \(|\widetilde\mu_k|\le M_0\,124^k\). It gives \(\|\widetilde r_a\|_\infty\le R_{\rm sqrt}\), including the unchanged nonzero rows. These are bounds on the physical numerators.

Every output point has \(B<E<va\). The cumulative weighted-measure estimate (V7), with upper energy va, gives
\[
\omega(\operatorname{supp}r_a)
\le\frac1B\int_{0<E\le va}E\,d\omega
\le\frac{3v^2a}{\beta}=:\mathfrak m_a.
\]
The same bound holds for the modified output. This does not integrate the scalar reference measure through zero. The actual-source estimates are
\[
\|n_a\|_{\mathcal H_C}
\le1100\sqrt3\,a b^{3/2}e^{S_0a},
\qquad
\|n_a\,d\omega\|_{\rm TV}
\le3300ab^2e^{S_0a}.
\tag{30}
\]
For the first bound, square (V5), use \(E^2\le bE\), and apply (V7). For the second, integrate (V5) directly and apply (V7).

Thus, with R equal to the corresponding expression in (29) and \(f=n_a+r_a\) or \(n_a+\widetilde r_a\), one has the explicit finite bounds
\[
\boxed{\begin{aligned}
\|f\|_{\mathcal H_C}
&\le1100\sqrt3\,a b^{3/2}e^{S_0a}
  +\sqrt{\mathfrak m_a}\,R,\\
\|f\,d\omega\|_{\rm TV}
&\le3300ab^2e^{S_0a}+\mathfrak m_a R.
\end{aligned}}
\tag{31}
\]
The source and output individually obey the corresponding two summands. The numerator supremum has the same upper exponential-rate bound: the source obeys \(\|n_a\|_\infty\le1100ab e^{S_0a}\), and its support is disjoint from the shell.

If \(L=\lfloor\eta a\rfloor\) with fixed \(\eta\ge0\), each of these input norms has upper logarithmic rate bounded by the relevant value
\[
\boxed{z_{\rm poly}=4\pi\sqrt\kappa+\eta\log62,\qquad
z_{\rm sqrt}=4\pi\sqrt\kappa+2\eta\log124.}
\tag{32}
\]
The factors beyond these exponentials in (29)–(31) grow only polynomially in a. At the two explicit degree choices,
\[
z_{\rm poly}\big|_{\eta=1/4}<\frac{101}{20}<6<2\pi,
\qquad
z_{\rm sqrt}\big|_{\eta=1/8}<\frac{209}{40}<6<2\pi.
\]
Here \(4\pi\sqrt{1/10}<4\) follows from
\(\pi<22/7\), \(\sqrt{1/10}<317/1000\), and
\((22/7)(317/1000)<1\). The logarithm bounds are those already used above.

Finally retain the complete inverse at the original cutoff:
\[
\sigma=P_C^{-1}f,\qquad
\mathcal F_f(E,J)=(\mathcal R\sigma)_J(E),\qquad C=a/4.
\]
Apply [spatial-shell-transfer.md](spatial-shell-transfer.md), equation (7) and the argument of (16b)–(16c), with the actual input bound (31). The compact-input column estimate costs only a polynomial, the inherited full inverse has logarithmic rate at most \(8\pi\gamma=2\pi\), and the minimum observation weight at \(E=2a\) contributes rate \(-4\pi\). The scalar observation majorant decreases for all \(E\ge2a\), so
\[
\boxed{\limsup_{a\to\infty}a^{-1}\log
\sup_{\substack{(E,J)\in\Omega_C^c\\ E\ge2a}}
\frac{|\mathcal F_f(E,J)|}{H_{a,J}(E)}
\le z-2\pi<0,}
\tag{33}
\]
where z is \(z_{\rm poly}\) at \(\eta=1/4\), or \(z_{\rm sqrt}\) at \(\eta=1/8\). The inverse retains its inherited \(o(a)\) remainder; no polynomial remainder or smaller inverse cutoff is asserted. This corollary inherits the shaped energy-evaluation family for every fixed \(q>4\pi\) used in [inverse-rate.md](inverse-rate.md), equation (7). The polynomial construction does not prove that premise. The much larger general finite inverse estimate alone would not imply the negative rate in (33).

This is a far-region consequence of the size of the particular constructed input and the already proved spatial transfer. It controls neither the signed field on \(\Omega_C^c\cap\{E<2a\}\) nor the remaining direct kernel residual. The ordinary variation bounds in (31) are available for a separate residual estimate; they do not themselves make that residual small.

## Review status

The complete proof, equations (1)–(33), passed [independent review](../work/row-polynomial-review.md), including a second derivation of both Legendre normalizations and the scalar pushforward. The review checked physical geometry, the scalar-origin domain, source variation, exact target signs, uniform reserve bounds, both exponent margins, dimension counts, and the direct-versus-inverse operator distinction. Three prose qualifications were incorporated: the Riesz functional is initially on the finite polynomial subspace, dimensions refer to independently variable signed spin rows, and the continuous-spin extremum provides a reserve lower bound. A further independent audit accepted the finite numerator, Hilbert and ordinary-variation bounds, their upper exponential rates, and the far-region corollary with the unchanged full inverse and its explicitly inherited sharp-rate premise. No mathematical correction remains outstanding.
