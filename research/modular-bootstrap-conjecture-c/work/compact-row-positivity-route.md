# Positivity of the compact row construction

Date: 12 September 2026. This note tests the specific compact rank-two metric sequence behind the [infinite modular row completion](infinite-cycle-route.md), replacing its deliberately anisotropic first metric by the same compact formula used at all other indices. The scalar perturbation version fails primary positivity for every integer \(K\geq2\), for every choice of its permitted positive perturbation sizes. A complete spectral band contains a single signed dipole with nonzero coefficient, so accumulating spectra cannot cancel its negative atom.

A determinant-preserving shear gives a concrete improvement: it cancels an entire scalar charge sublattice in every summand while preserving both exact Virasoro vacuum rows. The resulting primary distribution has no support in \(0<\Delta<1/(2\sqrt2)\). This is a proved empty band for a signed distribution, not a positive spectrum or an asymptotic gap construction. A separate reviewed algebraic-isolation argument excludes the rapidly decaying dyadic implementation by a negative primary test at dimension \(1/2\).

## The compact sequence and its primary distribution

Fix \(K\geq2\), and put

\[
B_K(q)=(1-q)\prod_{n\geq1}(1-q^n)^{K-1}
=1+\sum_{M\geq1}b_Mq^M,
\qquad
w_M=\frac12\sum_{d^2\mid M}\mu(d)b_{M/d^2}.
\tag{1}
\]

