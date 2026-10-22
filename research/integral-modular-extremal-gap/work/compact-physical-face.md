# A quantitative compact physical face

For an actual discrete positive input, a sufficiently large finite physical block can expose its complete support inside a prescribed compact energy interval. If one fractional **aggregate energy weight** has been fully integerized, no positive replacement confined to that interval can preserve the exposed block. This allows all prefix and donor changes together.

There is also a lower bound for the actual full inverse-source cost. It uses the current source and every available compact donor, with no assumption that the old source vanishes. The bound is independent of donor multiplicity.

The required physical degree is quantitative, but generally much larger than the proposed order \(N\asymp R\). This is a compact-region obstruction and a condition on a schedule; it does not exclude a moving-tail cascade or prove an obstruction at a prescribed linear degree.

The [entry](../ENTRY.md) was reread in full. The helper polar_lift supplied the quantitative anti-Hankel construction and checked the flat-cardinal source estimate. The proof below derives the physical tests, their degree bound, and their use on the actual total source. No previously completed certificate is replayed.

## The actual compact setting

Fix
\[
K=[g,R],\qquad 0<g<R.
\]
Let \(\nu\) be an actual canonical modular input whose spectrum has finitely many distinct energies in \(K\). Aggregate its spin rows at each energy:

$$
\nu_E|_K=\sum_{i=1}^{s}w_i\delta_{e_i},
\qquad
g\le e_1<\cdots<e_s\le R,
\qquad w_i>0.
\tag{1}
$$

The weights \(w_i\) are sums over all spins at that energy. The radial argument below detects a nonintegral \(w_i\), not merely a nonintegral individual spin multiplicity whose energy aggregate is integral.

Let \(Q\ge0\) be a current hybrid spectrum with the same vacuum and

$$
(Q-\nu)|_{\{E\notin K\}}=0.
\tag{2}
$$

It may include integerized prefix and donor cells, all earlier node movements, and unprocessed original real atoms. The unprocessed real atoms remain at the original energies in (1).

Choose \(j\) with

$$
\alpha=\operatorname{dist}(w_j,\mathbb Z)>0.
\tag{3}
$$

Assume the original mass at \(e_j\) has been fully integerized. Thus no unchanged fractional original mass at \(e_j\) remains. If \(V_j\) is its nearest-energy Voronoi cell in \(K\), with a fixed tie convention, then

$$
Q_E(V_j)\in\mathbb Z_{\ge0}.
\tag{4}
$$

Indeed, the other original energies lie outside \(V_j\), and all new mass there consists of integer unit labels. More generally, (4) can be taken as the direct hypothesis.

This is the actual unit-cell hybrid situation once every original unit cell containing the chosen energy has been processed. It does not require the rest of \(K\) to be fully integral.

## Quantitative physical interpolation

Put

$$
\delta=
\begin{cases}
1,&s=1,\\
\min\!\left(1,\min_{i\ne k}|e_i-e_k|\right),&s>1,
\end{cases}
\qquad
D=s+1,
\qquad
B=\max(2,R,g^{-1},\delta^{-1}),
\qquad
L=\log(DB).
\tag{5}
$$

Let
\[
\phi_n(E)=e^{-2\pi E}L_n(4\pi E),
\qquad
\mathcal V_N
=\operatorname{span}\{\phi_n:n\le N,\ n\ {\rm odd}\}.
\]
Every member of \(\mathcal V_N\) is a physical self-dual crossing kernel of order at most \(N\). This follows either from the radial Fourier eigenvalue or from the generating-function argument in [boundary capacity](boundary-capacity.md).

**Theorem 1.** There are absolute constants \(C,c_*>0\), a degree

$$
\boxed{\quad
N_K\le
C D^2(1+R)^3(1+g^{-1})^2[\log(DB)]^2,
\quad}
\tag{6}
$$

and real functions \(f,h_1,\ldots,h_s\in\mathcal V_{N_K}\) such that

$$
\begin{aligned}
&f(E)\ge c\,\operatorname{dist}(E,S)^2,
\qquad S=\{e_1,\ldots,e_s\},\\
&f(e_i)=f'(e_i)=0,\\
&h_j(e_i)=\delta_{ij},
\qquad h_j'(e_i)=0,
\end{aligned}
\qquad E\in K,
\tag{7}
$$

with quantitative bounds

$$
c\ge e^{-CDL},
\qquad
\|f\|_{C^2(K)}+\max_j\|h_j\|_{C^2(K)}
\le e^{CDL}.
\tag{8}
$$

Their coefficient norms in the \(\phi_n\) basis are also at most \(e^{CDL}\). In particular, \(f\) is nonnegative on all of \(K\), with zero set exactly \(S\).

