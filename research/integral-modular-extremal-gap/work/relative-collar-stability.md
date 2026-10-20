# Relative stability of the actual collar source

The polynomial model of the full kernel remains accurate after eliminating the inner domain. Its screened source error is controlled by the already proved inner source energy, with no inverse-norm factor. More precisely, if the full operator has relative form error \(\epsilon<1\) and the unscreened source has energy-dual error \(\eta\), then the screened source error in the actual Schur dual norm is at most

$$
\boxed{\displaystyle
\delta=\frac{\eta+\epsilon\mathcal F_C(\nu)}
{\sqrt{1-\epsilon^2}}.}
\tag{1}
$$

For the fixed modified source, inner cutoff \(C=.281a\), final cutoff \(B=.36a\), and cosine degree \(N=\lceil35B\rceil\), this error has upper root-energy rate \(6.91800681059\ldots\), below the required cap \(7.53982236861\ldots\). The remaining collar energy is therefore equivalent, at the required exponential scale, to one explicit finite Schur contraction. No bound below the cap is proved for that contraction here.

The later [actual collar obstruction](pade-collar-obstruction.md) proves that this particular contraction has square-root lower rate at least \(7.8814\), above the cap. The relative approximation and equivalence below remain valid; they now transfer an actual failure for this fixed source.

The [entry](../ENTRY.md) was read in full. The inputs are the exact block identity in [shaped cutoff flow](shaped-cutoff-flow.md), the [relative cosine model](relative-cosine-model.md), and the [complete interior source bound](interior-source-bound.md). The source is the fixed large-multiplicity source of [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md); neither its multiplicity nor its compensator is changed. The stability estimate is a new deduction, and only this new note was edited in this batch.

## Exact block and perturbed block

Let

$$
\begin{gathered}
I=\Omega_C,\qquad X=\Omega_B\setminus\Omega_C,
\qquad \mathcal H_B=\mathcal H_I\oplus\mathcal H_X,\\
P=I+R_{\Omega_B}
=
\begin{pmatrix}
A&D\\ D^*&T
\end{pmatrix},
\qquad
S=T-D^*A^{-1}D .
\end{gathered}
\tag{2}
$$

Here \(A=P_C\), and \(S\) is the full positive collar Schur operator. All blocks contain the actual arithmetic and scalar terms. For a finite signed source \(\nu\) supported in \(I\), put

$$
\begin{aligned}
h&=(R\nu)|_{\Omega_B}=(h_I,h_X),&
v_C&=A^{-1}h_I,\\
c&=h_X-D^*v_C,&
F_C^2&=\langle h_I,A^{-1}h_I\rangle,\\
G^2&=\langle c,S^{-1}c\rangle,&
\mathcal F_B(\nu)^2&=F_C^2+G^2 .
\end{aligned}
\tag{3}
$$

Thus \(c=h_C|_X\) is the actual screened source. The last equality is the exact finite enlargement identity. No Hilbert norm is assigned to the atomic part of \(\nu\).

Suppose a self-adjoint approximation \(P_N=P+E_N\) and an approximate source \(h_N\) satisfy

$$
\begin{aligned}
|\langle f,E_Ng\rangle|
&\le\epsilon\,\|f\|_P\|g\|_P,
&\|f\|_P^2&=\langle f,Pf\rangle,
&0\le\epsilon&<1,\\
\|P^{-1/2}(h_N-h)\|&\le\eta.
\end{aligned}
\tag{4}
$$

Write its block and screened source as

$$
\begin{aligned}
P_N&=
\begin{pmatrix}
A_N&D_N\\D_N^*&T_N
\end{pmatrix},&
S_N&=T_N-D_N^*A_N^{-1}D_N,\\
c_N&=(h_N)_X-D_N^*A_N^{-1}(h_N)_I,&
G_N&=\|S_N^{-1/2}c_N\|.
\end{aligned}
\tag{5}
$$

Positivity follows from \((1-\epsilon)P\le P_N\). The variational characterization of a Schur complement immediately gives

$$
\boxed{(1-\epsilon)S\le S_N\le(1+\epsilon)S.}
\tag{6}
$$

Indeed, for fixed \(u\in\mathcal H_X\), minimize the corresponding full quadratic forms over the inner component. This is a relative comparison of the actual Schur forms, regardless of how small their lowest eigenvalues are.

## Minimal lift and source stability

The exact and approximate minimizing lifts of a collar vector \(u\) are

$$
Lu=(-A^{-1}Du,u),\qquad
L_Nu=(-A_N^{-1}D_Nu,u),\qquad
d_u=L_Nu-Lu\in\mathcal H_I .
\tag{7}
$$

The exact lift is \(P\)-orthogonal to every vector supported in \(I\). Hence

$$
\|Lu\|_P=\|u\|_S,\qquad
\|L_Nu\|_P^2=\|Lu\|_P^2+\|d_u\|_P^2.
\tag{8}
$$

Since the approximate lift is \(P_N\)-orthogonal to the inner space,

$$
0=\langle d_u,P_NL_Nu\rangle
=\|d_u\|_P^2+\langle d_u,E_NL_Nu\rangle.
\tag{9}
$$

Equations (4), (8), and (9) imply

$$
\boxed{
\|d_u\|_P
\le\frac{\epsilon}{\sqrt{1-\epsilon^2}}\|u\|_S,
\qquad
\|L_Nu\|_P
\le\frac1{\sqrt{1-\epsilon^2}}\|u\|_S.}
\tag{10}
$$

This bound uses energy orthogonality rather than an estimate of \(A^{-1}\).

The screened pairings are exactly

