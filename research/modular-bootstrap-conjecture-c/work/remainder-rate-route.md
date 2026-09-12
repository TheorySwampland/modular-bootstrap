# Remainder rate and scalar norm

Date: 11 September 2026; canonical subtraction comparison added 12 September 2026. Scope: a sequence in the full torus class of the [authoritative statement](../input/source/notes/conjectures/conjectures.tex), with a fixed gap margin. This attempt does not prove the missing vanishing remainder rate or improve the available global thermal upper bound. It gives an exact cusp asymptotic, locates the global rate in a compact part of the modular domain, and replaces the full norm hypothesis by an explicit scalar norm condition. The final extension identifies these rates with those of an ordinary MWK-based remainder and transfers the necessary cuspidal rate.

The arguments use positive spectral weights, integer spin, thermal convergence, and full modular invariance. They do not use integer multiplicities. The distinction between a sufficient unproved estimate and a consequence of the spectrum assumptions is retained throughout.

## Setup

Use the cutoff completion from [the angular note](angular-integral-route.md):

$$
a=\frac{c-1}{12},\qquad y_0=\frac{\sqrt3}{2},\qquad
v_0(t)=(1-e^{-2\pi t})^2,
$$

$$
R_{c,\eta}=F-P_{c,\eta},\qquad
g\geq(1/12+\varepsilon)c,\qquad \varepsilon>0.
$$

The smooth cutoff is fixed before taking the central-charge limit, vanishes at seed heights at most \(\eta/2\), and equals one at heights at least \(\eta\). Its shape is independent of the spectrum and central charge. Let

$$
\mathcal F=\{x+it:|x|\leq1/2,\ x^2+t^2\geq1\},
\qquad d\mu_{\mathrm{hyp}}=\frac{dx\,dt}{t^2}.
$$

Thermal control gives \(M(1)\leq Q=O_\varepsilon(1)\). On the fundamental cusp, decompose

$$
R_{c,\eta}=N_c-W_{c,\eta},\qquad
N_c=F-V_c,\qquad W_{c,\eta}=P_{c,\eta}-V_c.
\tag{1}
$$

For \(t>1\), the identity term in the completion equals \(V_c\), and \(W_{c,\eta}\) is a nonnegative sum of the other vacuum images.

## Exact cusp norm

**Proposition.** Fix

$$
Y>\max\!\left(1,\frac1{12\varepsilon}\right),
\qquad 0<\eta<\frac1Y.
\tag{2}
$$

Then, uniformly over spectra with the stated gap,

$$
\boxed{
\|R_{c,\eta}\|_{t\geq Y}^2
\sim
\frac{\sqrt Y\,v_0(1/Y)^2}{8\pi a^{3/2}}
\exp\!\left(\frac{4\pi a}{Y}\right).
}
\tag{3}
$$

The norm integrates over \(|x|\leq1/2\), \(t\geq Y\). In particular its exponential rate is exactly \(\pi/(6Y)\).

**Primary contribution.** Positivity gives

$$
|N_c(x+it)|
\leq\sqrt t\,Q
\exp[2\pi a-2\pi(g-a)(t-1)].
$$

Integrating its square yields

$$
\|N_c\|_{t\geq Y}^2
\leq
\frac{Q^2}{4\pi(g-a)Y}
\exp[4\pi a-4\pi(g-a)(Y-1)].
\tag{4}
$$

No parity symmetry is used in this absolute bound.

**Completion contribution.** For a nonidentity coset with bottom row \((q,d)\), choose \(q\geq1\). Its image height is

$$
t_\gamma=\frac{t}{(qx+d)^2+q^2t^2}.
$$

Only finitely many cosets contribute anywhere on this cusp: all nonidentity terms vanish when \(t>2/\eta\), and the cutoff bounds their bottom rows on the remaining compact strip. The unique maximal image height is \(1/Y\), attained by \(S\) at \((x,t)=(0,Y)\). The other images have strictly smaller maxima:

$$
\begin{aligned}
q=1,\ d\ne0:&\quad
t_\gamma\leq\frac{Y}{Y^2+1/4}<\frac1Y,\\
q\geq2:&\quad
t_\gamma\leq\frac1{4Y}.
\end{aligned}
$$

The first inequality uses \(Y>1\). The strict cutoff condition in (2) makes the \(S\)-term cutoff identically one near the maximum.

