# Sampling the actual resolvent

The reference orthogonality measure for the Padé denominator is discrete, depends on the charge, and has infinitely many atoms. Replacing it by a continuous measure without a comparison would be invalid when the degree is proportional to the charge. This note proves a uniform comparison of the two polynomial norms in the range needed by the current construction.

The proof uses the actual window zeros. After rescaling their square-root coordinate, they form a uniformly separated sequence with bounded discrepancy from a fixed lattice. An elementary sampling argument treats its finitely many larger initial gaps. The relevant rational functions have exponentially small Fourier tails outside a frequency interval that is strictly below the sampling threshold.

The [entry](../ENTRY.md) was read in full. The starting inputs are the [global real-zero theorem](real-zero.md) and the [positive residue factorization](resolvent-orthogonality.md). This is a new analytic deduction, pending independent review; no numerical scan or finite truncation of the actual measure is used.

## Norm comparison

Retain

$$
\beta=\frac9{25},\qquad d=\frac1{40},\qquad
p_0=\frac{21}{5},\qquad b=\sqrt{p_0+1}=\sqrt{\frac{26}{5}},
\qquad
\delta=\frac1{4\sqrt{\beta d}}=\sqrt{\frac{125}{18}}.
\tag{1}
$$

Let

$$
\mu_a=\sum_{n\ge1}h_{n,a}\delta_{p_{n,a}},
\qquad h_{n,a}=\beta^{-1}(1+O(a^{-1}))>0
\tag{2}
$$

be the entire positive resolvent measure. Its positive real support is strictly above \(p_0\). Define

$$
\begin{aligned}
\mathcal N_{a,m}(P)
&=\int\frac{|P(p)|^2}{(p+1)^{2m+1}}\,d\mu_a(p),\\
\mathcal N_m^{\rm c}(P)
&=\int_{p_0}^{\infty}
\frac{|P(p)|^2}{(p+1)^{2m+1}\sqrt{p-p_0}}\,dp .
\end{aligned}
\tag{3}
$$

**Theorem.** Fix \(\lambda_*<b/8\). There are \(a_0,C_1,C_2>0\), independent of \(m,a,P\), such that for

$$
a\ge a_0,\qquad 0\le m\le\lambda_*a,\qquad \deg P\le m,
\tag{4}
$$

one has

$$
\boxed{
C_1a\,\mathcal N_m^{\rm c}(P)
\le\mathcal N_{a,m}(P)
\le C_2a\,\mathcal N_m^{\rm c}(P).
}
\tag{5}
$$

In particular the theorem covers \(m=\lfloor .227a\rfloor\), and even all \(m\le .24a\). The same proof permits fixed changes in the denominator power and numerator degree whenever the resulting rational function remains proper and square integrable, with a corresponding fixed change in the rational-function dimension. The final section proves a stronger version for arbitrary varying real denominator roots at or below \(1\), including the actual Padé interpolation polynomial \(W\).

The factor \(a\) and the constants in (5) have zero exponential rate. Thus this comparison is sufficient for transferring reference extremal-norm asymptotics. A deduction about the actual Padé roots additionally uses their positive orthogonality and the root comparison described in the companion transport analysis; (5) is not itself an identification of those roots.

## Actual node geometry

Write

$$
u_{n,a}=\sqrt{p_{n,a}-p_0},\qquad
t_{n,a}=a u_{n,a},\qquad
\Lambda_a=\{t_{n,a},-t_{n,a}:n\ge1\}.
\tag{6}
$$

The uniform zero count in the real-zero theorem gives

$$
|t_{n,a}-\delta n|\le C
\tag{7}
$$

for every \(n\) and all sufficiently large \(a\). Consequently

$$
\left|\#(\Lambda_a\cap I)-\frac{|I|}{\delta}\right|\le C_0
\tag{8}
$$

for every bounded real interval \(I\). Constants absorb the finite central gap and the choice of open or closed endpoints.

The sets \(\Lambda_a\) are also uniformly separated:

$$
\inf_a\inf_{\substack{t,t'\in\Lambda_a\\t\ne t'}}|t-t'|>0.
\tag{9}
$$

This does not follow from (7) alone. Here is the extra argument for the actual zeros. Put \(\lambda=4\pi\beta a\), \(z=\sqrt w\), and \(t=z^2/\lambda^2\), using the window polynomials \(A,N\) of the positive-resolvent note. The positive-zero equation, with all nonvanishing powers removed, is

$$
\lambda A(t,\lambda)J_{34}(z)
-zN(t,\lambda)J_{33}(z)=0.
\tag{10}
$$

On the whole positive half-line the coefficient pair has a nonzero norm, uniformly after its natural polynomial normalization:

$$
A(t,\lambda)^2+tN(t,\lambda)^2
\ge c(1+t)^{67}.
\tag{11}
$$

