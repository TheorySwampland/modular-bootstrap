# Relative finite model of the full cosine operator

The full positive operator on the shaped domain admits a polynomial finite matrix approximation with exponentially small **relative form error**, using total cosine degree \(N=\lceil35B\rceil\). High energy moments of a test vector are controlled directly by its actual energy. This removes the smallest-eigenvalue loss from the approximation argument and improves the two-stage model in [polynomial-response-model.md](polynomial-response-model.md).

For the current source at \(B=.36a\), the relative error has upper rate \(-.6129601259\) per \(a\), and the additive error in the inverse source root energy has upper rate \(-5.8636780916\). What remains is a concrete finite positive matrix contraction in the actual signed source moments. This note does not bound that contraction or establish the required source energy margin.

The [entry](../ENTRY.md) was read in full. The inputs are the full kernel and polynomial norm bound from the accepted paper, the directional propagation estimate recorded in [derivative-window-energy.md](derivative-window-energy.md), and the absolute source envelope in [threshold-source-reduction.md](threshold-source-reduction.md), preserved under the modification in [scalar-multiplicity-cancellation.md](scalar-multiplicity-cancellation.md). The relative form estimate below is a new deduction. Only this new note was edited in this batch.

## Energy moment

Use

$$
\begin{gathered}
\Omega_B=\{(E,J):E>0,\ |J|\le E\le\tau_J,\ |J|<2B\},
\qquad \tau_J=B+\frac{J^2}{4B},\\
\mathcal H_B=L^2(\Omega_B,d\omega),\qquad
P=I+R_{\Omega_B},\qquad Q(f)=\langle f,Pf\rangle,\\
d\omega_0=\frac{dE}{E},\qquad
d\omega_J=\frac{dE}{\sqrt{E^2-J^2}}\quad(J\ne0).
\end{gathered}
\tag{1}
$$

Fix \(q>4\pi\). The accepted directional estimate supplies a fixed polynomial \(A_q(B)\) such that, on every physical row,

$$
|(Rf)_J(E)|
\le A_q(B)\exp\!\left(q\sqrt{B(\tau_J-E)}\right)\sqrt{Q(f)}.
\tag{2}
$$

Because \(|J|\le E\le2B\),

$$
B(\tau_J-E)=B^2-BE+\frac{J^2}{4}
\le\left(B-\frac E2\right)^2.
\tag{3}
$$

For every integer \(k\ge qB+1\), writing \(x=E/(2B)\) and using \(\log x\le x-1\) gives

$$
E^k e^{q(B-E/2)}
\le(2B)^{k-1}E,
\qquad 0<E\le2B.
\tag{4}
$$

Define

$$
\begin{aligned}
M_1(B)&=\int_{\Omega_B}E\,d\omega
=B+2\sum_{1\le j<2B}\left(B-\frac{j^2}{4B}\right)
=\frac83B^2+O(1),\\
M_2(B)&=\int_{\Omega_B}E^2\,d\omega
\le2B\,M_1(B),\\
C_q(B)&=
\frac{\sqrt{M_2(B)}\sqrt{\|P\|}+A_q(B)M_1(B)}{2B}.
\end{aligned}
\tag{5}
$$

The accepted polynomial bound for \(\|P\|\) makes \(C_q(B)\) polynomially bounded. Positivity gives \(\|Pf\|\le\sqrt{\|P\|}\sqrt{Q(f)}\). Applying \(f=Pf-Rf\), Cauchy–Schwarz to the first term, and (2)–(4) to the second proves

$$
\boxed{\displaystyle
\int_{\Omega_B} E^k|f|\,d\omega
\le C_q(B)(2B)^k\sqrt{Q(f)}
\qquad(k\ge qB+1).}
\tag{6}
$$

The constant is independent of \(k\). The weight \(E\) in (4) is integrable at the scalar origin, so this argument requires no scalar cutoff or scalar constant mode.

## Relative cosine tail

Retain the full continued arithmetic term and scalar rank term exactly:

