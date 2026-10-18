# Conjecture D, round 5: a stronger comparison majorant and a delayed initial repair

Date: 17 September 2026.

## 0. Results and their exact scope

Let `a=(c-1)/12=100K/31` and `b=kappa*a`. This note establishes two **sufficient parameter domains**, conditional on the canonical-kernel, all-spin arithmetic, positive-compression/Gram, signed equal-weight quadrature, and exact modular-repair premises used in the preceding rounds. It inherits, rather than independently reproves, the round-4 full-space inverse and original-anchor bounds on `B>=10000`.

**A. Retain the original initial-cutoff formula.** With `B_init=2U+4`, the same initial degree `floor(sqrt(aU))`, and the new auxiliary choices below, every fixed

\[
0<\kappa<\kappa_{5,\mathrm{original}}
=0.00001948207644882619650751028229843456\ldots
\]

is covered for sufficiently large K. A completely finite parameter example is `kappa=1.94e-5`, `K0=3100000000`.

**B. Extend the initial-cutoff choice.** Keep the same completion operator, original anchor, cell intervals, moment-degree rule, integer quadrature requirements, and tail schedule, but take the common initial protecting cutoff to be

\[
\boxed{B_{\rm init}=s^2a+4,\qquad s=27/1000.}
\]

For this variant, every fixed

\[
\boxed{0<\kappa<\kappa_{5,\mathrm{delayed}}
=0.00004146075956052018293124795822453928\ldots}
\]

is covered for sufficiently large K. A completely finite parameter example is

\[
\boxed{\kappa=4.14\times10^{-5},\quad K_0=3100000000,
\quad a_0=10^{10},\quad b_0=414000.}
\]

The original-cutoff example has total initial relative error `< exp(-550000)`; the delayed-cutoff example has total initial relative error `< exp(-900000)`. Their finite conditions persist at all `K>=K0`, with their respective single fixed kappa and auxiliary tuple.

The two endpoints are exact endpoints of specified scalar sufficient conditions, **not** a global optimization theorem and not upper impossibility bounds on attainable kappa. For a supremum over the enlarged repair mechanism, the conclusion is a lower bound on that supremum. The delayed-cutoff result must not be represented as a result for an unchanged cutoff formula.

### Changes and nonchanges

Both cases use a new comparison function `H_a(e)=exp(8.8 sqrt(ae))`, replacing the old proof majorant `exp(7 sqrt(ae))`. A comparison majorant is not part of the partition function. The auxiliary scales are now `R0=12/5`, `R=63/20`. The old sufficient stipulation `R0>3` is not met; Section 2 proves directly the reference invariant actually needed, including the direct anchor density on `[2b,3b]`. No step silently invokes a lemma with the old `R0>3` or `R>=16R0` hypotheses.

Case B additionally changes the common initial repair cutoff. It therefore generally defines a different limiting spectrum, even after K and kappa are fixed. No previously adopted spectrum, node selector implementation, source file, or protected energy level is changed. No new complete spectrum, numerical inverse, moment vector, or node is computed. The frozen all-m implementation is not claimed to accept these new parameters.

### Evidence and reproducibility

The exact-rational program `verify_round5.py` passes **146 comparisons** at its default precision and at a higher 256-bit square-root precision, with longer logarithm and pi series. `verification.json` and `verification_256.json` contain the full intervals. The included preceding 121-comparison round-4 certificate was replayed successfully.

These computations check the numerical inequalities in the proofs. They are **not** proof-assistant verification of the analytic premises, nor independent proof of every preceding research claim. In particular, the inherited round-4 inverse/anchor lemmas are explicit mathematical dependencies.

## 1. Inputs and source binding

### 1.1 Inherited operator facts

From the included `inputs/round4/analysis.md`, for `B>=B_*=10000`:

\[
\|P_B^{-1}\|\le e^{28B},\qquad
\|T_B\|_{c\to c},\ \|T_B\|_{\mathrm{TV}\to\mathrm{TV}}\le e^{29B},
\]

