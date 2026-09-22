# Conjecture D: energy-polynomial propagation and shorter initial cells

Date: 17 September 2026. Fourth estimate-optimization round.

## 0. Result, scope, and qualifications

Conditional on the repository's canonical kernel, all-spin arithmetic bound,
positive compression/Gram identity, signed integer-quadrature theorem, and
remaining recursion/convergence arguments, the same construction mechanism
admits the explicitly checked value

\[
\boxed{\kappa=2.28\times10^{-6}.}
\]

For the fixed auxiliary parameters and estimates developed here, its sufficient
open endpoint is

\[
\boxed{\kappa_4=2.28883138144989900634\ldots\times10^{-6}.}
\tag{0.1}
\]

Every fixed \(0<\kappa<\kappa_4\) is covered for sufficiently large \(K\).
The endpoint itself is not included. This is a lower bound on the supremum of
attainable gap parameters, **not** an impossibility bound above it. We do not
claim global optimization over all proof choices or an optimal spectral gap.

The explicitly checked starting tuple is

\[
\begin{gathered}
\kappa=\frac{57}{25\,000\,000},\quad K_0=3\,100\,000\,000,
\quad a_0=\frac{100K_0}{31}=10^{10},\quad b_0=\kappa a_0=22800,\\
R_0=\frac{17}{5},\qquad R=\frac72,\qquad
T=77520,\quad U=79800,\quad B_0=159604,\\
k_{\rm init}=\lfloor\sqrt{a_0U}\rfloor=28248893.
\end{gathered}
\tag{0.2}
\]

All finite parameter inequalities persist for every larger \(K\), at fixed
\(\kappa,R_0,R\). The complete initial relative error is less than
\(e^{-99000}\). The supplied exact-rational verifier passes 121 comparisons.
It certifies numerical inequalities in the analytic argument, not the
foundational theorems and not a numerical spectrum.

### What is unchanged

The canonical completion, the full closed-band inverse, the original anchor
on \([2B,3B]\), moment coordinate \(\xi=\sqrt{E-|J|}\), initial degree
\(\lfloor\sqrt{aU}\rfloor\), all cell endpoint and node requirements, complete
modular repairs, and tail mechanism are unchanged. The majorant remains
\(H_a(e)=e^{7\sqrt{ae}}\). No repository file or frozen effective
representation is changed. No new matrix, continued central coefficient, cell
moment, selected node, or spectrum is computed.

The auxiliary parameters change the member of the analytic construction; they
do not preserve the earlier adopted individual spectrum. No earlier level or
multiplicity is transferred. This is not a claim that the frozen executable
accepts these new parameters or that a new all-m query has been executed.

### What is different from the previous round

1. Approximate the analytic part in **energy**, keeping the scalar square-root
   term exact, rather than treating it as an arbitrary analytic function of
   square-root energy. A polynomial differential operator removes that one
   exceptional term without losing exponential accuracy.
2. Use physical spin-edge coordinates and the imaginary part of the square
   root to bound complex kernel growth.
3. Prove bounds only on the large bands actually needed: \(B\ge10^4\).
   Polynomial prefactors need not be absorbed at the worst possible cutoff 2.
4. Replace the sufficient geometry \(U\ge16T\) by a direct signed-moment
   argument on the same initial cells, permitting \(U/T=35/34\).
5. Bound a sum of source contributions by their maximum, not the product of
   their exponential bounds, and retain the exact worst-case cell length.

## Source ledger

The primitive source files below are relative to
`research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/`
in `chimingchang/modular-bootstrap`.

| File | Inputs used | Git blob SHA |
|---|---|---|
| `global-inverse-constants.md` | GI3–GI10, GI17–GI20: real kernel, weights, full positive compression, singular-part-preserving measure transfer | `a97d926fa304eea10732d4c815cfd02d9cd8b92a` |
| `global-anchor-constants.md` | Exact original anchor and threshold identities, GA3–GA4 and GA9 | `545c5c5ba49aa144f0eb9aaffffaace2f7556026` |
| `completion-global-constants.md` | Complete four-term repair; moment cancellations; complex cosine-bracket bounds | `111577955fcf268a7d854c50058894b93e9a5ee7` |
| `vacuum-global-constants.md` | V6–V11; polynomial inequalities; tail positivity and reserve | `9e9a032f643b18b2c855ce2e6b0264484a99ee10` |
| `notes/conjecture-d-counterexample/conjecture-d-counterexample.tex` (full path) | Exact denominator-one vacuum factorization, cell rules, recursion, and limit | `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d` |

