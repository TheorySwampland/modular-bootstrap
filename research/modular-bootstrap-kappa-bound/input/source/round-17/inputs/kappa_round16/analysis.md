# Conjecture D, round 16: a subexponential upper bound for the actual scalar inverse

Date: 17 September 2026.

## 0. Result and the unchanged kappa record

**No larger feasible kappa, no larger open-family endpoint, and no new all-spin repair bound are established in this round.** The inherited conditional construction record remains

\[
\kappa_{\rm explicit}=0.090169943749,\qquad
\kappa_*\ge\frac{5\sqrt5-11}{2}.
\]

The new result is in the previously missing direction for the scalar problem: an **upper** bound on its full infinite-dimensional inverse, uniform as the physical cutoff grows. Define

\[
\mathcal H_0=L^2((0,\infty),dE/E),\qquad
A_B=P_B^{00}=I+\chi_B\mathsf K\chi_B
\quad\hbox{on }\chi_B\mathcal H_0,
\]

where \(\chi_B=\mathbf1_{(0,B]}\) and \(\mathsf K\) is the actual rank-corrected scalar kernel from the repository. Then the proof below gives

\[
\boxed{\|A_B^{-1}\|\le e^{300\sqrt B}\qquad(B\ge1000).}
\tag{0.1}
\]

A stronger displayed version, before a final absorption, is

\[
\boxed{\|A_B^{-1}\|\le C_*B^{68/15}
 e^{64\pi\sqrt{2B}},\qquad
C_*=2^{1/15}1000^{64/15}2000^{34/15}.}
\tag{0.2}
\]

Together with round 15's explicit null-seed lower bound, this proves

\[
\boxed{\log\|A_B^{-1}\|=\Theta(\sqrt B)\quad(B\to\infty).}
\tag{0.3}
\]

The statement specifies the scale, not a sharp leading constant. In particular,

\[
4\pi\sqrt{2B}-O(\log B)
\le\log\|A_B^{-1}\|
\le64\pi\sqrt{2B}+O(\log B).
\]

This is not a finite-matrix fit or a Rayleigh upper bound misread as coercivity. The proof controls the true scalar Hilbert operator and uses a support theorem, Mellin-Sobolev bounds, a full Hankel-space propagation estimate, and interpolation. It inherits the exact scalar Mellin realization of rounds 14--15; it does **not** use all-spin Gram positivity for (0.1).

A second result isolates the remaining coupled difficulty. For the expanding constant-action domains, let \(\mathscr S_B\) be the nonzero-spin Schur complement after eliminating the scalar block. Under the inherited all-spin positive invertibility premise,

\[
\boxed{\|\mathscr S_B^{-1}\|\le\|P_{\Omega_B}^{-1}\|
\le (1+16L_0B^3)e^{300\sqrt B}\|\mathscr S_B^{-1}\|,
\qquad L_0=2\cdot10^9.}
\tag{0.4}
\]

Thus the full operator and the residual have exactly the same upper exponential growth rate on the **linear B scale**. A new bound on that residual, or a source-specific estimate bypassing it, is still needed to improve kappa.

## 1. Inputs, provenance, and logical scope

The complete preceding archive is preserved under `inputs/kappa_round15/`. Its two analytic ingredients used here are:

* Round 14: the compact-input canonical scalar integral has a bounded Mellin realization on \(\mathcal H_0\), which is a self-adjoint unitary involution.
* Round 15: its exact arithmetic/Hankel factorization, the explicit null-seed lower bound, and (only for Section 7) the bounded mixed-spin map and coupled positive-residual decomposition.

The current canonical scalar-threshold and cosine-kernel formulas were reread through GitHub from

`notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`, lines 960--1018, Git blob `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`.

The two inherited certificates actually replayed in this round are the round-15 elementary null-witness certificate and the round-14 full scalar-space inverse certificate at B=2. The latter returned its same complement bound below \(1.759\cdot10^{-34}\) and full inverse upper bound below \(5.9398936787\cdot10^{10}\). These replays are not independent verification of the prior analytic identities. A recursive replay of every older certificate is **not** claimed.

One new external numerical input is used:

**[Z]** Nicol Leong, *Explicit estimates for the logarithmic derivative and the reciprocal of the Riemann zeta function*, arXiv:2405.04869v5, 30 January 2026, Corollary 4:

\[
|\zeta(1+i\tau)^{-1}|\le29.388\log\tau\qquad(\tau\ge2).
\tag{1.1}
\]

