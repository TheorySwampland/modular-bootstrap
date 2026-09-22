# Conjecture D, round 12: a closer finite point and a barrier for the current rate certificate

Date: 17 September 2026.

## 0. What this round does—and does not—establish

Use the project's conventions

\[
a=(c-1)/12=100K/31,\qquad b=\kappa a,\qquad c_L=c_R=c.
\]

**No larger asymptotic open-family endpoint is proved in this round.** The preceding endpoint

\[
\kappa_{11}=\frac{5\sqrt5-11}{2}=0.090169943749474241\ldots
\]

remains the strongest open-family conclusion inherited here. It is not a spectral impossibility bound.

There are two concrete results:

1. A fully specified, finite sufficient tuple with
   \[
   \boxed{\kappa=\frac{901699}{10^7}=0.0901699}
   \]
   is checked, conditional on the same substantive analytic premises as round 11. This increases the earlier *explicit finite value* 0.09, not its already proved limiting endpoint. The distance to that endpoint is approximately \(4.3749474\times10^{-8}\).
2. A precisely scoped rate-model proposition shows why merely changing the protecting shape, while retaining a global square-root bandwidth, an absolute source norm, and the minimum exterior vacuum action, cannot enlarge that endpoint. A separate entire-function example explains why a coefficient below \(4\pi\) cannot follow from exponential type and high-interval norms alone. Neither result is an obstruction for the actual modular operator or all torus spectra.

The fixed finite tuple is

\[
\begin{gathered}
\kappa=901699/10^7,\qquad a_0=2\cdot10^{20},\qquad
K_0=62000000000000000000,\\
\beta=11803397/50000000=0.23606794,\qquad
q=125663717/10^7=12.5663717,\\
h=62831853/10^7=6.2831853,\qquad
\ell=6283185305/10^9=6.283185305.
\end{gathered}
\tag{0.1}
\]

The resulting scales are

\[
\begin{gathered}
b=18033980000000000000,\qquad
B_{\rm gap}=47213588000000000000,\\
k_{\rm first}=13954174720000000000000,\qquad
\#\{\text{initial fronts at }b\}=36067960000000000001.
\end{gathered}
\tag{0.2}
\]

Every integer \(K\ge K_0\), with the same fixed \(\kappa,\beta,q,h,\ell\) and anchor geometry, satisfies the numerical conditions. The entire gap error is bounded by

\[
\boxed{\mathcal E_{\rm gap}<\exp(-70000000000000)<1/4.}
\tag{0.3}
\]

The rational upper enclosure of its logarithm is approximately
\(-71461425622730.4380900\). The fixed-geometry rate has its first zero at

\[
\kappa_{\rm fixed}=0.0901699276299592072307500087\ldots.
\tag{0.4}
\]

This is below \(\kappa_{11}\). The distinction between the finite point, the fixed-geometry root, and the unchanged open-family supremum is maintained throughout.

### Logical and computational scope

The substantive premises are the canonical continued kernel and its all-spin arithmetic bound, the full positive-compression/Gram identity, the rectangular-band quantitative inverse used in round 11, its ordinary-measure transfer, and the signed prescribed-count quadrature and complete modular-limit framework. This round does not independently prove those premises.

The shaped domain is unchanged, but the high anchor intervals are longer. Their normalization is rechecked for the new anchor. No former spectrum is identified with this one. No source mass, ceiling, moment, node, inverse matrix, spectral level, or effective all-m query is calculated. The much larger starting K is a sufficient choice, not a minimum or a computational speedup.

The exact-rational verifier passes **131 numerical comparisons** at its two supplied arithmetic precisions. These verify constants in the written conditional argument, not operator identities by numerical sampling and not a formalized proof.

## 1. Inputs, preservation, and current sources

The complete preceding archive is retained unchanged in `inputs/kappa_round11/`, including its embedded rounds and verifiers. The prior round-11 certificate and its full embedded replay were run successfully. Byte comparisons against the original round-11 archive are recorded separately. A replay is not independent mathematical verification of a preceding analytic lemma.

The full round-11 analysis was read through Files. The repository's primitive real-kernel, Hilbert-weight and operator-norm statements were also reread through GitHub:

- `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md`, Git blob `a97d926fa304eea10732d4c815cfd02d9cd8b92a`, especially GI3--GI8.

Other primitive source versions remain those in the preceding source ledgers. No repository write or adopted-instance change is made.

The elementary external checks were NIST DLMF 18.5.1 and 4.28:

