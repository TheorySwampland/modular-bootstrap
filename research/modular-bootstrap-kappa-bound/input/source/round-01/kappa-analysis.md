# Improving the kappa range in the Conjecture-D construction

**Date:** 17 September 2026.  
**Repository read:** `chimingchang/modular-bootstrap`, commit `38226da2eb69d3c3b0037e48f0e45699ab3107cf`.  
**Scope:** A new optimization of sufficient parameter estimates, conditional on the repository's foundational analytic lemmas. No repository changes, spectrum adoption, actual moment evaluation, or computation of a new spectrum were performed.

## 1. Conclusions and logical direction

The construction uses

\[
a=(c-1)/12,\qquad b=\kappa a,\qquad
\frac{\Delta_1}{c}\longrightarrow\frac{1+\kappa}{12}.
\]

The latest selected parameter is

\[
\kappa_{\rm selected}=\frac1{100\,2^{48}}
=3.5527136788005009\ldots\times10^{-17}.
\]

That number is a certified choice in the repository, not an upper bound on what its analytic mechanism can achieve. This analysis establishes the following conditional improvement:

* The same initial degree rule `k=floor(sqrt(aU))`, ellipse constant `eta=1/8`, majorant `H_a(e)=exp(7sqrt(ae))`, and published inverse/anchor constants yield a sufficient asymptotic range with supremum
  \[
  \boxed{\kappa_{\rm cert}^{*}=7.1414714595038797\ldots\times10^{-13}.}
  \]
* A completely finite rational certificate is provided for
  \[
  \boxed{\kappa=5\times10^{-13},\quad K\ge1\,240\,000\,000\,000.}
  \]
  All 42 checks pass. They include persistence at every larger `K` and all-energy tail conditions. This certifies the inequalities used by the existence argument, not its foundational functional-analytic theorems.
* The number `kappa_cert*` is the supremum of an explicitly specified set of **sufficient inequalities**, optimized in the initial scale `R`. It is **not** a necessary upper bound for the construction. Failure of these inequalities does not imply failure of the spectrum.
* A separately verified necessary bound is the Hartman–Mazac–Rastelli Virasoro bound
  \[
  \kappa\le12\mu_* -1\simeq0.41121,
  \quad\mu_*=0.1176008\ldots.
  \]
  No sharp value for the construction's actual maximal kappa is established here.

In particular, if `kappa_max` denotes the supremum over instances of the analytic mechanism allowed to vary its auxiliary parameters, then, under its foundational lemmas, this work supplies a **lower bound** `kappa_max >= kappa_cert*`, not the reverse inequality. The universal bootstrap constraint supplies an upper bound. Neither is claimed to be sharp.

## 2. Sources and assumptions

The following repository files supply the hypotheses and inequalities used below. The equation labels refer to those exact files, not to numbering invented by this note.

**[S1]** `notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`  
Git blob `5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`. Main genus-one class and two-sided gap theorem.

**[S2]** `notes/recursive-torus-spectrum/recursive-torus-spectrum.tex`  
Git blob `daef974026b207674ac21230506132277524bcc7`. Initial degree and cutoff rules, signed moments, complete repair and convergence. The section on the kappa restriction distinguishes method bounds from bootstrap bounds.

**[S3]** `research/conjecture-d/exact-levels/2026-09-15-parameter-selection/README.md`. The selected parameter tuple and its interpretation.

**[S4]** `research/conjecture-d/exact-levels/2026-09-15-parameter-selection/theory/auxiliary-bounds.md`  
Git blob `6f07eb4a753545e5fac1e134ccacc08a42bc7117`. Equations A1–A7, A11–A13; the finite reference and moment conditions, and the uniform tail tests.

**[S5]** `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/completion-global-constants.md`  
Git blob `111577955fcf268a7d854c50058894b93e9a5ee7`. CG15–CG19 distinguish all four output terms; CG23–CG29 supply the tail degree and total initial source bound.

