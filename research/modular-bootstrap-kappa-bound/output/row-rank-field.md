# Direct field with the scalar rank lift

Date: 2026-09-23. The actual profile in [scalar rank lift](row-rank-lift.md) matches ordinary energy degree \(L=\lfloor a/2\rfloor\) on every input row and also matches the scalar square-root rank moment. Its scalar source-to-output map is an augmented orthogonal projection. This note proves its exact correlated pairing, bounds its exterior evaluation norm, and gives a finite approximation to its complete direct field using three source denominators and 256 kernel denominators. The approximation error has \(\mathcal H_C\) logarithmic rate strictly below \(\pi-1/5\).

The finite center is not evaluated or bounded in size here. This result controls the error in evaluating the actual direct field; it does not control inverse energy, the inverse rank response, or the threshold condition.

## Actual profile and augmented projection

Use the parameters and source of the rank-lift theorem:

\[
a\ge100,\quad \kappa=\frac1{10},\quad b=\kappa a,\quad C=\frac a4,
\quad \alpha=\frac9{40},\quad v=\frac6{25},\quad
I=(\alpha a,va),\quad U=va,
\]
\[
L=\lfloor a/2\rfloor,\qquad N=L+1,\qquad
h=\frac3{400},\qquad |I|=2ah,
\qquad n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}.
\tag{1}
\]

The source is the actual continuous vacuum deletion, with no theta or threshold atom. Only integer rows \(|J|\le b\) occur. The reference measure is \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\) otherwise. An integral written from zero to b on a nonzero row always starts at \(|J|\).

Let \(\Pi_L\) be Lebesgue \(L^2(I,dE)\) projection onto ordinary polynomials of degree at most L, with polynomial continuation to source arguments. Put

\[
\phi(t)=\sqrt t-(\Pi_L\sqrt{\cdot})(t),\qquad
\mathcal N=\int_I\phi(E)^2dE,
\qquad e_L=\int_0^b\phi(t)n_{a,0}(t)\frac{dt}{t}.
\]
\[
q_0(E)=-\frac{e_L}{\mathcal N}E\phi(E)\mathbf1_I(E),
\qquad q_J=0\ (J\ne0),\qquad f=n_a+r+q.
\tag{2}
\]

Here r is the ordinary energy Legendre output on every row. The cited theorem proves \(\mathcal N>0\), the finiteness of \(e_L\), and the exact equations

\[
\int E^k f_J(E)d\omega_J(E)=0\quad(0\le k\le L),
\qquad \langle g_C,f\rangle=0,
\quad g_C(E,J)=\mathbf1_{J=0}\sqrt E.
\tag{3}
\]

For a continuous test u, define

\[
\boxed{
(\Xi_Lu)(t)=(\Pi_Lu)(t)
+\phi(t)\frac{\int_Iu(E)\phi(E)dE}{\mathcal N}.
}
\tag{4}
\]

On I this is the orthogonal projection onto \(\mathcal P_L+\operatorname{span}\{\sqrt E\}\), since \(\phi\perp\mathcal P_L\). The same displayed formula defines its evaluation on the source interval, including t = 0. It reproduces \(\mathcal P_L\) and \(\sqrt t\). It is distinct from a polynomial projection in \(\sqrt E\).

Substituting (2) into the ordinary source-only Legendre pairing gives

\[
\boxed{
\int u(E)f_J(E)d\omega_J(E)
=\int_0^b[u(t)-(\mathsf P_Ju)(t)]n_{a,J}(t)d\omega_J(t),
\qquad
\mathsf P_J=\begin{cases}\Xi_L,&J=0,\\\Pi_L,&J\ne0.\end{cases}
}
\tag{5}
\]

Indeed the additional scalar pairing is
\(-e_L\int_Iu\phi/\mathcal N\), which is exactly the additional term on the right of (5). This identity preserves the dependence of both r and q on the actual source. The same linear identity holds when that source is replaced by any source for which its displayed integrals exist.

## Exterior evaluation norm

Write

\[
\rho(t)=\rho_E(t/a),\qquad
\rho_E(x)=\frac{\alpha+v-2x+2\sqrt{(\alpha-x)(v-x)}}{v-\alpha},
\]
\[
R=\rho_E(\kappa)=\frac{53+20\sqrt7}{3},\qquad
r_*=31-\sqrt{960},\qquad \rho(0)=r_*^{-1}<62.
\tag{6}
\]

All source values satisfy \(\rho(t)>1\). The Legendre formula and \(|P_k(T)|\le\rho^k\) give the ordinary evaluation bound
\(\|\Pi_L|_t\|_{C(I)^*}\le N^2\rho(t)^{N-1}\).
Equations (19) and (24) of the rank-lift theorem give