Writing \(u=t-Y\), the exponent has expansion

$$
\operatorname{Im}S(x+it)
=\frac1Y-\frac{u}{Y^2}-\frac{x^2}{Y^3}
+O(u^2+ux^2+x^4).
$$

In the squared norm, the amplitude at the maximum, including the hyperbolic measure, is \(v_0(1/Y)^2/Y^3\). The Gaussian integral in \(x\) and endpoint integral in \(u\) contribute respectively

$$
\frac{Y^{3/2}}{2\sqrt a},
\qquad
\frac{Y^2}{4\pi a}.
$$

Consequently,

$$
\|W_{c,\eta}\|_{t\geq Y}^2
\sim
\frac{\sqrt Y\,v_0(1/Y)^2}{8\pi a^{3/2}}
e^{4\pi a/Y}.
\tag{5}
$$

Every other square and cross term is exponentially smaller, since there are only finitely many terms and their image-height maxima are separated from \(1/Y\).

The ratio of the bound (4) to (5) is at most a polynomial factor times

$$
\exp\!\left\{
4\pi(Y-1)\left[\frac aY-(g-a)\right]
\right\}.
$$

It tends to zero exponentially by (2). The triangle inequality and reverse triangle inequality prove (3), including for complex partition functions without parity symmetry.

## Compact location of the global rate

For fixed \(Y\), define the cap rate using the same order of limits as the original rate:

$$
\Gamma_{\mathrm{cap}}(Y)
=\lim_{\eta\downarrow0}\limsup_{c\to\infty}
\frac1c\log\!\left(1+
\|R_{c,\eta}\|_{\mathcal F\cap\{t\leq Y\}}\right).
\tag{6}
$$

The cutoff comparison in the angular note remains valid after restricting the norm to the cap. It therefore proves existence and cutoff-shape independence of (6). Since the squared full norm is the sum of its cap and cusp parts, (3) gives

$$
\Gamma=\max\!\left(
\Gamma_{\mathrm{cap}}(Y),\frac{\pi}{6Y}
\right)
\quad\text{when (2) holds}.
\tag{7}
$$

For \(0<\varepsilon<1/12\), the established lower bound \(\Gamma\geq2\pi\varepsilon\), together with \(Y>(12\varepsilon)^{-1}\), now implies

$$
\boxed{\Gamma=\Gamma_{\mathrm{cap}}(Y).}
\tag{8}
$$

Thus the part of the norm arbitrarily far into the cusp cannot be responsible for the unresolved global rate. The norm asymptotic there is already known. A new upper bound must also control a fixed compact portion of the fundamental domain.

For comparison, the direct global estimate remains

$$
2\pi\varepsilon\leq\Gamma\leq\frac{\pi}{6y_0},
\qquad 0<\varepsilon<1/12.
\tag{9}
$$

To see the upper bound explicitly, take \(\eta<y_0\), so the identity completion term equals \(V_c\) throughout \(\mathcal F\). Every other modular image has height at most one there; hence \(\|W_{c,\eta}\|_2\leq C_\eta e^{2\pi a}\). On the cap \(y_0\leq t\leq1\), thermal crossing bounds \(|N_c|\) by \(C_\varepsilon e^{2\pi a/t}\); (4) controls the remaining cusp. This proves the upper rate in (9). The compact-cap reduction does not by itself lower that number.

## The noncuspidal rate

Let \(\Pi_{\mathrm{nc}}\) be orthogonal projection in \(L^2(\mathcal F)\) onto the constant function and the continuous Eisenstein spectrum, excluding Maass cusp forms. Define

$$
\Gamma_{\mathrm{nc}}
=\lim_{\eta\downarrow0}\limsup_{c\to\infty}
\frac1c\log\!\left(1+\|\Pi_{\mathrm{nc}}R_{c,\eta}\|_2\right).
\tag{10}
$$

Projection is a contraction, so the cutoff comparison proves that this limit exists and is independent of the compatible cutoff shape.

For a fixed cusp interval \(I=[Y_1,Y_2]\subset(1,\infty)\), horizontal averaging is a contraction from \(L^2(\mathcal F)\) to \(L^2(I,dt/t^2)\). Every cusp form, and therefore its closed linear span, lies in its kernel. Thus

