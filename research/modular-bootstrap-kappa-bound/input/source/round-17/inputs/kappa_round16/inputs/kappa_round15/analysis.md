# Conjecture D, round 15: arithmetic Hankel factorization, explicit null seeds, and the coupled Schur residual

Date: 17 September 2026.

## 0. Result and scope

**This round does not increase the certified value of kappa or its open-family endpoint.** The inherited conditional record is

\[
\kappa_{\rm explicit}=0.090169943749,\qquad
\sup\kappa_{\rm attainable}\ge {5\sqrt5-11\over2}.
\]

The second inequality is not an impossibility bound and does not assert attainment. No new counterexample instance, source moment, ceiling, quadrature node, complete spectrum, or repository modification is supplied.

This round instead gives three analytical results and one quantitative test of the actual kernel:

1. The scalar involution of round 14 is explicitly unitarily conjugate to an order-three Hankel transform. The conjugating phase is arithmetic, and **does not commute with the energy cutoff**.
2. A closed-form signed scalar seed is an exact negative eigenfunction of that involution, with zero scalar mass and zero mixed-spin output. Its truncations give an analytical Rayleigh upper bound at every B >= 2. This is a **lower** bound on inverse norms, not an inverse upper bound.
3. The mixed-spin range condition extends from compact smooth tests to an entire bounded spinning Hilbert domain. It yields an exact positive-residual decomposition of the coupled finite-band Schur complement.
4. For the actual rational scalar witness used in round 14 at B=2, the full output norm in the two spin rows +1 and -1, integrated over 1<e<=2, is certified. Relative to its scalar energy, the ratio is

\[
0.39154868130247533583
<\frac{\|C_B^*f\|^2}{\langle f,A_Bf\rangle}
<0.39154868130247533585.
\]

This ratio is **not** the Schur correction involving D^{-1}, and is not a 39% decrease of any eigenvalue.

The first two analytical results use the explicit scalar and mixed canonical formulas plus the round-14 Mellin realization. The positive-residual decomposition additionally uses the substantive all-spin Gram positivity premise. None of the new identities supplies the still-needed uniform lower bound for the coupled residual.

## 1. Sources, conventions, and preservation

The complete preceding round-14 package is preserved in `inputs/kappa_round14/`. The two prior certificates were actually replayed: `verify_round14.py --verify` and `scalar_operator_certificate.py --verify`. This is an arithmetic replay, not independent verification of every analytical premise in the archive.

The current canonical numerator and scalar-threshold formulas were reread through GitHub from

`notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`, lines 907--1018,
Git blob `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`.

Classical reference formulas used are NIST DLMF 25.4 (zeta reflection), 25.10 (zero-free boundary), and 10.22.43, 10.22(v) (Bessel Mellin integral and Hankel inversion). All nontrivial transformations needed below are written out, rather than inferred from a numerical transform.

The scalar Hilbert space is

\[
\mathcal H_0=L^2((0,\infty),dE/E),\qquad
\widehat f(t)={1\over\sqrt{2\pi}}\int_0^\infty f(E)E^{it}\,{dE\over E}.
\]

The combined scalar kernel, including its rank correction, is

\[
k(x)=12\sqrt x+\sum_{m\ge1}{\varphi(m)\over m}
[\cos(4\pi\sqrt x/m)-1].
\]

Round 14 establishes the bounded involution \(\mathsf K\) with

\[
\widehat{\mathsf Kf}(t)=m(it)\widehat f(-t),\qquad
m(s)=2^{-2s}{\zeta(-2s)\over\zeta(2s)},\qquad
\mathsf K^*=\mathsf K,\quad\mathsf K^2=I.
\tag{1.1}
\]

Its compact-input integral agrees with the canonical scalar kernel. The rank correction is essential to this assertion. No separate divergent Mellin integral of the rank term is introduced.

## 2. An exact arithmetic/Hankel factorization

Put

\[
\alpha=2\pi\sqrt2,\qquad c=2\alpha=4\pi\sqrt2,
\]

\[
a(s)={2s\over1+2s}\zeta(1+2s),\qquad a(0)=1,
\]

\[
h_3(s)=(8\pi^2)^{-2s}{\Gamma(2+2s)\over\Gamma(2-2s)}.
\]

The zeta functional equation gives

\[
m(s)=-(8\pi^2)^{-2s}
 {\Gamma(1+2s)\over\Gamma(1-2s)}
 {\zeta(1+2s)\over\zeta(1-2s)}.
\]

On the other hand,