**[S6]** `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md`  
Git blob `9e9a032f643b18b2c855ce2e6b0264484a99ee10`. I1–I6 prove initial moment positivity under geometry and explicit finite inequalities; T1–T7 give all-energy tail reserves.

**[S7]** Hartman, Mazac and Rastelli, *Sphere Packing and Quantum Gravity*, arXiv:1905.01319v2, Section 7.3, equations (232)–(233). The Virasoro saddle solution is used, not the distinct `U(1)^c` value.

The present certificate assumes the correctness of the canonical completion, full finite-band inverse, threshold-canceling anchor, equal-weight design, and convergence results behind [S1]–[S6]. It is not an independent full audit or a formal proof of those results. It checks the arithmetic consequences of their displayed bounds and gives the new derivation connecting them.

## 3. Why the existing selected value is not close to an intrinsic upper bound

With `R=1024`, the later parameter proof checks the bracket

\[
\log\frac{\eta}{\sqrt{R\kappa}}
>13+\left(746000+\frac{372000}{R}\right)\sqrt{R\kappa}.
\]

Writing `t=sqrt(R kappa)` and `C(R)=746000+372000/R`, the zero of this bracket is

\[
\kappa_{\rm coarse}(R)
=\frac1R\left[
\frac{W_0(C(R)\eta e^{-13})}{C(R)}
\right]^2,
\]

where `W_0` is the positive real Lambert-W branch. At `R=1024`,

\[
\kappa_{\rm coarse}(1024)
=5.4747861767326544\ldots\times10^{-17}.
\]

Thus merely solving the existing bracket more accurately gives little improvement over the selected `3.55e-17`. The important improvement comes from not discarding available exponential suppression and not combining distinct output terms under the worst constant.

The original boxed sufficient condition makes the still coarser replacement `C1 sqrt(R kappa) -> C1`. Its extremely small numbers are sufficient choices only. The manuscript's separate `kappa<1/480` follows from its original elementary parameter rules and is not a certified working range or a sharp obstruction.

## 4. A sharper complete initial error estimate

Set

\[
U=Rb,\quad W=U+1,\quad B=2U+4,\quad
k=\lfloor\sqrt{aU}\rfloor,\quad
\rho_* =\eta\sqrt{a/W},\quad
\eta=1/8,\quad\gamma=\pi/4.
\]

All initial cells use the same cutoff `B`. Their supports are disjoint rowwise, so CG29 supplies the summed variation estimate

\[
\sum_i\|\nu_i\|_{\rm TV}
\le6608aW^2\exp\{4\pi\sqrt{aW}+372000b\}.
\tag{1}
\]

No additional number-of-rows factor is needed after using this summed estimate. Define

\[
\mathcal P=6608aW^2\sqrt a\,
\exp\{4\pi\sqrt{aW}+372000b\}\rho_*^{-k}.
\tag{2}
\]

The complete repair consists of four terms: the raw completion, the low-band solve, the induced anchor, and the direct remote anchor. CG15–CG19 bound them separately. Dividing by `H_a(e)=exp(7sqrt(ae))`, and maximizing the decreasing function `sqrt(e)exp(-q sqrt(e))` on each term's actual support, gives

\[
\boxed{\begin{aligned}
\mathcal E_{\rm init}\le\mathcal P\big[&
128\sqrt B\,e^{-(7-\gamma)\sqrt{aB}}\\
&+\sqrt B\,e^{51118B-(7-\gamma)\sqrt{aB}}\\
&+\sqrt B\,e^{230230B-(7-\gamma)\sqrt{aB}}\\
&+\sqrt{2B}\,e^{371116B+\gamma\sqrt{aB}-7\sqrt{2aB}}
\big].
\end{aligned}}
\tag{3}
\]

The last line uses a crucial support fact: the direct anchor exists only on the scalar interval `[2B,3B]`. Its worst permitted output energy is therefore `2B`, not `B`.

