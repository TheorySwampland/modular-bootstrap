# Positive-measure closure and improved upper bound

Date: 2026-10-20. Status: the limiting-family theorem, continuous dual obstruction, and a new rational fifteen-atom certificate are established below. All continuous covers are complete. Retaining the same published HMR positive-kernel premise as the preceding upper-bound work, the new result is \(\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\mu(v_*)<0.11648080\). A separate concrete three-scale family excludes at \(0.11648086\). No optimum or matching spectrum is asserted.

## Measure formulation

Let \(K=[J_-,J_+]\times[B_-,B_+]\) be a compact rectangle of shape parameters, with \(0\le J_-<J_+\) and \(0<B_-<B_+\), and let \(\nu\) be a finite positive measure on \(K\), of mass \(N>0\). Put

\[
s=z(1-z),\qquad j(z)=256(1-s)^3/s^2,
\]

\[
F_\nu(z)=\int_K\bigl(\log[(j(z)-J)^2+B^2]-2\log s\bigr)\,d\nu(J,B),
\]

\[
\Psi_{\mu,\nu}(z)=-\frac1{12}\log(256s)-2\pi(\mu-1/12)\frac{K(1-z)}{K(z)}+F_\nu(z),
\]

\[
M_\nu(z)=\frac1{12}+\frac{K(z)^2}{6\pi^2}\bigl[1-2z-12sF_\nu'(z)\bigr].
\tag{1}
\]

For fixed vacuum parameter \(v>1/2\), set

\[
f_v(J,B)=\frac{(2+s_v)j_v(J-j_v)}{(1-s_v)[(J-j_v)^2+B^2]}-1,
\quad
b_v=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\]

Then

\[
M_\nu(v)=0\iff\int_Kf_v\,d\nu=b_v,
\qquad
M_\nu(1-v)=\mu(v):=\frac1{12}\left[1+\frac{K(1-v)^2}{K(v)^2}\right].
\tag{2}
\]

The first identity is linear in the measure; the second follows from reflection. Increasing the vacuum root decreases the candidate gap coefficient.

For each shape define \(W_{J,B}(q)=E_4(q)^6-2JE_4(q)^3D(q)+(J^2+B^2)D(q)^2\), and let \(G_{J,B}(r,x)\) denote its normalized angular logarithm as in [upper-shape.md, equation (10)](upper-shape.md). The full angular damping constraints are

\[
\int_K [G_{J,B}(r,x)-48]\,d\nu(J,B)\le2-\delta.
\tag{3}
\]

The independent relative strength box for a finite atomic measure is also linear in its positive base weights: its worst contribution from an atom is \(n[h+\epsilon|h|]\), where \(h=G-48\).

The mixed-real expression is

\[
P_\nu(z)=1-72N-12(1-z)(1-2z)\int_K\frac{\partial_sH_{J,B}(s)}{H_{J,B}(s)}\,d\nu,
\]

\[
H_{J,B}(s)=[(1-s)^3-Js^2/256]^2+B^2s^4/65536.
\tag{4}
\]

The negative real-vacuum phase is

\[
\Phi^-_\nu(z)=\Psi_{0,\nu}(z)+(1/4+6N)\log z.
\]

It extends continuously to zero with

\[
\Phi^-_\nu(0)=16N\log2.
\tag{5}
\]

Thus, at fixed \(v\), even the full real-vacuum separation condition

\[
\Psi_{0,\nu}(v)-\Phi^-_\nu(z)\ge\rho,
\qquad0\le z\le v,
\tag{6}
\]

is an affine family of inequalities in the measure. It should be included in the variational problem, rather than replaced by a check of a few real points.

## Strict-measure theorem

Fix \(R\le1/128\) and a closed vacuum nome interval \(I\subset(e^{-\pi},e^{-\pi/2})\). Suppose a positive measure \(\nu\) on \(K\), a root \(v\in(1/2,1)\), and constants \(\delta,p,\rho>0\) satisfy:

* \(M_\nu(v)=0\), \(e^{-\pi K(1-v)/K(v)}\) is in the interior of \(I\), and \(e^{-\pi K(v)/K(1-v)}<R\).
* The whole primary angular domain \(0<r\le R\), \(-1\le x\le1\), and the whole vacuum angular domain \(r\in I\), \(-1\le x\le1\), both satisfy (3).
* \(P_\nu(z)\ge p\) for every \(0\le z\le1\).
* The complete negative real-vacuum separation (6) holds.
* \(G_0(v)=v(1-v)/[4(v(1-v)+2)]<1/85\), so the accepted positive HMR kernel range contains the required mixing parameter.

Then, retaining exactly the published HMR positive-kernel premise used in the accepted upper-bound audit,

\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\mu(v).}
\tag{7}
\]

