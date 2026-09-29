# Full endpoint cone and necessary odd-spin growth

Date: 2026-09-29. Starting revision: `e3758ec`. The [entry](../../../ENTRY.md) and [problem](../../../input/problem.md) were reread. This note extends the endpoint alternative to every integer spin and derives the necessary growth of the previously omitted odd sector. It does not prove existence or nonexistence of the full representing measure at the target gap and changes no κ bound.

The new quantitative requirement is a fourth odd-spin moment of Cardy size. It excludes every eventual support restriction \(|J|\le C E^\alpha\) with \(\alpha<3/4\), but is compatible with purity, integer spin, positive integer multiplicity, local finiteness, and any prescribed finite gap. An explicit discrete spectrum verifies that compatibility at both endpoint limits; it does not satisfy the complete endpoint identity.

## Full-cone alternative

Use the exact endpoint kernel \(\mathcal A_r(E,J)\), vacuum \(K_r(A)\), and parameter formulas from [the signed-measure report](../../signed-angular-repair/signed-measure/REPORT.md). Put

\[
t_r=\frac{\pi r}{1+r^2},\quad d_r=\pi r,\quad
Y_g=\{(E,J):J\in\mathbb Z,\ E\ge\max(g,|J|)\}.
\]

At each fixed \(0<r\le1\), the crossed part has the same uniform positive endpoint tail for every integer spin. The physical part \(p_r(J)\mathbf1_{J\text{ odd}}e^{-t_rE}\) is nonnegative, and \(p_r\le4\). Consequently there are constants \(b_r,B_r,T_r>0\) such that

\[
\mathcal A_r(E,J)\ge b_re^{-\pi rE}\quad(E\ge T_r),
\qquad |\mathcal A_r(E,J)|\le B_re^{-t_rE}\quad(E\ge0),
\tag{1}
\]

uniformly in integer spin. The anchor still obeys \(\mathcal A_1(E,J)>e^{-\pi E}/4\) for \(E\ge2\).

For every fixed \(A\ge1\) and \(g\ge2\), exactly one of the following alternatives holds:

* There is a finite signed endpoint combination with \(\sum_i a_i\mathcal A_{r_i}\ge0\) everywhere on \(Y_g\) and \(\sum_i a_iK_{r_i}(A)<0\).
* There is a positive Radon measure \(\nu\) on \(Y_g\), with every positive-temperature Boltzmann moment finite, such that

\[
\int_{Y_g}\mathcal A_r(E,J)\,d\nu(E,J)=K_r(A)
\qquad(0<r\le1).
\tag{2}
\]

Here the measure is an auxiliary positive-measure relaxation. It is not required to have integer atomic multiplicities, and (2) alone is not asserted equivalent to full modular invariance.

**Closure justification.** The signed-measure proof carries over with one changed exponent. Weight approximate representing measures by the positive anchor \(\mathcal A_1\). Bounds on each observed moment and the first estimate in (1) give uniform bounds on \(\int e^{-\pi rE}d\nu_n\). The anchor upper bound now has exponent \(t_1=\pi/2\), so choose a hotter observed parameter \(r'<1/2\) for tightness. To pass the moment at an arbitrary \(r\), choose an observed \(r'>0\) satisfying

\[
\pi r'<t_r,
\]

and use

