# Compact moving-temperature repair obstruction

Date: 2026-10-23. Status: the vacuum-neutral two-temperature repair fails even when both temperatures depend on charge and approach one another arbitrarily fast, provided they remain in a fixed compact subinterval of \((0,1)\). The proof covers the whole required primary half-line and removes the entire raw residue ledger by an exact positive averaging operator. No lower bound on the temperature separation is assumed.

The [entry](../ENTRY.md) was read in full. The scalar divided-difference estimate is proved in [coalescing-temperature-ratio.md](coalescing-temperature-ratio.md). The raw compact-pole action and exact real-integral upper bound are those of [compact-pole-residue.md](compact-pole-residue.md) and [signed-thermal-tail.md](signed-thermal-tail.md). No numerical producer, old certificate, or parameter scan is run.

## Family and conclusion

Retain the actual compact inverse \(A=744+i\), a positive contact numerator satisfying

\[
N_C\le1/700,\qquad
\operatorname{Re}B>8124,\qquad |B|<23300,
\]

\[
m=\lfloor\epsilon C\rfloor,
\qquad r_C=\frac18+3\left(N_C-\frac mC\right),
\tag{1}
\]

with a sufficiently small fixed \(\epsilon>0\). Use both actual HMR channels and their complete residue ledger. Divide the raw functional and every proposed correction coefficient by the same positive factor \(K_A^m\), so that all rates below have one common normalization. Denote this normalized raw functional by \(\Omega_C\).

Fix

\[
0<\tau_-<\tau_+<1,
\qquad
\tau_-\le t_{2,C}<t_{1,C}\le\tau_+.
\tag{2}
\]

There is no regularity, convergence, or separation requirement on the two sequences. Put

\[
a_C=(C-1)/12,
\quad x=\Delta-a_C,
\quad
\phi_x(t)=e^{-2\pi tx}-t^{-1}e^{-2\pi x/t},
\]

\[
W_C(t)=-V_C(t)>0,
\quad
V_C(t)=e^{2\pi a_Ct}(1-e^{-2\pi t})^2
-t^{-1}e^{2\pi a_C/t}(1-e^{-2\pi/t})^2.
\tag{3}
\]

The exact vacuum-neutral correction is

\[
L_C=E_{t_{1,C}}
-\frac{W_C(t_{1,C})}{W_C(t_{2,C})}E_{t_{2,C}}.
\tag{4}
\]

For every sufficiently small fixed \(\epsilon\), and every sufficiently large \(C\), no real choice of \(\lambda_C\) makes

\[
\Omega_C(F_\Delta)+\lambda_C L_C(F_\Delta)
\tag{5}
\]

nonnegative on the entire primary half-line beginning below the raw cusp threshold. In particular this excludes a repair of the proposed gap near \(0.11631431C\). The failure occurs either in the actual raw negative window \([Cr_C+2,Cr_C+8]\), or at a higher primary dimension specified below.

The constants may depend on the fixed compact interval in (2), but not on the moving temperatures or their separation. The coefficients \(\lambda_C\) may grow arbitrarily fast with charge.

## Exact coalescence factor

Write

\[
h_C(t;x)=\frac{\phi_x(t)}{W_C(t)},
\qquad \delta_C=t_{1,C}-t_{2,C}>0.
\tag{6}
\]

The correction is the exact divided difference

\[
L_C(F_\Delta)=W_C(t_{1,C})
[h_C(t_{1,C};x)-h_C(t_{2,C};x)].
\tag{7}
\]

Let \(\Delta_b=Cr_C+\xi_C\), \(2\le\xi_C\le8\), be a raw negative point, and put \(x_b=\Delta_b-a_C\). The scalar lemma gives uniformly under (2)

\[
0<L_C(F_{\Delta_b})
\le K\min(1,C\delta_C)\,\phi_{x_b}(t_{1,C}).
\tag{8}
\]

Choose one fixed \(D>0\), depending only on (2), large enough for the scalar lemma and for

\[
D>\frac{1+\tau_-^{-2}}{12}.
\tag{9}
\]

Define

\[
x_F=\frac{a_C}{t_{2,C}^2}+D,
\qquad \Delta_F=a_C+x_F.
\tag{10}
\]

For every \(0\le s\le7m\), the same scalar estimate gives

\[
-L_C(F_{\Delta_F+s})
\ge c\delta_C\,
\frac{W_C(t_{1,C})}{W_C(t_{2,C})}
\phi_{x_F+s}(t_{2,C})>0.
\tag{11}
\]

The proof differentiates the exact normalized function in (6), with the full vacuum factors retained. At the raw negative window its logarithmic derivative is positive of order \(C\). At (10) and above it is bounded above by a fixed negative constant throughout the temperature interval. Integrating these derivative bounds proves (8)–(11) before any subtraction is approximated.

Because

\[
\frac{\delta_C}{\min(1,C\delta_C)}\ge\frac1C,
\tag{12}
\]

arbitrarily small separation creates only a common factor which cancels from the repair-cost comparison. This includes exponentially and super-exponentially close temperatures. Estimating the two evaluations separately and then subtracting their asymptotics would not justify this conclusion.

## Raw negative cost

The actual compact-pole saddle theorem gives constants \(c,p>0\) and a rate \(P_C\) such that

\[
-\Omega_C(F_{\Delta_b})
\ge cC^{-p}e^{CP_C}.
\tag{13}
\]

By making the fixed inverse strength sufficiently small, its uniform rate can be chosen to satisfy

\[
\boxed{P_C+2\pi r_C>\frac4{25}.}
\tag{14}
\]

The underlying positive-base margin is explicit:

\[
-\log2+.06990811956+\frac\pi4
+(6\pi-8\log2)N_C>.16215.
\tag{15}
\]

