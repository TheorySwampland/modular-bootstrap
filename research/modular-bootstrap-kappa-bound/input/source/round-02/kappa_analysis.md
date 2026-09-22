# A larger certified kappa range for the Conjecture-D construction

Date: 17 September 2026.

## Scope and main result

This note studies the counterexample mechanism in `chimingchang/modular-bootstrap`, not a different CFT construction. It retains the canonical completion, finite-band inverse, threshold anchor, signed integer quadrature, and initial/tail scheduling mechanism. It sharpens their parameter estimates. It does **not** independently prove the underlying canonical-kernel, Gram-positivity, inverse, or anchor theorems, and it does **not** calculate a new spectrum.

All statements below are conditional on the analytic premises already used in the repository's frozen parameter proofs. The new reasoning concerns the estimates and their numerical consequences. In particular, checking numerical inequalities is not a formal verification of the foundational analytic claims.

Let

\[
a=\frac{c-1}{12}=\frac{100K}{31},\qquad b=\kappa a.
\]

Under those premises, the same analytic mechanism admits the following enlarged sufficient range, with fixed auxiliary constants:

\[
0<\kappa<\kappa_{\rm cert},\qquad
\kappa_{\rm cert}=
\frac{1}{64C^2}W_0\!\left(\frac{C}{8}e^{-A}\right)^2,
\]

where

\[
A=4\pi-\left(7-\frac\pi4\right)\sqrt2,
\qquad C=460460+\frac{372000}{64}=466272.5.
\]

Here \(W_0(z)e^{W_0(z)}=z\) for \(z>0\). Numerically,

\[
\kappa_{\rm cert}\simeq 2.16784175365833\times10^{-12}.
\]

For each fixed kappa strictly below this endpoint, all the finite parameter inequalities hold once K is sufficiently large. The exact rational point \(\kappa=2.16\times10^{-12}\), slightly below this analytic endpoint, is also checked by the supplied rational-interval program at the level of its asymptotic coefficient.

A fully finite parameter example is

\[
\boxed{\kappa=2\times10^{-12},\quad K=620000000000,\quad
 a=2000000000000,\quad b=4.}
\]

Its entire numerical parameter chain is verified by `verify_kappa.py`. All those finite inequalities persist at every larger K with this same fixed kappa and auxiliary tuple.

This is an improvement in a **sufficient range**, not a proof that the construction fails above this endpoint. If \(\kappa_*\) is the true supremum attainable by the mechanism after all valid choices and estimates are optimized, the conclusion is

\[
\kappa_*\ge\kappa_{\rm cert},
\]

not \(\kappa_*\le\kappa_{\rm cert}\). No sharp value of \(\kappa_*\) is established here.

## Source files inspected

The sources below were read from the repository's `main` branch. Their numbering is retained for reproducibility.

1. `notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`: the main construction; especially the initial-moment, initial-completion, and kappa-cost estimates. File blob SHA at inspection: `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`.
2. `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/completion-global-constants.md`: equations CG1--CG22, particularly the four separate terms in CG6 and CG15--CG19. File blob SHA at inspection: `111577955fcf268a7d854c50058894b93e9a5ee7`.
3. `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md`: V6, V7, V10, V11 and the initial/tail moment estimates.
4. `research/conjecture-d/exact-levels/2026-09-15-parameter-selection/theory/auxiliary-bounds.md`: A5, A8--A13 and their finite-size and scaling arguments. File blob SHA at inspection: `6f07eb4a753545e5fac1e134ccacc08a42bc7117`.
5. `research/conjecture-d/exact-levels/2026-09-15-parameter-selection/README.md`: the previously selected \(\kappa=1/(100\,2^{48})\), \(R_0=5\), \(R=1024\), \(C_N=31\).

The source files are not modified by this work. The new parameter example is not the previously adopted spectrum; its low-energy levels cannot be inferred from the old instance.

## 1. The literal parameter ceiling is not the optimal kappa

The expanded manuscript imposes

