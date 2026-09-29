# Full alternation on interior nonzero spin rows

Date: 2026-09-23. For every \(a\ge100\) and integer spin \(0<|J|\le2a/25\), the actual ordinary vacuum-source functional is positive on every shell-root product of degree at most \(\lfloor18a/25\rfloor+1\). Consequently its ordinary degree-L reserve-weighted optimizer has exactly \(L=\lfloor18a/25\rfloor\) simple interior roots, a positive leftmost sign, and a unique normalized dual polynomial. This extends the scalar root-cone statement in [weighted optimizer](../output/weighted-optimizer.md) to the specified nonzero rows.

The proof keeps the actual signed remainder and the physical spin-opening measure. It concerns the ordinary optimizer component before subsequent thermal or angular corrections, and gives no all-spin thermal or inverse-energy conclusion.

## Row and functional

Put

\[
a\ge100,\quad \kappa=1/10,\quad b=\kappa a,
\quad j=J/a,\quad 0<|j|\le2/25,\quad
L=\lfloor18a/25\rfloor,
\]
\[
l_J=a\left(\frac{2001}{10000}+\frac54j^2\right),\qquad
u_J=a\left(\frac{2499}{10000}+j^2\right),\qquad I_J=(l_J,u_J).
\tag{1}
\]

These are the physical shells of [spin shell cost](../output/spin-shell-cost.md). They have positive width and stay strictly above the spin opening. Define the actual row functional

\[
\Lambda_J(p)=\int_{|J|}^{b}p(F)q^{\rm vac}_{a,J}(F)
\frac{dF}{\sqrt{F^2-J^2}}.
\tag{2}
\]

Its sign is the negative of the vacuum-deletion source pairing. It uses the actual continuous vacuum numerator, without added atoms or anchors. No pointwise positivity of that signed numerator is assumed.

For arbitrary repeated or distinct \(y_i\in[l_J,u_J]\), let

\[
P(F)=\prod_{i=1}^k(y_i-F),\qquad 0\le k\le L+1.
\tag{3}
\]

The empty product is one. Every factor is positive on the source, so \(P(F)>0\) there, and \(P(F)\ge P(b)>0\) when \(F\le b\).

## Uniform actual remainder

The exact denominator-one formula in [physical cost Gram](../output/physical-cost-gram.md), equation (18a), is