\[
|\phi(t)|\le60\sqrt{ah}\,N^{-1/2}[r_*\rho(t)]^N,
\qquad
\mathcal N\ge\frac{25}{384}a^2h^2\frac{r_*^{2N}}{N^3}.
\]

Use Cauchy–Schwarz on I, rather than separately bounding the two small shell factors:

\[
|\phi(t)|\frac{\int_I|\phi|dE}{\mathcal N}
\le|\phi(t)|\frac{\sqrt{2ah}}{\sqrt{\mathcal N}}
\le192\sqrt3\,N\rho(t)^N.
\tag{7}
\]

Thus a uniform bound for the actual augmented evaluation norm is

\[
\boxed{
\|\Xi_L|_t\|_{C(I)^*}
\le N^2\rho(t)^{N-1}+192\sqrt3\,N\rho(t)^N
\le334N^2\rho(t)^N.
}
\tag{8}
\]

The factor 334 follows from \(1+192\sqrt3<334\), \(N\ge1\), and \(\rho>1\). This bound includes the scalar source origin. Absolute Legendre-tail convergence there is part of the cited rank-lift proof. No finite scalar reference mass near zero is assumed.

## Complete field and finite center

Use the canonical kernel and finite Kloosterman sums of [row field evaluation](row-field-evaluation.md). For \(z=(e,j)\), \(e\ge|j|\), set

\[
c_{q,z,J}(E)=
\cos\left(\frac{2\pi\sqrt{(e+j)(E+J)}}q\right)
\cos\left(\frac{2\pi\sqrt{(e-j)(E-J)}}q\right),
\]
\[
W_{Q,z,J}(t)=2\sum_{q=1}^{Q}\frac{S(j,J;q)}q
\left[c_{q,z,J}(t)-(\mathsf P_Jc_{q,z,J})(t)\right].
\tag{9}
\]

The subtraction of constants disappears because \(\mathsf P_J1=1\). The direct continued central kernel vanishes by the ordinary row masses in (3), and the direct scalar rank kernel vanishes by its g equation. Consequently

\[
\mathcal R_Cf=\mathcal Q_Cf,
\qquad
(\mathcal Q^{\le Q}f)(z)
=\sum_J\int_0^b W_{Q,z,J}(t)n_{a,J}(t)d\omega_J(t).
\tag{10}
\]

The elementary real bound \(|c_q(E)-1|\le8\pi^2eE/q^2\), \(|S|/q\le1\), and \(\zeta(2)=\pi^2/6\) imply

\[
\boxed{
|W_{Q,z,J}(t)|\le C_0e[t+U\Lambda_J(t)],\qquad C_0=\frac{8\pi^4}{3},
}
\]
\[
\Lambda_J(t)=
\begin{cases}
334N^2\rho(t)^N,&J=0,\\
N^2\rho(t)^{N-1},&J\ne0.
\end{cases}
\tag{11}
\]

The proof uses only constant reproduction and the evaluation norm. It holds for every finite Q and for \(Q=\infty\), with absolute convergence. In particular it retains the output factor e.

Let \(q^{[3]}_{a,J}\) be the finite four-seed vacuum normal series through source denominators 1, 2, 3, defined explicitly in [three-denominator source enclosure, equation (6)](row-source-refinement.md). It excludes the continued central source term. Define the finite center

\[
\boxed{
V_{Q,3}(z)=-\sum_{|J|\le b}\int_0^b
q^{[3]}_{a,J}(t)W_{Q,z,J}(t)d\omega_J(t).
}
\tag{12}
\]

Only the scalar projection in this center differs from the companion source enclosure. Formula (5) says that (12) is the finite direct field of the truncated source together with its own ordinary output and rank lift. It does not replace the actual physical profile f.

## Normal and continued source error

The exact vacuum decomposition from the cited three-denominator enclosure is

\[
q^{\rm vac}_{a,J}(t)=q^{[3]}_{a,J}(t)+\eta_{a,J}(t)+c_J,
\qquad
|\eta_{a,J}(t)|\le\frac{64\pi^2}{3}at\,e^{\pi\sqrt{at}},
\]
\[
c_0=0,\qquad |c_J|\le4C_Z\sqrt{|J|},\qquad C_Z=172947960.
\tag{13}
\]

For completeness, the intact four-seed normal bracket at denominator q is bounded by \(64\pi^2at\,q^{-2}e^{4\pi\sqrt{at}/q}\). For \(q\ge4\), use \(\sum q^{-2}\le1/3\). This proves the variable-t exponential in (13) before integration. The scalar factor t remains present down to zero.

