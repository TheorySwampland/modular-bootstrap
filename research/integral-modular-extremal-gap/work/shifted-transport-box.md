# Uniform box margin for a shifted positive-zero transport

Shifting the positive-zero product to the shaped boundary improves every source-to-target spin phase gap. The positive Padé denominator loses a small amount of its root-potential gain under the same shift, but that loss is dominated uniformly by the improved physical entropy. Consequently a directly defined raw transport with row-dependent weight \(\Pi_B(E-J^2/(4B))/P_J(E)\) satisfies the canonical box bound at denominator degree \(.227a\).

The asymptotic box margin is at least the scalar value \(0.000892060869\ldots\) when the projection degree is \(.227a+o(a)\). It remains greater than \(0.0004693\) when that degree is \(.2272a+o(a)\), provided any extra growing denominator factors have real roots at or beyond the shaped boundary. These estimates include the full signed MWK source and an allowed scalar gap multiplicity of endpoint Cardy size.

This is a new raw transport, defined by its own weight. No identification with an existing actual-kernel window is needed or asserted. Its full inverse energy and signed infinite sample contraction are not estimated here, so no improved integral gap follows.

The [entry](../ENTRY.md) was read in full. Inputs are the actual positive-zero count and product from [scalar branch interpolation](scalar-branch-interpolation.md), the positive denominator orthogonality from [resolvent orthogonality](resolvent-orthogonality.md), the uniform rational sampling theorem from [resolvent sampling](resolvent-sampling.md), and the root-comparison argument from [Padé root potential](pade-root-potential.md). The shift and all-spin comparison below are new; the old scalar certificate is used only for its displayed scalar numerical expression after this comparison has been proved. The deduction awaits independent review.

## Parameter and direct transport

Fix

$$
\begin{gathered}
\beta=\frac9{25},\qquad
\kappa=\frac3{20},\qquad
s=\frac{23}{100},\qquad z=\frac7{25},\\
c=\frac{51}{200},\qquad d=\frac1{40},\qquad
p_0=\frac{\beta-c}{d}=\frac{21}{5},\qquad
B=\beta a,\\
j=\frac Ja,\qquad
\delta_J=\frac{J^2}{4B},\qquad
r_j=\frac{j^2}{4\beta d},\qquad
\xi(x)=\frac{x-c}{d}.
\end{gathered}
\tag{1}
$$

For the used rows \(|J|\le\kappa a\),

$$
0\le r_j\le\frac58,\qquad
p_j=p_0+r_j\in[4.2,4.825],\qquad
\tau_J=B+\delta_J.
\tag{2}
$$

Let

$$
\Pi_J(E)=\Pi_B(E-\delta_J),\qquad
\Pi_B(E)=\prod_{n\ge1}\left(1-\frac E{E_n(B)}\right).
\tag{3}
$$

Every zero of \(\Pi_J\) lies above \(\tau_J\). Let \(Q_{J,a}\) be the shifted degree-\(m\) positive Padé denominator specified below, \(m/a\to\lambda=.227\), and set

$$
P_J(E)=A_{J,a}(E)\,T_{J,a}(E)\,
Q_{J,a}(\xi(E/a)).
\tag{4}
$$

Here \(A_{J,a}\) is an optional fixed-degree factor with a uniformly polynomial source-to-target ratio, and \(T_{J,a}\) is an optional product of factors with real roots at or above \(\tau_J\). In particular, one may take both to be \(1\). The exact assumption on the finite factor is

$$
\sup_{\substack{|J|\le\kappa a\\ |J|\le y\le\kappa a\\
sa\le E\le za}}
\left|\frac{A_{J,a}(E)}{A_{J,a}(y)}\right|
\le\operatorname{poly}(a),
\tag{5}
$$

and it has no zero on the retained source or target. Fixed degree alone would not justify (5) if a zero approached the source exponentially closely. A prescribed low cutoff may be used when needed for such a finite factor; the omitted source then remains a separate term. The full-source theorem below uses (5) on the whole source.

Use the complete signed measure

$$
\sigma_J
=\mathbf1_{0<E\le\kappa a}\mu^{\mathrm{MWK}}_{a,J}
-\mathbf1_{J=0}M_a\delta_{\kappa a},
\qquad
0\le M_a\le\operatorname{poly}(a)e^{4\pi\sqrt\kappa\,a}.
\tag{6}
$$