\[
{a(s)\over a(-s)}
=-{1-2s\over1+2s}{\zeta(1+2s)\over\zeta(1-2s)},\qquad
{\Gamma(2+2s)\over\Gamma(2-2s)}
={1+2s\over1-2s}{\Gamma(1+2s)\over\Gamma(1-2s)}.
\]

Hence the exact meromorphic identity is

\[
\boxed{m(s)={a(s)\over a(-s)}h_3(s).}
\tag{2.1}
\]

### 2.1 Identify the Hankel transform, including the normalization

Define the product kernel

\[
h_3(x)=\pi\sqrt2\,x^{1/4}J_3(4\pi\sqrt2\,x^{1/4}).
\tag{2.2}
\]

Here the same symbol h_3 denotes a kernel or its Mellin transform according to its argument. Using the Bessel Mellin integral and v=c x^{1/4},

\[
\int_0^\infty h_3(x)x^{s-1}dx
=4\pi\sqrt2\,c^{-4s-1}
 \int_0^\infty v^{4s}J_3(v)dv
=(8\pi^2)^{-2s}{\Gamma(2+2s)\over\Gamma(2-2s)}.
\]

The common initial strip includes Re(s)=0 as an oscillatory, not absolutely convergent, integral; the Hilbert-space statement follows by the standard Hankel extension. For a transparent normalization, set E=r^4 and f(E)=r g(r). Then

\[
\|f\|_{\mathcal H_0}^2=4\int_0^\infty r|g(r)|^2dr,
\]

and the operator \(\mathsf H_3\) with kernel (2.2) becomes

\[
(\mathsf H_3g)(s)=c\int_0^\infty rJ_3(csr)g(r)dr.
\]

Thus \(\mathsf H_3\) is the scaled order-three Hankel involution, and its Mellin action is reflection multiplied by h_3(it).

On the real t axis, a(it) is nonzero; at zero its singularity has already been removed. Let

\[
u(t)={a(it)\over|a(it)|},\qquad
\mathsf U=\mathcal M^{-1}u(t)\mathcal M.
\]

The symbol is unimodular, so U is a well-defined unitary operator on all of H_0. Since a(-it)=conjugate(a(it)), (2.1) gives

\[
\boxed{\mathsf K=\mathsf U\mathsf H_3\mathsf U^*.}
\tag{2.3}
\]

This is an explicit equivalence, not an asserted bounded similarity by an unbounded zeta multiplier.

### 2.2 A support-preserving arithmetic operator, with an important limitation

On appropriate common domains, let A be the Mellin multiplier a(it). For a smooth compact positive-energy test f, it has the real-space representation

\[
(\mathcal Af)(E)=\sum_{n\ge1}{1\over n}
\left[f(n^2E)-{n\sqrt E\over2}
\int_{n^2E}^\infty f(v)v^{-3/2}dv\right].
\tag{2.4}
\]

At each E>0 this is a finite sum when f has bounded upper support. Indeed Zf(E)=sum f(n^2E)/n has Mellin multiplier zeta(1+2s) for Re(s)>0. The integral operator

\[
(Rf)(E)={\sqrt E\over2}\int_E^\infty f(v)v^{-3/2}dv
\]

has multiplier 1/(1+2s), so (I-R)Z has multiplier a(s). Its cancellation at E=0 is explicit: the Riemann-sum main constant in Zf is removed, leaving O(sqrt(E) log(1/E)), which is scalar L2. Thus A maps such upper-supported tests into upper-supported scalar L2 functions.

On the dense Mellin-compact core, K=A H_3 A^{-1}. This does not assert A and A^{-1} are bounded on unweighted L2; they need not be. The everywhere bounded statement is (2.3).

Crucially, the **unitary** U does not commute with the physical energy cutoff chi_B. To see why, U commutes with dilations. If it commuted with one chi_B, dilation conjugation would imply commutation with all chi_B. It would then be multiplication in E, and dilation invariance would force it to be a constant. But its phase is not constant: near s=0,

\[
a(s)=1+(2\gamma_{\rm Euler}-2)s+O(s^2),
\]

and gamma_Euler < 1 (the sequence H_n-log(n) decreases strictly from 1). Consequently the finite-cutoff problem becomes

\[
\boxed{
U^*(I+\chi_B K\chi_B)U
=I+\widetilde\chi_B H_3\widetilde\chi_B,
\quad\widetilde\chi_B=U^*\chi_BU,
}
\tag{2.5}
\]

on the correspondingly transformed subspace. It is **not** the ordinary finite-radius Hankel compression. No bound with a sqrt(B) exponent for the actual inverse follows just from this equivalence.

## 3. A closed-form exact negative eigenfunction