- https://dlmf.nist.gov/18.5
- https://dlmf.nist.gov/4.28

Only the explicit Chebyshev and hyperbolic representations are used; their needed consequences are derived in the inherited notes or below.

## 2. Keep the constant-action region; sharpen the finite propagation geometry

Write

\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},\qquad
\Omega_B=\{E>0,\ E\ge|J|,\ \mathcal S(E,J)\le2\sqrt B\}.
\]

Its row boundaries are

\[
\tau_J=B+\frac{J^2}{4B},\qquad |J|\le2B.
\tag{2.1}
\]

All upper and spin-edge atoms remain in the ordinary measure domain; a degenerate Hilbert row at \(|J|=2B\) is not a reason to discard its possible boundary atom.

The inherited shaped compression argument supplies, for \(B\ge B_*=10^6\),

\[
P_{\Omega_B}\succeq e^{-50.6B}I,\qquad
\|T_{\Omega_B}\|_{\mathrm{TV}\to\mathrm{TV}},\
\|T_{\Omega_B}\|_{c\to c}\le e^{50.8B}.
\tag{2.2}
\]

These are the same bounds as round 11. Compressing the operator and then inverting it is not the same as restricting the inverse of the larger rectangle.

Choose the new **fixed** geometry

\[
H=10^{12},\quad M=H^2=10^{24},\quad
\rho=1001/1000,\quad A_0=(H+1)/(H-1),
\tag{2.3}
\]

\[
n_0=6283185800000,\quad n_{\rm bar}=9000000000000,\quad
G_0=6280046069.
\tag{2.4}
\]

The new anchor uses each interval \([\tau_J,M\tau_J]\). The domain, kernel and low inverse have not changed; the anchor generally has.

### 2.1 Rechecked complex estimates

On the parameter-\(\rho\) ellipse over \([1,M]\), the left-endpoint regime and

\[
4\pi Y=2\pi\sqrt{M-1}(\sqrt\rho-1/\sqrt\rho)<G_0
\]

hold. For \(s_J=\sqrt{\tau_J/B}\in[1,\sqrt2]\), the same intact-bracket calculation, now with the larger modulus, gives the safe prefactor

\[
|Q_{jJ}(e,\tau_Jz)|\le10^{28}Be\,e^{G_0Bs_J}
\quad ((e,j)\in\Omega_B).
\tag{2.5}
\]

The central term is separately bounded and vanishes at scalar output; the factor e makes integration against \(de/e\) legitimate. Its threshold-weighted column norm is at most \(10^{30}B^4e^{G_0Bs_J}\).

Separating the exceptional scalar square root before asserting energy-entireness, one obtains

\[
\zeta_\Omega(\tau_Jz,J)=A_J(z)+\mathbf1_{J=0}c\sqrt z,
\qquad \sup|A_J|\le e^{G_0Bs_J+54B}.
\tag{2.6}
\]

For a Hilbert vector f on \(\Omega_B\), measured by
\(Q_f=\langle f,P_\Omega f\rangle\), its analytic output part satisfies

\[
\sup|A_{f,J}|\le e^{G_0Bs_J+28B}\sqrt{Q_f}.
\tag{2.7}
\]

The additive rates 54 and 28 are unchanged. The new polynomial absorptions are verified at \(B_*\) and extended by their logarithmic derivatives.

### 2.2 Reconstruction and the new normalization

For \(F=A+c\sqrt z\), approximate only A by \(p_N\), set
\(q_N(s)=p_N(s^2)+cs\) and \(r_N=(2z\partial_z-1)p_N\). The exact identity

\[
p_N(z)+c\sqrt z=\sqrt z\,q_N(1)
-\frac{\sqrt z}{2}\int_z^1r_N(v)v^{-3/2}\,dv
\]

preserves target-dependent extrapolation. At zero it is read by a continuous limit; the bare integral is not asserted convergent there. Let

\[
A(t)=\frac{\sqrt{M-t}+\sqrt{1-t}}{\sqrt{M-t}-\sqrt{1-t}},
\quad \log A(t)\le\frac{2\sqrt{1-t}}{\sqrt{M-1}}.
\]

With \(n=N+1\), observed square-root-coordinate norm \(\Delta\), and ellipse bound \(\mathcal M\), the new elementary coefficient bound is

\[
\sup_{[t,1]}|F|\le
2\cdot10^{12}n^4A(t)^N\Delta
+5\cdot10^{21}n^4\mathcal M(A(t)/\rho)^N.
\tag{2.8}
\]