The current inverse primitive and vacuum factorization were reread through
GitHub. The preceding `kappa_round3/analysis.md` was read in full and its saved
102-check certificate replayed successfully. Its quantitative exponents are
superseded here on \(B\ge10^4\); its bound on smaller bands remains available.
This replay is not an independent verification of the analytic assumptions.

The only external polynomial ingredient beyond elementary calculus is the
Legendre polynomial norm/integral formula; the integral representation is
recorded at NIST DLMF 14.12.7, with integer degree and order zero. The argument
below uses only elementary consequences, all stated explicitly. In particular,
we use an elementary cubic-in-degree derivative estimate, not a sharp Markov
inequality requiring an additional imported theorem.

## 1. Elementary approximation and a scalar square-root exception

For an interval \(I=[c-h,c+h]\), let \(\mathcal E_\rho(I)\) be its Bernstein
ellipse \(z=c+(h/2)(w+w^{-1})\), \(|w|=\rho>1\). An analytic function bounded
by \(M\) there has Chebyshev coefficients bounded by \(2M\rho^{-n}\).
This is Cauchy's estimate for the symmetric Laurent expansion.

A degree-N truncation \(p_N\) therefore obeys

\[
\|F-p_N\|_I\le\frac{2M}{\rho-1}\rho^{-N}.
\tag{1.1}
\]

For a real target interval where the normalized Chebyshev polynomials satisfy
\(|T_n|\le A^n\), \(1<A<\rho\),

\[
\|F-p_N\|_{\rm target}
\le\frac{2A}{\rho-A}M(A/\rho)^N.
\tag{1.2}
\]