$$
\|\Pi_{\mathrm{nc}}R_{c,\eta}\|_2^2
\geq
\int_{Y_1}^{Y_2}|(R_{c,\eta})_0(t)|^2\frac{dt}{t^2}.
\tag{11}
$$

This argument uses bounded operators and does not assume pointwise convergence of a spectral expansion. Applying the scalar asymptotic in the angular note and taking the same limits gives

$$
\boxed{
2\pi\varepsilon\leq\Gamma_{\mathrm{nc}}\leq\Gamma,
\qquad 0<\varepsilon<1/12.
}
\tag{12}
$$

Consequently, vanishing of \(\Gamma_{\mathrm{nc}}\) for every hypothetical violating sequence and every fixed margin in this range would already imply Conjecture C. Controlling the cuspidal component is unnecessary for this sufficient condition. No vanishing estimate is proved here.

## Exact scalar norm identity

There is a useful formula for the projected norm using only scalar data. For any \(R\in L^2(\mathcal F)\), put

$$
m=\frac3\pi\int_{\mathcal F}R\,d\mu_{\mathrm{hyp}},
\qquad
R_0(t)=\int_{-1/2}^{1/2}R(x+it)\,dx.
$$

Then

$$
\boxed{
\|\Pi_{\mathrm{nc}}R\|_2^2
=\frac{\pi}{3}|m|^2
+\frac12\int_0^\infty |R_0(t)-m|^2\,\frac{dt}{t^2}.
}
\tag{13}
$$

For general \(L^2\) functions, the horizontal average is defined almost everywhere. For the smooth cutoff remainders it has the usual integral interpretation.

