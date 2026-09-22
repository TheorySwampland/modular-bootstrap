# Direct field enclosure on a spin dependent shell

Date: 2026-09-23. Combine the actual ordinary degree-\(\lfloor7a/10\rfloor\) construction in [spin shell cost](spin-shell-cost.md) with [its scalar rank lift](spin-shell-rank.md). This note gives a complete-band Hilbert enclosure for the resulting direct field. Three source denominators and 256 kernel denominators suffice to make its approximation error have logarithmic rate strictly below \(\pi-137/3000\). A separate corollary permits only two source denominators and improves this margin to \(289/4500\). No finite field value is evaluated.

The scalar augmented projection and its evaluation constant are derived for the present shell. The three-denominator proof uses a uniform extrapolation bound without source-endpoint monotonicity. The two-denominator corollary proves monotonicity for its different, stronger source-error phase. The signed finite field, inverse energy, inverse rank response, and threshold condition remain outside the conclusion.

## Profile and parameter

Fix

\[
a\ge100,\quad \kappa=\frac1{10},\quad \beta=\frac15,
\quad \gamma=\frac14,\quad b=\kappa a,\quad C=\gamma a,
\quad L=\lfloor7a/10\rfloor,\quad N=L+1.
\]
\[
\alpha_j=\frac{2001}{10000}+\frac54j^2,
\qquad v_j=\frac{2499}{10000}+j^2,
\qquad I_J=(\alpha_{J/a}a,v_{J/a}a)
\quad(|J|\le b).
\tag{1}
\]

Set

\[
u=\frac{2599}{10000},\quad U=ua,
\qquad S_0=4\pi\sqrt\kappa,
\qquad R_0=\frac{1250+\sqrt{1500499}}{249}.
\tag{2}
\]

Every row shell lies strictly inside \(\Omega_C\setminus\Omega_{\beta a}\), and all input energies are at most U. The possible nonzero-spin shell energies above C are retained. On the output cutoff \(\Omega_C\), one still has \(e\le2C\).

The source is the actual continuous vacuum deletion
\(n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}\), with no theta or threshold atom. The measures are \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\) otherwise. Source integrals on nonzero rows start at \(|J|\); only the finitely many integer rows \(|J|\le b\) occur.

Let r be the ordinary row Legendre output of degree L on the intervals (1), let q be the scalar lift, and put \(f=n_a+r+q\). The cited results prove

\[
\int E^k f_J(E)d\omega_J(E)=0
\quad(0\le k\le L,\ J\in\mathbb Z),
\qquad \langle g_C,f\rangle=0,
\quad g_C(E,J)=\mathbf1_{J=0}\sqrt E.
\tag{3}
\]

The constant scalar equality is an ordinary finite-mass constraint. Both actual outputs have relative-reserve logarithmic rate strictly below \(-391/10000\), so their sum retains that rate. This input-cost premise is separate from the field enclosure proved below.

## Exact correlated projection

Let \(\Pi_{J,L}\) be Lebesgue \(L^2(I_J,dE)\) projection onto polynomials of degree at most L, continued polynomially to source arguments. On the scalar interval, put

\[
\phi(t)=\sqrt t-(\Pi_{0,L}\sqrt{\cdot})(t),\qquad
\mathcal N=\int_{I_0}\phi(E)^2dE,
\qquad e_L=\int_0^b\phi(t)n_{a,0}(t)\frac{dt}{t}.
\]

The scalar correction is
\(q_0(E)=-e_LE\phi(E)\mathbf1_{I_0}(E)/\mathcal N\).
The rank-lift theorem proves that \(\mathcal N>0\) and that the displayed source integral is finite. Define

\[
\mathsf P_J=\Pi_{J,L}\quad(J\ne0),\qquad
(\mathsf P_0w)(t)=(\Pi_{0,L}w)(t)
+\phi(t)\frac{\int_{I_0}w(E)\phi(E)dE}{\mathcal N}.
\tag{4}
\]

On the scalar shell, \(\mathsf P_0\) is orthogonal projection onto \(\mathcal P_L+\operatorname{span}\{\sqrt E\}\). Each \(\mathsf P_J\) reproduces ordinary degree L, and \(\mathsf P_0\sqrt E=\sqrt E\). Substitution of the actual row coefficients and scalar correction gives the exact identity

\[
\boxed{
\int w(E)f_J(E)d\omega_J(E)
=\int_0^b[w(t)-(\mathsf P_Jw)(t)]n_{a,J}(t)d\omega_J(t).
}
\tag{5}
\]

