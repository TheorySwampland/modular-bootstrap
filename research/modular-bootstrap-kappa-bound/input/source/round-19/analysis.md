# Conjecture D, next research round: boundary-localized repairs and a square-root short-cell degree

Date: 19 September 2026. Research identifier: round 19 (the no-Theta/half-open comparison between rounds 18 and 19 is kept as a separate input).
Repository HEAD checked: `67b6f5bd1149bdbed1b7e11facae7907c9073142`.

## 0. Result, non-result, and precise scope

**This round does not increase the feasible kappa or the golden-ratio open endpoint.** The inherited conditional record remains

\[
 \kappa_{\rm explicit}=0.090169943749,\qquad
 \sup\kappa_{\rm attainable}\ge(5\sqrt5-11)/2.
\]

It does establish a more efficient conditional tail construction for the **no-6Theta, half-open-cell variant**. Keep the delayed, constant-action gap opening and its exact first scalar. For every subsequent short cell, change the repair domain to a **rectangular energy band** with cutoff \(B=L+2\), using the common-energy all-spin anchor of round 10. Then, under the analytic premises recorded below, a sufficient moment degree is

\[
 \boxed{k(L)=\left\lceil6\sqrt{a(L+2)}\right\rceil,}
 \tag{0.1}
\]

rather than \(\lceil64(a+L)\rceil\). For \(a,L\ge10^6\), the full per-row exterior error obeys

\[
 \boxed{\sup_{e>B,\ |j|\le e}
 \frac{|r_B[\nu]_j(e)|}{H_{a,j}(e)}
 <e^{-0.43\sqrt{a(L+2)}}
 <\frac1{64}(L+2)^{-4}.}
 \tag{0.2}
\]

This is a statement about moment-cancelled residuals of the current signed continuum, including their inserted atoms, not about a finite grid. The critical comparison is unchanged:

\[
 H_{a,j}(e)=\frac{\varepsilon}{(a+e+1)^{10}}
 e^{2\pi\sqrt a(\sqrt{e+j}+\sqrt{e-j})},
 \qquad \varepsilon=(2^{20}66^6)^{-1}.
 \tag{0.3}
\]

The main new analytical ingredient is a bound on the **complete exterior column for complex inputs in a fixed-width neighborhood of the upper cutoff**. Its cost is \(\exp(40\sqrt B)\) times a fixed polynomial, not \(\exp(cB)\). A complex-input proof is necessary to retain the moment factor \(2^{-k}\); a real-input estimate alone would not justify it.

At the inherited finite tuple \(a_0=10^{16}\), \(b_0=901699437490000\), the first-cell degree changes from

\[
 697708763999360000\quad\hbox{to}\quad
 \boxed{18016986359999298},
\]

an approximately 38.725-fold reduction. The number of nodes, their multiplicities, and actual numerical run time are **not** computed or bounded by this degree ratio.

The gap opening itself is not made cheaper by this theorem. Its source is far inside its protecting boundary, whereas the new estimate applies near that boundary. No larger kappa, full inverse improvement, exact nodes, or repository modification is claimed.

## 1. Sources and substantive analytic premises

The no-Theta/half-open comparison establishes the initialization

\[
 F_0=F_{\rm MWK}+6\mathcal A_{\Omega_{B_g}}
 +\mathcal D_{\Omega_{B_g}}
 \left[-\mathbf1_{0<E\le b}q^{\rm vac}d\omega+\delta_{(b,0)}\right],
 \qquad B_g>b,
 \tag{1.1}
\]

where

\[
 \Omega_{B_g}=\{\sqrt{E+J}+\sqrt{E-J}\le2\sqrt{B_g}\}.
\]

It supplies an invariant \(|q_0-q^{(1)}|\le H/2\) above b and a separate scalar unit at b. The complete six-anchor output is already included in that bound. It is added only once.

Inputs retained in this package:

