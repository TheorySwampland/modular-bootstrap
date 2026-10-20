# Actual radial sampling and rounding source

Every positive real modular input in the strictly pure cone supplies an eventual radial sampling frame after rowwise integer rounding and finitely many admissible unit-node shifts. Independent row phases also give a complete radial rounding source with finite norm. These two conclusions hold simultaneously for the same actual rounded input. They concern all radial odd-Laguerre tests at a fixed charge, not the full angular modularity equation. An exact nonlinear correction still requires the quantitative inequality in (36), which is not established by the frame and source existence results.

The [entry](../ENTRY.md) was reread in full. This note combines the exact identity in [radial Bernstein](radial-bernstein.md) with actual large-spin spectral mass, a randomized CDF construction, and a finite-dimensional kernel argument. The `polar_lift` helper identified the remaining inverse/radius comparison and the late-reserve estimate below.

## Actual input and radial space

Fix \(a=(c-1)/12>2\). Let \(\nu=\sum_{J\in\mathbb Z}\nu_J\) be an actual positive real modular primary measure, with the canonical single vacuum, thermal convergence, and

$$
E\ge |J|,\qquad E\ge g>0.
\tag{1}
$$

The result permits the locally finite real discrete input of the question; its measure formulations also make sense for a positive continuous input.

Let \(\mathcal V\) be the finite physical radial space

$$
f(E)=e^{-2\pi E}\sum_{\substack{n\ge0\\n\ {\rm odd}}}c_nL_n(4\pi E).
\tag{2}
$$

Complete it in

