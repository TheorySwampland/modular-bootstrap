# The scalar response row after rank matching

Date: 2026-09-23. Cancelling the input overlap with the scalar rank vector does not cancel the scalar rank amplitude of the completed output. The latter is a different linear constraint. This note identifies its exact row, proves a uniform negative square-root coefficient at the scalar origin, and proves that the row is strictly independent of the existing thermal-angular union plus the rank vector even on the present small spin patch. Consequently its exact additional shell capacity is positive at every finite scale. No uniform affordable bound on that capacity or on the actual residual is proved.

## Object and response

Use the shaped band and canonical Hilbert compression
\[
P=P_C=I+Q+12|g\rangle\langle g|>0,
\qquad g(E,J)=\mathbf1_{J=0}\sqrt E,
\qquad \|g\|^2=C.
\tag{1}
\]
Here Q is the full-spin uncorrected kernel compression, and the scalar measure is \(dE/E\). Put
\[
\psi=P^{-1}g,\qquad \eta=\langle g,P^{-1}g\rangle>0,
\qquad \alpha=1-12\eta.
\tag{2}
\]
For a prescribed ordinary compact numerator \(f=n_a+r\), its seed is \(\sigma=P^{-1}f\). The scalar exterior output has the exact decomposition
\[
\boxed{(\mathcal R\sigma)_0(e)
=(Q\sigma)_0(e)+12\sqrt e\,\langle\psi,f\rangle.}
\tag{3}
\]
The first term is entire in e and is \(O(e)\) at zero, when continued from the exterior. Thus the displayed square-root branch is absent if and only if
\[
\boxed{\langle\psi,n_a+r\rangle=0.}
\tag{4}
\]
The already imposed equation \(\langle g,n_a+r\rangle=0\) removes the rank term acting directly on f. It is not (4). Equation (3) concerns the output of the inverse seed. Removing this one branch does not bound the entire spatial field in [spatial-shell-transfer.md](spatial-shell-transfer.md), and does not impose the ordinary threshold.

The kernel facts used here are the original numerator formula and scalar estimate in [the expanded proof](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/counterexample/expanded.tex), equations labelled eq:Q and eq:higher-bound. They remain valid when the compact input is restricted to the shaped band.

## The inverse update and its sign

For \(C\ge3/8\), [scalar-rank-positivity.md](scalar-rank-positivity.md) proves \(\eta>1/12\). The same note proves that
\[
A=P-12|g\rangle\langle g|
\]
has exactly one negative direction and is boundedly invertible. In particular, A is not positive. Its inverse identity gives
\[
A^{-1}=P^{-1}+\frac{12}{\alpha}|\psi\rangle\langle\psi|,
\qquad A^{-1}g=\frac{\psi}{\alpha}.
\tag{5}
\]
Equivalently, if \(t=\langle g,A^{-1}g\rangle=\eta/\alpha\), then
\[
1+12t=\alpha^{-1}<0,
\qquad
\psi=\frac{A^{-1}g}{1+12t}=\alpha A^{-1}g.
\tag{6}
\]
These are signed Sherman–Morrison identities; no positive-form Cauchy–Schwarz inequality for A is used.

There is a uniform quantitative improvement of the sign. Let
\[
h=\mathbf1_{J=0}\mathbf1_{[1/8,3/8]},
\quad s_0=|\langle g,h\rangle|^2=2-\sqrt3,
\quad b_0=(\log3)^2-\log3>0.
\]
The exact scalar counterexample in that note gives
\[
0<\langle h,Ph\rangle\le12s_0-b_0.
\]
Cauchy–Schwarz for the positive operator P gives
\[
s_0\le\eta\langle h,Ph\rangle
\le\eta(12s_0-b_0).
\]
In particular its last denominator is positive, and
\[
\boxed{\alpha\le-\frac{b_0}{12s_0-b_0}<-\frac9{400},
\qquad C\ge\frac38.}
\tag{7}
\]
For the rational comparison, the inherited series proves \(\log3>1+9/100\), hence \(b_0>9/100\). Also \(\sqrt3>5/3\), so \(12s_0<4\). These two strict estimates suffice for (7).

## The scalar origin

