# Total crossing source under actual transport

The complete current row cumulative discrepancy gives a useful invariant for successive integerization and node movement. If the total transport of the correction at energy \(R\) grows more slowly than \(e^{\epsilon\sqrt R}\) for every fixed \(\epsilon>0\), the whole evolving physical source has the same subexponential scale in normalized Hermite coordinates. This concerns the total current defect, including all earlier corrections.

The transport condition is verified for the actual fresh local corrections in [hot local capacity](hot-local-capacity.md) when their protected degree is \(o(\sqrt R)\). A finite exact response lemma then relates the transport of an inherited correction to its actual inverse-Gram source cost, retaining both the old source and the new Schur innovation.

A separate hybrid schedule gives a sharper comparison for the coherent direction found in [coherent turning obstruction](elliptic-coherent-turning-obstruction.md). Its complete inherited source is exponentially smaller than the outer response scale, and its fresh donor-cell source shares that response scale. The actual scalar-row reserve can therefore correct this one coherent constraint with polynomial total transport and exponentially small movements. This is not a bound for the complete protected inverse Schur matrix: fresh prefix integerization can reintroduce old defects.

The [entry](../ENTRY.md) was reread in full. The helper polar_lift derived the total CDF invariant, the normalized Hermite estimate, and the fresh-update transport bound. The coherent kernel and scalar-response estimates used below are proved in [coherent source alignment](elliptic-coherent-source-alignment.md). No old certificate is replayed.

## The actual total discrepancy

Fix an actual positive canonical input \(\nu\), with integer spins, positive gap, and all-temperature convergence. Write
\[
H_J(E)=N_{Q,J}(E)-N_{\nu,J}(E).
\]
Here \(Q\) may be fully integral or a hybrid measure in which some complete original unit cells have been replaced by unit atoms and the other cells retain their original real measure.

For \(\epsilon>0\), define

$$
D_\epsilon(Q,\nu)
=\sum_{J\in\mathbb Z}\int_0^\infty
|H_J(E)|e^{-\epsilon\sqrt E}\,dE.
\tag{1}
$$

Any choice of representatives inside the original ordered unit-cell hulls has \(|H_J|\le1\). The same is true if only an arbitrary subcollection of complete cells is quantized. Since only rows \(|J|\le E\) contribute,

$$
D_\epsilon
\le\int_0^\infty(2E+1)e^{-\epsilon\sqrt E}\,dE
=24\epsilon^{-4}+2\epsilon^{-2}.
\tag{2}
$$

This estimate does not use cancellation between different rows.

Move actual unit labels \(E_i\) to \(E_i+\delta_i\), retaining their spins. The change of a row CDF is a signed indicator of the interval between the old and new energy. Consequently,

$$
\boxed{\quad
D_\epsilon(Q_{\rm new},\nu)
\le D_\epsilon(Q,\nu)
+\sum_i|\delta_i|\,
e^{-\epsilon\sqrt{\min(E_i,E_i+\delta_i)}}.
\quad}
\tag{3}
$$

Repeated multiplicities are included by treating their unit labels separately. Formula (3) remains valid for an infinite family whenever the displayed sum converges.

Suppose stage \(s\) moves nodes only at energies \(E_i\ge cR_s\), with \(|\delta_i|\le1\), and let
\[
T_s=\sum_i|\delta_i|.
\]
If

$$
R_s\ge c_0s^2,\qquad
\log(1+T_s)=o(\sqrt{R_s}),
\tag{4}
$$

then for every \(\epsilon>0\),

$$
\sup_sD_\epsilon(Q_s,\nu)<\infty.
\tag{5}
$$

Indeed, the increment in (3) is eventually at most
\(e^{-\epsilon\sqrt{cR_s}/2}\), and these increments are summable.

For a hybrid sequence, all newly selected original unit cells can be included in the baseline quantization in (2); only the subsequent node movements enter (3). Thus the baseline error is not charged once again at every stage.

