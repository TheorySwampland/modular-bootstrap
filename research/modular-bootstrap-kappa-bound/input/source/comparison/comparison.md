# No-6Theta and half-open cells: portability of the kappa certificate

Date: 19 September 2026.
Repository: `chimingchang/modular-bootstrap`.
Pinned HEAD: `67b6f5bd1149bdbed1b7e11facae7907c9073142`
(`Save manuscript exposition revisions and BTZ research blueprint`).

## 0. Verdict and exact logical scope

There are three different questions.

1. **The repository's literal prescription.** Its no-lattice growing-cutoff proof supplies a symbolic sufficient constant `kappa_0^A`, not the numerical golden-ratio endpoint. Equation A30 explicitly says previous numerical certificates do not automatically transfer. The paper still states a sufficiently small positive range. We do not identify its original rectangular/long-initial-cell prescription with the optimized prescription developed in the conversation.
2. **Compatibility with the optimized prescription.** Conditional on the inherited weighted complete-repair estimate, its exact inverse/threshold identities, and the uniform quadrature/convergence premises, removing `6Theta` and using the half-open selector require no reduction of the already established sufficient range. In particular, the optimized delayed-gap, constant-action, all-short-cell construction can be made lattice-free and half-open for every fixed
   
   \[
   0<\kappa<\kappa_{\rm gold}=(5\sqrt5-11)/2.
   \]
   The proof below gives the same complete gap-error envelope, not merely the same leading exponent.
3. **True optimal kappa.** No equality of the actual attainable suprema is proved. The golden constant remains the endpoint of a sufficient rate model, not a sharp impossibility bound. These two changes alone do not improve that model's endpoint.

The resulting variant can have exactly one scalar primary at shifted energy `b=kappa a`, with every other nonvacuum primary strictly above b. Thus its gap is exactly `Delta_1=a+b`, not just bounded above by `a+b+1` or by a nearby lattice atom.

The record `kappa=0.090169943749`, `a0=10^16`, `K0=3100000000000000` also satisfies the new comparison conditions. Its previous 124 numerical conditions were actually replayed successfully. This statement concerns analytic parameter admissibility after the explicitly described change of prescription. It is not a computation of moments, exact ceilings, nodes, or the new spectrum, and not a claim that the paper's currently printed algorithm already uses these parameters.

## 1. Current sources and what they say

All repository reads were pinned to the commit above.

- `paper/README.md`, blob `3ec6a4ce075487f01801639c7502d167b6bde713`, explains that the paper now starts with MWK, adds six completed threshold anchors once, omits the lattice from the partition function, and uses the half-open selector. Theta can still be used as an auxiliary comparison in the arithmetic kernel proof.
- `paper/sections/02-setup.tex`, Theorem “Gap families from the recursive construction,” states exact growing shifted gap b and one first scalar, but only a symbolic sufficiently small kappa range. Its fixed-cutoff family has different quantifiers.
- `research/conjecture-d/kappa-zero-2026-09-16/anchor-only-initialization.md`, blob `d30473150704bc155eba497577ed6d5d619093c8`: Proposition A; A8–A10 for exact threshold/output accounting; A18–A30 for the quantitative growing-cutoff argument; A31 for complete later repairs.
- `research/conjecture-d/kappa-zero-2026-09-16/half-open-cells.md`, blob `28958ebd7a9ac3ac4bcc8f04a03a310abced6353`: Lemma H.1, compact selector H11–H14, uniform reserves H15–H17, full-residual bounds H18–H24, and Proposition H.2.
- `research/conjecture-d/kappa-zero-2026-09-16/README.md` identifies the separate fixed-B and growing-cutoff families.

The half-open supplement explicitly states that no smaller kappa range is required relative to its anchor-only input theorem. The anchor-only supplement, however, does not identify its enlarged constants with earlier numerical choices.

For reference, its literal symbolic sufficient constant is

\[
\kappa_0^A=\min\left\{\frac1{100},\frac{\tau_0}{R_{\rm init}},
\frac{\varepsilon_{\rm ell}^2}{4R_{\rm init}},
\frac{\varepsilon_{\rm ell}^2}{R_{\rm init}}
 e^{-2(C_0+C_1+1)}\right\}.
\]

In particular, that displayed sufficient range is not a proof of the value 0.09 for the unchanged native prescription. Failure of these sufficient conditions is not proof of failure of the construction.

## 2. Exact no-lattice initialization at the optimized protecting region

Use shifted energy `e=Delta-a`, not the cylinder energy. Put

\[
\mathcal S(e,j)=\sqrt{e+j}+\sqrt{e-j},\qquad
\Omega_B=\{e>0,\ e\ge|j|,\ \mathcal S(e,j)\le2\sqrt B\}.
\]