From \(P\psi=g\),
\[
\boxed{\psi=\alpha g-Q\psi.}
\tag{8}
\]
For scalar output the uncorrected kernel is entire, vanishes at e=0, and satisfies
\[
|Q_{0J}(e,E)|\le8\pi^2\zeta(2)eE
\qquad(e>0,\ E\ge|J|).
\]
With \(D_C=2C\), \(D_C\ge2\), the inherited cumulative bound gives
\[
\int_{\Omega_C}E^2\,d\omega\le3D_C^3.
\]
Consequently
\[
\boxed{
\psi_0(e)=\alpha\sqrt e+O(e),\qquad
|\psi_0(e)-\alpha\sqrt e|
\le L_C\|\psi\|e,
\quad L_C=8\pi^2\zeta(2)\sqrt3 D_C^{3/2}.}
\tag{9}
\]
Here \(\|\psi\|\le\sqrt C/m_C\) for any certified lower bound \(P_C\succeq m_C I\). Thus (9) is also an explicit finite origin estimate. For example, if \(L_C\|\psi\|\sqrt e<9/800\), then \(\psi_0(e)<-(9/800)\sqrt e\).

The original row g has positive unit square-root coefficient. The actual response row has a negative coefficient bounded away from zero by (7). This sign is independent of any chosen source or shell output.

After the old rank equation is imposed, the new equation may instead be written using the regular row
\[
\chi=\psi-\alpha g=-Q\psi,
\qquad
\langle\psi,f\rangle=\langle\chi,f\rangle
\quad\text{if }\langle g,f\rangle=0.
\tag{10}
\]
Every fixed-spin trace of \(\chi\) is entire in energy; its scalar trace vanishes at zero. Thus the square-root coefficient alone cannot prove independence after g has already been appended. The next argument proves the required stronger statement.

## Independence on the existing patch

Use the benchmark \(C=a/4\), \(U=21a/100\), \(a\ge200\), and the actual family
\[
\mathcal U=\operatorname{span}\{v_{n,C}:32\le n\le32+T\}
+\operatorname{span}\{\mathsf D_J^k v_{n,C}:
0\le k\le K,\ 64+4K\le n\le64+4K+N\},
\tag{11}
\]
where \(K=\lfloor a/256\rfloor\), and T and N are any finite nonnegative integers. In particular the proved growing union is included. As usual duplicated undifferentiated orders are counted once. Put \(m=K+1\) and let
\[
\mathcal D=\{(E,J):U-1<E<U,\quad J=0,\pm1,\ldots,\pm m\}.
\tag{12}
\]
This is precisely the support allowed in the [binomial rank correction](scalar-rank-correction.md). All rows lie strictly in the shaped shell and satisfy \(|J|<E<C\). The union of the previous mixed support and this patch also qualifies.

The additional response row is strictly independent there:
\[
\boxed{\psi|_{\mathcal D}\notin
(\mathcal U+\operatorname{span}\{g\})|_{\mathcal D}.}
\tag{13}
\]
The proof uses growth on a nonphysical analytic continuation solely as an independence argument. It does not apply a physical reserve or a positive kernel estimate at negative energy.

First fix a nonzero integer output spin j. For \(R>|j|\), the complete cosine bracket at output energy \(e=-R\) is a product of hyperbolic cosines minus one. If its two positive arguments are p and q, then
\[
p+q\le\frac{4\pi\sqrt C\sqrt{R+|j|}}{l},
\qquad p^2+q^2\le\frac{8\pi^2(R+|j|)E}{l^2},
\]
for denominator l and input \((E,J)\in\Omega_C\). The elementary estimate
\[
|\cosh p\cosh q-1|\le(p^2+q^2)e^{p+q}
\]
and \(|S(j,J;l)|/l\le1\) make the denominator sum at most a constant times
\[
(R+|j|)E\exp(4\pi\sqrt C\sqrt{R+|j|}).
\]
The input integral \(\int E|\psi|d\omega\) is finite. The continued central term has only nonzero input rows, whose ordinary integrals of \(|\psi|\) are finite. There are finitely many such rows at fixed C. Therefore
\[
\boxed{|(Q\psi)_j(-R)|
=O_{C,j,\psi}\!\left(R e^{4\pi\sqrt C\sqrt R}\right).}
\tag{14}
\]
The constants need not be uniform in the growing family; (13) is a strict finite-scale statement. Normal convergence of the subtracted kernel series on compact complex sets also proves that \((Q\psi)_j\) is entire.

Suppose, towards contradiction, that \(\psi=v+c g\) on \(\mathcal D\), with \(v\in\mathcal U\). An almost-everywhere equality suffices, because the row formulas are continuous on each open interval. For each \(j=1,\ldots,K+1\), the equality on its open energy interval continues to the entire interior formula of v. Since \(g_j=0\), (8) and (14) bound that continuation by the right side of (14) at \(E=-R\).

