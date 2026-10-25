# Attained rate of boundary transport

Date: 2026-10-25. Status: the unsigned boundary variation of the actual same-atom compact minimum path attains its existing exponential upper rate after integration over every fixed macroscopic cutoff interval. This does not establish a positive or negative boundary trace, or identify a dominant spin. Differentiating the full odd-window identity supplies no such sign: it annihilates every threshold-zero boundary column separately.

The [entry](../ENTRY.md) was read in full. The compact family is [nested cutoff mixture](nested-cutoff-mixture.md), its energy and boundary derivative are in [cutoff derivative cost](cutoff-derivative-cost.md), and the full-window energy lower bound is in [constrained cutoff flow](constrained-cutoff-flow.md). The complete kernels, threshold terms and protected atom are retained. These deductions await independent review; no numerical calculation was run.

## Actual compact path

Fix

$$
\kappa=3/20,\qquad \beta=9/25,\qquad
D=\kappa a,\qquad C=\beta a,\qquad \nu=\delta_{(D,0)}.
$$

Let $p_B$ be the actual compact minimum-energy density supported in $I_C$, with the same protected atom $\nu$ at every cutoff, threshold $t(\nu+p_Bd\omega)=6$, and zero continuum on $I_B$. Its complete continuum is

$$
r_B=\rho_a^{\rm MWK}+Pp_B+R\nu,
\qquad J_C(B)=Q(p_B).
\tag{BTR-1}
$$

At the shaped boundary use the exterior trace, and define

$$
z_j(B)=\left(B+\frac{j^2}{4B},j\right),\qquad
v_j(B)=r_B(z_j(B)),\qquad
A_B=\frac1B\sum_{|j|<2B}|v_j(B)|.
\tag{BTR-2}
$$

Thus $A_B$ is the ordinary variation of the atomic part of the weak cutoff derivative. No Hilbert norm is assigned to those atoms. Row births affect only a discrete set of cutoffs and are immaterial to the following integrals.

Fix constants

$$
\kappa\le b_1<b_2<\beta,
\qquad R(b)=4\pi\sqrt{b(1+b)}.
\tag{BTR-3}
$$

**Theorem.** Along the actual same-atom compact family,

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log\int_{b_1a}^{b_2a}A_B\,dB=R(b_2).}
\tag{BTR-4}
$$

## Proof

The exact compact boundary-energy identity is

$$
J_C'(B)=\frac1B\sum_{|j|<2B}v_j(B)^2
\quad\text{almost everywhere}.
\tag{BTR-5}
$$

The same-atom compact upper estimate and the full-window lower bound give, at each fixed $b\in[\kappa,\beta)$,

$$
\sqrt{J_C(ba)}=e^{aR(b)+o(a)}.
\tag{BTR-6}
$$

For the lower bound, the compact source is an admitted density with the required clearing, threshold and protected atom, so the full-window argument applies to it directly. The compact upper bound retains that same atom, whose inverse-column exponent is strictly below the canonical vacuum exponent. Since $R$ is strictly increasing,

$$
J_C(b_2a)-J_C(b_1a)=e^{2aR(b_2)+o(a)}.
\tag{BTR-7}
$$

The uniform complete boundary estimate from the cutoff derivative note gives

$$
M_a:=\operatorname*{ess\,sup}_{b_1a\le B\le b_2a}A_B
\le e^{aR(b_2)+o(a)}.
\tag{BTR-8}
$$

On the other hand, (BTR-2)–(BTR-5) imply

$$
J_C'(B)\le B A_B^2\le b_2a\,M_a A_B.
\tag{BTR-9}
$$

Integrating and using (BTR-7)–(BTR-8) yields

$$
\int_{b_1a}^{b_2a}A_B\,dB
\ge\frac{J_C(b_2a)-J_C(b_1a)}{b_2a M_a}
\ge e^{aR(b_2)+o(a)}.
$$

The reverse bound follows from $(b_2-b_1)aM_a$. This proves (BTR-4). The argument retains all active spins; it does not select a scalar contribution. $\square$

## Why odd-window differentiation gives no sign

For each boundary point retain the complete compact column

$$
\mathsf k_{B,C,z}
=\delta_z-f_{B,z}d\omega
-\zeta_B(z)\theta_{B,C}d\omega.
\tag{BTR-10}
$$

Its threshold is zero. Every admitted odd window $W$ therefore satisfies the convergent ordinary pairing identity

$$
\langle W,P\mathsf k_{B,C,z}\rangle
=-W(0)t(\mathsf k_{B,C,z})=0.
\tag{BTR-11}
$$

Substituting the exact weak derivative

$$
\partial_B(p_Bd\omega)
=-\frac1B\sum_jv_j(B)\mathsf k_{B,C,z_j(B)}
$$

into a differentiated full-window identity consequently gives zero term by term, rather than a signed moment of $v$. If the window also varies with $B$, its explicit derivative paired with the correction $P(\nu+p_Bd\omega)$ contributes exactly $-6\partial_BW_B(0)$, which is already fixed by the threshold. For the actual full continuum $r_B$, the MWK contribution $+6\partial_BW_B(0)$ cancels this term. The boundary atom and the regular inverse and anchor terms must remain together.

Truncating the window leaves a genuine tail pairing. The existing negative-collar argument controls that pairing only with a strict separation between the clearing cutoff and the window turning cutoff. For clearing ratio $b_0$ and turning ratio $b>b_0$, its error rate is $R(b_0)-4\pi b$, while its vacuum rate is $L(b)=R(b)-4\pi b$. At the boundary they coincide:

$$
R(b_0)-4\pi b_0=L(b_0).
\tag{BTR-12}
$$

Thus the current exponential estimates lose their sign margin exactly in the boundary limit. Dropping that same-scale tail would contradict the complete column identity (BTR-11).

The attained unsigned transport rate is useful for cost accounting, but it does not verify the mixed-sign hypothesis in [causal cutoff control](cutoff-control-sign.md). Neither a sign for a particular actual trace nor low-spin localization follows from (BTR-4). Those remain separate actual-source questions.
