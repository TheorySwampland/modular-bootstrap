# Independent review of the moving-window countermodel

Date: 2026-09-29. Reviewer: independent subagent of the window-capacity task. The reviewer read the unit's full [entry](../../../ENTRY.md), [problem](../../../input/problem.md), every formula in [the proof](PROOF.md), and the relevant mathematical expressions in the saved BOSW Appendix C. This review concerns the explicit necessary-condition countermodel; it establishes no modular spectrum.

The construction and its stated separation of scales pass independent review. Positive integer multiplicities, integer spin, local finiteness, uncensored support, convergence at every positive temperature, an arbitrarily small tail cap, an exact prescribed gap, and the exact first self-dual derivative identity can all coexist with the moving-window discrepancy. The proof keeps full modular invariance outside the conclusion.

## Algebra and summability

The packet energies are

\[
E_J^-=J+w_J,\qquad E_J^+=J+4w_J,
\qquad E_J^+-E_J^-=3w_J.
\]

The twist displacement is \(3w_J/2\), so the fixed-spin Laplace difference is bounded by

\[
\frac{3s}{2}n_Jw_J
\le\frac{3s}{16\pi^2}e^{-(2-\gamma)\pi\sqrt{AJ}}.
\]

This verifies the normalization and constant in (13). Differentiating \(e^{-sy}\) gives \((-y)^ke^{-sy}\), immediately proving (14), with constant \((2^{-k}+2^k)/(8\pi^2)^k\). For \(1<\gamma<2\), every displayed error decays absolutely at fixed inverse twist temperature, while

\[
\frac{\lfloor e^{\gamma\pi\sqrt{AJ}}\rfloor}
{e^{\pi\sqrt{AJ}}}\longrightarrow\infty.
\]

The floor changes none of these conclusions. Both packet positions tend to zero, so every fixed positive cumulative cutoff eventually contains both packets with identical multiplicity. Their moving cutoff \(w_J\) contains precisely the first packet. The background lies outside that moving window for sufficiently large \(J\), lies inside the stated broad window eventually, and has logarithmic count \(4\pi\sqrt{AJ}+o(1)\). This establishes the claimed exponential rate without claiming the full coefficient of a modular Cardy formula.

The explicit threshold \(J\ge64\pi^2A/t^2\) implies \(4\pi\sqrt{AJ}\le tJ/2\). All convergence and moment-tail claims therefore follow from geometric summability, including the reflected towers. Finitely many scalar additions preserve them.

## Angular control

Each spin orientation contributes at most \(3\beta n_Jw_Je^{-\beta J}\) to the thermal-transform difference. The reflected pair gives the factor \(3\beta/(4\pi^2)\) in (16). Any fixed number of angular derivatives multiplies by a power of \(J\). For a thermal derivative of order \(p\), the energy mean-value theorem bounds the displaced atom by

\[
3w_J\bigl[p(J+4w_J)^{p-1}
+\beta(J+4w_J)^p\bigr]e^{-\beta J}
\]

times its multiplicity, with the first term omitted at \(p=0\). This proves the asserted uniform mixed-derivative convergence on compact positive-temperature intervals. No unproved exchange of an unsummable derivative series is needed.

The cap bound (17) follows from \(|J|\le E\) and the exact maximum of \(E^re^{-\delta E}\) over \(E\ge0\). More generally, for \(\delta=\operatorname{Re}\beta-|\operatorname{Im}\theta|-\beta_0>0\),

\[
|\partial_\beta^p\partial_\theta^qP|
\le M\sup_{E\ge0}E^{p+q}e^{-\delta E}
\le M\frac{(p+q)!}{\delta^{p+q}}.
\]

These bounds concern domains colder than the cap temperature; the cap alone does not give corresponding bounds at arbitrary hotter temperatures. Nor does smoothness in the angular variable control twist concentration within a fixed spin sector.

The additional fixed-twist-temperature boundary assertion also passes. For the oriented difference

\[
D(u,s,\theta)=\sum_{\substack{J\ge J_0\\J\text{ odd}}}
e^{-uJ+i\theta J}\bigl(L_J^-(s)-L_J^+(s)\bigr),
\]

every fixed \(u\)- or \(\theta\)-derivative adds a polynomial in \(J\), and each fixed \(s\)-derivative satisfies (13) or (14). Since

\[
\sum_{J\ge1}J^r e^{-c\sqrt J}<\infty
\qquad(c>0),
\]

