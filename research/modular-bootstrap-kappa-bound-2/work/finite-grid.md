# Finite grid criterion

## Status

This is a proved extension of [Integer spectrum compactness](../output/integer-compactness.md). At fixed \(a,b>0\), exact integer-spectrum existence is equivalent to feasibility of an explicit sequence of finite bounded-integer linear problems. The construction supplies a finite cutoff, energy grid, multiplicity bound, and numerical coefficient margins. No finite stage has been solved here, and this does not improve the existence interval or determine \(\kappa_*\).

The full persisted grid proof, including the coefficient margin chain, was independently checked by another agent. The parent compactness result is checked in [Independent compactness review](compactness-review.md).

## Notation

Retain \(g_z,V_a,R_{a,\mu},P_\mu,q_b,D_a\) from the compactness theorem. Put \(z'_j=Sz_j=-1/z_j\), \(y_j=\operatorname{Im}z_j\), and \(y'_j=\operatorname{Im}z'_j\). For the first \(n\) samples define

\[
\sigma_n=\min_{j\le n}\{y_j,y'_j\}>0,
\qquad H_n=\max_{j\le n}(\sqrt{y_j}+\sqrt{y'_j}).
\]

Choose an integer \(t_n>1\) with \(t_n^{-1}<\sigma_n\) and \(q_b(t_n)<1\), which is always possible. For the implication from an exact spectrum use

\[
M_n=M_{a,b,t_n}(0)=\frac{\sqrt{t_n}D_a(t_n)}{1-q_b(t_n)}>0.
\tag{1}
\]

A certified larger value is equally valid. Define

\[
B_n=\max_{j\le n}2\pi\left[
y_j^{3/2}e^{-2\pi(y_j-1/t_n)b}
+(y'_j)^{3/2}e^{-2\pi(y'_j-1/t_n)b}
\right].
\tag{2}
\]

## Cutoff and rounding estimate

Let an integer measure \(\mu\) on \(X_b\) satisfy \(P_\mu(1/t_n)\le M_n\). It may be finite or infinite. Restricting to \(E\le L\), for \(L\ge b\), changes each residual at the first \(n\) samples by at most

\[
M_nH_n e^{-2\pi(\sigma_n-1/t_n)L}.
\tag{3}
\]

The retained total multiplicity is at most

\[
M_n e^{2\pi L/t_n}.
\tag{4}
\]

For mesh \(h>0\), round each retained energy upward to

\[
\rho_h(E)=b+h\left\lceil\frac{E-b}{h}\right\rceil.
\tag{5}
\]

This preserves spin, integer multiplicity, the inequality \(E\ge|J|\), and every atom at \(E=b\). The residual change is bounded by

\[
hM_nB_n.
\tag{6}
\]

Indeed, for \(0\le\delta\le h\),

\[
\begin{aligned}
|g_z(E+\delta,J)-g_z(E,J)|
&\le2\pi h y^{3/2}e^{-2\pi yE}\\
&\le2\pi h y^{3/2}e^{-2\pi(y-1/t_n)b}e^{-2\pi E/t_n}.
\end{aligned}
\]

Integrate over the retained measure and add the \(z'_j\) bound. This uses thermal weights, avoiding multiplication of an unweighted derivative bound by the potentially enormous atom count.

For an approximate measure the same statements hold with \(M_{a,b,t_n}(\eta)\) if \(|R(it_n)|\le\eta\). An arbitrary finite solution without an anchor bound need not obey (3)–(6).

## Explicit finite program

For each \(n\ge1\), choose \(L_n\ge b\) and \(h_n>0\) with

\[
M_nH_n e^{-2\pi(\sigma_n-1/t_n)L_n}\le\frac1{8n},
\qquad h_nM_nB_n\le\frac1{8n}.
\tag{7}
\]

For example,

\[
L_n\ge\max\left\{b,\frac{\log(8nM_nH_n)}{2\pi(\sigma_n-1/t_n)}\right\},
\qquad 0<h_n\le\frac1{8nM_nB_n}
\]

suffices. Set

\[
K_n=\left\lceil\frac{L_n-b}{h_n}\right\rceil,
\quad
N_n=\max\left\{1,\left\lceil M_ne^{2\pi L_n/t_n}\right\rceil\right\},
\]

and define the finite index set

\[
I_n=\{(k,J)\in\mathbb Z_{\ge0}\times\mathbb Z:k\le K_n,\ |J|\le b+kh_n\}.
\tag{8}
\]

There is a nonnegative integer variable \(m_{k,J}\) for each grid point \((b+kh_n,J)\), subject to

\[
\sum_{(k,J)\in I_n}m_{k,J}\le N_n,
\qquad \sum_{|J|\le b}m_{0,J}\ge1.
\tag{9}
\]

Let

\[
r_j=V_a(z_j)-V_a(z'_j)+
\sum_{(k,J)\in I_n}m_{k,J}
\bigl[g_{z_j}(b+kh_n,J)-g_{z'_j}(b+kh_n,J)\bigr].
\tag{10}
\]

Impose the linear inequalities

\[
|\operatorname{Re}r_j|\le\frac1{2n},\qquad
|\operatorname{Im}r_j|\le\frac1{2n},\qquad 1\le j\le n.
\tag{11}
\]

Each absolute value represents two ordinary linear inequalities. This initial formulation has exact real coefficients, so it does not yet promise a rational machine-readable instance.

**Theorem.** At fixed \(a,b>0\), a target spectrum with exact shifted gap \(b\) exists if and only if (8)–(11) is feasible for every \(n\ge1\).

**Necessity.** An exact spectrum obeys (1) at every chosen anchor. Truncate at \(L_n\) and round using (5). The result lies on the grid, satisfies (9), and retains its first level. Equations (3), (6), and (7) give \(|r_j|\le1/(4n)\), stronger than (11).

**Sufficiency.** Each feasible program gives a finite integer measure with exact first level \(b\), pure support, and

\[
\max_{j\le n}|r_j|\le\frac1{\sqrt2\,n}<\frac1n.
\]

The original finite approximation theorem gives the exact target spectrum. Grid feasibility need not itself imply the specific thermal bound (1): that bound is used only for necessity. For sufficiency, the full sample hierarchy supplies all thermal anchors eventually.

The grids need not be nested. Choosing a larger cutoff or finer mesh satisfying (7), recomputing the resulting grid, or replacing \(N_n\) by a certified larger integer preserves the theorem. An arbitrary smaller cutoff or multiplicity cap may destroy necessity.

## Certified rational program

Suppose the grid is specified exactly and its vacuum and kernel coefficients can be enclosed to arbitrary precision. This holds in particular for rational \(a,b,h_n,L_n\) and rational sample coordinates, with certified transcendental evaluation. For arbitrary real data the theorem remains mathematical: it does not provide a numerical representation or decide exact comparisons needed to form the grid.

For each real or imaginary component of (10), let \(d\) be the constant and \(c_{k,J}\) its grid coefficient. Choose rational approximations with

\[
|d-\widetilde d|\le\frac1{16n},\qquad
|c_{k,J}-\widetilde c_{k,J}|\le\frac1{16nN_n}.
\tag{12}
\]

The total multiplicity bound gives

\[
|r_{j,p}-\widetilde r_{j,p}|\le\frac1{8n},
\qquad p\in\{\operatorname{Re},\operatorname{Im}\}.
\tag{13}
\]

Replace (11) by rational inequalities

\[
|\widetilde r_{j,p}|\le\frac3{8n}
\quad(1\le j\le n,\ p\in\{\operatorname{Re},\operatorname{Im}\}).
\tag{14}
\]

The same equivalence holds for this rational MILP hierarchy:

* An exact spectrum produces a rounded candidate with \(|r_{j,p}|\le1/(4n)\); (13) then gives (14).
* A candidate satisfying (14) has \(|r_{j,p}|\le1/(2n)\), so it satisfies (11); compactness proves soundness.

There are finitely many integer candidates because their sum is bounded by \(N_n\). With exact rational coefficients each stage is decidable in principle by exhaustive enumeration. A floating-point solver declaration is not a certificate: check a proposed integer candidate exactly against the rational inequalities, and require an exact certificate or exhaustive proof for infeasibility. Coefficient error must include the multiplicity factor in (12), even though energy rounding avoids that factor.

One infeasible certified stage excludes a target spectrum at the chosen \(a,b\). If no spectrum exists, some stage is infeasible. Feasibility of finitely many stages does not prove existence.

For rational \(a,b\) and a computable enumeration of rational sample points, this gives a semidecision procedure for nonexistence in principle: construct and decide stages successively until an infeasible stage appears. It terminates on every nonexistent parameter pair and need not terminate when a spectrum exists. This is an effectiveness consequence, not an efficiency claim or a general decision procedure.

## Research use

This gives a direct computational route: choose \(a,b\), certify the numerical bounds and rational data, generate the grid, solve the bounded MILP, and certify the outcome. Continuous relaxation may assist search but does not replace integrality. Successful integer stages give actual finite spectra and indicate where crossing forces high energy or large multiplicity.

The explicit bounds are conservative and can make a literal dense grid enormous. Variable generation or adaptive grids may help find candidates; infeasibility on a restricted adaptive grid does not exclude the full problem. Certified exclusion must cover the entire sufficient grid or justify a separate reduction.

A tighter multiplicity bound can use any finite collection \(\mathcal T\) of valid anchors:

\[
\mu\{E\le L_n\}\le
\min_{t\in\mathcal T}M_{a,b,t}(0)e^{2\pi L_n/t}.
\]

This reduces \(N_n\) without altering the argument.

The original quantifiers still require: for each fixed \(\kappa\) in the proposed interval, choose one \(A(\kappa)\), and prove feasibility of **every** stage at **every** fixed \(a\ge A(\kappa)\), with \(b=\kappa a\). Graph closedness permits a dense set of \(a\)'s with that same threshold. A stage-dependent threshold or finitely many successful runs does not meet this requirement.