$$
\|f\|_{\mathcal H}^2
=\mathcal B_3(f')
=\int_0^\infty E^3|f'(E)|^2\,dE.
\tag{3}
$$

The previously proved exact identity is

$$
\int_0^\infty E^3|f''(E)|^2\,dE
=4\pi^2\|f\|_{\mathcal H}^2.
\tag{4}
$$

It includes all cross terms and is independent of the largest Laguerre order.

Write \(g_f=f'\), reserving \(g\) without a subscript for the input gap. Elements of \(\mathcal H\) have \(g_f\) continuous on every compact subinterval of \((0,\infty)\). The weighted Sobolev bound gives

$$
|g_f(E)|\le C\|f\|_{\mathcal H}(1+E^{-1})
\quad(0<E\le1),
\qquad
|g_f(E)|\le CE^{-3/2}\|f\|_{\mathcal H}
\quad(E\ge1).
\tag{5}
$$

The second estimate uses a fixed-length local interval; the first uses a trace near \(E=1\) followed by weighted Cauchy--Schwarz.

Reconstruct

$$
f(E)=-\int_E^\infty g_f(t)\,dt.
\tag{6}
$$

Then \(|f(E)|\le \|f\|_{\mathcal H}/(\sqrt2 E)\) for \(E\ge1\), while \(|f(E)|\le C\|f\|_{\mathcal H}(1+|\log E|)\) for \(E\le1\). In particular, (6) is a continuous map \(\mathcal H\to L^2(dE)\). Consequently the radial lift \(F(x)=f(|x|^2/2)\) retains \(\widehat F=-F\) in \(L^2(\mathbb R^2)\), by approximation from (2).

This supplies a useful tail uniqueness fact:

$$
g_f|_{[R,\infty)}=0\quad\Longrightarrow\quad f=0.
\tag{7}
$$

Indeed, (6) then makes \(F\) compactly supported. Its Fourier transform is analytic and also compactly supported because it equals \(-F\). It therefore vanishes. The argument does not assume that a general completed \(f\) is analytic.

## Growing-spin reserve

We use the fixed-charge large-spin theorem of Pal, Qiao, and van Rees: their Theorem 4.4 is uniform over bounded twist centers, and Corollary 4.6 supplies mass in windows of width \(J^{-\gamma}\), for \(0<\gamma<1/4\). Their positive-measure formulation does not require integral coefficients. In their notation take \(A=a/2\) and a valid strict twist gap \(T_{\rm gap}=a/4\). These are fixed-charge statements; no uniform onset as \(a\to\infty\) is asserted here. [Primary source](https://arxiv.org/html/2505.02897).

For every sufficiently large real \(X\), choose

$$
J_X=\lfloor X\rfloor-4,
\qquad
x_X=\frac{X-J_X}{2}\in[2,5/2),
\qquad
h_X=A+x_X.
\tag{8}
$$

The uniformity over this compact set of centers, together with the strictly positive limiting density there, gives constants \(c_a>0\) and an input-dependent onset such that

$$
\nu_{J_X}\bigl([X-X^{-\gamma},X+X^{-\gamma}]\bigr)
\ge
c_a X^{-1/2-\gamma}\exp(B_a\sqrt X),
\qquad
B_a=2\pi\sqrt{2a}.
\tag{9}
$$

Changing the harmless fixed coefficient of the window width only changes \(c_a\). Equation (9) follows by applying the smooth nonnegative lower test in the cited theorem, using \(E=J+2(h-A)\). The bounded variation of \(J_X-X\) changes the displayed exponential by a bounded factor.

Choose centers recursively,

$$
X_{n+1}=X_n+8X_n^{-\gamma},
\qquad
I_n=[X_n-X_n^{-\gamma},X_n+X_n^{-\gamma}].
\tag{10}
$$

These intervals are disjoint after increasing \(X_0\). Any choice of one point in each \(I_n\) has consecutive gaps comparable to \(X_n^{-\gamma}\), hence tending to zero. The selected nodes are drawn from growing spins \(J_{X_n}\), not from a fixed spin row. Every such node has \(E-J_{X_n}\) close to a number in \([4,5)\), so a fixed energy shift of magnitude at most \(1/4\) preserves the cone. Increasing \(X_0\) also places this reserve safely above the input gap.

## Integer rounding and complete radial source

For each row let

$$
N_J(E)=\nu_J((-\infty,E]).
\tag{11}
$$

Choose independent \(\theta_J\) uniformly in \([0,1)\), and define an integer measure \(Q_J\) by

$$
Q_J((-\infty,E])=\lfloor N_J(E)+\theta_J\rfloor.
\tag{12}
$$

Thus

$$
H_J(E)=Q_J((-\infty,E])-N_J(E),
\qquad
|H_J(E)|\le1,
\qquad
\mathbb E H_J(E)=0,
\qquad
\mathbb E H_J(E)^2\le\frac14.
\tag{13}
$$

The spectrum \(Q=\sum_JQ_J\) is positive integral, preserves every spin and the gap, is locally finite, and has thermal convergence at every positive temperature. For example, its counting function differs from the original total count by at most \(2\lfloor E\rfloor+1\).

For every choice of phases, an interval loses at most two units of mass under (12). It follows from (9) that \(I_n\) contains

$$
M_n\ge c'_aX_n^{-1/2-\gamma}e^{B_a\sqrt{X_n}}
\tag{14}
$$

unit atoms of \(Q\), after another finite increase of \(X_0\). Multiplicity is counted by labelling unit atoms separately. Reserve one unused unit atom in every interval for the later finite surgery; (14) still holds for the remaining atoms, with a changed constant.

For a radial test, write \(H(E)=\sum_JH_J(E)\). Only \(|J|\le E\) can contribute, and independence gives

$$
\mathbb E|H(E)|^2
\le\frac{2\lfloor E\rfloor+1}{4}.
\tag{15}
$$

Tonelli's theorem therefore yields

$$
\mathbb E\int_g^\infty\frac{|H(E)|^2}{E^3}\,dE
\le
\frac1{2g}+\frac1{8g^2}.
\tag{16}
$$

The integral is finite almost surely. For such a realization, rowwise integration by parts, first for finite physical tests and then by continuous extension, gives

$$
b_Q(f)=(Q-\nu)(f)
=-\int_g^\infty H(E)f'(E)\,dE,
\qquad
\|b_Q\|_{\mathcal H^*}
\le
\left(\int_g^\infty\frac{|H(E)|^2}{E^3}\,dE\right)^{1/2}.
\tag{17}
$$

In particular there exists a phase realization for which

$$
\|b_Q\|_{\mathcal H^*}
\le
\left(\frac1{2g}+\frac1{8g^2}\right)^{1/2}.
\tag{18}
$$

Each finite physical test has absolute all-row convergence before extension, because \(|H(E)|\le2E+1\) and its derivative is an exponentially decaying polynomial. The random choice is needed for the uniform radial norm, not for this individual convergence.

This construction generally gives up the exact first radial jet enjoyed by the thermal-mean rounding in [thermal mean rounding](thermal-mean-rounding.md). It gains cancellation between row errors in the complete radial norm.

## A bounded frame modulo a compact prefix

Let \(E_{ni}\in I_n\), \(1\le i\le M_n\), be the retained unit atoms. Put

$$
h_n=X_{n+1}-X_n,
\qquad
b_n=X_n^3h_n,
\qquad
s_{ni}^2=\frac{b_n}{M_n}.
\tag{19}
$$

Exponential growth in (14) ensures \(s_{ni}\le1/8\) after increasing the onset. These are actual admissible movement scales, obtained from existing unit atoms.

Define

$$
\mathcal S_{\rm tail}(f)
=\sum_n\frac{b_n}{M_n}
\sum_{i=1}^{M_n}|f'(E_{ni})|^2.
\tag{20}
$$

There are constants \(C,R<\infty\) such that

$$
\mathcal S_{\rm tail}(f)\le C\|f\|_{\mathcal H}^2,
\qquad
\|f\|_{\mathcal H}^2
\le C\left[
\int_0^R E^3|f'(E)|^2\,dE+\mathcal S_{\rm tail}(f)
\right].
\tag{21}
$$

For the second estimate, in each \(I_n\) select an atom minimizing \(|f'|\). The mesh estimate in [radial Bernstein](radial-bernstein.md) applies uniformly to every such choice, while its selected value is bounded by the average in (20). Dependence of this auxiliary selection on \(f\) is harmless: (20) itself is one fixed quadratic form. For the upper estimate, local Sobolev trace on intervals of length comparable to \(h_n\) gives

$$
b_n|f'(E_{ni})|^2
\le
C\int_{I_n^+} E^3\bigl(|f'(E)|^2+h_n^2|f''(E)|^2\bigr)\,dE.
\tag{22}
$$

The enlarged intervals \(I_n^+\) have bounded overlap. Average over \(i\), sum, and use (4).

The prefix map in (21) is compact. Away from zero this follows from local Rellich compactness; near zero, (5) implies

$$
\int_0^\epsilon E^3|f'(E)|^2\,dE
\le C\epsilon^2\|f\|_{\mathcal H}^2.
\tag{23}
$$

Hence the tail sampling operator has closed range and a finite-dimensional kernel \(\mathcal K\).

## Finite spare-node surgery

Let \(e_n\in I_n\) denote the unit atom reserved before (19). Since their mesh tends to zero, the intervals

$$
(e_n-1/8,e_n+1/8)
\tag{24}
$$

cover an entire sufficiently late energy tail.

By (7), the family of derivative evaluations on any such tail separates \(\mathcal K\). Its finite dimension therefore permits finitely many points \(y_1,\ldots,y_q\) whose evaluations separate it. They can be chosen inductively at arbitrarily late energies and in the intervals (24) of distinct spare atoms: a nonzero element of the remaining kernel cannot vanish on a whole tail.

Move those spare atoms from \(e_{n_\ell}\) to \(y_\ell\), keeping their spins. Call the resulting positive integral spectrum \(\widetilde Q\). All shifts have magnitude below \(1/8\), preserve the gap and cone, and leave (20) unchanged. Give the finitely many moved atoms any positive scales \(\widetilde s_\ell\le1/8\). The augmented bounded sampling operator is now bounded below:

$$
\boxed{
\|f\|_{\mathcal H}^2
\le K\left[
\mathcal S_{\rm tail}(f)
+\sum_{\ell=1}^q\widetilde s_\ell^2|f'(y_\ell)|^2
\right],
\qquad K<\infty.
}
\tag{25}
$$

To see this, an alleged unit sequence with vanishing augmented sample has a convergent prefix subsequence by compactness. Estimate (21) then gives convergence in \(\mathcal H\) to a vector in \(\mathcal K\), and the added evaluations force that vector to be zero.

The surgery source has the explicit bound

$$
\|(\widetilde Q-Q)(\,\cdot\,)\|_{\mathcal H^*}
\le
C\sum_{\ell=1}^q e_{n_\ell}^{-3/2}|y_\ell-e_{n_\ell}|.
\tag{26}
$$

The inductive selection can make this at most any prescribed \(\varepsilon>0\), by requiring its \(\ell\)-th term to be at most \(\varepsilon2^{-\ell}\). This does not control \(K\): making the separating observations later may make their least singular value much smaller.

The phase and frame constructions are compatible. Estimates (9), (14), and the finite surgery work for every phase choice. Choose phases satisfying (18), then carry out the surgery with cost at most \(\varepsilon\). For the same actual \(\widetilde Q\),

$$
\|b\|_{\mathcal H^*}
\le
\left(\frac1{2g}+\frac1{8g^2}\right)^{1/2}+\varepsilon,
\qquad
b=(\widetilde Q-\nu)|_{\mathcal H},
\tag{27}
$$

and (25) holds with some finite \(K\). There is no asserted independence between \(b\), \(K\), and the phase choice.

## Exact conditional nonlinear theorem

Combine all retained tail and finitely many added atoms into an index \(i\), with base energies \(x_i\), spins \(J_i\), and scales \(s_i\le1/8\). All have cone and gap slack exceeding \(s_i\). For \(u\in\ell^2\), \(\|u\|_2\le1\), move

$$
x_i(u)=x_i+s_iu_i.
\tag{28}
$$

The linear derivative map \(A:\ell^2\to\mathcal H^*\) is

$$
(Au)(f)=\sum_i s_i u_i f'(x_i).
\tag{29}
$$

Boundedness follows from (21), and (25) makes \(A\) surjective with a right inverse \(A^\dagger\) of norm at most \(\sqrt K\).

For \(|t|\le1/8\), weighted Cauchy--Schwarz and (4) give

$$
|f'(x_i+t)-f'(x_i)|
\le Cx_i^{-3/2}|t|^{1/2}\|f\|_{\mathcal H}.
\tag{30}
$$

The quantity

$$
D=\left(\sum_i\frac{s_i^6}{x_i^6}\right)^{1/4}
\tag{31}
$$

is finite. In fact the contribution from interval \(I_n\) is bounded inside the sum by a constant times

$$
\frac{b_n^3}{M_n^2X_n^6},
\tag{32}
$$

which is summable by (14); the extra observations are finite.

Define the spectral change

$$
\mathcal F(u)(f)
=\sum_i\bigl[f(x_i+s_iu_i)-f(x_i)\bigr].
\tag{33}
$$

Its linear series converges by the upper frame bound. Applying Hölder to (30) proves that its remainder converges in \(\mathcal H^*\), that \(\mathcal F\) is \(C^{1,1/2}\) on the admissible ball, and that for a finite constant \(C_H=CD\),

$$
\begin{aligned}
\|D\mathcal F(u)-D\mathcal F(v)\|
&\le C_H\|u-v\|_2^{1/2},\\
\|\mathcal F(u)-Au\|_{\mathcal H^*}
&\le \frac23 C_H\|u\|_2^{3/2}.
\end{aligned}
\tag{34}
$$

For the first bound, square the \(\ell^2\) norm of the coefficient difference in (30) and apply Cauchy--Schwarz to \(\sum_i(s_i^3/x_i^3)|u_i-v_i|\). For the second, apply Hölder with exponents \(4\) and \(4/3\) to \(\sum_i x_i^{-3/2}s_i^{3/2}|u_i|^{3/2}\).

Set

$$
r=\min\left\{1,\frac1{4KC_H^2}\right\}.
\tag{35}
$$

If the actual source satisfies

$$
\boxed{
\|b\|_{\mathcal H^*}\le\frac{r}{2\sqrt K}
=\min\left\{\frac1{2\sqrt K},\frac1{8K^{3/2}C_H^2}\right\},
}
\tag{36}
$$

then

$$
u\longmapsto-A^\dagger b
-A^\dagger\bigl(\mathcal F(u)-Au\bigr)
\tag{37}
$$

is a contraction on the radius-\(r\) ball in the range of \(A^\dagger\). Its derivative norm is at most \(1/2\), and (34) makes it map the ball into itself. Its fixed point solves

$$
b+\mathcal F(u)=0\quad\hbox{in }\mathcal H^*.
\tag{38}
$$

The resulting spectrum remains positive integral, has the original gap, retains integral spins, is locally finite, and has thermal convergence. Uniformly bounded energy movements preserve the latter two properties directly. Equation (38) cancels every finite physical radial odd jet simultaneously. It does not impose the mixed energy-spin jets required for full modular invariance.

## Remaining comparison

The established estimate (27) does not imply (36). The missing quantities are a quantitative lower frame bound, including the least singular value of the finite kernel-separating evaluation matrix, and its comparison with the actual source and Hölder constant for the same phases and surgery. Finite \(K\) and finite source norm alone do not establish a local solution.

The problem is visible even for a normalized frame placed entirely above a late energy \(R\). Take

$$
f_0(E)=(1-4\pi E)e^{-2\pi E},
\qquad
f'_0(E)=(8\pi^2E-6\pi)e^{-2\pi E}.
\tag{39}
$$

Its \(\mathcal H\)-norm is a fixed positive constant. The normalized weights (19), with \(q\) additional bounded-scale observations above \(R\), obey

$$
\mathcal S(f_0)
\le
C\bigl[(1+R)^5+q(1+R)^2\bigr]e^{-4\pi R}.
\tag{40}
$$

Indeed, the tail sum is bounded by a fixed multiple of \(\int_R^\infty E^3|f'_0(E)|^2\,dE\), with harmless bounded cell-width factors. Each added observation has the indicated pointwise bound. Thus

$$
K\ge
\frac{c\,e^{4\pi R}}
{(1+R)^5+q(1+R)^2}.
\tag{41}
$$

Moving the reserve farther out does not itself make the inverse small. Finite-block correction can remove particular low radial directions, but no present estimate controls the full residual source against the resulting all-order radius.

The new unconditional result is therefore the simultaneous actual-input radial frame (25) and complete radial source estimate (27), with admissible capacities and an honest \(C^{1,1/2}\) nonlinear chart. Condition (36) and a full angular analogue remain open; no value of \(\gamma_{\mathbb Z}\) follows from this radial theorem.
