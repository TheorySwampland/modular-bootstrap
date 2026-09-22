# A balanced spin matrix for weighted angular correction

Date: 2026-09-23. The common tilted Rodrigues density reduces simultaneous angular correction to a signed one-dimensional triangular matrix followed by an explicitly controlled spin Vandermonde matrix. The latter costs at most a constant to the number of rows, even when that number grows linearly with a. At linear rank, the unresolved quantity is the inverse of the signed energy matrix applied to the actual source defect. This note gives its exact entries and target, a sufficient rate criterion, and the global-regularity qualification required for a growing null family.

The continuation below proves a simultaneous reserve bound for R=floor(a^(1/4)) globally closed angular rows, and a variant preserving the previously cancelled fixed thermal and angular rows. The linear-rank criterion and full inverse energy remain unresolved. Growing window orders are treated by a separate uniform argument, not by reusing a fixed-order asymptotic.

## Common density and physical row

Use the benchmark and common interval of [weighted angular correction](weighted-angular-correction.md):
\[
b=a/10,\quad B=a/5,\quad C=a/4,\quad L=\lfloor7a/10\rfloor,\quad
N=L+1,\quad K=N+1,
\]
\[
\alpha=2001/10000,\quad v_+=2499/10000,\quad
I=(l,u)=(\alpha a,v_+a),\quad d=(v_+-\alpha)a,
\]
\[
\sigma=\frac{4\pi}{\sqrt{v_+}+\sqrt\alpha},\quad
W(E)=e^{\sigma(E-l)}[(E-l)(u-E)]^K,\quad
Z=d^KK!,\quad h=Z^{-1}\partial_E^NW.
\tag{1}
\]
All densities below vanish outside I. Let \(j_1,\ldots,j_M\) be distinct positive integers, \(J_*\ge\max_i j_i\), and suppose
\[
J_*^2<a^2/12500.
\tag{2}
\]
For real coefficients c define the physical numerator
\[
q_{\pm j_i}(E)=\frac{c_i}{2}\sqrt{E^2-j_i^2}\,h(E),
\qquad q_J=0\quad\text{on the other rows}.
\tag{3}
\]
There is no scalar row. Since \(d\omega_J=dE/\sqrt{E^2-J^2}\), each individual ordinary density is \(c_i h/2\). Consequently every degree-at-most-L ordinary row moment vanishes. If
\[
\sum_{i=1}^M c_i=0,
\tag{4}
\]
then the complete energy pushforward of q is zero. Thus q preserves every energy-only pairing, not just finitely many thermal windows, and preserves the scalar row g.

Condition (2) is precisely sufficient for the common lower endpoint: \(B+J_*^2/(4B)<\alpha a\). The upper endpoint is below C and hence below every upper shaped boundary. Also \(J_*/a<1/100\), so \(E-J_*>19a/100\) on I. The numerators are Hilbert at each fixed a and their induced measures have no endpoint atom.

The reserve comparison is uniform in the row count:
\[
\begin{split}
D_a(J_*)&=2\pi a\left[2\sqrt\alpha-
\sqrt{\alpha+J_*/a}-\sqrt{\alpha-J_*/a}\right],\\
0\le D_a(J_*)&\le20J_*^2/a,\\
\boxed{\|q/H_a\|_\infty
&\le\tfrac12e^{20J_*^2/a}\|c\|_\infty
\|Eh/H_{a,0}\|_\infty.}
\end{split}
\tag{5}
\]
Indeed the logarithmic reserve loss decreases with E and increases with \(|J|\). The second-difference estimate from the fixed-row theorem gives
\(D_a(J_*)\le \pi J_*^2/[2a(19/100)^{3/2}]<20J_*^2/a\).
The factor one half and the maximum over disjoint rows explain the absence of a row-count factor.

Write \(P_a=\|Eh/H_{a,0}\|_\infty\). The previously proved finite Cauchy estimate implies
\[
\limsup a^{-1}\log P_a\le R_{\rm probe}
=-4\pi\sqrt\alpha+\frac{c_0^2}{8\theta},
\quad \theta=7/10,\quad c_0=\sigma(v_+-\alpha).
\tag{6}
\]

