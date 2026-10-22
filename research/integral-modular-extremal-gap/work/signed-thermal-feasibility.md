# Whole-primary feasibility of a signed thermal repair

Date: 2026-10-23. Status: an exact amplitude feasibility criterion and a uniform exponential sufficient criterion on the entire primary half-line. They retain the original compact-pole functional, every residue, and the complete vacuum. The criterion distinguishes the cost of repairing the low-primary interval from the cost of the signed correction's negative tail. The companion obstruction cited below proves that the actual compact family cannot afford a repair by the fixed two-temperature class considered here.

The [entry](../ENTRY.md) was read in full. No numerical producer, shape scan, contact solver, or previous certificate is executed. The original meromorphic functional is the one in [compact-pole-residue.md](compact-pole-residue.md); the exact tail and real-integral estimates used below are supplied by [signed-thermal-tail.md](signed-thermal-tail.md).

## Exact correction and vacuum budget

Let \(C\) be the physical central charge, and use the actual character shift

\[
a_C=\frac{C-1}{12},\qquad x=\Delta-a_C.
\tag{1}
\]

The normalized real-thermal evaluation is

\[
E_t(F_\Delta)=\phi_x(t)
=e^{-2\pi tx}-t^{-1}e^{-2\pi x/t},
\qquad0<t<1.
\tag{2}
\]

Its complete vacuum action is exactly

\[
V_C(t)=e^{2\pi a_Ct}(1-e^{-2\pi t})^2
-t^{-1}e^{2\pi a_C/t}(1-e^{-2\pi/t})^2.
\tag{3}
\]

In particular the null factor has not been replaced by a pure vacuum character. For fixed \(t<1\), \(V_C(t)<0\) for all sufficiently large \(C\).

Fix \(0<t_2<t_1<1\) and \(\kappa>0\), independently of charge, and define

\[
r_C=\frac{V_C(t_1)}{V_C(t_2)}>0,
\qquad
L_C=E_{t_1}-\kappa r_C E_{t_2}.
\tag{4}
\]

The new functional is \(\Omega_C+\lambda_C L_C\), where \(\Omega_C\) is the actual compact-pole complementary pair and \(\lambda_C\ge0\) may depend arbitrarily on charge. These are genuine crossing evaluations and are absolutely swappable at every fixed charge. Their possibly large coefficients do not change that fixed-charge statement.

The vacuum action is

\[
\boxed{
L_C(F_{\rm vac})=(1-\kappa)V_C(t_1).
}
\tag{5}
\]

Thus \(\kappa=1\) is exactly vacuum-neutral, while \(\kappa>1\) supplies a positive vacuum correction. The latter is an available vacuum budget within the same signed family; it also strengthens the negative primary tail. For \(\kappa<1\), the correction has negative vacuum action.

## Exact amplitude interval

Fix the proposed gap \(\Delta_0\). Write \(\Omega_C(\Delta)=\Omega_C(F_\Delta)\) and \(L_C(\Delta)=L_C(F_\Delta)\), with all their original contour and residue terms included. Define

\[
A_C=\sup_{\substack{\Delta\ge\Delta_0\\L_C(\Delta)>0}}
\frac{[-\Omega_C(\Delta)]_+}{L_C(\Delta)},
\]

\[
B_C=\inf_{\substack{\Delta\ge\Delta_0\\L_C(\Delta)<0}}
\frac{\Omega_C(\Delta)}{-L_C(\Delta)}.
\tag{6}
\]

Use \(\sup\varnothing=0\) and \(\inf\varnothing=+\infty\). The whole primary sign condition is equivalent to

\[
\boxed{
\lambda_C\in[A_C,B_C],\qquad
\Omega_C(\Delta)\ge0
\text{ whenever }\Delta\ge\Delta_0\text{ and }L_C(\Delta)=0.
}
\tag{7}
\]

An infinite lower endpoint or a negative upper endpoint means there is no finite nonnegative feasible amplitude. This criterion is exact; positivity at one dimension or at finitely many derivative zeros does not replace (7).

It must be intersected with the strict vacuum inequality

\[
\Omega_C(F_{\rm vac})
+\lambda_C(1-\kappa)V_C(t_1)>0.
\tag{8}
\]

For \(\kappa=1\), the original vacuum must already be positive. For \(\kappa>1\), (8) is an additional lower bound on \(\lambda_C\); for \(\kappa<1\), it is an upper bound and requires a positive original vacuum. No sign of the oscillatory raw compact-pole vacuum is assumed here.