This assertion is unconditional. Its version was read at
https://arxiv.org/html/2405.04869v5 . The same corollary supplies a uniform logarithmic bound for \(\operatorname{Re}z\ge1\) at sufficiently large imaginary part, used for a boundary-limit argument below. No Riemann hypothesis is assumed.

Other classical inputs are the Bessel Poisson integral (NIST DLMF 10.9.4), Hankel inversion/Plancherel (DLMF 10.22(v)), and the Euler--Maclaurin formula with its periodic Bernoulli remainder (DLMF 25.11(iii)). The elementary approximation and interpolation inequalities needed below are stated or derived explicitly.

The rational verifier checks **44 numerical/algebraic comparisons** at each of two precisions. It does not formally prove these functional-analytic arguments, the scalar Mellin realization, [Z], or the inherited all-spin construction. No spectrum, node, source moment, ceiling, or new counterexample instance is computed; no repository write is made.

## 2. The arithmetic multiplier and its inverse preserve the relevant upper support

Use the unitary Mellin convention

\[
\widehat f(t)=(2\pi)^{-1/2}\int_0^\infty f(E)E^{it}\frac{dE}{E}.
\]

The inherited exact symbols are

\[
m(s)=2^{-2s}\frac{\zeta(-2s)}{\zeta(2s)},\qquad
\widehat{\mathsf Kf}(t)=m(it)\widehat f(-t),\qquad |m(it)|=1,
\]

\[
d(s)=\frac{2s}{1+2s}\zeta(1+2s),\qquad d(0)=1,
\]

\[
h_3(s)=(8\pi^2)^{-2s}\frac{\Gamma(2+2s)}{\Gamma(2-2s)},
\qquad m(s)=\frac{d(s)}{d(-s)}h_3(s).
\tag{2.1}
\]

Let \(\mathcal D\) denote the generally unbounded Mellin multiplier \(d(it)\), with its natural closed operator domain. Let \(\mathsf H_3\) denote the unitary involution with multiplier-reflection symbol \(h_3(it)\). We do **not** claim that \(\mathcal D\) is boundedly invertible on unweighted \(L^2\).

### 2.1 A small, explicit Sobolev loss is enough

Define Mellin-Sobolev norms by

\[
\|f\|_{H^r_{\rm M}}^2
=\int_{\mathbb R}(1+t^2)^r|\widehat f(t)|^2dt.
\]

We prove

\[
\boxed{\max\{|d(it)|,|d(it)|^{-1}\}
\le1000(1+t^2)^{1/128}.}
\tag{2.2}
\]

Consequently, with \(\delta=1/64\),

\[
\|\mathcal D f\|,\ \|\mathcal D^* f\|,
\ \|\mathcal D^{-1}f\|
\le1000\|f\|_{H^\delta_{\rm M}}.
\tag{2.3}
\]

Here is a compact-frequency check that avoids assuming an unspecified minimum of the zeta function. Put \(z=1+i\tau\), \(\tau=2t\). Euler--Maclaurin at N=1 with two Bernoulli terms gives

\[
\zeta(z)=\frac1{z-1}+\frac12+\frac z{12}
-\frac{z(z+1)(z+2)}{720}+R_2(z),
\quad |R_2(z)|\le\frac{|z(z+1)(z+2)(z+3)|}{2880}.
\]

For \(|\tau|\le2\), the numerator is below 102, so the remainder is below \(17/480\). Multiplying by \((z-1)/z\),

\[
d(it)=\frac{z+1}{2z}+\frac{z-1}{12}
-\frac{(z-1)(z+1)(z+2)}{720}+\frac{z-1}{z}R_2(z).
\]

The real part of the first term is at least 3/5. The real part of the cubic term after its minus sign is \(5\tau^2/720\ge0\). Therefore

\[
\operatorname{Re}d(it)\ge\frac35-\frac{17}{480}
=\frac{271}{480}>\frac12.
\]

The modulus is below
\(1+1/6+11/360+17/480<5/4\). Thus both \(|d|\) and \(|d|^{-1}\) are below 2 on \(|t|\le1\), including the removable value at zero.

For \(|t|\ge1\), [Z] and
\(\sqrt{1+4t^2}/(2|t|)\le9/8\) give
\(|d(it)|^{-1}\le34\log(2|t|)\). The same upper bound for \(|d(it)|\) follows from the elementary Euler-summation bound
\(|\zeta(1+i\tau)|\le4+\log\tau\) for \(\tau\ge2\): choose \(N=\lceil\tau\rceil\), bound the partial sum by \(1+\log N\), the integral main term by \(1/\tau\), and the fractional-part remainder by \(|1+i\tau|/N\). Since \(4<33\log2\), this is sufficient.