Here \(\gamma_{\mathbb R}\) denotes the corresponding class allowing positive real multiplicities. The excluding functional uses positivity of those multiplicities and does not use their integrality.

More concretely, for every \(\varepsilon>0\), one can choose a **finite** collection of rational shape centers, positive rational widths, and positive rational strengths, followed by integer ceiling powers at real charge \(c\), that excludes every spectrum with \(\Delta_1\ge[\mu(v)+\varepsilon]c\) for all sufficiently large real \(c\). Thus no actual infinite product or spectral interchange with a measure-valued multiplier is required.

### Angular approximation lemma

The angular kernel is jointly upper semicontinuous on the compact product of the shape rectangle and the compactified angular domain, and is bounded above there. At a complex zero of \(W\), its value is \(-\infty\). This causes no ambiguity in its upper integral.

Here is the endpoint justification. For positive real \(q\),

\[
W_{J,B}(q)=(E_4(q)^3-JD(q))^2+B^2D(q)^2>0.
\]

On any compact positive radial interval this is uniformly positive over \(K\). Near \(x=1\), the numerator of the angular logarithm vanishes quadratically in the angle, and division by \(1-x\) gives a jointly continuous limit. Near \(r=0\), the uniform Fourier expansion \(W(q)=1+(1440-2J)q+O(q^2)\) gives \(G(r,x)=O(r)\), uniformly in shape and angle. The endpoint \(x=-1\) has value zero. Away from these removable boundaries, continuity holds except at complex zeros, where the logarithm tends to \(-\infty\).

Let \(\nu_n\) be finite positive rational atomic measures converging weakly to \(\nu\), with convergent masses. Such measures exist by partitioning the compact rectangle and approximating representative points and masses rationally. For any varying angular points \(y_n\to y\), the product measures \(\nu_n\otimes\delta_{y_n}\) converge weakly to \(\nu\otimes\delta_y\). The upper-semicontinuous Portmanteau inequality gives

\[
\limsup_n\int G(a,y_n)\,d\nu_n(a)\le\int G(a,y)\,d\nu(a).
\tag{8}
\]

For completeness, the version allowing \(-\infty\) follows by replacing \(G\) with \(\max(G,-A)\), applying the bounded upper-semicontinuous version, and then sending \(A\to\infty\). The kernel has a common finite upper bound, so these decreasing integrals converge to the extended integral.

If the atomic angular constraints failed to inherit half the strict margin uniformly, compactness would give a convergent sequence of violating angular points; (8) would contradict (3). Therefore all sufficiently fine atomic measures preserve both full angular constraints with margin \(\delta/2\). This argument is specifically needed because uniform approximation of logarithms fails near complex zeros.

For a fixed finite atomic approximation, a sufficiently small independent relative strength box also preserves the margins. Its upper kernel is \(h+\eta|h|\), with \(h=G-48\), and it decreases to \(h\) as \(\eta\downarrow0\). The same compactness argument, including the \(-\infty\) zeros with positive coefficient \(1-\eta\), makes this preservation uniform over both angular domains.

### Real approximation and exclusion

The kernels defining \(P_\nu\), the real phases, and their derivatives on compact subsets of \((0,1)\) are jointly continuous in shape and real position. Equation (5) gives the continuous endpoint extension for the real-vacuum gap. Hence weak atomic approximation preserves the mixed-real margin and real-vacuum separation uniformly, after shrinking them by a fixed factor.