## Location of the two costs

For fixed temperatures,

\[
\frac1C\log r_C\longrightarrow
-R_{12},\qquad
R_{12}=\frac\pi6\left(\frac1{t_2}-\frac1{t_1}\right)>0.
\tag{9}
\]

The exact prefactor tends to

\[
\frac{t_2}{t_1}
\left(\frac{1-e^{-2\pi/t_1}}
{1-e^{-2\pi/t_2}}\right)^2
\]

after the factor \(e^{-2\pi a_C(1/t_2-1/t_1)}\) is removed. For \(x\) of order \(C\), the leading sign transition occurs at

\[
\frac{x}{C}=\frac1{12t_1t_2},
\qquad
\frac{\Delta}{C}
=\frac{1+1/(t_1t_2)}{12}>
\frac16.
\tag{10}
\]

The shift by \(a_C\) in (1) is essential in the second formula. The transition is above the raw compact family's cusp region near \(\Delta/C=0.129\).

Choose fixed constants

\[
0<x_0<b<\frac1{12t_1t_2}.
\tag{11}
\]

Uniformly for \(x_0C\le x\le bC\), the crossed term in (2) and the subtracted evaluation in (4) are exponentially smaller than the first direct evaluation. Therefore, for all sufficiently large \(C\),

\[
L_C(F_\Delta)\ge\frac12e^{-2\pi t_1x}>0.
\tag{12}
\]

On the whole range \(x\ge x_0C\), one also has the exact useful lower bound

\[
L_C(F_\Delta)\ge-\kappa r_Ce^{-2\pi t_2x},
\tag{13}
\]

once \(\phi_x(t_1)>0\), which holds uniformly here at sufficiently large charge. Equation (12) quantifies the repair benefit; equation (13) retains the entire negative tail.

## A finite exponential feasibility test

All rates in this test must use one common normalization. The tail companion factors \(K_A^m\) out of the raw kernel; when using its bounds, divide both \(\Omega_C\) and \(\lambda_C\) by that same positive factor. The exact signs and feasibility criterion are unchanged. In particular one must not compare a normalized kernel intercept with an unnormalized repair weight.

Suppose the actual finite-contour representation gives a uniform lower bound on the low-primary interval

\[
\Omega_C(F_\Delta)\ge
-C^p\sum_{j=1}^J
e^{CU_j-2\pi y_jx},
\qquad x_0C\le x\le bC.
\tag{14}
\]

The index here runs over every negative contribution being bounded: the complete residue ledger, the retained compact contour, and the negative real segment. The nonnegative first real contribution may be dropped. The constants \(U_j\) are actual uniform upper intercepts for those terms. Fixed Cauchy circles around order-\(m\) poles give such exponential bounds without replacing their residues by an uncontrolled polynomial in \(\Delta\).

For the high-primary range, suppose a fixed positive real probe gives

