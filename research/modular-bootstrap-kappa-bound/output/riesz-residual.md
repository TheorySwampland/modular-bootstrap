# Riesz profile residual

This note gives a finite-parameter test for the total compact-seed energy of the exact actual-source Riesz profile certified in [physical-cost-certificate.md](physical-cost-certificate.md). An unmatched moment is computed using the existing Gram matrix and one new cross-Gram column. Explicit all-spin tail constants then turn any certified nonzero residual into an energy lower bound. Neither an omitted equation nor a denominator-one residual alone proves the required actual residual is nonzero.

The numerical reference point is \(a=200\), \(C=a/4=50\), \(b=a/10=20\), with matched orders \(32,\ldots,44\). The source is precisely the vacuum-only ordinary deletion; adding an anchor or another prescribed output changes the source functional and must be included in the residual. The proposed extra orders \(45,64,96\) are individual diagnostics, not a parameter scan.

## Exact residual

Use the exact compact windows \(v_{n,C}\) and the canonical positive compression \(P_C\) from [growing-compact-window.md](growing-compact-window.md). Put

\[
I=[4/25,1/5],\quad x=1-E/C,\quad n_i=32+i,\quad 0\le i\le12,
\]

\[
k_i(x)=\frac{H_{a,0}(C(1-x))}{1-x}\,v_{n_i,C}(C(1-x)),
\qquad G_{ij}=\int_I k_i(x)k_j(x)\,dx.
\tag{1}
\]

The full normalization of H is the one in the [physical Gram theorem](physical-cost-gram.md). For a physical function f of E, define

\[
\mathcal L_a(f)=
\sum_{J\in\mathbb Z}\int_{|J|}^{b}
f(E)q^{\mathrm{vac}}_{a,J}(E)\,d\omega_J(E),
\qquad b_i=\mathcal L_a(v_{n_i,C}),
\tag{2}
\]

where rows with \(|J|>b\) are absent. Thus the prescribed deletion is \(\nu_a=-\mathbf1_{0<E\le b}q^{\mathrm{vac}}\,d\omega\). The actual-source profile is

\[
z(x)=\sum_i(G^{-1}b)_ik_i(x),\qquad
r_0(E)=H_{a,0}(E)z(1-E/C)
\tag{3}
\]

on \(40<E<42\), with all other rows and energies zero. Since \(dE/E=-dx/(1-x)\), its matched moments are exactly b. This is the profile containing the actual coefficient correction \(G^{-1}(b-b^{(1)})\); the denominator-one profile is a different object.

For any new integer \(n\ge32\), define

\[
k_n(x)=\frac{H_{a,0}(C(1-x))}{1-x}\,v_{n,C}(C(1-x)),
\quad t_{n,i}=\int_I k_i(x)k_n(x)\,dx,\quad q_n=G^{-1}t_n.
\]

Then its exact ordinary residual is

\[
\boxed{\mathfrak m_n
=\langle v_{n,C},\nu_a+r\,d\omega\rangle
=t_n^{\mathsf T}G^{-1}b-b_n
=-\mathcal L_a\!\left(v_{n,C}-\sum_iq_{n,i}v_{n_i,C}\right).}
\tag{4}
\]

All quantities are real. The minus sign comes from deletion. For a matched order, the right side vanishes identically, providing a useful algebraic check.

## Actual-source error

Let superscript \((1)\) denote the exact denominator-one source, with its regularized all-spin quadrature given in [vacuum-source-evaluator.md](../work/vacuum-source-evaluator.md). Define

\[
\mathfrak m_n^{(1)}
=t_n^{\mathsf T}G^{-1}b^{(1)}-b_n^{(1)},
\qquad \delta b=b-b^{(1)}.
\tag{5}
\]

The inherited bound, valid here, is

\[
|q^{\mathrm{vac}}_{a,J}(E)-q^{(1)}_{a,J}(E)|
\le512aE\,e^{2\pi\sqrt{aE}},
\qquad
\sum_J\int_{|J|}^{b}E\,d\omega_J(E)\le3b^2.
\]

Consequently, for any certified \(K_j\ge\sup_{0\le E\le b}|v_{j,C}(E)|\),

\[
|\delta b_j|\le R_j:=T K_j,\qquad
T=1536ab^2e^{2\pi\sqrt{ab}},
\]

\[
\boxed{
|\mathfrak m_n-\mathfrak m_n^{(1)}|
\le R_n+\sum_i|q_{n,i}|R_{n_i}.}
\tag{6}
\]

This controls source error through the actual inverse matrix, including large or cancelling coefficients. All-spin integration is retained; the continued scalar central coefficient vanishes for this vacuum numerator, as specified by the inherited source estimate.

An elementary admissible choice is