This includes \(M_a=1\), as well as an allowed integer multiplicity of the indicated size. Let \(K_n\) be the ordinary Legendre projection kernel on \([-1,1]\). Define the target density directly by

$$
\boxed{
w_J(E)=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{P_J(E)}{\Pi_J(E)}
\int K_n\bigl(\xi(E/a),\xi(y/a)\bigr)
\frac{\Pi_J(y)}{P_J(y)}\,d\sigma_J(y),
}
\quad sa<E<za,
\tag{7}
$$

and set it to zero elsewhere. This is an explicit transport definition, not a replacement estimate for a different compensator.

If a retained cutoff is required by the finite factor, replace \(d\sigma_J(y)\) in (7) and the right-hand side of (8) below by \(\mathbf1_{y>\epsilon_0a}\,d\sigma_J(y)\), for fixed \(\epsilon_0>0\). Every box estimate below remains valid. The initialized measure is still \(-\sigma+w\,d\omega\), so the omitted low MWK block remains in the full source rather than being declared cancelled.

Its moment identity is exact:

$$
\int\frac{\Pi_J(E)}{P_J(E)}q(\xi(E/a))w_J(E)\,d\omega_J(E)
=
\int\frac{\Pi_J(y)}{P_J(y)}q(\xi(y/a))\,d\sigma_J(y)
\tag{8}
$$

for every polynomial \(q\) of degree at most \(n\). Thus the relevant finite coordinates are reproduced whenever their numerators fit within this degree. Formula (8) follows from \(dE=ad\,d\xi\) and Legendre reproduction.

## Uniform shifted product action

For \(0\le u\le za\), the actual zero count

$$
E_n(B)=B+\frac{n^2}{16B}+O\left(\frac{n+1}{B}\right)
\tag{9}
$$

implies

$$
\log\Pi_B(u)
=4\pi\sqrt{B(B-u)}-4\pi B+O(1),
\tag{10}
$$

uniformly in \(u\) and large \(a\). One direct proof compares with the exact model product at \(E_n^0=B+n^2/(16B)\):

$$
\prod_{n\ge1}\left(1-\frac u{E_n^0}\right)
=
\sqrt{\frac B{B-u}}\,
\frac{\sinh(4\pi\sqrt{B(B-u)})}{\sinh(4\pi B)}.
\tag{11}
$$

Since \(B-u\ge(\beta-z)a>0\), the logarithm of the prefactor is bounded. The difference of the logarithms of the actual and model products is bounded by a constant times

$$
\sum_{n\ge1}\frac{a(n+1)/B}{(B+n^2/B)^2}=O(1).
\tag{12}
$$

All denominators remain a fixed positive fraction of \(B+n^2/B\), so the mean-value comparison used in (12) is uniform.

At a physical source or target point \(E=ax\), \(|j|\le x\le z\), the shifted argument is nonnegative: \(x-j^2/(4\beta)\ge0\). Equations (10)–(12) therefore give

$$
\boxed{
\log\Pi_J(ax)=a f_j(x)+O(1),\qquad
f_j(x)=4\pi\sqrt{\beta^2-\beta x+j^2/4}-4\pi\beta,
}
\tag{13}
$$

uniformly across all used integer-spin rows, including the scalar origin limit.

## Spin phase comparison

Write the exact leading MWK entropy and total transport phase as

$$
S(x,j)=2\pi\bigl(\sqrt{x+j}+\sqrt{x-j}\bigr),\qquad
\Phi_j(x)=S(x,j)+f_j(x).
\tag{14}
$$

For \(0\le j<x<y\le z\), put \(t=j^2\). Differentiation gives

$$
\partial_t\Phi_{\sqrt t}(x)=
-\frac{\pi}
{\sqrt{x^2-t}\bigl(\sqrt{x+\sqrt t}+\sqrt{x-\sqrt t}\bigr)}
+\frac{\pi}{2\sqrt{\beta^2-\beta x+t/4}}.
\tag{15}
$$

The magnitude of the first term decreases as \(x\) increases; the second term increases as \(x\) increases. Thus

$$
\boxed{
\partial_t\bigl[\Phi_{\sqrt t}(y)-\Phi_{\sqrt t}(x)\bigr]>0,
\qquad
\Phi_j(y)-\Phi_j(x)\ge\Phi_0(y)-\Phi_0(x).
}
\tag{16}
$$