For J = 0, the extra scalar term is \(-e_L\int w\phi/\mathcal N\); substituting the definition of \(e_L\) gives (5). This preserves the dependence of both outputs on the source. It also holds for any source replacement with the required finite integrals, provided that replacement receives its own row output and rank lift. No polynomial projection in \(\sqrt E\) is used.

## Uniform exterior norm

For a row parameter j and source energy \(0\le t\le b\), define

\[
\rho_j(t/a)=z_j(t/a)+\sqrt{z_j(t/a)^2-1},
\qquad
z_j(x)=\frac{\alpha_j+v_j-2x}{v_j-\alpha_j}.
\tag{6}
\]

These source arguments have \(z_j(x)>1\). The function \(\rho_j(x)\) decreases in x, and

\[
z_j(0)=\frac{9/20+(9/4)j^2}{249/5000-j^2/4}
\le\frac{4725}{473}<10.
\]

Thus the same useful uniform bound holds even at the extrapolated zero argument of a nonzero row:

\[
1<\rho_j(t/a)\le\rho_j(0)<20.
\tag{7}
\]

The ordinary Legendre evaluation norm is at most
\(N^2\rho_j(t/a)^{N-1}\).
For the scalar augmentation, the new interval has
\(h=(v_0-\alpha_0)/2=249/10000\),
\(z_0=(\alpha_0+v_0)/(v_0-\alpha_0)=750/83\), and
\(r_*=z_0-\sqrt{z_0^2-1}\).
Equations (11) and (14) of its rank-lift theorem give

\[
|\phi(t)|\le60\sqrt{ah}\,N^{-1/2}
[r_*\rho_0(t/a)]^N,
\qquad
\mathcal N\ge\frac{a^2h^2}{96}\frac{r_*^{2N}}{N^3}.
\]

Since \(|I_0|=2ah\), Cauchy–Schwarz gives

\[
|\phi(t)|\frac{\int_{I_0}|\phi|dE}{\mathcal N}
\le|\phi(t)|\frac{\sqrt{2ah}}{\sqrt{\mathcal N}}
\le480\sqrt3\,N\rho_0(t/a)^N.
\]

Consequently the actual augmented norm has the finite bound

\[
\boxed{
\|\mathsf P_0|_t\|_{C(I_0)^*}
\le N^2\rho_0(t/a)^{N-1}
+480\sqrt3\,N\rho_0(t/a)^N
\le833N^2\rho_0(t/a)^N.
}
\tag{8}
\]

Here \(1+480\sqrt3<833\), as follows by squaring \(480\sqrt3<832\). This constant follows from the new lower norm bound and is not imported from the narrower-shell projection. The cited absolute Legendre-tail convergence at t = 0 makes (8) valid there as well.

For later use choose the uniform evaluation bounds

\[
\Lambda_J(t)=
\begin{cases}
833N^2\rho_0(t/a)^N\le833N^2 20^N,&J=0,\\
N^2\rho_{J/a}(t/a)^L\le N^2 20^L,&J\ne0.
\end{cases}
\tag{9}
\]

## Full kernel and source error

Use the cosine factor and Kloosterman sum from [row field evaluation](row-field-evaluation.md):

\[
c_{q,z,J}(E)=
\cos\left(\frac{2\pi\sqrt{(e+j)(E+J)}}q\right)
\cos\left(\frac{2\pi\sqrt{(e-j)(E-J)}}q\right),
\quad z=(e,j),\quad e\ge|j|,
\]
\[
W_{Q,z,J}(t)=2\sum_{q=1}^{Q}\frac{S(j,J;q)}q
\left[c_{q,z,J}(t)-(\mathsf P_Jc_{q,z,J})(t)\right].
\tag{10}
\]

The row label j in z is an integer output spin and is separate from the normalized input label \(J/a\) in (1), (6), and (9). In particular no output-spin restriction to the source rows is made.

The conditions (3) cancel the direct central kernel and the direct scalar rank term. Thus
\(\mathcal R_Cf=\mathcal Q_Cf\), and its finite-denominator part is the source pairing of W. Since each \(\mathsf P_J\) reproduces constants,
\(c_q-\mathsf P_Jc_q=(c_q-1)-\mathsf P_J(c_q-1)\).
The real bound \(|c_q(E)-1|\le8\pi^2eE/q^2\), \(|S|/q\le1\), and \(\zeta(2)=\pi^2/6\) prove

\[
\boxed{
|W_{Q,z,J}(t)|\le C_0e[t+U\Lambda_J(t)],
\qquad C_0=\frac{8\pi^4}{3}.
}
\tag{11}
\]

It is valid for finite Q and for the absolutely convergent infinite sum. The actual upper shell endpoint may be used row by row; U is a common bound. The output factor e is retained down to its scalar origin.

