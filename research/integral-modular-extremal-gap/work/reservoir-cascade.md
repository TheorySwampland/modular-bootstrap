# A remote reserve and the modular limit

The fixed finite reservoir theorem does not imply a modular limit by diagonal selection, even if the resulting measures are positive, have integral growing prefixes, and satisfy uniform thermal bounds. This note gives a counterexample using that theorem itself, a quantitative necessary tail cost for any nonmodular integer limit, and the implication for a prospective polynomial-in-radius observability estimate. It also removes the need to freeze integer nodes in the earlier conditional compactness argument.

The [entry](../ENTRY.md) was read in full. The inputs are the [fixed finite reservoir theorem](augmented-reserve.md), its [finite-row compatibility result](feature-compatibility.md), and the [previous cascade convergence criterion](overlapping-initialization.md). The counterexample and remote transport estimate were developed jointly with the delegated `polar_lift` analysis. No improvement of the gap bound or complete initialization is claimed.

## Physical crossing and a remote perturbation

Write the reduced primary transform as

$$
\mathcal P_Q(x,y)=\sqrt y\int e^{-2\pi yE+2\pi ixJ}\,dQ(E,J),
\qquad E\ge |J|.
\tag{1}
$$

For a vacuum parameter $a$, let

$$
\mathcal H_{a,Q}(\tau)
=\bigl[V_a+\mathcal P_Q\bigr](\tau)
-\bigl[V_a+\mathcal P_Q\bigr](-1/\tau).
\tag{2}
$$

Every real Taylor coefficient of (2) at $\tau=i$ is an affine functional of $Q$. Its primary kernel has the form

$$
\Psi(E,J)=p(E,J)e^{-2\pi E},
\tag{3}
$$

where $p$ is a polynomial of bounded degree determined by the coefficient. Indeed, derivatives of the coordinate change $\tau\mapsto-1/\tau$ are finite at $i$, and both exponentials are evaluated there at $e^{-2\pi E}$. On $|J|\le E$, for a suitable integer $m$ and all sufficiently large $L$,

$$
\sup_{E\ge L,\,|J|\le E}
\bigl(|\Psi(E,J)|+|\partial_E\Psi(E,J)|\bigr)
\le K(1+L)^m e^{-2\pi L}.
\tag{4}
$$

For example, the first derivative along the imaginary axis is twice the derivative of the reduced function at $y=1$, and its primary kernel is $2(1/2-2\pi E)e^{-2\pi E}$. The zeroth crossing coefficient is identically zero and supplies no constraint.

**Proposition 1.** Let $\delta$ be supported on $E\ge L$. Suppose its same-row mass-balanced part can be represented by transports of total cost $T$, and the remaining row-mass defect has total variation $M$, also supported above $L$. Then

$$
\left|\int\Psi\,d\delta\right|
\le K(1+L)^m e^{-2\pi L}(T+M).
\tag{5}
$$

Consequently, correcting a physical crossing coefficient of size $|b|>0$ requires

$$
T+M\ge K^{-1}|b|(1+L)^{-m}e^{2\pi L}.
\tag{6}
$$

The same lower bound, with the same type of polynomial factor, holds for the unrestricted signed total mass $\|\delta\|_{\rm TV}$.

**Proof.** A same-row transport from $E$ to $E'$ changes the feature by at most $\sup|\partial_E\Psi|\,|E-E'|$. Integrate this bound over the transports and use $\sup|\Psi|$ for the mass remainder. The total-variation version follows directly from that supremum. Equation (4) gives (5), and rearrangement gives (6). $\square$

For the distant reserve, $L=(1-o(1))R^2$. Correcting a fixed nonzero physical coefficient therefore needs

$$
T+M\ge \exp[(2\pi-o(1))R^2].
\tag{7}
$$

The actual-input mass available there is $e^{4\pi\sqrt a R+o(R)}$, while the finite design theorem gives balanced transport $e^{o(R)}$. Neither can correct that physical coefficient. The theorem's analytic repair features grow at most polynomially on the real energy axis; they are not physical crossing jets. Their large distant Gram cannot be transferred to the Boltzmann-decaying kernels (3).

This obstruction concerns corrections performed only in the remote band. It does not forbid moving lower integer nodes, and it does not assert that the unweighted feature-matching theorem is weak or false.

## A diagonal counterexample with the actual input

Fix the positive exactly modular real input $\nu$ at charge $a$, with shifted gap at least $g>0$. Let $N_{\nu,J}(X)=\nu_J([g,X])$, with the physical row edge understood. Define a cumulative integer rounding $\rho_0$ by

$$
N_{\rho_0,J}(X)=\lfloor N_{\nu,J}(X)\rfloor.
\tag{8}
$$

The right-continuous integer-valued cumulative function defines a locally finite positive integer measure. Each bounded energy region has finitely many rows, and

$$
N_{\rho_0}(X)\le N_\nu(X),
\qquad
\mathcal P_{\rho_0}(0,y)\le\mathcal P_\nu(0,y).
\tag{9}
$$