Indeed the high-interval Chebyshev remainder in L2 costs at most
\(2000\sqrt H\,\mathcal M\rho^{-N}=2\cdot10^9\mathcal M\rho^{-N}\); polynomial differentiation costs \((H+1)n^4\), and the target remainder coefficient is less than 2002.

Take

\[
N_J=\lceil n_0\sqrt{B\tau_J}\rceil,\quad n_J\le n_{\rm bar}B.
\]

The scalar target at zero still has value -1, but its normalization now uses the **new** high interval. Applying (2.8) before normalization gives

\[
I_\Omega\ge
\left[H(4\cdot10^{12})^2(n_{\rm bar}B)^8
 A_0^{2\lceil n_0B\rceil}\right]^{-1}
\ge e^{-25.2B}.
\tag{2.9}
\]

The normalized truncation tail has strictly positive rate

\[
n_0\log(\rho/A_0)-G_0-54-12.6>100.
\]

The energy-evaluation tail has still more margin. Thus all rows, including closed-band edge targets, obey

\[
\frac{|\zeta_\Omega(E,J)|}{\sqrt{I_\Omega}}
\le10^{71}B^4e^{q\sqrt{B^2-BE+J^2/4}},
\tag{2.10}
\]

\[
|(\mathcal Rf)_J(E)|\le10^{113}B^6
 e^{q\sqrt{B^2-BE+J^2/4}}\sqrt{Q_f},
\tag{2.11}
\]

where

\[
\frac{2n_0}{\sqrt{M-1}}=12.566371600000\ldots<q=12.5663717.
\]

For clarity, the threshold observation norm is at most \(10^6\sqrt{I_\Omega}\); the energy observation coefficient is bounded by \(2\cdot10^{47}B^{3/2}\). Both are updated for the new M, not copied from the smaller anchor. Same-interval approximation gives

\[
\sup_{J,E\in[\tau_J,M\tau_J]}|\zeta_\Omega(E,J)|
\le10^{19}B\sqrt{I_\Omega}.
\tag{2.12}
\]

### 2.3 Complete pointwise output: all larger-support costs retained

The new strip mass is less than 60, not the old 40. There are at most 5B rows, so

\[
\|\psi\|_{\rm TV}\le18\sqrt B\,I_\Omega^{-1/2},\quad
\|\psi\|_c\le110B\,I_\Omega^{-1/2}.
\]

The exact Schur-complement energy identity from round 11 still applies. For its local analytic-to-pointwise step, the rough low column is bounded by
\(10^{26}B^4I_\Omega^{-1/2}\). On the unit-interval ellipse the larger support requires local exponential rate 17800000000 and degree \(\lceil30000000000B\rceil\). These are proof truncations, not spectral quadrature degrees. The resulting pointwise constant is safely

\[
|(\mathcal R\theta)_j(e)|\le10^{94}B^4(e+2)^2I_\Omega^{-1/2}
\quad((e,j)\notin\Omega_B).
\]

The low solve's energy-duality identity and separate exterior pointwise conversion give coefficient \(10^{122}B^7\) against the weighted source norm. The threshold times induced-anchor coefficient is \(10^{165}B^8\); the direct-anchor coefficient is \(10^{90}B^5\).

Consequently the **complete** repair obeys

\[
\boxed{|r_\Omega[\nu]_j(e)|\le
10^{180}B^{10}(e+2)^2\mathcal W_B(\nu),}
\tag{2.13}
\]

\[
\mathcal W_B(\nu)=\sum_J\int_{\Omega_B}
 e^{q\sqrt{B^2-BE+J^2/4}}\,d|\nu_J|(E).
\]

All direct anchor rows and all prescribed atoms are included. Atomic input is smoothed before using the Hilbert energy identity. For the exterior low vector the embedding cutoff is \(\max(2B,e+1)\), not necessarily e+1.

For all \(B\ge B_*\), the numerical absorption

\[
10^{180}B^{10}\le e^{(13-q)B}
\]

also gives the usual unweighted bound \((e+2)^2e^{13B}\|\nu\|_{\rm TV}\). Therefore the changed anchor has the same conservative short-cell error budget after a new, explicit justification.

## 3. Finite gap opening and the more nearly sharp positive background

The exact delayed gap opening remains

\[
F_0=F_{\rm base}+\mathcal D_{\Omega_B}[\nu_b],
\quad \nu_b=-(\mu^{\rm base})_{0<E\le b},\quad B>b.
\]

