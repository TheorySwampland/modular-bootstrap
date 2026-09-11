# Infinite theta route

Date: 11 September 2026. This note tests increasing-index theta expansions as a way to insert the isolated Virasoro vacuum into an atomic modular spectrum. It obtains an exact, convergent integer theta expansion of the vacuum numerator, with corrections delayed to arbitrarily large dimension. Thus local finiteness and integer coefficients alone do not prevent the proposed cleanup of a chiral row.

There are two further constraints. The same row expansion has nonsummable local spectral variation after \(S\), even after pairing its positive and negative corrections. Also, an integral diagonal Weil pairing with increasing index and a nonzero limiting vacuum component has an averaged trace growing at least as the square root of that index. With a vacuum coefficient already present and a fixed lower exponent bound, a stronger estimate needs no component-convergence assumption. These statements exclude specified classes of bounded modular approximations, including the stated extensions to positive semidefinite pairings on a multiplicity space. General signed pairings and differently normalized modular towers remain outside the bounds.

No full modular completion of the isolated vacuum with positive integer coefficients and gap above \((c-1)/12+\varepsilon c\) is constructed. The results concern the infinite mechanism left open by [Infinite seed route](infinite-seed-route.md), without repeating its finite KM obstruction.

## Exact theta row

Fix \(c>1\), put \(\xi=(c-1)/24\), and write

\[
v_c(\tau)=q^{-\xi}(1-q),
\qquad
\chi_{\mathrm{vac}}(\tau)=v_c(\tau)/\eta(\tau).
\tag{1}
\]

For integers \(L\ge1\) and \(a\), define

\[
\Psi_{L,a}(\tau)=
\sum_{\substack{n\in\mathbb Z\\n\equiv a\pmod L}}q^{n^2}.
\tag{2}
\]

This is a component of a unary theta vector:

\[
\Psi_{L,a}=\theta_{L^2,\,2La},
\qquad
\theta_{M,r}(\tau)=
\sum_{\ell\equiv r\ (2M)}q^{\ell^2/(4M)}.
\tag{3}
\]

**Proposition 1.** For every integer \(N\ge3\),

\[
\begin{aligned}
1-q={}&\Psi_{N,0}-\Psi_{N,1}\\
&-\sum_{k\ge0}\Psi_{2^{k+1}N,\,2^kN}
+\sum_{k\ge0}\Psi_{2^{k+1}N,\,1+2^kN}.
\end{aligned}
\tag{4}
\]

The sums converge absolutely and normally on \(\mathbb H\). Each coefficient is determined by finitely many terms. Every correction in either infinite sum starts at an exponent at least \((N-1)^2\).

**Proof.** Split a residue class into its two classes modulo twice the modulus:

\[
\Psi_{L,a}=\Psi_{2L,a}+\Psi_{2L,a+L}.
\tag{5}
\]

Iterating gives

\[
\Psi_{N,a}
=q^{a^2}+\sum_{k\ge0}\Psi_{2^{k+1}N,\,a+2^kN}
\quad(a=0,1).
\tag{6}
\]

Each integer \(n\equiv a\pmod N\), other than \(n=a\), appears exactly once on the right: the power of two dividing \((n-a)/N\) selects its summand. Subtract the cases \(a=0,1\).

On a compact set with \(\operatorname{Im}\tau\ge y_0>0\), the sum of the absolute values of all terms is bounded by the corresponding subseries of \(2\sum_n e^{-2\pi y_0n^2}\), which is finite. This proves absolute normal convergence and also coefficientwise local finiteness. The smallest absolute integer in a correction class is at least \(N\) for \(a=0\) and \(N-1\) for \(a=1\). \(\square\)

Multiplication by \(q^{-\xi}\) preserves these convergence properties and gives the exact numerator in (1). In primary-weight notation, every correction row then starts at \(h\ge(N-1)^2\), so the cleanup can be delayed above any prescribed finite dimension. The weights of the theta rows in (4) are integers \(\pm1\).

This is a row identity, not yet a modular partition function. Multiplication by \(q^{-\xi}\) changes the modular transformation law of each theta component. Nor does selecting one component specify the other rows needed for a modular pairing. Completing every term separately still requires a construction with controlled spectra in those other rows.

## What happens after \(S\)

The unshifted identity (4) gives an explicit example in which a normally convergent integer theta sum has a continuous transformed spectral measure. It also identifies the precise failure of absolute spectral summability.

Put \(L_k=2^kN\), \(C_{k,a}=\Psi_{L_k,a}\), and