There is no omission of an output term. Equation (3) is an upper bound on the sum of the complete initial relative errors, including the direct anchor. The old common bound first placed all four terms under a much larger exponent and subsequently discarded a negative exponential. Those were valid conservative simplifications, not necessary features of the construction.

For comparison, even the already combined CG2 bound allows retaining the factor

\[
e^{-(7-2\gamma)\sqrt{aB}}
=e^{-(7-\pi/2)\sqrt{aB}},
\]

which was explicitly dropped in CG21. Equation (3) improves further by keeping the terms separate.

## 5. The two active asymptotic inequalities

Fix a positive kappa and let `a` grow. Put

\[
t=\sqrt{R\kappa},\qquad U=t^2a.
\]

Polynomial prefactors contribute only `O(log a)` to the logarithms. The raw and low-solve exponential conditions are weaker than the induced-anchor condition. The remaining two conditions from (3) are

\[
\log(\eta/t)>D_1+C_1(R)t,
\qquad
\log(\eta/t)>D_2+C_2(R)t,
\tag{4}
\]

where

\[
\begin{aligned}
D_1&=4\pi-(7-\pi/4)\sqrt2
=3.777596412287099\ldots,\\
C_1(R)&=460460+372000/R,\\
D_2&=4\pi+(\pi/4)\sqrt2-14
=-0.322908651101235\ldots,\\
C_2(R)&=742232+372000/R.
\end{aligned}
\tag{5}
\]

For each fixed `R`, the left side minus the right side of either inequality is strictly decreasing in `t`. Its unique positive root is

\[
t_i(R)=\frac{W_0(C_i(R)\eta e^{-D_i})}{C_i(R)}.
\tag{6}
\]

Thus the sufficient exponential range has endpoint

\[
\kappa_{\rm cert}(R)=\frac{\min\{t_1(R)^2,t_2(R)^2\}}R.
\tag{7}
\]

This is an endpoint of the specific estimates (3)–(4), not a necessity statement about the actual corrections. A positive rate in an upper bound does not prove that the error grows.

## 6. The initial moment constraint allows a much smaller R

Keep the uniform reference envelope and constants from A1–A7:

\[
0<\kappa\le2^{-40},\quad R_0=5,\quad C_N=31.
\]

The actual initial signed-moment inequalities are A11:

\[
\begin{aligned}
4x&>\log12288+5\log(k+1)+k\log6,\\
4x-k\log6-31\sqrt{ab}
&\ge\log(12288\cdot3304)+\log a
+2\log(T+1)+3\log(k+1),
\end{aligned}
\tag{8}
\]

with `x=sqrt(aU)` and `T=5b`. They give positivity and a stronger-than-necessary equal-weight-design reserve. The geometry in I1–I6 needs only `R>=16R0=80`.

With the unchanged rule `k=floor(x)`, the second inequality in (8) has a positive leading coefficient precisely when

\[
(4-\log6)\sqrt R>31.
\]

Consequently one may replace the deliberately conservative requirement `R>=C_N^2=961` with the actual sufficient condition

\[
R>R_{\min}:=\left(\frac{31}{4-\log6}\right)^2
=197.0745910668006344\ldots.
\tag{9}
\]

For any fixed `R>R_min`, the finite logarithmic losses in (8) are eventually dominated. No change of the degree rule or moment coordinate is involved. At `R=R_min` the strict reserve argument does not close; the endpoint must not be included.

## 7. Optimization in R within this explicitly fixed family of estimates

For a root `t` defined by `log(eta/t)=D+(A+Q/R)t`, differentiation gives

\[
\frac{d}{dR}\log\frac{t(R)^2}{R}
=\frac{(Q/R-A)t(R)-1}{R[1+(A+Q/R)t(R)]}.
\tag{10}
\]

Here `Q=372000` and `A` is either `460460` or `742232`. The numerator is strictly negative for `R>=R_min`. Both endpoints in (7) decrease with R. Therefore their minimum is maximized in the limit `R` decreasing to `R_min`.

