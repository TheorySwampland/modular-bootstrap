# A thermal pair obstruction for the actual source

Splitting coincident integer nodes while preserving their first thermal moment gives a positive second-order response in the direction required by thermal mean rounding. It cannot supply a small correction in the permanent $\ell^2$ node chart when the actual source lies substantially below the correcting nodes. The necessary total displacement is exponentially large in that energy separation.

The qualification “coincident” matters. A separated pair retains a linear response proportional to its initial separation. The estimate below includes that term. It does not obstruct general first-order Newton correction, a different movement norm, or the existence of integral modular spectra.

The [entry](../ENTRY.md) was reread in full. The input is the exact actual-cell Peano formula in [thermal mean rounding](thermal-mean-rounding.md), equations (11)--(20). The permanent chart is the one in [movable cascade](movable-cascade.md), equations (3) and (12). This note contains a new analytic deduction, without numerical computation or separate review.

## Actual defect

Fix an admissible positive real modular input $\nu$ with canonical parameter $a$ and shifted gap

$$
g\ge\frac7{4\pi}.
\tag{1}
$$

Use consecutive unit-mass quantile cells $\mu_i$ on each spin row and their thermal means

$$
\psi(E)=(1-4\pi E)e^{-2\pi E},
\qquad
\psi(x_i)=\int\psi\,d\mu_i,
\qquad
Q=\sum_i\delta_{(x_i,J_i)}.
\tag{2}
$$

The spectrum $Q$ is integral, locally finite, thermally summable, and retains the gap. Its discrepancy $\sigma=Q-\nu$ preserves the first $\psi$ moment on every row.

Let