the difference and every finite mixed derivative converge uniformly for \(u\ge0\), bounded \(s\ge0\), and real \(\theta\). Their tails vanish as \(J_0\to\infty\), including at rational angles. This is a statement about the convergent difference series at \(u=0\); the individual positive background sums diverge there. It provides no uniform control when \(s\) grows exponentially with \(\sqrt J\).

The distinction between this smooth boundary behavior and analyticity is substantive. Fix \(s>0\), and set \(d=(2-\gamma)\pi\sqrt A>0\). The exact packet difference has asymptotic

\[
a_J(s):=L_J^-(s)-L_J^+(s)
\sim\frac{3s}{16\pi^2}e^{-d\sqrt J}
\]

on odd spins. At \(\theta=0\) or \(\theta=\pi\), all the odd-spin phases agree, giving

\[
|\partial_u^rD(0,s,\theta)|
=\sum_{J\text{ odd}}J^ra_J(s).
\]

Choose an odd integer \(J_r=(2r/d)^2+O(1)\). Its single positive summand and \(r!\le r^r\) imply

\[
\left(\frac{|\partial_u^rD(0,s,\theta)|}{r!}\right)^{1/r}
\ge\left(\frac{4e^{-2}}{d^2}+o(1)\right)r
\longrightarrow\infty.
\]

The boundary function is therefore smooth with zero Taylor radius at these two angles; it has no analytic extension across \(u=0\). This verification uses fixed \(s>0\); at \(s=0\) the difference vanishes identically.

## Exact first derivative and gap

For \(q(E)=(\beta_0E-1/2)e^{-\beta_0E}\),

\[
q'(E)=\beta_0(3/2-\beta_0E)e^{-\beta_0E}.
\]

Thus \(q\) decreases strictly to zero for \(E>3/(2\beta_0)\). The common integer \(N\) and the uniquely tuned scalar energies in (19) exist by the intermediate value theorem. Their masses satisfy (20) directly; no continuous multiplicity has been used. The gap scalar remains the least-energy primary because both compensators and the tower lie strictly above \(b\).

The vacuum constant (21) equals

\[
\left(\beta_0a+\frac12\right)e^{\beta_0a}
(1-e^{-\beta_0})^2
+2\beta_0e^{\beta_0(a-1)}(1-e^{-\beta_0}),
\]

which is the derivative of the reduced vacuum contribution with its square-root temperature factor at the self-dual point. Hence the scalar tuning imposes the actual first diagonal modular derivative relation, rather than merely a proportional surrogate. The implied cap has strict slack whenever \(B>q(b)\), exactly as stated. Choosing fixed \(L,N\) before sending \(J_0\) to infinity makes both compensators approach the same finite energy; all compact-transform closeness statements survive.

The weighted capacity bound (7) uses nonnegativity of every summand in the first-derivative budget. It therefore retains the immediately preceding hypothesis \(E_\alpha\ge b>1/(2\beta_0)\). The formula is not valid from the moment identity alone when negative low-energy summands are allowed.

## Moving-temperature variant

The separately proposed variant \(y_J^-=e^{-J}\), \(y_J^+=2w_J\) also passes. Enlarge \(J_0\) so that \(e^{-J}<w_J/2\) for every retained spin. Its fixed-temperature difference obeys

\[
0\le L_J^-(s)-L_J^+(s)
\le2s n_Jw_J
\le\frac{s}{4\pi^2}e^{-(2-\gamma)\pi\sqrt{AJ}}.
\]

The previous positive-order derivative bounds remain valid. All cap, local-finiteness, gap and first-moment arguments apply unchanged because the revised energy remains greater than \(J\).

For independent temperatures define

\[
\mathcal P(u,v)=\sum_\alpha d_\alpha
e^{-u(h_\alpha-A)-v(\bar h_\alpha-A)}.
\]

Fix \(\lambda>0\), put \(v=e^{\lambda/u}\), and let \(c_\gamma=\gamma^2\pi^2A/4\). An odd integer \(J(u)=c_\gamma/u^2+O(1)\) contributes to the inside spectrum a term whose logarithm is

\[
-uJ(u)+\log n_{J(u)}
-(u+e^{\lambda/u})e^{-J(u)}
=\frac{c_\gamma}{u}+o(1/u).
\]

Indeed, \(\log n_{J(u)}=2c_\gamma/u+O(u)+o(1)\), while the last suppressed-twist term tends to zero. Positivity therefore proves