**Spectral normalization.** Use \(E_s\) with constant term \(t^s+\varphi(s)t^{1-s}\). On the critical line, the continuous component has measure \(du/(4\pi)\), and the constant eigenfunction is \(\sqrt{3/\pi}\). These conventions and the fact that cusp forms have zero angular average are recorded in [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, arXiv:2107.10744v3, §2.1–2.2](https://arxiv.org/html/2107.10744v3#S2), checked on 11 September 2026. For this group the constant is the only residual component.

For a smooth spectral packet with its canonical Plancherel coefficient \(b\), write

$$
R_{\mathrm E}
=\frac1{4\pi}\int_{\mathbb R} b(u)E_{1/2+iu}\,du,
\qquad
\|R_{\mathrm E}\|_2^2
=\frac1{4\pi}\int_{\mathbb R}|b(u)|^2\,du.
$$

The scattering relation and unit modulus on the critical line give

$$
b(-u)=\varphi(1/2+iu)b(u).
$$

The two constant-term waves therefore combine into

$$
t^{-1/2}(R_0(t)-m)
=\frac1{2\pi}\int_{\mathbb R}b(u)e^{iu\log t}\,du.
$$

Fourier Plancherel, with \(s=\log t\), gives

$$
\int_0^\infty |R_0(t)-m|^2\,\frac{dt}{t^2}
=\frac1{2\pi}\int_{\mathbb R}|b(u)|^2\,du
=2\|R_{\mathrm E}\|_2^2.
$$

The constant component has squared norm \((\pi/3)|m|^2\), proving (13) for finite cusp sums, constants, and smooth spectral packets.

These vectors are dense in \(L^2(\mathcal F)\). On every compact height interval bounded away from zero, horizontal averaging is a bounded operator: the corresponding compact strip projects to the modular surface with uniformly finite multiplicity. Equation (13) makes the mean-subtracted averages of approximants Cauchy in the global weighted \(L^2\) space, while local boundedness identifies that limit with \(R_0-m\). This proves (13) for every \(L^2\) input. The spectral coefficient here is the Plancherel transform; an absolutely convergent raw Eisenstein inner product is not assumed for arbitrary \(L^2\) functions.

For the torus remainder, (13) turns the proposed condition \(\Gamma_{\mathrm{nc}}=0\) into a precise requirement on the central-charge growth of the global mean and the weighted scalar residual. It applies to the ordinary cutoff remainder. It must not be transferred to a different completion whose remainder is not square-integrable; [the scalar source audit](scalar-crossing-route.md) explains that distinction for the unmodified MWK subtraction. The [canonical comparison below](#canonical-vacuum-subtraction) instead removes its threshold atom and proves ordinary square integrability and equality of the relevant rates.

## Why the attempted positivity bound stops

On a high cusp, the scalar residual is the difference between the actual scalar primary mass and the completion's scalar mass. The first is positive, and the second is positive. The available separate thermal bounds grow exponentially in inverse height and are not integrable in the weighted norm near zero. Equation (13) shows that the actual mean-subtracted difference is integrable, but does not bound its central-charge growth. Neither scalar positivity nor the leading fixed-height spin asymptotic supplies a uniform estimate of that cancellation.

An independent obstruction concerns the full norm. In the ambient space of smooth automorphic functions, choose a nonzero function \(H\) supported in a compact part of the quotient and odd under \(x\mapsto-x\). One can construct it by subtracting the reflected copy of a bump supported away from the reflection locus. It obeys

$$
H_0(t)=0,\qquad H(it)=0.
$$

Adding \(i\lambda H\) preserves the thermal axis, all scalar averages, modular invariance, and the vacuum cusp asymptotic, while making the full norm arbitrarily large. The factor \(i\) preserves the physical reflection relation when the original function has it.

This is only an ambient automorphic obstruction. Such perturbations generally have no positive discrete Virasoro expansion. They are not counterexamples in the positive spectral relaxation or in the full integer class. They show why a full-norm bound cannot follow from scalar data alone, and why the projected target is better matched to this route.

Applying Rankin–Selberg to \(|R|^2\) would retain the full norm, but its scalar integrand is \(\sum_J|R_J(t)|^2\), requiring all angular modes. It does not convert scalar primary positivity into the missing bound.

## Canonical vacuum subtraction

Write the exact reduced vacuum seed and the Poincaré sum as

\[
V_a(x,y)=\sqrt y\,e^{2\pi ay}|1-e^{2\pi ix-2\pi y}|^2,
\qquad
\mathcal P[f]\,(\tau)=\sum_{\gamma\in\Gamma_\infty\backslash\Gamma}f(\gamma\tau).
\tag{14}
\]

Use the canonical Keller–Maloney continuation for \(F_{{\rm MWK},a}\), and the fixed theta function from the [ordinary Hecke wave construction](hecke-wave-route.md#baseline):

\[
\begin{aligned}
\Theta_1(\tau)&=\sqrt y\sum_{m,n\in\mathbb Z}
e^{-\pi y(m^2+n^2)+2\pi imnx},\\
B_a&=F_{{\rm MWK},a}+6\Theta_1,
&U_a&=F-B_a,\\
P_{a,\eta}&=\mathcal P[\chi_\eta V_a],
&D_{a,\eta}&=B_a-P_{a,\eta}.
\end{aligned}
\tag{15}
\]

Here \(P_{a,\eta}\) is the same completion previously denoted \(P_{c,\eta}\). Assume \(0\leq\chi_\eta\leq1\) with the stated support and plateau. The theta correction cancels the scalar atom \(-6\delta_0\). The baseline retains the exact vacuum and satisfies \(B_a-V_a=O_a(y^{-1/2})\) uniformly in the fundamental cusp. Hence \(U_a\) is ordinary \(L^2\) for a positive shifted target gap. The reference is signed; its use supplies no positive completion.

Charge subtraction already gave a compact-height scalar comparison in the [physical overlap note](physical-overlap-route.md#an-ordinary-transfer-to-the-cutoff-completion). The extension here controls the entire modular \(L^2\) difference, including its cusp projection, by removing the identity coset from the small-height majorant.

**Proposition.** Fix \(a_0>2\). For every \(a\geq a_0\) and \(0<\eta<y_0\),

\[
\begin{aligned}
D_{a,\eta}
&=D_{a_0,\eta}
+\mathcal P[(1-\chi_\eta)(V_a-V_{a_0})],\\
\|D_{a,\eta}\|_2
&\leq\|D_{a_0,\eta}\|_2
+8\pi(a-a_0)e^{2\pi a\eta}
\|E_{3/2}-y^{3/2}\|_{L^2(\mathcal F)}.
\end{aligned}
\tag{16}
\]

All sums in the first line are ordinary sums. The norm of \(E_{3/2}-y^{3/2}\) on the right is finite and independent of \(a,\eta\).

**Proof.** The source prescription replaces the seed's \(y^{1/2}\) by \(y^s\), sums initially for \(\Re s>1\), and continues to the regular point \(s=1/2\). This is the prescription in [Keller–Maloney v1, section 3, (38)–(39)](https://arxiv.org/pdf/1407.6008v1#page=15), applied to the four vacuum rows in its (92). The difference of the two regulated vacuum seeds is

\[
y^s(e^{2\pi ay}-e^{2\pi a_0y})|1-e^{2\pi ix-2\pi y}|^2
=O_{a,a_0}(y^{\Re s+1})
\quad(y\downarrow0).
\]

Its Poincaré series converges normally on compact subsets of \(\tau\) and \(\Re s>0\). Analytic continuation from \(\Re s>1\) therefore gives exactly

\[
F_{{\rm MWK},a}-F_{{\rm MWK},a_0}
=\mathcal P[V_a-V_{a_0}].
\tag{17}
\]

No charge-dependent regularization term remains: the difference has an ordinary convergent continuation through the evaluation point. Subtract the two cutoff sums from (17); the fixed theta correction cancels, giving the first line of (16).

On the support of \(1-\chi_\eta\), the mean value theorem gives

\[
0\leq(1-\chi_\eta)(V_a-V_{a_0})
\leq8\pi(a-a_0)e^{2\pi a\eta}y^{3/2}.
\tag{18}
\]

Since \(\eta<y_0\), the identity coset contributes zero on \(\mathcal F\). Normalize \(E_s=\mathcal P[y^s]\). The sum of all remaining majorants is \(E_{3/2}-y^{3/2}\), a nonnegative function on \(\mathcal F\), bounded on its compact part and \(O(y^{-1/2})\) in the cusp by the ordinary Eisenstein expansion. It belongs to \(L^2(\mathcal F)\). Finally, \(D_{a_0,\eta}\in L^2\): above height \(2/\eta\) every nonidentity cutoff image vanishes, so \(P_{a_0,\eta}=V_{a_0}\), and the baseline threshold atom has been cancelled. This proves (16).

For any fixed orthogonal projection \(\Pi\), contraction and \(a=(c-1)/12\) imply

\[
\limsup_{c\to\infty}\frac1c
\log(1+\|\Pi D_{a,\eta}\|_2)
\leq\frac{\pi\eta}{6}.
\tag{19}
\]

The constant \(\|D_{a_0,\eta}\|_2\) may depend badly on \(\eta\). This causes no exchange of limits: \(a_0,\eta\) are fixed before \(c\to\infty\).

## Equality of projected rates

Along any one hypothetical fixed-margin sequence, define

\[
\gamma_\Pi=
\limsup_{c\to\infty}\frac{\log(1+\|\Pi U_a\|_2)}c,
\qquad
\gamma_{\Pi,\eta}=
\limsup_{c\to\infty}\frac{\log(1+\|\Pi R_{c,\eta}\|_2)}c.
\tag{20}
\]

Since \(R_{c,\eta}=U_a+D_{a,\eta}\), the two triangle inequalities and (19) give

\[
\gamma_\Pi\leq\max(\gamma_{\Pi,\eta},\pi\eta/6),
\qquad
\gamma_{\Pi,\eta}\leq\max(\gamma_\Pi,\pi\eta/6).
\tag{21}
\]

If \(\gamma_\Pi>\pi\eta/6\), the two rates are equal, including the infinite case. If \(\gamma_\Pi=0\), then \(0\leq\gamma_{\Pi,\eta}\leq\pi\eta/6\). Consequently the successive limit exists and

\[
\boxed{
\lim_{\eta\downarrow0}\limsup_{c\to\infty}
\frac{\log(1+\|\Pi R_{c,\eta}\|_2)}c
=\limsup_{c\to\infty}
\frac{\log(1+\|\Pi U_a\|_2)}c.
}
\tag{22}
\]

This holds for the full, noncuspidal, cuspidal, and even cuspidal projections. It is independence within these canonical vacuum subtractions and compatible cutoff shapes. Arbitrary charge-dependent signed modular additions are outside the statement.

The [bounded Hecke wave theorem](hecke-wave-route.md#bounded-thermal-test-and-exponential-cuspidal-rate) gives a limit inferior at least \(2\pi\varepsilon\) for \(\Pi_{\rm cusp}U_a\), when \(0<\varepsilon<1/12\). Choose any fixed \(\eta<\min(y_0,12\varepsilon)\). The rate of \(D_{a,\eta}\) is then strictly smaller. The reverse triangle inequality transfers the stronger conclusion

\[
\boxed{
\liminf_{c\to\infty}\frac1c
\log(1+\|\Pi_{\rm cusp}R_{c,\eta}\|_2)
\geq2\pi\varepsilon.
}
\tag{23}
\]

There is an even-subspace refinement. Reflection \(\mathcal JF(x+iy)=F(-x+iy)\) commutes with modularity and with the Laplacian. The averaged target \((F+\mathcal JF)/2\) has the same vacuum and gap and positive real multiplicities. It need not have integer multiplicities, but the bounded Hecke theorem does not require them. Both \(B_a\) and \(P_{a,\eta}\) are even. Applying that theorem to the averaged target proves (23), and its ordinary-baseline version, with \(\Pi_{\rm cusp}\) replaced by \(\Pi_{{\rm cusp},+}=\Pi_{\rm cusp}(1+\mathcal J)/2\). This places no parity assumption on the original spectrum.

Conversely, the [growing scalar lower bound](growing-scalar-route.md) and (22) give

\[
\limsup_{c\to\infty}\frac1c
\log(1+\|\Pi_{\rm nc}U_a\|_2)
\geq\frac{10397}{10000}\,\pi\sqrt{\varepsilon/3}.
\tag{24}
\]

The existing full upper rate transfers as well, giving \(\gamma_\Pi\leq\gamma_{\rm full}\leq\pi/(6y_0)\). Neither this upper estimate nor simultaneous growth in the orthogonal noncuspidal and even cuspidal components produces a contradiction. The norm of their orthogonal sum has rate equal to the maximum of their component norm rates.

## Ordinary cusp overlap of the baseline difference

The comparison can be unfolded against a fixed normalized Maass cusp form. With

\[
\phi(x+iy)=\sum_{j\ne0}\rho_\phi(j)\sqrt y
K_{it_\phi}(2\pi|j|y)e^{2\pi ijx},
\]

one obtains the exact ordinary integral

\[
\begin{aligned}
\langle D_{a,\eta}-D_{a_0,\eta},\phi\rangle
={}&-(\overline{\rho_\phi(1)}+\overline{\rho_\phi(-1)})\\
&\times\int_0^\eta(1-\chi_\eta(y))
\bigl[e^{2\pi(a-1)y}-e^{2\pi(a_0-1)y}\bigr]
K_{it_\phi}(2\pi y)\,\frac{dy}{y}.
\end{aligned}
\tag{25}
\]

The scalar vacuum rows vanish under horizontal cusp averaging; only the spin \(\pm1\) null rows contribute. Absolute unfolding follows from the positive \(L^2\) majorant in (18) and Cauchy–Schwarz against \(|\phi|\). The bracket is \(O(y)\), so the lower endpoint is integrable, including exceptional cusp parameters. Odd cusp coefficients vanish. Formula (25) does not license separately unfolding either vacuum-bearing baseline, nor does it require summing its right side over the cusp basis to prove (16).

## Review and remaining requirement

An independent subagent checked the exact cusp saddle, its prefactor, the strict cutoff condition, the estimates on all other cosets, and the primary comparison. The noncuspidal projection argument was independently derived by two other agents. The scalar norm identity, scattering normalization, and extension to general \(L^2\) functions received a separate independent review.

The earlier sufficient target is vanishing of \(\Gamma_{\mathrm{nc}}\) for every hypothetical violating sequence at every fixed \(0<\varepsilon<1/12\). Equivalently, the two terms in (13) would have vanishing exponential rates in the same successive central-charge and small-cutoff limits. Subexponential growth at every fixed cutoff is not being asserted. The later [combined criterion](../output/result.md#remaining-gap-and-next-direction) only asks for \(\Gamma_{\rm nc}\leq2\pi\delta\), where \(\delta=\lim(g-a)/c>0\), using the stronger scalar lower bound and published gap bound. Neither sufficient upper estimate has been obtained from the full torus assumptions.

The lead and an independent investigator derived (16) separately. A further source check verified the precise KM regulator and the charge-independent zeroth terms. The comparison concerns the fixed theta-corrected baseline; it does not transfer a norm to an inadmissible divergent remainder or create positivity for the reference. The new rates identify the same unresolved physical growth problem in the two canonical subtractions. They do not prove Conjecture C.
