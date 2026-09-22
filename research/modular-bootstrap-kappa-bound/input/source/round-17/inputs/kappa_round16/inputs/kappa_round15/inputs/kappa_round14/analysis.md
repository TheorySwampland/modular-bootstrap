# Conjecture D, round 14: exact scalar scattering structure and a full-space scalar inverse certificate

Date: 17 September 2026.

## 0. Result and status

**This round does not increase either the explicit certified kappa or the asymptotic sufficient endpoint.** The inherited, conditional construction record remains

\[
\kappa_{\rm explicit}=0.090169943749,\qquad
\kappa_*\ge \kappa_{\rm gold}:=\frac{5\sqrt5-11}{2}.
\]

The second statement is a lower bound on an attainable supremum, not an upper impossibility theorem. The endpoint is not claimed to be attained. All dependencies of the preceding construction remain substantive premises, not consequences of this round's scalar calculation.

The new results address the actual canonical kernel rather than its generic entire-function envelope:

1. The full positive-energy **scalar-to-scalar kernel**, including the rank correction, defines a self-adjoint unitary involution on `L2((0,infinity),dE/E)`. Its Mellin multiplier is the explicit zeta quotient
   \[
   m(s)=2^{-2s}\frac{\zeta(-2s)}{\zeta(2s)}.
   \]
2. After smoothing a nonzero-spin row against a compact interior test function, its scalar output belongs to the **positive eigenspace of this involution**. This is an exact mixed-spin intertwining relation, not a generic exponential-type statement.
3. At the concrete scalar cutoff `B=2`, a rational certificate encloses the smallest scalar-compression eigenvalue by
   \[
   \boxed{1.68353181739\times10^{-11}<\lambda_{\min}(P^{00}_2)
   <1.68353181744\times10^{-11}.}
   \]
   This is a full scalar-function-space statement: the omitted polynomial directions and the infinite kernel series are explicitly bounded. It is not a matrix-only eigenvalue experiment.

The finite inverse bound is **scalar only** and does not imply a new all-spin repair exponent. A separate Schur-complement calculation below explains the direction of the missing comparison. No new moment vector, integer ceiling, selected node, spectrum, repository modification or adopted-instance change is claimed.

The scalar analytic identities follow from the explicit repository kernel and classical zeta/Mellin analysis; they do not use the primitive all-spin Gram-positivity assertion. The all-spin counterexample family is not independently verified by these scalar results.

## 1. Sources and conventions

The complete round-13 archive is preserved under `inputs/kappa_round13/`, including its preceding-round dependencies. Its arithmetic replay was executed successfully; byte preservation is recorded separately. Replaying arithmetic is not an independent proof of the inherited operator arguments.

The current repository reads were:

- `notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`, lines 970--1015: the complete cosine/Kloosterman numerator and physical scalar refinement;
- the same file, lines 907--974: the scalar-threshold and Ramanujan-sum formulas.

Both reads returned Git blob `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`.

Classical reference identities were cross-checked at NIST DLMF:

- 25.4.1--25.4.2, the zeta functional equation;
- 25.10(i), nonvanishing of zeta on the lines Re(s)=1 and Re(s)=0;
- 5.5, gamma reflection/duplication;
- 25.11(iii), Euler--Maclaurin with a periodic-Bernoulli integral remainder.

The analytic passage to the Mellin boundary uses ordinary Mellin inversion for smooth compact tests and the standard polynomial vertical-strip bounds for the gamma/zeta expressions, including the zero-free boundary Re(s)=1. No Riemann hypothesis is assumed. No new numerical library is needed to verify either rational certificate; mpmath and SciPy are used only in explicitly separated witness selection and exploratory diagnostics.

Write the canonical rank-corrected kernel as

\[
\mathcal R_{jJ}(e,E)=Q_{jJ}(e,E)+12\mathbf1_{j=J=0}\sqrt{eE}.
\]

The scalar Hilbert weight is `dE/E`. The excluded scalar zero-energy atom is not part of this space. The term `12 sqrt(eE)` is an ordinary continuum numerator, not a threshold atom.

The operator studied first is only the scalar-to-scalar block:

\[
(\mathsf Kf)(e)=\int_0^\infty \mathcal R_{00}(e,E)f(E)\frac{dE}{E}.
\tag{1.1}
\]

Initially take `f` smooth and compactly supported inside `(0,infinity)`. Its bounded Hilbert-space extension is proved below. This operator is not the full matrix of all integer-spin channels.

## 2. The exact scalar kernel and its Mellin transform