Let \(q^{[3]}_{a,J}\) be the four-seed normal vacuum series through denominators 1, 2, 3, with the subtraction of 1 inside each hyperbolic product bracket, as defined in [source refinement, equation (6)](row-source-refinement.md). Its exact source decomposition is

\[
q^{\rm vac}_{a,J}(t)=q^{[3]}_{a,J}(t)+\eta_{a,J}(t)+c_J,
\qquad
|\eta_{a,J}(t)|\le\frac{64\pi^2}{3}at\,e^{\pi\sqrt{at}},
\]
\[
c_0=0,\qquad |c_J|\le4C_Z\sqrt{|J|},\qquad C_Z=172947960.
\tag{12}
\]

The normal bound follows by summing the intact four-seed bracket
\(64\pi^2at\,q^{-2}e^{4\pi\sqrt{at}/q}\) over \(q\ge4\). In particular it retains t at the scalar source origin. Let \(f^{[3]}\) denote this truncated source, with a minus sign on the source band, plus its own outputs defined by (4)–(5). Both f and \(f^{[3]}\) satisfy (3).

Use the uniform bound (9) and \(e^{\pi\sqrt{at}}\le e^{\pi\sqrt\kappa a}\), without any assertion of joint endpoint monotonicity. The cumulative source estimate \(\sum_J\int_0^b t\,d\omega_J\le3b^2\) gives

\[
\mathcal A_a=64\pi^2ab^2e^{\pi\sqrt\kappa a}
\left[b+833UN^2 20^N\right].
\tag{13}
\]

The paired normal-source uncertainty is at most \(C_0e\mathcal A_a\).
For the continued source term, there are at most 2b nonzero rows and
\(\int_{|J|}^b d\omega_J=\operatorname{arcosh}(b/|J|)\le\log(2b)\).
Define

\[
\mathcal Z_a=8C_Zb^{3/2}\log(2b)
\left[b+UN^2 20^L\right].
\tag{14}
\]

Its contribution is at most \(C_0e\mathcal Z_a\). Only ordinary nonzero-row projections enter (14), because \(c_0=0\). The direct central action vanishing on f does not remove these source coefficients.

The shaped Hilbert norm satisfies
\(\|e\|_{\mathcal H_C}\le\sqrt{24}\,C^{3/2}\), since \(e\le2C\) and \(\int_{\Omega_C}e\,d\omega\le12C^2\). Therefore

\[
\boxed{
\|\mathcal R_Cf-\mathcal R_Cf^{[3]}\|_{\mathcal H_C}
\le C_0\sqrt{24}\,C^{3/2}(\mathcal A_a+\mathcal Z_a).
}
\tag{15}
\]

The same bound holds for source replacement in any finite-Q part. This is a complete \(\mathcal R_C\) comparison: both direct rank terms vanish by construction. It includes all physical output spins in \(\Omega_C\).

## Actual mass and generic denominator tail

The spin-shell cost and rank-lift results give actual numerator bounds

\[
\|r\|_\infty\le660a^2N^2R_0^{N-1}e^{S_0a},
\qquad
\|q\|_\infty\le139392000a^2N^{3/2}R_0^Ne^{S_0a}.
\]

All shell points have \(E>\beta a\) and \(E<U\). The cumulative physical measure bound therefore gives

\[
\omega(\operatorname{supp}(r+q))
\le\frac1{\beta a}\int_{E\le U}E\,d\omega
\le\frac{3u^2}{\beta}a=:\mathfrak m_a<\frac{21}{20}a.
\]

Together with the actual source TV bound, this proves

\[
\boxed{
\|f\,d\omega\|_{\rm TV}\le\mathcal M_a
:=e^{S_0a}\left[
3300ab^2+\mathfrak m_a
\left(660a^2N^2R_0^{N-1}+139392000a^2N^{3/2}R_0^N\right)
\right].
}
\tag{16}
\]

Its logarithmic rate is at most \(z_*=S_0+\tfrac7{10}\log R_0\). The spin dependence of the actual source has already been used in the proved numerator bound for r; replacing that bound by a \(20^L\) TV envelope would unnecessarily lose this rate.

To bound the kernel denominator tail, use only the ordinary moments in (3). The product-to-sum cosine Taylor polynomial through order L is an ordinary polynomial of degree at most L in the input energy E, for each fixed input and output spin. Its real remainder is bounded by
\((16\pi^2eE)^N/[(2N)!q^{2N}]\).
After pairing with f and summing the omitted denominators, every integer \(Q\ge1\) obeys