## Exact angular polynomial

For a chosen window order \(\nu\), put \(v=v_{\nu,C}\) and
\[
\Psi_J=J^4v^{(4)}+6EJ^2v^{(3)}+9J^2v'',
\quad
\mathsf D_J=\tfrac14-E\partial_E+(J^2-E^2)\partial_E^2,
\quad W_{r,J}=\mathsf D_J^r\Psi_J.
\tag{7}
\]
These are the established angular operator and its Laplacian successors. On I all expressions are ordinary analytic functions, regardless of the global cutoff regularity. For the global modular-null interpretation see the separate closure section below.

Write \(s=J^2\), \(\mathsf A=\tfrac14-E\partial_E-E^2\partial_E^2\), and
\[
W_{r,J}(E)=\sum_{p=1}^{r+2}s^p F_{r,p}(E).
\]
The exact initial values and recurrence are
\[
F_{0,1}=6Ev^{(3)}+9v'',\quad F_{0,2}=v^{(4)},
\qquad
\boxed{F_{r+1,p}=\mathsf A F_{r,p}+\partial_E^2F_{r,p-1},}
\tag{8}
\]
with missing indices zero. In particular
\[
\boxed{F_{r,r+2}=v^{(2r+4)}.}
\tag{9}
\]
More economically, write \(F_{r,p}=\sum_t c^{(r)}_{p,t}E^t v^{(t+2p)}\). Starting with \(c^{(0)}_{1,0}=9\), \(c^{(0)}_{1,1}=6\), \(c^{(0)}_{2,0}=1\), all remaining entries follow by rational arithmetic:
\[
\begin{split}
c^{(r+1)}_{p,t}={}&(\tfrac14-t^2)c^{(r)}_{p,t}
-(2t-1)c^{(r)}_{p,t-1}-c^{(r)}_{p,t-2}\\
&+c^{(r)}_{p-1,t}+2(t+1)c^{(r)}_{p-1,t+1}
+(t+1)(t+2)c^{(r)}_{p-1,t+2}.
\end{split}
\tag{8a}
\]
Out-of-range indices mean zero. For \(p\ge2\), only \(t\le2r+4-2p\) occurs; for \(p=1\), only \(t\le2r+1\) occurs. Thus every entry in (8) is an explicit finite polynomial-derivative sum. The scalar row vanishes identically and all rows are even in J.

Define the exact signed energy entries
\[
A_{r,p}=\int_I F_{r,p}(E)h(E)\,dE
=\frac{(-1)^N}{Z}\int_I W(E)\partial_E^N F_{r,p}(E)\,dE.
\tag{10}
\]
The endpoint vanishing in (1) justifies all N integrations by parts. For a monomial appearing in (8), its contribution is explicitly
\[
\int_I E^b v^{(k)}h\,dE
=\frac{(-1)^N}{Z}
\sum_{t=0}^{\min(b,N)}\binom Nt\frac{b!}{(b-t)!}
\int_I W E^{b-t}v^{(N+k-t)}\,dE.
\tag{11}
\]
Thus large product-rule terms, such as the term proportional to N in the first angular correction, remain present. Formula (11) is also an exact finite evaluation specification. Neither absolute values inside the sum nor a leading derivative can replace the signed entries.

For raw spin moments \(m_p=\sum_i c_i j_i^{2p}\), the complete angular pairing is
\[
\boxed{\langle W_r,q\rangle=\sum_{p=1}^{r+2}A_{r,p}m_p.}
\tag{12}
\]
The pairing is unchanged if W is restricted to \(\Omega_C\), since q is supported inside that region.

## Actual source target