Strict vacuum angular damping gives \(M_\nu'(v)<0\) by the same Cauchy–Riemann argument used for finite multipliers. Locally around the positive real nome, the logarithms are uniformly analytic over the compact shape rectangle, so differentiating under the integral is justified. The simple root persists: the approximating atomic maps have roots \(v_n\to v\). Their vacuum nomes remain inside \(I\); their primary reflected nomes remain below \(R\). The real-vacuum gap remains strict if the upper endpoint changes from \(v\) to \(v_n\), by continuity and its strict endpoint gap.

Choose one sufficiently fine rational atomic measure so that \(\mu(v_n)<\mu(v)+\varepsilon/3\). Then choose a primary boundary just below \(1-v_n\) and a mixing parameter strictly between its \(G_0\) value and \(G_0(v_n)\). The primary boundary stationary value remains below \(\mu(v)+\varepsilon\). The kernel mixing is inside the accepted HMR range.

The positive real inequality gives \(M^+\ge r+pz/24\) and \(M^-<1/12\). The positive angular margins give the entire low-primary saddle range and the vacuum saddle; (6) controls the complete negative real-vacuum piece. The complementary two-channel formula gives exact positivity on the unbounded high-primary half-line. Finally, three sufficiently close scales of this finite atomic measure have a positive endpoint cycle:

\[
\text{cycle gain}=12N\eta\log2+O(\eta^2)>0,
\]

as proved in [upper-shape.md, equation (21)](upper-shape.md). Rational exponential weights distribute its strict gain among the three edges. All scales and contours are fixed before the large-charge limit. Integer ceiling powers eventually lie in the preserved independent strength boxes, and the accepted fixed-charge swapping theorem applies. This proves the concrete exclusion and then (7).

### Variational consequence

Let \(\mathcal F_K\) denote the strictly feasible pairs \((v,\nu)\) above, with allowed compact contour intervals and positive margins. Then

\[
\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\inf_{(v,\nu)\in\mathcal F_K}\mu(v).
\tag{9}
\]

The infimum is unchanged if the measures are restricted to finite positive rational atomic measures, with their nearby exact vacuum roots. Inclusion gives one direction; the approximation theorem gives the other. This is an exact closure statement for this sufficient proof class. It is not a characterization of all modular-bootstrap functionals or a proof that the resulting variational infimum is the sharp spectral constant. The assumption \(B_->0\) is essential to the present approximation proof; measures approaching real shape roots require a separate limiting argument.

The subsequent [universal real-dual certificate](measure-dual.md) proves that every strict candidate in this class has \(\mu(v)>\mu_{\rm real}=0.11491034167269644588\ldots\), independently of the compact shape rectangle. At the reflected point, stationarity gives the exact identity

\[
P_\nu(1-v)=\frac{2-3v+\pi^2/[2K(v)^2]-72vN}{1-v}.
\]

Thus \(N>0\) and real positivity force \(v<v_{\rm real}\), where \(3v_{\rm real}-2=\pi^2/[2K(v_{\rm real})^2]\). This is a floor for the stated sufficient proof class, not a spectral lower bound. It leaves the established upper bound unchanged. The companion [angular potential note](measure-dual-potential.md) supplies a continuous circle-dual ansatz and its verification conditions without an optimality claim.

The later [direct real-phase replacement theorem](real-phase-relaxation.md) removes the whole \(P_\nu>0\) condition. It uses the exact nonnegative sign of the first real contribution, a weaker scalar condition for the negative primary phase, the existing direct negative-vacuum envelope, and a one-sided endpoint-layer estimate. Its enlarged proof class is not subject to the \(P\)-positive floor above. No new feasible multiplier or improved numerical bound is asserted in that follow-up.

## Finite-dual obstruction

Continuous shape optimization has a singularity that is invisible in a fixed dictionary. Let \(y_0=(r_0,x_0)\) be an interior angular point, with nonreal nome argument \(q_0\), and suppose

\[
a_0=(\operatorname{Re}j(q_0),|\operatorname{Im}j(q_0)|)
\]

lies in the interior of the allowed shape rectangle. At this shape, \(W_{a_0}(q_0)=0\), while its positive real denominator is nonzero. Consequently

\[
G_a(y_0)\longrightarrow-\infty\qquad(a\to a_0).
\tag{10}
\]

Consider a proposed pointwise dual pricing bound assembled from finitely many angular inequalities and bounded real/stationary kernels. If it gives a positive dual coefficient to \(G_a(y_0)-48\), its right side tends to \(-\infty\) near \(a_0\), while the stationary reward \(f_v(a)\) stays finite. Other angular kernels are either finite there or add further negative singularities. Such a bound therefore **cannot** hold for every continuous shape in the rectangle.

Equivalently, the corresponding reduced-cost objective is unbounded in the favorable direction near the matching shape. This rules out interpreting an ordinary finite-grid LP dual as a globally valid continuous pricing certificate when it has such active angular points. A useful continuous dual must distribute its angular weight so that these logarithmic singularities are integrated, or use angular points whose matching shapes lie outside the allowed shape set. Boundary curvature constraints at \(x=1\), where positive-width shapes have no real zero, are not covered by this obstruction.

There is a primal counterpart. If finitely many sampled interior angular points each have their matching zero shape available, adding arbitrarily small positive masses at those shapes makes the angular cost \(-\infty\) at every such sample. The changes to all bounded real and stationary kernels can be arbitrarily small. Hence these particular sampled angular constraints can be neutralized without supplying any comparable control between samples. This observation explains why continuous primal challenges remain necessary after every shape-pricing step.

The present exchange computation exhibits this issue: its most favorable new dual-priced atom, near \((22065.21475,1171.76179)\), was discarded after new continuous-challenge constraints were added. Two less extreme priced atoms survived only with small masses. These are numerical observations consistent with the exact obstruction, not evidence of an optimum.

## New rational measure

The exchange computation supplies a new fifteen-atom measure, rather than a change of scales for the earlier five-atom measure. Its exact input is [upper-measure-candidate.json](upper-measure-candidate.json). The common weight denominator in the following table is \(10^{12}\):

| \(J\) | \(B\) | Weight numerator |
| --- | --- | --- |
| 14000 | 18000 | 11046660 |
| 15000 | 18000 | 7971567 |
| 17958 | 17189 | 200102013 |
| 20000 | 13000 | 134435575 |
| 21795 | 12059 | 82113176 |
| 22000 | 9000 | 51024176 |
| 22798 | 674 | 17729038 |
| 23000 | 500 | 22030040 |
| 23000 | 1500 | 42571640 |
| 23000 | 2500 | 51530516 |
| 23000 | 4000 | 74148575 |
| 23000 | 6000 | 118846359 |
| 23000 | 9000 | 147262249 |
| 22221 | 2985 | 1877651 |
| 22166 | 200 | 1299875 |

Its total mass is \(N_0=96398911/10^{11}\). It lies strictly inside, for example, the compact shape rectangle \([10000,30000]\times[100,20000]\) required by the measure theorem.

The numerical search used a finite dictionary, exchange of continuously challenged constraints, and additional shape pricing. Its output [upper-measure-search.best.json](upper-measure-search.best.json) records the numerical stage. No finite-grid dual from that search is used as a proof of continuous feasibility or optimality. The exact certificates below are separate computations at the displayed rational input.

### Continuous certificate

Write \(u_l\in[0.999n_l,1.001n_l]\), independently, and use the exact angular normalization in [upper-shape.md, equation (10)](upper-shape.md). The new targets are

\[
S_u(r,x)<\frac{511}{250}\quad(0<r\le1/128),
\qquad
S_u(r,x)<\frac32\quad(0.1377\le r\le0.1381),
\tag{11}
\]

for every angle \(-1\le x\le1\). The common [angular driver](upper-shape-cover.py) uses the exact Fourier coefficients, analytic infinite tails, the positive sum-of-squares denominator, and 160-bit Arb arithmetic described in the preceding shape report. The primary series has degree 24 and Cauchy radius \(1/1000\); the vacuum series has degree 48 and radius \(1/20\). The primary prefix \(0<r\le1/10000\) is bounded analytically by \(0.015837552\), uniformly in all angles and independent strengths. Rational rectangle bisection covers the remaining domain, and the exact reflection identity supplies negative angular cosine.

The new vacuum cover is complete: 236,095 visited nodes, 118,048 accepted rectangles, zero pending rectangles, and largest upper endpoint below \(1.499989211\). Its record is [upper-measure-vacuum.json](upper-measure-vacuum.json).

The new primary cover is complete: 13,411,111 visited nodes, 6,705,556 accepted rectangles, zero pending rectangles, and largest upper endpoint below \(2.043999992151<511/250\). The [terminal record](upper-measure-primary-fast3.json) retains the exact hash chain of all preceding accepted subcovers. The base stream is stored through its [lossless archive index](upper-measure-primary.rectangle.index.json). Two original batches stopped at their node budgets after retaining 5,999,989 accepted rectangles; three centered continuation segments supplied the remaining 705,567 rectangles. Only the completed union is used in (11).

The additional [centered enclosure](upper-measure-cover-fast.py) was applied only to saved pending rectangles. It improves conditioning without changing any mathematical input. For the finite Fourier correlations \(c_d(q)=q^d\sum_jw_jw_{j+d}q^{2j}\), put

\[
T(q,x)=(1+x)\sum_dc_d(q)U_{d-1}(x)^2.
\]

The finite divided angular numerator is \(-4T\). With rectangle midpoints \(q_0,x_0\), the exact pathwise identity

\[
T(q,x)=T(q_0,x_0)+(q-q_0)\int_0^1T_q(q_0+t(q-q_0),x)\,dt
+(x-x_0)\int_0^1T_x(q_0,x_0+t(x-x_0))\,dt
\]

allows the derivative sums to be enclosed before multiplying by interval widths. This retains cancellation between Fourier modes. The polynomial derivatives are exact; the Chebyshev derivative bounds are \(|U_n'|\le n(n+1)(n+2)/3\) and \(|U_n''|\le(n-1)n(n+1)(n+2)(n+3)/15\) on \([-1,1]\). They follow from the positive Chebyshev expansion and its endpoint derivatives. The original infinite-tail error is then added unchanged. The positive real denominator, monotone logarithm enclosure, independent strength box, and strict acceptance target also remain unchanged. The original enclosure remains an allowed fallback. Each new stream records which enclosure accepted each leaf, and its metadata retains the earlier segment hashes; no previously accepted bound is replayed.

A further [global radial derivative enclosure](upper-measure-cover-radial.py) and its [few-rectangle probe record](upper-measure-cover-radial-probe.json) are retained as an exploratory execution improvement. It was not used for any cover segment; the completed certificate depends on the original and centered enclosures just described.

The new [mixed-real certificate](upper-measure-real.json), produced by [upper-shape-real.py](upper-shape-real.py), proves

\[
P_u(z)>1/50\qquad(0\le z\le1)
\tag{12}
\]

throughout the same independent strength box. It has 148 accepted closed intervals, 295 visited nodes, zero pending intervals, and minimum lower endpoint greater than \(0.0206313972\). Its interval rational expressions include positive denominator checks on every cell.

With maximum scale one, equations (11) imply the strict damping constants

\[
\delta_P=2+48(0.999N_0)-511/250
=\frac{13907536267}{6250000000000}>1/500,
\]

\[
\delta_V=2+48(0.999N_0)-3/2
=\frac{3413907536267}{6250000000000}>1/2.
\tag{13}
\]

Smaller scales improve these lower bounds. The complete-vacuum factor retains the damping, and \(r/(1+r)^2>1/10\) on its new nome interval. Equation (12) gives the new real inequalities

\[
M^+_\nu(z)\ge r_\nu+z/1200,
\qquad M^-_\nu(z)<1/12.
\tag{14}
\]

### Finite functional certificate

For a concrete three-scale family take

\[
(L_1,L_2,L_3)=(0.99998,0.99999,1),\qquad
\mu_f=\frac{5824043}{50000000}=0.11648086,
\]

\[
\gamma=\frac{13916369}{1250000000}=0.0111330952,
\qquad z_b=\frac{10404021}{10^8},
\]

\[
(w_1,w_2,w_3)=10^{-18}(1965996611722,982998312400,0).
\tag{15}
\]

Use the same two transported HMR channels and weighted sum as [upper-shape.md, equation (8)](upper-shape.md), with \(m_{il}=\lceil cL_in_l\rceil\). The new [scalar producer](upper-measure-scalar.py) and [executed record](upper-measure-scalar.json) enclose all strengths in \(\prod_l[L_in_l,L_in_l+10^{-24}]\), not only their centers. These boxes contain every rounded family for \(c\ge10^{24}\) and are contained in the independent relative boxes above. This charge only controls rounding; it is not a claimed final exclusion threshold.

| Interface | Certified bound |
| --- | --- |
| \(\max_i M_{\nu_i}(z_b)\) | \(<0.116480849174<\mu_f\) |
| \(\gamma-G_0(z_b)\) | \(>4.82388\times10^{-9}\) |
| \(\min_i[G_0(v_i)-\gamma]\) | \(>4.96728\times10^{-9}\) |
| Vacuum root range | \(0.895959564406<v_i<0.895959681655\) |
| Primary nome at \(z_b\) | \(<0.006865803<1/128\) |
| Vacuum nome | \(0.13788010033<r_v<0.13788016566\) |
| Vacuum saddle phase | \(>0.08779842039>0.086\) |
| Negative real vacuum phase on \((0,0.896]\) | \(<0.068310999<0.07\) |
| Each weighted donor margin | \(>2.67274009\times10^{-8}\) |
| Sum of unweighted cycle gains | \(>8.0182203\times10^{-8}\) |

The scalar calculation uses 130 decimal digits of directed interval arithmetic and rigorous 24-step AGM bounds. It includes the full negative real-vacuum interval, with its cusp controlled analytically and the rest covered by 300 monotone interval cells. The auxiliary \(H_l<128\) estimate is checked for these new shape parameters. The reverse endpoint donor uses the fixed rational probe \(452250587/500000000000000\); it does not require a stationary optimum.

The all-dimension transfer in the preceding report now uses the constants (13)–(14), the new sign and rate margins, and endpoint layer width \(h<z_\epsilon/2400\). The central endpoint thresholds are \(0.1278919094906534\), \(0.1278919384103267\), and \(0.12789196733\); each box adds at most \(45\times10^{-24}\). Thus the layers remain disjoint. The accepted low-primary saddle estimate, complete-vacuum estimate, exact complementary high-primary formula, and three-donor domination apply on their full domains. Integer ceiling powers and fixed-charge swapping have exactly the same hypotheses as before. Together with the completed covers (11), this gives one finite family excluding every \(\Delta_1\ge\mu_f c\) for all sufficiently large real \(c\).

### Limiting consequence

At the exact unscaled atomic measure, the certified vacuum root \(v_*\) lies in

\[
0.89595968165422735549874669755675730259
<v_*<
0.89595968165422735550274669755675730260.
\]

The new [elliptic-ratio certificate](upper-measure-limit.json), computed by [upper-measure-limit.py](upper-measure-limit.py) from that existing root bracket, proves

\[
0.11648079842159410620548856366577325274
<\mu(v_*)<
0.11648079842159410620602934799842232220
<\frac{145601}{1250000}=0.11648080.
\tag{16}
\]

This calculation does not replay the root certificate or either angular cover. For the unscaled measure, the strict real-vacuum separation has margin greater than \(0.016\), all contour locations are strictly inside their allowed ranges, and \(G_0(v_*)<0.011134<1/85\). The completed covers and the strict-measure theorem therefore give

\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le\mu(v_*)<0.11648080.}
\tag{17}
\]