\[
h_k=\frac1{\sqrt2\,L_k},
\qquad
\beta_a=2\pi\sqrt2\,a.
\]

Gaussian Poisson summation gives the exact transform

\[
\frac{C_{k,a}(-1/\tau)}{\sqrt{-i\tau}}
=\int_{\mathbb R}e^{\pi i\tau p^2}\,d\mu_{k,a}(p),
\qquad
\mu_{k,a}
=h_k\sum_{m\in\mathbb Z}
e^{i\beta_a h_km}\delta_{h_km}.
\tag{7}
\]

To obtain the normalization, apply the Fourier transform of \(e^{-2\pi i x^2/\tau}\) to the lattice \(a+L_k\mathbb Z\). Its dual spacing is \(1/(\sqrt2 L_k)\). The measures in (7) are locally finite and their Gaussian-weighted variations are finite at every \(\operatorname{Im}\tau>0\).

As \(k\to\infty\), ordinary Riemann sums give

\[
\mu_{k,a}\longrightarrow e^{i\beta_a p}\,dp
\tag{8}
\]

locally weakly, or vaguely, as measures, and also when tested against the Gaussian in (7). This is not convergence in total variation. The Gaussian assertion follows by a uniform Gaussian tail bound. Thus the single monomial \(q^{a^2}\) left by the increasing-index limit has a continuous \(S\)-transformed Gaussian spectral representation.

Pair the actual sibling corrections before estimating their variation:

\[
B_k=
(C_{k,0}-C_{k+1,0})
-(C_{k,1}-C_{k+1,1}).
\tag{9}
\]

Equation (4) is \(1-q=C_{0,0}-C_{0,1}-\sum_{k\ge0}B_k\). With \(h=h_{k+1}\) and \(\beta=2\pi\sqrt2\), the measure representing the transform of \(B_k\) is

\[
h\sum_{m\in\mathbb Z}
(-1)^m(1-e^{i\beta hm})\delta_{hm}.
\tag{10}
\]

Indeed, the coarser grid has spacing \(2h\): at an even fine-grid site its weight minus the fine-grid weight is \(h\), while at an odd site it is \(-h\).

Fold the two signs of \(p\) into \(e=p^2/2\). The measure becomes real:

\[
\nu_k=
2h\sum_{m\ge1}(-1)^m
\bigl(1-\cos(\beta hm)\bigr)\delta_{(hm)^2/2}.
\tag{11}
\]

The mass at zero cancels.

**Proposition 2.** For every interval \(0<A<B<\infty\),

\[
|\nu_k|([A,B])
\longrightarrow
2\int_{\sqrt{2A}}^{\sqrt{2B}}
\bigl(1-\cos(\beta p)\bigr)\,dp>0.
\tag{12}
\]

Consequently \(\sum_k|\nu_k|([A,B])=\infty\), even though \(\sum_k B_k(\tau)\), and its transformed holomorphic function series, converge absolutely on every compact subset of \(\mathbb H\).

**Proof.** Distinct positive \(m\) give distinct atoms, and \(1-\cos(\beta hm)\ge0\). The variation in (12) is therefore the Riemann sum

\[
2h\sum_{\sqrt{2A}\le hm\le\sqrt{2B}}
\bigl(1-\cos(\beta hm)\bigr).
\]

Its limit is positive on every interval of positive length because the integrand vanishes only at isolated points. Absolute normal convergence of the transformed functions follows from Proposition 1 by composition with \(S\) and multiplication by \((-i\tau)^{-1/2}\), both of which preserve compact convergence. \(\square\)

The limiting measure for the transformed numerator \(1-q\), before the shift \(q^{-\xi}\), is explicitly \(2(1-\cos(\beta p))\,dp\) for \(p>0\), or its pushforward under \(e=p^2/2\). This statement is about the unshifted row. The extra factor arising when \(q^{-\xi}\) is transformed changes its kernel and has not been omitted from a claimed vacuum modular completion.

Proposition 2 does not contradict all-temperature convergence of a positive final torus spectrum. The measures here represent individual transformed theta rows in a proposed decomposition. The full spectral assumptions do not require absolute variation summability of those rows before their cancellations.

## An increasing-index trace bound

Consider a weight-\(1/2\) vector-valued modular form \(f_M\) in the \(2M\)-dimensional unary Weil representation. In the standard residue basis its \(S\) transformation has the form

\[
f_{M,r}(-1/\tau)
=\sqrt{-i\tau}\sum_{s\bmod2M}
U_{M,rs}f_{M,s}(\tau),
\qquad
|U_{M,rs}|=\frac1{\sqrt{2M}}.
\tag{13}
\]