The representation above can be used constructively, without any finite-cutoff approximation. The radial Laguerre/Gaussian function

\[
f_1(E)=E(4-c\sqrt E)e^{-\alpha\sqrt E}
\]

satisfies H_3 f_1=-f_1. This follows by differentiating once the Gaussian Hankel integral: the transform of r^3 exp(-alpha r^2) at alpha=c/2 equals itself, whereas the transform of r^5 exp(-alpha r^2) is r^3 exp(-alpha r^2)(8/c-r^2).

Applying A and summing the three elementary geometric series yields a particularly convenient scaled negative eigenfunction. Set

\[
y=\alpha\sqrt E,\qquad r=e^{-y},
\]

\[
\boxed{
\phi(E)=3y^2{r\over(1-r)^2}
-y^3{r(1+r)\over(1-r)^3}
-y{r\over1-r}.
}
\tag{3.1}
\]

One can check the eigenfunction identity directly in Mellin space, independently of any issue about unbounded composition. On Re(s)>0 the geometric series can be integrated termwise:

\[
\Phi(s):=\int_0^\infty\phi(E)E^{s-1}dE
=-8s^2\alpha^{-2s}\Gamma(1+2s)\zeta(1+2s).
\tag{3.2}
\]

The polynomial cancellation is 3(2s+1)-(2s+2)(2s+1)-1=-4s^2. Formula (2.1), or directly the reflected gamma/zeta formula, gives

\[
m(s)\Phi(-s)=-\Phi(s).
\]

The function in (3.1) is O(sqrt(E)) at zero and has a polynomial times exp(-alpha sqrt(E)) tail, so it belongs to scalar L2 and to the ordinary weighted L1 spaces needed for its kernel integrals. Mellin Plancherel therefore proves

\[
\boxed{K\phi=-\phi.}
\tag{3.3}
\]

It is signed: it is positive near y=1 and negative for y>=4. It is not a positive spectrum. Its ordinary mass is zero, since Phi(0)=0, with the removable limit in (3.2) understood. Thus it contributes zero to the scalar threshold functional.

By the actual mixed-spin intertwining from round 14, its mixed outputs also vanish:

\[
\boxed{\int_0^\infty Q_{j0}(e,E)\phi(E){dE\over E}=0,
\qquad j\ne0,\quad e>|j|.}
\tag{3.4}
\]

A domain justification is necessary. Pair first with a compact interior test in the output row: its scalar profile lies in the positive K eigenspace and is orthogonal to phi. All physical kernel integrals are absolutely dominated by the finite sqrt(E)-weighted norm of phi. Fubini and continuity on the physical output interval then turn the weak identity into (3.4). No individual unsmoothed column is assumed to be an L2 vector.

Equations (3.3)--(3.4) provide a noncompact signed null seed for the full positive-energy output. They do not conflict with compact-band invertibility: phi is not compactly supported.

## 4. An analytical concentration witness for every B >= 2

Let phi_B=chi_B phi and Y=alpha sqrt(B). The eigenfunction identity gives

\[
\langle\phi_B,(I+K)\phi_B\rangle
=\langle(1-\chi_B)\phi,(I+K)(1-\chi_B)\phi\rangle
\le2\|(1-\chi_B)\phi\|^2.
\tag{4.1}
\]

The exact elementary verifier supplies the following uniform estimates. For y>=2,

\[
|\phi(E)|\le6y^3e^{-y}.
\]

Since dE/E=2dy/y, the tail norm is bounded by

\[
\|(1-\chi_B)\phi\|^2
\le e^{-2Y}(36Y^5+90Y^4+180Y^3+270Y^2+270Y+135)
\le50Y^5e^{-2Y}\quad(Y\ge10).
\tag{4.2}
\]

On y in [1,1001/1000] the elementary interval bound gives phi>1/6. Hence, whenever that interval lies below the cutoff,

\[
\|\phi_B\|^2>{1\over20000}.
\]

For B>=2 both domain conditions hold. Therefore the Rayleigh principle proves the explicit all-B result

\[
\boxed{
\lambda_{\min}(P_B^{00})
\le2\cdot10^6\,[2\pi\sqrt{2B}]^5
 e^{-4\pi\sqrt{2B}},\qquad B\ge2.
}
\tag{4.3}
\]

For completeness, scalar invertibility at every finite B>0 follows here as well. The compressed scalar kernel is Hilbert--Schmidt, so A_B is identity plus a compact self-adjoint operator. It is nonnegative by (1.1). A null vector would, by the global involution identity, have Kf=-f after zero extension. Then Kf vanishes above B, although its compact-input expression is analytic in sqrt(e); analytic continuation forces f=0. The Fredholm alternative proves invertibility. This scalar argument is not all-spin coercivity.