\[
\boxed{
|(\mathcal Q^{>Q}f)_j(e)|\le\mathcal T_{a,Q}(e)
:=\frac{2\mathcal M_a(16\pi^2eU)^N}
{(2N)!(2N-1)Q^{2N-1}}.
}
\tag{17}
\]

The factor 2 is the canonical kernel prefactor; \(\sum_{q>Q}q^{-2N}\le Q^{1-2N}/(2N-1)\). The scalar augmented projection is not assigned an ordinary source-only Rolle remainder. Equation (17) uses the TV of the complete actual profile instead.

Its output factor \(e^N\) gives

\[
\|\mathcal Q^{>Q}f\|_{\mathcal H_C}
\le\sqrt{6C}\,\mathcal T_{a,Q}(2C),
\tag{18}
\]

because \((e/(2C))^{2N}\le e/(2C)\). The same argument remains valid when a shell row extends above the scalar energy C; only \(E\le U\) was used on the input side.

## Finite enclosure and rate

Split the actual field into its actual-source tail and its finite-Q part, and replace the source only in the latter. The exact approximation target is \(\mathcal Q^{\le Q}f^{[3]}\), defined by the finite sum in (10) and source pairing in (5). No value of this finite field is computed here. The preceding bounds give

\[
|(\mathcal R_Cf)(z)-(\mathcal Q^{\le Q}f^{[3]})(z)|
\le\mathcal T_{a,Q}(e)+C_0e(\mathcal A_a+\mathcal Z_a),
\]
\[
\boxed{
\|\mathcal R_Cf-\mathcal Q^{\le Q}f^{[3]}\|_{\mathcal H_C}
\le\sqrt{6C}\,\mathcal T_{a,Q}(2C)
+C_0\sqrt{24}\,C^{3/2}(\mathcal A_a+\mathcal Z_a).
}
\tag{19}
\]

Every quantity on the right is explicit for all \(a\ge100\). The split uses the tail of the actual f, so there is no additional uncounted tail of \(f^{[3]}\).

Since \(N/a\to7/10\), the normal and central error rates are at most

\[
r_{\rm normal}=\pi\sqrt\kappa+\frac7{10}\log20,
\qquad r_{\rm central}=\frac7{10}\log20.
\tag{20}
\]

Use \(\log20<3\), \(\sqrt\kappa<19/60\), and \(\pi>157/50\) to obtain the strict rational margin

\[
\pi-r_{\rm normal}
>\frac{157}{50}\frac{41}{60}-\frac{21}{10}
=\frac{137}{3000},
\qquad r_{\rm central}<\frac{21}{10}.
\tag{21}
\]

Here \(\log20<3\) follows from \(\sum_{k=0}^{8}3^k/k!>20\), and the pi comparison has the existing finite Machin proof in the cited cost theorem. No derivative of the combined normal-source phase is used.

Stirling's formula in (17) gives the kernel-tail rate

\[
r_{\rm tail}(Q)=z_*+\frac75
\left[1+\log\frac{2\pi\sqrt{u/2}}{(7/10)Q}\right].
\tag{22}
\]

At \(Q=256\), \(\sqrt{u/2}<3/8\) and \(\pi<22/7\) give

\[
\frac{2\pi\sqrt{u/2}}{(7/10)256}
<\frac{165}{12544}<\frac1{64}.
\]

Also \(\log64>4\): for example \(\exp(1)<11/4\) implies \(\exp(4)<(11/4)^4<64\). The spin-shell arithmetic certificate proves \(\log R_0<2297/1000\), and \(S_0<4\). Therefore

\[
r_{\rm tail}(256)
<z_*-\frac{21}{5}
<4+\frac7{10}\frac{2297}{1000}-\frac{21}{5}
=\frac{14079}{10000}<\frac32.
\tag{23}
\]

These bounds put both the central and tail rates below \(\pi-137/3000\). All remaining factors in (19) have zero logarithmic rate. The full-band result is

\[
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|\mathcal R_Cf-\mathcal Q^{\le256}f^{[3]}\|_{\mathcal H_C}
<\pi-\frac{137}{3000}.
}
\tag{24}
\]

## Two-denominator source corollary

The actual profile f remains unchanged. Replace the normal vacuum source approximation by its first two denominators, using the same intact bracket definition as in (12), and denote its own rank-lifted profile by \(f^{[2]}\). The source central coefficients remain separate. Summing the intact bound over \(q\ge3\), now using \(\sum_{q\ge3}q^{-2}\le1/2\), gives