where `T_B` is the singular-part-preserving inverse on the full closed positive-energy measure band. The original anchor on `[2B,3B]` satisfies

\[
I_B\ge e^{-184B},\quad
|(R\theta_B)_j(e)|\le\sqrt e\,e^{125B},\quad
\sup_{[2B,3B]}|\zeta_B/I_B|\le e^{93B}.
\]

The complete reference repair obeys, including its direct remote density,

\[
|q_j^{\rm ref}(e)-q_j^{\rm vac}(e)|
\le a\sqrt e\,e^{4\pi\sqrt{ab}+157b},\qquad e>b.
\tag{1.1}
\]

None of these constants is improved further in this round.

The primitive reference/vacuum facts also include

\[
|q_j^{\rm vac}(e)-q^{(1)}_{a,j}(e)|
\le512ae\,e^{2\pi\sqrt{ae}},\quad e\ge\max(1,|j|),
\tag{1.2}
\]

and the physical real-kernel, endpoint-weight, and total-variation estimates from the repository. The scalar zero atom, reduced modular constant, and continuous numerator remain different objects.

### 1.2 Exact vacuum formula and retrieved versions

The exact denominator-one factorization is

\[
q^{(1)}_{a,j}(e)=2D_a(e+j)D_a(e-j),\quad
D_a(v)=2\sinh(A\sqrt v)\sinh(A'\sqrt v),
\]
\[
A=\pi(\sqrt a+\sqrt{a-2}),\quad A'=\pi(\sqrt a-\sqrt{a-2}),
\quad AA'=2\pi^2.
\tag{1.3}
\]

The following current repository sources were read, and their blob identifiers were checked against the preceding source ledger:

- `notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`, relevant vacuum/reference section; blob `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`.
- `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-anchor-constants.md`, exact anchor, threshold identities, and support; blob `545c5c5ba49aa144f0eb9aaffffaace2f7556026`.

Other primitive equations are identified in the included preceding ledger: `global-inverse-constants.md`, `vacuum-global-constants.md`, and `completion-global-constants.md`.

The Chebyshev identity `T_n((w+w^{-1})/2)=(w^n+w^{-n})/2`, also checked against NIST DLMF 18.5.1, yields all approximation/extrapolation bounds used here by Cauchy's estimate and the alternating-extrema argument. No additional sharp polynomial inequality is imported.

## 2. A stronger positive background, not an unjustified larger error budget

For `r>=0`,

\[
\sinh r\ge\frac r{1000}e^{(499/500)r}.
\tag{2.1}
\]

For `r<=1`, use `sinh r>=r` and `e<3<1000`. For `r>=1`, use `sinh r>=e^r/3`. The maximum of `r exp(-r/500)` is `500/e<250`, so the required comparison `3r exp(-r/500)<=1000` follows. Thus this inequality is global, including r=0.

Apply (2.1) to the first sinh in (1.3) and `sinh(A' sqrt(v))>=A' sqrt(v)` to the second. This gives

\[
D_a(v)\ge\frac{\pi^2}{250}v\,e^{(499/500)A\sqrt v}.
\]

The minimum of `sqrt(e+j)+sqrt(e-j)` for physical spins at fixed e is `sqrt(2e)`. For `a>=10000`, an exact interval check establishes

\[
\frac{499}{500}\pi\left(1+\sqrt{\frac{4999}{5000}}\right)\sqrt2
>\frac{177}{20}=8.85.
\]

Since `pi>3`, the following uniform bound holds:

\[
\boxed{
q^{(1)}_{a,j}(e)\ge c_0(e^2-j^2)e^{(177/20)\sqrt{ae}},
\qquad c_0=\frac{81}{31250}.
}
\tag{2.2}
\]

Crucially, the factor `e^2-j^2` has not been dropped. The leading numerator still vanishes at a spin opening.

We can therefore use

\[
\boxed{H_a(e)=e^{h\sqrt{ae}},\qquad h=44/5=8.8,}
\tag{2.3}
\]

provided the short-cell moment argument is redone. Section 4 performs that argument; simply enlarging the old error budget without doing so would not be legitimate.

### 2.1 Fixed prospective envelope and auxiliary constants

Before choosing a final kappa, fix

\[
0<\kappa\le\bar\kappa=4.16\times10^{-5},\quad
b=\kappa a\ge B_*,\quad
R_0=\frac{12}{5},\quad R=\frac{63}{20},
\quad T=R_0b,\quad U=Rb,\quad W=U+1.
\tag{2.4}
\]

Exact interval comparisons give

\[
h\sqrt{R_0}-4\pi-157\sqrt{\bar\kappa}>1/20,
\quad h-2\pi>5/2.
\tag{2.5}
\]

The finite tests

\[
\frac52\sqrt{aT}>\log(2048aT),\qquad
\frac1{20}\sqrt{ab}>\log(4a\sqrt T)
\tag{2.6}
\]

then imply

\[
|q^{\rm ref}_{a,j}(e)-q^{(1)}_{a,j}(e)|\le\tfrac12 H_a(e)
\quad(e\ge T,\ |j|\le e).
\tag{2.7}
\]

Indeed, (1.2) and (1.1) divided by H are decreasing above T; each of (2.6) allocates H/4. This argument applies on `[2b,3b]` too: (1.1) includes the direct scalar anchor. Hence `R0>3` is not required for this replacement proof. The actual hypotheses used later are the invariant, T large enough, and U>T.

The old mass upper bound remains valid because `h<4pi`:

\[
q^{(1)}+H_a\le3e^{4\pi\sqrt{ae}}.
\tag{2.8}
\]

## 3. Initial signed moments at the new scales

The original cells are retained:

\[
[\max(b,|j|),V],\quad |j|\le T,\quad V\in[U,U+1],
\quad k=\lfloor\sqrt{aU}\rfloor.
\]

Write `x=sqrt(aU)` and `n=k+1`. No previous atoms are included in the continuous cell measure.

Take the upper fraction `1-t` of the xi-cell only as an integration region for the proof, where

\[
\xi=\sqrt{E-|j|},\qquad t=79/100.
\]

This does not restrict the quadrature nodes to that subinterval.

### 3.1 Uniform action and a corrected geometric minimum

The minimum whole-cell xi-length obeys

\[
d_\xi\ge\sqrt b\,d_*,\qquad
 d_* =\min\{\sqrt R-1,\sqrt{R-R_0}\}=\sqrt R-1.
\tag{3.1}
\]

For spins below b, the length increases with |j|; for spins above b it decreases. Thus its minimum is at spin 0 or the continuous upper endpoint T. This is different from the simplified lower length used at the round-4 scales and is rechecked here.

On the upper integration region `xi>=t sqrt(U-T)`. The exact factorization, `A'>=pi/sqrt(a)`, and `sinh u>=e^u/3` for `u>=1` yield

\[
\frac{d\mu_1^\xi}{d\xi}
\ge\frac{16\pi^2}{9a}\xi\,
\exp\{A[\sqrt{E+|j|}+\sqrt{E-|j|}]\}.
\tag{3.2}
\]

The required sinh argument at the smallest integration coordinate exceeds 1 at the finite examples and grows thereafter.

Set `m=|j|/U` and first take V=U, which minimizes the action. For `m<=1/R`, the starting coordinate is

\[
z_t=(1-t)\sqrt{1/R-m}+t\sqrt{1-m}.
\]

The action `z_t+sqrt(2m+z_t^2)` decreases on this interval: the weighted Cauchy inequality gives `-2z_t z_t'>=1`, and direct differentiation finishes the comparison. For `m>=1/R`, the action is

\[
t\sqrt{1-m}+\sqrt{2m+t^2(1-m)},
\]

a concave function. Thus it suffices to compare `m=1/R` and `m=R0/R`.

At our new scales, the smaller action is at **m=R0/R**, not at m=1/R. The verifier explicitly checks this ordering. Using `A>=2pi*(999/1000)*sqrt(a)`, define

\[
s_0=\frac{999}{1000}2\pi
\left[t\sqrt{1-R_0/R}+\sqrt{2R_0/R+t^2(1-R_0/R)}\right]
=10.537006861057835\ldots.
\tag{3.3}
\]

Every initial cell has action at least s0*x on its upper integration region, including noninteger T by continuous overbounding.

For a nonnegative degree-k polynomial, the elementary sup/integral estimate on that upper interval and (3.1)–(3.2) give

\[
\int p\,d\mu_1\ge\frac{\kappa}{25n^3}e^{s_0x}S_+.
\tag{3.4}
\]

The coefficient check is

\[
\frac{2\pi^2}{9}t(1-t)\sqrt{R-R_0}\,d_*>1/25.
\]

### 3.2 Only subtract the actual signed error

Integrating (1.1)–(1.2) through W with the correct ordinary weights bounds the total initial reference error, over all rows, by

\[
\|r\|_{\rm TV}\le aW^2\left[1536e^{2\pi\sqrt{aW}}
 +3e^{4\pi\sqrt{ab}+157b}\right].
\]

Uniformly on (2.4),

\[
2\pi\sqrt{1+1/(RB_*)}<e_0,\qquad
\frac{4\pi+157\sqrt{\bar\kappa}}{\sqrt R}<e_0,
\quad e_0=383/50=7.66.
\]

Consequently

\[
\|r\|_{\rm TV}\le1539aW^2e^{e_0x}.
\tag{3.5}
\]

The polynomial extrapolation cost from the upper fraction is

\[
\|p\|_I\le e^{\chi k}S_+,\qquad
\chi=\log\frac{1+\sqrt t}{1-\sqrt t}
=2.832551748068648\ldots.
\tag{3.6}
\]

Thus

\[
\mathcal L(p)\ge S_+\left[
\frac\kappa{25n^3}e^{s_0x}-1539aW^2e^{e_0x+\chi k}\right].
\tag{3.7}
\]

Its strictly positive exponential margin is

\[
\boxed{s_0-\chi-e_0=0.044455112989187\ldots>0.}
\tag{3.8}
\]

The two finite tests used in the certificate are

\[
(s_0-\chi-e_0)x>
\log(76950/\kappa)+\log a+2\log W+3\log(x+1),
\tag{3.9}
\]
\[
(s_0-\chi)x>\log(50/\kappa)+5\log(x+1).
\tag{3.10}
\]

They give strict positivity and

\[
\beta_{\rm init}\ge\frac\kappa{50n^4}e^{s_0x-\chi k}>k+1/2,
\]

which is stronger than the prescribed-count existence reserve needed here.

On the movable endpoint interval `[U,U+1]`, (2.7) applies because U>T. The certificate checks `c0*U*(U-T)*exp((8.85-8.8)x)>1`, hence `qref>=q1/2`. The ordinary density is at least

\[
\frac{c_0}{2}\sqrt{U(U-T)}e^{8.85x}>1.
\]

The integrated endpoint mass is therefore continuous, strictly increasing, and increases by more than one. The original integer-mass endpoint selection remains possible.

## 4. The stronger majorant works on every later short cell

This section replaces, rather than misapplies, the previous H=exp(7 sqrt(ae)) moment proof.

Take a tail cell `[L,V]`, `|j|=m<=L`, `1/2<=V-L<=1`, and assume `|q-q1|<=H_a` on unprocessed points. Its ordinary xi-density satisfies, by (2.2),

\[
\frac{d\mu^\xi}{d\xi}
\ge\frac1{200}\sqrt L\,\xi^2 e^{(177/20)\sqrt{aL}}
 -2L^{-1/2}e^{(44/5)\sqrt{a(L+1)}}.
\tag{4.1}
\]

Here `2c0>1/200`. This estimate remains valid at a spin opening where xi=0.

The elementary polynomial inequalities, with `n=k+1`, are

\[
\int\xi^2p\ge\frac{3d^2}{4096n^6}\int p,
\quad \operatorname{Var}(p)\le\frac{8n^4}{d}\int p,
\quad d\ge\frac1{4\sqrt{L+1}}.
\]

They yield

\[
\mathcal L(p)\ge\frac1{\sqrt{L+1}}
\left[\frac{e^{(177/20)\sqrt{aL}}}{10^7n^6}
-3e^{(44/5)\sqrt{a(L+1)}}\right]\int p.
\tag{4.2}
\]

For `L>=200`, concavity of the square root implies

\[
\frac{177}{20}\sqrt{aL}-\frac{44}{5}\sqrt{a(L+1)}
\ge\frac1{40}\sqrt{aL}.
\tag{4.3}
\]

Therefore it suffices that

\[
\frac1{40}\sqrt{aL}>\log(60000000)+6\log n.
\]

Once this holds, the variation reserve is

\[
\boxed{\beta_{a,L}\ge
\frac{e^{(177/20)\sqrt{aL}}}{640000000(L+1)n^{10}}.}
\tag{4.4}
\]

Retain the old tail degree `ceil(K_*(a+L))`, or its already justified buffered version, with `K_*=1500000`. In either case the old bound `n<=A_tail(a+L)`, `A_tail=3000002`, suffices. The two endpoint tests

\[
\frac1{40}\sqrt{aT}>\log(60000000)+6\log(A_{\rm tail}(a+T)),
\tag{4.5}
\]
\[
\frac{177}{20}\sqrt{aT}>
\log(640000000)+\log(T+1)+11\log(A_{\rm tail}(a+T))
\tag{4.6}
\]

then cover every `L>=T`, not merely a grid. Indeed the first difference is increasing for `a>240`, by `(a+L)/sqrt(L)>=2sqrt(a)`. The derivative of the second difference is at least

\[
\frac{(177/40)\sqrt{aL}-12}{L}>0.
\]

The movable final half-interval has `q1>=2H_a` and ordinary mass derivative at least `sqrt(L)*exp((177/20)sqrt(aL))/2000`; its half-interval mass exceeds one. The certificate checks sufficient endpoint inequalities.

For the exterior tail-error budget, (2.8) gives exactly the old source bound `||nu||TV<=exp(14(a+L))`. The old complete short-cell repair estimate with coefficient 373000 is still valid for the same operator, and division by the larger H only improves it. With `B_tail<=2(a+L)`,

\[
\mathrm{relative\ error}\le e^{746015(a+L)}2^{-k}
\le e^{-3985(a+L)}<\frac1{64}(2+L)^{-4}.
\]

The old shell count sums this to at most `9/128<1/8`. Thus the all-energy induction closes with a reference half-budget and initial budget below 1/8:

\[
\tfrac12+\tfrac18+\tfrac9{128}<1.
\]

All thermal estimates remain integrable at every positive temperature: H is still an exponential in the square root of energy, not an exponential linear in energy.

## 5. General initial cutoff and exact ellipse parameter

The completion formula is defined for every `B>=B_*` and every compact physical seed below B. The old restriction `2V+2<=B<=2V+4` was a sufficient geometry used in one estimate, not a condition in the exact low-band repair identity. We rederive the initial estimate without that restriction.

Take any common B>W. For each original xi-cell use a Bernstein ellipse of a fixed parameter `rho>=2`. The exact largest cell length obeys

\[
d_\xi\le\sqrt{W-b}.
\]

Its height is `(d_xi/4)(rho-rho^{-1})`. The complex kernel grows no faster than

\[
e^{\gamma_a\sqrt{ae}},\qquad
\gamma_a=\pi(\rho-\rho^{-1})\sqrt{\frac{W-b}{a}}.
\tag{5.1}
\]

The kernel is entire in xi through its even power series; no inconsistent square-root branch is chosen. Moment cancellation removes the energy-independent central term, and scalar first-moment cancellation removes the rank term exactly.

For both rho=14 and rho=35 used below, the certificate checks uniformly on (2.4) that

\[
\left[\sqrt{W/a}+
\frac{\rho+\rho^{-1}-2}{4}\sqrt{(W-b)/a}\right]^2+2T/a<1.
\]

Hence the higher kernel on the ellipse is bounded by `36 sqrt(ae) exp(gamma_a sqrt(ae))`. Chebyshev truncation supplies a factor `2 rho^{-k}/(rho-1)`. A common, conservative coefficient 128 remains valid.

Put `epsilon=||nu||TV sqrt(a) rho^{-k}`. Integrating the raw bound over the band, applying the **inherited** inverse, and retaining both parts of the original anchor gives

\[
\begin{aligned}
|r_{\rm raw}(e)|&\le128\epsilon\sqrt e\,e^{\gamma_a\sqrt{ae}},\\
|r_{\rm inv}(e)|&\le\epsilon\sqrt e\,e^{32B+\gamma_a\sqrt{aB}},\\
|r_{\rm ind}(e)|&\le\epsilon\sqrt e\,e^{155B+\gamma_a\sqrt{aB}},\\
|r_{\rm dir}(e)|&\le\epsilon\sqrt e\,e^{123B+\gamma_a\sqrt{aB}},
\quad\operatorname{supp}r_{\rm dir}\subset[2B,3B].
\end{aligned}
\tag{5.2}
\]

The inverse and integration bounds used in deriving (5.2) do not require B to be twice V. In both cases `gamma_a<h-1`, so the exterior maxima after division by H are attained at B for the first three estimates and at 2B for the direct term. No exterior component is dropped.

### 5.1 Source mass is not multiplied by a duplicate exponential

The entire initial variation obeys

\[
\sum_i\|\nu_i\|_{\rm TV}\le
2aW^2\left[3301e^{4\pi\sqrt{aW}}+3e^{4\pi\sqrt{ab}+157b}\right].
\]

Our envelope has `4pi+157 sqrt(kapbar)<4pi sqrt(R)`. Thus

\[
\boxed{\sum_i\|\nu_i\|_{\rm TV}\le6608aW^2e^{4\pi\sqrt{aW}}.}
\tag{5.3}
\]

The gap-repair contribution is included in the sum. A separate spin-count factor is unnecessary. Each initial repair leaves all other initial cells unchanged below the same common cutoff B.

## 6. A scalar cost function that displays the cutoff tradeoff

Write

\[
B=\beta a+4,\quad u=\sqrt\beta,\quad
\delta=\sqrt{R\kappa},\quad
\gamma=\pi(\rho-\rho^{-1})\sqrt{(R-1)\kappa}.
\]

The leading logarithmic rate of the induced-anchor estimate is

\[
\boxed{
\Phi(\kappa;u,\rho)
=\delta(4\pi-\log\rho)+155u^2+(\gamma-h)u.
}
\tag{6.1}
\]

A strict negative rate, together with the already proved finite reserve conditions, makes the initial error small for sufficiently large a.

The cutoff is not purely a cost: `155u^2` is the inverse/anchor loss, while `-hu` is the benefit from moving all exterior output to higher energy. Increasing B initially improves the relative estimate when the latter effect dominates. Conversely, sending B to infinity is not useful because the positive quadratic term eventually wins.

At fixed kappa, the interior stationary conditions for this **estimate** are

\[
\pi\sqrt{1-1/R}\,u(\rho+\rho^{-1})=1,
\quad
310u+\pi\sqrt{(R-1)\kappa}(\rho-\rho^{-1})=h.
\tag{6.2}
\]

These conditions helped choose simple rational values; they are not asserted to solve a global optimization problem. The certified results use fixed `rho,u` and exact inequalities, not the floating exploratory optimizer.

The raw and inverse rates are smaller, because their B coefficients are 0 and 32 instead of 155. The direct rate uses coefficient 123 and `h sqrt(2)` instead of h, hence is strictly smaller as well. Its extra `sqrt(2)` prefactor is retained in the finite estimate.

### 6.1 Case A: keep B=2U+4

Fix rho=35 and substitute `u=sqrt(2R kappa)`. The rate is

\[
\Phi=A_o\sqrt\kappa+D_o\kappa,
\]
\[
A_o=\sqrt R(4\pi-\log35-h\sqrt2)<0,
\quad
D_o=310R+\pi(35-1/35)\sqrt{2R(R-1)}>0.
\]

Consequently

\[
\boxed{\kappa_{5,\mathrm{original}}=(-A_o/D_o)^2.}
\tag{6.3}
\]

The rational sign tests enclose it between

\[
0.00001948207644882619650
<\kappa_{5,\mathrm{original}}<
0.00001948207644882619652.
\]

The proof has new auxiliary scales and a rederived moment domain, but the initial-cutoff formula, degree, local repair and tail rules are unchanged.

### 6.2 Case B: allow a delayed common initial cutoff

Fix rho=14, `u=s=27/1000`. Define

\[
D_w=\sqrt R(4\pi-\log14)
+\pi(14-1/14)s\sqrt{R-1},
\quad M_w=hs-155s^2>0.
\]

Then `Phi=D_w sqrt(kappa)-M_w` is strictly increasing and

\[
\boxed{\kappa_{5,\mathrm{delayed}}=(M_w/D_w)^2.}
\tag{6.4}
\]

Exact rational signs establish

\[
0.00004146075956052018293
<\kappa_{5,\mathrm{delayed}}<
0.00004146075956052018294.
\]

Both endpoints lie below the preselected envelope, on which all other asymptotic reserves are strictly positive. The endpoints are excluded, since the error argument needs a strict negative rate. No claim about the actual error at equality is made.

## 7. Full finite errors and continuation to all larger K

For either case, use

\[
a_0=10^{10},\quad K_0=3100000000.
\]

The finite parameter table is

| Quantity | Original-cutoff case | Delayed-cutoff case |
|---|---:|---:|
| kappa | 97/5000000 = 1.94e-5 | 207/5000000 = 4.14e-5 |
| b | 194000 | 414000 |
| T | 465600 | 993600 |
| U | 611100 | 1304100 |
| B_init | 1222204 | 7290004 |
| rho | 35 | 14 |
| floor(sqrt(aU)) | 78172885 | 114197197 |

In particular every repair band is above `B_*`. Larger K are not used to fix a positive leading error rate: that rate has already been checked strictly negative at these fixed kappas.

### 7.1 A uniform finite remainder, including both unit endpoint shifts

Let

\[
P=\log(6608aW^2\sqrt{aB}),\quad q_\rho=\pi(\rho-\rho^{-1}).
\]

For terms i=raw, inverse, induced anchor, direct anchor, respectively, put

\[
c_i=(0,32,155,123),\quad
h_i=(h,h,h,h\sqrt2),\quad
\ell_i=(\log128,0,0,\tfrac12\log2),
\]
\[
\Phi_i=\delta(4\pi-\log\rho)+c_i\beta+(\gamma-h_i)\sqrt\beta.
\]

The exact finite gamma satisfies

\[
\gamma_a\le\gamma+\frac{q_\rho}{2a\sqrt{(R-1)\kappa}}.
\]

Since `gamma_a<h_i` and `sqrt(aB)>=a sqrt(beta)`, the negative coefficient can be estimated without losing its sign. With `k>=a delta-1` and square-root concavity for W=U+1,

\[
\boxed{
\log\mathcal E_i\le a\Phi_i+4c_i+\frac{2\pi}{\delta}+\log\rho
+\frac{q_\rho\sqrt\beta}{2\sqrt{(R-1)\kappa}}+P+\ell_i.
}
\tag{7.1}
\]

This includes the degree floor, W=U+1, B=beta*a+4, source variation, every spin row, and the direct anchor's actual support.

For the induced term, the upper bounds from (7.1) at a0 are approximately

- original cutoff: `-564478.0947991702`;
- delayed cutoff: `-912045.2592910224`.

The other three are more negative. All four original-case bounds are below `-550002`, and all four delayed-case bounds below `-900002`. Their sums therefore obey

\[
\mathfrak E_{\rm init,original}<e^{-550000},\qquad
\mathfrak E_{\rm init,delayed}<e^{-900000}.
\]

The script also evaluates the tighter direct finite formula as an independent algebraic comparison. It does not evaluate any actual correction function.

### 7.2 No finite grid replaces an infinite quantifier

For fixed kappa, beta, rho and auxiliary choices, replace a by r*a with r>=1. The source variables b,T,U and x scale by r; W and B grow by at most r. The logarithmic prefactor P grows by at most `4 log(r)`. Since `-a0 Phi_i>4` for every term, a negative bound (7.1) persists at all larger a.

The two reference tests, initial negativity and reserve tests, and two tail tests have linear coefficients growing by r, with logarithmic losses growing by at most `2, 3/2, 6, 5, 6, 12` times log(r), respectively. These coefficients are explicitly checked at a0. Endpoint positivity and sinh-argument domains improve with a. The all-energy derivative arguments in Section 4 are separate from these all-a arguments.

For every fixed kappa strictly below the appropriate endpoint, the same asymptotic logic gives some sufficiently large finite a0: all its competing rates are strict, while the remaining losses are constant or logarithmic. This does not claim one uniform K0 for all kappa approaching zero or the endpoint.

## 8. Why the delayed cutoff does not break the recursion

For case B, the envelope guarantees

\[
s^2>R\bar\kappa+\bar\kappa/B_*,
\]

so B_init>W. Every initial row uses this same B_init; earlier initial repairs leave all other initial cell inputs unchanged. The exact low-band identity still makes precisely the requested cell change, preserves earlier atoms and the vacuum, and adds no threshold.

The tail cutoff can remain

\[
B_{\rm tail}=2+\max(U+2,L)
\]

(or the already justified rational-front variant). It can be **smaller** than B_init. It only has to protect previous cell endpoints, not the cutoff of a previous repair. All earlier initial endpoints are <=U+1, and an earlier tail endpoint is <=L+1 under the least-front ordering. Exterior continua are unprocessed data and are allowed to change later. The invariant is asserted only at unprocessed points, with e>=T.

Thus the old least-front/local-stabilization and shell-count arguments continue to hold. The new H still yields thermal total-variation integrability, and the full modular corrections, including direct anchors, converge as before. All inserted weights remain positive integers, and the retained theta atoms still give

\[
a+b\le\Delta_1\le a+b+\sqrt{2b}+\tfrac12,
\quad \Delta_1/c\longrightarrow(1+\kappa)/12.
\]

This proves a variant of the original analytic mechanism. It does not identify its spectrum with the previously adopted instance, or solve its exact-node computability problem.

## 9. Verification instructions and limitations

From this directory, with the Python standard library:

```sh
python verify_round5.py --verify --replay-prior
python verify_round5.py --precision 256 --output verification_256.json --verify
```

Without `--verify`, the chosen output certificate is regenerated. Precision controls dyadic square-root bounds and the lengths of the rigorous logarithm/pi series. Exact Fractions decide every comparison; decimal fields are only displays.

The new program includes 146 numerical comparisons. The supplied inputs permit replay of the preceding 121 checks on which the operator constants were based. A hash manifest binds the proof, scripts, certificates, and inherited files. An independent source review remains necessary: numerical check counts are not a measure of how many analytic theorems were proved.

The exploratory cutoff/ellipse stationary conditions (6.2) are not a global optimality certificate. Further improvements might reduce the inherited induced-anchor cost, change the reference majorant closer to its physical exponential rate, or refine the spin-dependent signed-moment estimate. None of those unproved improvements is incorporated into the two bounds stated here.

The constructive conclusion remains conditional on the same foundational analytic identities and quadrature theorem. Neither this note nor its arithmetic code proves that the construction must fail above either sufficient endpoint.