Since `S(0,0;m)=phi(m)` and the scalar continued central term vanishes, the repository formula gives

\[
\mathcal R_{00}(e,E)=k(eE),
\]
\[
\boxed{k(x)=12\sqrt x+\sum_{m\ge1}\frac{\varphi(m)}m
 [\cos(4\pi\sqrt x/m)-1].}
\tag{2.1}
\]

The denominator series is locally normally convergent. The cosine-minus-one bracket is kept intact; no divergent central sum is substituted for it.

### 2.1 Begin in an absolutely convergent strip

Let `k_raw` denote the sum in (2.1), without the rank term. For

\[
-1<\Re s<-\frac12,
\]

both the kernel Mellin integral and the interchange with the denominator sum are absolutely convergent. The elementary twice-integrated cosine Mellin formula is

\[
\int_0^\infty(\cos t-1)t^{2s-1}\,dt
=\Gamma(2s)\cos(\pi s).
\]

It follows first by integrations by parts in an overlapping strip and then by analytic continuation within the common convergence strip. Changing variable `t=4 pi sqrt(x)/m`, and using

\[
\sum_{m\ge1}\frac{\varphi(m)}{m^{1-2s}}
=\frac{\zeta(-2s)}{\zeta(1-2s)},
\]

yields

\[
\int_0^\infty k_{\rm raw}(x)x^{s-1}\,dx
=2(4\pi)^{-2s}\Gamma(2s)\cos(\pi s)
\frac{\zeta(-2s)}{\zeta(1-2s)}.
\tag{2.2}
\]

Now use the zeta functional equation in the form

\[
\zeta(1-2s)=2(2\pi)^{-2s}\Gamma(2s)\cos(\pi s)\zeta(2s).
\]

Every gamma/trigonometric factor cancels, leaving

\[
\boxed{m(s)=2^{-2s}\frac{\zeta(-2s)}{\zeta(2s)}.}
\tag{2.3}
\]

This simplification is specific to the arithmetic coefficients of the canonical scalar kernel. It is absent from the abstract entire-function examples used in the preceding rate-model barrier.

### 2.2 Why the rank term and continuation cannot be skipped

One must not claim that the separate integral of `12 sqrt(x)` converges on the imaginary Mellin axis. It does not.

The summatory identity

\[
\sum_{m\le X}\frac{\varphi(m)}m
=\frac6{\pi^2}X+O(\log(2X))
\]

follows from `phi(m)/m=sum_{d|m}mu(d)/d`, absolute convergence of the reciprocal-square sum, and a harmonic-series remainder. If `t=4 pi sqrt(x)`, splitting the denominator sum at `sqrt(t)` and applying summation by parts to the tail gives

\[
\sum_{m\ge1}\frac{\varphi(m)}m[\cos(t/m)-1]
=-\frac3\pi t+O(\sqrt t\log(2t)).
\]

The leading integral is

\[
\frac6{\pi^2}\int_0^\infty[\cos(t/u)-1]du
=-\frac3\pi t.
\]

Thus the leading large-x term is exactly `-12 sqrt(x)`. Adding the rank term cancels it, and

\[
k(x)=O(\sqrt x)\quad(x\downarrow0),\qquad
k(x)=O(x^{1/4}\log(2x))\quad(x\to\infty).
\]

Consequently the **combined** kernel has an ordinary Mellin integral on

\[
-\frac12<\Re s<-\frac14.
\]

Splitting the integrals at x=1 verifies that this Mellin transform is exactly the continuation of (2.2). The meromorphic expression has residue 12 at `s=-1/2`: indeed the pole of `zeta(-2s)` and `zeta(-1)=-1/12` give

\[
\operatorname{Res}_{s=-1/2}m(s)=12.
\]

This is the same rank correction, not an arbitrary new regularization.

For a smooth compact test f, its Mellin transform decreases faster than every power on vertical lines. Start the inversion of (1.1) on a line in the last absolute strip and move it to Re(s)=0. There are no poles between that line and the axis: the denominator `zeta(2s)` has no zeros there, and s=0 is removable. The functional equation and standard vertical-strip bounds justify the contour shift after multiplication by the rapidly decreasing test transform. This establishes equality with the original compact-input integral in the distributional Mellin-boundary sense and then in L2.

No assertion is made that the unregularized kernel integral defining `m(it)` converges absolutely. Nor is an arbitrary noncompact L2 function inserted directly into the original integral before the bounded extension is established.

## 3. A scalar unitary involution and exact leakage identities

Use the unitary Mellin convention