The low unwanted theta atoms and continuum are removed exactly. On the rest of \(\Omega_B\), the baseline is unchanged. Outside it the error is (2.13).

The spin-resolved weighted source argument from round 11 applies with the new q. Its two sufficient monotonicity inequalities are checked at the new tuple:

\[
16\pi^2a(B-b)>q^2Bb,\qquad
16\pi^2aB(B-b)>q^2b^3.
\]

Hence

\[
\mathcal W_B(\nu_b)\le3301ab^2
 e^{4\pi\sqrt{ab}+q\sqrt{B(B-b)}}.
\]

For the positive background, take

\[
\sigma=1-10^{-11},\qquad d_0=10^{12}.
\]

The global elementary inequality
\(\sinh r\ge(r/d_0)e^{\sigma r}\) follows by splitting r<=1 and r>=1; the latter needs only \(d_0(1-\sigma)>3/e\).

Applied to the exact vacuum factorization, this proves for \(a\ge10^{12}\)

\[
q^{(1)}_{a,j}(e)\ge c_0(e^2-j^2)
 e^{\ell\sqrt a\mathcal S(e,j)},\qquad
c_0=\frac{2592}{10^{24}},\quad \ell=6.283185305.
\tag{3.1}
\]

The exact coefficient comparison is
\(\sigma\pi(1+\sqrt{1-2/10^{12}})>\ell\). The comparison exponent is h=6.2831853, strictly smaller by \(5\cdot10^{-9}\). No zero-margin positive-density lemma is invoked.

Set \(B=\beta a\). The complete gap bound is

\[
\mathcal E_{\rm gap}\le3301\cdot10^{180}ab^2B^{10}(2B+2)^2
 \exp\{a\Phi(\kappa,\beta;q,h)\},
\]

\[
\Phi=4\pi\sqrt\kappa+q\sqrt{\beta(\beta-\kappa)}-2h\sqrt\beta.
\tag{3.2}
\]

The entire exterior is included: for B<e<=2B use \(\mathcal S>2\sqrt B\); for e>=2B use \(\mathcal S\ge\sqrt{2e}\) and the monotonicity of the polynomial times its decaying exponential.

At (0.1) the full logarithmic bound, including the factor \(10^{180}B^{10}\), is

\[
-71461425622730.43809001699\ldots<-70000000000000.
\]

The vacuum-remainder ratio is <H/4 for all e>=b by the checked condition

\[
(h-\pi)\sqrt{2ab}>\log(2048ab).
\]

Thus the unprocessed reference starts with \(|q_0-q^{(1)}|\le H/2\).

## 4. Every later short cell and every larger K

For a short cell of width in [1/2,1], the action increment satisfies
\(\mathcal S(V,j)-\mathcal S(L,j)\le2\), including a spin opening. Let

\[
L_* =13\cdot10^{18},\qquad \eta=3\cdot10^{-9}.
\]

For every L>=L_*, exact comparisons give

\[
(\ell-h)\sqrt{2L}-2h\ge\eta\sqrt L.
\tag{4.1}
\]

The finite b in (0.2) exceeds L_*. The smaller positive prefactor c0 in (3.1) is propagated rather than ignored. In the xi-coordinate the positive-density coefficient can be bounded by \(1/(2\cdot10^{20})\). The inherited elementary polynomial inequalities therefore yield

\[
\mathcal L(p)\ge\frac1{\sqrt{L+1}}
\left[\frac{e^{\ell\sqrt a\mathcal S(L,j)}}{10^{25}n^6}
-3e^{h\sqrt a(\mathcal S(L,j)+2)}\right]\int p.
\tag{4.2}
\]

Here n=k+1 and \(k=\lceil64(a+L)\rceil\le66(a+L)-1\). Sufficient endpoint conditions are

\[
\eta\sqrt{ab}>\log(6\cdot10^{25})+6\log[66(a+b)],
\]

\[
\ell\sqrt{2ab}>\log(64\cdot10^{25})+\log(b+1)+11\log[66(a+b)].
\tag{4.3}
\]

They imply strictly positive moments and reserve

\[
\beta_{a,L}\ge
\frac{e^{\ell\sqrt a\mathcal S(L,j)}}{64\cdot10^{25}(L+1)n^{10}}>k+1/2.
\]

