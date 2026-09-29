# Moving endpoint obstruction

Date: 2026-09-29. This note studies a central-charge-dependent version of the [five-angle filter](../../nonlocal-angular-dual/filter/finite-angle.md). It proves that two signed copies of this filter cannot produce a negative vacuum and a nonnegative kernel on the full primary support when both outer angles approach \(\pi\). The parameters and signed coefficients may depend arbitrarily on the central charge, and the two angles may approach one another arbitrarily quickly. The proof uses scalar primaries, rather than a finite spin scan.

The result concerns the explicit family below. It does not exclude arbitrary filters whose degree grows with the central charge. No bound on κ is changed.

## Parameter

Write \(A=(c-1)/24\), \(E=x+y\), \(J=x-y\), with \(x,y\ge0\) and integer \(J\), as in [the problem](../../../input/problem.md). Parameterize the upper half of the endpoint circle by

\[
L(r)=\frac{\pi}{1+r^2},\qquad
t(r)=\frac{\pi r}{1+r^2},\qquad 0<r\le1.
\tag{1}
\]

Then \(t^2+L^2=\pi L\), and \(L\to\pi\) is equivalent to \(r\to0\). Set

\[
p_r(J)=\left(\cos\frac{L(r)J}{2}-\cos\frac{L(r)}2\right)^2.
\tag{2}
\]

The angular measure representing this multiplier is

\[
\mu_r=w_r\delta_0-c_r(\delta_{L/2}+\delta_{-L/2})
+\frac14(\delta_L+\delta_{-L}),\qquad
c_r=\cos(L/2),\quad w_r=\frac12+c_r^2.
\tag{3}
\]

In particular \(p_r\ge0\) and \(p_r(\pm1)=0\). Applying the exact parity crossing identity to the five temperatures \((t+i\theta,t-i\theta)\) gives

\[
\sum_\alpha d_\alpha\mathcal A_r(E_\alpha,J_\alpha)=K_r(A),
\tag{4}
\]

with precisely the convention of the linked five-angle note. Each identity involves five temperatures in the product of right half-planes, so all spectral exchanges are absolutely justified at every fixed \(r>0\). Uniform convergence as \(r\to0\) is not required: the functional is selected separately at each central charge.

The three crossed decay rates, phase at the middle angle, and prefactors are

\[
\begin{aligned}
q(r)&=\pi(r+r^{-1}),&R_0(r)&=(1+r^2)/r,\\
m(r)&=\frac{\pi r(1+r^2)}{r^2+1/4},&R_b(r)&=\frac{1+r^2}{\sqrt{r^2+1/4}},\\
d(r)&=\pi r,&R_L(r)&=\sqrt{1+r^2},\\
\beta_b(r)&=\frac{\pi(1+r^2)}{2(r^2+1/4)}.
\end{aligned}
\tag{5}
\]

The outer crossed phase is exactly \(\pi\), independently of \(r\).

## Exact scalar and vacuum formula

Define

\[
h_E(z)=\frac12e^{-zE}-e^{-4zE}.
\]

At scalar primary labels, the direct odd-spin term vanishes. The complete coefficient is exactly

\[
M(r,E):=\mathcal A_r(E,0)
=w_rR_0h_E(q)-2c_rR_bh_E(m)+\frac12R_Lh_E(d).
\tag{6}
\]

For the vacuum, define the real function

\[
\begin{aligned}
F_A(z,\beta)={}&e^{8Az}
\left(1-2e^{-4z}\cos(4\beta)+e^{-8z}\right)\\
&-\frac12e^{2Az}
\left(1+2e^{-z}\cos\beta+e^{-2z}\right).
\end{aligned}
\]

Then

\[
K_r(A)=w_rR_0F_A(q,0)-2c_rR_bF_A(m,\beta_b)
+\frac12R_LF_A(d,\pi).
\tag{7}
\]

The original vacuum correction has vanished exactly because \(p_r(\pm1)=0\); it is not omitted asymptotically. At the outer angle the ordinary and second-cusp descendant factors are respectively \((1-e^{-4d})^2\) and \((1-e^{-d})^2\).

## Uniform comparison

**Lemma.** There is a constant \(r_*>0\) such that, for \(0<r\le r_*\),

\[
K_r(A)>0,\qquad
-\partial_r\log K_r(A)\ge\frac{4\pi A}{r^2}
\quad(A\ge1),
\tag{8}
\]