The corresponding inequality for the inverse has the direction

\[
\|(P_B^{00})^{-1}\|
\ge {e^{4\pi\sqrt{2B}}\over2\cdot10^6[2\pi\sqrt{2B}]^5}.
\]

The bound is deliberately loose at small B; the B=2 certificate from round 14 is much stronger there. It is an actual-kernel concentration witness for unbounded B, not a sharp asymptotic formula and not the upper inverse bound needed for increasing kappa. A scalar-only Rayleigh vector also gives an upper bound on the minimum of any larger coupled compression with this scalar cutoff, conditional on its positive invertibility.

## 5. Extend the mixed range and isolate the exact coupled residual

Let G be a Hilbert space containing finitely many nonzero-spin rows on bounded physical energy intervals, with all their actual endpoint weights. Let D be the corresponding compression of I+Rcal. Define Cg to be its scalar output on the **whole** positive energy axis. Initially g is a compact smooth interior test.

For every compact scalar test f, full Gram positivity gives

\[
|\langle f,Cg\rangle|^2
\le\langle f,(I+K)f\rangle\langle g,Dg\rangle
\le2\|D\|\|f\|^2\|g\|^2.
\tag{5.1}
\]

Thus the profile defines a bounded scalar L2 functional. Riesz representation, followed by density, extends C to all of G, with

\[
\boxed{\|C\|^2\le2\|D\|.}
\tag{5.2}
\]

This handles nonsmooth Hilbert inputs and spin-edge intervals without invoking pointwise reciprocal-zeta bounds. Pairing (5.1) with the global negative eigenspace of K gives

\[
\Pi_+C=C,\qquad \Pi_+=(I+K)/2.
\tag{5.3}
\]

The full scalar/spinning form has the exact completed square

\[
\begin{aligned}
&\langle f,(I+K)f\rangle+2\Re\langle f,Cg\rangle+\langle g,Dg\rangle\\
&\qquad=2\|\Pi_+f+Cg/2\|^2+\langle g,\mathcal Gg\rangle,
\qquad \boxed{\mathcal G=D-\tfrac12C^*C\succeq0.}
\end{aligned}
\tag{5.4}
\]

Positivity of G follows by choosing f=-Cg/2 in the extended bounded form. This residual is defined algebraically; no unproved identification with a purely cuspidal spectral projector is needed.

### 5.1 The finite-cutoff Schur complement

Now restrict only the scalar input to (0,B]. Put

\[
A_B=I+\chi_BK\chi_B,\qquad C_B=\chi_B C,
\]

\[
T_B=\sqrt2\Pi_+\chi_B:\mathcal H_B^0\longrightarrow\mathcal H_+,
\qquad A_B=T_B^*T_B.
\]

Use scalar coercivity to ensure the range of T_B is closed. Then

\[
Q_B=T_B A_B^{-1}T_B^*
\]

is the orthogonal projection onto that range. Since C_B=T_B^*C/sqrt(2), the coupled Schur complement obeys the exact identity

\[
\boxed{
S_B:=D-C_B^*A_B^{-1}C_B
=\mathcal G+\tfrac12 C^*(I-Q_B)C.
}
\tag{5.5}
\]

Both terms on the right are positive. The second is a scalar range-leakage term. This gives a precise coupled quantity to estimate rather than merely replacing the full inverse by a scalar inverse, which would have the wrong inequality direction.

For example, if separate uniform estimates supplied A_B>=a_B I and S_B>=s_B I, then completing the low scalar square and using ||A_B^{-1}C_B||<=||C||/sqrt(2a_B) gives

\[
\boxed{
\|P_{\rm coupled}^{-1}\|
\le\max\left\{{2\over a_B},
 {1+\|C\|^2/a_B\over s_B}\right\}.
}
\tag{5.6}
\]

No sufficiently strong bound on s_B is proved here. The nonnegative residual G need not be uniformly coercive merely because it is nonnegative. Likewise Q_B is an arithmetic/scattering range projection, not a simple spatial cutoff. These are the remaining substantive obstructions to a kappa improvement by this route.

## 6. An exact quantitative test of the actual mixed coupling

Take the exact rational scalar witness f from round 14, supported in 0<E<=2. Its norm is nearly one but the verifier uses its exact value. Write

\[
U(e)=\int_0^2Q_{10}(e,E)f(E){dE\over E},\qquad1<e\le2.
\]

The same output occurs at spin -1. The canonical Ramanujan coefficient is mu(m), and its convergent Dirichlet series gives the exact expansion