\[
4\pi\eta<7,\quad R_0>3,\quad R\ge16R_0,\quad
\kappa<\frac{\eta^2}{4R}.
\]

Thus every tuple in that literal domain obeys

\[
\kappa<\frac{49}{3072\pi^2}
=0.00161612565054510\ldots.
\]

This strengthens the previously noted \(1/480\) ceiling, but only for that displayed parameter domain. It neither establishes feasibility near the ceiling nor proves an obstruction to improving the mechanism. The error estimates are much more restrictive than this elementary ceiling.

More generally, the manuscript's condition

\[
\log\frac\eta{\sqrt{R\kappa}}>C_0+C_1\sqrt{R\kappa}
\]

has the exact endpoint

\[
\frac{W_0(C_1\eta e^{-C_0})^2}{R C_1^2}
\]

when all constants are fixed. The boxed exponentially small choice in the manuscript is a convenient sufficient replacement for this condition, not its optimum.

## 2. Bound the negative part, not the entire reference mass

Write the continuous reference numerator as

\[
q^{\rm ref}=q^{(1)}+r_{\rm vac}+r_{\rm gap},\qquad q^{(1)}\ge0.
\]

The frozen bounds V6 and V10 imply, for \(e\ge b\ge2\),

\[
(q^{\rm ref})_-\le |r_{\rm vac}|+|r_{\rm gap}|
\le512ae\,e^{2\pi\sqrt{ae}}
+a\sqrt e\,e^{4\pi\sqrt{ab}+372000b}.
\]

Once the reference invariant holds, negative mass in the old rows is confined to \(b<e\le T+1\), where \(T=R_0b\). The weight integrals used in V7 and V11 give

\[
N_-\le a(T+1)^2\left[
1536e^{2\pi\sqrt{a(T+1)}}
+3e^{4\pi\sqrt{ab}+372000b}\right].
\tag{N1}
\]

This replaces the leading exponent \(4\pi\sqrt{a(T+1)}\) in a bound on the entire absolute mass by \(2\pi\sqrt{a(T+1)}\) in the bound actually needed for the negative part.

Fix the prospective envelope, before selecting an individual kappa,

\[
0<\kappa\le\bar\kappa=2.25\times10^{-12}=(1.5\times10^{-6})^2.
\]

Choose \(R_0=4\). Since \(T+1\le4.5b\) for \(b\ge2\),

\[
2\pi\sqrt{4.5}<14,\qquad
4\pi+372000\sqrt{\bar\kappa}=4\pi+0.558<14.
\]

Consequently

\[
N_-\le1539a(T+1)^2e^{14\sqrt{ab}}
\le3304a(T+1)^2e^{14\sqrt{ab}}.
\tag{N2}
\]

Thus the old prefactor can be retained, with \(C_N=14\).

The reference-repair margin is uniform on the same envelope:

\[
7\sqrt{R_0}-4\pi-372000\sqrt{\bar\kappa}
=14-4\pi-0.558>\frac12.
\]

The two reference finite tests A5 therefore remain valid with the same right-hand sides.

## 3. Retain the real signed-moment restriction

Keep \(k=\lfloor\sqrt{aU}\rfloor\), \(U=Rb\), and the original geometry \(R\ge16R_0\). The actual exponential condition in the initial moment estimate is

\[
\frac{C_N}{\sqrt R}+\log6<4.
\tag{M1}
\]

The stronger convenience condition \(C_N/\sqrt R\le1\) is unnecessary. Set

\[
\boxed{R_0=4,\quad R=64,\quad C_N=14.}
\]

Then \(R=16R_0\), while

\[
\frac{14}{8}+\log6<4.
\]

The finite reserve tests A11 apply with 31 replaced by 14. This is a rederivation of their hypothesis from the moment inequality, not an assertion that \(R=64\) meets the old convenience condition.

The remaining fixed constants are unchanged:

\[
\eta=\frac18,\quad\tau_0=\frac1{64},\quad\gamma=\frac\pi4,
\quad K_*=1500000,\quad c_{\rm bud}=\frac1{64}.
\]