\[
\Omega_C(F_\Delta)
\ge cC^{-q}e^{C\ell-2\pi Tx}
-C^p\sum_{j=1}^{J'}e^{C\widetilde U_j-2\pi\widetilde y_jx},
\qquad x\ge bC,
\tag{15}
\]

where

\[
0<T<t_2,\qquad T<\min_j\widetilde y_j,
\tag{16}
\]

and \(bC+a_C\) is above both actual real-integral convergence thresholds. The complementary identity \(C_0+C_1=2\) yields the positive first term even when the two real kernels differ and either trigonometric coefficient vanishes.

Define the low-primary amplitude cost

\[
W_{\rm low}
=\max_j\sup_{x_0\le s\le b}
\bigl[U_j-2\pi(y_j-t_1)s\bigr].
\tag{17}
\]

The supremum is the larger of its two endpoint values. In the particularly useful case \(y_j>t_1\) for every term, it is attained at \(s=x_0\). Retaining both endpoints permits other temperature choices as well.

There is a genuine whole-half-line sufficient test: find \(W\) such that

\[
\boxed{
W>W_{\rm low},
\qquad
\ell+2\pi(\widetilde y_j-T)b>\widetilde U_j
\quad\text{for every }j,
}
\]

\[
\boxed{
W<R_{12}+\ell+2\pi(t_2-T)b.
}
\tag{18}
\]

All inequalities must have fixed strict margins. Then \(\lambda_C=e^{CW}\) makes the full primary action strictly positive for every \(x\ge x_0C\), at all sufficiently large charges. Equations (12), (14), and (17) handle the entire low interval, including the subcusp dimensions where the full real integral cannot yet be used. Equations (9), (13), and (15) handle the tail. At \(x=bC\), the positive probe exceeds each negative term by a fixed exponential margin. The slope inequalities (16) make those margins increase thereafter, all the way to \(\Delta=\infty\). Polynomial prefactors are absorbed by the strict margins.

Vacuum positivity still requires (8). Conditions (18) are sufficient, not necessary: failure of one selected probe or of an absolute bound on a negative contribution is not a no-go theorem. Their purpose is to turn a proposed fixed-temperature repair into a concrete test covering the whole primary half-line.

## Tail control does not make the repair affordable

For any finite repair exponent \(W\), the probe method can move sufficiently far out to dominate the signed tail and every residue, provided (16) holds. The threshold is controlled by affine ratios such as

\[
\frac{\widetilde U_j-\ell}{2\pi(\widetilde y_j-T)},
\qquad
\frac{W-R_{12}-\ell}{2\pi(t_2-T)}.
\tag{19}
\]

This is uniform in charge and dimension; it is stronger than eventual positivity at each fixed charge. It does not guarantee that the threshold lies below the sign transition (10), where the low and high arguments must overlap. That overlap is the affordability issue.

Nor is an arbitrarily cold probe free. For the balanced positive-numerator/compact-inverse family, its real-kernel intercept satisfies

\[
k(t)=16(N-\varepsilon)\log2
+\varepsilon\log K_A
-\frac\pi{6t}+O(e^{-\pi/t})
\quad(t\downarrow0),
\tag{20}
\]

with the corresponding harmless constant shifts for other multiplier normalizations. The signed-degree contributions to \(1/t\) cancel. Thus choosing a smaller probe temperature improves the tail slope while lowering its exponential intercept. Both effects must be included in (18).

Finally, an additional term \(-\eta_CE_s\), \(\eta_C>0\), can increase a negative raw vacuum because \(V_C(s)<0\). On the proposed primary half-line it contributes \(-\eta_C\phi_x(s)<0\) at sufficiently large charge. It must therefore be entered as another negative term in (14)–(15), not treated as a costless independent vacuum adjustment. The \(\kappa>1\) option in (4) already expresses the analogous tradeoff within the two-temperature family.

The established spectral bound is unchanged. A signed thermal repair must satisfy the actual amplitude interval (7), the vacuum condition (8), and the whole tail budget; a favorable derivative, local zero, or vacuum-neutral normalization alone establishes none of them.

## Obstruction for the prescribed compact family

The [signed-temperature pair obstruction](signed-temperature-pair-obstruction.md) resolves the affordability question for the actual compact inverse \(A=744+i\), its bounded positive contact numerator class, and sufficiently small fixed inverse strength. For every fixed \(0<t_2<t_1<1\) and fixed \(\kappa>0\), no choice of the charge-dependent real amplitude \(\lambda_C\) makes the whole required primary half-line nonnegative at sufficiently large charge. This includes the vacuum-neutral case \(\kappa=1\) and the positive-vacuum case \(\kappa>1\).

That theorem uses the actual negative primary window to bound the required repair amplitude from below. At \(\mu_2=(1+t_2^{-2})/12\), an exact positive discrete annihilator removes the entire three-pole primary residue ledger, including its degree-\(m-1\) polynomials. The global real-phase cap and the exact integral upper bound then show that the negative correction exceeds the whole positive real contribution on the annihilator's window. Thus the conclusion does not assume a favorable sign of a far residue and does not follow merely from failure of the sufficient test (18).

An extra negative positive-measure evaluation term \(-\int E_s\,d\eta_C(s)\), \(\eta_C\ge0\), cannot repair this primary failure. Indeed

\[
\frac{-\log s}{2\pi(1/s-s)}\le\frac1{4\pi}
\qquad(0<s<1),
\]

so \(\phi_x(s)>0\) for every such \(s\) whenever \(x>1/(4\pi)\). The extra term is therefore nonpositive throughout the proposed gap half-line, provided the evaluation integral converges. This is a pointwise corollary, not a theorem about arbitrary signed temperature measures.

Temperatures moving with charge, additional positive temperature components, and other changed-kernel constructions are outside this fixed-pair obstruction. The sharp spectral coefficient remains unresolved.
