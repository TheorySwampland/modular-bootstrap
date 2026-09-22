# Conjecture D, round 17: identify the cuspidal Schur residual and construct exact even Eisenstein-null packets

Date: 17 September 2026.

## 0. Result and honest boundary

**This round does not increase the explicit feasible kappa or the sufficient open-family endpoint.** The inherited conditional record remains

\[
\kappa_{\rm explicit}=0.090169943749,\qquad
\kappa_*\ge\frac{5\sqrt5-11}{2}.
\]

The second statement is a lower bound on the attainable supremum, not an impossibility upper bound or endpoint attainment. No new spectrum, moment vector, ceiling, selected node, gap-repair coefficient, or repository change is produced.

The new analytic results are:

1. Under the repository's precise continued pretrace/Laplace-pairing identity, the positive residual \(\mathcal G=D-\tfrac12C^*C\) is **exactly a cuspidal Gram operator**. The Eisenstein continuous contribution is exactly \(\tfrac12\|Cg\|^2\), with its normalization checked explicitly.
2. On the symmetric construction the remaining coercivity problem can be restricted to even spin data and even Maass cusp forms. This is a reduction, not an improved coercivity constant.
3. For every prime p there is an explicit infinite-dimensional family of even spinning vectors supported in the two absolute-spin channels 1 and p whose scalar output is identically zero. A simple piecewise-linear member has support in the constant-action region \(\Omega_{p^2/2}\), zero mass in every row, and an explicit cuspidal response involving \(\lambda_\alpha(p)-2\cos(r_\alpha\log p)\).
4. For p=2, direct integration of the actual canonical kernel gives the rigorous bounds

\[
0.0064683<\langle g,Dg\rangle<0.0121091,
\qquad \|g\|^2=\log2,
\]
\[
\boxed{0.0093318<\frac{\langle g,\mathscr S_Bg\rangle}{\|g\|^2}<0.0174697
\quad(B\ge2).}
\]

Here g is the specified vector, not a minimum-eigenvalue vector. The interval checks the full infinite denominator/Taylor sums, not only a finite matrix. It is a **Rayleigh upper test**, not a lower coercivity certificate. In particular it does not solve the uniform-in-B lower-bound problem.

## 1. Premises, domains and source binding

Write \(\mathcal R=Q+12g_0\otimes g_0\), with scalar rank vector \(g_{0,j}(e)=\mathbf1_{j=0}\sqrt e\). The weights are

\[
d\omega_0=dE/E,\qquad d\omega_j=dE/\sqrt{E^2-j^2}\quad(j\ne0).
\]

The scalar zero atom is separate. Hilbert numerators and atomic measures are not identified. All new spectral Gram identities below are statements for Hilbert vectors; an atomic prescribed source has to be smoothed before entering them.

On the whole scalar axis let \(\mathsf K\) be the actual scalar involution, \(\Pi_+=(I+\mathsf K)/2\). On a bounded domain of finitely many nonzero-spin rows let D be the compression of \(I+\mathcal R\), and let C map its inputs to their output on the **whole** scalar axis. The inherited facts are

\[
\Pi_+C=C,\qquad \|C\|^2\le2\|D\|,
\qquad \mathcal G=D-\tfrac12C^*C\succeq0.
\]

For a finite scalar cutoff B, write

\[
A_B=I+\chi_B\mathsf K\chi_B,\quad C_B=\chi_BC,
\quad T_B=\sqrt2\Pi_+\chi_B,\quad
Q_B=T_BA_B^{-1}T_B^*.
\]

Q_B is an orthogonal projection onto the closed range of T_B, not a physical energy cutoff. The inherited Schur identity is

\[
\mathscr S_B=D-C_B^*A_B^{-1}C_B
=\mathcal G+\tfrac12C^*(I-Q_B)C.
\tag{1.1}
\]

The scalar bound \(\|A_B^{-1}\|\le e^{300\sqrt B}\) for B>=1000, proved in round 16 under its scalar analytic premises, does not imply the same bound for \(\mathscr S_B^{-1}\).

This round reads the current repository file

`notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`,
Git blob `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`,
particularly lines 960--1018 (kernel), 3510--3810 (continued spatial pretrace), and 3790--3950 (Laplace-test density and continuation).

