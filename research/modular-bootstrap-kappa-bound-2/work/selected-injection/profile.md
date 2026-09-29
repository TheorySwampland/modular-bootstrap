# Angular compatibility of a finite-energy reference

The centered variational principle in [variational.md](variational.md) needs a reference that already carries enough of the vacuum's hot asymptotic. Thermal growth alone does not characterize such a reference. This note proves two additional necessary conditions and tests two explicit positive references.

The first condition is the canonical Gaussian distribution of spin on scale \(J\asymp E^{3/4}\). The second is the leading polar term at the denominator-two cusp. A positive integer-spin periodization of the two-chiral S-vacuum density satisfies the first condition but fails the second. These are obstructions to correction with finite energy in the specified dominated metric, not obstructions to the existence of a target spectrum or to a construction using a different metric.

## Convention

Fix \(a>2\), write \(\lambda=2\pi\) and \(\mathfrak A=\lambda a\), and keep the vacuum separate from the primary measure. For a positive primary measure \(\mu\) on

\[
\{(E,J):E\ge |J|,\ J\in\mathbb Z\},
\]

put

\[
\begin{aligned}
H_\mu(x,y)&=\int e^{-\lambda yE+i\lambda xJ}\,d\mu(E,J),\\
P_\mu(y)&=H_\mu(0,y),\\
V_a(x,y)&=e^{\lambda ay}
 \left|1-e^{\lambda i(x+iy)}\right|^2.
\end{aligned}
\tag{1}
\]

Every reference below is thermally finite at every positive height. An exact target means a positive measure \(\mu\) with a positive pure gap, all-temperature thermal convergence, and full modular invariance of

\[
\mathcal Z_\mu(\tau)=\sqrt y\,[V_a(x,y)+H_\mu(x,y)],
\qquad \tau=x+iy.
\tag{2}
\]

The proof does not require that \(\mu\) be atomic or integer. Consequently the obstruction applies before those additional target requirements.

Let \(\mu_0\) be a positive pure reference and let \(\nu\) be a positive reserve measure with

\[
\nu\le C\mu_0.
\tag{3}
\]

Consider a correction

\[
\mu=\mu_0+f\nu+\xi,\qquad
B^2=\int |f|^2\,d\nu<\infty,
\tag{4}
\]

where \(\xi\) is any fixed finite signed measure with compact energy support. This allows the reference and target to have different finite prefixes. The familiar density metric is \(\nu=\rho_J(E)\,dE\,d\#J\), in which \(f\nu=\eta_J(E)\,dE\,d\#J\) and \(B^2=\sum_J\int|\eta_J|^2/\rho_J\). No positivity of \(f\) is assumed; positivity is required of the final target.

## Thermal comparison

**Lemma 1.** If (4) is an exact target, then

\[
P_0(y)\sim y^{-1}e^{\mathfrak A/y},
\qquad
|H_\mu(x,y)-H_0(x,y)|
\le \left(B\sqrt{C/2}+o(1)\right)
y^{-1/2}e^{\mathfrak A/(4y)}+O(1),
\tag{5}
\]

as \(y\downarrow0\), uniformly in real \(x\).

**Proof.** Cauchy–Schwarz and (3) give

\[
|H_{f\nu}(x,y)|
\le B\sqrt{P_\nu(2y)}
\le B\sqrt{C P_0(2y)}.
\tag{6}
\]

The compact correction has transform bounded by \(\|\xi\|_{\mathrm{TV}}\). Since \(E\ge0\), \(P_0(2y)\le P_0(y)\). Set \(T=P_\mu(y)\) and \(X=P_0(y)\). Then

\[
|T-X|\le B\sqrt{CX}+\|\xi\|_{\mathrm{TV}}.
\tag{7}
\]

Thermal S invariance and vacuum dominance at height \(1/y\) imply

\[
T(y)\sim y^{-1}e^{\mathfrak A/y}.
\tag{8}
\]

For example, if the target gap is \(b>0\), then at \(t\ge1\),
\(P_\mu(t)\le P_\mu(1)e^{-\lambda b(t-1)}\), while its cold vacuum grows as \(e^{\mathfrak A t}\). Solving the elementary quadratic inequality (7) shows \(X/T\to1\). Apply this at \(2y\) and substitute into (6). This proves (5). \(\square\)

The domination hypothesis (3) is substantive. A substantially heavier reserve can invalidate this obstruction; its positive baseline and common-cap cost would then need a separate construction.

## Angular profile

**Theorem 2.** Every exact target, and every positive reference admitting (4), satisfies for each fixed real \(u\)

\[
\frac{H_0(u y^{3/2},y)}{P_0(y)}
\longrightarrow e^{-\mathfrak A u^2}.
\tag{9}
\]

The same statement with \(\mu\) replacing \(0\) holds uniformly for \(u\) in a compact interval.

**Proof.** For \(x=u y^{3/2}\), S inversion gives

\[
y'=\frac{1}{y(1+u^2y)},
\qquad
|\tau|=y\sqrt{1+u^2y}.
\tag{10}
\]

Vacuum dominance at \(y'\to\infty\) is uniform in the transformed real part: the vacuum factor tends to one and the modulus of the primary transform is at most \(P_\mu(y')\). The original vacuum is bounded for these \((x,y)\). Thus full S invariance yields