\[
q^{(1)}_{a,J}(F)=2\mathfrak d_a(F+J)\mathfrak d_a(F-J),
\quad \mathfrak d_a(v)=2\sinh(A_a\sqrt v)\sinh(A'_a\sqrt v),
\]
\[
A_a=\pi(\sqrt a+\sqrt{a-2}),\qquad
A'_a=\frac{2\pi}{\sqrt a+\sqrt{a-2}}.
\tag{4}
\]

It is nonnegative throughout the physical source, including its continuous zero at the opening. The complete remainder estimate (V6) in [vacuum global constants](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md) gives

\[
|q^{\rm vac}_{a,J}(F)-q^{(1)}_{a,J}(F)|
\le512aF e^{2\pi\sqrt{aF}}.
\tag{5}
\]

Here J is a nonzero integer, so \(F\ge|J|\ge1\); the nonzero-row domain of this estimate is respected.

Since \(k/a\le18/25+1/a\le73/100\), the joint source and root-product phase satisfies, for \(|j|\le x\le\kappa\),

\[
\frac{d}{dx}\left[2\pi\sqrt x+
\frac1a\log\frac{P(ax)}{P(b)}\right]
=\frac\pi{\sqrt x}-\frac1a\sum_{i=1}^k\frac1{y_i/a-x}
>9-\frac{73}{10}=\frac{17}{10}>0.
\tag{6}
\]

We used \(\pi>3\), \(\sqrt\kappa<1/3\), and \(y_i/a-x\ge l_J/a-\kappa>1/10\). Therefore the full product in the remainder is maximized at b. The physical integral is exact:

\[
\int_{|J|}^{b}\frac{F\,dF}{\sqrt{F^2-J^2}}
=\sqrt{b^2-J^2}.
\]

Consequently

\[
\boxed{
\int_{|J|}^{b}P(F)|q^{\rm vac}_{a,J}-q^{(1)}_{a,J}|\,d\omega_J
\le512a\sqrt{b^2-J^2}\,P(b)e^{2\pi\sqrt{ab}}
<512ab\,P(b)e^{21a/10}.
}
\tag{7}
\]

The integrable opening singularity has not been replaced by a pointwise bound. The last exponent uses \(2\pi/\sqrt{10}<21/10\).

## Positive endpoint strip

On \(b-1\le F\le b\), uniformly for the rows in (1),

\[
F/a\ge9/100,\qquad
F-|J|\ge a/50-1\ge a/100.
\tag{8}
\]

The exact first margin is \(0.02a-1\), not \(0.02a\). Thus the whole strip stays uniformly away from the opening. The function \(\sqrt{x+j}+\sqrt{x-j}\) increases with x and decreases with \(|j|\). Hence

\[
\sqrt{F+J}+\sqrt{F-J}
\ge\sqrt a\left(\sqrt{17/100}+1/10\right)
>\frac{51}{100}\sqrt a,
\]
\[
\sqrt{F^2-J^2}\ge a\sqrt{17/10000}>a/25.
\tag{9}
\]

For \(a\ge100\), one has \(A_a>(19/10)\pi\sqrt a\) and \(A'_a>\pi/\sqrt a\). In particular both \(A_a\sqrt{F\pm J}\) exceed one on the strip. Applying \(\sinh t\ge e^t/4\) to those two large arguments, and \(\sinh t\ge t\) to the two \(A'_a\) arguments, gives the exact physical lower estimate

\[
q^{(1)}_{a,J}(F)
\ge\frac{(A'_a)^2}{2}\sqrt{F^2-J^2}
\exp\{A_a(\sqrt{F+J}+\sqrt{F-J})\}.
\tag{10}
\]

Multiplication by \(d\omega_J\) cancels the square-root factor in this bound, so its normalization is consistent with the physical row measure. For a simpler uniform pointwise estimate, (9) and \(\pi>3\) imply

\[
\boxed{q^{(1)}_{a,J}(F)>
\frac9{50}e^{2907a/1000}>
\frac18e^{29a/10}\qquad(b-1\le F\le b).}
\tag{11}
\]

Finally \(d\omega_J\ge dF/b\) on the strip and \(P(F)\ge P(b)\). Nonnegativity of the denominator-one numerator on the rest of the source therefore yields

\[
\int_{|J|}^{b}P(F)q^{(1)}_{a,J}(F)\,d\omega_J
>\frac{P(b)}{8b}e^{29a/10}.
\tag{12}
\]

## Root-cone positivity and optimizer

Combining (7) and (12) proves the uniform finite bound

\[
\boxed{
\Lambda_J(P)>P(b)\Xi_a^{\rm row}>0,\qquad
\Xi_a^{\rm row}:=\frac{e^{29a/10}}{8b}
-512ab e^{21a/10}.
}
\tag{13}
\]

Indeed \(\Xi_a^{\rm row}>0\) is equivalent to

\[
e^{4a/5}>4096ab^2=\frac{1024}{25}a^3.
\]

The ratio \(e^{4a/5}/a^3\) increases for \(a\ge100\). At 100, \(e^{80}>2^{80}>40960000=(1024/25)100^3\). All constants are independent of J, k and the chosen shell roots. This proves the requested cone through degree \(L+1\), including repeated roots and shell endpoints.

The ordinary degree-L row problem has weight \(H_{a,J}(F)/\sqrt{F^2-J^2}\), which is continuous and strictly positive on the closed shell. Its attained dual polynomial maximizes \(\Lambda_J(p)\) under unit weighted \(L^1\) norm. The finite cone criterion in [weighted optimizer](../output/weighted-optimizer.md), equation (5), now applies.

For clarity, if its reduced sign polynomial is \(\varepsilon P_d\), cone positivity forces the leftmost sign \(\varepsilon=+1\). If \(d<L\), then \((l_J-F)P_d\) is an allowed degree-\(d+1\) test with positive source functional, while the saturated output pairs with it as a strictly negative integral. This contradiction forces \(d=L\). Therefore the ordinary optimizer has

\[
\boxed{
L\text{ simple interior roots, positive leftmost sign,
unique normalized dual polynomial and unique saturated output.}
}
\tag{14}
\]

Its exact alternating moment equations and nonsingular Jacobian are those of the cited optimizer theorem, with the actual row functional (2) and the physical row weight above. No optimizer root has been evaluated here. The result does not extend the sign assertion to the outer source rows \(2a/25<|J|\le a/10\), to an augmented nonpolynomial test space, or to the total profile after further corrections.

## Review

An independent reviewer first checked the complete nonzero-row leading factor, joint remainder phase, physical measures and finite constants, then read equations (1)–(14) and the cited optimizer criterion in full. Both checks passed without mathematical corrections. The root reviewer performed a separate full read and independently recomputed the four-sinh factor, opening margin, exponents, cone bound and full-root implication; that review also passed. The first paragraph was clarified to distinguish the degree-\(L+1\) cone from the optimizer's exactly L roots.

Nine exact Fraction comparisons verified the displayed arithmetic. Equation numbering, local links, control characters and trailing whitespace passed. The work note is frozen; no canonical file, source integral, optimizer coefficient or subsequent corrected profile has been changed or evaluated.