Finally

\[
\sup_{x\ge1}\frac{\log(2x)}{x^{1/64}}
=\frac{64}{e}2^{1/64}.
\]

The elementary bounds \(e>8/3\) and \(2^{1/64}<17/16\) show that 34 times this maximum is below 1000. This proves (2.2) with no unresolved low-frequency numerical subproblem.

### 2.2 Explicit support-preserving inverse

For a sufficiently regular function f that vanishes above B, the multiplier inverse has the real-space form

\[
\boxed{
(\mathcal D^{-1}f)(E)
=\sum_{n\le\sqrt{B/E}}\frac{\mu(n)}n
\left[f(n^2E)+\frac12\int_{n^2E}^{B}f(v)\frac{dv}{v}\right].}
\tag{2.4}
\]

The sum is finite at every fixed E>0 and is empty when E>B. Thus it preserves the physical upper support. This is a one-sided support statement, **not** commutation with \(\chi_B\).

For \(\operatorname{Re}s>0\), absolute Dirichlet summation gives the Mellin multiplier

\[
\left(1+\frac1{2s}\right)\sum_{n\ge1}\frac{\mu(n)}{n^{1+2s}}
=\frac{1+2s}{2s\zeta(1+2s)}=d(s)^{-1}.
\]

The function \(d(s)^{-1}\) is holomorphic for \(\operatorname{Re}s\ge0\), with its removable value at zero. To identify (2.4) with the L2 multiplier at the boundary, use the regularity class actually needed below: f is locally absolutely continuous on (0,B], f(E)=O(sqrt(E)) near zero, and \(|f(B)|+\int_0^B|f'(E)|dE<\infty\). Its Mellin transform on \(0\le\operatorname{Re}s\le\sigma_0\) is \(O_B((1+|\operatorname{Im}s|)^{-1})\), uniformly in a fixed narrow strip. The uniform right-half-plane logarithmic reciprocal-zeta bound in [Z] controls \(d(s)^{-1}\). Dominated Mellin-Plancherel convergence as \(\sigma\downarrow0\) therefore identifies the boundary inverse with (2.4). It belongs to scalar L2 and still vanishes above B.

For each such f put \(g=\mathcal D^{-1}f\). Formula (2.1), checked on Mellin multipliers, gives the domain-correct identity

\[
\boxed{g+\mathsf H_3g=\mathcal D^{-1}(f+\mathsf Kf).}
\tag{2.5}
\]

The right side is L2 whenever \(f+\mathsf Kf\in H^\delta_{\rm M}\). It also proves that the indicated transformed vectors are in the required multiplier domains. We do not move a cutoff through a unitary conjugation or through an unbounded operator.

## 3. A full finite-Hankel-space coercivity estimate

The inherited product kernel for \(\mathsf H_3\) is

\[
\pi\sqrt2\,(eE)^{1/4}J_3(4\pi\sqrt2\,(eE)^{1/4}).
\]

Under \(E=r^4\), \(f(E)=r g(r)\), it is a scaled order-three Hankel transform on \(L^2(rdr)\). Scaling a physical cutoff E<=B to 0<x<=1 gives

\[
(\mathsf H_\omega g)(x)=\omega\int_0^\infty yJ_3(\omega xy)g(y)dy,
\qquad \omega=4\pi\sqrt{2B}.
\tag{3.1}
\]

The global transform is a self-adjoint unitary involution. This normalization follows directly from the change of variables and Hankel Plancherel; no eigenvalue asymptotic is imported.

**Lemma.** For \(\omega\ge500\) and every g supported in [0,1],

\[
\boxed{\langle g,(I+\mathsf H_\omega)g\rangle
\ge e^{-15\omega}\|g\|^2.}
\tag{3.2}
\]

Proof. Normalize \(\|g\|_{L^2(xdx)}=1\), let \(G=\mathsf H_\omega g\) and \(q_H=\langle g,(I+\mathsf H_\omega)g\rangle\). Then

\[
\|g+G\|^2=2q_H,
\qquad \|G\|_{x>1}\le\sqrt{2q_H}.
\]

The function \(F(z)=G(z)/z^3\) has a removable value at zero and is entire. The Bessel Poisson integral gives

\[
|J_3(z)|\le\frac{|z|^3}{48}e^{|\operatorname{Im}z|}.
\]

Since \(\int_0^1 y^4|g(y)|dy\le1/\sqrt8\), the parameter-16 Bernstein ellipse over [1,2], whose imaginary semiaxis is 255/64<4, gives

\[
\sup_{\mathcal E_{16}}|F|\le\omega^4e^{4\omega}=:\mathcal M.
\]

On [1,2], \(\|F\|_{L^2(dx)}\le\sqrt{2q_H}\). Put
\(A=3+2\sqrt2<6\), the Chebyshev extrapolation factor from [1,2] to [0,1]. A degree-N truncation p has observation error at most \(\mathcal M16^{-N}\), target error at most \(2\mathcal M(A/16)^N\), and

\[
\|p\|_{[1,2]}\le(N+1)\|p\|_{L^2([1,2])}.
\]

Thus, writing n=N+1,

\[
\|F\|_{[0,1]}\le nA^N\sqrt{2q_H}
+3n\mathcal M(A/16)^N.
\]

In the low norm, \(\|G\|_{[0,1]}\le\|F\|_\infty/\sqrt8\). The triangle inequality for g=(g+G)-G yields

\[
1\le2nA^N\sqrt{q_H}+2n\omega^4e^{4\omega}(A/16)^N.
\tag{3.3}
\]

Choose \(N=\lceil(41/10)\omega\rceil\). For \(\omega\ge500\), n<=5omega, and

\[
\frac{41}{10}\log(16/A)-4>\frac7{50}.
\]

The entire last term of (3.3) is therefore at most
\(10\omega^5e^{-7\omega/50}<1/2\). This is checked at 500 and decreases thereafter. The first term is at most
\(60\omega e^{(41/10)\omega\log A}\sqrt{q_H}\). Consequently

\[
q_H\ge(120\omega)^{-2}e^{-(41/5)\omega\log A}
\ge e^{-15\omega}.
\]

The last absorption is also checked at 500 and continued by differentiation. This proves the lemma for the whole function space, with no omitted polynomial complement. The polynomial is used only to prove an analytic estimate, not to replace the operator by a finite matrix.

For B>=1000, \(\omega=4\pi\sqrt{2B}>500\), so (3.2) applies to \(\mathsf H_3\) on the actual low support.

## 4. Uniform Mellin regularity of any potentially dangerous scalar eigenvector

The actual scalar kernel is

\[
k(x)=12\sqrt x+\sum_{m\ge1}\frac{\varphi(m)}m
[\cos(4\pi\sqrt x/m)-1].
\tag{4.1}
\]

The sum is locally normally convergent; the bracket is never separated into divergent pieces. Elementary absolute estimates give, on 0<x<=B^2,

\[
|k(x)|\le63\sqrt x,
\qquad
|xk'(x)|\le6\sqrt x+134x
\le(6+134B)\sqrt x.
\tag{4.2}
\]

For the first, \(\varphi(m)/m\le1\) and integration of
\(\min(2,8\pi^2x/u^2)\) give \((12+8\pi)\sqrt x<63\sqrt x\). For the derivative use \(|\sin y|\le|y|\) and \(\sum\varphi(m)/m^3\le\zeta(2)<5/3\), so \(8\pi^2\zeta(2)<134\).

The compressed kernel is Hilbert--Schmidt, hence \(A_B\) is identity plus compact self-adjoint. It is nonnegative because \(\mathsf K\) is a self-adjoint unitary involution. If its spectral minimum is below 1/2, it is an eigenvalue \(\lambda\in[0,1/2)\). Let f be a normalized eigenvector, extended by zero above B. On the interior,

\[
f=(\lambda-1)^{-1}\chi_B\mathsf Kf.
\]

Equations (4.2) and \(\int_0^B\sqrt E|f|dE/E\le\sqrt B\) give

\[
f(E)=O(\sqrt E),\quad |f(B)|\le126B,
\quad
\int_0^B|f'(E)|dE\le24B+536B^2.
\]

For B>=1 their sum is below 700B^2. Integration by parts, including the jump at the upper cutoff through its boundary term, therefore yields

\[
|\widehat f(t)|\le\frac{700B^2}{|t|}\qquad(|t|\ge1).
\tag{4.3}
\]

Combining this with \(\|f\|=1\) gives

\[
\boxed{\|f\|_{H^{1/4}_{\rm M}}\le2000B^2=:L_B.}
\tag{4.4}
\]

For example, the squared bound is at most
\(2+4(6/5)700^2B^4<(2000B^2)^2\). No differentiability across the cutoff is assumed; that would be false. Fractional regularity below one half is exactly what is needed.

## 5. Transfer Hankel coercivity through the unbounded arithmetic operator

Put \(g=\mathcal D^{-1}f\). Section 2 proves g belongs to L2 and is supported below B. By duality and (2.3),

\[
1=|\langle\mathcal Dg,f\rangle|
\le\|g\|\,\|\mathcal D^*f\|
\le1000L_B\|g\|.
\]

Thus

\[
\|g\|^2\ge(1000^2L_B^2)^{-1}.
\tag{5.1}
\]

Let \(v=f+\mathsf Kf\). Since f is a normalized eigenvector of the compressed positive operator,

\[
\|v\|^2=2\lambda.
\tag{5.2}
\]

Moreover \(\mathsf K\) is isometric on every Mellin-Sobolev space: its multiplier has modulus one and reflection preserves the even weight. Therefore

\[
\|v\|_{H^{1/4}_{\rm M}}\le2L_B.
\]

Set \(\delta=1/64\), \(\vartheta=\delta/(1/4)=1/16\). Holder's inequality in Mellin frequency gives the elementary interpolation inequality

\[
\|v\|_{H^\delta_{\rm M}}^2
\le\|v\|^{2(1-\vartheta)}
\|v\|_{H^{1/4}_{\rm M}}^{2\vartheta}.
\tag{5.3}
\]

Using (2.5), (2.3), and the Hankel lemma, the same norm has lower and upper estimates:

\[
\frac{2e^{-15\omega}}{1000^2L_B^2}
\le \|g+\mathsf H_3g\|^2
=\|\mathcal D^{-1}v\|^2
\le1000^2(2\lambda)^{15/16}(2L_B)^{1/8}.
\tag{5.4}
\]

If lambda=0, this is a contradiction. Otherwise, solving it gives

\[
\boxed{\lambda\ge
2^{-1/15}1000^{-64/15}L_B^{-34/15}e^{-16\omega}.}
\tag{5.5}
\]

Substitute \(L_B=2000B^2\) and \(\omega=4\pi\sqrt{2B}\) to obtain (0.2). If the spectral minimum was >=1/2 instead, the claimed inverse bound is immediate. Thus all possible cases are covered; no assumed scalar inverse estimate was used to prove this new one.

For transparency, the logarithm of the prefactor in (0.2) is

\[
\log C_* =\frac{\log2}{15}+\frac{64}{5}\log10+
\frac{34}{15}\log2000
=46.7480112439898\ldots.
\]

The square-root coefficient before the last rounding is
\(64\pi\sqrt2=284.3445080421354\ldots\). At B=1000,

\[
(300-64\pi\sqrt2)\sqrt B-\log C_*-\frac{68}{15}\log B>0.
\]

Its derivative stays positive for B>=1000. This proves the explicitly quantified (0.1).

**What was not done:** we never replaced \(U^*\chi_BU\) by a spatial cutoff; never claimed \(\mathcal D\) or its inverse bounded on all L2; and never transferred a finite-matrix eigenvalue without its complement. Upper-support preservation of \(\mathcal D^{-1}\), together with the mild regularity of the actual dangerous eigenvectors, is what makes this transfer possible.

## 6. The scalar logarithmic scale is now bracketed on both sides

Round 15's explicit global negative eigenfunction supplies, for every B>=2,

\[
\|A_B^{-1}\|\ge
\frac{e^{4\pi\sqrt{2B}}}
{2\cdot10^6[2\pi\sqrt{2B}]^5}.
\tag{6.1}
\]

Its numerical elementary certificate has been replayed in this round. It is a lower inverse bound. Equation (0.2) is the new opposite-direction upper bound. Together they prove (0.3): the scalar condition-number obstruction has logarithm of order sqrt(B), not order B.

In particular

\[
\boxed{\lim_{B\to\infty}\frac1B\log\|A_B^{-1}\|=0.}
\tag{6.2}
\]

Neither (6.2) nor the coarse constants assert a precise asymptotic eigenvalue formula. They also do not assert that the full coupled operator has subexponential inverse growth.

## 7. Consequence for the expanding full-spin problem

Use the round-15 notation on a bounded nonzero-spin domain:

\[
P=\begin{pmatrix}A_B&C_B\\C_B^*&D_B\end{pmatrix},
\qquad C_B=\chi_B C,
\]

where C maps spinning inputs to the whole scalar axis, \(\Pi_+C=C\), and
\(\|C\|^2\le2\|D_B\|\). The Schur complement is

\[
\mathscr S_B=D_B-C_B^*A_B^{-1}C_B.
\]

The exact inherited decomposition is

\[
\mathscr S_B=\mathcal G_B+\tfrac12 C^*(I-Q_B)C\succeq0,
\quad \mathcal G_B=D_B-\tfrac12C^*C.
\tag{7.1}
\]

Here Q_B is the projection onto the closed range of
\(\sqrt2\Pi_+\chi_B\). For the shape \(\Omega_B\), the scalar cutoff is precisely B and \(D_B\) is contained in the rectangular band of energy 2B. Thus

\[
\|D_B\|\le L_0(2B)^3.
\]

Under inherited full positive invertibility, \(\mathscr S_B\) is strictly invertible. The lower-right block of \(P^{-1}\) is \(\mathscr S_B^{-1}\), giving the lower inequality in (0.4). Completing the scalar square as in round 15 gives

\[
\|P^{-1}\|\le\max\left\{2\|A_B^{-1}\|,
[1+\|C\|^2\|A_B^{-1}\|]\|\mathscr S_B^{-1}\|\right\}.
\]

Since \(\mathscr S_B\preceq D_B\),
\(\|\mathscr S_B^{-1}\|\ge1/\|D_B\|\). Substituting (0.1) proves

\[
\boxed{
0\le\log\frac{\|P_{\Omega_B}^{-1}\|}{\|\mathscr S_B^{-1}\|}
\le300\sqrt B+\log(1+16L_0B^3).}
\tag{7.2}
\]

Consequently

\[
\boxed{
\limsup_{B\to\infty}\frac1B\log\|P_{\Omega_B}^{-1}\|
=
\limsup_{B\to\infty}\frac1B\log\|\mathscr S_B^{-1}\|.}
\tag{7.3}
\]

This is a genuine reduction of the **linear-B exponential rate**. It supplies no new quantitative lower bound for (7.1). Nonnegativity alone cannot give such a bound. A source-specific normalized threshold estimate also involves that coupled inverse, not just its scalar diagonal block. Therefore this result cannot be substituted into the full gap-repair estimate to lower q or claim a larger kappa.

## 8. Verification, self-audit, and remaining limits

Run with Python's standard library:

```sh
python -B verify_round16.py --verify
python -B verify_round16.py --bits 256 --output verification_256.json --verify
```

The verifier checks 44 constants and algebraic comparisons: the small-frequency Euler--Maclaurin estimates, the reduction of [Z] to a multiplier constant, scalar eigenvector regularity coefficients, Hankel approximation tails and their all-omega derivative extensions, interpolation exponents, the complete final absorption and its all-B extension, and an unchanged kappa record. Both final precisions pass. The mathematical proofs are in this note; 44 successful comparisons are not 44 independently verified operator theorems.

The final program stores outward dyadic enclosures for output and rounds the intermediate pi enclosure outward before long logarithm computations. This avoids unnecessary rational denominator growth without relaxing inequalities. An earlier unrounded output attempt hit Python's integer-string limit and a higher-precision invocation exceeded its execution limit; both were replaced by the final implementation and both final precisions were actually completed. No process or result is deferred.

`REVIEW.md` records a self-audit, not an independent external review. Particular points are: the inverse multiplier preserves only upper support, not cutoff commutation; the low-eigenvector extension has a jump and only fractional Sobolev regularity is used; Hankel coercivity is proved on the whole space; the scalar result has the correct upper-bound direction; and the coupled Schur residual is not claimed coercive from positivity alone.

The unconditional zeta result [Z] is an external analytic theorem, not reproved by the arithmetic checker. The scalar Mellin realization is inherited from round 14, not established by a finite transform sample. The all-spin canonical/Gram and quadrature assumptions remain necessary for every kappa construction claim inherited from earlier rounds.

No new kappa, all-spin weighted repair coefficient, actual cell data, OPE data, higher-genus construction, or sharp spectral obstruction is claimed. The progress is that an actual scalar inverse upper bound is now available on the sublinear square-root cutoff scale, and the remaining linear-exponential question has been localized to the coupled nonzero-spin residual.