The derivatives are positive for every L>=b when \(\eta a>6\) and
\(\ell\sqrt{2aL}/2>12\). These numerical conditions are checked; no finite grid is substituted for the infinite energy range. The endpoint-density and half-interval mass-increase conditions are likewise included.

Use the same all-short-cell schedule, fronts \(\max(b,|j|)\), parameter \(B_{\rm cell}=L+2\), and exact prescribed-count quadrature. The newly justified unweighted exp(13B) estimate gives

\[
\text{relative cell error}\le e^{43(a+L)}2^{-k}
<\frac1{64}(L+2)^{-4}.
\]

This includes the new anchor's full direct support. The shell sum is at most 9/128, so the invariant closes. Local stabilization, integer multiplicities, complete thermal convergence and modularity follow under the named inherited framework.

The gap squeeze remains

\[
a+b\le\Delta_1\le a+b+1,
\qquad \frac{\Delta_1}{c}\longrightarrow\frac{1.0901699}{12}
=0.090847491666\ldots.
\]

Under a->r a for r>=1 the gap prefactor grows by at most 15 log r, while its strict negative exponent grows by r. Reference/moment/reserve logarithms grow by at most 2,6,12 log r. All positive linear coefficients dominate these losses at the starting tuple. Thus all K>=K0 are covered, not just the one instance.

This is not computationally practical. The gap anchor's upper support is bounded by \(2MB=9.4427176\cdot10^{43}\). The proof degrees and actual quadrature degrees are distinct, and neither has been executed as a moment or node calculation.

## 5. A rate-model barrier: what reshaping alone can no longer improve

This section is a statement **about a stated certificate model**, not about the true error or the existence of spectra. A lower bound on an upper-bound expression is not a lower bound on the actual error.

Consider a compact, downward-in-energy protecting region D, containing the desired rectangular gap. Suppose a certificate uses only:

1. the maximum action of its low domain to bound complex kernel growth;
2. a rowwise target-dependent extrapolation from the scalar boundary;
3. the absolute source variation (no cancellation between repairs);
4. the minimum action over the entire exterior to divide by the positive background.

Use fixed large-a scales

\[
E_{\mathrm{scalar\ boundary}}=\alpha a,\quad
\max_D\mathcal S=2\sqrt{pa},\quad
\inf_{D^c}\mathcal S=2\sqrt{ra}.
\]

Necessarily

\[
\kappa\le\alpha,\qquad r\le\alpha\le p.
\tag{5.1}
\]

The last inequalities already follow from the scalar row at its boundary. They do not require a particular parabolic shape.

In the most favorable limiting version of the stated certificate, scalar source energy b carries rate

\[
\mathcal F(\kappa;\alpha,p,r)
=4\pi\sqrt\kappa+4\pi\sqrt{p(\alpha-\kappa)}-4\pi\sqrt r.
\tag{5.2}
\]

The three terms are respectively scalar vacuum growth, the global-bandwidth extrapolation price, and exterior vacuum suppression. Taking q>4pi or h<2pi only worsens this limiting expression.

From (5.1),

\[
\boxed{\mathcal F\ge4\pi\left[
\sqrt\kappa+\sqrt{\alpha(\alpha-\kappa)}-\sqrt\alpha\right].}
\tag{5.3}
\]

Equality in the geometric comparison is achieved by a constant-action region, which has p=r=alpha. Thus that shape is already optimal **for these three scalar envelope parameters**.

To make the right-hand side strictly negative, set \(t=\sqrt{\kappa/\alpha}\). Then

\[
\sqrt\kappa<\frac{t(1-t)}{\sqrt{1-t^2}},\qquad 0<t<1.
\]

The exact maximum squared is

\[
\max_{0<t<1}\frac{t^2(1-t)^2}{1-t^2}
=\frac{5\sqrt5-11}{2}.
\tag{5.4}
\]

The derivative of the positive square root has sign
\((t-1)(t^2+t-1)\), giving \(t=(\sqrt5-1)/2\). Therefore:

> No certificate of the specific form (5.2), with fixed scaled geometry and a strictly negative exponential margin, can certify a kappa larger than the round-11 endpoint merely by changing its protecting shape or its three envelope parameters.

This does **not** exclude a sharper canonical-kernel estimate, an output-dependent rather than minimum-action estimate, a correlated signed source estimate, positive direct terms treated without absolute values, or a coupled/multistage construction outside this model. It also does not rule out a boundary-case proof using additional information. It is not a matching upper bound for the physical or genus-one problem.

