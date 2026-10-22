# Elliptic row projection obstruction

Protecting all old forbidden elliptic jets separately on a fixed spin row can suppress a new physical Laguerre direction by $\exp[-\tfrac12N\log N+O(N)]$ on a window of width $O(\sqrt N)$ around $bE=2N$. This note proves that statement with an explicit residual and with the actual node mass retained in the Gram estimate.

The result is rowwise. It does not give an obstruction to a globally coupled construction using several spin rows, does not assume any spacing or density of actual spectral nodes, and does not supply a lower bound for a global Jacobian. The full two-variable Laguerre space is not replaced by this one-variable restriction.

## Convention

Set $b=\pi\sqrt3$, $t=bE$, and $z=bJ$. Write

$$
\mathcal P_{mn}^{J}(t)=P_{mn}(t/b,J),\qquad
Q_{mn}^{J}(E)=e^{-bE}P_{mn}(E,J).
$$

The forbidden indices satisfy $m-n\not\equiv0\pmod3$. Let

$$
S_K(J)=\operatorname{span}\{\mathcal P_{mn}^{J}:m+n\le K, m-n\not\equiv0\pmod3\}.
$$

The exact generating function in [elliptic-laguerre-constraint.md](elliptic-laguerre-constraint.md) implies that the same space is spanned by the uncoupled products

$$
U_{mn}^{J}(t)=L_m^{-1/2}(t+z)L_n^{-1/2}(t-z).
\tag{1}
$$

More precisely,

$$
U_{mn}^{J}
=\sum_{\ell=0}^{\min(m,n)}c_\ell\mathcal P_{m-\ell,n-\ell}^{J},\qquad
c_\ell=\frac{\binom{2\ell}{\ell}}{4^\ell}\le1.
\tag{2}
$$

This is a triangular change of basis, and every index on the right has the same forbidden residue $m-n$. In particular, the new direction used below is a finite combination of physical jets with coefficients at most one. No monic or factorial rescaling of that direction is used. Coefficients of the old combination used for projection are unrestricted.

## Exact old row span

For every $K\ge1$,

$$
S_K(J)=\mathbb R[t]_{\le K}\quad(J\ne0).
\tag{3}
$$

Indeed, $\mathcal P_{10}^{J}-\mathcal P_{01}^{J}=-2bJ$ supplies a nonzero constant. For every degree $k\ge1$, choose

$$
(m_k,n_k)=
\begin{cases}
((k+1)/2,(k-1)/2),&k\text{ odd},\\
(k/2+1,k/2-1),&k\text{ even}.
\end{cases}
\tag{4}
$$

These pairs have difference one or two, so are forbidden, and $U_{m_kn_k}^{J}$ has degree exactly $k$. Their leading coefficients give a triangular completion of the constant to all degrees through $K$.

At $J=0$, define the normalized Laguerre functional

$$
\ell(p)=\frac1{\sqrt\pi}\int_0^\infty p(t)t^{-1/2}e^{-t}\,dt.
$$

Then the exact exceptional row span is

$$
S_K(0)=\{p\in\mathbb R[t]_{\le K}:\ell(p)=0\}.
\tag{5}
$$

Every forbidden product in (1) has $m\ne n$, so Laguerre orthogonality gives zero $\ell$-moment. Conversely, the $K$ products in (4) have distinct degrees $1,\ldots,K$ and lie in this kernel, which has dimension $K$. This proves (5).

Thus if $L=N-D\ge1$, the quotient $S_N(J)/S_L(J)$ has dimension exactly $D$ on every row. On a nonzero row the old constraints already contain every polynomial of degree at most $L$; on the zero row they contain the entire codimension-one Laguerre-moment kernel through that degree.

## Explicit protected direction

Assume $N\ge3$, $1\le D\le N-2$, and $L=N-D$. Use the balanced pair $(m,n)=(m_N,n_N)$ from (4), and put

$$
U(t)=U_{mn}^{J}(t),\qquad t_0=2N.
$$

Consider actual nodes on the chosen row lying in

$$
|t-t_0|\le w,
\tag{6}
$$

with $w>0$. Only allowed nodes are considered; no assumption is made that the whole window is physically populated.

The roots of $L_k^{-1/2}$ lie in $(0,4k)$. One elementary proof uses its monic three-term recurrence: the associated $k\times k$ symmetric Jacobi matrix has diagonal $2i+1/2$ and off-diagonal $\sqrt{(i+1)(i+1/2)}$, and its Gershgorin upper bound is less than $4k$. Positivity of the orthogonality measure puts all roots above zero. Since $\max(m,n)\le N/2+1$, every root $r_i$ of $U$ satisfies