The phase controlling its augmented amplification is increasing on the complete source interval:

\[
\frac{d}{dx}\left[\pi\sqrt x+\frac Na\log\rho_E(x)\right]
=\frac\pi{2\sqrt x}-\frac{N/a}{\sqrt{(\alpha-x)(v-x)}}>\frac{21}{50}>0.
\tag{14}
\]

Indeed \(N/a\le51/100\), \(\sqrt\kappa<1/3\), \(\pi>3\), and \(\sqrt{(\alpha-\kappa)(v-\kappa)}=\sqrt7/20>1/8\). Therefore
\(e^{\pi\sqrt{at}}\rho(t)^N\le e^{\pi\sqrt\kappa a}R^N\).
Using \(\sum_J\int_0^b t\,d\omega_J\le3b^2\), define

\[
\mathcal A_a=64\pi^2ab^2e^{\pi\sqrt\kappa a}
\left[b+334UN^2R^N\right].
\tag{15}
\]

Equations (11) and (13) show that the normal-source contribution is at most \(C_0e\mathcal A_a\).

For the continued source term, only nonzero rows occur, and the ordinary evaluation norm uses \(\rho(t)<62\). Its source mass obeys

\[
\sum_{0<|J|\le b}|c_J|\int_{|J|}^bd\omega_J
\le8C_Zb^{3/2}\log(2b),
\]

because \(\operatorname{arcosh}(b/|J|)\le\log(2b)\). Put

\[
\mathcal Z_a=8C_Zb^{3/2}\log(2b)
\left[b+UN^2 62^L\right].
\tag{16}
\]

Its field contribution is at most \(C_0e\mathcal Z_a\). This term has no source exponential that would localize the extrapolation factor at t = b; replacing \(62^L\) by \(R^L\) here is not justified. The vanishing central action on f does not cancel the continued central coefficients inside its source.

The shaped cutoff satisfies \(e\le2C\) and \(\int_{\Omega_C}e\,d\omega\le12C^2\), so

\[
\boxed{
\|\mathcal R_Cf-\mathcal R_Cf^{[3]}\|_{\mathcal H_C}
\le C_0\sqrt{24}\,C^{3/2}(\mathcal A_a+\mathcal Z_a).
}
\tag{17}
\]

Here \(f^{[3]}\) is the truncated source with its own rank-lifted output. Both profiles satisfy (3), so no omitted scalar rank error occurs in this complete-field comparison. The same bound controls source replacement in a finite-Q field. The e factor makes it valid at the scalar output origin.

## Actual total variation and kernel tail

The refined ordinary numerator bound and rank-lift numerator bound give

\[
\|r\|_\infty\le1760a^2N^2R^{N-1}e^{S_0a},\qquad
\|q\|_\infty\le64880640a^2N^{3/2}R^Ne^{S_0a},
\quad S_0=4\pi\sqrt\kappa.
\]

The shell reference mass is at most \(\mathfrak m_a=108a/125\), as in [row polynomial cost, equation (31)](row-polynomial-cost.md). Its source TV is at most \(3300ab^2e^{S_0a}\). Thus

\[
\boxed{
\|f\,d\omega\|_{\rm TV}\le\mathcal M_a
:=e^{S_0a}\left[
3300ab^2+\frac{108a}{125}
\left(1760a^2N^2R^{N-1}+64880640a^2N^{3/2}R^N\right)
\right].
}
\tag{18}
\]

This is an actual source-plus-output bound. Its logarithmic rate is at most
\(z_*=S_0+\tfrac12\log R\).

The scalar augmented residual is not an ordinary polynomial remainder of degree L, so the companion source-only Rolle tail is not imported. Instead use the generic Taylor argument, which needs only the ordinary moment equalities (3). The product-to-sum cosine Taylor polynomial through order L is a polynomial of degree at most L in E, and the real remainder is at most
\((16\pi^2eE)^N/[(2N)!q^{2N}]\).
After pairing with f, summing \(|S|/q\le1\), and retaining the canonical factor 2, every integer \(Q\ge1\) obeys

\[
\boxed{
|(\mathcal Q^{>Q}f)_j(e)|\le\mathcal T_{a,Q}(e)
:=\frac{2\mathcal M_a(16\pi^2eU)^N}
{(2N)!(2N-1)Q^{2N-1}}.
}
\tag{19}
\]

The source and output are both supported below U; all physical input spins and all omitted denominators are included. The bound retains \(e^N\). Consequently