The Fourier transform of the residue classes in (3) gives this flat matrix directly. Constant phase conventions do not affect the argument.

Assume

\[
f_{M,r}(\tau)=
\sum_{n\ge n_{M,r}}a_{M,r,n}q^{n+\alpha_{M,r}},
\qquad a_{M,r,n}\in\mathbb Z,
\tag{14}
\]

with finitely many negative exponents and absolute convergence at every positive imaginary part. The exponent differences in each component are integers, as prescribed by the diagonal \(T\) action. Define the diagonal pairing and its scalar average:

\[
F_M(\tau)=\sqrt y\sum_{r\bmod2M}|f_{M,r}(\tau)|^2,
\qquad
\mathcal A_M(Y)=\int_0^1F_M(x+iY)\,dx.
\tag{15}
\]

The function \(F_M\) is modular invariant and nonnegative pointwise. Its complete Fourier coefficients need not all be nonnegative.

**Proposition 3.** For every \(t>0\) and every residue \(r\),

\[
\boxed{\quad
\mathcal A_M(1/(2t))
\ge\sqrt M\,|f_{M,r}(it)|.
\quad}
\tag{16}
\]

**Proof.** Parseval in the \(x\) variable gives

\[
P_M(Y):=\frac{\mathcal A_M(Y)}{\sqrt Y}
=\sum_{r,n}a_{M,r,n}^2
e^{-4\pi Y(n+\alpha_{M,r})}.
\tag{17}
\]

Integer coefficients imply \(|a|\le a^2\), including at \(a=0\). Hence

\[
\sum_r|f_{M,r}(iy)|
\le\sum_{r,n}|a_{M,r,n}|
e^{-2\pi y(n+\alpha_{M,r})}
\le P_M(y/2).
\tag{18}
\]

Apply (13) at \(iy\):

\[
|f_{M,r}(i/y)|
\le\frac{\sqrt y}{\sqrt{2M}}P_M(y/2).
\tag{19}
\]

Set \(y=1/t\) and use (17) to obtain (16). \(\square\)

**Corollary 3.1.** Fix \(c>1\). Suppose \(M_j\to\infty\) and some selected components satisfy

\[
f_{M_j,r_j}(it)\longrightarrow v_c(it)\ne0
\tag{20}
\]

at one \(t>0\). Then the scalar averages in (16) diverge at least as \(\sqrt{M_j}\). Such diagonal pairings cannot form a locally uniformly bounded sequence on \(\mathbb H\), and in particular cannot converge normally to a finite modular function.

The same statement holds with any nonzero limiting component, whether or not it is the vacuum numerator. The hypothesis (20) must be established for a proposed tower; local convergence of an arbitrary two-variable partition function does not automatically justify commuting that limit with vacuum projection when chiral weights can approach zero.

A bound only on \(F_M(iY)\) does not in general bound \(\mathcal A_M(Y)\), because signed coefficients inside the components can cancel at \(x=0\). If the associated \(Z_M=F_M/(\sqrt y|\eta|^2)\) has a nonnegative complete state expansion, however, then \(|Z_M(x+iY)|\le Z_M(iY)\). Consequently

\[
\mathcal A_M(Y)
\le
\sqrt Y\,Z_M(iY)
\int_0^1|\eta(x+iY)|^2\,dx.
\tag{21}
\]

In that case bounded ordinary thermal traces also contradict (20). An exact Virasoro vacuum with nonnegative nonvacuum primary coefficients supplies such a nonnegative state expansion.

This is a fixed-\(c\) limit obstruction. When \(c\) varies, retain the explicit inequality (16); an unnormalized trace need not remain bounded as \(c\to\infty\). The statement alone supplies no large-\(c\) gap bound.

## Positive semidefinite multiplicity pairing

The integral diagonal assumption has a useful extension, which does not require an integral square root of a matrix. Let each \(f_{M,r}\) now be a column of \(K_M\) forms, all transforming by the same Weil matrix in the residue index. Let \(H_M\) be an integral symmetric positive semidefinite matrix on this multiplicity space, identical for every residue. Replace (15) by

\[
F_M(\tau)=
\sqrt y\sum_r f_{M,r}(\tau)^*H_M f_{M,r}(\tau).
\tag{22}
\]

For an integer Fourier coefficient vector \(a\),

\[
Q=a^tH_Ma\in\mathbb Z_{\ge0},
\qquad
\|a\|_{H_M}=\sqrt Q\le Q.
\tag{23}
\]