Let \(f_a=n_a+r_a+q_a^g\) be the actual profile of [spin shell cost](spin-shell-cost.md) and [spin shell rank](spin-shell-rank.md). One may also include any scalar correction, since every row in (7) is scalar-zero. For a well-defined global row set \(U_r=\mathbf1_{\Omega_C}W_r\) and
\[
 d_r=\langle U_r,f_a\rangle.
\tag{13}
\]
There is an exact full-source representation. Let \(\Pi_{J,L}\) be ordinary-dE Legendre projection on the shaped output interval \(I_{a,J}\) from spin shell cost. Then
\[
\boxed{d_r=
\sum_{0<|J|\le b}\int_{|J|}^{b}
 n_{a,J}(F)\left[
 W_{r,J}(F)-(\Pi_{J,L}W_{r,J})(F)
 \right]d\omega_J(F).}
\tag{14}
\]
The projection uses W on the full shaped shell, including its possible portion above C; replacing it by a scalar interval or dropping that portion would change the target. Formula (14) follows directly from the exact Legendre reproducing density, with its negative sign. Every source row and every term is finite at fixed a. The source is the actual signed vacuum deletion, including its full arithmetic remainder. No positivity of the bracket or denominator-one replacement is assumed.

If only an interior test is considered, define \(U_r=\mathbf1_{E<C}W_r\) instead and use this same U in both terms of the projection identity. This is a different target and is not a global modular-null assertion. The algebraic matrix (10) on I is the same.

Any existing balanced correction can be incorporated by replacing d with the actual remaining defect. The matrix does not presume that such a residual is small.

## Spin interpolation without a power-of-a loss

For an integer step s choose
\[
j_i=si,\quad 1\le i\le M,\quad J_*=sM,\qquad
x_i=(j_i/J_*)^2=(i/M)^2.
\]
Define normalized spin moments \(\mu_p=\sum_i c_i x_i^p\), \(0\le p<M\). The Vandermonde matrix \(V_{p,i}=x_i^p\) is invertible. Its cardinal denominator is exactly
\[
\prod_{k\ne i}(x_i-x_k)
=\frac{(-1)^{M-i}(M-i)!(M+i)!}
{2i^2M^{2M-2}}.
\tag{15}
\]
The coefficient sum in absolute value of the cardinal numerator is \(\prod_{k\ne i}(1+x_k)\le2^{M-1}\). Since
\((M-i)!(M+i)!\ge(M!)^2\) and \(M!\ge(M/e)^M\),
\[
\boxed{\|V^{-1}\|_{\infty\to\infty}\le(2e^2)^M.}
\tag{16}
\]
This directly controls c for arbitrary signed moment data; it is not an entrywise positivity assumption. The exact balance condition is \(\mu_0=0\).

Combining (5) and (16) gives
\[
\boxed{\|q/H_a\|_\infty
\le\tfrac12 P_a
\exp\{20s^2M^2/a+M\log(2e^2)\}\,\|\mu\|_\infty.}
\tag{17}
\]
For fixed s and \(M=o(a)\), the additional factor here is subexponential. For \(s=1\) and \(M\le a/200\), its logarithm is at most \(7a/500\), using \(\log2<7/10\). This is a proved growing-row bound for the geometric and interpolation parts, not for the entire angular correction.

If the Gaussian spin coordinate \(z_i=j_i^2/a\) is preferred, the inverse bound for s=1 gains at most
\[
\max\{1,(a/M^2)^{M-1}\}\le e^{2\sqrt a/e}.
\tag{18}
\]
Indeed \(M[\log(a/M^2)]_+\le2\sqrt a/e\). Thus this change of normalization also creates no exponential-in-a cost for sublinear M.

## Triangular radial problem

To match R angular rows \(r=0,\ldots,R-1\), take \(M=R+2\) spin pairs and impose the additional harmless condition \(\mu_1=0\), alongside \(\mu_0=0\). Set
\[
T_{r,q}=J_*^{2(q+2)}A_{r,q+2},
\qquad 0\le q\le r<R,
\quad T_{r,q}=0\quad(q>r).
\tag{19}
\]
Then the exact matching equations are
\[
\boxed{T(\mu_2,\ldots,\mu_{R+1})^{\mathsf T}=-d.}
\tag{20}
\]
The diagonal is
\[
\boxed{T_{r,r}=J_*^{2r+4}\frac1Z
\int_I W(E)S_{\nu,N+2r+4}(E)\,dE,\qquad
S_{\nu,k}=(-1)^kv_{\nu,C}^{(k)}.}
\tag{21}
\]
Whenever these pivots are nonzero, the whole system is invertible. More explicitly, adjoining the two rows \(\mu_0,\mu_1\) to the angular equations gives determinant
\[
\det V\prod_{r=0}^{R-1}T_{r,r}\ne0.
\tag{22}
\]
Distinct angular degrees alone would not justify invertibility with only the minimal R+1 spin pairs. The extra first-moment constraint gives the triangular factorization and avoids that unsupported determinant claim.