Its row boundary is `tau_j=B+j^2/(4B)` for `|j|<=2B`. Write `T_B` for the ordinary-measure inverse on this region, `t` for the scalar-threshold functional, `theta_B` for its unit-threshold anchor seed, and `A_B=C[theta_B]` for its completed modular anchor. These are the shaped objects, not the rectangular inverse silently restricted to a different region.

The MWK function has threshold -6 and positive-energy signed continuum

\[
\mu_{\rm vac}^{>0}=q^{\rm vac}\,d\omega.
\]

Fix `b=kappa a` and a protecting parameter `B>b`. Define

\[
\nu=-\mathbf1_{0<e\le b}\mu_{\rm vac}^{>0}
       +\delta_{(b,0)},\qquad w=T_B\nu,
\]
\[
\boxed{F_0=F_{\rm MWK}+6A_B+\mathcal D_{\Omega_B}[\nu].}
\tag{2.1}
\]

Equivalently, the total correcting seed is

\[
\sigma=w+(6-t(w))\theta_B.
\]

The exact identities imply

\[
[\sigma+(\mathcal R\sigma)d\omega]_{\Omega_B}=\nu,
\qquad -6+t(\sigma)=0.
\]

Consequently:

- the continuous spectrum through b is removed;
- a scalar unit at b is inserted and the vacuum is unchanged;
- the original continuum in `Omega_B \ {e<=b}` is preserved;
- there are no retained lattice atoms;
- the full exterior correction is
  
  \[
  r_B[\nu]+6a_B^{\rm ext},\qquad
  a_B^{\rm ext}=\psi_B^{\rm num}+\mathcal R\theta_B.
  \]

All direct remote-anchor densities are included. The factor six appears only at initialization. Each subsequent cell uses the usual zero-threshold repair.

The distinction between b and B is essential. Equation (2.1) does **not** clear the entire region through the protecting cutoff. Replacing b by B in the target source would be a different and more expensive initialization.

## 3. A new comparison lemma: the anchor exterior is a zero-energy limit of ordinary atomic repairs

This lemma avoids pretending that six anchor copies have a cutoff-independent cost.

**Lemma.** Fix a finite protecting region and its inverse/anchor. Suppose its complete arbitrary-input repair has the bound

\[
|r_B[\nu]_j(e)|\le P(B)(e+2)^2\mathcal W_B(\nu),
\quad
\mathcal W_B(\nu)=\sum_J\int_{\Omega_B}
 e^{q\sqrt{B^2-BE+J^2/4}}\,d|\nu_J|(E).
\tag{3.1}
\]

Then its completed unit-threshold anchor satisfies

\[
\boxed{|a_{B,j}^{\rm ext}(e)|
\le P(B)(e+2)^2e^{qB}.}
\tag{3.2}
\]

**Proof.** For `0<s<B`, let `delta_s=delta_(s,0)` and

\[
\mu_s=[(\mathcal R\delta_s)d\omega]_{\Omega_B},\qquad
w_s=T_B\delta_s=\delta_s-T_B\mu_s.
\]

The full physical scalar-input kernel has `O(sqrt(s))` vanishing at fixed cutoff, including its rank correction. Its low-band threshold-weighted integral norm is `O_B(sqrt(s))`. Boundedness of the fixed-region measure inverse therefore gives

\[
\|T_B\mu_s\|_c=O_B(\sqrt s),\qquad
 t(w_s)=-1+O_B(\sqrt s).
\]

For each fixed physical exterior point, the real compact-seed kernel estimate also gives

\[
(\mathcal R w_s)_j(e)\longrightarrow0.
\]

The complete exterior formula is

\[
r_B[\delta_s]=\mathcal Rw_s-t(w_s)
 (\mathcal R\theta_B+\psi_B^{\rm num}).
\]

It converges pointwise to `a_B^ext`. Applying (3.1) first, and only then sending `s` to zero, proves (3.2).

There is no inverse applied to an origin atom and no convergence assertion in total variation for `delta_s`. The limit concerns only the exterior functions. Nor is an uncontrolled `O_B(1)` constant used in a growing-cutoff estimate: the final quantitative bound is inherited from the uniform inequality (3.1). All limits in the proof are at fixed B.

This also shows that the lemma applies to the exact same anchor appearing in the repair; it is not a replacement by a different scalar normalization.

## 4. All extra terms fit inside the old complete gap-error envelope

Assume the same source monotonicity used in the shaped construction:

\[
16\pi^2a(B-b)>q^2Bb,\qquad B>b.
\tag{4.1}
\]

It implies that the spin-resolved vacuum-plus-weight action has its maximum at `(E,J)=(b,0)`. Let

\[
S_b=4\pi\sqrt{ab}+q\sqrt{B(B-b)}.
\]