$$
\langle u,c\rangle=\langle Lu,h\rangle,\qquad
\langle u,c_N\rangle=\langle L_Nu,h_N\rangle.
\tag{11}
$$

Because \(d_u\) is supported in \(I\), and \(h_I=Av_C\),

$$
\begin{aligned}
\langle u,c_N-c\rangle
&=\langle L_Nu,h_N-h\rangle+\langle d_u,h\rangle\\
&=\langle L_Nu,h_N-h\rangle
+\langle d_u,P(v_C,0)\rangle .
\end{aligned}
\tag{12}
$$

Also \(\|(v_C,0)\|_P=F_C\). Applying (4), (10), and Cauchy–Schwarz proves

$$
|\langle u,c_N-c\rangle|
\le
\frac{\eta+\epsilon F_C}{\sqrt{1-\epsilon^2}}\|u\|_S.
\tag{13}
$$

Taking the dual norm gives (1):

$$
\|S^{-1/2}(c_N-c)\|\le\delta.
\tag{14}
$$

Finally, inversion of (6) and the triangle inequality yield the actual collar enclosure

$$
\boxed{
\max\{0,\sqrt{1-\epsilon}\,G_N-\delta\}
\le G\le
\sqrt{1+\epsilon}\,G_N+\delta.}
\tag{15}
$$

In particular, the error generated by inner elimination is \(\epsilon F_C\), not an absolute error multiplied by the norm of the inner or collar inverse.

## Explicit finite contraction

Take the symmetric cosine model \(P_N=I+R^{[N]}\) and \(h_N=R^{[N]}\nu\) from the relative cosine note. The full arithmetic matrix and scalar rank term are retained exactly. On each nonzero active row of \(I\) or \(X\), use the restricted polynomials \(1,E,\ldots,E^N\). On the scalar row use \(\sqrt E,E,\ldots,E^N\). Let their spans be \(V_I,V_X\).

The kernel blocks map into these finite spaces. The complements see only the identity, and the off-diagonal blocks vanish on the corresponding complements. Thus (5) reduces exactly to a finite matrix calculation. In separate orthonormal bases of \(V_I,V_X\), form

$$
\mathsf M_N=
\begin{pmatrix}
\mathsf A_N&\mathsf D_N\\
\mathsf D_N^*&\mathsf T_N
\end{pmatrix},
\qquad
\mathbf b_N=
\begin{pmatrix}\mathbf b_I\\\mathbf b_X\end{pmatrix}.
\tag{16}
$$

These are the matrix and source coordinates of \(P_N,h_N\). Then

$$
\boxed{
\begin{aligned}
\mathsf S_N&=\mathsf T_N-\mathsf D_N^*
                 \mathsf A_N^{-1}\mathsf D_N,\\
\mathbf c_N&=\mathbf b_X-\mathsf D_N^*
                 \mathsf A_N^{-1}\mathbf b_I,\\
G_N^2&=\mathbf c_N^*\mathsf S_N^{-1}\mathbf c_N.
\end{aligned}}
\tag{17}
$$

This evaluates the collar contribution directly, without subtracting two full inverse energies. Every entry uses the complete arithmetic coefficients, elementary reference moments on the actual row intervals, and the fixed source moments

$$
\int E^k\,d\nu_J(E)\quad(0\le k\le N),
\qquad
\int\sqrt E\,d\nu_0(E).
\tag{18}
$$

The dimension bounds are

$$
\dim V_I\le(4C+1)(N+1),\qquad
\dim V_X\le(4B+1)(N+1).
\tag{19}
$$

Newly opened spin rows belong to \(V_X\) and are included. No scalar constant is inserted at the inner origin.

## Fixed source and numerical rate

For the current modified source, use

$$
C=.281a,\qquad B=.36a,\qquad
\operatorname{supp}\nu_a\subset\{E\le.28a\}\subset\Omega_C,
\qquad N=\lceil35B\rceil.
\tag{20}
$$

The accepted interior result and the relative cosine estimates give

$$
\begin{aligned}
\limsup_{a\to\infty}a^{-1}\log F_C
&\le 7.530966936497\ldots,\\
\limsup_{a\to\infty}a^{-1}\log\epsilon
&\le-.612960125907\ldots,\\
\limsup_{a\to\infty}a^{-1}\log\eta
&\le-5.863678091649\ldots .
\end{aligned}
\tag{21}
$$

The cosine estimate uses a fixed \(q=4\pi+1<35\), and \(\epsilon<1\) holds for all sufficiently large \(a\). Inserting (21) into (1) gives

$$
\boxed{
\limsup_{a\to\infty}a^{-1}\log\delta
\le6.918006810590\ldots
<4\pi\sqrt{.36}=7.539822368615\ldots .}
\tag{22}
$$

The final Schur matrix has dimension at most \(18.144a^2+O(a)\), with an inner block of dimension at most \(14.1624a^2+O(a)\).

Because both \(F_C\) and \(\delta\) have a strict margin below the cap, (3) and (15) prove the equivalence

$$
\boxed{
\limsup_{a\to\infty}a^{-1}\log\mathcal F_B(\nu_a)
<4\pi\sqrt{.36}
\quad\Longleftrightarrow\quad
\limsup_{a\to\infty}a^{-1}\log G_N
<4\pi\sqrt{.36}.}
\tag{23}
$$

The right side concerns the particular source vector (18), including its actual large gap multiplicity. The present transport does not annihilate these ordinary moments, and no upper bound for the contraction (17) is inferred from its dimension or from its positive definiteness. Equation (23) isolates the unresolved finite collar estimate while proving that approximation and inner elimination consume only a strictly smaller exponential budget.