## 4. Do not combine the four exterior terms prematurely

The frozen estimate CG6 splits the exterior numerator into raw, inverse, induced-anchor, and direct-anchor terms. Set

\[
\epsilon=\|\nu\|_{\rm TV}\sqrt a\,\rho^{-k}.
\]

CG15--CG19 give the separate bounds

\[
\begin{aligned}
|r_{\rm raw}(e)|&\le128\epsilon\sqrt e\,e^{\gamma\sqrt{ae}},\\
|r_{\rm inv}(e)|&\le\epsilon\sqrt e\,e^{51118B+\gamma\sqrt{aB}},\\
|r_{\rm anch}(e)|&\le\epsilon\sqrt e\,e^{230230B+\gamma\sqrt{aB}},\\
|r_{\rm dir}(e)|&\le\epsilon\sqrt e\,e^{371116B+\gamma\sqrt{aB}},
\qquad \operatorname{supp}r_{\rm dir}\subset[2B,3B].
\end{aligned}
\tag{E1}
\]

Divide by \(H_a(e)=e^{7\sqrt{ae}}\). The function \(\sqrt e\,e^{-\lambda\sqrt e}\) is decreasing on the relevant range. For the first three terms its maximum is at the lower endpoint \(e=B\); for the direct anchor it is at \(e=2B\), not at B. Hence their relative bounds are respectively

\[
\begin{aligned}
128\|\nu\|_{\rm TV}\sqrt{aB}\rho^{-k}e^{-(7-\gamma)\sqrt{aB}},\\
\|\nu\|_{\rm TV}\sqrt{aB}\rho^{-k}e^{51118B-(7-\gamma)\sqrt{aB}},\\
\|\nu\|_{\rm TV}\sqrt{aB}\rho^{-k}e^{230230B-(7-\gamma)\sqrt{aB}},\\
\|\nu\|_{\rm TV}\sqrt{2aB}\rho^{-k}
 e^{371116B+\gamma\sqrt{aB}-7\sqrt{2aB}}.
\end{aligned}
\tag{E2}
\]

This retains both the favorable exponential decay and the separate support of the most expensive direct term. No anchor component is dropped.

## 5. The asymptotic endpoint

Set

\[
\delta=\sqrt{R\kappa},\quad x=a\delta=\sqrt{aU},\quad
\lambda=\log\frac{\eta}{\delta}.
\]

The total initial source variation is bounded, from V11 and the signed-residual estimate, by

\[
\sum_i\|\nu_i\|_{\rm TV}
\le6608aW^2\exp\{4\pi\sqrt{aW}+372000b\},\qquad W=U+1.
\tag{S1}
\]

No extra factor for the number of rows is needed: the source mass bound already sums over rows. Previous initial corrections leave other initial cells unchanged below their common cutoff.

Using \(B=2U+4\) and \(\rho\ge\rho_*=(1/8)\sqrt{a/W}\), the four logarithmic relative bounds have the form

\[
\log\mathcal E_i\le
x[A_i+C_i\delta-\lambda]+O_\kappa(\log a).
\]

The explicit coefficients are

| Term | \(A_i\) | \(C_i\) |
|---|---|---|
| raw | \(A=4\pi-(7-\gamma)\sqrt2\) | \(372000/R\) |
| inverse | \(A\) | \(102236+372000/R\) |
| induced anchor | \(A\) | \(460460+372000/R\) |
| direct anchor | \(4\pi-14+\gamma\sqrt2\) | \(742232+372000/R\) |

The raw coefficient 128 and the direct factor \(\sqrt2\) contribute only constant logarithmic terms.

The induced-anchor condition dominates the raw and inverse conditions. It also dominates the direct-anchor condition throughout the selected envelope, because the difference of their positive margins is

\[
14-7\sqrt2-281772\delta
\ge14-7\sqrt2-281772(12\times10^{-6})>0.
\]

Thus the single decisive inequality is