The exact interval calculation in `analyze_thresholds.py` gives:

| R | Induced-anchor endpoint | Direct-anchor endpoint |
|---|---:|---:|
| 1024 | 1.3821156473109926e-13 | 1.6013140488220259e-13 |
| 200 | 7.0377237563528257e-13 | 8.1689074848382633e-13 |
| R approaching R_min from above | 7.1414714595038797e-13 | 8.2896114782790546e-13 |

Thus

\[
\boxed{\kappa_{\rm cert}^{*}
=\frac{t_1(R_{\min})^2}{R_{\min}}
=7.1414714595038797\ldots\times10^{-13}.}
\tag{11}
\]

The reference envelope `kappa<=2^-40`, the geometry, and the elementary ellipse restrictions are all nonbinding at this value. For every fixed `0<kappa<kappa_cert*`, one can choose an `R>R_min` with strict margins, then choose sufficiently large `a`. Rational R values suffice by continuity.

**Exact scope of the optimization:** fixed initial degree coefficient one, fixed eta, fixed majorant exponent seven, fixed reference constants `R0=5,CN=31`, and the particular upper bounds (1)–(3). It does not optimize all possible polynomial extrapolation inequalities, the inverse or anchor, the initial degree coefficient, or the construction itself.

## 8. A finite rational example, including the family quantifier

Choose

\[
\boxed{\begin{gathered}
\kappa=\frac1{2\,000\,000\,000\,000},\qquad
K_0=1\,240\,000\,000\,000,\\
a_0=4\,000\,000\,000\,000,\qquad
c_0=48\,000\,000\,000\,001,\qquad b_0=2,\\
R_0=5,\quad R=200,\quad C_N=31,
\quad\eta=1/8,\quad\tau_0=1/64,\\
K_*=1\,500\,000,\quad c_{\rm bud}=1/64.
\end{gathered}}
\tag{12}
\]

At the initial member,

\[
T=10,\quad U=400,\quad W=401,\quad B=804,\quad k=40\,000\,000.
\tag{13}
\]

The certificate proves the following outward-rounded enclosures for logarithms of the four total-error upper bounds in (3):

| Output contribution | Enclosure for its logarithmic bound |
|---|---:|
| Raw completion | [-225691346, -225691345] |
| Low-band solve | [-184592479, -184592478] |
| Induced anchor | [-40586431, -40586430] |
| Direct remote anchor | [-91743828, -91743827] |

Consequently the complete initial error is less than `exp(-40000000)`, in particular less than `1/8`. The second moment inequality in (8), including all finite logarithmic losses, has margin in `[648276,648277]`. The first moment-reserve inequality has margin in `[88329524,88329525]`.

The other checks include the reference invariant at every `e>=T`, the required mass-increment and moment reserves via the quoted lemmas, the uniform tail inequalities, the full tail error budget, and the strict gap-violation threshold. The initial number of spin rows is 21. The parameter certificate does not list actual quadrature nodes or compute their exact integer mass branches.

The new kappa is larger than the selected value by the exact factor `14073.7488355328`. At fixed starting `b=2`, the central-charge scale is correspondingly smaller, and the initial degree is reduced by a factor `268.435456`. Even forty million matched moments is not a claim of practical full-cell evaluation.

### Persistence for every larger K

Set `a=r*a0` with `r>=1`, keeping kappa and the auxiliaries fixed. Then `b,T,U,x` scale by r, while

\[
W(r)\le rW_0,\quad B(r)\le rB_0,\quad
\rho_*(r)\ge\rho_*(1),\quad k(r)\ge rk_0-1.
\]

The positive exponential costs in each term of (3) are at most r times their starting values. The negative decay uses the uniform lower bound

\[
\sqrt{a(r)B(r)}\ge r\sqrt{a_0(2U_0)}.
\]