\[
\int_{E>R}|\mathcal A_r|d\nu_n
\le B_re^{-(t_r-\pi r')R}\int e^{-\pi r'E}d\nu_n.
\tag{3}
\]

This gives uniform integrability and a positive limit matching a countable dense parameter set, hence all parameters. Finite-dimensional cone separation supplies the other alternative if no limit measure exists. A representing measure excludes the signed certificate by integration, so the alternatives are mutually exclusive.

The integral in (2) again continues analytically to every real \(r>0\). In a sufficiently small complex neighborhood of a real \(r_0\), purity controls the new physical factor as well: the angular growth in \(p_r(J)\) is at most \(C e^{|\operatorname{Im}L_r||J|}\), and \(\operatorname{Re}t_r-|\operatorname{Im}L_r|>0\) after reducing the neighborhood. The Boltzmann moment then provides a local holomorphic majorant. The previously checked crossed factors are treated identically.

## Thermal consequence of representation

Assume the second alternative, and write

\[
P(s)=\int e^{-sE}d\nu(E,J),\qquad C_A=8\pi^2A.
\]

All limits in this note take temperature to zero at a **fixed** real \(A>0\) and a fixed representing measure. They are not asserted uniform as \(A\) also varies.

The representation implies

\[
\boxed{\limsup_{s\downarrow0}
\frac{s e^{-C_A/s}P(s)}{2\pi}\le1.}
\tag{4}
\]

It also implies the logarithmic Cardy rate

\[
\log P(s)=\frac{C_A}{s}+O_{A,\nu}(\log(1/s)).
\tag{5}
\]

**Proof.** At sufficiently small \(r\), the crossed part alone obeys a uniform lower bound \(c_0e^{-\pi rE}\) for \(E\ge1/r\). Indeed its leading outer cusp is \(R_L e^{-\pi rE}/4\); the relative outer ordinary-S term is \(-2e^{-3\pi rE}\), the middle-angle error is \(O(r^2e^{-2\pi rE})\), and the center error is \(O(r^{-1}e^{-\pi E/r})\). On \(rE\ge1\) these errors are uniformly smaller than the positive leading coefficient after fixing a sufficiently small upper bound for \(r\). The physical part is nonnegative. On the complementary interval the negative part is bounded by \(C/r\).

For any fixed \(\epsilon>0\), local counting satisfies

\[
\nu(E\le1/r)\le e^{\epsilon/r}P(\epsilon).
\]

Choosing \(\epsilon<8\pi A\), the exact moment identity and the known small-endpoint vacuum asymptotic

\[
K_r(A)\sim\frac1{2r}e^{8\pi A/r}
\quad(r\downarrow0)
\tag{6}
\]

give the preliminary upper estimate

\[
P(s)\le C_{A,\nu}s^{-1}e^{C_A/s}
\tag{7}
\]

for all sufficiently small \(s\). The finite null-state factors in (6) tend to one in the dominant center ordinary-S term; all other vacuum terms are exponentially smaller.

Let

\[
D_r=\int_{J\text{ odd}}p_r(J)e^{-t_rE}d\nu\ge0.
\]

The exact endpoint contribution to the crossed primary part is

\[
\frac{R_L}4P(\pi r)-\frac{R_L}2P(4\pi r).
\]

The absolute middle-angle contribution is \(O(r^2P(m_r))\), with \(m_r\ge3\pi r\) for small \(r\); the center contribution is \(O(r^{-1}P(q_r))\), with \(q_r\ge\pi/r\). Estimate (7) makes every term except \(P(\pi r)\) exponentially smaller than (6). Thus

\[
K_r(A)=D_r+\frac{R_L}4P(\pi r)+o(K_r(A)).
\tag{8}
\]

Since \(D_r\ge0\) and \(R_L\to1\), (8) proves (4).

For the lower exponential rate, the elementary kernel bound gives \(K_r(A)\le C r^{-1}P(t_r)\) at small \(r\). Since \(t_r=\pi r/(1+r^2)\), (6) implies \(\log P(t_r)\ge C_A/t_r-O_{A,\nu}(\log(1/t_r))\). Together with (7), this proves (5). ∎

The upper prefactor in (4) is enough for the spin-moment consequence below. No exact asymptotic equality for \(P\) is inferred for a general representing measure.

## Odd fourth moment

Define

\[
M_4(s)=\int_{J\text{ odd}}(J^2-1)^2e^{-sE}d\nu.
\]

Purity and the Boltzmann condition make this finite for every \(s>0\). Analytic continuation of (2) to \(r\to\infty\), together with the previously proved vacuum asymptotic, gives

\[
D_r\sim\frac{12\pi^2A^2}{r}e^{8\pi Ar}.
\tag{9}
\]

Indeed the absolute crossed integral is at most \(12rP(\pi r)=O_{\nu}(r)\), whereas the vacuum grows exponentially.

The exact identity

\[
p_r(J)=4\sin^2\frac{(J+1)L_r}{4}\sin^2\frac{(J-1)L_r}{4}
\le\frac{L_r^4}{64}(J^2-1)^2
\]

holds for every real spin. Thus \(M_4(t_r)\ge64D_r/L_r^4\). On the large-\(r\) branch, \(t_r\sim\pi/r\), \(L_r\sim t_r^2/\pi\), and \(8\pi Ar=C_A/t_r+o(1)\). Consequently

\[
\boxed{\liminf_{s\downarrow0}
s^7e^{-C_A/s}M_4(s)\ge768\pi^5A^2.}
\tag{10}
\]

Combining this with (4) yields

\[
\boxed{\liminf_{s\downarrow0}s^6\frac{M_4(s)}{P(s)}
\ge384\pi^4A^2.}
\tag{11}
\]

In particular the odd sector must have unbounded spin. More strongly, for every \(\alpha<3/4\), no constants \(B,E_0\) can make its support satisfy

\[
|J|\le B(1+E)^\alpha\qquad(E\ge E_0).
\tag{12}
\]

To prove this, suppose (12) held. Put \(k=4\max(\alpha,0)\), and use a slightly hotter temperature \(s-s^2\). The elementary moment bound \(\sup_{E\ge0}(1+E)^k e^{-s^2E}=O_k(s^{-2k})\), followed by (7), gives

\[
M_4(s)\le C_{A,\nu,B}s^{-8\max(\alpha,0)-1}e^{C_A/s}.
\]

The factor \(e^{C_A/(s-s^2)-C_A/s}\) is bounded as \(s\to0\). This upper estimate contradicts (10) when \(\alpha<3/4\). Hence arbitrarily high energies contain positive odd-spin measure beyond every such subcritical power bound. This is a support consequence of the exact full endpoint representation, not a contradiction to purity's weaker upper bound \(|J|\le E\).

## Sharp endpoint compatibility with discrete spectra

The necessary endpoint growth does not itself exclude any finite gap. Here is an explicit realization of both leading limits, satisfying the kinematic and convergence conditions of the target spectrum but **not asserted to satisfy (2) or modular invariance**.

Fix any \(A>0\) and any finite \(g\ge0\). Set

\[
b=4\pi\sqrt{2A},\qquad
C_0=\sqrt{\frac{2\pi}{b}},\qquad
\gamma=\left(\frac3{4\pi^2A}\right)^{1/4}.
\]

For every sufficiently large integer \(n\), place an atom at energy \(E_n=n\), with \(J_n\) the nearest positive odd integer to \(\gamma n^{3/4}\), and integer multiplicity

\[
d_n=\left\lfloor C_0 n^{-1/4}e^{b\sqrt n}\right\rfloor.
\tag{13}
\]

Start at an integer \(N>g\) large enough that \(d_n\ge1\) and \(J_n\le n\) for all \(n\ge N\). Add a scalar atom of multiplicity one at \(E=g\). This gives exact gap \(g\), strict purity for the high-energy atoms, integer spin and multiplicity, local finiteness, and convergence against every positive Boltzmann temperature.

The Laplace saddle is

\[
n_*=(b/(2s))^2=\frac{8\pi^2A}{s^2}.
\]

Setting \(n=z^2\) in the corresponding integral gives

\[
\int_0^\infty n^{-1/4}e^{b\sqrt n-sn}\,dn
\sim\frac{\sqrt{2\pi b}}s e^{b^2/(4s)}.
\]

The lattice spacing is negligible compared with the saddle width \(O(s^{-3/2})\); on each bounded rescaled Gaussian window the sum is a Riemann sum. The complementary contribution is controlled by Gaussian tails and becomes negligible as that window grows. Rounding multiplicities changes the trace by only \(O(s^{-1})\). Hence (13) has

\[
P(s)\sim\frac{2\pi}s e^{C_A/s},\qquad
M_4(s)\sim768\pi^5A^2s^{-7}e^{C_A/s}.
\tag{14}
\]

For the second formula, energy concentration at \(n_*\) and \(J_n^4\sim\gamma^4n^3\) give \(M_4/P\sim\gamma^4n_*^3=384\pi^4A^2s^{-6}\). Thus the moment lower constants (10)–(11) are attained by this asymptotic model.

It also matches the full leading endpoint vacuum at both ends:

\[
\frac{\int\mathcal A_r\,d\nu_{\rm model}}{K_r(A)}\longrightarrow1
\quad\text{as }r\downarrow0\text{ and as }r\to\infty.
\tag{15}
\]

For large \(r\), the dominant energies are \(O(r^2)\), so \(L_rJ_n=O(r^{-1/2})\) on each fixed relative saddle window. The sine bound becomes an asymptotic equality there: \(D_r\sim L_r^4M_4(t_r)/64\), which gives (9). The complementary energy tail and all crossed terms are negligible on that scale.

For small \(r\), put \(\delta=\pi-L_r=O(r^2)\). On odd spins,

\[
p_r(J)\le\frac{\delta^2}{4}(|J|+1)^2.
\]

Since \(J_n^2=O(n^{3/2})\), the saddle estimate gives \(D_r=O_A(rP(t_r))=o(P(\pi r))\). Formula (14) implies \(P(t_r)/P(\pi r)\to1\). The crossed endpoint term \(R_LP(\pi r)/4\) therefore dominates exactly as in (8), yielding (6). Finite changes used to impose the gap do not affect either limit.

This construction is an all-parameter diagnostic of the asymptotic argument, not a modular construction or an exact representing measure. It shows why the necessary Cardy growth cannot by itself settle the gap problem: it can coexist with any finite prescribed gap, including \(g=2\kappa A\). Exact identities at intermediate parameters, or additional angular constraints, remain necessary.

## Status

The full-cone alternative reduces the desired endpoint certificate to a definite positive-measure existence problem. The analysis above forces an unbounded and quantitatively broad odd-spin sector, while the explicit discrete model shows compatibility with the stated kinematic assumptions and sharp endpoint asymptotics. Neither branch of the alternative is resolved at \(g\simeq0.804088A\). There is no new κ bound, no full representing measure, and no claimed contradiction to an admissible modular spectrum.

## Verification and review

The [verification script](verify.py) symbolically checks the normalization and fourth-moment constants. It also evaluates the unrounded diagnostic sums at paired small and large endpoints, using the complete vacuum including null-state factors. The floor operation and the finite scalar pin are controlled analytically above and are not replaced by a claim that the numerical sums themselves have integer weights. The [saved stdout](verification.json) records a passed replay. At \(r=160\), the normalized thermal trace and fourth moment are approximately 0.999984 and 1.002224; the two complete endpoint ratios approach one from above as the reciprocal endpoint pair moves outward. These samples check the formula and normalization, not the existence of an exact representing measure.

The independent [review](review.md) passed the closure argument, preliminary thermal estimate, analytic continuation of the physical odd term, fourth-moment constant, support exponent, and discrete saddle argument. The reviewer also replayed the verifier and obtained byte-identical saved output.