The inherited pointwise vacuum estimate and cumulative reference weight imply, for the **continuum alone**,

\[
\mathcal W_B(\mathbf1_{e\le b}\mu_{\rm vac}^{>0})
\le3300ab^2e^{S_b}.
\tag{4.2}
\]

The extra scalar unit has weight

\[
\mathcal W_B(\delta_{(b,0)})=e^{q\sqrt{B(B-b)}}\le e^{S_b}.
\]

The scalar combined action increases from `S(0)=qB` to `S(b)=S_b`, so

\[
e^{qB}\le e^{S_b}.
\]

Thus (3.1)–(3.2), with the triangle inequality applied to the **whole** exterior, give

\[
\begin{aligned}
|r_B[\nu]+6a_B^{\rm ext}|
&\le P(B)(e+2)^2\big[
3300ab^2e^{S_b}+e^{q\sqrt{B(B-b)}}+6e^{qB}\big]\\
&\le P(B)(e+2)^2(3300ab^2+7)e^{S_b}.
\end{aligned}
\]

For `ab^2>=7`,

\[
\boxed{
|r_B[\nu]+6a_B^{\rm ext}|
\le3301ab^2P(B)(e+2)^2e^{S_b}.}
\tag{4.3}
\]

This is the **same envelope** used for the old vacuum-plus-low-lattice source. The old estimate allocated an extra `ab^2` to the low theta atoms; the new version needs only seven units at this comparison step. No assumption that an anchor has polynomial norm was made.

The domain `a>=100,b>=2` already gives `ab^2>=400>7`. Hence this comparison needs no new large-a threshold in the optimized positive-kappa regime.

### 4.1 Leading exponents

Set `B=beta a`, `b=kappa a` and temporarily use the spin-dependent comparison `exp(h sqrt(a) S(e,j))`. The three rates are

\[
\Phi_{\rm vac}=4\pi\sqrt\kappa+q\sqrt{\beta(\beta-\kappa)}-2h\sqrt\beta,
\]
\[
\Phi_{\rm unit}=q\sqrt{\beta(\beta-\kappa)}-2h\sqrt\beta,
\qquad
\Phi_{6A}=q\beta-2h\sqrt\beta.
\]

Under (4.1), the vacuum rate dominates both added rates. In particular, removing the lattice does not remove the exponentially dominant scalar vacuum continuum near e=b.

For the critical comparison from round 13,

\[
H_{a,j}(e)=\frac{\varepsilon}{(a+e+1)^{10}}
 e^{2\pi\sqrt a\mathcal S(e,j)},
\]

and its `P(B)=10^280 B^10`, the unchanged bound is

\[
\mathcal E_{\rm new}\le
\frac{3301\,10^{280}}\varepsilon ab^2B^{10}(2B+2)^2(a+2B+1)^{10}
 e^{4\pi\sqrt{ab}+q\sqrt{B(B-b)}-4\pi\sqrt{aB}}.
\tag{4.4}
\]

The vacuum remainder is unchanged. Hence the same reference error budget holds at every unprocessed point. The scalar unit is always kept separate from subsequent continuous-cell moments.

### 4.2 The unchanged model endpoint

At the limiting rate `q down to 4pi`, the negativity condition is

\[
\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}-\sqrt\beta<0.
\]

Writing `t=sqrt(kappa/beta)`, the maximum sufficient kappa is

\[
\max_{0<t<1}\frac{t^2(1-t)^2}{1-t^2}
=\frac{5\sqrt5-11}{2}.
\]

The maximum occurs at `t=(sqrt(5)-1)/2`, with `beta=sqrt(5)-2`. Every strictly smaller fixed kappa is handled by fixed admissible geometry and constants with a strict rate margin, followed by sufficiently large a. The source monotonicity remains strict near that optimizing point. No interchange of a vanishing margin with the large-a limit is needed.

Neither the original model nor (4.3) proves failure of the actual construction above this endpoint.

## 5. The half-open selector really is range-neutral

The continuous cell is atomless at both endpoints, including an integrable spin opening. Thus its moment functional is the same on `[L,V]` and `(L,V]`. However, this does not by itself keep quadrature nodes away from L.

Normalize the square-root coordinate to `t in [0,1]`. Suppose

\[
\Lambda(1)=M\in\mathbb Z_{>0},\qquad
\Lambda(p)\ge\rho\operatorname{Var}_{[0,1]}p
\quad(p\ge0,\deg p\le k),\quad \rho\ge1.
\]

Set `D_k=4(k+1)^3` and

\[
\eta=\frac1{64M(k+1)^3}.
\]

For `p>=0` on `[eta,1]`, its minimum m on `[0,1]` obeys

\[
m\ge-\eta D_k\operatorname{Var}_{[0,1]}p.
\]