* The preceding no-Theta/half-open comparison ZIP, unchanged.
* Round 10's analysis and the script/arithmetic/certificate needed for its selected numerical replay. This is the **rectangular** common-strip operator, not the shaped operator introduced in round 11.
* Round 13's analysis and selected numerical-replay files. Its critical positive-background and weighted-moment proof are the tail-positivity input.

The live repository was read at the HEAD above, specifically `research/conjecture-d/kappa-zero-2026-09-16/half-open-cells.md`. Its lemma H.1 and compact selector H11--H14 are used. The exact initial formula and source versions are recorded in the preserved comparison.

The nontrivial operator premises are the canonical continued cosine/Kloosterman kernel, symmetry, its uniform arithmetic bounds, positive compression on finite bands, the quantitative rectangular inverse and scalar normalization, and the exact complete modular-repair identities. They are inherited, not independently re-established here. The new proof below explicitly states which quantitative round-10 inequalities it needs.

Write \(\mathcal R=Q+12g\otimes g\), \(g_j(e)=\mathbf1_{j=0}\sqrt e\). The Hilbert weights are \(d\omega_0=de/e\) and \(d\omega_j=de/\sqrt{e^2-j^2}\). Scalar threshold atoms are separate from this space. A complex evaluation point is **not** treated as a measure or a Hilbert vector.