\[
H_\mu(u y^{3/2},y)
\sim
\frac{\exp\{\mathfrak A/[y(1+u^2y)]\}}
 {y\sqrt{1+u^2y}}.
\tag{11}
\]

Divide by (8) and use
\(\mathfrak A/[y(1+u^2y)]-\mathfrak A/y\to-\mathfrak A u^2\).
Equation (5) makes the correction negligible relative to \(P_0(y)\), uniformly in \(x\), and proves (9). \(\square\)

For the probability measure proportional to \(e^{-\lambda yE}d\mu_0\), (9) is the characteristic-function limit of \(y^{3/2}J\). Its limiting Gaussian has variance \(a/\pi\). Positivity and \(P_0(y)\sim y^{-1}e^{\mathfrak A/y}\) also imply \(y^2E\to a\) in probability: apply the exponential Markov inequality using \(P_0((1\pm\epsilon)y)/P_0(y)\), with sufficiently small fixed \(\epsilon>0\), to the upper and lower deviations from \(a\). Therefore \(J/E^{3/4}\) converges in distribution to a Gaussian of variance \(1/(\pi\sqrt a)\). This describes the limiting Gaussian scale and does not assert convergence of the actual second moments. The characteristic-function statement (9), rather than this scale interpretation, is the result used below.

### A thermal reference with the wrong spin distribution

Define the positive thermal density

\[
r_a(E)=\lambda\left[
 I_0(2\lambda\sqrt{aE})
 -2I_0(2\lambda\sqrt{(a-1)E})
 +I_0(2\lambda\sqrt{(a-2)E})
\right].
\tag{12}
\]

Its positivity and exact Laplace transform are proved in [variational.md](variational.md):

\[
\int_0^\infty e^{-\lambda yE}r_a(E)\,dE
=y^{-1}e^{\mathfrak A/y}(1-e^{-\lambda/y})^2.
\tag{13}
\]

Distribute this density uniformly among the allowed integer spins:

\[
d\mu_{\mathrm{unif},J}(E)
=\frac{r_a(E)}{2\lfloor E\rfloor+1}
 \mathbf1_{\{E\ge |J|\}}\,dE.
\tag{14}
\]

This preserves (13) exactly. It is positive and pure, but for every fixed \(u\ne0\),

\[
\frac{H_{\mathrm{unif}}(u y^{3/2},y)}
 {P_{\mathrm{unif}}(y)}
\longrightarrow0.
\tag{15}
\]

To prove (15), let \(m=\lfloor E\rfloor\). The conditional spin characteristic function is

\[
\frac{\sin((2m+1)\pi x)}{(2m+1)\sin(\pi x)},
\qquad
\left|\frac{\sin((2m+1)\pi x)}{(2m+1)\sin(\pi x)}\right|
\le\min\left\{1,\frac1{(2m+1)|\sin(\pi x)|}\right\}.
\tag{16}
\]

Under the canonical energy distribution, with \(L=a/(4y^2)\),

\[
\Pr_y(E\le L)
\le e^{\lambda yL}\frac{P_{\mathrm{unif}}(2y)}
 {P_{\mathrm{unif}}(y)}
=O(e^{-\mathfrak A/(4y)}).
\tag{17}
\]

On \(E>L\), (16) at \(x=u y^{3/2}\) is \(O_u(\sqrt y)\). This proves (15), contradicting (9).

Deleting the finite measure below a prescribed gap and adding any finite prefix leaves this contradiction unchanged. Therefore neither (14) nor such a truncated reference can be repaired to an exact full modular target by a finite-energy correction in any reserve satisfying (3). Equation (13) is only a thermal identity; truncation does not preserve even that identity.

## Rational cusp

**Theorem 3.** At a reduced rational \(p/c\), \(c\ge1\), every exact target obeys

\[
H_\mu(p/c,y)
\sim \frac1{cy}\exp\left(\frac{\mathfrak A}{c^2y}\right).
\tag{18}
\]

Consequently a reference admitting (4) must reproduce the denominator-two polar term:

\[
H_0(1/2,y)
=\frac1{2y}e^{\mathfrak A/(4y)}
+O\!\left(y^{-1/2}e^{\mathfrak A/(4y)}\right).
\tag{19}
\]

**Proof.** Choose an integral modular matrix with lower row \((c,-p)\). At \(\tau=p/c+iy\), its image has imaginary part \(1/(c^2y)\), and the transformation factor in (2) is \(1/(cy)\). Vacuum dominance proves (18). At \(c=2\), the subleading cold-vacuum term and cold primary transform are exponentially small relative to the leading term; the original vacuum is bounded. Subtract (5) to obtain (19). \(\square\)

The denominator-two exponent equals the exponent allowed by (5), but the required cusp prefactor is \(y^{-1}\), whereas a finite-energy correction has prefactor at most \(y^{-1/2}\). This prefactor difference is decisive. The comparison does not decide the cusps with \(c\ge3\); it neither requires all of their polar terms in the reference nor proves that they are freely repairable.