Indeed, the derivative bound `||p'||_infty<=D_k Var(p)` follows from the Chebyshev expansion after subtracting the minimum. The standard identities behind this estimate are in DLMF 18.5 and 18.9; the repository supplies the elementary argument in H7.

Applying the original full-interval reserve to p-m gives

\[
\Lambda(p)\ge(\rho-MD_k\eta)\operatorname{Var}_{[0,1]}p
\ge\frac{15}{16}\operatorname{Var}_{[\eta,1]}p.
\]

Nonzero nonnegative constants have positive functional value separately. The prescribed-count theorem therefore supplies exactly M unit nodes in the compact interval `[eta,1]`, matching the same full-cell moments through degree k. A compact lexicographic minimum defines a selector there.

In physical energy every new node satisfies `L<E<=V`. The continuous source is **not** truncated to this smaller interval. The signed residual still has its support in the original closed hull, the same vanishing moments, and

\[
\|Q-\mu_{\rm cell}\|_{\rm TV}\le2\|\mu_{\rm cell}\|_{\rm TV}.
\]

No `eta^{-1}` enters the kernel, inverse, anchor, or exterior estimates. The separation can depend on M, k and the entire earlier history; it need not be uniform across cells. Local finiteness follows from finitely many cells and nodes below each finite energy, not from a uniform node spacing.

The old optimized short-cell reserve is stronger than `rho>=1` (it gives `rho>k+1/2`, with k>=1), so this selector change consumes no additional kappa margin. All subsequent estimates apply uniformly to the new history. Equal rules and equal moments **at the same current functional** do not mean different selectors produce identical future functional values or identical spectra.

## 6. Exact first level and the fixed-cutoff distinction

Equation (2.1) supplies precisely one scalar unit at b. Every later half-open cell begins at `L>=max(b,|j|)` and adds nodes strictly above L. The atom at b is protected by the exact local-output identity, and no retained lattice remains. Hence

\[
\boxed{\widehat E_1=b,\quad d_{b,0}=1,\quad
\widehat E>b\text{ for every other nonvacuum primary},\quad
\Delta_1=a+b.}
\]

At finite c, `Delta_1/c=(1+kappa)(c-1)/(12c)`. No uniform bound on the next-level spacing is asserted.

For the repository's **fixed B** family, a prescribed `delta in [0,B)` is fixed while a grows, so `delta/a -> 0`. Its common threshold `K0(B)` is uniform in delta at that fixed B, not uniform in growing B. One cannot substitute `B proportional to a` into a proof whose constants are uncontrolled functions of fixed B. The comparison in Sections 2–4 instead uses the quantitative growing-domain weighted repair theorem.

Removing `6Theta` from the partition function also does not remove the `12g tensor g` kernel correction or prohibit Theta as an auxiliary object in the arithmetic proof.

## 7. Fixed-tuple check and what was actually replayed

The tuple inherited from round 13 is

\[
\kappa=0.090169943749,\quad a_0=10^{16},\quad
K_0=3100000000000000,\quad
\beta=0.2360679775,\quad q=12.56637061438.
\]

The new scalar comparisons have the following approximate rates (the saved certificate contains rational enclosures):

| Contribution | Rate per a |
|---|---:|
| Vacuum source | -2.2676324255949863e-12 |
| Boundary scalar unit | -3.7734687992290169 |
| Six threshold anchors | -3.1390830772027898 |

The old complete gap-error envelope therefore remains valid. Its prior logarithmic upper bound is `-21080.34584574257...`, in particular below -21000. Its old tail reserve also suffices for the new compact selector. The finite a0 can be kept **for this transplanted optimized family**, conditional on the inherited analytic estimates and their uniform-history scope.

Executed in this comparison:

- `verify_round13.py --verify`: 124 comparisons, zero failures; its output is saved in `round13_replay.txt`.
- `verify_portability.py`: 15 exact rational/interval comparisons, zero failures. They check source monotonicity, the extra-term rates, the seven-unit coefficient slack, the inward-support reserve accounting and the golden-root bracket.

No replay of every historical certificate is claimed. A numerical check is not proof of the new exterior-limit lemma, the quadrature theorem, canonical continuation or Gram positivity. Those logical steps and inherited premises are stated explicitly above. No spectral moment, ceiling, node or partition function was numerically evaluated.

## 8. Bottom line

The half-open modification directly preserves its input theorem's sufficient kappa range. The no-lattice modification needs an additional complete-exterior comparison, and Sections 3–4 supply it for the optimized family. Together they preserve both the golden-ratio sufficient open endpoint and the prior fixed-tuple numerical envelope, while yielding an exactly prescribed, unique first scalar.

They do not establish that the native paper's unmodified long-initial-cell prescription has already been optimized to that number, nor that either construction's true sharp maximum equals it.