Evenness gives negative \(j\), and continuity gives the physical spin edge \(x=|j|\). Both the physical entropy and the shifted product improve this comparison.

There is also a quantitative endpoint form:

$$
\partial_t\bigl[\Phi_{\sqrt t}(s)-\Phi_{\sqrt t}(\kappa)\bigr]
\ge\frac\pi2\left(\kappa^{-3/2}-s^{-3/2}\right).
\tag{17}
$$

To see this, expand
\(\sqrt{x+j}+\sqrt{x-j}=2\sqrt x\sum_{\ell\ge0}\binom{1/2}{2\ell}(j/x)^{2\ell}\).
Every coefficient with \(\ell\ge1\) is negative. The \(t\)-derivative of the entropy difference between \(s\) and \(\kappa\) therefore has positive coefficients, and its constant term is the right-hand side of (17). The derivative of the shifted-product difference is positive and can be discarded. The expansion proves the bound for \(t<\kappa^2\), with the endpoint understood as a one-sided limit.

The scalar phase is

$$
\Phi_0(x)=4\pi\left(\sqrt x+\sqrt{\beta(\beta-x)}-\beta\right).
\tag{18}
$$

It is strictly concave and satisfies \(\Phi_0(z)>\Phi_0(s)\). Hence \(\Phi_0(y)\ge\Phi_0(s)\) on the target. Applying (16) with \(x=s\) proves the stronger all-spin statement

$$
\Phi_j(y)\ge\Phi_j(s)\qquad(s\le y\le z).
\tag{19}
$$

Similarly, (16) implies \(\Phi_j'(x)\ge\Phi_0'(x)\) on the physical source interior. For

$$
g(x)=\operatorname{arcosh}\frac{c-x}{d},
\tag{20}
$$

one has, on \(0<x\le\kappa\),

$$
\Phi_0'(x)>\frac{7\pi}{3},\qquad
|g'(x)|=\frac1{\sqrt{(s-x)(z-x)}}<10.
\tag{21}
$$

Thus \(\Phi_j(x)+\nu g(x)\) is strictly increasing for every \(\nu\le.24\). Its source maximum is at \(x=\kappa\), uniformly in the row.

## Positive denominator on the shifted spectrum

Let the original complete positive measure be

$$
\mu_a=\sum_{n\ge1}h_{n,a}\delta_{p_{n,a}},\qquad
p_{n,a}=\frac{E_n(B)/a-c}{d},\qquad
h_{n,a}=\beta^{-1}(1+O(a^{-1}))>0.
\tag{22}
$$

For \(r\in[0,5/8]\), use its exact translate

$$
\mu_{a,r}=\sum_{n\ge1}h_{n,a}\delta_{p_{n,a}+r}.
\tag{23}
$$

No derivative of the row shift is used to redefine these positive weights. In row \(J\), take \(r=r_j\).

The positive Frobenius–Padé construction supplies a monic degree-\(m\) denominator \(Q_{J,a}\) and an error polynomial \(W_{J,a}\) with \(2m+1\) zeros in \((-1,1)\), such that \(Q_{J,a}\) is orthogonal to lower-degree polynomials for

$$
\frac{d\mu_{a,r_j}(p)}{W_{J,a}(p)}.
\tag{24}
$$

Any positive target weight for which this construction is defined is allowed; the root comparison below uses only the locations of the zeros of \(W_{J,a}\). In particular, bounded positive finite-factor changes of that target weight do not alter the estimate. All roots of \(Q_{J,a}\) are real and greater than \(p_j\).

One compatible choice keeps the previous scalar target weight \(\rho_{0,a}(x)=L_a(x)(q_a-x)>0\) in every row, while translating only the positive measure as in (23). At \(J=0\), the shift vanishes, so uniqueness gives exactly the previous denominator \(Q_{m,a}\). The finite factor and the turning factors in (4) may likewise be chosen to retain the original scalar \(P_0\) from [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md), with that construction's retained cutoff \(\epsilon_0=.001\). This preserves its allowed multiplicity and its existing scalar residual identity on the retained source; its low block remains separate as stated after (7). An even fixed factor used there to ensure \(P_0(-u)\ge0\) is permitted by (5) on the retained interval; that sign condition is not needed for the box estimate itself.