The substantive extra premise used to identify the cuspidal residual is the **full continued pretrace/Laplace-pairing identity**, not merely the inequality P>=0. This round derives its consequence but does not independently verify that foundational identity. The direct finite quadratic-form certificate uses the explicit canonical kernel alone; identifying that form with a cusp sum additionally uses the pretrace premise.

External normalization cross-checks:

- Benjamin, Collier, Fitzpatrick, Maloney and Perlmutter, *Harmonic analysis of 2d CFT partition functions*, arXiv:2107.10744, Appendix A: https://ar5iv.labs.arxiv.org/html/2107.10744 . We use **L2-normalized** cusp forms and complex Fourier coefficients below; the paper's displayed tables use a different normalization and are not numerical inputs.
- NIST DLMF 10.32.9: https://dlmf.nist.gov/10.32#E9 .
- NIST DLMF 25.4: https://dlmf.nist.gov/25.4 .

No Ramanujan conjecture, Riemann hypothesis, simplicity conjecture for the cusp spectrum, or empirical cusp table is used.

## 2. Coordinates and spectral observation functions

For j!=0 put n=|j| and E=n cosh(u), u>=0. Then d omega_j=du. For a bounded-domain input g, extended by zero in each row, define

\[
F_j(t)=\int_0^\infty g_j(n\cosh u)\cos(tu)\,du.
\tag{2.1}
\]

These are finite-interval cosine transforms. They are well-defined for the bounded-domain Hilbert inputs, including spin-edge intervals.

Choose an orthonormal Maaß cusp basis \(u_\alpha\) in the modular-domain L2 norm, and write

\[
u_\alpha(x+iy)=\sqrt y\sum_{j\ne0}\rho_\alpha(j)
K_{ir_\alpha}(2\pi|j|y)e^{2\pi ijx},
\qquad w(r)=\frac{\pi}{r\sinh(\pi r)}.
\tag{2.2}
\]

The symbol \(u_\alpha\) denotes the cusp function and is unrelated to the radial coordinate u. Define

\[
L_\alpha(g)=\sum_{j\ne0}\overline{\rho_\alpha(j)}F_j(r_\alpha).
\tag{2.3}
\]

All sums over input spin are finite for each fixed low domain. The cusp sum is an infinite Hilbert norm and must not be truncated without a remainder when it is used quantitatively.

The Bessel integral

\[
K_{ir}(2\pi n y)=\int_0^\infty e^{-2\pi n y\cosh u}\cos(ru)du
=\int_n^\infty e^{-2\pi yE}\cos(r\operatorname{arcosh}(E/n))d\omega_n(E)
\tag{2.4}
\]

identifies the observation functions in the energy-space pretrace pairing.

## 3. The continuous spectrum is exactly half the scalar-output norm

Use completed zeta

\[
Z^*(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s).
\]

This denotes the meromorphic completed zeta, not the entire xi function with extra s(s-1) factors. In the standard Eisenstein series whose leading constant term is y^s, the coefficient of \(\sqrt y K_{it}(2\pi n y)e^{2\pi ijx}\), for s=1/2+it and n=|j|, is

\[
\rho_t(j)=\frac{2n^{-it}\sigma_{2it}(n)}{Z^*(1+2it)}.
\tag{3.1}
\]

Put

\[
V_g(t)=\sum_{j\ne0}|j|^{-it}\sigma_{2it}(|j|)F_j(t).
\tag{3.2}
\]

The factor \(n^{-it}\sigma_{2it}(n)\) is real at real t by pairing divisors d and n/d. Thus conjugating the Eisenstein coefficient has no effect on the modulus used below, even for complex g.

The inherited mixed scalar Mellin formula, in the unitary convention
\(\widehat f(t)=(2\pi)^{-1/2}\int f(E)E^{it}dE/E\), gives

\[
\boxed{\widehat{Cg}(t)=\sqrt{\frac2\pi}
\frac{2^{-it}}{\zeta(2it)}V_g(t).}
\tag{3.3}
\]

Consequently

\[
\frac12\|Cg\|^2=\frac1\pi\int_{\mathbb R}
\frac{|V_g(t)|^2}{|\zeta(2it)|^2}\,dt.
\tag{3.4}
\]