Indeed its coefficientwise limit is the strictly positive polynomial \(H_0\) from the residue-sign proof. If \(\vartheta_\lambda(z)\) is a continuous argument of
\(A(t,\lambda)+i\sqrt t\,N(t,\lambda)\), differentiation gives

$$
\vartheta_\lambda'(z)
=\frac1\lambda
\frac{A N+2t(A N_t-N A_t)}
{A^2+tN^2}
=O(\lambda^{-1})
\tag{12}
$$

uniformly for \(z\ge0\). The numerator has degree at most \(66\), and (11) controls the denominator, including the zero of \(A\).

For fixed Bessel order and \(z\ge z_0\), the usual real asymptotic and its derivative put the vector \((J_{33}(z),J_{34}(z))\), after multiplication by \(\sqrt{\pi z/2}\), into the form

$$
(\cos\chi,\sin\chi)+O(z^{-1}),\qquad
\chi=z-\frac{33\pi}{2}-\frac{\pi}{4}.
\tag{13}
$$

Its phase derivative is \(1+O(z^{-1})\); an \(O(z^{-2})\) refinement is unnecessary. Taking \(z_0\) fixed and sufficiently large and then \(a\) large, (12)–(13) show that the combined zero phase has derivative between \(1/2\) and \(3/2\). Successive roots in this region are therefore separated by at least \(2\pi/3\). On a fixed compact \(z\)-interval, (10) divided by \(\lambda\) converges with derivatives to \(J_{34}(z)\), with its nonzero simple positive roots. After the removable power at the origin is divided out, its value at zero is nonzero. The compact region consequently has a uniform positive separation and a uniform positive first root. Since

$$
t_{n,a}=\frac{z_{n,a}}{4\pi\sqrt{\beta d}},
\tag{14}
$$

these facts prove (9).