The limiting coefficient in (17) follows by choosing successively closer finite scales and mixing parameters, with the generic positive endpoint-cycle lemma. It does not assert that the single finite family (15) excludes at exactly \(\mu(v_*)\). The latter family's separately certified threshold is \(\mu_f=0.11648086\).

In the former fixed-gap notation, (17) gives \(\kappa<0.3977696\). It improves the preceding established upper coefficient \(0.11657991\) by \(0.00009911\) at the stated rational precision. It still supplies neither a matching modular spectrum nor an optimality theorem for the measure problem.

## Continuum trial

The separate [continuum report](upper-measure-continuum.md) records uniform-segment, arcsine, and circular potential families. These trials did not improve the new atomic measure. Their value is analytic: the uniform and arcsine logarithmic potentials can be evaluated explicitly, and circular potentials yield a useful obstruction. A circle of shape roots wholly off the real axis has the same real potential as its center outside that circle, while its complex potential is larger inside; in that regime it cannot improve the angular inequality over the central atom. A symmetric circle crossing the real axis has an exact regular-polygon approximation but falls outside the fixed positive-width compactness theorem. The saved trial outputs remain exploratory, and no sampled continuum trial is part of the exclusion proof.

## Reproduction

The new global covers and scalar calculations use the following commands from the repository root, in a fresh work copy with the generated output paths absent. They substitute only the new fifteen-atom input; no old accepted certificate is replayed. The first four primary commands stop at their explicit node budgets with exit code 2 and retain their accepted leaves. The fifth completes the pending stack with exit code 0.