\[
K_j=\frac{I_j(\lambda)}{d_j}
+\frac{I_{j+1}(\lambda)}{d_{j+1}},
\quad d_j=I_j(\lambda)-I_{j+1}(\lambda)>0,\quad \lambda=4\pi C.
\tag{7}
\]

Indeed, for \(x\in[0,1]\), both \(P_j=x^{j/2}I_j(\lambda\sqrt x)\) and \(Q_{j+1}=x^{-(j+1)/2}I_{j+1}(\lambda\sqrt x)\) are nonnegative and bounded by \(I_j(\lambda)\), by their positive series and the adjacent-order inequality. Hence \(|P_j-Q_{j+1}|\le I_j(\lambda)\). Apply this to the two normalized terms of \(v_j\). The previously saved certificate uses a larger, still valid K; its stored bounds need not be recomputed merely to use (6).

There is also a second error bound that reuses the certificate's quadratic remainder norm. If

\[
\Delta_B\ge\sqrt{\delta b^{\mathsf T}G^{-1}\delta b},
\]

then energy Cauchy–Schwarz in the finite matrix gives

\[
\boxed{
|\mathfrak m_n-\mathfrak m_n^{(1)}|
\le R_n+\sqrt{t_n^{\mathsf T}G^{-1}t_n}\,\Delta_B.}
\tag{8}
\]

The saved field named `quadratic_remainder_norm_upper` in [physical-cost-12-certificate.json](physical-cost-12-certificate.json) supplies \(\Delta_B\). One may take the smaller of the certified bounds (6) and (8). If interval arithmetic encloses \(\mathfrak m_n^{(1)}\) in a real interval M and the chosen error is at most \(\delta_n\), then

\[
m_n^{\mathrm{low}}=\max\{0,\operatorname{dist}(0,M)-\delta_n\}
\le|\mathfrak m_n|.
\tag{9}
\]

The distance is computed with outward rounding. An interval containing zero yields no positive residual certificate.

## Finite exterior energy

The following constants do not use fixed-order asymptotics. They apply at every finite \(C\ge2\) and integer \(n\ge32\), under the exact canonical kernel and thermal closure premises inherited by the earlier inverse-rate theorem.

The explicit kernel constant is

\[
D_0=345895983.
\]

It comes from [round 11, §1, equation (1.3)](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md), for the canonical kernel \(\mathcal R=Q+12g\otimes g\), including its rank term. Symmetry and that bound imply, when \(e,E\ge C\ge2\),

\[
|\mathcal R_{jJ}(e,E)|
\le D_C eE,\qquad
\boxed{D_C=D_0\frac{1+\log C}{C}.}
\tag{10}
\]

To see this, apply the compact-input kernel bound with cutoff \(\min(e,E)\). Dividing by eE gives at most \(D_0(1+\log m)/m\), where \(m=\min(e,E)\), and this decreases for \(m\ge2\). The large-cutoff coercivity restriction in round 11 is not used in (10).

Let \(d\mu=\sum_Jd\omega_J\), retaining each integrable spin-edge singularity. Its integrated bound is

\[
N(R)=\int_0^R E\,d\mu(E)\le3R^2\qquad(R\ge2).
\tag{11}
\]

For \(k=n,n+1\), put \(q=k+1\), \(p=q/2>2\), and define

\[
A_q=\frac{(\lambda/2)^q}{q!},\qquad
\tau_q=A_q^{-2/q},\qquad B_k=\frac{A_{k+1}}{d_k},
\]

\[
L_q=3C\left(1+\frac{2q\tau_q}{q-1}\right),\qquad
M_q=3C^2\left(1+\frac{2p\tau_q}{p-1}
+\frac{p\tau_q^2}{p-2}\right).
\tag{12}
\]

The exact exterior Hankel formula and the two elementary Bessel bounds give

\[
|Hf_{k,C}(E)|
\le h_q(E):=\min\left\{A_q,(E/C-1)^{-q/2}\right\}
\qquad(E>C).
\tag{13}
\]

Then

\[
\int_{E>C}|Hf_{k,C}|^2\,d\mu\le A_q^2L_q,\qquad
\int_{E>C}E|Hf_{k,C}|\,d\mu\le A_qM_q.
\tag{14}
\]

For completeness, set \(N_C(R)=\int_C^R E\,d\mu(E)\), so \(N_C(C)=0\) and \(N_C(R)\le3R^2\). Stieltjes integration by parts, for the nonnegative decreasing weights used below, gives

\[
\int_C^\infty w(E)\,dN_C(E)
\le3C^2w(C)+6\int_C^\infty Ew(E)\,dE.
\]

The breakpoint of h is \(C(1+\tau_q)\). Direct integration yields

\[
\int_C^\infty h_q^2\,dE
=A_q^2C\frac{q\tau_q}{q-1},
\]

\[
\int_C^\infty Eh_q\,dE
=A_qC^2\left(\frac{p\tau_q}{p-1}
+\frac{p\tau_q^2}{2(p-2)}\right).
\]