\[
\widehat f(t)=\frac1{\sqrt{2\pi}}\int_0^\infty f(E)E^{it}\frac{dE}{E}.
\]

The product-kernel structure and Section 2 give

\[
\boxed{\widehat{\mathsf Kf}(t)=m(it)\widehat f(-t),
\qquad m(it)=2^{-2it}\frac{\zeta(-2it)}{\zeta(2it)}.}
\tag{3.1}
\]

On the real t-axis,

\[
|m(it)|=1,\qquad m(it)m(-it)=1,
\]

because the two zeta values are complex conjugates. At t=0 use `zeta(0)=-1/2`, giving m(0)=1. The known zero-free line Re(s)=0 is sufficient; no statement about zeros in the critical strip is used.

Mellin Plancherel now proves

\[
\boxed{\mathsf K^*\mathsf K=I,\qquad \mathsf K^2=I,\qquad \mathsf K^*=\mathsf K.}
\tag{3.2}
\]

In particular,

\[
\Pi_\pm=\frac{I\pm\mathsf K}{2}
\]

are orthogonal projections. For every f in scalar L2,

\[
\boxed{\langle f,(I+\mathsf K)f\rangle
=2\|\Pi_+f\|^2=\frac12\|f+\mathsf Kf\|^2.}
\tag{3.3}
\]

This independently proves scalar positivity from the explicit scalar kernel. It does not independently prove all-spin Gram positivity.

### 3.1 Compressing is not preserving unitarity

Let chi_B be multiplication by the characteristic function of `(0,B]`, and define

\[
P_B^{00}=I+\chi_B\mathsf K\chi_B
\quad\text{on }L^2((0,B],dE/E).
\]

It follows that `0<=P_B^{00}<=2I`, but not that its inverse has norm at most one. For zero-extended f in the low space, split (3.3) into low and high energies:

\[
\boxed{2\langle f,P_B^{00}f\rangle
=\|P_B^{00}f\|^2+
\|\mathbf1_{e>B}\mathsf Kf\|^2.}
\tag{3.4}
\]

Equivalently, for the leakage map `L_B=(1-chi_B) K chi_B`,

\[
L_B^*L_B=P_B^{00}(2I-P_B^{00}).
\tag{3.5}
\]

A small eigenvalue lambda therefore satisfies the exact identity

\[
\|L_B f\|^2=\lambda(2-\lambda)\|f\|^2.
\]

Poor conditioning is a concentration problem for the actual scalar negative-eigenspace, not arbitrary exponential-type interpolation. This reformulates the question; no large-B concentration bound is proved here.

## 4. An exact relation to nonzero-spin rows

The result has a mixed-spin consequence. Fix an integer j != 0 and a physical output energy e>|j|. Set

\[
S=\sqrt{e+j}+\sqrt{e-j},\qquad D=\frac{2|j|}{S}.
\]

Since `S(j,0;m)` is a Ramanujan sum and the central term is absent whenever one spin is zero, expanding the cosine product and integrating in the scalar input energy gives

\[
\boxed{b_j(s;e):=\int_0^\infty Q_{j0}(e,E)E^{s-1}dE
=\frac{\sigma_{2s}(|j|)}{\zeta(2s)}
\left[S^{-2s}+D^{-2s}\right].}
\tag{4.1}
\]

The initial integral/interchange can be done in `-1<Re(s)<0`: for fixed j the Ramanujan sums are bounded by a constant depending only on j, and their Dirichlet series is absolutely convergent at exponent `1-2s`. The same zeta functional equation used in (2.3) cancels the common gamma/trigonometric factor.

Use the elementary divisor pairing

\[
\sigma_{-2s}(j)=j^{-2s}\sigma_{2s}(j),\qquad SD=2|j|.
\]

These give the exact meromorphic identity

\[
\boxed{b_j(s;e)=m(s)b_j(-s;e).}
\tag{4.2}
\]

To state an operator consequence without pretending that an individual unsmoothed column is an L2 vector, take `g` smooth and compactly supported strictly inside `(abs(j),infinity)` and define

\[
u_g(E)=\int Q_{0j}(E,e)g(e)d\omega_j(e).
\]

Its Mellin boundary transform is rapidly decreasing after the output integration: the phases log(S) and log(D) have nonzero derivatives on this compact support, permitting repeated integration by parts; the fixed divisor factors and reciprocal zeta have only polynomial growth. In particular u_g is a genuine scalar L2 vector. Equations (3.1) and (4.2) imply

\[
\boxed{\mathsf Ku_g=u_g.}
\tag{4.3}
\]