The underlying fixed-order Bessel expansion and zero asymptotic are recorded in [DLMF §10.17](https://dlmf.nist.gov/10.17) and [§10.21](https://dlmf.nist.gov/10.21). The uniformity in the window parameter in (11)–(12) is the additional calculation here.

## Uniform sampling lemma

Consider any family of real sets satisfying the same separation bound (9) and counting discrepancy bound (8). If

$$
0<\Omega<\frac{\pi}{\delta},
\tag{15}
$$

there are constants \(c_\Omega,C_\Omega>0\), uniform over that family, such that

$$
c_\Omega\|f\|_{L^2(\mathbb R)}^2
\le\sum_{t\in\Lambda}|f(t)|^2
\le C_\Omega\|f\|_{L^2(\mathbb R)}^2
\tag{16}
$$

whenever the Fourier transform of \(f\) is supported in \([-\Omega,\Omega]\).

For completeness, a short proof avoids invoking a sampling theorem with unspecified uniform constants. First prove the supremum version for bounded entire functions of exponential type at most \(\Omega\). If its uniform lower bound failed, choose \(f_j\) with \(\|f_j\|_\infty=1\), vanishing sample supremum, and translate a point with \(|f_j|\ge1/2\) to the origin. The real translations preserve (8) and (9). The bound
\(|f_j(x+iy)|\le e^{\Omega|y|}\), normal-family compactness, and local compactness of the separated sets yield a nonzero entire limit \(f\) vanishing on a limit set that still satisfies (8).

Jensen's formula contradicts that zero density. The real zeros alone give

$$
\int_1^R\frac{n_f(r)}r\,dr
\ge \frac{2R}{\delta}-O(\log R),
\tag{17}
$$

whereas the exponential-type bound and
\(\frac1{2\pi}\int_0^{2\pi}|\sin\theta|\,d\theta=2/\pi\) give

$$
\int_1^R\frac{n_f(r)}r\,dr
\le\frac{2\Omega R}{\pi}+O(1).
\tag{18}
$$

Thus \(\|f\|_\infty\le C\sup_{\Lambda}|f|\), uniformly.

To obtain the lower \(L^2\) bound in (16), choose \(\epsilon>0\) with
\(\Omega+\epsilon<\pi/\delta\). Apply the supremum inequality to

$$
x\longmapsto f(x)\frac{\sin(\epsilon(x-y))}{\epsilon(x-y)}
\tag{19}
$$

for every real \(y\). Evaluate it at \(x=y\), bound the squared sample supremum by the sum, and integrate in \(y\). Since the squared sinc integral is \(\pi/\epsilon\), this yields the desired lower estimate. The upper estimate follows from disjoint intervals around the separated nodes and the elementary one-dimensional Sobolev estimate, together with
\(\|f'\|_2\le\Omega\|f\|_2\).

The same disjoint-interval argument supplies the useful bound

$$
\sum_{t\in\Lambda}|g(t)|^2
\le C\bigl(\|g\|_2^2+\|g'\|_2^2\bigr)
\tag{20}
$$

for every \(g\in H^1(\mathbb R)\), without a Fourier support assumption.

The finite central hole is handled in this proof by the uniform discrepancy constant. It is not incorrectly replaced by a small maximum-gap condition.

## Rational Fourier tail

Let \(M\) be a positive integer and \(B>0\). The rational space

$$
\mathcal R_{M,B}
=\left\{\frac{q(t)}{(t+iB)^M}:\deg q\le M-1\right\}
\tag{21}
$$

has orthonormal basis

$$
e_{k,B}(t)=\sqrt{\frac B\pi}\,
\frac{(t-iB)^k}{(t+iB)^{k+1}},
\qquad 0\le k<M.
\tag{22}
$$

This follows immediately by the Cayley substitution on the real line. With the unitary Fourier convention, the Fourier transform of \(e_{k,B}\), up to a constant of modulus one, is

$$
\widehat e_{k,B}(\omega)
=\sqrt{2B}\,e^{-B\omega}L_k(2B\omega)
\mathbf1_{\omega>0}.
\tag{23}
$$

One can verify (23) by expanding the numerator in powers of \(t+iB\) and taking residues. The Laguerre polynomial expansion and Laplace-transform identity are also given in [DLMF §18.5](https://dlmf.nist.gov/18.5) and [§18.17](https://dlmf.nist.gov/18.17).

The elementary finite series implies, for \(x\ge0\),

$$
|L_k(x)|
\le\sum_{j=0}^k\frac{k^j x^j}{(j!)^2}
\le e^{2\sqrt{kx}}.
\tag{24}
$$

Take \(B=ab\), \(M=2m+1\), and split any \(r\in\mathcal R_{M,ab}\) into Fourier frequencies in \([0,2]\) and \((2,\infty)\):
\(r=r_{\rm low}+r_{\rm high}\). For every basis vector, (23)–(24) bound the squared tail by an integral starting at \(x=4ab\) with integrand

$$
e^{-x+4\sqrt{kx}},\qquad k\le2m.
\tag{25}
$$

When \(m\le\lambda_*a\) and \(\lambda_*<b/8\), the exponent at the lower endpoint obeys

$$
-4ab+4\sqrt{8b\lambda_*}\,a=-c_*a,\qquad c_*>0.
\tag{26}
$$

The exponent is uniformly decreasing on this entire tail, since
\(2\sqrt{k/x}\le2\sqrt{\lambda_*/(2b)}<1/2\). Multiplying the integrand by any fixed power of \(\omega=x/(2ab)\) leaves an exponentially small integral. Cauchy–Schwarz over the \(M\) basis coefficients therefore gives, after decreasing \(c>0\),

$$
\boxed{
\|r_{\rm high}\|_{H^1(\mathbb R)}
\le e^{-ca}\|r\|_2 .
}
\tag{27}
$$

The high-frequency remainder has a continuous representative, so (20) applies to its point samples.

Now \(e^{-it}r_{\rm low}(t)\) has Fourier support in \([-1,1]\), and

$$
1<\frac{\pi}{\delta}=4\pi\sqrt{\beta d}.
\tag{28}
$$

Apply (16) to this modulation, which leaves every sample modulus unchanged. Equations (20) and (27) then show, by the triangle inequality in both \(L^2\) and the sample \(\ell^2\) space, that

$$
c\|r\|_2^2
\le\sum_{t\in\Lambda_a}|r(t)|^2
\le C\|r\|_2^2
\qquad(r\in\mathcal R_{2m+1,ab})
\tag{29}
$$

uniformly in the degree range (4). For sufficiently large \(a\), the exponentially small tail is absorbed into the fixed lower sampling constant.

## Transfer to the resolvent

For a polynomial \(P\) of degree at most \(m\), set

$$
r_a(t)=
\frac{P(p_0+(t/a)^2)}{(t/a+ib)^{2m+1}}.
\tag{30}
$$

It belongs to \(\mathcal R_{2m+1,ab}\), up to an irrelevant scalar factor, and

$$
|r_a(t)|^2
=\frac{|P(p_0+(t/a)^2)|^2}
{(p_0+1+(t/a)^2)^{2m+1}}.
\tag{31}
$$

This is even in \(t\), including for complex polynomial coefficients. The change of variable \(p=p_0+(t/a)^2\) gives exactly

$$
\|r_a\|_2^2=a\,\mathcal N_m^{\rm c}(P).
\tag{32}
$$

The sample sum is twice the same expression evaluated on all positive actual poles. Their weights \(h_{n,a}\) have uniform positive upper and lower bounds by (2). Hence (29) and (32) prove (5).

This comparison preserves the complete discrete measure. It controls all degree-\(m\) polynomials simultaneously and thus includes their actual minimizing choices, even when the coefficients depend on \(a\). Its constants need not be effective for the asymptotic argument. It establishes no full modular initialization by itself; the remaining inverse and anchor estimates are separate.

## Varying real denominator

There is a stronger Fourier-tail estimate that also treats the actual interpolation denominator. Fix

$$
b_*=\sqrt{p_0-1}=\sqrt{\frac{16}{5}},\qquad
\lambda_*<\frac{b_*}{2\log5}.
\tag{33}
$$

Let

$$
V_a(p)=\prod_{j=1}^{M}(p-x_{j,a}),
\qquad x_{j,a}\le1,\qquad
M=2m+O(1),\qquad M\ge2m+1.
\tag{34}
$$

The implicit integer bound in \(O(1)\) is fixed. Uniformly over all these roots, every polynomial of degree at most \(m\), and all \(m\le\lambda_*a\), one has

$$
\boxed{
c\,a\int_{p_0}^\infty
\frac{|P(p)|^2}{V_a(p)\sqrt{p-p_0}}\,dp
\le
\int\frac{|P(p)|^2}{V_a(p)}\,d\mu_a(p)
\le
C\,a\int_{p_0}^\infty
\frac{|P(p)|^2}{V_a(p)\sqrt{p-p_0}}\,dp.
}
\tag{35}
$$

No lower bound on the \(x_{j,a}\) is necessary. This includes \(V_a=W_{m,a}\) and
\(V_a=(p-\xi)W_{m,a}(p)\) for every \(\xi<-1\). In particular, the positive quadratic error norm is covered.

Here is a proof with constants uniform in the denominator. Put

$$
B_j=a\sqrt{p_0-x_{j,a}}\ge ab_*.
\tag{36}
$$

The rational space with denominator \(\prod_{j=1}^M(t+iB_j)\) and numerator degree at most \(M-1\) has orthonormal basis

$$
e_j(t)=\sqrt{\frac{B_j}{\pi}}\,
\frac1{t+iB_j}
\prod_{k<j}\frac{t-iB_k}{t+iB_k},
\qquad j=1,\ldots,M .
\tag{37}
$$

Its norm follows because every product factor has modulus one on the real axis. For \(j>k\), the product \(e_j\overline{e_k}\) has all poles in the lower half-plane and decays quadratically. Closing the contour upward gives orthogonality. Dimension then proves completeness.

In frequency space, multiplication by \((t-iB)/(t+iB)\) acts by convolution with

$$
\delta_0-2B e^{-B\omega}\mathbf1_{\omega>0}\,d\omega .
\tag{38}
$$

This follows by the same elementary residue calculation as (23); using a unitary transform only redistributes the convolution normalization and leaves the multiplier formula (38) unchanged. Set \(s=ab_*/2\). The exponentially weighted total variation of (38) is

$$
1+\frac{2B}{B-s}\le5,
\qquad B\ge ab_*.
\tag{39}
$$

The initial basis factor \(\sqrt{B/\pi}/(t+iB)\) has
\(\|e^{s\omega}\widehat e\|_2=\sqrt{B/(B-s)}\le\sqrt2\).
Young's convolution inequality therefore gives

$$
\|e^{s\omega}\widehat e_j\|_2\le\sqrt2\,5^{j-1}.
\tag{40}
$$

For every rational function \(r\) in this space, Cauchy--Schwarz over its orthonormal coefficients yields

$$
\|e^{s\omega}\widehat r\|_2
\le\sqrt{2M}\,5^{M-1}\|r\|_2.
\tag{41}
$$

All frequencies are nonnegative. On \(\omega\ge2\), both
\(e^{-s\omega}\) and \(\omega e^{-s\omega}\) attain their maximum at the left endpoint when \(a\) is large. Hence

$$
\|r_{\rm high}\|_{H^1}
\le C\sqrt M\,
\exp\!\left[-ab_*+(M-1)\log5\right]\|r\|_2
\le e^{-ca}\|r\|_2,
\tag{42}
$$

where the final inequality is exactly the strict condition (33).

Apply the same sampling and absorption argument as in (28)–(29), now to

$$
r_a(t)=
\frac{P(p_0+(t/a)^2)}
{\prod_{j=1}^M(t/a+i\sqrt{p_0-x_{j,a}})}.
\tag{43}
$$

Its squared modulus is the integrand ratio in (35), its numerator degree is at most \(2m\le M-1\), and its modulus is even. The change of variables in (32) and the bounded actual atom weights finish the proof.

The range in (33) is comfortably larger than the degree \(.227a\) used by the current transport. This final result compares the actual discrete quadratic norms for the whole coupled Padé system with their continuous versions, even though their denominator roots also depend on the charge. Identifying the coupled limiting root measures, or using them to control all inverse directions, remains a separate task.