The common polynomial prefactor grows at most as `r^4`. For each term its logarithm is bounded by

\[
rS_i+\log A_i+\log\rho_*(1)+4\log r,
\tag{14}
\]

where

\[
\begin{aligned}
S_i={}&4\pi\sqrt{a_0W_0}+372000b_0-k_0\log\rho_*(1)
+c_i B_0-d_i\sqrt{a_0(2U_0)},\\
A_i={}&6608a_0W_0^2\sqrt{a_0B_0}\,m_i,\\
(c_i,d_i,m_i)={}&
(0,7-\gamma,128),\quad
(51118,7-\gamma,1),\\
& (230230,7-\gamma,1),\quad
(371116,7\sqrt2-\gamma,\sqrt2).
\end{aligned}
\]

Using `log r<=r`, the certificate checks the stronger inequalities

\[
S_i+\log A_i+\log\rho_*(1)+4+\log32<0.
\tag{15}
\]

Each term is therefore less than `1/32` for all `r>=1`. Their sum stays below `1/8`.

For the remaining reference/moment/tail tests, the leading positive quantities scale by r while each logarithmic loss grows at most by `q log r`. The checked starting margins exceed the corresponding q (`2,3/2,5,6,6,12`). Since `log r<=r-1`, all these inequalities persist. The cited tail derivative arguments then cover every subsequent energy `L>=T`, not just an energy grid.

This establishes the parameter-domain statement for every integer `K>=K0`, conditional on the analytic inputs. In that family b grows with K; only the starting member has b=2.

## 9. Reproducibility and what the certificate means

Run from this directory:

```sh
python certify_kappa.py --output certificate.json
python analyze_thresholds.py
```

Only the Python standard library is required. The routines use:

- rational square-root enclosures from integer square roots;
- the positive atanh series with an explicit tail for logarithms;
- Machin's identity and alternating-series enclosures for pi;
- monotonic rational bisection for the threshold roots.

No binary floating-point arithmetic is used to decide the certificate inequalities. The displayed large margins are rounded outward to integers. The threshold decimal endpoints are likewise rounded outward from exact interval results.

The source blob hashes in the JSON are metadata retrieved from GitHub, not source-content hashes freshly recalculated by these scripts. The scripts verify the transcribed numerical implications. They do not fetch the repository, validate the source files, formally prove the foundational lemmas, or construct the spectrum. Files specific to the repository's adopted collision-avoiding spectrum have not been replaced, and its earlier low-energy counts must not be assigned to the new tuple.

## 10. Why this is not a sharp upper bound

The factor `exp(230230 B)` that controls the active induced-anchor estimate is a conservative operator/anchor bound. Equation (11) is limited by that estimate, not by an exhibited negative moment, a singular inverse, a contradiction to modular invariance, or a failure of the actual construction.

Obtaining an intrinsic maximum would require control of the actual errors or matching obstructions, not merely a better root of a sufficient inequality. The ingredients still admitting improvement include the true large-B inverse and anchor growth, the source variation estimate, the polynomial extrapolation and degree tradeoff, and the chosen error majorant. The current analysis makes no claim that `7.14e-13` is the best endpoint obtainable after changing those choices.

For comparison, [S7] proves an asymptotic Virasoro gap bound with slope `mu*=0.1176008...`, implying the necessary constraint `kappa<=12mu*-1`, approximately `0.41121`. This applies to the narrower spectra in [S1] because they also satisfy the positive spinless modular crossing problem. The presence of an auxiliary theta contribution does not promote the spectrum to the different `U(1)^c` character problem. This comparison is a verified available necessary bound, not a claim that it is the sharp or latest possible bound for the construction.

**Bottom line:** the old selected kappa is far below what these same analytical ingredients can certify. A fixed kappa of `5e-13` has a fully checked finite parameter certificate, and an explicit restricted sufficient-domain optimization reaches a supremum near `7.14147e-13`. The actual optimal construction upper bound remains undetermined by this analysis.