The seminorm triangle inequality and Parseval therefore repeat the proof of Proposition 3:

\[
\mathcal A_M(1/(2t))
\ge\sqrt M\,\|f_{M,r}(it)\|_{H_M}.
\tag{24}
\]

If a polar coefficient vector \(b\) satisfies \(b^tH_Mb=1\), its paired vacuum row is \(u_M=b^tH_M f_{M,r}\), and Cauchy–Schwarz gives \(|u_M|\le\|f_{M,r}\|_{H_M}\). A nonzero limit of that row again forces divergence in (24).

If instead \(D_MH_M\) is integral with a positive integer denominator \(D_M\), then every positive \(Q\) is at least \(1/D_M\). The bound becomes

\[
\mathcal A_M(1/(2t))
\ge\sqrt{M/D_M}\,
\|f_{M,r}(it)\|_{H_M}.
\tag{25}
\]

Increasing denominators can therefore weaken this obstruction. This extension concerns a common positive semidefinite metric on copies of the same Weil representation. It is not a statement about every matrix commuting with the full modular representation, arbitrary changes of theta basis, or an indefinite modular pairing.

### Why the residue metric matters

There is an exact counterexample to extending (16) to arbitrary integral positive semidefinite matrices on the Weil residue space. Fix an index \(M_0\), let \(M=M_0t^2\) for a positive integer \(t\), and define an embedding \(\iota:V_{M_0}\to V_M\) by

\[
(\iota v)_{t(r+2M_0k)}=v_r,
\qquad
r\bmod2M_0,\quad 0\le k<t,
\tag{26}
\]

with all other entries zero. The finite Fourier matrices and the diagonal \(T\) phases show directly that \(\iota\) intertwines both representations. In the \(S\) calculation, summation over \(k\) vanishes unless the output residue is divisible by \(t\), and then supplies the factor \(t\) cancelling the change in matrix normalization.

Theta refinement gives

\[
\iota^*\theta_M=\theta_{M_0}.
\tag{27}
\]

Indeed, the \(t\) residue classes on the left partition the integers in each original residue class modulo \(2M_0\). Hence \(H_M=\iota\iota^*\) is integral, positive semidefinite and commutes with the Weil representation, while

\[
\sqrt y\,\theta_M^*H_M\theta_M
=\sqrt y\,\|\theta_{M_0}\|^2
\tag{28}
\]

is independent of \(t\). Meanwhile \(\theta_{M,0}(it_0)\to1\) for every fixed \(t_0>0\). An unrestricted version of (16) would incorrectly predict a diverging average.

This example only repackages a fixed-index function. Its row paired with the zero-exponent vector is \(\theta_{M_0,0}\), rather than the single component \(\theta_{M,0}\); the paired row retains its nonconstant terms. It does not isolate the Virasoro vacuum. It shows why increasing the written index and imposing an integral positive semidefinite residue metric do not by themselves imply the trace bound.

## Direct vacuum coefficient bound

There is a stronger conclusion when the approximating diagonal blocks already carry a vacuum coefficient and obey a uniform lower bound on their exponents.

**Proposition 4.** In the setting of Proposition 3, assume every nonzero Fourier coefficient has exponent at least \(-\xi\), and some component has a coefficient of modulus one at exponent \(-\xi\). Then

\[
\boxed{\quad
\mathcal A_M(2/5)
\ge2\sqrt{M/5}\,e^{8\pi\xi/5}.
\quad}
\tag{29}
\]

No limit of a selected component or interchange with vacuum projection is required.

**Proof.** For \(Y\ge Y_0=2/5\), the exponent lower bound gives

\[
P_M(Y)\le e^{4\pi\xi(Y-Y_0)}P_M(Y_0).
\tag{30}
\]

Let \(\tau=x+i\), \(-1/2\le x\le1/2\), and \(\zeta=-1/\tau\). Then \(|\zeta|\le1\) and \(4/5\le\operatorname{Im}\zeta\le1\). Apply the flat \(S\) matrix to \(f_M(\zeta)\), and use the coefficient estimate (18), valid at any real part by the triangle inequality. Equation (30) gives

\[
|f_{M,r}(x+i)|
\le\frac{P_M(\operatorname{Im}\zeta/2)}{\sqrt{2M}}
\le\frac{e^{2\pi\xi/5}}{\sqrt{2M}}P_M(2/5).
\tag{31}
\]

Multiplication by \(e^{2\pi i\xi x}\) and integration over this unit interval extract the coefficient at exponent \(-\xi\). All other exponent differences in that component are nonzero integers. Hence