## Two-chiral reference

A more structured positive reference matches the angular Gaussian but still violates (19). Define

\[
w_a(X)=\sqrt2 X^{-1/2}
\left[
\cosh(2\pi\sqrt{2aX})
-\cosh(2\pi\sqrt{2(a-2)X})
\right],\qquad X>0.
\tag{20}
\]

It is positive and has Laplace transform

\[
\int_0^\infty e^{-2\pi pX}w_a(X)\,dX
=p^{-1/2}e^{\pi a/p}(1-e^{-2\pi/p}),
\qquad \Re p>0.
\tag{21}
\]

For real \(p>0\), (21) follows by the substitution \(X=z^2\) and the elementary Gaussian integral; holomorphic continuation proves the displayed half-plane statement, with the positive-real branch of \(p^{-1/2}\). Put

\[
d\mu_{1,J}(E)=\rho_1(E,J)\,dE,\qquad
\rho_1(E,J)=\frac12
w_a\!\left(\frac{E+J}{2}\right)
w_a\!\left(\frac{E-J}{2}\right)
\mathbf1_{\{E>|J|\}}.
\tag{22}
\]

This is a positive pure integer-spin measure. Its density has at most polynomial times \(e^{C_a\sqrt E}\) growth, so all thermal transforms converge. It is continuous in energy and is not asserted to be a target spectrum.

Its exact transform is the T-periodization of the S-vacuum:

\[
H_1(x,y)
=\sum_{n\in\mathbb Z}
\frac1{|\tau+n|}
\exp\left(\frac{\mathfrak A y}{|\tau+n|^2}\right)
\left|1-\exp\left(-\frac{2\pi i}{\tau+n}\right)\right|^2.
\tag{23}
\]

Here is a direct justification that also fixes the normalization. Before restricting \(J\) to integers, the change of variables \(X=(E+J)/2\), \(Y=(E-J)/2\) has Jacobian \(dE\,dJ=2\,dX\,dY\). The factor \(1/2\) in (22) therefore makes the continuous-spin transform the product of (21) at \(p=y-ix\) and \(\bar p=y+ix\), namely the \(n=0\) summand of (23). Summing its integer translates in \(x\) retains exactly the integer Fourier modes. More explicitly, that summand is integrable in \(x\), with \(O(|x|^{-3})\) decay; its Fourier transform is the continuous-spin marginal \(\int_{|J|}^\infty e^{-\lambda yE}\rho_1(E,J)\,dE\). These marginals are continuous in \(J\) and decay exponentially for fixed \(y>0\). Fourier inversion and the absolutely convergent periodization therefore give (23).

At \(x=0\), the \(n=0\) term gives

\[
P_1(y)
=y^{-1}e^{\mathfrak A/y}(1-e^{-\lambda/y})^2+O(1).
\tag{24}
\]

The sum over \(n\ne0\) is uniformly bounded as \(y\downarrow0\). Likewise, for \(x=u y^{3/2}\), this nonzero-translate sum stays bounded, while the \(n=0\) term has the asymptotic in (11). Thus (22) has the correct thermal growth and angular Gaussian.

At \(x=1/2\), however,

\[
H_1(1/2,y)=O(1)\qquad(y\downarrow0).
\tag{25}
\]

Indeed \(|n+1/2+iy|\ge1/2\), the exponential factor is at most \(e^{4\mathfrak A y}\), and the summands are uniformly \(O((1+|n|)^{-3})\). Equation (25) violates (19). It follows that no finite-energy correction in a reserve dominated by \(C\mu_1\) can turn this positive reference into an exact full modular target.

As before, deleting a bounded-energy part, imposing a positive gap by such truncation, and adding a finite integer prefix only change the transforms by \(O(1)\). They do not repair (25), and they do not preserve the exact identity (23).

## Consequence for selection

The two tests distinguish thermal normalization, angular concentration, and rational-cusp matching:

| Positive reference | Correct thermal growth | Correct angular Gaussian | Denominator-two cusp | Finite-energy repair in a dominated reserve |
|---|---|---|---|---|
| Uniform-spin density (14) | Yes | No | Not needed for the test | Impossible |
| Two-chiral S-vacuum periodization (22) | Yes | Yes | No | Impossible |

This gives a concrete premise check for the centered variational principle. A reference chosen to make the target vacuum's dual action finite must encode more than the identity cusp's Cardy density. At least the denominator-two polar asymptotic must also be present for metrics satisfying (3). Constructing a positive pure reference with this additional asymptotic, and proving finite action plus compatible integer-prefix selection, remain open here. No claim is made that including that single additional cusp is sufficient.

## Verification

A complete [independent review](profile-review.md) passed. It checked the thermal comparison, angular and energy concentration, uniform-spin estimate, rational-cusp constants, and the chiral inversion and Fourier periodization in (20)–(25). The scale interpretation was made explicit as convergence in distribution, without asserting convergence of second moments. No unresolved mathematical correction remains in the stated results.