The thermal inequality follows by Stieltjes integration by parts. Put $\rho_1=\rho_0+\delta_{(g,0)}$. At least one of $\rho_0,\rho_1$, with the original vacuum, is nonmodular. Otherwise their difference $\sqrt y\,e^{-2\pi gy}$ would be $S$ invariant. It is not: as $y\to\infty$, its value decays exponentially whereas its value at $1/y$ is asymptotic to $y^{-1/2}$. Fix a nonmodular choice $\rho$.

Let $C_n\to\infty$. For each $n$, let $\Phi_n$ be the finite near-null and threshold-response family at $C_n$, enlarged to finitely many rows as in the compatibility theorem. More generally, the following argument applies to any sequence of finite families to which the exact integer design theorem applies. The finite vector

$$
b_n=-\int_{E\le C_n}\Phi_n\,d(\rho-\nu)
\tag{10}
$$

is a fixed target at this stage. Choose an arbitrarily distant reservoir $A_n$, of radius $R_n$ and energy comparable to $R_n^2$, where the theorem gives a positive integer measure $\sigma_n$ satisfying

$$
\int\Phi_n\,d(\sigma_n-\nu|_{A_n})=b_n.
\tag{11}
$$

The reservoir is a finite union of row intervals; $\nu|_{A_n}$ means precisely those selected rows. Take $R_n$ large enough that $A_n$ lies above $C_n$ and

$$
\mathcal P_{\sigma_n+\nu|_{A_n}}(0,1/k)\le2^{-n},
\qquad 1\le k\le n.
\tag{12}
$$

This additional choice is possible. At fixed $n$, the row set and feature space are fixed, and the theorem gives arbitrarily large successful radii. The reservoir mass is $e^{O_a(R_n)}$, whereas its energies are of order $R_n^2$. The vanishing node displacements are included by enlarging the reservoir interval slightly.

Define

$$
\mu_n
=\nu+(\rho-\nu)|_{E\le C_n}
+\sigma_n-\nu|_{A_n}.
\tag{13}
$$

Then $\mu_n$ is positive, retains gap at least $g$, and is integral through $C_n$. Equations (10)–(11) give the exact cancellation

$$
\int\Phi_n\,d(\mu_n-\nu)=0.
\tag{14}
$$

This pairing is legitimate because the difference has compact support. Nevertheless,

$$
\mathcal P_{\mu_n}\longrightarrow\mathcal P_\rho
\quad\hbox{locally uniformly on }\mathbb H,
\tag{15}
$$

with every fixed derivative. To prove this, the part $\nu-\rho$ above $C_n$ tends to zero in every thermal norm by (9) and the input's convergence. The remote part tends to zero by (12). Polynomial derivative factors are absorbed by a slightly smaller positive Boltzmann exponent.