The compact inverse saddle and the actual cusp rate vary continuously for sufficiently small inverse strength; integer rounding is retained in \(P_C,r_C\). This leaves the strict margin in (14). This is the same actual residue lower bound used in the fixed-temperature obstruction, not a favorable contour-phase surrogate.

If \(\lambda_C\le0\), (8) and (13) already make (5) negative at \(\Delta_b\). If \(\lambda_C>0\) repairs that point, it must satisfy

\[
\lambda_C\ge
\frac{-\Omega_C(F_{\Delta_b})}{L_C(F_{\Delta_b})}.
\tag{16}
\]

Combining (8), (11), (12), and (16),

\[
-\lambda_C L_C(F_{\Delta_F+s})
\ge\frac{c'}C[-\Omega_C(F_{\Delta_b})]
\frac{W_C(t_{1,C})}{W_C(t_{2,C})}
\frac{\phi_{x_F+s}(t_{2,C})}
{\phi_{x_b}(t_{1,C})}.
\tag{17}
\]

Every dependence on the potentially tiny \(\delta_C\) has disappeared.

## Uniform far-window rate

The remaining factors in (17) have uniform ordinary asymptotics on the compact interval (2):

\[
\frac{W_C(t_1)}{W_C(t_2)}
\asymp
e^{2\pi a_C(1/t_1-1/t_2)},
\qquad
\phi_x(t)\asymp e^{-2\pi tx}
\tag{18}
\]

on the positive scaled dimensions used here. The comparison constants are independent of the moving temperatures. The exact \(C-1\) shift contributes only bounded factors.

For \(0\le s\le7m\), equations (10), (13), and (17) therefore give the negative correction rate at least

\[
P_C+2\pi\left[t_1(r_C-1/12)+\frac1{12t_1}\right]
-\frac\pi{3t_2}-14\pi\epsilon+o(1).
\tag{19}
\]

Since \(r_C<1/6\), the bracket is at least \(r_C\) for \(0<t_1<1\): its derivative is negative, and its minimum is attained at one. Equations (14) and (19), with \(\epsilon\) sufficiently small, imply the uniform lower bound

\[
\boxed{
-\lambda_C L_C(F_{\Delta_F+s})
\ge c''C^{-p'}
\exp\!\left[C\left(\frac3{20}-\frac\pi{3t_{2,C}}\right)\right],
\quad0\le s\le7m.
}
\tag{20}
\]

For example the restriction \(\epsilon\le10^{-5}\), combined with the smallness needed for (14), leaves more than the required margin. All estimates remain uniform even if the temperature separation is much smaller than any exponential in \(C\).

## Entire positive term and exact residue removal

Put \(\mu_2(t_2)=(1+t_2^{-2})/12\). Condition (9) ensures

\[
\Delta_F\ge\mu_2(t_{2,C})C.
\tag{21}
\]

The global real-integral estimate therefore bounds the whole nonnegative real contribution on the far window by

\[
\boxed{
C_0I_0(\Delta)+C_1I_1(\Delta)
\le K\sqrt C\,
\exp\!\left[C\left(\frac{13}{100}
-\frac\pi{3t_{2,C}}\right)\right].
}
\tag{22}
\]

Its constant is uniform for \(t_{2,C}\) in the fixed compact interval: the phase cap, the fixed-power endpoint extraction, and the bounded scaled-energy interval in that proof are all uniform there. The two actual channels need not have equal real integrals.

Above this convergence threshold, the exact raw action is the positive term in (22) plus its three left-pole residue terms. Each residue is an exponential times a polynomial in \(\Delta\) of degree at most \(m-1\). The [positive discrete annihilator](signed-temperature-pair-obstruction.md) removes their entire sum exactly, with nonnegative weights of total mass one supported on shifts \(0\le s\le7m\). The pole locations, and hence the required frequencies, are fixed by \(A=744+i\); the coefficients and numerator multiplicities may depend on charge.

Apply this operator starting at \(\Delta_F\). The raw residue sum vanishes exactly. Equation (22) bounds the averaged positive real term, while (20) bounds the averaged correction from above by a strictly larger negative quantity. Their exponent gap is \(3/20-13/100=1/50\), so the averaged repaired action is negative for all sufficiently large \(C\). At least one dimension in \([\Delta_F,\Delta_F+7m]\) consequently has negative action.

This proves the theorem. It neither discards a far residue nor assumes its sign, and it controls a dimension on the actual unbounded primary half-line.

## Vacuum and precise scope

The correction (4) has exactly zero action on \(F_0-2F_1+F_2\). It therefore cannot alter the original vacuum sign. The primary obstruction above is stronger: it rules out the repair independently of that sign.

For \(\lambda_C\ge0\), replacing (4) by

\[
E_{t_{1,C}}-\kappa_C
\frac{W_C(t_{1,C})}{W_C(t_{2,C})}E_{t_{2,C}},
\qquad\kappa_C\ge1,
\tag{23}
\]

only lowers the primary action wherever \(\phi_x(t_{2,C})>0\). Thus it cannot repair the failure, even though \(\kappa_C>1\) makes its vacuum contribution positive. The same pointwise statement applies to additional terms \(-\int E_t\,d\eta_C(t)\), \(\eta_C\ge0\), whenever the integral exists. These corollaries do not classify arbitrary signed temperature measures or negative amplitudes multiplying a vacuum-positive pair.

The theorem allows arbitrary coalescence and arbitrary charge dependence inside (2). It does not cover temperatures approaching zero or one, larger moving temperature grids, or changed-kernel constructions. The exact even-log-temperature boundary identity in the scalar companion is recorded for future use, not invoked as a uniform endpoint theorem here. The established spectral bound remains unchanged.