```sh
task_unit=research/integral-modular-extremal-gap/work
uv run --with python-flint python "$task_unit/upper-shape-cover.py" --shape "$task_unit/upper-measure-candidate.json" --mode primary --r-lower 1/10000 --r-upper 1/128 --bound 511/250 --radial-balance 1/8 --limit 6000000 --output "$task_unit/upper-measure-primary.json"
uv run --with python-flint python "$task_unit/upper-shape-cover.py" --shape "$task_unit/upper-measure-candidate.json" --mode primary --r-lower 1/10000 --r-upper 1/128 --bound 511/250 --radial-balance 1/8 --limit 6000000 --resume --output "$task_unit/upper-measure-primary.json"
uv run --with python-flint python "$task_unit/upper-measure-cover-fast.py" --resume-from "$task_unit/upper-measure-primary.json" --shape "$task_unit/upper-measure-candidate.json" --output "$task_unit/upper-measure-primary-fast.json" --limit 300000 --radial-balance 1/16
uv run --with python-flint python "$task_unit/upper-measure-cover-fast.py" --resume-from "$task_unit/upper-measure-primary-fast.json" --shape "$task_unit/upper-measure-candidate.json" --output "$task_unit/upper-measure-primary-fast2.json" --limit 1000000 --radial-balance 1/16
uv run --with python-flint python "$task_unit/upper-measure-cover-fast.py" --resume-from "$task_unit/upper-measure-primary-fast2.json" --shape "$task_unit/upper-measure-candidate.json" --output "$task_unit/upper-measure-primary-fast3.json" --limit 300000 --radial-balance 1/16
uv run --with python-flint python "$task_unit/upper-shape-cover.py" --shape "$task_unit/upper-measure-candidate.json" --mode vacuum --r-lower 1377/10000 --r-upper 1381/10000 --bound 3/2 --limit 1000000 --output "$task_unit/upper-measure-vacuum.json"
uv run --with python-flint python "$task_unit/upper-shape-real.py" --shape "$task_unit/upper-measure-candidate.json" --bound 1/50 --output "$task_unit/upper-measure-real.json"
uv run --with mpmath --with sympy python "$task_unit/upper-measure-scalar.py"
uv run --with mpmath --with sympy python "$task_unit/upper-measure-limit.py"
```

