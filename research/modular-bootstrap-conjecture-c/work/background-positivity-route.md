# Algebraic obstruction for the background row completion

Date: 12 September 2026. This note excludes the dyadic scalar completion in [background-row-route.md](background-row-route.md) when its first block is replaced by the proposed rank-two metric \(G_\gamma\), with \(\gamma=1+\sqrt2/100\). The replacement has a charge gap above \(1/2\), but its original charge spectrum contains a different low-energy point with a negative coefficient in the completed distribution. A quadratic-field separation bound and exponentially summable metric displacement make this coefficient accessible by a shrinking nonnegative test, despite accumulation of the remaining endpoint spectra.

For every integer \(K\geq2\), the test limit is exactly \(-4K\). Thus this specified completion fails primary positivity for every permitted dyadic sequence satisfying the transport bound below. The conclusion does not cover the unreplaced first metric from the uniform all-index formula, other first metrics, other bases, or additional modular corrections.

## Construction and statement

Use the charge convention

\[
\Delta_{G,B}(p,n)
=\frac12\left[(p-Bn)^TG^{-1}(p-Bn)+n^TGn\right],
\qquad J=p^Tn\in\mathbb Z.
\tag{1}
\]

The background is \(B=B_*\oplus0_{K-2}\), where

\[
B_*=\frac12\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

The base is \(G_{\rm b}=\sqrt2 I_K\). Set

\[
G_1=\begin{pmatrix}1&1/2\\1/2&\gamma\end{pmatrix}
\oplus\sqrt2 I_{K-2},
\qquad \gamma=1+\frac{\sqrt2}{100}.
\tag{2}
\]

For \(M\geq2\), use the metric in the all-index construction:

\[
\begin{gathered}
k=\lfloor\sqrt M\rfloor,\qquad
\ell=\lfloor M/k\rfloor,\qquad r=M-k\ell,\\
n_M=(k,1)^T,\qquad p_M=(\ell,r)^T,\qquad
v_M=p_M-B_*n_M,\qquad N_M=k^2+1,\\
G_M=
\left[\frac{v_Mv_M^T}{M}
+\sqrt2\left(I_2-\frac{n_Mn_M^T}{N_M}\right)\right]
\oplus\sqrt2 I_{K-2}.
\end{gathered}
\tag{3}
\]

Empty spectator blocks are omitted at \(K=2\). Let \(w_M\) be the square-divisor row coefficients defined in the background construction. The properties needed here are

\[
2w_M\in\mathbb Z,\qquad w_1=-K/2.
\tag{4}
\]

Choose integers \(L_M\) and

\[
t_M=\pi2^{-L_M}>0,\qquad |w_M|t_M\leq2^{-M}.
\tag{5}
\]

Additional smallness conditions needed for the two exact vacuum projections are allowed. Consider

\[
\mathcal F_K
=Z_{G_{\rm b},B}
+\sum_{M\geq1}w_M
\left(Z_{G_M,B}-Z_{(1+t_M)G_M,B}\right).
\tag{6}
\]

The series has the local normal convergence and grouped spectral distribution established in the background note. Terms with \(w_M=0\) may be omitted. Every remaining group has \(|w_M|\geq1/2\), so (5) also gives

\[
t_M\leq2^{1-M}\leq1.
\tag{7}
\]

Let \(\sigma_K\) be the normalized state distribution, with the common vacuum exponent removed, and let \(\nu_K\) be its candidate nonvacuum Virasoro-primary distribution. Define

\[
x=\frac{\gamma}{2(\gamma-1/4)}
=\frac{7498-25\sqrt2}{11246},
\qquad \frac12<x<\frac23.
\tag{8}
\]

There are nonnegative smooth energy bumps \(\phi_\varepsilon\), supported in \((x-\varepsilon,x+\varepsilon)\), with \(\phi_\varepsilon(x)=1\), \(0\leq\phi_\varepsilon\leq1\), and \(\|\phi_\varepsilon'\|_\infty=O(\varepsilon^{-1})\), for which

\[
\boxed{\displaystyle
\lim_{\varepsilon\downarrow0}
\langle\sigma_K,\phi_\varepsilon\rangle
=\lim_{\varepsilon\downarrow0}
\langle\nu_K,\phi_\varepsilon\rangle
=-4K.}
\tag{9}
\]

These are tests of the full distributions, not formal endpoint coefficients. All supports can be kept inside \(0<\Delta<1\). Only spin zero occurs there, since \(\Delta\geq|J|\); equivalently the energy bumps can be multiplied by a nonnegative compact spin cutoff equal to one near zero to give ambient compactly supported tests.

## Exact target in the first metric

The target (8) is the pure momentum energy of \(p=e_1,n=0\). Its coefficient of \(\sqrt2\) in \(\mathbb Q(\sqrt2)\) is strictly negative. This sign will distinguish it from every original charge energy of (3).

There are exactly eight first-block charges at this target. Write \(p=(a,b)\), \(n=(r,s)\), and \(D=\gamma-1/4\). Multiplying the equation \(\Delta=x\) by \(2D\) and expanding (1) gives

\[
\begin{aligned}
0={}&s^2\gamma^2
+(a^2-as+r^2+rs-1)\gamma\\
&+b^2+br-ab-\frac{ar}{2}+\frac{bs}{2}.
\end{aligned}
\tag{10}
\]

Since \(\gamma^2=2\gamma-4999/5000\) and \(\gamma\) is irrational, the coefficient of \(\gamma\) after this substitution must vanish. Therefore

\[
\left(a-\frac s2\right)^2
+\left(r+\frac s2\right)^2
+\frac32s^2=1.
\tag{11}
\]

For integer \(s\), this forces \(s=0\). Equation (10) then reduces to \(a^2+r^2=1\) and \(b^2+br-ab-ar/2=0\). Its complete solution is

\[
\begin{array}{ll}
n=0:&p=\pm(1,0),\ \pm(1,1),\\
n=(r,0),\ r=\pm1:&p=(0,0)\ \text{or}\ (0,-r).
\end{array}
\tag{12}
\]

All eight have \(J=0\).

No spectator charge can accompany one of the target states or produce another solution. The first-block charge gap is greater than \(1/2\), as proved by the metric comparison in the background note. A nonzero spectator charge has dimension at least \(1/(2\sqrt2)\). Their sum exceeds \(x\). With zero first-block charge, a pure spectator energy is a nonnegative rational multiple of \(\sqrt2\), which cannot equal (8). Oscillator levels begin at one. Thus the complete rank-\(K\) state multiplicity at \(x\) in \(G_1\) is eight.

## Algebraic form of every remaining original charge

For a first-block charge, write \(z,u\in\mathbb Z^2\) and \(q=z-B_*u\in\tfrac12\mathbb Z^2\). The adjugate of the first block in (3), using \(n_M^Tv_M=M\), gives

\[
q^TG_M^{-1}q
=\frac{(q^Tn_M)^2}{M}
+\frac{N_M\det(v_M,q)^2}{\sqrt2 M^2}.
\tag{13}
\]

Here and below the matrix operations in first-block expressions use only the two-dimensional block. Consequently the full charge dimension is

\[
\begin{aligned}
\Delta_M={}&
\frac{(q^Tn_M)^2+(v_M^Tu)^2}{2M}\\
&+\sqrt2\left[
\frac{N_M\det(v_M,q)^2}{4M^2}
+\frac{\det(n_M,u)^2}{2N_M}
+\frac{|p_\perp|^2}{4}
+\frac{|n_\perp|^2}{2}
\right].
\end{aligned}
\tag{14}
\]

Both rational coefficients are nonnegative. Oscillators add a nonnegative integer to the first coefficient. Uniqueness of the representation in \(\mathbb Q(\sqrt2)\) and the negative \(\sqrt2\) coefficient in (8) therefore exclude \(x\) from every original \(M\geq2\) spectrum.

The base energy has the form

\[
\Delta_{G_{\rm b},B}
=\sqrt2\left(\frac{|p-Bn|^2}{4}+\frac{|n|^2}{2}\right),
\tag{15}
\]

so the same argument excludes \(x\) from the base spectrum, including oscillators.

For later quantitative use, a common denominator of both coefficients in (14) is

\[
Q_M=64M^2N_M\leq128M^3.
\tag{16}
\]

Indeed, \(q,v_M\) are half-integral, their dot products with integer vectors are half-integral, and \(\det(v_M,q)\) is quarter-integral. The four denominators needed in (14) divide \(8M\), \(64M^2\), \(2N_M\), and \(4\), respectively. Thus any original endpoint can be written

\[
e=\frac{U_M+\sqrt2 V_M}{Q_M},
\qquad U_M,V_M\in\mathbb Z_{\geq0}.
\tag{17}
\]

If \(e\leq R\) for fixed \(R<\infty\), nonnegativity gives \(U_M,V_M\leq C_RQ_M\).

## Separation and perturbation

Put \(a=7498\), \(b=-25\), and \(d=11246\), so \(x=(a+\sqrt2 b)/d\). For (17), let

\[
A_M=dU_M-aQ_M,\qquad
C_M=dV_M-bQ_M.
\]

These are integers, and \(C_M>0\). Hence \(A_M^2-2C_M^2\) is a nonzero integer. On every fixed bounded original-energy window, both \(|A_M|\) and \(|C_M|\) are \(O_R(Q_M)\), so taking the quadratic-field norm gives

\[
|e-x|
=\frac{|A_M+\sqrt2 C_M|}{dQ_M}
\geq c_RQ_M^{-2}
\geq c_R'M^{-6}.
\tag{18}
\]

All \(M\geq2\) original endpoints therefore have polynomial separation from the target. This uses only the norm in \(\mathbb Q(\sqrt2)\), not a quantitative transcendence theorem.

Every nonzero-charge perturbed endpoint is transcendental. At any original metric \(G_M\), define algebraic numbers

\[
A=\frac12(p-Bn)^TG_M^{-1}(p-Bn),\qquad
C=\frac12n^TG_Mn.
\]

They obey \(A,C\geq0\) and \(A+C>0\) for a nonzero charge. At scale \(\sigma=1+t_M\), including oscillator level \(j\in\mathbb Z_{\geq0}\), the energy is

\[
e_\sigma=\frac A\sigma+C\sigma+j.
\tag{19}
\]

If \(e_\sigma\) were algebraic, then

\[
C\sigma^2+(j-e_\sigma)\sigma+A=0
\]

would be a nonzero polynomial equation with algebraic coefficients for the transcendental number \(\sigma=1+\pi2^{-L_M}\). This is impossible. The argument includes \(A=0\) and \(C=0\): the polynomial is nonzero because \(A+C>0\). Zero-charge oscillator endpoints are integers and also miss \(x\). No distinctness assumption on the dyadic scales is needed.

## Transport and shrinking test

The original metrics, including (2), satisfy the coarse bounds \(I/16\preceq G_M\preceq9I\). For every active group, (7) keeps the scaling path between \(I/16\) and \(18I\). Since \(\|B\|=1/2\), writing \(S=|p|^2+|n|^2\) gives the uniform charge bound

\[
\Delta_{\sigma G_M,B}(p,n)
\geq\frac1{36}\left(|p-Bn|^2+|n|^2\right)
\geq\frac1{72}S,
\qquad 1\leq\sigma\leq1+t_M.
\tag{20}
\]

Differentiating (19) along this path also gives \(|\partial_\sigma e_\sigma|\leq C S\), with \(C\) independent of \(M\). On a fixed neighborhood of \(x\) with upper endpoint below one, any pair having an endpoint in that neighborhood therefore belongs to a fixed finite set of charges, uniformly in \(M\), and has no oscillator excitation. Its other endpoint lies in a fixed bounded energy window, so (18) applies to its original endpoint.

On this finite charge set, (5), (7), and the derivative bound imply

\[
|e_{1+t_M}-e_1|\leq C_R2^{-M},\qquad
\sum_{\text{relevant charge}}|w_M|\,
|e_{1+t_M}-e_1|\leq C_{R,K}2^{-M}.
\tag{21}
\]

The second sum includes all pairs that can meet the neighborhood with either endpoint. It is the grouped transport estimate required for the spectral distribution; it does not claim summability of the absolute endpoint masses.

Choose \(M_0\geq2\) so that the first bound in (21) is at most half the separation in (18) for every \(M\geq M_0\). Both endpoints of every relevant pair in those groups then have distance at least \((c/2)M^{-6}\) from \(x\). With

\[
N(\varepsilon)=\left\lfloor\left(\frac{c}{4\varepsilon}\right)^{1/6}\right\rfloor,
\tag{22}
\]

the groups \(M_0\leq M\leq N(\varepsilon)\) vanish against \(\phi_\varepsilon\). For the remaining tail, the mean value theorem and the weighted bound in (21) give

\[
\left|\sum_{M>N(\varepsilon)}
\langle\sigma_{K,M},\phi_\varepsilon\rangle\right|
\leq\frac{C_K}{\varepsilon}
\sum_{M>N(\varepsilon)}2^{-M}
\leq\frac{C_K'}{\varepsilon}2^{-N(\varepsilon)}
\longrightarrow0.
\tag{23}
\]

Here \(\sigma_{K,M}\) denotes the \(M\)-th weighted difference in (6). The base and finitely many groups \(M<M_0\) are ordinary locally finite signed measures. Their shrinking-test limit is their coefficient at \(x\). Equations (14), (15), and (19) exclude every contribution except the eight original \(M=1\) charges in (12). Therefore the state limit is \(8w_1=-4K\), proving the first equality in (9).

## Primary distribution and scope

For completeness, write

\[
\prod_{n\geq1}(1-q^n)=\sum_{j\geq0}c_jq^j,
\qquad c_j\in\mathbb Z,
\]

and let \(\tau_{a,b}\) translate the two weights by \((a,b)\). The exact candidate primary distribution is

\[
\nu_K=\sum_{a,b\geq0}c_ac_b\,\tau_{a,b}\sigma_K
-\left[\delta_{(0,0)}-\delta_{(1,0)}
-\delta_{(0,1)}+\delta_{(1,1)}\right].
\tag{24}
\]

The convolution is locally well-defined, because the state distribution is supported in the nonnegative weight cone and only finitely many translates meet a bounded energy window. Every nontrivial translate raises the dimension by at least one. The subtracted vacuum polynomial has no support in \(0<\Delta<1\). Hence \(\nu_K=\sigma_K\) throughout that band, which proves the primary equality in (9).

A positive distribution is nonnegative on every nonnegative smooth test. Equation (9) therefore rules out primary positivity and membership in \(\mathcal T_K\) for the completion (6), for every \(K\geq2\). All further smaller choices used to obtain the exact vacuum rows are covered by (5). The proof permits any coincidences among other perturbed endpoints and controls their possible accumulation through (18) and (23).

The obstruction has moved from dimension \(1/2\) to the target (8). It specifically uses the proposed \(G_\gamma\) first-metric replacement and the base and scaling family stated here. It proves neither failure of every fixed-background completion nor an upper bound for conjecture C. The uniform-formula first metric, different row seeds, compensating modular corrections, and positivity outside this class remain separate questions.

The later [uniform background theorem](uniform-background-route.md) separately excludes the unreplaced first metric by an elementary all-index classification at a different energy. Thus both first-metric choices explicitly proposed in the background construction fail positivity; the present theorem retains its stated optional-metric scope.

## Verification

The target multiplicity was derived independently by two agents. Two further full-artifact reviews accepted the exact eight-charge classification, spectator exclusion, algebraic decomposition and denominator, quadratic-field separation, transcendence including \(A=0\), zero-weight handling, uniform transport, shrinking-test limit, and primary convolution. The lead also read the full proof and accepted its mathematical argument. Review corrected the inline math rendering and one denominator's formatting; no mathematical correction or additional assumption was needed. Math delimiters and trailing whitespace were checked. The first-metric replacement, both chiral rows, all-index compactness, and the underlying completion were independently reviewed in the background construction. No numerical truncation or transcendence measure is used in the proof. This note is frozen.