The polynomial alternative
\[
D_p(Q,\nu)=\sum_J\int_0^\infty |H_J(E)|(1+E)^{-p}\,dE,
\qquad p>2,
\]
has initial bound \(p/[(p-1)(p-2)]\), and the exact increment bound

$$
D_p(Q_{\rm new},\nu)
\le D_p(Q,\nu)
+\sum_i|\delta_i|
\bigl(1+\min(E_i,E_i+\delta_i)\bigr)^{-p}.
\tag{6}
$$

These are norms of the actual total current CDF. They do not replace it by separate frozen compact contributions.

## The full physical coefficient source

Use the normalized Hermite functions

$$
\psi_k^{(\lambda)}(p)
=
\frac{(\lambda/\pi)^{1/4}}{\sqrt{2^kk!}}\,
H_k(\sqrt\lambda\,p)e^{-\lambda p^2/2},
\tag{7}
$$

and put

$$
F_{mn}^{(\lambda,\vartheta)}(E,J)
=e^{i\vartheta J}
\psi_{2m}^{(\lambda)}(\sqrt{E+J})
\psi_{2n}^{(\lambda)}(\sqrt{E-J}).
\tag{8}
$$

These products are orthonormal on the two real momentum coordinates before taking the integer-spin trace. The self-dual physical subspace uses
\((\lambda,\vartheta)=(2\pi,0)\) and \(m+n\) odd. The elliptic forbidden subspace uses
\((\lambda,\vartheta)=(\pi\sqrt3,\pi)\) and \(m-n\not\equiv0\pmod3\).

At fixed spin,

$$
\partial_E=\frac12
\left(\frac{\partial_p}{p}+\frac{\partial_q}{q}\right),
\qquad
p=\sqrt{E+J},\quad q=\sqrt{E-J}.
\tag{9}
$$