\[
e^{2\pi\xi}
\le\int_{-1/2}^{1/2}|f_{M,r}(x+i)|\,dx.
\]

Combining with (31), then multiplying by \(\sqrt{2/5}\), proves (29). \(\square\)

For an integral diagonal block whose scalar exponents are physically admissible, an exponent below \(-\xi\) would create a scalar term below zero primary dimension, with a positive square coefficient. The lower bound in Proposition 4 is therefore necessary in that case. A unit coefficient of \(q^{-\xi}\bar q^{-\xi}\) is a sum of integer squares; it forces exactly one coefficient of modulus one at exponent \(-\xi\). Thus unit-vacuum diagonal blocks with physical scalar support satisfy (29), even while their unwanted chiral rows are being corrected.

The same bound holds for the integral positive semidefinite multiplicity pairing (22), provided every coefficient vector of nonzero \(H_M\)-seminorm has exponent at least \(-\xi\), and some coefficient vector \(b\) at exponent \(-\xi\) satisfies \(b^tH_Mb=1\). Replace absolute values in the proof by the seminorm, and take the seminorm after extracting \(b e^{2\pi\xi}\). Null coefficient vectors contribute nothing. A unit vacuum coefficient and physical scalar support imply these conditions because the scalar coefficients are sums of nonnegative integers \(a^tH_Ma\).

If \(D_MH_M\) is integral and the selected coefficient still has \(b^tH_Mb=1\), the same proof instead gives \(2\sqrt{M/(5D_M)}e^{8\pi\xi/5}\). The normalization of that selected coefficient is an explicit premise in this rational-metric version.

At fixed \(c\), the integral blocks covered by Proposition 4 and its stated multiplicity extension cannot have bounded scalar averages as \(M\to\infty\). With nonnegative complete state spectra, (21) also excludes bounded ordinary thermal traces. Increasing rational denominators retain the explicit weaker bound just stated. The unrestricted residue-metric example (26)–(28) remains outside this theorem.

## What a further construction must establish

Equation (4) gives an explicit arithmetic mechanism for coefficientwise stabilization of a chiral row, with a normally convergent signed series and no accumulation of its original exponents below a finite cutoff. Thus neither the known infinite modular orbit of the vacuum nor elementary local finiteness rules out this row mechanism.

The global step remains unsupplied. A construction must place such rows in full modular blocks, preserve the exact isolated vacuum, cancel unwanted chiral primary rows, and retain local finiteness, positive integer multiplicities and all-temperature convergence of the full spectrum. Proposition 3 prevents accomplishing this through a bounded increasing-index integral diagonal pairing with a nonzero limiting vacuum component. The extension (24) covers the stated positive semidefinite multiplicity pairing as well. Proposition 4 and its integral multiplicity extension replace the component-convergence premise by a unit vacuum coefficient and the physical exponent lower bound.

A general signed modular pairing can cancel large diagonal contributions and is not controlled by these inequalities. Likewise, integrality of the final primary spectrum does not imply that a chosen vector-valued factorization has integral coefficients or a uniformly quantized positive metric. Proposition 2 exhibits actual spectral cancellations that remain compatible with normal convergence of functions. None of those loopholes is treated as an eligible construction.

## Verification record

* The dyadic residue decomposition and its convergence were independently derived and reviewed. No formal infinite theta series is used without a normal convergence proof.
* The Poisson normalization, energy folding and local variation limit were independently checked, including the pairing of the two correction rows before taking total variation.
* The flat-\(S\) estimate and its factor \(\sqrt M\) were independently verified. Review distinguished a scalar average bound from a bound only on the value at \(x=0\).
* The positive semidefinite extension uses the integer quadratic value \(a^tH_Ma\), without assuming an integer Gram factorization. Its metric acts on the specified multiplicity space.
* The fixed-index embedding in (26) was independently derived and directly checked against the finite \(S\) and \(T\) matrices. It prevents an unjustified extension of the trace bound to arbitrary residue metrics.
* The direct vacuum coefficient estimate (29) was independently checked by the lead and a separate reviewer, including its fixed height, exponential factor and lower exponent hypothesis. A further independent check accepted its positive semidefinite multiplicity extension, including null vectors and the stated rational-metric normalization.
* The complete artifact passed final independent review. The review clarified that (8) is weak, rather than total variation, convergence and explicitly identified the integer parameter in the old-level embedding.
* Status: accepted and frozen within the stated hypotheses. No full-class Conjecture C conclusion is claimed.
