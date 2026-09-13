# Large-c modular bootstrap: research survey

**Research date:** 9 September 2026. **Language:** English.

**Scope:** unitary, compact, bosonic two-dimensional CFTs, primarily the nonholomorphic torus partition function and its large-central-charge limit. Supersymmetric indices, rational-character classification, and deformed CFTs are outside the main scope. This is a selective literature survey with checks of key formulas and assumptions, not an exhaustive proof review. Bibliographic keys refer to [references.bib](../references.bib); stronger claims requiring qualification are discussed in the [source audit](source-audit.md).

## 1. What the field has established

Large-c modular bootstrap addresses two related questions: how sparse a consistent low-energy spectrum can be, and how much of the high-energy spectrum follows from that sparsity. The second question has particularly strong answers: sparse large-c CFTs exhibit universal leading thermodynamics and a controlled Cardy regime. The first remains sensitive to the precise bootstrap problem, positivity requirements, and order of limits.

The useful starting points are:

- **General Virasoro dimension-gap bounds:** Hellerman's analytic slope is 1/6; Hartman–Mazáč–Rastelli improve it to approximately 1/8.503. High-order spinless numerical bootstrap suggests a slope near 1/9.08, with an explicit finite-c bound discussed below. These statements have different proof status. [Hellerman](https://arxiv.org/abs/0902.2790), [HMR](https://arxiv.org/abs/1905.01319), [AJHT](https://arxiv.org/abs/1903.06272).
- **Sparse-spectrum thermodynamics:** HKS establishes the nonrotating result. Dey–Pal–Qiao proves the rotating version under the original dimension- and twist-sparseness conditions, sharpening the earlier assumptions. [HKS](https://arxiv.org/abs/1405.5137), [DPQ](https://arxiv.org/abs/2410.18174).
- **Spin and twist:** lightcone modular bootstrap constrains a different limit from the dimension-gap problem. Recent rigorous results control increasingly fine spectral windows, but a fixed-c theorem is not automatically uniform as c grows. [PQR 2022](https://arxiv.org/abs/2212.04893), [PQR 2025](https://arxiv.org/abs/2505.02897).
- **Additional constraints matter:** integer degeneracies, spin quantization, and higher-genus consistency can remove formal torus solutions. An allowed torus spectrum is only a necessary part of a CFT construction. [Fitzpatrick–Li](https://arxiv.org/abs/2308.08725), [Chiang et al.](https://arxiv.org/abs/2308.11692), [Henriksson–Kakkar–McPeak](https://arxiv.org/abs/2205.00025).

## 2. Conventions and distinctions

Set

$$
c_L=c_R=c>1,\qquad c_{\rm tot}=2c,\qquad
\Delta=h+\bar h,\qquad J=h-\bar h\in\mathbb Z,
$$

and define twist by

$$t=\Delta-|J|=2\min(h,\bar h).$$

On a spatial circle of circumference 2π,

$$
Z(\beta)=\operatorname{Tr}e^{-\beta(\Delta-c/12)},\qquad
Z(\beta)=Z(4\pi^2/\beta).
$$

Thus the cylinder energy is E=Δ−c/12. The classical nonrotating massless-BTZ threshold is Δ=c/12. The threshold (c−1)/12 encountered in Virasoro-primary formulas contains a character shift; the distinction matters for O(1) questions.

For c>1 the nonvacuum and vacuum Virasoro characters are

$$
\chi_h(\tau)=\frac{q^{h-(c-1)/24}}{\eta(\tau)}\quad(h>0),\qquad
\chi_0(\tau)=\frac{q^{-(c-1)/24}(1-q)}{\eta(\tau)}.
$$

The vacuum subtraction and the choice of character algebra must be retained when transferring functionals between problems. See [Collier–Lin–Yin](https://arxiv.org/abs/1608.06241) and [HMR](https://arxiv.org/abs/1905.01319).

| Quantity or setup | Meaning | Common confusion |
|---|---|---|
| Dimension gap Δ₁ | Lowest nonidentity primary dimension, allowing every spin | A dimension-gap bound need not locate a scalar |
| Scalar gap | Lowest nonidentity primary with J=0 | It is not the spinless-bootstrap gap |
| Twist gap | Infimum of t over nonidentity Virasoro primaries | Large spin and small twist can coexist with large dimension |
| Spinless bootstrap | Restrict to zero angular potential and sum over spins | It does not impose J=0 on the spectrum |
| Spinning bootstrap | Retain angular dependence and integer spin | Truncated spin checks require tail control |
| U(1)^c primary gap | Gap relative to the current algebra | The currents themselves are light Virasoro primaries |
| Sparse large-c family | Controlled growth of light-state multiplicities | Large c or a large gap alone does not specify all needed sparsity bounds |

Here compactness means a discrete spectrum with finite degeneracies and a normalizable vacuum. When a result also excludes nontrivial chiral primaries, that assumption is stated separately.

## 3. Dimension-gap bounds and their large-c limit

Write modular crossing as

$$F_{\rm vac}+\sum_{h,\bar h}d_{h,\bar h}F_{h,\bar h}=0,\qquad d_{h,\bar h}\geq0.$$

A linear functional excludes a proposed spectrum if its action on the vacuum is strictly positive and its action on every permitted nonvacuum contribution is nonnegative. This sign convention makes the contradiction explicit. Derivatives at the S-fixed point τ=i give a finite-dimensional search; semidefinite programming enforces positivity on continuous ranges of dimensions. [Friedan–Keller](https://arxiv.org/abs/1307.6562).

| Work | Result in the convention c_L=c_R=c | Status and scope |
|---|---|---|
| Hellerman, 2009 | Δ₁<c/6+0.473695… | Analytic bound; the original derivation assumes no extended chiral algebra, a unitary discrete spectrum, and c_L,c_R>1 |
| Friedan–Keller, 2013 | Systematic derivative-functional improvement at finite c | Numerical/analytic framework; fixed derivative order must not be confused with the fully optimized large-c limit |
| Collier–Lin–Yin, 2016/2018 | Stronger spinning, scalar, twist-conditioned, and degeneracy bounds | Foundational finite-c numerical map; not a proof of a sharp asymptotic slope |
| Hartman–Mazáč–Rastelli, 2019 | limsup Δ₁/c≤0.1176008…=1/8.503345… | Analytically proved asymptotic Virasoro upper bound |
| Afkhami-Jeddi–Hartman–Tajdini, 2019 | Fit B(c)≈c/9.08+0.439 log c−0.896 | Numerical extrapolation of the optimized spinless bound; not an analytic asymptotic theorem |

Sources: [Hellerman](https://arxiv.org/abs/0902.2790), [Friedan–Keller](https://arxiv.org/abs/1307.6562), [CLY](https://arxiv.org/abs/1608.06241), [HMR, §7](https://arxiv.org/abs/1905.01319), [AJHT](https://arxiv.org/abs/1903.06272).

AJHT also gives a nonextrapolated numerical point at c=1800 and truncation parameter P=2310, with bound B=c/8.956. This finite computation and the fitted limiting slope are different statements. [AJHT, §5.2, Eqs. (5.1)–(5.2), Table 1](https://arxiv.org/abs/1903.06272).

Numerically, 1/6≈0.16667, 1/8.503345≈0.1176008, 1/9.08≈0.11013, whereas 1/12≈0.08333. These results leave room above the BTZ threshold. They do not establish the existence of a theory saturating a bound, and they do not by themselves rule out a putative pure-gravity spectrum.

### Why the order of limits is central

For explicit primal and polynomial definitions of the optimum and a quantified conjecture, see [A precise conjecture for the optimal large-c bound](optimal-bound-conjecture.md).

Let B_Λ(c) be the upper bound at derivative order Λ. A fit to B_Λ(c)/c at fixed Λ need not determine

$$\lim_{c\to\infty}\frac{\lim_{\Lambda\to\infty}B_\Lambda(c)}{c}.$$

At fixed derivative order the Friedan–Keller large-c bound retains the slope 1/6. Higher c therefore requires increasing the derivative order to resolve the improved optimum. [Friedan–Keller, §3.2](https://arxiv.org/abs/1307.6562). AJHT's method solves truncated extremal equations and reconstructs a dual functional; exclusion requires its positivity, not merely a solution of the truncated equations. [AJHT, §§3.2–3.4](https://arxiv.org/abs/1903.06272).

Finite numerical exclusions should be distinguished from rigorous interval-certified certificates. For a new calculation, retain the functional, normalization, precision, positivity domain, and any spin-tail argument so another calculation can independently check it.

### Sphere packing: a controlled comparison problem

The U(1)^c×U(1)^c spinless bootstrap corresponds exactly to a Fourier-odd sign-uncertainty problem in dimension d=2c, with Δ=r²/2. It is closely connected to Cohn–Elkies sphere-packing bounds. HMR also constructs Virasoro functionals, where the vacuum and descendant contributions differ. [HMR](https://arxiv.org/abs/1905.01319).

Afkhami-Jeddi–Cohn–Hartman–de Laat–Tajdini studies its numerical asymptotics and finite-d sharpness. A subtle qualification appears in §2.3: equality with the full Cohn–Elkies optimum at every finite d requires a conjectural lifting of the Fourier-odd function. Its U(1)^c result must not replace the Virasoro coefficient 1/9.08. [AJCHdLT](https://arxiv.org/abs/2006.02560).

**2026 update:** Chapter 1 of *Ten Advances in Mathematics and Theoretical Computer Science* gives exact Cohn–Elkies and Fourier sign-uncertainty asymptotics. The latter yields the U(1)^c spinless LP optimum:

$$\lim_{c\to\infty}\frac{\Delta^{\mathrm{LP},U(1)}_1(c)}{c}=\frac1{\pi^2}\approx0.101321.$$

Status: **2026 manuscript theorem**, not independently proof-audited here. This determines the bounding method's strength, not existence of saturating CFTs or a Virasoro improvement. [Primary manuscript, Chapter 1, Theorems 1.1–1.2](https://cdn.openai.com/pdf/ten-proofs-oai.pdf), [AJCHdLT, Conjecture 3.2](https://arxiv.org/abs/2006.02560). See the [source audit](source-audit.md).

## 4. Sparse spectra, universal free energy, and Cardy asymptotics

### Nonrotating thermodynamics

HKS divides the spectrum at Δ=c/12+ε, with fixed ε>0, and assumes sufficiently slow growth of light-state degeneracies. At leading exponential order the familiar condition is schematically ρ_light(Δ)≲exp(2πΔ), interpreted through spectral counts or a light-sector Laplace sum. Under uniform O(1) control of that sum at each fixed β>2π,

$$
\log Z(\beta)=\frac{c}{12}\max\left(\beta,\frac{4\pi^2}{\beta}\right)+O(1),
\qquad \beta\neq2\pi.
$$

The change of dominant term at β=2π matches the Hawking–Page transition. Weaker leading-exponential assumptions generally justify only an o(c) remainder. This is a theorem about suitably sparse families, not all large-c CFTs. [HKS, §§2–3](https://arxiv.org/abs/1405.5137).

The resulting averaged entropy is

$$
S(\Delta)=2\pi\sqrt{\frac{c}{3}\left(\Delta-\frac{c}{12}\right)}+o(c)
$$

for fixed Δ/c>1/6. In particular, HKS does **not** prove this throughout c/12<Δ<c/6. The saddle lies at β*=π√(c/(3E)); β*<2π requires E>c/12, explaining the threshold. [HKS](https://arxiv.org/abs/1405.5137), [Mukhametzhanov–Zhiboedov, §7](https://arxiv.org/abs/1904.06359).

### Angular potential and the 2024/2025 advance

For independent positive inverse temperatures,

$$
Z(\beta_L,\beta_R)=\operatorname{Tr}
e^{-\beta_L(h-c/24)-\beta_R(\bar h-c/24)}.
$$

The expected leading result is

$$
\log Z=\frac{c}{24}\max\left[
\beta_L+\beta_R,\frac{4\pi^2}{\beta_L}+\frac{4\pi^2}{\beta_R}
\right]+O(1),\qquad \beta_L\beta_R\neq4\pi^2.
$$

Anous–Mahajan–Shaghoulian uses the SP fixed locus to prove universality under strengthened twist sparseness, extending the argument beyond parity-invariant theories through an auxiliary partition function. [AMS](https://arxiv.org/abs/1803.04938).

Dey–Pal–Qiao proves the original HKS conjecture with dimension sparseness below c/12+ε and twist sparseness below c/12. Its finite-c inequalities provide explicit control and avoid adding ε to the twist cutoff. A Virasoro-primary formulation uses the shifted cutoff (c−1)/12. Precise uniform bounds are part of the assumptions; “sparse” should not be left undefined in an application. [DPQ, §§2.3, 4; Theorem 4.1 and Corollary 4.2](https://arxiv.org/abs/2410.18174).

### From a partition function to actual spectral counts

A discrete spectrum has a distributional density; a smooth Cardy expression cannot hold pointwise at every Δ. Mukhametzhanov–Zhiboedov establishes upper and lower bounds for counts in energy windows with controlled errors, including holographic large-c regimes. Window width and the scaling of its center are essential data. This is the right framework for turning canonical universality into microcanonical statements. [MZ](https://arxiv.org/abs/1904.06359).

Removing Virasoro descendants changes the effective character exponent from c to c−1. It does not license replacing every c by c−1 in an all-state thermodynamic theorem: vacuum factors, prefactors, and the sparseness assumption must be transformed together.

## 5. Spin, twist, and near-extremal physics

At positive Virasoro twist gap, modular crossing forces a large-spin accumulation at t=(c−1)/12. Pal–Qiao–Rychkov gives a rigorous treatment of twist accumulation in both the lightcone and modular bootstrap. The hypothesis excludes nonidentity chiral primaries, which would have t=0. The safe gap statement is an infimum bound; an accumulation point need not be attained by a finite-spin operator. [PQR 2022](https://arxiv.org/abs/2212.04893).

Benjamin–Ooguri–Shao–Wang studies the vacuum contribution in the lightcone modular limit and its negative density near extremality for odd spins. This motivates the stronger conjectural bound t_gap≤(c−1)/16 and restrictions on pure AdS₃ gravity. The stronger 1/16 statement should be distinguished from the rigorous accumulation result at 1/12. A negativity in a particular modular completion is not, by itself, a proof that every completion is impossible. [BOSW](https://arxiv.org/abs/1906.04184).

Di Ubaldo–Perlmutter constructs a positive modular-invariant spectral density at sufficiently large c by adding special spinning states. The dimension gap remains (c−1)/12 while the added states have twist (c−1)/16. The continuous black-hole spectrum and missing full CFT data prevent interpreting this as a construction of a compact CFT, but it illustrates the distinction between dimension and twist constraints. [Stringy unitarity](https://arxiv.org/abs/2308.01787).

Ghosh–Maxfield–Turiaci relates near-extremal rotating BTZ physics to a Schwarzian sector using the Virasoro modular transform. This probes one chiral energy close to its threshold while the other is large. Their grand-canonical limit has β_L=O(c) and β_R sufficiently small; potentially large c-dependent prefactors make uniform vacuum dominance an additional issue. [GMT, §§2.2–2.3](https://arxiv.org/abs/1912.07654).

Pal–Qiao proves near-extremal spectral bounds at each sufficiently large integer spin. At fixed c, a window of width O(J^(−1/2) log J) around the twist-accumulation point contains primaries with leading entropy 2π√((c−1)J/6). Their large-c theorem requires a twist gap growing linearly with c and a uniform bound on the partition function relative to its vacuum contribution; its regime is J≫c³. It does not establish the entire fixed-spin Schwarzian crossover. [Pal–Qiao, §4](https://arxiv.org/abs/2307.02587).

The 2025 work *Universality of the microcanonical entropy at large spin*, by Pal–Qiao–van Rees, controls spectra at **each integer spin**, with smearing only in twist. Under a unique normalizable vacuum, modular invariance, c>1, and positive twist gap, it obtains universal behavior on and above the accumulation threshold; suitable smooth windows can shrink as J^(−1/4+ε). Its large-spin theorem is at fixed c, and its discussion leaves a uniform large-c extension open. The window statement covers a broader twist region than the narrower near-accumulation window in Pal–Qiao. [PQR 2025, §5](https://arxiv.org/abs/2505.02897).

For a large-c project, write down the joint scaling of c, J, the twist distance from (c−1)/12, and the smearing width before applying any of these results. Interchanging these limits can erase the error control that makes a theorem useful.

## 6. Methods beyond the traditional gap functional

### Moment geometry and integrality

Chiang et al. formulates modular constraints as moment problems with Hankel-matrix positivity. The approach treats spin without a finite spin cutoff and can reach high c at fixed derivative order. It also identifies bounded regions of partition-function data above a critical gap between (c−1)/12 and c/12. That critical gap is a threshold for boundedness of allowed data, not the maximal allowed spectral gap. The low-order integrality analysis does not settle the effect of integrality at large c. [Geometry, §§4–5](https://arxiv.org/abs/2308.11692).

Fitzpatrick–Li imposes integer multiplicities through two-sided degeneracy bounds. Examples improve the c=3 U(1)^c bootstrap with an additional spectral assumption and eliminate many extremal Virasoro candidates at small c. This establishes that positivity alone can admit unphysical solutions; it does not establish a new asymptotic large-c coefficient. [Integrality](https://arxiv.org/abs/2308.08725).

### Harmonic analysis and the scalar problem

Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter decomposes suitably regularized partition functions into Laplacian eigenfunctions on the modular fundamental domain. This provides a complementary way to organize modular invariance and separates information invisible to simple zero-angular-potential manipulations. [Harmonic analysis](https://arxiv.org/abs/2107.10744).

Benjamin–Chang derives a scalar-only crossing equation for U(1)^c theories. At four derivatives its large-c bound numerically behaves as Δ_scalar≈c²/(4π²)+O(c), but this is not the optimized large-c scalar-gap asymptotic. The authors explicitly identify derivative convergence and large-c extrapolation as obstacles; extending the construction to Virasoro-only theories also raises convergence issues. This is an especially clear example of why scalar and spinless bootstrap must be distinguished. [Scalar bootstrap, §§3.3–4](https://arxiv.org/abs/2208.02259).

### Narain theories as benchmarks

The Narain ensemble admits an exact averaged partition function via the Siegel–Weil formula. An averaging argument proves the existence of U(1)^c-primary gaps at least (1−o(1))c/(2πe). This is an existence lower bound on the largest achievable gap, whereas bootstrap provides upper bounds. It does not construct large Virasoro gaps: these theories contain currents. [Afkhami-Jeddi–Cohn–Hartman–Tajdini, §4.5](https://arxiv.org/abs/2006.04839).

Maloney–Witten develops the ensemble interpretation and its higher-genus extension. The bulk comparison involves an abelian gauge sector rather than pure Einstein gravity. An ensemble average can have a continuous density while each constituent CFT has a discrete spectrum. [Maloney–Witten](https://arxiv.org/abs/2006.04855).

Higher-genus code-CFT studies explicitly show that genus-one data can miss distinctions between theories and that genus-two modular constraints remove candidates. These are controlled examples of the additional consistency information needed beyond a torus spectrum. [Henriksson–Kakkar–McPeak](https://arxiv.org/abs/2205.00025).

### Direct searches for candidate spectra, 2026

Benjamin–Fitzpatrick–Li–Thaler minimizes a modular-invariance loss using a singular-value-based optimizer, Sven, and estimates spectral-truncation uncertainty. The paper's demonstrations concern c close to 1, including candidate truncated spectra in 1<c<8/7. These are candidates for modular solutions, not established new CFTs or new large-c bounds. The method offers a possible complement to exclusion-based bootstrap; its large-c performance remains to be demonstrated. [Paper](https://arxiv.org/abs/2604.01275); the authors link a [Mathematica implementation](https://github.com/jdthaler/modular-bootstrap).

## 7. Research directions suggested by this survey

The following are proposed directions, not established results or claims of novelty.

| Direction | Concrete first deliverable | Main obstacle |
|---|---|---|
| Control the optimized Virasoro large-c limit | Reproduce selected AJHT bounds and tabulate convergence in both c and derivative order | Nonuniform truncation and high precision |
| Compare analytic and moment methods | Derive the same low-order crossing constraints in both conventions | Vacuum subtraction and the exact positivity domain |
| Improve scalar-only large-c bounds | Reproduce the four-derivative Benjamin–Chang asymptotic, then vary derivative order with c | Slow convergence and Virasoro regularization |
| Test the role of integrality | Compare identical finite-c truncations with and without integer multiplicity constraints | Nonconvexity; small-c improvements need not persist |
| Make near-extremal results uniform in c | Track constants in twist-smeared fixed-spin estimates for a specified CFT family | Uniform twist-gap/sparseness assumptions and joint limits |
| Add consistency beyond genus one | Test an extremal candidate against a tractable genus-two or correlator constraint | OPE information and higher-genus blocks |

For this project, the most useful first track is a **reproducible comparison of large-c gap problems**: Virasoro versus U(1)^c, spinless versus scalar-only, and fixed versus increasing derivative order. It would clarify which apparent barriers are intrinsic to a relaxation and which result from insufficient convergence. A separate analytic track could study uniform large-c versions of the recent spin-resolved Tauberian bounds.

## 8. Suggested reading route

1. **Formulation:** Hellerman → Friedan–Keller → Collier–Lin–Yin. Fix the central-charge convention and positivity logic first.
2. **Large-c gap problem:** AJHT → HMR → AJCHdLT. Compare numerical extrapolation, analytic functionals, and the U(1)^c sphere-packing problem.
3. **Holographic thermodynamics:** HKS → Mukhametzhanov–Zhiboedov → AMS → Dey–Pal–Qiao. Track the improvement in assumptions and error control.
4. **Spin and extremality:** BOSW → GMT → PQR 2022 → Pal–Qiao → PQR 2025. Keep fixed-c and joint large-c limits separate.
5. **Alternative constraints:** harmonic analysis → scalar bootstrap → integrality and moment geometry → the 2026 direct-search method.

All cited papers are listed with reusable keys in [references.bib](../references.bib). The [source audit](source-audit.md) records why several stronger claims are not incorporated as established universal theorems.