$$
|t_0-r_i|\le A:=2N+|bJ|+4.
\tag{7}
$$

The leading coefficient of $U$ is $(-1)^N/(m!n!)$. Write its Taylor expansion about $t_0$ as $U=T_L+R$, where $T_L$ has degree at most $L$. The elementary symmetric functions of the shifted roots give

$$
\sup_{|t-t_0|\le w}|R(t)|\le\mathsf A,
\qquad
\mathsf A:=\frac1{m!n!}
\sum_{r=0}^{D-1}\binom Nr A^r w^{N-r}.
\tag{8}
$$

### Nonzero spin row

For $J\ne0$, equation (3) gives $T_L\in S_L(J)$. Thus an allowed old combination subtracts $e^{-t}T_L$ from the physical new direction $e^{-t}U$, leaving

$$
\sup_{|t-t_0|\le w}|e^{-t}(U-T_L)|
\le e^{-2N+w}\mathsf A.
\tag{9}
$$

### Zero spin row

For $J=0$, the Taylor polynomial need not have zero $\ell$-moment, so (9) alone is not an allowed projection. The missing moment can nevertheless be corrected explicitly.

Let $k_0=2\lfloor L/2\rfloor$ and define

$$
q(t)=\frac{(t-2N)^{k_0}}{\ell((t-2N)^{k_0})},\qquad \ell(q)=1.
$$

Write $p_0=\ell(\mathbf1_{[0,1]})=\operatorname{erf}(1)>0$. Since $k_0$ is even and $k_0\le N$,

$$
\ell((t-2N)^{k_0})
\ge p_0(2N-1)^{k_0}
\ge\frac{p_0}{2}(2N)^{k_0}.
$$

The last inequality follows from $(1-1/(2N))^N\ge1/2$. Consequently

$$
\sup_{|t-t_0|\le w}|q(t)|
\le\frac2{p_0}\left(\frac{w}{2N}\right)^{k_0}.
\tag{10}
$$

For $0\le k\le N$, splitting the integral at $2N$ gives

$$
\ell(|t-2N|^k)
\le(2N)^k+\frac{e^{-2N}k!}{\sqrt{2\pi N}}
\le2(2N)^k.
\tag{11}
$$

The coefficient bound used in (8) therefore implies

$$
|\ell(R)|\le\mathsf B,
\qquad
\mathsf B:=\frac2{m!n!}
\sum_{r=0}^{D-1}\binom Nr A^r(2N)^{N-r}.
\tag{12}
$$

Here $\ell(U)=0$, because $m\ne n$. The polynomial

$$
p_{\mathrm{old}}=T_L-\ell(T_L)q
$$

has degree at most $L$ and zero $\ell$-moment, so lies in $S_L(0)$ by (5). Its residual is

$$
U-p_{\mathrm{old}}=R-\ell(R)q.
$$

Combining (8), (10), and (12) proves the explicit bound

$$
\sup_{|t-t_0|\le w}|e^{-t}(U-p_{\mathrm{old}})|
\le e^{-2N+w}
\left[\mathsf A+rac2{p_0}\left(\frac{w}{2N}\right)^{k_0}\mathsf B\right].
\tag{13}
$$

The zero-row missing moment therefore does not prevent a small protected direction.

## Physical asymptotic size

Fix constants $C_w,C_J,C_D$. Suppose

$$
0<w\le C_w\sqrt N,\qquad
|bJ|\le C_JN,\qquad
D\le C_D\sqrt N.
\tag{14}
$$

Stirling's formula for the balanced factorials gives

$$
\log(m!n!)=N\log N-N\log2-N+O(\log N).
$$

Using $A=O(N)$ and $\binom Nr\le N^r$ in (8), and the same bounds in (12) followed by (10), yields

$$
\log\varepsilon_{N,D,J,w}
\le-\frac12N\log N+O(N+D\log N),
\tag{15}
$$

where $\varepsilon$ denotes the right-hand side of (9) for $J\ne0$, or of (13) for $J=0$. The constants in the $O$ term depend only on the fixed constants in (14). In particular, the leading loss persists for $D=O(\sqrt N/\log N)$ as well as $D=O(\sqrt N)$.

This is an upper bound on an explicitly protected residual in the physical normalization. It is not a claim that unprojected entries are this small, and it does not impose any bound on the coefficients of the old Taylor-canceling combination.

## Actual node Gram bound