At fixed energy the interior formula of v is an even polynomial of degree at most \(2K\) in J. Interpolating at the \(K+1\) distinct values \(j^2\) shows that every coefficient of this polynomial has the same bound \(O(R)e^{4\pi\sqrt C\sqrt R}\). Its highest nonzero angular coefficient, at order k, is a linear combination of
\[
\partial_E^{2k}v_{n,C}(E).
\]
Write \(x=1-E/C\) and \(\lambda=4\pi C\). The convergent Bessel formula from [the physical window](physical-window-moment.md) and its fixed-order positive-real large-x expansion give
\[
\partial_E^{2k}v_{n,C}(-R)
=c_{n,k} e^{\lambda\sqrt x}
 x^{n/2+1/4-k}(1+O(x^{-1/2})),
\qquad c_{n,k}\ne0.
\tag{15}
\]
This follows without differentiating an asymptotic remainder. The exact identities are \(\partial_E^sP_l=(-2\pi)^sP_{l-s}\) and \(\partial_E^sQ_l=(-2\pi)^sQ_{l+s}\). Thus the leading term is exactly \(-(2\pi)^{2k}P_{n+1-2k}/d_{n+1}\), to which the fixed-order Bessel expansion applies. Its index is positive for every angular term here. The other compact term has a smaller power, and the transformed Q terms have smaller powers still. All orders and C are fixed during this auxiliary R limit; no growing-order asymptotic is assumed. Also
\[
e^{\lambda\sqrt{1+R/C}}/e^{4\pi\sqrt C\sqrt R}\longrightarrow1.
\]
For fixed k, distinct n have strictly different leading powers. For every angular generator in (11),
\[
n/2+1/4-k\ge32+K+1/4>1.
\]
Thus the largest n in a nonzero highest-angular coefficient contradicts (14). Its coefficient must vanish, and descent first in n and then in k removes all positive angular orders. The remaining distinct undifferentiated windows have \(n\ge32\), hence powers \(n/2+1/4>1\); the same argument removes them. Therefore \(v=0\).

On the scalar patch this leaves \(\psi_0(e)=c\sqrt e\). Equation (8) implies that an entire function equals \((\alpha-c)\sqrt e\) on an open interval. Real analytic continuation to \(e>0\), followed by the limit at zero, gives \(c=\alpha\) and \((Q\psi)_0\equiv0\). Consequently \(\psi_0=\alpha\sqrt e\) on the whole scalar input row, and
\[
\eta=\langle g,\psi\rangle=\alpha C<0,
\]
contrary to \(\eta>0\). This proves (13).

The same proof works for any allowed support containing a scalar open interval and \(K+1\) distinct positive-spin open intervals below C, provided the rows are physical and the indicated interior formulas apply. Even outputs may be used by reflecting the positive-spin intervals. Full-space independence alone would not have established this support-specific claim.

## Exact capacity after all old matches

Take an independent basis \(\phi_1,\ldots,\phi_p\) for
\[
V=(\mathcal U+\operatorname{span}\{g\})|_{\mathcal D}.
\]
Let \(f_0=n_a+r_0\) already satisfy all old equations, and put
\[
e=-\langle\psi,f_0\rangle.
\]
Thus e is the required change of the response overlap to reach zero. Define
\[
\boxed{\Delta_{\mathcal D}
=\inf_{v\in V}\int_{\mathcal D}H_a|\psi-v|\,d\omega>0.}
\tag{16}
\]
Strict positivity follows from (13), since V is finite dimensional and therefore closed in this weighted \(L^1\) space. All functions and weights here are bounded on the finite patch away from spin openings.

Among all real corrections q supported on \(\mathcal D\) that preserve every old moment, the exact extra reserve cost is
\[
\boxed{
\inf_{\substack{\langle\phi_i,q\rangle=0\ \forall i\\
\langle\psi,q\rangle=e}}
\|q/H_a\|_\infty
=\frac{|e|}{\Delta_{\mathcal D}}.}
\tag{17}
\]
For necessity, subtract any \(v\in V\) inside the response pairing. For sufficiency, define the linear functional on \(V+\mathbb R\psi\) that is zero on V and takes value e on \(\psi\). Its norm in weighted \(L^1\) is exactly \(|e|/\Delta_{\mathcal D}\). Hahn–Banach and \((L^1)^*=L^\infty\) give a correction attaining (17). Spin reflection preserves the equations and bound, so an even correction may be chosen. Endpoint values can be zero; there are no atoms.