\[
\log\frac1{8\delta}>A+C\delta,
\qquad C=466272.5,\qquad R=64.
\tag{K1}
\]

Its left-minus-right side is strictly decreasing in delta, with derivative \(-1/\delta-C\). Its unique zero gives the Lambert-W endpoint in the main result. That endpoint lies below the preselected envelope \(2.25\times10^{-12}\).

All other finite inequalities have a strict exponential margin at each fixed kappa in this interval; their logarithmic losses are therefore overcome by sufficiently large a. Uniform tail positivity and the fixed summable tail budget follow from the unchanged tail estimates.

## 6. A fully finite example and its persistence

Take

\[
\kappa=\frac1{500000000000},\quad K=620000000000,
\quad a=2000000000000,\quad b=4.
\]

Then

\[
T=16,\quad U=256,\quad W=257,\quad B_0=516,
\quad k=\lfloor\sqrt{aU}\rfloor=22627416.
\]

The script uses exact `Fraction` interval arithmetic. Square roots are enclosed by integer square roots on a dyadic grid. Logarithms use a power-of-two reduction and an atanh series with an explicit positive remainder. Pi is enclosed using Machin's identity and alternating-series remainders. Floating-point values in the JSON are only for display; every pass/fail comparison is rational.

The finite logarithmic bound for each of the four terms is obtained directly from (E2) and (S1). Their upper bounds are approximately:

| Term | Direct finite log upper bound | Uniform-in-larger-a log upper bound at a0 |
|---|---:|---:|
| raw | -123873529.3283 | -123078424.1442 |
| inverse | -97496646.1803 | -96701540.9962 |
| induced anchor | -5074854.1803 | -4279748.9962 |
| direct anchor | -25523247.5396 | -24366410.6212 |

Each is smaller than \(-\log32\), so the total initial error is less than \(1/8\). More conservatively, their sum is smaller than \(e^{-4.27\times10^6}\).

To make persistence explicit, write \(m_i=\lambda-A_i-C_i\delta>0\), let \(c_i\) be respectively 0, 51118, 230230, 371116, and let \(\ell_i\) be respectively \(\log128,0,0,\tfrac12\log2\). The same concavity and floor estimates as in the frozen proof give

\[
\log\mathcal E_i\le
-m_ix+4c_i+\frac7\delta+\lambda
+\log(6608aW^2\sqrt{aB})+\ell_i.
\tag{F1}
\]

For \(a\mapsto ra\), \(r\ge1\), x scales by r, while the logarithmic prefactor grows by at most \(4\log r\). Since \(m_ix>4\) for each term, a negative finite bound at a0 persists at every larger a.

The two reference tests, two initial moment/reserve tests, and two tail tests are checked as well. Their positive linear coefficients exceed the respective logarithmic scaling losses 2, 3/2, 5, 6, 6, 12. This includes the degree floors through \(k\le x\) and \(k+1\le x+1\). The elementary geometry, reference envelope, negative-mass exponents, and dominance of the direct-anchor condition are separately checked.

The program reports **47 passed comparisons**. Running it regenerates `verification.json`:

```sh
python verify_kappa.py
```

The previous selected kappa was \(1/(100\,2^{48})\simeq3.5527136788\times10^{-17}\). The explicit value here is larger by a factor of approximately 56294.9953. This does not transfer any previously computed or protected low levels to the new parameter tuple.

## 7. What remains unproved about optimality

The endpoint above is exact for the one decisive inequality (K1), with the chosen fixed constants and estimates. It is not the mathematical supremum of the construction. In particular:

- The inverse and anchor exponents remain very conservative.
- Bernstein-ellipse height and degree choices have not been globally optimized.
- The initial polynomial positivity bound and geometric scale ratio retain slack.
- A positive upper bound for an error does not imply that the actual error exceeds the allowed budget.

A genuine sharp upper bound on attainable kappa would require a necessary obstruction or matching lower and upper analyses of the actual construction. This note instead supplies a stronger sufficient range and a reproducible finite numerical certificate, without equating either with sharp optimality.