Compare with the upper reference denominator \(Q^+_{J,a}\), orthogonal for

$$
\frac{d\mu_{a,r_j}(p)}{(p+1)^{2m+1}}.
\tag{25}
$$

The exact discrete Markov comparison gives, root by root,
\(\zeta_{k,J,a}\le\zeta^+_{k,J,a}\).
Since \(p\mapsto\log[(p+p_0)/(p+1)]\) decreases on the spectral support,

$$
\log\left|\frac{Q_{J,a}(-p_0)}{Q_{J,a}(-1)}\right|
\ge
\log\left|\frac{Q^+_{J,a}(-p_0)}{Q^+_{J,a}(-1)}\right|.
\tag{26}
$$

The reciprocal variable \(y=(p+1)^{-1}\) turns the latter reference problem into ordinary degree-\(m\) orthogonality for

$$
\tau_{a,r}
=\sum_{n\ge1}
\frac{h_{n,a}}{(p_{n,a}+r+1)^2}
\delta_{(p_{n,a}+r+1)^{-1}},
\qquad
L_r=\frac1{p_0+r+1}.
\tag{27}
$$

The required asymptotic statement is uniform in \(r\), not merely a separate limit for each fixed row. Here is why the existing sampling input proves that uniformity. Under the inverse change of variable, a polynomial norm in (27) becomes a rational norm on the original actual measure with denominator

$$
(p+r+1)^{2m+2}.
\tag{28}
$$

Every denominator root is \(-1-r\le1\). The strong sampling theorem applies uniformly to all such roots, and its degree range contains \(m\le.24a\). The corresponding continuous norm is, up to uniformly bounded constants,

$$
a\int_0^{L_r}
|T(y)|^2\frac{y^{1/2}}{\sqrt{1-y/L_r}}\,dy.
\tag{29}
$$

Rescaling \(y=L_r v\) gives a fixed Jacobi weight on \([0,1]\), with \(L_r\) bounded above and below. Thus the polynomial Bernstein–Markov constants are uniform in \(r\).

The monic extremal-norm and Joukowski argument in the root-potential theorem now applies uniformly after this same rescaling. Equivalently, any allegedly failing sequence \(r_a\) has a convergent subsequence, and the uniform Bernstein–Markov estimate forces its normalized zero measure to the arcsine law on \([0,1]\). Therefore the reciprocal zero measures converge uniformly to the arcsine law on \([0,L_r]\).

It follows from (26)–(29) that, uniformly over every integer row \(|J|\le\kappa a\),

$$
\boxed{
\frac1a
\log\left|\frac{Q_{J,a}(-p_0)}{Q_{J,a}(-1)}\right|
\ge\lambda G(p_j)-o(1),
\qquad
G(p)=2\log\frac{1+\sqrt{(p+p_0)/(p+1)}}2.
}
\tag{30}
$$

The \(o(1)\) is independent of \(J\). In the allowed range,

$$
0.2308773671\ldots=G(4.825)
\le G(p_j)\le
G(4.2)=0.2541266305\ldots .
\tag{31}
$$

Root support alone does not imply a positive lower bound in (30): arbitrary roots could all escape to infinity. The positive orthogonality and the actual discrete sampling comparison are essential.

## Complete source and box estimate

The canonical box is

$$
H_{a,J}(E)=
\epsilon(a+E+1)^{-10}e^{aS(E/a,j)}
\tag{32}
$$

with any fixed \(\epsilon>0\). The accepted full MWK bound has the entropy \(S\) on every nonzero row, including its integrable spin-edge singularity. On the scalar row the bound
\(|\rho^{\mathrm{MWK}}_{a,0}(E)|\le CaE\,e^{4\pi\sqrt{aE}}\)
removes the reference \(1/E\) singularity. In particular, using total variation retains the complete MWK remainder. The atom in (6) obeys the same endpoint entropy envelope.

Every growing root of \(P_J\) is to the right of the source and target. For \(|j|\le x\le\kappa\) and \(s\le y\le z\),

$$
\left|
\frac{Q_{J,a}(\xi(y))}
{Q_{J,a}(\xi(x))}
\right|
\le
\left|
\frac{Q_{J,a}(-1)}
{Q_{J,a}(-p_0)}
\right|,
\qquad
\left|\frac{T_{J,a}(ay)}{T_{J,a}(ax)}\right|\le1.
\tag{33}
$$