$$
\Phi_3(E)=e^{-2\pi E}L_3(4\pi E),
\qquad
\mathcal D_\psi
=\partial_E^2-\frac{\psi''}{\psi'}\partial_E.
\tag{3}
$$

The function $\Phi_3$ is a genuine physical odd radial crossing test. The actual Peano kernels $P_i\ge0$ satisfy

$$
b:=-\sigma(\Phi_3)
=\sum_i\int P_i(E)w(E)\,dE,
\qquad
w(E)=\mathcal D_\psi\Phi_3(E).
\tag{4}
$$

Writing $x=4\pi E$, their coefficient is

$$
w(E)
=(4\pi)^2e^{-x/2}
\frac{x^3-12x^2+45x-60}{6(x-3)}>0
\qquad(x\ge7).
\tag{5}
$$

Thus $b>0$ for every nonintegral input; $b=0$ precisely when every unit cell is Dirac and $Q=\nu$ already. All sums in (4) converge absolutely.

This is an actual modular source. Since $\nu$ solves the full crossing equation with the canonical vacuum, any correction of $Q$ to another spectrum with that same vacuum must change the primary $\Phi_3$ sum by exactly $b$.

There is a useful quantitative condition on the input, rather than an assumed generic source. If one actual unit cell lies in an interval $I$ of width $h\le1$, then

$$
b\ge
\frac12e^{-4\pi h}
\left(\min_{E\in I}w(E)\right)
\operatorname{Var}_{\mu_i}(E).
\tag{6}
$$

This follows from the Peano variance bound. In particular, for a family with one cell in $[\xi a,\xi a+1]$ and

$$
\operatorname{Var}_{\mu_i}(E)\ge e^{-o(a)},
\tag{7}
$$

where $\xi>0$ is fixed, one has

$$
b\ge e^{-2\pi\xi a+o(a)}.
\tag{8}
$$

Modularity alone has not been shown to guarantee (7), or to locate a non-Dirac cell at such an energy. Integral inputs have no such cell. A nonintegral input may have arbitrarily small cell variance. Equations (6)--(8) are explicit conditions on the actual input; the fixed-charge positivity $b>0$ in (4) needs no such quantitative condition.

## Pair response

Pair some unit nodes of $Q$ on the same spin row. For pair $k$, write the initial energies as $E_{k,-},E_{k,+}$ and the final energies as

$$
E_{k,\pm}'=E_{k,\pm}+\delta_{k,\pm}.
\tag{9}
$$

Assume

$$
\begin{gathered}
E_{k,\pm}\ge L,\qquad
|\delta_{k,\pm}|\le\frac12,\qquad
d_k:=|E_{k,+}-E_{k,-}|\le h_0,\\
\psi(E_{k,-}')+\psi(E_{k,+}')
=\psi(E_{k,-})+\psi(E_{k,+}),
\end{gathered}
\tag{10}
$$

where $h_0$ is fixed and $L$ is sufficiently large. Put

$$
r_k^2=\delta_{k,-}^2+\delta_{k,+}^2.
\tag{11}
$$

There is a constant $C_{h_0}$, independent of the actual input, $L$, and the number of pairs, such that

$$
\boxed{
\left|
\Phi_3(E_{k,-}')+\Phi_3(E_{k,+}')
-\Phi_3(E_{k,-})-\Phi_3(E_{k,+})
\right|
\le
C_{h_0}(1+L)^2e^{-2\pi L}
(d_kr_k+r_k^2).
}
\tag{12}
$$

To prove this, use the increasing coordinate $z=\psi(E)$ and define

$$
\widetilde\Phi(z)=\Phi_3(\psi^{-1}(z)).
\tag{13}
$$

The preserved pair mean means that its two $z$ increments are $t$ and $-t$. Also,

$$
\widetilde\Phi''(z)
=\frac{w(E)}{\psi'(E)^2}.
\tag{14}
$$

Taylor's formula bounds the pair response by

$$
\sup|\widetilde\Phi''|\,
|t|\bigl(|z_{k,+}-z_{k,-}|+|t|\bigr).
\tag{15}
$$

The energy interval involved has length at most $h_0+1$. On it,
$|(\log\psi')'|\le2\pi$, so the ratio of its largest and smallest $\psi'$ is bounded by a constant depending only on $h_0$. The two factors in (15) are at most $\sup\psi'$ times the corresponding energy displacement and initial separation. Finally, (5) gives

$$
\sup_{E\ge L-1/2}w(E)
\le C(1+L)^2e^{-2\pi L}.
\tag{16}
$$

These statements prove (12).

For a finite or countable collection with finite indicated sums, let

$$
R^2=\sum_kr_k^2,\qquad D^2=\sum_kd_k^2.
\tag{17}
$$

Summing (12) and applying Cauchy--Schwarz gives

$$
\boxed{
|\Delta_{\rm pair}\Phi_3|
\le C_{h_0}(1+L)^2e^{-2\pi L}(DR+R^2).
}
\tag{18}
$$

The countable case follows by absolute convergence of the right side. A useful version without the requirement $D<\infty$ retains the decaying coefficient at each pair:

$$
\begin{aligned}
|\Delta_{\rm pair}\Phi_3|
&\le C_{h_0}(D_wR_w+R_w^2),\\
D_w^2&=\sum_k(1+\ell_k)^2e^{-2\pi\ell_k}d_k^2,\\
R_w^2&=\sum_k(1+\ell_k)^2e^{-2\pi\ell_k}r_k^2,
\qquad \ell_k=\min(E_{k,-},E_{k,+}).
\end{aligned}
\tag{19}
$$

Only coincident pairs have $d_k=0$ and a purely quadratic response. Applying that conclusion to initially separated pairs would be incorrect.

## Necessary movement

Suppose the complete correction uses only pairs satisfying (10), leaves the other nodes unchanged, and restores the $\Phi_3$ crossing equation. Equations (4) and (18) require

$$
DR+R^2
\ge
\frac{b\,e^{2\pi L}}{C_{h_0}(1+L)^2}.
\tag{20}
$$

For initially coincident pairs this becomes

$$
\boxed{
R\ge
\frac{\sqrt b}{\sqrt{C_{h_0}}(1+L)}e^{\pi L}.
}
\tag{21}
$$

At one fixed charge, every nonintegral actual input has $b>0$. Therefore, moving the correcting coincident pairs to a cutoff $L\to\infty$ forces their total physical $\ell^2$ displacement to diverge at least as $e^{\pi L}/(1+L)$. A fixed nonzero physical defect cannot be hidden in small quadratic splits of arbitrarily remote integer nodes.

For the explicit large-charge cell condition (7), with pair cutoff $L=\lambda a$ and fixed $\lambda>\xi$, (21) gives

$$
\boxed{
R\ge e^{\pi(\lambda-\xi)a+o(a)}.
}
\tag{22}
$$

The same exponential lower bound follows from (20) if the initial separation norm satisfies $D=e^{o(a)}$. If $D$ is large, its linear term must be retained; no conclusion of the form (22) follows without controlling it.

The quadratic scaling is intrinsic. Starting with two coincident nodes at $E_0$, take their $\psi$ coordinates to be $\psi(E_0)\pm t$. As $t\to0$,

$$
\Delta_{\rm pair}\Phi_3
=\frac{w(E_0)}{\psi'(E_0)^2}t^2+O_{E_0}(t^4),
\qquad
r^2=\frac{2t^2}{\psi'(E_0)^2}+O_{E_0}(t^4).
\tag{23}
$$

Thus the response per squared displacement tends to $w(E_0)/2$, whose large-$E_0$ scale is $E_0^2e^{-2\pi E_0}$. The exponential coefficient in (21)--(22) is not an artifact of estimating a first-order response as a second-order one.

## Permanent chart limitation

The permanent construction in [movable cascade](movable-cascade.md) uses scales $s_i\le1/2$ and requires summable normalized $\ell^2$ movement. Such a construction keeps the total physical $\ell^2$ displacement bounded. Equations (21)--(22) exclude replacing its missing all-order linear estimate by remote, initially coincident, $\psi$-centered pair splits under the stated actual-source condition.

An enormous number of pairs could each move by a very small amount while their total $\ell^2$ displacement is large. Accordingly, this argument does not exclude an $\ell^\infty$ chart, a thermal weighted norm, or a construction with other convergence control. Nor does it exclude ordinary Newton shifts, which need not preserve the first $\psi$ moment separately on every pair and can have a linear response.

There is also a simple limitation on a proposed monotone Peano cancellation. The initial kernel in (4) is nonnegative. If a correction has positive Peano response kernel $P_{\rm corr}$ and retains
$0\le P_{\rm corr}\le P$ row by row, then its remaining $\Phi_3$ defect is

$$
-\sum_J\int (P-P_{\rm corr})(E,J)w(E)\,dE.
\tag{24}
$$

It cannot vanish unless $P_{\rm corr}=P$ almost everywhere. Equality of the complete Peano kernels, together with the preserved row mass and first $\psi$ moment, removes the entire row discrepancy and returns the original measure $\nu$. If $\nu$ is genuinely nonintegral, this cannot be the endpoint of an integer-node construction. A successful physical-quotient correction must therefore allow an overshoot of this positive kernel somewhere, or use a different representation.

The result is a scoped obstruction to a particular nonlinear replacement for the all-order source estimate. It is not an obstruction to the actual finite-block Newton theorem, general permanent-node correction, or equality of the real and integral asymptotic gap slopes.
