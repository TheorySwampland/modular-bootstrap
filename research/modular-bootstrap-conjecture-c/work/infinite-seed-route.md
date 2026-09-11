# Infinite seed route

Date: 11 September 2026. This note tests a singular infinite completion beyond the finite-seed obstruction in [Spinning seed route](spinning-seed-route.md). A quadratic spin lattice admits an explicit modular completion with integer, purely atomic coefficients. It contains a low seed and has no Virasoro vacuum; it is not a counterexample. Removing its finitely many low seeds by the standard Keller–Maloney completion, then inserting that vacuum, restores a nonzero scalar continuum.

The regulator analysis gives a separate necessary condition. A spinning-seed list with positive integer limiting weights on infinitely many distinct seeds cannot converge through positive completed spectra with bounded thermal trace. A thermally bounded signed resummation of that list must have unbounded negative spectral variation. This statement uses thermal convergence, without assuming convergence of the density or its Taylor series at threshold. An elementary example shows why the necessary cancellation is compatible with a positive atomic limit.

## Convention

Write

\[
\xi=\frac{c-1}{24},\qquad a=2\xi,\qquad
E=H+\bar H-a,\qquad J=H-\bar H.
\]

For an induced scalar write \(e=h+\bar h-a\). The reduced partition function is \(F=\sqrt y\,|\eta|^2 Z\). Denote by \(\mathcal P_{E,J}\) the standard analytically continued Poincaré seed, with the convention and primary source verification of [Spinning seed route](spinning-seed-route.md#seed-and-regularization).

For \(J\ne0\) its induced scalar measure is

\[
2\sigma_0(|J|)\delta_0(de)+r_{E,J}(e)\mathbf1_{e>0}\,de.
\tag{1}
\]

The function \(r_{E,J}\) is entire. The completed Virasoro vacuum contributes the induced threshold coefficient \(-6\). These are the fixed regularization coefficients of [Keller–Maloney, arXiv:1407.6008v1, 22 July 2014, equations (72) and (76)](https://arxiv.org/pdf/1407.6008v1).

Throughout the scalar measure below excludes the complete original vacuum character contribution. In particular, reduced vacuum descendant subtraction terms are not counted as nonvacuum scalar atoms.

## Thermal cost of regulator removal

**Proposition 1.** At a fixed \(c\), let

\[
F_N=F_{\mathrm{vac}}+\sum_n w_{n,N}\mathcal P_{E_n,J_n},
\qquad w_{n,N}\ge0,\quad J_n\ne0,
\tag{2}
\]

where each sum is finite. Suppose that for infinitely many distinct seeds, \(w_{n,N}\to d_n\) with \(d_n\) a positive integer. Let \(\nu_N\) be the resulting nonvacuum scalar signed measure. If its scalar Laplace transform

\[
Q_N(y)=\int_{[0,\infty)}e^{-2\pi ye}\,d\nu_N(e)
\tag{3}
\]

is bounded above at any fixed \(y>0\), then its negative weighted variation diverges. More precisely, with

\[
D_N=-6+2\sum_n w_{n,N}\sigma_0(|J_n|),
\tag{4}
\]

one has

\[
\begin{aligned}
\int e^{-2\pi ye}\,d\nu_N^-(e)&\ge D_N-Q_N(y),\\
\int e^{-2\pi ye}\,d|\nu_N|(e)&\ge2D_N-Q_N(y),
\end{aligned}
\qquad D_N\longrightarrow\infty.
\tag{5}
\]

Consequently the completed measures in (2) cannot all be nonnegative and have bounded thermal trace as the regulator is removed.

**Proof.** Every fixed finite subset of the infinitely many limiting seed copies supplies an arbitrarily large lower bound in (4) for all sufficiently large \(N\). Nonnegativity of all other weights proves \(D_N\to\infty\).

The entire continuum in (1) has no mass at \(\{0\}\), so \(\nu_N(\{0\})=D_N\). All finite-seed weighted variations are finite: their scalar densities grow at most exponentially in \(\sqrt e\). Put

\[
A_N=\int e^{-2\pi ye}\,d\nu_N^+,\qquad
B_N=\int e^{-2\pi ye}\,d\nu_N^-.
\]

Then \(A_N\ge\max(D_N,0)\) and \(Q_N=A_N-B_N\), giving (5). If the full nonvacuum spectral measure is positive, its scalar trace bounds \(e^{-2\pi ya}Q_N\) from above by the full primary trace at that fixed temperature. A bounded full trace therefore contradicts positivity and \(D_N\to\infty\). \(\square\)

The proposition also covers an infinite Abel-regulated sum whenever, for each regulator, its scalar measure has finite weighted variation and the threshold coefficient (4) is justified. These are extra assumptions on that summed regularization, not consequences of termwise finite-seed formulas. Finite cutoffs require no such extra interchange.

The physical application has \(E_n\ge\delta>0\), but the inequalities themselves need no lower energy bound. The spinning condition is essential for the displayed threshold coefficient: a scalar seed has induced coefficient \(-1\), and must be included separately if allowed. Positive integer coefficients of a final spectrum do not imply positive integer Poincaré seed weights.

This is not an obstruction to a signed singular limit. For any \(e_*>0\), the signed measures

\[
\nu_N=\delta_{e_*}+N\delta_0
-N^3e^{-N^2e}\mathbf1_{e>0}\,de
\tag{6}
\]

converge distributionally to the positive atom \(\delta_{e_*}\). At every fixed \(s>0\),

\[
\int e^{-se}\,d\nu_N(e)
=e^{-se_*}+\frac{Ns}{N^2+s}
\longrightarrow e^{-se_*}.
\tag{7}
\]

Their negative weighted variation is \(N^3/(N^2+s)\sim N\). Thus divergence in (5) can coexist with a positive atomic, thermally convergent limit supported strictly above threshold. Example (6) is a measure example, with no modularity claim. It prevents upgrading Proposition 1 to a general impossibility theorem for singular Poincaré resummation.

## Quadratic lattice and its Abel limit

Fix positive integers \(M,B\), with \(B<\xi\), and use

\[
E_n=Mn^2-B,\qquad J_n=Mn^2+B,\qquad n\in\mathbb Z.
\tag{8}
\]

The underlying chiral weights are

\[
H_n=\xi+Mn^2,\qquad \bar H_n=\xi-B>0.
\tag{9}
\]

Thus \(|J_n|-E_n=2B<a\), exactly as required for strict positive chiral weights. Keeping \(|n|\ge N\) makes all seed energies at least any prescribed positive \(\delta\) once \(MN^2-B\ge\delta\). The unrestricted seed sum is a convergent theta expression,

\[
\sqrt y\,\theta_M(\tau)\,\bar q^{-B},
\qquad
\theta_M(\tau)=\sum_{n\in\mathbb Z}q^{Mn^2}.
\tag{10}
\]

Here \(\bar q=e^{-2\pi i\bar\tau}\). The \(n=0\) seed in (10) has \(E_0=-B\), so the unrestricted lattice is not an above-threshold list.

Set \(L=\sqrt{2M}\), \(b=2B\), and let \(c_s(J)\) be the Ramanujan sum. For every \(n\), including \(n=0\), the scalar continuum formula specializes to

\[
r_{E_n,J_n}(e)
=\frac2e\sum_{s\ge1}\frac{c_s(Mn^2+B)}s
\left[
\cosh\left(\frac{2\pi\sqrt{be}}s\right)
\cos\left(\frac{2\pi Ln\sqrt e}s\right)-1
\right].
\tag{11}
\]

The formula follows by the Taylor expansion and Ramanujan identity in [Spinning seed route](spinning-seed-route.md#exact-scalar-formula); the same expansion remains valid at \(n=0\).

For a fixed denominator \(s\), define the periodic even sequence and its Fourier coefficient by

\[
w_s(n)=c_s(Mn^2+B),\qquad
\widehat w_s(\ell)=\frac1s\sum_{r\bmod s}
w_s(r)e^{-2\pi i\ell r/s}.
\tag{12}
\]

Use the Abel regulator \(e^{-\lambda n^2}\), \(\lambda>0\), and put

\[
\begin{aligned}
B_s(\lambda)&=\sum_{n\in\mathbb Z}e^{-\lambda n^2}w_s(n),\\
R_{s,\lambda}(e)&=
\frac{2}{es}\sum_{n\in\mathbb Z}e^{-\lambda n^2}w_s(n)
\left[
\cosh\left(\frac{2\pi\sqrt{be}}s\right)
\cos\left(\frac{2\pi Ln\sqrt e}s\right)-1
\right].
\end{aligned}
\tag{13}
\]

**Proposition 2.** On the open half-line \(e>0\), the following convergence holds in distributions:

\[
\begin{aligned}
R_{s,\lambda}(e)\,de
+\frac{2B_s(\lambda)}{es}\,de
\ \longrightarrow\
\sum_{\ell\ge1}
\frac4\ell\widehat w_s(\ell)
\cosh\left(\frac{2\pi\sqrt b\,\ell}{Ls}\right)
\delta_{\ell^2/L^2}(de).
\end{aligned}
\tag{14}
\]

In particular, the atom locations \(e=\ell^2/(2M)\) are independent of the denominator.

**Proof.** Fourier expand the periodic \(w_s\), and use the Gaussian Poisson formula, which is the Fourier transform of a Gaussian followed by its periodic summation. In the variable \(r=\sqrt e\),

\[
\sum_{n\in\mathbb Z}e^{-\lambda n^2}w_s(n)
\cos(2\pi Lnr/s)
\longrightarrow
\frac{s}{L}\sum_{\ell\in\mathbb Z}
\widehat w_s(\ell)\delta_{\ell/L}(dr).
\tag{15}
\]

Evenness of \(w_s\) makes the Fourier coefficients real and even, so passing from the exponential to its cosine part does not alter (15). This convergence is local in distributions. Multiplication by the smooth factor \(2\cosh(2\pi\sqrt b\,r/s)/(r^2s)\) is legitimate away from \(r=0\). The change \(e=r^2\) supplies the Jacobian \(2r\). At \(r=\ell/L>0\), the resulting mass is \(4\widehat w_s(\ell)\cosh(2\pi\sqrt b\,\ell/(Ls))/\ell\). The counterterm in (14) exactly removes the \(-1\) term in (13). \(\square\)

Already at \(s=1\), the unrenormalized distribution has no limit on \(e>0\):

\[
B_1(\lambda)\sim\sqrt{\pi/\lambda}.
\tag{16}
\]

Choose a nonnegative test function supported away from the discrete locations in (14). Its pairing with the cosine part tends to zero, while the \(-2B_1(\lambda)/e\) part tends to minus infinity. Thus atomic Poisson support is obtained only after a divergent, smooth subtraction. The counterterm is not by itself a modular completion.

## Denominator obstruction

Even after the fixed-denominator subtraction, summing the atomic coefficients in (14) is a new regularization problem. Define

\[
\mathcal R_q(k)=
\sum_{\substack{r\bmod q\\Mr^2+B\equiv0\pmod q}}
e^{-2\pi i k r/q}.
\]

The elementary identity \(c_s(v)=\sum_{d\mid(s,v)}d\mu(s/d)\), inserted into (12), gives

\[
\widehat w_s(\ell)=
\sum_{k\mid(s,\ell)}\mu(k)\mathcal R_{s/k}(\ell/k).
\tag{17}
\]

Indeed, a root \(r\bmod d\) has \(s/d\) lifts modulo \(s\); their Fourier sum vanishes unless \(s/d\mid\ell\). For the first atom, (17) reduces to \(\widehat w_s(1)=\mathcal R_s(1)\).

**Proposition 3.** For every positive integer pair \(M,B\), the ordinary series

\[
\sum_{s\ge1}\mathcal R_s(1)\cosh(C/s)
\tag{18}
\]

fails the necessary term condition for convergence, for every fixed finite real \(C\).

**Proof.** Choose an odd prime \(p\mid4M^3B+1\). Then \(p\nmid MB\), and \(r=2MB\) is a simple root of \(Mr^2+B=0\pmod p\). The two roots lift uniquely to opposite coherent roots \(r_k,-r_k\bmod p^k\), so

\[
\mathcal R_{p^k}(1)=2\cos(2\pi r_k/p^k).
\tag{19}
\]

Suppose (19) tended to zero. For all sufficiently large \(k\), write uniquely

\[
\frac{r_k}{p^k}=\frac{a_k}{4}+\epsilon_k,
\qquad a_k\in\{1,3\},\quad
|\epsilon_k|<\frac1{8(p+1)}.
\]

Coherence implies

\[
\frac{pa_{k+1}-a_k}{4}
+p\epsilon_{k+1}-\epsilon_k\in\mathbb Z.
\]

The first summand belongs to \(\tfrac12\mathbb Z\), while the second has absolute value less than \(1/8\). Therefore the first is an integer and the second is zero. It follows that \(E=p^k\epsilon_k\) is fixed along this tail, and \(Q=4E\) is an integer. The root congruence and \(4r_k=a_kp^k+Q\) then imply

\[
p^k\mid MQ^2+16B
\]

for arbitrarily large \(k\). This is impossible because the fixed integer on the right is strictly positive. Hence the terms in (18) do not tend to zero along this subsequence. \(\square\)

Proposition 3 concerns ordinary summation after the fixed-denominator Abel limit. It does not justify exchanging the seed regulator and the denominator continuation, and does not exclude a combined analytic continuation or a different modular completion.

## An exact atomic modular completion

For \(M=B=1\), an elementary vector-valued construction completes (10) into an actual function. Define

\[
\vartheta_0(\tau)=\sum_{n\in\mathbb Z}q^{n^2},
\qquad
\vartheta_1(\tau)=\sum_{n\in\mathbb Z}q^{(n+1/2)^2},
\qquad
\vartheta=(\vartheta_0,\vartheta_1)^t.
\]

Let \(\Delta_{\mathrm{mod}}=\eta^{24}\), \(j=E_4^3/\Delta_{\mathrm{mod}}\), \(g=E_4E_6/\Delta_{\mathrm{mod}}\), and \(D_{1/2}=q\partial_q-E_2/24\). Set

\[
f=\left(\frac56j-570\right)\vartheta
-4gD_{1/2}\vartheta,
\qquad
F_\vartheta(\tau)=
\sqrt y\sum_{r=0}^1\vartheta_r(\tau)\overline{f_r(\tau)}.
\tag{20}
\]

This formula gives a globally smooth modular function. Gaussian Poisson summation and the defining series give

\[
\vartheta(-1/\tau)=
\sqrt{-i\tau}\,
\frac1{\sqrt2}
\begin{pmatrix}1&1\\1&-1\end{pmatrix}\vartheta(\tau),
\qquad
\vartheta(\tau+1)=
\begin{pmatrix}1&0\\0&i\end{pmatrix}\vartheta(\tau).
\tag{21}
\]

The derivative \(D_{1/2}\) raises the weight by two while preserving this representation; this follows directly by differentiation and the transformation of \(E_2\). Since \(g\) has weight \(-2\), \(f\) transforms with exactly the same weight \(1/2\) and unitary matrices as \(\vartheta\). The factor \(\sqrt y\) in (20) cancels the absolute weight. Thus both \(S\) and \(T\) leave \(F_\vartheta\) invariant.

All coefficients of \(f\) are integers. To see this without assuming an integrality theorem for half-integral weight forms, rewrite

\[
f=A\vartheta-4gq\partial_q\vartheta,\qquad
A=\frac{5E_4^3+E_4E_6E_2}{6\Delta_{\mathrm{mod}}}-570.
\tag{22}
\]

The three Eisenstein series are coefficientwise congruent to \(1\) modulo \(6\). The numerator in (22) is therefore divisible by \(6\), and \(\Delta_{\mathrm{mod}}^{-1}\) has integer Laurent coefficients. Also \(4q\partial_q\vartheta_r\) has integer coefficients, including for \(r=1\). This proves the assertion.

At the cusp,

\[
\begin{aligned}
f_0&=q^{-1}+143376q+18473000q^2+\cdots,\\
f_1&=492q^{1/4}+565760q^{5/4}+51180012q^{9/4}+\cdots.
\end{aligned}
\tag{23}
\]

In particular \(f_0\) has no constant term and \(f_1\) has no negative power. These coefficients also agree with the scalar weight-\(1/2\) form \(f_4=q^{-4}+492q+143376q^4+\cdots\) displayed in [Zagier, *Traces of singular moduli* (2002), §5, equation (13) and its following expansion, author-hosted PDF](https://people.mpim-bonn.mpg.de/zagier/files/tex/TracesSingModuli/fulltext.pdf). The PDF has no visible revision date; this copy was checked on 11 September 2026. Formula (20), together with (21) and (22), supplies its own modularity and integrality proof; identifying it with a particular Poincaré continuation is unnecessary.

All the series converge absolutely at every positive imaginary part. Indeed, the components are holomorphic on the upper half-plane and have only finite-order cusp poles; after removal of their fractional leading powers, their power series are holomorphic for \(|q|<1\). Consequently (20) has a locally finite, integer, purely atomic expansion at integer spins. Its right-polar sector is exactly

\[
\sqrt y\,\vartheta_0(\tau)\bar q^{-1}
=\sqrt y\sum_{n\in\mathbb Z}q^{n^2}\bar q^{-1}.
\tag{24}
\]

Its first scalar atom has \(e=1/2\), with coefficient \(2\cdot492=984\): it comes from \(q^{1/4}\bar q^{1/4}\). There is no scalar atom with \(0\le e<1/2\).

Equation (20) is an actual signed atomic modular completion of the uncut theta seed. Equality to a termwise KM seed sum or to the Abel finite part of (14) has not been established. Positivity of every coefficient is not needed or asserted here.

For any \(c>25\), division by \(\sqrt y|\eta|^2\) gives a nondegenerate Virasoro kernel expansion with \(h,\bar h>0\): the smallest right shifted exponent is \(-1>-\xi\). It has no Virasoro vacuum, and already contains the nonscalar seed \(E=-1,J=1\), of total dimension \(a-1\). Thus it satisfies neither the vacuum requirement nor a gap above \(a+\varepsilon c\).

## Low-seed removal and vacuum insertion

The exact completion (20) can be used to define, without any infinite sum ambiguity,

\[
\begin{aligned}
F_N^{\mathrm{trial}}={}&
F_{\mathrm{vac}}+F_\vartheta
-\mathcal P_{-1,1}
-2\sum_{n=1}^{N-1}\mathcal P_{n^2-1,n^2+1},
\qquad N\ge2.
\end{aligned}
\tag{25}
\]

Its remaining identity seeds from (24) all have \(E_n\ge N^2-1>0\). The function is fully modular by construction. Its complete nonzero-spin positivity is not known; the scalar sector already rules out the desired gap if positivity holds.

The atom \(984\delta_{1/2}\) also survives in (25): the subtracted spinning seeds contribute only a scalar threshold atom and a continuum. They have no scalar input atom at \(e=1/2\).

**Proposition 4.** For \(c>25\), the induced continuous scalar density of (25) is not identically zero on any open interval. The same holds after adding any finite signed collection of further seeds with \(E\ge0\). If the resulting full nonvacuum measure is nonnegative, its gap is at most \(a\), and its scalar measure is not purely atomic.

**Proof.** Since \(F_\vartheta\) is atomic, the continuous scalar density is

\[
r_{\mathrm{vac}}-r_{-1,1}
-2\sum_{n=1}^{N-1}r_{n^2-1,n^2+1}.
\tag{26}
\]

Use the normalized moment generating function from [Spinning seed route](spinning-seed-route.md#finite-correction-obstruction). The vacuum has an uncancelled pole at \(z=1/(2a)\), of residue \(-1/(4a)\). The seed \((-1,1)\) has generating function \(z/(1-z)\), with its only pole at \(z=1\). Every \(n\ge1\) in (26) has \(E_n\ge0\), so its generating function is holomorphic near the positive real axis. Since \(a>2\), none can cancel the vacuum pole. The same is true of every further finite \(E\ge0\) correction.

All continuous densities in this finite expression are entire. Vanishing on an interval would force equality of their normalized Taylor germs, and then cancel the displayed pole by analytic continuation, a contradiction. Positivity of the complete spectral measure makes its continuous density nonnegative, because atomic terms cannot repair a negative density on an open interval. Its support therefore meets every interval \(0<e<\delta\), proving the gap and non-atomicity claims. \(\square\)

This obstruction is to the particular finite-subtraction construction (25). An independent modular correction with its own continuum is not a finite seed subtraction and is not excluded. Conversely, adding (20) to the MWK vacuum without subtracting any seeds leaves the MWK continuum unchanged, because (20) is atomic.

## Remaining condition

The quadratic seed lattice demonstrates an actual mechanism for atomic support. It also separates three operations that require different proofs: summing seeds at a fixed cusp, taking a Poisson distributional limit at each modular denominator, and constructing a global modular completion. Neither the local comb nor the exact alternative completion identifies the regularized infinite KM sum.

An infinite above-threshold construction still needs a globally defined resummation that preserves modularity, removes the low seed sector and the vacuum continuum simultaneously, and yields a nonnegative all-temperature spectral measure. If it is approached in the standard finite regularization by nonnegative spinning-seed coefficients with positive integer limits on infinitely many distinct seeds, bounded thermal convergence forces divergent signed cancellation by Proposition 1. More generally, the same conclusion requires the divergence of the divisor-weighted sum in (4), rather than integrality itself. The elementary model (6) shows that positive thermal convergence of the final limit alone does not forbid that behavior. No eligible fixed-margin positive continuous or discrete family is produced.

## Verification record

* The finite-seed scalar coefficients and moment pole use the previously independently checked [Spinning seed route](spinning-seed-route.md).
* An independent agent verified Proposition 1 and its Jordan-decomposition inequalities. Its review required subtracting the complete vacuum character before identifying the nonvacuum threshold atom; that definition is explicit above.
* The fixed-denominator Poisson calculation, root-sum formula, and prime-power term obstruction were derived independently by a second agent and checked by a further reviewer. The proof uses the fact that the quarter expression lies in \(\tfrac12\mathbb Z\); it need not be a nonintegral half-integer.
* The exact theta construction was found independently. Its transformation matrices, cusp cancellation, integer coefficients, scalar atom and all-temperature absolute convergence passed independent review against the explicit formula.
* A final reviewer read the complete artifact and accepted Propositions 1–4. The review corrected two summary sentences to retain the divergent seed-weight hypothesis in Proposition 1; positive summable weights alone do not supply it. The main proposition already stated the required hypothesis.
* Status: accepted and frozen within the stated hypotheses. No statement about positivity of every coefficient in (20), equality of distinct regularizations, or a full-class Conjecture C result is made.