Equations (17) and (20) yield the finite, actual-source bound
\[
\boxed{\|q/H_a\|_\infty
\le\tfrac12P_a e^{20s^2M^2/a}(2e^2)^M
\|T^{-1}d\|_\infty.}
\tag{23}
\]
This quantity retains the cancellations between different angular source targets. Bounding each source entry and dividing by its own diagonal does not bound \(T^{-1}d\).

There is a useful genuine growing-rank statement for the interior tests at fixed \(\nu=64\). If \(R\le a/100\), then, for sufficiently large a, all derivative ratios \((N+2r+4)/a\) lie in \([2/3,3/4]\). The uniform fixed-window-order formula (13) of weighted angular correction has positive prefactor on the entire common interval. Therefore every pivot in (21) is positive, uniformly in its index in this range, and these interior tests have full matrix rank. Subject also to the physical support condition (2), this establishes exact finite-a solvability for a linearly growing number of interior constraints; for example, take M=R+2 with M/a tending to 1/200. The larger algebraic range R≤a/100 is a pivot statement and does not override the support condition. It does not estimate (23) and does not make these high successors global Hilbert null rows.

## An explicit rate target

The remaining estimate can be stated without a normalization ambiguity. Use the positive reference
\[
\mathcal I_a=\frac1Z\int_I W S_{64,N}\,dE,
\qquad
S=4\pi/\sqrt{10}+\pi(\sqrt{3/5}-1),
\]
whose lower rate \(J_{\rm mid}\) is already proved. This is a reference scalar, also when the angular matrix itself uses a different window order. Define
\[
\mathcal B_{r,q}=\frac{T_{r,q}}{\mathcal I_a a^{2r+4}},
\qquad
\widehat d_r=\frac{d_r}{e^{Sa}a^{2r+4}},
\qquad
\Gamma_a=\|\mathcal B^{-1}\widehat d\|_\infty.
\tag{24}
\]
These definitions are exact whenever T is invertible. They give
\(\|T^{-1}d\|_\infty=e^{Sa}\Gamma_a/\mathcal I_a\).
If \(M/a\to\delta\), \(s\) is fixed, and \(s\delta<1/\sqrt{12500}\), then (23) proves
\[
\limsup a^{-1}\log\|q/H_a\|_\infty
\le S+R_{\rm probe}-J_{\rm mid}
+20s^2\delta^2+\delta\log(2e^2)
+\limsup a^{-1}\log\Gamma_a.
\tag{25}
\]
The already reviewed strict margin is
\[
J_{\rm mid}-R_{\rm probe}-S>255029/1750000.
\tag{26}
\]
For instance, at \(s=1,\delta=1/200\), the proved spin loss is below \(7/500\). Thus a concrete sufficient missing estimate is
\[
\limsup a^{-1}\log\Gamma_a
<\frac{255029}{1750000}-\frac7{500}.
\tag{27}
\]
It would retain a negative relative rate for this simultaneous correction. Neither (27), a uniform lower singular-value bound for \(\mathcal B\), nor an equivalent target-specific bound is proved here. For a growing window order all its changes to the actual source and radial capacity are included in \(\Gamma_a\); equation (26) does not claim those changes are negligible.

## Global null qualification

The fixed-order-64 window is not a smooth global generator for arbitrarily many Laplacian successors. Near C its compact part has a nonzero multiple of \((C-E)_+^{64}\). The principal E-derivative term of (7) is
\[
J^4(J^2-E^2)^r v^{(2r+4)}.
\tag{28}
\]
At r=31 it produces a nonzero delta derivative at C on any fixed nonzero row with \(|J|<C\). Lower derivative terms and the adjacent order-65 compact seed cannot cancel that highest delta derivative. Thus the formal order-64 tower beyond this point is not a family of ordinary global Hilbert rows. Its valid interior pairing formula must not be substituted for a global energy witness.