\[
\|\mathcal Q^{>Q}f\|_{\mathcal H_C}
\le\sqrt{6C}\,\mathcal T_{a,Q}(2C),
\tag{20}
\]

since \((e/(2C))^{2N}\le e/(2C)\). No ordinary row condition on \(P_C^{-1}f\) is used.

## Finite enclosure and strict rate

Split the actual field into its finite-Q part and its actual-source tail, then replace the source inside the finite part. Equations (12), (15)–(16), and (19) prove

\[
|(\mathcal R_Cf)(z)-V_{Q,3}(z)|
\le\mathcal T_{a,Q}(e)+C_0e(\mathcal A_a+\mathcal Z_a),
\]
\[
\boxed{
\|\mathcal R_Cf-V_{Q,3}\|_{\mathcal H_C}
\le\sqrt{6C}\,\mathcal T_{a,Q}(2C)
+C_0\sqrt{24}\,C^{3/2}(\mathcal A_a+\mathcal Z_a).
}
\tag{21}
\]

All quantities on the right are explicit for every \(a\ge100\). No continued central coefficient has to be evaluated to use this enclosure. There is no extra tail of \(f^{[3]}\) in (21), because its tail was never introduced in the split.

The exact logarithm bound \(\log R<713/200\) is certified in [row cost refinement](row-cost-refinement.md). The three limiting upper rates are

\[
r_{\rm normal}=\pi\sqrt\kappa+\frac12\log R,
\qquad r_{\rm central}=\frac12\log62,
\]
\[
r_{\rm tail}(Q)=z_*+1+\log\frac{4\pi\sqrt{v/2}}Q.
\tag{22}
\]

The tail expression follows from \(N/a\to1/2\), \(U=va\), \(2C=a/2\), and Stirling's formula applied to (19). Every remaining factor in (21) has zero logarithmic rate.

At the fixed cutoff \(Q=256\), elementary strict bounds prove a common rational margin. First, \(\sqrt\kappa<19/60\) and \(\pi<22/7\) give

\[
r_{\rm normal}<\frac{209}{210}+\frac{713}{400}
=\frac{23333}{8400}<\frac{14}{5}.
\]

Next \(\log62<\log64=6\log2<21/5\), so \(r_{\rm central}<21/10\). Finally

\[
\frac{4\pi\sqrt{v/2}}{256}<\frac{11}{640}<\frac1{58},
\qquad \log58>4,
\]

where \(\sqrt{v/2}=\sqrt{3/25}<7/20\), and \(\exp(1)<11/4\) gives \(\exp(4)<(11/4)^4<58\). Since \(S_0<4\),

\[
r_{\rm tail}(256)<z_*-3<\frac{1113}{400}<\frac{14}{5}.
\]

The elementary exponential inequalities follow directly from their positive Taylor series; for example the tail after order three at argument one is at most \(5/96\), and the first four terms at argument \(7/10\) exceed 2. Since \(\pi>3\), the complete enclosure satisfies

\[
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|\mathcal R_Cf-V_{256,3}\|_{\mathcal H_C}
<\frac{14}{5}<\pi-\frac15.
}
\tag{23}
\]

The actual profile retains the negative reserve-cost rate proved by the rank-lift theorem. Here (23) controls its evaluation error only. The signed center \(V_{256,3}\), which may be much larger than its enclosure error, still requires a separate estimate or validated computation. In particular (23) cannot be inserted as a bound on \(\|\mathcal R_Cf\|\) itself.

For a future numerical Hilbert enclosure, the scalar-output vanishing factor must be retained in rounding and truncation errors. For each fixed input spin J, its cosine coefficient of \(e^r\) is a polynomial in E of degree at most r. Equation (3), or polynomial reproduction by the corresponding \(\mathsf P_J\), removes every \(r\le L\), so the center begins at \(e^N\). A uniform absolute rounding error cannot be integrated against \(de/e\) down to zero. No direct-field numerical computation is performed in this note.

## Review

The complete draft through (23) passed an independent derivation and full read, followed by a separate full root review. Both checked the augmented projection identity and its scalar measure, the Cauchy–Schwarz constant 334, the variable-energy source phase with \(N/a\le0.51\), the nonzero-only continued source term, the complete actual-profile total variation, the generic Taylor tail, and both scalar-origin Hilbert factors. The final implementation paragraph was corrected to state the input-spin-dependent polynomial coefficient of each scalar-output power; the proof and its \(e^N\) consequence are unchanged. The finite rational margins and local links were checked directly. No field value, inverse, or numerical energy was computed.