\[
q^{\rm vac}_{a,J}(t)=q^{[2]}_{a,J}(t)+\eta^{[2]}_{a,J}(t)+c_J,
\qquad
|\eta^{[2]}_{a,J}(t)|\le32\pi^2at
\exp\left(\frac{4\pi}{3}\sqrt{at}\right).
\tag{25}
\]

The stronger source exponential in this error bound now makes a simple joint endpoint estimate available. For every input row and \(0<x\le\kappa\),

\[
\frac{d}{dx}\left[\frac{4\pi}{3}\sqrt x
+\frac Na\log\rho_j(x)\right]
=\frac{2\pi}{3\sqrt x}
-\frac{N/a}{\sqrt{(\alpha_j-x)(v_j-x)}}
>6-\frac{71}{100}\frac{25}{3}=\frac1{12}>0.
\tag{26}
\]

Here \(N/a\le71/100\), and
\((\alpha_j-x)(v_j-x)\ge(\alpha_0-\kappa)(v_0-\kappa)>(3/25)^2\).
The positive term exceeds 6 by \(\pi>3\) and \(\sqrt\kappa<1/3\). This is the phase for (25); no analogous monotonicity for the three-denominator error is used.

At the upper source endpoint,

\[
z_j(\kappa)\le\frac{2725}{473}
<\frac12\left(12+\frac1{12}\right),
\qquad \rho_j(\kappa)<12.
\]

Together with (26), this proves
\(e^{(4\pi/3)\sqrt{at}}\rho_j(t/a)^N
\le e^{(4\pi/3)\sqrt\kappa a}12^N\)
on every physical source interval, including the scalar endpoint by continuity. Define

\[
\mathcal A_a^{[2]}=96\pi^2ab^2
e^{(4\pi/3)\sqrt\kappa a}
\left[b+833UN^2 12^N\right].
\tag{27}
\]

The coefficient 96 is \(32\cdot3\), from (25) and the cumulative bound on \(t\,d\omega\). The central coefficient \(\mathcal Z_a\), the actual-profile TV \(\mathcal M_a\), and the actual kernel tail \(\mathcal T_{a,Q}\) are unchanged. Repeating the split in (19) therefore gives

\[
\boxed{
\|\mathcal R_Cf-\mathcal Q^{\le Q}f^{[2]}\|_{\mathcal H_C}
\le\sqrt{6C}\,\mathcal T_{a,Q}(2C)
+C_0\sqrt{24}\,C^{3/2}(\mathcal A_a^{[2]}+\mathcal Z_a).
}
\tag{28}
\]

The normal source rate is now at most
\((4\pi/3)\sqrt\kappa+(7/10)\log12\).
Use \(\log12<5/2\), \(\sqrt\kappa<19/60\), and \(\pi>157/50\) to obtain

\[
\pi-\left[\frac{4\pi}{3}\sqrt\kappa+\frac7{10}\log12\right]
>\frac{157}{50}\frac{26}{45}-\frac74
=\frac{289}{4500}.
\]

The logarithm comparison follows already from the positive exponential partial sum of order eight at \(5/2\). The unchanged central and tail rates lie below this scale as well. At \(Q=256\), the two-denominator conclusion is

\[
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|\mathcal R_Cf-\mathcal Q^{\le256}f^{[2]}\|_{\mathcal H_C}
<\pi-\frac{289}{4500}.
}
\tag{29}
\]

## Evaluation scope

For a future numerical Hilbert enclosure, its scalar-output rounding and truncation errors must preserve a vanishing factor. For every fixed input spin J, the coefficient of \(e^r\) in the scalar-output cosine series is a polynomial in E of degree at most r. The row conditions or the corresponding reproducing projection remove all \(r\le L\); hence the finite field starts at \(e^N\). Integrating a uniform absolute rounding error against \(de/e\) through zero would be invalid.

Equations (24) and (29) bound approximation errors, not the corresponding unevaluated signed main fields. No small direct-field norm, inverse-energy budget, inverse rank response, threshold cancellation, or full spectrum follows without further work. This note performs no quadrature or finite field computation.

## Review

An independent reviewer derived the new augmented norm, uniform row geometry, source-error rates, and actual-profile denominator tail, then read the complete assembled note through (29). The root reviewer separately read the three-denominator proof and the two-denominator corollary in full. Both passes checked the new constant 833, input shells above the scalar cutoff, every source and output spin domain, the actual total variation, the separate continued source uncertainty, the unchanged actual-profile tail in each split, and the scalar-origin factors. Both verified the distinct phase arguments and the strict rational margins. Exact rational checks independently replayed the displayed geometric, norm, factorial-rate, and logarithm comparisons; all local links and equation tags were checked. No direct field center or inverse energy was computed, and no mathematical correction remained at freeze.