## 6. Why exponential type alone cannot supply q < 4pi

Here is an elementary analytic-class test. For fixed positive P,X, define

\[
F_{P,X}(z)=\cos\left(4\pi\sqrt P\sqrt{z-X}\right)
=\sum_{n=0}^{\infty}\frac{(-16\pi^2P)^n(z-X)^n}{(2n)!}.
\tag{6.1}
\]

The series makes it an entire function of energy z; no branch choice is needed in the first formula. For real z>=X,

\[
|F_{P,X}(z)|\le1.
\]

For 0<E<X,

\[
F_{P,X}(E)=\cosh(4\pi\sqrt{P(X-E)})
\ge\tfrac12 e^{4\pi\sqrt{P(X-E)}}.
\tag{6.2}
\]

Its square-root exponential type is \(4\pi\sqrt P\). On a fixed-ratio high interval [X,mX],

\[
\|F\|_{L^2(dE/E)}\le\sqrt{\log m},
\quad
\frac{|F(E)|}{\|F\|_{L^2([X,mX],dE/E)}}
\ge\frac{e^{4\pi\sqrt{P(X-E)}}}{2\sqrt{\log m}}.
\tag{6.3}
\]

If P,X,E all scale linearly with a, no coefficient q<4pi with only polynomial prefactors can bound (6.3) uniformly for this analytic class. The ratio remains the same after normalizing \(F(0)=-1\). Multiplying F by z instead gives a scalar-zero-at-zero example, with only polynomial changes to the high-interval norm.

**These functions are not claimed to be actual threshold rows or outputs of the canonical modular operator.** The conclusion is only that a proof using analyticity, exponential type, and a high-interval norm alone cannot justify lowering 4pi. To do that for this problem one must use a property of the actual operator range which these example functions do not satisfy.

This explains the observed saturation of the ellipse optimization. It does not prove the canonical weighted repair exponent is sharp.

## 7. Additional attempted extensions and the next missing ingredient

Two explorations were not incorporated into any existence claim:

- Splitting the gap source into fixed macroscopic shells, with independently bounded repairs, retains the highest scalar shell's rate obstruction within the absolute-value model. It does not exploit cancellations between actual repairs.
- A combined gap opening and initial moment replacement was explored using both an unweighted ellipse remainder and an idealized weighted-moment surrogate. The exploratory optimization did not find a negative improved rate above 0.09. The idealized moment assumption was not proved, so these diagnostics are not nonexistence results or certificates. Their code and recorded numerical output are explicitly marked exploratory.

One concrete benchmark is useful. If all other terms of the same constant-action rate model stayed the same, an effective weight coefficient q would allow the limiting endpoint

\[
\left(\frac{4\pi}{q}\right)^2\kappa_{11}.
\]

To reach kappa=0.1 by that route, one would need, with additional strict margins,

\[
q<4\pi\sqrt{\kappa_{11}/0.1}
=11.9327560851685\ldots,
\]

approximately a 5.04% improvement below 4pi. This is a **target for a new actual-kernel estimate**, not a proved improvement. Section 6 shows why the generic entire-function argument alone cannot deliver it. A different signed or coupled construction need not be expressible through such a single coefficient.

## 8. Reproduction and assessment boundaries

Run from this directory using Python's standard library:

```sh
python -B verify_round12.py --verify --replay-prior
python -B verify_round12.py --precision 256 --output verification_256.json --verify
```

Without `--verify` the specified certificate is regenerated. Exact Fraction intervals determine comparisons. Square roots use integer-square-root enclosures, logs use reduced atanh series with an explicit tail, and pi uses Machin's identity with alternating-series bounds. Float fields only display interval endpoints.

The included `rational_intervals.py` is unchanged from the preceding round. The proof coefficients have been increased where necessary for the longer anchor, including the high-strip mass, polynomial reconstruction constants, normalization, Schur output and local analytic approximation. A smaller q was not simply substituted into the old coefficient ledger.

The verifier passes 131 comparisons at both supplied precisions, and the previous full replay succeeds. The new gap-error certificate is conditional on the inherited analytic framework and on the explicitly written reconstruction argument; no numerical test establishes an operator theorem by itself.

The most important review distinction is that Sections 5--6 limit a **proof method/analytic class**, not the true spectrum or the whole canonical operator range. The asymptotic attainable-supremum lower bound remains kappa_11. Only the explicit finite working point has been raised in this round. No greater asymptotic endpoint or sharp obstruction is claimed.