and

\[
M(r,E)>0,\qquad
|\partial_r\log M(r,E)|\le4\pi E
\quad(E r\ge1).
\tag{9}
\]

All derivatives hold the other displayed variable fixed.

**Proof.** First, \(c_r=O(r^2)\), \(c_r'=O(r)\), \(w_r=1/2+O(r^4)\), and \(m(r)=4\pi r+O(r^3)\), with corresponding differentiated estimates. In (7) the center ordinary-\(S\) term gives

\[
K_r(A)=w_rR_0e^{8Aq}(1-e^{-4q})^2(1+\varepsilon(r,A)).
\tag{10}
\]

Uniformly for \(A\ge1\), both \(\varepsilon\) and \(r^2\partial_r\varepsilon/A\) tend to zero as \(r\to0\). To verify this directly, the subtracted center term has a factor \(e^{-6Aq}\), while the two off-center ordinary terms have factors bounded by a polynomial in \(r^{-1}\) and \(A\) times \(e^{-8A(q-m)}\) or \(e^{-8A(q-d)}\). For sufficiently small \(r\),

\[
q-m\ge\frac{\pi}{2r},\qquad q-d=\frac\pi r.
\]

One differentiation contributes only further polynomial factors and preserves these exponential bounds. The off-center second-cusp terms are bounded in the same way. The elementary bound \(\sup_{A\ge1}A^k e^{-bA/r}=O(e^{-b/(2r)})\), for every fixed \(k\) and \(b>0\), makes the stated uniformity explicit. Therefore

\[
\partial_r\log K_r(A)
=8\pi A(1-r^{-2})-r^{-1}+O(r)
+o(A/r^2)
=-\frac{8\pi A}{r^2}(1+o(1)),
\tag{11}
\]

uniformly for \(A\ge1\). The descendant-factor derivative is exponentially small and is included in the remainder. This proves (8) after reducing \(r_*\).

For (9), use the positive outer contribution as the reference term:

\[
M(r,E)=\frac{R_L}{4}e^{-\pi r E}
\left(1-2e^{-3\pi r E}\right)(1+\delta(r,E)).
\tag{12}
\]

For \(0<r\le1/4\), \(m-d\ge2\pi r\). Equation (6) consequently gives

\[
\delta(r,E)=O\left(r^2e^{-2\pi rE}+r^{-1}e^{-\pi E/r}\right).
\tag{13}
\]

On the region \(Er\ge1\), the denominator \(1-2e^{-3\pi rE}\) is bounded below by \(1-2e^{-3\pi}>0\). Differentiating the exact relative terms in (6), rather than differentiating an unspecified remainder, gives

\[
\frac{|\partial_r\delta(r,E)|}{E}
=O\left(r^2e^{-2\pi rE}
+(r^{-1}+r^{-3})e^{-\pi/r^2}\right)=o(1)
\tag{14}
\]

uniformly for \(Er\ge1\). For the middle contribution, use \(c_r'=O(r)\), bounded \(m'\), and \(r/E\le r^2\). For the center contribution, use \(q-d=\pi/r\), its exact derivative, and \(e^{-\pi E/r}\le e^{-\pi/r^2}\). These also justify (13) uniformly. Thus \(\delta=o(1)\) and

\[
\frac{\partial_r\log M}{E}
=-\pi+
\frac{6\pi e^{-3\pi rE}}{1-2e^{-3\pi rE}}+o(1).
\tag{15}
\]

The prefactor derivative divided by \(E\) is \(O(r^2)\). Since \(rE\ge1\), the displayed correction in (15) is bounded by \(6\pi e^{-3\pi}/(1-2e^{-3\pi})<\pi\). Positivity and the bound (9) follow for sufficiently small \(r_*\). ∎

## Two-filter theorem

**Theorem.** Fix any finite \(\eta>0\). There exists \(r_\eta>0\) such that the following holds for every \(A\ge1\). If \(0<r_1,r_2\le r_\eta\), no real linear combination

\[
\mathcal F(E,J)=a_1\mathcal A_{r_1}(E,J)+a_2\mathcal A_{r_2}(E,J)
\tag{16}
\]

can be nonnegative for every allowed primary label \(E\ge\eta A\), \(|J|\le E\), \(J\in\mathbb Z\), and have strictly negative vacuum \(a_1K_{r_1}(A)+a_2K_{r_2}(A)\).

**Proof.** For each fixed \(r>0\), (6) gives

\[
M(r,E)\sim\frac{R_L(r)}4e^{-\pi rE}
\quad(E\to\infty).
\tag{17}
\]

Order distinct parameters as \(r_1<r_2\). Scalar-tail nonnegativity forces the coefficient of the first nonzero, slowest scalar term to be positive. Equation (8) rules out a negative vacuum for nonnegative coefficients. It remains to consider

\[
\mathcal F=a\mathcal A_{r_1}-b\mathcal A_{r_2},\qquad a,b>0.
\]

Let \(\eta'=\max(\eta,1)\) and choose the allowed scalar energy

\[
E_*:=\eta'A+r_1^{-1}.
\tag{18}
\]

For every \(r\in[r_1,r_2]\), \(rE_*\ge1\). Integrating (8) and (9) at fixed \(A\) and fixed \(E_*\) yields

\[
\begin{aligned}
\log\frac{K_{r_1}(A)}{K_{r_2}(A)}
&\ge4\pi A\frac{r_2-r_1}{r_1r_2},\\
\log\frac{M(r_1,E_*)}{M(r_2,E_*)}
&\le4\pi E_*(r_2-r_1).
\end{aligned}
\tag{19}
\]

Choose \(r_\eta\le r_*\) so that \(\eta' r_\eta^2+r_\eta<1\). Since \(A\ge1\), this ensures

\[
\frac A{r_1r_2}>\eta'A+r_1^{-1}=E_*.
\]

Consequently

\[
\frac{K_{r_1}(A)}{K_{r_2}(A)}
>\frac{M(r_1,E_*)}{M(r_2,E_*)}.
\tag{20}
\]

A negative vacuum would require \(b/a>K_{r_1}/K_{r_2}\), whereas scalar positivity at \(E_*\) requires \(b/a\le M(r_1,E_*)/M(r_2,E_*)\), a contradiction. If the two parameters coincide, the combination is a scalar multiple of one filter; (8), (9), and (17) settle that case immediately. ∎

This proves a uniform statement for arbitrary moving sequences \(A\to\infty\), \(r_i(A)\to0\), including coefficients that grow or shrink faster than exponentially and parameter separations smaller than any prescribed scale. In particular the target gap \(E=\kappa a=2\kappa A\), with \(\kappa\) near the current upper bound, has \(\eta\) near \(0.804088\) and lies within the theorem.

## Rate interpretation and scope

The exact rate comparison is

\[
q(r_1)-q(r_2)
=(d(r_2)-d(r_1))\left(\frac1{r_1r_2}-1\right).
\tag{21}
\]

When endpoint asymptotics already hold at \(E=\eta A\), a negative vacuum needs a coefficient ratio with leading logarithm \(8A(q_1-q_2)\), while scalar positivity allows approximately \(\eta A(d_2-d_1)\). Thus the formal necessary comparison is \(\eta\gtrsim8((r_1r_2)^{-1}-1)\), which diverges in the moving endpoint limit. The theorem replaces this informal exponential comparison by derivative estimates that remain valid for nearly coincident parameters and for \(r_i\) smaller than \(A^{-1}\).

The scope is deliberately specific. The proof compares two members of the same five-angle family. A growing-degree filter changes the number and spacing of interior atoms, the center-to-endpoint coefficient ratio, and the constants controlling (13)–(14). For example, in \((\cos(LJ/(2n))-\cos(L/(2n)))^{2n}\), the nearest nonzero angle to the center is \(L/(2n)\). If this angle is much smaller than \(t\), the center-vacuum exponent separation is of order \(A/(n^2t^3)\). A proof that retains only the center atom therefore loses uniformity once that scale is no longer large; cancellations among many central atoms must then be analyzed. The present argument establishes neither a no-go theorem nor a working functional in that regime.

The formulas (6)–(7), their derivative bounds, and the theorem are analytic. No numerical scan or arithmetic certification is used. Independent read-only review by `/root/upper_bound_audit/two_filtered` passed on 2026-09-29. The reviewer recomputed all three rates, prefactors, and phases, checked the scalar and complete vacuum formulas, verified both differentiated uniform remainder estimates, and checked the fixed-energy integration and every coefficient-sign case in the theorem. The review confirms the stated two-member scope; it does not certify the growing-degree extension discussed above.
