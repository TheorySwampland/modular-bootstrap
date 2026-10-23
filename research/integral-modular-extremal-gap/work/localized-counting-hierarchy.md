# Localized quadratic criterion for integer counting

Date: 2026-10-23. Status: an exact degree-two characterization of positive integer spectral measures is proved below. The nonlinear degree stays two while the localization filters become arbitrarily fine. Together with modular compactness, this gives another complete finite hierarchy for the requested class, with real multiplicity variables. No asymptotic infeasibility certificate or matching spectrum is supplied.

The [entry](../ENTRY.md) was read in full. This is a new mechanism for imposing arithmetic information, complementary to [exterior-power integrality](exterior-power-integrality.md), the [general-measure Fermi criterion](fermi-measure-hierarchy.md), and the [finite physical separator](local-atomic-separation.md). All new deductions await separate review.

Nonconvex counting geometry is already used in the modular-bootstrap literature, for example [Chiang–Huang–Huang–Li–Rodina–Weng, Section 5](https://arxiv.org/html/2308.11692#S5). The elementary inequality below is derived directly; the contribution to this unit is its localized full-spin completion theorem and its explicit three-functional exclusion interface, not a claim that nonlinear integrality constraints are new in general.

## A universal quadratic inequality

Let \(\mu\) be a positive integer counting measure, and let \(f\) be any measurable function satisfying \(0\le f\le1\) and

\[
S_f=\int f\,d\mu<\infty,\qquad Q_f=\int f^2\,d\mu.
\]

For every integer \(k\ge0\),

\[
\boxed{\mathcal I_k[f]:=(S_f-k)^2+k-Q_f\ge0.}
\tag{1}
\]

**Proof.** List the unit copies of \(\mu\), and independently select copy \(i\) with probability \(f_i\). Their total selected count \(N_f\) is a nonnegative integer almost surely, because \(\sum_if_i=S_f<\infty\). It has

\[
\mathbb E N_f=S_f,\qquad
\operatorname{Var}N_f=S_f-Q_f.
\]

The second moment is finite. Since \((N_f-k)(N_f-k-1)\ge0\) for every integer value of \(N_f\), its expectation is

\[
S_f^2-Q_f-2kS_f+k(k+1)=\mathcal I_k[f]\ge0.
\]

Finite truncation and convergence of the first two moments justify the same calculation for infinitely many copies. This random selection is only a proof device; it adds no physical sector or modularity assumption. \(\square\)

The strongest member at a fixed \(S_f\) has \(k=\lfloor S_f\rfloor\). Equivalently,

\[
Q_f\le\lfloor S_f\rfloor+\{S_f\}^2,
\quad\text{or}\quad
S_f-Q_f\ge\{S_f\}(1-\{S_f\}).
\tag{2}
\]

Here \(\{S_f\}\) is the fractional part. The bound is sharp: select \(k\) copies with probability one and one copy with probability \(\{S_f\}\). For a general positive real measure, only \(Q_f\le S_f\) follows from \(0\le f\le1\); the additional curved boundary in (2) contains the integer information.

## Exact local detection

Suppose \(f\) approximates the indicator of a cluster whose real mass is \(d=k+\delta\), with \(k\in\mathbb Z_{\ge0}\) and \(0<\delta<1\). If

\[
|S_f-d|\le\epsilon,\qquad |Q_f-d|\le\epsilon,
\]

then

\[
\mathcal I_k[f]
\le-\delta(1-\delta)+3\epsilon+\epsilon^2.
\tag{3}
\]

Indeed, write \(S_f=d+s\), \(Q_f=d+q\); the exact error is \(2\delta s+s^2-q\). In particular \(\epsilon\le\delta(1-\delta)/8\) makes (1) strictly negative. The required absolute errors are independent of the integer part \(k\).

For an exact cluster indicator, \(\mathcal I_k=-\delta(1-\delta)\). Thus even a mass \(10^{100}+1/2\) has the degree-two violation \(-1/4\) at the correct integer shift. The unshifted exterior-power test would instead need to expose its very high occupation capacity. Localization and a potentially large integer coefficient replace replica order here; they do not eliminate the cost of resolving the cluster to absolute accuracy.

For a proposed modular exclusion, it would suffice to derive, uniformly over every candidate in the proposed charge and gap range, the two bounds in (3) with a fixed fractional separation. Such uniform spectral localization is not established in this unit. A fractional coefficient in one numerical candidate is insufficient.

## A finite modular exclusion certificate

The counting inequality also gives a more direct target than full stability of an extremal spectrum. Suppose ordinary linear modular estimates, under a proposed gap, prove

\[
L\le S_f\le U,\qquad Q_f-\alpha S_f\ge B,
\quad \alpha=L+U-2k,
\tag{3a}
\]

for one allowed filter and one integer \(k\ge0\). The chord bound for the convex square on \([L,U]\) gives

\[
(S_f-k)^2+k-Q_f
\le k(k+1)-LU-(Q_f-\alpha S_f).
\tag{3b}
\]

Therefore

\[
\boxed{B>k(k+1)-LU}
\tag{3c}
\]

is a sufficient exclusion certificate for the integral class. It uses three linear moment estimates and one exact arithmetic inequality. It does not require knowing every primary or proving closeness of the full spectrum to a particular real optimizer.

For completeness, define the full crossing column and vacuum crossing term by

\[
K_{E,J}(\tau)=\Phi_{E,J}(\tau)-\Phi_{E,J}(-1/\tau),\quad
\Phi_{E,J}(\tau)=\sqrt{\operatorname{Im}\tau}\,e^{-2\pi E\operatorname{Im}\tau+2\pi iJ\operatorname{Re}\tau},
\]

\[
C_a(\tau)=\sqrt y\,V_a(\tau)-\sqrt{\operatorname{Im}(-1/\tau)}\,V_a(-1/\tau).
\]

Exact modularity is \(C_a+\int K_{E,J}\,d\mu=0\). Take three real, swappable linear functionals \(A_+,A_-,A_q\) whose responses satisfy, on the entire allowed primary domain,

\[
A_+[K]\ge f,\qquad A_-[K]\ge-f,\qquad
A_q[K]\ge\alpha f-f^2.
\tag{3d}
\]

Then (3a) holds with

\[
U=-A_+[C_a],\qquad L=A_-[C_a],\qquad B=A_q[C_a].
\tag{3e}
\]

Finite evaluation functionals are automatically swappable under thermal convergence; more general functionals require their own justification. The full canonical vacuum, all spin rows, and the unbounded energy tail remain in (3d)–(3e). To implement the certificate one may choose \(L,U,k\) in advance and seek functionals proving bounds at least that strong, with \(\alpha\) fixed by those chosen endpoints. No such functional triple at an improved asymptotic slope is constructed here.

### Why an unlocalized thermal test still fails

Equation (2) can only be restrictive when \(S_f-Q_f<1/4\), since the fractional-part term never exceeds \(1/4\). For the unlocalized choice \(f(E,J)=e^{-2\pi yE}\), the gap gives

\[
S_f-Q_f=P(y)-P(2y)
\ge(1-e^{-2\pi yg})P(y).
\tag{3f}
\]

At a fixed hot temperature \(0<y<1\), modularity and the full vacuum imply \(P(y)\ge\exp[2\pi a/y+O_y(1)]\) for a proportional positive gap. Thus every shifted quadratic inequality is automatically satisfied at sufficiently large charge. Arbitrarily large \(k\) alone does not recover the lost information. A useful filter must approach a zero-or-one selection on the actual spectrum closely enough that its total transition uncertainty \(\int f(1-f)\,d\mu\) is below a constant. The explicit local separator controls exactly this kind of spectral resolution.

## A countable thermal filter family

Fix \(t_0>0\). For \(E\ge g>0\), write \(w=e^{-2\pi t_0E}\in(0,1)\). For integers \(M\ge1\), \(1\le r\le s\le M\), define the Bernstein interval filter

\[
B_{M,r,s}(w)=\sum_{j=r}^s\binom Mj w^j(1-w)^{M-j}.
\tag{4}
\]

It obeys \(0\le B_{M,r,s}\le1\), has zero constant term, and satisfies

\[
B_{M,r,s}(w)\le\frac Mr\,w.
\tag{5}
\]

These facts follow by interpreting (4) as the probability that a binomial variable with parameters \((M,w)\) lies between \(r\) and \(s\), and applying the first-moment bound to the event that it is at least \(r\).

On the integer-spin domain \(\Omega_g\), take

\[
f_{J,M,r,s}(E,L)=\boldsymbol1_{L=J}B_{M,r,s}(e^{-2\pi t_0E}).
\tag{6}
\]

For any positive measure with \(P_\mu(it_0)<\infty\), both \(S_f\) and \(Q_f\) are finite. They are finite linear combinations of the row thermal samples \(p_{J,j}=\int e^{-2\pi j t_0E}\,d\mu_J(E)\), through orders \(M\) and \(2M\), respectively. Thus every inequality (1) for this countable family is a quadratic polynomial in finitely many actual thermal samples. Spin Fourier extraction supplies those row samples from the full transform.

The polynomial coefficients may be large and signed even though (4) is nonnegative on the entire physical interval. Their conversion to finite physical angular samples requires a tail estimate; [local atomic separation](local-atomic-separation.md) supplies such a construction with explicit spin aliases and observation error. No finite angular quadrature is silently identified with an exact row projection here.

## Counting measure theorem

**Theorem.** Let \(\mu\) be an arbitrary positive Borel measure on \(\Omega_g\), with \(g>0\) and \(P_\mu(it_0)<\infty\). Then \(\mu\) is a locally finite integer counting measure if and only if (1) holds for every filter (6) and every integer \(k\ge0\).

**Proof.** Necessity is (1). For sufficiency, fix one spin row and push its measure to \(w\in(0,1)\). Choose \(0<p<q<1\) that are not atoms of this measure. In (4), set \(r=\lceil Mp\rceil\), \(s=\lfloor Mq\rfloor\), and let \(M\to\infty\). The binomial law of large numbers gives convergence to \(\boldsymbol1_{(p,q)}\) at every point other than the endpoints. Equation (5) bounds every sufficiently large filter by \(w/p\), whose integral is finite. The same bound applies to its square. Dominated convergence therefore gives

\[
S_f\longrightarrow d=\mu_J((p,q)),\qquad Q_f\longrightarrow d.
\]

Taking limits in (1) proves \((d-k)(d-k-1)\ge0\) for every \(k\ge0\), hence \(d\in\mathbb Z_{\ge0}\).

Every interval with continuity endpoints inside \((0,1)\) thus has integer mass. For a point in the support, shrink such intervals to that point. Their positive integer masses are bounded by the finite mass of an enclosing compact interval and decrease to the point mass. The latter is therefore an integer at least one. Each compact interval can contain only finitely many such points. This proves that the row measure is a locally finite integer counting measure. Only finitely many spin rows meet any bounded energy band, so the full measure has the required local finiteness. \(\square\)

This theorem also excludes a continuous component. It does not assume discreteness before imposing the nonlinear constraints. The filters can resolve any finite energy interval because \(g>0\) keeps its thermal image strictly below one and bounded energies keep it away from zero.

## Complete modular hierarchy

Use the compact charge window, positive gap function, dense modular sample set, and tolerance schedule of the [Fermi completion theorem](fermi-measure-hierarchy.md#finite-nonlinear-completion). Enumerate the countable tests \((f,k)\) of (6) and (1) as \((f_\ell,k_\ell)\). At level \(N\), replace the Fermi coefficient condition there by

\[
\mathcal I_{k_\ell}[f_\ell](\mu_N)\ge-N^{-1},\qquad \ell\le N.
\tag{7}
\]

Keep the first \(N\) modular crossing residuals bounded by \(N^{-1}\), allow real positive atomic weights, and keep the charge in the same fixed compact window. Feasibility at every level is again **equivalent** to existence of an exact admissible integral spectrum in that window with the required gap.

To prove this, the imaginary-axis samples give the same all-temperature uniform caps. A positive vague limit therefore exists, with thermal tightness. Each fixed filter and its square is a finite linear combination of convergent row samples, so (7) passes to the limit. The counting measure theorem supplies integrality and discreteness, while dense crossing supplies modularity. Conversely, finite truncations of an exact integer spectrum satisfy every inequality (1) and approximate crossing. The complete vacuum null factor and support \(E\ge\max(g,|J|)\) remain unchanged.

There are at most \(2N\) real crossing coordinates and \(2N\) filter moments \(S_f,Q_f\) at level \(N\). Conic Carathéodory reduction therefore permits at most \(4N\) atoms in a finite real-weighted feasible measure, without changing any observation. This bounds atom count, not the energy cutoff, integer-spin labels, filter degree, coefficient precision, or effort needed to solve the nonconvex problem.

The hierarchy has fixed nonlinear degree two. Its completeness does not imply a charge-uniform finite level, an efficient algorithm, or a new gap bound. It provides a different exact formulation of the arithmetic obstruction: a nonintegral positive measure must fail a finite localized shifted quadratic test. Proving that every real modular spectrum above some slope must fail such a test is the missing exclusion mechanism.

## Relation to the other new route

The Fermi hierarchy at one fixed temperature uses all coefficient orders and no changing energy filter. The present hierarchy uses only the first two filtered power sums, but permits changing localization and integer shifts. Both characterize the same integer measure class under their stated hypotheses.

The exponential-order hot-temperature barrier for unfiltered exterior powers does not apply to arbitrary filters in (6). Conversely, (1) does not make spectral localization free. The new finite physical separator shows that an isolated fractional primary can be resolved at polynomially many samples under fixed isolation assumptions, with exponentially small required sample error. The principal next target is a modular theorem forcing such local data for an entire proposed near-extremal region, including quantitative errors and thermal tails. Until then, the physical bracket and the unresolved status of the sharp constant remain unchanged.