Thus every such scalar profile generated by a nonzero-spin row lies in the **positive scalar scattering subspace**. In the dual weak sense, scalar negative-eigenspace vectors have zero coupling to these compact nonzero-spin tests.

This is additional structure of the actual modular kernel, not of a generic entire function. However it must not be extended without a domain argument to the nonnormalizable vacuum source, arbitrary thermal distributions, or full inverse solutions. In particular it is not a bound on the full all-spin Schur complement.

## 5. A rigorous scalar inverse certificate at B=2

The written transform identities are analytic results; their numerical cross-checks are not proofs. Independently, a rational certificate verifies a concrete finite-band operator estimate, with its infinite-dimensional complement retained.

### 5.1 Exact polynomial coordinates

Set `E=B x^2`, `0<x<=1`, and write `f(E)=x p(x)`. Then

\[
\|f\|^2_{dE/E}=\int_0^1 2x|p(x)|^2dx.
\]

Use the shifted Jacobi polynomials

\[
p_i(x)=P_i^{(0,1)}(2x-1)
=\sum_{r=0}^i(-1)^{i-r}\binom ir\binom{i+r+1}i x^r.
\]

Their norms and moments, obtained by the Rodrigues formula and integration by parts, are

\[
\int_0^1 2x p_i p_j dx=\frac{\delta_{ij}}{i+1},
\]

\[
\int_0^1x^l p_i(x)dx=
\frac{(l-1)!l!}{(l-i-1)!(l+i+1)!}\quad(i<l),
\qquad 0\quad(i\ge l),
\tag{5.1}
\]

for positive integers l.

The kernel in these p-coordinates is

\[
12B+\sum_{r\ge1}a_r x^{2r-1}y^{2r-1},\qquad
 a_r=\frac{(-1)^r(4\pi B)^{2r}}{(2r)!}
 \frac{\zeta(2r)}{\zeta(2r+1)}.
\tag{5.2}
\]

No ordinary central-series truncation is involved: the scalar central term vanishes, and the displayed Dirichlet coefficients are convergent.

### 5.2 A one-sided Rayleigh witness

`scalar_witness.json` contains exact rational coefficients of a degree-24 Jacobi expansion. They were selected numerically, but the verifier regards the recorded decimals as exact rationals and recomputes the complete quadratic form analytically.

The norm is a rational sum `sum c_i^2/(i+1)`. Every moment in (5.2) is rational. Pi is enclosed by Machin's alternating series, and every integer zeta value by Euler--Maclaurin with an absolute periodic-Bernoulli remainder. No floating value decides a sign.

After 100 cosine-series terms, the pointwise Taylor remainder is bounded by

\[
2\frac{(4\pi B)^{202}}{202!}(xy)^{202}.
\]

Multiplying by the explicit ordinary total-variation bound for the trial vector controls the entire omitted quadratic form. The resulting Rayleigh quotient satisfies

\[
\frac{\langle f,P_2^{00}f\rangle}{\|f\|^2}
=1.683531817438463426746150114278832\ldots\times10^{-11}
\]

within the rational interval recorded in `verification.json`. In particular it is below `1.684e-11`. By itself this is an **upper bound on the smallest eigenvalue**, or a lower bound on the inverse norm. It is not a lower coercivity certificate.

### 5.3 The opposite inequality needs a complement bound

For the lower coercivity bound, let Pi be the orthogonal projection onto the first 64 Jacobi polynomials, and retain the first 100 kernel terms in (5.2). Denote that finite kernel by R_N and set

\[
P_0=I+\Pi R_N\Pi.
\]

For `v_r(x)=x^(2r-1)`, its exact squared norm is `1/(2r)`. Its omitted squared projection norm is the nonnegative rational number

\[
d_r^2=\frac1{2r}-\sum_{i=0}^{63}(i+1)
\left[2\int_0^1x^{2r}p_i(x)dx\right]^2.
\]

The rank-one estimate

\[
\|v\otimes v-(\Pi v)\otimes(\Pi v)\|
\le2\|v\|\|(I-\Pi)v\|
\]

therefore bounds all omitted polynomial directions. The remaining infinite Taylor tail has operator norm at most

\[
\frac{2(4\pi B)^{202}}{202!\,202}.
\]

Summing the two explicit bounds gives

\[
\boxed{\|P_2^{00}-P_0\|<1.759\times10^{-34}.}
\tag{5.3}
\]