Use \(w=h_q^2/E\) for the first bound in (14), and \(w=h_q\) for the second. The endpoint term at infinity vanishes since \(q>4\). This proof uses no pointwise bound on the summed spin density.

Set \(V_{n,J}(E)=v_{n,C}(E)\), \(U_n=\mathbf1_{\Omega_C}V_n\), and \(W_n=\mathbf1_{\Omega_C^c}V_n\). The exact closure identity is

\[
\mathcal E_n:=\langle U_n,P_CU_n\rangle
=\langle W_n,(I+\mathcal R)W_n\rangle\ge0.
\]

Since \(\Omega_C^c\subset\{E>C\}\), equations (10), (14), and the triangle inequality in \(L^2\) give the computable bound

\[
\boxed{
\mathcal E_n\le\overline{\mathcal E}_n:=
\left(\sum_{k=n}^{n+1}B_k\sqrt{L_{k+1}}\right)^2
+D_C\left(\sum_{k=n}^{n+1}B_kM_{k+1}\right)^2.}
\tag{15}
\]

Both the identity contribution and the entire canonical kernel contribution are present. The replacement by \(E>C\) enlarges only positive majorants; it does not replace the shaped compression itself.

The [standalone Arb function](riesz-tail-bound.py), evaluated at 256 bits with python-flint 0.9.0, certifies

| Order n | Certified upper bound for \(\mathcal E_n\) |
| --- | --- |
| 45 | \(e^{-937}\) |
| 64 | \(e^{-869}\) |
| 96 | \(e^{-775}\) |

Run its three fixed assertions with:

```sh
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/riesz-tail-bound.py
```

The function returns a ball enclosing the upper-bound expression in (15), not a ball enclosing \(\mathcal E_n\) itself. Its upper endpoint is used in a subsequent energy lower bound.

## Total seed consequence

Suppose a compact Hilbert seed \(\sigma\), supported in \(\Omega_C\), has ordinary output

\[
P_C\sigma=\frac{d\nu_a}{d\omega}+r
\qquad\hbox{on }\Omega_C.
\tag{16}
\]

Define its total compact energy \(Q_{\mathrm{total}}=\langle\sigma,P_C\sigma\rangle\). Positive-form Cauchy–Schwarz and (4) give

\[
|\mathfrak m_n|^2
=|\langle U_n,P_C\sigma\rangle|^2
\le\mathcal E_nQ_{\mathrm{total}}.
\]

Therefore, with a certified positive residual lower bound from (9),

\[
\boxed{
Q_{\mathrm{total}}\ge
\frac{(m_n^{\mathrm{low}})^2}{\overline{\mathcal E}_n}.}
\tag{17}
\]

This conclusion requires neither a numerical inversion of \(P_C\) nor quantitative coercivity at \(C=50\). It applies to every seed satisfying (16), conditional on the inherited canonical positivity and closure premises. A scalar threshold contributes zero to the window pairing because \(v_{n,C}(0)=0\). Thus the test does not check or impose the required threshold.

Equation (17) is a lower bound on the complete seed energy. The matrix G is the weighted scalar-shell \(L^2\) Gram matrix, not an energy matrix for \(P_C\). In particular, the Schur complement \(\int_I k_n^2-t_n^{\mathsf T}G^{-1}t_n\) cannot be substituted for \(\mathcal E_n\), and a small Riesz profile norm cannot be substituted for \(Q_{\mathrm{total}}\). If another ordinary output term is present in (16), its actual moment must first be added to (4).

## Finite diagnostic

The refined [residual record](riesz-residual.json) encloses actual-source residuals, with the error (6) already included. It uses the separately refined [Gram record](riesz-gram-refinement.json) and reuses the saved source and cross-Gram integrals. Its two adjacent probes give the following strict, outward-rounded consequences of (17):

| Order n | Actual residual \(\mathfrak m_n\), approximately | Ratio \(\mathfrak m_n/b_n\), approximately | Certified \(\log\sqrt{Q_{\mathrm{total}}}/200\) lower bound |
| --- | --- | --- | --- |
| 45 | \(5.03305607\times10^{284}\) | \(0.00766841687329\) | \(5.62113837536273\) |
| 64 | \(5.90076047\times10^{298}\) | \(1.69855201535039\times10^{10}\) | \(5.61352213130451\) |

The first two numerical columns are display approximations to the saved balls; the last column is asserted by directed interval comparison. The last column uses the full expression (15), rather than the coarser integer-exponent tail bounds in the earlier table. The n = 64 probe demonstrates that an omitted residual can greatly exceed its source moment, even though the selected thirteen lower moments vanish exactly.