There is a sufficient closure route for every finite R, separately at each a. Choose
\[
\nu\ge64+8R,\quad
m=2R+12,\quad H=2R+4,\quad K_{\rm osc}=4R+20.
\tag{29}
\]
The compact seed then belongs to \(\operatorname{Dom}\mathcal L^{K_{\rm osc}}\). The same Laguerre coefficient and derivative bounds used in [scalar shell energy](scalar-shell-energy.md) give convergence in weighted \(C^H\) with weight \((1+E)^m\): the squared summability exponent is \(2(m+H-K_{\rm osc})=-8\). Correcting each odd finite sum at the origin preserves that convergence. The physical polynomial coefficients have degree at most \(2R+4\), so the induced errors are bounded by \(o(1)(1+E)^{-8}\) on the pure cone. Scalar rows vanish, and the inherited measure and column-kernel bounds pass all identities to the limit. Composing with the invariant Laplacian proves the exact modular-null identity for every row \(r<R\).

The same displayed H and polynomial-degree bounds also cover the endpoint r=R, which is used in (47). This supplies legitimate global rows for the matrix, including when R grows with a. Closure alone does not prove their pivots nonzero or estimate \(\Gamma_a\). In this regime \(\nu\) also grows. The fixed-\(\nu\) Bessel expansion establishing the interior rank statement and reference capacity cannot be reused for those entries without a new uniform argument.

## Conclusion and review

The exact recurrence (8), signed integrals (10)–(11), full-source projection target (14), and triangular solve (20) specify a reproducible finite matrix without evaluating any continued central kernel. Actual source evaluation is still required; no source truncation error has been discarded. The spin part has a uniform exponential cost estimate and the common physical support remains valid for a small positive linear row count. For linear rank the unresolved analytic task is a specific signed radial inverse estimate, together with nonvanishing pivots for an order-raised global null family. The separate continuation below closes a sublinear case.

Two independent full-note reviews and the root review passed equations (1)–(29), including (8a), the exact actual-source projection above C, physical support qualification, matrix factorization and rate normalization, fixed-order interior rank, and growing-order global closure. The source cutoff b was made explicit and the physical support qualification was added during review. A finite standard-library Fraction replay checked the first successor against its established formula and the leading coefficient and degree bounds through r=11; this is finite arithmetic evidence, not a uniform asymptotic check. No quadrature, parameter scan or inverse-energy computation is used. The reduction through (29) is frozen; any stronger growing-rank estimate requires a separately reviewed argument.

## Sublinear growing family

The following continuation closes a sublinear case of the radial estimate. It uses the actual source and increases the window order so that the complete family remains globally modular-null. The linear-rank criterion (27) remains unresolved.

Set
\[
R=\lfloor a^{1/4}\rfloor,\qquad \nu=64+8R.
\tag{30}
\]
For all sufficiently large a there is a real correction on the spin pairs \(\pm1,\ldots,\pm(R+2)\), of the form (3), which cancels all actual defects (13) for \(r=0,\ldots,R-1\), preserves every ordinary row moment through L, every energy-only pairing and g, and obeys
\[
\boxed{\limsup a^{-1}\log\|q/H_a\|_\infty
\le S+R_{\rm probe}-J_{\rm mid}
<-255029/1750000<-1/10.}
\tag{31}
\]
The theorem concerns these angular rows built from the same raised-order window \(v_{\nu,C}\). It does not assert cancellation of angular rows built from every window order or a full energy bound. A version retaining the previously cancelled order-64 row is given below, with its different successor index set stated explicitly.

### Uniform normalizer