The Eisenstein contribution to the same pretrace quadratic form is

\[
\mathcal E(g)=\frac1{4\pi}\int_{\mathbb R}
 w(t)\frac{4|V_g(t)|^2}{|Z^*(1+2it)|^2}dt.
\tag{3.5}
\]

The two denominators match **exactly**, not merely up to an unspecified constant. Gamma identities and zeta reflection give

\[
|Z^*(1+2it)|^2=\frac{|\zeta(1+2it)|^2}{\cosh\pi t},
\]
\[
|\zeta(2it)|^2=\frac{t}{\pi}\tanh(\pi t)|\zeta(1+2it)|^2,
\]

and hence

\[
\boxed{\frac{w(t)}{|Z^*(1+2it)|^2}
=\frac1{|\zeta(2it)|^2}.}
\tag{3.6}
\]

At t=0 take the combined limit: the singular weight and vanishing Eisenstein Fourier coefficient must be combined before evaluation. No divergent positive term is deleted. Equations (3.4)--(3.6) prove

\[
\boxed{\mathcal E(g)=\tfrac12\|Cg\|^2.}
\tag{3.7}
\]

## 4. The exact cuspidal residual and its domain

The nonzero-spin Fourier projection of the continued pretrace identity has no constant spatial mode. Its energy pairing is

\[
\langle g,Dg\rangle
=\sum_\alpha w(r_\alpha)|L_\alpha(g)|^2+\mathcal E(g).
\tag{4.1}
\]

Subtracting (3.7) proves

\[
\boxed{\langle g,\mathcal Gg\rangle
=\sum_\alpha\frac{\pi}{r_\alpha\sinh\pi r_\alpha}
\left|\sum_{j\ne0}\overline{\rho_\alpha(j)}
\int_{|j|}^\infty g_j(E)
\cos(r_\alpha\operatorname{arcosh}(E/|j|))d\omega_j(E)\right|^2.}
\tag{4.2}
\]

It is a cuspidal **Gram operator**, not an assertion that G is an orthogonal projection.

### 4.1 Avoid a formal inverse-Laplace interchange

A sufficient rigorous route, using exactly the repository's continuation premise, is as follows.