The order in (6) refers to the self-dual S germ. A finite elliptic ST jet block is a different function space; no conversion at the same finite order is asserted. The result applies to a schedule using the self-dual block, or to a larger block explicitly containing these kernels.

### A finite anti-Hankel approximation

Let \(\mathcal H\) be the radial two-dimensional Fourier transform in the energy variable \(E=r^2/2\). Its elementary Gaussian identities are

$$
\mathcal H\phi_n=(-1)^n\phi_n,
\qquad
\mathcal H[e^{-2\pi tE}]
=t^{-1}e^{-2\pi E/t}.
\tag{9}
$$

Choose sufficiently large absolute constants \(C_0,C_1\), and set

$$
T=t^{-1}
=C_0\bigl[(1+R)+D(1+g^{-1})L\bigr],
\qquad
N=\left\lceil
C_1\bigl[(1+R)T^2+DTL\bigr]
\right\rceil .
\tag{10}
$$

Then \(\log T=O(L)\), \(gT\ge C_0DL\), and \(tR\le1\). The Gaussian \(e^{-2\pi tE}\) is broad in energy; its Hankel transform is concentrated below the positive interval \(K\).

For a polynomial \(P(E)=\sum_{k=0}^dp_kE^k\), \(d\le2s\), write
\[
P(E)e^{-2\pi tE}
=\sum_{n\ge0}a_n(P,t)\phi_n(E).
\]
The Laguerre generating function, in the normalization of [DLMF 18.12.13](https://dlmf.nist.gov/18.12#E13), gives

$$
a_n(P,t)
=\sum_{k=0}^dp_k
\left(-\frac1{2\pi}\right)^k
\partial_t^k
\left[
\frac2{1+t}
\left(\frac{t-1}{t+1}\right)^n
\right].
\tag{11}
$$

The formula for \(P=1\) also follows by integrating the elementary Laguerre series against \(e^{-2\pi(1+t)E}\); differentiation gives the general case.

On \(|z-t|\le t/2\), the ratio in (11) has modulus at most \(e^{-t/4}\). Cauchy's estimate yields

$$
|a_n(P,t)|
\le
C\|P\|_{\mathrm{coef},1}
\bigl(C(d+1)T\bigr)^d
e^{-n/(4T)}.
\tag{12}
$$

Define the finite physical operator

$$
\mathcal T_NP
=2\sum_{\substack{n\le N\\n\ {\rm odd}}}
a_n(P,t)\phi_n.
\tag{13}
$$

Before truncation this is \((I-\mathcal H)[Pe^{-2\pi tE}]\).

Differentiating the second identity in (9) gives the exact formula

$$
\mathcal H[E^ke^{-2\pi tE}]
=\frac{k!}{(2\pi)^k}t^{-k-1}
e^{-2\pi E/t}L_k(2\pi E/t).
\tag{14}
$$

The elementary polynomial formula for \(L_k\), and its first two derivatives, therefore bound the unwanted Hankel term on \(K\) by

$$
\left\|
e^{2\pi tE}\mathcal H[Pe^{-2\pi tE}]
\right\|_{C^2(K)}
\le
\|P\|_{\mathrm{coef},1}
\exp[-2\pi gT+CD\log(DBT)].
\tag{15}
$$

For the omitted series tail, the same finite Laguerre formula gives

$$
\|\phi_n\|_{C^2([0,R])}
\le C(n+1)^2e^{C\sqrt{(1+R)n}}.
\tag{16}
$$

If \(N\ge C(1+R)T^2\), (12) absorbs the square-root exponential in (16), and the tail is at most

$$
C\|P\|_{\mathrm{coef},1}
\bigl(C(d+1)T\bigr)^d
T(N+T)^2e^{-N/(8T)}.
\tag{17}
$$

Increasing the absolute constants in (10), equations (15)–(17) prove

$$
\left\|e^{2\pi tE}\mathcal T_NP-P\right\|_{C^2(K)}
\le e^{-C_2DL}\|P\|_{\mathrm{coef},1},
\tag{18}
$$

where \(C_2\) can be any required fixed absolute constant.

### Exact flat interpolation and positivity

Ordinary Hermite cardinal polynomials \(H_{i,0},H_{i,1}\), of degree at most \(2s-1\), satisfy
\[
H_{i,0}(e_k)=\delta_{ik},\quad H_{i,0}'(e_k)=0,
\qquad
H_{i,1}(e_k)=0,\quad H_{i,1}'(e_k)=\delta_{ik}.
\]
Their product formulas give coefficient and \(C^2(K)\) norms at most \(e^{CDL}\). For example, with
\[
\ell_i(E)=\prod_{k\ne i}\frac{E-e_k}{e_i-e_k},
\]
one can take
\[
H_{i,0}=(1-2\ell_i'(e_i)(E-e_i))\ell_i(E)^2,
\qquad
H_{i,1}=(E-e_i)\ell_i(E)^2.
\]

By (18), the weighted Hermite-jet matrix of their physical approximants is a sufficiently small perturbation of the identity. Inverting this finite matrix enforces the value and first-derivative conditions exactly, while retaining the bounds \(e^{CDL}\).

Apply this correction to

$$
q(E)=\prod_{i=1}^s(E-e_i)^2.
\tag{19}
$$

The resulting weighted error vanishes to second order at every root. If \(e_i\) is a nearest root, Taylor's theorem bounds the error by its \(C^2\) norm times \(|E-e_i|^2/2\). Also,

$$
q(E)\ge
\operatorname{dist}(E,S)^2(\delta/2)^{2s-2}.
\tag{20}
$$

The approximation accuracy in (18) can therefore be chosen so that the physical \(f\) obeys

$$
f(E)\ge
\frac12e^{-2\pi tR}(\delta/2)^{2s-2}
\operatorname{dist}(E,S)^2.
\tag{21}
$$

For a physical flat cardinal \(h_j\), use the weighted target polynomial
\[
r_j=e^{2\pi te_j}\bigl(H_{j,0}+2\pi tH_{j,1}\bigr).
\]
Its target weighted value and derivative at \(e_j\) are
\(e^{2\pi te_j}\) and \(2\pi te^{2\pi te_j}\), and both vanish at the other roots. Exact weighted interpolation followed by multiplication by \(e^{-2\pi tE}\) gives the required unweighted conditions in (7).

All interpolation corrections have coefficient norm at most \(e^{CDL}\), by (12), (18), and the cardinal bounds. Finally, (10) implies the simpler upper bound (6). This proves Theorem 1.

## The complete source on the exposed face

Let
\[
b(\varphi)=\int\varphi(E)\,d(Q-\nu)_E(E).
\]
For physical \(\varphi\), this is the complete current canonical crossing defect, including every old and new contribution; the unchanged vacuum cancels against the original modular input.

Define

$$
u=b(f)=\int_K f(E)\,dQ_E(E)\ge0.
\tag{22}
$$

The second equality uses (2) and \(f(e_i)=0\). It does not omit any donor or prefix contribution.

Flatness and (7) imply finite constants

$$
1\le C_0,C_f,C_h\le e^{CDL}
\tag{23}
$$

such that

$$
|h_j-\mathbf1_{V_j}|\le C_0f,
\qquad
|f'|^2\le C_ff,
\qquad
|h_j'|^2\le C_hf
\quad\text{on }K.
\tag{24}
$$

Indeed, Taylor expansion from a nearest root gives valid choices bounded by
\[
C_0\le\max\!\left(1,\frac{\|h_j''\|_\infty}{2c}\right),
\quad
C_f\le\max\!\left(1,\frac{\|f''\|_\infty^2}{c}\right),
\quad
C_h\le\max\!\left(1,\frac{\|h_j''\|_\infty^2}{c}\right).
\]
Increasing them to the displayed upper bounds causes no problem.

Since \(n_j=Q_E(V_j)\) is an integer, (24) gives

$$
|b(h_j)-(n_j-w_j)|\le C_0u,
\qquad
\boxed{\quad \alpha\le |b(h_j)|+C_0u.\quad}
\tag{25}
$$

In particular, the complete physical defect cannot vanish through degree \(N_K\). If \(b(f)=0\), positivity pins all current compact mass to the original energy set \(S\); then the flat cardinals pin every aggregate weight as well. The selected fractional weight cannot have become integral.

This is an obstruction to exact positive finite-block preservation inside \(K\), not just a failure of a particular linearization.

## Actual full inverse-source cost

Let \(\Phi\) be any independent real physical feature vector containing \(\mathcal V_{N_K}\), or a larger full angular block. Include any actual control mass \(\chi\le Q|_K\), with energy displacement scales bounded by
\[
0\le s(E,J)\le s_*<\infty.
\]
For discrete controls,

$$
\mathsf G
=\sum_i m_i s_i^2
\Phi'(E_i,J_i)\Phi'(E_i,J_i)^{\mathsf T}.
\tag{26}
$$

Here \(m_i\) is actual controlled mass; each integer unit label is counted at most once. The corresponding parameter norm is the usual mass-weighted squared displacement. The argument also permits retained real donor mass at original atoms, because its derivatives of \(f\) and \(h_j\) vanish there.

Define the full least squared response cost by

$$
\mathcal D(b,\mathsf G)
=
\begin{cases}
b^{\mathsf T}\mathsf G^\dagger b,
&b\in\operatorname{ran}\mathsf G,\\
+\infty,&b\notin\operatorname{ran}\mathsf G.
\end{cases}
\tag{27}
$$

Equivalently,
\[
\mathcal D=\sup_c(2c\cdot b-c^{\mathsf T}\mathsf Gc).
\]
This range condition is essential; a pseudoinverse alone would erase an unrepairable null component.

The actual observation bounds in (24) imply

$$
\mathsf G(f,f)\le s_*^2C_fu,
\qquad
\mathsf G(h_j,h_j)\le s_*^2C_hu.
\tag{28}
$$

They include every available compact donor. Adding more multiplicity at the original support points adds zero to these two observations.

For \(u>0\), the variational characterization of (27) and (25) yield

$$
\mathcal D
\ge
\max\left\{
\frac{u}{s_*^2C_f},
\frac{(\alpha-C_0u)_+^2}{s_*^2C_hu}
\right\}.
\tag{29}
$$

If \(u\ge\alpha/(2C_0)\), use the first term. Otherwise use the second. Thus

$$
\boxed{\quad
\mathcal D(b,\mathsf G)
\ge
\frac{\alpha}
{2s_*^2\max(C_0C_f,C_h/C_0)}
\ge
\frac{\alpha}{s_*^2}e^{-CDL}.
\quad}
\tag{30}
$$

At \(u=0\), (25) gives \(b(h_j)\ne0\), while (28) gives zero observation in that direction. Hence \(\mathcal D=+\infty\). The case \(s_*=0\) is likewise unrepairable.

The lower bound is independent of the total controlled mass. It depends on the actual fractional aggregate weight, the support geometry, and the permitted displacement scale.

For a nonsingular old/new block decomposition, (27) is exactly

$$
\mathcal D
=b_0^{\mathsf T}\mathsf G_{00}^{-1}b_0
+(b_1-\mathsf G_{10}\mathsf G_{00}^{-1}b_0)^{\mathsf T}
\mathsf S^{-1}
(b_1-\mathsf G_{10}\mathsf G_{00}^{-1}b_0),
\tag{31}
$$

with the actual Schur matrix \(\mathsf S\). Thus (30) is a lower bound for the full paired source cost in [transport source](transport-source.md), including any old defect reintroduced by prefix integerization. It is not a lower bound for an isolated frozen source.

## An actual canonical example

The accepted canonical integer construction permits the first scalar level to have any prescribed fixed positive integer multiplicity; see the first-level specification in [the input setup](../input/paper/sections/02-setup.tex).

At an admissible small positive gap fraction and sufficiently large common charge, choose two such canonical spectra with the same gap \(g\), and first scalar multiplicities one and two. Their equal mixture is an actual positive real modular spectrum with the same vacuum and gap. Its aggregate weight at \(g\) is \(3/2\), so
\[
\alpha=\frac12.
\]
Its union of supports is locally finite, hence every compact \(K=[g,R]\) has the finite support data required above.

Once the entire original mass at \(g\) has been integerized, any actual hybrid state whose other changes are confined to \(K\) satisfies (25) and (30). It cannot preserve the complete physical block from Theorem 1 exactly, regardless of how the compact donors are coupled.

This example does not disprove integral transfer: either original integer spectrum is itself a canonical integral model with the same gap. The obstruction concerns replacing this particular real input through a compactly confined finite-block step of the indicated order.

## Consequence for a growing schedule

For a proposed stage with all changes and controls in \([g,R_n]\), compute the actual support count \(s_n\) and minimum energy spacing \(\delta_n\) of the original input there. Theorem 1 gives a finite exposing order bounded by

$$
\overline N_n
=C(s_n+1)^2(1+R_n)^3(1+g^{-1})^2
\left[
\log\!\left((s_n+1)\max(2,R_n,g^{-1},\delta_n^{-1})\right)
\right]^2.
\tag{32}
$$

If a fractional aggregate energy has already been fully integerized, exact preservation of every physical jet through \(\overline N_n\) is impossible while all changes remain in this compact region. The same stage has the actual inverse-source lower bound (30).

Equation (32) is not a claim that the exposing order is proportional to \(R_n\). Even the elementary requirement of double zeros at \(s_n\) distinct energies forces a radial exposing polynomial to have degree at least \(2s_n\). The present upper bound is much larger, and no estimate for the proposed \(N_n\asymp R_n\) regime follows without additional quantitative information.

The result also does not apply to an input with continuous support inside \(K\), or to a stage with further changes outside \(K\). A moving-tail cascade can enlarge its allowed region before its solved order reaches the compact exposing block.

The low-order source tests in [centroid old-source budget](centroid-old-source-budget.md) and [old thermal-source capacity](old-thermal-source-capacity.md) address specified centroid or thermal-mean roundings before this high-degree regime is reached. The present result allows arbitrary correlated compact replacements, but pays for that generality with the support-dependent order (32). A simultaneous step at \(N\asymp R\), with the complete old source retained, remains unresolved.