`inverse_witness.json` contains a rational approximate inverse V for the 64-dimensional low block, generated once numerically. The standard-library verifier encloses the matrix entries and checks its residual using outward dyadic interval arithmetic. In the nonorthonormal Jacobi coordinates, the Gram matrix is diagonal with entries `1/(i+1)`; all operator norm bounds include this similarity transformation.

Extend V by the identity on the orthogonal complement, obtaining T. The certified bound is

\[
\|TP_2^{00}-I\|<1.045\times10^{-23}.
\tag{5.4}
\]

The finite-block residual and the term `||T|| ||P-P0||` are both included. A Neumann/left-inverse estimate, followed by self-adjointness of P, proves invertibility on the full scalar Hilbert space and

\[
\boxed{\|(P_2^{00})^{-1}\|
<59398936786.739.}
\tag{5.5}
\]

Combining (5.5) with the Rayleigh witness yields the safe decimal enclosure in Section 0. It also gives

\[
5.9398936785\times10^{10}<\|(P_2^{00})^{-1}\|
<5.9398936787\times10^{10}.
\]

This is a genuine full scalar-space certificate, not a claim that a small discretized residual automatically controls an omitted complement. It is at B=2, not an asymptotic-in-B theorem.

The two witnesses serve different directions of the inequality. In particular the Rayleigh test alone could not have supplied (5.5).

## 6. Why this does not yet increase kappa

Write a full low-domain operator in scalar/nonzero-spin blocks:

\[
P=\begin{pmatrix}A&C^*\\ C&D\end{pmatrix},
\qquad A=P_B^{00}
\]

when the scalar boundary is B. Under the inherited positive invertibility assumptions, the scalar block of the **full inverse** is

\[
(P^{-1})_{00}=(A-C^*D^{-1}C)^{-1}\succeq A^{-1}.
\tag{6.1}
\]

Thus a favorable scalar inverse upper bound is in the **wrong direction** for controlling the full inverse. Coupling can make the full problem worse. The same issue affects the full normalized threshold functional, whose coefficients include all low spin rows.

The global intertwining (4.3) does constrain these couplings, but compression mixes global positive and negative scalar scattering subspaces. No quantitative estimate for `C^*D^{-1}C`, uniform in arbitrarily large B and in the needed shaped domains, has been proved in this round. Nor has the source-specific correlated estimate needed for the gap repair been established.

Accordingly none of the following is claimed:

- a full all-spin weighted repair exponent `q<4 pi`;
- a larger interval of kappa above the golden-ratio endpoint;
- a new certified finite counterexample instance;
- a sharp upper bound ruling out such an improvement.

The new scattering identities make the remaining question more specific: an improved proof should use the actual reflected zeta phase and mixed-spin range restriction, rather than just an entire-function bandwidth. They do not by themselves supply the needed all-spin rate.

## 7. Explorations and reproducibility

An optimistic scalar moment-relocation rate was explored as a diagnostic. Even with an unproved, favorable degree allowance, the numerical search did not produce a negative rate beyond the existing endpoint. The file is marked exploratory and is neither an existence theorem nor a nonexistence proof.

High-precision scalar Nyström experiments were also run, explicitly separated from the rational certificates. Increasing arithmetic precision removed a spurious negative minimum at B=12 caused by cancellation in the cosine Taylor series. Such experiments cannot establish a uniform asymptotic rate or an all-spin theorem. The exact finite certificate in Section 5 does not rely on them.

Numerical Mellin and mixed-spin checks agree with the written identities to their working precision; the proof is the analytic derivation, not those samples.

Verification commands, requiring only the Python standard library:

```sh
python -B verify_round14.py --verify
python -B verify_round14.py --precision 256 --output verification_256.json --verify
python -B scalar_operator_certificate.py --verify
python -B scalar_operator_certificate.py --bits 512 --output scalar_operator_verification_512.json --verify
```

The first verifier checks the Rayleigh witness with exact rational intervals; its 120 comparisons include coefficient domains and internal exact integral identities. The second verifies the full scalar-space inverse estimate, including projection and infinite-series remainders, at 320- and 512-bit directed fixed-point precision. Neither uses numerical eigenvalues during verification.

The supplied witness-generation scripts use mpmath; the exploratory cost search additionally uses SciPy/NumPy. They are not dependencies of the verifiers. Source hashes, preserved dependency hashes and actual replay output are included.

### Final status

The retained kappa record is unchanged. The new achievements are an exact canonical scalar scattering factorization, an exact mixed-spin positive-range restriction, and a full-space finite scalar inverse certificate. The unresolved step is quantitatively controlling the coupled all-spin repair, not a lack of additional decimal precision in the old rate model.