The derivative of a Chebyshev polynomial at such real targets is bounded by
\(n^2A^n\), up to the affine interval factor. This follows directly from
\(T_n(\cosh v)=\cosh(nv)\), or its trigonometric version inside the interval.
Summing the derivative series controls the approximation of \(F'\).

Two other elementary polynomial facts will be used repeatedly. For a complex
polynomial \(p\) of degree d on an interval of length \(\ell\),

\[
\|p\|_\infty\le\frac{d+1}{\sqrt\ell}\|p\|_2,
\qquad
\|p'\|_\infty\le\frac{2(d+1)^3}{\ell}\|p\|_\infty.
\tag{1.3}
\]

The first follows by expanding in orthonormal Legendre polynomials, using
\(|P_n|\le1\) and \(\int_{-1}^1P_n^2=2/(2n+1)\). The second follows from
Chebyshev coefficients bounded by twice the supremum and
\(\|T_n'\|=n^2\), then summing \(n^2\). The extremal inequality
\(|p(x)|\le |T_d(x)|\|p\|_{[-1,1]}\), for real \(|x|>1\), follows by the
usual alternating-extrema zero count; rotate a complex value and apply the
real inequality to its real part when needed.

### 1.1 Keeping the exceptional square root exact

Consider

\[
F(z)=A(z)+c\sqrt z,
\]

where A is entire but no analyticity of \(\sqrt z\) at zero is asserted.
Approximate **only A** by a polynomial \(p_N(z)\). On the positive real axis,

\[
q_N(s)=p_N(s^2)+cs
\]

is an ordinary polynomial of degree at most \(2N\). Apply

\[
(s\partial_s-1)q_N(s)=r_N(s^2),
\qquad r_N(z)=(2z\partial_z-1)p_N(z).
\tag{1.4}
\]

The square-root term disappears exactly. The degree of \(r_N\) in **energy**
is still N, not 2N. Thus polynomial extrapolation costs \(A^N\), rather than
extrapolating an arbitrary degree-2N polynomial in s.

The inverse of this operation on polynomials is explicit:

\[
p_N(z)=-r_N(0)+\frac{\sqrt z}{2}
\int_0^z\frac{r_N(u)-r_N(0)}{u^{3/2}}\,du.
\tag{1.5}
\]

This is an identity of polynomials; the apparent square roots cancel term by
term. On \([0,1]\), (1.3) implies

\[
\|p_N\|\le3(N+1)^3\|r_N\|,
\qquad
\|p_N'\|\le6(N+1)^6\|r_N\|.
\tag{1.6}
\]

The coefficient c is recovered from \(q_N(1)-p_N(1)\). This introduces only
polynomial losses in N. No derivative of an unknown noisy analytic function
is taken: differentiation is applied to the finite polynomial \(q_N\).

## 2. Complex growth in physical spin-edge coordinates

Let \(m=|j|\) and set the output energy to

\[
e=m+Bz.
\tag{2.1}
\]

Its two chiral factors are \(Bz\) and \(Bz+2m\). For complex z and real
\(s\ge0\), the square-root formula gives

\[
|\Im\sqrt{z+s}|\le |\Im\sqrt z|.
\tag{2.2}
\]

Indeed \(|\Im\sqrt{z+s}|^2=(|z+s|-\Re z-s)/2\) decreases with s.
For physical input \(E\ge|J|\), \(E\le B\), the sum of the imaginary parts
of the two cosine arguments at denominator d is consequently at most

\[
\frac{4\pi\sqrt{BE}}d|\Im\sqrt z|
\le\frac{4\pi B}d|\Im\sqrt z|.
\tag{2.3}
\]

The cosine-square-root expressions themselves are entire power series.
Equations (2.2)–(2.3) do not choose a nonexistent globally holomorphic square
root through zero.

If the ellipse over \([l,u]\subset(0,\infty)\) has center c, real semiaxis
\(a_e\), and imaginary semiaxis \(b_e\), then, in the regime
\(a_e\ge c+\sqrt{lu}\),

\[
\max_{\mathcal E}|\Im\sqrt z|=\sqrt{a_e-c}.
\tag{2.4}
\]

For completeness, parameterize its boundary by
\(z=c+a_e v+ib_e\sqrt{1-v^2}\). The squared imaginary part of its square root
is \((|z|-\Re z)/2\). Differentiation, or comparison with the parabola
\(\Re z=(\Im z)^2/(4y^2)-y^2\), gives the alternative maximum
\(b_e/\sqrt{2(c+\sqrt{lu})}\) when \(a_e\le c+\sqrt{lu}\), and the left
endpoint maximum (2.4) otherwise. Both ellipses below satisfy (2.4).

## 3. A full-space inverse with exponent 28, for B >= 10000

Set \(B_* =10000\). All new operator estimates in this note are for
\(B\ge B_*\), not for all \(B\ge2\). The finite example and every larger
member have every repair cutoff in this new range.

Retain the primitive repository bounds

\[
D=345895983,\quad L=2\times10^9,\quad
\|P_B\|\le LB^3,
\]
\[
\sum_j\int e\,d\omega_j\le3B^2,
\quad\sum_j\int e^2\,d\omega_j\le3B^3.
\tag{3.1}
\]

For unit \(f\in\mathcal H_B\), define its analytic output part

\[
A_j(z)=\sum_J\int Q_{jJ}(|j|+Bz,E)f_J(E)\,d\omega_J(E).
\]

The full output has the form

\[
F_j(z)=A_j(z)+\mathbf1_{j=0}c_f\sqrt z,
\qquad c_f=12\sqrt B\,m_g(f).
\tag{3.2}
\]

For the scalar row, \(A_0(0)=0\). This exact vanishing is important below.

### 3.1 Energy ellipse and its majorant

Use \(\mathcal E_{3/2}([1,10000])\). Its center and real semiaxis are

\[
c=10001/2,\qquad a_e=129987/24,
\quad a_e-c=3325/8,
\quad \max|z|=83333/8.
\]

Thus \(4\pi\max|\Im\sqrt z|<257\). The intact cosine bracket, summed
using \(|S(j,J;d)|/d\le1\), obeys

\[
|Q^{(\ge1)}_{jJ}(|j|+Bz,E)|
\le4000\sqrt{BE}\,e^{257B}.
\tag{3.3}
\]

Here we used
\(2|\cos u\cos v-1|\le\min(4,|u|^2+|v|^2)e^{|\Im u|+|\Im v|}\),
\(|u|^2+|v|^2\le8\pi^2BE(|z|+2)/d^2\), and
\(\sum_{d\ge1}\min(4,X/d^2)\le4\sqrt X\).

The continued central term is separately bounded by \(4C_ZBE\), with
\(C_Z=172947960\); it is not replaced by a divergent denominator sum.
Cauchy–Schwarz and (3.1) imply

\[
\sup_{\mathcal E}|A_j|
\le2\times10^9 B^3e^{257B}\le e^{258B}=:M_B
\quad(B\ge B_*).
\tag{3.4}
\]

### 3.2 Exterior observation, with no change to construction cutoffs

Write \(q=\langle f,P_Bf\rangle\), extend f by zero to \(10001B\), and use
the assumed positive compression on that full band:

\[
\|P_{10001B}f\|^2\le L(10001B)^3q.
\]

Observe each old row at \(e=|j|+Bs^2\), \(1<s<100\). This is exterior to
B, while remaining within \(10001B\). The measure satisfies

\[
d\omega_j\ge\frac{2Bs}{|j|+Bs^2}ds\ge\frac1{100}ds.
\]

Hence, with \(\delta_j=\|F_j(s^2)\|_{L^2([1,100])}\),

\[
\left(\sum_j\delta_j^2\right)^{1/2}
\le5\times10^{11}B^{3/2}\sqrt q.
\tag{3.5}
\]

This wide observation band is only a tool in the proof of the inverse. The
actual repair cutoff and the original anchor support are unchanged.

### 3.3 Polynomial reconstruction and the scalar Hilbert norm

Approximate each \(A_j\) by its degree-N energy polynomial on \([1,10000]\).
Put \(n=N+1\), \(A_H=101/99\), and \(s_H=A_H/(3/2)<0.7\).
The observation polynomial
\(q_N(s)=p_N(s^2)+\mathbf1_{j=0}c_fs\) has L2 norm at most

\[
\delta_j+40M_B(3/2)^{-N}.
\]

On \([1,100]\), (1.3) gives
\(\|q_N\|\le n\|q_N\|_2\) and \(\|q_N'\|\le n^3\|q_N\|\).
Therefore its polynomial \(r_N\) in (1.4) has supremum at most
\(101n^4\|q_N\|_2\) on the energy interval. Extrapolating \(r_N\) to
\([0,1]\) costs only \(A_H^N\), and (1.5)–(1.6) recover p and c.

For nonzero j this bounds the low-band supremum directly. For the scalar row,
do **not** integrate a constant approximation error against \(dz/z\).
Instead use the exact identity \(A_0(0)=0\):

\[
\|A_0(z)+c_f\sqrt z\|_{L^2((0,1),dz/z)}
\le\frac1{\sqrt2}\|A_0'\|_{[0,1]}+|c_f|.
\tag{3.6}
\]

The derivative series after degree N is bounded by
\(200n^2 M_Bs_H^N\), by summing \(n^2s_H^n\). Thus a common, deliberately
loose reconstruction coefficient \(5000n^{10}\) controls all rows.
Combining (3.5), the nonzero low-band weights \(\le\log(2B)\le B\), and
at most \(3B\) rows, then using \(f=P_Bf-R_Bf\), yields for
\(N=\lceil680B\rceil\)

\[
1\le10^{45}B^{12}e^{680(\log A_H)B}\sqrt q
 +10^{35}B^{11}e^{-[680\log((3/2)/A_H)-258]B}.
\tag{3.7}
\]

For example, the unabsorbed signal coefficient is bounded by
\(2.5\times10^{15}n^{10}B^2A_H^N+50000B^{3/2}\); the tail coefficient is
at most \(402000Bn^{10}M_Bs_H^N\). Using \(n\le681B\) proves the stated
roundings.

The second term in (3.7) is below 1/4 at \(B_*\) and decreases thereafter.
Also

\[
\frac43\,10^{45}B^{12}e^{680(\log A_H)B}<e^{14B}
\quad(B\ge B_*).
\]

Both are exact numerical comparisons with elementary derivative extensions.
Consequently

\[
\boxed{P_B\succeq e^{-28B}I,\qquad \|P_B^{-1}\|\le e^{28B}.}
\tag{3.8}
\]

No omitted function-space directions or discretized eigenvalues are used.

### 3.4 Ordinary finite measures, including atoms

The unchanged singular-part-preserving transfer formula GI19 gives

\[
\|T_B\|_{\mathrm{TV}\to\mathrm{TV}}
\le16D^2B^7e^{28B}.
\]

The threshold-weighted norm costs at most \(4\sqrt B\). Since
\(64D^2B^{15/2}\le e^B\) for \(B\ge B_*\),

\[
\boxed{\|T_B\|_{c\to c},\ \|T_B\|_{\mathrm{TV}\to\mathrm{TV}}
\le e^{29B}.}
\tag{3.9}
\]

This remains the full **closed** measure band, including its spin-edge and
upper-endpoint atoms.

## 4. The original threshold anchor, now with normalization exponent 184

For scalar input \(E=Bz\), write the exact threshold row as

\[
\zeta_B(Bz,0)=A_B(z)+c_B\sqrt z,
\qquad A_B(0)=-1.
\tag{4.1}
\]

Only \(A_B\) is continued as an entire energy function. This follows by
separating the scalar rank column in the original definition
\(-1-\mathfrak a(T_B[R_{\le B,(Bz,0)}d\omega])\).

Use \(\mathcal E_{144}([2,3])\). Its left endpoint is negative, and

\[
a_e-c=19297/576,\qquad\max|z|<39,
\quad4\pi\max|\Im\sqrt z|<73.
\]

The scalar-input central term is zero. The intact higher bracket has bound
\(6400Be\,e^{73B}\); retaining its factor e makes the ordinary scalar
measure integrable. Its c norm is at most \(10^5B^4e^{73B}\). By (3.9),

\[
\sup_{\mathcal E}|A_B|\le e^{104B}.
\tag{4.2}
\]

Let \(A_A=5+2\sqrt6\), the energy extrapolation factor from \([2,3]\) to
zero. Apply the scalar-polynomial elimination (1.4) on the positive
square-root interval \([\sqrt2,\sqrt3]\), whose length exceeds 0.3.
Writing \(\delta=\|\zeta_B(Bs^2,0)\|_{L^2(ds)}\), the polynomial norm
and derivative estimates give

\[
1\le500(N+1)^4A_A^N\delta
 +501(N+1)^4e^{104B}(A_A/144)^N.
\tag{4.3}
\]

Take \(N=\lceil40B\rceil\). The last term is below 1/4 for every
\(B\ge B_*\). The actual normalization obeys

\[
I_B=2\int_{\sqrt2}^{\sqrt3}\zeta_B(Bs^2,0)^2\frac{ds}{s}
\ge\delta^2
\ge\left[\frac3{2000(N+1)^4A_A^N}\right]^2
\ge e^{-184B}.
\tag{4.4}
\]

A second approximation, now of degree \(\lceil42B\rceil\), bounds the
supremum on the **same real interval**, without extrapolation. Its error,
relative to \(\sqrt{I_B}\ge e^{-92B}\), is exponentially small since
\(42\log144-104-92>0\). The observation polynomial has degree at most 2N
in s, including the exact rank term, so (1.3) yields

\[
\sup_{2B\le E\le3B}|\zeta_B(E,0)|
\le200B\sqrt{I_B}\le e^B\sqrt{I_B}.
\]

Hence

\[
\boxed{I_B\ge e^{-184B},\qquad
\sup_{[2B,3B]}|\zeta_B/I_B|\le e^{93B}.}
\tag{4.5}
\]

This estimates the original anchor, not a replacement anchor.

### 4.1 Complete anchor and repair costs

Keep \(\psi_B=\mathbf1_{j=0,[2B,3B]}\zeta_BI_B^{-1}dE/E\),
\(v_B=T_B[(R\psi_B)_{\le B}d\omega]\), and \(\theta_B=\psi_B-v_B\).
Cauchy–Schwarz, the real scalar-kernel constant 63, and polynomial factors
bounded by \(e^B\) on our domain give

\[
\|\psi_B\|_c\le e^{92B},\quad
\|v_B\|_c\le e^{122B},\quad
\|\theta_B\|_c\le e^{123B},
\]
\[
\int\sqrt E\,d|\theta_B|\le e^{124B},\quad
|(R\theta_B)_j(e)|\le\sqrt e\,e^{125B}.
\tag{4.6}
\]

The exact unit-threshold and zero-low-output identities are unchanged.
For a moment-cancelled cell residual, write
\(\epsilon=\|\nu\|_{\rm TV}\sqrt a\,\rho^{-k}\). The same full four-term
repair as the repository now obeys

\[
\begin{aligned}
|r_{\rm raw}(e)|&\le128\epsilon\sqrt e\,e^{\gamma\sqrt{ae}},\\
|r_{\rm inv}(e)|&\le\epsilon\sqrt e\,e^{32B+\gamma\sqrt{aB}},\\
|r_{\rm ind}(e)|&\le\epsilon\sqrt e\,e^{155B+\gamma\sqrt{aB}},\\
|r_{\rm dir}(e)|&\le\epsilon\sqrt e\,e^{123B+\gamma\sqrt{aB}},
\quad\operatorname{supp}r_{\rm dir}\subset[2B,3B].
\end{aligned}
\tag{4.7}
\]

To check the bookkeeping: integrating the raw error costs \(e^B\), solving
costs \(e^{29B}\), and the induced anchor costs \(e^{125B}\). The direct
anchor costs \(e^{93B}\), and its direct remote support is retained.

For arbitrary low-gap input, the complete seed norm, half-moment, induced
numerator, and total exterior cost have exponents 153, 154, 155, and 156,
respectively. V9's source factor \(13400b^{5/2}\) costs at most \(e^b\)
for \(b\ge B_*\). Therefore

\[
\boxed{|q_j^{\rm ref}(e)-q_j^{\rm vac}(e)|
\le a\sqrt e\,e^{4\pi\sqrt{ab}+157b}.}
\tag{4.8}
\]

## 5. Shorter initial cells without changing their moment degree

Fix, before the final kappa, the prospective envelope

\[
0<\kappa\le\bar\kappa=2.3\times10^{-6}.
\]

Choose

\[
R_0=17/5,\qquad R=7/2,
\quad T=R_0b,\quad U=Rb,
\quad t=2/3.
\tag{5.1}
\]

The cells are still \([\max(b,|j|),V]\), \(V\in[U,U+1]\), and their degree
is still \(k=\lfloor\sqrt{aU}\rfloor\). We prove their moment hypotheses
anew, rather than asserting they obey the old sufficient condition
\(R\ge16R_0\), which they do not.

The reference invariant at every physical \(e\ge T\) follows from the
uniform margin

\[
7\sqrt{R_0}-4\pi-157\sqrt{\bar\kappa}>1/10
\tag{5.2}
\]

and the same finite endpoint tests as before. The scalar anchor, spin edges,
and gap-source atoms remain included in (4.8).

### 5.1 Use the actual positive vacuum action

Write \(q^{\rm ref}=q^{(1)}+r\). The exact denominator-one factorization is

\[
q^{(1)}=2D_a(E+j)D_a(E-j),
\quad D_a(v)=2\sinh(A\sqrt v)\sinh(B'\sqrt v),
\]
\[
A=\pi(\sqrt a+\sqrt{a-2}),\qquad B'\ge\pi/\sqrt a.
\]

For \(A\sqrt v\ge1\), \(\sinh(A\sqrt v)\ge e^{A\sqrt v}/3\). In the
moment coordinate \(\xi=\sqrt{E-|j|}\), this gives

\[
\frac{d\mu_1^\xi}{d\xi}
\ge\frac{16\pi^2}{9a}\xi
\exp\{A[\sqrt{E+|j|}+\sqrt{E-|j|}]\}.
\tag{5.3}
\]

Choose the upper fraction \(1-t=1/3\) of the **unchanged** xi cell only as
a region on which to estimate its integral. This is not a new quadrature
support restriction. On this region \(\xi\ge t\sqrt{U-T}\); the cell length
is at least \(\sqrt{U-T}\), because
\(\sqrt R-1\ge\sqrt{R-R_0}\).

Here is a uniform lower bound on the action, including all old spin rows.
Put \(m=|j|/U\), \(s=1/R\), and first take \(V=U\), where the action is
smallest. For \(m\le s\), the left edge is \(b\), and the upper-region
starting coordinate divided by \(\sqrt U\) is

\[
z_t=(1-t)\sqrt{s-m}+t\sqrt{1-m}.
\]

The function \(z_t+\sqrt{2m+z_t^2}\) decreases on \([0,s]\). Indeed
\(z_t(-2z_t')\ge1\) by the weighted arithmetic/harmonic comparison, and
\(\sqrt{2m+z_t^2}+z_t\ge2z_t\); differentiating proves the claim.
For \(m\ge s\), its value is

\[
t\sqrt{1-m}+\sqrt{2m+t^2(1-m)},
\]

a concave function, whose minimum on \([s,R_0/R]\) is at an endpoint.
Consequently the action coefficient is bounded below by

\[
S=2\pi\min_{m\in\{1/R,R_0/R\}}
\left[t\sqrt{1-m}+\sqrt{2m+t^2(1-m)}\right]
=9.4640177812848409\ldots.
\tag{5.4}
\]

Increasing V only raises the action, so the bound is uniform over every
allowed endpoint. For \(a\ge1000\),
\(A\ge2\pi(999/1000)\sqrt a\). Define

\[
s_0=(999/1000)S=9.4545537635035560\ldots,
\quad x=\sqrt{aU}.
\]

Let \(S_+\) be the maximum of a nonnegative polynomial p on the upper third,
and put \(n=k+1\). The elementary polynomial integral bound on that third,
combined with (5.3), gives

\[
\int p\,d\mu_1\ge
\frac{\kappa}{25n^3}e^{s_0x}S_+.
\tag{5.5}
\]

For the coefficient, it suffices to note
\((2\pi^2/9)t(1-t)(R-R_0)>1/25\).

### 5.2 Subtract only the signed error

V6 and (4.8), integrated with their correct ordinary weights through
\(W=U+1\), give

\[
\|r\|_{\rm TV}\le aW^2
[1536e^{2\pi\sqrt{aW}}+3e^{4\pi\sqrt{ab}+157b}].
\]

For \(b\ge B_*\) and our envelope, both exponents are less than \(7x\), so

\[
\|r\|_{\rm TV}\le1539aW^2e^{7x}.
\tag{5.6}
\]

This is an overestimate summed over all rows, so also bounds each cell's
error. In particular, no assumption that the upper third lies above T or
that the full reference density is pointwise positive is needed.

Extrapolation from the upper third to the full xi interval costs

\[
\|p\|_I\le e^{\chi k}S_+,
\quad\chi=\log\frac{1+\sqrt t}{1-\sqrt t}
=\log(5+2\sqrt6).
\tag{5.7}
\]

Combining (5.5)–(5.7),

\[
\mathcal L(p)\ge S_+
\left[\frac\kappa{25n^3}e^{s_0x}
-1539aW^2e^{7x+\chi k}\right].
\tag{5.8}
\]

The new strict exponential margin is

\[
\boxed{s_0-\chi-7=0.1621220939423784\ldots>0.}
\tag{5.9}
\]

A finite sufficient positivity condition is

\[
(s_0-\chi-7)x>
\log(76950/\kappa)+\log a+2\log W+3\log(x+1).
\tag{5.10}
\]

It makes the negative term at most half the positive term. Since
\(\operatorname{Var}(p)\le n e^{\chi k}S_+\), the quantitative reserve is

\[
\beta\ge\frac\kappa{50n^4}e^{s_0x-\chi k}.
\]

Thus the stronger reserve \(\beta>k+1/2\) follows from

\[
(s_0-\chi)x>\log(50/\kappa)+5\log(x+1).
\tag{5.11}
\]

These conditions allow the original prescribed-count integer quadrature.
For the movable endpoint \([U,U+1]\), the reference invariant does apply,
and the old positive leading bound with \(E-|j|\ge U-T>0\) ensures a
strictly positive mass derivative whose integral exceeds one. All these
finite comparisons are checked at (0.2).

The result is a new proof for the old initial-cell mechanism at
\(R=3.5\), rather than an unjustified substitution into an old lemma that
assumed \(R\ge16R_0\).

## 6. Source mass, exact cell length, and the final kappa condition

### 6.1 A maximum, not a product

V11 and (4.8) bound the sum of initial residual variations by

\[
2aW^2[3301e^{4\pi\sqrt{aW}}+3e^{4\pi\sqrt{ab}+157b}].
\]

The envelope satisfies \(4\pi+157\sqrt{\bar\kappa}<4\pi\sqrt R\).
Therefore the first exponential dominates, giving

\[
\boxed{\sum_i\|\nu_i\|_{\rm TV}\le6608aW^2e^{4\pi\sqrt{aW}}.}
\tag{6.1}
\]

No \(157b\) is added to this exponent, and no extra spin-count factor is
needed. The gap correction has not been removed; it is bounded by the larger
contribution in this sum.

### 6.2 Use the actual worst-case xi length

For fixed V the cell length
\(\sqrt{V-|j|}-\sqrt{\max(b,|j|)-|j|}\) increases to \(|j|=b\) and decreases
thereafter. Even when b is not an integer, taking the continuous maximum
there is a valid bound. Thus all initial cells obey

\[
d_\xi\le\sqrt{W-b},
\tag{6.2}
\]

rather than merely \(d_\xi\le\sqrt W\).
Specify the approximation ellipse by its height

\[
\frac{d_\xi}{4}(\rho-\rho^{-1})=\frac\gamma{4\pi}\sqrt a.
\]

With \(\gamma=1/\sqrt2\), the same complex-kernel proof as the previous
round gives (4.7), and

\[
\rho\ge\rho_*:=\frac1{\pi\sqrt2}\sqrt{\frac a{W-b}}.
\tag{6.3}
\]

The domain \(W\le a/64\) ensures the needed bounded complex modulus, and
our finite tuple has \(\rho_*\ge2\). The exact height balances the terms
\(\log\gamma-\sqrt2\gamma\), uniquely optimized at \(1/\sqrt2\).

### 6.3 The decisive scalar inequality

Set

\[
\delta=\sqrt{R\kappa},\quad
\lambda=\log\frac1{\pi\sqrt{2(R-1)\kappa}},
\quad A_0=4\pi-7\sqrt2+1.
\]

Divide each complete term in (4.7) by \(H_a(e)\). Its exterior maximum is at
\(e=B\), except that the direct anchor starts at \(e=2B\). With
\(B=2U+4\), (6.1)–(6.3) give the decisive induced-anchor condition

\[
\boxed{
\log\frac1{\pi\sqrt{2(R-1)\kappa}}
>A_0+310\sqrt{R\kappa},\qquad R=7/2.
}
\tag{6.4}
\]

The inverse coefficient 32 is smaller than 155. The direct coefficient 123
is smaller as well, and its constant term \(4\pi-13\) is smaller than
\(A_0\). Thus neither gives a competing constraint in this envelope.

Writing \(\eta_R=\sqrt{R/(R-1)}/(\pi\sqrt2)\), the unique zero is

\[
\boxed{
\kappa_4=
\frac{W_0(310\eta_R e^{-A_0})^2}{R\,310^2}.
}
\tag{6.5}
\]

The verifier does not evaluate Lambert W. It encloses the zero by exact
rational sign tests:

\[
2.288831381449898\times10^{-6}
<\kappa_4<
2.288831381449900\times10^{-6}.
\tag{6.6}
\]

The left-minus-right side of (6.4) is strictly decreasing, so these signs
prove existence and uniqueness of its endpoint. It lies below the
preselected envelope. Other sufficient inequalities have strict margins
throughout that envelope, so each fixed smaller kappa is covered once a is
large enough.

This is the endpoint of **these fixed estimates and auxiliary choices**, not
an optimization theorem over all admissible \(R,R_0,t\), propagation domains,
cutoffs, or true spectral constructions.

## 7. Finite certificate and uniform continuation

At (0.2), let \(x=a\delta\), and put

\[
P=\log(6608aW^2\sqrt{aB}).
\]

For each of the four terms, let \(c=0,32,155,123\), respectively. Let
\(A_c=A_0\), except \(A_{\rm dir}=4\pi-13\), and add
\(\ell_c=\log128,0,0,(\log2)/2\), respectively. Its logarithmic error obeys

\[
\log\mathcal E_c\le
-x[\lambda-A_c-2c\delta]
+4c+7/\delta+\lambda+P+\ell_c.
\tag{7.1}
\]

The finite correction \(7/\delta\) is justified here by
\(2\pi+R/[2(R-1)]=2\pi+7/10<7\). It includes both the \(U+1\) square-root
loss and the exact degree floor. There is no discarded direct-anchor term.

The certified upper endpoints of (7.1), rounded only for display, are:

| Term | Logarithmic upper bound |
|---|---:|
| Raw | -24,837,908.7999 |
| Inverse | -19,730,585.6520 |
| Induced anchor | -99,293.6520 |
| Direct anchor | -121,041,353.3004 |

Exact comparisons place each below \(-99002\), so their sum is smaller than
\(e^{-99000}\), in particular smaller than \(1/8\).

The reference tests are

\[
\tfrac57\sqrt{aT}>\log(2048aT),\qquad
\tfrac1{10}\sqrt{ab}>\log(4a\sqrt T).
\]

The two new initial-moment tests are (5.10)–(5.11). The tail tests remain

\[
\tfrac12\sqrt{aT}>\log600000+6\log(A_{\rm tail}(a+T)),
\]
\[
8\sqrt{aT}>\log6400000+\log(T+1)+11\log(A_{\rm tail}(a+T)),
\quad A_{\rm tail}=3000002.
\]

All are checked. Initial endpoint positivity and mass-increment reserves are
checked separately. For all later cells, the old tail-degree constant
\(K_*=1500000\) and completion estimate remain valid for the unchanged
operator. Their degree margin is \(750000-746015=3985>5\). The shell count
bounds the total tail error by \(9/128<1/8\).

The schedule proof needs \(U>T\) and a common initial cutoff protecting all
initial cells, not \(U\ge16T\). Later cutoffs still protect every earlier
endpoint, and satisfy the same \(B\le2(a+L)\) estimate since \(U\le a\).
The least-front and local-stabilization argument therefore applies unchanged.

Under \(a\mapsto ra\), \(r\ge1\), the positive linear coefficients in the
six reference/moment/tail tests scale by r, while logarithmic losses grow at
most by \(2,3/2,6,5,6,12\) times \(\log r\), respectively. The prefactor in
(7.1) grows at most by \(4\log r\). Each linear coefficient is checked to
exceed its logarithmic growth coefficient at \(a_0\). Domain conditions,
including \(b\ge B_*\), persist. This proves every stated condition for all
larger K, not just at the finite tuple. The tail monotonicity arguments cover
all energies; no finite spin or energy grid substitutes for them.

## 8. Reproduction and boundaries of verification

Run, with Python's standard library:

```sh
python verify_round4.py --verify
```

Without `--verify`, the script regenerates `verification.json`. Comparisons
use exact rational intervals: logarithms from a power-of-two-reduced atanh
series with a positive remainder, square roots from integer square-root
bounds, and pi from Machin's identity with alternating-series remainders.
Decimal displays never decide a comparison. Source-file and output hashes
are recorded in `manifest.json`.

The 121 comparisons check constants and domain endpoints in the new analytic
lemmas, the finite tuple, all-larger-a coefficients, tail monotonicity margins,
and the root enclosure. They do not establish an operator theorem merely by
a matrix residual or by samples. The full-space and uniform statements come
from the analytic proofs in this note and their explicitly named premises.

The primitive canonical kernel/positive-compression identity and the
signed-quadrature theorem have **not** been formally verified here. The note
contains new analytic arguments which should be independently scrutinized,
especially the scalar polynomial reconstruction and the shortened-cell
moment estimate. Passing arithmetic cannot replace that scrutiny.

No actual spectrum, gap-saturating obstruction, or sharp value of
\(\kappa_*\) is claimed. This round proves a stronger sufficient family,
conditionally on the same foundational premises, and leaves the adopted
individual spectrum and its effective implementation untouched.