The [convergent square-divisor identity](infinite-cycle-route.md#exact-integer-theta-row-identity) is

\[
B_K-1=\sum_{M\geq1}w_M(\theta_M-1),
\qquad
\theta_M(\tau)=\sum_{j\in\mathbb Z}q^{Mj^2}.
\tag{2}
\]

In particular \(2w_M\) is integer and the weights have subexponential growth at every fixed \(K\).

For every \(M\geq1\), including \(M=1\), define

\[
\begin{gathered}
k=\lfloor\sqrt M\rfloor,\quad
l=\lfloor M/k\rfloor,\quad r=M-kl,\\
m=(k,1)^t,\quad u=(l,r)^t,\quad
N=l^2+r^2,\quad v=(-1,k)^t,\\
G_M=\frac{mm^t}{M}
+\sqrt2\left(I-\frac{uu^t}{N}\right),
\qquad
\mathbf G_M=G_M\oplus\sqrt2 I_{K-2}.
\end{gathered}
\tag{3}
\]

Here \(m^tu=M\). The empty spectator block at \(K=2\) is omitted. The first metric is

\[
G_1=\begin{pmatrix}1&1\\1&1+\sqrt2\end{pmatrix}.
\tag{4}
\]

It is related by an integral unimodular change of basis to \(\operatorname{diag}(1,\sqrt2)\); no long circle is introduced.

The compact scalar-perturbation construction is

\[
\mathcal F_K^{\rm sc}
=\mathcal Z_{\sqrt2 I_K}
+\sum_{M\geq1}w_M
\left(\mathcal Z_{\mathbf G_M}
-\mathcal Z_{(G_M+\delta_MI_2)\oplus\sqrt2 I_{K-2}}\right),
\qquad
0<\delta_M<\frac1{200}.
\tag{5}
\]

For the exact row completion, the \(\delta_M\) are transcendental over \(\mathbb Q(\sqrt2)\), such as sufficiently small values \(\pi2^{-L_M}\), and obey the summability and uniform vacuum-projection choices in the preceding note. The obstruction proved below uses only their positivity and displayed upper bound. It is consequently independent of those further smallness choices.

The Narain convention is

\[
h_G(p,n)=\frac14(p+Gn)^tG^{-1}(p+Gn),\qquad
\bar h_G(p,n)=\frac14(p-Gn)^tG^{-1}(p-Gn),
\]

\[
\Delta_G(p,n)
=\frac12(p^tG^{-1}p+n^tGn),\qquad J=p^tn.
\tag{6}
\]

All oscillators add nonnegative integer levels to the two weights. The normal modular sum, its order-at-most-one spectral distribution and the exact primary deconvolution are those in [Infinite modular correction](infinite-cycle-route.md) and [Integer flux](integer-flux-route.md#exact-primary-distribution). In particular, on \(0<\Delta<1\), the nonvacuum primary distribution equals the state distribution: every nontrivial inverse-oscillator translate raises dimension by an integer, and the vacuum polynomial is supported at dimensions \(0,1,2\).

## Uniform control of every charge

The inverse of (3) is

\[
G_M^{-1}
=\frac{uu^t}{M}+\frac{N}{\sqrt2 M^2}vv^t.
\tag{7}
\]

This follows by taking the adjugate of the two rank-one terms in \(G_M\), using \(\det G_M=\sqrt2 M/N\). Thus for \(z=(a,b)^t\in\mathbb Z^2\),

\[
z^tG_Mz
=\frac{(ka+b)^2}{M}
+\frac{\sqrt2(-ra+lb)^2}{N},
\tag{8}
\]

\[
z^tG_M^{-1}z
=\frac{(la+rb)^2}{M}
+\frac{N(a-kb)^2}{\sqrt2 M^2}.
\tag{9}
\]

We will also use the uniform matrix bound

\[
\frac1{12}I_2\preceq G_M\preceq4I_2.
\tag{10}
\]

Indeed, \(\operatorname{tr}G_M=(k^2+1)/M+\sqrt2<4\). For \(k=1\), \(M=l\leq3\), \(r=0\), so \(N\leq3M\). For \(k\geq2\), \(l\leq k+2\leq2k\) and \(r^2<k^2\leq kl\), giving \(N<3kl\leq3M\). Therefore \(\det G_M=\sqrt2 M/N\geq\sqrt2/3>1/3\), and its smaller eigenvalue exceeds \(1/12\).

**Lemma 1.** Every nonzero pure-winding charge has dimension at least \(1/4\), except the two vectors \(n=\pm e_1\) at \(M=3\), whose dimension is \(1/6\). Every other winding at \(M=3\) has dimension at least \(2/3\). Every nonzero pure-momentum charge at any \(M\) has dimension at least \(2/(5\sqrt2)\).

**Proof for winding.** Suppose \(k\geq2\). If \(a=0\), or \(a,b\) have opposite signs, with \(b\ne0\), then \(|-ra+lb|\geq l\). Since \(r<k\leq l\), the second term in (8) is greater than \(\sqrt2/2>1/2\). In the remaining case \(a\ne0\) and \(ab\geq0\), \(|ka+b|\geq k\), so the first term is at least

\[
\frac{k^2}{M}\geq\frac{k}{k+2}\geq\frac12.
\tag{11}
\]

For \(k=1\), the three possibilities are \(M=l=1,2,3\), \(r=0\), and (8) becomes \((a+b)^2/M+\sqrt2 b^2\). If \(b\ne0\), this is at least \(\sqrt2\). If \(b=0\), it equals \(a^2/M\). The only nonzero vectors giving a value below \(1/2\) are \(M=3,a=\pm1,b=0\); all other vectors at \(M=3\) give at least \(4/3\). Dimension is half the quadratic form, proving the winding assertions.

**Proof for momentum.** For \(k\geq2\), if \(a\ne0\) and \(ab\geq0\), then \(|la+rb|\geq l\). Since \(M=kl+r<l(k+1)\),

\[
\frac{l^2}{M}>\frac{l}{k+1}
\geq\frac{k}{k+1}\geq\frac23.
\tag{12}
\]

If \(a=0,b\ne0\), then the second term in (9), together with \(M^2=(m^tu)^2\leq(k^2+1)N\), is at least

\[
\frac{k^2N}{\sqrt2 M^2}
\geq\frac{k^2}{\sqrt2(k^2+1)}
\geq\frac4{5\sqrt2}.
\tag{13}
\]

If \(ab<0\), the same term is at least \((k+1)^2/[\sqrt2(k^2+1)]>1/\sqrt2\). For \(k=1\), (9) is \(l a^2+(a-b)^2/\sqrt2\), which is at least \(1/\sqrt2\) for every nonzero integer vector. All cases give the claimed dimension bound. \(\square\)

For the scalar perturbation in (5), (10) gives

\[
G_M+\delta_MI_2
\preceq(1+12\delta_M)G_M
\preceq\frac{53}{50}G_M.
\]

Every perturbed nonzero momentum charge consequently has dimension at least

\[
\frac{50}{53}\,\frac2{5\sqrt2}
=\frac{20}{53\sqrt2}>\frac14.
\tag{14}
\]

Perturbed winding energies only increase. Spectator charges have minimum dimension \(1/(2\sqrt2)>1/4\), the base has the same minimum, and every oscillator excitation has dimension at least one. A charge with both momentum and winding has the sum of their nonnegative energies. These observations control the entire state spectrum, not a finite charge cutoff.

## The unavoidable scalar-perturbation dipole

At \(M=3\),

\[
G_3=
\begin{pmatrix}
1/3&1/3\\
1/3&1/3+\sqrt2
\end{pmatrix}.
\tag{15}
\]

Its two pure-winding vectors \(n=\pm e_1,p=0\) have dimensions

\[
e_3=\frac16,\qquad
e'_3=\frac16+\frac{\delta_3}{2}<\frac14
\tag{16}
\]

before and after the scalar perturbation. Lemma 1 and (14) prove that no other charge, base state, spectator or oscillator can enter \(0<\Delta<1/4\).

Since three has no nontrivial square divisor, \(2w_3=b_3\). Extracting the first three coefficients of (1) gives

\[
\begin{aligned}
b_3
&=-\binom K3+K(K-1)-(K-1)\\
&=\frac{(K-1)\bigl(10-(K-4)^2\bigr)}6.
\end{aligned}
\tag{17}
\]

This is nonzero for every integer \(K\geq2\); it is positive at \(2\leq K\leq7\) and negative at \(K\geq8\).

**Proposition 2.** On the complete band \(0<\Delta<1/4\), the state distribution of (5), and also its nonvacuum primary distribution, is exactly

\[
b_3\left(
\delta_{(h,\bar h)=(1/12,1/12)}
-\delta_{(h,\bar h)=(1/12+\delta_3/4,\,
                         1/12+\delta_3/4)}
\right).
\tag{18}
\]

The two atoms are distinct and one has negative coefficient. Hence (5) has no positive primary decomposition for any integer \(K\geq2\) or any allowed positive perturbation sizes.

This restriction is an identity of distributions: every other summand vanishes on the whole band. There is no termwise atom extraction from an accumulating support and no unproved continuity of vacuum projection in this step. Fourier–Laplace uniqueness, as in [Metric-collision positivity](metric-collision-positivity-route.md#collision-sum-on-a-compact-metric-curve), also rules out an alternative positive state measure with the same function.

The first metric (4) can instead be replaced by \(\operatorname{diag}(1,\sqrt2)\), with a positive scalar perturbation of the same size: its charge spectrum also misses this band and its projected theta row is \(\theta_1\). Arbitrary additional modular corrections or other base spectra that enter the band are outside Proposition 2.

## What a small general perturbation must preserve

There is a useful directional form of the obstruction. Replace the scalar perturbations by arbitrary real symmetric \(H_M\) with \(\|H_M\|<1/200\). By (10),

\[
\frac{47}{50}G_M
\preceq G_M+H_M
\preceq\frac{53}{50}G_M.
\tag{19}
\]

Every original winding charge other than the exceptional \(M=3\) pair therefore remains above \(47/200>1/5\); momenta remain above the bound (14). The exceptional winding energy becomes \(1/6+(H_3)_{11}/2\), which lies in \((0,1/5)\). Thus, whenever the corresponding grouped distribution is defined, positivity requires

\[
(H_3)_{11}=0.
\tag{20}
\]

Otherwise a nonzero dipole of coefficient \(b_3\) remains isolated in \(0<\Delta<1/5\). Condition (20) removes this particular obstruction; it does not imply positivity elsewhere.

For example, \(H_3=t\begin{pmatrix}0&1\\1&0\end{pmatrix}\), with sufficiently small \(t\) transcendental over \(\mathbb Q(\sqrt2)\), preserves the exceptional winding energy while removing every nonzero chiral charge. Its transcendental coefficient matrix is invertible, so the integer equation \(p=(G_3+H_3)n\) forces \(n=p=0\). This finite replacement preserves the two exact projected rows. The following shear implements the same idea at every index and preserves a larger charge set.

## Determinant-preserving shear

Write \(G_M=\begin{pmatrix}A&B\\B&C\end{pmatrix}\), and set

\[
G_M(t)=
\begin{pmatrix}
A&B+t\\
B+t&C+(2Bt+t^2)/A
\end{pmatrix}.
\tag{21}
\]

It has

\[
G_M(t)_{11}=A,\qquad
\det G_M(t)=AC-B^2,\qquad
\bigl(G_M(t)^{-1}\bigr)_{22}
=\frac{A}{AC-B^2}.
\tag{22}
\]

The matrix is positive definite for every real \(t\), since its upper-left entry and determinant are positive. Small \(t\) keeps it in the same fixed compact metric neighborhood.

Every charge with first-block components

\[
p_1=0,\qquad n_2=0
\tag{23}
\]

has both weights unchanged by (21). Its first-block spin is zero and its dimension is \(\tfrac12[(G_M^{-1})_{22}p_2^2+A n_1^2]\), which is fixed by (22). Arbitrary spectator charges and oscillator descendants can be appended without changing this equality. The complete sectors (23) therefore cancel identically in the difference of the two Narain functions.

For nonzero \(t\) transcendental over \(\mathbb Q(\sqrt2)\), there are no nonzero chiral charges at \(G_M(t)\). The first component of an integer equation \(p=G_M(t)n\) forces \(n_2=0\), because \(A,B\in\mathbb Q(\sqrt2)\). Its second component then forces \(n_1=0\). The irrational spectators also have no chiral charges. The same argument with \(p\) negated applies on the other chiral axis.

The unperturbed metric has exactly the charge row \(\theta_M\) on each side. Consequently each shear difference has the same projected row \(\eta^{-K}(\theta_M-1)\) as before.

## A larger complete empty band

Put

\[
g_*=\frac1{2\sqrt2}.
\tag{24}
\]

**Lemma 2.** For each fixed \(M\), every original first-block charge outside (23) has dimension strictly greater than \(g_*\). Its minimum \(s_M\) over these charges exists and satisfies \(s_M>g_*\).

If \(n_2=b\ne0\), consider its winding contribution (8). If \(n_1=a=0\), or \(ab<0\), then its dimension is at least \(\sqrt2 l^2/(2N)>g_*\), since \(r<l\). If \(a,b\) have the same sign and are nonzero, \(|ka+b|\geq k+1\), so its dimension is at least \((k+1)^2/(2M)>1/2\). These statements include \(k=1\).

If \(p_1=a\ne0\), consider (9). For \(ab<0\), its second term gives dimension at least

\[
\frac{(k+1)^2}{2\sqrt2(k^2+1)}>g_*.
\tag{25}
\]

For \(k\geq2\) and \(ab\geq0\), the first term gives \(l^2/(2M)\). If \(l=k\), then \(M\leq k^2+k-1\) and

\[
\frac{l^2}{2M}
\geq\frac{k^2}{2(k^2+k-1)}\geq\frac25>g_*.
\tag{26}
\]

If \(l\geq k+1\), then \(M<l(k+1)\) gives \(l^2/(2M)>1/2\). For \(k=1\), the expression \(l a^2+(a-b)^2/\sqrt2\) gives momentum dimension at least \(1/2\). The other charge contribution is nonnegative, completing the strict bound. Properness of the fixed positive quadratic form means its minimum on the residual integer set is attained, so \(s_M>g_*\).

Choose the shear parameter \(t_M\) small enough that, for some \(\varepsilon_M>0\),

\[
(1-\varepsilon_M)G_M
\preceq G_M(t_M)
\preceq(1+\varepsilon_M)G_M,
\qquad
(1-\varepsilon_M)s_M>g_*.
\tag{27}
\]

The total dimension of every residual charge then stays strictly above \(g_*\): inversion gives a momentum factor at least \(1/(1+\varepsilon_M)\geq1-\varepsilon_M\), and winding has the latter factor directly, so their sum is bounded below by \((1-\varepsilon_M)s_M\). Such a parameter exists separately at every \(M\), since \(s_M>g_*\).

At the same time choose \(t_M\), for example along \(\pi2^{-L}\), so small that

\[
\sum_M|w_M|\,\|G_M(t_M)-G_M\|<\infty
\tag{28}
\]

and the finitely many compact-left vacuum-projection bounds through index \(M\) in the preceding construction hold. These requirements are compatible with (27). The metric-dependent finite-temperature functions vary continuously as \(t_M\to0\). On a vacuum-projection strip, the original nonchiral charges converge uniformly by Gaussian domination, while the original chiral line has the summable bound \(2\sum_{j\ne0}e^{-2\pi x Mj^2}\). Spin preservation supplies that bound for the shears just as for the scalar perturbations.

It follows that

\[
\mathcal F_K^{\rm sh}
=\mathcal Z_{\sqrt2 I_K}
+\sum_{M\geq1}w_M
\left(\mathcal Z_{\mathbf G_M}
-\mathcal Z_{G_M(t_M)\oplus\sqrt2 I_{K-2}}\right)
\tag{29}
\]

converges absolutely and normally on \(\mathbb H^2\), is fully modular invariant, and has both exact locally uniform vacuum projections

\[
\lim_{Y\to\infty}e^{-\pi KY/12}\mathcal F_K^{\rm sh}(\tau,iY)
=\chi_0^{(K)}(\tau),
\tag{30}
\]

and its left analogue. Each finite grouped sum has signed integer state coefficients, by opposite-charge pairing and \(2w_M\in\mathbb Z\).

**Proposition 3.** The state distribution of (29) has no nonvacuum support in \(0<\Delta<g_*\), and the same is true of its nonvacuum Virasoro-primary distribution.

The sectors (23) cancel exactly. Every remaining charge of either endpoint lies above \(g_*\) by (27), and spectator and oscillator excitations can only increase dimension. The base has no nonvacuum state below \(g_*\). Each grouped distribution thus vanishes on the claimed open band, and so does its limit. Since \(g_*<1\), inverse-oscillator convolution and vacuum subtraction do not change that conclusion.

No statement about the coefficient at \(\Delta=g_*\) follows from this argument. Residual spectra can accumulate at the threshold, so an endpoint coefficient there cannot be read from formal summands. Positivity at and above the threshold also remains outside Proposition 3. The empty-band scale is fixed as \(K\) grows and supplies no fixed positive margin above \(K/12\).

For the explicit implementation

\[
t_M=\pi2^{-L_M}>0,\qquad
t_M\leq\frac{2^{-M}}{1+|w_M|},\qquad
t_M<\frac1{200},
\tag{31}
\]

the separate [Algebraic energy isolation](algebraic-collision-route.md) proves that nonnegative shrinking tests centered at \(\Delta=1/2\) have primary-distribution limit \(-K\). Its polynomial separation of the original quadratic-field energies and exponentially small weighted displacement control the infinite tail. Thus this implementation of (29) is also nonpositive, despite Proposition 3. Condition (31) can be imposed together with the gap and projection choices here, but mere summability in (28) is not being identified with that stronger transport bound. Other metric or base choices, compensating modular corrections and perturbations outside the specified shear class are not excluded by that separate result.

## Consequence

The failure of the compact scalar perturbations is unconditional within (3)–(5), and does not depend on arithmetic avoidance of spectral coincidences or the anisotropic first metric of the earlier example. It imposes an exact preservation condition on a wider class of small metric perturbations.

The shear construction satisfies that condition and preserves a full scalar sublattice. It realizes the same exact vacuum rows with a larger complete empty band, while leaving a signed primary distribution. Within the summable half-integer collision class, the [integer-flux criterion](integer-flux-route.md#positivity-plus-the-isolated-row-gives-an-admissible-spectrum) would make global primary positivity sufficient for an admissible torus spectrum. This note proves no such positivity and no asymptotic high-gap construction.

## Verification

Two independent investigators found the compact \(M=3\) obstruction. The integer-vector bounds, coefficient \(b_3\), full-band support statement and primary deconvolution were independently checked. The lead independently proposed and checked the determinant-preserving shear. Two complete artifact reviews accepted the larger-band construction, its full integer-vector case split, attained strict residual minimum and compatible convergence conditions. Review corrected the sentence after (27) to bound the total dimension, rather than claim that each of its two nonnegative parts is separately above the threshold. No required mathematical correction remains, and this note is frozen.

Bounded Python checks run through uv verified the gap inequalities for \(1\leq M\leq200\) and charge coordinates from \(-4\) to \(4\), and the coefficient formula for \(2\leq K\leq50\). The complete proofs above do not depend on these scans. Math delimiters and whitespace were checked. The linked algebraic-isolation limitation received three independent complete reviews; its explicit exponential-transport scope is retained in (31).