An additional budget \(\varepsilon\) is therefore sufficient and necessary for the separate correction exactly when \(|e|\le\varepsilon\Delta_{\mathcal D}\). Adding this correction to an existing output uses the triangle inequality for the total reserve budget. The positivity of \(\Delta_{\mathcal D}\) alone gives no useful growing-a bound on this ratio.

## Gram update and a finite certificate

For a directly defined correction set
\[
G_{ij}=\int_{\mathcal D}H_a^2\phi_i\phi_j\,d\omega,
\quad h_i=\int_{\mathcal D}H_a^2\phi_i\psi\,d\omega,
\quad c_\psi=\int_{\mathcal D}H_a^2\psi^2\,d\omega,
\]
\[
s_\psi=c_\psi-h^TG^{-1}h>0,
\qquad \chi_{\mathcal D}=\psi-\sum_i(G^{-1}h)_i\phi_i.
\tag{18}
\]
These are the shell restriction and its weighted Gram matrix, not the whole-band Hilbert Gram matrix. Positivity of \(s_\psi\) follows again from (13). Then
\[
\boxed{q=\frac{e}{s_\psi}H_a^2\chi_{\mathcal D}
\quad\text{on }\mathcal D,\qquad q=0\text{ elsewhere}}
\tag{19}
\]
preserves all old equations and corrects the actual response exactly. Moreover
\[
\boxed{\|q/H_a\|_{L^2(d\omega)}^2=\frac{e^2}{s_\psi},
\qquad
\|q/H_a\|_\infty
=\frac{|e|}{s_\psi}\|H_a\chi_{\mathcal D}\|_\infty.}
\tag{20}
\]
Taking e=1 in (19) gives an analytically defined physical shell direction with every old union and g overlap zero, but with \(\langle\psi,q\rangle=1\). Its completed scalar response has square-root coefficient 12. Rescaling it places such a nonzero response direction inside any positive reserve allowance. This is a strict counterexample to replacing the response equation by the existing input equations; it makes no claim about the actual source residual.

The first equality in (20) is the minimal weighted quadratic correction cost. More generally, if old target vector b and new target \(b_\psi\) are imposed jointly, the augmented minimum quadratic cost is
\[
b^TG^{-1}b+
\frac{(b_\psi-h^TG^{-1}b)^2}{s_\psi}.
\tag{21}
\]
Thus the actual additional row and its incremental cost are unambiguous, but computing only the old g Schur complement does not compute (18).

The certified inverse proxy from [operator compression](operator-compression.md) also gives a bounded test without treating approximate rows as exact. If
\[
\|P^{-1}-\widetilde P^{-1}\|\le e_N,
\qquad \widetilde\psi=\widetilde P^{-1}g,
\]
then
\[
\|\psi-\widetilde\psi\|\le e_N\sqrt C,
\]
\[
\boxed{
|\Delta_{\mathcal D}-\widetilde\Delta_{\mathcal D}|
\le e_N\sqrt C\,\|H_a\|_{L^2(\mathcal D)},
\qquad
|e|\le|\langle\widetilde\psi,f_0\rangle|
+e_N\sqrt C\,\|f_0\|.}
\tag{22}
\]
Here \(\widetilde\Delta\) uses the same old space V. The distance inequality is the reverse triangle inequality for the quotient norm, followed by Cauchy–Schwarz on the patch. A positive certified lower bound on the first quantity and an upper bound on the second would turn (17) into a finite actual-response budget certificate. Neither has been numerically evaluated in this note.

## Scope

The actual square-root response can be matched on the existing support while retaining the entire union and the input rank equation. This is a strict finite-scale feasibility statement for one additional linear equation, with exact cost formulas. It does not inherit the old exponentially small rank-correction cost: the new denominator \(\Delta_{\mathcal D}\), the Schur complement \(s_\psi\), and the actual residual are different quantities. Their quantitative control is the remaining task. Even successful response cancellation leaves the analytic part of the spatial output, the true threshold, and complete spectral feasibility to be checked separately.

## Review

Two independent full-note audits passed, with secondary checks of the support-specific independence and the capacity/Gram identities. They verified the uniform negative margin, the complete subtracted kernel bound at negative energy, the exact Bessel derivative identities, the finite-spin interpolation, the scalar-origin contradiction, the weighted dual norm, and every factor in the inverse-proxy error. The proof uses fixed-order Bessel asymptotics only in an auxiliary limit at each fixed finite scale. No numerical operator, source residual, capacity, or correction coefficient has been evaluated. Local links, control characters, and whitespace were checked after the final revisions.