Take any finite set of allowed nodes $E_i$ on the fixed row satisfying (6), with specified weights $\omega_i>0$, and let

$$
\mathcal M=\sum_i\omega_i.
$$

Let $A_{\mathrm{old}}$ be the matrix of all old physical jet rows, evaluated at these nodes with column factors $\sqrt{\omega_i}$. Let $B_{\mathrm{new}}$ have the $D$ graded physical rows

$$
e^{-bE}U_{m_kn_k}^{J}(bE),\qquad L+1\le k\le N.
$$

Let $\Pi$ be the orthogonal projector in node-coordinate space onto $\ker A_{\mathrm{old}}$. The conditional Gram matrix, equivalently the Schur complement with a Moore–Penrose inverse if old rows are redundant, is

$$
\mathcal S=B_{\mathrm{new}}\Pi B_{\mathrm{new}}^{\mathsf T}.
$$

The explicit old approximation above bounds its final diagonal entry and hence its smallest eigenvalue:

$$
\boxed{
\lambda_{\min}(\mathcal S)
\le\mathcal S_{DD}
\le\mathcal M\,\varepsilon_{N,D,J,w}^{\,2}.
}
\tag{16}
$$

Under (14), this reads

$$
\lambda_{\min}(\mathcal S)
\le\mathcal M\exp[-N\log N+O(N+D\log N)].
\tag{17}
$$

The actual mass $\mathcal M$ remains in the statement. No spectral density, node-spacing, multiplicity-growth, or mass hypothesis is substituted for it. If the conditional matrix is rank deficient, its smallest eigenvalue is already zero; no nonsingularity assumption is needed for (16).

### Energy derivative matrix

The same construction applies if both old and new rows are energy derivatives of the physical jets. Differentiate the explicit residual rather than infer a derivative estimate from its supremum. Each Taylor monomial has degree at most $N$, so its derivative majorant on the window costs at most $N/w$. The polynomial $q$ satisfies the corresponding estimate with $k_0/w\le N/w$. Therefore (16) holds for the energy derivative matrix with

$$
\varepsilon_{N,D,J,w}
\quad\text{replaced by}\quad
b(1+N/w)\varepsilon_{N,D,J,w}.
\tag{18}
$$

For $w\asymp\sqrt N$, this changes only a polynomial factor. If a Jacobian includes multiplicity factors $d_i$, they can be incorporated as the actual weights $\omega_i=d_i^2$; the resulting mass factor is still explicit.

## Exact conditional determinant

There is also a useful exact Gram relation, independent of the preceding estimates. Set

$$
H_K=\left(\sum_i\omega_i e^{-2t_i}t_i^{r+s}\right)_{r,s=0}^{K},
\qquad a_k=\frac{(-1)^k}{m_k!n_k!}.
$$

Assume $H_N$ is positive definite, as happens for at least $N+1$ distinct nodes. For $J\ne0$, use the old basis $1,U_{m_1n_1}^{J},\ldots,U_{m_Ln_L}^{J}$. Triangular change of polynomial basis and the block determinant identity give

$$
\det\mathcal S
=\left(\prod_{k=L+1}^{N}a_k^2\right)
\frac{\det H_N}{\det H_L}.
\tag{19}
$$

For $J=0$, put

$$
\mu_K=(\ell(1),\ell(t),\ldots,\ell(t^K))^{\mathsf T},\qquad
\mathcal R_K=\mu_K^{\mathsf T}H_K^{-1}\mu_K.
$$

The old and full zero-row spaces are the kernels of this functional. Including the constant as one additional basis vector and taking the corresponding inverse-Gram cofactor gives

$$
\det\mathcal S
=\left(\prod_{k=L+1}^{N}a_k^2\right)
\frac{\det H_N}{\det H_L}
\frac{\mathcal R_N}{\mathcal R_L}.
\tag{20}
$$

These are exact identities for the specified actual nodes and weights. They introduce no estimate of their spacing or of the Gram condition number.

## Scope

The obstruction concerns protecting old constraints separately within one spin row while using a narrow energy window and physical Laguerre normalization. A common one-dimensional carrier cannot be assumed to survive that projection merely because the old entries are pointwise small: equations (9) and (13) exhibit a new direction whose protected residual is much smaller.

In the actual global crossing system, old coefficients are shared across spin rows. A Taylor polynomial chosen independently on each row need not be available as one global old combination. Joint use of the two-variable Laguerre structure may therefore escape this rowwise loss. This note neither proves nor excludes such an escape, and makes no claim about canonical node spacing or a global Jacobian lower bound.