Uniform subexponential counting bounds can also be retained. The input has a bound $N_\nu(X)\le K(1+X)^p e^{c\sqrt X}$. Choose relative reservoir widths at most $1/4$ and take each $R_n$ far enough to absorb the finite row-count rounding error. Whenever the reservoir contributes below $X$, its upper endpoint is at most a fixed multiple of $X$, so its total integer count is bounded by $K'(1+X)^{p'}e^{c'\sqrt X}$ with constants independent of $n$. Together with (9), this bounds all the $\mu_n$ uniformly.

Thus positivity, integral growing prefixes, uniform thermal compactness, and exact finite response cancellation still permit a nonmodular integer limit. These intermediate measures are not claimed to be exactly modular. Applying a complete modular repair introduces an extra response, and controlling that response is precisely the additional information the example shows cannot be omitted.

## A necessary tail coefficient

The next result concerns exactly modular intermediate functions and therefore quantifies that missing response.

Suppose

$$
F_n=V_{a_n}+\mathcal P_{Q_n+\lambda_n}
\tag{16}
$$

is exactly modular, where $Q_n$ is a positive integer spectrum on $g_*\le E\le C_n$, $C_n\to\infty$, and the signed measure $\lambda_n$ is supported on $E>C_n$. Assume $a_n$ stays in a fixed compact charge interval, and

$$
N_{Q_n}(X)\le K(1+X)^p e^{c\sqrt X}
\tag{17}
$$

uniformly in $n$. Let $a_n\to a_*$ and $Q_n\to Q$ along a locally convergent subsequence. Such a subsequence exists under (17), and $Q$ is again locally finite and integral. Frozen prefixes are not required: finitely many unit nodes in every compact region admit a position-convergent subsequence. The count bound promotes local convergence to convergence in every thermal norm, including each fixed derivative.

Assume, for fixed $p_1,c_1,K_1$ and $D_n\ge1$,

$$
|\lambda_n|((C_n,X])
\le K_1D_n(1+X)^{p_1}e^{c_1\sqrt X},
\qquad X>C_n.
\tag{18}
$$

**Theorem 2.** If $V_{a_*}+\mathcal P_Q$ is nonmodular, then for some fixed integer $m$,

$$
\boxed{\quad
\log D_n
\ge2\pi C_n-c_1\sqrt{C_n}
-(p_1+m)\log(1+C_n)-O(1)
\quad}
\tag{19}
$$

along this subsequence. In particular, its necessary leading rate is at least $2\pi$ per unit of current processed energy.

**Proof.** Thermal convergence and the compact charge limit make $\mathcal H_{a_n,Q_n}$ converge with all derivatives to $\mathcal H_{a_*,Q}$. This is a nonzero real-analytic function if the limit is nonmodular. Hence some fixed Taylor coefficient at $i$ has a nonzero limiting value $b$. Write its primary kernel as (3), with degree bounded by $m$ after enlarging $m$ if needed.

Exact modularity of (16) gives

$$
\ell(a_n,Q_n)=-\int\Psi\,d\lambda_n,
\qquad |\ell(a_n,Q_n)|\ge |b|/2
\tag{20}
$$

for large $n$. Stieltjes integration by parts in (18), using the eventually decreasing function $(1+E)^m e^{-2\pi E}$, yields

$$
\left|\int\Psi\,d\lambda_n\right|
\le K_2D_n(1+C_n)^{p_1+m}
e^{-2\pi C_n+c_1\sqrt{C_n}}.
\tag{21}
$$

For example, the derivative of the exponent $-2\pi E+c_1\sqrt E$ is bounded above by a fixed negative constant for large $E$, so its tail integral costs only a constant times the displayed endpoint factor. Combining (20)–(21) proves (19). $\square$

More generally, without assuming a nonzero limiting coefficient, the same proof gives the explicit estimate

$$
\log D_n\ge
2\pi C_n-c_1\sqrt{C_n}-(p_1+m)\log(1+C_n)
+\log|\ell(a_n,Q_n)|-O(1)
\tag{22}
$$

whenever that coefficient is nonzero. This identifies the actual prefix crossing defect as the quantity that must shrink if a smaller complete response is sought. It is a necessary estimate, not a restatement of an assumed sufficient error budget.

Conversely, if the data in (16)–(18) obey $\limsup\log D_n/C_n<2\pi$, every compactness limit is modular. This follows either from (19) or from local convergence of the tails near $i$. Integer node positions may be revisited, and charges may move inside a compact window. A normalized gap inequality passes to the charge and spectrum limits. These freedoms therefore fit the conditional compactness method, but they do not change the critical rate in (19).

## What a polynomial radius loss would buy

Suppose a future quantitative feature theorem established a complete-response bound of the prospective form

$$
D(C,R)\le\exp[B(C)]\,R^{k(C)},
\qquad k(C)=O(C),
\tag{23}
$$

after incorporating the source size, remaining inverse, and threshold anchor. This is not asserted by the current fixed-family theorem. If (23) controls only transport, those further complete-response costs still have to be added.

The logarithmic cost available from this estimate is

$$
\log D(C,R)\le B(C)+k(C)\log R.
\tag{24}
$$

For a polynomial reservoir radius $R=C^q$, the second term is $O(C\log C)$. A first-success bound $R\le\exp[\operatorname{poly}(C)]$ permits a still larger cost. Thus estimates of these forms, with an exponent proportional to $C$, do not by themselves certify a rate below $2\pi C$. This is a limitation of the available upper bound, not a lower bound asserting that the actual response attains it. If the power is normalized as $(R/\sqrt C)^{k(C)}$, the same issue remains whenever $R/\sqrt C$ grows polynomially. A constant ratio would instead give a linear cost whose coefficient could be tested.

A two-cutoff schedule does not automatically fix this accounting. Suppose the stage with processed prefix $C_n$ uses radius $R_n$, and one chooses the next prefix $C_{n+1}$ of order $R_n^2$. The previous coefficient may indeed satisfy

$$
\frac{\log D_n}{C_{n+1}}\ll1.
\tag{25}
$$

But $F_n$ is integral only through $C_n$. After integerizing the larger prefix, the new exact modular function has a fresh coefficient $D_{n+1}$, which must be compared with $C_{n+1}$, not with a later cutoff. Inserting (24) again gives the fresh term $k(C_{n+1})\log R_{n+1}$. Merely shifting the observation index pays the old response and leaves this new one unpaid.

Exact protection of the earlier integer nodes does not change that conclusion: the Schur identity in [overlapping initialization](overlapping-initialization.md) computes the same protected union solve. Continuous remote anchors need not be frozen, but their actual response remains part of $\lambda_n$ in (18).

The quantitative improvement that would close this route is now narrower. One needs either an actual complete-response cost below $\exp[(2\pi-\varepsilon)C]$ at the current processed cutoff, with a retained uniform integer count bound, or source-dependent cancellation that makes every relevant prefix crossing defect shrink while bypassing a total-variation estimate. Polynomial-in-radius losses are useful toward such an estimate, but the fixed-family theorem and a later large cutoff alone do not provide it.