\[
\mathcal P^-(u,e^{\lambda/u})
\ge\exp\left[\frac{c_\gamma+o(1)}{u}\right].
\]

The conclusion is a lower bound on a nonmodular positive primary sum. It supplies no estimate for the actual remainder of a modularly transformed partition function.

A stronger optional comparison is available if \(\lambda>2\gamma\pi^2A\). Choose

\[
\gamma\pi\sqrt A<r_0<\frac{\lambda}{2\pi\sqrt A}.
\]

For the outside packet, split the positive-spin sum at \(J=r_0^2/u^2\). Below this point, the twist factor contributes at most

\[
\exp\left[-\frac1{4\pi^2}
e^{(\lambda-2\pi\sqrt A r_0)/u}\right],
\]

which dominates the at-most \(O(u^{-2})e^{\gamma\pi\sqrt A r_0/u}\) remaining sum. Above it,

\[
-uJ+\gamma\pi\sqrt{AJ}
\le-\left(1-\frac{\gamma\pi\sqrt A}{r_0}\right)uJ,
\]

so the tail is \(O(u^{-1})\exp[-(r_0^2-\gamma\pi\sqrt A r_0)/u]\). The common background is negligible as well: split at \(J=e^{\lambda/u}\); below it use the twist suppression \(e^{-e^{\lambda/(2u)}}\) and

\[
\sum_Jm_Je^{-uJ}
\le\frac{e^{8\pi^2A/u}}{1-e^{-u/2}},
\]

while above it \(-uJ+4\pi\sqrt{AJ}\le-uJ/2\) for small \(u\). The reflected negative-spin tower is bounded by a convergent thermal tail with temperature \(v\), and the finitely many gap and compensating scalars are suppressed by \(e^{-vb/2}\). Thus the whole outside primary sum is exponentially small on this path, while the inside sum has the preceding exponentially large lower bound. These are still two nonmodular spectra satisfying the listed necessary conditions.

The reviewer subsequently read every formula in the persisted [moving-temperature note](moving-temperature.md), as well as the negative-vacuum derivation in the [parity note](../parity/REPORT.md#negative-transformed-vacuum). Its filtered specialization passes as written. With \(\gamma=3/2\), \(k=A\pi^2\), and \(\sigma=9k/16\), the single atom has logarithm \(\sigma/u+o(1)\), so its unfiltered contribution is indeed \((1+o(1))e^{\sigma/u}\), rather than merely equality at logarithmic scale. Multiplying by \(J(u)^2-1=(\sigma^2+o(1))u^{-4}\) proves the exact leading coefficient of the filtered lower bound.

The outside-tail proof correctly includes the filter's additional \(J^2\). Its geometric moment has order \(O(u^{-5})e^{-\alpha r_0^2/u}\); below the split the total polynomial factor is only \(O(u^{-6})\), negligible compared with the displayed double-exponential suppression. The background estimate keeps the factor \(v^2\), which is still negligible against \(e^{-\sqrt v}\). Reflected negative spins vanish by \(e^{-vJ}\), and the scalar additions have zero filtered weight. Consequently the claimed outside limit is valid for \(\lambda>3k\).

Finally, the transformed cusp-vacuum term has leading magnitude \(N_{A,\lambda}=\pi k^2u^{-9/2}e^{(k-\lambda/2)/u}\): two independent \(u\)-derivatives supply \(k^2/u^4\) to its leading \(\pi u^{-1/2}v^{-1/2}e^{k/u}\) term. Dividing the inside lower bound by this magnitude produces the stated factor \(u^{1/2}\) and exponent \(\sigma-k+\lambda/2\). For \(\lambda>3k\), this exponent is strictly greater than \(17k/16>0\), so the ratio diverges. The outside assertion is convergence to zero; no claim that it is \(o(N_{A,\lambda})\) has been established or used.

## Scope

Exact Laplace data for all positive inverse temperatures still determine the spectral measure uniquely. The examples have different transforms; their difference becomes exponentially small in the large-spin limit. Likewise, the broad-window statement preserves the stated logarithmic Cardy rate, not every modular asymptotic coefficient. These distinctions are explicit in the proof and are essential.

The examples refute an inference from the listed necessary conditions to the exponentially narrow BOSW control. They do not refute the proposed modular twist bound, supply a modular correction, or change the unit's established interval bound. Any sufficient error target for a negative-window argument must be small compared with the magnitude of the actual integrated negative vacuum signal, including its polynomial prefactor, rather than merely its logarithmic exponential rate.