There is no edge singularity. For an even Hermite function,
\[
\frac{\psi_{2m}'(p)}p
=\int_0^1\psi_{2m}''(tp)\,dt
\]
at \(p=0\) as well as away from it.

Ladder identities give
\(\|\partial_p^r\psi_k\|_2\le C_{\lambda,r}(k+1)^{r/2}\).
The one-dimensional Sobolev inequality then gives
\(\|\partial_p^r\psi_k\|_\infty\le C_{\lambda,r}(k+1)^{r/2+1/4}\).
Apply the even quotient identity for \(|p|\le1\), and the first derivative bound for \(|p|\ge1\). For \(m+n\le N\),

$$
\sup_{E\ge|J|}|\partial_EF_{mn}(E,J)|
\le C_\lambda(N+1)^{3/2}.
\tag{10}
$$

Mehler's formula gives a Gaussian bound outside the oscillator region; its normalization is [DLMF 18.18.28](https://dlmf.nist.gov/18.18#vii). Apply it at parameter \(1/2\), and use the ladder identities for the derivatives. The edge quotient is handled as above. One obtains

$$
|\partial_EF_{mn}(E,J)|
\le C_\lambda(N+1)^{3/2}2^N e^{-\lambda E/3}.
\tag{11}
$$

Splitting the cone at \(E=6(N+1)/\lambda\), equations (10)–(11) imply

$$
\sup_{E\ge|J|}
e^{\epsilon\sqrt E}|\partial_EF_{mn}(E,J)|
\le
C_{\lambda,\epsilon}(N+1)^{3/2}
e^{\epsilon\sqrt{6(N+1)/\lambda}}.
\tag{12}
$$

The physical defect of \(Q\), including its unchanged canonical vacuum, is
\[
\mathcal D_Q(f)=\int f\,d(Q-\nu),
\]
because \(\nu\) satisfies the physical crossing equations. Global rowwise Stieltjes integration by parts gives
\[
\mathcal D_Q(f)=-\sum_J\int_0^\infty H_J(E)\partial_Ef(E,J)\,dE.
\]
All row-edge atoms are included in this identity. Thermal decay removes the endpoint at infinity.

There are \(O(N^2)\) products through degree \(N\). If \(\mathbf b_N(Q)\) denotes their physical coefficient source vector, (1) and (12) prove

$$
\boxed{\quad
\|\mathbf b_N(Q)\|_2
\le C_{\lambda,\epsilon}D_\epsilon(Q,\nu)
(N+1)^{5/2}
e^{\epsilon\sqrt{6(N+1)/\lambda}}.
\quad}
\tag{13}
$$

In particular, (5) implies

$$
\limsup_{N\to\infty}
\frac{\log\bigl(1+\sup_s\|\mathbf b_N(Q_s)\|_2\bigr)}{\sqrt N}
=0.
\tag{14}
$$

This includes all previous corrections. If some old jets currently vanish, their entries are zero and the same estimate applies to the newly added coordinates.

The analogous consequence of a uniform \(D_p\) bound is
\[
\|\mathbf b_N(Q_s)\|_2\le C_{\lambda,p}D_p(N+1)^{p+5/2}.
\]
The triangular conversion between the elliptic products and the forbidden \(P_{mn}\) jets preserves \(m-n\pmod3\). Its coefficients, and the normalized Hermite-to-Laguerre factors, cost only powers of \(N\). Thus (14) also holds in that physical jet basis.

Equation (13) is an unweighted coefficient estimate. It is not an estimate after applying the inverse Schur matrix.

## Fresh local updates preserve the invariant

The committed hot-local argument works with any growing degree
\[
1\le M\le \sqrt{aR}/100
\]
in place of its maximal degree. Take
\[
y=\sqrt{a/R},\qquad A=\sqrt{aR},\qquad W=10M+8.
\]
The actual matrix on the separated occupied windows satisfies

$$
\lambda_{\min}(\mathsf H_y)
\ge\operatorname{poly}_{a,g}(R,M)^{-1}
e^{2\pi A-14M}.
\tag{15}
$$

For a fresh local unit-cell source at physical rate \(1\le\lambda\le2\pi\),
\[
\|b\|\le\operatorname{poly}(M)e^{-\lambda R}.
\]
The exact thermal velocity is
\[
\delta_i(z)=e^{(\lambda-2\pi y)E_i}\psi_i^{\mathsf T}z,
\qquad
\sum_i e^{-2\pi yE_i}\psi_i\psi_i^{\mathsf T}=I,
\]
and the nonlinear solution has
\(\|z\|\le2\|\mathsf H_y^{-1/2}T^{-1}b\|\).

Cauchy–Schwarz in this exact frame gives

$$
\sum_i|\delta_i|
\le
e^{\lambda(R+W+O(1))}
\left(\sum_i e^{-2\pi yE_i}\right)^{1/2}
\|z\|.
\tag{16}
$$

The actual thermal cap, still valid up to a fixed factor after cumulative label movements of at most one, bounds the sum in (16) by
\(\operatorname{poly}_{a,g}(R)e^{2\pi A}\).
Together with (15), this proves

$$
\boxed{\quad
T_{\rm fresh}
\le\operatorname{poly}_{a,g}(R,M)e^{\lambda W+7M}
\le\operatorname{poly}_{a,g}(R,M)e^{70M}.
\quad}
\tag{17}
$$

The Cardy factor cancels from the total transport bound.

Hence \(M=o(\sqrt R)\), \(M\to\infty\), gives the transport class (4). The choice \(M=O(\log R)\) even gives polynomial transport. For instance, with \(R_s\asymp s^2\), taking \(p\) sufficiently large in (6) preserves a uniform polynomially weighted CDF norm.

These are actual fresh corrections. They preserve only their proved finite jet block and do not by themselves correct the full inherited source.

## The actual inverse-source cost of a correction

Here is the exact interface needed for a growing inherited correction. It also prevents loss of the old source when a new integerization step has disturbed it.

Let \(\Phi\) be a finite independent vector of real physical kernels, and choose actual unit control labels with fixed weights \(\omega_i>0\). Write

$$
\mathsf G=\sum_i\omega_i\Phi_i'\Phi_i'^{\mathsf T},
\qquad
A_i=\sqrt{\omega_i}\Phi_i',
\qquad
U=\mathsf G^{-1/2}A,
\qquad UU^{\mathsf T}=I.
\tag{18}
$$

Let \(b\) be the actual current physical defect, and define

$$
\epsilon_*=\|\mathsf G^{-1/2}b\|.
\tag{19}
$$

Use the physical node motion
\[
\delta_i(z)=\sqrt{\omega_i}(U^{\mathsf T}z)_i.
\]
The normalized moment map has derivative \(I\) at zero. If the permitted physical displacement is at least \(r\), define the actual normalized curvature

$$
L=\max_i\omega_i
\sup_{|t|\le r}
\|\mathsf G^{-1/2}\Phi''(E_i+t,J_i)\|.
\tag{20}
$$

Its Hessian has norm at most \(L\): after summing the second derivatives, use
\(\sum_i|(U^{\mathsf T}u)_i(U^{\mathsf T}v)_i|\le\|u\|\|v\|\).
Thus

$$
2\sqrt{\omega_{\max}}\epsilon_*\le r,
\qquad
4L\epsilon_*\le1
\tag{21}
$$

give an exact nonlinear correction with

$$
\boxed{\quad
\max_i|\delta_i|\le2\sqrt{\omega_{\max}}\epsilon_*,
\qquad
\sum_i|\delta_i|
\le2\sqrt{\sum_i\omega_i}\,\epsilon_*.
\quad}
\tag{22}
$$

This is a finite actual correction, including the curvature of the present node positions.

Split the feature vector into old and new blocks. With
\[
L_{10}=\mathsf G_{10}\mathsf G_{00}^{-1},
\qquad
\mathsf S=\mathsf G_{11}-\mathsf G_{10}\mathsf G_{00}^{-1}\mathsf G_{01},
\]
the exact cost is

$$
\epsilon_*^2
=b_0^{\mathsf T}\mathsf G_{00}^{-1}b_0
+(b_1-L_{10}b_0)^{\mathsf T}
\mathsf S^{-1}(b_1-L_{10}b_0).
\tag{23}
$$

The old source \(b_0\) can be set to zero only if it actually remains zero after all newly selected cells have been integerized.

The occupied-window theorem supplies a useful normalization of the control masses. In a collection of disjoint windows, with \(M_k\) actual unit labels in window \(k\), take \(\omega_i=M_k^{-1}\). Then
\[
\sum_i\omega_i=\#\{\text{windows}\},
\qquad
\omega_{\max}=(\min_k M_k)^{-1}.
\]
For polynomially many windows at energies comparable to \(N\), all at distance at least \(D_*(a)\) from the spin boundary, [boundary capacity](boundary-capacity.md) gives

$$
\sum_i\omega_i\le N^C,\qquad
\omega_{\max}\le e^{-c_a\sqrt N}
\tag{24}
$$

for large \(N\). If the actual cost (23) is \(e^{o(\sqrt N)}\) and the curvature condition (21) holds, (22) gives subexponential total transport and summably small physical movements on any schedule \(N_s\gtrsim s^{2+\eta}\).

This identifies the required paired source-and-response estimate. Bounds (13)–(14) alone do not establish (23).

## A hybrid schedule for the coherent source

The following source comparison uses all earlier changes at once. It does not assume a globally rounded tail is compact.

Let
\[
b=\pi\sqrt3,\qquad q=\sqrt3/2,
\qquad
N_s=6\cdot64^s,
\]
after any fixed starting stage, and choose

$$
C_s=\frac{N_s}{20b},
\qquad
R_s=\frac{2N_s}{b},
\qquad
B_s=[R_s,R_s+W_s],
\qquad
20\le W_s=O(\sqrt{N_s}).
\tag{25}
$$

Keep the original real measure on unprocessed original unit cells. At stage \(s\), quantize all previously unprocessed complete cells whose entire hull lies below \(C_s\), and any selected complete donor cells with hulls contained in \(B_s\). No cell is quantized twice.

Suppose all earlier correction labels stayed in their selected bands with cumulative movement at most one. Since \(64>40\), every earlier donor hull and moved label lies below \(C_s\) for sufficiently large \(s\). Before the new correction, the actual total defect therefore splits as

$$
Q_s^{\rm pre}-\nu
=\sigma_{s,\rm prefix}+\sigma_{s,\rm donor},
\qquad
\operatorname{supp}\sigma_{s,\rm prefix}\subset\{E\le C_s\}.
\tag{26}
$$

The prefix term includes all previous changes and the entire new prefix integerization. The unprocessed real tail contributes zero to (26).

The canonical counting cap and the unit-cell CDF bound imply

$$
\|\sigma_{s,\rm prefix}\|_{\rm TV}
\le
C_{a,g}(1+C_s)^C
e^{4\pi\sqrt{a(C_s+1)}}.
\tag{27}
$$

For example, the current hybrid count below \(X\) is bounded by the original count below \(X+1\), plus \(O(X+1)\) from the unit-cell discrepancies. Adding the original measure bounds the variation in (27). No separate estimate of each earlier frozen block is used.

The fresh donor term has row CDF bounded in absolute value by one and supported in \(B_s\). Its row total is zero, since it consists of complete unit-cell replacements.

### The compact coherent bound

Let \(G_N\) be the coherent physical kernel in elliptic-coherent-turning-obstruction; restore \((-1)^J\) when pairing with the physical spectrum. The factor has modulus one and is constant under the energy derivative.

The complex Mehler identity also applies for \(1<t<1/q\). Its exponent is then bounded above by
\((t-1)(X^2+Y^2)/(1-qt)\). Consequently

$$
|G_N(E,J)|
\le C_t t^{-N}
\exp\left[bE\frac{t-1}{1-qt}\right].
\tag{28}
$$

The energy derivative has only a polynomial additional factor, including at the spin edges. These estimates and the scalar asymptotic below are recorded in [coherent source alignment](elliptic-coherent-source-alignment.md).

Take \(t=21/20\). On \(E\le C_N=N/(20b)\), (28) gives

$$
|G_N(E,J)|\le C e^{-a_{\rm in}N},
\qquad
a_{\rm in}
=\log(21/20)-\frac1{10(40-21\sqrt3)}
>0.0212.
\tag{29}
$$

Together with (27), this proves the actual total prefix-source estimate

$$
|\sigma_{\rm prefix}(G_N)|
\le
\exp[-a_{\rm in}N+O_{a,g}(\sqrt N+\log N)].
\tag{30}
$$

A compact signed measure need not have compact CDF. Equation (30) uses its total variation directly and does not discard a row endpoint term.

### The fresh donor source shares the small response scale

At \(t=2/3\), define
\[
\ell=\frac1{3+\sqrt3},
\qquad
a_{\rm out}
=1-\frac1{\sqrt3}-\log(3/2)
\approx0.0171846.
\]
The full-energy velocity bound gives, for \(R_N=2N/b\),

$$
|\partial_EG_N(E,J)|
\le C(N+1)e^{-a_{\rm out}N}
e^{-b\ell(E-R_N)},
\qquad E\ge R_N.
\tag{31}
$$

The donor band extends upward from \(R_N\). Its width therefore causes no exponential loss: integrate the final exponential in (31) rather than replacing it by a symmetric-band supremum. There are \(O(N)\) physical rows in \(B_N\). The actual donor CDF bound gives

$$
|\sigma_{\rm donor}(G_N)|
\le C N^2e^{-a_{\rm out}N}.
\tag{32}
$$

Equations (30)–(32) control the complete pre-correction source in this coherent direction:

$$
|\mathcal D_{Q^{\rm pre}}(G_N)|
\le
C N^2e^{-a_{\rm out}N}
+e^{-a_{\rm in}N+O_{a,g}(\sqrt N+\log N)}.
\tag{33}
$$

The strict inequality \(a_{\rm in}>a_{\rm out}\) shows that all earlier changes, together with the new compact prefix, are exponentially smaller than the donor response scale. This is a statement about the actual total hybrid source.

## Actual correction of the coherent channel

For \(N\equiv0\pmod6\), the scalar asymptotic in coherent-source-alignment gives, uniformly for \(E=R_N+O(1)\),

$$
\operatorname{Re}G_N(E,0)
=(-1)^{N/6}C_G N^{-1/4}
e^{-a_{\rm out}N-b\ell(E-R_N)}
\bigl(1+O(N^{-1})\bigr),
\tag{34}
$$

where \(C_G>0\), and

$$
\frac{\partial_E\operatorname{Re}G_N}{\operatorname{Re}G_N}
=-b\ell+O(N^{-1}),
\qquad
\frac{\partial_E^2\operatorname{Re}G_N}{\operatorname{Re}G_N}
=(b\ell)^2+O(N^{-1}).
\tag{35}
$$

Select complete original unit cells inside a scalar occupied window of width twelve centered at \(R_N+7\). Discarding the two possible boundary cells loses mass at most two. Their actual unit representatives satisfy

$$
M_N\ge c_{a,g}N^{-1}
\exp\left[4\pi\sqrt{2aN/b}\right].
\tag{36}
$$

Every scalar derivative in this fixed window has the same sign and absolute value at least
\(cN^{-1/4}e^{-a_{\rm out}N}\).
The actual raw sample norm consequently obeys

$$
\left(\sum_{i=1}^{M_N}
|\partial_E\operatorname{Re}G_N(E_i,0)|^2\right)^{1/2}
\ge
cN^{-3/4}
e^{-a_{\rm out}N+2\pi\sqrt{2aN/b}}.
\tag{37}
$$

Thus the exact one-constraint linear inverse cost for the total source (33) is at most

$$
\operatorname{poly}_{a,g}(N)e^{-2\pi\sqrt{2aN/b}}
+
\exp[-(a_{\rm in}-a_{\rm out})N+O_{a,g}(\sqrt N+\log N)].
\tag{38}
$$

There is also an actual nonlinear correction of this single constraint. Shift all \(M_N\) selected scalar units by one common amount \(\delta\). The derivative of their aggregate response has fixed sign; (35) bounds its logarithmic variation on a fixed neighborhood. The elementary one-dimensional inverse theorem therefore gives an exact zero of the complete coherent defect with

$$
|\delta|
\le
\operatorname{poly}_{a,g}(N)
e^{-4\pi\sqrt{2aN/b}}
+
e^{-(a_{\rm in}-a_{\rm out})N+O_{a,g}(\sqrt N+\log N)},
\tag{39}
$$

and

$$
M_N|\delta|\le\operatorname{poly}_{a,g}(N).
\tag{40}
$$

For (40), use the direct ratio of the source in (33) to the derivative per unit. It does not require an upper bound for \(M_N\).

This operation preserves positive integer multiplicities, spin, the gap lower bound, and thermal convergence. It corrects the real coherent physical direction using the actual accumulated source. It generally changes other physical jets.

## The protected source still to be controlled

Fresh prefix integerization in (26) need not preserve old jets. Even if the preceding state solved them, the current vector \(b_0\) in (23) may be nonzero. Its correction and the induced term \(L_{10}b_0\) must be included.

There is a second distinction. For a new coefficient vector \(c\), the protected response is the infimum over all old counterterms,
\[
c^{\mathsf T}\mathsf S c
=\inf_d\sum_i\omega_i
\left|c\cdot\Phi_1'(E_i,J_i)+d\cdot\Phi_0'(E_i,J_i)\right|^2.
\]
The actual scalar response (37) concerns one specified coherent kernel. A smaller response may result from another old counterterm. Therefore (38) is the inverse cost for one unprotected constraint, not an upper bound for the protected cost in (23).

The proved conclusions are the total transport invariant, its full physical coefficient estimate, a concrete class of actual updates preserving it, and an actual whole-history coherent-channel correction. What remains is a bound for the complete paired quantity (23), with its actual old source and curvature. Neither the fresh low-degree matrix nor the coherent-channel comparison supplies that bound.