Using (5), (13), the Legendre kernel bound
\(\operatorname{poly}(n)e^{ng(x)}\),
and the full MWK estimates just stated, (7) implies, when \(n/a\to\nu\le.24\),

$$
\begin{aligned}
\limsup_{a\to\infty}\frac1a
\log\sup_{sa<E<za}\frac{|w_J(E)|}{H_{a,J}(E)}
\le
\Phi_j(\kappa)-\Phi_j(s)
+\nu g(\kappa)-\lambda G(p_j).
\end{aligned}
\tag{34}
$$

All errors are uniform in \(J\). The reduction to the endpoints in (34) uses (19) and (21). Integration contributes only polynomial factors: for \(J\ne0\) the finite reference mass is \(O(\log a)\), and on \(J=0\) the preceding \(CaE\) bound is integrable. The \(O(a)\) used rows also cost only a polynomial factor if summed. Hence no source spin, MWK remainder, or allowed gap atom has been omitted.

Define the lower margin

$$
\eta_j(\lambda,\nu)=
\Phi_j(s)-\Phi_j(\kappa)
-\nu\operatorname{arcosh}p_0
+\lambda G\left(p_0+\frac{j^2}{4\beta d}\right).
\tag{35}
$$

The loss in \(G\) is explicitly controlled. Put
\(R(p)=\sqrt{(p+p_0)/(p+1)}>1\). Then

$$
G'(p)=
-\frac{p_0-1}{(p+1)^2R(p)(1+R(p))},
\qquad
|G'(p)|\le\frac{p_0-1}{2(p_0+1)^2}.
\tag{36}
$$

Combining (17), (35), and (36) gives, for \(\lambda\le.24\),

$$
\begin{aligned}
\partial_{j^2}\eta_j(\lambda,\nu)
&\ge
\frac\pi2\left(\kappa^{-3/2}-s^{-3/2}\right)
-\frac{\lambda(p_0-1)}
{8\beta d(p_0+1)^2}\\
&>12.
\end{aligned}
\tag{37}
$$

The last strict comparison needs only elementary bounds:
\(\kappa^{-3/2}>17.2\), \(s^{-3/2}<9.1\), \(\pi>3.14\), and the subtracted term is less than \(0.4\). Thus the first term exceeds \(12.717\), leaving more than \(12.3\). In particular,

$$
\boxed{
\eta_j(\lambda,\nu)\ge\eta_0(\lambda,\nu)+12j^2.
}
\tag{38}
$$

At \(\lambda=\nu=.227\), the scalar expression is exactly

$$
\begin{aligned}
\eta_0(.227,.227)
&=\Phi_0(s)-\Phi_0(\kappa)
-.227\left[
\operatorname{arcosh}(4.2)
-2\log\frac{\sqrt{5.2}+\sqrt{8.4}}{2\sqrt{5.2}}
\right]\\
&=0.000892060869\ldots>0.0008.
\end{aligned}
\tag{39}
$$

This last scalar inequality is the numerical expression certified in the earlier root-potential and Padé-error calculation. The new all-row conclusion follows from (30) and (37), rather than assuming that scalar certificate already covers a shifted denominator.

If \(\lambda=.227\) and \(\nu=.2272\), discarding all favorable extra-root gains still gives

$$
\eta_0(.227,.2272)
=\eta_0(.227,.227)-.0002\operatorname{arcosh}(4.2)
=0.000469311222\ldots>0.0004.
\tag{40}
$$

Consequently the directly defined transport satisfies, for all sufficiently large \(a\), uniformly in all source rows and target points,

$$
\boxed{
|w_J(E)|\le
\begin{cases}
e^{-.0008a}H_{a,J}(E),&n/a\to.227,\\
e^{-.0004a}H_{a,J}(E),&n/a\to.2272,
\end{cases}
}
\tag{41}
$$

with \(m/a\to.227\). The strict gaps absorb all uniform \(o(a)\), polynomial prefactors, and fixed-degree modifications satisfying (5).

Formula (41) proves box admissibility of the proposed shifted weight and (8) proves its exact finite moment reproduction. It supplies neither the full response interpolation estimate nor its signed sample contraction. Those remain separate obligations before this transport could establish a larger integral spectral gap.