The source records identify the exact shape file by SHA-256 `851f69f7277963d1f12489e863be9df207ec7f990a4f01640547570e5c6c6833`. Angular outputs identify producer and accepted Fourier source hashes, precision, tail radius, and the entire uncompressed rational-rectangle stream. No separate optional review or duplicate certificate run is required for these new deductions.

### Archive

The 12,000,000-node base segment has 5,999,989 accepted rectangles. Its 194,069,407-byte compressed stream is stored losslessly as four ordered byte parts, each at most 48 MiB, indexed by [upper-measure-primary.rectangle.index.json](upper-measure-primary.rectangle.index.json). The original `rectangle_path` named in its metadata is reconstructed by concatenating the index's `part` list in order, **before** gzip decompression. Individual parts need not be independently decompressible. This is a storage change only: the original compressed SHA-256 is `2dd5197ab171c8fea3421ddd4d16bc4108ddf1f67e7e694893d6cd7d8abdf496`, and its uncompressed JSONL SHA-256 remains `ddfa91453012a2a84f785a17ccf5f89d390621bc3f28bbc916a439ebc7aa7c73`.

Each subsequent segment covers only saved pending rectangles and retains every earlier metadata and stream hash. Intermediate records with `complete: false` are provenance for their accepted subcovers. The [terminal segment](upper-measure-primary-fast3.json) has `complete: true` and zero pending rectangles; its accepted leaves are taken together with all inherited subcovers and the [base archive index](upper-measure-primary.rectangle.index.json). The scalar and limiting-ratio records' original primary filename identifies this chain's base component. No intermediate partial cover alone is used to claim the numerical exclusion. All producing processes are terminal.