External elementary reference: NIST DLMF 18.5.1 (https://dlmf.nist.gov/18.5#E1), the Chebyshev identity, checked on 19 September 2026. The complex target bound below is derived from this identity and coefficient bounds. In particular it retains an extra polynomial factor that would be missed by importing a real alternating-extrema inequality unchanged.

## 2. Use different protecting domains for two different jobs

For the one gap opening, retain (1.1) and its constant-action region. For each later cell \((L,V]\), \(1/2\le V-L\le1\), set

\[
 \boxed{B=L+2,\qquad \mathcal B_B=\{0<E\le B,\ |J|\le E\}.}
 \tag{2.1}
\]

Use the common-energy all-spin anchor on \([B,MB]\), \(|J|\le B\), with the **fixed** geometry

\[
 H_g=10^8,\quad M=10^{16},\quad \rho_g=101/100,\quad
 N=\lceil n_0B\rceil,\quad n_0=628330000,
 \quad n=N+1\le630000000B.
 \tag{2.2}
\]

The inverse, threshold row and anchor in this section are rectangular objects. They are not restrictions of the shaped inverse.

Every prior cell endpoint is at most \(L+1\) under the least-front schedule; the boundary unit at b is below B as well. Thus (2.1) protects all processed data. A later rectangular cutoff need not contain the old gap repair's entire shaped region or its continuous anchor support. Only already processed data and inserted atoms need protection. Unprocessed continuum may change and is covered by the invariant.

This is a mixed-domain construction and generally a new spectrum. It does not assert that the existing repository selector or effective implementation already uses (0.1).

## 3. A complex target close to the upper cutoff costs only exp(O(sqrt(B)))

### 3.1 Inputs from the rectangular proof

For each \(|J|\le B\), write the threshold row as

\[
 \zeta_B(Bz,J)=A_J(z)+\mathbf1_{J=0}c_J'\sqrt z.
\]

Only \(A_J\) is entire in energy. On the \(\rho_g\)-ellipse over \([1,M]\), round 10 supplies

\[
 \sup|A_J|\le e^{GB},\quad G=6252032,\qquad
 I_B\ge e^{-25.5B}.
 \tag{3.1}
\]

For every \(f\in\mathcal H_B\), \(Q_f=\langle f,P_Bf\rangle\), the analytic part of \((\mathcal Rf)_J(Bz)\) has

\[
 \sup|A_{f,J}|\le e^{G_fB}\sqrt{Q_f},\quad G_f=6252018.
 \tag{3.2}
\]

The high-interval observations in the coordinate \(E=Bs^2\), \(1\le s\le H_g\), obey

\[
 \Delta_J(\zeta)\le10^4\sqrt{I_B},\qquad
 \Delta_J(\mathcal Rf)\le5\cdot10^{32}B^{3/2}\sqrt{Q_f}.
 \tag{3.3}
\]

These hold because the common strips contain every relevant input spin; positive compression supplies the second observation. All statements are uniform in J. They retain the scalar endpoint factors and the exceptional scalar square root.

### 3.2 Complex Chebyshev control, not a formal replacement of a real target

Let

\[
 \mathcal U_B=\{z:|z-1|\le4/B\},\qquad B\ge10^6.
\]

Under the affine map from \([1,M]\) to \([-1,1]\), put

\[
 w=\sqrt{\frac{1-z}{M-1}}.
\]

The Chebyshev identity gives

\[
 |T_l((2z-M-1)/(M-1))|
 \le e^{2l|\operatorname{arsinh}w|}
 \le e^{3l|w|}.
\]

For the last inequality integrate \((1+w^2)^{-1/2}\) on a straight segment; here \(|w|<1/10\). Therefore, throughout \(\mathcal U_B\),

\[
 |T_l|\le a_B^l,\qquad
 a_B=\exp\left(\frac6{\sqrt{B(M-1)}}\right).
 \tag{3.4}
\]

At this domain, \(a_B\le A_0=(H_g+1)/(H_g-1)<\rho_g\). Also

\[
 a_B^N\le e^{40\sqrt B}.
 \tag{3.5}
\]

The checked unrounded coefficient is \(6n_0/\sqrt{M-1}=37.6998\ldots<40\). Both comparisons persist for all larger B.

For a degree-N polynomial r, its Chebyshev coefficients have modulus at most twice its real-interval supremum. Thus the complex target bound is

\[
 \sup_{\mathcal U_B}|r|\le2(N+1)a_B^N\|r\|_{[1,M]}.
 \tag{3.6}
\]

The factor \(2(N+1)\) is retained. The real Chebyshev extremal inequality alone would not have proved (3.6) on a complex target.

### 3.3 Scalar reconstruction remains legitimate near z=1

Approximate the entire part of \(F=A+c\sqrt z\) by an energy polynomial \(p_N\). Put

\[
 q_N(s)=p_N(s^2)+cs,\qquad r_N(z)=(2z\partial_z-1)p_N(z).
\]

Then \((s\partial_s-1)q_N=r_N(s^2)\) and, with a straight path inside \(\mathcal U_B\),

\[
 \boxed{p_N(z)+c\sqrt z=\sqrt z\,q_N(1)
 +\frac{\sqrt z}{2}\int_1^z r_N(v)v^{-3/2}\,dv.}
 \tag{3.7}
\]

Equivalently the integral is written with a minus sign and limits z to 1. This follows by integrating \((F/\sqrt z)'=r_N/(2z^{3/2})\) for the full approximant \(F=p_N+c\sqrt z\).

The disk lies in \(\Re z>1/2\); the scalar branch and integration path do not approach zero. The integral's absolute coefficient is below \(12/B<1\). On \([1,H_g]\), the inherited Legendre and derivative bounds give

\[
 \|q_N\|_\infty\le n\|q_N\|_2,\qquad
 \|r_N\|_{[1,M]}\le(H_g+1)n^4\|q_N\|_2,
\]

and the observation approximation error is at most \(2\cdot10^6\mathcal M\rho_g^{-N}\). With (3.6) and the analytic target tail, a convenient common bound is

\[
 \boxed{\sup_{\mathcal U_B}|F|\le
 10^9n^5a_B^N\Delta+
 10^{16}n^5\mathcal M(a_B/\rho_g)^N.}
 \tag{3.8}
\]

The extra power of n relative to the real-target proof has been included.

### 3.4 Normalize only after controlling the complete remainder

The two linear tail rates are

\[
 n_0\log\rho_g-G-12.75>46,
 \qquad n_0\log\rho_g-G_f>73.
\]

Even after \(\exp(40\sqrt B)\) and all \(n^5\) factors, the respective remainders are below one for \(B\ge10^6\) and decrease thereafter. Using (3.3), the coefficient comparisons yield

\[
 \boxed{\sup_{z\in\mathcal U_B,\ |J|\le B}
 \frac{|\zeta_B(Bz,J)|}{\sqrt{I_B}}
 \le10^{60}B^5e^{40\sqrt B},}
 \tag{3.9}
\]

\[
 \boxed{|(\mathcal Rf)_J(Bz)|
 \le10^{90}B^7e^{40\sqrt B}\sqrt{Q_f}.}
 \tag{3.10}
\]

These are genuinely complex-input estimates derived from the analytic kernel and real observation norm. They are not the analytic continuation of an inequality asserted only on the real axis.

## 4. The complete exterior column and its moment cancellation

### 4.1 Define analytic columns without inventing complex measures

For a complex input energy Z with \(|Z-B|\le4\), define only the analytic low column

\[
 h_Z(e,j)=\mathcal R_{jJ}(e,Z)|_{e\le B},\qquad
 f_Z=P_B^{-1}h_Z.
\]

The scalar output factor makes \(h_Z\) a genuine Hilbert vector and ordinary finite column measure. No symbol \(\delta_Z\) is interpreted as a Borel measure at complex energy.

With \(Q_Z=\langle f_Z,P_Bf_Z\rangle\), symmetry and absolute integration imply

\[
 Q_Z=\overline{(\mathcal Rf_Z)_J(\overline Z)}.
\]

Equation (3.10), with \(Q_Z=0\) handled separately, gives

\[
 \sqrt{Q_Z}\le10^{90}B^7e^{40\sqrt B}.
 \tag{4.1}
\]

Use round 10's exterior energy estimate and anchor estimates:

\[
 |(\mathcal Rf)_j(e)|\le10^8B(e+2)^2\sqrt{Q_f},
\]
\[
 |(\mathcal R\theta_B)_j(e)|\le10^{65}B^4(e+2)^2I_B^{-1/2},
 \qquad |\psi_B^{\rm num}|\le10^{14}BI_B^{-1/2}.
 \tag{4.2}
\]

These are full-space, pointwise premises; they include the separate L2-to-pointwise arguments. We do not replace them by a matrix residual.

The analytic exterior column is

\[
 \mathcal K_B(e,j;Z,J)=\mathcal R_{jJ}(e,Z)
 -(\mathcal Rf_Z)_j(e)
 -\zeta_B(Z,J)[(\mathcal R\theta_B)_j(e)+\psi_{B,j}^{\rm num}(e)].
 \tag{4.3}
\]

At a real physical low input it equals the complete exterior of the ordinary atomic repair. The last bracket retains **both** the induced and direct anchor outputs. It is holomorphic in Z in the disk under consideration.

### 4.2 The entire short-cell xi ellipse lies in that disk

Let \(m=|J|\le L\), \(s=\sqrt{L-m}\), \(t=\sqrt{V-m}\), and \(d=t-s\). On the parameter-2 Bernstein ellipse over \([s,t]\),

\[
 |\xi-s|\le9d/8,\qquad |\Im\xi|\le3d/8,
 \qquad 2sd+d^2=V-L\le1.
\]

Therefore

\[
 |(m+\xi^2)-L|\le\frac{81}{64},\qquad
 |(m+\xi^2)-B|\le\frac{209}{64}<4.
 \tag{4.4}
\]

This is uniform at \(m=L\), where the cell opens at a spin edge. The raw kernel's two input chiral square roots have imaginary parts bounded by \(|\Im\xi|\); for the other square root this follows from
\(|\Im\sqrt{\xi^2+2m}|\le|\Im\xi|\). Consequently its growth at a physical output e is at most \(e^{(3\pi/2)\sqrt e}<e^{5\sqrt e}\). Keeping the continued central term separate and the intact normally convergent bracket gives the conservative bound

\[
 |\mathcal R_{jJ}(e,m+\xi^2)|
 \le10^{10}B^2(e+2)^2e^{5\sqrt e}.
 \tag{4.5}
\]

For an explicit prefactor check, the squared-argument bound is at most \(48\pi^2Be\) on this ellipse, and the intact denominator sum is bounded by \(16\sqrt3\pi\sqrt{Be}\) times the displayed exponential. The separate central term is at most \(2C_Z(1+\log B)\sqrt{Be}\), while the scalar rank term is at most \(12\sqrt{2Be}\). Their sum is less than \((2C_Z+200)B^2(e+2)^2e^{5\sqrt e}\), which proves the stated loose coefficient.

Equations (3.9), (4.1)--(4.5) now imply

\[
 \boxed{\sup_{\xi\in\mathcal E_2}
 |\mathcal K_B(e,j;m+\xi^2,J)|
 \le10^{140}B^{12}(e+2)^2
 [e^{40\sqrt B}+e^{5\sqrt e}].}
 \tag{4.6}
\]

The three completed-term coefficients before rounding are bounded by \(10^{98}B^8\), \(10^{125}B^9\), and \(10^{74}B^6\). All fit inside the announced coefficient; the raw term is included as well.

### 4.3 Cancel moments of the full exterior column, not just the raw kernel

For the actual cell residual \(\nu=Q-\mu_{\rm cell}\), assume its xi moments vanish through degree k. Approximate the **complete** analytic column (4.3) by its degree-k Chebyshev truncation on the original xi cell. Its polynomial integral against nu is zero. Hence

\[
 \boxed{|r_B[\nu]_j(e)|\le
 2\cdot10^{140}B^{12}(e+2)^2\|\nu\|_{\rm TV}2^{-k}
 [e^{40\sqrt B}+e^{5\sqrt e}].}
 \tag{4.7}
\]

This step avoids paying a generic \(e^{cB}\) estimate on the low residual generated by moment cancellation. The actual inverse and threshold are already part of the analytic column.

The residual is supported in the original closed hull, even if the **nodes** were selected in a smaller half-open/interior interval. No inverse power of the node-to-endpoint separation enters (4.7).

## 5. A uniform square-root moment budget

The invariant and (0.3) imply \(|q|\le q^{(1)}+H\le3e^{4\pi\sqrt{aE}}\). For a single width-at-most-one cell,

\[
 \int_L^{L+1}d\omega_J\le2/\sqrt L,
 \qquad \|\nu\|_{\rm TV}\le2\|\mu_{\rm cell}\|_{\rm TV}
 \le12L^{-1/2}e^{4\pi\sqrt{a(L+1)}}.
 \tag{5.1}
\]

Existing atoms, especially the prescribed scalar at b, are not included in \(\mu_{\rm cell}\). The positive replacement has exactly the signed cell mass, so its variation is at most the source variation.

Set

\[
 X=\sqrt{aB},\quad R=a+B+1,\quad
 \gamma=4\pi-2\sqrt2\pi=3.6806\ldots.
\]

For every exterior spin, \(\mathcal S(e,j)\ge\sqrt{2e}\). The polynomial expressions divided by H, including the raw factor \(e^{5\sqrt e}\), decrease for e>=B if

\[
 (2\pi\sqrt{2a}-5)\sqrt B>24,
\]

which holds for \(a,B\ge10^6\). Taking the exterior maximum in (4.7), using (5.1) and \(L+1<B\), gives

\[
 \boxed{\mathcal E_{\rm cell}\le
 \frac{192\cdot10^{140}}{\varepsilon}R^{24}
 \exp\{\gamma X+40\sqrt B\}\,2^{-k}.}
 \tag{5.2}
\]

No row-count factor has been omitted: (5.2) is the budget for **one** processed row. Paired even updates count both row budgets.

For (0.1), \(k\log2\ge6X\log2\), and

\[
 6\log2-\gamma-40/\sqrt a
 \ge6\log2-\gamma-0.04
 >0.4382783.
\]

Moreover \(R\le3aB\), and for \(a,B\ge10^6\),

\[
 \log(192\cdot10^{140}/\varepsilon)+24\log R<X/500.
 \tag{5.3}
\]

To prove (5.3) uniformly, divide its upper bound using \(3aB\) by \(\sqrt{aB}\). Its derivative in each variable is negative once the numerator exceeds 48, which is already true at the domain endpoint. Its maximum there is explicitly checked below 1/500. Thus (0.2) follows, with the safe exponent 0.43. The shell-budget comparison likewise increases in a and B and is checked at their lower endpoints.

A more precise adaptive bound follows directly from (5.2), but (0.1) is a convenient simple choice. As \(a\to\infty\), its leading required coefficient according to this estimate approaches \(\gamma/\log2\) in front of \(\sqrt{aL}\), plus a fixed \(40/\log2\) coefficient in front of \(\sqrt L\) and logarithmic terms. No optimal-degree theorem is asserted.

## 6. Positive signed moments, exact integer mass, and half-open nodes

The critical positivity proof from round 13 uses only the cap

\[
 n=k+1\le66(a+L+1),
\]

not the equality \(k=\lceil64(a+L)\rceil\). The new degree satisfies this cap because \(n\le6\sqrt{a(L+2)}+2\le3(a+L+2)+2=3(a+L)+8\le66(a+L+1)\). Its weighted positive moment inequality therefore still holds for every nonnegative degree-k polynomial, including a spin-opening cell.

The inherited variation reserve lower bound is

\[
 \beta_{a,L}\ge
 \frac{\varepsilon e^{2\pi\sqrt a\mathcal S(L,j)}}
 {8\,66^4(L+1)(a+L+1)^{14}}.
 \tag{6.1}
\]

It exceeds k+1/2 throughout \(a,L\ge10^6\). Check the stronger sufficient condition

\[
 2\pi\sqrt{2aL}>
 \log(8\,66^5/\varepsilon)+\log(L+1)+15\log(a+L+1)
\]

at the two lower endpoints. Its two partial derivatives are positive there and throughout the domain. The same reasoning verifies positive movable endpoint density and a mass increase exceeding one on the final half interval. This is not a grid calculation.

Choose the exact integer-mass endpoint rule. Apply the repository's inward-support lemma with

\[
 \eta=\frac1{64M_{\rm cell}(k+1)^3}.
\]

Its reserve loss is exactly 1/16; the remaining reserve is at least 15/16>1/2. Thus exactly the required integer mass is placed at nodes in \((L,V]\), with the full signed cell moments through the **new** k matched. The source is not truncated to the smaller node interval.

The method of mass selection is retained, not the mass values of a different history. The lower degree and different rectangular repairs generally change later continua, endpoints, and spectra. Exact real ceilings and actual quadrature nodes remain unevaluated.

## 7. Infinite construction and exact first scalar

Use the no-Theta initialization (1.1). Keep all existing atoms separate. All row fronts initially equal \(\max(b,|J|)\); process a least front, with the same fixed tie convention. Each selected front advances by at least 1/2. Rectangular \(B=L+2\) protects all earlier processed endpoints. There is no need to protect the unprocessed part of a previous anchor.

The per-row sum of (0.2) has the same bound 9/128 as in prior rounds: at most three cells per row per unit front interval, and only polynomially many rows. Thus

\[
 1/2+9/128<1
\]

closes the continuum error invariant. Critical positivity and the half-open selector justify the next step for every allowed history. Local stabilization follows because a bounded energy region contains finitely many spins and cells. Source and full exterior changes remain thermally summable, hence complete modular functions converge on compact subsets. No bare, incomplete Poincare terms are summed independently.

The boundary unit is untouched. All later nodes satisfy E>L>=b. Therefore

\[
 \boxed{\widehat E_1=b,\quad d_{b,0}=1,\quad
 \widehat E>b\text{ for all other nonvacuum primaries},\quad
 \Delta_1=a+b.}
 \tag{7.1}
\]

There is still no lattice term \(6\Theta\) in the partition function. The kernel's \(12g\otimes g\) correction is not removed. Each later repair has zero threshold change; no extra copies of the six initial anchors are added.

## 8. Numerical fixture and what was actually checked

At the previously admitted no-Theta tuple

\[
 a_0=10^{16},\quad \kappa=0.090169943749,
 \quad b_0=901699437490000,
\]

the exact first degree is the least integer k with

\[
 k^2\ge36a_0(b_0+2).
\]

The verifier checks

\[
 k=18016986359999298,
 \qquad k_{\rm old}=697708763999360000.
\]

The logarithm of the complete first-cell relative error from (5.2) is bounded above by approximately \(-1.4361878695102558\times10^{15}\). Its easier uniform bound is \(-0.43\sqrt{a_0(b_0+2)}\). These are analytical upper bounds, not measured repair functions.

The initial gap error is unchanged and remains below \(e^{-21000}\) **conditional on the prior gap proof and no-Theta portability lemma**. It dominates this much smaller tail budget. All conditions persist for larger K at fixed kappa; for any smaller fixed positive kappa in the inherited open range, enlarge the starting K so that a,b>=10^6 and the original gap conditions hold.

The new verifier passes 60 exact rational inequalities/algebraic comparisons at each of 128-bit and 256-bit square-root precision. The round-10 default verifier passes 110 comparisons and round 13 passes 124, both in `--verify` mode against their unchanged certificates. These are selected replays only, recorded in `replay_results.json`; no recursive replay of all historical certificates is claimed. Replaying a numerical certificate is not independent validation of its analytic premises.

## 9. Why this does not yet increase kappa

The new near-boundary lemma requires \(|Z-B|\le4\). In the expensive gap opening, \(E=b=\kappa a\) while \(B_g=\beta a\). At the inherited tuple,

\[
 B_g-b=0.145898033751\,a,
\]

which is macroscopic and vastly exceeds four. Changing the tail repair to a rectangular band does not replace the shaped gap bound. Extending the complex estimate to this distance reproduces a cost proportional to a, not the short-cell \(\sqrt L\) improvement.

Thus the previous gap rate

\[
 4\pi\sqrt\kappa+q\sqrt{\beta(\beta-\kappa)}-4\pi\sqrt\beta
\]

and its golden-ratio sufficient endpoint are unchanged. No generic inverse improvement is asserted; the full even inverse's linear-cutoff obstruction from round 18 is compatible with a much better estimate for sources only O(1) below a protecting boundary.

This round removes a tail-cost inefficiency and supplies a new complex-input complete-column lemma. To increase kappa one still needs a source-specific macroscopic gap-repair upper bound, or a different signed construction. A smaller degree is not such a bound.

## 10. Reproduction and review checklist

```
python -B verify_round19.py
python -B verify_round19.py --verify
python -B verify_round19.py --bits 256 --output verification_256.json
python -B verify_round19.py --bits 256 --output verification_256.json --verify
```

All decisions use exact rational intervals. Pi is enclosed by Machin series, square roots by integer-square-root bounds, logarithms by reduced atanh series with explicit tails. Stored decimal displays do not decide any inequality.

Review especially: using different shaped/rectangular inverses, complex-target reconstruction and its extra polynomial factor, smoothing complex columns before energy duality, retaining the raw term's output-dependent exponential, interpolating the complete column including direct anchors, the current signed source rather than a former selector's source, and both infinite quantifiers (all K, all later fronts).

The work does not calculate cell masses, integer ceilings, nodes, actual spectra, OPE data, or higher-genus consistency. No changes were made to the repository or adopted instance.