$$
\begin{aligned}
Z_{J,J'}&=2\mathbf1_{JJ'\ne0}\mathcal Z_{J,J'}(1/2),
&g_J(E)&=\mathbf1_{J=0}\sqrt E,\\
R^{[N]}&=Z+H^{[N]}+12g\otimes g,
&P_N&=I+R^{[N]}_{\Omega_B},\\
H^{[N]}_{J,J'}(E,E')
&=2\sum_{k=1}^N(-1)^k(2\pi)^{2k}
\mathcal Z_{J,J'}(k+1/2)
\sum_{r=0}^k
\frac{[(E+J)(E'+J')]^r[(E-J)(E'-J')]^{k-r}}
{(2r)!(2k-2r)!}.
\end{aligned}
\tag{7}
$$

Here \(\mathcal Z\) is the paper's complete arithmetic zeta function. Formula (7) is the symmetric total-degree truncation of the two cosines. No arithmetic denominator is discarded.

For a fixed denominator \(m\), the nonnegative cosine arguments \(u,v\) satisfy

$$
u+v\le\frac{4\pi\sqrt{EE'}}m.
\tag{8}
$$

The absolute sum of terms of total degree \(2k\) is at most \((u+v)^{2k}/(2k)!\). The elementary bound \(|S(J,J';m)|\le m\) therefore bounds the full degree-\(k\) kernel by

$$
2\zeta(2k)\frac{(4\pi)^{2k}(EE')^k}{(2k)!}.
\tag{9}
$$

For \(N\ge qB\), all omitted moments satisfy (6). Define

$$
\begin{aligned}
\rho_{B,N}
&=\frac{(8\pi B)^2}{(2N+3)(2N+4)},\\
T_{B,N}
&=\frac{2\zeta(2N+2)}{1-\rho_{B,N}}\,
\frac{(8\pi B)^{2N+2}}{(2N+2)!},
\qquad
\epsilon_{B,N}=C_q(B)^2T_{B,N}.
\end{aligned}
\tag{10}
$$

Assume \(\rho_{B,N}<1\). Pairing (9) with \(f,g\), using (6) twice, and summing the geometric factorial majorant gives

$$
\boxed{
|\langle f,(R-R^{[N]})g\rangle|
\le\epsilon_{B,N}\sqrt{Q(f)Q(g)}.}
\tag{11}
$$

The same summable positive majorant justifies integrating the cosine tail term by term, including on the scalar row. In particular,

$$
(1-\epsilon_{B,N})P\le P_N
\le(1+\epsilon_{B,N})P.
\tag{12}
$$

No lower eigenvalue bound was used.

For \(N=\lceil tB\rceil\), \(t>4\pi e\), and any fixed \(4\pi<q<t\), Stirling's formula gives

$$
\epsilon_{B,N}
\le\exp[-I(t)B+o(B)],
\qquad
I(t)=2t\log\frac{t}{4\pi e}>0.
\tag{13}
$$

The choice \(t=35\), \(q=4\pi+1\) is valid, and

$$
I(35)=1.7026670164\ldots .
\tag{14}
$$

Its positivity can be checked without decimal estimates: \(\pi<22/7\) and \(e<11/4\) give \(4\pi e<242/7<35\).

## Finite source model

Let \(\nu\) be a finite signed measure on physical columns with \(E'\le L\le2B\), and put

$$
h=(R\nu)_{\Omega_B},\qquad
b_N=(R^{[N]}\nu)_{\Omega_B},\qquad
F(\nu)=\|P^{-1/2}h\|.
\tag{15}
$$

No Hilbert norm is assigned to the source, and atoms are allowed. Applying (6) only on the output side and \(\int E'^k\,d|\nu|\le L^k\|\nu\|_{\rm TV}\) on the source side gives

$$
\begin{aligned}
A_{B,L}&=4\pi\sqrt{2BL},&
\rho_{B,L,N}
&=\frac{A_{B,L}^2}{(2N+3)(2N+4)},\\
\Theta_{B,L,N}
&=\frac{2\zeta(2N+2)}{1-\rho_{B,L,N}}\,
\frac{A_{B,L}^{2N+2}}{(2N+2)!},&
\eta_{B,L,N}(\nu)
&=C_q(B)\|\nu\|_{\rm TV}\Theta_{B,L,N},\\
\|P^{-1/2}(h-b_N)\|
&\le\eta_{B,L,N}(\nu).
\end{aligned}
\tag{16}
$$

The last line follows by taking the supremum of the pairing over \(Q(f)=1\). The source tail also defines an ordinary Hilbert vector, by the pointwise \(EE'\) remainder bound in [polynomial-response-model.md](polynomial-response-model.md).

The range of \(R^{[N]}\), and \(b_N\), lie in

$$
\mathcal V_{B,N}
=\bigoplus_{\substack{J\in\mathbb Z\\0<|J|<2B}}
\operatorname{span}\{1,E,\ldots,E^N\}\big|_J
\ \oplus\
\operatorname{span}\{\sqrt E,E,\ldots,E^N\}\big|_0 .
\tag{17}
$$

Its dimension is at most \((4B+1)(N+1)\). Symmetry makes \(P_N\) the identity on \(\mathcal V_{B,N}^{\perp}\). In an orthonormal basis \(\phi_i\) of \(\mathcal V_{B,N}\), set

$$
(\mathsf M_N)_{ij}=\langle\phi_i,P_N\phi_j\rangle,
\qquad
(\mathbf b_N)_i=\langle\phi_i,b_N\rangle,
\qquad
\mathcal E_N(\nu)=
\sqrt{\mathbf b_N^*\mathsf M_N^{-1}\mathbf b_N}.
\tag{18}
$$

For sufficiently large \(B\), (12) gives \(\mathsf M_N>0\). Its entries use finitely many elementary reference moments and the full arithmetic coefficients in (7). The source vector uses only

$$
\int E^k\,d\nu_J(E)\quad(0\le k\le N),
\qquad
\int\sqrt E\,d\nu_0(E).
\tag{19}
$$

Inverting (12) yields

$$
\sqrt{1-\epsilon_{B,N}}\,\mathcal E_N(\nu)
\le\|P^{-1/2}b_N\|
\le\sqrt{1+\epsilon_{B,N}}\,\mathcal E_N(\nu).
\tag{20}
$$

Consequently the desired inverse energy is enclosed by the finite matrix contraction:

$$
\boxed{
\begin{aligned}
\max\{0,\sqrt{1-\epsilon_{B,N}}\mathcal E_N(\nu)
-\eta_{B,L,N}(\nu)\}
&\le F(\nu)\\
&\le
\sqrt{1+\epsilon_{B,N}}\mathcal E_N(\nu)
+\eta_{B,L,N}(\nu).
\end{aligned}}
\tag{21}
$$

## Current parameter

For \(L=rB\), the source tail in (16) has exponent

$$
\Theta_{B,rB,\lceil tB\rceil}
=\exp[-I_r(t)B+o(B)],
\qquad I_r(t)=I(t)+t\log\frac2r.
\tag{22}
$$

The actual source after [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md) is supported in \(E'\le.28a\), has \(B=.36a\), and obeys

$$
\limsup_{a\to\infty}\frac1a\log\|\nu_a\|_{\rm TV}
\le4\pi\sqrt{.28}=6.6494983057\ldots .
\tag{23}
$$

This includes the actual integer gap multiplicity of rate \(4\pi\sqrt\kappa\). It is not replaced by a unit atom. With \(r=7/9\) and \(t=35\),

$$
\begin{aligned}
I_{7/9}(35)&=34.7588233258\ldots,\\
\limsup_{a\to\infty}\frac1a\log\epsilon_{B,N}
&\le-.36I(35)=-.6129601259\ldots,\\
\limsup_{a\to\infty}\frac1a\log\eta_{B,.28a,N}(\nu_a)
&\le4\pi\sqrt{.28}-.36I_{7/9}(35)
=-5.8636780916\ldots,\\
\dim\mathcal V_{B,N}&\le18.144a^2+O(a).
\end{aligned}
\tag{24}
$$

Thus the source approximation is exponentially negligible even on the scale of a bounded root energy. The unresolved task is to prove the required bound for \(\mathcal E_N(\nu_a)\) itself. The current rational transport reproduces weighted source coordinates; no reproduction or cancellation of the ordinary moments (19) is assumed here.