Let \(\lambda=\pi a\). The Poisson integral [DLMF 10.32.2](https://dlmf.nist.gov/10.32.E2), differentiated using \(I_\nu'=I_{\nu+1}+\nu I_\nu/\lambda\), gives the exact positive identity
\[
\boxed{d_\nu(\lambda)=
\frac{(\nu+1/2)e^\lambda}{\sqrt{2\pi}\lambda^{3/2}}
\mathbb E\left[(1-X/(2\lambda))_+^{\nu-1/2}\right],
\qquad X\sim\operatorname{Gamma}(\nu+3/2,1).}
\tag{32}
\]
To see the normalization directly, insert \(1-t\) in the Poisson integral for \(I_\nu\) and substitute \(x=\lambda(1-t)\); the remaining power is \(x^{\nu+1/2}\). For \(\nu\ge2\), Bernoulli's inequality on \([0,1]\), followed by the zero extension, proves
\[
1-\frac{(\nu-1/2)(\nu+3/2)}{2\lambda}
\le\mathbb E[(1-X/(2\lambda))_+^{\nu-1/2}]\le1.
\tag{33}
\]
The left affine function is negative beyond the cutoff, so the lower bound is global. Thus the normalizer has relative error \(O((\nu+1)^2/a)\), uniformly for (30); the same is true at order \(\nu+1\). There is no subtraction of two independently approximated, nearly equal Bessel functions.

### Uniform high derivative

Write \(X_E=1-4E/a\), \(\eta=k/a\), and use the functions \(D_\eta,q_\eta,F_\eta\) from weighted angular correction. On the common interval, for \(k=N+2,\ldots,N+2R+4\), one has eventually \(2/3\le\eta\le3/4\) and \(5/4<q_\eta<3\). The uniform large-order expansion [DLMF 10.41.3 and 10.41.7](https://dlmf.nist.gov/10.41#ii) gives
\[
Q_k(X_E)=\frac{e^{aF_\eta(X_E)}}{\sqrt{2\pi aD_\eta(X_E)}}[1+O(a^{-1})].
\]
Both \(\eta\) and \(X_E\) stay in positive compact intervals. Since
\(\partial_\eta F_\eta=\log q_\eta\) and
\(\partial_\eta^2F_\eta=-1/D_\eta\), Taylor expansion gives, uniformly for \(|c|\le\nu+2\),
\[
Q_{k+c}(X_E)=Q_k(X_E)q_\eta(X_E)^c
\left[1+O\left(\frac{(|c|+1)^2}{a}\right)\right].
\tag{34}
\]
The squared-shift remainder tends to zero in (30). No fixed-shift formula is being extrapolated to this range without its Taylor remainder.

Let \(m=2\nu+1\) and \(\mathcal A_\nu(q)\) be the positive adjacent factor in weighted angular correction. Its four unsigned monomials have sum \(\mathcal A_\nu^{\rm abs}\). For \(\nu\ge64\) and \(5/4\le q\le3\), elementary comparison gives
\[
\frac{q^{\nu+1}}{5(2\nu+3)}\le\mathcal A_\nu(q)
\le\mathcal A_\nu^{\rm abs}(q)
\le\frac{7q^{\nu+1}}{2\nu+3},
\qquad \mathcal A_\nu^{\rm abs}/\mathcal A_\nu\le35.
\tag{35}
\]
For the lower bound, retain the positive term
\(q^{\nu+1}[q/(m+2)-1/m]\); its bracket is at least \(1/[5(m+2)]\) for \(m\ge129\). The remaining two small monomials have positive difference. The upper bound follows by factoring \(q^{\nu+1}/(m+2)\). Thus adjacent cancellation is uniformly bounded, including at the growing order.

Apply (33)–(35) to the exact four-Q identity (11) of weighted angular correction. It yields the uniform formula
\[
S_{\nu,k}(E)=(2\pi)^k\,2\pi^{3/2}aD_\eta(X_E)^{-1/2}
\mathcal A_\nu(q_\eta(X_E))e^{a(F_\eta(X_E)-\pi)}
\left[1+O\left(\frac{(\nu+2)^2}{a}\right)\right].
\tag{36}
\]
All these derivatives are eventually positive. Comparing with the fixed-order reference \(S_{64,N}\), Taylor expanding in \((k-N)/a\), and using (35), gives a constant C independent of a, r and E such that
\[
\boxed{e^{-CR}\le\frac{S_{\nu,k}(E)}{S_{64,N}(E)}\le e^{CR}
\quad(E\in I,\quad N+2\le k\le N+2R+4).}
\tag{37}
\]
Here \(\nu=O(R)\), \(\log\mathcal A_\nu=O(R)\), \(k-N=O(R)\), and \(R^2/a\to0\). The same bounds hold after integrating against \(W/Z\). In particular every pivot in (21) is positive for the globally closed family (30).

The primary formulas in this subsection were checked on 2026-09-23. Only their uniform positive-argument compact-range form is used.

### Entry and triangular inverse

Let \(C_r=\sum_{p,t}|c^{(r)}_{p,t}|\). The rational recurrence (8a) gives
\[
C_0=16,\qquad C_{r+1}\le18(r+1)^2C_r,
\qquad C_r\le16\,18^r(r!)^2.
\tag{38}
\]
Indeed every input monomial of degree \(t\le2r+1\) contributes at most \(2(t+2)^2\) in coefficient sum. In the product rule (11),
\[
\sum_{j=0}^{\min(N,t)}\binom Nj(t)_j E^{t-j}
\le(E+N)^t\le(2a)^t
\quad(E\in I)
\tag{39}
\]
for all sufficiently large a; the first inequality uses \((N)_j\le N^j\). All derivative indices there lie in the range of (37). Therefore, uniformly for \(r\le R\),
\[
|A_{r,p}|/\mathcal I_a\le e^{C R\log a},\qquad
A_{r,r+2}/\mathcal I_a\ge e^{-CR}.
\tag{40}
\]
Including powers \(J_*^{2p}\) with \(J_*\le R+3\), both the entries and reciprocal diagonal entries of \(T/\mathcal I_a\) are bounded by \(e^{C R\log a}\). Divide each row by its diagonal. If \(H=C R\log a\), the resulting strictly lower triangular part has infinity norm at most \(R e^{2H}\). Its inverse is a finite sum of its first R powers, so
\[
\boxed{\|(T/\mathcal I_a)^{-1}\|_{\infty\to\infty}
\le\exp(C'R^2\log a).}
\tag{41}
\]
This deliberately coarse bound handles arbitrary signed targets and all cancellations. It is a matrix estimate, not a diagonal-capacity inference.

### Uniform actual-source bound

The source and shell parts of the actual target can both be bounded uniformly in this order range. On the source, \(X_E\in[3/5,1]\). Every physical derivative needed for \(r\le R\) has order at most \(2R+4<\nu\), so exact P/Q differentiation uses only nonnegative integer orders bounded by \(\nu+2R+6=O(R)\). For real positive arguments, \(|I_m(z)|\le I_0(z)\le e^z\); powers \(X_E^{\pm m/2}\) cost at most \(e^{CR}\). Equations (33), (38), and the physical coefficient degree at most \(2r+4\) imply
\[
|W_{r,J}(E)|\le e^{C R\log a}
 e^{\pi a(\sqrt{1-4E/a}-1)}
\quad(0<E\le b,\ |J|\le E).
\tag{42}
\]
The actual vacuum bound is \(|n_{a,J}(E)|\le1100aE e^{4\pi\sqrt{aE}}\). The exponent
\(4\pi\sqrt x+\pi(\sqrt{1-4x}-1)\) increases on \([0,1/10]\), with maximum S. The cumulative reference-measure bound for \(E\,d\mu\) absorbs all rows, including the spin-edge singularity. Thus the absolute actual-source pairing is at most \(e^{Sa+C R\log a}\).

For the retained ordinary output, repeat the established ellipse argument in [spin shell angular](spin-shell-angular.md), with the same \(\chi=4071/10000\), ellipse parameter 6, and \(|E|<a/3\). The positive entire P/Q series give
\(|P_m(X)|\le\chi^{m/2}e^{\pi a\sqrt\chi}\) and
\(|Q_m(X)|\le\chi^{-m/2}e^{\pi a\sqrt\chi}\)
on \(|X|\le\chi\). Equations (33) and (38) then bound the entire angular continuation by
\[
e^{C R\log a}e^{\pi a(\sqrt\chi-1)}.
\]
Above C the physical compact-seed defect has \(-99/2500\le X<0\). Since \(|J_m(z)|\le1\) for real z and integer m, the same argument bounds this defect by \(e^{C R\log a-\pi a}\). No cutoff distribution occurs in this derivative range. The exact Legendre coefficients and full actual-source coefficient bounds from the canonical theorem therefore give
\[
|\langle W_r,r_a^{\ne0}\rangle|
\le e^{C R\log a}(e^{T_0a}+e^{T_{\rm cut}a}),
\]
\[
T_0=S_0+\pi(\sqrt\chi-1)+\tfrac7{10}\log(R_0/6),\qquad
T_{\rm cut}=S_0+\tfrac7{10}\log R_0-\pi,
\tag{43}
\]
where \(S_0=4\pi/\sqrt{10}\) and R₀ is the extrapolation constant in spin shell cost. Both exponents are strictly below S by the already proved angular estimates. Scalar additions pair to zero exactly. Hence, uniformly for the required rows,
\[
\boxed{\max_r|d_r|\le e^{Sa+C R\log a}.}
\tag{44}
\]
This bound uses the full actual source throughout; its remainder is included in the inherited vacuum estimate. It does not require an asymptotic sign or leading constant for the growing-order defect.

Combining (41), (44), and \(R^2\log a=o(a)\) gives
\(\|T^{-1}d\|_\infty\le e^{Sa+o(a)}/\mathcal I_a\).
The support condition (2) holds eventually, and the spin factor in (17) is subexponential. The established lower rate of \(\mathcal I_a\) and (6) prove (31).

### Preserving the fixed angular match

There is a useful alternative that retains the exact order-32 thermal and order-64 angular cancellations already achieved by [weighted angular correction](weighted-angular-correction.md). Begin with
\(f_a^+=f_a+t_a^{\rm th}+t_a^{\rm ang}\).
Keep (30), take M=R+3, and impose
\[
\mu_0=\mu_1=\mu_2=0.
\tag{45}
\]
The correction then pairs to zero with every test of the form
\(J^2A(E)+J^4B(E)\) on its common support, for any defined A and B. In particular it leaves the original order-64 angular equation unchanged. It also preserves every energy-only test and g.

Match the raised-order successors \(r=1,\ldots,R\), using the triangular variables \(\mu_3,\ldots,\mu_{R+2}\). The pivots are the same positive integrals from (37), now with indices up to \(N+2R+4\), and the inverse bound (41) is unchanged. The actual target is
\[
d_r^+=d_r+\langle W_r,t_a^{\rm ang}\rangle,
\qquad 1\le r\le R.
\tag{46}
\]
The scalar thermal addition contributes zero. The fixed angular correction has coefficient bounded by
\(\operatorname{poly}(a)e^{Sa}/\mathcal I_a\), using its exact negative denominator and actual-source target. Its density is the same h on pairs 1 and 2. Formula (40) therefore bounds its contribution in (46) by \(e^{Sa+C R\log a}\). Thus (44) and (31) hold for this alternative as well.

Consequently the fully corrected profile satisfies the previously cancelled thermal and order-64 angular equations and all R new raised-order equations
\[
\boxed{\langle\mathbf1_{\Omega_C}\mathsf D^r\Psi_{\nu,C},
 f_a^++q_a\rangle=0\quad(1\le r\le R),}
\tag{47}
\]
while preserving ordinary degree L and g. The new raised-order r=0 equation is not among (47); (45) makes the correction blind to it. The total additional relative rate remains below \(-1/10\), and adding these directions leaves the baseline total output rate below \(-391/10000\). Every assertion is eventual in a; no finite onset is certified.

The growth \(R=a^{1/4}+O(1)\) and the raised window order are essential parts of this statement. It does not resolve the linear-rank criterion, the complete null space, the inverse-response row or total energy. Other unmatched witnesses and the full inverse energy remain uncontrolled.

### Continuation review

Two independent full-note reviews and the complete root review passed equations (30)–(47). They checked the exact positive normalizer expectation, uniform growing-shift derivative comparison, bounded relative adjacent cancellation, signed triangular inverse estimate, actual-source and physical-cutoff bounds, and the variant preserving the previously cancelled angular row. During review the maximum shifted Q order was corrected to ν+2R+6, the already sufficient closure range was explicitly extended through r=R, one missing LaTeX spacing command was restored, and the scope wording was updated. No mathematical issue remains. Local links, whitespace and control characters were checked. The note is frozen after review. No numerical source approximation, parameter scan or inverse-energy computation is used.