\[
\boxed{
U(e)=2\sum_{r\ge1}
{(-1)^r(8\pi^2)^r\mu_r\over(2r)!\zeta(2r+1)}T_r(e),
\quad \mu_r=\int_0^2E^rf(E){dE\over E}.
}
\tag{6.1}
\]

All mu_r are exact rationals in the inherited Jacobi coordinates. For e=cosh(u), T_r(e)=cosh(ru), and d omega_1=du. With A=acosh(2),

\[
\int_0^A\cosh(ru)\cosh(su)du
=\tfrac12(I_{r+s}+I_{|r-s|}),
\]

where I_0=A and

\[
I_n={\sqrt3\over n}U_{n-1}(2)\quad(n\ge1).
\tag{6.2}
\]

Thus the full output integral is evaluated analytically, not by quadrature samples. The 100-term truncation includes an explicit uniform remainder on 1<=e<=2:

\[
\|U-U_{100}\|_\infty
\le4{(8\pi)^{202}\over202!}\|f\|_{\mathrm{TV}}.
\tag{6.3}
\]

It follows by the cosine Lagrange remainder and sum |mu(m)|/m^{203}<2. The norm error is bounded by 2||U_100||_2 sqrt(A)R+A R^2. Zeta coefficients use an Euler--Maclaurin periodic-Bernoulli remainder; directed dyadic arithmetic controls all cancellations.

The certified result is

\[
\boxed{
3.29592331524395002639\cdot10^{-12}
<\int_1^2 |U(e)|^2\,{de\over\sqrt{e^2-1}}
<3.29592331524395002641\cdot10^{-12}.
}
\tag{6.4}
\]

Recomputing the scalar quadratic form rather than dividing by a rounded decimal gives

\[
\boxed{
0.39154868130247533583
<{2\int_1^2|U|^2d\omega_1\over\langle f,A_2f\rangle}
<0.39154868130247533585.
}
\tag{6.5}
\]

The numerator accounts for both +1 and -1. No analytically continued nonzero/nonzero-spin central coefficient is needed in this calculation. This is a full integrated mixed-output norm for a specified scalar vector. It is not ||D^{-1/2}C_B^* f||^2, does not evaluate S_B, and cannot be converted into a 39% eigenvalue correction.

The nonzero ratio explains why absolute smallness of the mixed output is insufficient: the scalar energy itself is extremely small. The exact global negative eigenspace decouples, but the truncated near-negative directions cannot simply be treated as decoupled.

## 7. Consequences for the kappa search

No sharper all-spin repair exponent, source-specific signed repair bound, or new feasible kappa follows from this round. In particular:

* Unitary conjugacy of the scalar transform does not turn the physical cutoff into a standard Hankel cutoff.
* The explicit null seed gives an inverse-norm **lower** bound, not the required upper bound.
* The positive Schur decomposition identifies the exact residual, but gives no lower spectral gap without further information.
* The finite mixed norm is a quantitative coupling test, not a full-spin condition-number certificate.

A next successful estimate along this route must control S_B in (5.5), together with the physical scalar compression, uniformly for the expanding shaped domains. The alternative is a correlated bound for the actual gap source that bypasses such a global inverse bound. Neither is replaced here by more decimal precision in the golden-ratio endpoint.

## 8. Verification, exploratory work, and boundaries

The new standard-library certificates can be reproduced with

```sh
python -B verify_mixed_coupling.py --verify
python -B verify_mixed_coupling.py --bits 768 --output mixed_coupling_verification_768.json --verify
python -B verify_null_witness.py --verify
python -B verify_null_witness.py --bits 512 --output null_witness_verification_512.json --verify
```

The first program passes 17 exact comparisons and integrates the full mixed kernel using analytic remainder control. The second passes 11 elementary comparisons supporting the uniform null-witness bounds. These counts are not numbers of independently proved operator theorems. The analytical factorization and Schur identities are proved in the text, not by finite-dimensional samples.

`exploratory/` contains separately labelled floating diagnostics: Mellin-factorization checks, numerical witness profiling, and a two-channel zero-mass test. None is used as a certification of a Schur complement or an improved kappa. The single higher-precision mixed run initially timed out because a fully rational logarithm series had unnecessarily growing denominators. The final verifier uses directed dyadic rounding in that series, with its explicit positive tail retained; both final precisions pass. There is no unfinished process or deferred result.

The prior archive, actual replay output, and new sources/certificates are hash-bound in the manifest. The canonical/Gram assumptions are not independently proved by these numerical replays. No change to the user's repository, adopted spectrum, or numerical runtime is made.