The record also includes the value-one window \(w_{32,C}=(f_{32,C}-Hf_{32,C})/d_{32}\). It is not a Hilbert vector at the scalar origin, so it cannot replace \(U_n\) in the preceding proof. The separate [threshold identity](riesz-threshold.md), equations (5)–(7), instead controls

\[
\mathfrak D_s=s+\langle w_{32,C},\nu_a+r\,d\omega\rangle
\]

when the total seed's threshold is s. It continues to control this same quantity after any correction with zero ordinary energy pushforward. The one-component version of (12)–(15) gives the refined exterior factor

\[
\overline{\mathcal T}_{32,C}^2
=B_{32}^2\bigl(L_{33}+D_CM_{33}^2\bigr),
\qquad
\sqrt{Q_{\mathrm{total}}}\ge
\frac{|\mathfrak D_s|}{\overline{\mathcal T}_{32,C}}.
\tag{18}
\]

The single-window argument can be expressed directly for an ordinary compact Hilbert seed, without applying an inverse to the value-one window. Its exact column identity is \((I+\mathcal R)w_{32,C}=-c\), where c is the threshold row. Pairing with the seed gives \(\mathfrak D_s=-\langle\mathbf1_{\Omega_C}\mathcal R W,\sigma\rangle\). Positivity on the union of the compact band and a truncated exterior, followed by the absolutely convergent tail limit, bounds this pairing by \(\overline{\mathcal T}_{32,C}\sqrt{Q_{\mathrm{total}}}\).

For \(C=50\), directed evaluation gives

\[
\overline{\mathcal T}_{32,50}<4.828543865835\times10^{-217}.
\]

Using the stored actual-source residual with the requested threshold \(s=6\) yields

\[
\boxed{\frac{\log\sqrt{Q_{\mathrm{total}}}}{200}
>5.77149592852285.}
\tag{19}
\]

This last bound is conditional on imposing threshold 6, with any subsequent correction preserving the ordinary energy pushforward. It is not a calculation of the uncorrected Riesz profile's threshold.

The tail script replays these three lower bounds from the saved residual balls, without repeating their quadrature:

```sh
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/riesz-tail-bound.py --residual research/modular-bootstrap-kappa-bound/output/riesz-residual.json
```

The replay uses 640-bit Arb arithmetic. It asserts the displayed decimal lower bounds; the separate residual verifier and its audit are responsible for the input enclosures. All three energy bounds remain below the bare rate \(2\pi\) of the spatial remote-tail sufficient estimate. That observation supplies neither an energy upper bound nor a finite-parameter feasibility test.

## Reuse and scope

The [residual verifier](verify-riesz-residual.py) replays all three probes from the saved source certificate, refined Gram matrix and new cross integrals. From the repository root, write the replay to a separate file:

```sh
uv run --no-project --with python-flint==0.9.0 python -B research/modular-bootstrap-kappa-bound/output/verify-riesz-residual.py --bits 768 --tolerance-bits 520 --gram-refinement research/modular-bootstrap-kappa-bound/output/riesz-gram-refinement.json --reuse-integral research/modular-bootstrap-kappa-bound/output/riesz-residual.json --threshold-window --output /tmp/riesz-residual-replay.json
```

To repeat quadrature, omit `--reuse-integral` and supply a new `--gram-refinement` path that does not already exist. The saved source vector from the original thirteen-moment certificate is still reused; its independent recomputation is documented in [the physical certificate](physical-cost-certificate.md). The finite residual run uses 640-bit arithmetic with a 520-bit target for the refined Gram and value-one probe, and retains the earlier 512-bit cross integrals for orders 45 and 64. The final pure replay uses 768 bits; an independent reconstruction at 896 bits also passes.

For each extra n, the new quadrature consists of thirteen cross-Gram integrals and one denominator-one all-spin moment. At \(b=20\), that moment uses twenty nonempty nonnegative-spin rows, with parity doubling for positive spin and a zero-length row at spin 20. Optional evaluation of \(\int_I k_n^2\) supplies the consistency bound \(t_n^{\mathsf T}G^{-1}t_n\le\int_I k_n^2\).

The original G and \(b^{(1)}\) are reusable if their saved intervals resolve the signed residual. Increasing the arithmetic precision when loading saved data does not recover information lost in their quadrature radii. The first omitted-moment replay produced residual intervals containing zero because of the saved Gram uncertainty; it established no energy lower bound. The refined calculation repeated only the 91 Gram entries and reused the existing source and cross-Gram data. The numerical conclusions above use this refined record.

This diagnostic concerns the stated finite Riesz profile. Its positive lower bounds neither exclude every other shell profile nor establish an asymptotic bound on \(\kappa\). Comparisons with a base-energy target or a remote-tail sufficient estimate require their actual finite constants; their asymptotic exponents alone are not finite-\(a\) caps. The combined independent audit is recorded in [riesz-diagnostic-review.md](../work/riesz-diagnostic-review.md).