First take finite linear combinations of actual Laplace tests in a finite set of nonzero rows. Fourier-project the spatial pretrace formula and divide by sqrt(yy'). The identity (2.4) evaluates their spectral coefficients. On these tests the equality is an ordinary continued kernel pairing, not an inverse transform applied termwise to an unbounded spectral sum.

Next approximate compact interior smooth energy tests in both L2(d omega) and L1(sqrt(E) d omega), exactly as in the repository's density proof. The real kernel estimate controls the spatial/energy quadratic forms of differences. The spectral identity for differences is a sum of two nonnegative norms, so both the cusp and Eisenstein transforms are Cauchy. Each fixed cusp coefficient converges by the weighted L1 bound. This identifies the Hilbert-norm limit without exchanging a general inverse Laplace transform with the infinite cusp sum.

Finally, on a fixed bounded spinning domain, compact interior tests are dense in its actual weighted L2 space. D is bounded, and C has the bounded extension from rounds 15--16. The transforms defined by (4.1) therefore extend boundedly. Individual cosine functionals are continuous on each bounded row. Taking their limits proves (4.2) for every such Hilbert vector, including nonsmooth inputs and intervals reaching a spin edge. A degenerate interval of zero measure adds no Hilbert direction. This argument does not put an edge atom or an arbitrary finite measure into the Hilbert space.

### 4.2 Full Schur residual

Combining (1.1) and (4.2),

\[
\boxed{\langle g,\mathscr S_Bg\rangle
=\sum_\alpha w(r_\alpha)|L_\alpha(g)|^2
+\frac12\|(I-Q_B)Cg\|^2.}
\tag{4.3}
\]

There is no remaining unidentified Eisenstein term in G. The scalar-range leakage is the separately displayed second term. No quantitative lower bound follows merely from the nonnegativity of these two terms.

## 5. Parity and why only even cusp forms need enter an even construction

The reflection j -> -j commutes with the actual kernel: both Kloosterman phases conjugate and the two cosine factors are exchanged. It commutes with the symmetric protected domains, the scalar rank correction, and the all-spin anchor normalization. The vacuum baseline and the prescribed gap source are even.

One can preserve this symmetry during discretization. For j>0, process the two rows +/-j together with identical endpoint choices and quadrature nodes. Their current source measures are equal before the paired update; the complete repair of their sum is even. Count the two row error budgets separately as before, so pairing introduces no unbudgeted error. The scalar row is processed alone. This is an allowed symmetric version of the existing mechanism, not a claim about an earlier tie-breaking selector producing the identical spectrum.

For even g, g_-j=g_j, odd cusp coefficients cancel exactly. Thus (4.3) reduces to

\[
\boxed{\langle g,\mathscr S_B^{\rm even}g\rangle
=\sum_{\alpha\ {
m even}}w(r_\alpha)|L_\alpha(g)|^2
+\tfrac12\|(I-Q_B)Cg\|^2.}
\tag{5.1}
\]

Discarding the odd sector does not itself establish a better bound in B. In particular, the location of a first odd Laplace eigenvalue does not supply a lower frame bound for the even problem.

## 6. An exact even family with zero scalar output

Let p be any prime, U=log(p), and let f be an even L2 function supported in [-U,U]. Define spinning inputs in only four rows:

\[
g_{p}(p\cosh u)=g_{-p}(p\cosh u)=f(u),
\]
\[
\boxed{g_1(\cosh u)=g_{-1}(\cosh u)
=-f(u+U)-f(u-U),\quad u\ge0.}
\tag{6.1}
\]

All other rows vanish. If \(F(t)=\int_0^\infty f(u)\cos(tu)du\), even extension and translation give

\[
F_{\pm p}(t)=F(t),\qquad
F_{\pm1}(t)=-2\cos(tU)F(t).
\]

For a prime p,

\[
p^{-it}\sigma_{2it}(p)=p^{-it}+p^{it}=2\cos(tU).
\]

Consequently every t satisfies

\[
V_g(t)=2[-2\cos(tU)F(t)]+2[2\cos(tU)F(t)]=0,
\quad\boxed{Cg=0.}
\tag{6.2}
\]

The bounded-map extension in Section 4 justifies this statement also for the piecewise-linear example below. Its compact support and ordinary integrability make the scalar kernel integral continuous at every positive output energy; thus the vanishing is also pointwise there, not merely an L2 equivalence class.

This is an infinite-dimensional family in ker(C), not a full null seed. Cuspidal output generally survives.

### 6.1 Its support is adapted to the same constant-action shape

In row p, the upper support is \(p\cosh U=(p^2+1)/2\). In row 1 it is \(\cosh(2U)=(p^2+p^{-2})/2\). These are exactly the two row boundaries of

\[
\Omega_{p^2/2}:\quad \tau_j=p^2/2+j^2/(2p^2).
\]

Thus g is supported in that shaped domain, including its integrable spin edges, and in every larger nested domain. For p=2 the shape parameter is **B=2**, not B=5/2; its largest energy is 5/2 but its scalar boundary is 2.

### 6.2 Cuspidal response as a Hecke difference

Choose the cusp basis also to diagonalize the normalized self-adjoint Hecke operators. Then \(\rho_\alpha(p)=\lambda_\alpha(p)\rho_\alpha(1)\), with real Hecke eigenvalue. For an even cusp form,

\[
\boxed{L_\alpha(g)=2\overline{\rho_\alpha(1)}
[\lambda_\alpha(p)-2\cos(r_\alpha\log p)]F(r_\alpha).}
\tag{6.3}
\]

Odd cusp features vanish. Accordingly, for every B whose spinning domain contains g,

\[
\boxed{\langle g,\mathscr S_Bg\rangle=\langle g,Dg\rangle
=4\sum_{\alpha\ {
m even}}w(r_\alpha)|\rho_\alpha(1)|^2
|\lambda_\alpha(p)-2\cos(r_\alpha\log p)|^2|F(r_\alpha)|^2.}
\tag{6.4}
\]

This explicitly removes the Eisenstein Hecke eigenvalue. It does not assume any bound on the cuspidal Hecke eigenvalues. No Ramanujan conjecture or nondegeneracy of Laplace eigenvalues is invoked.

## 7. A fully integrated p=2 certificate without continued central values

Take U=log2 and the even hat \(h_U(u)=(1-|u|/U)_+\). Set

\[
f(u)=h_U(u)-2h_{U/2}(u).
\tag{7.1}
\]

For u>=0 this is -1+3u/U on [0,U/2], 1-u/U on [U/2,U], and zero elsewhere. It has

\[
\int_0^\infty f=0,\quad \int_0^\infty f^2=U/6,
\quad \int_0^\infty|f|=U/3,
\]
\[
F(t)=\frac{-3-\cos(tU)+4\cos(tU/2)}{Ut^2}
=-\frac{2[1-\cos(tU/2)]^2}{Ut^2},\quad F(0)=0.
\tag{7.2}
\]

The four-row vector (6.1) consequently satisfies

\[
\boxed{\|g\|^2=U,\quad\|g\,d\omega\|_{\rm TV}=2U,\quad Cg=0,}
\]

and the ordinary mass in **each** row is exactly zero. In particular its threshold is zero. Every energy-independent continued central term of Q has zero contribution to its quadratic form. This cancellation occurs in the integrated finite row pair, not by separating an unregularized divergent denominator sum.

### 7.1 Analytic moment integration

Let A_n(k) be the exponential moment of row n, in the radial variable u. For integer k!=0,

\[
A_2(k)=\int_0^U f(u)e^{ku}du
=\frac{2^k-4\,2^{k/2}+3}{Uk^2}+\frac1k,
\quad A_2(0)=0,
\]
\[
A_1(k)=-2^k[A_2(k)+A_2(-k)].
\tag{7.3}
\]

Every needed moment is an expression in rational numbers, sqrt(2), and log(2). The physical relation used in kernel integration is

\[
E\pm j=|j|\,[\cosh u\pm\operatorname{sgn}j],
\]

**not** \(|j|e^{\pm u}\). The latter identity would produce a different and incorrect spinning quadratic form.

For l>=0 use the exact identity

\[
\int(\cosh u-1)^l g_n(u)du
=2^{-l}\sum_{k=0}^{2l}(-1)^k\binom{2l}{k}A_n(l-k),
\]

then expand \((\cosh u+1)^p=[(\cosh u-1)+2]^p\). For a negative spin exchange the + and - factors. This integrates the whole cosine Taylor polynomial over the actual endpoint weights, with no quadrature samples.

The verifier retains denominators 1<=m<=256 and all total Taylor orders l<=80 in the two squared cosine arguments. Finite Kloosterman sums are enclosed directly from their roots-of-unity cosines, with directed interval evaluation.

### 7.2 The infinite tails are part of the certificate

Let \(M_{k,j}=\int E^k g_j(E)d\omega_j\),
\(V_1=\sum_j|M_{1,j}|\),
\(V_2=\sum_j|M_{2,j}|\),
\(V_{J1}=\sum_j|jM_{1,j}|\),
and \(V_3=\sum_j\int E^3|g_j|d\omega_j\).
After the zero-mass identities, the integrated degree-two denominator term is proportional to \(-8\pi^2 M_{1,j}M_{1,J}\). The integrated degree-four term is
\((32\pi^4/3)[M_{2,j}M_{2,J}+jJ M_{1,j}M_{1,J}]\).
Using |S(j,J;m)|<=m and integral bounds for the denominator tails, the total omitted denominator contribution has modulus at most

\[
R_{\rm den}\le\frac{8\pi^2V_1^2}{M}
+\frac{32\pi^4(V_2^2+V_{J1}^2)}{9M^3}
+\frac{(4\pi)^6V_3^2}{1800M^5},\quad M=256.
\tag{7.4}
\]

For the last term use \(V_3\le(5/2)^3(2\log2)\). It comes from the real cosine Lagrange remainder, uniformly on the full four-row support. The retained-denominator Taylor remainder has bound

\[
R_{\rm Tay}\le
\frac{4(2\log2)^2(10\pi)^{162}}{162!}.
\tag{7.5}
\]

Thus there is no unknown continued nonzero/nonzero-spin coefficient, unbounded denominator remainder, or unexamined polynomial complement in this **specified-vector** quadratic form. It is not a full operator-norm certificate.

### 7.3 Numerical enclosures and direction of inference

At 768-bit directed dyadic precision the finite-denominator form is enclosed near

`0.009288680220840572`.

The total rigorous tail radius is less than

`0.002820349691`.

The resulting complete form and Rayleigh quotient obey the safe outward decimal bounds

\[
\boxed{0.0064683<\langle g,Dg\rangle<0.0121091,}
\]
\[
\boxed{0.0093318<\langle g,Dg\rangle/\log2<0.0174697.}
\tag{7.6}
\]

The saved rational intervals are narrower than those displayed rounded endpoints. A 1024-bit run passes the same 12 numerical/algebraic comparisons. Its interval is not materially tighter at displayed precision because the dominant uncertainty is the analytically bounded denominator tail, not floating-point rounding.

Since Cg=0, (7.6) is the exact Schur-form Rayleigh test for every B>=2 containing these rows. It shows in particular that eliminating all scalar/Eisenstein output does not eliminate cuspidal energy. It supplies \(\lambda_{\min}(\mathscr S_B^{\rm even})<0.0174697\), **not** a lower bound on that minimum. No inverse upper bound or new gap follows from this one witness.

## 8. What would actually be needed to improve kappa

Round 16 localized the possible linear-B inverse exponent to the Schur residual. This round identifies that residual quantitatively as (5.1). A successful continuation now needs, for every even Hilbert g on the expanding shaped domains, a lower estimate of the form

\[
\sum_{\alpha\ {\rm even}}w(r_\alpha)|L_\alpha(g)|^2
+\tfrac12\|(I-Q_B)Cg\|^2\ge s_B\|g\|^2,
\tag{8.1}
\]

with a sufficiently improved controlled rate, together with the threshold/output estimates required by the full repair. Alternatively a correlated bound for the actual gap source might bypass a uniform inverse estimate.

There are two cautions. First, a high-frequency cuspidal tail cannot be discarded merely because w(r) decays: the normalization of the Fourier coefficients matters, and the complete sum produces the energy-space identity part. Second, individual nonzero Hecke differences in (6.3), or a finite number of positive cuspidal contributions, do not yield the uniform lower-frame bound (8.1). Arbitrary g may have small observations at all of those finitely many parameters.

The packet family supplies exact tests in ker(C), including in the even sector, on which the scalar leakage term is identically zero. Hence scalar coercivity alone cannot complete (8.1). The direct certificate makes this separation numerically testable without computing unknown central values or an approximate all-spin inverse.

No estimate (8.1) with an improved asymptotic rate is established here. Accordingly, no larger kappa is claimed.

## 9. Reproduction, preservation and self-audit

Run with Python's standard library:

```sh
python -B verify_cusp_packet.py
python -B verify_cusp_packet.py --bits 1024 --output packet_certificate_1024.json
```

The verifier uses exact integer arithmetic with outward dyadic rounding. Pi is enclosed by Machin's alternating series; log2 by an atanh series with a positive tail; sqrt2 by integer square roots. Every Kloosterman cosine has a real Taylor remainder. Decimal fields are display only. The 12 checks are not 12 independently proved operator theorems.

The only inherited certificate replayed in this round is `inputs/kappa_round16/verify_round16.py --verify`, which returns its 44 passed constant comparisons. No replay of all historical certificates is claimed. The prior archive is preserved byte-for-byte as files; preservation hashes and the actual replay output are included.

An initial implementation diagnostic used the incorrect identity E+/-j=|j|exp(+/-u) in the fully spinning Taylor coefficients. Comparison with independent real-kernel quadrature exposed it. The final verifier uses cosh(u)+/-sign(j), as explicitly stated in Section 7.1; both final precisions agree with the separate diagnostic. Only the final corrected results are certified. The exploratory quadrature code is isolated and is not a dependency of the certificate.

The most important analytic dependencies remain the repository's continued pretrace/energy-pairing identity, the inherited mixed Mellin formula, and the bounded-map extension. The new work identifies the residual and proves an exact family of scalar-decoupled tests. It neither independently validates every original canonical/Gram assertion nor establishes the still-missing uniform cuspidal lower-frame inequality. No repository write or adopted-spectrum change was made.
